> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# R_HEADING_PCA · Long · Báo cáo triển khai

## Luật và giới hạn

`rule_heading_pca` trong `checks.py` gắn nghi vấn **E1** cho **Car/Truck/Bus**, `l/w ≥1,6`, có **≥15 điểm hữu hạn trong hộp**. Tính covariance XY, lấy vector riêng ứng với trị riêng lớn nhất và so với trục yaw của hộp. Gắn cờ khi góc trục nhỏ nhất **>30°**. Tên cờ tự khám phá là `R_HEADING_PCA`.

Trục PCA không có đầu/đuôi: dùng `abs(dot)` nên yaw và yaw+180° được xem như cùng trục. Không dùng luật này để kết luận xe quay ngược đầu. Không kiểm Pedestrian/Cyclist. Điểm trùng nhau hoặc covariance gần đẳng hướng (tỷ số trị riêng **<1,5**) không có hướng đủ tin cậy nên bỏ qua. Ngưỡng 1,5 là điều kiện kỹ thuật để tránh chọn trục ngẫu nhiên, không thay tiêu chí hướng đầu của guideline.

Chỉ thấy mặt trước/sau, bị che một phần hoặc lọt điểm của vật khác đều có thể khiến trục PCA sai. Ngay cả tỷ số trị riêng cao cũng không chứng minh đó là trục dài của vật. Cờ không tự xoay hộp, không tự xác định mức `nang/chinh`, không tự ghi lỗi vào audit. Vẫn cần camera và các view LiDAR.

## Kiểm thử bằng dữ liệu tự tạo

`tests/test_heading_pca.py`: **9 bài kiểm thử**, gồm hướng trùng/180°, biên 30°, quay toàn cảnh, biên 14/15 điểm và l/w=1,6, giới hạn lớp, covariance đẳng hướng/0, điểm ngoài hộp, điểm không hữu hạn và chạy xuyên qua `script_eval.py` trên snapshot T/K1 có tiền tố phần việc.

Ca tích hợp tự tạo có 1 nghi vấn E1 ở snapshot T, đã sửa hướng ở K1; evaluator tìm đúng `R_HEADING_PCA` và nối đúng dòng audit lượt 2. Các số của ca tự tạo chỉ kiểm logic phần mềm, không đưa vào precision/recall của nhóm trên Data-VF. Bộ kiểm thử repo sau thay đổi: **43/43 đạt** với `PYTHONUTF8=1`.

## Chạy trên pre-label L3 thật, chưa được người kiểm

Nguồn: `snapshots/r0_L3.csv`, 79 hộp. Có **4 cờ PCA**, trên đúng ID CVAT:

| Frame | ID | Số điểm | Góc lệch trục | Tỷ số trị riêng |
| --- | ---: | ---: | ---: | ---: |
| s01f28 | 7563 | 46 | 86,54° | 13,281 |
| s02f48 | 7565 | 229 | 79,83° | 1,957 |
| s02f48 | 7567 | 87 | 31,37° | 2,294 |
| s03f36 | 7577 | 111 | 60,80° | 3,518 |

Đã xem hình BEV/Side của bốn ca: nhiều điểm tập trung ở mặt ngắn/miền quan sát hẹp, nên chưa xác nhận đây là bốn lỗi E1. Tất cả giữ trạng thái `chua_xac_minh` trong `L3_review_queue.csv`. Chưa có audit V1 có ID đối chiếu nên **recall và precision trên nhãn thật chưa đo (`null`)**. Không chạy evaluator trên r0 hoặc K2 để thay cho T/K1.

Khi có đủ đầu vào, Script Lead chạy evaluator trên T/K1 của **cả 4 phần việc**, nối audit theo lịch đúng vòng; mở từng cờ chưa khớp audit trước khi kết luận cờ nhầm. Đã ghép cập nhật từ `main`: giữ bản PCA đã kiểm thử của Long, nhận thêm helper lọc điểm trên nền cùng `rule_center_offset` và `rule_ground_ghost` do nhóm tích hợp. Hiện `checks.py` có **7 luật**; 43 kiểm thử repo sau ghép đều đạt. Việc ghép không đổi guideline v0 hoặc coi cờ là lỗi đã xác nhận.

Trên T L3 (74 hộp): 2 cờ PCA; trên T L2 (66 hộp trong 50 m): 2 cờ PCA. Các số này là cờ trên snapshot chưa qua người kiểm, không phải recall/precision cuối. Chi tiết trường hợp không nên xoay theo PCA trong `L3_recheck_report.md` và `L2_K1_review_notes.md`.

## Cách chạy

```powershell
$env:PYTHONUTF8 = '1'
./.venv/Scripts/python.exe -m unittest discover -s tests -p 'test_heading_pca.py' -v
./.venv/Scripts/python.exe ket-qua/checks.py ket-qua/snapshots/r0_L3.csv --data-vf data/Data-VF --out local/flags_r0_L3.csv
./.venv/Scripts/python.exe scripts/bev_viz.py local/flags_r0_L3.csv --snapshot ket-qua/snapshots/r0_L3.csv --data-vf data/Data-VF --checks ket-qua/checks.py --out local/bev_r0_L3
```

Mã và kiểm thử được AI hỗ trợ soạn; đã chạy ca tự tạo, kiểm tra tích hợp evaluator và xem các ca gắn cờ thật nêu trên. Phần xác minh nhãn/camera và xác nhận của người kiểm chưa hoàn tất.
