# Cải thiện v1 · sau đối soát

Hậu kiểm ngày 11/12/2026: log nguồn giữ nguyên 104 dòng vòng 1 và 7 dòng vòng 2. Sau đối soát: **97 / 1 dòng** dùng đo; **5 tinh chỉnh** và **8 ca chờ phân xử** nằm trong `audit_corrections.json`. Không coi cờ script, số dòng audit hoặc việc giữ nguyên nhãn là kết quả Gold.

Đủ 8/8 log mỗi vòng và 28/28 snapshot. Audit dùng đo giảm 97→1 dòng (99.0%). Đây là số dòng ghi nhận sau đối soát, không phải tỷ lệ lỗi toàn lô hoặc kết quả Gold.

| Thành viên | Chỉ số | V1 (lỗi/10 hộp) | V2 (lỗi/10 hộp) | Đóng góp tự đánh giá |
| --- | --- | --- | --- | --- |
| Tra | E3 nguồn T | Chờ phân xử; tạm tính 0 đóng góp | 0/75 = 0.00 | 0% |
| Anh | E2 nguồn T | 3/66 × 10 = 0.4545 | 0/66 = 0.00 | 100% |
| Long | E2 nguồn T | 3/74 × 10 = 0.4054 | 0/83 = 0.00 | 100% |
| Chung | E5 nguồn T | 5/89 × 10 = 0.5618 | 0/84 = 0.00 | 100% |

Cùng định nghĩa: lỗi nguồn T / 10 hộp ≤50 m ở snapshot T cùng vòng. Mức đạt = clamp((V2−V1)/(mục tiêu−V1),0,1). **Điểm tự đánh giá thận trọng: 5.25/7** = 7 × (0 + 1 + 1 + 1) / 4. Baseline Tra chưa xác nhận nên tạm tính đóng góp 0 theo rubric thiếu số liệu, không loại người đó khỏi mẫu số. Đây không phải điểm Coach đã chấm. Nếu Coach công nhận hai E3 baseline thì tính lại theo kết luận đó; không tạo mục tiêu mới hồi tố.

Vòng 2 còn 1 lỗi dùng đo: s03f10/#9247, E3 nguồn T, lượt K2 Long. Hộp cao 2,386→1,958 m (chênh 21,86% so với hộp sau sửa), script không cờ; đây là ca cần kiểm nóc khi dời đáy. Hai ca E3 khác nguồn T ở L2 đang chờ phân xử; mục tiêu phụ tổng lỗi của Anh chưa thể chốt từ riêng một dòng đã xác nhận.

Đổi vai: Tra K1 L4→L3, K2 L3→L4; Anh K1 L1→L4, K2 L4→L1; Long K1 L2→L1, K2 L1→L2; Chung K1 L3→L2, K2 L2→L3.

V2 đã có ghi chép chạy checks.py trước chuyền; bản cuối L1/L2/L3/L4 giữ 10/7/13/13 cờ có giải trình. Các ghi chép này không xác nhận Coach đã chấp thuận kiểm CSV từ xa, CVAT cũ hoặc CR. QC5 hiện HOLD; xem decision.md.
