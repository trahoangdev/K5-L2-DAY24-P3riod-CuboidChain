# Báo cáo Đối chiếu Gold Ẩn · Nhóm P3riod · Day 24

**Người tổng hợp:** Hoàng Quốc Chung (`Chung` · QA Lead) · **Ngày:** 10/12/2026  
**Phạm vi:** Bộ nhãn v1 khóa từ `ket-qua/snapshots/r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`, `r2_L4_K2.csv` (24 frame · `SEED=202624` · bán kính `≤ 50 m`, không chứa file Gold trong fork Public).

---

## 1. Trạng thái đối chiếu Gold ẩn của Coach

- Tại thời điểm khóa hồ sơ nộp cuối ngày, **Coach chưa công bố bảng số liệu Gold ẩn** cho nhóm `P3riod` (không sử dụng nguồn Gold ngoài buổi theo quy định `RUBRIC.md`).
- Toàn bộ phân bố lớp của bộ nhãn v1 (`≤ 50 m`) chuẩn bị gửi Coach đối chiếu: **308 hộp** (`238 Car`, `37 Cyclist`, `22 Truck`, `7 Pedestrian`, `4 Bus`; có mặt đủ cả 5 lớp VF).

| Lớp VF | Số hộp bộ v1 (`≤ 50 m`) | Số hộp Gold | TP | FP | FN | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Car | 238 | *(chờ Coach mở Gold)* | — | — | — | — | — | — |
| Cyclist | 37 | *(chờ Coach mở Gold)* | — | — | — | — | — | — |
| Truck | 22 | *(chờ Coach mở Gold)* | — | — | — | — | — | — |
| Pedestrian | 7 | *(chờ Coach mở Gold)* | — | — | — | — | — | — |
| Bus | 4 | *(chờ Coach mở Gold)* | — | — | — | — | — | — |
| **Tổng / Weighted F1** | **308** | *(chờ Coach mở Gold)* | — | — | — | — | — | *(chờ Coach)* |

### Chỉ số hình học & chuyển tiếp chờ đối chiếu từ bảng Coach
- **Hướng đầu (`yaw > 90°`):** chờ bảng Coach *(nhóm đã chủ động sửa `12/13` ca ngược đầu `180°` trong V1 theo `CR-01`)*.
- **Sai số đáy trung bình (`≤ 0,20 m`) & kích thước tương đối (`≤ 15%`):** chờ bảng Coach *(đã hạ `29` lỗi `E2` ở V1 và thực thi kiểm đồng thời `bottom` vs `ground_z` và `top` vs `z98` theo `CR-02`)*.
- **Chuyển tiếp `T → K1` và `K1 → K2` so với Gold (`bắt thật` / `gây thêm` / `bỏ lọt`):** cập nhật ngay khi Coach chiếu bảng kết quả trên bộ `r2_L1..L4_K2.csv` đã khóa.

---

## 2. Ba nhận xét có số liệu từ dây chuyền `r0 → V1 → V2` (đối chiếu trước mở Gold)

1. **Lỗi còn rủi ro cao nhất sau bản v1 và biện pháp kiểm soát:**
   - Trong `audit_log_r1.csv` (**104 dòng**), 3 nhóm lỗi lớn nhất là **`E2` sai đáy (`29/104 = 27,9%`)**, **`E5` thiếu vật (`16/104 = 15,4%`, gồm `9` ca nặng `≤ 30 m`)** và **`E1` ngược đầu (`13/104 = 12,5%`, `12/13` là ngược `180°`)**.
   - Sang Vòng 2, cổng QC 7 luật (`checks.py`) và `CR-01..CR-04` đã giảm mạnh lỗi đáy (`E2` của Anh giảm từ `3/66` xuống `0/66`, `E5` nguồn `T` của Chung giảm từ `5/89` xuống `0/84`), nhưng nhóm rủi ro còn lại khi so Gold là các hộp **che khuất 1 mặt (`occluded=1`)** ở xa `30–50 m` (nơi 7 luật còn cờ giả ở `R_CENTER_OFFSET` / `R_HEADING_PCA`) và vật nhỏ bị bụi cây/xe gần che.

2. **Thao tác kiểm gây thêm lỗi (`đúng → sai`) đã ghi nhận & cách phòng tránh:**
   - Trong dây chuyền nội bộ đã phát hiện rõ **1 ca `nguon_loi=K1` gây thêm lỗi ở V1** (`L4 · s01f44/#52038`: K1 chỉnh hộp mới làm đáy chìm/lệch nền, bị K2 Anh bắt lại) và **3 ca `E3` cắt nóc ở V2 trên `L2`** (`s03f16/#9286` cắt 8 điểm đỉnh, `s04f45/#9267` cắt 16 điểm nóc SUV, `s03f10/#9247` nâng toàn hộp làm nóc vượt cụm điểm `0,53 m` — đều phát sinh khi dời cả hộp theo trục `z` mà không soi lại `top` vs `z98`, và cả 3 đều `co_bi_script_co=khong`).
   - **Cách phòng tránh (`CR-02`):** khi hạ/nâng hộp sửa `E2`, luôn kiểm đồng thời `bottom` với mặt đường cục bộ và `top` với `z98` trên góc nhìn Side/Front; không sửa mù theo 1 cờ script đơn lẻ.

3. **Hiện tượng "đồng thuận ≠ đúng" (lỗi từ `r0` đi lọt qua `T` và `K1`):**
   - Trong Vòng 1, có **`7/12` ca ngược đầu `180°` (`E1` nặng)** từ pre-label `r0` đi lọt qua cả lượt Tác giả `T` lẫn lượt `K1` mới bị phát hiện ở `K2` (ví dụ `L2 · s02f18/#9233`, `s03f16/#9252`, `s03f16/#9257` và `L3 · s01f25/#7542`, `s03f36/#7571`, `s04f20/#7580`), và riêng `L3` còn **11 vật thật (`E5`)** lọt tới tận `K2` (`1 Bus` 279 điểm, `1 Truck` 109 điểm, `3 Cyclist`, `2 Pedestrian`, `4 Car`).
   - Nguyên nhân gốc: cả `T` và `K1` cùng dựa vào pre-label `r0` và `R_HEADING_PCA` (vốn bất biến góc `180°`, recall `E1` chỉ đạt `1/13 = 7,7%`). Bài học: **không có dòng lỗi trong audit không đồng nghĩa nhãn đã đúng** — bắt buộc quét độc lập 7 ảnh camera cho từng frame (`CR-01`, `CR-03`) và chốt nghiệm thu bằng quét frame `E5` ở Phiếu QC 5.
