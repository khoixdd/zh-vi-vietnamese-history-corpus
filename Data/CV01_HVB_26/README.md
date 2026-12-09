# CV01 — HVB_26: Đại Nam Điển Lệ Toát Yếu

Bản bàn giao dữ liệu Hán–Việt. Ngày đóng gói: 29/11/2026 10:03.

## Kết quả

| Chỉ số | Giá trị |
|---|---:|
| Cặp Hán–Việt | 2.976 |
| Dòng Hán / dòng Việt trong bảng dóng | 2.976 / 2.976 |
| Dòng nội dung han.txt / viet.txt | 2.976 / 1.541 |
| Kiểu dóng | 1-1: 2.294 · 1-n: 598 · n-1: 31 · n-n: 53 |
| Cặp có [MASK] | 3 |
| Cặp còn gắn cờ cần đối chiếu ảnh | 0 |
| Ghi chú nguồn/dịch trong notes.xlsx | 154 (152 có liên kết dòng TSV) |

File chính: `04_dong_hang/HVB_26_parallel.tsv` và `04_dong_hang/HVB_26_parallel.xlsx`. Sheet `DONG_HANG` gồm hai cột Hán/Việt; `TRA_CUU` ghi trang nguồn, đơn vị và ghi chú. TSV không có dòng tiêu đề.

## Nguồn tài liệu

| Trường | Bản Hán | Bản Việt |
|---|---|---|
| Tên tài liệu | Đại Nam Điển Lệ Toát Yếu (大南典例撮要), bản khắc bốn quyển | Đại Nam Điển Lệ Toát Yếu, bản dịch có in kèm phiên âm và chữ Hán |
| Ngôn ngữ | Hán | Việt (kèm Hán in và phiên âm) |
| Link nguồn | https://lib.nomfoundation.org/collection/1/subject/2 ; OCR text TA cấp: https://viet-dien.com/read/172/1 | https://drive.google.com/file/d/1YHd9JUUjK5YsCNOVO8zHt_GXFMekNxnA/view (link trong sheet phân công `DAGK_CV01.xlsx`) |
| Tên tệp | `01_nguon/han/Dai_Nam_Dien_Le_Toat_Yeu_Q01.pdf`–`Q04.pdf`; OCR TA `02_ocr_tho/han/DNDLTY_han_vietdien_TA.txt` | `01_nguon/viet/Dai_Nam_Dien_Le_Toat_Yeu_viet.pdf` |
| Số trang | 251 trang ảnh (64 + 70 + 56 + 61) | 566 trang PDF; 276 trang dịch nghĩa |
| Định dạng | PDF Scan (+ text OCR do TA cấp) | PDF Scan |
| Phạm vi | Toàn bộ sáu mục Lại, Hộ, Lễ, Binh, Hình, Công | Toàn bộ, PDF Việt 6–566 |
| Ghi chú | Mốc 4, 98, 122 vắng trong OCR TA (xem dưới) | Thiếu trang in 323–324, 349–350 (theo TA); bắt đầu từ trang in 2 |

## Phạm vi, đề mục và trang nguồn

`03_text_sach/han.txt` chứa các vế Hán đã hiệu đính và dóng, không phải bản chép toàn văn nguồn. `han_nguon.tsv` tra dòng Hán về cặp và trang PDF. Số trang PDF khác số trang in và số điều; marker lấy trang đầu khi câu trải qua nhiều trang.

- Nhiều đề mục đã được phục hồi theo ảnh, gồm Phủ Tôn nhân, Viện Cơ mật, Khâm thiên giám và Hồi ty. Bảng `03_text_sach/kiem_tra_de_muc_da_phuc_hoi.tsv` truy vết các đề mục đã lập danh sách; không chứng minh đã rà đủ mọi đề mục trong nguồn.
- `viet.txt` giữ đủ marker PDF 1–566; trang không có đoạn dịch để trống. Các đoạn nối ở PDF 308, 360, 544 đã ghép vào trang bắt đầu 306, 358, 542; khoảng trang vẫn ghi trong bảng tra. Không tự đánh lại số trang in.
- PDF Việt thiếu ảnh của trang in 323–324 và 349–350. Bảng `viet_pages.tsv` và `page_gaps.tsv` trong `03_text_sach/` giải thích ánh xạ và khoảng thiếu.
- Đề mục 44 tại PDF Việt 38 (trang in 39) bị cụt ngay trong nguồn sau 'Tri phủ, tri huyện, tr'; không tự bổ sung. Số đầu đoạn giữa 172 và 174 tại PDF 292 còn nhòe; xem `03_text_sach/phan_loai_10_so_muc.tsv`.
- OCR Hán TA vắng các mốc 4, 98, 122; mốc 4 là mục lục, 98/122 là chính văn. Đối chiếu thêm Hán in kèm PDF Việt; `03_text_sach/han_ta_hieu_dinh.txt` giữ bản TA hiệu đính bước đầu và không được coi là toàn văn đầy đủ.
- Cột trang Hán của phần lớn cặp chỉ PDF Việt có in kèm Hán, không phải trang của bốn quyển Q01–Q04. Còn chữ/chỗ nhòe được giữ [MASK] hoặc ghi cần cân nhắc; không khẳng định mọi chữ OCR đã chính xác.

## Quy tắc xử lý và công cụ

Đơn vị dóng là câu hoặc nhóm câu trọn nghĩa, không cắt ở dấu phẩy để tăng số cặp. Bản Việt lấy nguyên văn theo tham chiếu; chỉ hiệu đính lỗi OCR khi đối chiếu ảnh. Lỗi dịch nguồn ghi trong `notes.xlsx`; đề xuất trong notes chưa được áp vào cột Việt. Phần Hán không có dịch đối ứng được lược và ghi chú; cặp Việt thêm hẳn trường hợp/chú thích dài không có trong Hán được bỏ. Chữ chưa đọc chắc giữ `[MASK]`.

PaddleOCR trên Kaggle nhận dạng bản Việt; bản Hán dùng text TA và Hán in kèm trong PDF Việt. PyMuPDF hỗ trợ đọc ảnh/trang; các script dnd hỗ trợ làm sạch, tham chiếu, dóng lô; openpyxl xuất Excel.

Claude và Codex hỗ trợ viết script, đề xuất dấu câu, hiệu đính theo ảnh và lọc cặp nghi vấn. Đầu ra AI không mặc nhiên được coi là đúng; các giới hạn nguồn và chỗ chưa chắc được giữ trong bảng tra/notes. Không dùng AI tạo bản dịch để bù phần thiếu.

## Tự kiểm tra

Mẫu lịch sử: 300 cặp, có 6 lỗi dóng ban đầu (2,00%); khoảng tin cậy 95% Wilson: 0,92%–4,29%. Mẫu được giữ nguyên sau sửa, không rút lại. Đây là tỷ lệ lỗi dóng ở thời điểm lấy mẫu, không phải tỷ lệ lỗi OCR/ngữ nghĩa hiện tại.

| Loại lỗi | Số cặp |
|---|---:|
| OMISSION | 6 |
| ADDITION | 0 |
| MISSING | 0 |

Mẫu phân tầng: 228 cặp trên phần đầu, seed 20261119; 72 cặp bổ sung, seed 20261120. Có 6 OMISSION ban đầu đã sửa bằng khôi phục/gộp phần đối ứng. Wilson nêu trên tính gộp, chưa phản ánh thiết kế phân tầng. `tu_kiem_tra_10pct_hien_tai.tsv` tra lại cặp hiện hành; bản không hậu tố giữ bằng chứng trước sửa.

## Cấu trúc và cách kiểm tra

- `01_nguon/`: PDF/ảnh nguồn; `02_ocr_tho/`: OCR hoặc lớp text ban đầu.
- `03_text_sach/`: Hán/Việt sạch cùng bảng ánh xạ nguồn; `04_dong_hang/`: TSV/XLSX và bảng kiểm liên quan.
- `notes.xlsx`: lỗi/chênh lệch nguồn và đề xuất; `tu_kiem_tra_10pct.tsv`: mẫu kiểm tra lịch sử.

Đối chiếu một cặp bằng sheet TRA_CUU và `03_text_sach/han_nguon.tsv`, mở đúng PDF/trang, rồi so với OCR thô. Kiểm tra định dạng yêu cầu TSV và DONG_HANG giống nhau, hai cột, không dòng trống/ô gộp/công thức; các cặp nghi vấn cần xem nguồn. Kiểm tra định dạng đạt không đồng nghĩa mọi câu đúng nghĩa hoặc văn bản đầy đủ.
