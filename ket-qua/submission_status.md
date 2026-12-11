# Trạng thái hồ sơ nộp · P3riod · 11/12/2026

**Đủ cấu trúc; chưa đủ xác nhận để nghiệm thu. QC5: HOLD.** Đây là bản sửa báo cáo, không phải xác nhận Coach đã chấm hoặc nhóm đã nộp LMS.

## Hạn nộp
**12:00 trưa 11/12/2026 (UTC+7)**, theo người nộp xác nhận trong chat: “được gia hạn vào 12h trưa nay”. Hạn này thay hạn mặc định 23:59 ngày lab. Commit 9dfd6af lúc 00:00:12 và cf8de4f lúc 00:28:17 ngày 11/12 nằm trước hạn gia hạn. Bản sửa phải có trên fork và mỗi người nộp URL trước 12:00; lịch sử Git/GitHub là bằng chứng commit/push, không thay thao tác nộp LMS.

## Đã sửa và kiểm lại
- 28/28 snapshot; không thay hình học, ID, lớp hoặc occluded trong bất kỳ snapshot nào.
- Log nguồn 104 / 7 dòng giữ nguyên. Audit dùng đo: 97 / 1; tách 5 tinh chỉnh và 8 ca chờ theo sổ hiệu chỉnh từng dòng.
- Chạy lại script_eval hai vòng trên VF; báo cáo và PDF dùng số mới. Không tiếp tục kết luận 7/7 điểm cải thiện khi baseline Tra chưa phân xử.
- Hash khóa chuẩn hóa UTF-8/LF; bản ghi commit khóa có thật, không lùi thời gian.
- Mẫu 60 hộp duy nhất và 4 frame quét giữ nguyên; 14 hộp ở frame tự chọn chưa tính vào hạn ngạch Coach.
- PDF đủ 5 slide, bảng Gold chỉ ghi giá trị chưa biết; năng suất hộp/giờ chưa tính do thiếu tổng phút thực tế hai vòng.
- Tái kiểm sáng 11/12: 18 tài liệu bắt buộc và 28 snapshot đều có trong Git; đúng lịch/vai, 7 luật, 60 mẫu QC duy nhất; cả 3 checkpoint và 64/64 kiểm thử đạt. Bảng Markdown đã sửa; snapshot nháp chỉ giữ trong local/.

## Xác minh hướng dẫn về Gold

Người nộp đã xác nhận Labcoach chỉ định Data-VF cho phần Gold. Ảnh trao đổi Labcoach do người nộp cung cấp ghi: “mình dùng lại DataVF mà”. Đã kiểm gói Data-VF.zip: 300 BIN LiDAR, 2100 ảnh camera và 5 calib.json; không có file annotation cuboid Gold trong gói đã kiểm. Nguồn Data-VF đã được ghi nhận theo xác nhận của người nộp; các chỉ số F1/TP/FP/FN chỉ điền khi có kết quả đo, không tự suy từ dữ liệu cảm biến. không coi pre-label r0 hoặc nhãn của nhóm là Gold. Không đưa ảnh hội thoại lên fork.

## Cần bằng chứng thật hoặc thực hiện lại
- Chưa có bằng chứng Coach duyệt CR.
- Chưa có đơn A/B hoặc xác nhận miễn áp dụng.
- Chưa có frame bẫy được Coach chỉ định/chấp nhận.
- Kiểm CSV từ xa: chờ chấp nhận ngoại lệ hoặc kiểm lại trên máy tác giả.
- CVAT 2.74.1 ở máy Trà: chờ chấp nhận ngoại lệ hoặc xác nhận môi trường được hỗ trợ.
- Coach phân xử 8 ca trong audit_corrections.json; rồi gộp audit, đo lại và tính lại mức cải thiện.
- Bằng chứng T1 thử 2 frame và T2 chọn cấu hình chung qua pp_compare trên 1 frame: chưa thấy trong hồ sơ; cần bổ sung nếu đã thực hiện, không viết lại như đã làm khi chưa có căn cứ.
- Bốn thành viên tự nộp URL fork Public trên LMS và hoàn thành exit ticket Coach thu riêng; repo chưa có xác nhận các việc này.

Nguồn Gold đã được người nộp xác nhận là Data-VF; phần rà soát còn thiếu ở trên tập trung vào các mục khác. Kết quả đo Gold chưa có số vẫn ghi chờ trong gold_report.md, không tạo số thay Coach.

**Nộp link fork trên LMS trước 12:00; không chờ các mục phân xử làm lỡ hạn.** HOLD là một quyết định QC hợp lệ, không đồng nghĩa thiếu file hoặc không thể gửi bài. Coach chấm nội dung theo commit cuối trước hạn; các xác nhận/bổ sung cần hoàn tất và push trước hạn nếu muốn được tính ở lần chấm này.

## Lệnh kiểm cuối
```powershell
$env:PYTHONUTF8 = '1'
python -m labkit --checkpoint round-1
python -m labkit --checkpoint qc
python -m labkit --checkpoint submit
python -m unittest discover -s tests -q
```

Labkit chỉ kiểm hình thức. Bài vẫn có thể được bàn giao với trạng thái HOLD/chờ Coach theo bằng chứng hiện có; không đổi thông số/đánh dấu duyệt để làm cho bộ kiểm báo đạt.

Các ghi chú handoff và báo cáo riêng cũ phản ánh thời điểm làm bài; số hiện hành lấy từ audit gộp sau hiệu chỉnh, script_report.md, member_report_v1.md, decision.md và tệp này.
