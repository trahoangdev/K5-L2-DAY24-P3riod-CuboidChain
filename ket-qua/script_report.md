# Script report · bản nhóm tự chốt

Nhóm tự chốt ngày 11/12/2026 theo hướng dẫn Labcoach do người nộp truyền đạt: **hãy tự làm**. Log gốc 104/7 dòng giữ nguyên; sau đối soát dùng **98/1 dòng lỗi**, 12 tinh chỉnh tách riêng, 1 ca đổi E2→E3 có nguyên văn nguồn và replacement_row trong audit_corrections.json. Không còn ca treo; không giả chữ ký Coach.

## Phạm vi và luật

7 luật: R_DAY/E2, R_SIZE/E3, R_PTS/E6, R_OVERLAP/E6, R_HEADING_PCA/E1, R_CENTER_OFFSET/E7, R_GROUND_GHOST/E6. Chạy đủ T/K1 của cả bốn phần việc; lượt 2 nối T, lượt 3 nối K1. Không đo trên K2 đã sửa.

Log thô được giữ ở script_eval_r1_raw.json (32/88 recall, 32/130 precision) và script_eval_r2_raw.json (0/7, 0/86). Mẫu sau đối soát thay đổi; không gọi tăng recall là cải thiện code. Precision là cận dưới theo audit, không phải độ đúng toàn lô.

## Vòng 1

Recall **32/82**; precision tối thiểu **32/130**; ngoài mẫu `{'E5': 16}`.

| Mã | Audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | --- | --- | --- | --- | --- |
| E1 | 13 | 34 | 1 | 1/13 (7.7%) | 1/34 (2.9%) |
| E2 | 24 | 44 | 24 | 24/24 (100.0%) | 24/44 (54.5%) |
| E3 | 6 | 6 | 4 | 4/6 (66.7%) | 4/6 (66.7%) |
| E4 | 8 | 0 | 0 | 0/8 (0.0%) | null (0/0, không có cờ) |
| E6 | 12 | 0 | 0 | 0/12 (0.0%) | null (0/0, không có cờ) |
| E7 | 4 | 46 | 3 | 3/4 (75.0%) | 3/46 (6.5%) |
| E8 | 15 | 0 | 0 | 0/15 (0.0%) | null (0/0, không có cờ) |

| Luật | Cờ | Khớp | Precision tối thiểu |
| --- | --- | --- | --- |
| R_DAY | 44 | 24 | 24/44 |
| R_SIZE | 6 | 4 | 4/6 |
| R_PTS | 0 | 0 | null (0/0, không có cờ) |
| R_OVERLAP | 0 | 0 | null (0/0, không có cờ) |
| R_HEADING_PCA | 34 | 1 | 1/34 |
| R_CENTER_OFFSET | 46 | 3 | 3/46 |
| R_GROUND_GHOST | 0 | 0 | null (0/0, không có cờ) |

## Vòng 2

Recall **0/1**; precision tối thiểu **0/86**; ngoài mẫu `{}`.

| Mã | Audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | --- | --- | --- | --- | --- |
| E1 | 0 | 32 | 0 | null (0/0, không có audit) | 0/32 (0.0%) |
| E2 | 0 | 8 | 0 | null (0/0, không có audit) | 0/8 (0.0%) |
| E3 | 1 | 0 | 0 | 0/1 (0.0%) | null (0/0, không có cờ) |
| E7 | 0 | 46 | 0 | null (0/0, không có audit) | 0/46 (0.0%) |

| Luật | Cờ | Khớp | Precision tối thiểu |
| --- | --- | --- | --- |
| R_DAY | 8 | 0 | 0/8 |
| R_SIZE | 0 | 0 | null (0/0, không có cờ) |
| R_PTS | 0 | 0 | null (0/0, không có cờ) |
| R_OVERLAP | 0 | 0 | null (0/0, không có cờ) |
| R_HEADING_PCA | 32 | 0 | 0/32 |
| R_CENTER_OFFSET | 46 | 0 | 0/46 |
| R_GROUND_GHOST | 0 | 0 | null (0/0, không có cờ) |

## Ví dụ, cổng QC và giới hạn

Cờ đúng: r1_L1_T s05f12/#7634 (E7); r1_L2_K1 s03f10/#9284 (E2/E3); r1_L2_T s03f16/#9256 (E2). Cờ nhầm đã có biên bản camera/BEV: r1_L4_K1 s05f46/#52019 (nền ven đường), r1_L1_T s05f12/#7657 (PCA một mặt), s03f50/#7601 (che khuất).

Luật mới có minh họa trong rule_overlap_report.md, rule_heading_pca_report.md, rule_center_offset_report.md; R_GROUND_GHOST bắt ca nháp s02f02/#7574 trong local/L1_T_in_progress.csv. Ca tự tạo và bản nháp không trộn vào chỉ số chính. Ảnh dữ liệu chỉ giữ local/.

Bản cuối L1/L2/L3/L4 giữ 10/7/13/13 cờ đã giải trình. PCA không phân biệt 180°; R_SIZE chỉ kiểm dải lớp; E4/E5/E8 vẫn cần đối chiếu camera và quét ngoài hộp. AI hỗ trợ code được kiểm bằng ca tự tạo, dữ liệu VF và audit; cờ không tự trở thành lỗi.

Tái lập: chạy merge_audit_r1/r2.py, audit_report.py, script_eval.py với --round/--schedule đúng vòng và --data-vf trỏ dữ liệu local; sau đó submission_report.py và build_present.py --out ket-qua/present.pdf.
