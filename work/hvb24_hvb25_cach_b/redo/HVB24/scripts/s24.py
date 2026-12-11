#!/usr/bin/env python3
"""HVB24 cách B (cả hai vế): Hán = 02_ocr_tho/han (159 trang), Việt = OCR bỏ phiếu 02_ocr_tho/viet/tap_* (làm sạch nhẹ).
Lệnh:
  s24.py view TAP [nh] [nv]      in luồng Hán/Việt từ con trỏ (nh chữ Hán, nv ký tự Việt)
  s24.py make TAP SPEC OUT [--dry]
SPEC: id | section | kieu | han_spec | viet_spec | note | can_kiem_anh
  han_spec/viet_spec: "A…B" (mốc đầu…mốc cuối, đúng chữ trong luồng) ; để trống nếu một phía không có.
  kieu BO: Hán không dóng (viet_spec trống); BOV: Việt không dóng (han_spec trống). Ghi vào OUT_bo.tsv.
  Hán có thể kèm "~ X=>Y;…" để sửa chỗ file đọc sai làm lệch nghĩa (ghi note).
Mỗi phía phải liền mạch: cặp sau bắt đầu đúng chỗ cặp trước kết thúc (con trỏ lo/cur_han.txt, lo/cur_viet_TAP.txt)."""
import sys, re, csv, json
from pathlib import Path
for _s in (sys.stdout, sys.stderr):
    try: _s.reconfigure(encoding='utf-8')
    except Exception: pass
B = Path(__file__).resolve().parents[1]
I = B.parents[1] / 'inputs/CV01_HVB_24/02_ocr_tho'
HAN_FIRST = 1
VN = re.compile(r'[A-Za-zÀ-ỹĐđ]')

def han_stream():
    s, pg = [], []
    for p in range(HAN_FIRST, 160):
        f = I / f'han/page_{p:03d}.txt'
        for ln in f.read_text(encoding='utf-8').splitlines():
            t = ln.strip()
            if t:
                s.append(t); pg.extend([p] * len(t))
    return ''.join(s), pg

def is_header(t):
    return bool(re.search(r'NG[ỰU].{0,3}CH[ẾE]|QUY[ỀẾỂE]N|Quy[ếề]n', t)) and len(t) < 45

def viet_stream(tap):
    d = I / f'viet/tap_{tap}'
    out, pg, notes = [], [], []
    for f in sorted(d.glob('page_*.txt')):
        p = int(f.stem[5:])
        paras, cur = [], []
        lines = f.read_text(encoding='utf-8').splitlines()
        # bỏ dòng đầu trang (tiêu đề chạy)
        k = 0
        while k < len(lines) and not lines[k].strip(): k += 1
        if k < len(lines) and is_header(lines[k]): lines = lines[k+1:]
        for ln in lines + ['']:
            t = ln.strip()
            if not t:
                if cur: paras.append(cur); cur = []
                continue
            letters = len(VN.findall(t)); 
            if len(t) > 3 and letters / len(t) < 0.3:
                continue  # dòng rác (chữ Hán OCR hỏng)
            cur.append(t)
        # chú thích cuối trang: các đoạn cuối bắt đầu bằng (n) hoặc ()
        while paras and re.match(r'^\(\d{0,2}\)\s', paras[-1][0]):
            notes.append((p, ' '.join(paras.pop())))
        for para in paras:
            txt = ''
            for t in para:
                if txt.endswith('-'): txt += t
                else: txt += (' ' if txt else '') + t
            txt = txt + ' ¶ '
            out.append(txt); pg.extend([p] * len(txt))
    return ''.join(out), pg, notes

TO = re.compile(r'(?:[\[\(\|]\s*[^\s\]\)\[\(]{0,2}|[A-Za-z7]{1,2})?\s*[ờòơoỡở>]\s*[J\d]\d*\s*[-.:]?\s*[abAB4l1]\s*[\]\)\|]')
def clean_v(x):
    x = x.replace('¶', ' ')
    x = TO.sub(' ', x)
    x = re.sub(r'\(\s*[:oOsSrJ]?(?=[^)]{0,4}\d)[\doO]{1,3}\s*\)', ' ', x)
    x = re.sub(r'(?<!\w)o[ÖOÔÕD0]{0,2}o(?!\w)', ' ', x)
    x = re.sub(r'(?:(?<=\s)|^)\|+(?=\s|$)', ' ', x)
    return re.sub(r'\s+', ' ', x).strip()

def cut(S, cur, spec, side):
    a, b = (spec.split('…') + [''])[:2] if '…' in spec else (spec, '')
    i = S.find(a, cur)
    gap = S[cur:i] if i >= 0 else None
    if i < 0 or (side == 'H' and i != cur) or (side == 'V' and re.search(r'[A-Za-zÀ-ỹĐđ0-9]', re.sub(r'(?<!\w)o[ÖOÔÕD0]{0,2}o(?!\w)', '', TO.sub('', gap)))):
        sys.exit(f'[{side}] mốc đầu không khớp con trỏ: cần «{a}» | luồng: «{S[cur:cur+80]}»')
    if b:
        e = S.find(b, i + len(a) - len(b) if len(a) >= len(b) else i)
        if e < 0: sys.exit(f'[{side}] không thấy mốc cuối «{b}»')
        e += len(b)
    else:
        e = i + len(a)
    return S[cur:e], e

def main():
    cmd, tap = sys.argv[1], sys.argv[2]
    H, HP = han_stream(); V, VP, NOTES = viet_stream(tap)
    ch, cv = B / 'lo/cur_han.txt', B / f'lo/cur_viet_{tap}.txt'
    def load(f, S):
        if not f.exists(): return 0
        t = f.read_text(encoding='utf-8')
        if t.strip().isdigit(): return int(t)
        d = json.loads(t); o = S.find(d['ctx'], max(0, d['off'] - 3000))
        if o < 0: sys.exit(f'không tìm lại được con trỏ {f}')
        return o
    def save(f, S, o):
        f.write_text(json.dumps({'off': o, 'ctx': S[o:o+40]}, ensure_ascii=False), encoding='utf-8')
    hc = load(ch, H); vc = load(cv, V)
    if cmd == 'view':
        nh = int(sys.argv[3]) if len(sys.argv) > 3 else 600; nv = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
        print(f'== HÁN từ trang {HP[hc]} (con trỏ {hc}/{len(H)})\n{H[hc:hc+nh]}')
        print(f'\n== VIỆT tập {tap} từ trang {VP[vc]} (con trỏ {vc}/{len(V)})')
        seg = V[vc:vc+nv]; base = vc; lastp = None; o = ''
        for j, c in enumerate(seg):
            p = VP[base + j]
            if p != lastp: o += f'⟨p{p}⟩'; lastp = p
            o += c
        print(o)
        return
    spec, out = Path(sys.argv[3]), Path(sys.argv[4]); dry = '--dry' in sys.argv
    pairs, drops = [], []
    for ln in spec.read_text(encoding='utf-8').splitlines():
        if not ln.strip() or ln.startswith('#'): continue
        row = [x.strip() for x in ln.split(' | ')]; row += [''] * (7 - len(row))
        pid, sec, kieu, hs, vs, note, flag = [x.rstrip('|').strip() for x in row[:7]]
        reps = []
        if ' ~ ' in hs:
            hs, r = hs.split(' ~ ', 1); reps = [x.split('=>') for x in r.split(';')]
        h = v = ''; hp = vp = ''
        hadd, hdel = [], []
        for m in re.finditer(r' ([+-]) 「([^」]*)」', hs):
            (hadd if m.group(1) == '+' else hdel).append(m.group(2))
        hs = re.sub(r' [+-] 「[^」]*」', '', hs)
        if hs:
            h0, hc2 = cut(H, hc, hs, 'H'); hp = f'{HP[hc]}' + (f'–{HP[hc2-1]}' if HP[hc2-1] != HP[hc] else ''); hc = hc2; h = h0
            for x, y in reps:
                assert x in h, (pid, x); h = h.replace(x, y, 1)
            for x in hdel:
                assert x in h, (pid, x); h = h.replace(x, '', 1)
                drops.append([pid + '-hx', hp, '', sec, x, '', 'Vế Hán cắt khỏi cặp (bản dịch lược hoặc đưa xuống chú thích tách rời); xem ghi chú của cặp.'])
            h += ''.join(hadd)
        vreps = []
        if ' ~ ' in vs:
            vs, r = vs.split(' ~ ', 1); vreps = [x.split('=>') for x in r.split(';')]
        excl = []
        if ' - 「' in vs:
            vs, ex = vs.split(' - 「', 1); excl = [x.strip('「」 ') for x in ex.split('」 - 「')]
        if vs:
            v0, vc2 = cut(V, vc, vs, 'V'); s0 = vc + len(v0) - len(v0.lstrip(' ¶.,;:|`\'"‘’“”-—_¡»›„')); off = 0
            for x in excl:
                why = 'Chú thích cuối trang của bản dịch chen giữa đoạn (OCR), không thuộc câu dịch.'
                if '@@' in x: x, why = x.split('@@', 1)
                a, b = x.split('…') if '…' in x else (x, ''); i = v0.find(a); j = v0.find(b, i) if b else i + len(a)
                assert i >= 0 and j >= 0, (pid, x)
                drops.append([pid + '-cc', '', f'{VP[min(vc+i+off, len(VP)-1)]}', sec, '', clean_v(v0[i:j+len(b)]), why])
                off += j + len(b) - i - 1; v0 = v0[:i] + ' ' + v0[j+len(b):]
            vp = f'{VP[s0]}' + (f'–{VP[vc2-1]}' if VP[vc2-1] != VP[s0] else ''); vc = vc2; v = clean_v(v0.lstrip(' ¶.,;:|`\'"‘’“”-—_¡»›„'))
            for x, y in vreps:
                if x in v: v = v.replace(x, y, 1)
                else: print(f'  (bỏ qua sửa «{x}» ở {pid}: không còn trong vế Việt)', file=sys.stderr)
        if kieu in ('BO', 'BOV'):
            drops.append([pid, hp, vp, sec, h, v, note])
        else:
            assert h and v, pid
            pairs.append([pid, hp, f'{tap}:{vp}', sec, kieu, h, v, note, flag])
    print(f'{len(pairs)} cặp, {len(drops)} bỏ; Hán → {hc}/{len(H)} (tr.{HP[min(hc,len(H)-1)]}); Việt {tap} → {vc}/{len(V)} (tr.{VP[min(vc,len(V)-1)]})')
    print('Hán tiếp:', H[hc:hc+40]); print('Việt tiếp:', V[vc:vc+120])
    if dry: return
    w = csv.writer(open(out, 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n')
    w.writerow(['id', 'han_trang', 'viet_trang', 'section', 'kieu', 'han', 'viet', 'note', 'can_kiem_anh']); w.writerows(pairs)
    w = csv.writer(open(out.with_name(out.stem + '_bo.tsv'), 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n')
    w.writerow(['id', 'han_trang', 'viet_trang', 'section', 'han', 'viet', 'ly_do']); w.writerows(drops)
    save(ch, H, hc); save(cv, V, vc)

if __name__ == '__main__':
    main()
