"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import importlib.util
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# Tra's contribution. The remaining new rules are integrated by the script lead.
OVERLAP_IOU = 0.30
_geometry_path = Path(__file__).resolve().parents[1] / "scripts" / "prelabel.py"
_geometry_spec = importlib.util.spec_from_file_location("day24_overlap_geometry", _geometry_path)
_geometry = importlib.util.module_from_spec(_geometry_spec)
_geometry_spec.loader.exec_module(_geometry)


def _overlap_bev_iou(a, b):
    """Exact rotated BEV-IoU using the repo's polygon helpers.

    Do not use prelabel.bev_iou's length-only distance shortcut here: a wide
    footprint can overlap even when its centers are farther apart than that.
    """
    intersection = _geometry.clip(_geometry.corners(a), _geometry.corners(b))
    inter = _geometry.area(intersection) if len(intersection) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return max(0.0, min(1.0, inter / union))


def rule_overlap(box, ctx):
    """R_OVERLAP / E6: review overlapping boxes; never delete automatically.

    Flag both IDs when BEV-IoU > 0.30 and their vertical spans overlap.
    Context contains one frame. Keep an explicit frame check for direct reuse.
    Include different classes, since a duplicate may also be mislabeled.
    The caller emits at most one E6 per box for this rule, even in a cluster.
    """
    bottom, top = box["z"] - box["h"] / 2, box["z"] + box["h"] / 2
    for other in ctx.boxes:
        if other["id"] == box["id"] or other["frame"] != box["frame"]:
            continue
        if min(top, other["z"] + other["h"] / 2) <= max(bottom, other["z"] - other["h"] / 2):
            continue
        iou = _overlap_bev_iou(box, other)
        # Rotated clipping can put exact-threshold cases a few ulps above 0.30.
        if iou > OVERLAP_IOU and not math.isclose(iou, OVERLAP_IOU, rel_tol=0, abs_tol=1e-12):
            return ["E6"]
    return []


# Long's contribution: PCA estimates an undirected axis, not the vehicle front.
HEADING_MIN_POINTS = 15
HEADING_MIN_ASPECT = 1.6
HEADING_MIN_EIGEN_RATIO = 1.5
HEADING_AXIS_DEGREES = 30.0


def rule_heading_pca(box, ctx):
    """R_HEADING_PCA / E1: flag a >30 degree disagreement of vehicle axes.

    Only elongated Car/Truck/Bus boxes with at least 15 finite points qualify.
    Abstain on zero spread or nearly isotropic XY covariance (ratio <1.5).
    The absolute dot product makes yaw and yaw+pi equivalent: PCA cannot
    detect a reversed front. A flag always needs camera/point-cloud review.
    """
    aspect = box["l"] / box["w"]
    if box["cls"] not in {"Car", "Truck", "Bus"} or (
        aspect < HEADING_MIN_ASPECT
        and not math.isclose(aspect, HEADING_MIN_ASPECT, rel_tol=0, abs_tol=1e-12)
    ):
        return []
    points = ctx.points_in_box(box)
    xy = np.asarray(points[:, :2], dtype=np.float64)
    xy = xy[np.isfinite(xy).all(axis=1)]
    if len(xy) < HEADING_MIN_POINTS:
        return []
    centered = xy - xy.mean(axis=0)
    eigenvalues, eigenvectors = np.linalg.eigh(centered.T @ centered / len(xy))
    minor, major = eigenvalues
    if major <= 1e-12 or major < HEADING_MIN_EIGEN_RATIO * max(0.0, minor):
        return []
    axis = eigenvectors[:, -1]
    heading = np.array([math.cos(box["yaw"]), math.sin(box["yaw"])])
    angle = math.degrees(math.acos(float(np.clip(abs(axis @ heading), 0.0, 1.0))))
    if angle > HEADING_AXIS_DEGREES and not math.isclose(
        angle, HEADING_AXIS_DEGREES, rel_tol=0, abs_tol=1e-10
    ):
        return ["E1"]
    return []


def _above_ground_points(box, ctx, margin=0.25):
    pts = ctx.points_in_box(box)
    if len(pts) == 0:
        return pts
    ground = ctx.ground_z(box)
    if ground is None:
        return pts
    return pts[pts[:, 2] > ground + margin]


def rule_center_offset(box, ctx):
    """R_CENTER_OFFSET / E7: point cloud midpoint in box-local XY is strongly off-center."""
    pts = _above_ground_points(box, ctx)
    if len(pts) < 12:
        return []
    dx = pts[:, 0] - box["x"]
    dy = pts[:, 1] - box["y"]
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    u = c * dx + s * dy
    v = -s * dx + c * dy
    mid_u = 0.5 * (float(np.percentile(u, 5)) + float(np.percentile(u, 95)))
    mid_v = 0.5 * (float(np.percentile(v, 5)) + float(np.percentile(v, 95)))
    if abs(mid_u) > max(0.35, 0.30 * box["l"]) or abs(mid_v) > max(0.35, 0.30 * box["w"]):
        return ["E7"]
    return []


def rule_ground_ghost(box, ctx):
    """R_GROUND_GHOST / E6: fewer than 3 LiDAR points above local ground + 0.25 m."""
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    pts = ctx.points_in_box(box)
    above = int(np.count_nonzero(pts[:, 2] > ground + 0.25))
    return ["E6"] if above < 3 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
