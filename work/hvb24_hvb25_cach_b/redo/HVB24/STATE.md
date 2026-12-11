# Trạng thái HVB24 — đã hoàn tất cách B

- Cập nhật: 11/12/2026 21:33 (Asia/Ho_Chi_Minh).
- Tiếp theo: không còn luồng chữ chưa xử lý. Đã xong t01–t50, đến hết Tổng bình và loại phần ấn loát/mục lục/đính chính không có Hán tương ứng.
- Baseline trước t32: đã chạy `bash redo/HVB24/scripts/rebuild.sh`, xác nhận đúng **1.808 cặp đến t31** trước khi viết lô mới. Sau tự kiểm/gộp câu ở lô cũ, t01–t31 hiện có số cặp khác baseline; xem log sửa, không dùng số sau sửa để thay kết quả baseline.
- Gói: `out/CV01_HVB_24`; bản đóng gói: `dist/CV01_HVB_24` và zip. Chưa chép ảnh/PDF và chưa ghi đè Data/Submission.

| Thống kê từ export24.py | Kết quả |
|---|---:|
| Cặp / dòng Hán / dòng Việt | 3177 / 3177 / 3177 |
| Kiểu | 1-1 = 2155; 1-n = 779; n-1 = 55; n-n = 188 |
| Hán xử lý (gồm đoạn bỏ) | 73634/73634 = 100%, trang 159 |
| Việt Thượng / Trung / Hạ | hết PDF 323 / 227 / 207; chỉ dư whitespace/phân đoạn |
| Cờ Có cần xem ảnh | 340 (2 ưu tiên chưa chắc + 338 ngoài phạm vi) |
| Đoạn không dóng | 625 |
| Tự kiểm cố định | 323/3222, seed 20261211 |
| Lỗi trước sửa | 16/323 = 4.95%; Wilson 95% 3.07–7.89% |
| Validate | LỖI: không có; CẢNH BÁO: không có; đã soát từng cặp nghi vấn |

## Tái dựng và truy vết

Từ `work/hvb24_hvb25_cach_b/`: `TAP_HA_FROM=40 bash redo/HVB24/scripts/rebuild.sh`, rồi `python3 redo/HVB24/scripts/export24.py` (cần openpyxl). Tập Hạ bắt đầu t40. Validator: `python3 scripts/validate_package.py redo/HVB24/out/CV01_HVB_24 HVB_24 --show 40`.

Hai vế lấy từ luồng bằng đặc tả, không gõ lại lời dịch. Lỗi nghĩa giữ cặp và ghi note; vế thêm/lược cắt riêng, đủ nội dung/lý do trong `_bo` và `notes.xlsx`. Không chia câu kể ở dấu phẩy; đoạn/bài thơ kết dấu phẩy OCR trước đơn vị mới gắn Có cần ảnh, không đoán dấu chấm. Đã khôi phục 95 phép sửa OCR cũ đổi chữ/tác động thân vế, giữ nguyên văn và cờ ảnh. Log chi tiết ở `check/`; mẫu gốc giữ nguyên, không rút lại sau gộp.

Mẫu tự kiểm 10% gốc được chấm trên hai luồng chữ trước khi có ảnh, không phải kiểm định độc lập và không đo lại tỷ lệ sau sửa. Đợt bổ sung đọc PDF nguồn tại Data cho đúng 80 cặp ưu tiên, không chép PDF/ảnh vào gói. Chỉ 2 cờ ưu tiên chưa chắc cần xem tiếp; 338 cờ ngoài phạm vi giữ nguyên.

## Soát ảnh ưu tiên — cập nhật 11/12/2026 20:58

Đã soát ảnh 20/80 cặp trong can_xem_anh_uu_tien.tsv. Tổng cặp 3177; tổng cờ Có 397; cờ ưu tiên còn 59; cờ ngoài 80 giữ nguyên 338. Rebuild --ha-from 40 và validate: LỖI: không có. Các số 417 cờ ở phần bàn giao phía trên là trước lượt kiểm ảnh này. Chỉ sửa 20 id đầu; PDF đọc từ Data, không sửa Data hoặc commit PDF/ảnh.

## Soát ảnh ưu tiên — mốc 40/80

Số liệu export24.py: đã xem 40/80; tổng cặp 3177; tổng cờ Có 377; cờ ưu tiên còn 39; cờ ngoài 80 giữ nguyên 338. Cặp sửa OCR Hán 32, Việt 32, MASK 0. Rebuild --ha-from 40; validate LỖI: không có, CẢNH BÁO: không có. Log anh_21_40_*.log.

## Soát ảnh ưu tiên — mốc 60/80

Số liệu export24.py: đã xem 60/80; tổng cặp 3177; tổng cờ Có 360; cờ ưu tiên còn 22; đã xem còn Có 2; ngoài 80 giữ nguyên 338. Cặp sửa OCR Hán 52, Việt 48, MASK 0. Rebuild --ha-from 40; validate LỖI: không có, CẢNH BÁO: không có. Log anh_41_60_*.log.

## Soát ảnh ưu tiên — hoàn tất 80/80

Số liệu export24.py: đã xem 80/80; chưa xem 0; tổng cặp 3177; tổng cờ Có 340, trong đó ưu tiên 2 và ngoài danh sách 338. Cặp sửa OCR Hán 72, Việt 66, MASK 0. Đoạn không dóng 625. Rebuild --ha-from 40; validate LỖI: không có, CẢNH BÁO: không có. Log anh_61_80_*.log. Bảng đầu trang đã cập nhật; các mốc 20/40/60 phía trên là lịch sử.

Hai cặp giữ Có: 24-200-14 (ảnh tên Việt Ích-Tắc/Ích-Tác chưa rõ); 24-205-29 (昇龍旣陥: câu Huệ vào Thăng Long ở phần bị cắt của cặp trước có thể là dịch ý, chưa đủ chắc để kết luận lược hẳn). Không sửa cặp ngoài danh sách 80. Quyết định, số trang PDF thực tế và phép sửa chữ lưu tại check/soat_anh_80.json và đúng id trong spec.
