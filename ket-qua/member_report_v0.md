# Báo cáo điểm yếu v0 · P3riod

**Người tổng hợp:** Long · **Trạng thái:** bản chuẩn bị, chưa có audit vòng 1 để kết luận điểm yếu.

Đã khởi tạo `audit_log_r1.csv` đúng 13 cột và chạy `scripts/audit_report.py` ra `audit_report_r1.json`. Nhật ký hiện có **0 dòng ghi nhận**; hai mảng kết quả rỗng có nghĩa là **chưa có bằng chứng**, không phải nhóm không mắc lỗi. Tỷ lệ đầy đủ bằng chứng là `null` (mẫu số 0), chưa thể xác nhận đạt ngưỡng 90%.

## Bảng 1 · Mã lỗi × tác giả

`N/D` = chưa đo. Bảng chỉ được điền từ audit đã xác minh, không từ cờ script hay pre-label r0. `audit_report.py` đếm nguồn `T`; không quy lỗi nguồn `PL` hoặc `K1` cho tác giả.

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tra | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D |
| Anh | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D |
| Long | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D |
| Chung | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D |

## Bảng 2 · K1 bỏ lọt và lỗi gây thêm

K1 bỏ lọt: dòng `luot=3`, nguồn `T/PL`, gán về K1 của phần việc theo `schedule.csv`; xem `loi_con_ton_sau_k1` trong JSON. Gây thêm: dòng `luot=3`, nguồn `K1`, tổng hợp riêng từ audit; JSON hiện tại không có cột gây thêm. Một lỗi cùng frame/ID/mã/nguồn chỉ tính một lần trong phạm vi cùng vòng/phần việc. E5 chưa có ID cần đối chiếu vị trí trong ghi chú trước khi gộp.

| K1 | Phần việc V1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tra | L4 | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D |
| Anh | L1 | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D |
| Long | L2 | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D |
| Chung | L3 | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D | N/D |

## Mỗi người một điểm yếu, một hành động

Chưa xác định điểm yếu cá nhân khi chưa có audit. Mỗi người tự chọn mã lỗi và chốt mục tiêu có số **trước vòng 2**; không tự điền thay xác nhận của thành viên.

| Thành viên | Điểm yếu V1 có số | Hành động V2 | Chỉ số, tử số/mẫu số, mục tiêu |
| --- | --- | --- | --- |
| Tra | Chờ audit V1 | Chờ tự chốt | Chờ số đo và mục tiêu |
| Anh | Chờ audit V1 | Chờ tự chốt | Chờ số đo và mục tiêu |
| Long | Chờ audit V1; 4 cờ PCA r0 chưa phải 4 lỗi E1 | Dự kiến đối chiếu camera cho hướng đầu từng hộp xe; xem lại cả cờ PCA và ca quay 180° PCA không bắt được | Đề xuất lỗi E1 do T / 10 hộp xe ở snapshot T. Ghi số hộp xe thực tế từng vòng; chốt mục tiêu sau V1 |
| Chung | Chờ audit V1 | Chờ tự chốt | Chờ số đo và mục tiêu |

Nếu chọn tỷ lệ lỗi, dùng `10 × số lỗi xác minh / số hộp đủ điều kiện đã kiểm` và giữ cùng định nghĩa/đơn vị hai vòng. Không lấy 6 frame làm mẫu số hộp. Với E5, dùng một cơ sở quét frame/vật có thể đối chiếu được và ghi riêng; không trộn với tỷ lệ lỗi trên hộp đã có.

## Lỗi lặp lại và CR

Chưa có lỗi lặp lại đã xác minh hoặc CR đã duyệt để dẫn chứng. Chuyển các ca thật kèm `frame,box_id`, số đo và Rule ID cho Tra khi có audit; chỉ áp dụng CR được Coach duyệt. Ngưỡng gắn cờ PCA không tự thay guideline v0.

## Cập nhật khi nhận đủ vòng 1

```powershell
$env:PYTHONUTF8 = '1'
./.venv/Scripts/python.exe scripts/long_audit_status.py
./.venv/Scripts/python.exe scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
./.venv/Scripts/python.exe -m labkit --checkpoint round-1
```

Đối chiếu `snapshot_inventory.csv`: hiện nhận 5/28 snapshot — r0 L1/L2/L3 và T L2/L3. Vòng 1 còn thiếu 11 snapshot, gồm mọi bản K1/K2; chưa có dòng audit thật để lập hai bảng kết quả ở trên. Long đã chuẩn bị ghi chú K1 L2 trong `L2_K1_review_notes.md`, chưa lưu lượt K1 tại máy Anh. Không chép r0/T làm snapshot của người kiểm. Báo cáo dùng phản hồi nghề nghiệp, không xếp hạng người kiểm.
