# Nhóm

| | Họ tên | Mã học viên | GitHub |
|---|---|---|---|
| Người 1 | Vũ Gia Linh | 2A202603677 | vugialinh905-wq |
| Người 2 | Nguyễn Huy Tấn | 2A202603925 | Besoi2004 |

Phiếu gắn tay `data/hand_label_sheet.csv`: Linh điền cột `nhan_nguoi_1`, Tấn điền cột `nhan_nguoi_2`.

## Ai làm phần nào

Chia theo loại việc, không chia theo chặng: **Linh làm phần tính toán từ data** (một bộ luật dùng chung cho cả bài), **Tấn làm phần sản phẩm và viết**. Người này soát phần người kia.

| Phần | Người làm chính | Người soát |
|---|---|---|
| Chặng 1 · Hiểu sản phẩm | Cả hai (mỗi người tự dùng thử); Tấn tổng hợp `1-product.md`, Linh đưa 1 quan sát nhịp từ data | Linh |
| Chặng 2 · Bộ metric | Tấn | Linh |
| Chặng 2 · Tính từ data, ngã rẽ | Linh (N1, N2, N3, N5, kiểm tay 10 dòng); Tấn (N4, đối chiếu AI) | Soát chéo |
| Chặng 2 · Dashboard | Tấn (khung, thẻ KPI, 3 insight); Linh (bảng số tổng hợp) | Linh |
| Chặng 3 · Gắn tay 30 tin | Cả hai (gắn riêng từng người) | |
| Chặng 3 · Bộ nhãn B, chạy model, độ khớp | Tấn (codebook B, prompt, 3 tin model sai); Linh (chạy model 300 tin, độ khớp, bảng nhầm lẫn) | Soát chéo |
| Chặng 4 · Phân nhóm, pro user | Linh (chia nhóm, chọn 4 pro user, bảng so 3 tính năng); cả hai (mỗi người đọc 2 pro user) | Tấn |
| Chặng 4 · Trả lời sếp | Tấn | Linh |

Cả bài: ai dùng AI phần nào thì tự ghi phần đó vào `AI_SUPPORT_LOG.md`.

## Thứ tự và chỗ phải chờ nhau

1. **Linh làm N1 trước tiên**, xuất `work/clean_learner_ids.csv` (danh sách người học sau khi lọc). Mọi số sau đó tính trên file này. Trong lúc chờ, Tấn làm Chặng 1 và bộ metric.
2. **Gắn tay 30 tin:** hai người gắn cùng lúc nhưng riêng, rồi ngồi chung khoảng 10' để chốt `nhan_chot`. Phải có nhãn chốt thì Linh mới tính được độ khớp model.
3. **Dashboard:** Tấn dựng khung trước, có số từ Linh tới đâu điền tới đó.
4. **Trả lời sếp:** làm cuối, cần đủ số Chặng 2–4.

## Tránh conflict khi push

Mỗi người chỉ sửa file mình làm chính, pull trước khi push.

- Linh: `work/clean_learner_ids.csv`, code/notebook tính số, `work/3-labeling/labels.csv`, `work/3-labeling/agreement.md`
- Tấn: `work/1-product.md`, `work/2-metrics-dashboard.md`, `work/dashboard/`, `work/3-labeling/codebook-B.md`, `work/3-labeling/prompt.md`, `work/4-segments.md`
- File dùng chung (`AI_SUPPORT_LOG.md`, `hand-labels.csv`, phiếu gắn tay): báo nhau trước khi sửa.

Hai người đều phải bảo vệ được mọi phần. Trước khi nộp, mỗi người giải thích lại các ngã rẽ của người kia: tính từ file nào, bằng luật nào, tính cách khác ra bao nhiêu.
