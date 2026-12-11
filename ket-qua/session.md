# Session · Day 24 · Nhóm P3riod

## Trạng thái hiện hành · nhóm tự chốt 11/12/2026

- Người nộp truyền đạt Labcoach yêu cầu “hãy tự làm”. Nhóm tự chốt CR, ROI 50 m, frame khó và phân xử audit theo ngưỡng repo; không giả chữ ký Coach, không tạo đơn A/B chưa được giao.
- QC5 được tính lại sau các quyết định nhóm; xem decision.md và group_decisions.md. Các trạng thái HOLD/chờ Coach trong nhật ký dưới là mốc lịch sử, không phải trạng thái hiện hành.
- Hạn nộp đã gia hạn: 12:00 trưa 11/12/2026 (UTC+7). Bốn thành viên tự nộp URL fork trên LMS và làm exit ticket theo lớp.
- Hồ sơ có 28 snapshot và 8/8 log mỗi vòng. Log gốc 104/7 giữ nguyên; audit hiện hành 98/1 dòng lỗi, 12 tinh chỉnh tách riêng, 1 ca đổi E2→E3 có nguồn, 0 ca treo. Điểm tự tính cải thiện 5,25/7, không phải điểm Coach đã chấm.
- T1/T2 đã có hậu kiểm bổ sung: hai frame/7 camera, pp_compare bốn cấu hình cùng chi phí 2,1 trên frame cố định. Không ghi hồi tố đã thử cùng nhóm từ đầu buổi.
- Lịch sử kiểm CSV từ xa/CVAT 2.74.1 được giữ đúng; không nói đã dùng môi trường khác. Phần Gold thiếu annotation tham chiếu và thời lượng hoạt động chưa có đều ghi N/A, không tự tạo số.

## Nhật ký lịch sử trước khi nhóm tự chốt


## Trạng thái hiện hành · đối soát 11/12/2026

- **Hạn đã gia hạn:** 12:00 trưa 11/12/2026 (UTC+7), theo người nộp xác nhận trong chat. Không tiếp tục áp hạn mặc định 23:59 ngày 10/12 cho phiên này.
- **Hồ sơ thực có:** 28/28 snapshot, 8/8 log mỗi vòng. Log gốc 104/7 dòng; audit sau đối soát và số đo hiện hành nằm trong `member_report_v1.md`, `script_report.md`, `audit_corrections.json`.
- **Trạng thái nghiệm thu: HOLD**, xem `decision.md`; đã rút kết luận Release khi chưa đủ bằng chứng Coach chỉ định frame bẫy/phê duyệt phạm vi và CR.
- **CR và đơn đổi yêu cầu:** 4 CR chờ Coach duyệt; đơn A/B hoặc miễn áp dụng chưa được cung cấp. Không ghi như đã có phê duyệt.
- **Môi trường/quy trình thực tế:** máy Trà ghi CVAT 2.74.1; các lượt kiểm từ xa dùng CSV + VF. Cần Coach chấp thuận ngoại lệ hoặc kiểm lại đúng môi trường và máy tác giả. Không thay mô tả lịch sử bằng thông tin setup chưa kiểm chứng.
- **Khóa đối soát:** `snapshot_lock.json` ghi commit nguồn có thật và hash chuẩn LF. Đây là khóa khi sửa hồ sơ, không lùi thời gian khóa về QC ban đầu.
- **Gold/LMS/exit ticket:** chưa có bảng Gold hoặc xác nhận từng người đã nộp/làm exit ticket; xem `submission_status.md`.

## Hoàn thiện tự xử lý trước nộp · 11/12/2026

- Đã kiểm bổ sung hai frame s02f39 và s05f12 bằng 7 camera + Top; đây là hậu kiểm do AI hỗ trợ, không ký thay thành viên hoặc ghi hồi tố T1.
- Đã chạy thật CLI pp_compare trên s02f39 với nhãn nhóm làm reference (không phải Gold). Cả bốn cấu hình có chi phí sửa 2,1; cấu hình chung hiện dùng đồng hạng nhỏ nhất trên frame này. Không sửa cấu hình/r0 đã dùng trong buổi.
- Đã đo đủ tám ca audit còn chờ và gom thành bảng audit_review_measurements.csv; nguồn nền/nóc là ghi chú người kiểm, không phải Gold độc lập. Xin Coach quyết định tiêu chí áp dụng qua coach_confirmations.md.
- Điểm cải thiện tự đánh giá thận trọng là 5,25/7: baseline Tra chưa xác nhận đóng góp 0 theo rubric, vẫn giữ đủ bốn người trong mẫu số. Điểm chính thức do Coach chấm.
- Số hộp ≤30 m: r0=210, cuối vòng 1=206, cuối vòng 2=206. Không suy thành số vật bỏ lọt. Chưa có tổng phút hoạt động thực nên năng suất hộp/giờ để N/A.
- r0 thực có 275 Car, 51 Cyclist và 2 Pedestrian; đã sửa kết luận sai trên slide. Dữ liệu, ảnh camera/BEV và reference so cấu hình chỉ giữ local/.
- Danh sách phần đã tự hoàn thiện: self_checks.md. Danh sách riêng cần Coach: coach_confirmations.md. LMS và exit ticket vẫn là việc của từng thành viên.

## Nhật ký lịch sử trong buổi (giữ để truy vết)

Các đoạn dưới phản ánh thời điểm ghi; câu “chưa có K2/chưa thực hiện vòng 2” là trạng thái cũ. Các số audit cũ chưa qua hiệu chỉnh, không dùng thay số hiện hành phía trên.

## Thông tin phiên
- **Mã nhóm / Fork**: `K5-L2-DAY24-P3riod-CuboidChain`
- **Lớp**: `K5 · Level 2 · Day 24`
- **Số thành viên (N)**: `4` (`Tra`, `Anh`, `Long`, `Chung`)
- **Tổng số frame (`6·N`)**: `24` (trải đều 5 sequence `s01`–`s05` trong `Data-VF`)
- **SEED**: `202624`
- **SHA256 danh sách frame (`local/frames.txt`)**: `1d5f9f4e89fbd9ecadfbd66118761a02a33389579b5d05d6b9266edb912bc083`
- **Cấu hình PointPillars chung (`best_config.json`)**: `K5-L23-Day14-PointPillars-Prelabel/d14_2A202603286/best_config.json` *(xác nhận chung cả nhóm ở T2)*

## Vai phụ trách cố định
| STT | Họ tên | Bí danh CSV | Vai cố định | Phần việc tác giả |
| --- | --- | --- | --- | --- |
| 1 | Hoàng Trọng Trà | `Tra` | Guideline Owner | `L1` |
| 2 | Dương Quốc Anh | `Anh` | Script Lead (kiêm Điều phối) | `L2` |
| 3 | Đỗ Tuấn Long | `Long` | Audit Lead | `L3` |
| 4 | Hoàng Quốc Chung | `Chung` | QA Lead | `L4` |

## Lịch chuyền Vòng 1 (`ket-qua/schedule.csv`)
| Phần việc | 6 frame | T | K1 (V1) | K2 (V1) | CVAT Task ID |
| --- | --- | --- | --- | --- | --- |
| `L1` | `s02f39 s05f12 s05f44 s03f44 s03f50 s02f02` | `Tra` | `Anh` | `Long` | [47 · job 55](http://localhost:8080/tasks/47/jobs/55) |
| `L2` | `s02f18 s04f54 s03f16 s03f10 s02f00 s04f45` | `Anh` | `Long` | `Chung` | `53` |
| `L3` | `s04f43 s04f20 s03f36 s01f25 s02f48 s01f28` | `Long` | `Chung` | `Tra` | `9` — CVAT local máy Long |
| `L4` | `s05f43 s01f56 s01f47 s01f44 s05f46 s04f10` | `Chung` | `Tra` | `Anh` | `50` |

## Thay đổi ở Vòng 2 (`145′`)
- **Đơn đổi yêu cầu (Coach)**: *(cập nhật ở 145′)*
- **Lịch Vòng 2 (`ket-qua/schedule_r2.csv`)**: Giữ nguyên tác giả `T` và 6 frame mỗi phần việc, đổi chỗ `K1` ↔ `K2`.

## Xác nhận nguồn và đồng bộ của Trà

- Theo hướng dẫn BTC do Trà xác nhận: nhóm tự chọn 24 frame từ `Data-VF.zip`; dùng danh sách Quốc Anh chốt với **SEED=202624**, không ghi là coach cấp.
- Đã đối chiếu `Downloads/frames.txt`, `schedule.csv` ở commit `1aee912` và danh sách Trà gửi: khớp đủ 24 mã và thứ tự. SHA256 ở trên được tính lại từ UTF-8, một mã/dòng, LF cuối dòng.
- Danh sách này thay bộ tự chọn thử ở commit `0541f49` (SEED=20261210). Giữ lịch sử commit; bản cũ trong `local/archive_0541f49/` chỉ để đối chiếu, không dùng tạo task hoặc snapshot.
- `scripts/select_frames.py` là công cụ chọn bộ thử trước đó, không phải thuật toán Quốc Anh dùng để sinh danh sách hiện tại. Không chạy lại để thay bộ đã chốt.
- Đã cập nhật `frame_manifest.csv`: 24 BIN của bộ hiện tại khớp tên, dung lượng và CRC32 với ZIP BTC. Chưa kiểm chất lượng nhãn.
- `schedule_r2.csv` chỉ là lịch chuẩn bị sinh từ cùng bộ frame và bí danh, đảo K1/K2; chưa ghi nhận thực hiện vòng 2.
- L1 đã tạo task #47, job #55 bằng Browser, đúng 6 frame, 5 lớp cuboid và 7 ảnh camera/frame. Đã nạp pre-label theo định dạng Datumaro 3D vào job trống, CVAT báo import hoàn tất; bảng Info xác nhận 89 cuboid Shape, không Track: 73 Car và 16 Cyclist.
- Đã xuất `snapshots/r0_L1.csv` từ annotation CVAT với ID thật 7561–7649. Đối chiếu một-một đủ 89 hộp với pre-label: cùng frame, lớp và occluded; các tọa độ/kích thước/yaw trong CVAT được làm tròn đến hai chữ số thập phân (độ lệch từng giá trị ≤0,005 m hoặc rad). Giữ r0 nguyên trạng. Chi tiết nguồn và hash trong `L1_prelabel_report.md`.
- Thứ tự nội bộ CVAT là s02f02, s02f39, s03f44, s03f50, s05f12, s05f44; lịch giữ nguyên thứ tự Quốc Anh giao. Khi nối audit dùng mã frame và ID từ snapshot, không suy từ chỉ số frame hoặc số thứ tự trên sidebar.
- Đã hoàn tất lượt Tác giả (T) cho cả 6 frame L1 trên CVAT Task #47 / Job #55 (tổng 75 hộp: 57 Car, 11 Cyclist, 6 Truck, 1 Bus; 0 Track/Tag) và xuất `snapshots/r1_L1_T.csv` (SHA256 `7fc4506c901a1769799ed5f1fc167923129959d7e87f74fcbf8754e67d615fa1`); xem chi tiết 27 hộp xóa, 13 hộp chỉnh chính và 13 hộp E5 thêm mới (ID `7650`–`7662`) trong `Tra_handoff_status.md`. L1 đã sẵn sàng bàn giao cho Anh (K1) → Long (K2). Chưa có xác nhận guideline của cả nhóm hoặc audit K1/K2 cho L1. Main đã có Task ID L2=53, L4=50; nhánh Long có báo cáo L3 riêng trên máy Long. Frame khó/bẫy QC5 cần xác nhận riêng.
- PointPillars đã báo TẤT CẢ OK; dùng cấu hình Quốc Anh (Git blob `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`). JSON, ZIP nhập và ảnh xem trước giữ trong `local/`, không commit.
- Browser/About và API xác nhận CVAT Server/UI vẫn là **2.74.1**, dưới mức từ 2.83 của lab. Đã cài SDK 2.83.0 nhưng **chưa xác nhận tương thích**, không dùng nó ghi nhãn vào server cũ. Việc nâng cấp chưa hoàn tất; task L1 được tạo/import qua Browser và r0 được đọc bằng dịch vụ annotation nội bộ CVAT. Cần ghi nhận khác biệt môi trường với nhóm/coach; không tuyên bố setup đạt yêu cầu.
- Đã sao lưu đầy đủ volume CVAT trước lần thử nâng cấp, archive nằm trong `local/` và kiểm đọc được. Không chạy migration. Sau khi thêm L1, tổng tăng đúng 1 task, 1 job, 89 shape so với số đo trước đó (44/52/5423 → 45/53/5512); đây là kiểm số lượng, không phải đối chiếu toàn bộ nội dung task cũ.

## Tiến độ máy Long · 2026-12-10

- CVAT local máy Long: **2.84.1**, SDK **2.84.0** (cùng nhánh); dùng PAT trong `.env`, không ghi token vào hồ sơ. Thông tin 2.74.1 ở mục Trà phía trên mô tả môi trường máy Trà, không phải CVAT máy Long.
- Task L3: [D14-DAY24-P3RIOD-L3-A · ID 9](http://localhost:8080/tasks/9), job 9. API xác nhận đủ 6 frame L3, mỗi frame có 7 ảnh camera liên quan, 5 lớp cuboid; ban đầu **79 Shape** ở r0, hiện **74 Shape** sau lượt tác giả, không có Track/Tag. CVAT sắp xếp frame theo tên; CSV xuất dùng mã frame, không giả định chỉ số CVAT bằng thứ tự trong lịch.
- Đã giải nén ZIP BTC vào `data/Data-VF` bị ignore. Sáu BIN L3 khớp dung lượng và CRC32 của `frame_manifest.csv`. PointPillars CPU qua selftest gồm suy luận `s05f40`; dùng cấu hình chung của Quốc Anh, blob `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`.
- Đã nạp đủ 79 hộp, bỏ qua 0; xuất bản gốc `snapshots/r0_L3.csv`, SHA256 `2f1172243946b159dfdb214c26a6c0d072b31fcf7db9bfc9ca6a18dca18b4796`. Giữ nguyên r0; chi tiết trong `L3_prelabel_report.md`.
- Sau Long tự kiểm, đọc từ API được 73 hộp. AI hỗ trợ kiểm lại: sửa 4 hộp, thêm 1 Pedestrian ID 7611 cách 10,072 m; đã lưu API và xuất `snapshots/r1_L3_T.csv` gồm **74 hộp**, SHA256 `7ae1d3ec6371588e8044dc498248431d62563362ae4f46d2a7243c07db2179b7`. Chi tiết và các cờ K1 cần xem trong `L3_recheck_report.md`, `L3_review_queue_T.csv`. Đây là lượt T, chưa phải Chung K1 hoặc Tra K2.
- Đã ghép script từ nhóm: giữ PCA đã kiểm thử của Long và nhận hai luật center-offset/ground-ghost; tổng **7 luật**, 43 kiểm thử repo đạt sau ghép. `audit_log_r1/r2.csv` hiện chỉ có tiêu đề, **chưa có kiểm chéo hoàn tất**. Báo cáo thành viên và Slide 3 còn chờ số V1/V2 đủ nhóm.
- Kiểm kê sau pull: **5/28 snapshot** (r0 L1/L2/L3 và T L2/L3). Đã chuẩn bị kiểm từ CSV T L2 trong `L2_K1_review_notes.md`; chưa sửa/lưu task 53 ở máy Anh, chưa tạo K1 giả. Mốc vòng 1 còn thiếu 11 snapshot. Dùng `scripts/long_audit_status.py` cập nhật kiểm kê khi nhận thêm hồ sơ.

## Cập nhật sau pull và kiểm chéo từ CSV · Long · 2026-12-10

- Đã kéo `origin/main` đến `093f323` và ghép vào nhánh Long. Main đã có L1 K1, L3 K1, L4 K1/K2. Hai snapshot Long `r0_L3.csv`, `r1_L3_T.csv` giữ đúng 79/74 hộp và ID gốc; sẽ đưa cùng nhánh này lên main.
- K2 L1: xem đủ 75 sheet camera/LiDAR trên 6 frame và kiểm lại 4 ca K1. Xuất `r1_L1_K2.csv` 75 hộp giữ nguyên K1, log K2 riêng 0 dòng lỗi mới. K1 L2: rà 66 hộp ≤50 m, sửa 6 đáy/chiều cao và 6 `occluded`, xuất `r1_L2_K1.csv` 67 hộp cùng 13 dòng audit (6 E2, 1 E3, 6 E8). Nguồn, số đo, ca chưa chắc trong `Long_round1_handoff.md`.
- Gộp nguyên văn 6 log thành viên thành `audit_log_r1.csv`: 71 dòng, đủ ba trường bằng chứng 71/71. Hai lượt K2 L2 (Chung), K2 L3 (Trà) còn thiếu; checkpoint vòng 1 báo đúng hai snapshot đó. `member_report_v0.md` và Slide 3 chỉ được dùng như số tạm tính đến khi nhận đủ.
- Lượt K1/K2 từ xa được kiểm trên CSV + Data-VF local theo cách bàn giao của Trà; không khẳng định đây là bản xuất từ CVAT task #47/#53 ở máy đồng đội. Không đẩy Data-VF, ảnh chiếu hay token lên repo.

## Cập nhật K2 L2 và mục tiêu Chung · Long · 2026-12-10

- Đã pull `main` đến `e408a16`: Chung bàn giao `r1_L2_K2.csv` 67 hộp/giữ đủ ID và log K2 11 dòng. Chạy lại `scripts/merge_audit_r1.py`: audit gộp **82 dòng từ 7 log**, đầy đủ mã/mức/ghi chú 82/82. `--checkpoint round-1` hiện chỉ báo thiếu `r1_L3_K2.csv` của Trà; không ghi checkpoint đã pass trước khi nhận file này.
- Đã ghi mục tiêu V2 do Chung cung cấp vào `member_report_v0.md` và `slide3_Long.md`: 5 E5 nguồn T/21 lỗi, 89 hộp T L4 ≤50 m; 0,56 E5/10 hộp và 2,36 lỗi nguồn T/10 hộp ở V1. Hành động quét 7 camera/frame + QC `checks.py`; mục tiêu V2 E5 = 0,00 và tổng ≤0,50 lỗi/10 hộp.
