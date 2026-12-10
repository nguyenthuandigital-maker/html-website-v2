# GATES

Một hệ cổng cho quy trình (G0 đến G6) và một bộ kiểm riêng cho bàn giao Waker (W01 đến W08). Không biến mỗi kiểm tra thành một lần PO duyệt.

## Cổng quy trình

| Cổng | Tên | Ai kiểm | Ghi chú |
| --- | --- | --- | --- |
| G0 | Input Readiness | Skill đầu bài | Đủ mục bắt buộc trong `00-brief.md`; thiếu thì ghi UNKNOWN |
| G1 | Requirement Approval | PO | PO duyệt đầu bài, brand, motion một lần |
| G2 | Execution Readiness | CTO | Chỉ cần khi việc cần chạy mã hoặc quyền; Skill dạng chữ không cần |
| G3 | Output Verification | Chủ tệp | Tự kiểm theo checklist trong `SKILL.md` |
| G4 | Quality Assurance Review | QA và QC độc lập | Kết quả PASS, FAIL, BLOCKED, NOT TESTED kèm bằng chứng |
| G5 | Human Acceptance | PO | Nghiệm thu |
| G6 | Handover | Skill bàn giao | Gửi gói cho IT theo chuẩn Waker |

## Kiểm bàn giao Waker (Delivery Compliance Gate)

Gộp một lần, không phải tám lần PO duyệt. W03 thiếu thì trả gói.

| ID | Nội dung |
| --- | --- |
| W01 | Content: chữ không bịa số liệu; khách duyệt chữ, có ngày |
| W02 | Asset: ảnh được phép dùng, có nguồn, đã che thông tin cá nhân |
| W03 | Editable region: có danh sách vùng khách cần sửa, đủ mọi trang, mọi khối |
| W04 | Package: tên tệp, đường dẫn tương đối, không tệp ẩn, không vercel.json, có DESIGN.md hoặc tokens.css, có sơ đồ trang |
| W05 | Preview: link Vercel khớp gói; mọi trang có noindex |
| W06 | Security: Drive chỉ chia sẻ người nhận; không dữ liệu thật của khách hàng, không mật khẩu hoặc khóa |
| W07 | Handover: chỗ còn giả, việc khách còn nợ và người giữ, tin bàn giao đủ trường |
| W08 | Theme validation: IT dựng theme, Fago QA bấm thử từng vùng (bước sau giao, ngoài phạm vi repo này) |

## Mức rủi ro (quyền chạy)

| Mức | Nội dung | Điều kiện |
| --- | --- | --- |
| L0 | Đọc và phân tích trong phạm vi được cấp | Quyền đọc |
| L1 | Skill hoặc script đã kiểm chứng, phạm vi ổn định | Chính sách runtime đã duyệt |
| L2 | Script mới hoặc thay đổi kỹ thuật đáng kể | CTO review và quyền runtime |
| L3 | Chạy nền, quyền hệ thống, dữ liệu nhạy cảm, truyền mạng, deploy, chi phí, xóa dữ liệu | CTO và PO duyệt, quyền runtime |

Hiện tại mọi Skill ở mức L0.
