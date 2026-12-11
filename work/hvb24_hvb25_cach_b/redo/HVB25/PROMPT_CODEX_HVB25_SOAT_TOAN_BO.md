# Soát lại toàn bộ HVB25 (Đăng khoa lục sưu giảng), từng cặp, có xem ảnh

Bạn là người kiểm độc lập. Bạn không dóng bản này. Nhiệm vụ: đọc lại **cả 1.406 cặp** của `Data/CV01_HVB_25`, so với ảnh hai bên, ghi kết luận cho từng cặp, sửa lỗi tìm được, rồi xuất lại gói. Tất cả bằng tiếng Việt.

## 1. Bối cảnh

- Ngữ liệu song song Hán–Việt cấp câu. Bản Hán là 登科錄搜講 (bản chép tay, 146 ảnh trang đôi). Bản Việt là bản dịch in "Đăng khoa lục sưu giảng".
- Bản cũ bị giáo viên trả về (143/151 cặp lỗi). Bản này được dóng lại từ đầu ngày 11/12. Đã có hai lượt kiểm:
  - Người dóng tự kiểm 141 cặp, ra 1,4%. Con số này **quá lạc quan**, vì đã xếp những chỗ bản dịch thêm hoặc lược một vế là "lệch nhẹ".
  - Codex kiểm độc lập 60 cặp, có xem ảnh: 9/60 = 15%, gồm 6 ADDITION, 3 OMISSION. Cả 9 lỗi đã sửa. Sau đó có rà cùng kiểu, nhưng chỉ lọc theo ghi chú, nên những chỗ người dóng không nhận ra thì chưa ai xem.
- Vì vậy cần soát toàn bộ. Ước tính còn khoảng 10% cặp lỗi, chủ yếu là bản dịch thêm hoặc lược một vế trong cùng câu.

## 2. Thư mục và nguồn

Làm trong `work/hvb24_hvb25_cach_b/redo/HVB25/` (gọi tắt là `HVB25/`).

| Thứ | Đường dẫn | Ghi chú |
|---|---|---|
| Ảnh Hán | `Data/CV01_HVB_25/01_nguon/han/images/nlvnpf-0146-NNN.jpg` | Mỗi ảnh một trang đôi, đọc **phải sang trái**, từng cột từ trên xuống. Cột `han_img` của cặp = số ảnh NNN. Chú thích chữ nhỏ viết hai dòng trong một cột. |
| Bản dịch Việt | `Data/CV01_HVB_25/01_nguon/viet/DKLSG_viet.pdf` | Cột `viet_pdf` = số trang PDF (vd. `35–36`). PDF thiếu trang in 73 (PDF 92 là tr.72, PDF 93 là tr.74), PDF 74 lặp tr.54, PDF 94 lặp tr.74. |
| Văn bản Hán của giáo viên | `HVB25/out/CV01_HVB_25/02_ocr_tho/han/han_ocr_tho_theo_trang.txt` | Văn bản Việt Điển 359, mốc `=====page N=====` theo số ảnh. Vế Hán lấy chữ và dị thể theo văn bản này. |
| OCR Việt | `HVB25/out/CV01_HVB_25/02_ocr_tho/viet/viet_ocr_tho_theo_trang.txt` | Chỉ để tham khảo, rất nhiều lỗi. |
| **Dữ liệu gốc của các cặp** | `HVB25/pilot/lo01_*.tsv`, `HVB25/pilot/lo02_*.tsv`, `HVB25/lo/loNN_*.tsv` (bỏ các tệp `_bo.tsv`) | 9 cột: `id han_img viet_pdf section kieu han viet note can_kiem_anh`. Thứ tự cặp do `scripts/b_export.py` quyết định. |
| Đoạn đã bỏ | `HVB25/pilot/lo01_bo_khong_dong.tsv`, `HVB25/lo/*_bo.tsv` | Nguyên văn và lý do của các đoạn không dóng. |
| Gói đã nộp | `Data/CV01_HVB_25/` | **Chỉ đọc.** |

Cách dựng hai vế:
- **Vế Việt, lô 01–28:** AI chép tay theo ảnh bản in (không cắt từ OCR). Vì vậy có thể còn **lỗi chép**: sai, thiếu hoặc thừa chữ so với bản in. `check/c1_viet_vs_ocr.tsv` liệt kê những chỗ bản chép khác OCR, có thể dùng làm gợi ý.
- **Vế Việt, lô 29–31:** cũng chép theo ảnh.
- **Vế Hán:** lấy văn bản giáo viên làm nền. Ở ảnh 1–96, những chỗ văn bản đọc sai đã được sửa theo ảnh. Ở ảnh 96–143, vế Hán được cắt nguyên văn bằng script.

## 3. Chuẩn bị (bắt buộc)

1. `git pull` trên `main`, rồi tạo nhánh mới: `git switch -c hvb25-soat-toan-bo`.
2. Cài `openpyxl` nếu chưa có.
3. Kiểm tra điểm xuất phát. Từ `HVB25/`, chạy `python scripts/b_export.py`, rồi so `out/CV01_HVB_25/04_dong_hang/HVB_25_parallel.tsv` với `Data/CV01_HVB_25/04_dong_hang/HVB_25_parallel.tsv`. Hai tệp phải **giống hệt nhau**, 1.406 dòng. Khác thì dừng và báo.
4. Sao lưu: chép `pilot/` thành `pilot_truoc_soat_toan_bo/` và `lo/` thành `lo_truoc_soat_toan_bo/`. Commit bản sao lưu.
5. Kiểm tra bạn **xem được ảnh**: mở thử ảnh `nlvnpf-0146-008.jpg` và trang 35 của PDF Việt (render bằng PyMuPDF hoặc pdftoppm vào một thư mục tạm **ngoài repo**). Không xem được ảnh thì dừng và báo; không soát chỉ bằng văn bản.

**Không chạy lại** `b_make.py`, `b_tra_dithe.py`, `b_sua_codex.py`, `b_ra_cung_kieu.py`. Đây là các script chỉ chạy một lần; chạy lại sẽ ghi đè các sửa đã có.

## 4. Soát từng cặp

Đi theo thứ tự dòng của TSV (1 → 1.406), mỗi đợt 100 dòng. Với mỗi cặp:

1. **Mở ảnh Hán** (`han_img`) và **trang PDF Việt** (`viet_pdf`) của cặp. Xem cả cặp ngay trước và ngay sau để biết ranh giới.
2. **Chấm dóng hàng** theo chuẩn chặt, đúng một nhãn:
   - `DAT`: hai vế cùng nội dung.
   - `OMISSION`: vế Hán có một vế/mệnh đề mà vế Việt không dịch (kể cả khi chỉ thiếu trong cùng câu), hoặc vế Việt thiếu phần có trong Hán.
   - `ADDITION`: vế Việt có một vế/mệnh đề hoặc câu mà Hán không có (lời bàn, giải thích dài, sự kiện thêm), hoặc vế Hán thừa phần thuộc cặp khác.
   - `MISSING`: ghép nhầm, lệch hẳn (vế Việt là bản dịch của đoạn Hán khác).
   - **Không tính lỗi, chỉ ghi lại:** lời giải thích ngắn trong ngoặc; khác vài chữ về tên, số, năm khoa, chức danh, tuổi.
3. **Chấm chữ** (cột riêng, có thể nhiều mục):
   - `CHEP_VIET`: vế Việt khác bản in, vd. sai chữ, thiếu chữ, thừa chữ, gõ nhầm dấu. Lỗi in sẵn trong sách thì giữ nguyên, không phải lỗi chép.
   - `CHU_HAN`: vế Hán khác ảnh làm sai nghĩa (ở ảnh 1–96), hoặc dị thể khác văn bản giáo viên.
   - `MASK`: chỗ `[MASK]` mà ảnh đọc được rõ.
   - `KHONG`: không có lỗi chữ.
4. **Ghi kết luận** vào `HVB25/check/soat_toan_bo.tsv`, **mỗi cặp một dòng, đủ 1.406 dòng**. Các cột:

   `so_dong  id  han_img  viet_pdf  nhan  loi_chu  muc_do(nhe/vua/nang)  mo_ta  thao_tac  da_xem_anh`

   - `mo_ta`: nói cụ thể phần nào thừa hoặc thiếu, trích nguyên văn hai vế.
   - `thao_tac`: thao tác sửa đề xuất (mục 5), để trống nếu `DAT` và `KHONG`.
   - `da_xem_anh`: vd. `H8 phải cột 3–5; V36`.
5. Chỗ xem ảnh vẫn không chắc thì ghi `nhan` theo phán đoán tốt nhất, `mo_ta` bắt đầu bằng `CHƯA CHẮC:`, và không đề xuất sửa.

Sau mỗi đợt 100 dòng: commit `check/soat_toan_bo.tsv`, ghi một dòng vào `HVB25/STATE.md` (đã soát đến dòng nào, đếm nhãn của đợt), rồi push lên nhánh `hvb25-soat-toan-bo`.

## 5. Sửa lỗi

Soát xong toàn bộ thì mới sửa. Viết `HVB25/scripts/b_sua_soat_toan_bo.py`, theo mẫu `scripts/b_sua_codex.py`, với các yêu cầu sau:
- **Đọc từ bản sao lưu** `pilot_truoc_soat_toan_bo/` và `lo_truoc_soat_toan_bo/`, rồi ghi ra `pilot/` và `lo/`. Nhờ vậy chạy lại bao nhiêu lần cũng ra cùng một kết quả.
- Mỗi thao tác là một dòng trong danh sách `OPS`, kèm căn cứ (dòng trong `soat_toan_bo.tsv`). Mỗi chuỗi tìm phải xuất hiện **đúng một lần** trong vế của cặp đó (`assert`).
- Các loại thao tác:
  - `V`: cắt khỏi vế Việt phần bản dịch thêm (ADDITION).
  - `H`: cắt khỏi vế Hán phần bản dịch lược hẳn (OMISSION).
  - `VREP X=>Y`: sửa **lỗi chép** vế Việt cho đúng bản in. Chỉ sửa chữ nhìn rõ trong ảnh, không viết lại câu.
  - `HREP X=>Y`: sửa chữ Hán theo ảnh, giữ dị thể của văn bản giáo viên.
  - `MOVE`: chuyển một đoạn sang cặp kề bên khi ranh giới lệch (MISSING, hoặc ranh giới sai). Ghi rõ đoạn đặt ở đầu hay cuối cặp đích.
  - `DROP`: bỏ cả cặp khi không cứu được.
  - `N`: chỉ thêm ghi chú.
- Mọi phần bị cắt hoặc bỏ ghi vào `lo/lo35_soat_toan_bo_bo.tsv` (nguyên văn và lý do). Mọi thao tác ghi vào `check/sua_soat_toan_bo_log.tsv`. Cặp nào có sửa thì `note` thêm `[Soát toàn bộ: …]`.
- Không tách hay gộp cặp chỉ để đổi số cặp. Chỉ đổi ranh giới ở chỗ đang sai.
- **Không bao giờ sửa lời dịch:** sai số, sai tên, lệch nghĩa của bản dịch thì giữ nguyên, ghi `note`. `VREP` chỉ để vế Việt khớp đúng với bản in.

Sau khi sửa, rà toàn file tìm lỗi cùng kiểu với những lỗi đã thấy (vd. cùng một dịch giả hay thêm câu bàn ở cuối tiểu sử). Ghi kết quả rà vào `check/soat_toan_bo_cung_kieu.tsv`.

## 6. Xuất lại và kiểm tra

Từ `HVB25/`:

```
python scripts/b_sua_soat_toan_bo.py
python scripts/b_export.py
cd ../.. && python scripts/validate_package.py redo/HVB25/out/CV01_HVB_25 HVB_25 --show 40
```

Validate phải ra `LỖI: không có`. Xem từng cặp trong "CẶP NGHI VẤN".

Sau đó cập nhật trong `HVB25/out/CV01_HVB_25/`:
- **`tu_kiem_tra_10pct.tsv`:** giữ nguyên mẫu, không rút lại. Chỉ cập nhật hai cột cuối `so_dong_hien_tai`, `trang_thai_hien_tai` theo mã cặp (`Không đổi` / `Đã sửa sau soát toàn bộ` / `Đã bỏ`).
- **`README.md`:**
  - Mục 1: số cặp, số dòng Hán/Việt, kiểu dóng, `[MASK]`, cờ ảnh, số dòng notes và `CAN_RA_SOAT`. Lấy từ `out/thong_ke.json` và notes.xlsx, không gõ ước lượng.
  - Mục 6: thêm phần **"Soát toàn bộ"**, gồm số cặp theo từng nhãn **trước sửa** trên 1.406 cặp, số lỗi chữ theo loại, số thao tác sửa theo loại, và các cặp còn `CHƯA CHẮC`. Ghi rõ đây là lượt soát của Codex, chưa phải mẫu đo sau sửa.
  - Mục 5: thêm vai trò của Codex trong lượt này.

Commit, push lên `hvb25-soat-toan-bo`.

## 7. Không được làm

- **Không** sửa `Data/`, không đụng `main`, không merge. Chủ dự án sẽ thay bản nộp sau khi kiểm.
- **Không** commit ảnh, PDF, ảnh render hay zip.
- **Không** tự rút mẫu mới để tính tỷ lệ sau sửa. Một lượt kiểm khác sẽ làm việc này.
- **Không** chạy OCR hay gọi API ngoài. Không ghi token hay mật khẩu vào bất kỳ tệp nào.
- **Không** đoán chữ: không đọc chắc thì `[MASK]` hoặc `CHƯA CHẮC`.

## 8. Báo cáo cuối

Trả lời bằng tiếng Việt, câu đầu nói kết quả, sau đó là một bảng:

| Mục | Số |
|---|---|
| Cặp đã soát / tổng | …/1.406 |
| DAT / OMISSION / ADDITION / MISSING (trước sửa) | … |
| Tỷ lệ lỗi dóng trước sửa (trên toàn bộ) | …% |
| Lỗi chữ: CHEP_VIET / CHU_HAN / MASK | … |
| Thao tác sửa: V / H / VREP / HREP / MOVE / DROP | … |
| Cặp còn CHƯA CHẮC | … |
| Số cặp sau sửa | … |
| Validate | … |
| Commit cuối trên `hvb25-soat-toan-bo` | … |

Kèm 5 ví dụ lỗi tiêu biểu (mã cặp, nhãn, trích hai vế, cách sửa). Bước nào chưa làm hoặc làm dở thì nói rõ.
