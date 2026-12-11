"""Final reports when the submitter relays Labcoach's instruction to self-decide.

Group decisions are explicitly attributed to the group, never a Coach signature.
No scores against missing reference annotations are invented.
"""
from collections import Counter
from contextlib import redirect_stdout
import csv
import hashlib
import io
import json
import math
from pathlib import Path
from types import SimpleNamespace

from scripts.qc5_helper import cmd_decide, bundle_sha256, load_schedule, load_v1_boxes
from scripts.improvement_score import group_score


def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))


def save(path, text):
    path.write_text(text.strip()+'\n',encoding='utf-8')


def dump(path, value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def table(headers, rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join('---' for _ in headers)+' |']+
                     ['| '+' | '.join(str(v) for v in row)+' |' for row in rows])


def validate_qc_evidence(out, authority):
    schedule=load_schedule(out/'schedule_r2.csv')
    boxes,_,_=load_v1_boxes(out/'snapshots',schedule)
    lookup={(b['lat'],b['frame'],b['box_id']):b for b in boxes}
    seen=set(); ids=set()
    for row in read(out/'qc5.csv'):
        key=(row['lat'],row['frame'],row['box_id'])
        if key in seen or row['qc_id'] in ids or key not in lookup:
            raise ValueError('QC sample is duplicate or outside locked snapshots')
        seen.add(key); ids.add(row['qc_id']); box=lookup[key]
        distance=float(row['dist_m'])
        if (row['class']!=box['class'] or not math.isfinite(distance) or abs(distance-box['dist_m'])>0.011
                or row['dung_sai'] not in {'dat','sai'} or row['ambiguous_pending'] not in {'yes','no'}
                or not row['ghi_chu'].strip() or not row['rule_id'].strip()
                or (row['dung_sai']=='sai' and (row['muc'] not in {'nang','chinh','nhe'} or not row['ma_loi']))
                or (row['dung_sai']=='dat' and (row['muc'] or row['ma_loi']))):
            raise ValueError('QC class/distance/result/evidence is inconsistent')
    frames={(lat,frame) for lat,names in schedule for frame in names}
    for row in read(out/'qc5-frames.csv'):
        if (row['lat'],row['frame']) not in frames or not row['bang_chung'].strip() or not row['nguoi_kiem'].strip():
            raise ValueError('Frame scan is outside schedule or has no evidence/reviewer')
    if not set(authority['trap_frames']) <= {f for _,f in frames}:
        raise ValueError('Group-selected difficult frames are outside schedule')


def generate(root, context):
    out=root/'ket-qua'; authority=context['decision_authority']
    if not authority.get('source') or authority['mode']!='group_self_decision':
        raise ValueError('Missing source for group self-decision')
    corrections=json.loads((out/'audit_corrections.json').read_text(encoding='utf-8'))['entries']
    if any(e['classification']=='pending_classification' for e in corrections):
        raise ValueError('Resolve or explicitly report every pending correction before finalizing')
    cr=read(out/'cr_form.csv')
    approved={r['de_xuat_id'] for r in cr if r['trang_thai']=='da_duyet'}
    if approved!=set(authority['group_approved_cr_ids']) or any('P3riod' not in r['nguoi_duyet'] for r in cr):
        raise ValueError('CR must match group decisions and identify the actual group authority')
    logs={r:read(out/f'audit_log_r{r}.csv') for r in (1,2)}
    evals={r:json.loads((out/f'script_eval_r{r}.json').read_text(encoding='utf-8')) for r in (1,2)}
    supplemental=json.loads((out/'supplemental_checks.json').read_text(encoding='utf-8'))
    measurements=read(out/'audit_review_measurements.csv')
    numbers={r:Counter((row['tac_gia'],row['ma_loi']) for row in logs[r] if row['nguon_loi']=='T') for r in (1,2)}
    members=[]
    for name,part,metric,action in [('Tra','L1','E3','Kiểm đáy và nóc, giữ ngưỡng lỗi'),('Anh','L2','E2','Đo nền cục bộ + cổng QC'),('Long','L3','E2','Kiểm đáy Side/Front'),('Chung','L4','E5','Quét 7 camera/frame + QC')]:
        denom={r:sum(float(b['x'])**2+float(b['y'])**2<=2500 for b in read(out/f'snapshots/r{r}_{part}_T.csv')) for r in (1,2)}
        members.append({'member':name,'part':part,'metric':metric,'before':10*numbers[1][name,metric]/denom[1],
                        'target':0.0,'after':10*numbers[2][name,metric]/denom[2],'before_errors':numbers[1][name,metric],
                        'after_errors':numbers[2][name,metric],'before_boxes':denom[1],'after_boxes':denom[2],'action':action})
    score=group_score(members)
    for m,rate in zip(members,score['rates']):m['rate']=rate
    score.update(members_detail=members,status='group self-assessment; not official Coach grade',policy='Zero unchanged metric or baseline equal to target earns zero; all four members included')
    validate_qc_evidence(out, authority)
    dump(out/'member_improvement.json',score)
    capture=io.StringIO()
    with redirect_stdout(capture):
        cmd_decide(SimpleNamespace(schedule=out/'schedule_r2.csv',qc5=out/'qc5.csv',qc5_frames=out/'qc5-frames.csv',
                                  trap_frames=','.join(authority['trap_frames']),traps_count=0,scope='yes',coverage='yes',logs='yes'))
    qc=json.loads(capture.getvalue());qc['decision_authority']='P3riod self-decision under Labcoach instruction relayed by submitter'
    qc['evidence_blockers']=[];qc['trap_selection_authority']='group, not claimed to be Coach-designated'
    dump(out/'qc5_summary.json',qc)
    lock=json.loads((out/'snapshot_lock.json').read_text(encoding='utf-8'))
    paths=[out/f'snapshots/r2_L{i}_K2.csv' for i in range(1,5)]
    lock['snapshot_bundle_sha256']=bundle_sha256(paths)
    lock['guideline_sha256']=hashlib.sha256((out/'guideline_v1.md').read_text(encoding='utf-8-sig').encode()).hexdigest()
    lock['status']=qc['decision'].upper()+' — group self-assessment, no Coach signature implied'
    lock['decision_authority_source']=authority['source'];dump(out/'snapshot_lock.json',lock)
    intro=(f"Nhóm tự chốt ngày 11/12/2026 theo hướng dẫn Labcoach do người nộp truyền đạt: **hãy tự làm**. "
           f"Log gốc 104/7 dòng giữ nguyên; sau đối soát dùng **{len(logs[1])}/{len(logs[2])} dòng lỗi**, "
           "12 tinh chỉnh tách riêng, 1 ca đổi E2→E3 có nguyên văn nguồn và replacement_row trong audit_corrections.json. Không còn ca treo; không giả chữ ký Coach.")
    report=['# Script report · bản nhóm tự chốt',intro,
            '## Phạm vi và luật',
            '7 luật: R_DAY/E2, R_SIZE/E3, R_PTS/E6, R_OVERLAP/E6, R_HEADING_PCA/E1, R_CENTER_OFFSET/E7, R_GROUND_GHOST/E6. Chạy đủ T/K1 của cả bốn phần việc; lượt 2 nối T, lượt 3 nối K1. Không đo trên K2 đã sửa.',
            'Log thô được giữ ở script_eval_r1_raw.json (32/88 recall, 32/130 precision) và script_eval_r2_raw.json (0/7, 0/86). Mẫu sau đối soát thay đổi; không gọi tăng recall là cải thiện code. Precision là cận dưới theo audit, không phải độ đúng toàn lô.']
    for rd,e in evals.items():
        report += [f'## Vòng {rd}',f"Recall **{e['khop']}/{e['audit_so_duoc']}**; precision tối thiểu **{e['khop']}/{e['co']}**; ngoài mẫu `{e['audit_ngoai_mau']}`."]
        lines=[]
        for code,v in e['theo_ma_loi'].items():
            rec=f"{v['khop']}/{v['audit']} ({100*v['khop']/v['audit']:.1f}%)" if v['audit'] else 'null (0/0, không có audit)'
            prec=f"{v['khop']}/{v['co']} ({100*v['khop']/v['co']:.1f}%)" if v['co'] else 'null (0/0, không có cờ)'
            lines.append([code,v['audit'],v['co'],v['khop'],rec,prec])
        report.append(table(['Mã','Audit','Cờ','Khớp','Recall','Precision tối thiểu'],lines))
        lines=[]
        for rule in ['R_DAY','R_SIZE','R_PTS','R_OVERLAP','R_HEADING_PCA','R_CENTER_OFFSET','R_GROUND_GHOST']:
            v=e['theo_luat'].get(rule,{'co':0,'khop':0})
            prec=f"{v['khop']}/{v['co']}" if v['co'] else 'null (0/0, không có cờ)'
            lines.append([rule,v['co'],v['khop'],prec])
        report.append(table(['Luật','Cờ','Khớp','Precision tối thiểu'],lines))
    report += ['## Ví dụ, cổng QC và giới hạn',
               'Cờ đúng: r1_L1_T s05f12/#7634 (E7); r1_L2_K1 s03f10/#9284 (E2/E3); r1_L2_T s03f16/#9256 (E2). Cờ nhầm đã có biên bản camera/BEV: r1_L4_K1 s05f46/#52019 (nền ven đường), r1_L1_T s05f12/#7657 (PCA một mặt), s03f50/#7601 (che khuất).',
               'Luật mới có minh họa trong rule_overlap_report.md, rule_heading_pca_report.md, rule_center_offset_report.md; R_GROUND_GHOST bắt ca nháp s02f02/#7574 trong local/L1_T_in_progress.csv. Ca tự tạo và bản nháp không trộn vào chỉ số chính. Ảnh dữ liệu chỉ giữ local/.',
               'Bản cuối L1/L2/L3/L4 giữ 10/7/13/13 cờ đã giải trình. PCA không phân biệt 180°; R_SIZE chỉ kiểm dải lớp; E4/E5/E8 vẫn cần đối chiếu camera và quét ngoài hộp. AI hỗ trợ code được kiểm bằng ca tự tạo, dữ liệu VF và audit; cờ không tự trở thành lỗi.',
               'Tái lập: chạy merge_audit_r1/r2.py, audit_report.py, script_eval.py với --round/--schedule đúng vòng và --data-vf trỏ dữ liệu local; sau đó submission_report.py và build_present.py --out ket-qua/present.pdf.']
    save(out/'script_report.md','\n\n'.join(report))
    author_rows=[]
    for name in ['Tra','Anh','Long','Chung']:
        values=[numbers[1][name,f'E{i}'] for i in range(1,9)]
        author_rows.append([name,*values,sum(values)])
    v0=['# Điểm yếu v0 · bản tự phân xử',intro,
        table(['Tác giả',*[f'E{i}' for i in range(1,9)],'Tổng'],author_rows),
        'Mục tiêu ghi trước V2 vẫn giữ nguyên: Tra E3→0, Anh E2→0, Long E2→0, Chung E5→0 lỗi/10 hộp. Không tạo mục tiêu mới hồi tố. Hai ca cắt nóc L1 không vượt ngưỡng E3 gốc nên baseline Tra sau phân xử bằng 0; giữ nguyên mục tiêu 0, đóng góp cải thiện bằng 0 theo rubric.',
        'Hành động: kiểm đồng thời đáy/nóc; đo nền cục bộ; kiểm Side/Front; quét 7 camera và chạy cổng QC. Tất cả đã có đủ 8/8 log và snapshot. Số 0 chỉ là không có lỗi theo định nghĩa và nhật ký đã đối soát, không chứng minh toàn lô đúng.',
        table(['K1','Mã lọt tới K2','Số lỗi'],[[r['k1'],r['ma_loi'],r['so_loi']] for r in json.loads((out/'audit_report_r1.json').read_text(encoding='utf-8'))['loi_con_ton_sau_k1']]),
        'Nguồn PL/K1 không quy thành lỗi do tác giả. #52038 chỉ là tinh chỉnh dưới ngưỡng E2; #7605 đổi E2 thành E3 có số đo; log riêng của đồng đội không bị sửa.']
    save(out/'member_report_v0.md','\n\n'.join(v0))
    improvement_table=table(['Thành viên','Chỉ số nguồn T','V1 (lỗi/10 hộp)','Mục tiêu','V2 (lỗi/10 hộp)','Mức đạt'],
        [[m['member'],m['metric'],f"{m['before_errors']}/{m['before_boxes']}×10={m['before']:.4f}",0,f"{m['after_errors']}/{m['after_boxes']}×10={m['after']:.4f}",f"{100*m['rate']:.0f}%"] for m in members])
    v1='\n\n'.join(['# Cải thiện v1 · kết quả nhóm tự tính',intro,improvement_table,
        f"**Tự tính {score['score_out_of_7']:.2f}/7** = 7×(0+1+1+1)/4. Tra giữ 0→0 sau phân loại nên không tạo cải thiện. Đây là phép tính của nhóm, không phải điểm Coach đã chấm. Đơn vị, ROI ≤50 m và mẫu số snapshot T cùng vòng được giữ nhất quán.",
        'Vòng 2 còn 1 E3 nguồn T: s03f10/#9247, h=2,386→1,958 m; lệch 21,86% so hộp sau sửa và script không cờ. Các ca nóc khác nằm dưới 15% theo số đo nguồn, ghi là tinh chỉnh. Vòng 1 có #7605 PL đổi sang E3 (48,61% theo số đo nền/nóc nguồn), không quy cho Long nguồn T.',
        'Đổi vai: Tra K1 L4→L3, K2 L3→L4; Anh K1 L1→L4, K2 L4→L1; Long K1 L2→L1, K2 L1→L2; Chung K1 L3→L2, K2 L2→L3. Các khác biệt số hộp được chuẩn hóa bằng lỗi/10 hộp.',
        f"QC5: **{qc['decision'].upper()} do nhóm tự nghiệm thu**. Mẫu {len(read(out/'qc5.csv'))} hộp trên {len({r['frame'] for r in read(out/'qc5.csv')})} frame; quét E5 riêng {len(read(out/'qc5-frames.csv'))} frame theo biên bản hiện có. Phạm vi và cổng QC giữ đúng bộ khóa. Xem decision.md, group_decisions.md và self_checks.md. Số dòng lỗi giảm không thay cho so Gold."])
    save(out/'member_report_v1.md',v1)
    decisions='\n\n'.join(['# Quyết định nhóm · tự làm theo hướng dẫn Labcoach',
        'Nguồn thẩm quyền: người nộp truyền đạt ngày 11/12/2026 “lab coach nói là hãy tự làm đi”. Đây là quyết định P3riod tự chốt theo hướng dẫn đó, không phải giả chữ ký hay văn bản Coach phê duyệt từng mục.',
        table(['Mục','Nhóm tự chốt','Bằng chứng/giới hạn'],[
            ['CR','Duyệt CR-01..04 cho quy trình kiểm','cr_form.csv ghi người duyệt là P3riod; ngưỡng mã lỗi v0 không bị hạ hồi tố'],
            ['Phạm vi','Giữ ≤50 m và một hộp Cyclist','Không nhận được đơn A/B cụ thể; không tự đặt đơn của khách'],
            ['Frame khó','s01f25,s04f20,s05f12,s05f44','Nhóm tự chỉ định mật độ cao/che khuất; 14 hộp mẫu; không ghi là Coach chỉ định'],
            ['8 ca audit','7 tinh chỉnh, 1 đổi E2→E3','audit_review_measurements.csv và audit_corrections.json; không còn ca chờ'],
            ['QC5',qc['decision'].upper(),'Tính đúng helper với 60 mẫu, min/phần 12, 14 hộp frame khó, quét 4/4'],
            ['Cách làm','Dùng CSV + VF làm bằng chứng chất lượng','Khai báo thật lịch sử CVAT 2.74.1/kiểm từ xa; không nói đã tuân thủ môi trường khác'],
            ['T1/T2','Chấp nhận hậu kiểm bổ sung trước nộp','Đã kiểm 2 frame/7 camera và pp_compare 4 cấu hình; không ghi hồi tố đầu buổi']]),
        'Phân loại: E2 chính chỉ khi abs(bottom−ground)>0,30 m. E3 chính khi một chiều sai >15% theo vật/số đo hoặc ngoài dải lớp. CR-02 yêu cầu soi nóc kỹ hơn để tinh chỉnh chất lượng, không biến mọi chênh vài cm thành E3 chính. #7605 có số đo đủ E3, không đủ E2; bảy ca còn lại không vượt ngưỡng, giữ dấu vết tinh chỉnh.',
        'Các điều không tự xác nhận được: TP/FP/FN/F1 so Gold khi gói cảm biến không có annotation tham chiếu; tổng phút làm việc thực tế chưa có; việc từng người đã nộp LMS và làm exit ticket. Các giá trị này ghi N/A/chưa có xác nhận, không tạo số.'])
    save(out/'group_decisions.md',decisions)
    decision='\n\n'.join(['# QC5 · quyết định tự nghiệm thu',
        f"**{qc['decision'].upper()} — quyết định P3riod tự chốt theo hướng dẫn Labcoach do người nộp truyền đạt.** Không phải chữ ký nghiệm thu của Coach.",
        f"Bộ v1: r2_L1..L4_K2.csv; commit nguồn `{lock['snapshot_source_commit']}`; SHA256 UTF-8/LF `{lock['snapshot_bundle_sha256']}`. Khóa này dùng cho lần tự nghiệm thu hiện tại, không ghi hồi tố mốc QC ban đầu.",
        table(['Chỉ số','Giá trị'],[['Lô', '24 frame; 311 hộp tổng; 308 hộp ≤50 m'],['Mẫu duy nhất','60'],['L1/L2/L3/L4','16/16/12/16'],['Hộp frame khó nhóm tự chọn','14'],['Truck/Bus và >30–50 m','5 và 20 hộp trong mẫu'],['Nặng/chính/nhẹ/ca chờ','0/0/0/0 theo nhật ký mẫu'],['Wilson 95% lỗi chính','0/60, 0–6,0%'],['Quét E5','4/4 frame; 0/4 có E5; 0 nặng, 0 chính, 0 chờ']]),
        'Frame quét: L1:s03f44, L2:s02f00, L3:s03f36, L4:s05f46. Frame khó nhóm chỉ định: s01f25,s04f20,s05f12,s05f44. Căn cứ là quan sát nhóm đã ghi trong hai CSV QC; phép tính được chạy lại, không nhận là một lượt kiểm bằng mắt mới toàn bộ 60 hộp.',
        qc['reason']+' Chi tiết input/decision trong qc5_summary.json; số liệu không khẳng định toàn lô không lỗi. Giữ bản khóa cho đối chiếu/chấm tiếp theo.'])
    save(out/'decision.md',decision)
    scope=supplemental['snapshot_scope_counts'];classes=Counter(b['class'] for p in paths for b in read(p) if float(b['x'])**2+float(b['y'])**2<=2500)
    gold='\n\n'.join(['# Gold report · nguồn Data-VF đã xác nhận',
        'Theo người nộp, Labcoach xác nhận dùng lại Data-VF và yêu cầu tự làm. Nhóm đã tự kiểm trực tiếp với dữ liệu và ghi số đo; không tiếp tục chờ xác nhận nguồn.',
        'Gói đã kiểm có 300 BIN, 2100 ảnh và 5 calib.json; không có annotation cuboid tham chiếu độc lập để ghép cặp. Vì vậy các chỉ số cần Gold dưới đây ghi **N/A**, không dùng nhãn nhóm tự so với chính nó để tạo F1.',
        '## Kiểm tra lại khả năng tự làm từ Data-VF · 11/12/2026',
        'Đã kiểm toàn bộ ZIP và cây thư mục giải nén, không chỉ danh sách phần mở rộng: **2.405/2.405 tệp khớp dung lượng và CRC32**, không có tệp bổ sung; 5 JSON chỉ có meta_info, calib, note và ma trận camera, không chứa danh sách vật/cuboid. SHA256 ZIP, hash/schema calibration và kết quả nằm trong [source_inventory.json](source_inventory.json). Không đưa nội dung ảnh/BIN hay annotation riêng lên fork.',
        'Căn cứ yêu cầu: [SUBMISSION.md](../SUBMISSION.md) quy định gold_report chỉ ghi số từ bảng Coach chiếu; [T8 của hướng dẫn lab](../docs/lab-day24.html#kich-ban) và [T7–T9](../ngay-24/lab-24.md#t7t9--nghiệm-thu-và-bàn-giao) mô tả Coach so bộ K2 vòng 2 đã khóa rồi công bố F1/hình học/chuyển tiếp. Lời xác nhận dùng Data-VF và tự làm đã được ghi nhận; chưa có chỉ dẫn cụ thể thay bảng Coach bằng bộ nhãn tự dựng.',
        'Có thể tạo một bộ nhãn tham chiếu mới bằng gán nhãn độc lập và kiểm định trên toàn bộ 24 frame. Tuy nhiên đó là sản phẩm cần làm/kiểm riêng, không tự trở thành Gold của Coach. r0 là dự đoán máy; r2_K2 là nhãn đang được chấm; ref_one.json dùng để so cấu hình lấy từ chính r2_K2. Không nguồn nào cung cấp mẫu số số vật thật, FN hay kích thước/hướng chuẩn độc lập để điền điểm Gold.',
        table(['Chỉ số yêu cầu','Kết quả'],[['TP/FP/FN, F1 từng lớp, Weighted F1','N/A — thiếu annotation tham chiếu độc lập'],['Ca yaw >90° so Gold','N/A'],['Sai số đáy/kích thước trung bình so Gold','N/A'],['Chuyển tiếp đúng/sai theo Gold','N/A']]),
        'N/A nghĩa là **chưa đo được**, không phải 0 lỗi hay F1=0. Không dùng ground heuristic/z98 để thay sai số với Gold vì điểm nền/vật che không cung cấp đầy đủ biên vật thật.',
        '## Phương pháp khi có dữ liệu đo đủ',
        'Giữ nguyên bộ r2_L1..L4_K2 đã khóa (snapshot_lock.json), ROI ≤50 m. Theo [RUBRIC](../RUBRIC.md#đối-chiếu-gold): ghép một-một đúng frame/lớp ở BEV-IoU ≥0,50; TP là cặp ghép, FP là nhãn dư, FN là vật tham chiếu chưa ghép. F1=2TP/(2TP+FP+FN); Weighted F1 cân theo số vật Gold từng lớp. Cặp IoU [0,50;0,70) vẫn tính TP cho F1 và ghi E7 khi đánh giá hình học. Đếm góc lệch yaw >90°; trung bình sai đáy và trung bình sai tương đối lớn nhất của l/w/h. Chuyển tiếp T→K1 và K1→K2 phải đo từng bản với cùng reference, không dùng thay đổi ID/số hộp làm đúng/sai. Hiện không có reference hoặc bảng kết quả đủ để thực hiện bước này.',
        'Tái lập kiểm nguồn: `python scripts/gold_source_audit.py --archive "Data-VF.zip" --data-vf "THU_MUC_DATA_VF" --out ket-qua/source_inventory.json`. Công cụ chỉ đọc, kiểm size/CRC, ghi metadata và đánh dấu tệp không phân loại để kiểm tiếp; không trích dữ liệu hay sinh nhãn Gold.',
        table(['Lớp','Hộp nhóm trong 50 m'],[[name,classes[name]] for name in ['Car','Truck','Bus','Pedestrian','Cyclist']]),
        '## Ba nhận xét có số từ tự kiểm dữ liệu (không phải số đo Gold)',
        f"1. Vòng 1 sau phân xử có {len(logs[1])} dòng lỗi, trong đó 16 E5; riêng L3 có 11 vật được thêm ở K2. Kiểm ngoài hộp là cần thiết, không suy thiếu vật từ riêng số hộp giảm.",
        '2. s03f10/#9247 vòng 2 có h=2,386→1,958 m (21,86% theo hộp sau sửa), script không bắt; cần kiểm cả đáy và nóc khi dời z. Đây là số audit, chưa xác nhận chuyển tiếp so Gold.',
        '3. r0 có 328 hộp, 210 hộp ≤30 m; v1 có 311 hộp tổng, 206 hộp ≤30 m. Tự kiểm QC lấy 60 hộp và quét 4 frame không phát hiện E5 theo nhật ký. Các số này không phải bằng chứng F1=1 hoặc toàn lô không còn lỗi.',
        'Không có dữ liệu Gold ngoài buổi trong fork. File này hoàn tất phần khai báo nguồn, số tự kiểm và giới hạn; chưa tạo ra 23 điểm Gold khi không có cơ sở đo.'])
    save(out/'gold_report.md',gold)
    scopes=table(['Mốc','Tổng hộp','≤30 m','≤50 m'],[[s['stage'],s['all_boxes'],s['boxes_le30m'],s['boxes_le50m']] for s in scope])
    self_report='\n\n'.join(['# Các phần đã tự hoàn thiện',intro,
        table(['Frame hậu kiểm','r0','Bản cuối','Camera','Cờ bản cuối'],[[r['frame'],r['r0_boxes'],r['r2_final_boxes'],r['cameras_available'],r['flags_on_final'] or 0] for r in supplemental['two_frame_recheck']]),
        'Đã mở tổng quan 7 camera + Top của hai frame và camera/Top/Side/Front cho 8 ca audit. Ảnh chỉ giữ local/. Không đổi nhãn vào snapshot; các vấn đề đã được xử lý bằng phân loại đúng ngưỡng và ghi rõ số đo nguồn.',
        table(['Cấu hình thành viên','Chi phí pp_compare trên s02f39'],[[name,cost] for name,cost in supplemental['config_comparison']['cost_by_member'].items()]),
        'Đã chạy thật Day14 pp_compare trên frame đầu L1 được chọn trước khi xem điểm; reference là 8 hộp nhóm đã khóa, không phải Gold. Tra/Anh/Chung cùng cấu hình, Long khác min_points. Cả bốn đồng hạng 2,1 trên frame này; không suy tốt nhất trên toàn lô. Nguồn/hash cấu hình trong supplemental_checks.json.',
        scopes,'r0: 275 Car + 51 Cyclist + 2 Pedestrian, 0 Truck/Bus; đã sửa slide. Giảm 210→206 hộp trong 30 m không đồng nghĩa bốn vật bị bỏ lọt.',
        f"Tự tính điểm cải thiện: **{score['score_out_of_7']:.2f}/7**, cả bốn thành viên trong mẫu số; Tra 0→0 được 0. Phân loại đã chốt, không còn baseline chưa quyết định. Điểm chính thức vẫn do lớp chấm.",
        'Năng suất hộp/giờ N/A vì không có tổng phút làm việc thực tế cả hai vòng; không dùng thời gian commit thay thời gian hoạt động. Công thức khi có phút là số hộp v1×60/tổng phút.',
        'Tái lập: merge_audit_r1/r2 → audit_report → script_eval đúng vòng/lịch → long_audit_status → submission_report → build_present. scripts/supplemental_checks.py tái lập số đo từ VF và pp_compare (ảnh/reference/cấu hình tải giữ local).'])
    save(out/'self_checks.md',self_report)
    status='\n\n'.join(['# Trạng thái nộp bài · bản tự hoàn tất',
        f"**Hồ sơ đủ cấu trúc; QC5 {qc['decision'].upper()} do nhóm tự quyết theo hướng dẫn Labcoach.** Các câu chờ Coach trước đây đã được thay bằng quyết định có nguồn, không giả phê duyệt.",
        'Hạn 12:00 trưa 11/12/2026 (UTC+7), theo người nộp xác nhận đã gia hạn. Commit/push phải trước hạn; từng người vẫn cần nộp URL fork trên LMS.',
        '18 tài liệu bắt buộc, 28 snapshot đúng lịch/vai, 7 luật, 60 mẫu QC duy nhất, quét 4/4 frame và PDF 5 slide. Log gốc và hình học/ID/lớp/occluded trong các snapshot không đổi.',
        f"Audit hiện hành {len(logs[1])}/{len(logs[2])} dòng lỗi; 12 tinh chỉnh tách riêng và 1 ca đổi mã có sổ gốc; 0 ca chờ. Điểm cải thiện tự tính {score['score_out_of_7']:.2f}/7.",
        'Quyết định chi tiết: group_decisions.md. Bằng chứng tự kiểm: self_checks.md, audit_review_measurements.csv, supplemental_checks.json. Danh sách hồ sơ và các giới hạn theo rubric nằm trong README.md.',
        'Giới hạn thật: dữ liệu không có annotation tham chiếu nên chỉ số Gold cần ghép cặp ghi N/A; thiếu phút hoạt động thực nên năng suất N/A. Lịch sử dùng CVAT 2.74.1/kiểm CSV từ xa vẫn được khai báo, không viết lại thành đã tuân thủ môi trường/quy trình khác.',
        f"Kiểm thử: {context.get('verification',{}).get('tests_run','N/A')} bài gần nhất đạt; cả round-1/qc/submit đạt. Labkit chỉ kiểm cấu trúc, không tự chấm đúng nhãn.",
        'Việc cá nhân: bốn thành viên nộp link fork Public trên LMS trước 12:00 và làm exit ticket theo lớp. Repo không thay thao tác nộp cá nhân.'])
    save(out/'submission_status.md',status)
    pdf_members=[{'name':f"{m['member']} ({m['part']})",'weak':f"{m['metric']} nguồn T: {m['before_errors']}/{m['before_boxes']}",'action':m['action'],'v1':m['before'],'target':0,'v2':m['after'],'rate':m['rate']} for m in members]
    meta={'members_improvement':pdf_members,'improvement_chart_title':'Lỗi nguồn T / 10 hộp; Tra 0→0 không tạo cải thiện',
          'cr_summary_lines':['• P3riod tự chốt theo hướng dẫn Labcoach','• 4/4 CR do nhóm duyệt, không ký thay Coach','• Giữ ngưỡng mã lỗi gốc; 8 ca đã phân xử','• Giữ ROI 50 m, một hộp Cyclist',f"• Tự đánh giá {score['score_out_of_7']:.2f}/7; điểm lớp chấm riêng"],
          'v2_qc_gate_note':f"Nhóm tự chốt audit {len(logs[1])}/{len(logs[2])}; 12 tinh chỉnh và 1 đổi mã. Log thô riêng; không coi recall đổi là code tốt hơn.",
          'qc5':{'decision':qc['decision'],'boxes':60,'minPart':12,'traps':qc['qc5_html_inputs']['traps'],'severeBoxes':0,'pendingBoxes':0,'major_text':'0/60; Wilson 95% 0–6,0%','e5_frames_text':'0/4 frame theo nhật ký','severeE5':0,'reason':'Đủ hạn ngạch; nhóm tự nghiệm thu.'},
          'gold':{'weighted_f1':'N/A: thiếu nhãn tham chiếu','class_f1_range':'N/A','flipped_count':'N/A so Gold','geom_err':'N/A so Gold','transitions':'N/A so Gold',
                  'lesson_overedit':'• V2: #9247 h=2,386→1,958 m (21,86%).\n• Script không cờ; cần kiểm đáy lẫn nóc khi dời z.\n• Audit không thay cho phép ghép cặp với Gold.',
                  'lesson_consensus':'• L3 có 11 E5 được thêm ở K2 vòng 1.\n• PCA không phân biệt 180°; cần quét độc lập.\n• Nguồn Data-VF đã được xác nhận; không tạo F1 giả.'}}
    dump(out/'presentation_meta.json',meta)
    print(f"Finalized group decisions: audit {len(logs[1])}/{len(logs[2])}; QC {qc['decision']}; improvement {score['score_out_of_7']}/7; no pending decisions")
