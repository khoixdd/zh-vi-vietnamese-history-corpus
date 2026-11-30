# CV01 — HVB_30: Quốc triều đăng khoa lục, quyển 4

## Số liệu phiên bản 30/11/2026

- Cặp Hán–Việt: **167** (171 cặp ở bản Phúc giao trước sửa).
- Dòng Hán/Việt trong bảng dóng: 167/167. TSV và sheet DONG_HANG khớp từng giá trị.
- Dòng không rỗng trong text sạch Hán/Việt: 236/947. Text sạch là nguồn tham chiếu, không được dựng lại từ cặp.
- Ghi chú dóng hàng trong notes.xlsx: 8; gồm cả vị trí đã sửa và còn cần rà, không phải bảng sửa bản dịch.

## Nguồn và công cụ

Bốn tầng thư mục giữ nguồn, OCR thô, text sạch và cặp dóng. Các ảnh/PDF và mọi text nguồn được giữ nguyên byte. Nguồn giao nằm trong Nguon_du_lieu.tsv ở cấp chung. Mốc trang là trang PDF/ảnh, không đồng nhất với số trang in.

JSONL Hán lưu các vùng theo thứ tự cột. JSONL Việt ghi phương thức Luna Vision, model theo tên trong nhật ký là `cx/gpt-5.6-luna`. Nhật ký của thành viên ghi hiệu chỉnh/dóng theo cửa sổ, có mã câu, trang và kiểu ghép. Báo cáo chỉ ghi nhận metadata này, không xác nhận độc lập mọi lần đối chiếu ảnh của quy trình thành viên.

## Sửa dóng hàng lần cuối

Đã thực hiện 5 nhóm thao tác: chỉ đổi liên kết, chuyển điểm cắt, gộp câu/đoạn hoặc chọn thêm các khoảng chữ có sẵn trong 03_text_sach. Không hiệu đính chữ Hán, không sửa lời Việt, không viết bản dịch mới, không chạy OCR và không chấm đề mục. Mọi ký tự từ bảng dóng đầu vào được bảo toàn; phần chọn thêm có đường dẫn và khoảng ký tự nguồn trong nhật ký.

- `04_dong_hang/bang_doi_dong_20261130.tsv` và sheet `TRA_CUU`: ánh xạ dòng hiện tại về dòng Hán/Việt bản Phúc giao.
- `04_dong_hang/sua_dong_hang_20261130.jsonl`: thao tác và tham chiếu chính xác các phần chữ được chọn thêm.
- Sheet `ERROR_FIX_AUDIT` và file `HVB_30_error_fix_audit.jsonl`: nhật ký LỊCH SỬ của bản thành viên, không phải bảng dòng hiện tại. Không dùng chỉ số dòng lịch sử để tra thẳng bảng mới.

## Mẫu kiểm tra dóng hàng

Mẫu ngẫu nhiên trước sửa gồm 18 cặp; seed 20261160. Hai cột của từng cặp được đọc trực tiếp trong TSV/XLSX. Không chấm độ chính xác bản dịch, lỗi chữ, số liệu hoặc đề mục; chưa xác minh ảnh toàn mẫu.

`tu_kiem_tra_10pct.tsv` giữ nguyên các cặp của mẫu trước sửa và ánh xạ về dòng hiện hành. Không rút mẫu khác sau khi gộp. Có 4 dòng mẫu đã được sửa, 2 còn cờ lệch đoạn/phạm vi, 2 chưa chốt và 10 chưa thấy lệch. Một số dòng mẫu có thể cùng trỏ tới một cặp hiện hành sau gộp. Không dùng các số này làm tỷ lệ lỗi đã xác nhận trên toàn bộ tài liệu.

Các vị trí chưa chốt/còn cờ được giữ trong notes.xlsx. Không khẳng định mọi cặp trong bản nộp đã dóng chính xác hoặc phủ đủ toàn văn.
