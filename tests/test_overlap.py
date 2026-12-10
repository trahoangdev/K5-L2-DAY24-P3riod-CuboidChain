"""Tra's overlap rule: analytic geometry and synthetic evaluator integration."""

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
spec = importlib.util.spec_from_file_location("tra_checks", ROOT / "ket-qua" / "checks.py")
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


def box(ident="1", **changes):
    data = dict(frame="s01f00", id=ident, cls="Car", x=10.0, y=0.0, z=-0.95,
                l=4.0, w=2.0, h=1.5, yaw=0.0, occluded=False)
    data.update(changes)
    return data


def flags(a, *others):
    return checks.rule_overlap(a, checks.Context(np.empty((0, 4)), [a, *others]))


class OverlapTest(unittest.TestCase):
    def test_self_is_not_a_duplicate(self):
        self.assertEqual(flags(box()), [])

    def test_identical_boxes_flag_both_ids(self):
        a, b = box(), box("2")
        self.assertEqual(flags(a, b), ["E6"])
        self.assertEqual(flags(b, a), ["E6"])

    def test_axis_aligned_iou_matches_analytic_value(self):
        self.assertAlmostEqual(checks._overlap_bev_iou(box(), box("2", x=11)), 0.6)

    def test_perpendicular_rectangles_have_iou_one_third(self):
        a, b = box(), box("2", yaw=math.pi / 2)
        self.assertAlmostEqual(checks._overlap_bev_iou(a, b), 1 / 3)
        self.assertEqual(flags(a, b), ["E6"])

    def test_half_turn_keeps_the_same_footprint(self):
        self.assertAlmostEqual(checks._overlap_bev_iou(box(), box("2", yaw=math.pi)), 1.0)

    def test_separated_boxes_are_not_flagged(self):
        self.assertEqual(flags(box(), box("2", x=30)), [])

    def test_touching_edges_have_zero_iou(self):
        a, b = box(), box("2", x=14)
        self.assertAlmostEqual(checks._overlap_bev_iou(a, b), 0.0)
        self.assertEqual(flags(a, b), [])

    def test_threshold_is_strict(self):
        a = box()
        for target in (0.299, 0.30, 0.301):
            with self.subTest(iou=target):
                shift = a["l"] * (1 - target) / (1 + target)
                self.assertEqual(flags(a, box("2", x=a["x"] + shift)),
                                 ["E6"] if target > 0.30 else [])

    def test_different_classes_can_still_be_duplicates(self):
        self.assertEqual(flags(box(), box("2", cls="Truck")), ["E6"])

    def test_disjoint_heights_do_not_flag_a_bridge_as_a_duplicate(self):
        self.assertEqual(flags(box(), box("2", z=3)), [])

    def test_other_frames_are_not_compared(self):
        self.assertEqual(flags(box(), box("2", frame="s01f01")), [])

    def test_cluster_emits_one_code_per_box(self):
        self.assertEqual(flags(box(), box("2"), box("3")), ["E6"])

    def test_wide_footprints_are_not_rejected_by_length_only_cutoff(self):
        a, b = box(l=2, w=20), box("2", l=2, w=20, y=10)
        self.assertAlmostEqual(checks._overlap_bev_iou(a, b), 1 / 3)
        self.assertEqual(flags(a, b), ["E6"])

    def test_script_eval_discovers_rule_and_uses_prefixed_snapshots(self):
        with tempfile.TemporaryDirectory(prefix="day24-overlap-") as temp:
            folder = Path(temp)
            lidar = folder / "vf" / "sequence_01" / "lidar"
            lidar.mkdir(parents=True)
            # Entirely invented points; no Data-VF or Gold is used.
            np.array([[10 + dx, dy, -0.9, 0] for dx in (-1, 0, 1)
                      for dy in (-0.4, 0.4)], dtype="<f4").tofile(lidar / "000000.bin")
            snaps = folder / "snapshots"
            snaps.mkdir()
            for stage, rows in (("T", [box(), box("2")]), ("K1", [box()])):
                with (snaps / f"r1_L1_{stage}.csv").open("w", encoding="utf-8", newline="") as out:
                    writer = csv.DictWriter(out, checks.FIELDS)
                    writer.writeheader()
                    for item in rows:
                        row = dict(item)
                        row["class"] = row.pop("cls")
                        row["occluded"] = int(row["occluded"])
                        writer.writerow(row)
            audit = folder / "audit.csv"
            audit.write_text("round,lat,frame,box_id,luot,ma_loi\n"
                             "1,L1,s01f00,1,2,E6\n1,L1,s01f00,2,2,E6\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-X", "utf8", ROOT / "scripts" / "script_eval.py",
                 ROOT / "ket-qua" / "checks.py", audit, "--snapshots", snaps,
                 "--data-vf", folder / "vf", "--round", "1"],
                cwd=folder, capture_output=True, text=True, encoding="utf-8", check=True,
            )
            report = json.loads(result.stdout)
            self.assertEqual(report["theo_luat"]["R_OVERLAP"],
                             {"co": 2, "khop": 2, "precision_toi_thieu": 1.0})
            self.assertEqual(report["snapshot_da_chay"], ["r1_L1_K1.csv", "r1_L1_T.csv"])


if __name__ == "__main__":
    unittest.main()
