"""Chung's center-offset rule: view-aware geometry and script_eval integration."""

import csv
import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("chung_checks", ROOT / "ket-qua" / "checks.py")
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


def make_box(ident="1", **changes):
    data = dict(frame="s01f00", id=ident, cls="Car", x=15.0, y=0.0, z=-0.95,
                l=4.0, w=2.0, h=1.5, yaw=0.0, occluded=False)
    data.update(changes)
    return data


def ground_ring(box, z=-1.70):
    """24 surrounding ground points in the 4 m ring so ctx.ground_z(box) returns z."""
    pts = []
    for angle in np.linspace(0, 2 * math.pi, 24, endpoint=False):
        pts.append([box["x"] + 3.0 * math.cos(angle), box["y"] + 3.0 * math.sin(angle), z, 0.0])
    return np.array(pts, dtype=np.float32)


def cluster_points(cx, cy, z=0.0, n_x=5, n_y=4, half_x=0.6, half_y=0.4):
    """Symmetric 2D grid of points centered at (cx, cy)."""
    xs = np.linspace(cx - half_x, cx + half_x, n_x)
    ys = np.linspace(cy - half_y, cy + half_y, n_y)
    return np.array([[x, y, z, 0.0] for x in xs for y in ys], dtype=np.float32)


def run_rule(box, pts):
    return checks.rule_center_offset(box, checks.Context(pts, [box]))


class CenterOffsetTest(unittest.TestCase):
    def test_centered_cluster_is_not_flagged(self):
        b = make_box()
        pts = np.vstack([ground_ring(b), cluster_points(b["x"], b["y"], z=-0.8)])
        self.assertAlmostEqual(checks._center_offset_m(b, checks.Context(pts, [b])), 0.0, places=5)
        self.assertEqual(run_rule(b, pts), [])

    def test_sparse_above_ground_points_are_not_flagged(self):
        b = make_box()
        # Only 10 above-ground points (< 12) even though shifted laterally by 0.6 m.
        above = cluster_points(b["x"], b["y"] + 0.6, z=-0.8, n_x=5, n_y=2, half_x=0.4, half_y=0.2)
        pts = np.vstack([ground_ring(b), above])
        self.assertIsNone(checks._center_offset_m(b, checks.Context(pts, [b])))
        self.assertEqual(run_rule(b, pts), [])

    def test_ground_points_inside_box_are_filtered_out(self):
        b = make_box()
        # Centered object points + heavily off-center ground points inside the cuboid.
        above = cluster_points(b["x"], b["y"], z=-0.8)
        low_ground = cluster_points(b["x"], b["y"] + 0.8, z=-1.60, n_x=6, n_y=4, half_x=0.2, half_y=0.1)
        pts = np.vstack([ground_ring(b, z=-1.70), above, low_ground])
        self.assertEqual(run_rule(b, pts), [])

    def test_lateral_shift_exceeding_threshold_flags_e7(self):
        b = make_box(x=15.0, y=0.0, yaw=0.0)
        # Sensor is along -x; y-axis is perpendicular to viewing ray.
        pts = np.vstack([ground_ring(b), cluster_points(b["x"], b["y"] + 0.45, z=-0.8, half_y=0.3)])
        self.assertEqual(run_rule(b, pts), ["E7"])

    def test_away_from_sensor_shift_flags_e7(self):
        b = make_box(x=15.0, y=0.0, yaw=0.0)
        # Points concentrated in the far half (+x, away from origin) -> empty near front half.
        pts = np.vstack([ground_ring(b), cluster_points(b["x"] + 0.80, b["y"], z=-0.8, half_x=0.5)])
        self.assertEqual(run_rule(b, pts), ["E7"])

    def test_single_sided_near_bumper_self_occlusion_is_not_flagged(self):
        b = make_box(x=15.0, y=0.0, l=4.0, w=2.0, yaw=0.0)
        # Realistic LiDAR return on the near bumper (x in [13.02, 13.40]), centered in y.
        near_bumper = cluster_points(13.21, 0.0, z=-0.8, n_x=4, n_y=6, half_x=0.19, half_y=0.75)
        pts = np.vstack([ground_ring(b), near_bumper])
        self.assertEqual(run_rule(b, pts), [])

    def test_empty_near_face_gap_on_near_half_flags_e7(self):
        b = make_box(x=15.0, y=0.0, l=4.0, w=2.0, yaw=0.0)
        # Points lie on the near half (x in [13.80, 14.40]), leaving a 0.80 m empty gap at x=13.00.
        pts = np.vstack([ground_ring(b), cluster_points(14.10, 0.0, z=-0.8, half_x=0.30, half_y=0.5)])
        self.assertEqual(run_rule(b, pts), ["E7"])

    def test_threshold_is_strict_at_0_35(self):
        b = make_box(x=15.0, y=0.0, yaw=0.0)
        for shift in (0.349, 0.350, 0.351):
            with self.subTest(shift=shift):
                pts = np.vstack([ground_ring(b), cluster_points(b["x"], b["y"] + shift, z=-0.8, half_y=0.3)])
                self.assertEqual(run_rule(b, pts), ["E7"] if shift > 0.35 else [])

    def test_rotated_box_handles_local_frame(self):
        # Box at (0, 20) rotated by yaw=pi/2 (length along +y, width along -x).
        b = make_box(x=0.0, y=20.0, yaw=math.pi / 2)
        # Lateral shift along world +x (= local -v) by 0.50 m -> must flag E7.
        pts_bad = np.vstack([ground_ring(b), cluster_points(0.50, 20.0, z=-0.8, half_x=0.3, half_y=0.5)])
        self.assertEqual(run_rule(b, pts_bad), ["E7"])
        # Near bumper at y in [18.02, 18.40] facing origin -> self-occlusion, must NOT flag.
        pts_ok = np.vstack([ground_ring(b), cluster_points(0.0, 18.21, z=-0.8, n_x=6, n_y=4, half_x=0.75, half_y=0.19)])
        self.assertEqual(run_rule(b, pts_ok), [])

    def test_fallback_when_ground_z_is_unavailable(self):
        b = make_box(x=15.0, y=0.0, z=-0.95, h=1.5)  # bottom = -1.70, fallback floor = -1.45
        # No surrounding ring points -> ctx.ground_z(b) is None.
        pts = cluster_points(b["x"], b["y"] + 0.50, z=-0.8, half_y=0.3)
        self.assertIsNone(checks.Context(pts, [b]).ground_z(b))
        self.assertEqual(run_rule(b, pts), ["E7"])

    def test_script_eval_discovers_rule_and_matches_e7_audit(self):
        with tempfile.TemporaryDirectory(prefix="day24-center-") as temp:
            folder = Path(temp)
            lidar = folder / "vf" / "sequence_01" / "lidar"
            lidar.mkdir(parents=True)
            b_bad = make_box("1", x=15.0, y=0.0)
            b_ok = make_box("2", x=15.0, y=6.0)
            pts = np.vstack([
                ground_ring(b_bad),
                cluster_points(b_bad["x"], b_bad["y"] + 0.55, z=-0.8, half_y=0.3),
                ground_ring(b_ok),
                cluster_points(b_ok["x"], b_ok["y"], z=-0.8, half_y=0.3),
            ]).astype("<f4")
            pts.tofile(lidar / "000000.bin")

            snaps = folder / "snapshots"
            snaps.mkdir()
            for stage, rows in (("T", [b_bad, b_ok]), ("K1", [b_ok])):
                with (snaps / f"r1_L4_{stage}.csv").open("w", encoding="utf-8", newline="") as out:
                    writer = csv.DictWriter(out, checks.FIELDS)
                    writer.writeheader()
                    for item in rows:
                        row = dict(item)
                        row["class"] = row.pop("cls")
                        row["occluded"] = int(row["occluded"])
                        writer.writerow(row)
            audit = folder / "audit.csv"
            audit.write_text("round,lat,frame,box_id,luot,ma_loi\n"
                             "1,L4,s01f00,1,2,E7\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-X", "utf8", ROOT / "scripts" / "script_eval.py",
                 ROOT / "ket-qua" / "checks.py", audit, "--snapshots", snaps,
                 "--data-vf", folder / "vf", "--round", "1"],
                cwd=folder, capture_output=True, text=True, encoding="utf-8", check=True,
            )
            report = json.loads(result.stdout)
            self.assertEqual(report["theo_luat"]["R_CENTER_OFFSET"],
                             {"co": 1, "khop": 1, "precision_toi_thieu": 1.0})
            self.assertEqual(report["snapshot_da_chay"], ["r1_L4_K1.csv", "r1_L4_T.csv"])


if __name__ == "__main__":
    unittest.main()
