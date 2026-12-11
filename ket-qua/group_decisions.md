# Quyết định nhóm · tự làm theo hướng dẫn Labcoach

Nguồn thẩm quyền: người nộp truyền đạt ngày 11/12/2026 “lab coach nói là hãy tự làm đi”. Đây là quyết định P3riod tự chốt theo hướng dẫn đó, không phải giả chữ ký hay văn bản Coach phê duyệt từng mục.

| Mục | Nhóm tự chốt | Bằng chứng/giới hạn |
| --- | --- | --- |
| CR | Duyệt CR-01..04 cho quy trình kiểm | cr_form.csv ghi người duyệt là P3riod; ngưỡng mã lỗi v0 không bị hạ hồi tố |
| Phạm vi | Giữ ≤50 m và một hộp Cyclist | Không nhận được đơn A/B cụ thể; không tự đặt đơn của khách |
| Frame khó | s01f25,s04f20,s05f12,s05f44 | Nhóm tự chỉ định mật độ cao/che khuất; 14 hộp mẫu; không ghi là Coach chỉ định |
| 8 ca audit | 7 tinh chỉnh, 1 đổi E2→E3 | audit_review_measurements.csv và audit_corrections.json; không còn ca chờ |
| QC5 | RELEASE | Tính đúng helper với 60 mẫu, min/phần 12, 14 hộp frame khó, quét 4/4 |
| Cách làm | Dùng CSV + VF làm bằng chứng chất lượng | Khai báo thật lịch sử CVAT 2.74.1/kiểm từ xa; không nói đã tuân thủ môi trường khác |
| T1/T2 | Chấp nhận hậu kiểm bổ sung trước nộp | Đã kiểm 2 frame/7 camera và pp_compare 4 cấu hình; không ghi hồi tố đầu buổi |

Phân loại: E2 chính chỉ khi abs(bottom−ground)>0,30 m. E3 chính khi một chiều sai >15% theo vật/số đo hoặc ngoài dải lớp. CR-02 yêu cầu soi nóc kỹ hơn để tinh chỉnh chất lượng, không biến mọi chênh vài cm thành E3 chính. #7605 có số đo đủ E3, không đủ E2; bảy ca còn lại không vượt ngưỡng, giữ dấu vết tinh chỉnh.

Các điều không tự xác nhận được: TP/FP/FN/F1 so Gold khi gói cảm biến không có annotation tham chiếu; tổng phút làm việc thực tế chưa có; việc từng người đã nộp LMS và làm exit ticket. Các giá trị này ghi N/A/chưa có xác nhận, không tạo số.
