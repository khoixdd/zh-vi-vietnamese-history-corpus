#!/usr/bin/env python3
"""Áp các sửa sau kiểm độc lập của Codex (codex_check/BAO_CAO_CODEX.md). Ghi log check/sua_codex_log.tsv,
đoạn bị cắt/bỏ ghi lo/lo33_sua_codex_bo.tsv. Chạy một lần; bản trước ở lo_truoc_sua_codex/."""
import csv, glob, sys
OPS = [  # (id, loại, chuỗi, thay bằng / ghi chú, căn cứ)
 ('25-015-11','V',', phụng mệnh đi sứ Trung-Hoa','', 'Codex dòng 167: câu Việt thêm "phụng mệnh đi sứ".'),
 ('25-017-04','V',', được đổi tên là Viện, kết duyên với Công-chúa, vinh quy về nhà, vợ bị thuốc độc chết','', 'Codex S33: chuỗi sự kiện bản dịch thêm.'),
 ('25-021-15','H','有神笔臨江力甚大','', 'Codex dòng 232: bản dịch lược vế 有神笔臨江力甚大.'),
 ('25-042-06','V',' (ông Nguyễn-Nham người làng Phùng-Xá huyện Thạch-Thất, đỗ Tiến-Sĩ khoa Ất-vị, đời vua Lê-Vĩnh-Thịnh.','MOVE:25-042-02', 'Codex S56: chú thích Nguyễn Nham là bản dịch của chú thích nhỏ 公名宗馮舍人登己未進士 ở cặp 25-042-02 (bản in đặt cuối đoạn).'),
 ('25-046-05','V',' nói rồi biến mất.','', 'Codex S01: vế "nói rồi biến mất" Hán không có.'),
 ('25-055-39','H','曰汝害我失大科','', 'Codex cut02/dòng 675: lời 曰汝害我失大科 bản dịch không có.'),
 ('25-060-09','V',' Ông lên 7 tuổi đã được học, nên hiểu biết ít nhiều về văn-chương.','', 'Codex S19: câu mở đầu bản dịch thêm.'),
 ('25-060-11','V',' và nói «Hậu sinh khả úy 後生可畏 nghĩa là cũng đáng sợ người sinh sau thật» sau quả nhiên ông đỗ Tiến-sĩ','', 'Codex dòng 773: lời nói và kết quả thi bản dịch thêm.'),
 ('25-061-02','H','一人走入鄰家二公遂相繼生焉','', 'Codex cut/dòng 775: vế người kia vào nhà bên, hai ông lần lượt sinh, bản dịch không có.'),
 ('25-065-29','DROP','','', 'Codex dòng 845: bản dịch chỉ tóm một câu ngắn cho câu Hán dài; bỏ cặp.'),
 ('25-081-03','V',', là vì cảm về công ơn của cha mẹ sinh thành mà còn lo lắng chứ có phải là thích ngủ đâu','', 'Codex S18: lời giải thích bản dịch thêm.'),
 ('25-082-20','H','公曰公曰','公曰', 'Codex dòng 1079: bỏ 公曰 thừa sau khi cắt vế 廷議未當… (lời nói đầu đã cắt cùng vế đó).'),
 ('25-083-14','H','後生一子聰明異常六七歲而死公痛惜不已書狀元睿號奉祀之','', 'Codex S25: đoạn sinh con, con chết, lập bài vị — bản dịch không có.'),
 ('25-102-03','V',', vì vợ ông là người biết liêm, sỉ, và có chí, khí','', 'Codex S43: lời giải thích bản dịch thêm.'),
 ('25-102-17','V',' Ông tắm gội. rồi đến trường làm lễ khai tâm.','', 'Codex S40: hành động bản dịch thêm.'),
 ('25-102-22','V','làm ăn.».','làm ăn.»', 'Codex dòng 1290: dọn dấu sau khi bỏ câu thêm.'),
 ('25-104-13','H','如八宝山空手回','', 'Codex S06: dụ ngôn 如八宝山空手回 bản dịch không có.'),
 ('25-115-01','V',' Cái nghĩa vua tôi không thể quên được,','', 'Codex dòng 1382: vế bản dịch thêm.'),
 ('25-059-04','N','','Ghi chú: （災及汝身） là chữ son ghi lề trên ảnh 52, khác quy ước không chép chữ son; giữ vì bản dịch có dịch ("tai hoạ sẽ đến thân").', 'Codex dòng 751.'),
]
files = sorted(glob.glob('pilot/lo0[12]_tieusu*.tsv') + [f for f in glob.glob('lo/lo[0-9][0-9]_*.tsv') if not f.endswith('_bo.tsv')])
data = {f: list(csv.DictReader(open(f, encoding='utf-8'), delimiter='\t')) for f in files}
idx = {r['id']: (f, r) for f in files for r in data[f]}
log, bo = [], []
for pid, kind, s, rep, why in OPS:
    f, r = idx[pid]
    if kind in ('H', 'V'):
        k = 'han' if kind == 'H' else 'viet'
        assert r[k].count(s) == 1, (pid, s, r[k])
        if rep.startswith('MOVE:'):
            r[k] = r[k].replace(s, ''); f2, r2 = idx[rep[5:]]
            r2['viet'] = r2['viet'] + s; r2['note'] = (r2['note'] + ' Chú thích Nguyễn Nham bản in đặt cuối đoạn, chuyển về cặp này (sửa sau kiểm Codex).').strip()
            r2['kieu'] = '1-n' if r2['kieu'] == '1-1' else r2['kieu']
        else:
            r[k] = r[k].replace(s, rep)
            if not rep:
                bo.append([pid + '-codex', r['han_img'] if kind == 'H' else '', r['viet_pdf'], r['section'],
                           s if kind == 'H' else '', s.strip() if kind == 'V' else '', why])
        r['note'] = (r['note'] + f' [Sửa sau kiểm Codex: {why}]').strip()
    elif kind == 'N':
        r['note'] = (r['note'] + ' ' + rep).strip()
    elif kind == 'DROP':
        data[f].remove(r)
        bo.append([pid + '-codex', r['han_img'], r['viet_pdf'], r['section'], r['han'], r['viet'], why])
    log.append([pid, kind, s, rep, why])
for f in files:
    w = csv.DictWriter(open(f, 'w', encoding='utf-8', newline=''), fieldnames=['id','han_img','viet_pdf','section','kieu','han','viet','note','can_kiem_anh'], delimiter='\t', lineterminator='\n')
    w.writeheader(); w.writerows(data[f])
w = csv.writer(open('lo/lo33_sua_codex_bo.tsv', 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n')
w.writerow(['id','han_img','viet_pdf','section','han','viet','ly_do']); w.writerows(bo)
w = csv.writer(open('check/sua_codex_log.tsv', 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n')
w.writerow(['id','loai','chuoi','thay','can_cu']); w.writerows(log)
print(len(log), 'thao tác;', len(bo), 'đoạn ghi bỏ')
