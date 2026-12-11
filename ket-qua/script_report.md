# Script report · P3riod · bản đối soát

Hậu kiểm ngày 11/12/2026: log nguồn giữ nguyên 104 dòng vòng 1 và 7 dòng vòng 2. Sau đối soát: **97 / 1 dòng** dùng đo; **5 tinh chỉnh** và **8 ca chờ phân xử** nằm trong `audit_corrections.json`. Không coi cờ script, số dòng audit hoặc việc giữ nguyên nhãn là kết quả Gold.

## Giữ riêng phép đo trên log thô

`script_eval_r1_raw.json` và `script_eval_r2_raw.json` giữ nguyên kết quả tại commit cf8de4f. R1 thô: recall 32/88 = 36,4%, precision 32/130 = 24,6%. R2 thô: 0/7 và 0/86. Số sau đối soát bên dưới dùng mẫu audit hẹp hơn; recall thay đổi vì phân xử mẫu đo, không phải script được cải thiện. Các ca chờ có thể đổi mẫu số khi Coach kết luận.

## Luật và minh họa

`checks.py` có 7 luật: R_DAY/E2, R_SIZE/E3, R_PTS/E6, R_OVERLAP/E6, R_HEADING_PCA/E1, R_CENTER_OFFSET/E7, R_GROUND_GHOST/E6. Bốn luật mới có minh họa trong `rule_overlap_report.md`, `rule_heading_pca_report.md`, `rule_center_offset_report.md`; R_GROUND_GHOST dùng ca nháp s02f02/7574 trong `local/L1_T_in_progress.csv`, không đưa vào mẫu đo chính hoặc hồ sơ Public.

Cờ khớp: r1_L1_T s05f12/7634 (E7), r1_L2_K1 s03f10/9284 (E2/E3), r1_L2_T s03f16/9256 (E2). Ví dụ cờ không khớp đã được nhóm ghi nhận xem BEV: r1_L4_K1 s05f46/52019 (nền ven đường), r1_L1_T s05f12/7657 (PCA một mặt), s03f50/7601 (che khuất). Ảnh chỉ giữ local; AI hỗ trợ luật được kiểm bằng ca tự tạo và chạy lại dữ liệu VF.

## Vòng 1

Chạy đủ 8 snapshot `_T`/`_K1` theo schedule đúng vòng. Recall: **32/81 = 39.5%**. Precision tối thiểu: **32/130 = 24.6%**. Ngoài mẫu: `{'E5': 16}`. Mẫu đo đã loại ca trong sổ hiệu chỉnh; vì vậy không so trực tiếp với số đo cũ.

| Mã | Audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 13 | 34 | 1 | 1/13 (7.7%) | 1/34 (2.9%) |
| E2 | 24 | 44 | 24 | 24/24 (100.0%) | 24/44 (54.5%) |
| E3 | 5 | 6 | 4 | 4/5 (80.0%) | 4/6 (66.7%) |
| E4 | 8 | 0 | 0 | 0/8 (0.0%) | null (0/0, không có cờ) |
| E6 | 12 | 0 | 0 | 0/12 (0.0%) | null (0/0, không có cờ) |
| E7 | 4 | 46 | 3 | 3/4 (75.0%) | 3/46 (6.5%) |
| E8 | 15 | 0 | 0 | 0/15 (0.0%) | null (0/0, không có cờ) |

| Luật | Cờ | Khớp | Precision tối thiểu |
| --- | ---: | ---: | --- |
| R_DAY | 44 | 24 | 24/44 (54.5%) |
| R_SIZE | 6 | 4 | 4/6 (66.7%) |
| R_PTS | 0 | 0 | null (0/0, không có cờ) |
| R_OVERLAP | 0 | 0 | null (0/0, không có cờ) |
| R_HEADING_PCA | 34 | 1 | 1/34 (2.9%) |
| R_CENTER_OFFSET | 46 | 3 | 3/46 (6.5%) |
| R_GROUND_GHOST | 0 | 0 | null (0/0, không có cờ) |

## Vòng 2

Chạy đủ 8 snapshot `_T`/`_K1` theo schedule đúng vòng. Recall: **0/1 = 0.0%**. Precision tối thiểu: **0/86 = 0.0%**. Ngoài mẫu: `{}`. Mẫu đo đã loại ca trong sổ hiệu chỉnh; vì vậy không so trực tiếp với số đo cũ.

| Mã | Audit | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 0 | 32 | 0 | null (0/0, không có audit) | 0/32 (0.0%) |
| E2 | 0 | 8 | 0 | null (0/0, không có audit) | 0/8 (0.0%) |
| E3 | 1 | 0 | 0 | 0/1 (0.0%) | null (0/0, không có cờ) |
| E7 | 0 | 46 | 0 | null (0/0, không có audit) | 0/46 (0.0%) |

| Luật | Cờ | Khớp | Precision tối thiểu |
| --- | ---: | ---: | --- |
| R_DAY | 8 | 0 | 0/8 (0.0%) |
| R_SIZE | 0 | 0 | null (0/0, không có cờ) |
| R_PTS | 0 | 0 | null (0/0, không có cờ) |
| R_OVERLAP | 0 | 0 | null (0/0, không có cờ) |
| R_HEADING_PCA | 32 | 0 | 0/32 (0.0%) |
| R_CENTER_OFFSET | 46 | 0 | 0/46 (0.0%) |
| R_GROUND_GHOST | 0 | 0 | null (0/0, không có cờ) |

## Giới hạn và chạy lại

PCA không phân biệt 180°. Script không phát hiện vật chưa có hộp (E5), sai lớp E4 hoặc occluded E8. R_SIZE kiểm dải kích thước theo lớp; không đo được sai số với vật thật/Gold. Precision là cận dưới theo audit đã đối soát.

Bản cuối V2 giữ 10/7/13/13 cờ ở L1/L2/L3/L4; biên bản gốc giải thích lý do giữ. Chưa coi các ngoại lệ quy trình là được Coach chấp nhận.

```powershell
$env:PYTHONUTF8 = '1'
python scripts/merge_audit_r1.py
python scripts/merge_audit_r2.py
# DATA_VF: thư mục chứa sequence_01..05, giữ ngoài Git
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
python scripts/submission_report.py
python scripts/build_present.py --out ket-qua/present.pdf
```
