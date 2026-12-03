"""Retention theo cohort tuần (định nghĩa 6 thành phần trong 2-metrics-dashboard.md).
Chạy từ gốc repo: python -X utf8 work/analysis/retention.py"""
import csv, io, contextlib, collections as C
from datetime import date, timedelta
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('work/analysis/compute.py', encoding='utf-8').read())

AUTO = ('giải thích giúp mình đoạn này', 'vì sao mình chọn sai')
END = date(2026, 11, 30)                       # ngày cuối data; tuần phải kết thúc trước ngày này
def monday(t): d = date.fromisoformat(t[:10]); return d - timedelta(d.weekday())

# thời điểm mỗi cặp người x video đạt phủ 80%
segs = C.defaultdict(list); seen = {}
for r in sorted(V, key=lambda r: r['thoi_diem_vn']):
    k = (r['ma_hv'], r['video'])
    if r['ma_hv'] not in A or r['thoi_diem_vn'] < START or r['video'] not in DUR or k in seen: continue
    segs[k] += [tuple(map(float, s.split('-'))) for s in filter(None, r['cac_doan_da_xem'].split(';'))]
    if covered(segs[k]) >= .8 * DUR[r['video']]: seen[k] = r['thoi_diem_vn']

act0 = {}
weeks = C.defaultdict(set)
for (m, v), t in seen.items():
    act0[m] = min(act0.get(m, '9'), t); weeks[m].add(monday(t))
for r in T:
    if r['ma_hv'] in A and r['thoi_diem_vn'] >= START and not r['cau_hoc_vien_viet'].strip().lower().startswith(AUTO):
        weeks[r['ma_hv']].add(monday(r['thoi_diem_vn']))
for r in N:
    if r['ma_hv'] in A: weeks[r['ma_hv']].add(monday(r['tao_luc_vn']))

khoa = {r['ma_hv']: r['khoa'] or '(trống)' for r in L}
def cell(group, k):
    ok = [m for m in group if monday(act0[m]) + timedelta(7 * k + 6) < END]
    return sum(monday(act0[m]) + timedelta(7 * k) in weeks[m] for m in ok), len(ok)

rows = []
cohorts = sorted({(khoa[m], monday(act0[m])) for m in act0})
for kh, w in cohorts:
    g = [m for m in act0 if khoa[m] == kh and monday(act0[m]) == w]
    for k in (1, 2, 3, 4):
        a, b = cell(g, k)
        if b: rows.append([kh, w.isoformat(), len(g), k, a, b, round(100 * a / b, 1)])
for kh in sorted({khoa[m] for m in act0}) + ['tất cả']:
    g = [m for m in act0 if kh == 'tất cả' or khoa[m] == kh]
    for k in (1, 2, 3, 4):
        a, b = cell(g, k)
        if b: rows.append([kh, 'gộp', len(g), k, a, b, round(100 * a / b, 1)])
with open('work/analysis/tables/retention_cohort.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['khoa', 'tuan_activation', 'co_cohort', 'tuan_k', 'quay_lai', 'mau_so', '%']); w.writerows(rows)
print('activation', len(act0), 'nguoi')
for r in rows: print(r)
