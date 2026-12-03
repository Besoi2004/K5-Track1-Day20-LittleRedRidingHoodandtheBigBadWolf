# Chặng 1 · Hiểu sản phẩm

## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| Đăng nhập, vào **Lớp học AI** | `02_app_sessions`: `logged_in`, `session_started`, `view_opened` (`man_hinh = classroom`) | `ma_hv`, `thoi_diem_vn`, `thiet_bi`, `man_hinh` | **Nói được:** vào app lúc nào, bằng thiết bị gì, mở màn nào. **Không nói được:** ở lại bao lâu (không có sự kiện kết thúc phiên). Để tab mở cả tuần vẫn chỉ là 1 `session_started`. File chỉ ghi từ 25/09, và 85/299 người có chat nhưng không có `session_started` nào, nên "không có phiên" chưa chắc là "không dùng". |
| Mở video, xem ít nhất 3 phút | `04_video_events`: `video_opened`, sau đó nhiều dòng `video_segments_flushed` | `video`, `ngay_hoc`, `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_chuyen_tab`, `toc_do_phat` | **Nói được:** những đoạn giây nào đã thật sự phát, phát ở tốc độ nào, có chuyển tab không. **Không nói được:** người học có đang nhìn màn hình không. Video vẫn phát khi đi pha cà phê, chỉ dừng ghi khi tab bị ẩn. |
| Tua, rồi xem tới cuối | `04_video_events`: `video_seeked`, `video_ended` | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | **Dấu vết có thể nói sai:** `video_ended` chỉ báo trình phát chạy tới giây cuối. Tua thẳng tới cuối cũng sinh ra `video_ended` mà không xem gì: 80/2.264 dòng `video_ended` có một lần tua tới ≥ 90% độ dài video trong 3 sự kiện ngay trước đó. Vì vậy "xem hết" phải tính bằng cách cộng `cac_doan_da_xem`, không đếm `video_ended` (xem ngã rẽ N3). |
| Trả lời câu hỏi bật lên giữa video | **Không có dòng riêng.** Chỉ thấy gián tiếp: `tua_qua_cau_hoi = 1` khi tua vượt qua câu hỏi, `dang_lam_bai` trong file 05 khi hỏi AI lúc đang làm câu hỏi | `tua_qua_cau_hoi`, `dang_lam_bai` | **Không nói được:** người học đã trả lời câu hỏi chưa, đúng hay sai. Đây là **sự kiện còn thiếu** quan trọng nhất, vì trả lời đúng là dấu vết gần nhất với "hiểu bài". |
| Hỏi Snoop một câu | `05_tutor_chat`: `kenh = video_question`, `kieu = question` | `ma_tin`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `agent_tra_loi`, `vi_tri_trong_video_giay`, `do_tre_ms` | **Nói được:** người học hỏi gì, ở giây nào của bài, AI trả lời gì, mất bao lâu. **Không nói được:** câu trả lời có giúp người học hiểu không. Không có nút đánh giá hay sự kiện "đã đọc". Cột `video` ghi tên bản lời giảng, không nối thẳng được với file 04, phải nối theo `ngay_hoc`. |
| Trả lời bạn học AI (Ducky, Naveen…) | `06_ai_classmate_messages` (lời AI hiện ra), và `05_tutor_chat` với `kieu = reply`, `dang_tra_loi_loi_ai_ma` | `agent`, `loi_ai_ma`, `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi` | **Nói được:** AI đã nói gì với ai, người học có đáp lại không. **Có thể nói sai:** một lời AI hiện lại mỗi lần xem lại đoạn đó, nên đếm dòng file 06 sẽ thổi phồng số lần AI "lên tiếng". |
| Bôi đen câu trên slide và bấm hỏi | `05_tutor_chat`: câu tự điền dạng "giải thích giúp mình đoạn này…" | `cau_hoc_vien_viet` | **Có thể nói sai:** câu này do app tự điền khi bấm nút, nhưng nằm cùng cột với câu người học tự gõ và không có cột nào đánh dấu. 539/2.213 tin (24%) bắt đầu bằng hai câu tự điền. Đếm thẳng sẽ thổi phồng số câu "người học hỏi AI". |
| Mở **Sổ hiểu bài**, viết một ý, nhờ Snoop nhận xét | `08_notebook_events`: `so_hieu_bai_opened`, `so_hieu_bai_reviewed`, `so_hieu_bai_closed`; `07_notebook_entries` | `so_y_da_viet`, `lan_nho_nhan_xet`, `so_giay`, `hoc_vien_viet`, `snoop_nhan_xet`, `so_lan_nho_nhan_xet` | **Nói được:** có mở sổ không, viết ý nào, nhờ nhận xét mấy lần, Snoop chê khen gì. **Không nói được:** các bản nháp trước đó. File 07 chỉ giữ bản cuối, nên không thấy được người học có sửa theo nhận xét hay không, chỉ thấy số lần nhờ. |

**Câu hỏi Snoop và câu trả lời** (ảnh chụp): ![](./img/snoop-1.png)

Câu trả lời đó có giúp bạn hiểu không, vì sao: **Có.** Tấn hỏi "@Snoop llm là gì" ở Ngày 1 · AI & LLM Foundation. Snoop không chỉ định nghĩa LLM mà còn chỉ ra hai chỗ dễ nhầm (LLM khác toàn bộ AI tạo sinh, và khác giao diện chatbot), rồi gắn mốc bài giảng (Phần 1 · 02:45, 03:05, 03:12) để bấm nghe lại đúng đoạn. Hiểu được vì câu trả lời bám vào chính bài đang học, không phải định nghĩa chung chung. Nhưng log chỉ ghi được là Snoop **đã trả lời**. "Tấn đã hiểu" không để lại dòng nào.

**Phát hiện thêm khi dùng thử:**
- Gõ `@Snoop` hay gõ thẳng câu hỏi đều được ghi là `kieu = question`, `agent_duoc_goi = Trợ giảng Snoop` (1.900/1.902 tin `question`). `kieu = mention` (88 tin) chỉ dùng khi gọi 4 bạn học AI. Ban đầu nhóm đoán `@Snoop` sẽ thành `mention`; kiểm lại data thì không phải.
- Nút mốc bài giảng trong câu trả lời của Snoop (▷ Phần 1 · 02:45) nhiều khả năng chỉ sinh `video_seeked` trong file 04, không có cột nào cho biết lần tua đó là do bấm từ câu trả lời của AI. Không đo được "câu trả lời của AI có khiến người học xem lại bài không".
- App có những thứ data không có: chuỗi ngày học (biểu tượng ngọn lửa), "Đã khôi phục phiên học", bộ đếm Sổ hiểu bài 0/3. Đúng như ghi chú trong mô tả data, bản xuất 30/11 cũ hơn app.

## Core Action Card (Bước 2)

**Core job của người học:** nắm được ý chính của bài **trước** buổi lớp, để vào lớp theo kịp, hỏi được câu đúng chỗ và làm được bài tập.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | Người học · học trước nội dung của ngày học sắp tới · bằng video, AI và sổ · **xong** khi đã xem phần lớn video của ngày học đó **và** có ít nhất một bằng chứng tự xử lý nội dung (hỏi AI một câu tự gõ, hoặc viết một ý trong sổ) **trước** buổi lớp của ngày đó | Một ngày học được "chuẩn bị xong": đủ thời lượng xem thật cộng một dấu vết tự diễn đạt, xảy ra trước đợt truy cập dồn của buổi lớp | "Vào app" hay "mở video" chỉ cho biết người học đã tới cửa. Người mở rồi bỏ đi vẫn sinh ra `session_started` và `video_opened` mà không học được gì. |
| Xem video | Người học · xem một video bài giảng · **xong** khi phần video thật sự đã phát (cộng `cac_doan_da_xem`, đoạn xem lại chỉ tính một lần) đạt ngưỡng, ví dụ ≥ 80% `do_dai_giay` | Một cặp người × video đạt ngưỡng xem thật | `video_opened` không cho biết xem bao nhiêu. `video_ended` có thể sinh ra chỉ bằng một lần tua tới cuối. |
| Trợ giảng AI | Người học · **tự viết** một câu hỏi hoặc câu trả lời có nội dung về bài · gửi Snoop hoặc bạn học AI · **xong** khi người học có phản hồi tiếp theo cho thấy đã dùng câu trả lời: hỏi sâu hơn, tự giải thích lại, hoặc trả lời đúng câu hỏi ngược của Ducky/Naveen | Một chuỗi hỏi đáp có ít nhất một lượt người học tự viết, đào sâu hoặc nêu ý riêng (nhãn ở Chặng 3) | "AI đã trả lời" là output của sản phẩm, không phải của người học. Tin tự điền khi bấm nút (24% số tin) và tin kiểu "ok", "hi" không cho thấy người học đã nghĩ gì. |
| Sổ hiểu bài | Người học · viết lại một ý chính bằng lời mình · nhờ Snoop nhận xét · **xong** khi bản viết được Snoop xác nhận phần đúng, và người học viết lại sau khi bị góp ý (`so_lan_nho_nhan_xet ≥ 2`) hoặc ôn lại đúng | Một ý chính có bản tự viết được nhận xét, và (mạnh hơn) có câu trả lời ôn tập | Mở tab sổ (`so_hieu_bai_opened`) mà `so_y_da_viet = 0` chỉ là ghé xem. Giá trị nằm ở việc tự diễn đạt lại, vì đó là dấu vết gần nhất với "hiểu" mà data có. |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (chuẩn bị xong một ngày học) thường xảy ra **theo đợt, dồn vào vài ngày quanh buổi lớp, khoảng 2–3 ngày mở một ngày học mới**, vì Preclass là công cụ học trước theo lịch khoá học, không phải thói quen hằng ngày. Vì vậy nhịp đo hợp là **theo tuần, hoặc theo từng ngày học của khoá (người học có chuẩn bị ngày học N trước buổi lớp không)**, không phải **DAU hay số phiên mỗi ngày**.

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv`** (chưa lọc tài khoản test; Linh sẽ tính lại sau N1):

- **Dồn vào đầu tuần, buổi sáng.** 1.939 lần `session_started` của 583 người: thứ Hai 440, thứ Ba 382, cuối tuần chỉ 163 (thứ Bảy) và 112 (Chủ nhật). Theo giờ, đỉnh lớn nhất là **9h sáng (380 phiên)** và 14h (198). Từ 05/11, thứ Hai 8–10h có 227 phiên, thứ Ba 14–16h có 134. Hai khung này nhiều khả năng là giờ lên lớp: người học mở app **trong** buổi lớp, không chỉ trước buổi.
- **Ngày mới mở đều theo lịch khoá.** Với khoá tháng 11, ngày học mới được mở lần đầu cách nhau khoảng 2–4 ngày: ngày 1 từ 02/11, ngày 2 từ 06/11, ngày 3 từ 09/11, ngày 6 từ 12/11, ngày 8 từ 15/11, ngày 11 từ 18/11, ngày 14–15 từ 25/11. Các ngày học mới có trung vị chỉ **1–3 ngày** từ lần mở đầu tiên đến lúc người học xem: nội dung được xem ngay quanh đợt học bài đó.
- **Đa số không quay lại đều.** Trung vị chỉ **1 ngày có phiên mỗi người**, 75% người có ≤ 3 ngày. Nếu đo DAU, Preclass trông như "chết", trong khi người học vẫn có thể đang chuẩn bị đúng các ngày học cần thiết.
- **Có hai khoá chồng lên nhau.** Ngày học 4, 5, 7, 9, 10, 26, 27 có lượt mở từ tháng 10, ngày 1–3, 6, 8, 11–15 chỉ từ tháng 11. Khớp với hai đợt tạo tài khoản hàng loạt (10/09 và 05/11). Nhịp phải đo **theo từng khoá** (`khoa`), gộp chung sẽ làm lệch.

Kết luận so với dự đoán: nhịp thật khớp với dự đoán "theo đợt, theo lịch lớp". Điểm bất ngờ là **lượng dùng lớn nhất rơi vào chính giờ học** (thứ Hai 9h), không phải buổi tối trước đó. Preclass đang được dùng như công cụ **trong lớp** nhiều hơn là **trước lớp**, và chính điều đó cần kiểm ở Chặng 2.
