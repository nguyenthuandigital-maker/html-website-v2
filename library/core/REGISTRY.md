# Core Module Registry

Nguồn duy nhất để biết Core nào đã có, ai làm chủ, trạng thái, và trang nào đang dùng.  
Mọi Skill tạo hoặc dùng Core phải cập nhật đúng tệp này. Không ghi danh sách riêng ở nơi khác.

Quy tắc đặt tên `core-id`: chữ thường, gạch ngang, tiếng Anh (vd `footer`, `seo-article`, `product-content`).

## Danh sách Core đã đăng ký

| Core ID | Nhóm | Tên tiếng Việt | Loại | Skill chủ | Trạng thái | Version |
| --- | --- | --- | --- | --- | --- | --- |
| `footer` | Global Layout | Chân trang | source.html | `html-build` | NOT_BUILT | – |
| `header` | Global Layout | Đầu trang | source.html | `html-build` | NOT_BUILT | – |
| `seo-article` | Content | Bài viết chuẩn SEO | schema.md | `landing-page-content` | NOT_BUILT | – |
| `product-content` | Content | Nội dung sản phẩm | schema.md | `landing-page-content` | NOT_BUILT | – |
| `latest-articles` | Section | Khối bài viết mới nhất | source.html | `html-build` | NOT_BUILT | – |

### Trạng thái

- `NOT_BUILT` — đã đăng ký, có thư mục, chưa có mã/schema thật (chờ site đầu tiên cần dùng).
- `v1`, `v2`... — đã có mã/schema thật, đã dùng trong ít nhất 1 site. Con số = version hiện tại.
- `DEPRECATED` — không dùng nữa, giữ lại để tham khảo.

### Cột "Dùng ở"

Khi một Core được nhúng vào trang thật, ghi vào bảng bên dưới. Đây là nguồn duy nhất để biết phải áp lại Core ở đâu khi sửa bản gốc.

| Core ID | Site | Trang / Tệp | Ghi chú |
| --- | --- | --- | --- |
| _(chưa có — điền khi site đầu tiên dùng)_ | | | |

## Thêm Core mới

1. Chỉ thêm khi có **≥ 2 nơi** thật sự cần dùng chung (2 trang trong cùng site, hoặc 2 site).
2. Tạo thư mục `library/core/<nhom>/<core-id>/`.
3. Thêm hàng vào bảng "Danh sách Core đã đăng ký" ở trên.
4. Viết `source.html` hoặc `schema.md` thật — không viết mẫu rỗng.
5. Commit, push lên GitHub để site sau tái sử dụng.

## Quy ước đánh dấu trong HTML

Core bố cục (có mã) phải có comment đầu và cuối trong mọi trang dùng nó:

```html
<!-- CORE:footer v1 -->
<footer class="...">
  ...
</footer>
<!-- /CORE:footer -->
```

Kiểm tự động `Q31` trong `tests/check_package.py` sẽ so khớp nội dung giữa comment này với `library/core/<nhom>/<core-id>/source.html`. Lệch = FAIL.
