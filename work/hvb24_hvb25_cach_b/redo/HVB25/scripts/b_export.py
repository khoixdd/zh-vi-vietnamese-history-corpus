#!/usr/bin/env python3
"""Gộp các lô HVB25 làm lại → out/CV01_HVB_25/ (03_text_sach, 04_dong_hang, notes.xlsx) + out/thong_ke.json.
Thứ tự cặp = thứ tự bản Hán: lô chính theo số lô; lô bổ sung (phú 掖庭羊車賦, câu đối 四目) chèn sau cặp cuối cùng của cùng tiểu sử."""
import csv, json, re, collections, sys
from pathlib import Path
from os.path import relpath
import openpyxl
from openpyxl.styles import Font, Alignment

B = Path(__file__).resolve().parents[1]
OUT = B / 'out/CV01_HVB_25'
DOC = 'Đăng khoa lục sưu giảng (登科錄搜講)'

# Nguồn chỉ đọc trong checkout; không chép/commit PDF hay ảnh vào bản làm việc.
source = B.parents[3] / 'Data/CV01_HVB_25/01_nguon'
source_link = OUT / '01_nguon'
if source.is_dir() and not source_link.exists():
    source_link.symlink_to(relpath(source, OUT), target_is_directory=True)


def read(f):
    return list(csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'))


main = sorted((B / 'pilot').glob('lo0[12]_tieusu*.tsv')) + sorted(
    f for f in (B / 'lo').glob('lo[0-9][0-9]_*.tsv') if not f.stem.endswith('_bo') and not f.name.startswith('lo31'))
extra = [B / 'lo/lo31_phu_dichdinh.tsv', B / 'lo/lo31_cauDoi_tumuc.tsv']
rows = [r for f in main for r in read(f)]
for f in extra:
    ex = read(f); pre = ex[0]['id'][:6]
    k = max(i for i, r in enumerate(rows) if r['id'].startswith(pre))
    rows[k + 1:k + 1] = ex

# kiểm tra
ids = [r['id'] for r in rows]
dup = [i for i, c in collections.Counter(ids).items() if c > 1]
assert not dup, dup
for r in rows:
    for k in ('han', 'viet'):
        v = re.sub(r'\s+', ' ', r[k]).strip()
        assert v, (r['id'], k)
        assert '\t' not in v
        r[k] = v

# 04_dong_hang
(OUT / '04_dong_hang').mkdir(parents=True, exist_ok=True)
with open(OUT / '04_dong_hang/HVB_25_parallel.tsv', 'w', encoding='utf-8', newline='\n') as g:
    for r in rows:
        g.write(f"{r['han']}\t{r['viet']}\n")
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'DONG_HANG'
ws.append(['Hán', 'Việt'])
for r in rows:
    ws.append([r['han'], r['viet']])
ws.column_dimensions['A'].width = 60; ws.column_dimensions['B'].width = 90
tc = wb.create_sheet('TRA_CUU')
tc.append(['so_dong', 'id', 'han_anh', 'viet_pdf', 'section', 'kieu_dong', 'note', 'can_kiem_anh'])
for i, r in enumerate(rows, 1):
    tc.append([i, r['id'], r['han_img'], r['viet_pdf'], r['section'], r['kieu'], r['note'], r['can_kiem_anh']])
for c in 'ABCDEFGH':
    tc.column_dimensions[c].width = {'G': 80, 'E': 28}.get(c, 12)
wb.save(OUT / '04_dong_hang/HVB_25_parallel.xlsx')

# 03_text_sach
(OUT / '03_text_sach').mkdir(exist_ok=True)
(OUT / '03_text_sach/han.txt').write_text(''.join(r['han'] + '\n' for r in rows), encoding='utf-8')
(OUT / '03_text_sach/viet.txt').write_text(''.join(r['viet'] + '\n' for r in rows), encoding='utf-8')

# notes.xlsx
PAT = [
    (r'\[Soát toàn bộ:', 'Soát toàn bộ (Codex; xem ghi chú và biên bản)'),
    (r'[Ll]ệch nghĩa', 'Lệch nghĩa giữa Hán và bản dịch'),
    (r'[Ss]ai số|dịch thành', 'Sai số'),
    (r'đã cắt khỏi vế Hán|cắt khỏi vế Hán', 'Bản dịch lược một vế Hán (đã cắt vế Hán)'),
    (r'[Bb]ản dịch (lược|bỏ)', 'Bản dịch lược chi tiết'),
    (r'[Bb]ản dịch (thêm|diễn rộng|gộp|đảo)', 'Bản dịch thêm/diễn rộng'),
    (r'Hán [^,;.]{1,25}, dịch ', 'Khác biệt Hán–dịch (tên, số, chức danh)'),
]
nwb = openpyxl.Workbook(); ns = nwb.active; ns.title = 'notes'
ns.append(['Tên tài liệu', 'Câu Hán', 'Câu Việt', 'Loại lỗi', 'Bản chỉnh sửa', 'Dòng trong file dóng hàng', 'Mã cặp', 'Ghi chú'])
nn = collections.Counter()
for i, r in enumerate(rows, 1):
    t = [lab for p, lab in PAT if re.search(p, r['note'])]
    if t:
        nn.update(t)
        ns.append([DOC, r['han'], r['viet'], '; '.join(dict.fromkeys(t)),
                   'Không sửa bản dịch (giữ nguyên văn); xem ghi chú', i, r['id'], r['note']])
rs = nwb.create_sheet('CAN_RA_SOAT')
rs.append(['Mã/tiểu sử', 'Vị trí Hán', 'Vị trí Việt', 'Nội dung (Hán)', 'Nội dung (Việt)', 'Lý do không dóng'])
ndrop = 0
for r in read(B / 'pilot/lo01_bo_khong_dong.tsv'):
    vt = r['vi_tri']; han_side = 'Hán' in r['phia']
    rs.append([r['section'], r['phia'] if han_side else '', '' if han_side else r['phia'],
               vt if han_side else '', '' if han_side else vt, f"{r['noi_dung_tom_tat']} — {r['ly_do']}"]); ndrop += 1
for f in sorted((B / 'lo').glob('lo*_bo.tsv')):
    for r in read(f):
        h = r['han'] if len(r['han']) <= 300 else r['han'][:300] + f'…（{len(r["han"])} chữ）'
        rs.append([f"{r['id']} {r['section']}", r['han_img'], r['viet_pdf'], h, r['viet'], r['ly_do']]); ndrop += 1
ka = nwb.create_sheet('CAN_KIEM_ANH')
ka.append(['Số dòng', 'Mã cặp', 'Ảnh Hán', 'Trang Việt PDF', 'Câu Hán', 'Câu Việt', 'Lý do cần kiểm'])
nflag = 0
for i, r in enumerate(rows, 1):
    if r['can_kiem_anh'].strip():
        ka.append([i, r['id'], r['han_img'], r['viet_pdf'], r['han'], r['viet'], r['note']]); nflag += 1
for s in nwb.worksheets:
    for row in s.iter_rows():
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical='top')
    for c in s[1]:
        c.font = Font(bold=True)
nwb.save(OUT / 'notes.xlsx')

kieu = collections.Counter(r['kieu'] for r in rows)
st = {'so_cap': len(rows), 'so_dong_han': len(rows), 'so_dong_viet': len(rows), 'kieu_dong': dict(kieu),
      'cap_co_MASK': sum('[MASK]' in r['han'] for r in rows), 'cap_can_kiem_anh': nflag,
      'dong_notes': ns.max_row - 1, 'loai_notes': dict(nn), 'doan_khong_dong': ndrop,
      'so_tieu_su_section': len(dict.fromkeys(r['section'] for r in rows)),
      'chu_han_trong_cap': sum(len(re.findall(r'[㐀-鿿\U00020000-\U0002ffff〻]', r['han'])) for r in rows),
      'am_tiet_viet': sum(len(r['viet'].split()) for r in rows)}
(B / 'out/thong_ke.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
json.dump(st, sys.stdout, ensure_ascii=False, indent=1)
