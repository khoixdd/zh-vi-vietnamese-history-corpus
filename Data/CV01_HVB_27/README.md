# CV01 — HVB_27: Quốc Triều Hình Luật

Bản bàn giao dữ liệu Hán–Việt. Ngày đóng gói: 29/11/2026 10:03.

## Kết quả

| Chỉ số | Giá trị |
|---|---:|
| Cặp Hán–Việt | 1.629 |
| Dòng Hán / dòng Việt trong bảng dóng | 1.629 / 1.629 |
| Dòng nội dung han.txt / viet.txt | 1.629 / 722 |
| Kiểu dóng | 1-1: 1.612 · 1-n: 16 · n-1: 1 |
| Cặp có [MASK] | 25 |
| Cặp còn gắn cờ cần đối chiếu ảnh | 0 |
| Ghi chú nguồn/dịch trong notes.xlsx | 214 (210 có liên kết dòng TSV) |

File chính: `04_dong_hang/HVB_27_parallel.tsv` và `04_dong_hang/HVB_27_parallel.xlsx`. Sheet `DONG_HANG` gồm hai cột Hán/Việt; `TRA_CUU` ghi trang nguồn, đơn vị và ghi chú. TSV không có dòng tiêu đề.

## Nguồn tài liệu

| | Bản Hán | Bản Việt |
|---|---|---|
| Tài liệu | Quốc Triều Hình Luật (黎朝刑律), bản chép tay chữ dọc | Quốc Triều Hình Luật, bản dịch Nguyễn Ngọc Nhuận, Nguyễn Tá Nhí |
| Ngôn ngữ | Hán | Việt |
| Link nguồn | https://drive.google.com/file/d/1C2tIBVpPB_SLjyF_-P05a42PZTqMB_rN/view (theo sheet phân công `DAGK_CV01.xlsx`) | https://drive.google.com/file/d/1DtDIepBrsSeNC5H98ZzvFPMFhYyffhp_/view |
| Tệp trong gói | `01_nguon/han/Quoc_Trieu_Hinh_Luat_han.pdf` + ảnh trang `0001–0156.png` (219 dpi, xuất từ PDF) | `01_nguon/viet/Quoc_Trieu_Hinh_Luat_viet.pdf` |
| Định dạng | PDF scan, không có lớp text | PDF có lớp text |
| Số trang | 156 (trang 1–2 bìa, mục lục; chính văn bắt đầu từ trang 3) | 125 (nội dung 6–101; 102–125 bảng tóm lược) |
| Phạm vi dùng | toàn bộ (6 quyển, 722 điều); lề có nhãn `第N條` đánh số liên tục, dùng làm mốc khớp số điều | trang 6–101 (chính văn); bỏ trang 102–125 (bảng tóm lược, theo ghi chú TA) |
| OCR / trích xuất | Kim Hán Nôm + HunyuanOCR (cả hai đủ 156 trang), bỏ phiếu → `02_ocr_tho/han/` | lớp text PyMuPDF → `02_ocr_tho/viet/QTHL_viet_pdftext.txt` |

## Phạm vi, đề mục và trang nguồn

`03_text_sach/han.txt` chứa các vế Hán đã hiệu đính và dóng, không phải bản chép toàn văn nguồn. `han_nguon.tsv` tra dòng Hán về cặp và trang PDF. Số trang PDF khác số trang in và số điều; marker lấy trang đầu khi câu trải qua nhiều trang.

- Có cặp ở 706/722 điều; chưa có cặp tại 207, 214, 219, 272, 276, 277, 278, 279, 280, 281, 328, 394, 471, 693, 694, 695. Có cặp trong một điều không chứng minh đã dóng đủ mọi vế.
- Phần đầu đã có ba cặp về hình roi, trượng và tử tại PDF Hán 3–4. Phần đồ/lưu chưa tìm thấy đối ứng trong hai trang này; không coi bản dóng là toàn văn hoàn chỉnh.
- Tiêu đề chương/quyển và nhãn lề số điều được bỏ khỏi hai cột theo quy tắc; mã điều/mục ở TRA_CUU. Các dấu 一、 trong phần bổ sung hương hỏa giữ như bản chép, không tự đánh lại thành chuỗi 1, 2, 3.
- PDF Hán 16 được đọc sau trang 23 trong thứ tự nội dung, nên marker có thể lùi. Khoảng trang đầy đủ ở TRA_CUU và `03_text_sach/han_nguon.tsv`.
- PDF dùng OCR và PDF gốc ban đầu có cùng 156 ảnh trang theo thứ tự đảo ngược: trang OCR N tương ứng trang gốc 157−N. Xem `01_nguon/han/doi_chieu_thu_tu_nguon.tsv`. Đối chiếu được các bản PDF cục bộ; chưa xác minh tệp thực tế của phiên Kaggle đã chạy.
- Bản Việt in số điều 460 thành 560. Ảnh Hán có chỗ bị gạch/nhòe; không tạo chữ hoặc dịch ngược từ Việt để lấp. Các chênh lệch nghĩa, số và lỗi gõ ngay trong bản Việt nguồn ghi ở notes, không viết lại bản dịch.

## Quy tắc xử lý và công cụ

Đơn vị dóng là câu hoặc nhóm câu trọn nghĩa, không cắt ở dấu phẩy để tăng số cặp. Bản Việt lấy nguyên văn theo tham chiếu; chỉ hiệu đính lỗi OCR khi đối chiếu ảnh. Lỗi dịch nguồn ghi trong `notes.xlsx`; đề xuất trong notes chưa được áp vào cột Việt. Phần Hán không có dịch đối ứng được lược và ghi chú; cặp Việt thêm hẳn trường hợp/chú thích dài không có trong Hán được bỏ. Chữ chưa đọc chắc giữ `[MASK]`.

PyMuPDF trích lớp chữ Việt. HunyuanOCR trên Kaggle và Kim Hán Nôm nhận dạng Hán; đối chứng OCR và đọc ảnh để hiệu đính. Quy hoạch động theo độ dài và tín hiệu từ vựng hỗ trợ khớp điều; openpyxl xuất Excel.

Claude và Codex hỗ trợ viết script, đề xuất dấu câu, hiệu đính theo ảnh và lọc cặp nghi vấn. Đầu ra AI không mặc nhiên được coi là đúng; các giới hạn nguồn và chỗ chưa chắc được giữ trong bảng tra/notes. Không dùng AI tạo bản dịch để bù phần thiếu.

## Tự kiểm tra

Mẫu lịch sử: 163 cặp, có 4 lỗi dóng ban đầu (2,45%); khoảng tin cậy 95% Wilson: 0,96%–6,14%. Mẫu được giữ nguyên sau sửa, không rút lại. Đây là tỷ lệ lỗi dóng ở thời điểm lấy mẫu, không phải tỷ lệ lỗi OCR/ngữ nghĩa hiện tại.

| Loại lỗi | Số cặp |
|---|---:|
| OMISSION | 2 |
| ADDITION | 2 |
| MISSING | 0 |

Seed 20261118. Đã gộp 37.2, lược phần không được dịch ở 264.2, bỏ 425.1/429.3; giữ mẫu trước sửa trong `tu_kiem_tra_10pct.tsv`. Số dòng trong mẫu lịch sử có thể khác bảng hiện tại, cần tra bằng điều/mục. Đã rà các lỗi cùng kiểu; không coi mẫu là chứng nhận đã đủ toàn văn.

## Cấu trúc và cách kiểm tra

- `01_nguon/`: PDF/ảnh nguồn; `02_ocr_tho/`: OCR hoặc lớp text ban đầu.
- `03_text_sach/`: Hán/Việt sạch cùng bảng ánh xạ nguồn; `04_dong_hang/`: TSV/XLSX và bảng kiểm liên quan.
- `notes.xlsx`: lỗi/chênh lệch nguồn và đề xuất; `tu_kiem_tra_10pct.tsv`: mẫu kiểm tra lịch sử.

Đối chiếu một cặp bằng sheet TRA_CUU và `03_text_sach/han_nguon.tsv`, mở đúng PDF/trang, rồi so với OCR thô. Kiểm tra định dạng yêu cầu TSV và DONG_HANG giống nhau, hai cột, không dòng trống/ô gộp/công thức; các cặp nghi vấn cần xem nguồn. Kiểm tra định dạng đạt không đồng nghĩa mọi câu đúng nghĩa hoặc văn bản đầy đủ.
