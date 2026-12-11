import copy
import json
from pathlib import Path
import tempfile
import unittest

from scripts.audit_corrections import apply_corrections, canonical_bytes, row_digest
from scripts.qc5_helper import bundle_sha256


class AuditCorrectionsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "corrections.json"
        self.row = {"round": "1", "frame": "s01f00", "id": "3", "ma_loi": "E2"}
        self.entry = {"correction_id": "FIX-01", "original_row": self.row,
                      "original_row_sha256": row_digest(self.row),
                      "classification": "refinement", "reason": "0.24 m <= 0.30 m"}

    def write(self, entries):
        self.path.write_text(json.dumps({"entries": entries}), encoding="utf-8")

    def test_excludes_only_exact_documented_row_and_keeps_original(self):
        rows = [self.row, dict(self.row, id="4")]
        before = copy.deepcopy(rows)
        self.write([self.entry])
        kept, excluded = apply_corrections(rows, self.path, 1)
        self.assertEqual(kept, [rows[1]])
        self.assertEqual(excluded, [self.entry])
        self.assertEqual(rows, before)

    def test_changed_source_aborts_instead_of_silently_dropping_rows(self):
        self.write([self.entry])
        with self.assertRaises(ValueError):
            apply_corrections([dict(self.row, id="different")], self.path, 1)

    def test_duplicate_correction_and_tampered_digest_abort(self):
        self.write([self.entry, self.entry])
        with self.assertRaises(ValueError):
            apply_corrections([self.row], self.path, 1)
        self.write([dict(self.entry, original_row_sha256="wrong")])
        with self.assertRaises(ValueError):
            apply_corrections([self.row], self.path, 1)

    def test_other_round_cannot_remove_a_row(self):
        self.write([self.entry])
        kept, excluded = apply_corrections([self.row], self.path, 2)
        self.assertEqual(kept, [self.row])
        self.assertEqual(excluded, [])

    def test_reclassification_keeps_original_identity_and_explicit_replacement(self):
        original = dict(self.row, muc='chinh', ghi_chu='original measurement')
        replacement = dict(original, ma_loi='E3', ghi_chu='height error exceeds 15%')
        entry = dict(self.entry, original_row=original, original_row_sha256=row_digest(original),
                     classification='reclassified', replacement_row=replacement)
        self.write([entry])
        kept, applied = apply_corrections([original], self.path, 1)
        self.assertEqual(kept, [replacement])
        self.assertEqual(original['ma_loi'], 'E2')
        self.assertEqual(applied[0]['original_row']['ma_loi'], 'E2')

    def test_reclassification_cannot_reassign_object_or_author(self):
        original = dict(self.row, muc='chinh', ghi_chu='original')
        entry = dict(self.entry, original_row=original, original_row_sha256=row_digest(original),
                     classification='reclassified', replacement_row=dict(original, id='another-object'))
        self.write([entry])
        with self.assertRaises(ValueError):
            apply_corrections([original], self.path, 1)

    def test_bundle_hash_matches_across_bom_crlf_and_lf(self):
        a = Path(self.temp.name) / "windows" / "r2_L1_K2.csv"
        b = Path(self.temp.name) / "git" / a.name
        a.parent.mkdir(); b.parent.mkdir()
        a.write_bytes(b"\xef\xbb\xbfframe,id\r\ns01f00,1\r\n")
        b.write_bytes(b"frame,id\ns01f00,1\n")
        self.assertEqual(bundle_sha256([a]), bundle_sha256([b]))
        self.assertEqual(canonical_bytes(a.read_bytes()), b.read_bytes())


if __name__ == "__main__":
    unittest.main()
