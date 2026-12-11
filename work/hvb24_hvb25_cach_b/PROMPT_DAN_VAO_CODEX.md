Bạn đang làm trong repo `zh-vi-vietnamese-history-corpus`, nhánh `hvb24-cach-b`, thư mục `work/hvb24_hvb25_cach_b/`: ngữ liệu song song Hán–Việt CV01, cuốn HVB24 (御製越史總詠集, Ngự chế Việt sử tổng vịnh). Nhiệm vụ: dóng hàng tiếp HVB24 từ chỗ đang dừng cho đến hết sách, rồi xuất gói nộp.


> **Windows/không có Bash:** dùng `python scripts/rebuild.py` (chạy từ `redo/HVB24`; tập Hạ thêm `--ha-from NN`) thay cho `rebuild.sh`, và gọi `python` hoặc `py` thay cho `python3`. Nếu terminal in lỗi mã hóa, đặt `set PYTHONUTF8=1` (cmd) hoặc `$env:PYTHONUTF8=1` (PowerShell).

**1. Đọc trước** `PROMPT_CODEX_HVB24_TIEP.md` (quy tắc, cú pháp đặc tả, quy trình), `redo/HVB24/STATE.md` (dòng "Tiếp theo"), ba đặc tả mẫu `redo/HVB24/spec/t29.spec`, `t30.spec`, `t31.spec`, và `redo/HVB24/scripts/s24.py`.

**2. Khi làm trên repo,** các đường dẫn khác với prompt như sau:
- Prompt gọi `R/` thì chính là thư mục `work/hvb24_hvb25_cach_b/`. Mọi lệnh dưới đây chạy từ thư mục đó. Không sửa `Data/`: đó là bản nộp cũ, chủ dự án sẽ tự thay khi xong.
- Trong repo không có `AGENTS.md`, `midterm/TIEN_DO.md`, ảnh hay PDF. Ghi tiến độ vào `redo/HVB24/STATE.md` và `redo/HVB24/TIEN_DO.md`: mỗi lô một dòng gồm giờ, lô, số cặp, vị trí Hán/Việt.
- Không có ảnh để đối chiếu. Chỗ nghi ngờ thì ghi "Có" ở cột cần xem ảnh, kèm lý do trong note. Không đoán.
- Validator nằm ở `scripts/validate_package.py`, cần `pip install openpyxl`.
- Mục 5 của prompt: làm bước 1, 3, 4, 5 trong repo. Bước 2 (chép `01_nguon` gồm ảnh và PDF) và bước 6 (ghi đè Submission) thì **bỏ qua**, để chủ dự án làm trên máy gốc. Riêng `02_ocr_tho` có sẵn ở `inputs/CV01_HVB_24/02_ocr_tho`.

**3. Kiểm tra môi trường trước khi viết lô mới:**
```bash
python redo/HVB24/scripts/rebuild.py
```
Lệnh phải chạy đến t31 và ra đúng 1.808 cặp. Nếu số khác, dừng lại và báo.

**4. Làm từng lô t32, t33, …** đúng cách trong prompt:
- viết `redo/HVB24/spec/tNN.spec`;
- chạy `python3 -I scripts/s24.py make trung spec/tNN.spec lo/tNN.tsv --dry`, chạy được rồi mới chạy thật;
- soát vài cặp khó;
- cập nhật STATE.

Sang tập Hạ thì dùng `make ha …` và chạy rebuild với `--ha-from <số lô đầu tập Hạ>`.

**5. Commit và push lên nhánh `hvb24-cach-b` sau mỗi 2–3 lô** (không push lên `main`), thông điệp dạng "HVB24: tNN–tMM (+X cặp, tổng Y)". Không commit token hay thông tin cá nhân.

**6. Quy tắc bất biến:**
- Cả hai vế cắt nguyên văn từ luồng. Không gõ lại, không sửa bản dịch, trừ rác OCR ở hai đầu vế.
- Không cắt ở dấu phẩy.
- Vế thêm hay lược trong câu thì cắt ra và ghi lại, theo chuẩn chặt ở mục 1 của prompt.
- Lỗi nghĩa thì ghi note, giữ cặp.
- Không xóa file. Cái cũ thì chuyển vào thư mục `*_cu/`.

**7. Báo cáo cuối (tiếng Việt):** câu đầu nói kết quả, sau đó là bảng gồm số cặp, kiểu dóng, phần trăm Hán, tập và trang Việt, số cờ cần xem ảnh, tỷ lệ lỗi tự kiểm kèm Wilson 95%. Liệt kê riêng những việc còn lại cho chủ dự án.
