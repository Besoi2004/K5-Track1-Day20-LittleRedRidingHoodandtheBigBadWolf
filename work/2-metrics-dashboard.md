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
Nhóm chọn **định nghĩa cohort ở trên cho dashboard**, vì "có hoạt động" vẫn tính cả mở video rồi bỏ, không gắn với core action. Số của Linh dùng để cho thấy con số đổi bao nhiêu khi nới lỏng định nghĩa. _(Linh cần tính số theo định nghĩa cohort để so.)_

**North Star:** số ngày học được chuẩn bị mỗi tuần · **Chỉ báo sớm:** tỷ lệ activation trong 7 ngày · **Chỉ số canh chừng:** % xem thật có tua qua câu hỏi, và độ trễ AI (trung vị, p90)

## Ba giả thuyết
1. **Người học tự viết ít nhất một tin cho AI trong một ngày học thì xem thật video của ngày học đó nhiều hơn** người chỉ xem, vì hỏi AI là dấu hiệu đang tập trung vào bài. Kiểm: so % video xem thật (metric 4) giữa cặp người × ngày học có và không có tin tự viết. Cẩn thận: có thể chỉ vì người chăm thì làm cả hai (tương quan, không phải nhân quả).
2. **Người học dùng Sổ hiểu bài thì quay lại tuần sau nhiều hơn** người chỉ xem video, vì tự viết lại ý giúp nhớ bài và có thẻ nhắc ôn kéo họ quay lại. Kiểm: retention tuần sau 17/11, tách nhóm có và không có dòng trong file 07, cùng khoá và cùng tuần activation.
3. **Phần lớn việc học trên Preclass diễn ra trong giờ lớp chứ không phải trước buổi lớp**, vì lượng phiên dồn vào thứ Hai 8–10h và thứ Ba 14–16h (Chặng 1). Nếu đúng, Preclass đang không làm đúng việc "học trước". Kiểm: với mỗi ngày học, % lượt xem thật rơi vào các khung giờ đỉnh so với ngoài khung giờ đỉnh. Hạn chế: data không có lịch lớp, nên khung giờ lớp chỉ là suy luận từ hành vi.

## Lọc tài khoản (Bước 2)
Lọc những nhóm nào, dựa vào cột hay hành vi nào, bao nhiêu tài khoản, các số chính đổi bao nhiêu:

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | | | | | |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | | | | | |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | | | | | |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | | | | | |
| N5 | Thế nào là quay lại | | | | | |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp … / 10. Những trường hợp lệch và vì sao:

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
- Số của chúng tôi:
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI:
- Số của chúng tôi:
- Khác ở đâu, vì sao:

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
