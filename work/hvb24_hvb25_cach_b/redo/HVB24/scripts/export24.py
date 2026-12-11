#!/usr/bin/env python3
"""Xuất HVB24 cách B sau rebuild; chỉ xóa rác ở hai đầu, ghi log mọi lần xóa.
Chạy từ R: TAP_HA_FROM=40 bash redo/HVB24/scripts/rebuild.sh
            /path/to/python-with-openpyxl redo/HVB24/scripts/export24.py
Không sửa inputs, Data, Submission; không tạo lại mẫu tự kiểm.
"""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, math, re, sys
import openpyxl
from openpyxl.styles import Alignment, Font

B = Path(__file__).resolve().parents[1]
R = B.parents[1]
OUT = B / 'out/CV01_HVB_24'
CHECK = B / 'check'
RAW = R / 'inputs/CV01_HVB_24/02_ocr_tho'
DOC = 'Ngự chế Việt sử tổng vịnh (御製越史總詠集)'

def read(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def write_tsv(p, rows, fields):
    with p.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def dump(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def style(wb):
    for ws in wb:
        ws.freeze_panes = 'A2'; ws.auto_filter.ref = ws.dimensions
        for row in ws:
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical='top')
                if isinstance(c.value, str):
                    c.data_type = 's'  # OCR bắt đầu bằng = cũng chỉ là nguyên văn, không phải công thức.
        for c in ws[1]: c.font = Font(bold=True)

def clean_edge(s, pid, side, log):
    old = s
    s = s.strip()
    # Chỉ token rác đứng riêng ở đầu/cuối. Giữ mọi chữ và dấu câu trong thân vế.
    s = re.sub(r'^(?:(?:o[OoÖÔÕ0]o|[|#\\ˆ`=*]+)\s+)+', '', s).strip()
    s = re.sub(r'(?:\s+(?:o[OoÖÔÕ0]o|[|#\\ˆ`=*]+))+$', '', s).strip()
    if pid == '24-236-01' and side == 'viet' and s.startswith('S ` TONG BINH'):
        s = s[len('S ` '):]
    if old != s:
        log.append({'id': pid, 'phia': side, 'truoc': old, 'sau': s,
                    'ly_do': 'Chỉ xóa khoảng trắng/token rác OCR ở hai đầu; không sửa thân vế.'})
    assert s and '\t' not in s and '\n' not in s and '\r' not in s, (pid, side)
    return s

def wilson(k, n):
    z = 1.959963984540054; p = k/n; den = 1 + z*z/n
    c = (p + z*z/(2*n))/den
    d = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    return [100*(c-d), 100*(c+d)]

for d in ['01_nguon/han', '01_nguon/viet', '02_ocr_tho/han', '02_ocr_tho/viet',
          '03_text_sach', '04_dong_hang']:
    (OUT/d).mkdir(parents=True, exist_ok=True)
files = sorted((B/'lo').glob('t*.tsv'), key=lambda p: (int(re.match(r't(\d+)', p.stem)[1]), p.name))
rows = []
for f in files:
    if f.stem.endswith('_bo'): continue
    for r in read(f): r['lo'] = f.stem; rows.append(r)
assert len({r['id'] for r in rows}) == len(rows), 'Trùng id'
edge = []
for r in rows:
    for k in ['han', 'viet']: r[k] = clean_edge(r[k], r['id'], k, edge)
assert len({(r['han'], r['viet']) for r in rows}) == len(rows), 'Trùng cặp'
write_tsv(CHECK/'lam_sach_dau_cuoi.tsv', edge, ['id', 'phia', 'truoc', 'sau', 'ly_do'])

with (OUT/'04_dong_hang/HVB_24_parallel.tsv').open('w', encoding='utf-8', newline='\n') as f:
    for r in rows: f.write(r['han']+'\t'+r['viet']+'\n')
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'DONG_HANG'; ws.append(['Hán', 'Việt'])
for r in rows: ws.append([r['han'], r['viet']])
ws.column_dimensions['A'].width = 60; ws.column_dimensions['B'].width = 95
tr = wb.create_sheet('TRA_CUU')
tr.append(['so_dong', 'id', 'han_trang', 'viet_trang', 'section', 'kieu', 'note', 'can_kiem_anh', 'lo'])
for i, r in enumerate(rows, 1):
    tr.append([i]+[r[k] for k in ['id','han_trang','viet_trang','section','kieu','note','can_kiem_anh','lo']])
for col in 'ABCDEFGHI': tr.column_dimensions[col].width = 75 if col=='G' else 28 if col=='E' else 15
style(wb); wb.save(OUT/'04_dong_hang/HVB_24_parallel.xlsx')
for side in ['han','viet']:
    (OUT/f'03_text_sach/{side}.txt').write_text(''.join(r[side]+'\n' for r in rows), encoding='utf-8')

# Đoạn bỏ: giữ đủ nội dung, không rút gọn; lo + số đoạn phân biệt id -cc/-hx lặp.
drops=[]
for f in files:
    if f.stem.endswith('_bo'):
        for j,r in enumerate(read(f),1):
            r['lo']=f.stem.removesuffix('_bo');r['so_doan_trong_lo']=j;drops.append(r)
write_tsv(OUT/'doan_khong_dong.tsv', drops,
          ['id','han_trang','viet_trang','section','han','viet','ly_do','lo','so_doan_trong_lo'])
nb=openpyxl.Workbook();ns=nb.active;ns.title='notes'
ns.append(['Tên tài liệu','Câu Hán','Câu Việt','Loại lỗi','Bản chỉnh sửa','Dòng trong file dóng hàng','Mã cặp','Ghi chú','Cần xem ảnh'])
for i,r in enumerate(rows,1):
    if not (r['note'] or r['can_kiem_anh']):continue
    tags=[]
    if ' - 「' in next((ln for ln in (B/'spec'/f"{r['lo']}.spec").read_text().splitlines() if ln.startswith(r['id']+' | ')), ''):
        tags.append('Vế cắt/chú thích/rác: xem CAN_RA_SOAT')
    if re.search('lỗi nghĩa|lệch|khác|dịch thành|dịch sai',r['note'],re.I):tags.append('Khác nghĩa/tên/số: giữ nguyên văn')
    if r['can_kiem_anh']:tags.append('Cần xem ảnh')
    ns.append([DOC,r['han'],r['viet'],'; '.join(tags) or 'Ghi chú dóng hàng',
               'Giữ nguyên văn; chỉ loại vế ngoài phạm vi/rác theo đặc tả và log',i,r['id'],r['note'],r['can_kiem_anh']])
bs=nb.create_sheet('CAN_RA_SOAT');bs.append(['Mã cặp/đoạn','Trang Hán','Tập/trang Việt','Mục','Hán nguyên đoạn bỏ','Việt nguyên đoạn bỏ','Lý do','Lô','Số đoạn trong lô','Cần xem ảnh'])
for r in drops:
    bs.append([r[k] for k in ['id','han_trang','viet_trang','section','han','viet','ly_do','lo','so_doan_trong_lo']]+['Có' if re.search('ảnh|nghi|hỏng|khuyết|đứt|mất',r['ly_do'],re.I) else ''])
ka=nb.create_sheet('CAN_KIEM_ANH');ka.append(['Số dòng','Mã cặp','Trang Hán','Tập/trang Việt','Câu Hán','Câu Việt','Lý do cần kiểm'])
for i,r in enumerate(rows,1):
    if r['can_kiem_anh']:ka.append([i,r['id'],r['han_trang'],r['viet_trang'],r['han'],r['viet'],r['note']])
for s in nb:
    for c in 'ABCDEFGHIJ':s.column_dimensions[c].width=65 if c in 'BEFGH' else 20
style(nb);nb.save(OUT/'notes.xlsx')

# OCR thô gộp nguyên nội dung từng file, chỉ bổ sung mốc trang; kiểm hash đầu vào.
source_manifest=[];raw_counts={}
for key,rel in [('han','han'),('thuong','viet/tap_thuong'),('trung','viet/tap_trung'),('ha','viet/tap_ha')]:
    ps=sorted((RAW/rel).glob('page_*.txt'));assert ps
    target=OUT/'02_ocr_tho'/('han/han_ocr_tho_theo_trang.txt' if key=='han' else f'viet/tap_{key}_ocr_tho_theo_trang.txt')
    with target.open('w',encoding='utf-8',newline='\n') as f:
        for p in ps:
            data=p.read_bytes();s=data.decode('utf-8');f.write(f'=====page {int(p.stem[5:])}=====\n'+s)
            if not s.endswith('\n'):f.write('\n')
            source_manifest.append({'path':str(p.relative_to(R)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
    raw_counts[key]={'so_file':len(ps),'trang_dau':int(ps[0].stem[5:]),'trang_cuoi':int(ps[-1].stem[5:])}
dump(CHECK/'nguon_sha256.json',source_manifest)
missing_source='''# Nguồn ảnh/PDF chưa có trong repo

Đây chỉ là ghi chú tình trạng, **không phải tệp nguồn ảnh/PDF**.
Theo PROMPT_DAN_VAO_CODEX.md, việc chép `01_nguon` được bỏ qua trong repo.
Chủ dự án cần bổ sung ảnh Hán/PDF Việt trên máy gốc trước khi nộp chính thức.
Bản dóng này dựa trên text có sẵn ở `02_ocr_tho`, chưa được kiểm ảnh.
'''
for side in ['han','viet']:(OUT/f'01_nguon/{side}/README.md').write_text(missing_source,encoding='utf-8')

# Mẫu bất biến trước sửa; truy ngược các id được gộp, không rút lại mẫu.
sample=read(CHECK/'mau_10pct_goc.tsv');meta=json.loads((CHECK/'mau_10pct.json').read_text());grade=json.loads((CHECK/'cham_10pct.json').read_text());mapping=json.loads((CHECK/'merge_map.json').read_text());current={r['id']:(i,r) for i,r in enumerate(rows,1)}
assert len(sample)==meta['n']==len(grade)
scored=[]
for r in sample:
    a=grade[r['id']];now=r['id'];seen=set()
    while now in mapping:
        assert now not in seen;seen.add(now);now=mapping[now]
    assert now in current,(r['id'],now)
    flags=[int(a[k]) for k in ['OMISSION','ADDITION','MISSING']];assert all(x in [0,1] for x in flags)
    scored.append(dict(r,**{k:a[k] for k in ['OMISSION','ADDITION','MISSING']},nhan_xet=a['nhan_xet'],
                       ghi_chu_nghia=a.get('ghi_chu_nghia',''),can_xem_anh_sau_ra_soat=current[now][1]['can_kiem_anh'],
                       id_hien_tai=now,so_dong_hien_tai=current[now][0],
                       xu_ly='Đã sửa/gộp/khôi phục nguyên văn; xem đặc tả và log check/' if any(flags) else 'Giữ phạm vi; OCR/lỗi nghĩa xem note và cờ ảnh'))
write_tsv(OUT/'tu_kiem_tra_10pct.tsv',scored,list(scored[0]))
k=sum(any(r[t] for t in ['OMISSION','ADDITION','MISSING']) for r in scored);n=len(scored)
# Kết thúc luồng: chỉ được còn whitespace/ký hiệu phân đoạn, không bỏ lại chữ.
import s24
H,HP=s24.han_stream();hc=json.loads((B/'lo/cur_han.txt').read_text())['off'];assert hc==len(H)
progress={}
for tap in ['thuong','trung','ha']:
    V,VP,_=s24.viet_stream(tap);off=json.loads((B/f'lo/cur_viet_{tap}.txt').read_text())['off']
    remain=V[off:];assert not remain.strip(' ¶\n\t'),(tap,repr(remain))
    progress[tap]={'con_tro':off,'do_dai_luong':len(V),'trang_ket_thuc':VP[min(off,len(VP)-1)],'du_cuoi':repr(remain)}
st={'so_cap':len(rows),'so_dong_han':len(rows),'so_dong_viet':len(rows),'kieu_dong':dict(Counter(r['kieu'] for r in rows)),
    'so_lo':len([p for p in files if not p.stem.endswith('_bo')]),'so_muc':len(set(r['section'] for r in rows)),
    'han_da_xu_ly':hc,'han_tong_luong':len(H),'han_phan_tram':100*hc/len(H),'han_trang_ket_thuc':HP[-1],
    'viet_tien_do':progress,'ocr_tho':raw_counts,'cap_can_kiem_anh':ka.max_row-1,'dong_notes':ns.max_row-1,
    'doan_khong_dong':len(drops),'chu_han_trong_cap':sum(len(re.findall(r'[㐀-鿿\U00020000-\U0003134f]',r['han'])) for r in rows),
    'am_tiet_viet':sum(len(r['viet'].split()) for r in rows),'lam_sach_hai_dau':len(edge),
    'tu_kiem':dict(meta,cap_co_loi_truoc_sua=k,ti_le_loi_truoc_sua_pct=100*k/n,wilson95_pct=wilson(k,n),
                   **{t:sum(r[t] for r in scored) for t in ['OMISSION','ADDITION','MISSING']},
                   cap_loi_da_xu_ly=k,kiem_tren='Hai luồng chữ; không có ảnh, không phải kiểm định độc lập; không đo lại tỷ lệ sau sửa'),
    'nguon_anh_pdf':'Chưa có trong repo; chỉ có README tình trạng trong 01_nguon, chủ dự án bổ sung',
    'sha256_parallel_tsv':hashlib.sha256((OUT/'04_dong_hang/HVB_24_parallel.tsv').read_bytes()).hexdigest()}
photo_path=CHECK/'soat_anh_80.json'
photo=json.loads(photo_path.read_text()) if photo_path.exists() else {}
if photo:
    priority=read(CHECK/'can_xem_anh_uu_tien.tsv');pr_ids={r['id'] for r in priority}
    st['soat_anh_uu_tien']={'pham_vi':len(pr_ids),'da_xem':len(photo),'chua_xem':len(pr_ids)-len(photo),
        'da_xem_van_Co':sum(bool(d.get('can_kiem_anh')) for d in photo.values()),
        'con_Co_uu_tien':sum(bool(r['can_kiem_anh']) for r in rows if r['id'] in pr_ids),
        'ngoai_80_khong_soat':sum(bool(r['can_kiem_anh']) for r in rows if r['id'] not in pr_ids),
        'cap_sua_OCR_Han':sum(bool(d.get('han_sua')) for d in photo.values()),
        'cap_sua_OCR_Viet':sum(bool(d.get('viet_sua')) for d in photo.values()),
        'cap_co_MASK':sum('[MASK]' in r['han'] for r in rows if r['id'] in pr_ids)}
    st['nguon_anh_pdf']='Đọc PDF Hán/Việt có sẵn trong Data/CV01_HVB_24/01_nguon; không sửa Data, không chép PDF/ảnh vào gói hay commit.'
    for side in ['han','viet']:
        (OUT/f'01_nguon/{side}/README.md').write_text('# Nguồn ảnh/PDF không đóng kèm\n\n'+st['nguon_anh_pdf']+'\nLog soat_anh_80.json ghi số trang PDF thực tế đã xem; trang_han(page_NNN) là chỉ số luồng OCR, không phải trang PDF.\n',encoding='utf-8')
for target in [OUT/'thong_ke.json',B/'out/thong_ke.json']:dump(target,st)
lo,hi=st['tu_kiem']['wilson95_pct'];types='; '.join(f'{t}: {st["kieu_dong"].get(t,0):,}' for t in ['1-1','1-n','n-1','n-n'])
readme=f'''# CV01_HVB_24 — Ngự chế Việt sử tổng vịnh (御製越史總詠集)

Đã dóng hết các luồng chữ theo cách B, t01–t50, đến Tổng bình; hoàn tất các lô tiếp từ t32 Đồng Hanh Phát. Đây là gói text trong repo; ảnh/PDF cần chủ dự án bổ sung trên máy gốc.

| Chỉ số từ export24.py | Kết quả |
|---|---:|
| Cặp / dòng Hán / dòng Việt | {len(rows):,} / {len(rows):,} / {len(rows):,} |
| Kiểu dóng | {types} |
| Luồng Hán đã xử lý (gồm đoạn bỏ) | {hc:,}/{len(H):,} — 100%, trang {HP[-1]} |
| Việt Thượng / Trung / Hạ | hết PDF {progress['thuong']['trang_ket_thuc']} / {progress['trung']['trang_ket_thuc']} / {progress['ha']['trang_ket_thuc']} |
| Cặp cần xem ảnh | {ka.max_row-1} |
| Đoạn không dóng / dòng notes | {len(drops)} / {ns.max_row-1} |
| Mẫu cố định trước sửa | {n}/{meta['tong_goc']} (seed {meta['seed']}) |
| Cặp có lỗi trước sửa | {k}/{n} = {100*k/n:.2f}%; Wilson 95% {lo:.2f}–{hi:.2f}% |
| Nhãn OMISSION / ADDITION / MISSING | {st['tu_kiem']['OMISSION']} / {st['tu_kiem']['ADDITION']} / {st['tu_kiem']['MISSING']} |

## Nguồn và công cụ

Text Hán gõ sẵn: 159 tệp page_001–159. Text Việt OCR có sẵn: Thượng {raw_counts['thuong']['so_file']}, Trung {raw_counts['trung']['so_file']}, Hạ {raw_counts['ha']['so_file']} tệp (tham chiếu trang PDF). `02_ocr_tho` gộp nguyên nội dung từng tệp, thêm mốc `=====page N=====`; danh sách hash đầu vào ở `check/nguon_sha256.json` bên thư mục redo/HVB24. Không chạy OCR/API mới; không sửa inputs hoặc Data.

`01_nguon/han` và `01_nguon/viet` hiện chỉ có README báo thiếu ảnh/PDF, không có tệp nguồn thật. Theo prompt bàn giao, chủ dự án bổ sung chúng; validator cấu trúc không chứng minh nguồn ảnh đã đầy đủ.

Công cụ: Python 3, `s24.py`/`rebuild.sh`, `export24.py`, openpyxl; kiểm gói bằng validator có sẵn `scripts/validate_package.py`. Dựng lại từ R:

```bash
TAP_HA_FROM=40 bash redo/HVB24/scripts/rebuild.sh
python3 redo/HVB24/scripts/export24.py
python3 scripts/validate_package.py redo/HVB24/out/CV01_HVB_24 HVB_24 --show 40
```

Python xuất/validate cần openpyxl. Baseline trước viết t32 đã kiểm đúng 1.808 cặp ở t31; số lô cũ thay đổi sau gộp/sửa tự kiểm, không phải baseline thất bại.

## Cách B và truy vết

Cả Hán và Việt lấy bằng mốc nguyên văn trong luồng có sẵn; không gõ lại lời dịch. `s24.py` thực hiện làm sạch nhẹ đã bàn giao (nối dòng, mốc tờ, số chú thích, rác tách biệt). Chỉ xóa rác hai đầu khi xuất, mỗi thay đổi có log `check/lam_sach_dau_cuoi.tsv`. Đã khôi phục 95 phép sửa OCR cũ đổi chữ/tác động thân vế, lưu `check/khoi_phuc_ocr_nguyen_van.json`, đánh cờ ảnh. Hai dịch chuyển lời chú Hán kế thừa t03/t06 lấy nguyên chuỗi từ nguồn và được ghi trong đặc tả/note, không sáng tác chữ.

Vế Việt thêm hoặc vế Hán bị lược được cắt riêng bằng đặc tả, ghi đủ nguyên văn và lý do trong `doan_khong_dong.tsv` và sheet CAN_RA_SOAT. Khác tên, số, chức, lỗi nghĩa giữ cặp, ghi note. Chú âm Hán chép liền mặc định giữ. Nguyên văn Hán OCR/phiên âm Việt, chú thích dịch giả, đầu trang, mục lục, đính chính, ấn loát không có Hán tương ứng được ghi đoạn bỏ. Nhiều bản tạm dịch cùng bài thơ giữ cả.

Không chia câu kể ở dấu phẩy: đã rà và gộp các ranh giới giữa đoạn kể, bảo toàn chữ hai luồng. Một số toàn đoạn, toàn bài thơ, lời phê kết bằng dấu phẩy OCR trước đơn vị mới; giữ đơn vị trọn vẹn và đánh Có cần xem ảnh, không đoán thành dấu chấm.

TSV không tiêu đề, một tab/dòng. XLSX có DONG_HANG (Hán/Việt) và TRA_CUU (số dòng, id, trang, mục, kiểu, note, cờ ảnh, lô). `03_text_sach` khớp từng dòng TSV. `notes.xlsx` giữ notes, CAN_RA_SOAT đầy đủ không rút gọn nội dung, CAN_KIEM_ANH.

## Tự kiểm 10%

Mẫu 323 cặp được rút bằng random.Random(20261211).sample từ 3.222 cặp trước sửa, ceil(10%), giữ nguyên `check/mau_10pct_goc.tsv`; không rút lại sau khi gộp còn {len(rows):,} cặp. Đã đọc từng cặp trên hai luồng chữ và chấm OMISSION/ADDITION/MISSING theo chuẩn chặt. `tu_kiem_tra_10pct.tsv` có văn bản mẫu gốc, nhãn trước sửa, nhận xét, id/dòng hiện tại sau gộp. Các cặp lỗi đã sửa/gộp/khôi phục và rà cùng kiểu toàn đặc tả. Tỷ lệ {100*k/n:.2f}% và Wilson trên là **trước sửa**, không phải ước lượng sau sửa hay cam kết hết lỗi; không tự đặt tỷ lệ sau sửa bằng 0.

Giới hạn: không có ảnh, không có người kiểm độc lập; OCR hỏng và khác nghĩa còn giữ nguyên, cần kiểm các cờ Có. Kiểm cú pháp/định dạng không thay kiểm chuyên môn.

## Công cụ và vai trò của trợ lý AI

Codex đọc hai luồng chữ, chọn mốc và viết đặc tả theo phạm vi nghĩa, ghi vế thêm/lược/lỗi nghĩa, rà ranh giới, chấm từng cặp mẫu, xuất XLSX/TSV và chạy kiểm tra. Script cắt văn bản từ luồng và kiểm con trỏ; không dùng mô hình tự cho điểm thay đọc mẫu. Không có bước xem ảnh hoặc phục dựng chữ dựa trên ảnh; không dùng OCR hay API bên ngoài mới. Nhận định còn nghi ngờ được ghi để chủ dự án kiểm ảnh.

## Việc chủ dự án cần làm

Bổ sung ảnh/PDF thật vào 01_nguon; đối chiếu các cờ Có và nhờ kiểm chuyên môn độc lập nếu cần. Sau đó tự thay bản nộp cũ trong Data/Submission trên máy gốc. Tác vụ này không ghi đè các thư mục đó.
'''
if photo:
    ps=st['soat_anh_uu_tien']
    replacements={
        'Đây là gói text trong repo; ảnh/PDF cần chủ dự án bổ sung trên máy gốc.':'Đây là gói text; đã đọc PDF nguồn trong Data để soát các cặp ưu tiên. PDF/ảnh không đóng kèm theo yêu cầu.',
        '`01_nguon/han` và `01_nguon/viet` hiện chỉ có README báo thiếu ảnh/PDF, không có tệp nguồn thật. Theo prompt bàn giao, chủ dự án bổ sung chúng; validator cấu trúc không chứng minh nguồn ảnh đã đầy đủ.':'Trong gói, 01_nguon chỉ có ghi chú. PDF nguồn đã có tại Data/CV01_HVB_24/01_nguon và được đọc trực tiếp, không sửa Data, không commit PDF/ảnh. Chỉ số trang Hán của luồng OCR khác số trang PDF; log ghi số trang PDF sau khi tìm đúng mục.',
        'Chỉ xóa rác hai đầu khi xuất, mỗi thay đổi có log':'Đợt soát 80 cặp cho phép sửa OCR nhìn rõ trong ảnh bằng ~ X=>Y, vẫn cắt từ luồng và không gõ lại câu dịch. Chỉ xóa rác hai đầu khi xuất, mỗi thay đổi có log',
        'Giới hạn: không có ảnh, không có người kiểm độc lập;':'Giới hạn của mẫu tự kiểm 10% gốc: lúc chấm chưa có ảnh, không có người kiểm độc lập;',
        'Không có bước xem ảnh hoặc phục dựng chữ dựa trên ảnh;':'Giai đoạn dóng ban đầu chưa xem ảnh; đợt bổ sung đọc ảnh đúng danh sách 80 cặp và chỉ sửa chữ nhìn rõ;',
        'Bổ sung ảnh/PDF thật vào 01_nguon; đối chiếu các cờ Có và nhờ kiểm chuyên môn độc lập nếu cần.':'Khi nộp chính thức, chủ dự án tự gắn PDF thật vào 01_nguon. Chỉ cờ ưu tiên còn chưa chắc sau đọc ảnh cần xem tiếp; 247 cờ dấu phẩy và 90 cờ bỏ sửa OCR cũ nằm ngoài phạm vi, giữ nguyên.'}
    for a,z in replacements.items():
        assert a in readme,a;readme=readme.replace(a,z)
    readme+=f"\n## Đợt soát ảnh 80 cặp ưu tiên\n\nĐã xem {ps['da_xem']}/80; còn {ps['chua_xem']} chưa xem; trong phần đã xem còn {ps['da_xem_van_Co']} cờ Có. Tổng cờ ưu tiên hiện còn {ps['con_Co_uu_tien']}; {ps['ngoai_80_khong_soat']} cờ ngoài danh sách giữ nguyên. Có {ps['cap_sua_OCR_Han']} cặp sửa OCR Hán và {ps['cap_sua_OCR_Viet']} cặp sửa OCR Việt theo ảnh, {ps['cap_co_MASK']} cặp có [MASK]. Các nhóm có thể giao nhau. Đây là lượt kiểm có mục tiêu, không phải mẫu ngẫu nhiên/tỷ lệ lỗi mới.\n\nQuyết định chi tiết ở check/soat_anh_80.json, check/can_xem_anh_uu_tien.tsv và đúng dòng id trong đặc tả. Sai số/nghĩa có sẵn trong bản dịch giữ nguyên; không đọc chắc thì mỗi chữ một [MASK], giữ Có và ghi đã xem ảnh, chưa chắc.\n"
(OUT/'README.md').write_text(readme,encoding='utf-8')
manifest=[{'path':str(p.relative_to(OUT)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
          for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.json']
dump(OUT/'SHA256SUMS.json',manifest)
print(json.dumps(st,ensure_ascii=False,indent=2))
