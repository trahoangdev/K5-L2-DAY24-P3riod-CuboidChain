> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# Cổng QC Vòng 2 · Long · T L3

- Đầu vào: `snapshots/r1_L3_K2.csv` (83 hộp sau K2 của Trà); đầu ra: `snapshots/r2_L3_T.csv` (83 hộp, giữ nguyên ID và hình học). Không có thay đổi được chứng minh đủ chắc từ lượt rà soát này.
- Đã rà sáu frame `s04f43, s04f20, s03f36, s01f25, s02f48, s01f28` trên bảng đủ 7 camera và BEV; xem lần lượt 83 phiếu chiếu hộp lên ảnh, Top, Side và Front, gồm mặt trước `+X` và các vật mới `#7612–#7622` từ cuối Vòng 1.
- `checks.py`: 83 hộp, 13 cờ ở 11 hộp; không có cờ `R_SIZE`, `R_PTS`, `R_OVERLAP`, `R_GROUND_GHOST`. Các cờ dưới đây được giữ để người kiểm K1 đối chiếu độc lập.

| Cờ | Hộp | Kết quả soi và lý do giữ |
| --- | --- | --- |
| `R_HEADING_PCA` | `s02f48/#7565,#7567` | `#7565` thấy đuôi hatchback ở làn cùng chiều, đầu `+X` hướng xa camera; `#7567` ở phía bên kia dải phân cách, ảnh chỉ thấy phần xe xa. PCA không phân biệt được chiều 180°; không đảo hộp theo riêng cờ này. |
| `R_CENTER_OFFSET` | `s01f25/#7536,#7539,#7548,#7612`; `s02f48/#7619`; `s04f20/#7588,#7589,#7590,#7622` | Các phiếu camera/BEV cho thấy cụm điểm LiDAR chỉ tập trung ở mặt gần hoặc vật bị che; `#7612` là Bus bị xe trước che, `#7619` là Car chỉ có cụm điểm trước. Tâm hộp suy từ toàn thân hiện trên camera. Giữ cờ để K1 xem lại các biên. |
| `R_DAY` | `s04f20/#7587,#7590` | Ground heuristic từ cụm điểm lân cận không trùng mặt dưới hộp ở khu vực xe che nhau. Với `#7587`, ground ước tính khoảng `-1,21 m` trong khi đáy hộp khoảng `-1,79 m`; với `#7590`, ground khoảng `-0,88 m`, đáy khoảng `-1,94 m`. Ảnh camera không lộ trọn bánh/gầm để chốt mặt đường tại từng xe. Cần Trà kiểm độc lập trên Side/Front và camera trước khi chỉnh chiều cao. |

**Bàn giao:** `r2_L3_T.csv` cho Trà kiểm K1, sau đó Chung kiểm K2. Hai cờ `R_DAY` là điểm ưu tiên ở K1; biên bản này không coi chênh lệch đáy là đã được giải quyết.
