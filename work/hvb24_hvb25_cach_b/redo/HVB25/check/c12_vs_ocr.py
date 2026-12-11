"""Bước 1–2: so vế Việt / vế Hán của các cặp với OCR thô cùng trang.
Việt: tìm cụm từ OCR 'sạch' (>=3 âm tiết liền, mỗi âm tiết có trong từ vựng của chính bản chép) bị thiếu trong vế Việt,
      và cụm âm tiết của vế Việt không có trong OCR -> nghi chép sót / chép sai.
Hán: dóng ký tự vế Hán với OCR trang tương ứng; liệt kê chỗ thay/thêm/bớt không có ghi chú."""
import csv, re, unicodedata, difflib, collections, sys
from pathlib import Path
B = Path(__file__).resolve().parents[1]; R = B.parents[1]
OCR = R/'inputs/CV01_HVB_25/02_ocr_tho'
rows=[]
for f in sorted((B/'pilot').glob('lo0[12]_tieusu*.tsv'))+sorted((B/'lo').glob('*.tsv')):
    for r in csv.DictReader(open(f,encoding='utf-8'),delimiter='\t'): r['_f']=f.name; rows.append(r)
def pages(s):
    s=s.replace('—','–'); a=s.split('–'); return list(range(int(a[0]), int(a[-1])+1))
def nod(s):
    s=unicodedata.normalize('NFD', s.lower().replace('đ','d'))
    return ''.join(c for c in s if unicodedata.category(c)!='Mn')
def words(s): return re.findall(r'[a-z]+', nod(s))
# ---- Việt
vocab=collections.Counter(w for r in rows for w in words(r['viet']))
vo={}
def ocrv(p):
    if p not in vo:
        f=OCR/f'viet/page_{p:03d}.txt'; vo[p]=words(f.read_text(encoding='utf-8')) if f.exists() else []
    return vo[p]
vout=[]
for r in rows:
    mine=words(r['viet']); oc=[w for p in pages(r['viet_pdf']) for w in ocrv(p)]
    sm=difflib.SequenceMatcher(None, oc, mine, autojunk=False)
    blocks=[b for b in sm.get_matching_blocks() if b.size>=3]
    if not blocks: vout.append([r['id'],'KHONG_KHOP_OCR','', '',r['note'][:60]]); continue
    a0=blocks[0].a; a1=blocks[-1].a+blocks[-1].size
    sm=difflib.SequenceMatcher(None, oc[a0:a1], mine, autojunk=False)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        seg=oc[a0+i1:a0+i2]; mseg=mine[j1:j2]
        if tag in('delete','replace') and len(seg)>=3 and sum(vocab[w]>=3 for w in seg)>=0.9*len(seg) and len(seg)>len(mseg)+2:
            vout.append([r['id'],'OCR_CO_MINH_THIEU',' '.join(seg),' '.join(mseg),r['note'][:60]])
        if tag in('insert','replace') and len(mseg)>=4 and len(mseg)>len(seg)+3:
            vout.append([r['id'],'MINH_CO_OCR_THIEU',' '.join(seg),' '.join(mseg),r['note'][:60]])
with open(B/'check/c1_viet_vs_ocr.tsv','w',encoding='utf-8') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['id','loai','ocr','ban_chep','note']); w.writerows(vout)
# ---- Hán
han=re.compile(r'[㐀-鿿\U00020000-\U0002ffff〻]')
ho={}
def ocrh(p):
    if p not in ho:
        t=(OCR/f'han/page_{p:03d}.txt').read_text(encoding='utf-8')
        t='\n'.join(l for l in t.split('\n') if not re.fullmatch(r'[一二三四五六七八九十百〇0-9 ]{1,6}', l.strip()))
        ho[p]=''.join(han.findall(t))
    return ho[p]
hout=[]; subs=collections.Counter()
for r in rows:
    mine=''.join(han.findall(re.sub(r'\[MASK\]','□',r['han'])))
    ps=[int(x) for x in re.findall(r'\d+', r['han_img'])]; ps=list(range(ps[0],ps[-1]+1))
    oc=''.join(ocrh(p) for p in ps if p<=143)
    sm=difflib.SequenceMatcher(None, oc, mine, autojunk=False)
    bl=[b for b in sm.get_matching_blocks() if b.size>=4]
    if not bl: hout.append([r['id'],'KHONG_KHOP','','',r['note'][:80]]); continue
    a0=max(0,bl[0].a-bl[0].b); a1=bl[-1].a+bl[-1].size+(len(mine)-bl[-1].b-bl[-1].size)
    sm=difflib.SequenceMatcher(None, oc[a0:a1], mine, autojunk=False)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        o=oc[a0+i1:a0+i2]; m=mine[j1:j2]
        if tag=='replace' and len(o)==len(m):
            for x,y in zip(o,m): subs[(x,y)]+=1
        noted = any(c in r['note'] for c in (o+m)) if (o+m) else False
        hout.append([r['id'],tag,o,m,'có' if noted else 'không',r['note'][:80]])
with open(B/'check/c2_han_vs_ocr.tsv','w',encoding='utf-8') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['id','loai','ocr','ban_chep','ghi_chu_nhac_toi','note']); w.writerows(hout)
with open(B/'check/c2_bang_thay_chu.tsv','w',encoding='utf-8') as f:
    for (x,y),n in subs.most_common(): f.write(f'{x}\t{y}\t{n}\n')
vc=collections.Counter(v[1] for v in vout); hc=collections.Counter(h[1] for h in hout)
print('Việt:',len(rows),'cặp',dict(vc),'| số cặp có cờ:',len({v[0] for v in vout}))
print('Hán:',dict(hc),'| chỗ không ghi chú:',sum(1 for h in hout if h[4]=='không'),'| số cặp:',len({h[0] for h in hout if h[4]=='không'}))
