"""Merge round-2 reviewer logs without silently losing an existing audit row."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.audit_corrections import apply_corrections, canonical_bytes
OUT = ROOT / 'ket-qua'
SUPPORT = ROOT / 'local/submission_support'
FIELDS = 'round,lat,frame,box_id,class,tac_gia,nguoi_kiem,luot,ma_loi,muc,da_sua,nguon_loi,ghi_chu,co_bi_script_co'.split(',')
PATTERN = re.compile(r'audit_log_r2_(L[1-4])_(K[12])_(Tra|Anh|Long|Chung)\.csv$')


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            raise ValueError(f'{path.name}: sai header')
        return list(reader)


def main():
    with (OUT / 'schedule_r2.csv').open(encoding='utf-8-sig', newline='') as handle:
        schedule = {row['lat']: row for row in csv.DictReader(handle)}
    collected, manifest, seen_passes, seen_errors = [], [], set(), set()
    sources = sorted(p for p in SUPPORT.glob('audit_log_r2_L*.csv') if PATTERN.fullmatch(p.name))
    if not sources:
        raise ValueError('Không có log thành viên Vòng 2')
    for path in sources:
        lat, role, reviewer = PATTERN.fullmatch(path.name).groups()
        if (lat, role) in seen_passes or schedule[lat][role] != reviewer:
            raise ValueError(f'{path.name}: trùng lượt hoặc sai lịch Vòng 2')
        seen_passes.add((lat, role))
        rows = read(path)
        for line, row in enumerate(rows, 2):
            expected = dict(round='2', lat=lat, tac_gia=schedule[lat]['T'],
                            nguoi_kiem=reviewer, luot='2' if role == 'K1' else '3')
            if (any(row[k] != v for k, v in expected.items())
                    or row['frame'] not in schedule[lat]['frames'].split()
                    or row['ma_loi'] not in {f'E{i}' for i in range(1, 9)}
                    or row['muc'] not in {'nang', 'chinh', 'nhe'}
                    or row['da_sua'] not in {'co', 'khong'}
                    or row['nguon_loi'] not in ({'T', 'PL'} if role == 'K1' else {'T', 'PL', 'K1'})
                    or row['co_bi_script_co'] not in {'co', 'khong'}
                    or not row['ghi_chu'].strip()
                    or (not row['box_id'] and row['ma_loi'] != 'E5')):
                raise ValueError(f'{path.name}:{line}: nội dung sai lịch/mẫu')
            key = (lat, role, row['frame'], row['box_id'], row['ma_loi'],
                   row['ghi_chu'] if not row['box_id'] else '')
            if key in seen_errors:
                raise ValueError(f'{path.name}:{line}: lỗi trùng')
            seen_errors.add(key)
        manifest.append(dict(file=path.name, rows=len(rows),
                             sha256=hashlib.sha256(canonical_bytes(path.read_bytes())).hexdigest()))
        collected.extend(rows)
    target = OUT / 'audit_log_r2.csv'
    old = read(target) if target.exists() else []
    source_rows = len(collected)
    raw_collected = list(collected)
    collected, applied = apply_corrections(collected, SUPPORT / 'audit_corrections.json', 2)
    if any(row not in raw_collected and row not in collected for row in old):
        raise ValueError('audit_log_r2.csv có dòng riêng chưa nằm trong nguồn hoặc sổ hiệu chỉnh; dừng để tránh mất dữ liệu')
    with target.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, FIELDS, lineterminator='\n')
        writer.writeheader()
        writer.writerows(collected)
    (SUPPORT / 'audit_merge_r2.json').write_text(json.dumps(dict(
        rows=len(collected), source_rows=source_rows, sources=manifest,
        sha256_scheme='utf8-lf',
        excluded_corrections=[entry['correction_id'] for entry in applied if entry['classification']!='reclassified'],
        reclassified_corrections=[entry['correction_id'] for entry in applied if entry['classification']=='reclassified'],
        missing_passes=[f'{lat}_{role}' for lat in sorted(schedule) for role in ('K1', 'K2')
                        if (lat, role) not in seen_passes],
        note='Log nguồn giữ nguyên. Hiệu chỉnh từng dòng nằm trong audit_corrections.json; chỉ audit đã đối soát được dùng tính số đo.'
    ), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Merged {len(collected)} rows from {len(sources)} logs; {8-len(sources)} passes missing')


if __name__ == '__main__':
    try:
        main()
    except ValueError as exc:
        sys.exit(str(exc))
