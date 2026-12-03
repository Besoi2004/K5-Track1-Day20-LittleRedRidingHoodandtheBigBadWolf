# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 27 | 90% |
| Model (prompt v1) với nhãn chốt | | |
| Model (prompt v2) với nhãn chốt | | |

**Ba tin hai người lệch** (chốt theo nhãn Tấn, lý do trong cột `ghi_chu` của `hand-labels.csv`): T01301 (Linh `hoi_sau`, chốt `dap_ngan`), T00350 (Linh `hoi_sau`, chốt `tu_hoi`), T00421 (Linh `tu_hoi`, chốt `ngoai_bai`). Hai trong ba lệch là ranh giới `hoi_sau`: luật 3 cần nói rõ hơn "cùng ý về bài" khi tin trước không phải câu hỏi học.

**Hạn chế của số khớp người với người:** lần gắn đầu, cột người 1 do AI gắn (commit `5087069`), Linh đã bỏ và gắn lại (commit `05140a5`). Nhãn gắn lại trùng nhãn AI cũ 28/30, và phiếu Linh push lên đã có cột của Tấn. _(Linh ghi rõ: khi gắn lại có nhìn nhãn AI cũ hoặc cột của Tấn không.)_ Nếu có, 27/30 có thể cao hơn mức hai người gắn thật sự độc lập.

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
