#!/usr/bin/env python3
"""Sửa sau mẫu đo 141 cặp (seed 20261213) của Claude, chạy NGAY SAU b_sua_soat_toan_bo.py:
    python scripts/b_sua_soat_toan_bo.py && python scripts/b_sua_sau_mau141.py && python scripts/b_export.py
1. Gộp 20 chỗ vế Việt bị cắt ở dấu phẩy/chấm phẩy (câu Việt chưa hết, cặp sau mở bằng chữ thường) vào cặp trước.
2. Sửa 2 lỗi ADDITION/OMISSION trong mẫu (đã đối chiếu ảnh Việt PDF 49 và 192).
Log: check/sua_sau_mau141_log.tsv; đoạn cắt: lo/lo36_sau_mau141_bo.tsv. Chạy lần hai sẽ dừng (không áp hai lần)."""
import csv, glob, sys
from pathlib import Path

B = Path(__file__).resolve().parents[1]
F = ['id', 'han_img', 'viet_pdf', 'section', 'kieu', 'han', 'viet', 'note', 'can_kiem_anh']

MERGE = [  # (cặp trước, cặp sau): gộp cặp sau vào cặp trước
    ('25-061-06', '25-061-07'), ('25-062-05', '25-062-06'), ('25-062-13', '25-062-14'), ('25-062-16', '25-062-17'),
    ('25-062-19', '25-062-20'), ('25-065-06', '25-065-07'), ('25-066-01', '25-066-02'), ('25-070-01', '25-070-02'),
    ('25-071-04', '25-071-05'), ('25-074-04', '25-074-05'), ('25-074-16', '25-074-17'), ('25-074-18', '25-074-19'),
    ('25-079-04', '25-079-05'), ('25-079-14', '25-079-15'), ('25-081-06', '25-081-07'), ('25-081-08', '25-081-09'),
    ('25-086-05', '25-086-06'), ('25-087-02', '25-087-03'), ('25-100-02', '25-100-03'), ('25-102-24', '25-102-25'),
]
CUT = [  # (id, vế, chuỗi cắt, lý do)
    ('25-022-17', 'viet', ' Bà cứ nói', 'ADDITION: Hán 公曰何害 chỉ có lời hỏi lại; "Bà cứ nói" bản dịch thêm (ảnh Việt PDF 49).'),
    ('25-102-33', 'viet', ' ngày qua tháng lại, sức học gấp trăm gấp nghìn lần người khác,',
     'ADDITION: so sánh sức học bản dịch thêm, Hán không có (ảnh Việt PDF 192).'),
    ('25-102-33', 'viet', ' dễ dàng như người thò vào túi lấy của vậy', 'ADDITION: hình ảnh so sánh bản dịch thêm (ảnh Việt PDF 192).'),
    ('25-102-33', 'han', '聰明異常', 'OMISSION: bản dịch không dịch 聰明異常 (chỉ dịch 學業大進).'),
]

files = sorted(glob.glob(str(B / 'pilot/lo0[12]_tieusu*.tsv'))) + sorted(
    f for f in glob.glob(str(B / 'lo/lo[0-9][0-9]_*.tsv')) if not f.endswith('_bo.tsv'))
data = {f: list(csv.DictReader(open(f, encoding='utf-8'), delimiter='\t')) for f in files}
idx = {r['id']: (f, r) for f in files for r in data[f]}
if MERGE[0][1] not in idx:
    sys.exit('Đã áp rồi (không còn cặp ' + MERGE[0][1] + '). Chạy b_sua_soat_toan_bo.py trước rồi mới chạy lại script này.')

log, bo = [], []
for a, b in MERGE:
    fa, ra = idx[a]; fb, rb = idx[b]
    assert fa == fb and data[fa].index(rb) == data[fa].index(ra) + 1, (a, b)
    assert ra['viet'].rstrip().endswith((',', ';')), (a, ra['viet'][-30:])
    ra['han'] = ra['han'] + rb['han']
    ra['viet'] = ra['viet'].rstrip() + ' ' + rb['viet'].lstrip()
    ra['kieu'] = 'n-n'
    if rb['han_img'] and rb['han_img'] != ra['han_img']:
        ra['han_img'] = ra['han_img'].split('–')[0] + '–' + rb['han_img'].split('–')[-1]
    if rb['viet_pdf'] and rb['viet_pdf'] != ra['viet_pdf']:
        ra['viet_pdf'] = ra['viet_pdf'].split('–')[0] + '–' + rb['viet_pdf'].split('–')[-1]
    ra['note'] = ' '.join(x for x in [ra['note'], f'[Gộp {b}: câu Việt bị cắt ở dấu phẩy.]', rb['note']] if x).strip()
    ra['can_kiem_anh'] = ra['can_kiem_anh'] or rb['can_kiem_anh']
    data[fa].remove(rb)
    log.append([a, 'MERGE', b, '', 'Không cắt cặp ở dấu phẩy: câu Việt của ' + a + ' chưa hết, ' + b + ' viết tiếp bằng chữ thường.'])
for pid, k, s, why in CUT:
    f, r = idx[pid]
    assert r[k].count(s) == 1, (pid, s)
    r[k] = r[k].replace(s, '')
    r['note'] = (r['note'] + f' [Sửa sau mẫu 141: {why}]').strip()
    bo.append([pid + '-m141', r['han_img'] if k == 'han' else '', r['viet_pdf'], r['section'],
               s if k == 'han' else '', s.strip() if k == 'viet' else '', why])
    log.append([pid, 'H' if k == 'han' else 'V', s, '', why])

for f in files:
    with open(f, 'w', encoding='utf-8', newline='') as g:
        w = csv.DictWriter(g, fieldnames=F, delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(data[f])
with open(B / 'lo/lo36_sau_mau141_bo.tsv', 'w', encoding='utf-8', newline='') as g:
    w = csv.writer(g, delimiter='\t', lineterminator='\n'); w.writerow(['id', 'han_img', 'viet_pdf', 'section', 'han', 'viet', 'ly_do']); w.writerows(bo)
with open(B / 'check/sua_sau_mau141_log.tsv', 'w', encoding='utf-8', newline='') as g:
    w = csv.writer(g, delimiter='\t', lineterminator='\n'); w.writerow(['id', 'loai', 'chuoi_hoac_cap_gop', 'thay', 'can_cu']); w.writerows(log)
print(len(MERGE), 'gộp;', len(CUT), 'cắt')
