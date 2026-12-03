# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 27 | 90% |
| Model (prompt v1) với nhãn chốt | 26 | 86,7% |
| Model (prompt v2) với nhãn chốt, chỉ 15 tin sau | 12/15 | 80% |

**Ba tin hai người lệch** (chốt theo nhãn Tấn, lý do trong cột `ghi_chu` của `hand-labels.csv`): T01301 (Linh `hoi_sau`, chốt `dap_ngan`), T00350 (Linh `hoi_sau`, chốt `tu_hoi`), T00421 (Linh `tu_hoi`, chốt `ngoai_bai`). Hai trong ba lệch là ranh giới `hoi_sau`: luật 3 cần nói rõ hơn "cùng ý về bài" khi tin trước không phải câu hỏi học.

**Hạn chế của số khớp người với người:** lần gắn đầu, cột người 1 do AI gắn (commit `5087069`), Linh đã bỏ và gắn lại (commit `05140a5`). Nhãn gắn lại trùng nhãn AI cũ 28/30, và phiếu Linh push lên đã có cột của Tấn. _(Linh trả lời: khi gắn lại không nhìn nhãn AI cũ và không nhìn cột của Tấn. Trang gắn nhãn không chứa hai bộ nhãn này.)_ Nếu có, 27/30 có thể cao hơn mức hai người gắn thật sự độc lập.

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 |  |  |  |  |  |  |
| ngoai_bai |  | 2 |  |  | 2 |  |  |
| bam_nut |  |  | 5 |  |  |  |  |
| dap_ngan |  |  |  | 3 | 1 |  |  |
| tu_hoi |  | 1 |  |  | 10 |  |  |
| hoi_sau |  |  |  |  |  | 3 |  |
| neu_y_rieng |  |  |  |  |  |  | 2 |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| T01301 | dap_ngan | tu_hoi | Tin cụt, không có lời AI đang được trả lời: định nghĩa `dap_ngan` không khớp ngữ cảnh |
| T00350 | tu_hoi | ngoai_bai | Tin trước giống thử ra lệnh cho AI, model gắn theo ngữ cảnh đó |
| T00421 | ngoai_bai | tu_hoi | Luật 9 nói câu hỏi về lớp học là `tu_hoi`, nhãn chốt lại là `ngoai_bai`: luật và nhãn chốt chưa thống nhất |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

Mẫu 300 tin, prompt v2, Claude Sonnet 5.5.

| Nhãn A | Số tin | % |
|---|---|---|
| tu_hoi | 113 | 37.7% |
| bam_nut | 96 | 32.0% |
| hoi_sau | 33 | 11.0% |
| coc_loc | 20 | 6.7% |
| dap_ngan | 18 | 6.0% |
| ngoai_bai | 10 | 3.3% |
| neu_y_rieng | 10 | 3.3% |

| Nhãn B | Số tin | % |
|---|---|---|
| giai_thich_doan | 103 | 34.3% |
| lam_bai | 66 | 22.0% |
| co_che_so_sanh | 51 | 17.0% |
| khai_niem | 40 | 13.3% |
| khong_ap_dung | 30 | 10.0% |
| lop_hoc | 7 | 2.3% |
| khac | 3 | 1.0% |

Cả 96 tin tự điền khi bấm nút đều được gắn `bam_nut`.

Nhãn B `lam_bai` chiếm 22,0% ở đây, nhưng chỉ 8% (4/50) trong mẫu 50 tin lúc dựng bộ B. Hai mẫu lấy khác nhau: mẫu 50 lấy từ toàn bộ data (từ 16/09), mẫu 300 chỉ từ 07/10. Chưa có nhãn tay bộ B nên chưa biết phần chênh này do mẫu hay do model gắn rộng hơn định nghĩa.


## Chạy prompt v1 trên 15 tin đầu của phiếu (dùng để sửa prompt)

Model: Claude Sonnet 5.5, chạy bằng một subagent của Claude Code, chỉ nhận prompt v1 và 15 tin trong một lô, không nhận nhãn tay.

**Khớp bộ A với nhãn chốt: 13/15 (86,7%).** **Sau khi sửa nhãn chốt T00399 (xem dưới): 14/15 (93,3%).**

**Sửa nhãn chốt T00399 từ `hoi_sau` thành `tu_hoi`.** Cả hai người đều gắn `hoi_sau` (bị từ nối "thế" lái). Khi xem lỗi v1, nhóm đọc lại luật 3 ("sang ý khác, dù cùng video, là `tu_hoi`"): tin trước hỏi các phần của prompt, tin này hỏi pipeline tuần tự, là khái niệm khác. Sửa vì **luật**, không phải vì model nói vậy. Đây là bài học: hai người khớp nhau vẫn có thể cùng sai khi luật có chỗ dễ đọc lướt. Số khớp người với người giữ nguyên 27/30, vì cả hai cùng gắn một nhãn. Bộ B chưa có nhãn tay nên chưa đo.

| Mã tin | Nhãn chốt | Model gắn | Vì sao có thể sai |
|---|---|---|---|
| T00399 | hoi_sau | tu_hoi | Luật 3 mơ hồ về "cùng ý": tin có "thế" và nối tin trước, nhưng model coi là đã sang ý khác |
| T00404 | ngoai_bai | tu_hoi | Từ "trật tự" bị hiểu là thứ tự học, không dùng tin trước (bảo bạn học AI đừng hỏi nữa) |


## So v1 và v2 trên 15 tin sau
v1: 12/15, v2: 12/15, sai đúng ba tin giống nhau (T01301, T00350, T00421). **v2 không cải thiện.** Đây cũng là ba tin hai người gắn lệch nhau.

Trên 15 tin đầu, v1 đạt 14/15 theo nhãn chốt hiện tại. Trước khi nhóm sửa nhãn chốt T00399 (sau khi xem model gắn) là 13/15, và v1 trên cả 30 tin khi đó là 25/30.

Hạn chế: một số câu trong 15 tin sau trùng với câu tự điền hoặc ví dụ có sẵn trong prompt, nên số khớp có thể cao hơn thực tế. Bộ B chưa có nhãn tay nên chưa đo.
