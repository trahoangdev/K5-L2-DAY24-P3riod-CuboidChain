"""Invented audit fixtures verify missing-evidence and handoff handling."""

import csv
import importlib.util
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("long_status", ROOT / "scripts/long_audit_status.py")
status = importlib.util.module_from_spec(spec)
spec.loader.exec_module(status)

ASSIGNMENT = dict(lat="L3", T="Long", K1="Chung", K2="Tra",
                  frames="s04f43 s04f20 s03f36 s01f25 s02f48 s01f28")


class AuditStatusTest(unittest.TestCase):
    def test_missing_and_header_only_snapshots_are_not_completed_reviews(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "r0_L3.csv"
            missing = status.snapshot_status(path, ASSIGNMENT, 0, "r0")
            self.assertEqual(missing["status"], "missing")
            self.assertIsNone(missing["cuboids"])
            path.write_text(",".join(sorted(status.SNAPSHOT_FIELDS)) + "\n", encoding="utf-8")
            empty = status.snapshot_status(path, ASSIGNMENT, 0, "r0")
            self.assertEqual(empty["status"], "empty_unverified")
            self.assertEqual(len(empty["frames_without_boxes"].split()), 6)

    def test_valid_snapshot_counts_boxes_but_does_not_claim_six_frames_checked(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "r0_L3.csv"
            path.write_text("frame,id,class,x,y,z,l,w,h,yaw,occluded\n"
                            "s04f43,7,Car,10,0,1,4,2,2,0,0\n", encoding="utf-8")
            row = status.snapshot_status(path, ASSIGNMENT, 0, "r0")
            self.assertEqual(row["status"], "valid_structure")
            self.assertEqual(row["cuboids"], 1)
            self.assertEqual(len(row["frames_without_boxes"].split()), 5)
            self.assertEqual(len(row["sha256"]), 64)
            with path.open("a", encoding="utf-8") as out:
                out.write("s04f43,7,Car,10,0,1,4,2,2,0,0\n")
            self.assertEqual(status.snapshot_status(path, ASSIGNMENT, 0, "r0")["status"], "invalid")

    def test_empty_audit_has_undefined_completeness(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "audit.csv"
            path.write_bytes((ROOT / "templates/audit_log_r1.csv").read_bytes())
            result = status.audit_status(path, {"L3": ASSIGNMENT}, 1)
            self.assertEqual(result["status"], "empty_unverified")
            self.assertIsNone(result["completeness"])
            self.assertIsNone(result["meets_90_percent"])

    def test_roles_and_missing_object_exception(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "audit.csv"
            fields = (ROOT / "templates/audit_log_r1.csv").read_text().strip().split(",")
            row = dict(round="1", lat="L3", frame="s04f43", box_id="", **{"class": "Car"},
                       tac_gia="Long", nguoi_kiem="Chung", luot="2", ma_loi="E5",
                       muc="nang", da_sua="khong", nguon_loi="T", ghi_chu="synthetic: x=10,y=0")

            def save():
                with path.open("w", encoding="utf-8", newline="") as out:
                    writer = csv.DictWriter(out, fields)
                    writer.writeheader()
                    writer.writerow(row)

            save()
            self.assertEqual(status.audit_status(path, {"L3": ASSIGNMENT}, 1)["status"], "recorded_unverified")
            row["ma_loi"] = "E1"
            save()
            self.assertEqual(status.audit_status(path, {"L3": ASSIGNMENT}, 1)["status"], "invalid")
            row.update(box_id="7", nguoi_kiem="Tra")
            save()
            self.assertEqual(status.audit_status(path, {"L3": ASSIGNMENT}, 1)["status"], "invalid")

    def test_full_inventory_uses_swapped_round_two_reviewers(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder)
            for name in ("schedule.csv", "schedule_r2.csv"):
                (out / name).write_bytes((ROOT / "ket-qua" / name).read_bytes())
            inventory, summary = status.build_status(out)
            self.assertEqual(len(inventory), 28)
            self.assertEqual(summary["present_snapshots"], 0)
            self.assertEqual(next(r["member"] for r in inventory if r["file"] == "r1_L3_K1.csv"), "Chung")
            self.assertEqual(next(r["member"] for r in inventory if r["file"] == "r2_L3_K1.csv"), "Tra")


if __name__ == "__main__":
    unittest.main()
