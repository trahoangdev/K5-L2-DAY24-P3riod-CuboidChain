> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# Bàn giao R_OVERLAP · Tra · P3riod

**Phạm vi:** phần sprint script được giao cho Tra ở tab `03_KeHoach_240Phut`. `checks.py` hiện gồm **3 luật starter + rule_overlap = 4 luật**, chưa đạt tổng ít nhất 6 luật của bài lab. Anh tích hợp tiếp các luật của Long, Chung và Anh theo phân công; chưa thay thế `script_report.md` toàn nhóm.

## Hành vi và căn cứ

- Hàm `rule_overlap(box, ctx)` trả `['E6']` khi có hộp ID khác, cùng frame, **BEV-IoU > 0,30** và khoảng cao độ của hai hộp giao nhau. Nhãn tự sinh bởi runner là `R_OVERLAP`.
- Kiểm cả hai ID, kể cả khác lớp; một hộp chỉ nhận một E6 từ luật này dù chồng nhiều hộp. Đây là các hộp **cần xem lại**, chưa phải kết luận cả hai đều sai. Người kiểm xác nhận có cùng một vật trên camera/point cloud trước khi xóa hoặc sửa.
- Dùng `corners`, `clip`, `area` từ `scripts/prelabel.py` để tính giao chính xác của hình chữ nhật xoay. Không dùng bước loại nhanh chỉ dựa vào chiều dài trong `prelabel.bev_iou`: bước đó có thể bỏ sót hộp có chiều rộng lớn. Không sửa công cụ đo chi phí pre-label.
- Duyệt toàn bộ hộp cùng frame thay cho bán kính cố định 10 m để không bỏ qua hộp dài/rộng. Bỏ cặp không giao theo z nhằm giảm cờ nhầm ở hai tầng khác nhau. Trường hợp đúng ngưỡng 0,30 không gắn cờ; sai số số thực được so với dung sai 1e-12.
- Luật bám thao tác kiểm hộp trùng của [R-P3RIOD-07](guideline_v0.md). Ngưỡng cờ không tự thay đổi tiêu chí nhãn hay quyết định QC5. Nếu coach chọn Đơn B, cần đánh giá lại cặp hộp người/xe trước khi dùng luật cho vòng 2.

## Kiểm lại bằng ca tự tạo

Không sử dụng Data-VF hoặc Gold trong các kiểm thử sau. Tọa độ và ID đều tự tạo; kết quả này không được tính vào precision/recall của nhóm trên dữ liệu thực.

| Ca | Hình học / thay đổi | Kỳ vọng và kết quả |
| --- | --- | --- |
| Trùng hoàn toàn | Hai ID, cùng tâm/kích thước 4 × 2 m | IoU = 1; cả hai có E6 |
| Lệch dọc 1 m | Hai hộp 4 × 2 m, cùng yaw | IoU = 0,60; có E6 |
| Xoay 90° | Hai hộp 4 × 2 m, cùng tâm | IoU = 1/3; có E6 |
| Sát ngưỡng | IoU lần lượt 0,299 / 0,300 / 0,301 | Chỉ 0,301 có E6 |
| Chỉ chạm cạnh | Hai hộp 4 × 2 m, tâm cách 4 m theo chiều dài | IoU = 0; không cờ |
| Khác lớp, cùng hình học | Car / Truck trùng hoàn toàn | Có E6 để kiểm khả năng nhãn trùng/sai lớp |
| Khác tầng hoặc frame | Cùng footprint, tách z hoặc khác frame | Không cờ overlap |
| Footprint rộng | Hai hộp 2 × 20 m, tâm lệch 10 m theo chiều rộng | IoU = 1/3; có E6 |

Đã chạy **14 kiểm thử mới đạt** trong `tests/test_overlap.py`, gồm kiểm hàm hình học và gọi CLI `script_eval.py` từ thư mục làm việc khác. Ca tích hợp xác nhận runner nhận `R_OVERLAP`, đọc đúng snapshot `_T`/`_K1`, và nối đúng ID/mã E6. **11 kiểm thử công cụ có sẵn cũng đạt.** Nhóm kiểm setup CVAT chưa chạy đạt do Python hiện thiếu `cvat_sdk`.

Lệnh chạy lại từ gốc repo:

```powershell
python -X utf8 -m unittest discover -s tests -p test_overlap.py -v
python -X utf8 -m unittest discover -s tests -p test_tools.py -v
```

## Đo trên dữ liệu thật sau vòng 1

Đã tự sinh danh sách frame và SEED theo hướng dẫn BTC do Trà xác nhận; xem `session.md` và `schedule.csv`. Hiện chưa có snapshot hoặc audit vòng 1 trong repo. Vì vậy **recall và precision thực chưa đo**; không dùng kết quả tự tạo để điền số thay thế. Sau khi Anh tích hợp đủ luật và có hồ sơ vòng 1:

```powershell
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "THU_MUC_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

`THU_MUC_DATA_VF` phải chứa trực tiếp `sequence_01/lidar`, ..., `sequence_05/lidar`. Mở đúng snapshot ghi ở cột `snapshot` khi soi cờ không khớp audit. Bổ sung ít nhất một ca bắt đúng cho luật mới; nếu không có ca thật, giữ ví dụ tự tạo riêng như bảng trên và ghi rõ số ca có thật. Giữ `null` khi mẫu số bằng 0, báo cả tử/mẫu số.

**Giới hạn:** hộp của hai vật thật có thể chồng nhau khi bị che; hai hộp cùng một vật nhưng lệch nhiều hoặc tách z có thể bị bỏ sót. Luật không suy ra thiếu vật E5, không xác nhận lớp và không tự xóa nhãn. Chưa có căn cứ điều chỉnh guideline v0 hoặc lập CR dựa trên số lỗi thực.

**Cách kiểm lại phần hỗ trợ AI:** đối chiếu từng IoU với phép tính hình học độc lập, chạy các ca biên và kiểm tích hợp bằng snapshot tự tạo; khi có dữ liệu thật, người kiểm mở camera/point cloud để xác nhận từng cờ trước khi đưa vào báo cáo nhóm.
