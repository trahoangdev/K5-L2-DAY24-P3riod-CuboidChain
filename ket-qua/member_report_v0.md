# Điểm yếu v0 · bản tự phân xử

Nhóm tự chốt ngày 11/12/2026 theo hướng dẫn Labcoach do người nộp truyền đạt: **hãy tự làm**. Log gốc 104/7 dòng giữ nguyên; sau đối soát dùng **98/1 dòng lỗi**, 12 tinh chỉnh tách riêng, 1 ca đổi E2→E3 có bảng đối soát tại member_report_v0.md. Không còn ca treo; không giả chữ ký Coach.

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tra | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Anh | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 4 |
| Long | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| Chung | 3 | 1 | 3 | 4 | 5 | 0 | 3 | 2 | 21 |

Mục tiêu ghi trước V2 vẫn giữ nguyên: Tra E3→0, Anh E2→0, Long E2→0, Chung E5→0 lỗi/10 hộp. Không tạo mục tiêu mới hồi tố. Hai ca cắt nóc L1 không vượt ngưỡng E3 gốc nên baseline Tra sau phân xử bằng 0; giữ nguyên mục tiêu 0, đóng góp cải thiện bằng 0 theo rubric.

Hành động: kiểm đồng thời đáy/nóc; đo nền cục bộ; kiểm Side/Front; quét 7 camera và chạy cổng QC. Tất cả đã có đủ 8/8 log và snapshot. Số 0 chỉ là không có lỗi theo định nghĩa và nhật ký đã đối soát, không chứng minh toàn lô đúng.

| K1 | Mã lọt tới K2 | Số lỗi |
| --- | --- | --- |
| Chung | E1 | 4 |
| Chung | E2 | 1 |
| Chung | E3 | 1 |
| Chung | E4 | 1 |
| Chung | E5 | 11 |
| Chung | E8 | 3 |
| Long | E1 | 3 |
| Long | E2 | 5 |
| Long | E3 | 1 |
| Long | E4 | 2 |
| Tra | E7 | 1 |

Nguồn PL/K1 không quy thành lỗi do tác giả. #52038 chỉ là tinh chỉnh dưới ngưỡng E2; #7605 đổi E2 thành E3 có số đo; log riêng của đồng đội không bị sửa.


## Đối soát audit trước nộp

E2 chính phải >0,30 m; E3 chính phải sai chiều >15% hoặc ngoài dải lớp. Log nguồn 104/7 dòng được lưu riêng trong local/; audit nộp 98/1 dòng đã áp dụng bảng dưới. Không sửa snapshot, không hạ ngưỡng hồi tố. Phân xử do nhóm tự chốt theo hướng dẫn Labcoach được người nộp truyền đạt.

| Mã | Vòng | Phần | Frame/ID | Mã ghi ban đầu | Kết luận | Căn cứ |
| --- | --- | --- | --- | --- | --- | --- |
| FIX-01 | 1 | L1 | s05f44/#7648 | E3 | Tinh chỉnh | Nhom tu phan xu theo nguong goc v0: sai chieu cao 11.76% theo so do nen/noc nguon, khong vuot 15%; R_SIZE khong co. Giu nhu tinh chinh cat noc, khong dem E3 chinh. CR-02 tang buoc kiem, khong ha nguong ma loi hoi to. |
| FIX-02 | 1 | L1 | s03f44/#7585 | E2 | Tinh chỉnh | Do lech day +0.24 m <= 0.30 m theo R-P3RIOD-04; giu thao tac tinh chinh, khong dem la E2. |
| FIX-03 | 1 | L1 | s02f02/#7573 | E3 | Tinh chỉnh | Nhom tu phan xu theo nguong goc v0: sai chieu cao 3.63% theo so do nen/noc nguon, khong vuot 15%; R_SIZE khong co. Giu nhu tinh chinh cat noc, khong dem E3 chinh. CR-02 tang buoc kiem, khong ha nguong ma loi hoi to. |
| FIX-04 | 1 | L3 | s01f25/#7533 | E2 | Tinh chỉnh | Do lech day +0.26 m <= 0.30 m theo R-P3RIOD-04; khong du nguong E2. |
| FIX-05 | 1 | L3 | s04f43/#7605 | E2 | E3 thay E2 | Nhom tu phan xu: E2 khong dat nguong; chieu cao sai 48.61% theo so do nguon va chenh 32.54% so hop sau, du can cu E3 theo v0. Log nguon giu nguyen. |
| FIX-06 | 1 | L4 | s01f44/#52038 | E2 | Tinh chỉnh | Day -1.585 m vs nen -1.45 m: abs(delta)=0.135 m <=0.30 m. Giu bang chung tinh chinh K1/K2, khong ket luan K1 gay E2. |
| FIX-07 | 1 | L4 | s05f46/#52018 | E2 | Tinh chỉnh | Do lech day +0.28 m <=0.30 m; giu thao tac ha hop, khong dem la E2. |
| FIX-08 | 2 | L2 | s03f16/#9286 | E3 | Tinh chỉnh | Nhom tu phan xu theo nguong goc v0: sai chieu cao 12.04% theo so do nen/noc nguon, khong vuot 15%; R_SIZE khong co. Giu nhu tinh chinh cat noc, khong dem E3 chinh. CR-02 tang buoc kiem, khong ha nguong ma loi hoi to. |
| FIX-09 | 2 | L2 | s04f45/#9267 | E3 | Tinh chỉnh | Nhom tu phan xu theo nguong goc v0: sai chieu cao 7.84% theo so do nen/noc nguon, khong vuot 15%; R_SIZE khong co. Giu nhu tinh chinh cat noc, khong dem E3 chinh. CR-02 tang buoc kiem, khong ha nguong ma loi hoi to. |
| FIX-10 | 2 | L3 | s01f25/#7544 | E3 | Tinh chỉnh | Nhom tu phan xu theo nguong goc v0: sai chieu cao 10.94% theo so do nen/noc nguon, khong vuot 15%; R_SIZE khong co. Giu nhu tinh chinh cat noc, khong dem E3 chinh. CR-02 tang buoc kiem, khong ha nguong ma loi hoi to. |
| FIX-11 | 2 | L3 | s04f20/#7589 | E3 | Tinh chỉnh | Nhom tu phan xu theo nguong goc v0: sai chieu cao 8.68% theo so do nen/noc nguon, khong vuot 15%; R_SIZE khong co. Giu nhu tinh chinh cat noc, khong dem E3 chinh. CR-02 tang buoc kiem, khong ha nguong ma loi hoi to. |
| FIX-12 | 2 | L3 | s04f20/#7595 | E2 | Tinh chỉnh | Do lech day +0.22 m <=0.30 m va <= muc tieu van hanh 0.25 m. Khong dem la E2. |
| FIX-13 | 2 | L4 | s05f46/#52018 | E3 | Tinh chỉnh | Nhom tu phan xu theo nguong goc v0: sai chieu cao 6.42% theo so do nen/noc nguon, khong vuot 15%; R_SIZE khong co. Giu nhu tinh chinh cat noc, khong dem E3 chinh. CR-02 tang buoc kiem, khong ha nguong ma loi hoi to. |

Số đo tám ca biên từ ghi chú người kiểm (không phải Gold độc lập):

| Mã | h trước→sau (m) | Nền / nóc nguồn (m) | Sai h so nguồn | Lệch đáy (m) |
| --- | --- | --- | --- | --- |
| FIX-01 | 2.8500→3.2500 | -1.47 / 1.76 | 11.76% | 0.0050 |
| FIX-03 | 3.0500→3.2000 | -1.815 / 1.35 | 3.63% | 0.0000 |
| FIX-05 | 1.9616→1.4800 | -1.92 / -0.6 | 48.61% | 0.2869 |
| FIX-08 | 1.5920→1.8100 | -1.35 / 0.46 | 12.04% | 0.0528 |
| FIX-09 | 1.5483→1.7200 | -1.84 / -0.16 | 7.84% | 0.0018 |
| FIX-10 | 1.5674→1.7800 | -2.08 / -0.32 | 10.94% | 0.1522 |
| FIX-11 | 1.4703→1.5600 | -1.73 / -0.12 | 8.68% | 0.0836 |
| FIX-13 | 1.4786→1.5693 | -1.19 / 0.39 | 6.42% | 0.0407 |
