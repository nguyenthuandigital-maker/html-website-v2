# Bảng kiểm QA/QC

Cột "Cách": AUTO = `tests/check_package.py` kiểm được; ĐỌC = đọc mã, tệp; MẮT = cần xem trên trình duyệt (NOT TESTED khi chưa mở Runtime).

Mức: NT = Nghiêm trọng (chặn giao), C = Chính, P = Phụ.

## Bộ lõi (mọi site)

| ID | Mục | Mức | Cách | Phòng sửa |
| --- | --- | --- | --- | --- |
| Q01 | Mọi trang có `noindex, nofollow` | NT | AUTO | Dựng web |
| Q02 | Tên tệp web (HTML, CSS, JS, ảnh) chữ thường không dấu, gạch ngang; tài liệu như `DESIGN.md`, `README.md` không tính | NT | AUTO | Dựng web |
| Q03 | Không tệp ẩn, không `vercel.json` | NT | AUTO | Bàn giao |
| Q04 | Đường dẫn nội bộ tương đối, không trỏ máy cá nhân | NT | AUTO | Dựng web |
| Q05 | Có `tokens.css` hoặc `DESIGN.md` | NT | AUTO | Dựng web |
| Q06 | Có danh sách vùng sửa, đủ mọi khối có `data-region` | NT | AUTO + ĐỌC | Dựng web |
| Q07 | Không con số, đánh giá, giải thưởng ngoài brief | NT | ĐỌC | Content |
| Q08 | Có sơ đồ trang đủ URL, từ khóa, title, meta | NT | ĐỌC | Content |
| Q09 | Có chỗ còn giả, việc khách còn nợ có người giữ | NT | ĐỌC | Dựng web, Bàn giao |
| Q10 | Ảnh có nguồn, quyền dùng, đã che thông tin cá nhân | NT | ĐỌC | Hình ảnh |
| Q11 | `<html lang="vi">`, charset, viewport | C | AUTO | Dựng web |
| Q12 | Title, meta riêng từng trang, không trùng | C | AUTO | Content |
| Q13 | Đúng một H1 mỗi trang | C | AUTO | Dựng web |
| Q14 | Ảnh có `alt` (ảnh trang trí `alt=""`) | C | AUTO | Dựng web, Hình ảnh |
| Q15 | Ảnh có `width` và `height` | C | AUTO | Dựng web |
| Q16 | Ảnh đầu tiên không lazy, có `fetchpriority="high"` | C | AUTO | Dựng web |
| Q17 | Ảnh sau ảnh đầu có `loading="lazy"` | P | AUTO | Dựng web |
| Q18 | Có `prefers-reduced-motion` khi có animation hoặc transition | C | AUTO | Dựng web |
| Q19 | Không `transition: all` | C | AUTO | Dựng web |
| Q20 | **Mọi** số điện thoại hiện trên trang là link `tel:` hoặc Zalo (kể cả trong thông báo form) | C | AUTO | Dựng web |
| Q21 | Có `header`, `main`, `footer` | C | AUTO | Dựng web |
| Q22 | Màu chỉ khai báo trong `tokens.css` | C | AUTO | Dựng web |
| Q23 | Tương phản chữ và nền đạt 4.5:1 cho cặp token chính | C | AUTO (theo token) | Brand và Motion |
| Q24 | Không script, font, ảnh từ tên miền lạ ngoài danh sách cho phép | C | AUTO | Dựng web |
| Q25 | Form có `label` gắn với ô | C | AUTO | Dựng web |
| Q26 | Màn hình đầu: câu chính, câu phụ ≤ 25 chữ, một hành động chính | C | ĐỌC | Content, Dựng web |
| Q27 | Vùng bấm ≥ 24 px, nút chính mobile ≥ 44 px | C | MẮT | Dựng web |
| Q28 | Không tràn ngang ở 360 px, không chữ bị cắt | C | MẮT | Dựng web |
| Q29 | Hiệu ứng chạy liên tục có nút dừng | C | ĐỌC | Brand và Motion, Dựng web |
| Q30 | Focus nhìn thấy, không bị header dính che | C | MẮT | Dựng web |
| Q31 | Khối `<!-- CORE:<id> -->` trên trang khớp cấu trúc bản gốc `library/core/.../source.html` cùng version; vùng `<!-- SLOT:xxx -->` chỉ so khung, bỏ qua dữ liệu riêng site; FAIL nếu Core ID không có trong REGISTRY | C | AUTO | Dựng web |

## Bật thêm theo loại site

| Loại | Thêm |
| --- | --- |
| Có form | UX-10 đến UX-13 trong `standards/design-ux.md`; Security Audit |
| Bán hàng | EC-01 đến EC-16 trong `standards/ecommerce-ux.md` |
| Nhiều trang | SEO-04 breadcrumb; liên kết nội bộ bằng `<a href>` |
