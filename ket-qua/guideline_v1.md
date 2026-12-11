# Guideline v1 · nhóm tự chốt theo hướng dẫn Labcoach

**Người soạn:** Hoàng Trọng Trà (`Tra`) · **Phiên bản chốt:** `v1-self-reviewed` (nhóm đã dùng thử ở Vòng 2, từ bản cuối Vòng 1 `r1_L<n>_K2.csv` theo `ket-qua/schedule_r2.csv`).

> **Chốt ngày 11/12/2026:** Người nộp truyền đạt Labcoach yêu cầu “hãy tự làm”. P3riod tự duyệt CR-01..04 và tự nghiệm thu theo hướng dẫn đó; đây không phải chữ ký Coach trên từng mục. Giữ ROI 50 m, một hộp Cyclist khi không có đơn A/B cụ thể. Giữ ngưỡng E2 >0,30 m và E3 >15%; các bước kiểm nóc/camera giúp tinh chỉnh, không hạ ngưỡng mã lỗi hồi tố. Đã chốt 8 ca bằng bảng số đo: 7 tinh chỉnh, 1 đổi E2→E3. Xem session.md và decision.md.

## Changelog `v0 → v1` (đối chiếu `ket-qua/cr_form.csv`)

| Mã CR | Rule ID cập nhật | Nội dung thay đổi chính so với v0 | Căn cứ đề xuất và kết quả đối soát (phân biệt log thô/hiện hành) |
| --- | --- | --- | --- |
| `CR-01` | `[R-P3RIOD-03]` | Bắt buộc soi mặt trước `+X` trên ảnh camera + chiều làn đường cho **100% hộp** ở T và K1; không dùng `R_HEADING_PCA` để kết luận đúng hướng đầu `180°`. | `13/104` lỗi `E1` (12 ca ngược đầu `180°`, 7 ca lọt tới K2); `R_HEADING_PCA` chỉ đạt `1/13` recall (`7,7%`). |
| `CR-02` | `[R-P3RIOD-04]` & `[R-P3RIOD-06]` | Khi chỉnh đáy `E2` hoặc thêm hộp mới (`Truck`/`Bus`/`Cyclist`), bắt buộc kiểm đồng thời **`bottom` vs `ground_z`** và **`top` vs `z98`** trên Side/Front để không cắt nóc `E3`. | Log thô ban đầu có 29/104 dòng gắn E2; sau phân xử còn 24 E2 và 6 E3 trong 98 dòng. Các ca #7648/#7573/#52038/#9286/#9267 là tinh chỉnh dưới ngưỡng, không dùng như E3 chính; #7605 đổi E2→E3 có số đo nguồn. |
| `CR-03` | `[R-P3RIOD-07]` | Bắt buộc quét đủ **7 ảnh camera + BEV ngoài hộp** trong bán kính `≤ 50 m` (ưu tiên `≤ 30 m` cho `Cyclist`/`Pedestrian` và xe bị che) và chạy **Cổng QC `ket-qua/checks.py`** trước khi chuyền mỗi lượt V2. | `16/104` lỗi thiếu vật `E5` (`15,4%`), gồm `9` ca nặng `≤ 30 m`; riêng L3 lọt `11` vật thật tới tận K2. |
| `CR-04` | `[R-P3RIOD-01]` | Gắn đủ `occluded=1` trước khi chạy cổng QC V2; mọi cờ `checks.py` còn giữ lại sau khi xác minh là cờ giả (che 1 mặt / bụi cây kéo `ground_z`) phải ghi rõ lý do trong biên bản cổng QC V2 và cột `co_bi_script_co` ở `audit_log_r2.csv`. | `15/104` lỗi `E8` (`14,4%`); `98/130` cờ V1 không khớp audit; không suy toàn bộ là cờ nhầm. Một số ca một mặt/bụi cây đã có giải trình riêng trong biên bản QC. |

---

## Phạm vi & quy ước gốc (giữ nguyên từ v0)

- 24 frame trong `schedule_r2.csv` (giữ nguyên phân chia frame và tác giả `T`, đảo cặp `K1`/`K2`: `L1: T=Tra, K1=Long, K2=Anh`; `L2: T=Anh, K1=Chung, K2=Long`; `L3: T=Long, K1=Tra, K2=Chung`; `L4: T=Chung, K1=Anh, K2=Tra`).
- Phạm vi: tâm hộp `sqrt(x² + y²) ≤ 50 m`. Năm lớp: **Car, Truck, Bus, Pedestrian, Cyclist**. Hệ trục: `x` trái, `y` sau (`-y` trước), `z` lên; `yaw` radian ngược chiều kim đồng hồ từ `+x`.
- `Cyclist` gồm xe hai bánh + người lái/ngồi; người dắt bộ là `Pedestrian`; xe đỗ không người không vẽ hộp.

## Quy tắc nhóm tự chốt khi hoàn thiện hồ sơ

| Rule ID | Tiêu chí và thao tác bắt buộc ở Vòng 2 |
| --- | --- |
| `[R-P3RIOD-01]` Che khuất *(CR-04)* | Đặt `occluded=1` khi vật bị vật khác/rào/bụi cây che một phần, `0` khi không bị che; hộp ôm cả phần khuất suy luận được. Gắn đủ `occluded` **trước** khi chạy cổng QC; nếu cờ `R_DAY`/`R_CENTER_OFFSET`/`R_HEADING_PCA` nổ do che 1 mặt, ghi rõ lý do giữ lại vào biên bản QC V2. |
| `[R-P3RIOD-02]` Thưa điểm | Thấy khoảng `15–20%` thể tích thì vẽ; ít hơn chỉ vẽ khi camera + LiDAR đủ cơ sở suy luận. Hộp `< 5` điểm (`R_PTS`) phải soi lại trên ảnh camera, không tự xóa cơ học. |
| `[R-P3RIOD-03]` Hướng đầu *(CR-01)* | `+X` hộp hướng về đầu xe / hướng di chuyển. **Bắt buộc** kiểm trực quan mặt trước `+X` trên camera và chiều làn đường cho **100% hộp** ở lượt T và K1 (đặc biệt xe ngược chiều bên kia dải phân cách và xe cắt ngang giao lộ); không tin cờ `0` của `R_HEADING_PCA` vì PCA bất biến `180°`. Đạt `d ≤ 30°`; `30° < d ≤ 90°`: `E1` chính; `d > 90°`: `E1` nặng. |
| `[R-P3RIOD-04]` Đáy & nóc *(CR-02)* | Đo đồng thời `bottom = z − h/2` so với `ground_z` cục bộ và `top = z + h/2` so với `z98` trên Side/Front. Ngưỡng lỗi `E2`: `abs(bottom − ground_z) > 0,30 m` (mục tiêu vận hành V2 `≤ 0,25 m` khi có mặt đường tin cậy). Khi hạ/nâng hộp để sửa đáy, **kiểm và tinh chỉnh mặt nóc với cụm điểm đỉnh vật (`z98`)**; điều chỉnh `z` và `h` khi cần. Chỉ ghi E3 chính khi sai một chiều >15% hoặc ngoài dải lớp; cắt nóc vài cm dưới ngưỡng được ghi là tinh chỉnh, không tự nâng thành lỗi chính. |
| `[R-P3RIOD-05]` Ranh giới lớp | **Car:** sedan, SUV, hatchback, MPV/minivan/van chở người (có cửa kính hông). **Truck:** bán tải, van chở hàng (hông kín/cửa hậu đôi), xe tải thùng/ben, rơ-moóc là Truck và có hộp riêng. **Bus:** xe buýt đô thị, xe khách, minibus chở khách. Mọi ca van/bán tải ghi ≥1 dấu hiệu cấu tạo từ camera. |
| `[R-P3RIOD-06]` Kích thước & tâm *(CR-02)* | 6 mặt ôm sát vật (tính cả gương/phần chìa và phần khuất suy luận được); sai mỗi chiều `≤ 15%` so với vật/Bảng 4.3 Day 13. Với `Truck`/`Bus`/`Cyclist` và hộp mới thêm, kiểm kỹ điểm đỉnh (`z98`) và hai đầu `u` trên Top/Side để không cắt ngắn hay thiếu chiều cao `E3`. Tâm lệch rõ (`> 0,30 m`): soi `E7`. |
| `[R-P3RIOD-07]` Đủ vật, không hộp ma & Cổng QC *(CR-03)* | Trước khi xuất snapshot ở mỗi lượt, quét đủ **7 ảnh camera + BEV vùng ngoài hộp** trong bán kính `≤ 50 m` (ưu tiên `≤ 30 m` cho `Cyclist`/`Pedestrian` và xe sau xe gần) để chặn `E5`, đồng thời xóa hộp ma `E6` sau xác minh camera. |

## Quy trình Cổng QC nhóm đã ghi nhận ở Vòng 2

1. Xuất phát từ `ket-qua/snapshots/r1_L<n>_K2.csv` (giữ nguyên toàn bộ `box_id` cũ; hộp mới nếu có đánh ID tăng tiếp không trùng).
2. Chạy cổng QC 7 luật trước khi chuyền máy:
   ```sh
   python ket-qua/checks.py ket-qua/snapshots/r2_L<n>_<vai>.csv --data-vf "<DATA_VF>"
   ```
3. Xử lý hết mọi cờ thật (`R_DAY`, `R_SIZE`, `R_PTS`, `R_OVERLAP`, `R_GROUND_GHOST`, `R_CENTER_OFFSET`, `R_HEADING_PCA`). Với cờ nhầm đã xác minh trên camera/Side/BEV, ghi lý do giữ lại vào bảng Cổng QC vòng 2 trong `ket-qua/script_report.md` (biên bản riêng từng lượt lưu local/).
4. K1 (`luot=2`) và K2 (`luot=3`) ghi nhật ký đúng mẫu 14 cột `templates/audit_log_r2.csv` (thêm cột **`co_bi_script_co`** nhận `co`/`khong`), ghi rõ `[R-P3RIOD-0X]` + số đo trong `ghi_chu`, và K2 bắt buộc kiểm lại các hộp K1 đã sửa để phát hiện `nguon_loi=K1`.

**Nguồn:** `ket-qua/guideline_v0.md`, `ket-qua/cr_form.csv`, `ket-qua/audit_log_r1.csv` (98 dòng sau phân xử), bảng phép đo và cổng QC trong `ket-qua/script_report.md`.
