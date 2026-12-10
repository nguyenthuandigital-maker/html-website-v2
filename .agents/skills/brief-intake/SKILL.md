---
name: brief-intake
description: Nhận đầu bài của PO cho một website mới, chạy brainstorm brand và motion, chốt thành 00-brief.md; dùng khi bắt đầu mỗi site hoặc khi đầu bài đổi lớn. Không viết nội dung hay chọn thiết kế (đó là seo-research, landing-page-content, brand-guideline).
license: proprietary
metadata:
  version: "0.2"
  status: approved
  owner-group: dau-bai
---

# brief-intake

## Mục đích
Biến đầu bài của PO thành `00-brief.md` đủ để các Skill sau làm mà không phải hỏi lại.

## Khi dùng
Bắt đầu một website mới. Không dùng để viết nội dung hay chọn thiết kế.

## Đầu vào
Lời đầu bài của PO, tệp khách gửi (logo, ảnh, tài liệu), `templates/brief.md`.

## Cách làm
1. Tạo `workspace/<site>/` từ `workspace-template/`.
2. Điền `templates/brief.md` từ những gì PO đã nói. Không hỏi lại điều đã có.
3. Mục nào chưa có thì ghi UNKNOWN. Chỉ hỏi PO những mục bắt buộc còn thiếu, gom thành một lượt.
4. Kiểm danh sách "đủ để chuyển" cuối mẫu.
5. Ghi mức motion (mặc định Cơ bản).

## Đầu ra (tệp chủ)
`00-brief.md`.

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "PO nói kiểu chung chung, chắc ý là..." rồi tự suy ra một con số/ngành cụ thể | Suy diễn một dữ kiện kinh doanh từ lời nói chung chung là một dạng bịa (SS-03), chỉ khác là bịa gián tiếp. Ghi đúng những gì PO nói; phần còn mơ hồ ghi UNKNOWN và hỏi. |
| "Hỏi PO nhiều lần phiền, thôi gom bớt câu hỏi, bỏ câu ít quan trọng" | Đúng tinh thần (gom thành một lượt), nhưng không được bỏ câu bắt buộc chỉ vì ngại hỏi nhiều — Skill sau không có cách nào bù dữ kiện bị bỏ sót này. |
| "Site đơn giản, chắc không cần hỏi mức motion, để mặc định" | Đúng là mặc định Cơ bản khi PO không nói gì, nhưng vẫn phải *ghi* lựa chọn mặc định vào brief, không bỏ trống mục này — Skill `motion-spec` cần biết đây là mặc định hay PO đã xác nhận. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Có mục nào trong brief là suy diễn của mình, không phải lời PO nói, mà chưa đánh dấu UNKNOWN không?
- Danh sách câu hỏi gửi PO đã gom thành một lượt chưa, hay còn rải rác?

## Tự kiểm
- Mọi dữ kiện kinh doanh có nguồn hoặc là UNKNOWN.
- Không có số liệu, giải thưởng, chứng nhận tự điền.
- Đủ các mục bắt buộc hoặc đã ghi vì sao thiếu.

## Dừng khi
Đầu bài mâu thuẫn, hoặc thiếu mục bắt buộc mà PO chưa trả lời. Báo PO, không tự quyết.
