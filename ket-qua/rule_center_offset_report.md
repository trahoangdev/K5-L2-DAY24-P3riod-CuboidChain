> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# Bàn giao R_CENTER_OFFSET · Chung (TV4) · P3riod

**Phạm vi:** luật mới #3 được giao cho Chung (`TV4 · QA Lead`) ở tab `03_KeHoach_240Phut`. Đã tích hợp vào [checks.py](checks.py) cùng 3 luật starter và các luật của Tra, Long, Anh (tổng **7 luật ≥ 6 luật**: `R_DAY`, `R_SIZE`, `R_PTS`, `R_OVERLAP`, `R_HEADING_PCA`, `R_CENTER_OFFSET`, `R_GROUND_GHOST`). Tài liệu này là ghi chú bàn giao luật, chưa thay thế `script_report.md` toàn nhóm.

## Hành vi và căn cứ thiết kế

- Hàm `rule_center_offset(box, ctx)` trả về `["E7"]` (nhãn cờ tự sinh `R_CENTER_OFFSET`) khi độ lệch tâm ngang hiệu dụng của cụm điểm trên mặt đất vượt **0,35 m** (so sánh chặt `>` với dung sai số thực `1e-12`), yêu cầu tối thiểu **12 điểm** trên mặt đất trong hộp.
- **Lọc điểm mặt đất:** chỉ lấy các điểm trong hộp có `z > ground_z + 0,25 m` (nếu `ctx.ground_z(box)` trả `None`, dùng dự phòng `bottom + 0,25 m`). Hộp dưới 12 điểm trên nền không gắn cờ `E7` (để `R_PTS` / `R_GROUND_GHOST` xử lý).
- **Khử cờ nhầm do tự che khuất một mặt của LiDAR (view-aware):**
  - Thử nghiệm đối chiếu trên 90 hộp pre-label `r0_L4.csv`: nếu so thẳng khoảng cách trung vị điểm `(median X, median Y)` tới tâm hộp với ngưỡng `0,35 m`, luật báo nhầm **67/90 hộp (74,4%)** vì cảm biến LiDAR đặt tại `(0, 0)` chỉ quét được mặt gần của xe, làm mật độ điểm lệch về phía cảm biến.
  - Để khắc phục, luật đổi sang hệ trục cục bộ `(u, v)` theo `yaw` của hộp, lấy trung điểm bền vững của phân vị thứ 5 và 95 (`(p5 + p95) / 2`) và so với hướng tia nhìn từ tâm hộp về cảm biến `(0, 0)`:
    - Nếu cụm điểm lệch **ra xa cảm biến** (`mid · s_axis ≤ 0`) hoặc dọc theo trục gần vuông góc với tia nhìn (`|s_axis| / r < 0,35`, khoảng ±20° quanh góc vuông), tính toàn bộ `|mid|`.
    - Nếu cụm điểm lệch **về phía cảm biến** dọc theo trục hướng về cảm biến, chỉ tính **khoảng trống phía mép gần cảm biến** (`near_gap = max(0, dim/2 - cực_trị_gần)`), tránh gắn cờ nhầm các xe chỉ thấy cản trước/sau.
  - Kết quả thử trên 90 hộp pre-label `r0_L4.csv` giảm từ **67/90** xuống còn **5/90 hộp (5,6%)** cần soi lại (`s01f44 #51940, #51947, #51948`; `s01f47 #51965`; `s01f56 #51981`). Đây chỉ là kiểm đầu vào `r0`, không phải `precision`/`recall` vòng 1.
- Luật bám tiêu chí kiểm lệch tâm [R-P3RIOD-06](guideline_v0.md) (`> 0,30 m` phải soi `E7`) và chỉ gắn cờ để người kiểm xác minh trên camera/BEV.

## Kiểm lại bằng ca tự tạo

Không dùng dữ liệu Data-VF hay Gold trong bộ unit test. Các ca tự tạo nằm tách biệt ngoài chỉ số `recall`/`precision` thực của nhóm:

| Ca tự tạo | Cấu hình điểm / hộp | Kỳ vọng và kết quả |
| --- | --- | --- |
| Cụm đối xứng đúng tâm | 20 điểm đối xứng quanh `(15, 0)` | `offset = 0,00 m`; không cờ |
| Thưa điểm trên nền | 10 điểm (< 12) lệch ngang 0,60 m | `None`; không cờ |
| Điểm nền lệch bên trong hộp | 20 điểm vật đúng tâm + 24 điểm nền lệch 0,80 m | Lọc sạch điểm nền; không cờ |
| Lệch ngang (vuông góc tia nhìn) | Cụm dịch `+0,45 m` theo trục `y` | Gắn cờ `E7` |
| Lệch ra xa cảm biến | Cụm dồn nửa xa `+0,80 m` (nửa gần trống) | Gắn cờ `E7` |
| Tự che khuất mặt cản gần | Điểm tập trung sát mép gần `[13,02; 13,40]`, tâm `y` chuẩn | Không cờ nhầm |
| Hở mép gần > 0,35 m | Điểm nằm ở `[13,80; 14,40]`, hở 0,80 m từ mép `13,00` | Gắn cờ `E7` |
| Biên ngưỡng chặt | Dịch ngang `0,349 / 0,350 / 0,351 m` | Chỉ `0,351 m` gắn cờ `E7` |
| Hộp xoay `yaw = π/2` | Hộp tại `(0, 20)` dịch ngang 0,50 m vs cản gần | Dịch ngang cờ `E7`; cản gần không cờ |
| Thiếu nền `ground_z = None` | Không có vành đai điểm nền xung quanh | Dùng dự phòng `bottom + 0,25 m`; cờ `E7` |
| Tích hợp `script_eval.py` | Snapshot `_T` + `_K1` tự tạo, audit `E7` | `R_CENTER_OFFSET`: 1 cờ, 1 khớp (`precision_toi_thieu = 1,0`) |

Lệnh chạy lại kiểm thử từ gốc repo:

```powershell
python -X utf8 -m unittest discover -s tests -p test_center_offset.py -v
```

## Giới hạn & lưu ý khi dùng thực tế

- Nếu một hộp bị dịch **ra xa cảm biến** quá mạnh khiến phần lớn điểm vật thật rơi ra ngoài hộp (`points_in_box` cắt mất), luật chỉ nhìn thấy các điểm nằm trong hộp; cần kết hợp kiểm bằng mắt / `bev_viz.py` ở bước soi cờ.
- Vật bị xe khác che một nửa theo phương ngang (`occluded = 1`) vẫn có thể bị gắn cờ; người kiểm cần đối chiếu camera trước khi sửa hoặc ghi lý do giữ lại ở cổng QC vòng 2.
- **Cách kiểm lại phần hỗ trợ AI:** kiểm chứng độc lập công thức tọa độ cục bộ `(u, v)` và góc nhìn bằng 11 unit test biên tự tạo, đồng thời đối chiếu độ nhiễu trên 90 hộp `r0_L4.csv` (giảm 67/90 → 5/90 cờ) trước khi đưa vào đo thật bằng `scripts/script_eval.py` sau vòng 1.
