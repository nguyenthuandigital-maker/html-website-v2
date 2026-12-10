---
name: html-build
description: Dựng HTML, CSS, JS của website theo brand, motion, nội dung, ảnh và chuẩn Waker, kèm danh sách vùng khách cần sửa và chỗ còn giả; dùng sau image-sourcing. Không tự đổi nội dung, màu, hiệu ứng (trả về đúng Skill chủ); không kiểm điểm chuyển đổi/CRO (conversion-readiness làm sau).
license: proprietary
compatibility: Cần brand, motion, content, ảnh đã chốt trước khi dựng.
metadata:
  version: "0.4"
  status: approved
  owner-group: dung-web
---

# html-build

## Mục đích
Tạo gói giao diện đúng chuẩn Waker để IT đẩy lên CMS.

## Khi dùng
Sau khi brand, motion, content, ảnh đã chốt. Không tự đổi nội dung hay thương hiệu; cần đổi thì trả về Skill làm chủ.

## Đầu vào
`10-brand-guideline.md`, `11-motion-spec.md`, `20-content/`, `21-sitemap.md`, `30-image-sources.md`, `standards/waker-handover.md`.

## Cách làm
1. Tạo `tokens.css` từ brand và thông số motion.
2. Dựng từng trang vào `40-site/`. Tên tệp chữ thường không dấu, nối gạch ngang; đường dẫn tương đối; không tệp ẩn; không `vercel.json`.
2b. Thuộc tính `alt` của mọi `<img>`: chép đúng cột Alt text trong `30-image-sources.md`, không tự viết lại hay suy đoán — Skill đó mới là người thật sự xem ảnh. Ảnh được ghi "ảnh trang trí" thì để `alt=""`. Thiếu dòng alt cho ảnh nào thì dừng khối đó, trả về `image-sourcing`, không tự bịa mô tả.
3. Thêm `<meta name="robots" content="noindex, nofollow">` vào `<head>` mọi trang.
4. Hỗ trợ `prefers-reduced-motion`; hiệu ứng chạy liên tục có nút tắt.
5. Mỗi khối khách có thể sửa mang thuộc tính `data-region="<trang>-<khoi>"` (chữ thường, gạch ngang); thêm ngay một dòng cùng mã đó vào `50-editable-regions.md` (không đợi cuối). Bộ kiểm đối chiếu hai bên.
6. Ghi `51-placeholder-register.md`: số liệu mẫu, form chưa nối, giỏ hàng, tìm kiếm chạy thử.
7. Dùng CSS và JS thuần; thư viện ngoài cần PO duyệt ngoại lệ.
8. Site bán hàng: dựng các trang bán hàng theo Skill `ecommerce-frontend`.
9. Khối đã có trong `library/components/` thì dùng lại trước khi viết mới.
9b. Với nhóm trang khuôn mẫu (PT-B — chi nhánh, phòng/hạng phòng, dịch vụ...): dựng **một** khối/thành phần khuôn (đưa vào `library/components/` để tái dùng), rồi tạo N trang tĩnh từ đúng khuôn đó — mỗi trang chỉ khác dữ liệu (chữ lấy từ `20-content/`, ảnh và alt lấy từ `30-image-sources.md`), không khác cấu trúc HTML/CSS. Danh sách instance và URL lấy từ đúng bảng nhóm trong `21-sitemap.md` — menu, chân trang, trang danh mục đều phải khớp bảng đó, không gõ tay danh sách riêng ở từng nơi (`standards/page-types.md`).
10. Thiết kế theo `references/frontend-design-rules.md`, trừ khi brief, brand hoặc motion của site nói khác.
11. Soạn `llms.txt` (SEO-21): Markdown gọn tóm tắt site — tên, một câu mô tả, danh sách trang chính kèm một dòng mỗi trang, dữ kiện liên hệ. Chỉ lấy từ `20-content/`, không thêm dữ kiện mới. Đặt ở gốc `40-site/llms.txt`; ghi chú cho IT đây là bản nháp để đặt ở `/llms.txt` của site thật (bản xem thử Vercel có noindex nên không cần lo việc bot đọc được trên bản nháp).

## Đầu ra (tệp chủ)
`40-site/`, `50-editable-regions.md`, `51-placeholder-register.md`.

## Tiêu chuẩn
`standards/performance-frontend.md`, `standards/accessibility.md`, `standards/design-ux.md`, `standards/images.md` (IMG-03 đến IMG-05 — thẻ `<img>`, alt, tên tệp), `standards/page-types.md` khi có nhóm PT-B.

## Lỗi đã gặp khi chạy thử
- Header một dòng (tên, 5 link, nút gọi) có thể chật ở 768 đến 920 px: cho phép xuống dòng hoặc giữ menu thu gọn tới bề ngang đủ chỗ; ghi bề ngang cần xem trong báo cáo.
- Form `action="#"`: khi JS lỗi, trang tải lại không báo gì; hiện sẵn dòng "bản xem thử, form chưa nối" bằng HTML, không phụ thuộc JS.
- Đổi breakpoint của một thành phần dùng chung (vd `.mobile-cta`) mà không kiểm thành phần dùng chung khác ở cùng khoảng bề ngang (vd `.header-actions`) có thể gây hai nút hành động hiện chồng nhau. Đổi breakpoint của một thành phần dùng chung phải kiểm chéo với mọi thành phần dùng chung khác đang hoạt động ở cùng khoảng bề ngang/điều kiện hiển thị, không chỉ kiểm chính thành phần vừa sửa (xem `governance/CHANGE-REQUEST.md`).

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "Chỉ sửa một dòng CSS nhỏ, chắc không ảnh hưởng gì khác" | Lỗi thật đã gặp: một dòng đổi breakpoint tưởng vô hại đã làm trùng hai nút CTA. Mọi đổi breakpoint/hiển thị của thành phần dùng chung đều phải kiểm chéo (xem mục trên), không có ngoại lệ "nhỏ". |
| "Dùng màu thẳng cho `:hover` vì brand-guideline chưa kịp cập nhật token" | html-build không tự quyết thay brand-guideline. Thiếu token thì trả về đúng Skill chủ (`brand-guideline`) để thêm token, không tự viết mã màu thẳng vào CSS. |
| "Form chưa nối, để `action="#"` tạm, khách sẽ hiểu đây là bản demo" | Khách không đọc mã nguồn để "hiểu ngầm". Phải hiện rõ bằng HTML thật (không phụ thuộc JS) dòng "bản xem thử, form chưa nối" — xem lỗi đã gặp ở trên. |
| "Hiệu ứng hover cần đổi `box-shadow`, viết animate trực tiếp cho nhanh" | `box-shadow` là thuộc tính đắt, animate trực tiếp gây giật ở máy yếu. Dùng kỹ thuật lớp giả (pseudo-element) đổi `opacity` — xem `library/motion/references/gsap-exception.md` mục hiệu năng. |
| "Nhóm chi nhánh chỉ vài trang, copy nguyên trang chi nhánh gần nhất rồi sửa chữ cho nhanh" | Copy tay một instance cụ thể dễ copy luôn lỗi riêng của instance đó (ảnh tạm, chữ chưa duyệt). Dựng từ đúng khối khuôn trong `library/components/` với dữ liệu mới của instance, không copy một trang đã có (`standards/page-types.md`). |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Có đổi breakpoint/hiển thị của thành phần dùng chung nào mà chưa kiểm chéo với thành phần dùng chung khác ở cùng khoảng bề ngang không?
- Có mã màu nào viết thẳng (không qua token) cho trạng thái `:hover`/`:active`/`:focus` không?
- Có thuộc tính "đắt" (`width`, `height`, `top`, `left`, `box-shadow` trực tiếp) nào bị animate thay vì `transform`/`opacity` không?
- Tài liệu bàn giao (DESIGN.md, ghi chú vùng sửa) có nhắc tới đường dẫn nội bộ (`governance/`) không gửi kèm khách không?
- Có `<img>` nào gõ `alt` bằng chữ tự nghĩ ra thay vì chép từ `30-image-sources.md` không?
- Với nhóm PT-B: các trang trong nhóm có khác nhau ở cấu trúc HTML/CSS không (nếu khác, không còn là khuôn mẫu)? Danh sách instance ở menu/chân trang/trang danh mục có khớp đúng bảng nhóm trong `21-sitemap.md` không?

## Tự kiểm
- Mỗi khối khách nhìn thấy đều có một dòng trong vùng sửa (W03).
- Mọi trang có noindex; không đường dẫn tuyệt đối.
- Văn bản chỉ lấy từ `20-content/`; không thêm số liệu mới.
- Đạt danh sách tự kiểm trong `references/frontend-design-rules.md`.
- Đổi breakpoint/hiển thị thành phần dùng chung đã kiểm chéo, có ghi lại trong `80-changes.md` khi là thay đổi theo yêu cầu khách.
- `llms.txt` có ở gốc `40-site/`, chỉ lấy dữ kiện từ `20-content/`.
- Mọi `<img>` có `alt` đúng chữ trong `30-image-sources.md` (rỗng nếu ảnh trang trí); không `alt` nào tự bịa.
- Mỗi nhóm PT-B: mọi trang dùng chung một khối khuôn trong `library/components/`, mọi nơi liệt kê danh sách instance khớp đúng bảng nhóm trong `21-sitemap.md`.

## Dừng khi
Nội dung hoặc ảnh thiếu khiến không dựng được khối. Ghi vào chỗ còn giả, không bịa.
