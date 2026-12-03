# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách lấy 50 tin (đã lọc gì, chọn ngẫu nhiên thế nào): lấy `05_tutor_chat.csv`, bỏ tài khoản `dev` và `labcoach-k3` (danh sách `work/clean_learner_ids.csv`, còn 2.079 tin), lấy ngẫu nhiên 50 tin bằng `pandas.sample(50, random_state=50)`. Không cắt theo ngày, để thấy đủ các kiểu nhu cầu từ đầu khoá. Tấn đọc cả 50 tin (có Claude Code hỗ trợ gom nhóm), ghi các kiểu nhu cầu, rồi gộp thành 5 nhãn.

**Bộ B đo nội dung, không lặp bộ A.** Bộ A đã đo mức chủ động (chào hỏi, bấm nút, đào sâu…). Bộ B chỉ hỏi: tin này **cần AI giúp việc gì**. Hai bộ gắn độc lập: một tin `bam_nut` ở bộ A vẫn có nhu cầu ở bộ B, ví dụ câu tự điền "giải thích giúp mình đoạn này…" là `giai_thich_doan`.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `khai_niem` | Hỏi **một thuật ngữ hay khái niệm là gì**, dùng để làm gì, không kèm so sánh hay tình huống. | T02201 ("sli là gì") | T01166 ("prd là gì") | Với `co_che_so_sanh`: "X là gì" là `khai_niem`; "X khác Y ở đâu", "X chạy thế nào", "nếu… thì sao" là `co_che_so_sanh`. Với `giai_thich_doan`: có **gọi tên** khái niệm thì là `khai_niem`, chỉ nói "phần này", "đoạn này" thì là `giai_thich_doan`. |
| `co_che_so_sanh` | Hỏi **cách hoạt động, so sánh, khi nào dùng, hoặc một tình huống "nếu… thì"** của khái niệm. Người học đã biết khái niệm, muốn hiểu sâu hơn. | T00629 (top-k, top-p khác temperature ở chỗ nào) | T02084 (dạng tiến trình và compose khác gì nhau) | Với `khai_niem`: xem trên. Với `lam_bai`: nếu đang trả lời câu hỏi của AI và tự nêu cơ chế thì là `lam_bai`. |
| `giai_thich_doan` | Xin AI **giải thích lại, tóm tắt, cho ví dụ** về phần bài đang học, không gọi tên một khái niệm cụ thể. Gồm cả câu tự điền "giải thích giúp mình đoạn này trong bài giảng". | T00702 ("tóm tắt phần này") | T01358 ("chuwa hieu") | Với `khai_niem`: xem trên. Câu tự điền có chép tên khái niệm trong ngoặc vẫn là `giai_thich_doan`, vì người học chọn một **đoạn bài**, không tự hỏi khái niệm. |
| `lam_bai` | Tin gắn với **câu hỏi kiểm tra hay câu hỏi của bạn học AI**: nêu đáp án, đưa câu trả lời của mình, hỏi vì sao sai, đồng ý hay phản bác lời AI. | T01354 ("Vì sao mình chọn sai câu này?") | T01097 (trả lời Ducky: agent sẽ báo không tìm được vé) | Với `giai_thich_doan`: "chưa hiểu" khi đang làm câu hỏi (`dang_lam_bai` có giá trị) vẫn là `giai_thich_doan` nếu không nêu đáp án nào. Chỉ là `lam_bai` khi tin có **đáp án hoặc ý trả lời**. |
| `lop_hoc` | Hỏi về **khoá học, lớp, lịch, lab, hạn nộp, tài khoản**: việc học được tổ chức thế nào, không phải nội dung kiến thức. | T00829 ("lab thực hành cái gì") | T01970 (hạn nộp lab code day 14) | Với `khai_niem`: "hôm nay học gì" là `lop_hoc`; "bài hôm nay nói gì về RAG" là `giai_thich_doan`. |
| `khong_ap_dung` | Tin **không có nhu cầu học**: bộ A đã gắn `coc_loc` hoặc `ngoai_bai`. Không phải nhãn nhu cầu, chỉ để mọi tin có chỗ. | T01320 ("chào bạn") | T00848 (hỏi cách trúng vé số) | Tin ngoài bài nhưng vẫn để học (ví dụ hỏi thêm kiến thức AI ngoài bài) không thuộc nhãn này: gắn theo nhu cầu thật, thường là `khai_niem` hoặc `co_che_so_sanh`. |
| `khac` | Có nhu cầu học nhưng không vào 5 nhãn trên. | T01968 ("code c++") | T00938 (câu tiếng Trung hỏi bài học rút ra) | Chỉ dùng khi đã thử cả 5 nhãn nhu cầu. |

**Phân bố trong 50 tin** (Tấn gắn khi dựng bộ nhãn):

| Nhãn | Số tin | % trên 50 | % trên 41 tin có nhu cầu |
|---|---:|---:|---:|
| `giai_thich_doan` | 17 | 34% | 41% |
| `khai_niem` | 10 | 20% | 24% |
| `co_che_so_sanh` | 5 | 10% | 12% |
| `lam_bai` | 4 | 8% | 10% |
| `lop_hoc` | 2 | 4% | 5% |
| `khac` | 3 | 6% | 7% |
| `khong_ap_dung` | 9 | 18% | |

Nhãn "khác" chiếm bao nhiêu % trong 50 tin: **3/50 = 6%** (dưới ngưỡng 10%). Đã cân nhắc nhãn `ngoai_khoa` (hỏi kiến thức ngoài khoá, ví dụ code C++) nhưng bỏ: chỉ 1/50 tin, tìm cả 2.079 tin cũng không ra ví dụ thứ hai đủ rõ.

**Mỗi nhãn gợi ra việc gì cho đội sản phẩm:**
- `giai_thich_doan` lớn nhất (41% tin có nhu cầu): người học dùng AI chủ yếu để **nghe lại bài theo cách khác**. Nên đầu tư vào tóm tắt, ví dụ khác, nút "giải thích đơn giản hơn" ngay tại đoạn video.
- `khai_niem`: cần tra nhanh thuật ngữ. Một bảng thuật ngữ theo ngày học có thể giảm tải cho AI.
- `co_che_so_sanh`: nhóm hỏi sâu, đúng giá trị Preclass muốn. Đây là nhóm nên theo dõi tăng hay giảm.
- `lam_bai`: AI đang làm việc của gia sư chấm bài. Cần kiểm AI có đưa luôn đáp án thay vì gợi ý không.
- `lop_hoc`: không phải việc của trợ giảng nội dung. Nên có trang lịch, hạn nộp rõ ràng hoặc chuyển sang kênh hỗ trợ.
