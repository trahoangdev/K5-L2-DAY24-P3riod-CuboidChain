"""Long's PCA rule: invented geometry only, never a real-data quality score."""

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
spec = importlib.util.spec_from_file_location("long_checks", ROOT / "ket-qua/checks.py")
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


def box(**changes):
    result = dict(frame="s01f00", id="synthetic", cls="Car", x=10.0, y=0.0,
                  z=1.0, l=6.0, w=3.0, h=2.0, yaw=0.0, occluded=False)
    result.update(changes)
    return result


def line_points(degrees, count=21, origin=(10.0, 0.0), span=1.0):
    t = np.linspace(-span, span, count)
    angle = math.radians(degrees)
    return np.column_stack((origin[0] + t * math.cos(angle),
                            origin[1] + t * math.sin(angle),
                            np.ones(count), np.zeros(count)))


def flags(item, points):
    return checks.rule_heading_pca(item, checks.Context(points, [item]))


class HeadingPcaTest(unittest.TestCase):
    def test_aligned_and_half_turn_are_indistinguishable(self):
        for yaw in (0.0, math.pi, -math.pi, 2 * math.pi):
            with self.subTest(yaw=yaw):
                self.assertEqual(flags(box(yaw=yaw), line_points(0)), [])

    def test_strict_thirty_degree_boundary(self):
        for angle in (29.99, 30.0, 30.01, -30.01, 60.0, 90.0):
            with self.subTest(angle=angle):
                self.assertEqual(flags(box(), line_points(angle)),
                                 ["E1"] if abs(angle) > 30 else [])

    def test_rotating_scene_and_box_preserves_result(self):
        for yaw in (-170.0, -60.0, 0.0, 120.0, 350.0):
            with self.subTest(yaw=yaw):
                self.assertEqual(flags(box(yaw=math.radians(yaw)), line_points(yaw + 40)), ["E1"])
                self.assertEqual(flags(box(yaw=math.radians(yaw)), line_points(yaw + 20)), [])

    def test_density_and_elongation_gates(self):
        self.assertEqual(flags(box(), line_points(60, count=14)), [])
        self.assertEqual(flags(box(), line_points(60, count=15)), ["E1"])
        self.assertEqual(flags(box(l=4.79), line_points(60)), [])
        self.assertEqual(flags(box(l=4.8), line_points(60)), ["E1"])

    def test_pedestrians_and_cyclists_are_excluded(self):
        for cls in ("Pedestrian", "Cyclist"):
            self.assertEqual(flags(box(cls=cls), line_points(60)), [])
        for cls in ("Truck", "Bus"):
            self.assertEqual(flags(box(cls=cls), line_points(60)), ["E1"])

    def test_zero_spread_and_isotropic_points_abstain(self):
        coincident = np.tile([10.0, 0.0, 1.0, 0.0], (20, 1))
        self.assertEqual(flags(box(), coincident), [])
        angles = np.linspace(0, 2 * math.pi, 32, endpoint=False)
        circle = np.column_stack((10 + np.cos(angles), np.sin(angles),
                                  np.ones(32), np.zeros(32)))
        self.assertEqual(flags(box(), circle), [])

    def test_context_excludes_points_outside_the_cuboid(self):
        inside = line_points(0)
        outside = line_points(90, count=101, origin=(100.0, 100.0))
        self.assertEqual(flags(box(), np.concatenate((inside, outside))), [])

    def test_nonfinite_points_do_not_crash(self):
        invalid = np.array([[np.nan, 0, 1, 0], [np.inf, 0, 1, 0]])
        with np.errstate(invalid="ignore"):
            self.assertEqual(flags(box(), np.concatenate((line_points(60), invalid))), ["E1"])

    def test_evaluator_discovers_pca_and_joins_the_prefixed_source_snapshot(self):
        with tempfile.TemporaryDirectory(prefix="day24-pca-") as folder:
            root = Path(folder)
            lidar = root / "vf/sequence_01/lidar"
            lidar.mkdir(parents=True)
            line_points(60).astype("<f4").tofile(lidar / "000000.bin")
            snaps = root / "snapshots"
            snaps.mkdir()
            for role, yaw in (("T", 0.0), ("K1", math.pi / 3)):
                with (snaps / f"r1_L1_{role}.csv").open("w", encoding="utf-8", newline="") as out:
                    writer = csv.DictWriter(out, checks.FIELDS)
                    writer.writeheader()
                    row = box(yaw=yaw)
                    row["class"] = row.pop("cls")
                    row["occluded"] = 0
                    writer.writerow(row)
            audit = root / "audit.csv"
            audit.write_text("round,lat,frame,box_id,luot,ma_loi\n"
                             "1,L1,s01f00,synthetic,2,E1\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-X", "utf8", str(ROOT / "scripts/script_eval.py"),
                 str(ROOT / "ket-qua/checks.py"), str(audit), "--snapshots", str(snaps),
                 "--data-vf", str(root / "vf"), "--round", "1"],
                capture_output=True, text=True, encoding="utf-8", check=True,
            )
            report = json.loads(result.stdout)
            self.assertEqual(report["theo_luat"]["R_HEADING_PCA"],
                             {"co": 1, "khop": 1, "precision_toi_thieu": 1.0})
            self.assertEqual(report["snapshot_da_chay"], ["r1_L1_K1.csv", "r1_L1_T.csv"])


if __name__ == "__main__":
    unittest.main()
