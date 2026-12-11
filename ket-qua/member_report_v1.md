# Cải thiện v1 · kết quả nhóm tự tính

Nhóm tự chốt ngày 11/12/2026 theo hướng dẫn Labcoach do người nộp truyền đạt: **hãy tự làm**. Log gốc 104/7 dòng giữ nguyên; sau đối soát dùng **98/1 dòng lỗi**, 12 tinh chỉnh tách riêng, 1 ca đổi E2→E3 có nguyên văn nguồn và replacement_row trong audit_corrections.json. Không còn ca treo; không giả chữ ký Coach.

| Thành viên | Chỉ số nguồn T | V1 (lỗi/10 hộp) | Mục tiêu | V2 (lỗi/10 hộp) | Mức đạt |
| --- | --- | --- | --- | --- | --- |
| Tra | E3 | 0/75×10=0.0000 | 0 | 0/75×10=0.0000 | 0% |
| Anh | E2 | 3/66×10=0.4545 | 0 | 0/66×10=0.0000 | 100% |
| Long | E2 | 3/74×10=0.4054 | 0 | 0/83×10=0.0000 | 100% |
| Chung | E5 | 5/89×10=0.5618 | 0 | 0/84×10=0.0000 | 100% |

**Tự tính 5.25/7** = 7×(0+1+1+1)/4. Tra giữ 0→0 sau phân loại nên không tạo cải thiện. Đây là phép tính của nhóm, không phải điểm Coach đã chấm. Đơn vị, ROI ≤50 m và mẫu số snapshot T cùng vòng được giữ nhất quán.

Vòng 2 còn 1 E3 nguồn T: s03f10/#9247, h=2,386→1,958 m; lệch 21,86% so hộp sau sửa và script không cờ. Các ca nóc khác nằm dưới 15% theo số đo nguồn, ghi là tinh chỉnh. Vòng 1 có #7605 PL đổi sang E3 (48,61% theo số đo nền/nóc nguồn), không quy cho Long nguồn T.

Đổi vai: Tra K1 L4→L3, K2 L3→L4; Anh K1 L1→L4, K2 L4→L1; Long K1 L2→L1, K2 L1→L2; Chung K1 L3→L2, K2 L2→L3. Các khác biệt số hộp được chuẩn hóa bằng lỗi/10 hộp.

QC5: **RELEASE do nhóm tự nghiệm thu**. Mẫu 60 hộp/4 frame theo biên bản hiện có; phạm vi và cổng QC giữ đúng bộ khóa. Xem decision.md, group_decisions.md và self_checks.md. Số dòng lỗi giảm không thay cho so Gold.
