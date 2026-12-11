# Kiểm tra độc lập bản làm lại HVB_25 (Đăng khoa lục sưu giảng)

Bạn là người kiểm tra độc lập. Nhiệm vụ: xác minh gói HVB_25 do Claude làm lại ngày 11/12/2026, rồi báo kết quả cho Khôi. **Chỉ đọc và báo cáo.** Không sửa cặp, không sửa lô, không chép gói vào `Submission/`. Mọi tệp kiểm tra của bạn ghi vào `work/recheck_HVB24_25_30_20261210/redo/HVB25/codex_check/`.

Trước khi bắt đầu, đọc `AGENTS.md` (quy tắc dữ liệu ở mục 3, bảo mật ở mục 2). Dùng `.venv/bin/python -I` vì openpyxl chỉ có trong venv. Đường dẫn thư mục dự án có dấu cách (`NLP /midterm`), nhớ đặt trong ngoặc kép.

## 1. Bối cảnh

- Giáo viên đã trả lại bộ HVB24/25/30 cũ vì tỷ lệ lỗi cao. Riêng HVB25 bị chấm 143 lỗi trên mẫu 151 cặp. Audit của Claude cho thấy lỗi chủ yếu do ranh giới cặp trôi: bản cũ dóng LaBSE + DP trên cả cuốn.
- Bản làm lại dóng tay theo từng tiểu sử, đọc ảnh cả hai phía. Bản cũ không được dùng lại.
- **Nguồn Hán:** văn bản Việt Điển 359 do giáo viên giao, tệp `work/登科錄搜講 - Đăng khoa lục sưu giảng.txt`. Văn bản này giống hệt 143 trang trong `inputs/CV01_HVB_25/02_ocr_tho/han/page_*.txt`. Ảnh Hán: `inputs/CV01_HVB_25/01_nguon/han/images/nlvnpf-0146-NNN.jpg`, mỗi ảnh là một trang đôi, đọc từ phải sang trái. Ảnh 144–146 là thước màu và bìa.
- **Nguồn Việt:** `inputs/CV01_HVB_25/01_nguon/viet/DKLSG_viet.pdf`. OCR Tesseract của tệp này hầu như không dùng được, nên vế Việt được chép theo ảnh. Ánh xạ trang:
  - PDF 20–73 là trang in 1–54; PDF 74 lặp lại trang in 54.
  - Thiếu trang in 73: PDF 92 là trang in 72, PDF 93 là trang in 74; PDF 94 lặp lại trang in 74.
  - Từ PDF 95 trở đi, PDF n là trang in n−20.
  - PDF 217–231 là Phụ lục; PDF 232–241 là danh mục sách.
- **Hai giai đoạn làm:**
  1. Ảnh Hán 1–96 ↔ Việt PDF 20–191 (lô pilot, lo03–lo28; 1.263 cặp). Vế Hán lấy văn bản giáo viên làm nền, sửa chỗ đọc sai theo ảnh, ghi trong `note`. Sau đó script `b_tra_dithe.py` trả 721 chữ dị thể về đúng dạng trong văn bản giáo viên.
  2. **Cách B** (Khôi duyệt 11/12), từ ảnh 96 đến hết: vế Hán cắt nguyên văn từ văn bản giáo viên bằng mốc đầu…cuối (`b_make.py`), chỉ xem ảnh ở chỗ nghi. Script kiểm tra cặp sau bắt đầu đúng chỗ cặp trước kết thúc.
- **Bản dịch chỉ phủ đến Hán tờ 108.**
  - Hán tờ 102–107 (Nguyễn Hiền, Nguyễn Văn Huy, Phùng Khắc Khoan) và toàn bộ tờ 109–143 không được dịch. Các đoạn này không có cặp, được ghi ở sheet `CAN_RA_SOAT`.
  - Bài phú 掖庭羊車賦 (Hán tờ 48–49) được dóng với phần "Dịch nghĩa" ở Việt PDF 213–216.
  - Câu đối 四目/三川 (Hán tờ 53) được dóng với Việt PDF 206–207.
- **Quy tắc đã áp dụng:**
  - Chỉ cắt cặp ở chỗ cả hai vế kết thúc câu; khi không chắc thì gộp (n-n).
  - Tiêu đề tên người bên Việt được ghép vào cặp mở đầu (1-n).
  - Đoạn hay câu bản dịch thêm hẳn thì bỏ. Vế Hán mà bản dịch lược hẳn thì cắt khỏi vế Hán. Cả hai trường hợp đều ghi vào `CAN_RA_SOAT`.
  - Không sửa lời dịch.
  - Chú thích chữ nhỏ trong bản Hán để trong `（）`; chữ đọc không chắc ghi `[MASK]`; chữ son ở lề không chép.

## 2. Tệp cần biết

Gốc: `work/recheck_HVB24_25_30_20261210/redo/HVB25/` (dưới đây viết tắt `R/`).

| Tệp | Nội dung |
|---|---|
| `R/out/CV01_HVB_25/` | Gói đã xuất: `04_dong_hang/HVB_25_parallel.{tsv,xlsx}`, `03_text_sach/{han,viet}.txt`, `notes.xlsx`, `README.md`, `tu_kiem_tra_10pct.tsv`. `01_nguon` là symlink tới `inputs/`. `02_ocr_tho` có mốc `=====page N=====`. |
| `R/out/thong_ke.json` | Số liệu do `b_export.py` sinh ra. |
| `R/pilot/lo01_*.tsv`, `R/pilot/lo02_*.tsv`, `R/lo/lo03…lo31_*.tsv` | Cặp theo lô. 9 cột: `id han_img viet_pdf section kieu han viet note can_kiem_anh`. Mã cặp `25-SSS-NN`. |
| `R/pilot/lo01_bo_khong_dong.tsv`, `R/lo/*_bo.tsv`, `R/lo/lo32_cat_vean_luoc_bo.tsv` | Đoạn không dóng, kèm lý do. `lo32` ghi các vế Hán bị cắt và các câu Việt bị bỏ sau lượt tự kiểm. |
| `R/spec/lo29.spec`, `lo30.spec`, `lo31_phu.spec`, `lo31_tumuc.spec` | Đặc tả cách B (mốc Hán + vế Việt). |
| `R/lo_truoc_tra_dithe/` | Bản lô 1–96 trước khi trả dị thể. |
| `R/check/dithe_tra_lai.tsv` | Bảng 174 loại dị thể đã trả về. |
| `R/check/mau10_cham.tsv` | Mẫu tự kiểm 141 cặp (seed 20261211) kèm nhãn. |
| `R/check/BAO_CAO_KIEM_TRA.md` | Kiểm tra nguồn trước đó (vế Việt so OCR, vế Hán so văn bản giáo viên). |
| `R/STATE.md` | Trạng thái và quy trình từng lô. |
| `R/scripts/render.sh H1 H4 V1 V6` | Xuất ảnh vào `R/img/`: `hanNNN.jpg` và `vietAAA_BBB.jpg` (hai trang PDF liền nhau). |

**Không được chạy lại**, vì sẽ ghi đè các sửa đã làm tay:
- `b_tra_dithe.py`: nó đọc từ bản sao lưu.
- `b_make.py` cho lo29 và lo30: spec chưa có các vế cắt sau lượt tự kiểm, ví dụ 25-103-03, 25-108-04, 25-115-01, 25-116-01.

`b_export.py` chạy lại được. Nó chỉ đọc các lô rồi ghi `out/`.

## 3. Số liệu Claude báo (cần xác minh lại)

- 1.407 cặp; kiểu dóng 1-1 736, 1-n 271, n-1 80, n-n 320.
- 8 cặp có `[MASK]`; 71 cặp gắn cờ `can_kiem_anh`.
- `notes` 218 dòng; `CAN_RA_SOAT` 122 dòng.
- 39.631 chữ Hán và 48.235 âm tiết Việt trong các cặp.
- Tự kiểm 141 cặp: 1 OMISSION (dòng 441) + 1 ADDITION (dòng 810) = 1,4% (Wilson 95%: 0,4–5,0%). Nếu tính cả 3 cặp lệch nhẹ (mẫu số 4, 15, 105): 3,5%.
- `validate_package.py` báo `LỖI: không có`. Còn 4 cặp nghi vấn (dòng 218, 576, 773, 845), Claude giữ nguyên.

## 4. Việc cần kiểm

1. **Định dạng.**
   - Chạy `validate_package.py CV01_HVB_25 HVB_25 --show 40` trong `R/out/`.
   - TSV phải đủ 1.407 dòng, mỗi dòng đúng 1 tab, không có dòng tiêu đề.
   - Sheet `DONG_HANG` khớp TSV từng ô; `03_text_sach` khớp từng dòng với TSV.
   - `notes.xlsx` có đủ 3 sheet; `README.md` có đủ các mục mà AGENTS.md yêu cầu.
2. **Số liệu.** Tự đếm lại từ TSV, XLSX và các lô, so với mục 3 và với README. Ghi mọi chỗ lệch.
3. **Độ phủ vế Hán, tờ 96–143.** Ghép vế Hán của các cặp lo28 (phần từ tờ 96), lo29, lo30 với các đoạn `_bo` theo thứ tự. Kết quả phải bằng văn bản giáo viên tờ 96–143, sau khi bỏ dòng số tờ và các dòng rác/TRIM trong `R/scripts/b_junk.tsv`. Ngoại lệ là các sửa có ghi chú, như 奏喜→夫人喜 ở 25-104-05, và các vế đã cắt (ghi trong lo32). Báo mọi đoạn thừa hoặc thiếu.
4. **Chấm độc lập** (việc quan trọng nhất).
   - Rút mẫu mới 60 cặp từ TSV hiện tại bằng `random.Random(20261212).sample(range(1407), 60)`.
   - Ghi mẫu vào `codex_check/mau60.tsv` trước khi chấm, kèm SHA-256 của TSV gốc.
   - Với mỗi cặp, xem ảnh Hán và ảnh Việt bằng `render.sh`, lấy số trang từ `TRA_CUU`.
   - Gán nhãn OMISSION / ADDITION / MISSING / ĐẠT. Câu Hán thừa mà bản dịch không có là OMISSION; câu Việt thêm mà Hán không có là ADDITION; ghép nhầm là MISSING. Lời giải thích ngắn trong ngoặc, hoặc khác biệt vài chữ về tên, số, năm khoa, thì không tính lỗi, nhưng ghi lại.
   - Kiểm thêm hai điều: vế Việt có chép đúng ảnh bản in không, và vế Hán ở cặp thuộc tờ ≤ 96 có khớp ảnh không.
   - Báo tỷ lệ lỗi và khoảng Wilson 95%.
5. **Các chỗ cắt và bỏ.** Đọc toàn bộ `lo32_cat_vean_luoc_bo.tsv` (24 dòng) cùng các cặp liên quan. Xác nhận vế bị cắt đúng là phần bản dịch không dịch, câu Việt bị bỏ đúng là câu bản dịch thêm, và câu còn lại vẫn trọn nghĩa.
6. **Đoạn không dóng.** Lấy mẫu khoảng 15 dòng trong `CAN_RA_SOAT`, xem ảnh để xác nhận đoạn đó thật sự không có đối ứng. Ưu tiên các dòng ghi "Bản dịch không có" hoặc "không dịch". Trước đây có một trường hợp ghi sai: câu đối 四目 hóa ra có bản dịch ở tr.206.

## 5. Những điểm Claude tự nêu là còn yếu

- Tỷ lệ 1,4% do chính người dóng chấm.
- Dòng 845 (25-065-29): bản dịch tóm lược một câu Hán dài. Cặp được giữ, nhưng chấm chặt có thể tính OMISSION.
- 25-021-15: bản dịch lược 有神笔臨江力甚. Vế này không cắt vì ranh giới vế không rõ.
- Bước trả dị thể chỉ áp ở những chỗ dóng ký tự khớp với văn bản giáo viên. Vì vậy vài chữ vẫn ở dạng chuẩn hóa, ví dụ 乃爲公葬之 trong 25-021-16.
- Phần cách B không đọc lại từng chữ Hán theo ảnh, nên còn giữ lỗi đọc một chữ của văn bản giáo viên (八/入, 巳/已…).
- Có một số dấu ký hiệu cuối dòng "一" chưa phát hiện (đã TRIM 6 chỗ).
- Vế Việt 25-102-22 kết thúc bằng `.».` sau khi bỏ câu thêm.

## 6. Báo cáo

- Ghi `codex_check/BAO_CAO_CODEX.md` bằng tiếng Việt. Câu đầu nêu kết luận đạt hay không đạt, sau đó là bảng số liệu.
- Liệt kê từng lỗi kèm số dòng, mã cặp, nhãn, bằng chứng (ảnh, trang) và đề xuất sửa. **Không tự sửa.**
- Ghi một dòng vào cuối `TIEN_DO.md`.
