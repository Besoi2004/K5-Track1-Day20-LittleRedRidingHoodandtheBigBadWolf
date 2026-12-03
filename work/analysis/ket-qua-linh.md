# Kết quả phần tính toán (Linh): N1, N2, N3, N5, nhịp, kiểm tay

Tính lại: `python -X utf8 work/analysis/compute.py` (chạy từ gốc repo, chỉ cần Python).
Mặc định: bỏ nhóm `dev`, `labcoach-k3`; khoảng 07/10–30/11.

## N1 · Lọc tài khoản

| | Không lọc | **Bỏ dev + labcoach-k3 (chọn)** | Bỏ thêm "(không ghi)" |
|---|---|---|---|
| Tài khoản | 2.115 | **2.089** | 2.036 |
| Có hoạt động | 598 (28,3%) | **595 (28,5%)** | 588 (28,9%) |
| Dùng trợ giảng / người hoạt động | 210/598 (35,1%) | **208/595 (35,0%)** | 205/588 (34,9%) |
| Tin chat | 1.729 | **1.656** | 1.636 |
| Cặp người × video xem hết | 40,6% | **41,1%** | 41,2% |

- `dev` (5 tài khoản): nhóm nội bộ. Hai tài khoản có 81 và 53 tin, có câu kiểu thử hệ thống.
- `labcoach-k3` (21 tài khoản): người hỗ trợ.
- Giữ `(không ghi)` (53): không đủ bằng chứng là tài khoản test, và bỏ ra số gần như không đổi.
- Tỷ lệ ít đổi nhưng số tin chat giảm 73 (4%).
- Chưa tìm thấy nhóm UAT nào khác theo tên nhóm. Chưa soát hành vi từng tài khoản.

## N2 · Ai là người hoạt động

| Phương án | Số / 2.089 |
|---|---|
| **Từ 07/10, hành động của người học: file 02, 04, 05, 07, 08 (chọn)** | **595 (28,5%)** |
| Toàn bộ data | 683 (32,7%) |
| Từ 07/10, tính cả lời bạn học AI hiện ra (06) | 595 (28,5%) |

Vì sao: từ 07/10 các file 02, 04, 05, 06 đều đã ghi. File 06 là AI nói, không phải người học làm. File 07, 08 chỉ có từ 17/11. Dùng trợ giảng: 35,0% (từ 07/10) so với 43,5% (toàn bộ data).

## N3 · Xem hết (đơn vị: cặp người × video, 4.950 cặp có độ dài)

| Luật | Cặp | Người có ít nhất 1 video (/590) |
|---|---|---|
| Có `video_ended` | 40,0% | 35,9% |
| Phủ ≥70% | 43,3% | 37,8% |
| Phủ ≥80% | 42,3% | 35,4% |
| **Phủ ≥90%, đoạn trùng tính một lần (chọn)** | **41,1%** | **33,4%** |
| Phủ ≥95% | 39,5% | 32,5% |
| Cộng cả đoạn xem lại ≥90% | 42,2% | 34,4% |

- Tính theo lượt mở: `video_ended` / `video_opened` = 2.229/9.706 = 23,0%.
- 100 cặp có `video_ended` nhưng phủ <90%, trong đó 63 cặp phủ <50%. Khả năng là tua tới cuối.
- 152 cặp phủ ≥90% nhưng không có `video_ended`.
- 947 cặp có tổng đoạn phát vượt 100% độ dài, nên phải gộp đoạn trùng.
- 31 cặp thuộc video thiếu độ dài bị loại.

## N5 · Quay lại (595 người hoạt động)

| Phương án | Số |
|---|---|
| **Từ 2 ngày có hoạt động (chọn)** | **402 (67,6%)** |
| Từ 2 `session_started` | 330 (55,5%) |

95 người hoạt động từ 2 ngày nhưng dưới 2 phiên; 23 người có từ 2 phiên trong cùng 1 ngày.

Theo tuần (ISO): 45→46: 50/74 (67,6%); 46→47: 178/402 (44,3%); 47→48: 122/204 (59,8%).
Không dùng 48→49 vì tuần 49 mới có ngày 30/11. Tuần 41–45 có mẫu nhỏ hoặc không đều.

## Quan sát nhịp (đưa cho Tấn, Chặng 1)

- Người-ngày hoạt động theo thứ, T2 đến CN: 437, 357, 305, 283, 301, 192, 180. Ngày thường cao hơn cuối tuần.
- Khung 09–12h có nhiều dấu vết nhất.
- Mỗi tuần có hoạt động, trung vị một người vào 1,5 ngày.
- Nội dung đi theo đợt: ngày học 8 có 88% người mở lần đầu trong khoảng ±1 ngày quanh 16/11; ngày học 9 là 74% quanh 17/11. Ngày học 4 chỉ 37%, ngày học 12 là 41%.

Kết luận đề xuất: nhu cầu đi theo đợt phát bài của khoá. Đo theo từng ngày học (bài N rồi bài N+1) hoặc theo tuần, không dùng DAU. Data không có lịch lớp nên đây là suy từ hành vi.

## Kiểm tay 10 cặp (chọn ngẫu nhiên, seed 20): khớp 10/10

| Mã | Video | Dấu vết | Kết luận đọc tay | Luật ≥90% |
|---|---|---|---|---|
| HV372AC3 | d08-r1-v02 | 0–128,4 và 128,4–182,4, có ended | hết | hết |
| HV6008F9 | d06-r1-v01 | mở 3 lần, không có đoạn phát | chưa | chưa |
| HV2CB4CE | d01-r1-v01 | không có đoạn phát | chưa | chưa |
| HV77E6D4 | d03-r2-v01 | không có đoạn phát | chưa | chưa |
| HVF78281 | d14-r1-v01 | chỉ có opened | chưa | chưa |
| HV40DBB4 | d06-r1-v03 | tua lùi nhiều, phủ 94%, không có ended | hết | hết |
| HV0C884D | d01-r1-v01 | không có đoạn phát | chưa | chưa |
| HVA3E2F4 | d01-r1-v01 | chỉ có opened | chưa | chưa |
| HVA200A4 | d02-r2-v01 | không có đoạn phát | chưa | chưa |
| HV233925 | d02-r2-v03 | các đoạn nối liền 0–174,2, có ended | hết | hết |

Giới hạn: phần đọc dấu vết này do AI làm. Mẫu chủ yếu là ca dễ (7 cặp không có đoạn phát nào), chưa thử được ca `video_ended` mà phủ thấp.

## Đoạn cho AI_SUPPORT_LOG (thêm sau khi báo Tấn)

Chặng 1–2 (Linh): dùng Claude Code viết `compute.py`, chạy N1, N2, N3, N5, quan sát nhịp, đọc 10 cặp kiểm tay và soạn bảng kết quả. Chỗ AI sai hoặc hời hợt: (điền sau khi soát).
