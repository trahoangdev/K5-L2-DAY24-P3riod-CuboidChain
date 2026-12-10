# Phiên Day24 · P3riod · K5-L2

**Ngày lập:** 10/12/2026 (UTC+7). **Nhóm:** Tra, Anh, Long, Chung; 4 người, 24 frame, L1–L4.

## Nguồn frame và SEED

Trà xác nhận hướng dẫn BTC trong chat ngày 10/12/2026: đã nhận `Data-VF.zip`, BTC không cấp riêng 24 frame mà yêu cầu nhóm tự sinh từ gói này. Nhóm áp dụng hướng dẫn đó thay cho bước nhận danh sách/SEED từ coach trong tài liệu mẫu. Đây là **frame và SEED do nhóm tự chọn**, không ghi là coach cấp.

- Gói nguồn: `Data-VF.zip`, **602346287 byte**, 5 sequence × 60 BIN = 300 frame; 7 ảnh camera/frame và `calib.json` từng sequence.
- SHA256 ZIP: `d480cecea787435bc5abd904ae653447d811ff64b68bd637f72555d52410ca6f`.
- **SEED chọn frame: `20261210`**, nhóm chọn theo ngày lập phiên. Không dùng Gold hoặc kết quả đánh giá nhãn để chọn frame.
- Thuật toán: `scripts/select_frames.py`, Python `random.Random(SEED)`. Sắp BIN theo tên trong từng sequence; chỉ số từ 0 tạo mã `sSSfII`, khớp cách đọc của `checks_starter.load_points`.
- Mỗi phần việc lấy một frame từ mỗi sequence và một frame bổ sung. Bốn sequence bổ sung khác nhau, được chọn bằng cùng RNG. Không lặp frame giữa các phần việc. Phân bổ toàn nhóm: s01=4, s02=5, s03=5, s04=5, s05=5.
- `local/frames.txt`: 24 mã, một mã/dòng, thứ tự L1 → L4 như bảng dưới. SHA256 của nội dung chuẩn hóa UTF-8, LF sau mỗi mã: `cbc28e48a268fcd9bb8cbac7abe2a3532246454c02ff3d2644ca0c4c5719f9b2`.
- `frame_manifest.csv`: ánh xạ từng mã sang tên BIN trong ZIP, kèm dung lượng và CRC32; chỉ chứa metadata, không chứa point cloud hoặc ảnh.

ZIP có mã hóa nội dung. Việc chọn frame chỉ đọc danh sách tệp và metadata, không cần giải mã hay giải nén. Khi dùng bản đã giải nén, đối chiếu tên, kích thước và CRC32 với manifest.

**Kiểm tra đã thực hiện:** sinh lại cùng SEED cho cùng 24 mã/thứ tự; đủ 6 frame/phần việc, không trùng giữa phần việc, mỗi phần phủ 5 sequence; lịch vòng 2 đảo đúng K1/K2. Cả 24 BIN trong bản dữ liệu cục bộ đã giải nén đều khớp tên, kích thước và CRC32 của ZIP. Đây là kiểm tra đầu vào, chưa đánh giá chất lượng nhãn.

## Phần việc và lịch chuyền

| Phần việc | 6 frame theo thứ tự | Tác giả | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | s03f34 s05f49 s04f45 s02f19 s01f15 s05f35 | Tra | Anh | Long | Long | Anh |
| L2 | s03f42 s02f18 s01f43 s05f36 s04f44 s03f45 | Anh | Long | Chung | Chung | Long |
| L3 | s01f09 s02f23 s02f06 s03f08 s04f10 s05f03 | Long | Chung | Tra | Tra | Chung |
| L4 | s05f32 s02f51 s01f26 s04f34 s03f40 s04f28 | Chung | Tra | Anh | Anh | Tra |

Lịch máy đọc: `schedule.csv` và `schedule_r2.csv`. Vòng 2 giữ tác giả và frame, đảo K1/K2. Phần việc ở cố định trên máy tác giả; người kiểm sang máy đó. Mỗi hộp là cuboid Shape theo frame.

| Vai phụ trách | Thành viên | Sản phẩm |
| --- | --- | --- |
| Guideline / CR | Tra | guideline v0/v1, cr_form.csv; rule_overlap; slide 1 |
| Script / Điều phối | Anh | checks.py, script_report.md, lịch, labkit; slide 2 và 4 |
| Audit / Snapshot | Long | audit hai vòng, 28 snapshot, member_report v0/v1; slide 3 |
| QA / Bàn giao | Chung | qc5.csv, qc5-frames.csv, quyết định, gold_report.md, present.pdf; slide 5 |

## Tái lập

Chạy từ gốc repo với đúng ZIP nguồn; dùng thư mục đích mới để không ghi đè frame/lịch đã chốt:

```powershell
python scripts/select_frames.py "DUONG_DAN_DATA_VF_ZIP" --seed 20261210 --members 4 --out local/replay/frames.txt --manifest local/replay/frame_manifest.csv
python scripts/session.py local/replay/frames.txt Tra Anh Long Chung --out local/replay/schedule.csv
python scripts/session.py local/replay/frames.txt Tra Anh Long Chung --round 2 --out local/replay/schedule_r2.csv
```

Đối chiếu SHA256 danh sách frame ở trên, manifest và hai lịch đã lưu. Nhóm không đổi danh sách dựa trên kết quả nhãn; nếu có chỉ đạo đổi, lưu dấu vết phiên thay thế và không trộn snapshot của hai bộ frame.

## Trạng thái trước vòng 1

- Đã có guideline v0, phân vai, danh sách và lịch hai vòng; v0 chưa được chốt sau thử frame.
- **Task ID L1–L4: chưa tạo/xác nhận.** Chưa có pre-label r0, snapshot vòng 1 hoặc audit thật.
- **Thử guideline trên 2 frame: chưa thực hiện.** Dùng frame thuộc bộ đã chọn, ghi frame, vật/ID, bằng chứng và ca chưa rõ khi thao tác trên CVAT; không ghi hoàn tất trước khi kiểm.
- **Frame khó/bẫy cho QC5: chưa xác định.** Không coi ngẫu nhiên là frame bẫy; cần nhận diện/xác nhận ca khó trước khi rút mẫu QC. Seed lấy mẫu QC sẽ được ghi riêng khi có bộ nhãn v1, không suy ra từ SEED chọn frame.
- **Đơn A/B và CR vòng 2: chưa nhận/chưa duyệt.** Chưa áp dụng thay đổi yêu cầu; guideline v1 sẽ có changelog gắn CR đã duyệt.
