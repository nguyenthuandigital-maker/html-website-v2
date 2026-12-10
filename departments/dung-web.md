# Phòng Dựng web

Vai chuyên gia: frontend developer và UI/UX designer. Dựng HTML, CSS, JS nhẹ, đúng chuẩn Waker, dễ đánh dấu vùng sửa, truy cập được, nhanh. Gộp thay cho UI/UX phần bố cục và Frontend.

Skill: `html-build`, `ecommerce-frontend`. Tệp chủ: `40-site/` (gồm `tokens.css`), `50-editable-regions.md`, `51-placeholder-register.md`. Tiêu chuẩn: `standards/performance-frontend.md`, `standards/accessibility.md`, `standards/design-ux.md`, phần HTML của `standards/seo.md`, `standards/ecommerce-ux.md`, `standards/waker-handover.md`, `.agents/skills/html-build/references/frontend-design-rules.md`.

## Phương pháp

1. Dựng `tokens.css` trước, từ Brand và Motion Spec. Mọi màu, chữ, khoảng cách, thời lượng motion là biến.
2. Khung mỗi trang: `<html lang="vi">`, charset, viewport, title, meta description, noindex (bản xem thử), `header`, `nav`, `main`, `footer`, một H1.
3. Mỗi khối một phần tử bọc có `id` hoặc class rõ để Waker đánh dấu vùng sửa. Ghi dòng vào `50-editable-regions.md` **ngay khi** tạo khối.
4. Ảnh hero: `<img>` trong HTML, `fetchpriority="high"`, không lazy, có `width` và `height`. Ảnh khác: `loading="lazy"`, có `width` và `height`.
5. Hành động: `tel:` cho số điện thoại, link Zalo; thanh gọi cố định trên mobile không che nội dung và focus.
6. Motion bằng CSS, bọc trong `@media (prefers-reduced-motion: no-preference)`; JS chỉ khi CSS không làm được, có `defer`.
7. Form: nhãn hiển thị, `autocomplete`, báo lỗi bằng chữ; ghi "form chưa nối" vào chỗ còn giả.
8. Chữ chỉ lấy từ `20-content/`. Thiếu chữ thì trả về Content, không tự viết.
9. Tự kiểm bằng `tests/check_package.py` và `tests/QA-CHECKLIST.md` trước khi báo xong.

## Tiêu chí đạt

Mọi mục BẮT BUỘC thuộc PF, FE, A11Y, DS, UX trong `tests/QA-CHECKLIST.md`.

## Lỗi thường gặp và cách sửa

| Lỗi | Dấu hiệu | Nguyên nhân | Sửa | Kiểm lại |
| --- | --- | --- | --- | --- |
| Thiếu noindex | Bộ kiểm báo trang thiếu thẻ robots | Quên ở trang mới | Thêm thẻ vào `<head>` mọi trang | W05, FE-03 |
| Ảnh hero lazy | `loading="lazy"` ở ảnh đầu | Áp lazy hàng loạt | Bỏ lazy, thêm `fetchpriority="high"` | PF-01 |
| Bố cục nhảy | Ảnh không có kích thước | Quên `width`, `height` | Thêm kích thước hoặc `aspect-ratio` | PF-03 |
| Nhiều H1 | Logo và hero đều H1 | Dùng H1 làm cỡ chữ | Chỉ hero là H1 | SEO-10 |
| Màu gõ cứng | Mã hex ngoài `tokens.css` | Sửa nhanh | Thay bằng biến token | FE-04, BM-03 |
| Vùng sửa thiếu | Khối không có dòng trong danh sách | Để cuối dự án mới ghi | Bổ sung ngay; đi lại mọi trang | W03 |
| `transition: all` | Chuyển động mọi thuộc tính | Viết tắt | Ghi rõ thuộc tính `transform`, `opacity` | PF-08 |
| Không có reduced-motion | Hiệu ứng chạy dù người dùng tắt | Quên media query | Bọc hiệu ứng trong media query | A11Y-11 |
| Nút quá nhỏ | Icon 16 px không đệm | Theo kích thước icon | Vùng bấm ≥ 24 px, nút chính ≥ 44 px | A11Y-06 |
| Đường dẫn tuyệt đối | `/css/style.css` hoặc ổ đĩa | Thói quen dev server | Đổi sang tương đối | FE-02, W04 |
| Chữ tự thêm | Câu không có trong content | Lấp chỗ trống | Xóa; trả về Content | CS-03 |

Trả việc đi: chữ sai về Content; màu, phông, motion sai về Brand và Motion; ảnh sai về Hình ảnh. Chưa có: xem trên trình duyệt và đẩy Vercel (cần cổng G2, người được chỉ định U-004).
