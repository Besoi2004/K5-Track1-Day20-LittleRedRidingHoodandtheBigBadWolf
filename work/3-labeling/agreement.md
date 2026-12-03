# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 27 | 90% |
| Model (prompt v1) với nhãn chốt | | |
| Model (prompt v2) với nhãn chốt | | |

**Ba tin hai người lệch** (chốt theo nhãn Tấn, lý do trong cột `ghi_chu` của `hand-labels.csv`): T01301 (Linh `hoi_sau`, chốt `dap_ngan`), T00350 (Linh `hoi_sau`, chốt `tu_hoi`), T00421 (Linh `tu_hoi`, chốt `ngoai_bai`). Hai trong ba lệch là ranh giới `hoi_sau`: luật 3 cần nói rõ hơn "cùng ý về bài" khi tin trước không phải câu hỏi học.

**Hạn chế của số khớp người với người:** lần gắn đầu, cột người 1 do AI gắn (commit `5087069`), Linh đã bỏ và gắn lại (commit `05140a5`). Nhãn gắn lại trùng nhãn AI cũ 28/30, và phiếu Linh push lên đã có cột của Tấn. _(Linh trả lời: khi gắn lại không nhìn nhãn AI cũ và không nhìn cột của Tấn. Trang gắn nhãn không chứa hai bộ nhãn này.)_ Nếu có, 27/30 có thể cao hơn mức hai người gắn thật sự độc lập.

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)

## Chạy prompt v1 trên 15 tin đầu của phiếu (dùng để sửa prompt)

Model: Claude Sonnet 5.5, chạy bằng một subagent của Claude Code, chỉ nhận prompt v1 và 15 tin trong một lô, không nhận nhãn tay.

**Khớp bộ A với nhãn chốt: 13/15 (86,7%).** **Sau khi sửa nhãn chốt T00399 (xem dưới): 14/15 (93,3%).**

**Sửa nhãn chốt T00399 từ `hoi_sau` thành `tu_hoi`.** Cả hai người đều gắn `hoi_sau` (bị từ nối "thế" lái). Khi xem lỗi v1, nhóm đọc lại luật 3 ("sang ý khác, dù cùng video, là `tu_hoi`"): tin trước hỏi các phần của prompt, tin này hỏi pipeline tuần tự, là khái niệm khác. Sửa vì **luật**, không phải vì model nói vậy. Đây là bài học: hai người khớp nhau vẫn có thể cùng sai khi luật có chỗ dễ đọc lướt. Số khớp người với người giữ nguyên 27/30, vì cả hai cùng gắn một nhãn. Bộ B chưa có nhãn tay nên chưa đo.

| Mã tin | Nhãn chốt | Model gắn | Vì sao có thể sai |
|---|---|---|---|
| T00399 | hoi_sau | tu_hoi | Luật 3 mơ hồ về "cùng ý": tin có "thế" và nối tin trước, nhưng model coi là đã sang ý khác |
| T00404 | ngoai_bai | tu_hoi | Từ "trật tự" bị hiểu là thứ tự học, không dùng tin trước (bảo bạn học AI đừng hỏi nữa) |

15 tin sau: chưa chạy. Sau khi có v2, chạy cả v1 và v2 trên 15 tin này để so.
