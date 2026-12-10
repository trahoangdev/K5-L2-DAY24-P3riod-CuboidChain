> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# Cổng QC Vòng 2 · Long · K2 L2

- Đầu vào `snapshots/r2_L2_K1.csv` (67 hộp, 66 hộp trong 50 m); đầu ra `snapshots/r2_L2_K2.csv` (giữ 67 ID).
- Kiểm lại hai hộp Chung sửa ở K1: `s03f16/#9286` (Cyclist) có nóc `+0,46 m`, đáy gần nền `-1,35 m`; `s04f45/#9267` (Car) có nóc `-0,12 m`, đáy `-1,84 m`. Camera và Side/Front xác nhận hai chỉnh sửa hợp lệ; không thấy lỗi thoái lui từ K1 ở hai hộp này.
- Kiểm tiếp hai hộp Anh chỉnh ở T: `s04f54/#9290` hợp lý (đáy `-1,91 m`, nền khoảng `-1,95 m`, nóc `-0,31 m`); `s03f10/#9247` có nóc hộp `+0,508 m` trong khi 381 điểm LiDAR trong footprint có `z98=-0,026 m`, không điểm nào trên `-0,026 m`. Camera cũng cho thấy mặt trên hộp vượt nóc xe. Lỗi `E3` nguồn T do lượt T nâng cả hộp 0,25 m mà giữ nguyên chiều cao. K2 giữ đáy `-1,878 m` sát nền, hạ nóc xuống `+0,080 m` (`z=-0,899 m`, `h=1,958 m`). Nhật ký: `audit_log_r2_L2_K2_Long.csv` (1 dòng, script không cờ).
- `checks.py` sau sửa: 66 hộp trong 50 m, 7 cờ giống đầu vào K1. Các cờ ở `#9212` (nền chịu ảnh hưởng bụi cây), `#9216,#9248` (PCA chỉ quét một mặt), `#9233,#9242,#9254` (LiDAR quét một mặt / bị che) đã được Chung giải trình tại `Chung_r2_qc_gate.md`. Không còn cờ ở `#9247`.

K2 L2 hoàn tất; gửi snapshot và nhật ký để gộp audit Vòng 2.
