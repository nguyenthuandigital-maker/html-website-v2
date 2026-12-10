# Tiêu chuẩn truy cập (Accessibility)

Mục tiêu: WCAG 2.2 mức AA. Nguồn: W3C "What's New in WCAG 2.2" và tài liệu Understanding WCAG. WCAG 2.2 là W3C Recommendation từ 05/10/2023, thêm 9 tiêu chí so với 2.1 và bỏ 4.1.1 Parsing.

| ID | Yêu cầu | Tiêu chí WCAG | Mức |
| --- | --- | --- | --- |
| A11Y-01 | Tương phản chữ thường tối thiểu 4.5:1, chữ lớn 3:1 | 1.4.3 | BẮT BUỘC |
| A11Y-02 | Thành phần giao diện và đồ họa cần thiết tương phản tối thiểu 3:1 | 1.4.11 | BẮT BUỘC |
| A11Y-03 | Ảnh nội dung có alt mô tả; ảnh trang trí `alt=""` | 1.1.1 | BẮT BUỘC |
| A11Y-04 | Mọi chức năng dùng được bằng bàn phím; thứ tự focus hợp lý | 2.1.1, 2.4.3 | BẮT BUỘC |
| A11Y-05 | Focus nhìn thấy rõ; không bị header dính hay popup che hoàn toàn | 2.4.7, 2.4.11 | BẮT BUỘC |
| A11Y-06 | Vùng bấm tối thiểu 24 x 24 CSS px (hoặc đủ khoảng cách) | 2.5.8 | BẮT BUỘC |
| A11Y-07 | Thao tác kéo (slider, so sánh ảnh) có cách làm thay bằng một lần chạm hoặc nút | 2.5.7 | BẮT BUỘC |
| A11Y-08 | Kênh trợ giúp (hotline, Zalo, chat) đặt cùng vị trí tương đối trên mọi trang | 3.2.6 | BẮT BUỘC |
| A11Y-09 | Form có nhãn hiển thị, báo lỗi bằng chữ, không bắt nhập lại thông tin đã nhập | 3.3.1, 3.3.2, 3.3.7 | BẮT BUỘC |
| A11Y-10 | Nội dung tự chạy quá 5 giây (marquee, slider tự chạy) có nút tạm dừng | 2.2.2 | BẮT BUỘC |
| A11Y-11 | Tôn trọng `prefers-reduced-motion` | 2.3.3 (AAA, AWPS áp dụng) | BẮT BUỘC (AWPS) |
| A11Y-12 | `<html lang="vi">`, heading đúng thứ bậc, dùng thẻ ngữ nghĩa (`header`, `nav`, `main`, `footer`) | 3.1.1, 1.3.1 | BẮT BUỘC |
| A11Y-13 | Không dùng màu là cách duy nhất để truyền thông tin | 1.4.1 | BẮT BUỘC |
| A11Y-14 | Nội dung không vỡ khi phóng 200% và ở bề ngang 320 CSS px | 1.4.4, 1.4.10 | BẮT BUỘC |
| A11Y-15 | Vùng bấm 44 x 44 px cho nút chính trên mobile | 2.5.5 (AAA) | KHUYẾN NGHỊ |

Cách kiểm: phần tự động (tương phản, alt, kích thước vùng bấm) cần công cụ, chỉ làm khi Runtime được mở; trước đó kiểm thủ công bằng đọc mã, ghi NOT TESTED cho phần cần trình duyệt.
