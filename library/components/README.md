# Thư viện Component

> **Từ phiên bản 1.6:** các khối dùng chung có cơ chế đồng bộ (đánh dấu `<!-- CORE:... -->`, kiểm tự động Q31) nằm ở **`library/core/`**. Danh mục nhóm bên dưới giữ nguyên để tham chiếu; khi thực hiện, dùng Core Module tương ứng trong `library/core/`.
>
> Xem: `library/core/REGISTRY.md` (danh sách Core đã đăng ký) và `governance/CORE-MODULES.md` (cơ chế đầy đủ).

## Ánh xạ nhóm component → Core Module

| Nhóm component | Core Module tương ứng (trong `library/core/`) | Trạng thái |
| --- | --- | --- |
| `navigation/` — Header, menu, mega menu, menu mobile | `global-layout/header` | NOT_BUILT |
| `hero/` — Banner, hero section | _(chưa đăng ký — đăng ký khi có ≥ 2 nơi dùng)_ | – |
| `sections/` — Giới thiệu, dịch vụ, lợi ích, FAQ | `section/latest-articles` (1 Core đã đăng ký; thêm khi cần) | NOT_BUILT |
| `conversion/` — CTA, form, hotline, Zalo | _(chưa đăng ký)_ | – |
| `ecommerce/` — Thẻ sản phẩm, bộ lọc, giỏ hàng, checkout | _(chưa đăng ký)_ | – |
| `motion/` | Xem `library/motion/` | – |
| `feedback/` — Đang tải, toast, trạng thái trống | _(chưa đăng ký)_ | – |
| `footer/` — Chân trang, liên hệ, chính sách | `global-layout/footer` | NOT_BUILT |

## Yêu cầu kỹ thuật cho mọi component/Core

Mỗi component khi thêm vào cần: HTML và CSS thuần, dùng token từ `tokens.css`, có hỗ trợ giảm chuyển động, có mẫu dòng cho danh sách vùng khách cần sửa, ghi site gốc và ngày kiểm. Core Module còn thêm: comment đánh dấu `<!-- CORE:<id> v<n> -->...<!-- /CORE:<id> -->` và đăng ký trong `library/core/REGISTRY.md`.
