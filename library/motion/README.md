# Thư viện Motion

Trạng thái: CHƯA CÓ MÃ. Danh sách dưới lấy từ mô tả của PO; mã chạy được và demo chưa được nạp (U-006). Không tự viết lại hiệu ứng từ mô tả.

Dùng chung cho mọi site; mỗi site chọn hiệu ứng và thông số riêng trong `11-motion-spec.md`.

## Mức Cơ bản (mặc định, đề xuất)

Scroll Reveal, Stagger Animation, Micro-interactions, Image Hover Zoom, Card Hover Lift, FAQ Accordion, Anchor Scroll, Reduced Motion.

## Mức Chuẩn (đề xuất)

Hero Parallax, Scroll Storytelling, SVG Animation, Sticky Elements, Gallery Interaction, Gallery Marquee và Pause, Swipe Interaction, Mobile Menu Transition, Motion Toggle, Product Gallery, Product Zoom, Quick View, Image Compare Slider.

## Mức Nâng cao (bộ V3, chỉ khi PO yêu cầu rõ)

Cinematic Hero, Text Mask Reveal, Line Mask Reveal, Clip-path Reveal, Architectural Image Reveal, Interactive Service Showcase, Interactive Technical Catalogue, Engineering Timeline, Scroll-linked Progress, Editorial Reveal Sequence, Coordinated Micro-interaction.

## Nhóm theo chức năng

Cách xếp thứ hai, để tra theo nhu cầu thay vì theo mức.

| Nhóm | Gồm |
| --- | --- |
| Entrance | Fade, slide, reveal, stagger |
| Hover | Phóng ảnh, nâng thẻ, gạch chân |
| Scroll | Scroll reveal, thanh tiến độ |
| Navigation | Header dính, mega menu, menu mobile |
| Transition | Chuyển tab, accordion |
| Product | Gallery, phóng ảnh, xem nhanh |
| Feedback | Đang tải, thành công, lỗi, toast |
| Overlay | Modal, popup, ngăn kéo |
| Media | Slider, carousel, video |
| Advanced | Parallax, chữ chuyển động, scroll storytelling |

## Tiêu chuẩn Motion

- Ưu tiên CSS và JS thuần; không tự cài thư viện animation.
- Không làm giảm trải nghiệm mobile.
- Hỗ trợ `prefers-reduced-motion`.
- Không gây xô lệch bố cục (layout shift) và không che hoặc làm chậm nút hành động.
- Chỉ animate `transform`, `opacity`, `clip-path`.

## Theo ngành

Vehicle Showcase (xe), Architectural Image Reveal và Engineering Timeline (công trình, cơ khí). Ngành khác: đề xuất hiệu ứng mới, PO duyệt rồi thêm vào.

## Thông số tham chiếu quan sát ở Duy Đoan (không phải ngưỡng đã duyệt)

Dịch chuyển tối đa 14px, accordion 220ms, Hero Sweep 0,5 giây mỗi 4,5 giây.

## Tài liệu phương pháp (tham khảo ngoài, viết lại, PROPOSED)

- `references/scroll-storytelling.md`: cách dựng trang kể chuyện bằng cuộn (từ scroll-craft, MIT), ràng buộc theo Waker.
- `references/gsap-exception.md`: khi nào và cách dùng GSAP ở mức Nâng cao (từ gsap-skills, MIT), chỉ khi PO duyệt.

## Việc còn lại

Nạp mã và demo của V2.0, V3 và các hiệu ứng ở Duy Đoan, Vinh Thi; đọc để lập danh mục thật (tên, tham số, thư viện ngoài nếu có, hỗ trợ giảm chuyển động).
