# Slide 4 · Sprint Script & Cổng QC (`Anh` — Script Lead)

*(Chỉ dùng bảng và số liệu — không chèn ảnh camera, ảnh CVAT hay ảnh BEV.)*

## Thông điệp chính
- Xây dựng **`ket-qua/checks.py` gồm 7 luật** (3 luật starter + 4 luật mới: `R_OVERLAP`, `R_HEADING_PCA`, `R_CENTER_OFFSET`, `R_GROUND_GHOST`), vượt yêu cầu `≥ 6` luật.
- Trên **8 snapshot trước lượt kiểm Vòng 1** (`88` lỗi audit đối chiếu được, `16` lỗi `E5` ngoài mẫu):
  - **Tổng Recall:** `32 / 88` = **`36,4%`** · **Precision tối thiểu:** `32 / 130` = **`24,6%`**.

## Bảng hiệu quả theo luật (Vòng 1 — đủ 8/8 lượt)
| Luật | Mã lỗi | Số cờ | Khớp audit | Recall theo mã lỗi | Precision tối thiểu |
| --- | --- | ---: | ---: | ---: | ---: |
| `R_DAY` | `E2` | 44 | 24 | `24/29` (**82,8%**) | `24/44` (**54,5%**) |
| `R_SIZE` | `E3` | 6 | 4 | `4/7` (**57,1%**) | `4/6` (**66,7%**) |
| `R_CENTER_OFFSET` | `E7` | 46 | 3 | `3/4` (**75,0%**) | `3/46` (**6,5%**) |
| `R_HEADING_PCA` | `E1` | 34 | 1 | `1/13` (**7,7%**) | `1/34` (**2,9%**) |
| `R_PTS`, `R_OVERLAP`, `R_GROUND_GHOST` | `E6` | 0 | 0 | `0/12` (**0,0%**) | `null` (`0/0`, đã test ca tự tạo) |

## Kết luận vận hành Cổng QC Vòng 2
- **Bắt tốt nhất:** `R_DAY` (`82,8%` recall, `54,5%` precision) và `R_SIZE` (`66,7%` precision) giúp chặn gần hết lỗi đáy/kích thước trước khi chuyền K1.
- **Nguồn cờ nhầm chính:** `R_HEADING_PCA` trên mặt phẳng đầu/đuôi xe tải (`s05f12/7657`), `R_CENTER_OFFSET` trên xe che khuất 1 mặt (`s03f50/7601`), `R_DAY` sát dải phân cách (`s05f46/52019`).
- **Hành động Vòng 2:** Dùng `checks.py` làm cổng QC bắt buộc trước khi lưu từng snapshot `r2_*`; mọi cờ thật sửa ngay, cờ nhầm ghi bằng chứng giữ lại trong `audit_log_r2.csv`.
