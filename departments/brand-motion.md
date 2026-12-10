# Phòng Brand và Motion

Vai chuyên gia: art director và motion designer. Chốt nhận diện và chuyển động riêng cho từng site, dùng chung thư viện Motion. Gộp thay cho UI/UX phần thẩm mỹ, Creative phần nhận diện.

Skill: `brand-guideline`, `motion-spec`. Tệp chủ: `10-brand-guideline.md`, `11-motion-spec.md`. Tiêu chuẩn: `standards/design-ux.md` (DS), `standards/accessibility.md` (A11Y-01, 02, 10, 11), `library/motion/README.md`.

## Phương pháp brand

1. Khách có nhận diện: dùng nguyên, chỉ bổ sung phần thiếu (nền phụ, chữ phụ).
2. Chưa có: lấy màu từ chất liệu thật của ngành và khách hàng của khách, không theo phản xạ (be kem, tím neon).
3. Bảng token: nền, nền phụ, chữ chính, chữ phụ, một màu nhấn, màu trạng thái nếu cần.
4. Tính tương phản mọi cặp chữ và nền định dùng, ghi tỉ lệ vào bảng. Chữ thường ≥ 4.5:1, chữ lớn ≥ 3:1, viền và icon cần thiết ≥ 3:1.
5. Tối đa 2 họ chữ; thử chuỗi "Ặ ế ữ ở ỡ Đ ạ ỳ" ở mọi độ đậm sẽ dùng.
6. Thang chữ: tối đa 3 cỡ thân trang, cỡ hero riêng; khoảng cách bội số 4 hoặc 8.
7. Phong cách ảnh: ảnh thật, góc chụp, ánh sáng, điều cấm.

## Phương pháp motion

1. Mặc định mức Cơ bản; Chuẩn hoặc Nâng cao chỉ khi brief ghi.
2. Mỗi hiệu ứng ghi: mục đích (dẫn mắt, phản hồi, kể chuyện), phần tử, thời lượng, dịch chuyển, easing, cách tắt.
3. Thông số mặc định đề xuất: tương tác 140 đến 240 ms; dịch chuyển khi xuất hiện ≤ 16 px; ease-out; chỉ `transform`, `opacity`, `clip-path`.
4. Hiệu ứng chạy liên tục quá 5 giây có nút dừng; mọi hiệu ứng tắt khi `prefers-reduced-motion: reduce`.
5. Không hiệu ứng nào làm chậm hiện nút hành động hay ảnh hero.

## Tiêu chí đạt

| ID | Tiêu chí | Cách kiểm |
| --- | --- | --- |
| BM-01 | Mọi cặp chữ và nền đạt ngưỡng tương phản | Bảng tỉ lệ đầy đủ, tính theo công thức WCAG |
| BM-02 | ≤ 2 họ chữ, đủ dấu | Thử chuỗi dấu |
| BM-03 | Token đủ 5 nhóm, có trong `tokens.css` sau khi dựng | Đối chiếu |
| BM-04 | Mỗi hiệu ứng có cách tắt; có quy tắc reduced-motion | Đọc Motion Spec |
| BM-05 | Không hiệu ứng ngoài thư viện chưa được PO duyệt | Đối chiếu thư viện |

## Lỗi thường gặp và cách sửa

| Lỗi | Dấu hiệu | Nguyên nhân | Sửa | Kiểm lại |
| --- | --- | --- | --- | --- |
| Chữ phụ quá nhạt | Xám nhạt trên trắng, dưới 4.5:1 | Chọn màu theo cảm giác | Làm đậm chữ phụ tới khi đạt, giữ tông | BM-01, A11Y-01 |
| Chữ trắng trên nút màu nhấn sáng | Nút vàng chữ trắng | Không kiểm màu nhấn với chữ | Đổi chữ nút sang màu tối hoặc làm đậm màu nhấn | BM-01 |
| Lỗi dấu tiếng Việt | Dấu rơi, lệch, nhảy phông | Phông thiếu bộ ký tự Vietnamese | Đổi phông hỗ trợ đủ | BM-02 |
| Motion gây khó chịu | Nhảy, trôi xa, chạy mãi | Dịch chuyển lớn, không nút dừng | Giảm dịch chuyển, thêm nút dừng, tắt với reduced-motion | BM-04, A11Y-10, A11Y-11 |
| Brand trôi giữa các trang | Mỗi trang một màu xanh | Gõ cứng mã màu | Trả về Dựng web: thay bằng biến token | BM-03, FE-04 |
| Giống đối thủ | Khách nhận xét giống site khác | Tham khảo quá sát | Đổi màu nhấn, phông, bố cục hero; ghi điều cần tránh vào brief | PO duyệt lại |

Nhận việc trả về khi Dựng web thấy màu, phông, thông số motion không dùng được. Brief thiếu cảm nhận hoặc mức motion thì trả về Đầu bài.
