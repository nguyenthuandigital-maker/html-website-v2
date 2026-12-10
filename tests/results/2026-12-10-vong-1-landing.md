# Vòng 1: landing page cứu hộ (đầu bài giả)

Ngày 10/12/2026. Môi trường: cloud cách ly, không mạng ngoài, không cài thêm. Đầu bài: `tests/fixtures/brief-cuu-ho-mau.md`.

## Vai và người làm

| Vai | Ai |
| --- | --- |
| Người thực thi A | Phiên AI riêng, chỉ đọc đầu bài, không đọc Skill |
| Người thực thi B | Phiên AI riêng, làm theo Skill AWPS |
| Testing | `tests/check_package.py` |
| QA | Phiên AI riêng, chấm mù hai gói X, Y |
| QC | Phiên AI riêng, đặt tiêu chí trước, kiểm lại 40 kết luận của QA |
| Khách hàng, PO, người sửa | Phiên điều phối, đóng từng vai theo tài liệu |

## Kết quả lần kiểm đầu

| Chỉ số | A | B |
| --- | --- | --- |
| Bộ kiểm tự động: FAIL Nghiêm trọng | 4 (Q01, Q05, Q06, Q22 Chính) | 0 |
| QA: FAIL Nghiêm trọng | 5 (sau khi QC sửa Q02) | 0 |
| QA: FAIL Chính | 8 | 0 (QC tìm thêm 1: số điện thoại chưa thành link) |
| QA: FAIL Phụ | 10 | 7 (+1 do QC) |
| Dữ kiện bịa | 3 (báo giá trước, trả tiền sau, vá lốp tại chỗ) | 0 |
| Kết luận | Chưa đủ nghiệm thu | Nghiệm thu có điều kiện |
| Token của phiên dựng | khoảng 86 nghìn | khoảng 193 nghìn |
| Thời gian phiên dựng | khoảng 4 phút | khoảng 11 phút |

## QC kiểm QA

40 kết luận được kiểm lại: 37 đúng, 3 sai (bằng chứng Q20 khái quát sai; Q02 áp nhầm phạm vi cho README; một lỗi xếp mức Chính thay vì Phụ). Báo cáo QA: ĐẠT, cần sửa quy trình.

## Khách hàng và chỉnh sửa

4 góp ý của khách; 2 trùng đúng lỗi QA tìm độc lập. 9 dòng chỉnh trong `80-changes.md`, mỗi dòng theo Skill làm chủ, kiểm lại đúng phạm vi. 3 checkpoint git.

## Phát sinh và hiệu chỉnh

| # | Phát sinh | Nguyên nhân gốc (Workflow, Agent, Harness) | Đã sửa ở đâu |
| --- | --- | --- | --- |
| 1 | Đổi màu nhấn làm vòng focus trên nền tối còn 2.18:1 | Workflow: phân tích ảnh hưởng chưa yêu cầu kiểm mọi nền | `CHANGE-REQUEST.md`, Skill `brand-guideline` |
| 2 | Dữ kiện khách mới bị bộ kiểm coi là bịa | Workflow: chưa có bước ghi dữ kiện khách vào brief | `CHANGE-REQUEST.md` |
| 3 | Tài liệu gói trỏ tới tệp nội bộ không gửi | Agent: Skill đóng gói không nói | Skill `waker-package` |
| 4 | Câu chèn từ khóa gượng; "một số hotline" dễ hiểu nhầm; title rút tên thương hiệu | Agent: Skill content thiếu cảnh báo | Skill `landing-page-content` |
| 5 | Header có thể chật ở 768 đến 920 px | Agent | Skill `html-build` |
| 6 | Số điện thoại trong thông báo form chưa thành link; `autocomplete` sai | Agent, và bộ kiểm quá lỏng | Sửa site; Q20 bộ kiểm siết lại; Skill QA |
| 7 | Bộ kiểm báo nhầm 3 lần (tên README, logo là hero, số điện thoại ví dụ) và Q20 quá lỏng | Harness | `check_package.py` |
| 8 | QA thiếu bảng W01 đến W07, chấm sai phạm vi Q02 | Agent (QA) | Skill `waker-compliance-check`, `QA-CHECKLIST.md` |

## Ca khôi phục

| Ca | Kết quả |
| --- | --- |
| R02 sửa ngoài phạm vi | PASS: `git diff` so checkpoint bắt được tệp ngoài `allowed_scope`, đánh dấu BLOCKED |
| R05 khôi phục một tệp | PASS: khôi phục đúng tệp từ checkpoint, giữ thay đổi hợp lệ khác |

## PO nghiệm thu (vai PO)

Nghiệm thu có điều kiện: không còn FAIL Nghiêm trọng hay Chính. Chưa giao được vì: khách chưa duyệt chữ (giả lập); Q27, Q28, Q30 và độ chật header cần xem trên trình duyệt (NOT TESTED); chưa có người đẩy Vercel (U-004).
