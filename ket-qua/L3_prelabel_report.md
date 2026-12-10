> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# L3 · Long · Chuẩn bị pre-label và bàn giao kiểm nhãn

## Nguồn và cấu hình

SEED **202624**. `frames_L3.txt` tại gốc [repo Day14 của Long](https://github.com/superuj-coder/K5-L2-Day14-DoTuanLong-2A202604066-PointPillars-Prelabel) có đúng thứ tự trong `schedule.csv`: `s04f43`, `s04f20`, `s03f36`, `s01f25`, `s02f48`, `s01f28`. Sáu BIN khớp cả dung lượng và CRC32 trong `frame_manifest.csv`; bộ ZIP có 300 BIN, 60/sequence.

Dùng [cấu hình chung của Quốc Anh](https://github.com/QuocAnh-bit/K5-L2B-Day14-DuongQuocAnh-2A202603286-PointPillars-Prelabel/blob/main/d14_2A202603286/best_config.json), Git blob **7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df**, bản chạy ở `local/best_config_common.json`. Không dùng cấu hình cá nhân Day14 của Long thay cấu hình nhóm. Mã PointPillars ghim `620e6b0d07e4cb37b7b0114f26b934e8be92a0ba`; Python 3.12.10, Torch 2.15.0+cpu. Selftest voxelization, rotated IoU, weights và suy luận `s05f40` đều đạt.

## Số hộp máy sinh

| Frame (thứ tự được giao) | Car | Cyclist | Pedestrian | Tổng |
| --- | ---: | ---: | ---: | ---: |
| s04f43 | 7 | 0 | 0 | 7 |
| s04f20 | 23 | 0 | 0 | 23 |
| s03f36 | 3 | 5 | 0 | 8 |
| s01f25 | 18 | 1 | 1 | 20 |
| s02f48 | 5 | 0 | 0 | 5 |
| s01f28 | 13 | 3 | 0 | 16 |
| **Tổng** | **69** | **9** | **1** | **79** |

Không có dự đoán Truck/Bus; chưa kết luận cảnh không có vật thuộc hai lớp đó. JSON và CSV trung gian ở `local/pp_L3.json`, `local/pre_L3.csv`, không phải snapshot sau người kiểm.

## Task và snapshot gốc

- [Task 9](http://localhost:8080/tasks/9), tên `D14-DAY24-P3RIOD-L3-A`; [job 9](http://localhost:8080/tasks/9/jobs/9).
- Server **2.84.1**, SDK **2.84.0**; xác thực PAT từ `.env`, không cần mật khẩu và không lưu token trong hồ sơ nộp.
- Đóng gói 6 PCD và ảnh liên quan từ đúng 6 BIN; API xác nhận **7 ảnh/frame**, 5 lớp, 79 Shape, **0 Track, 0 Tag**. Đã nạp **79**, bỏ qua **0**.
- CVAT sắp xếp: `s01f25 s01f28 s02f48 s03f36 s04f20 s04f43`. Luôn nối audit theo mã frame và ID đã xuất, không dùng thứ tự lịch làm chỉ số frame CVAT.
- `snapshots/r0_L3.csv`: 79 dòng, 11 cột chuẩn, SHA256 **2f1172243946b159dfdb214c26a6c0d072b31fcf7db9bfc9ca6a18dca18b4796**. Đây là bản nhãn máy sinh xuất lại từ CVAT với ID thật, giữ nguyên để so chi phí sau này.

## Danh sách cần kiểm

**Cập nhật sau Long tự kiểm và AI kiểm lại:** đã sửa 4 hộp, thêm 1 Pedestrian, xuất `snapshots/r1_L3_T.csv` với **74 hộp**. Chi tiết trong `L3_recheck_report.md`; danh sách cờ hiện hành là `L3_review_queue_T.csv` (25 cờ với 7 luật). Các số r0 dưới đây là mốc lịch sử, không mô tả trạng thái task hiện tại.

Chạy 5 luật đang có trên r0 tạo **16 cờ / 15 hộp**: R_DAY 12, R_HEADING_PCA 4; R_SIZE/R_PTS/R_OVERLAP 0. Cờ chỉ là nghi vấn, chưa dùng làm audit hoặc precision/recall V1.

`L3_review_queue.csv` ghi từng frame/ID, số đo và ngưỡng. Có 15 hình BEV/Side ở `local/bev_r0_L3/`, không đưa lên repo. Đã xem 4 ca PCA và 2 ca đáy bằng BEV/Side. Đã tạo và xem tổng quan 6 sheet chiếu r0 lên 7 camera bằng calibration, ở `local/camera_r0_L3/`; 79/79 hộp chiếu được lên ít nhất một camera. Đây chưa phải kiểm chi tiết và xác nhận/sửa toàn bộ nhãn; xem `L3_visual_review.md` về các ca cần soi tiếp.

Hai ca mơ hồ để thử cách ghi bằng chứng trước khi chốt guideline:

| Frame / ID | Quan sát từ BEV/Side | Việc cần xác minh |
| --- | --- | --- |
| s01f28 / 7563 | PCA lệch trục 86,54°, 46 điểm; điểm nhìn thấy tập trung ở một mép ngắn của hộp | Camera xác định trục thân và đầu/đuôi. PCA của mặt ngắn có thể vuông góc thân xe; không tự xoay theo PCA |
| s04f20 / 7590 | Đáy hộp −1,9424 m, nền ước lượng −0,8786 m; delta −1,0637 m. Lát cắt không có nền liên tục đủ rõ ngay dưới hộp | Xác minh nền cục bộ bằng nhiều view/camera trước khi coi là E2 hoặc nâng hộp |

Đây là ghi nhận ca chờ phân xử, không phải xác nhận đã hoàn tất thử guideline hai frame hoặc thống nhất nhóm.

## Các lượt của Long và điều kiện tiếp tục

| Vòng | Vai Long | Phần việc | Snapshot phải xuất sau khi lưu |
| --- | --- | --- | --- |
| 1 | T | L3, máy Long | r1_L3_T.csv |
| 1 | K1 | L2, máy Anh | r1_L2_K1.csv |
| 1 | K2 | L1, máy Tra | r1_L1_K2.csv |
| 2 | T | L3, máy Long | r2_L3_T.csv |
| 2 | K1 | L1, máy Tra | r2_L1_K1.csv |
| 2 | K2 | L2, máy Anh | r2_L2_K2.csv |

Long đã tự kiểm, có AI kiểm lại các ca nêu trong `L3_recheck_report.md` và đã xuất `r1_L3_T.csv`; r0 giữ nguyên. Chung kiểm K1 và Tra kiểm K2 trên máy Long theo lịch. Các lượt Long trên L1/L2 cần phần việc đã lưu ở máy tác giả; không chuyển task sang máy khác hoặc thay người kiểm.

Audit Lead đã nhận thêm r0 L1/L2 và T của L2, hiện có 5/28 snapshot. Chỉ có chi phí tạm r0→T của L3; chưa có K2 cả nhóm để tính chi phí cuối, điểm yếu V1 đủ nhóm, mức cải thiện hay Gold. Chưa thực hiện vòng 2 hoặc chốt CR/Đơn 145′.
