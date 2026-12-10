> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# Cổng QC Vòng 2 · Long · K1 L1

- Đầu vào `snapshots/r2_L1_T.csv` (75 hộp của Trà); đầu ra `snapshots/r2_L1_K1.csv` (75 hộp, giữ nguyên ID và hình học). Nhật ký K1 có 0 lỗi xác minh.
- Đối chiếu năm hộp Trà chỉnh `#7577, #7581, #7587, #7610, #7617` trên camera, Top, Side và Front: biên đáy sát mặt đường, nóc bao cụm điểm vật; đầu `+X` đúng chiều vật trên ảnh. Soi lại Bus `#7573`, Truck `#7648` và hộp bị che `#7634`; không xác nhận lỗi mới.
- Chạy `checks.py` cho 75 hộp: 10 cờ, giống hệt cổng QC lượt T của Trà (`Tra_r2_qc_gate.md`), gồm 5 `R_HEADING_PCA` và 5 `R_CENTER_OFFSET`. Không có cờ `R_DAY`, `R_SIZE`, `R_PTS`, `R_OVERLAP`, `R_GROUND_GHOST`. Giữ các cờ ở xe bị che hoặc LiDAR chỉ quét một mặt; không đảo hướng theo PCA vì thuật toán không phân biệt 180°. Các ID và lý do riêng từng nhóm đã ghi tại biên bản của Trà.
- Bàn giao `r2_L1_K1.csv` cho Anh kiểm K2, đặc biệt kiểm độc lập các hộp bị che và năm hộp mới chỉnh.
