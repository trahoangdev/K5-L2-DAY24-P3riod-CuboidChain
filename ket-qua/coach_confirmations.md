# Những mục cần Coach xác nhận · P3riod

**Chưa gửi tin cho Coach thay nhóm.** Tài liệu này gom đúng các quyết định cần người có thẩm quyền; số đo, so cấu hình và điểm tự đánh giá đã được tự hoàn thành trong self_checks.md. Nguồn Data-VF cho phần Gold đã được người nộp xác nhận, không hỏi lại nguồn.

## Ba xác nhận được repo yêu cầu rõ

1. **CR:** Coach duyệt ít nhất một trong CR-01..CR-04; ghi mã, người duyệt và thời điểm/phạm vi áp dụng. Hiện cả bốn đang cho_duyet trong cr_form.csv. CR-01: kiểm đầu +X; CR-02: kiểm đáy và nóc; CR-03: quét ngoài hộp; CR-04: occluded và giải trình cờ.

2. **Đơn đổi yêu cầu:** xác nhận Đơn A, Đơn B hoặc miễn áp dụng. Hiện nhóm giữ 50 m và một hộp Cyclist. Nếu Đơn A áp dụng thì phạm vi 30 m và dung sai mới phải được áp dụng thật khi đo lại; nếu Đơn B thì cấu trúc Cyclist cần xử lý theo Coach, không chỉ sửa câu chữ báo cáo.

3. **Frame bẫy QC5:** Coach chấp nhận bốn frame s01f25,s04f20,s05f12,s05f44 mà nhóm đã chọn hay cấp danh sách khác? Mẫu hiện có 14 hộp thuộc bốn frame này nhưng chưa tính vào hạn ngạch ≥6 khi chưa có xác nhận. Nếu đổi danh sách, lấy/kiểm bổ sung đúng mẫu rồi tính lại QC5.

## Các trường hợp cần phân xử hoặc quyết định cách khắc phục

**Quy trình:** lịch sử ghi kiểm CSV + VF từ xa và CVAT 2.74.1 trên máy Trà, khác RULES/README. Coach cần quyết định chấp nhận hồ sơ có khai báo ngoại lệ hay yêu cầu kiểm lại trên máy tác giả/môi trường được hỗ trợ. Việc nâng cấp sau buổi không chứng minh đã dùng đúng phiên bản trong lịch sử.

**Tiêu chí audit:** theo v0, E2 phải >0,30 m, E3 phải sai chiều >15% hoặc ngoài dải lớp. Ghi chú cắt nóc có số đo nhưng CR-02 nghiêm hơn chưa có xác nhận duyệt. Xin quyết định dùng tiêu chí nào cho tám ca dưới đây; phép tính đã làm, không cần Coach tính lại.

| Mã | Vòng / phần | Frame / ID | h trước → sau (m) | Chênh h so hộp sau | Sai h so số đo nguồn | Đề nghị để Coach quyết định |
| --- | --- | --- | --- | ---: | ---: | --- |
| FIX-01 | 1 / L1 | s05f44 / 7648 | 2.8500 → 3.2500 | 12.31% | 11.76% | Tinh chỉnh theo v0, hay E3 theo tiêu chí cắt nóc CR-02? |
| FIX-03 | 1 / L1 | s02f02 / 7573 | 3.0500 → 3.2000 | 4.69% | 3.63% | Tinh chỉnh theo v0, hay E3 theo tiêu chí cắt nóc CR-02? |
| FIX-05 | 1 / L3 | s04f43 / 7605 | 1.9616 → 1.4800 | 32.54% | 48.61% | E3 thay E2? Đáy lệch 0,287 m, chưa vượt 0,30 m |
| FIX-08 | 2 / L2 | s03f16 / 9286 | 1.5920 → 1.8100 | 12.04% | 12.04% | Tinh chỉnh theo v0, hay E3 theo tiêu chí cắt nóc CR-02? |
| FIX-09 | 2 / L2 | s04f45 / 9267 | 1.5483 → 1.7200 | 9.98% | 7.84% | Tinh chỉnh theo v0, hay E3 theo tiêu chí cắt nóc CR-02? |
| FIX-10 | 2 / L3 | s01f25 / 7544 | 1.5674 → 1.7800 | 11.94% | 10.94% | Tinh chỉnh theo v0, hay E3 theo tiêu chí cắt nóc CR-02? |
| FIX-11 | 2 / L3 | s04f20 / 7589 | 1.4703 → 1.5600 | 5.75% | 8.68% | Tinh chỉnh theo v0, hay E3 theo tiêu chí cắt nóc CR-02? |
| FIX-13 | 2 / L4 | s05f46 / 52018 | 1.4786 → 1.5693 | 5.78% | 6.42% | Tinh chỉnh theo v0, hay E3 theo tiêu chí cắt nóc CR-02? |

Cột “sai h so số đo nguồn” dùng chiều cao = top−ground từ ghi chú người kiểm; không coi đó là Gold độc lập. Chênh h giữa hai snapshot cũng không tự chứng minh sai số với vật thật. File audit_review_measurements.csv có đầy đủ nguồn và hash để mở lại đúng bản. FIX-05 có dấu hiệu đủ E3 (32,54% chênh h, 48,61% theo số đo nguồn) nhưng mã ghi ban đầu là E2; đề nghị phân xử mã thay vì tự ghi thành phê duyệt.

**Ảnh hưởng điểm:** hiện tự đánh giá **5.25/7**, coi baseline Tra chưa đủ bằng chứng là đóng góp 0. Nếu Coach xác nhận hai E3 vòng 1 của Tra và định nghĩa so sánh phù hợp, cập nhật lại từ quyết định đó. Không tự chuyển thành 7/7.

**Thời điểm T1/T2:** đã hoàn thành hậu kiểm hai frame và so bốn cấu hình bằng pp_compare trước nộp, không chứng minh đã làm ở đầu buổi. Nếu Coach chấm bắt buộc theo trình tự lịch sử, xin quyết định cách chấp nhận hoặc khắc phục phần bằng chứng bổ sung này.

## Nội dung ngắn để nhóm tự gửi

> Nhóm P3riod đã đủ hồ sơ và kiểm thử, đang giữ QC5 HOLD. Xin Coach xác nhận: CR nào được duyệt; đơn A/B hay miễn; bốn frame bẫy tự chọn có được tính không; cách xử lý kiểm CSV từ xa/CVAT cũ; tiêu chí E3 cho 8 ca đã có bảng số đo. Nhóm đã bổ sung kiểm hai frame và pp_compare trước nộp, không ghi hồi tố. Điểm cải thiện tự tính thận trọng là 5,25/7. Nguồn Gold Data-VF đã được xác nhận.

## Sau khi có trả lời

Ghi nguyên nội dung xác nhận có nguồn/thời điểm, cập nhật cr_form.csv và submission_context.json; nếu thay phạm vi/nhãn phải thực hiện thay đổi thật rồi chạy lại audit/eval/QC/PDF. Khi chưa có trả lời vẫn nộp link trước 12:00 với HOLD và ghi rõ điều còn chờ. Mỗi thành viên tự nộp LMS; exit ticket do Coach thu/chấm riêng.
