"""Lấy mẫu 300 tin cho Chặng 3: bỏ dev, labcoach-k3; từ 07/10; random.seed(20). Chỉ ghi mã tin."""
import csv, random
R = lambda f: list(csv.DictReader(open(f, encoding='utf-8-sig')))
clean = {r['ma_hv'] for r in R('work/clean_learner_ids.csv')}
pool = sorted(r['ma_tin'] for r in R('data/05_tutor_chat.csv') if r['ma_hv'] in clean and r['thoi_diem_vn'] >= '2026-10-07')
random.seed(20)
pick = sorted(random.sample(pool, 300))
with open('work/3-labeling/sample-300.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['ma_tin']); w.writerows([m] for m in pick)
hand = {r['ma_tin'] for r in R('data/hand_label_sheet.csv')}
print('tong', len(pool), 'mau', len(pick), 'trung voi 30 tin tay', len(hand & set(pick)))
