"""QA Lead helper for Day 24 T7 (QC 5): stratified cuboid sampling, frame scan plan, and decision check."""

import argparse
from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path
import random
import sys


SNAPSHOT_FIELDS = set("frame,id,class,x,y,z,l,w,h,yaw,occluded".split(","))
QC5_FIELDS = "qc_id,lat,frame,box_id,class,dist_m,dung_sai,ma_loi,muc,rule_id,ambiguous_pending,ghi_chu".split(",")
QC5_FRAME_FIELDS = (
    "lat,frame,finding_id,trang_thai,class,dist_m,ma_loi,muc,rule_id,bang_chung,"
    "nguoi_kiem,nguoi_phan_xu,ghi_chu"
).split(",")


def load_schedule(path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))
    return [(row["lat"].strip(), row["frames"].split()) for row in rows]


def bundle_sha256(paths):
    """Hash names and UTF-8/LF content so Windows and the committed fork agree."""
    digest = hashlib.sha256()
    for path in sorted(paths, key=lambda p: p.name):
        digest.update(path.name.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_text(encoding="utf-8-sig").encode("utf-8"))
        digest.update(b"\0")
    return digest.hexdigest()


def load_v1_boxes(snapshots_dir, schedule_rows, prefix="r2"):
    boxes = []
    frame_counts = {}
    used_files = []
    for lat, frames in schedule_rows:
        snap = snapshots_dir / f"{prefix}_{lat}_K2.csv"
        if not snap.is_file():
            raise FileNotFoundError(f"Thiếu snapshot cuối {snap}")
        used_files.append(snap)
        for frame in frames:
            frame_counts[(lat, frame)] = 0
        with snap.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            if not SNAPSHOT_FIELDS <= set(reader.fieldnames or ()):
                raise ValueError(f"{snap}: thiếu cột snapshot")
            for row in reader:
                x, y = float(row["x"]), float(row["y"])
                dist = math.hypot(x, y)
                if dist <= 50.0:
                    frame_counts[(lat, row["frame"])] = frame_counts.get((lat, row["frame"]), 0) + 1
                    boxes.append({
                        "lat": lat,
                        "frame": row["frame"],
                        "box_id": row["id"],
                        "class": row["class"],
                        "dist_m": round(dist, 2),
                    })
    return boxes, frame_counts, used_files


def stratified_sample(boxes, parts, n_total=60, min_per_part=10, trap_frames=(), min_traps=6, seed=202624):
    """Sample unique cuboids within <=50 m meeting all QC 5 quotas deterministically."""
    rng = random.Random(seed)
    pool = list(boxes)
    rng.shuffle(pool)

    chosen = []
    chosen_keys = set()
    trap_set = set(trap_frames)

    def pick(predicate, need):
        count = 0
        for item in pool:
            if count >= need:
                break
            key = (item["lat"], item["frame"], item["box_id"])
            if key in chosen_keys or not predicate(item):
                continue
            chosen.append(item)
            chosen_keys.add(key)
            count += 1
        return count

    # 1. Coverage guarantees: >=1 Truck/Bus and >=1 box in (30, 50] m if present.
    pick(lambda b: b["class"] in {"Truck", "Bus"}, 1)
    pick(lambda b: 30.0 < b["dist_m"] <= 50.0, 1)

    # 2. Trap frames quota (>= min_traps if trap frames are provided).
    if trap_set:
        have_traps = sum(b["frame"] in trap_set for b in chosen)
        if have_traps < min_traps:
            pick(lambda b: b["frame"] in trap_set, min_traps - have_traps)

    # 3. Per-part quota (>= min_per_part for every L1..LN).
    for part in parts:
        have_part = sum(b["lat"] == part for b in chosen)
        if have_part < min_per_part:
            pick(lambda b, p=part: b["lat"] == p, min_per_part - have_part)

    # 4. Fill remaining slots up to n_total.
    if len(chosen) < n_total:
        pick(lambda _: True, n_total - len(chosen))

    chosen.sort(key=lambda b: (b["lat"], b["frame"], int(b["box_id"]) if b["box_id"].isdigit() else b["box_id"]))
    return chosen


def plan_frame_scans(frame_counts, parts, per_part=1):
    """Choose >= per_part frames per part, prioritizing sparse/empty frames to hunt E5."""
    planned = []
    for part in parts:
        candidates = sorted(
            ((count, frame) for (lat, frame), count in frame_counts.items() if lat == part),
            key=lambda item: (item[0], item[1]),
        )
        for count, frame in candidates[:per_part]:
            planned.append((part, frame, count))
    return planned


def wilson_95(k, n):
    if not n:
        return None
    z = 1.96
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return round(100 * max(0.0, center - half), 1), round(100 * min(1.0, center + half), 1)


def decide_qc5(d):
    """Exact mirror of decide(d) in docs/qc5.html."""
    if d["scope"] != "yes":
        return "Hold", "Xác minh phiên bản và phạm vi của phát hiện."
    valid_boxes = (
        d["severeBoxes"] + d["majorBoxes"] + d["minorBoxes"] <= d["boxes"]
        and max(d["pendingBoxes"], d["minPart"], d["traps"]) <= d["boxes"]
    )
    findings = d["severeE5"] + d["majorE5"]
    valid_frames = (
        d["planned"] <= d["lotFrames"]
        and d["scanned"] <= d["planned"]
        and d["e5Frames"] <= min(d["scanned"], findings)
        and (findings == 0 or d["e5Frames"] > 0)
        and (d["scanned"] > 0 or d["pendingE5"] == 0)
    )
    if (valid_boxes and d["severeBoxes"] > 0) or (valid_frames and d["severeE5"] > 0):
        return "Rework", "Đã xác minh lỗi nặng trong phạm vi."
    if not valid_boxes or not valid_frames or d["logs"] != "yes":
        return "Hold", "Sửa số liệu hoặc nhật ký rồi kiểm lại."
    if d["boxes"] < 60 or d["minPart"] < 10 or d["traps"] < 6 or d["coverage"] != "yes":
        return "Hold", "Chưa đủ hạn ngạch mẫu cuboid."
    if 20 * d["majorBoxes"] > d["boxes"]:
        return "Rework", "Tỷ lệ lỗi chính trong mẫu cuboid vượt 5%."
    if d["planned"] == 0 or d["scanned"] < d["planned"] or d["frameCoverage"] != "yes":
        return "Hold", "Chưa quét đủ frame theo danh sách và phần việc."
    if d["pendingBoxes"] > 0 or d["pendingE5"] > 0:
        return "Hold", "Có ca chờ phân xử."
    return "Release", "Đủ mẫu và độ phủ, không có lỗi nặng hoặc ca chờ, tỷ lệ lỗi chính trong mẫu ≤5%."


def cmd_sample(args):
    schedule_rows = load_schedule(args.schedule)
    parts = [lat for lat, _ in schedule_rows]
    boxes, frame_counts, used_files = load_v1_boxes(args.snapshots, schedule_rows, prefix=args.prefix)
    trap_frames = [f.strip() for f in (args.trap_frames or "").replace(",", " ").split() if f.strip()]
    sampled = stratified_sample(
        boxes, parts, n_total=args.n, min_per_part=args.min_per_part,
        trap_frames=trap_frames, min_traps=args.min_traps, seed=args.seed,
    )

    args.qc5_out.parent.mkdir(parents=True, exist_ok=True)
    with args.qc5_out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=QC5_FIELDS, lineterminator="\n")
        writer.writeheader()
        for idx, b in enumerate(sampled, 1):
            writer.writerow({
                "qc_id": f"QC-{idx:03d}",
                "lat": b["lat"],
                "frame": b["frame"],
                "box_id": b["box_id"],
                "class": b["class"],
                "dist_m": f"{b['dist_m']:.2f}",
                "dung_sai": "",
                "ma_loi": "",
                "muc": "",
                "rule_id": "",
                "ambiguous_pending": "no",
                "ghi_chu": "",
            })

    planned_frames = plan_frame_scans(frame_counts, parts, per_part=args.frames_per_part)
    if args.frames_out:
        args.frames_out.parent.mkdir(parents=True, exist_ok=True)
        with args.frames_out.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=QC5_FRAME_FIELDS, lineterminator="\n")
            writer.writeheader()
            for idx, (lat, frame, cnt) in enumerate(planned_frames, 1):
                writer.writerow({
                    "lat": lat,
                    "frame": frame,
                    "finding_id": f"F-{idx:02d}",
                    "trang_thai": "chua_quet",
                    "class": "",
                    "dist_m": "",
                    "ma_loi": "",
                    "muc": "",
                    "rule_id": "",
                    "bang_chung": "",
                    "nguoi_kiem": "",
                    "nguoi_phan_xu": "",
                    "ghi_chu": f"frame thưa ({cnt} hộp ≤50m trong v1)",
                })

    by_part = Counter(b["lat"] for b in sampled)
    summary = {
        "seed": args.seed,
        "snapshot_bundle_sha256": bundle_sha256(used_files),
        "total_v1_boxes_le_50m": len(boxes),
        "sampled_boxes": len(sampled),
        "by_part": dict(sorted(by_part.items())),
        "min_part": min((by_part.get(p, 0) for p in parts), default=0),
        "trap_boxes": sum(b["frame"] in set(trap_frames) for b in sampled),
        "truck_bus_in_lot": sum(b["class"] in {"Truck", "Bus"} for b in boxes),
        "truck_bus_sampled": sum(b["class"] in {"Truck", "Bus"} for b in sampled),
        "far_30_50m_in_lot": sum(30.0 < b["dist_m"] <= 50.0 for b in boxes),
        "far_30_50m_sampled": sum(30.0 < b["dist_m"] <= 50.0 for b in sampled),
        "planned_scan_frames": [{"lat": lat, "frame": frame, "boxes_le_50m": cnt} for lat, frame, cnt in planned_frames],
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


def cmd_decide(args):
    schedule_rows = load_schedule(args.schedule)
    parts = [lat for lat, _ in schedule_rows]
    lot_frames = sum(len(frames) for _, frames in schedule_rows)
    trap_set = {f.strip() for f in (args.trap_frames or "").replace(",", " ").split() if f.strip()}

    with args.qc5.open(newline="", encoding="utf-8-sig") as handle:
        box_rows = list(csv.DictReader(handle))
    with args.qc5_frames.open(newline="", encoding="utf-8-sig") as handle:
        frame_rows = list(csv.DictReader(handle))

    by_part = Counter(r["lat"].strip() for r in box_rows)
    severe_boxes = sum(r["muc"].strip().lower() == "nang" for r in box_rows)
    major_boxes = sum(r["muc"].strip().lower() == "chinh" for r in box_rows)
    minor_boxes = sum(r["muc"].strip().lower() == "nhe" for r in box_rows)
    pending_boxes = sum(r["ambiguous_pending"].strip().lower() in {"yes", "co", "1", "true"} for r in box_rows)
    traps = sum(r["frame"].strip() in trap_set for r in box_rows) if trap_set else args.traps_count

    planned_set = {(r["lat"].strip(), r["frame"].strip()) for r in frame_rows if r["frame"].strip()}
    scanned_set = {
        (r["lat"].strip(), r["frame"].strip()) for r in frame_rows
        if r["frame"].strip() and r["trang_thai"].strip().lower() not in {"", "chua_quet"}
    }
    e5_rows = [r for r in frame_rows if r["ma_loi"].strip().upper() == "E5"]
    severe_e5 = sum(r["muc"].strip().lower() == "nang" for r in e5_rows)
    major_e5 = sum(r["muc"].strip().lower() == "chinh" for r in e5_rows)
    pending_e5 = sum(r["trang_thai"].strip().lower() in {"cho_phan_xu", "pending"} for r in frame_rows)
    e5_frames = len({(r["lat"].strip(), r["frame"].strip()) for r in e5_rows if r["muc"].strip().lower() in {"nang", "chinh"}})
    frame_parts = {lat for lat, _ in planned_set}

    data = {
        "lotFrames": lot_frames,
        "scope": args.scope,
        "boxes": len(box_rows),
        "severeBoxes": severe_boxes,
        "majorBoxes": major_boxes,
        "minorBoxes": minor_boxes,
        "pendingBoxes": pending_boxes,
        "minPart": min((by_part.get(p, 0) for p in parts), default=0),
        "traps": traps,
        "coverage": args.coverage,
        "planned": len(planned_set),
        "scanned": len(scanned_set),
        "e5Frames": e5_frames,
        "severeE5": severe_e5,
        "majorE5": major_e5,
        "pendingE5": pending_e5,
        "frameCoverage": "yes" if set(parts) <= frame_parts else "no",
        "logs": args.logs,
    }
    status, reason = decide_qc5(data)
    ci = wilson_95(major_boxes, len(box_rows))
    rate = round(100 * major_boxes / len(box_rows), 2) if box_rows else None
    print(json.dumps({
        "decision": status,
        "reason": reason,
        "major_rate_pct": rate,
        "wilson_95_pct": ci,
        "qc5_html_inputs": data,
    }, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("sample", help="Rút mẫu phân tầng >=60 cuboid và lập danh sách quét frame E5")
    s.add_argument("--snapshots", type=Path, default=Path("ket-qua/snapshots"))
    s.add_argument("--schedule", type=Path, default=Path("ket-qua/schedule_r2.csv"))
    s.add_argument("--prefix", default="r2", help="Tiền tố snapshot (mặc định r2 -> r2_L*_K2.csv)")
    s.add_argument("--n", type=int, default=60)
    s.add_argument("--min-per-part", type=int, default=10)
    s.add_argument("--trap-frames", default="", help="Các frame bẫy Coach chỉ định, cách nhau bởi dấu phẩy hoặc cách")
    s.add_argument("--min-traps", type=int, default=6)
    s.add_argument("--frames-per-part", type=int, default=1)
    s.add_argument("--seed", type=int, default=202624)
    s.add_argument("--qc5-out", type=Path, default=Path("ket-qua/qc5.csv"))
    s.add_argument("--frames-out", type=Path, default=Path("ket-qua/qc5-frames.csv"))
    s.set_defaults(run=cmd_sample)

    d = sub.add_parser("decide", help="Tính tổng và quyết định QC 5 khớp docs/qc5.html")
    d.add_argument("--qc5", type=Path, default=Path("ket-qua/qc5.csv"))
    d.add_argument("--qc5-frames", type=Path, default=Path("ket-qua/qc5-frames.csv"))
    d.add_argument("--schedule", type=Path, default=Path("ket-qua/schedule_r2.csv"))
    d.add_argument("--trap-frames", default="")
    d.add_argument("--traps-count", type=int, default=0)
    d.add_argument("--scope", choices=("yes", "no"), default="yes")
    d.add_argument("--coverage", choices=("yes", "no"), default="yes")
    d.add_argument("--logs", choices=("yes", "no"), default="yes")
    d.set_defaults(run=cmd_decide)

    args = parser.parse_args()
    try:
        args.run(args)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
