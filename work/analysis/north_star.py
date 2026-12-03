# North Star + chỉ số canh chừng (Tấn). Chạy từ gốc repo: python -X utf8 work/analysis/north_star.py
# Luật: xem bộ metric trong work/2-metrics-dashboard.md
import pandas as pd

D, OUT = 'data/', 'work/analysis/tables/'
ok = pd.read_csv('work/clean_learner_ids.csv')
act = set(ok[ok.hoat_dong_tu_0710 == 1].ma_hv)
START = '2026-10-07'
BUTTON = ('giải thích giúp mình đoạn này', 'vì sao mình chọn sai')


def load(f, tcol='thoi_diem_vn'):
    x = pd.read_csv(D + f, parse_dates=[tcol])
    return x[x.ma_hv.isin(act) & (x[tcol] >= START)]


def coverage(segs):
    """Tổng giây đã phát, đoạn trùng tính một lần."""
    iv = sorted((float(a), float(b)) for s in segs.dropna() for p in s.split(';') if p
                for a, b in [p.split('-')])
    total, cur = 0.0, None
    for a, b in iv:
        if cur is None or a > cur[1]:
            if cur: total += cur[1] - cur[0]
            cur = [a, b]
        else:
            cur[1] = max(cur[1], b)
    return total + (cur[1] - cur[0] if cur else 0)


assert coverage(pd.Series(['0-10;5-20', '30-40'])) == 30  # trùng 5-10 chỉ tính một lần

# Xem thật: cặp người × video phủ >= 80%; thời điểm = lần flush cuối của cặp đó
v = load('04_video_events.csv')
L = pd.read_csv(D + '03_videos.csv').set_index('video').do_dai_giay
pv = v.groupby(['ma_hv', 'video', 'ngay_hoc']).agg(c=('cac_doan_da_xem', coverage), t=('thoi_diem_vn', 'max')).reset_index()
pv['L'] = pv.video.map(L)
pv = pv.dropna(subset=['L'])
pv['xem_that'] = pv.c >= 0.8 * pv.L
seen = pv[pv.xem_that].groupby(['ma_hv', 'ngay_hoc']).t.min().rename('t_video')

# Tự diễn đạt: tin tự viết (không phải câu tự điền) hoặc 1 ý trong sổ, cùng ngày học
c = load('05_tutor_chat.csv')
c = c[~c.cau_hoc_vien_viet.fillna('').str.strip().str.lower().str.startswith(BUTTON)]
n7 = load('07_notebook_entries.csv', 'tao_luc_vn').rename(columns={'tao_luc_vn': 'thoi_diem_vn'})
expr = pd.concat([c[['ma_hv', 'ngay_hoc', 'thoi_diem_vn']], n7[['ma_hv', 'ngay_hoc', 'thoi_diem_vn']]])
expr = expr.groupby(['ma_hv', 'ngay_hoc']).thoi_diem_vn.min().rename('t_expr')

ns = pd.concat([seen, expr], axis=1, join='inner')
ns['t'] = ns.max(axis=1)  # ngày học "được chuẩn bị" khi đủ cả hai điều kiện
ns['tuan'] = ns.t.dt.to_period('W-SUN').dt.start_time.dt.date
week = ns.groupby('tuan').agg(ngay_hoc_duoc_chuan_bi=('t', 'size'), so_nguoi=('t', lambda s: s.index.get_level_values(0).nunique()))
week.to_csv(OUT + 'north_star_tuan.csv', encoding='utf-8')
print(week, '\ntong', len(ns), 'nguoi', ns.index.get_level_values(0).nunique())

# Canh chừng (a): cặp xem thật có tua qua câu hỏi
skip = set(map(tuple, v[v.tua_qua_cau_hoi == 1][['ma_hv', 'video']].values))
xt = pv[pv.xem_that]
n_skip = sum((a, b) in skip for a, b in zip(xt.ma_hv, xt.video))
# Canh chừng (b): độ trễ AI
lat = load('05_tutor_chat.csv').do_tre_ms.dropna()
g = pd.DataFrame([
    ['xem_that_co_tua_qua_cau_hoi', n_skip, len(xt), round(100 * n_skip / len(xt), 1)],
    ['do_tre_ai_trung_vi_giay', round(lat.median() / 1000, 1), len(lat), ''],
    ['do_tre_ai_p90_giay', round(lat.quantile(.9) / 1000, 1), len(lat), ''],
], columns=['chi_so', 'gia_tri', 'mau_so', '%'])
g.to_csv(OUT + 'canh_chung.csv', index=False, encoding='utf-8')
print(g)
