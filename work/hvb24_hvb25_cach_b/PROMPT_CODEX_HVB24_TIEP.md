# Prompt cho Codex: làm tiếp HVB24 (Ngự chế Việt sử tổng vịnh), dóng hàng theo "cách B"


> **Windows/không có Bash:** dùng `python scripts/rebuild.py` (chạy từ `redo/HVB24`; tập Hạ thêm `--ha-from NN`) thay cho `rebuild.sh`, và gọi `python` hoặc `py` thay cho `python3`. Nếu terminal in lỗi mã hóa, đặt `set PYTHONUTF8=1` (cmd) hoặc `$env:PYTHONUTF8=1` (PowerShell).

Bạn nhận lại việc dóng hàng HVB24 đang dở. Hãy làm tiếp theo **đúng cách đang làm**: cùng công cụ, cùng định dạng đặc tả, cùng chuẩn chấm. Không làm lại từ đầu và không đổi phương pháp.

## 0. Đọc trước khi làm (theo thứ tự)

1. `midterm/AGENTS.md`: quy tắc chung của dự án (bảo mật, định dạng nộp, cách báo cáo).
2. File này.
3. `work/recheck_HVB24_25_30_20261210/redo/HVB24/STATE.md`: dòng "Tiếp theo" cho biết đang dừng ở đâu.
4. Ba tệp đặc tả mẫu, để thấy cách viết:
   - `redo/HVB24/spec/t29.spec`, `t30.spec`, `t31.spec`
   - `redo/HVB24/scripts/s24.py`: đọc docstring và hàm `clean_v`.
5. Mục cuối của `midterm/TIEN_DO.md`.

Mọi đường dẫn dưới đây tính từ `midterm/work/recheck_HVB24_25_30_20261210/` (gọi tắt là `R/`). Trong repo GitHub bàn giao, cấu trúc thư mục y hệt.

## 1. Bối cảnh và quyết định đã chốt

- **Bài tập.** CV01 dựng ngữ liệu song song Hán–Việt cấp câu.
  - HVB24 = 御製越史總詠集 (Ngự chế Việt sử tổng vịnh).
  - Hán: 159 trang text gõ sẵn, gộp lại thành một chuỗi 73.634 ký tự.
  - Việt: OCR bỏ phiếu của bản dịch, gồm ba tập Thượng/Trung/Hạ (323/227/207 trang PDF).
- **Cách B (chủ dự án đã duyệt).**
  - Cả hai vế đều cắt **nguyên văn** từ văn bản có sẵn, bằng mốc "đầu…cuối". Không gõ lại, không sửa nội dung bản dịch.
  - Lỗi OCR thì chấp nhận. Chỉ sửa khi lỗi làm hỏng mốc cắt, hoặc khi rác OCR dính vào đầu hay cuối vế, bằng cú pháp `~ X=>Y`.
  - Lỗi nghĩa của bản dịch thì ghi vào cột note, không sửa.
  - Mục tiêu chính là **dóng đúng**.
- **Chuẩn chấm chặt (lần kiểm độc lập HVB25 áp dụng; ta theo luôn).**
  - Bản dịch **thêm** cả một vế hay một câu không có trong Hán: cắt vế đó khỏi vế Việt bằng ` - 「…@@lý do」`. Đoạn cắt được ghi vào file `_bo`.
  - Bản dịch **lược** cả một vế Hán: cắt vế đó khỏi vế Hán bằng ` - 「…」` ở cột Hán (ghi vào `_bo` với id `-hx`), và ghi note.
  - Lời giải thích ngắn trong ngoặc, cùng phạm vi câu: giữ nguyên.
  - Khác số năm ("năm thứ 5" ↔ "năm năm sau"), khác tên, dịch lệch: giữ cặp, ghi note.
  - Không cắt ở dấu phẩy. Câu Việt nối bằng dấu phẩy thì gộp (1-n, n-1, n-n).
- **Những phần không dóng.**
  - Bỏ hẳn: tiêu đề quyển, số trang, dòng đầu trang ("T ty [Ác", "QUYỀN 5 …").
  - Bỏ vế Việt: "Nguyên văn" (chữ Hán OCR hỏng), phần "Phiên âm", chú thích (n) của người dịch.
  - Giữ: "Tạm dịch" / "Dịch nghĩa" của bài thơ. Có hai, ba bài dịch thì **giữ cả**, ghi note.
  - Tiêu đề Việt (tên nhân vật) ghép vào cặp đầu tiên của mục (1-n).
- **Chú thích chữ nhỏ trong Hán** (chú âm, chú nghĩa):
  - mặc định để nguyên trong vế Hán và ghi note "chép liền trong file";
  - nếu bản dịch đưa nó xuống chú thích nằm tách rời thì cắt ra thành BO, hoặc cắt bằng ` - 「…」` ở cột Hán.
- **Lời bình** (従善公綿審奉閱…, 總評…): nếu bản Việt có "Phê bình / Lời phê / Tổng bình" tương ứng thì ghép thành cặp; không có thì BO.

## 2. Trạng thái khi bàn giao (11/12/2026)

- **Đã xong lô t01–t31 = 1.808 cặp.**
  - Kiểu dóng: 1-1 = 1.182; 1-n = 504; n-n = 114; n-1 = 8.
  - Đoạn bỏ (BO/BOV, vế cắt): 385. Cặp gắn cờ "Có" ở cột cần xem ảnh: 13.
- **Tiến độ hai vế.**
  - Hán: 39.936/73.634 ký tự (54,2%).
  - Việt tập Thượng: xong hết (t01–t23).
  - Việt tập Trung: tới PDF 131, quyển 6, đầu mục 同亨發 / "ĐỒNG-HANH-PHÁT".
- **Việc tiếp theo:** lô `t32`, tập `trung`, bắt đầu từ 同亨發史記… ↔ "ĐỒNG-HANH-PHÁT ¶ Sử chép.—…".
- **Mã mục (id):**
  - dạng `24-NNN-kk`, NNN tăng theo nhân vật. Nhân vật cuối đã dùng là **151** (Bùi Bá Kỳ), nên Đồng Hanh Phát là **152**;
  - hậu tố: `-Bn` cho BOV (bỏ vế Việt), `-Xn` cho BO (bỏ vế Hán).
- **Còn lại:**
  1. Hết quyển 6 và quyển 7 (tập Trung).
  2. Tập Hạ: quyển 8–10 và phần 補詠 / tổng bình, kèm mục lục cuối tập. Phần cuối luồng Hán mà không có bản dịch thì BO kèm lý do.
  3. Hoàn thiện gói nộp (mục 5).

## 3. Công cụ

```bash
cd "R/redo/HVB24"
python3 -I scripts/s24.py view trung 3000 15000          # in luồng Hán/Việt từ con trỏ hiện tại
python3 -I scripts/s24.py make trung spec/t32.spec lo/t32.tsv --dry   # thử, không ghi con trỏ
python3 -I scripts/s24.py make trung spec/t32.spec lo/t32.tsv         # ghi lô + dời con trỏ
python scripts/rebuild.py                                   # dựng lại t01→tNN theo thứ tự (xóa con trỏ)
```

- **Cú pháp spec:** mỗi dòng có 7 cột, ngăn bằng `" | "`:

  `id | section | kieu | han_spec | viet_spec | note | can_kiem_anh`

  - `kieu` ∈ 1-1, 1-n, n-1, n-n, BO (chỉ có Hán), BOV (chỉ có Việt).
  - `han_spec` / `viet_spec` có dạng `mốc đầu…mốc cuối`, hoặc một chuỗi đúng nguyên văn.
    - Mốc đầu phải nằm **ngay tại con trỏ**. Khoảng giữa con trỏ và mốc đầu chỉ được chứa ký tự không phải chữ cái, hoặc mốc "tờ".
    - Mốc cuối là lần xuất hiện **đầu tiên** sau mốc đầu.
  - Phần đuôi của `viet_spec`:
    - ` ~ X=>Y;X2=>Y2` sửa sau khi làm sạch (nếu X không còn thì bỏ qua);
    - ` - 「A…B」` loại một đoạn Việt chen giữa câu (chú thích, dòng đầu trang), có thể nhiều đoạn;
    - ` - 「A…B@@lý do」` loại đoạn kèm lý do riêng; ` - 「chuỗi」` loại đúng một chuỗi.
  - Phần đuôi của `han_spec`: ` - 「chuỗi」` cắt khỏi vế Hán (ghi `-hx`); ` + 「chuỗi」` thêm vào; ` ~ X=>Y`.
- **Bẫy đã gặp:**
  - Mốc không được chứa `" | "`, `" ~ "` hay `;` (nếu đi kèm `~`). Gặp thì chọn mốc ngắn hơn, hoặc đưa rác vào một BOV riêng.
  - Ký tự lạ ("ˆ", "Ễ", "kư", chữ số, "l", "i") nằm trước tiêu đề sẽ làm hỏng kiểm tra con trỏ. Có hai cách xử lý:
    - đưa nó vào mốc đầu rồi xóa bằng `~ X=>` (vd. `~ kư ĐẠNG=>ĐẠNG`);
    - hoặc đưa nó vào cuối BOV ngay trước.
  - Chính tả OCR: mốc phải chép **đúng ký tự trong luồng** (vd. "(rong Inội", "khỏng", "xí Xương").
    - Lỗi "không thấy mốc cuối": in đoạn đó ra (`V.find(...)`) rồi chép lại mốc.
    - Chữ Hán dị thể (歴/歷): chép theo luồng.
  - Trang quét bị lặp (một trang in hai lần) thì đưa vào BOV, ghi rõ "trang quét lặp".
  - `--dry` chạy thành công rồi mới chạy thật. Chạy thật mà lỗi giữa chừng thì con trỏ không đổi. Nếu đã ghi một lô sai, phải `python scripts/rebuild.py` (khi đó lô sai được dựng lại từ spec đã sửa).
  - Từ lô đầu tiên của tập Hạ, chạy rebuild với `--ha-from <số lô đầu tập Hạ>` (bản shell: biến `TAP_HA_FROM`). Nếu không, rebuild sẽ chạy nhầm tập.
  - Nếu sửa `clean_v` hay lstrip trong `s24.py`, phải `rebuild.sh` rồi so lại toàn bộ: số cặp phải giữ nguyên, chỉ vế Việt được sạch hơn. Xem cách so ở mục 4.

## 4. Quy trình mỗi lô (khoảng 70–100 cặp, 4–7 nhân vật)

1. `view` để xem khoảng 3.000 chữ Hán và 15.000 ký tự Việt.
2. Viết `spec/tNN.spec`. Mỗi câu hay nhóm câu Hán ghép với câu Việt tương ứng. Thơ: phần dẫn, "Nguyên văn", "Phiên âm" vào BOV; "Tạm dịch" ghép với bài thơ Hán.
3. Chạy `--dry`, sửa mốc cho đến khi chạy được. Sau đó chạy thật.
4. Soát nhanh vài cặp khó: cặp có loại đoạn, cặp đầu mục, cặp thơ.
   ```bash
   python3 -I -c "import csv;[print(r['id'],r['han'][:40],'|',r['viet'][:200]) for r in csv.DictReader(open('lo/tNN.tsv'),delimiter='\t')]"
   ```
5. Cập nhật dòng "Tiếp theo" trong `STATE.md`, rồi ghi thêm một dòng vào cuối `midterm/TIEN_DO.md` gồm: giờ, lô, số cặp, vị trí Hán/Việt.

## 5. Khi dóng hết: hoàn thiện gói nộp (làm như HVB25)

Mẫu tham khảo: `R/redo/HVB25/` (scripts `b_export.py`, `out/CV01_HVB_25/README.md`, `check/`). Gói HVB25 hoàn chỉnh nằm ở `R/redo/HVB25/dist/` và `midterm/Submission/Midterm/CV01_HVB_25`.

1. Viết `redo/HVB24/scripts/export24.py` theo mẫu `b_export.py`:
   - gộp `lo/t*.tsv`, bỏ các file `*_bo.tsv`, theo thứ tự số lô (`t01_tua`, `t02_bieu`, `t03_phamle_hungvuong`, `t04`…). **Không lấy** thư mục `lo_cu/`;
   - ra `out/CV01_HVB_24/04_dong_hang/HVB_24_parallel.{tsv,xlsx}`:
     - TSV không có dòng tiêu đề, mỗi dòng đúng một tab;
     - XLSX có sheet `DONG_HANG` (Hán/Việt) và sheet `TRA_CUU` (id, trang, kiểu, note);
   - ra `notes.xlsx`, `03_text_sach/{han,viet}.txt`, `thong_ke.json`;
   - trước khi xuất, làm sạch lần cuối: bỏ khoảng trắng đầu/cuối và rác OCR còn dính hai đầu vế (oOo, "|"). Không đụng vào thân câu.
2. Chép `01_nguon` (dùng symlink hoặc chép thẳng) và `02_ocr_tho` từ `R/inputs/CV01_HVB_24/`. OCR thô phải có mốc `=====page N=====`.
3. Viết README (mẫu: README HVB25), gồm:
   - số cặp, số dòng Hán/Việt, kiểu dóng;
   - nguồn và công cụ;
   - cách B;
   - kết quả tự kiểm;
   - mục "Công cụ và vai trò của trợ lý AI".
4. Tự kiểm 10%: rút ngẫu nhiên với seed cố định, chấm từng cặp OMISSION/ADDITION/MISSING theo **chuẩn chặt** ở mục 1, ghi `tu_kiem_tra_10pct.tsv`. Ghi tỷ lệ lỗi kèm khoảng tin cậy Wilson 95%.
   - Sửa các lỗi trong mẫu, rồi rà lỗi cùng kiểu trên toàn file. Không rút lại mẫu.
   - Đừng chấm dễ: lần trước tự chấm ra 1,4% nhưng kiểm độc lập ra 15%.
5. Chạy `python3 midterm/scripts/validate_package.py out/CV01_HVB_24 HVB_24 --show 40`, phải ra `LỖI: không có`. Xem từng cặp trong danh sách nghi vấn.
6. Đóng gói vào `redo/HVB24/dist/` (thư mục + zip) và rà chuỗi giống token. **Hỏi chủ dự án trước** khi ghi đè `midterm/Submission/Midterm/CV01_HVB_24`. Bản cũ chuyển sang `R/backup_submission_truoc_lam_lai/`.

## 6. Không được làm

- Không sửa nội dung bản dịch, trừ rác OCR ở hai đầu vế và lỗi chặn mốc. Không gõ lại câu Việt.
- Không chạy OCR hay API mới. Không sửa gì trong `R/inputs/`.
- Không xóa file. Cái cũ thì chuyển sang thư mục `*_cu/` hoặc `backup*`.
- Không commit hay push token/cookie. Không đưa tên hay email của chủ dự án vào commit hay dịch vụ ngoài.

## 7. Báo cáo

Viết tiếng Việt: câu đầu nói kết quả, sau đó là bảng số liệu (cặp, kiểu dóng, Hán %, tập/trang Việt, số cờ cần xem ảnh, tỷ lệ lỗi tự kiểm kèm Wilson). Mọi con số lấy từ script, không ước lượng. Việc chủ dự án phải làm thì liệt kê riêng ở cuối.
