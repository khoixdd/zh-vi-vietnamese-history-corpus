#!/usr/bin/env python3
"""Áp các sửa sau kiểm độc lập của Codex (codex_check/BAO_CAO_CODEX.md). Ghi log check/sua_codex_log.tsv,
đoạn bị cắt/bỏ ghi lo/lo33_sua_codex_bo.tsv. Chạy một lần; bản trước ở lo_truoc_sua_codex/."""
import csv, glob, sys
OPS = [
 ('25-018-10','V','Ngoại thân cây bút lớn là Trạng-Nguyên, nội Thân cây bút nhỏ là Hội-nguyên. ','', 'Rà cùng kiểu: câu bản dịch thêm.'),
 ('25-019-04','V','Tương truyền rằng, nhà vua ngẫu nhiên đở kinh-phật ra coi, rồi sai các quan ra đầu bài, ','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-036-19','V','«Tội đáng đánh đòn. Ta hãy ra câu đối, nếu đối được thì ta tha, nếu không đối được sẽ phải đánh đòn. ','', 'Rà cùng kiểu: lời bản dịch thêm.'),
 ('25-036-24','V','Đời truyền rằng : ông Đình-Bách thi Đình đáng Đỗ Thám-Hoa, vì thất cách nên bị truất xuống chỉ đỗ Tiến-Sĩ. đúng lời kiểu đất. ','', 'Rà cùng kiểu: câu bản dịch thêm (Hán ở chỗ khác).'),
 ('25-041-01','V',' học trò ông hơn 70 người: văn đỗ Giáp-Đệ, vũ đỗ khoa võ cũng nhiều)','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-049-04','V',', làm quan đến chức Hộ-Bộ-Thị-Lang','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-060-08','V',', Ông hưởng thọ được 41 tuổi bị bạo-bịnh mà mất.','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-062-06','V',', người đó thấy ông chăm học như thế, không nói gì nữa','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-065-08','V',' Và thần đã báo mộng đất này cho người họ Lê ở Duyên Hà, không biết bao giờ họ đem đến táng, hay là ta chịu khó cho người đến bảo hộ cho xong','', 'Rà cùng kiểu: câu bản dịch thêm.'),
 ('25-065-12','V',' Thực là đắc địa nhân sinh, nên mới được người tài ba như thế.','', 'Rà cùng kiểu: câu bản dịch thêm.'),
 ('25-074-22','V','trời đã cân nhắc phúc đức, mà ','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-075-01','V',', thừa thượng tiếp hạ, giọng văn chín nục','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-077-16','V','âm chất của nhà ông thực nhiều, mà ','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-078-03','V',', coi thế thì nhà ông thực giàu phúc ấm','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-081-02','V',' Cụ chỉ ham thích văn chương mong cho con cháu phát đạt, vẻ vang làng mạc, rạng rỡ trước sau.','', 'Rà cùng kiểu: câu bản dịch thêm.'),
 ('25-081-13','V',', nhưng chưa làm lễ vấn danh','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-081-23','V',' lấy gốc sậy làm hành trượng Kẻ hầu người hạ, dữ dội hơn là cọp, sói, trông thấy gái đẹp vừa ý thì chăng màn hãm hiếp ở dọc đường. Có một người con gái không bằng lòng, liền bị cắt ngay hai núm vú.','', 'Rà cùng kiểu: đoạn bản dịch thêm.'),
 ('25-081-23','H','（妃扶董人鄭王森之爱妃也）','', 'Rà cùng kiểu: chú thích nhỏ bản dịch không dịch.'),
 ('25-081-23','H','（一名兵麟）','', 'Rà cùng kiểu: chú thích nhỏ bản dịch không dịch.'),
 ('25-083-02','V',' không bằng hai vị này phu phụ lưỡng toàn cả','', 'Rà cùng kiểu: lời giải bản dịch thêm.'),
 ('25-084-05','V',', vì Hải-Dương tức là tỉnh Đông vậy','', 'Rà cùng kiểu: lời giải bản dịch thêm.'),
 ('25-085-02','V','Ông được nhờ phúc đức của thân phụ nhiều lắm, ','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-085-02','V',', lực học hơn người, văn chương mẫu mực','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-086-16','V',' (Sau được một người con hay cháu miễn giao dịch.)','', 'Rà cùng kiểu: chú bản dịch thêm.'),
 ('25-096-05','V',' Vậy đủ rõ học trò làm cho người ta sợ không bằng được người ta yêu. Lại nên cẩn thận về hạnh kiểm để làm căn bản cho sự tiến đức sau này.','', 'Rà cùng kiểu: hai câu bản dịch thêm.'),
 ('25-097-03','V','thong thả để cho tôi nói rõ đầu đuôi, rồi sau tôi sẽ xin chịu đòn cũng chưa muộn. ','', 'Rà cùng kiểu: lời bản dịch thêm.'),
 ('25-099-04','V',', vì ông là kiếp sau của Hồ.tinh','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-102-16','V',', miễn là được việc, tao đã đi học, việc nhà mặc mày lo liệu','', 'Rà cùng kiểu: lời bản dịch thêm.'),
 ('25-102-18','V',' Có lẽ cái triệu chứng đó. sẽ ứng vào khoa danh sau này chăng ?','', 'Rà cùng kiểu: câu bản dịch thêm.'),
 ('25-107-17','V','; chống một cây giữa lúc tòa nhà lớn sắp đổ; chôn vững cột đá, ở giữa dòng nước cuồn cuộn chảy','', 'Rà cùng kiểu: hai vế ví von bản dịch thêm.'),
 ('25-114-03','V','Học là học để làm người, tiến làm quan, đạt làm thầy. ','', 'Rà cùng kiểu: câu bản dịch thêm.'),
 ('25-007-40','V',', ba người cùng có tiếng hay chữ từ thuở nhỏ','', 'Rà cùng kiểu: vế bản dịch thêm.'),
 ('25-025-01','H','公目赤','', 'Rà cùng kiểu: bản dịch lược.'),
 ('25-032-16','H','葢鄙之也','', 'Rà cùng kiểu: bản dịch lược.'),
 ('25-049-03','H','父亦赦之','', 'Rà cùng kiểu: bản dịch lược.'),
 ('25-054-06','H','曩者老翁羅盤大如笠今翁羅盤乃小如是公怪之問曰何老翁耶竖曰','', 'Rà cùng kiểu: bản dịch lược đoạn hỏi đáp la bàn.'),
 ('25-082-41','H','亦有家長安自月盎至長安不逺往返間嘗以針線及敝布挾之','', 'Rà cùng kiểu: bản dịch lược.'),
 ('25-088-02','H','兒曰然則到三十六歲','', 'Rà cùng kiểu: bản dịch lược.'),
 ('25-092-09','H','就監中負碑黾坐於黾尾不用書籍只案題目','', 'Rà cùng kiểu: bản dịch lược.'),
 ('25-094-02','H','慷慨悲悼','', 'Rà cùng kiểu: bản dịch lược.'),
 ('25-102-33','H','師大奇之','', 'Rà cùng kiểu: bản dịch lược.'),
 ('25-007-12','H','預知其謀','', 'Rà cùng kiểu: bản dịch lược.'),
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
                bo.append([pid + '-ra', r['han_img'] if kind == 'H' else '', r['viet_pdf'], r['section'],
                           s if kind == 'H' else '', s.strip() if kind == 'V' else '', why])
        r['note'] = (r['note'] + f' [Rà cùng kiểu sau kiểm Codex: {why}]').strip()
    elif kind == 'N':
        r['note'] = (r['note'] + ' ' + rep).strip()
    elif kind == 'DROP':
        data[f].remove(r)
        bo.append([pid + '-ra', r['han_img'], r['viet_pdf'], r['section'], r['han'], r['viet'], why])
    log.append([pid, kind, s, rep, why])
for f in files:
    w = csv.DictWriter(open(f, 'w', encoding='utf-8', newline=''), fieldnames=['id','han_img','viet_pdf','section','kieu','han','viet','note','can_kiem_anh'], delimiter='\t', lineterminator='\n')
    w.writeheader(); w.writerows(data[f])
w = csv.writer(open('lo/lo34_ra_cung_kieu_bo.tsv', 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n')
w.writerow(['id','han_img','viet_pdf','section','han','viet','ly_do']); w.writerows(bo)
w = csv.writer(open('check/ra_cung_kieu_log.tsv', 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n')
w.writerow(['id','loai','chuoi','thay','can_cu']); w.writerows(log)
print(len(log), 'thao tác;', len(bo), 'đoạn ghi bỏ')
