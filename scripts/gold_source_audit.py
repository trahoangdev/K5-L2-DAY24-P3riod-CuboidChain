"""Inventory the supplied sensor archive; never infer Gold from sensor data.

No archive extraction, network access, snapshot edits or Gold evaluation occurs.
Only aggregate metadata and calibration schema/hashes are written to the report.
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile
import zlib


def audit_source(archive, data_root):
    data_root = Path(data_root).resolve()
    counts = Counter(); candidates = []; calibrations = []; matched = 0
    archive_paths = set()
    with zipfile.ZipFile(archive) as handle:
        for item in handle.infolist():
            if item.is_dir():
                continue
            parts = PurePosixPath(item.filename).parts
            if parts and parts[0] == 'Data-VF':
                parts = parts[1:]
            path = data_root.joinpath(*parts).resolve()
            if not parts or not path.is_relative_to(data_root):
                raise ValueError('Unsafe archive path')
            relative = path.relative_to(data_root).as_posix()
            if relative in archive_paths:
                raise ValueError('Duplicate archive member: ' + relative)
            archive_paths.add(relative)
            body = path.read_bytes()
            if len(body) != item.file_size or zlib.crc32(body) != item.CRC:
                raise ValueError('Extracted file differs from ZIP size/CRC: ' + relative)
            matched += 1; counts[path.suffix.lower()] += 1
            if path.suffix.lower() in {'.bin', '.jpg', '.jpeg', '.png'}:
                continue
            if path.name != 'calib.json':
                candidates.append(relative)
                continue
            data = json.loads(body.decode('utf-8-sig'))
            recognized = (isinstance(data, dict) and set(data) == {'meta_info', 'calib', 'note'}
                          and isinstance(data['meta_info'], dict)
                          and set(data['meta_info']) == {'weather','period','image_size','point_feature_num'}
                          and isinstance(data['note'], dict)
                          and set(data['note']) == {'cam_intrinsic','cam_to_velo','velo_to_cam','image_size'}
                          and isinstance(data['calib'], dict) and len(data['calib']) == 7
                          and all(isinstance(v, dict) and set(v) == {'cam_intrinsic','cam_to_velo','distortion'}
                                  for v in data['calib'].values()))
            if not recognized:
                candidates.append(relative)
            calibrations.append({'path': relative, 'sha256': hashlib.sha256(body).hexdigest(),
                                 'calibration_schema_only': recognized,
                                 'top_level_keys': sorted(data) if isinstance(data, dict) else None})
    extracted = {p.relative_to(data_root).as_posix() for p in data_root.rglob('*') if p.is_file()}
    extras = sorted(extracted - archive_paths)
    candidates.extend(extras)
    with Path(archive).open('rb') as stream:
        archive_hash = hashlib.file_digest(stream, 'sha256').hexdigest()
    return {'schema_version': 1, 'checked_at_utc': datetime.now(timezone.utc).isoformat(),
            'source_archive': Path(archive).name, 'archive_sha256': archive_hash,
            'archive_files': matched, 'file_extensions': dict(sorted(counts.items())),
            'extracted_size_crc_matches': matched, 'extra_extracted_files': extras,
            'calibration_files': calibrations,
            'unclassified_or_potential_annotation_files': sorted(candidates),
            'reference_annotations_found': None if candidates else False,
            'conclusion': ('Unclassified files require inspection before a conclusion.' if candidates else
                           'Supplied ZIP and matching extracted tree contain sensor data and calibration only; no independent cuboid reference annotations found.'),
            'scope': 'Archive contents and extracted tree only; does not claim no Coach reference exists elsewhere.',
            'gold_metrics_computable_from_this_source_alone': False,
            'limitation': 'Raw sensor observations, calibration, model predictions and team snapshots do not supply independent ground-truth cuboids. Manually creating another reference requires separate annotation and validation, and is not the Coach result table required by the submission.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', required=True, type=Path)
    parser.add_argument('--data-vf', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    report = audit_source(args.archive, args.data_vf)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f"Verified {report['archive_files']} files against ZIP size/CRC; "
          f"unclassified: {len(report['unclassified_or_potential_annotation_files'])}; "
          f"Gold metrics from this source alone: unavailable")


if __name__ == '__main__':
    main()
