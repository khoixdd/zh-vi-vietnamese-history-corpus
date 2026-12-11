# Trạng thái làm lại HVB24 (Ngự chế Việt sử tổng vịnh) — cách B hai vế

- Nguồn: Hán = `inputs/CV01_HVB_24/02_ocr_tho/han/page_001…159.txt` (văn bản Hán gõ sẵn, 73.634 ký tự sau nối dòng).
  Việt = OCR bỏ phiếu `02_ocr_tho/viet/tap_{thuong,trung,ha}` (323/227/207 trang = số trang PDF `01_nguon/viet/NCVSTV_Tap_*_viet.pdf`).
- Công cụ: `scripts/s24.py view TAP [nh] [nv]` (in hai luồng từ con trỏ, ⟨pN⟩ = trang PDF Việt), `s24.py make TAP SPEC OUT [--dry]`.
  Cả hai vế cắt nguyên văn bằng mốc "đầu…cuối"; mỗi phía liền mạch (con trỏ `lo/cur_han.txt`, `lo/cur_viet_TAP.txt`).
  Làm sạch Việt: bỏ dòng đầu trang, dòng rác (chữ Hán OCR hỏng), chú thích cuối trang (đoạn bắt đầu "(n)"), mốc [tờ Na], số chú thích (n); nối dòng.
  Sửa OCR Việt chỉ khi lỗi làm hỏng nghĩa hoặc chữ hoa đầu đoạn: "… ~ X=>Y" (ghi note).
- Đơn vị: mỗi bài = tiêu đề + tiểu truyện văn xuôi + bài thơ (Hán 4 câu 7 chữ ↔ "Tạm dịch"; bỏ "Nguyên văn"/"Phiên âm" của bản dịch).

## Tiến độ (cập nhật mỗi lô)
- Lô xong (spec/tNN*.spec → lo/tNN*.tsv, chạy lần lượt t01→t06 với tập thuong): t01 tựa 32, t02 biểu 32, t03 phàm lệ + Hùng Vương 23, t04 An Dương–Triệu Vũ–Sĩ Vương 69, t05 Lý Nam Đế→Ngô Tiên Chúa 93, t06 Ngô Hậu Chúa→Lý Thái Tổ 66. Tổng 315 cặp. Hán → 8.467/73.634 (tr.24); Việt Thượng → PDF 90.
- Tiếp theo: t40, TAP=ha, bỏ bìa/lời giới thiệu rồi dóng từ 媚珠 / My Châu (PDF Hạ 15). Tập Trung đã hết (201467/201468, chỉ còn khoảng trắng); xong t01–t39, 2371 cặp. Tập Hạ bắt đầu t40; rebuild dùng TAP_HA_FROM=40 hoặc --ha-from 40.
- Mẹo: gộp theo đoạn khi câu Việt nối bằng dấu phẩy; chú thích chen giữa đoạn dùng " - 「X…Y」"; chữ Hán ghi lề lệch chỗ dùng " + 「…」" / " - 「…」"; tránh chuỗi " | " trong mốc (là dấu tách cột).
- Nếu đổi cách làm sạch luồng Việt (s24.py) thì dựng lại toàn bộ lô từ t01 (xóa lo/cur_*.txt rồi chạy lần lượt).
