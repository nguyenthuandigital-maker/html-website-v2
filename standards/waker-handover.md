# Chuẩn gói HTML khi bàn giao (Waker)

Nguồn: nội dung PO cung cấp trong chat 02/12/2026; chuẩn do anh Hoàng Tiến Cường duyệt ngày 02/12/2026, dựng từ kho waker, nhánh fago-core-v1, commit 13af960a. Chưa xác minh trực tiếp commit. Chuẩn chỉ nói gói phải có gì lúc bàn giao, không nói cách làm giao diện. Chỉ áp dụng cho dự án Waker.

Người nhận gói: phiên ② hoặc IT, do anh Cường chỉ định. Gửi bằng thư mục Google Drive kèm link Vercel xem thử.

Quy tắc quan trọng nhất: gói phải có danh sách vùng khách cần sửa. Thiếu thì người nhận trả gói.

## 1. Gói gồm

Một thư mục Drive tên `<ten-khach>-<ngay>`, ví dụ `cafe-hoa-mai-2026-12-02`.

| # | Cần có | Ghi chú |
| --- | --- | --- |
| 1 | Tệp HTML, CSS, JS khách đã duyệt | Tên tệp chữ thường không dấu, nối bằng gạch ngang. Đường dẫn tương đối. Không tệp ẩn, không `vercel.json` |
| 2 | Màu, phông chữ, khoảng cách | `DESIGN.md` hoặc `tokens.css` |
| 3 | Sơ đồ trang | Mỗi trang một dòng: URL, từ khóa chính, title, meta description |
| 4 | Danh sách vùng khách cần sửa (bắt buộc) | Theo mẫu `templates/editable-regions.md` |
| 5 | Chỗ còn giả | Số liệu mẫu, form chưa nối, giỏ hàng, ô tìm kiếm chỉ chạy thử |
| 6 | Việc khách còn nợ | Ảnh thật, giá, chính sách; và ai đang giữ |
| 7 | Ảnh | Chỉ ảnh được phép dùng, ghi nguồn từng ảnh; ảnh có thông tin cá nhân đã che |

## 2. Vùng khách cần sửa

Đi qua từng khối của từng trang (tiêu đề, đoạn chữ, nút, nhãn tab, dòng chữ nhỏ, ảnh, ảnh nền, video, đầu trang, chân trang). Cột "Sửa ở đâu" chọn một trong ba:

- Sửa trang: khách bấm nút Sửa trang rồi sửa thẳng trên trang.
- Cấu hình: thông tin chung của cả site (logo, hotline, Zalo, địa chỉ).
- Dữ liệu: sản phẩm, bài viết, danh mục, sửa trong danh sách tương ứng. Nội dung bài viết chỉ sửa trong danh sách bài viết.

Không cần ghi: đường dẫn trang, title và meta (đã ở sơ đồ trang), chính sách pháp lý, tồn kho.

## 3. Link Vercel

Bản Vercel phải khớp đúng tệp trong thư mục Drive. Sửa gói thì đẩy lại Vercel rồi mới gửi.

Mọi trang có trong `<head>`:

```html
<meta name="robots" content="noindex, nofollow">
```

Thẻ này chỉ cho bản xem thử; người dựng theme gỡ khi đưa lên Waker. Tự kiểm: mở từng trang, xem nguồn trang, tìm `noindex`.

## 4. Chữ và SEO viết bằng AI

Được phép. Không bịa giá, số liệu (số năm kinh nghiệm, số khách hàng), đánh giá, giải thưởng, chứng nhận; chưa có thì để trống và ghi vào chỗ còn giả. Khách duyệt chữ trước khi giao; ghi ngày khách duyệt trong tin gửi kèm.

## 5. Bảo mật khi chia sẻ Drive

- Chỉ chia sẻ cho người nhận. Không bật "Bất kỳ ai có đường liên kết".
- Không đưa dữ liệu thật về khách hàng của khách (số điện thoại, email, đơn hàng, tệp form).
- Không đưa mật khẩu, tài khoản quản trị, khóa API vào gói hay tin nhắn.

## 6. Danh sách kiểm trước khi gửi

- [ ] Thư mục Drive đặt tên `<ten-khach>-<ngay>`
- [ ] Đủ HTML, CSS, JS khách đã duyệt; tên tệp đúng; đường dẫn tương đối
- [ ] Không tệp ẩn, không `vercel.json`
- [ ] Có `DESIGN.md` hoặc `tokens.css`
- [ ] Có sơ đồ trang đủ bốn cột
- [ ] Có danh sách vùng khách cần sửa, đủ mọi trang, mọi khối
- [ ] Đã ghi chỗ còn giả
- [ ] Đã ghi việc khách còn nợ và người giữ
- [ ] Ảnh được phép dùng, có nguồn, đã che thông tin cá nhân
- [ ] Link Vercel khớp gói; mọi trang có noindex (đã tự kiểm)
- [ ] Chữ viết bằng AI không bịa số liệu; khách đã duyệt chữ
- [ ] Drive chỉ chia sẻ người nhận; không dữ liệu thật của khách hàng của khách, không mật khẩu

## 7. Sau khi giao

Người nhận đối chiếu gói với link Vercel, thiếu thì nhắn lại người làm gói. Dựng theme theo https://waker-docs.vercel.app/html-sang-theme/ (chưa nghiên cứu). Fago QA bấm thử từng vùng; vùng nào không sửa được thì sửa theme rồi QA lại trước khi giao khách.
