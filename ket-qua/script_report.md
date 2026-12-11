# Script report · bản nhóm tự chốt

Nhóm tự chốt ngày 11/12/2026 theo hướng dẫn Labcoach do người nộp truyền đạt: **hãy tự làm**. Log gốc 104/7 dòng giữ nguyên; sau đối soát dùng **98/1 dòng lỗi**, 12 tinh chỉnh tách riêng, 1 ca đổi E2→E3 có bảng đối soát tại member_report_v0.md. Không còn ca treo; không giả chữ ký Coach.

## Phạm vi và luật

7 luật: R_DAY/E2, R_SIZE/E3, R_PTS/E6, R_OVERLAP/E6, R_HEADING_PCA/E1, R_CENTER_OFFSET/E7, R_GROUND_GHOST/E6. Chạy đủ T/K1 của cả bốn phần việc; lượt 2 nối T, lượt 3 nối K1. Không đo trên K2 đã sửa.

Trước đối soát, R1 có recall 32/88 và precision 32/130; R2 có recall 0/7 và precision 0/86. Nhật ký nguồn giữ riêng trong local/, không thuộc bộ nộp. Mẫu sau đối soát thay đổi; không gọi tăng recall là cải thiện code. Precision là cận dưới theo audit, không phải độ đúng toàn lô.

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

Ví dụ luật mới và cổng QC được ghi ngay bên dưới; R_GROUND_GHOST bắt ca nháp s02f02/#7574 trong local/L1_T_in_progress.csv. Ca tự tạo và bản nháp không trộn vào chỉ số chính. Ảnh dữ liệu chỉ giữ local/.

Bản cuối L1/L2/L3/L4 giữ 10/7/13/13 cờ đã giải trình. PCA không phân biệt 180°; R_SIZE chỉ kiểm dải lớp; E4/E5/E8 vẫn cần đối chiếu camera và quét ngoài hộp. AI hỗ trợ code được kiểm bằng ca tự tạo, dữ liệu VF và audit; cờ không tự trở thành lỗi.

Chạy lại evaluator trên audit nộp và snapshot T/K1 theo đúng --round/--schedule, với --data-vf trỏ dữ liệu local; --out và --flags-out đặt dưới local/submission_support/. Công cụ dựng báo cáo/PDF dùng metadata lưu riêng tại local/submission_support/, không tạo tệp bổ trợ trong ket-qua/.


## Minh họa luật mới và cách kiểm phần AI hỗ trợ

| Luật | Ca tự tạo / dữ liệu | Kết quả và giới hạn |
| --- | --- | --- |
| R_OVERLAP | Hai hộp 4×2 m cùng tâm, yaw lệch 90°: IoU=1/3 | Cờ E6 vì >0,30; đúng ngưỡng 0,30 không cờ. Khác tầng hoặc frame không cờ. Ca tự tạo, không tính precision thật. |
| R_HEADING_PCA | Cụm điểm kéo dài, ≥15 điểm; góc trục >30°; l/w≥1,6 | Cờ E1; yaw+180° cùng trục nên không bắt ngược đầu. Ca covariance đẳng hướng bỏ qua; đối chiếu camera trước sửa. |
| R_CENTER_OFFSET | Cụm ≥12 điểm trên nền dịch ngang 0,45 m | Cờ E7 khi lệch hiệu dụng >0,35 m; cụm một mặt gần cảm biến dùng near-gap. Biên 0,350 không cờ, 0,351 có cờ. |
| R_GROUND_GHOST | Ca nháp s02f02/#7574 có cụm điểm sát nền | Chỉ cờ nghi hộp ma; cần camera xác minh, không tự xóa và không trộn bản nháp vào số đo T/K1. |

AI hỗ trợ viết luật được kiểm bằng các ca hình học tự tạo, biên ngưỡng và tích hợp evaluator trong tests/test_overlap.py, test_heading_pca.py, test_center_offset.py. Đã đối chiếu dữ liệu VF/camera trước giữ hoặc sửa cờ; 83 kiểm thử repo gần nhất đạt. Ca tự tạo chỉ kiểm code, không chứng minh chất lượng nhãn.

## Cổng QC vòng 2

| Phần v1 | Hộp tổng / ≤50 m | Cờ bản cuối | Căn cứ giữ cờ |
| --- | --- | --- | --- |
| L1 | 75 / 75 | 10: PCA 5, tâm 5 | s02f02/#7563; s05f12/#7615,#7634 và các ca chỉ quét một mặt/che khuất; đã đối chiếu camera. |
| L2 | 67 / 66 | 7: đáy 1, PCA 2, tâm 4 | #9212 nền heuristic trúng bụi; #9216,#9248 chỉ thấy một mặt; #9233,#9242,#9254 che khuất. #9247 đã sửa E3 ở K1. |
| L3 | 83 / 83 | 13: đáy 2, PCA 2, tâm 9 | s04f20/#7587,#7590 nền heuristic không trùng nền tại xe; PCA #7565,#7567 chỉ quét một mặt; K1 tinh chỉnh biên dọc theo số đo, K2 kiểm lại. |
| L4 | 86 / 84 | 13 | s05f46/#52019 nền heuristic -1,44 m do bồn hoa; mặt đường nguồn -1,88 m và đáy -1,79 m. Các cờ tâm/PCA do một mặt hoặc che khuất. |

Mỗi lượt V2 đã chạy checks.py trước bàn giao; cờ còn lại được đối chiếu và có lý do giữ. Một số ghi chú ban đầu gắn E3 cho tinh chỉnh dưới ngưỡng đã phân loại lại tại member_report_v0.md; audit hiện hành V2 còn 1 E3, không còn ca treo. Biên bản từng lượt giữ riêng trong local/, phần nộp sử dụng bảng này và audit gộp.
