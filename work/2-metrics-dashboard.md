# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

Mọi metric tính trên **người học đã lọc** (`work/clean_learner_ids.csv`, ngã rẽ N1). **Người hoạt động** = người đã lọc có ít nhất một hành động của chính người học (file 02, 04, 05, 07, 08) **từ 07/10 đến 30/11**: 595/2.089 người (ngã rẽ N2, Linh tính). Từ 07/10 là lúc các file 02, 04, 05, 06 đều đã ghi, nên mọi tỷ lệ dùng chung một khoảng thời gian. Nhịp đo là **tuần** (thứ Hai–Chủ nhật), theo kết luận nhịp ở Chặng 1.

Ba định nghĩa dùng chung trong bảng:
- **Xem thật một video:** cặp người × video có tổng các đoạn trong `cac_doan_da_xem` (đoạn trùng chỉ tính một lần) ≥ 80% `do_dai_giay`. Không dùng `video_ended` (tua tới cuối cũng sinh ra, xem Chặng 1).
- **Tin tự viết:** tin trong file 05 **không** phải câu tự điền khi bấm nút ("giải thích giúp mình đoạn này…", "Vì sao mình chọn sai câu này?"). Ở Chặng 3 sẽ loại thêm tin cọc lọc và tin ngoài bài bằng bộ nhãn A.
- **Ngày học được chuẩn bị:** cặp người × `ngay_hoc` có ít nhất 1 video xem thật **và** ít nhất 1 dấu vết tự diễn đạt (tin tự viết, hoặc 1 ý trong Sổ hiểu bài) của cùng ngày học đó. Đây là core action của cả Preclass ở Chặng 1.

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **North Star: số ngày học được chuẩn bị mỗi tuần** | Đếm số cặp người × `ngay_hoc` đạt "ngày học được chuẩn bị", theo tuần của dấu vết đầu tiên đạt điều kiện | 04 (`cac_doan_da_xem`, `video`, `ngay_hoc`), 03 (`do_dai_giay`), 05 (`cau_hoc_vien_viet`, `ngay_hoc`), 07 (`ngay_hoc`) | Outcome (gần nhất có thể) | Đi theo giá trị: người học vừa thật sự nghe bài vừa tự xử lý nội dung. Không tăng được bằng cách chỉ mở app hay spam tin cho AI. |
| 2 | **Activation: tỷ lệ xem thật video đầu tiên trong 7 ngày** | Mốc bắt đầu = dấu vết đầu tiên của người đó ở bất kỳ file nào (không dùng `ngay_tao_tai_khoan` vì tạo hàng loạt). Activation = lần đầu **xem thật một video**. Khung = 7 ngày. Mẫu số = người hoạt động có dấu vết đầu tiên **từ 07/10** (bỏ người đã bắt đầu trước đó, vì không biết lần đầu thật của họ) | 02, 04, 05, 06, 07, 08 (`ma_hv`, `thoi_diem_vn`); 04 + 03 cho "xem thật" | Outcome | Lần đầu người học thật sự nhận nội dung bài, chỉ xảy ra một lần. "Đăng nhập" hay "mở video" chỉ là tới cửa. Cũng là **chỉ báo sớm**: đo được ngay tuần đầu, trước khi biết người đó có chuẩn bị đều không. |
| 3 | **Retention theo tuần** | Xem 6 thành phần bên dưới | 04, 05, 07 | Outcome | Người học có quay lại để chuẩn bị bài mới không, đo theo nhịp tuần của khoá. |
| 4 | **Engagement độ sâu: % video đã mở được xem thật** | Số cặp người × video xem thật / số cặp người × video có `video_opened` | 04 (`video_opened`, `cac_doan_da_xem`), 03 (`do_dai_giay`) | Output | Mở bao nhiêu video không nói gì. Đo mỗi lần mở được bao nhiêu giá trị. Một lượt xem tính theo **cặp người × video**, không theo số lần mở (mở lại 5 lần vẫn là 1). |
| 5 | **Engagement độ rộng: số tính năng dùng thật mỗi người** | Với mỗi người hoạt động: 0–3 tính năng có dùng thật (video: ≥ 1 video xem thật; AI: ≥ 1 tin tự viết; sổ: ≥ 1 ý trong file 07) | 04, 05, 07 | Output | Kiểm xem AI và sổ có được dùng **cùng** với video hay thay cho video. Là đầu vào cho phân nhóm ở Chặng 4. |
| 6 | **Trợ giảng AI: % người hoạt động có ≥ 1 tin tự viết** | Tử số: người có ≥ 1 tin tự viết. Mẫu số: 595 người hoạt động từ 07/10 (cùng khoảng với mọi metric khác, dù file 05 ghi từ 16/09). Ghi kèm số **khi tính cả tin bấm nút** (Linh tính được 208/595 = 35,0%) để thấy chênh | 05 (`ma_hv`, `cau_hoc_vien_viet`, `kieu`, `thoi_diem_vn`) | Output | 24% số tin là câu tự điền. Đếm cả chúng sẽ thổi phồng mức dùng AI. Ở Chặng 3, thay tử số bằng "có ≥ 1 tin đào sâu hoặc nêu ý riêng" để thành outcome. |
| 7 | **Sổ hiểu bài: % người hoạt động từ 17/11 có viết ≥ 1 ý** | Tử số: người có ≥ 1 dòng trong file 07. Mẫu số: người hoạt động **từ 17/11** (ngày sổ ra mắt). Kèm số phụ: % ý được viết lại sau góp ý (`so_lan_nho_nhan_xet ≥ 2`) | 07 (`ma_hv`, `so_lan_nho_nhan_xet`), 08 (`so_hieu_bai_opened`) | Outcome (viết lại bằng lời mình là dấu vết gần nhất với "hiểu") | Mở tab sổ chỉ là ghé xem. Mẫu số phải từ 17/11, nếu không sẽ chia cho cả những người chưa từng có cơ hội dùng sổ (ngã rẽ N4). |
| 8 | **Chỉ số canh chừng: % video "xem thật" có tua qua câu hỏi, và độ trễ AI** | (a) Trong các cặp người × video xem thật, % có ≥ 1 `video_seeked` với `tua_qua_cau_hoi = 1`. (b) Trung vị và p90 của `do_tre_ms` theo tuần | 04 (`tua_qua_cau_hoi`), 05 (`do_tre_ms`, chỉ có từ 23/09) | Canh chừng | (a) Nếu đội sản phẩm bị đẩy chỉ số "xem thật", người học có thể để video chạy nhưng tua qua các câu hỏi kiểm tra. (b) Nếu đẩy số người hỏi AI, AI chậm đi sẽ làm hỏng trải nghiệm. |

**Activation:** dấu vết đầu tiên của người học ở bất kỳ file nào · lần đầu xem thật một video (≥ 80% thời lượng, đoạn trùng tính một lần) · trong 7 ngày.

**Retention (6 thành phần):**
1. **Ai:** người học đã lọc (bỏ test, UAT, nội bộ theo N1), là người hoạt động từ 07/10 và có activation từ 07/10 trở đi (để mọi file đã ghi), tách riêng theo `khoa` vì hai khoá chạy lệch nhau.
2. **Mốc bắt đầu:** tuần của **activation** (lần đầu xem thật một video). Không dùng `ngay_tao_tai_khoan` vì tài khoản được tạo hàng loạt.
3. **Hành vi tính là quay lại:** trong tuần đó có ≥ 1 video xem thật, **hoặc** ≥ 1 tin tự viết, **hoặc** ≥ 1 ý trong sổ. Không tính `session_started` hay `video_opened` (mở rồi để tab cả tuần cũng ra phiên).
4. **Nhịp:** tuần (thứ Hai–Chủ nhật). Khoá học mở ngày học mới mỗi 2–4 ngày và lượng dùng dồn vào thứ Hai–Ba, nên đo theo ngày sẽ thấy "rơi" sai.
5. **Kỳ đo:** tuần 1, 2, 3, 4 sau tuần activation (tuần 0). Chỉ tính kỳ k cho người mà tuần k đã kết thúc trước 30/11.
6. **Mẫu số:** số người activation trong cùng tuần (cohort tuần), chỉ những người đã đủ thời gian để quan sát kỳ k.

**Phương án đối chiếu (ngã rẽ N5, Linh tính):** "quay lại" = có hoạt động **từ 2 ngày trở lên**, tính mọi hành động của người học, theo tuần lịch ISO: 402/595 = 67,6% (đếm từ 2 `session_started` thì ra 330/595 = 55,5%). Theo tuần: 45→46 là 67,6%, 46→47 là 44,3%, 47→48 là 59,8%.
Nhóm chọn **định nghĩa cohort ở trên cho dashboard**, vì "có hoạt động" vẫn tính cả mở video rồi bỏ, không gắn với core action. Số của Linh dùng để cho thấy con số đổi bao nhiêu khi nới lỏng định nghĩa. 

**Kết quả theo cohort** (`work/analysis/retention.py`, bảng đầy đủ ở `tables/retention_cohort.csv`; 209 người có activation):

| Nhóm | Tuần 1 | Tuần 2 | Tuần 3 | Tuần 4 |
|---|---|---|---|---|
| Tất cả | 70/183 (38,3%) | 31/146 (21,2%) | 7/32 (21,9%) | 0/14 |
| `khoa` trống | 70/170 (41,2%) | 30/133 (22,6%) | 7/19 (36,8%) | 0/1 |
| K4 | 0/13 | 1/13 (7,7%) | 0/13 | 0/13 |
| Cohort tuần 09/11 (`khoa` trống) | 55/114 (48,2%) | 26/114 (22,8%) | chưa đủ thời gian | |
| Cohort tuần 16/11 (`khoa` trống) | 6/37 (16,2%) | chưa đủ thời gian | | |

Tuần 3 và 4 mẫu quá nhỏ, không nên kết luận.

**North Star:** số ngày học được chuẩn bị mỗi tuần · **Chỉ báo sớm:** tỷ lệ activation trong 7 ngày · **Chỉ số canh chừng:** % xem thật có tua qua câu hỏi, và độ trễ AI (trung vị, p90)

## Ba giả thuyết
1. **Người học tự viết ít nhất một tin cho AI trong một ngày học thì xem thật video của ngày học đó nhiều hơn** người chỉ xem, vì hỏi AI là dấu hiệu đang tập trung vào bài. Kiểm: so % video xem thật (metric 4) giữa cặp người × ngày học có và không có tin tự viết. Cẩn thận: có thể chỉ vì người chăm thì làm cả hai (tương quan, không phải nhân quả).
2. **Người học dùng Sổ hiểu bài thì quay lại tuần sau nhiều hơn** người chỉ xem video, vì tự viết lại ý giúp nhớ bài và có thẻ nhắc ôn kéo họ quay lại. Kiểm: retention tuần sau 17/11, tách nhóm có và không có dòng trong file 07, cùng khoá và cùng tuần activation.
3. **Phần lớn việc học trên Preclass diễn ra trong giờ lớp chứ không phải trước buổi lớp**, vì lượng phiên dồn vào thứ Hai 8–10h và thứ Ba 14–16h (Chặng 1). Nếu đúng, Preclass đang không làm đúng việc "học trước". Kiểm: với mỗi ngày học, % lượt xem thật rơi vào các khung giờ đỉnh so với ngoài khung giờ đỉnh. Hạn chế: data không có lịch lớp, nên khung giờ lớp chỉ là suy luận từ hành vi.

## Lọc tài khoản (Bước 2)
Lọc theo cột `nhom_lop`: `dev` (5, nội bộ; hai tài khoản có 81 và 53 tin, có câu kiểu thử hệ thống) và `labcoach-k3` (21, người hỗ trợ). Còn 2.089/2.115 tài khoản.

| Số chính | Trước lọc | Sau lọc |
|---|---|---|
| Người hoạt động (từ 07/10) | 598/2.115 (28,3%) | 595/2.089 (28,5%) |
| Dùng trợ giảng AI | 210/598 (35,1%) | 208/595 (35,0%) |
| Tin chat | 1.729 | 1.656 |
| Cặp người × video xem thật | 2.105/5.029 (41,9%) | 2.096/4.950 (42,3%) |

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Bỏ nhóm `dev` (5) và `labcoach-k3` (21) | 2.089 tài khoản; hoạt động 595 (28,5%) | (a) Không lọc · (b) Bỏ thêm nhóm "(không ghi)" | (a) 598/2.115 (28,3%) · (b) 588/2.036 (28,9%) | `dev` là nội bộ, `labcoach-k3` là người hỗ trợ. "(không ghi)" không đủ bằng chứng là tài khoản thử, và bỏ ra số gần như không đổi. |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Từ 07/10, hành động của chính người học (02, 04, 05, 07, 08) | 595/2.089 (28,5%) | (a) Toàn bộ data · (b) Từ 07/10, tính cả lời bạn học AI (06) | (a) 683/2.089 (32,7%) · (b) 595/2.089 (28,5%) | Từ 07/10 các file 02, 04, 05, 06 đều đã ghi. File 06 là AI nói, không phải người học làm. |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Một lượt = cặp người × video; phủ ≥ 80%, đoạn trùng tính một lần | 2.096/4.950 cặp (42,3%) | (a) Có `video_ended` · (b) Phủ ≥ 90% · (c) Cộng cả đoạn xem lại ≥ 80% · (d) Theo lượt mở | (a) 40,0% · (b) 41,1% · (c) 43,3% · (d) 2.229/9.706 (23,0%) | 63 cặp có `video_ended` nhưng phủ dưới 50%. Cộng đoạn trùng làm 947 cặp vượt 100% độ dài. Đổi 80% sang 90% số chỉ lệch 1,2 điểm. |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | **Có viết ≥ 1 ý** (có dòng trong file 07) / người hoạt động **từ 17/11** | **27/317 = 8,5%** | (a) Chỉ cần **mở tab sổ** (`so_hieu_bai_opened`), cùng mẫu số · (b) Có viết ≥ 1 ý, mẫu số **595 người hoạt động từ 07/10** · (c) Có viết ≥ 1 ý, mẫu số **2.089 tài khoản** | (a) 115/317 = 36,3% · (b) 27/595 = 4,5% · (c) 27/2.089 = 1,3% | **Tử số:** 88/115 người mở sổ không viết ý nào, nên "mở sổ" thổi phồng số dùng gấp hơn 4 lần. Core action của sổ là tự viết lại ý (Chặng 1). **Mẫu số:** sổ ra mắt 17/11, người chỉ hoạt động trước đó chưa từng có cơ hội dùng, nên chia cho 595 hay 2.089 là phạt sổ vì những người không thể dùng nó. Số phụ: 17/317 = 5,4% viết lại sau góp ý (`so_lan_nho_nhan_xet ≥ 2`). |
| N5 | Thế nào là quay lại | Cohort tuần theo tuần activation; quay lại = có video xem thật, tin tự viết hoặc ý trong sổ | Tuần 1: 70/183 (38,3%) · tuần 2: 31/146 (21,2%) | (a) ≥ 2 ngày có hoạt động · (b) ≥ 2 `session_started` | (a) 402/595 (67,6%) · (b) 330/595 (55,5%) | Hai phương án bỏ tính cả mở app hay mở video rồi bỏ, không gắn với core action. |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp 10/10 (chọn ngẫu nhiên, seed 20; bảng từng cặp ở `work/analysis/ket-qua-linh.md`). Không có cặp lệch. Hạn chế: phần đọc dấu vết do AI làm, 7/10 cặp không có đoạn phát nào, chưa thử được ca `video_ended` mà phủ thấp.

## Đối chiếu với AI (Bước 4)

**Cách hỏi:** đưa cho AI (công cụ: **ChatGPT**) hai file `03_videos.csv`, `04_video_events.csv` (câu 1) và `01_learners.csv`, `05_tutor_chat.csv` (câu 2), cùng `docs/data-dictionary.md`. Hỏi **nguyên văn** câu của đề, không gợi ý luật, để xem AI tự chọn ở các ngã rẽ ra sao.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):

  > **Tỷ lệ người học xem hết ít nhất một video: 36,03%** (214 / 594 người học đã mở video). 380 người học chưa có sự kiện hoàn thành video.
  >
  > **Cách tính:** sử dụng sự kiện `video_ended` trong file `04_video_events.csv`. Mẫu số: 594 người học có ít nhất một sự kiện `video_opened`. Tử số: 214 người học có ít nhất một sự kiện `video_ended`. 214/594 × 100 = 36,03%.
  >
  > **Số liệu bổ sung:** Người học đã mở video 594 · Người học xem hết ít nhất một video 214 · Tổng lượt mở video (video-người học duy nhất) 5.063 · Lượt xem có sự kiện kết thúc 2.001 · Tỷ lệ lượt xem kết thúc 39,52%.
  >
  > **Lưu ý:** 36,03% là tỷ lệ người học hoàn thành ít nhất một video, không phải tỷ lệ hoàn thành tất cả video. Sự kiện `video_ended` ghi nhận trình phát chạy tới giây cuối, theo định nghĩa trong data-dictionary.md.
  >
  > **Insight:** Chỉ khoảng 36% người học từng mở video có ghi nhận ít nhất một lần xem tới cuối. Đây là dấu hiệu đáng chú ý để tiếp tục điều tra hành vi bỏ dở video.

- **Số của chúng tôi:**
  - Theo người: **209/590 = 35,4%** người có mở video (có độ dài) xem thật ≥ 1 video (từ 07/10, đã lọc tài khoản). Chia cho 595 người hoạt động thì ra 35,1%.
  - Theo cặp người × video: **2.096/4.950 = 42,3%**.
  - Luật: cộng `cac_doan_da_xem`, đoạn trùng tính một lần, ≥ 80% `do_dai_giay`. Linh và Tấn tính độc lập bằng hai đoạn code khác nhau, ra cùng số.
- **Khác ở đâu, vì sao, bên nào đúng hơn:**
  - **Số người gần trùng (36,03% so với 35,4%), nhưng trùng do may: hai sai số triệt tiêu nhau.** AI dùng `video_ended`, nên (1) **tính dư** các cặp tua tới cuối: 90 cặp có `video_ended` mà phủ < 80%, 63 cặp trong đó phủ < 50%; (2) **tính thiếu** 205 cặp đã phủ ≥ 80% nhưng không có `video_ended`, ví dụ người xem gần hết rồi đóng tab. Hai lỗi ngược chiều nên số người tình cờ gần nhau. Theo cặp người × video thì lệch rõ hơn: AI 2.001/5.063 = 39,5%, nhóm 42,3%.
  - **Không lọc tài khoản:** 594 người gồm cả `dev` và `labcoach-k3` (nhóm còn 590 sau lọc). Không nói đã cắt khoảng thời gian nào.
  - **Gọi sai tên đơn vị:** bảng ghi "Tổng lượt mở video" nhưng con số 5.063 là cặp người × video duy nhất. Số lượt mở thật là 9.706 (sau lọc), và theo lượt mở thì tỷ lệ chỉ 23,0%.
  - **Insight của AI sai hướng:** "bỏ dở video" ngầm nói người học xem rồi bỏ giữa chừng. Nhưng 40,5% cặp người × video **không phát giây nào** (mở rồi đi), chỉ 17,2% là xem dở. Vấn đề chính là mở mà không xem, không phải bỏ dở.
  - **Bên nào đúng hơn:** số của nhóm. Tiêu chí: luật đo **phần video thật sự đã phát**, không đo trình phát có chạm giây cuối hay không. Câu hỏi của sếp là "người học có học không", nên tua tới cuối không được tính là xem. AI ra một con số, nêu được lưu ý về đơn vị (ít nhất một video, không phải tất cả) nhưng **không thấy ngã rẽ "xem hết" nào**: không nói `video_ended` có thể sinh ra do tua.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:

  > **Có 14,14% người học đã sử dụng trợ giảng AI.** Tổng số tài khoản người học 2.115 · Số người học có tương tác với AI 299 · Số người chưa ghi nhận tương tác 1.816 · Tỷ lệ sử dụng 14,14%.
  >
  > **Cách tính:** đếm số `ma_hv` duy nhất trong `05_tutor_chat.csv`: 299 người. Đếm tổng số `ma_hv` duy nhất trong `01_learners.csv`: 2.115 người. 299/2115 × 100 = 14,14%.
  >
  > **Lưu ý:** Một người được tính là đã sử dụng nếu có ít nhất một tin nhắn trong file `05_tutor_chat.csv` (hỏi AI, trả lời bạn học AI hoặc gọi AI bằng @mention).
  >
  > **Kết luận:** Trong 2.115 tài khoản, khoảng 14/100 người học có tương tác chủ động với trợ giảng AI trong giai đoạn dữ liệu được ghi nhận.

- **Số của chúng tôi:**
  - **Có ≥ 1 tin tự viết: 178/595 = 29,9%** người hoạt động từ 07/10.
  - Tính cả tin bấm nút: 208/595 = 35,0%. Tính trên toàn bộ data (không cắt 07/10): 43,5% (Linh, N2).
  - Mẫu số là người hoạt động, không phải 2.089 tài khoản (đa số chưa từng đăng nhập).
- **Khác ở đâu, vì sao:**
  - **Mẫu số sai nhóm người (lý do chính của chênh 14,1% so với 29,9%).** AI chia cho 2.115 tài khoản, mà phần lớn tài khoản được tạo hàng loạt khi nhập danh sách lớp và chưa từng hoạt động (chỉ 595 người hoạt động từ 07/10). Tử số là người có chat, mẫu số gồm cả người chưa từng mở app, nên tử số và mẫu số không cùng nhóm người.
  - **Tử số và mẫu số không cùng khoảng thời gian:** tử số lấy chat từ 16/09, còn các file khác ghi từ ngày khác. Nhóm cắt chung từ 07/10.
  - **Không lọc tài khoản:** tính cả `dev` và `labcoach-k3`. Hai tài khoản `dev` có 81 và 53 tin thử hệ thống.
  - **Không tách tin bấm nút, nhưng lại kết luận "tương tác chủ động":** 526/1.656 tin (32%) là câu app tự điền khi bấm nút. 30 người (208 trừ 178) chỉ có tin bấm nút, không tự viết câu nào, mà AI vẫn gọi là chủ động. Kết luận này mâu thuẫn với chính cách AI tính.
  - **Bên nào đúng hơn:** số của nhóm (29,9%), theo tiêu chí tử số và mẫu số cùng nhóm người (người hoạt động), cùng khoảng thời gian, và đúng với nghĩa "dùng" (người học tự viết). AI chỉ ra một con số, **không nêu ngã rẽ nào**.

**Kết luận đối chiếu:** ở cả hai câu, AI chọn cách tính dễ nhất (sự kiện có sẵn, đếm mã duy nhất, chia cho toàn bộ tài khoản) mà không nói còn cách khác. Câu 1 ra số gần đúng nhờ may; câu 2 lệch hơn 2 lần. Đây là lý do nhóm viết luật bằng chữ trước rồi mới cho AI chạy.

**5 điểm soát câu trả lời của AI** (đây là các ngã rẽ AI hay bỏ qua):
1. **Có lọc tài khoản `dev`, `labcoach-k3` không?** Nếu không, số tin chat dư 73 tin.
2. **"Xem hết" dùng `video_ended` hay cộng đoạn?** Dùng `video_ended` sẽ tính cả 90 cặp tua tới cuối mà phủ < 80% (Linh, N3).
3. **Đơn vị là lượt mở, cặp người × video, hay người?** Theo lượt mở ra 23,0%, theo cặp 42,3%, theo người 35,4%: cùng câu hỏi, ba con số.
4. **Có tách tin do bấm nút không?** 526/1.656 tin (32%) là câu tự điền.
5. **Mẫu số là gì, khoảng thời gian nào?** Chia cho 2.089 tài khoản hay 595 người hoạt động, cắt từ 07/10 hay lấy cả data từ 16/09.

Tiêu chí "đúng hơn": con số trả lời được câu hỏi của sếp (người học có thật sự học không), có mẫu số nói rõ, và tử số, mẫu số cùng nhóm người, cùng khoảng thời gian. Nếu AI ra số giống nhóm mà không nêu được ngã rẽ nào, vẫn ghi là AI chỉ ra một con số, không tự bảo vệ được.

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** `dashboard/dashboard.html` (chỉ chứa số đã tổng hợp từ `work/analysis/tables/`). North Star và chỉ số canh chừng tính bằng `work/analysis/north_star.py`.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| North Star: ngày học được chuẩn bị | **173** ngày học, của 105 người (17,6%). Theo tuần: 75 (09/11), 50 (16/11), 31 (23/11) | Cặp người × ngày học có ≥ 1 video xem thật **và** ≥ 1 tin tự viết cho AI hoặc 1 ý trong sổ, cùng ngày học. Tính vào tuần đủ cả hai điều kiện | Đếm, không phải tỷ lệ. % người: /595 người hoạt động | Outcome |
| Người xem thật ≥ 1 video | **35,4%** | Phần đã phát (đoạn trùng tính 1 lần) ≥ 80% `do_dai_giay` | 209/590 người hoạt động có mở video có độ dài | Outcome |
| Dùng trợ giảng AI (tự viết) | **29,9%** | Có ≥ 1 tin không phải câu tự điền khi bấm nút. Kèm số tính cả tin bấm nút: 35,0% | 178/595 người hoạt động | Output |
| Viết trong Sổ hiểu bài | **8,5%** | Có ≥ 1 ý trong file 07. Kèm số chỉ mở sổ: 36,3% | 27/317 người hoạt động từ 17/11 | Outcome |
| Quay lại tuần sau activation | **38,3%** | Tuần 1 sau tuần activation, có video xem thật, tin tự viết hoặc ý trong sổ. Kèm: tuần 2 là 21,2% (31/146); nếu chỉ cần ≥ 2 ngày có hoạt động thì 67,6% (402/595) | 70/183 người đã activation và đủ thời gian quan sát tuần 1 | Outcome |
| Canh chừng: độ trễ AI | **2,4 s** trung vị, p90 4,7 s | `do_tre_ms` của tin trả lời. Kèm: xem thật mà tua qua câu hỏi 3/2.096 = 0,1% | 1.656 tin từ 07/10 | Canh chừng |

### B. Theo tính năng
- **Video:** người học bỏ ở **giây đầu**, không phải giữa video: 56,1% cặp người × video phát qua mốc 1%, rồi đường gần phẳng tới 40,0% ở mốc 99%. Theo ngày học, % xem thật dao động 13,5% (ngày 12) đến 43,8% (ngày 9). Ngày 1 có nhiều người mở nhất (492) nhưng chỉ 17,1% xem thật.
- **Trợ giảng AI:** tin dồn vào 4 phút đầu video của ngày học 1–4, đỉnh ngày 1 phút thứ 3 (103 tin). Từ ngày 10 trở đi gần như không còn ai hỏi.
- **Sổ hiểu bài:** phễu trên 317 người hoạt động từ 17/11: mở sổ 115 (36,3%), viết ≥ 1 ý 27 (8,5%), viết lại sau góp ý 17 (5,4%). Theo ngày: mỗi ngày 4–11 người mở, riêng 27/11 vọt lên 45.

### C. Phân nhóm người dùng
Xem `4-segments.md`: 4 nhóm theo số đếm hành vi. Pro 72 (12,1%), học đều 113 (19,0%), học một đợt 37 (6,2%), ghé qua 373 (62,7%). Pro không xem video nhiều hơn người học đều (trung vị 6 so với 5); 75% tin của nhóm học đều là câu bấm nút.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Kiểm giả thuyết 1: đúng chiều, chưa chứng minh nhân quả.** Cặp người × ngày học có tin tự viết cho AI thì **58,2%** xem thật ≥ 1 video (166/285), không có tin thì chỉ **22,3%** (402/1.805). So **trong cùng 149 người** có cả hai loại ngày: 63,6% so với 32,5%. | Hỏi AI giữ người học ở lại với video. Nhưng chiều ngược lại cũng có thể: người đang xem kỹ mới có câu để hỏi. So trong cùng người đã loại bớt khác biệt "người chăm hay không", nhưng chưa loại được ngày nào người đó có hứng. | Không kết luận "AI làm người học xem nhiều hơn". Cần thử nghiệm: bật lời hỏi ngược của Ducky/Naveen sớm hơn trong video cho một nửa lớp, so tỷ lệ xem thật. |
| 2 | **Vấn đề của video là mở rồi không xem, không phải xem dở.** 40,5% cặp người × video không phát giây nào (2.005/4.950), chỉ 17,2% xem dở (849). Ai đã qua mốc 1% thì 71% xem tới mốc 99% (1.979/2.777). | Người học mở video để xem bài gồm gì, hoặc mở trong giờ lớp theo yêu cầu (phiên dồn vào thứ Hai 9h, Chặng 1), rồi chuyển đi. | Kiểm giả thuyết 3: các cặp "không phát giây nào" có dồn vào khung giờ lớp không. Nếu có, đo "chuẩn bị trước lớp" phải tách khỏi "mở trong lớp". |
| 3 | **Sổ hiểu bài có người ghé, ít người viết.** 115/317 người mở sổ nhưng chỉ 27 viết ≥ 1 ý; 88 người mở rồi đi. Ngày 27/11 riêng có 45 người mở, gấp 4 lần ngày thường. | Bước đầu tiên (tự viết lại một ý) khó hơn mở tab nhiều. Đỉnh 27/11 nhiều khả năng do lớp được giao dùng sổ, không phải thói quen tự phát. | Kiểm 27/11: những người mở hôm đó thuộc nhóm lớp nào, có quay lại sổ sau đó không. Thử gợi ý câu mở đầu để giảm rào cản viết ý đầu tiên. |

Giả thuyết ở Bước 1 được kiểm: **GT1 đúng chiều nhưng chưa chứng minh nhân quả** (insight 1). **GT2** (dùng sổ thì quay lại nhiều hơn): chưa đủ data, mới có 27 người viết và 2 tuần sau ra mắt; cohort tuần 16/11 chỉ có 37 người và mới đo được tuần 1, quá ít để tách theo có hay không dùng sổ. **GT3** (học trong giờ lớp): có dấu hiệu từ Chặng 1, cần kiểm như insight 2.
