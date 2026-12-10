---
name: waker-package
description: Đóng gói bàn giao Waker: gom đủ bảy thành phần, việc khách còn nợ, tin bàn giao, danh sách kiểm; dùng sau conversion-readiness.
license: proprietary
compatibility: Cần 40-site/ đã dựng xong và 70-qa/conversion-report.md đã có.
metadata:
  version: "0.2"
  status: approved
  owner-group: ban-giao
---

# waker-package

## Mục đích
Gom và kiểm gói theo `standards/waker-handover.md` để gửi IT.

## Khi dùng
Sau `html-build` và `conversion-readiness`. Không sửa nội dung các tệp của Skill khác; thiếu thì trả về chủ.

## Đầu vào
`40-site/`, `50-editable-regions.md`, `51-placeholder-register.md`, `21-sitemap.md`, `30-image-sources.md`, `20-content/`, `70-qa/conversion-report.md`.

## Cách làm
1. Gom `52-client-pending.md` từ mục "Thiếu dữ kiện" của content, ảnh còn thiếu, và mục "Cần sửa"/nút hành động chưa trỏ đích thật từ `70-qa/conversion-report.md`; mỗi việc ghi người giữ.
2. Lắp thư mục `60-delivery/<ten-khach>-<ngay>/` đủ bảy thành phần.
3. Điền `templates/handover-message.md`, ghi ngày khách duyệt giao diện và chữ.
4. Tài liệu trong gói không được trỏ tới tệp nội bộ không gửi kèm (`00-brief.md`, `20-content/`, `10-...`); thay bằng "hồ sơ nội bộ AWPS (không gửi kèm)" hoặc nội dung cần thiết. Kiểm bằng tìm tên các tệp nội bộ trong gói.
5. Đối chiếu danh sách kiểm 12 ô trong chuẩn; ô trống thì chưa gửi.
6. Link Vercel phải khớp gói; chỉ gửi người nhận được chỉ định.

## Đầu ra (tệp chủ)
`52-client-pending.md`, `60-delivery/`.

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "`conversion-readiness` chưa chạy, nhưng gói nhìn ổn, đóng gói luôn cho kịp" | `conversion-readiness` bắt được nút chết và câu chữ phóng đại mà mắt thường dễ bỏ sót khi đã quen với trang. Thiếu báo cáo này thì dừng, chạy trước, không tự coi "nhìn ổn" là đủ. |
| "Tài liệu bàn giao nhắc tới `governance/` một chỗ, chắc không ai để ý" | Đã có lỗi thật dạng này (round 1 và round 3). Luôn tìm tên tệp nội bộ trong toàn bộ gói trước khi gửi, không chỉ đọc lướt. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- `70-qa/conversion-report.md` đã có và mục "Cần sửa" đã được xử lý hoặc chuyển vào `52-client-pending.md` chưa?
- Đã tìm tên các tệp nội bộ (`00-brief.md`, `20-content/`, `governance/`) trong toàn bộ gói `60-delivery/` chưa, hay chỉ kiểm vài tệp?

## Tự kiểm
12 ô trong danh sách kiểm đều tick, kèm bằng chứng ngắn.

## Dừng khi
Thiếu danh sách vùng sửa, chưa có ngày khách duyệt, hoặc chưa có `70-qa/conversion-report.md`. Trả về chủ hoặc báo PO.
