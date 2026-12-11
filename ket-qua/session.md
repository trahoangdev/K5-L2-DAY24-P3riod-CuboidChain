# Session · Day 24 · Nhóm P3riod

## Trạng thái chốt trước nộp · 11/12/2026

Hạn được người nộp xác nhận gia hạn đến **12:00 trưa 11/12/2026 (UTC+7)**. Fork Public: [K5-L2-DAY24-P3riod-CuboidChain](https://github.com/trahoangdev/K5-L2-DAY24-P3riod-CuboidChain). Mỗi thành viên tự nộp URL trang chính lên LMS; exit ticket do lớp thu riêng.

Người nộp truyền đạt Labcoach yêu cầu “hãy tự làm”. Nhóm tự chốt CR-01..04, giữ ROI ≤50 m/một hộp Cyclist, chọn frame khó và phân xử audit theo ngưỡng gốc. Đây là quyết định nhóm, không phải chữ ký Coach từng mục; không có đơn A/B cụ thể được cung cấp. Xem [quyết định QC5](decision.md).

QC5 hiện hành **RELEASE do nhóm tự nghiệm thu** theo [decision.md](decision.md). Có đủ 28 snapshot và 8 log nguồn/vòng; log thô 104/7 dòng giữ nguyên. Audit hiện hành 98/1 dòng lỗi; 12 tinh chỉnh tách riêng, 1 ca đổi E2→E3 có bằng chứng, 0 ca treo. Tự tính cải thiện 5,25/7; điểm chính thức do lớp chấm.

## Thông tin phiên và nguồn frame

- Nhóm P3riod · K5 · Level 2 · Day 24 · 4 thành viên, 24 frame trên 5 sequence Data-VF.
- SEED nhóm đã chốt: **202624**. Frame do nhóm tự chọn theo hướng dẫn BTC do người nộp truyền đạt; không nhận là Coach cấp danh sách.
- SHA256 danh sách 24 frame, UTF-8/LF cuối dòng: `1d5f9f4e89fbd9ecadfbd66118761a02a33389579b5d05d6b9266edb912bc083`.
- Đã đối chiếu danh sách Quốc Anh, Downloads/frames.txt và schedule tại commit `1aee912`; đủ mã và đúng thứ tự. Không dùng lại bộ thử SEED=20261210 ở commit `0541f49`. `select_frames.py` là công cụ bộ thử, không tái sinh danh sách chính thức.
- Đã đối chiếu 24 BIN theo tên, dung lượng và CRC32 với ZIP BTC; bảng kiểm nguồn giữ riêng trong local/. Dữ liệu cảm biến giữ ngoài Git.
- Cấu hình chung: [best_config.json của Quốc Anh](https://github.com/QuocAnh-bit/K5-L2B-Day14-DuongQuocAnh-2A202603286-PointPillars-Prelabel/blob/main/d14_2A202603286/best_config.json), Git blob `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`. Nguồn r0 là bản pre-label nhập CVAT rồi xuất lại CSV với ID thật: L1 có 89 hộp (73 Car, 16 Cyclist); L3 có 79 hộp (69 Car, 9 Cyclist, 1 Pedestrian). R0 giữ nguyên; ghi chú import chi tiết lưu riêng trong local/.

## Vai cố định và lịch kiểm

| Thành viên | Bí danh | Vai | Phần tác giả | Task/job ghi nhận |
| --- | --- | --- | --- | --- |
| Hoàng Trọng Trà | Tra | Guideline Owner | L1 | Task 47 / job 55, máy Trà |
| Dương Quốc Anh | Anh | Script Lead, điều phối | L2 | Task 53, máy Anh |
| Đỗ Tuấn Long | Long | Audit Lead | L3 | Task 9 / job 9, máy Long |
| Hoàng Quốc Chung | Chung | QA Lead | L4 | Task 50, máy Chung |

| Phần | 6 frame | T | K1 V1 | K2 V1 | K1 V2 | K2 V2 |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | s02f39 s05f12 s05f44 s03f44 s03f50 s02f02 | Tra | Anh | Long | Long | Anh |
| L2 | s02f18 s04f54 s03f16 s03f10 s02f00 s04f45 | Anh | Long | Chung | Chung | Long |
| L3 | s04f43 s04f20 s03f36 s01f25 s02f48 s01f28 | Long | Chung | Tra | Tra | Chung |
| L4 | s05f43 s01f56 s01f47 s01f44 s05f46 s04f10 | Chung | Tra | Anh | Anh | Tra |

Hai lịch CSV là đầu vào kiểm cấu trúc; V2 giữ tác giả/frame, đổi chỗ K1/K2, không tự kiểm. CVAT sắp xếp frame theo tên; audit luôn nối bằng mã frame + ID trên đúng snapshot, không dùng chỉ số sidebar hoặc thứ tự lịch thay thế.

## Môi trường và cách kiểm thực tế

Máy Trà ghi nhận **CVAT Server/UI 2.74.1**, thấp hơn yêu cầu từ 2.83 trong README. SDK 2.83.0 đã cài, không dùng ghi vào server cũ; chưa xác nhận nâng cấp hoàn tất. Task L1 tạo/import qua Browser; r0 được đọc bằng dịch vụ annotation nội bộ CVAT khi endpoint metadata server cũ lỗi. Máy Long ghi nhận Server 2.84.1 / SDK 2.84.0; task L3 có đủ 6 frame, 7 camera/frame, 5 lớp, không Track/Tag.

Một số lượt K1/K2 được thực hiện từ xa trên CSV + Data-VF theo bàn giao của nhóm; không nhận đây là kiểm trên máy tác giả đúng RULES. Các snapshot đó là đầu ra kiểm CSV. Việc nhóm tự chốt chất lượng không thay đổi lịch sử sai khác môi trường/quy trình này. Không có kết luận đã tuân thủ đầy đủ thao tác CVAT theo repo.

## Hậu kiểm và khóa nhãn

Trước nộp đã hậu kiểm s02f39 và s05f12 bằng 7 camera + Top, và 8 ca audit bằng camera/Top/Side/Front. Đã chạy Day14 pp_compare thực trên s02f39 với bốn cấu hình thành viên (hai cấu hình khác nhau); cùng chi phí 2,1 khi reference là 8 hộp nhóm. Đây là kiểm bổ sung sau buổi, không chứng minh T1/T2 đã làm đúng trình tự ban đầu, không dùng như Gold. Bảng phân xử và số đo tám ca nằm ngay trong [member_report_v0.md](member_report_v0.md); ví dụ luật/cổng QC trong [script_report.md](script_report.md).

v0 là tập r1_L1..L4_K2; v1 là tập r2_L1..L4_K2. Bộ v1 lấy từ commit `9dfd6af1e69069e2e72ffd19a88befef82b9c894`; khóa đối soát ngày 11/12 trước lần tự nghiệm thu hiện tại, không ghi hồi tố mốc QC ban đầu. Hash chuẩn LF của cả bộ và từng file nằm trong [decision.md](decision.md). 28 snapshot giữ nguyên; log riêng từng lượt lưu trong local/, hai audit gộp hiện hành nằm trong bộ nộp.

Gold đã xác nhận dùng nguồn Data-VF theo người nộp. Gói đã kiểm có 300 BIN, 2100 ảnh, 5 calib.json, không có cuboid annotation tham chiếu độc lập; TP/FP/FN/F1, yaw và hình học so Gold còn **N/A**. Tổng phút làm việc thực tế không có nên năng suất N/A. Các giới hạn này được giữ trong [gold_report.md](gold_report.md) và phần môi trường/cách kiểm thực tế phía trên, không điền số thay thế.

## Danh sách hồ sơ nộp

ket-qua/ chỉ giữ đúng 18 tài liệu theo SUBMISSION.md và 28 snapshot trong snapshots/. Tệp bổ trợ, log riêng, JSON tính toán và ghi chú bàn giao đã chuyển vào local/submission_support/ bị Git ignore; các số/căn cứ cần chấm đã đưa vào báo cáo bắt buộc. Lịch sử Git vẫn giữ dấu vết nguồn.

- Phiên và vai: TEAM.md, session.md, schedule.csv, schedule_r2.csv.
- Quy tắc và audit: guideline_v0.md, guideline_v1.md, cr_form.csv, audit_log_r1.csv, audit_log_r2.csv.
- Tự kiểm và thành viên: checks.py, script_report.md, member_report_v0.md, member_report_v1.md.
- Nghiệm thu và bàn giao: qc5.csv, qc5-frames.csv, decision.md, gold_report.md, present.pdf.
- Snapshot: r0 và r1/r2 T/K1/K2 cho L1–L4, đủ 28 tệp. Bản v0 là r1_K2, v1 là r2_K2.

Ba checkpoint round-1/qc/submit và 83 kiểm thử gần nhất đạt; labkit chỉ kiểm cấu trúc. Mỗi người vẫn cần nộp URL fork trên LMS trước 12:00 và làm exit ticket theo lớp.
