#!/usr/bin/env python3
"""Trả các chữ dị thể đã chuẩn hóa ở phần Hán ảnh 1–96 (lô pilot, lo03–lo28) về đúng dạng trong file giáo viên.
Chỉ đổi chỗ dóng ký tự cho thấy file ghi X, bản chép ghi Y, với (X,Y) là cặp dị thể cùng một chữ (bảng DITHE).
Không đụng chỗ sửa lỗi đọc (八/入, 曰/日, 巳/已, 錢/不…) và chỗ chép theo ảnh khác chữ.
Sao lưu bản trước vào lo_truoc_tra_dithe/. Ghi bảng thay vào check/dithe_tra_lai.tsv."""
import csv, re, difflib, collections, shutil
from pathlib import Path

B = Path(__file__).resolve().parents[1]
OCR = B.parents[1] / 'inputs/CV01_HVB_25/02_ocr_tho/han'
PAIRS = ('塟葬 㑹會 㸔看 黄黃 礼禮 囘回 觧解 庙廟 靣面 吿告 旣既 乆久 称稱 為爲 舘館 逺遠 摄攝 没沒 亷廉 难難 会會 㸃點 '
         '慿憑 寳寶 户戶 迁遷 㣲微 决決 黙默 満滿 荣榮 説說 靑青 軰輩 梦夢 髙高 宻密 來来 来來 畨番 呉吳 强強 参參 惧懼 '
         '瞒瞞 龞鼈 曽曾 刘劉 鉴鑒 凢凡 体體 譲讓 仸佛 乗乘 竆窮 呌叫 莭節 欤歟 畵畫 点點 㕔廳 坚堅 䆠宦 还還 庻庶 噐器 '
         '变變 养養 竒奇 双雙 闻聞 声聲 辞辭 监監 塩鹽 値值 査查 别別 虚虛 攺改 㡬幾 従從 鄉鄕 鄕鄉 郞郎 內内 题題 豊豐 '
         '乱亂 奬獎 劳勞 联聯 圣聖 时時 禀稟 顺順 曁暨 却卻 䝉蒙 嵗歲 湿濕 覊羈 牵牽 详詳 侥僥 敎教 亱夜 独獨 竝並 䇿策 '
         '覓覔 绍紹 䖏處 营營 计計 留畱 㫖旨 对對 竖豎 装裝 㤪怨 処處 择擇 属屬 斋齋 脱脫 脫脱 紧緊 澟凛 尽盡 閲閱 秃禿 '
         '寃冤 兹茲 盖蓋 葢蓋 䑓臺 揷插 争爭 荆荊 冦寇 凾函 屡屢 爱愛 责責 厢廂 顚顛 寔實 対對 鉄鐵 鋭銳 㐮襄 圆圓 宝寶 '
         '号號 変變 况況 阅閱 即卽 賔賓 斈學 継繼 趂趁 凉涼 輙輒 览覧 顕顯 税稅 壌壤 憇憩 叙敘 皃兒 髪髮 环環')
DITHE = {(p[0], p[1]) for p in PAIRS.split()}
han = re.compile(r'[㐀-鿿\U00020000-\U0002ffff〻]')


def ocrh(p, cache={}):
    if p not in cache:
        t = (OCR / f'page_{p:03d}.txt').read_text(encoding='utf-8')
        t = '\n'.join(l for l in t.split('\n') if not re.fullmatch(r'[一二三四五六七八九十百〇0-9 ]{1,6}', l.strip()))
        cache[p] = ''.join(han.findall(t))
    return cache[p]


files = sorted((B / 'pilot').glob('lo0[12]_tieusu*.tsv')) + sorted(f for f in (B / 'lo').glob('lo*.tsv')
                                                                    if re.match(r'lo(0[3-9]|1\d|2[0-8])_', f.name) and not f.stem.endswith('_bo'))
bk = B / 'lo_truoc_tra_dithe'; bk.mkdir(exist_ok=True)
cnt = collections.Counter(); npairs = 0
for f in files:
    if not (bk / f.name).exists():
        shutil.copy2(f, bk / f.name)
    rows = list(csv.DictReader(open(bk / f.name, encoding='utf-8'), delimiter='\t'))
    for r in rows:
        h = r['han']
        pos = [i for i, c in enumerate(h) if han.match(c)]
        mine = ''.join(h[i] for i in pos)
        ps = [int(x) for x in re.findall(r'\d+', r['han_img'])]
        ps = list(range(ps[0], ps[-1] + 1))
        oc = ''.join(ocrh(p) for p in ps if p <= 143)
        sm = difflib.SequenceMatcher(None, oc, mine, autojunk=False)
        bl = [b for b in sm.get_matching_blocks() if b.size >= 4]
        if not bl:
            continue
        a0 = max(0, bl[0].a - bl[0].b); a1 = bl[-1].a + bl[-1].size + (len(mine) - bl[-1].b - bl[-1].size)
        sm = difflib.SequenceMatcher(None, oc[a0:a1], mine, autojunk=False)
        hl = list(h); changed = False
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != 'replace' or i2 - i1 != j2 - j1:
                continue
            for k in range(i2 - i1):
                x, y = oc[a0 + i1 + k], mine[j1 + k]
                if (x, y) in DITHE:
                    hl[pos[j1 + k]] = x; cnt[(x, y)] += 1; changed = True
        if changed:
            r['han'] = ''.join(hl); npairs += 1
    with open(f, 'w', encoding='utf-8', newline='') as g:
        w = csv.DictWriter(g, fieldnames=list(rows[0].keys()), delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)
with open(B / 'check/dithe_tra_lai.tsv', 'w', encoding='utf-8', newline='') as g:
    w = csv.writer(g, delimiter='\t', lineterminator='\n')
    w.writerow(['chu_trong_file_GV', 'chu_da_chuan_hoa', 'so_lan_tra_lai'])
    for (x, y), n in cnt.most_common():
        w.writerow([x, y, n])
print(f'{len(files)} tệp, {npairs} cặp đổi, {sum(cnt.values())} chữ trả lại, {len(cnt)} loại')
