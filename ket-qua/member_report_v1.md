# Báo cáo cải thiện v1 · P3riod

**Người tổng hợp:** Long · **Trạng thái:** bản chuẩn bị; chưa có vòng 2, chưa thể kết luận cải thiện.

`audit_log_r2.csv` đã có đúng 14 cột theo mẫu, gồm `co_bi_script_co`, hiện **0 dòng ghi nhận**. `audit_report_r2.json` đã được sinh từ nhật ký rỗng với lịch vòng 2, không phải số đo chất lượng. Chưa có CR được duyệt hoặc kết quả Gold được bàn giao trong checkout này.

## Cơ sở so sánh và mức đạt mục tiêu

Dùng định nghĩa, đơn vị, mã lỗi, loại hộp, vùng ≤50 m và cách xác minh đã chốt trong `member_report_v0.md`. Ghi tử/mẫu số từng vòng. Nếu chọn chỉ số theo vai K1, phải nêu rõ phần việc đã đổi và số hộp/lớp/độ khó; không so số lỗi thô giữa hai phần việc khác nhau.

| Thành viên | Chỉ số & đơn vị đã chốt | V1 (tử/mẫu) | Mục tiêu V2 chốt trước vòng 2 | V2 (tử/mẫu) | Mức đạt mục tiêu |
| --- | --- | --- | --- | --- | --- |
| Tra | Chưa chốt | N/D | N/D | N/D | N/D |
| Anh | Chưa chốt | N/D | N/D | N/D | N/D |
| Long | Đề xuất E1 do T / 10 hộp xe ở snapshot T; chờ chốt sau audit V1 | N/D | N/D | N/D | N/D |
| Chung | Chưa chốt | N/D | N/D | N/D | N/D |

Theo rubric: `mức_đạt = clamp((V2 − V1)/(mục_tiêu − V1), 0, 1)` khi có số đo so sánh được và mục tiêu khác V1. Giữ nguyên, xấu đi hoặc thiếu số liệu được tính 0 khi chấm; số 0 do thiếu dữ liệu không chứng minh chất lượng không đổi. Điểm nhóm là `7 × trung bình mức_đạt của cả 4 người`, không bỏ người thiếu số khỏi mẫu số. Chưa báo điểm cải thiện thực tế ở bản chuẩn bị này.

## Vai và phần việc thay đổi

| Thành viên | T (giữ nguyên) | K1 V1 → V2 | K2 V1 → V2 |
| --- | --- | --- | --- |
| Tra | L1 | L4 → L3 | L3 → L1 |
| Anh | L2 | L1 → L4 | L4 → L2 |
| Long | L3 | L2 → L1 | L1 → L2 |
| Chung | L4 | L3 → L2 | L2 → L4 |

## Cổng QC và CR

Mỗi lượt T/K1/K2 chạy `checks.py` trên snapshot vừa lưu, ghi số cờ, ca đã xử lý, lý do giữ lại và `co_bi_script_co=co/khong` cho từng lỗi đã xác minh trong nhật ký. Giữ CSV cờ gắn đúng snapshot và ID; một cờ không tự trở thành một dòng lỗi audit. Chưa có số cờ vòng 2 hay CR `da_duyet` để tổng hợp.

## Ba kết luận cần điền sau khi đo

1. Chờ số V1/V2 của từng chỉ số cùng tử/mẫu số; chưa có kết luận tăng/giảm lỗi.
2. Chờ số lỗi K1 bỏ lọt/gây thêm hai vòng, có điều chỉnh phạm vi phần việc đã đổi.
3. Chờ CR đã duyệt, kết quả áp dụng và số đo liên quan; chưa thể gán hiệu quả cho luật PCA.

```powershell
$env:PYTHONUTF8 = '1'
./.venv/Scripts/python.exe scripts/long_audit_status.py
./.venv/Scripts/python.exe scripts/audit_report.py ket-qua/audit_log_r2.csv --schedule ket-qua/schedule_r2.csv --out ket-qua/audit_report_r2.json
```

Chỉ khóa v1 sau khi đủ `r2_L1..L4_K2.csv`; dùng cùng bộ đó cho QC5 và Gold. Không dùng dự đoán/ca tự tạo làm kết quả kiểm chéo hoặc kết quả Gold.
