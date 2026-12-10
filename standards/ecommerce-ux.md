# Tiêu chuẩn UX e-commerce (giao diện)

Nguồn: Baymard Institute (Checkout UX guide, form field research), Google Search Central (ecommerce structured data). Phạm vi: chỉ giao diện, dữ liệu mẫu (`product-scope.md`).

Bối cảnh từ Baymard: tỉ lệ bỏ giỏ trung bình khoảng 70%, và phần lớn nguyên nhân sửa được bằng thiết kế; số trường form ảnh hưởng mạnh hơn số bước checkout.

## Danh mục và tìm kiếm

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| EC-01 | Thẻ sản phẩm: ảnh, tên, giá (hoặc "Liên hệ"), biến thể chính; cùng chiều cao ảnh | BẮT BUỘC |
| EC-02 | Bộ lọc theo thuộc tính khách thật sự dùng; hiện số kết quả; xóa lọc một chạm | BẮT BUỘC |
| EC-03 | Sắp xếp rõ ràng; phân trang hoặc tải thêm có trạng thái | BẮT BUỘC |
| EC-04 | Tìm kiếm có gợi ý, chịu được gõ không dấu; trang không có kết quả gợi ý hướng khác | KHUYẾN NGHỊ |

## Chi tiết sản phẩm

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| EC-05 | Gallery nhiều ảnh, phóng ảnh, vuốt trên mobile; ảnh đầu không lazy-load | BẮT BUỘC |
| EC-06 | Chọn biến thể bằng nút chọn hoặc radio, biến thể hết hàng hiện rõ | BẮT BUỘC |
| EC-07 | Giá, chính sách giao hàng, đổi trả nằm gần nút mua | BẮT BUỘC |
| EC-08 | Nút mua luôn thấy được trên mobile (dính đáy khi cuộn) | KHUYẾN NGHỊ |

## Giỏ hàng và checkout

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| EC-09 | Thêm vào giỏ có phản hồi rõ (mini cart hoặc toast) | BẮT BUỘC |
| EC-10 | Giỏ sửa số lượng, xóa, hiện tổng tạm tính và phí (mẫu) | BẮT BUỘC |
| EC-11 | Cho mua không cần tài khoản, và lựa chọn này nổi bật nhất | BẮT BUỘC |
| EC-12 | Checkout ít trường nhất; ẩn trường không cần; ghi rõ trường bắt buộc và tùy chọn | BẮT BUỘC |
| EC-13 | Tiến trình checkout rõ, tuyến tính, nút đi tiếp nói rõ bước sau | BẮT BUỘC |
| EC-14 | Báo lỗi tại ô, không xóa dữ liệu đã nhập khi lỗi | BẮT BUỘC |
| EC-15 | Ô nhập hỗ trợ tự điền trình duyệt (`autocomplete` đúng loại) | KHUYẾN NGHỊ |
| EC-16 | Mọi phần thanh toán, tồn kho, phí ship là mẫu, ghi trong chỗ còn giả | BẮT BUỘC |

## Structured data

`Product` và `BreadcrumbList` cho site bán hàng, theo `seo.md` SEO-15 đến SEO-18; không đưa giá hay đánh giá mẫu vào structured data.
