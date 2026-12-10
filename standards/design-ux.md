# Tiêu chuẩn thiết kế giao diện và UX

Nguồn: chuẩn truy cập WCAG 2.2 (`accessibility.md`), quy tắc thiết kế tham khảo trong `.agents/skills/html-build/references/frontend-design-rules.md`, kinh nghiệm hai site Duy Đoan và Vinh Thi của PO.

## 1. Hệ thống thiết kế (Design System) mỗi site

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| DS-01 | Token màu: nền, nền phụ, chữ chính, chữ phụ, một màu nhấn, màu trạng thái chỉ khi cần | BẮT BUỘC |
| DS-02 | Tối đa 2 họ chữ, đủ dấu tiếng Việt; thang cỡ chữ cố định (tối đa 3 cỡ thân trang, tiêu đề hero riêng) | BẮT BUỘC |
| DS-03 | Thang khoảng cách cố định (ví dụ bội số 4 hoặc 8 px) | BẮT BUỘC |
| DS-04 | Bo góc, đổ bóng, độ dày viền thống nhất toàn site | BẮT BUỘC |
| DS-05 | Tất cả ghi trong `tokens.css`, mô tả ngắn trong `DESIGN.md` | BẮT BUỘC (Waker) |

## 2. Bố cục và điều hướng

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| UX-01 | Màn hình đầu cho biết ngay doanh nghiệp làm gì, cho ai, và một hành động chính | BẮT BUỘC |
| UX-02 | Menu desktop một dòng; logo nổi hơn link menu; menu mobile mở và đóng rõ ràng | BẮT BUỘC |
| UX-03 | Header dính phải tách nền khi cuộn và không che focus | BẮT BUỘC |
| UX-04 | Hành động liên hệ (gọi, Zalo) luôn dễ tìm trên mobile, cùng vị trí mọi trang | BẮT BUỘC |
| UX-05 | Một hành động chính mỗi khu vực; khi cần hai kênh liên hệ thì cho phép, ghi trong brief | KHUYẾN NGHỊ |
| UX-06 | Dòng văn tối đa khoảng 65 ký tự; nhịp khu vực đa dạng, không lặp hàng thẻ giống nhau | KHUYẾN NGHỊ |
| UX-07 | Lựa chọn (kích cỡ, chế độ, bộ lọc) dùng tab, toggle, radio, select thay vì nhiều nút rời | KHUYẾN NGHỊ |
| UX-08 | Không thẻ lồng thẻ, không chip hoặc badge trang trí, không đánh số trang trí | KHUYẾN NGHỊ |
| UX-09 | Badge, số liệu ở hero chỉ khi là thông tin thật có bằng chứng và PO duyệt | BẮT BUỘC |

## 3. Form và chuyển đổi

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| UX-10 | Form ít trường nhất có thể; nhãn đặt trên ô; đánh dấu rõ trường bắt buộc và tùy chọn | BẮT BUỘC |
| UX-11 | Báo lỗi ngay tại ô, bằng chữ, nói cách sửa | BẮT BUỘC |
| UX-12 | Số điện thoại là link `tel:`; Zalo là link mở Zalo | BẮT BUỘC |
| UX-13 | Sau khi gửi có trạng thái thành công rõ (trên bản xem thử ghi là form chưa nối) | BẮT BUỘC |

## 4. Kiểm giao diện

Xem desktop (màn đầu và phần dưới) và mobile 390 x 844; không tràn ngang, không chữ bị cắt, không va chạm chữ và hình. Cần trình duyệt; trước khi mở Runtime ghi NOT TESTED.
