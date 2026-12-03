"""Chặng 2, phần tính toán (N1, N2, N3, N5, nhịp). Chạy từ gốc repo: python -X utf8 work/analysis/compute.py"""
import csv, random, statistics as st, collections as C
from datetime import date

def R(f): return list(csv.DictReader(open('data/' + f, encoding='utf-8-sig')))
L, S, D, V, T, X, N, E = (R(f) for f in (
    '01_learners.csv', '02_app_sessions.csv', '03_videos.csv', '04_video_events.csv',
    '05_tutor_chat.csv', '06_ai_classmate_messages.csv', '07_notebook_entries.csv', '08_notebook_events.csv'))

INTERNAL = {'dev', 'labcoach-k3'}          # N1: nhóm nội bộ và người hỗ trợ
ALL = {r['ma_hv'] for r in L}
CLEAN = {r['ma_hv'] for r in L if r['nhom_lop'] not in INTERNAL}
START = '2026-10-07'                       # N2: từ ngày này 02, 04, 05, 06 đều đã ghi
DUR = {r['video']: float(r['do_dai_giay']) for r in D if r['do_dai_giay']}

def events(with_ai=False):
    for rows, key in ((S, 'thoi_diem_vn'), (V, 'thoi_diem_vn'), (T, 'thoi_diem_vn'), (E, 'thoi_diem_vn'), (N, 'tao_luc_vn')):
        for r in rows: yield r['ma_hv'], r[key]
    if with_ai:
        for r in X: yield r['ma_hv'], r['thoi_diem_vn']

def active(pop, start='', with_ai=False):
    return {m for m, t in events(with_ai) if m in pop and t >= start}

def covered(segs):
    total, end = 0.0, -1.0
    for a, b in sorted(segs):
        if b > end: total += b - max(a, end); end = b
    return total

def pairs(pop, start):
    P = C.defaultdict(lambda: {'segs': [], 'ended': 0, 'opened': 0})
    for r in V:
        if r['ma_hv'] not in pop or r['thoi_diem_vn'] < start: continue
        p = P[r['ma_hv'], r['video']]
        p['opened'] += r['su_kien'] == 'video_opened'
        p['ended'] += r['su_kien'] == 'video_ended'
        for s in filter(None, r['cac_doan_da_xem'].split(';')):
            p['segs'].append(tuple(map(float, s.split('-'))))
    for (m, v), p in P.items():
        p['cov'] = min(covered(p['segs']) / DUR[v], 1) if v in DUR else None
        p['raw'] = sum(b - a for a, b in p['segs']) / DUR[v] if v in DUR else None
    return P

def pct(a, b): return f'{a}/{b} = {100*a/b:.1f}%' if b else f'{a}/0'

print('== N1 loc tai khoan')
for name, pop in (('khong loc', ALL), ('loc dev+labcoach', CLEAN),
                  ('loc them (khong ghi)', {r['ma_hv'] for r in L if r['ma_hv'] in CLEAN and r['nhom_lop'] != '(không ghi)'})):
    a = active(pop, START); P = pairs(pop, START); k = [p for p in P.values() if p['cov'] is not None]
    print(name, '| tai khoan', len(pop), '| hoat dong', pct(len(a), len(pop)),
          '| dung chat', pct(len({r['ma_hv'] for r in T if r['ma_hv'] in a and r['thoi_diem_vn'] >= START}), len(a)),
          '| tin chat', sum(r['ma_hv'] in pop and r['thoi_diem_vn'] >= START for r in T),
          '| cap xem het>=90%', pct(sum(p['cov'] >= .9 for p in k), len(k)))

print('== N2 ai la nguoi hoat dong')
for name, st_, ai in (('tu 07/10, hanh dong cua nguoi hoc (CHON)', START, False), ('toan bo data', '', False),
                      ('tu 07/10, tinh ca loi AI hien ra (06)', START, True)):
    print(name, pct(len(active(CLEAN, st_, ai)), len(CLEAN)))
A = active(CLEAN, START)
sess = {r['ma_hv'] for r in S if r['thoi_diem_vn'] >= START}
chat = {r['ma_hv'] for r in T if r['thoi_diem_vn'] >= START and r['ma_hv'] in CLEAN}
print('hoat dong nhung khong co dong nao o 02:', len(A - sess), '| chat nhung khong co phien:', len(chat - sess))
for name, st_ in (('tu 07/10', START), ('toan bo', '')):
    a = active(CLEAN, st_)
    print('dung tro giang', name, pct(len({r['ma_hv'] for r in T if r['thoi_diem_vn'] >= st_} & a), len(a)))

print('== N3 xem het')
P = pairs(CLEAN, START); K = {k: p for k, p in P.items() if p['cov'] is not None}
print('cap nguoi x video', len(P), '| co do dai', len(K))
viewers = {m for m, v in K}
for name, f in (('su kien video_ended', lambda p: p['ended'] > 0), ('phu >=70%', lambda p: p['cov'] >= .7),
                ('phu >=80%', lambda p: p['cov'] >= .8), ('phu >=90% (CHON)', lambda p: p['cov'] >= .9),
                ('phu >=95%', lambda p: p['cov'] >= .95), ('cong ca doan xem lai >=90%', lambda p: p['raw'] >= .9)):
    ok = [k for k, p in K.items() if f(p)]
    print(f'{name:28} cap {pct(len(ok), len(K))} | nguoi co >=1 video {pct(len({m for m, v in ok}), len(viewers))}')
op = sum(p['opened'] for p in P.values()); en = sum(p['ended'] for p in P.values())
print('theo luot mo: ended/opened', pct(en, op))
ended = [p for p in K.values() if p['ended']]
print('co ended nhung phu <90%:', pct(sum(p['cov'] < .9 for p in ended), len(ended)), '| phu <50%:', sum(p['cov'] < .5 for p in ended))
print('phu >=90% nhung khong co ended:', sum(p['cov'] >= .9 and not p['ended'] for p in K.values()))
print('cap co tong doan phat > 100% do dai:', sum(p['raw'] > 1.001 for p in K.values()))

print('== N5 quay lai (nguoi hoat dong tu 07/10)')
days = C.defaultdict(set); ns = C.Counter()
for m, t in events():
    if m in A and t >= START: days[m].add(t[:10])
for r in S:
    if r['su_kien'] == 'session_started' and r['ma_hv'] in A and r['thoi_diem_vn'] >= START: ns[r['ma_hv']] += 1
for name, c in (('>=2 ngay co hoat dong (CHON)', {m: len(d) for m, d in days.items()}), ('>=2 session_started', ns)):
    print(name, pct(sum(v >= 2 for v in c.values()), len(A)), '| trung vi', st.median([c.get(m, 0) for m in A]))
print('>=2 ngay nhung <2 phien:', sum(len(days[m]) >= 2 and ns[m] < 2 for m in A),
      '| >=2 phien nhung 1 ngay:', sum(len(days[m]) < 2 and ns[m] >= 2 for m in A))
weeks = C.defaultdict(set)
for m, d in days.items():
    for x in d: weeks[date.fromisoformat(x).isocalendar()[1]].add(m)
w = sorted(weeks)
for a, b in zip(w, w[1:]): print(f'tuan {a}->{b}: quay lai', pct(len(weeks[a] & weeks[b]), len(weeks[a])))

print('== NHIP')
ev = [(m, t) for m, t in events() if m in CLEAN and t >= START]
wd = C.Counter(date.fromisoformat(d).weekday() for d, m in {(t[:10], m) for m, t in ev})
print('nguoi-ngay theo thu (T2..CN):', [wd[i] for i in range(7)])
hr = C.Counter(int(t[11:13]) // 3 * 3 for m, t in ev)
print('dau vet theo khung 3 gio:', {h: hr[h] for h in sorted(hr)})
nw = [len({date.fromisoformat(x).isocalendar()[1] for x in d}) for d in days.values()]
dpw = [len(d) / n for d, n in zip(days.values(), nw)]
print('ngay hoat dong moi tuan co hoat dong, trung vi:', st.median(dpw))
first = {}
for r in sorted(V, key=lambda r: r['thoi_diem_vn']):
    if r['ma_hv'] in CLEAN and r['su_kien'] == 'video_opened' and r['ngay_hoc']:
        first.setdefault((r['ma_hv'], r['ngay_hoc']), r['thoi_diem_vn'][:10])
by = C.defaultdict(list)
for (m, n), d in first.items(): by[int(n)].append(date.fromisoformat(d))
lag = C.Counter()
print('ngay_hoc | so nguoi | ngay dinh | % mo lan dau trong dinh-1..dinh+1')
for n in sorted(by):
    peak, _ = C.Counter(by[n]).most_common(1)[0]
    near = sum(abs((d - peak).days) <= 1 for d in by[n])
    print(n, len(by[n]), peak, peak.strftime('%a'), f'{100*near/len(by[n]):.0f}%')

print('== KIEM TAY 10 cap (seed 20)')
random.seed(20)
for k in random.sample(sorted(K), 10):
    p = K[k]; print(f'-- {k[0]} {k[1]} dai {DUR[k[1]]:.0f}s | phu {p["cov"]:.0%} | ended {p["ended"]}')
    for r in sorted((r for r in V if (r['ma_hv'], r['video']) == k and r['thoi_diem_vn'] >= START), key=lambda r: r['thoi_diem_vn']):
        print('  ', r['thoi_diem_vn'][5:], r['su_kien'][6:], r['mo_tu_giay'], r['cac_doan_da_xem'], r['ly_do_ghi'],
              (r['tua_tu_giay'] + '>' + r['tua_den_giay']) if r['tua_tu_giay'] else '')

with open('work/clean_learner_ids.csv', 'w', newline='', encoding='utf-8') as f:
    o = csv.writer(f); o.writerow(['ma_hv', 'nhom_lop', 'khoa', 'hoat_dong_tu_0710'])
    for r in L:
        if r['ma_hv'] in CLEAN: o.writerow([r['ma_hv'], r['nhom_lop'], r['khoa'], int(r['ma_hv'] in A)])
