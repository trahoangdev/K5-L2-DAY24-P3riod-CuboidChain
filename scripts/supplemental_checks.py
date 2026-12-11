"""Collect post-session numeric evidence; sensor data and comparison images stay local.

This does not certify that T1/T2 happened before labeling and never edits a
snapshot. pp_compare is the actual Day14 CLI, with the group's final CSV as a
student reference, not Coach Gold.
"""

import argparse
from collections import Counter
import csv
from datetime import datetime, timezone, timedelta
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import zlib

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.audit_corrections import canonical_bytes

SOURCE_VERTICAL = {
    'FIX-01': (-1.47, 1.76), 'FIX-03': (-1.815, 1.35),
    'FIX-05': (-1.92, -0.60), 'FIX-08': (-1.35, 0.46),
    'FIX-09': (-1.84, -0.16), 'FIX-10': (-2.08, -0.32),
    'FIX-11': (-1.73, -0.12), 'FIX-13': (-1.19, 0.39),
}


def read_rows(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def canonical_sha(path):
    return hashlib.sha256(canonical_bytes(path.read_bytes())).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-vf', required=True, type=Path)
    parser.add_argument('--day14', required=True, type=Path)
    parser.add_argument('--pp-python', required=True, type=Path)
    parser.add_argument('--config-dir', type=Path, default=ROOT / 'local/final_completion')
    args = parser.parse_args()
    out = ROOT / 'ket-qua'
    support = ROOT / 'local/submission_support'
    support.mkdir(parents=True, exist_ok=True)
    local = ROOT / 'local/final_completion'
    local.mkdir(exist_ok=True)
    spec = importlib.util.spec_from_file_location('supplemental_checks_rules', out / 'checks.py')
    checks = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checks)
    manifest = {r['frame']: r for r in read_rows(support / 'frame_manifest.csv')}
    cloud_cache = {}

    def cloud(frame):
        if frame not in cloud_cache:
            m = manifest[frame]
            path = args.data_vf / m['sequence'] / 'lidar' / m['bin_file']
            raw = path.read_bytes()
            if len(raw) != int(m['bin_size']) or f'{zlib.crc32(raw):08x}' != m['bin_crc32']:
                raise ValueError('BIN không khớp manifest: ' + frame)
            cloud_cache[frame] = checks.load_points(args.data_vf, frame)
        return cloud_cache[frame]

    entries = json.loads((support / 'audit_corrections.json').read_text(encoding='utf-8'))['entries']
    measured = []
    for entry in entries:
        if entry['correction_id'] not in SOURCE_VERTICAL:
            continue
        r = entry['original_row']
        roles = ('T', 'K1') if r['luot'] == '2' else ('K1', 'K2')
        paths = [out / f"snapshots/r{r['round']}_{r['lat']}_{role}.csv" for role in roles]
        boxes = [next(b for b in read_rows(p) if b['frame'] == r['frame'] and b['id'] == r['box_id']) for p in paths]
        before, after = ({**b, **{k: float(b[k]) for k in ['x', 'y', 'z', 'l', 'w', 'h', 'yaw']}, 'cls': b['class']} for b in boxes)
        pts = cloud(r['frame'])
        ctx = checks.Context(pts, [before])
        u, v = ctx.footprint(before)
        footprint = pts[(u <= before['l']/2) & (v <= before['w']/2)]
        g, top = SOURCE_VERTICAL[entry['correction_id']]
        reference_h = top - g
        measured.append({
            'correction_id': entry['correction_id'], 'round': r['round'], 'lat': r['lat'],
            'frame': r['frame'], 'box_id': r['box_id'], 'original_error_code': r['ma_loi'],
            'source_file': entry['source_file'], 'before_snapshot': paths[0].name, 'after_snapshot': paths[1].name,
            'before_sha256_utf8_lf': canonical_sha(paths[0]), 'after_sha256_utf8_lf': canonical_sha(paths[1]),
            'h_before_m': before['h'], 'h_after_m': after['h'],
            'max_dimension_change_pct': 100*max(abs(before[k]-after[k])/after[k] for k in ['l','w','h']),
            'source_ground_m': g, 'source_top_m': top, 'source_reference_height_m': reference_h,
            'height_error_vs_source_pct': 100*abs(before['h']-reference_h)/reference_h,
            'bottom_error_vs_source_m': abs(before['z']-before['h']/2-g),
            'points_in_before': len(ctx.points_in_box(before)), 'points_in_after': len(ctx.points_in_box(after)),
            'footprint_points': len(footprint),
            'footprint_z98_m': float(np.percentile(footprint[:,2],98)) if len(footprint) else None,
            'size_rule_on_before': ','.join(checks.rule_size(before, ctx)) or 'none',
            'proposed_v0_disposition': (entry['classification']+'; group self-decision recorded in audit_corrections.json') if entry['classification']!='pending_classification' else ('E3 candidate; E2 below threshold' if entry['correction_id']=='FIX-05' else 'refinement candidate; source height error <=15%'),
            'limitation': 'Source ground/top are measurements quoted by original reviewer, not independently validated Gold. Raw point percentiles may include occluders/ground. Group classification is recorded separately; these are arithmetic checks, not independent Gold.',
        })
    path = support / 'audit_review_measurements.csv'
    with path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, measured[0].keys(), lineterminator='\n')
        writer.writeheader(); writer.writerows(measured)

    scope = []
    for prefix in ['r0', 'r1', 'r2']:
        rr = [r for i in range(1,5) for r in read_rows(out/'snapshots'/(f'r0_L{i}.csv' if prefix=='r0' else f'{prefix}_L{i}_K2.csv'))]
        scope.append({'stage': prefix, 'all_boxes': len(rr),
                      'boxes_le30m': sum(float(r['x'])**2+float(r['y'])**2<=900 for r in rr),
                      'boxes_le50m': sum(float(r['x'])**2+float(r['y'])**2<=2500 for r in rr),
                      'classes_all_ranges': dict(Counter(r['class'] for r in rr))})
    trials = []
    for frame in ['s02f39', 's05f12']:
        final = [r for r in read_rows(out/'snapshots/r2_L1_K2.csv') if r['frame']==frame]
        initial = [r for r in read_rows(out/'snapshots/r0_L1.csv') if r['frame']==frame]
        loaded = checks.load_snapshot(out/'snapshots/r2_L1_K2.csv')[frame]
        ctx = checks.Context(cloud(frame), loaded)
        flags = Counter()
        for b in loaded:
            for name, func in vars(checks).items():
                if name.startswith('rule_') and callable(func):
                    flags.update('R_'+name[5:].upper() for _ in func(b,ctx))
        seq = args.data_vf / manifest[frame]['sequence']
        stamp = Path(manifest[frame]['bin_file']).stem
        cameras = list((seq/'cameras').glob('*/'+stamp+'.jpg'))
        trials.append({'frame':frame, 'r0_boxes':len(initial), 'r2_final_boxes':len(final), 'cameras_available':len(cameras), 'flags_on_final':dict(flags),
                       'status':'post_session_machine_and_visual_recheck; not evidence of historical team T1'})

    # Compare the two unique team configs. Three members' JSONs are semantically identical.
    configs = {name: json.loads((args.config_dir/f'config_{name}.json').read_text(encoding='utf-8-sig')) for name in ['Tra','Anh','Long','Chung']}
    if not configs['Tra']==configs['Anh']==configs['Chung']:
        raise ValueError('Cần chạy pp_compare cho tất cả cấu hình khác nhau, không được bỏ qua')
    if {k for k in configs['Anh'] if configs['Anh'][k]!=configs['Long'][k]} != {'min_points'}:
        raise ValueError('Cấu hình Long đã đổi; kiểm lại nguồn trước khi đối chiếu')
    frame = read_rows(out/'schedule.csv')[0]['frames'].split()[0]
    refs=[]
    for r in read_rows(out/'snapshots/r2_L1_K2.csv'):
        if r['frame']==frame:
            refs.append(dict(label=r['class'],x=float(r['x']),y=float(r['y']),z=float(r['z']),length=float(r['l']),width=float(r['w']),height=float(r['h']),yaw=float(r['yaw'])))
    (local/'frames_one.txt').write_text(frame+'\n',encoding='utf-8')
    (local/'ref_one.json').write_text(json.dumps({'meta':{'reference':'student r2_L1_K2; NOT Coach Gold'},'frames':{frame:refs}}),encoding='utf-8')
    command=[str(args.pp_python),str(args.day14/'scripts/pp_compare.py'),'--data',str(args.data_vf),'--frames',str(local/'frames_one.txt'),
             '--gt',str(local/'ref_one.json'),'--base',str(args.config_dir/'config_Anh.json'),'--tuned',str(args.config_dir/'config_Long.json'),'--out',str(local/'pp_compare')]
    result=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',check=True)
    (local/'pp_compare_stdout.txt').write_text(result.stdout,encoding='utf-8')
    match=re.search(r'^'+re.escape(frame)+r'\s+([\d.]+)\s+([\d.]+)\s*$',result.stdout,re.M)
    if not match:
        raise ValueError('Không đọc được kết quả pp_compare')
    common_cost,long_cost=map(float,match.groups())
    sources=json.loads((args.config_dir/'config_sources.json').read_text(encoding='utf-8'))
    comparison={'frame':frame, 'selection':'first frame of L1 schedule; chosen before observing costs',
                'reference':'8 boxes from locked r2_L1_K2 student labels, NOT Coach Gold',
                'tool':'actual scripts/pp_compare.py from Day14; its Day14 correction-cost definition',
                'cost_by_member':{'Tra':common_cost,'Anh':common_cost,'Long':long_cost,'Chung':common_cost},
                'semantic_config_hash':{name:hashlib.sha256(json.dumps(cfg,sort_keys=True).encode()).hexdigest() for name,cfg in configs.items()},
                'config_sources':sources,'common_config_is_minimum_on_this_frame':common_cost<=long_cost,
                'limitation':'post-session 1-frame comparison only; does not prove historical T2 timing or whole-lot superiority; does not change config or r0'}
    summary={'schema_version':1,'checked_at':datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=7))).isoformat(),
             'scope':'post-session evidence; no snapshot edits and no backdated T1/T2 claim',
             'audit_cases_measured':len(measured),'audit_unresolved_cases':sum(e['classification']=='pending_classification' for e in entries),'two_frame_recheck':trials,'config_comparison':comparison,
             'snapshot_scope_counts':scope,'labeling_review_minutes':None,'boxes_per_hour':None,
             'throughput_note':'No reliable actual total labeling/review minutes for both rounds. Do not infer active time from commit timestamps.'}
    (support/'supplemental_checks.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'pending_measured':len(measured),'pp_compare_costs':comparison['cost_by_member'],'scopes':scope},ensure_ascii=False))


if __name__=='__main__':
    main()
