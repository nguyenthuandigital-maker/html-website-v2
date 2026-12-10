---
name: waker-compliance-check
description: Kiểm độc lập gói bàn giao theo W01 đến W07 và ghi PASS, FAIL, BLOCKED, NOT TESTED kèm bằng chứng; dùng sau waker-package, bởi người hoặc phiên AI khác người dựng. Không sửa tệp nào (chỉ ghi lỗi trả về Skill chủ), không thay cho conversion-readiness (kiểm tuân thủ, không kiểm chuyển đổi).
license: proprietary
compatibility: Người/phiên kiểm phải khác người/phiên đã dựng gói (D-006).
metadata:
  version: "0.2"
  status: approved
  owner-group: kiem-doc-lap
---

# waker-compliance-check

## Mục đích
Kiểm gói trước khi PO nghiệm thu. Người kiểm khác người dựng (D-006).

## Khi dùng
Sau `waker-package`. Không sửa tệp; chỉ báo lỗi trả về Skill làm chủ.

## Đầu vào
`60-delivery/`, `standards/waker-handover.md`, `governance/GATES.md`.

## Cách làm
1. Chạy từng mục W01 đến W07 theo `governance/GATES.md`. W08 nằm sau giao, ngoài phạm vi.
2. Mỗi mục ghi PASS, FAIL, BLOCKED hoặc NOT TESTED, kèm bằng chứng (tệp, dòng, cách kiểm).
3. FAIL ghi tệp, dòng, và Skill làm chủ cần sửa.
4. Sau khi chủ sửa, chỉ kiểm lại mục bị ảnh hưởng.
5. Mức kiểm tăng theo rủi ro: site đơn giản kiểm nhẹ; site có form hoặc thanh toán kiểm kỹ hơn, thêm Security Audit.

## Đầu ra (tệp chủ)
`70-qa/qa-report.md` theo `templates/qa-report.md`.

## Tiêu chuẩn
`standards/README.md` (mục BẮT BUỘC theo mức rủi ro).

## Lỗi đã gặp khi chạy thử (QC vòng 1)
- Báo cáo thiếu bảng W01 đến W07: luôn có bảng này, rồi mới đến Q01 đến Q30.
- Phán mục AUTO mà không đọc định nghĩa trong `tests/check_package.py` và `tests/QA-CHECKLIST.md` dẫn tới chấm sai phạm vi (Q02 áp cho README) và PASS có điều kiện không cần thiết (Q24).
- Ghi bằng chứng khái quát ("mọi số đều là tel") mà không đếm: phải đếm và dẫn dòng.
- Ô nhập `autocomplete` sai mục đích (vị trí xe nhưng gợi ý địa chỉ nhà): thêm vào kiểm form.
- Chạy `check_package.py --brief` trỏ nhầm vào brief gốc của khách (ví dụ tệp cố định dùng để kiểm thử) thay vì `00-brief.md` sống của site: Q07a báo sai FAIL cho dữ kiện mới đã được brief-intake ghi nhận hợp lệ qua `80-changes.md`. Luôn trỏ `--brief` vào `<workspace-site>/00-brief.md`, không phải brief gốc bên ngoài, vì `00-brief.md` mới là bản có mọi dữ kiện khách bổ sung sau này.

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "AUTO đã chạy `check_package.py` rồi, không cần đọc định nghĩa, tin số ra là đủ" | Đã gặp thật: tin AUTO mà không đọc định nghĩa dẫn tới chấm sai phạm vi và PASS-có-điều-kiện không cần thiết. Luôn đọc định nghĩa trong `tests/QA-CHECKLIST.md` trước khi dùng kết quả AUTO. |
| "Bằng chứng ghi khái quát cho nhanh, đọc báo cáo vẫn hiểu ý" | Đã gặp thật: ghi "mọi số đều là tel" mà không đếm là bằng chứng không đủ. Phải đếm và dẫn dòng cụ thể. |
| "`--brief` trỏ vào brief gốc hay brief sống chắc không khác nhau mấy" | Đã gặp thật: trỏ nhầm gây FAIL giả cho dữ kiện mới hợp lệ. Luôn trỏ vào `00-brief.md` sống của site, không phải brief gốc/tệp thử nghiệm cố định. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Mỗi bằng chứng đã có số đếm và dòng cụ thể, hay còn câu khái quát?
- `--brief` trong lệnh AUTO có trỏ đúng `<workspace-site>/00-brief.md` sống, không phải tệp cố định bên ngoài không?
- Báo cáo có bảng W01-W07 đầy đủ trước khi vào Q01-Q30 không?

## Tự kiểm
Không mục nào để trống; mục không kiểm được ghi BLOCKED hoặc NOT TESTED kèm lý do.

## Dừng khi
Không truy cập được gói hoặc link xem thử. Ghi BLOCKED, không đoán kết quả.
