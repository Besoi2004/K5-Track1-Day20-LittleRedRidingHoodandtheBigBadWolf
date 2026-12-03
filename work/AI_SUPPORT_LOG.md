# AI Support Log

| Chặng | Dùng AI để làm gì (công cụ, model) | AI sai, hời hợt hoặc bỏ sót ở đâu | Chúng tôi tự sửa hay tự quyết lại điều gì |
|---|---|---|---|
| Chặng 1 (Tấn) | Claude Code (Claude Opus 5.5): soạn bản đồ dấu vết, Core Action Card, tính nhịp từ file 02, 04 | Đoán gõ `@Snoop` sẽ được ghi là `kieu = mention`. Kiểm data: 1.900/1.902 tin `question` gửi Snoop, `mention` chỉ dùng cho 4 bạn học AI | Sửa lại trong `1-product.md`. Kiểm số trước khi ghi: tua tới cuối sinh ra `video_ended` có thật (80/2.264 dòng) |
| Chặng 2 (Tấn) | Claude Code: soạn bộ metric, N4, tự tính lại số xem hết để soát số của Linh | Bộ metric ban đầu dùng mốc 16/09 và 06/10, lệch với mốc 07/10 của Linh, khiến mẫu số các metric không cùng khoảng thời gian | Thống nhất mốc 07/10 cho mọi metric. Hai người tính "xem hết" độc lập, ra cùng 2.096/4.950 cặp |
| Chặng 2 · Đối chiếu AI (Tấn) | _(điền tên công cụ)_, hỏi nguyên văn hai câu của đề | Câu 1: dùng `video_ended` (tính dư cặp tua tới cuối, tính thiếu cặp xem ≥ 80% không có `ended`), không lọc tài khoản, gọi cặp người × video là "lượt mở". Câu 2: chia cho 2.115 tài khoản (gồm người chưa từng hoạt động), không tách tin bấm nút nhưng vẫn kết luận "chủ động" | Giữ số của nhóm: 35,4% và 29,9%. Ghi chi tiết trong `2-metrics-dashboard.md` |
| Chặng 3 (Linh) | Claude Code: gắn thử 30 tin, lấy mẫu 300 tin, dựng trang gắn nhãn, nhắc đọc lại luật phân xử | Bước gắn tay đề yêu cầu không dùng AI, nhưng lúc đầu đã để AI gắn thử và push (commit 5087069) | Bỏ nhãn AI, Linh tự gắn lại 30 tin; sau khi được nhắc đọc lại luật 1 thì tự sửa nhãn |
