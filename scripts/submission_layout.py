"""Keep the published submission restricted to the required 18 + 28 files."""
import csv
import io
import json
from pathlib import Path
import re

REQUIRED = frozenset("TEAM.md session.md schedule.csv guideline_v0.md audit_log_r1.csv schedule_r2.csv guideline_v1.md audit_log_r2.csv qc5.csv qc5-frames.csv decision.md checks.py script_report.md member_report_v0.md member_report_v1.md cr_form.csv gold_report.md present.pdf".split())
SNAPSHOTS = frozenset([f'r0_L{i}.csv' for i in range(1, 5)] +
                     [f'r{r}_L{i}_{role}.csv' for r in (1, 2) for i in range(1, 5) for role in ('T', 'K1', 'K2')])


def assert_layout(out):
    expected = REQUIRED | {'snapshots/' + n for n in SNAPSHOTS}
    actual = {p.relative_to(out).as_posix() for p in out.rglob('*') if p.is_file()}
    if actual != expected:
        raise ValueError(f'Submission layout differs: missing={sorted(expected-actual)}, extra={sorted(actual-expected)}')


def grid(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join('---' for _ in headers) + ' |'] +
                     ['| ' + ' | '.join(str(v).replace('|', '/') for v in row) + ' |' for row in rows])


def compact_report(name, text, support):
    text = text.replace('có nguyên văn nguồn và replacement_row trong audit_corrections.json',
                        'có bảng đối soát tại member_report_v0.md')
    text = text.replace('Log thô được giữ ở script_eval_r1_raw.json (32/88 recall, 32/130 precision) và script_eval_r2_raw.json (0/7, 0/86).',
                        'Trước đối soát, R1 có recall 32/88 và precision 32/130; R2 có recall 0/7 và precision 0/86. Nhật ký nguồn giữ riêng trong local/, không thuộc bộ nộp.')
    text = text.replace('Luật mới có minh họa trong rule_overlap_report.md, rule_heading_pca_report.md, rule_center_offset_report.md;',
                        'Ví dụ luật mới và cổng QC được ghi ngay bên dưới;')
    text = text.replace('Xem decision.md, group_decisions.md và self_checks.md.', 'Xem decision.md và session.md.')
    text = text.replace('Chi tiết input/decision trong qc5_summary.json;', 'Đầu vào có trong qc5.csv và qc5-frames.csv;')
    text = text.replace(' (snapshot_lock.json)', ' (khóa ghi tại decision.md)')
    inventory = json.loads((support/'source_inventory.json').read_text(encoding='utf-8'))
    text = text.replace('SHA256 ZIP, hash/schema calibration và kết quả nằm trong [source_inventory.json](source_inventory.json).',
                        'SHA256 ZIP: `' + inventory['archive_sha256'] + '`. Metadata kiểm nguồn lưu riêng trong local/, không thuộc bộ nộp.')
    text = text.replace('--out ket-qua/source_inventory.json', '--out local/submission_support/source_inventory.json')
    if name == 'member_report_v0.md':
        entries = json.loads((support/'audit_corrections.json').read_text(encoding='utf-8'))['entries']
        rows = []
        for e in entries:
            r = e['original_row']
            rows.append([e['correction_id'],r['round'],r['lat'],r['frame']+'/#'+r['box_id'],r['ma_loi'],
                         'E3 thay E2' if e['classification']=='reclassified' else 'Tinh chỉnh',e['reason']])
        text += '\n\n## Đối soát audit trước nộp\n\n'
        text += 'E2 chính phải >0,30 m; E3 chính phải sai chiều >15% hoặc ngoài dải lớp. Log nguồn 104/7 dòng được lưu riêng trong local/; audit nộp 98/1 dòng đã áp dụng bảng dưới. Không sửa snapshot, không hạ ngưỡng hồi tố. Phân xử do nhóm tự chốt theo hướng dẫn Labcoach được người nộp truyền đạt.\n\n'
        text += grid(['Mã','Vòng','Phần','Frame/ID','Mã ghi ban đầu','Kết luận','Căn cứ'],rows)
        measurements = list(csv.DictReader(io.StringIO((support/'audit_review_measurements.csv').read_text(encoding='utf-8-sig'))))
        text += '\n\nSố đo tám ca biên từ ghi chú người kiểm (không phải Gold độc lập):\n\n'
        text += grid(['Mã','h trước→sau (m)','Nền / nóc nguồn (m)','Sai h so nguồn','Lệch đáy (m)'],
                     [[r['correction_id'],f"{float(r['h_before_m']):.4f}→{float(r['h_after_m']):.4f}",
                       r['source_ground_m']+' / '+r['source_top_m'],f"{float(r['height_error_vs_source_pct']):.2f}%",
                       f"{float(r['bottom_error_vs_source_m']):.4f}"] for r in measurements])
    if name == 'script_report.md':
        text = text.replace('Tái lập: chạy merge_audit_r1/r2.py, audit_report.py, script_eval.py với --round/--schedule đúng vòng và --data-vf trỏ dữ liệu local; sau đó submission_report.py và build_present.py --out ket-qua/present.pdf.',
                            'Chạy lại evaluator trên audit nộp và snapshot T/K1 theo đúng --round/--schedule, với --data-vf trỏ dữ liệu local; --out và --flags-out đặt dưới local/submission_support/. Công cụ dựng báo cáo/PDF dùng metadata lưu riêng tại local/submission_support/, không tạo tệp bổ trợ trong ket-qua/.')
        text += '\n\n## Minh họa luật mới và cách kiểm phần AI hỗ trợ\n\n'
        text += grid(['Luật','Ca tự tạo / dữ liệu','Kết quả và giới hạn'],[
            ['R_OVERLAP','Hai hộp 4×2 m cùng tâm, yaw lệch 90°: IoU=1/3','Cờ E6 vì >0,30; đúng ngưỡng 0,30 không cờ. Khác tầng hoặc frame không cờ. Ca tự tạo, không tính precision thật.'],
            ['R_HEADING_PCA','Cụm điểm kéo dài, ≥15 điểm; góc trục >30°; l/w≥1,6','Cờ E1; yaw+180° cùng trục nên không bắt ngược đầu. Ca covariance đẳng hướng bỏ qua; đối chiếu camera trước sửa.'],
            ['R_CENTER_OFFSET','Cụm ≥12 điểm trên nền dịch ngang 0,45 m','Cờ E7 khi lệch hiệu dụng >0,35 m; cụm một mặt gần cảm biến dùng near-gap. Biên 0,350 không cờ, 0,351 có cờ.'],
            ['R_GROUND_GHOST','Ca nháp s02f02/#7574 có cụm điểm sát nền','Chỉ cờ nghi hộp ma; cần camera xác minh, không tự xóa và không trộn bản nháp vào số đo T/K1.']])
        text += '\n\nAI hỗ trợ viết luật được kiểm bằng các ca hình học tự tạo, biên ngưỡng và tích hợp evaluator trong tests/test_overlap.py, test_heading_pca.py, test_center_offset.py. Đã đối chiếu dữ liệu VF/camera trước giữ hoặc sửa cờ; 83 kiểm thử repo gần nhất đạt. Ca tự tạo chỉ kiểm code, không chứng minh chất lượng nhãn.\n\n## Cổng QC vòng 2\n\n'
        text += grid(['Phần v1','Hộp tổng / ≤50 m','Cờ bản cuối','Căn cứ giữ cờ'],[
            ['L1','75 / 75','10: PCA 5, tâm 5','s02f02/#7563; s05f12/#7615,#7634 và các ca chỉ quét một mặt/che khuất; đã đối chiếu camera.'],
            ['L2','67 / 66','7: đáy 1, PCA 2, tâm 4','#9212 nền heuristic trúng bụi; #9216,#9248 chỉ thấy một mặt; #9233,#9242,#9254 che khuất. #9247 đã sửa E3 ở K1.'],
            ['L3','83 / 83','13: đáy 2, PCA 2, tâm 9','s04f20/#7587,#7590 nền heuristic không trùng nền tại xe; PCA #7565,#7567 chỉ quét một mặt; K1 tinh chỉnh biên dọc theo số đo, K2 kiểm lại.'],
            ['L4','86 / 84','13','s05f46/#52019 nền heuristic -1,44 m do bồn hoa; mặt đường nguồn -1,88 m và đáy -1,79 m. Các cờ tâm/PCA do một mặt hoặc che khuất.']])
        text += '\n\nMỗi lượt V2 đã chạy checks.py trước bàn giao; cờ còn lại được đối chiếu và có lý do giữ. Một số ghi chú ban đầu gắn E3 cho tinh chỉnh dưới ngưỡng đã phân loại lại tại member_report_v0.md; audit hiện hành V2 còn 1 E3, không còn ca treo. Biên bản từng lượt giữ riêng trong local/, phần nộp sử dụng bảng này và audit gộp.\n'
    if name == 'decision.md':
        lock = json.loads((support/'snapshot_lock.json').read_text(encoding='utf-8'))
        text += '\n\n## Hash từng snapshot v1 (UTF-8/LF)\n\n'
        text += grid(['Tệp','SHA256'],[[Path(r['path']).name,'`'+r['canonical_sha256']+'`'] for r in lock['files']])
    return text.strip() + '\n'
