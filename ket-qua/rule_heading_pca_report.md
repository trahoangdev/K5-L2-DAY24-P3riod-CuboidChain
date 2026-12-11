# R_HEADING_PCA · Long · Báo cáo triển khai

## Luật và giới hạn

`rule_heading_pca` trong `checks.py` gắn nghi vấn **E1** cho **Car/Truck/Bus**, `l/w ≥1,6`, có **≥15 điểm hữu hạn trong hộp**. Tính covariance XY, lấy vector riêng ứng với trị riêng lớn nhất và so với trục yaw của hộp. Gắn cờ khi góc trục nhỏ nhất **>30°**. Tên cờ tự khám phá là `R_HEADING_PCA`.

Trục PCA không có đầu/đuôi: dùng `abs(dot)` nên yaw và yaw+180° được xem như cùng trục. Không dùng luật này để kết luận xe quay ngược đầu. Không kiểm Pedestrian/Cyclist. Điểm trùng nhau hoặc covariance gần đẳng hướng (tỷ số trị riêng **<1,5**) không có hướng đủ tin cậy nên bỏ qua. Ngưỡng 1,5 là điều kiện kỹ thuật để tránh chọn trục ngẫu nhiên, không thay tiêu chí hướng đầu của guideline.

Chỉ thấy mặt trước/sau, bị che một phần hoặc lọt điểm của vật khác đều có thể khiến trục PCA sai. Ngay cả tỷ số trị riêng cao cũng không chứng minh đó là trục dài của vật. Cờ không tự xoay hộp, không tự xác định mức `nang/chinh`, không tự ghi lỗi vào audit. Vẫn cần camera và các view LiDAR.

## Kiểm thử bằng dữ liệu tự tạo

`tests/test_heading_pca.py`: **9 bài kiểm thử**, gồm hướng trùng/180°, biên 30°, quay toàn cảnh, biên 14/15 điểm và l/w=1,6, giới hạn lớp, covariance đẳng hướng/0, điểm ngoài hộp, điểm không hữu hạn và chạy xuyên qua `script_eval.py` trên snapshot T/K1 có tiền tố phần việc.

Ca tích hợp tự tạo có 1 nghi vấn E1 ở snapshot T, đã sửa hướng ở K1; evaluator tìm đúng `R_HEADING_PCA` và nối đúng dòng audit lượt 2. Các số của ca tự tạo chỉ kiểm logic phần mềm, không đưa vào precision/recall của nhóm trên Data-VF. Kết quả kiểm thử toàn repo gần nhất được ghi tại submission_status.md.

## Chạy trên pre-label L3 thật, chưa được người kiểm

Nguồn: `snapshots/r0_L3.csv`, 79 hộp. Có **4 cờ PCA**, trên đúng ID CVAT:

| Frame | ID | Số điểm | Góc lệch trục | Tỷ số trị riêng |
| --- | ---: | ---: | ---: | ---: |
| s01f28 | 7563 | 46 | 86,54° | 13,281 |
| s02f48 | 7565 | 229 | 79,83° | 1,957 |
| s02f48 | 7567 | 87 | 31,37° | 2,294 |
| s03f36 | 7577 | 111 | 60,80° | 3,518 |

Các số trong bảng là cờ trên r0 tại thời điểm phát triển, không phải lỗi E1 được xác nhận. LiDAR thường chỉ thấy một mặt; không đảo yaw theo PCA. Kết quả cuối đã đo trên T/K1 của đủ 4 phần việc: vòng 1 R_HEADING_PCA có 34 cờ, 1 khớp audit E1; recall E1 là 1/13. Vòng 2 không có E1 audit nên recall E1 null; xem [script_report.md](script_report.md) và script_eval_r1/r2.json.

Ví dụ giới hạn trên bản cuối L1: s02f02/#7563, s03f44/#7652, s03f50/#7654, s05f12/#7615,#7634. Biên bản Anh_r2_K2_L1_qc_gate.md ghi cờ được giữ sau đối chiếu một mặt/che khuất; PCA không phân biệt yaw+180°.

## Cách chạy

```powershell
$env:PYTHONUTF8 = '1'
./.venv/Scripts/python.exe -m unittest discover -s tests -p 'test_heading_pca.py' -v
./.venv/Scripts/python.exe ket-qua/checks.py ket-qua/snapshots/r0_L3.csv --data-vf data/Data-VF --out local/flags_r0_L3.csv
./.venv/Scripts/python.exe scripts/bev_viz.py local/flags_r0_L3.csv --snapshot ket-qua/snapshots/r0_L3.csv --data-vf data/Data-VF --checks ket-qua/checks.py --out local/bev_r0_L3
```

Mã và kiểm thử được AI hỗ trợ soạn; đã chạy ca tự tạo, kiểm tra tích hợp evaluator và xem các ca gắn cờ thật nêu trên. Biên bản cổng QC hai vòng và audit nguồn ghi riêng việc kiểm nhãn; ca tự tạo không chứng minh chất lượng nhãn.
