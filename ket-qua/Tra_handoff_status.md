# Tiến độ và bàn giao của Trà

Đối chiếu `main` tại `f4f914e` ngày 10/12/2026. **L1 chưa bàn giao lượt T; chưa dùng snapshot đang làm để nghiệm thu hoặc tính số cuối.**

| Phần được phân công | Trạng thái và hồ sơ |
| --- | --- |
| Guideline v0, mã lỗi | Đã push `guideline_v0.md`: 7 Rule ID, E1–E8; đã đối chiếu Day13. Đã thử trên s02f39 và s05f12, còn ca cần phân xử; chưa có xác nhận chốt của cả nhóm. |
| Luật overlap | Đã push luật và báo cáo `rule_overlap_report.md`; 14 kiểm thử overlap đạt sau khi pull. Bản main hiện có 7 luật của nhóm. |
| Tác giả L1 | Task 47/job 55, đủ 6 frame; r0 có 89 hộp. Đã sửa một phần hai frame thử; snapshot hiện tại 82 hộp, lưu tại `snapshots/L1_T_in_progress.csv`. Chưa hoàn tất quét E5, các ca lớp/đáy và 4 frame còn lại. |
| K1 L4 vòng 1 | Main mới có `r1_L4_T.csv`, task 50 trên máy Chung. Trà chưa thực hiện K1; cần kiểm trên máy tác giả theo RULES.md, ghi audit và xuất `r1_L4_K1.csv`. CSV có sẵn chưa thay được việc kiểm camera/point cloud trên task. |
| K2 L3 vòng 1 | Nhánh `origin/codex/long-day24-audit` tại `9c9618d` có `r1_L3_T.csv` và báo cáo kiểm lại. Chưa có bản K1 của Chung để Trà kiểm K2. Task 9/job 9 trong báo cáo nằm trên máy Long, không phải task 9 trên máy Trà. |
| CR, guideline v1 | Chưa nhận CR được duyệt/đơn đổi yêu cầu; giữ v0, chưa tạo v1 như thể đã duyệt. |
| Slide 1 | Có nội dung nháp `slide1_Tra.md`; số accept/edit/delete/missed cuối chờ r0→K2 của cùng phần việc. |
| Vòng 2 | Lịch đã có; chưa thực hiện. Trà T L1, K1 L3, K2 L4. |

## Kết quả thử guideline và sửa L1 đã lưu

Các sửa dưới đây là hỗ trợ **lượt tác giả**, không phải audit K1/K2. Đã đọc lại annotation CVAT sau Save, giữ r0 nguyên trạng.

- s02f39: xóa Car ID 7582 và 7583 sau khi camera và cụm điểm cho thấy cây/bụi cây thay vì xe (E6, R-P3RIOD-07). ID 7580: camera cam03 thấy đuôi sedan cùng chiều dòng xe; yaw 93,39° → 269,14°, sửa E1 nặng theo R-P3RIOD-03.
- s05f12: xóa ID 7623 (cột), 7629 (dải phân cách/bollard), 7630, 7632, 7633 (bồn cây/dải phân cách), theo R-P3RIOD-07. Không xóa chỉ dựa cờ script.
- s05f12: ID 7620, 7625, 7634 có phần dưới bị hàng cây dải phân cách che; ID 7626 bị sedan trước che; ID 7621 bị xe tải cạnh trước che: đặt `occluded=1` theo R-P3RIOD-01.
- s05f12/7617: van chở người giữ Car; h 1,44→1,70 m, z −0,65→−0,79486 m; đáy −1,37→−1,64486 m. So nền cục bộ quan sát khoảng −1,70 m, khoảng hở còn khoảng 0,06 m; giữ hướng/l/w.
- s05f12/7626: xe phía sau bị sedan che; giữ `occluded=1`, h 1,49→1,80 m, z −0,21→−0,81125 m, đáy −0,955→−1,71125 m. So nền cục bộ khoảng −1,89 m, khoảng hở còn khoảng 0,18 m. Đã đọc lại số từ CVAT sau Save.

Tổng theo ID: **7 xóa, 7 hộp chỉnh, 0 thêm; 82 còn lại**. Đây là chênh lệch r0→bản đang làm, không phải chi phí ghép hình học hay kết quả cuối vòng 1.

## Việc đang giữ tiến độ chuyền tay

1. Hoàn tất T của L1: kiểm các ca bên dưới và 4 frame còn lại; lưu/xuất `r1_L1_T.csv` để Anh K1 → Long K2.
2. Thực hiện K1 L4 trên máy Chung, bàn giao bản K1 cho Anh K2. Chưa có quyền truy cập task trên máy Chung trong chat này.
3. Khi Chung có bản K1 L3, Trà kiểm K2 trên máy Long.

Ca đang chờ kiểm tiếp: s02f39/7581 (đáy/nóc); s05f12/7622,7628,7631 (Car nằm ở người/xe hai bánh, cần tách và căn hình học); 7627 (đáy và van chở hàng/chở người); quét vật chưa có hộp, gồm xe tải lớn phía sau trong s05f12 và người đi bộ có thể thiếu. Chưa gọi các vị trí chưa xác minh là lỗi đã sửa hoặc tự thêm ID.

## Đồng bộ và kiểm tra

`git pull --ff-only` thành công từ `f84513f` lên `f4f914e`; đã đọc cả báo cáo Long trên nhánh riêng, chưa nhập nhánh đó vào main thay thành viên. Chạy 40 unittest sau pull: 39 đạt, 1 lỗi tại `test_prelabel_push_uses_task_relative_frames` trong luồng SDK giả lập; lỗi này chưa điều tra xong. 14 kiểm thử overlap và 11 kiểm thử center_offset đều đạt. Không lấy kết quả kiểm thử code làm chứng nhận chất lượng nhãn.
