"""Prevent an incomplete/corrupt source inventory from being called no Gold."""
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from scripts.gold_source_audit import audit_source


class GoldSourceAuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.data = self.root / 'data'
        self.data.mkdir()
        self.archive = self.root / 'data.zip'
        self.files = {'sequence_01/lidar/a.bin': b'point-data',
                      'sequence_01/cameras/cam01/a.jpg': b'image-data'}

    def write_source(self):
        with zipfile.ZipFile(self.archive, 'w') as z:
            for name, body in self.files.items():
                z.writestr('Data-VF/' + name, body)
                p = self.data / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(body)

    def test_sensor_only_inventory(self):
        self.write_source()
        result = audit_source(self.archive, self.data)
        self.assertEqual(result['extracted_size_crc_matches'], 2)
        self.assertIs(result['reference_annotations_found'], False)
        self.assertFalse(result['gold_metrics_computable_from_this_source_alone'])

    def test_corrupt_extraction_rejected(self):
        self.write_source()
        (self.data / 'sequence_01/lidar/a.bin').write_bytes(b'wrong-data')
        with self.assertRaisesRegex(ValueError, 'size/CRC'):
            audit_source(self.archive, self.data)

    def test_annotation_inside_archive_requires_inspection(self):
        self.files['labels.json'] = b'{"objects": []}'
        self.write_source()
        result = audit_source(self.archive, self.data)
        self.assertIsNone(result['reference_annotations_found'])
        self.assertIn('labels.json', result['unclassified_or_potential_annotation_files'])

    def test_unarchived_reference_not_silently_ignored(self):
        self.write_source()
        (self.data / 'reference.csv').write_text('frame,id', encoding='utf-8')
        result = audit_source(self.archive, self.data)
        self.assertEqual(result['extra_extracted_files'], ['reference.csv'])
        self.assertIsNone(result['reference_annotations_found'])

    def test_annotation_disguised_as_calibration_requires_inspection(self):
        self.files['sequence_01/calib.json'] = json.dumps({'meta_info': {}, 'calib': {}, 'note': {}, 'cuboids': []}).encode()
        self.write_source()
        result = audit_source(self.archive, self.data)
        self.assertFalse(result['calibration_files'][0]['calibration_schema_only'])
        self.assertIsNone(result['reference_annotations_found'])


if __name__ == '__main__':
    unittest.main()
