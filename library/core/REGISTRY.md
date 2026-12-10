# Core Module Registry

Nguồn duy nhất để biết Core nào đã có, ai làm chủ, trạng thái, và trang nào đang dùng.  
Mọi Skill tạo hoặc dùng Core phải cập nhật đúng tệp này. Không ghi danh sách riêng ở nơi khác.

Quy tắc đặt tên `core-id`: chữ thường, gạch ngang, tiếng Anh (vd `footer`, `seo-article`, `product-content`).

## Danh sách Core đã đăng ký

| Core ID | Ref ID | Tên tiếng Việt | PO gọi thế nào cũng được | Nhóm | Loại | Skill chủ | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `footer` | GLB-02 | Chân trang | phần dưới cùng, chân trang, footer, cái cuối trang có số điện thoại/địa chỉ/bản đồ | Global | source.html | `html-build` | NOT_BUILT |
| `header` | GLB-01 | Đầu trang | phần trên cùng, đầu trang, header, thanh menu, logo + menu, cái thanh dính phía trên | Global | source.html | `html-build` | NOT_BUILT |
| `seo-article` | CNT-01 | Bài viết chuẩn SEO | khung bài viết, layout bài blog, trang tin tức chi tiết, bài SEO | Content | schema.md | `landing-page-content` | NOT_BUILT |
| `product-content` | CNT-02 | Nội dung sản phẩm | trang sản phẩm, khung sản phẩm, layout sản phẩm chi tiết, bài sản phẩm | Content | schema.md | `landing-page-content` | NOT_BUILT |
| `latest-articles` | SEC-05 | Khối bài viết mới nhất | khối tin mới, bài viết mới nhất, cái hàng bài viết ở trang chủ, section tin tức | Section | source.html | `html-build` | NOT_BUILT |

> Ref ID ánh xạ sang danh mục tham chiếu `REFERENCE-WP-TAXONOMY.md`. Phân loại 12 nhóm WordPress-inspired: Content (CNT), Taxonomy (TAX), Layout (LAY), Global (GLB), Section (SEC), Component (CMP), Feature (FEA), Design (DSG), Data (DAT), Motion (MOT), SEO, Delivery (DEL).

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
