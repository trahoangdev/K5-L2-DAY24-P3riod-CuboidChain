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

## Xác minh hướng dẫn về Gold

Ảnh trao đổi Labcoach do người nộp cung cấp ghi: “mình dùng lại DataVF mà”. Đã kiểm gói Data-VF.zip: 300 BIN LiDAR, 2100 ảnh camera và 5 calib.json; không có file annotation cuboid Gold. Phản hồi xác nhận dùng lại dữ liệu VF, chưa chỉ rõ file nhãn tham chiếu hoặc bảng kết quả. Chưa thể tính F1 từ dữ liệu cảm biến đơn thuần; không coi pre-label r0 hoặc nhãn của nhóm là Gold. Không đưa ảnh hội thoại lên fork.

## Cần bằng chứng thật hoặc thực hiện lại
- Chưa có bằng chứng Coach duyệt CR.
- Chưa có đơn A/B hoặc xác nhận miễn áp dụng.
- Chưa có frame bẫy được Coach chỉ định/chấp nhận.
- Kiểm CSV từ xa: chờ chấp nhận ngoại lệ hoặc kiểm lại trên máy tác giả.
- CVAT 2.74.1 ở máy Trà: chờ chấp nhận ngoại lệ hoặc xác nhận môi trường được hỗ trợ.
- Coach phân xử 8 ca trong audit_corrections.json; rồi gộp audit, đo lại và tính lại mức cải thiện.
- Bảng Gold do Coach công bố; hoàn thiện 23 điểm Gold và nhận xét Gold trên đúng bộ khóa.
- Bốn thành viên tự nộp URL fork Public trên LMS và hoàn thành exit ticket Coach thu riêng; repo chưa có xác nhận các việc này.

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
