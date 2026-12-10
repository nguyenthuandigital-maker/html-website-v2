# Tiêu chuẩn hiệu năng và frontend

Nguồn: web.dev (Core Web Vitals thresholds), Chrome for Developers (Optimize image priority, LCP request discovery), chuẩn Waker.

## 1. Core Web Vitals (mục tiêu)

| Chỉ số | Đo gì | Tốt | Kém |
| --- | --- | --- | --- |
| LCP | Tốc độ hiện nội dung chính | ≤ 2,5 giây | > 4 giây |
| INP | Độ phản hồi khi tương tác | ≤ 200 ms | > 500 ms |
| CLS | Độ ổn định bố cục | ≤ 0,1 | > 0,25 |

Google đánh giá ở phân vị 75 của dữ liệu người dùng thật. Bản xem thử Vercel có noindex và chưa có người dùng thật, nên AWPS chỉ đo được bằng công cụ phòng thí nghiệm (Lighthouse). Đề xuất: lấy mức "Tốt" làm mục tiêu thiết kế, không làm điều kiện FAIL cho tới khi PO duyệt ngưỡng (U-005).

## 2. Quy tắc dựng để đạt mục tiêu

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| PF-01 | Ảnh hero (thường là phần tử LCP) nằm trực tiếp trong HTML, không lazy-load, có `fetchpriority="high"`; chỉ 1 đến 2 ảnh mỗi trang được ưu tiên cao | BẮT BUỘC |
| PF-02 | Ảnh dưới màn hình đầu dùng `loading="lazy"`; không kết hợp lazy với `fetchpriority="high"` | BẮT BUỘC |
| PF-03 | Mọi ảnh, video, iframe có `width` và `height` (hoặc `aspect-ratio`) để không xô bố cục | BẮT BUỘC |
| PF-04 | Ảnh responsive bằng `srcset` và `sizes`, định dạng WebP (có ảnh dự phòng nếu cần) | KHUYẾN NGHỊ |
| PF-05 | Chừa chỗ cho phần tải sau (banner, embed); không chèn nội dung đẩy trang xuống | BẮT BUỘC |
| PF-06 | Phông chữ: tối đa 2 họ, preconnect tới nguồn phông, `font-display: swap`, chỉ tải độ đậm cần dùng | BẮT BUỘC |
| PF-07 | JS thuần, `defer` cho script không cần ngay; không thư viện lớn cho việc CSS làm được. Ngoại lệ GSAP: `library/motion/references/gsap-exception.md`, cần PO duyệt | BẮT BUỘC |
| PF-08 | Xử lý sự kiện nhẹ (cuộn, nhập liệu), không chặn luồng chính; animation chỉ dùng `transform`, `opacity`, `clip-path` | BẮT BUỘC |
| PF-09 | CSS gộp gọn, không CSS chết rõ ràng; không `!important` tràn lan | KHUYẾN NGHỊ |

## 3. Frontend chuẩn Waker và chất lượng mã

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| FE-01 | HTML hợp lệ, thẻ ngữ nghĩa, một `<main>` mỗi trang | BẮT BUỘC |
| FE-02 | Đường dẫn tương đối; không tệp ẩn; không `vercel.json`; tên tệp chữ thường không dấu | BẮT BUỘC (Waker) |
| FE-03 | Mọi trang có `<meta name="viewport">`, `<meta charset="utf-8">`, `noindex, nofollow` trên bản xem thử | BẮT BUỘC |
| FE-04 | Màu, chữ, khoảng cách, thông số motion lấy từ biến trong `tokens.css`, không gõ cứng rải rác | BẮT BUỘC |
| FE-05 | Mỗi khối khách sửa được có cấu trúc rõ, dễ đánh dấu vùng sửa trên Waker (một khối một phần tử bọc) | BẮT BUỘC |
| FE-06 | Không gọi API ngoài, không mã theo dõi, trừ khi brief ghi và PO duyệt | BẮT BUỘC |
| FE-07 | Không lỗi console khi tải trang và khi dùng các tương tác chính | BẮT BUỘC |
| FE-08 | Chạy đúng trên Chrome, Safari, Firefox bản mới; mobile 360 đến 430 px, tablet, desktop | BẮT BUỘC |
| FE-09 | Breakpoint theo nội dung, thiết kế mobile trước | KHUYẾN NGHỊ |
