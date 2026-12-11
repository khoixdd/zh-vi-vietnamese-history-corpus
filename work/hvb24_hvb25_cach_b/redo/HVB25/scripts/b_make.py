#!/usr/bin/env python3
"""Cách B: vế Hán cắt nguyên văn từ file giáo viên (= 02_ocr_tho/han), không gõ lại.

Dùng: b_make.py SPEC OUT_LO [--dry]
SPEC (TSV, dòng '#' bỏ qua): id viet_pdf section kieu han_spec viet note can_kiem_anh
  han_spec = "A…B" (mốc đầu…mốc cuối, chép đúng chữ trong file) hoặc chuỗi nguyên văn.
           Có thể nối thêm chú thích nhỏ đọc từ ảnh: "A…B + 「（夏）」".
  Sửa chữ khi lỗi file làm lệch nghĩa cặp: "A…B ~ X=>Y;X2=>Y2" (ghi note 'file ghi X, ảnh Y').
  kieu = BO  → đoạn Hán không dóng (bản dịch lược / không dịch); note = lý do → OUT_LO thay .tsv bằng _bo.tsv
  kieu = BOV → đoạn Việt bản dịch thêm (han_spec để trống); viet = mô tả; note = lý do.
Mỗi cặp phải bắt đầu đúng chỗ cặp trước kết thúc (con trỏ lưu ở lo/b_cursor.txt) → không sót đoạn Hán.
Bỏ dòng số tờ (chỉ gồm chữ số Hán) và các dòng rác ghi trong scripts/b_junk.tsv (trang<TAB>dòng nguyên văn).
"""
import sys, csv, re
from pathlib import Path

B = Path(__file__).resolve().parents[1]
R = B.parents[1]
OCR = R / 'inputs/CV01_HVB_25/02_ocr_tho/han'
FIRST, LAST = 96, 143
NUM = re.compile(r'^[一二三四五六七八九十百〇]+$')


def stream(first=FIRST, last=LAST):
    junk = set()
    jf = B / 'scripts/b_junk.tsv'
    if jf.exists():
        for ln in jf.read_text(encoding='utf-8').splitlines():
            if ln.strip() and not ln.startswith('#'):
                p, t = ln.split('\t', 1)
                junk.add((int(p), t.strip()))
    s, pg = [], []
    for p in range(first, last + 1):
        f = OCR / f'page_{p:03d}.txt'
        for ln in f.read_text(encoding='utf-8').splitlines():
            t = ln.strip()
            if not t or NUM.match(t) or (p, t) in junk:
                continue
            for (jp, jt) in junk:
                if jp == p and jt.startswith('TRIM:') and t.endswith(jt[5:]):
                    t = t[:-1]  # ký hiệu cuối dòng (vd. 一) không có trong ảnh
            s.append(t); pg.extend([p] * len(t))
    return ''.join(s), pg


def main():
    spec, out = Path(sys.argv[1]), Path(sys.argv[2])
    dry = '--dry' in sys.argv
    opt = {a.split('=')[0]: a.split('=', 1)[1] for a in sys.argv[3:] if '=' in a}
    if 'pages' in opt:  # đoạn lẻ ngoài luồng chính, vd. pages=48-49 from=掖庭羊車賦
        a, b = map(int, opt['pages'].split('-'))
        S, PG = stream(a, b)
        cf = B / f"lo/b_cursor_{opt['pages']}.txt"
        cur = S.index(opt['from'])
    else:
        S, PG = stream()
        cf = B / 'lo/b_cursor.txt'
        cur = int(cf.read_text()) if cf.exists() else S.index('不然則巳') + 4
    pairs, drops = [], []
    for ln in open(spec, encoding='utf-8').read().splitlines():
        if not ln.strip() or ln.startswith('#'):
            continue
        row = ln.split('\t') if '\t' in ln else ln.split(' | ')
        row += [''] * (8 - len(row))
        pid, vpdf, sec, kieu, hs, viet, note, flag = [x.strip().rstrip('|').strip() for x in row[:8]]
        if kieu == 'BOV':
            drops.append([pid, '', vpdf, sec, '', viet, note]); continue
        reps = []
        if ' ~ ' in hs:
            hs, r = hs.split(' ~ ', 1)
            reps = [x.split('=>') for x in r.split(';')]
        parts = [x.strip() for x in hs.split(' + ')]
        core, extra = parts[0], ''.join(x.strip('「」') for x in parts[1:])
        if '…' in core:
            a, b = core.split('…')
        else:
            a, b = core, ''
        if not S.startswith(a, cur):
            sys.exit(f'{pid}: mốc đầu không khớp con trỏ.\n  cần: {a}\n  file: {S[cur:cur+60]}')
        if b:
            e = S.find(b, cur + len(a) - len(b) if len(a) >= len(b) else cur)
            if e < 0:
                sys.exit(f'{pid}: không thấy mốc cuối {b}')
            e += len(b)
        else:
            e = cur + len(a)
        han = S[cur:e] + extra
        for x, y in reps:
            assert x in han, (pid, x)
            han = han.replace(x, y, 1)
        p1, p2 = PG[cur], PG[e - 1]
        img = str(p1) if p1 == p2 else f'{p1}–{p2}'
        if kieu == 'BO':
            drops.append([pid, img, vpdf, sec, han, '', note])
        else:
            pairs.append([pid, img, vpdf, sec, kieu, han, viet, note, flag])
        cur = e
    print(f'{len(pairs)} cặp, {len(drops)} bỏ; con trỏ → {cur}/{len(S)} (trang {PG[cur] if cur < len(S) else "hết"})')
    print('tiếp theo:', S[cur:cur + 50])
    if dry:
        for p in pairs[-3:]:
            print(p[0], p[5][-25:])
        return
    with open(out, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['id', 'han_img', 'viet_pdf', 'section', 'kieu', 'han', 'viet', 'note', 'can_kiem_anh'])
        w.writerows(pairs)
    if drops:
        with open(out.with_name(out.stem + '_bo.tsv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f, delimiter='\t', lineterminator='\n')
            w.writerow(['id', 'han_img', 'viet_pdf', 'section', 'han', 'viet', 'ly_do'])
            w.writerows(drops)
    cf.write_text(str(cur))


if __name__ == '__main__':
    main()
