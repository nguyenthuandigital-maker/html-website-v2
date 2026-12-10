---
name: ecommerce-frontend
description: Dựng giao diện e-commerce (danh mục, chi tiết sản phẩm, giỏ hàng, checkout, tìm kiếm) bằng HTML, CSS, JS với dữ liệu mẫu, không backend, không thanh toán thật; dùng cùng html-build khi brief là site bán hàng. Không tự quyết tích hợp thanh toán/tồn kho thật — ngoài phạm vi, báo PO.
license: proprietary
metadata:
  version: "0.2"
  status: approved
  owner-group: dung-web
---

# ecommerce-frontend

## Mục đích
Dựng các trang bán hàng đủ để khách duyệt giao diện và IT dựng theme Waker, trong phạm vi `standards/product-scope.md`.

## Khi dùng
Brief ghi loại site là e-commerce hoặc có giỏ hàng. Chạy trong `html-build`, cùng tệp chủ `40-site/`.

## Đầu vào
Như `html-build`, thêm danh sách sản phẩm mẫu và thuộc tính (biến thể, giá) từ `00-brief.md` hoặc khách.

## Các trang và khối
| Trang | Khối cần có |
| --- | --- |
| Danh mục sản phẩm | Thẻ sản phẩm, bộ lọc, sắp xếp, phân trang |
| Chi tiết sản phẩm | Gallery, phóng ảnh, giá, biến thể, số lượng, thông số, nút mua, sản phẩm liên quan |
| Giỏ hàng | Mini cart hoặc ngăn kéo, sửa số lượng, xóa, tổng tiền mẫu |
| Checkout | Thông tin giao hàng, phương thức thanh toán (giao diện), tóm tắt đơn |
| Tìm kiếm | Ô tìm kiếm, gợi ý, kết quả, trạng thái không có kết quả |
| Phản hồi | Đang tải, thành công, lỗi, toast, trạng thái trống |

## Quy tắc
1. Dữ liệu sản phẩm, giá, tồn kho là dữ liệu mẫu, ghi rõ trong `51-placeholder-register.md`. Không bịa giá như giá thật.
2. Không gọi API, không lưu dữ liệu người dùng, không nhúng cổng thanh toán.
3. Form checkout không gửi đi đâu; ghi "form chưa nối".
4. Tên, giá, ảnh, mô tả sản phẩm ghi vào vùng sửa với "Sửa ở đâu" là Dữ liệu: sản phẩm.
5. Chọn biến thể, bộ lọc dùng toggle, radio, select thay vì nhiều nút rời.

## Tiêu chuẩn
`standards/ecommerce-ux.md`.

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "Giá mẫu để số tròn dễ nhìn (vd 999.000đ) không ghi là giả cũng được" | Mọi giá/tồn kho là dữ liệu mẫu phải ghi rõ trong `51-placeholder-register.md`, dù số có "nhìn như thật" hay không — khách hoặc IT xem gói không được hiểu nhầm là giá thật. |
| "Checkout thiếu một bước nhỏ, bỏ qua cho nhanh vì ngoài phạm vi demo" | Việc ngoài phạm vi (thanh toán thật, tài khoản khách) là dừng hẳn và báo PO, không phải "bỏ qua cho nhanh" rồi tự coi như đã xử lý — hai việc khác nhau. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Có giá, tồn kho, hay dữ liệu sản phẩm nào trông như thật mà chưa ghi vào `51-placeholder-register.md` không?
- Có request mạng nào (API, cổng thanh toán) bị nhúng vào mà không nhận ra không?

## Tự kiểm
- Mỗi khối trong bảng có trạng thái rỗng và lỗi.
- Mọi phần giả có dòng trong chỗ còn giả.
- Không có request mạng nào ngoài tệp trong gói.

## Dừng khi
Brief yêu cầu thanh toán thật, tài khoản khách hoặc đồng bộ kho. Ngoài phạm vi, báo PO.
