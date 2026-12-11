# Bàn giao CV01: HVB24 (đang dóng) và HVB25 (đã xong)


> **Windows/không có Bash:** dùng `python scripts/rebuild.py` (chạy từ `redo/HVB24`; tập Hạ thêm `--ha-from NN`) thay cho `rebuild.sh`, và gọi `python` hoặc `py` thay cho `python3`. Nếu terminal in lỗi mã hóa, đặt `set PYTHONUTF8=1` (cmd) hoặc `$env:PYTHONUTF8=1` (PowerShell).

Thư mục này (nhánh `hvb24-cach-b`) chỉ chứa văn bản (script, đặc tả, lô dóng, OCR thô dạng text). Không có ảnh, PDF hay file zip nộp bài; các thứ đó vẫn nằm trên máy làm việc.

Cấu trúc thư mục giống `midterm/work/recheck_HVB24_25_30_20261210/` trên máy, nên script chạy được ngay trong repo.

| Phần | Trạng thái | Chỗ xem |
|---|---|---|
| HVB24 Ngự chế Việt sử tổng vịnh | Đang dóng theo cách B: xong t01–t31, 1.808 cặp, Hán 39.936/73.634 (54,2%), Việt hết tập Thượng, tập Trung tới PDF 131 | `PROMPT_CODEX_HVB24_TIEP.md`, `redo/HVB24/STATE.md` |
| HVB25 Đăng khoa lục sưu giảng | Xong: 1.406 cặp, validate "LỖI: không có", kiểm độc lập 15% rồi đã sửa | `redo/HVB25/out/CV01_HVB_25/README.md`, `redo/HVB25/STATE.md` |

## Chạy thử HVB24

```bash
python redo/HVB24/scripts/rebuild.py        # dựng lại t01–t31, phải ra đúng 1.808 cặp
cd redo/HVB24 && python3 -I scripts/s24.py view trung 3000 15000
```

Cần Python 3 (thư viện chuẩn). Riêng xuất XLSX của HVB25 cần `openpyxl`.

## Nội dung

- `PROMPT_DAN_VAO_CODEX.md`: đoạn dán vào Codex khi làm trực tiếp trên repo này.
- `scripts/validate_package.py`: kiểm tra định dạng gói nộp.
- `PROMPT_CODEX_HVB24_TIEP.md`: hướng dẫn làm tiếp HVB24 (quy tắc, cú pháp đặc tả, bẫy đã gặp, các bước hoàn thiện gói nộp).
- `redo/HVB24/`:
  - `scripts/s24.py`: cắt hai luồng theo mốc;
  - `scripts/rebuild.sh`;
  - `spec/t*.spec`: đặc tả từng lô;
  - `lo/t*.tsv`: cặp đã dóng, kèm `*_bo.tsv` là các đoạn bỏ có lý do;
  - `lo/cur_*.txt`: con trỏ;
  - `lo_cu/`: lô cũ không dùng.
- `inputs/CV01_HVB_24/02_ocr_tho/`: luồng nguồn, gồm Hán gõ sẵn 159 trang và OCR bỏ phiếu bản dịch Việt.
- `redo/HVB25/`:
  - script, đặc tả, lô;
  - `check/`: kiểm tra và nhật ký sửa;
  - `out/CV01_HVB_25/`: gói nộp, không gồm `01_nguon` vì đó là ảnh/PDF.
