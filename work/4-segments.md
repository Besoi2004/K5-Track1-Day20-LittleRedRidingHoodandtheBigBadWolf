# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Tính bằng `work/analysis/segments.py` (dùng lại luật "xem thật" và "tin tự viết" của Chặng 2). Bảng: `work/analysis/tables/nhom.csv`, `pro_users.csv`. Tất cả trên **595 người hoạt động** (đã bỏ `dev`, `labcoach-k3`; có hành động của chính người học từ 07/10 đến 30/11).

## Định nghĩa nhóm

Ba trục, đều là **số đếm hành vi** (không dùng nhãn): **độ đều đặn** (số ngày có hành động ở file 02, 04, 05, 07, 08), **mức học** (số video xem thật, ≥ 80% độ dài, đoạn trùng tính một lần), **mức chủ động** (số tin tự viết cho AI, bỏ câu tự điền khi bấm nút; số ý trong Sổ hiểu bài). Xét theo thứ tự, mỗi người vào một nhóm:

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| 1. Học chủ động (pro) | ≥ 3 ngày hoạt động **và** (≥ 5 tin tự viết **hoặc** ≥ 1 ý trong sổ) | 72 | 12,1% |
| 2a. Học đều | ≥ 3 ngày hoạt động **và** ≥ 1 video xem thật, không vào nhóm 1 | 113 | 19,0% |
| 2b. Học một đợt | ≥ 1 video xem thật nhưng < 3 ngày hoạt động | 37 | 6,2% |
| 3. Ghé qua | Còn lại: không xem thật video nào và không đủ điều kiện nhóm 1 | 373 | 62,7% |

Ngưỡng 3 ngày: trung vị mỗi người chỉ có 1–2 ngày hoạt động (Chặng 1), nên ≥ 3 ngày đã là quay lại qua ít nhất hai đợt học. Ngưỡng 5 tin tự viết: trung vị nhóm học đều là 0 tin, nên 5 tin là chủ động rõ.

Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ: cách kiểm và kết quả. Cả 72 người đã qua bộ lọc N1 (không có `dev`, `labcoach-k3`). Theo `nhom_lop`: 71 người `AI20K Level 3-4`, 1 người `3B`, đều là nhóm lớp thật. Khi đọc log, HV2F457E có nhiều tin dò hệ thống và đưa thông tin cá nhân (T01329, T01381), giống kiểu thử app. Nhóm vẫn giữ vì tài khoản thuộc lớp học thật và có học thật (4 video xem thật, hỏi bài ở 6 ngày học), nhưng đây là ví dụ cho thấy **đếm tin không lọc được kiểu dùng thử**.

## So sánh ba tính năng giữa các nhóm

Số là trung vị mỗi người, trừ cột có %. Ô in nghiêng là chỉ số **dùng để chia nhóm**, nên không dùng để kết luận nhóm đó "hơn" (vòng lặp).

| Nhóm | Video: mở / xem thật (trung vị), % có xem thật | Trợ giảng AI: % có tin tự viết, % có trả lời bạn học AI, % tin của nhóm là câu bấm nút | Sổ hiểu bài: % có viết ≥ 1 ý |
|---|---|---|---|
| 1. Pro (72) | 14 / 6, 81,9% | _95,8%_, 45,8%, 22,6% | _26,4%_ |
| 2a. Học đều (113) | 12 / 5, _100%_ | 37,2%, 7,1%, **75,0%** | 0% |
| 2b. Học một đợt (37) | 6 / 2, _100%_ | 37,8%, 2,7%, 14,9% | 5,4% |
| 3. Ghé qua (373) | 2 / 0, _0%_ | 14,2%, 2,4%, 8,7% | 1,6% |

Đọc bảng (chỉ những so sánh không dính vào định nghĩa nhóm):
- **Pro không xem video nhiều hơn người học đều:** trung vị 6 so với 5 video xem thật, và 18% pro không xem thật video nào. Điều làm pro khác là **nói chuyện với AI**, không phải học video nhiều hơn.
- **Người học đều hỏi AI chủ yếu bằng nút:** 75% tin của nhóm 2a là câu tự điền. Họ có dùng AI, nhưng không tự đặt câu hỏi.
- **Trả lời bạn học AI** gần như chỉ có ở pro: 45,8% so với 2–7% ở các nhóm khác.

## Chân dung 4 pro user (mỗi người đọc 2)

Chọn 4 người khác kiểu nhau trong 72 pro (`pro_users.csv`): HV2F457E (tự viết nhiều tin nhất), HVFE6ABE (dùng đủ ba tính năng nhiều nhất), HV2CCF09 (trả lời bạn học AI nhiều nhất), HVE1F2C5 (12 ngày hoạt động, trả lời bạn học AI 12 lần). Nhãn A từng tin của cả 4 người: `work/3-labeling/pro-labels.csv` (172 tin, chỉ mã tin và nhãn). Nhãn do Claude Code gắn theo bộ nhãn A (cho phép theo đề, "tay hoặc model"), Linh đã soát nhãn của 2 người phần Linh. Cột `nhan_B` chỉ có cho 2 người phần Linh.

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2F457E | 15 ngày hoạt động, chat ở 6 ngày từ 10/11 đến 28/11. Dồn vào một đêm thứ Sáu 13/11 (22h–0h40, 22 tin) và sáng thứ Bảy. | Định nghĩa cơ bản ngày 1 (AI, LLM, MCP), hỏi **lặp nguyên câu** nhiều lần (T01382, T01383, T01384; T01385, T01389, T01391). Nhiều tin đòi gửi file, email, gọi điện, hỏi khoá API (T01326, T01336, T01381). | 49 tin: `coc_loc` 7, `ngoai_bai` 14, `bam_nut` 1, `tu_hoi` 23, `hoi_sau` 2, `neu_y_rieng` 2 | **Chỉ nhắn nhiều.** 21/49 tin (43%) là cọc lốc hoặc ngoài bài; chỉ 4 tin đào sâu hay nêu ý (8%), và 2 tin nêu ý là khi **trả lời Naveen** (T00995, T00997). | Để hiểu, nhưng ở mức tra định nghĩa, hỏi lại cùng câu thay vì hỏi tiếp. | T00987 tốt (ví dụ đời sống dễ hiểu). T00991 **sai ý**: hỏi "MCP là gì" lúc đang làm bài, AI trả lời "bạn chọn B là đúng", người học phải hỏi lại (T00992). T00992 đúng. T01336 tốt (từ chối gửi email nhưng vẫn tóm tắt). T01337 **gắn nhầm "ngoài bài giảng"** cho MCP, vốn có trong khoá (ngày 3). | Tấn |
| HVFE6ABE | 15 ngày hoạt động, chat ở 11 ngày từ 10/11 đến 24/11. Học sáng sớm (5–8h) và tối khuya (22–23h), gần như ngày nào cũng mở ngày học mới. | Đi theo bài, từ ngày 1 đến 11. Bấm nút "Vì sao mình chọn sai" sau gần mọi câu sai. Tự hỏi vì sao, so sánh, tự đặt ví dụ (T01491 so tiền tin nhắn với tiền token; T01681 ví Agent Card như thẻ sinh viên). Viết 19 ý trong sổ. | 51 tin: `bam_nut` 31 (3 câu nghi chép slide), `dap_ngan` 1, `tu_hoi` 8, `hoi_sau` 5, `neu_y_rieng` 6 | **Sâu thật.** 11/51 tin (22%) đào sâu hay nêu ý có lý do, gấp gần 3 lần HV2F457E. 3 tin nêu ý là khi **trả lời Ducky và Cụt** (T00902, T00903, T00972). | Để hiểu: sau đáp án sai thì hỏi tiếp cơ chế (T01707), tự đưa ví dụ của mình (T00904). | T00903 tốt ("gần đúng, nhưng mới nói được một phần": gợi ý thay vì cho đáp án). T01491 tốt, trả lời đúng điều được hỏi. T00834 **từ chối nhầm**: xin ví dụ chi phí chìm, AI nói "chưa có căn cứ". T00972 **lạc đề**: người học nêu ý hay, AI đáp bằng câu chào đầu video. T01707 **sai ý**: hỏi "confusion matrix tính thế nào", AI nhắc lại đáp án câu kiểm tra. | Tấn |
| HV2CCF09 | 5 ngày hoạt động, chat từ 11/11 đến 15/11; khung xem nhiều 9–10h và 22–23h. Xem thật 21/24 video đã mở. | Chủ yếu trả lời chuỗi câu hỏi ngược của bạn học AI, ở ngày 3, 5, 8. Không viết ý nào trong sổ. | 38 tin: `dap_ngan` 22, `neu_y_rieng` 12, `tu_hoi` 3, `hoi_sau` 1 | **Sâu một phần.** 13/38 tin (34%) đào sâu hay nêu ý (T00994, T01441), còn lại nhiều lượt trả lời vài chữ. | Để hiểu. Chuỗi hỏi dồn có lúc hụt (T01420). | T00979 tốt. T00983 tốt, gỡ đúng chỗ nhầm. T01005 tốt, chỉ phần đúng và thiếu. T01011 tốt, sửa hiểu nhầm. T01420 tốt, giải thích khi người học nói không biết. | Linh |
| HVE1F2C5 | 12 ngày hoạt động, chat từ 10/11 đến 19/11; khung xem nhiều 11–12h và 17h. Xem thật 15/21 video, tua 64 lần. | Thử viết lại prompt, xin ví dụ, nói "chưa hiểu", ở ngày 3, 4, 5. Không viết ý nào trong sổ. | 34 tin: `dap_ngan` 9, `hoi_sau` 8, `tu_hoi` 8, `neu_y_rieng` 6, `bam_nut` 3 | **Sâu thật.** 14/34 tin (41%), cao nhất trong 4 người; có phản biện AI (T00847, T00898). | Để hiểu. | T00847 tốt. T00885 tạm, chỉ lấy ví dụ trên slide. T00976 kém, đáp bài chưa nói tới và không đưa ví dụ. T01725 kém, xin ví dụ mà AI mở đầu bằng chấm quiz. T01728 kém, lặp lỗi đó. | Linh |

## So với số đông

- **Pro nói chuyện với bạn học AI, số đông thì không:** 45,8% pro có trả lời bạn học AI, nhóm học đều 7,1%, ghé qua 2,4%. Ở cả 4 pro đã đọc, **19/26 tin nêu ý có lý do (73%)** là khi trả lời Ducky, Naveen, Cụt (T00995 của HV2F457E, T00902 của HVFE6ABE, T00994 của HV2CCF09), dù tin trả lời chỉ chiếm 48/172 tin (28%) của bốn người. Pattern này thấy ở cả 4 người, rõ nhất ở HV2CCF09 (12/12 tin nêu ý là trả lời). Trong mẫu 300 tin của cả lớp, chỉ 43/300 (14,3%) tin là `hoi_sau` hoặc `neu_y_rieng`.
- **Số đông hỏi AI bằng nút:** nhóm học đều có 75% tin là câu tự điền. Họ có thắc mắc, nhưng dừng ở mức "giải thích giúp đoạn này".
- **Điều dạy được qua thiết kế:** bạn học AI hỏi ngược là chỗ người học tự nêu ý. Nếu số đông chỉ bấm nút, có thể để bạn học AI hỏi ngược ngay sau khi họ bấm nút, thay vì chờ mốc video.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1. **"Pro" theo số đếm chưa chắc là học sâu: hai người cùng nhắn khoảng 50 tin, một người sâu gấp 3 lần người kia.** HVFE6ABE có 22% tin đào sâu hoặc nêu ý (T01491, T01681), HV2F457E chỉ 8%, còn 43% tin là cọc lốc hoặc ngoài bài, hỏi lặp nguyên câu (T01382, T01383, T01384) và dò hệ thống (T01381). Nếu chỉ đếm tin tự viết, HV2F457E còn đứng trên HVFE6ABE (48 so với 23 tin). Muốn đo độ sâu phải dùng nhãn A, không dùng số tin.
2. **Trợ giảng trả lời sai ý khi người học hỏi lúc đang làm bài.** Ở **3 trong 4 người**, khi `dang_lam_bai = da_lam`, câu hỏi tự do bị AI hiểu thành câu hỏi về đáp án: "MCP là gì" được đáp "bạn chọn B là đúng" (T00991, HV2F457E), "confusion matrix tính thế nào" được đáp bằng đáp án câu kiểm tra (T01707, HVFE6ABE), "cho ví dụ cụ thể về lọc kết quả công cụ" được đáp "Bạn chọn A là đúng rồi" (T01725, HVE1F2C5, lặp lại ở T01728). Thêm lỗi gắn nhầm "ngoài bài giảng" cho nội dung có trong khoá (T01337) và từ chối nhầm (T00834). Đây là lỗi **sản phẩm**, không phải lỗi người học.

**Đề xuất cho sản phẩm:** đầu tư AI theo hướng **hỏi ngược**, không chỉ trả lời thêm. Ở 4 pro đã đọc, 19/26 tin nêu ý có lý do là trả lời bạn học AI (T00995, T00902, T00994), dù loại tin này chỉ chiếm 28% tin của họ. Thử A/B: sau mỗi lần người học bấm nút "giải thích đoạn này", để Ducky hoặc Naveen hỏi ngược một câu. Đo bằng tỷ lệ tin `hoi_sau` + `neu_y_rieng` (nhãn A) và tỷ lệ xem thật video. Song song, sửa lỗi ngữ cảnh ở insight 2 (khi đang làm bài, trả lời đúng câu được hỏi).

**Sự kiện còn thiếu:** **kết quả câu hỏi giữa video** (người học trả lời câu nào, đúng hay sai, lần thứ mấy). Hiện log chỉ thấy gián tiếp qua nút "Vì sao mình chọn sai câu này?". Đây là dấu vết gần nhất với "hiểu bài", và là thứ duy nhất cho biết hỏi AI có giúp trả lời đúng câu sau không.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ.** Preclass đang giúp một nhóm nhỏ chuẩn bị bài thật, còn phần lớn người học mở rồi bỏ; trợ giảng AI đáng đầu tư tiếp **có điều kiện**: theo hướng hỏi ngược và sau khi sửa lỗi trả lời sai ý, vì log hiện chưa đo được người học có hiểu bài hơn hay không.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **17,6%** người học có ít nhất một ngày học được chuẩn bị (105 người) | North Star: cặp người × ngày học có ≥ 1 video xem thật (≥ 80% độ dài, đoạn trùng tính một lần) **và** ≥ 1 tin tự viết cho AI hoặc 1 ý trong sổ, cùng ngày học | 595 người hoạt động từ 07/10 |
| **35,4%** người mở video xem thật ít nhất một video (209 người); 40,5% cặp người × video không phát giây nào | Phần đã phát ≥ 80% độ dài, đoạn trùng tính một lần (không dùng `video_ended`) | 590 người hoạt động có mở video có độ dài; 4.950 cặp người × video |
| **14,3%** tin gửi AI là đào sâu hoặc nêu ý riêng (43 tin); 32% là câu tự điền khi bấm nút | Nhãn A `hoi_sau` + `neu_y_rieng`, model (Claude Sonnet 5.5, prompt v2) gắn; model khớp nhãn tay 26/30 | Mẫu ngẫu nhiên 300 tin từ 07/10, đã lọc tài khoản |

**Một đề xuất cho đội sản phẩm:** chạy A/B "bạn học AI hỏi ngược ngay sau khi người học bấm nút giải thích", đo tỷ lệ tin đào sâu/nêu ý và tỷ lệ xem thật. Ở 4 pro đã đọc, 19/26 tin nêu ý có lý do (73%) là trả lời bạn học AI, dù loại tin này chỉ chiếm 28% tin của họ.

**Một điều tracking còn thiếu:** kết quả trả lời câu hỏi giữa video (đúng hay sai, lần thứ mấy), cùng lịch buổi lớp. Không có hai thứ này, không phân biệt được "học trước lớp" với "mở trong giờ lớp", và không đo được người học có hiểu bài hơn sau khi hỏi AI.
