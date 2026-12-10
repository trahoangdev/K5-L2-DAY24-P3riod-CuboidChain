# QC 5 · P3riod · quyết định sau đối soát

**Quyết định hiện tại: HOLD**. Không còn dùng RELEASE của memo cũ làm kết luận nghiệm thu.

Bản sửa hồ sơ ngày 11/12/2026; không ký thay QA Lead và không lùi thời gian về lượt kiểm 23:57 ngày 10/12. Kết quả quan sát trong hai CSV QC giữ nguyên; chưa có lượt kiểm bằng mắt mới.

## Bộ nhãn khóa để đối soát
- Snapshot: r2_L1_K2.csv, r2_L2_K2.csv, r2_L3_K2.csv, r2_L4_K2.csv.
- Commit chứa nguyên bộ nhãn: `9dfd6af1e69069e2e72ffd19a88befef82b9c894`; khóa này dùng cho lần đối soát hiện tại, không chứng minh đã commit trước QC gốc.
- SHA256 chuẩn UTF-8/LF: `c8be6999cd1fea510a76108195731c860ce77e1b3221e530be84bda2929f2046`; thuật toán và hash từng file trong snapshot_lock.json.
- 311 hộp tổng; 308 hộp ≤50 m. Guideline v1 là bản nhóm đã thử, CR chưa có bằng chứng Coach duyệt. Đơn A/B chưa xác nhận.

## Quan sát đã lưu và hạn ngạch
| Mục | Giá trị | Đối chiếu |
| --- | --- | --- |
| Hộp duy nhất ≤50 m | 60 | ≥60, đạt |
| L1/L2/L3/L4 | 16/16/12/16 | ≥10 mỗi phần, đạt |
| Truck/Bus | 5 trong mẫu; 26 trong lô | Có phủ |
| Dải >30–50 m | 20 trong mẫu; 102 trong lô | Có phủ |
| Lỗi nặng/chính/nhẹ theo CSV | 0/0/0 | Theo quan sát nhóm đã ghi, chưa phải Gold |
| Lỗi chính | 0/60 = 0%; Wilson 95% 0–6,0% | Không chứng minh toàn lô không lỗi |
| Frame bẫy Coach xác nhận | 0 hộp | Chưa đủ ≥6 |
| Frame tự chọn, chưa tính hạn ngạch Coach | 14 hộp tại s01f25,s04f20,s05f12,s05f44 | Giữ dấu vết lấy mẫu seed=202624 |
| Quét E5 | 4/4 frame; 0/4 có E5 theo nhật ký | L1:s03f44, L2:s02f00, L3:s03f36, L4:s05f46 |

## Căn cứ HOLD và việc cần làm
- Chưa có bằng chứng Coach duyệt CR.
- Chưa có đơn A/B hoặc xác nhận miễn áp dụng.
- Chưa có frame bẫy được Coach chỉ định/chấp nhận.
- Kiểm CSV từ xa: chờ chấp nhận ngoại lệ hoặc kiểm lại trên máy tác giả.
- CVAT 2.74.1 ở máy Trà: chờ chấp nhận ngoại lệ hoặc xác nhận môi trường được hỗ trợ.

Tái tính bằng `python scripts/submission_report.py`; qc5_summary.json lưu đầy đủ input/decision của helper. Không đánh ambiguous_pending=yes cho hộp chỉ vì thiếu phê duyệt hành chính: ca mơ hồ về nhãn và thiếu xác nhận quy trình được ghi riêng.

Khi Coach xác nhận phạm vi/guideline và frame bẫy, kiểm lại mẫu nếu có thay đổi; cập nhật context, khóa lại đúng bộ CSV rồi mới tính lại quyết định. Nếu phát hiện lỗi nặng, thực hiện Rework theo luật QC5. Gold chưa mở không tự tạo TP/FP/FN.
