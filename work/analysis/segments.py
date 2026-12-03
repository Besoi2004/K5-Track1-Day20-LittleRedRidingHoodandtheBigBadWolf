# Chặng 4: số đếm hành vi mỗi người và phân nhóm. Chạy từ gốc repo: python -X utf8 work/analysis/segments.py
# Dùng lại luật "xem thật" và "tin tự viết" của north_star.py. Chỉ ghi bảng tổng hợp và mã người, không ghi chữ.
import io, contextlib, importlib.util
import pandas as pd

spec = importlib.util.spec_from_file_location('ns', 'work/analysis/north_star.py')
ns = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(ns)
D, OUT, act = 'data/', 'work/analysis/tables/', ns.act

# Số ngày hoạt động: hành động của chính người học ở 02, 04, 05, 07, 08
days = pd.concat([ns.load(f)[['ma_hv', 'thoi_diem_vn']] for f in
                  ['02_app_sessions.csv', '04_video_events.csv', '05_tutor_chat.csv', '08_notebook_events.csv']]
                 + [ns.n7[['ma_hv', 'thoi_diem_vn']]])
days = days.assign(d=days.thoi_diem_vn.dt.date).groupby('ma_hv').d.nunique()

c_all = ns.load('05_tutor_chat.csv')
p = pd.DataFrame(index=sorted(act))
p['so_ngay'] = days
p['video_xem_that'] = ns.pv[ns.pv.xem_that].groupby('ma_hv').size()
p['video_mo'] = ns.pv.groupby('ma_hv').size()
p['tin_tu_viet'] = ns.c.groupby('ma_hv').size()
p['tin_bam_nut'] = c_all.groupby('ma_hv').size().sub(p.tin_tu_viet, fill_value=0)
p['tra_loi_ban_hoc_ai'] = ns.c[ns.c.kieu.isin(['reply', 'mention'])].groupby('ma_hv').size()
p['y_trong_so'] = ns.n7.groupby('ma_hv').size()
p = p.fillna(0).astype(int)

# Phân nhóm (luật theo thứ tự, mỗi người một nhóm)
deu = p.so_ngay >= 3
chu_dong = (p.tin_tu_viet >= 5) | (p.y_trong_so >= 1)
p['nhom'] = '3. Ghé qua'
p.loc[p.video_xem_that >= 1, 'nhom'] = '2b. Học một đợt'
p.loc[deu & (p.video_xem_that >= 1), 'nhom'] = '2a. Học đều'
p.loc[deu & chu_dong, 'nhom'] = '1. Học chủ động (pro)'
assert len(p) == len(act) == 595

g = p.groupby('nhom').agg(
    so_nguoi=('so_ngay', 'size'),
    ngay_tb=('so_ngay', 'median'),
    video_mo_tb=('video_mo', 'median'),
    video_xem_that_tb=('video_xem_that', 'median'),
    co_xem_that=('video_xem_that', lambda s: (s > 0).mean() * 100),
    co_tin_tu_viet=('tin_tu_viet', lambda s: (s > 0).mean() * 100),
    tin_tu_viet_tb=('tin_tu_viet', 'median'),
    co_tra_loi_ai=('tra_loi_ban_hoc_ai', lambda s: (s > 0).mean() * 100),
    ty_le_bam_nut=('tin_bam_nut', 'sum'),
    co_viet_so=('y_trong_so', lambda s: (s > 0).mean() * 100),
)
tong_tin = p.groupby('nhom')[['tin_tu_viet', 'tin_bam_nut']].sum().sum(axis=1)
g['ty_le_bam_nut'] = (g.ty_le_bam_nut / tong_tin * 100)
g['%_nguoi'] = g.so_nguoi / 595 * 100
g = g.round(1)
g.to_csv(OUT + 'nhom.csv', encoding='utf-8')
print(g.T.to_string())

pro = p[p.nhom.str.startswith('1')].join(ns.ok.set_index('ma_hv')[['nhom_lop', 'khoa']])
pro.sort_values(['tin_tu_viet', 'so_ngay'], ascending=False).to_csv(OUT + 'pro_users.csv', encoding='utf-8')
print('\npro theo nhom_lop:', pro.nhom_lop.value_counts().to_dict())
print(pro.sort_values(['tin_tu_viet', 'so_ngay'], ascending=False).head(12).to_string())
