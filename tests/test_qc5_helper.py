"""Tests for scripts/qc5_helper.py stratified sampling and QC 5 decision logic."""

import csv
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("qc5_helper", ROOT / "scripts" / "qc5_helper.py")
qc5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qc5)


def make_base_decision(**overrides):
    data = {
        "lotFrames": 24,
        "scope": "yes",
        "boxes": 60,
        "severeBoxes": 0,
        "majorBoxes": 3,
        "minorBoxes": 2,
        "pendingBoxes": 0,
        "minPart": 12,
        "traps": 6,
        "coverage": "yes",
        "planned": 4,
        "scanned": 4,
        "e5Frames": 0,
        "severeE5": 0,
        "majorE5": 0,
        "pendingE5": 0,
        "frameCoverage": "yes",
        "logs": "yes",
    }
    data.update(overrides)
    return data


class Qc5HelperTest(unittest.TestCase):
    def test_decide_release_at_exact_5_percent_major(self):
        status, _ = qc5.decide_qc5(make_base_decision(boxes=60, majorBoxes=3))
        self.assertEqual(status, "Release")

    def test_decide_rework_above_5_percent_major(self):
        status, _ = qc5.decide_qc5(make_base_decision(boxes=60, majorBoxes=4))
        self.assertEqual(status, "Rework")

    def test_decide_rework_on_single_severe_e5_even_if_boxes_clean(self):
        status, _ = qc5.decide_qc5(make_base_decision(
            majorBoxes=0, minorBoxes=0, severeE5=1, e5Frames=1,
        ))
        self.assertEqual(status, "Rework")

    def test_decide_hold_on_pending_or_under_quota(self):
        self.assertEqual(qc5.decide_qc5(make_base_decision(pendingBoxes=1))[0], "Hold")
        self.assertEqual(qc5.decide_qc5(make_base_decision(boxes=59, minPart=10))[0], "Hold")
        self.assertEqual(qc5.decide_qc5(make_base_decision(traps=5))[0], "Hold")
        self.assertEqual(qc5.decide_qc5(make_base_decision(scanned=3))[0], "Hold")
        self.assertEqual(qc5.decide_qc5(make_base_decision(scope="no"))[0], "Hold")

    def test_stratified_sample_meets_all_quotas_end_to_end(self):
        with tempfile.TemporaryDirectory(prefix="day24-qc5-") as temp:
            folder = Path(temp)
            snaps = folder / "snapshots"
            snaps.mkdir()
            schedule = folder / "schedule_r2.csv"
            parts = [
                ("L1", ["s01f00", "s01f01", "s01f02", "s01f03", "s01f04", "s01f05"]),
                ("L2", ["s02f00", "s02f01", "s02f02", "s02f03", "s02f04", "s02f05"]),
                ("L3", ["s03f00", "s03f01", "s03f02", "s03f03", "s03f04", "s03f05"]),
                ("L4", ["s04f00", "s04f01", "s04f02", "s04f03", "s04f04", "s04f05"]),
            ]
            with schedule.open("w", encoding="utf-8", newline="") as handle:
                w = csv.writer(handle)
                w.writerow(["lat", "frames", "T", "K1", "K2"])
                for idx, (lat, frames) in enumerate(parts):
                    w.writerow([lat, " ".join(frames), f"M{idx+1}", f"M{(idx+1)%4+1}", f"M{(idx+2)%4+1}"])

            box_id = 1
            for p_idx, (lat, frames) in enumerate(parts):
                with (snaps / f"r2_{lat}_K2.csv").open("w", encoding="utf-8", newline="") as handle:
                    w = csv.writer(handle)
                    w.writerow("frame,id,class,x,y,z,l,w,h,yaw,occluded".split(","))
                    for f_idx, frame in enumerate(frames):
                        # Make frame 0 sparse (1 box) and other frames dense (5 boxes)
                        count = 1 if f_idx == 0 else 5
                        for k in range(count):
                            cls = "Truck" if (p_idx == 3 and f_idx == 1 and k == 0) else "Car"
                            x = 38.0 if (p_idx == 2 and f_idx == 2 and k == 0) else 15.0 + k
                            w.writerow([frame, box_id, cls, x, 0.0, -0.9, 4.5, 1.9, 1.5, 0.0, 0])
                            box_id += 1

            qc5_csv = folder / "qc5.csv"
            frames_csv = folder / "qc5-frames.csv"
            res = subprocess.run(
                [
                    sys.executable, "-X", "utf8", str(ROOT / "scripts" / "qc5_helper.py"),
                    "sample", "--snapshots", str(snaps), "--schedule", str(schedule),
                    "--trap-frames", "s01f01,s02f01", "--qc5-out", str(qc5_csv),
                    "--frames-out", str(frames_csv), "--seed", "202624",
                ],
                capture_output=True, text=True, encoding="utf-8", check=True,
            )
            summary = json.loads(res.stdout)
            self.assertEqual(summary["sampled_boxes"], 60)
            self.assertGreaterEqual(summary["min_part"], 10)
            self.assertGreaterEqual(summary["trap_boxes"], 6)
            self.assertGreaterEqual(summary["truck_bus_sampled"], 1)
            self.assertGreaterEqual(summary["far_30_50m_sampled"], 1)
            # Sparse frame 0 of each part must be prioritized in scan plan.
            self.assertEqual([r["frame"] for r in summary["planned_scan_frames"]],
                             ["s01f00", "s02f00", "s03f00", "s04f00"])


if __name__ == "__main__":
    unittest.main()
