# Triển khai một website từ đầu đến cuối

Một trang đọc là biết phải làm gì. Chi tiết từng bước ở Skill và tiêu chuẩn tương ứng. Chế độ mặc định cho site mới: ADVANCED (`AI-OPERATING-PROTOCOL.md`).

## Giai đoạn 0. Chuẩn bị (một lần cho mỗi site)

| Ai | Làm gì | Ra gì |
| --- | --- | --- |
| PO | Nhận yêu cầu khách, quyết có làm site không | Lời đầu bài |
| AI | Sao `workspace-template/` thành `workspace/<ten-site>/`; tạo nhánh git | Thư mục site, `01-status.md` |

## Giai đoạn 1. Đầu bài và brainstorm (cổng G0, G1)

| Bước | Phòng, Skill | Đầu ra | PO làm |
| --- | --- | --- | --- |
| 1 | Đầu bài `brief-intake` | `00-brief.md`, mục thiếu ghi UNKNOWN | Trả lời một lượt câu hỏi còn thiếu |
| 2 | Content và SEO `seo-research` | `22-seo-plan.md` | Xem danh sách trang |
| 3 | Brand và Motion `brand-guideline`, `motion-spec` | `10-brand-guideline.md`, `11-motion-spec.md` | Brainstorm theo bộ câu hỏi, duyệt một lần (G1) |

Không qua G1 thì không dựng.

## Giai đoạn 2. Sản xuất (cổng G3 ở mỗi Skill)

| Bước | Phòng, Skill | Đầu ra |
| --- | --- | --- |
| 4 | Content `landing-page-content` | `20-content/`, `21-sitemap.md` |
| 5 | Hình ảnh `image-sourcing` | `30-image-sources.md`, `images/` |
| 6 | Dựng web `html-build` (+ `ecommerce-frontend` nếu bán hàng) | `40-site/`, `tokens.css`, `50-editable-regions.md`, `51-placeholder-register.md` |
| 7 | Content và SEO `conversion-readiness` | `70-qa/conversion-report.md` |

Mỗi Skill tự kiểm theo `standards/` trước khi đánh dấu xong trong `01-status.md`. Bước 4 và 5 có thể làm song song khi đã có brand. Bước 7 chạy sau khi có bản xem thử được, trước khi đóng gói.

Khách duyệt chữ và giao diện ở cuối giai đoạn này (W01). Khách góp ý thì chạy `CHANGE-REQUEST.md`.

## Giai đoạn 3. Đóng gói và kiểm độc lập (cổng G4)

| Bước | Ai | Đầu ra |
| --- | --- | --- |
| 8 | Bàn giao `waker-package` | `52-client-pending.md`, `60-delivery/<ten-khach>-<ngay>/`, tin bàn giao |
| 9 | Subagent `awps-reviewer` hoặc người khác người dựng, chạy `waker-compliance-check` | `70-qa/qa-report.md` |
| 10 | Có FAIL: trả về đúng Skill chủ, sửa, kiểm lại mục đó | Báo cáo cập nhật |

## Giai đoạn 4. Nghiệm thu và bàn giao (cổng G5, G6)

| Bước | Ai | Làm gì |
| --- | --- | --- |
| 11 | PO | Xem bản xem thử và báo cáo kiểm, nghiệm thu |
| 12 | Người được PO chỉ định (U-004) | Đẩy bản xem thử Vercel có noindex; Drive chỉ chia sẻ người nhận |
| 13 | Bàn giao | Gửi tin bàn giao cho IT |
| 14 | IT, Fago QA | Dựng theme Waker, bấm thử từng vùng sửa (W08), ngoài phạm vi AWPS |

## Giai đoạn 5. Sau giao

| Bước | Ai | Làm gì |
| --- | --- | --- |
| 15 | IT trả gói hoặc khách đổi ý | Chạy `CHANGE-REQUEST.md` |
| 16 | PO, AI | Ghi `90-lessons.md`: số vòng sửa, lỗi gặp lại, Skill hay tiêu chuẩn cần sửa |
| 17 | PO | Duyệt đưa bài học vào Skill, tiêu chuẩn, thư viện Motion, Component |

## Nguyên tắc chạy

- Trạng thái luôn trong tệp, không trong chat; đổi công cụ AI xem `SWITCHING-AI.md`.
- Mỗi tệp một chủ; lỗi trả về chủ; chỉ kiểm lại phần bị ảnh hưởng.
- Giai đoạn hiện tại chưa mở Runtime: bước 12 và các mục cần trình duyệt ghi NOT TESTED cho tới khi cổng G2 được mở.
