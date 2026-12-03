"""Bảng số tổng hợp cho dashboard (không chứa mã người học hay chữ người học).
Chạy từ gốc repo: python -X utf8 work/analysis/tables.py. Dùng cùng luật với compute.py."""
import csv, io, os, contextlib, collections as C
from datetime import date

with contextlib.redirect_stdout(io.StringIO()):
    exec(open('work/analysis/compute.py', encoding='utf-8').read())

OUT = 'work/analysis/tables'; os.makedirs(OUT, exist_ok=True)
DONE = .8; LAUNCH = '2026-11-17'
AUTO = ('giải thích giúp mình đoạn này', 'vì sao mình chọn sai câu này')

def save(name, head, rows):
    with open(f'{OUT}/{name}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(head); w.writerows(rows)
    print(f'\n## {name}'); print(' | '.join(head))
    for r in rows: print(' | '.join(map(str, r)))

def p(a, b): return round(100 * a / b, 1) if b else ''
def week(t):
    d = date.fromisoformat(t[:10]); return date.fromisocalendar(d.year, d.isocalendar()[1], 1).isoformat()
def auto(r): return r['cau_hoc_vien_viet'].strip().lower().startswith(AUTO)

chat_rows = [r for r in T if r['ma_hv'] in CLEAN and r['thoi_diem_vn'] >= START]
P = pairs(CLEAN, START); K = {k: v for k, v in P.items() if v['cov'] is not None}

# Theo tuần
act = C.defaultdict(set); ch = C.defaultdict(set); typed = C.defaultdict(set)
for m, t in events():
    if m in CLEAN and t >= START: act[week(t)].add(m)
for r in chat_rows:
    w = week(r['thoi_diem_vn']); ch[w].add(r['ma_hv'])
    if not auto(r): typed[w].add(r['ma_hv'])
first = {}
for r in V:
    k = (r['ma_hv'], r['video'])
    if k in K and r['thoi_diem_vn'] >= START: first[k] = min(first.get(k, '9'), r['thoi_diem_vn'])
vw = C.defaultdict(list)
for k, t in first.items(): vw[week(t)].append(K[k]['cov'] >= DONE)
save('theo_tuan', ['tuan_bat_dau', 'nguoi_hoat_dong', 'nguoi_dung_tro_giang', '%', 'nguoi_tu_go', '%_tu_go', 'cap_video', 'cap_xem_het', '%_xem_het'],
     [[w, len(act[w]), len(ch[w]), p(len(ch[w]), len(act[w])), len(typed[w]), p(len(typed[w]), len(act[w])),
       len(vw[w]), sum(vw[w]), p(sum(vw[w]), len(vw[w]))] for w in sorted(act)])

# Video: bỏ dở ở đâu (tỷ lệ cặp người × video đã phát qua mốc x% độ dài)
def has(v, x): return any(a <= x <= b for a, b in v['segs'])
rows = []
for x in (1, 10, 20, 30, 40, 50, 60, 70, 80, 90, 99):
    n = sum(has(v, DUR[k[1]] * x / 100) for k, v in K.items()); rows.append([x, n, len(K), p(n, len(K))])
save('video_bo_do', ['moc_%_do_dai', 'cap_da_phat_qua_moc', 'tong_cap', '%'], rows)
zero = sum(v['cov'] == 0 for v in K.values())
save('video_phan_bo', ['nhom_phu', 'so_cap', '%'],
     [[n, c, p(c, len(K))] for n, c in (('0%', zero), ('trên 0 đến dưới 80%', sum(0 < v['cov'] < DONE for v in K.values())),
                                        ('từ 80%', sum(v['cov'] >= DONE for v in K.values())))])

# Theo ngày học: người mở video, xem hết ít nhất 1 video, đi tiếp ngày sau
op = C.defaultdict(set); fin = C.defaultdict(set)
day_of = {r['video']: int(r['ngay_hoc']) for r in D}
for (m, v), x in K.items():
    op[day_of[v]].add(m)
    if x['cov'] >= DONE: fin[day_of[v]].add(m)
save('theo_ngay_hoc', ['ngay_hoc', 'nguoi_mo', 'nguoi_xem_het_it_nhat_1', '%', 'mo_tiep_ngay_sau', '%_di_tiep'],
     [[n, len(op[n]), len(fin[n]), p(len(fin[n]), len(op[n])),
       len(op[n] & op[n + 1]) if n + 1 in op else '', p(len(op[n] & op[n + 1]), len(op[n])) if n + 1 in op else ''] for n in sorted(op)])

# Trợ giảng AI
save('chat_nguon_tin', ['nguon', 'so_tin', 'so_nguoi', 'tong_tin'],
     [[n, len(g), len({r['ma_hv'] for r in g}), len(chat_rows)] for n, g in
      (('nút bấm tự điền', [r for r in chat_rows if auto(r)]), ('người học tự gửi', [r for r in chat_rows if not auto(r)]))])
b = C.Counter(); nopos = 0
for r in chat_rows:
    if not r['vi_tri_trong_video_giay']: nopos += 1; continue
    b[r['ngay_hoc'], min(int(float(r['vi_tri_trong_video_giay']) // 60), 10)] += 1
save('chat_vi_tri', ['ngay_hoc', 'phut_trong_video(10=tu_phut_10)', 'so_tin'],
     [[d, m, c] for (d, m), c in sorted(b.items(), key=lambda a: (int(a[0][0] or 0), a[0][1]))])
print('tin khong co vi tri:', nopos)

# Sổ hiểu bài từ ngày ra mắt
nb = [r for r in E if r['ma_hv'] in CLEAN]
days = sorted({r['thoi_diem_vn'][:10] for r in nb})
def who(rows): return {r['ma_hv'] for r in rows}
opened = [r for r in nb if r['su_kien'] == 'so_hieu_bai_opened']
rev = [r for r in nb if r['su_kien'] == 'so_hieu_bai_reviewed']
again = [r for r in rev if r['lan_nho_nhan_xet'] and int(r['lan_nho_nhan_xet']) >= 2]
base = active(CLEAN, LAUNCH)
save('so_theo_ngay', ['ngay', 'nguoi_mo', 'nguoi_duoc_nhan_xet', 'nguoi_viet_lai'],
     [[d] + [len(who([r for r in g if r['thoi_diem_vn'][:10] == d])) for g in (opened, rev, again)] for d in days])
save('so_pheu', ['buoc', 'so_nguoi', 'mau_so_hoat_dong_tu_17/11', '%'],
     [[n, len(who(g)), len(base), p(len(who(g)), len(base))] for n, g in
      (('mở sổ', opened), ('được nhận xét ít nhất 1 ý', rev), ('viết lại sau nhận xét', again))])
