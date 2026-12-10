> **Ghi chép tại thời điểm làm bài.** Các kết luận mã lỗi, số đo và trạng thái nghiệm thu trong bản này được đối soát lại ngày 11/12/2026. Xem `audit_corrections.json`, `script_report.md`, `member_report_v1.md` và `decision.md` để lấy kết quả hiện hành; ghi chép gốc bên dưới được giữ để truy vết.

# L1 · Chuẩn bị pre-label · Tra · Day24

## Bộ frame đã chốt

Theo thông báo Quốc Anh được Trà xác nhận, **SEED=202624**. Sáu frame L1 theo đúng thứ tự: `s02f39`, `s05f12`, `s05f44`, `s03f44`, `s03f50`, `s02f02`.

Đã đối chiếu danh sách 24 frame ở Downloads, `schedule.csv` và `session.md`: khớp thứ tự; SHA256 nội dung chuẩn hóa là `1d5f9f4e89fbd9ecadfbd66118761a02a33389579b5d05d6b9266edb912bc083`. Đây là bộ nhóm tự chọn theo hướng dẫn BTC; không dùng lại bộ thử ở commit `0541f49`.

Đã tạo `frames_L1.txt` tại gốc repo Day14 của Trà, mỗi dòng một mã. Dữ liệu đã giải nén đối chiếu khớp tên, dung lượng và CRC32 của ZIP BTC theo `frame_manifest.csv`.

## Cấu hình và kiểm môi trường

- Dùng cấu hình được ghi trong session của Quốc Anh: [d14_2A202603286/best_config.json](https://github.com/QuocAnh-bit/K5-L2B-Day14-DuongQuocAnh-2A202603286-PointPillars-Prelabel/blob/main/d14_2A202603286/best_config.json).
- Git blob của cấu hình: `7f5db9b6ae54e794ec11ec5ca4fecc8bc64ea5df`. Đã đối chiếu đầy đủ nội dung, khớp cấu hình Day14 đang có của Trà. Bản dùng để chạy nằm trong thư mục `out/day24_p3riod_L1/` bị ignore của repo Day14.
- `pp_selftest.py --data <Data-VF>` đã báo **TẤT CẢ OK**: Python, Torch CPU, voxelization, rotated IoU, model/weights và suy luận frame thử đều đạt. Không đổi mô hình hoặc tham số khi chạy L1.

Lệnh đã chạy từ gốc repo Day14:

```powershell
python scripts/pp_prelabel.py --data "THU_MUC_DATA_VF" --frames frames_L1.txt --config out/day24_p3riod_L1/best_config_common.json --out out/day24_p3riod_L1/pp_L1.json
```

## Kết quả máy sinh, chưa được người kiểm

| Frame | Car | Cyclist | Tổng |
| --- | ---: | ---: | ---: |
| s02f39 | 8 | 1 | 9 |
| s05f12 | 24 | 3 | 27 |
| s05f44 | 15 | 0 | 15 |
| s03f44 | 6 | 6 | 12 |
| s03f50 | 8 | 3 | 11 |
| s02f02 | 12 | 3 | 15 |
| **Tổng** | **73** | **16** | **89** |

Không có dự đoán Truck, Bus hoặc Pedestrian; chưa thể kết luận các lớp này không có vật thật trong cảnh.

Đã chép JSON vào `local/pp_L1.json` của Day24, chuyển thành `local/pre_L1.csv`, kiểm đủ 89 dòng hợp lệ trên đúng sáu frame. Cache này có ID tạm; r0 thật dùng ID CVAT theo phần dưới.

Chạy bốn luật hiện có của `ket-qua/checks.py` trên pre-label thu được **24 cờ**: R_DAY 23, R_SIZE 1, R_PTS 0, R_OVERLAP 0. Cờ lưu trong `local/flags_pre_L1.csv`; chưa xác minh bằng camera/point cloud. Các số này chỉ là kiểm đầu vào r0, không phải precision/recall vòng 1. Luật overlap tiếp tục dùng ví dụ tự tạo đã ghi riêng trong [báo cáo luật](rule_overlap_report.md) cho tới khi có ca thật được xác nhận.

## Task CVAT và snapshot r0

Đã tạo [task #47 · DAY24-P3riod-L1](http://localhost:8080/tasks/47), [job #55](http://localhost:8080/tasks/47/jobs/55) qua Browser trên tài khoản của Trà. Task có 6 frame, một job 0–5, 5 lớp cuboid và đủ 42 ảnh camera. Đã mở Standard 3D để thấy point cloud, các view Top/Side/Front và ảnh camera.

Job ban đầu trống, Items=0. Xuất mẫu Datumaro 3D từ chính job, điền 89 cuboid từ pre-label rồi import **Append** qua Browser. Requests báo Finished; bảng Info xác nhận 73 Car, 16 Cyclist, tổng 89 Shape/0 Track. Không sửa nhãn theo cờ script trong giai đoạn này.

Đã xuất [r0_L1.csv](snapshots/r0_L1.csv) theo schema repo `frame,id,class,x,y,z,l,w,h,yaw,occluded`, giữ ID do CVAT cấp. Bản đọc JSON annotation và mapping frame/nhãn được giữ cục bộ. API annotation cũng đã được đọc trong Browser; endpoint metadata server cũ trả HTTP 500 nên bản CSV được xuất bằng dịch vụ annotation **chỉ đọc** bên trong container, không thay đổi annotation hay quyền truy cập.

| Chỉ số frame CVAT | Mã frame | Số hộp | ID trong snapshot |
| ---: | --- | ---: | --- |
| 0 | s02f02 | 15 | 7561–7575 |
| 1 | s02f39 | 9 | 7576–7584 |
| 2 | s03f44 | 12 | 7585–7596 |
| 3 | s03f50 | 11 | 7597–7607 |
| 4 | s05f12 | 27 | 7608–7634 |
| 5 | s05f44 | 15 | 7635–7649 |

**Đối chiếu sau import:** đủ 89 cặp một-một, cùng frame, lớp và occluded; dữ liệu CVAT có độ phân giải 0,01 cho tọa độ/kích thước/yaw, chênh từng giá trị tối đa 0,005 m hoặc 0,005 rad so với cache gốc. Đây là thay đổi biểu diễn sau import, cần giữ r0 thực tế thay vì chép ID tạm vào CSV. Starter đọc hợp lệ đủ 89 hộp trong 50 m; không có track/tag. Chạy lại script trên r0 vẫn có 23 cờ R_DAY và 1 R_SIZE.

SHA256 của `r0_L1.csv`: `3ada96304bdf4a0fdac51aab28cf53d994959cc1a24ea3aa086a7f4aa44f148b`.

## Kiểm thử guideline tiếp theo và khác biệt môi trường

Hai frame chuẩn bị kiểm là **s02f39 (CVAT 1)** và **s05f12 (CVAT 4)**. Ảnh xem trước đã tạo và giữ cục bộ, chưa thay cho bước kiểm đầy đủ trong CVAT. Ưu tiên soi các cờ đáy:

- s02f39: ID 7581, 7583.
- s05f12: ID 7617, 7622, 7623, 7626, 7627, 7629.

Với mỗi ca, đối chiếu camera nhận dạng vật/hướng đầu và điểm nền ở Side/Front trước khi kết luận; ghi bằng chứng và Rule ID. Cờ R_DAY có thể báo nhầm khi nền cục bộ chưa đáng tin. Chưa xác nhận các cờ này là lỗi thật; chưa ghi audit lượt 2/3 thay K1/K2. Thử 2 frame và xác nhận nhóm vẫn chưa hoàn tất.

CVAT Server/UI trong Browser/About vẫn là **2.74.1**; repo yêu cầu nhánh 2.x từ **2.83**. SDK 2.83.0 đã cài nhưng không sử dụng để ghi vào server cũ. Đã thử chuẩn bị nâng cấp và sao lưu đầy đủ volume, chưa migration; bản đang chạy vẫn 2.74.1. Tạo task/import thực hiện qua Browser trên bản hiện có; đây là khác biệt môi trường cần báo nhóm/coach, không ghi setup đã đạt chuẩn.

Chưa có snapshot sau người kiểm hoặc audit: chưa tính accept/edit/delete/missed, chi phí sửa, tiết kiệm hay CR dựa trên lỗi thực. Slide 1 chỉ có số đầu vào; các số trước/sau sẽ lấy từ `prelabel.py cost` khi có `r1_L1_K2.csv`. Không đưa ảnh dữ liệu vào hồ sơ Public.
