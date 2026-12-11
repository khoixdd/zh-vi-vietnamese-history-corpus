# CV01_HVB_24 — Ngự chế Việt sử tổng vịnh (御製越史總詠集)

Đã dóng hết các luồng chữ theo cách B, t01–t50, đến Tổng bình; hoàn tất các lô tiếp từ t32 Đồng Hanh Phát. Đây là gói text; đã đọc PDF nguồn trong Data để soát các cặp ưu tiên. PDF/ảnh không đóng kèm theo yêu cầu.

| Chỉ số từ export24.py | Kết quả |
|---|---:|
| Cặp / dòng Hán / dòng Việt | 3,177 / 3,177 / 3,177 |
| Kiểu dóng | 1-1: 2,155; 1-n: 779; n-1: 55; n-n: 188 |
| Luồng Hán đã xử lý (gồm đoạn bỏ) | 73,634/73,634 — 100%, trang 159 |
| Việt Thượng / Trung / Hạ | hết PDF 323 / 227 / 207 |
| Cặp cần xem ảnh | 397 |
| Đoạn không dóng / dòng notes | 620 / 1150 |
| Mẫu cố định trước sửa | 323/3222 (seed 20261211) |
| Cặp có lỗi trước sửa | 16/323 = 4.95%; Wilson 95% 3.07–7.89% |
| Nhãn OMISSION / ADDITION / MISSING | 3 / 6 / 7 |

## Nguồn và công cụ

Text Hán gõ sẵn: 159 tệp page_001–159. Text Việt OCR có sẵn: Thượng 323, Trung 227, Hạ 207 tệp (tham chiếu trang PDF). `02_ocr_tho` gộp nguyên nội dung từng tệp, thêm mốc `=====page N=====`; danh sách hash đầu vào ở `check/nguon_sha256.json` bên thư mục redo/HVB24. Không chạy OCR/API mới; không sửa inputs hoặc Data.

Trong gói, 01_nguon chỉ có ghi chú. PDF nguồn đã có tại Data/CV01_HVB_24/01_nguon và được đọc trực tiếp, không sửa Data, không commit PDF/ảnh. Chỉ số trang Hán của luồng OCR khác số trang PDF; log ghi số trang PDF sau khi tìm đúng mục.

Công cụ: Python 3, `s24.py`/`rebuild.sh`, `export24.py`, openpyxl; kiểm gói bằng validator có sẵn `scripts/validate_package.py`. Dựng lại từ R:

```bash
TAP_HA_FROM=40 bash redo/HVB24/scripts/rebuild.sh
python3 redo/HVB24/scripts/export24.py
python3 scripts/validate_package.py redo/HVB24/out/CV01_HVB_24 HVB_24 --show 40
```

Python xuất/validate cần openpyxl. Baseline trước viết t32 đã kiểm đúng 1.808 cặp ở t31; số lô cũ thay đổi sau gộp/sửa tự kiểm, không phải baseline thất bại.

## Cách B và truy vết

Cả Hán và Việt lấy bằng mốc nguyên văn trong luồng có sẵn; không gõ lại lời dịch. `s24.py` thực hiện làm sạch nhẹ đã bàn giao (nối dòng, mốc tờ, số chú thích, rác tách biệt). Đợt soát 80 cặp cho phép sửa OCR nhìn rõ trong ảnh bằng ~ X=>Y, vẫn cắt từ luồng và không gõ lại câu dịch. Chỉ xóa rác hai đầu khi xuất, mỗi thay đổi có log `check/lam_sach_dau_cuoi.tsv`. Đã khôi phục 95 phép sửa OCR cũ đổi chữ/tác động thân vế, lưu `check/khoi_phuc_ocr_nguyen_van.json`, đánh cờ ảnh. Hai dịch chuyển lời chú Hán kế thừa t03/t06 lấy nguyên chuỗi từ nguồn và được ghi trong đặc tả/note, không sáng tác chữ.

Vế Việt thêm hoặc vế Hán bị lược được cắt riêng bằng đặc tả, ghi đủ nguyên văn và lý do trong `doan_khong_dong.tsv` và sheet CAN_RA_SOAT. Khác tên, số, chức, lỗi nghĩa giữ cặp, ghi note. Chú âm Hán chép liền mặc định giữ. Nguyên văn Hán OCR/phiên âm Việt, chú thích dịch giả, đầu trang, mục lục, đính chính, ấn loát không có Hán tương ứng được ghi đoạn bỏ. Nhiều bản tạm dịch cùng bài thơ giữ cả.

Không chia câu kể ở dấu phẩy: đã rà và gộp các ranh giới giữa đoạn kể, bảo toàn chữ hai luồng. Một số toàn đoạn, toàn bài thơ, lời phê kết bằng dấu phẩy OCR trước đơn vị mới; giữ đơn vị trọn vẹn và đánh Có cần xem ảnh, không đoán thành dấu chấm.

TSV không tiêu đề, một tab/dòng. XLSX có DONG_HANG (Hán/Việt) và TRA_CUU (số dòng, id, trang, mục, kiểu, note, cờ ảnh, lô). `03_text_sach` khớp từng dòng TSV. `notes.xlsx` giữ notes, CAN_RA_SOAT đầy đủ không rút gọn nội dung, CAN_KIEM_ANH.

## Tự kiểm 10%

Mẫu 323 cặp được rút bằng random.Random(20261211).sample từ 3.222 cặp trước sửa, ceil(10%), giữ nguyên `check/mau_10pct_goc.tsv`; không rút lại sau khi gộp còn 3,177 cặp. Đã đọc từng cặp trên hai luồng chữ và chấm OMISSION/ADDITION/MISSING theo chuẩn chặt. `tu_kiem_tra_10pct.tsv` có văn bản mẫu gốc, nhãn trước sửa, nhận xét, id/dòng hiện tại sau gộp. Các cặp lỗi đã sửa/gộp/khôi phục và rà cùng kiểu toàn đặc tả. Tỷ lệ 4.95% và Wilson trên là **trước sửa**, không phải ước lượng sau sửa hay cam kết hết lỗi; không tự đặt tỷ lệ sau sửa bằng 0.

Giới hạn của mẫu tự kiểm 10% gốc: lúc chấm chưa có ảnh, không có người kiểm độc lập; OCR hỏng và khác nghĩa còn giữ nguyên, cần kiểm các cờ Có. Kiểm cú pháp/định dạng không thay kiểm chuyên môn.

## Công cụ và vai trò của trợ lý AI

Codex đọc hai luồng chữ, chọn mốc và viết đặc tả theo phạm vi nghĩa, ghi vế thêm/lược/lỗi nghĩa, rà ranh giới, chấm từng cặp mẫu, xuất XLSX/TSV và chạy kiểm tra. Script cắt văn bản từ luồng và kiểm con trỏ; không dùng mô hình tự cho điểm thay đọc mẫu. Giai đoạn dóng ban đầu chưa xem ảnh; đợt bổ sung đọc ảnh đúng danh sách 80 cặp và chỉ sửa chữ nhìn rõ; không dùng OCR hay API bên ngoài mới. Nhận định còn nghi ngờ được ghi để chủ dự án kiểm ảnh.

## Việc chủ dự án cần làm

Khi nộp chính thức, chủ dự án tự gắn PDF thật vào 01_nguon. Chỉ cờ ưu tiên còn chưa chắc sau đọc ảnh cần xem tiếp; 247 cờ dấu phẩy và 90 cờ bỏ sửa OCR cũ nằm ngoài phạm vi, giữ nguyên. Sau đó tự thay bản nộp cũ trong Data/Submission trên máy gốc. Tác vụ này không ghi đè các thư mục đó.

## Đợt soát ảnh 80 cặp ưu tiên

Đã xem 20/80; còn 60 chưa xem; trong phần đã xem còn 0 cờ Có. Tổng cờ ưu tiên hiện còn 59; 338 cờ ngoài danh sách giữ nguyên. Có 15 cặp sửa OCR Hán và 13 cặp sửa OCR Việt theo ảnh, 0 cặp có [MASK]. Các nhóm có thể giao nhau. Đây là lượt kiểm có mục tiêu, không phải mẫu ngẫu nhiên/tỷ lệ lỗi mới.

Quyết định chi tiết ở check/soat_anh_80.json, check/can_xem_anh_uu_tien.tsv và đúng dòng id trong đặc tả. Sai số/nghĩa có sẵn trong bản dịch giữ nguyên; không đọc chắc thì mỗi chữ một [MASK], giữ Có và ghi đã xem ảnh, chưa chắc.
