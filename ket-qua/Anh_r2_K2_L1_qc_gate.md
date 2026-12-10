> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

﻿# Cổng QC Vòng 2 · Anh (`TV2`) · K2 cho `L1` (`r2_L1_K2.csv`)

- **Đầu vào:** `ket-qua/snapshots/r2_L1_K1.csv` (75 hộp, 6 frame L1).
- **Kiểm tra độc lập K2 (`luot=3`, `nguoi_kiem=Anh`, `tac_gia=Tra`):**
  - Rà soát hình học/đáy/nóc toàn bộ 75 hộp: **0 lỗi `R_DAY` (`|dg| ≤ 0,11 m`)**, **0 `R_SIZE`**, **0 `R_PTS`**, **0 `R_OVERLAP`**, **0 `R_GROUND_GHOST`**, **0 hộp cắt nóc/đáy**.
  - **10 cờ giữ lại có căn cứ** (`5 R_HEADING_PCA`: `s02f02/7563`, `s03f44/7652`, `s03f50/7654`, `s05f12/7615`, `s05f12/7634`; `5 R_CENTER_OFFSET`: `s03f50/7601`, `s05f12/7628`, `s05f12/7634`, `s05f44/7645`, `s05f44/7661`): toàn bộ là cờ nhầm do chỉ thấy 1 mặt hoặc che khuất đã xác minh BEV.
- **Kết quả:** **0 dòng lỗi mới** trong `ket-qua/audit_log_r2_L1_K2_Anh.csv`; khóa `ket-qua/snapshots/r2_L1_K2.csv` (75 hộp) làm bản `v1` của `L1` để nghiệm thu QC 5.
