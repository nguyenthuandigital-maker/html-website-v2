# Core Module: khối dùng chung, sửa một chỗ áp dụng mọi nơi

Nguồn: PO yêu cầu cơ chế khối dùng chung, gọi tên trực tiếp, sửa một chỗ áp dụng mọi nơi. Phân loại Core học theo kiến trúc WordPress/WooCommerce (PO-APPROVED 10/12/2026).

**Trạng thái:** Cơ chế lưu trữ, đồng bộ, kiểm Q31 đã hoạt động. Phân loại 12 nhóm WordPress-inspired đã được PO duyệt. Danh mục chi tiết 152 Core là tài liệu tham chiếu tại `library/core/REFERENCE-WP-TAXONOMY.md` — Core chỉ đăng ký vào REGISTRY.md khi có site thực tế cần dùng.

## 1. Bốn khái niệm, không lẫn vào nhau

| Khái niệm | Ý nghĩa | Ví dụ | Nằm ở đâu trong AWPS |
| --- | --- | --- | --- |
| Core Module | Khối/năng lực dùng lại được nhiều nơi | Footer, Core bài viết SEO | `library/core/` |
| Template | Một cách triển khai cụ thể của Core | Footer 4 cột vs Footer 1 hàng | biến thể trong `source.html` của Core đó, hoặc site tự chọn khi dùng |
| Skill | Cách chọn và dùng Core đúng lúc | Khi nào dùng Footer nào, cách nối | `.agents/skills/html-build`, `landing-page-content` |
| Standard | Tiêu chuẩn chất lượng áp cho Core | Accessibility, hiệu năng | `standards/*.md` |

Một Core có thể có nhiều Template; nhiều Skill có thể dùng chung một Core; nhiều Core phải tuân cùng một Standard.

## 2. Danh mục 12 nhóm Core (WordPress-inspired, PO-APPROVED)

Học kiến trúc WordPress/WooCommerce để phân loại, không xây dựng lại WordPress.

| # | Nhóm | Prefix | Nguồn tham chiếu WordPress | Ví dụ |
| --- | --- | --- | --- | --- |
| 1 | Content | CNT | Post Types | Bài SEO, bài sản phẩm, bài dịch vụ |
| 2 | Taxonomy | TAX | Taxonomies | Danh mục, thẻ, thương hiệu |
| 3 | Layout | LAY | Template Hierarchy | Layout trang chủ, chi tiết SP, danh mục |
| 4 | Global | GLB | Template Parts | Header, Footer, Navigation, Breadcrumb |
| 5 | Section | SEC | Patterns | Hero, FAQ, Bảng giá, CTA |
| 6 | Component | CMP | Blocks | Button, Card, Tabs, Modal, Carousel |
| 7 | Feature | FEA | Plugins | Form, Bộ lọc, Gallery, Add to Cart |
| 8 | Design | DSG | Global Styles | Color, Typography, Spacing, Grid |
| 9 | Data | DAT | Custom Fields | Business Data, Product Data, SEO Metadata |
| 10 | Motion | MOT | _(riêng AWPS)_ | Scroll Reveal, Hover, Parallax, Micro-interaction |
| 11 | SEO | SEO | _(riêng AWPS)_ | Metadata, Schema, Canonical, Internal Linking |
| 12 | Delivery | DEL | _(riêng AWPS)_ | HTML Package, Editable Regions, Delivery Checklist |

Danh mục chi tiết 152 Core: `library/core/REFERENCE-WP-TAXONOMY.md` (tài liệu tham chiếu, KHÔNG phải yêu cầu xây tất cả).

**Quy tắc:** Chỉ tạo một Core thật khi **có từ 2 nơi trở lên** (2 trang trong cùng site, hoặc 2 site) thật sự cần dùng chung. Tạo Core cho một chỗ dùng duy nhất là over-engineering.

## 3. Giới hạn thật cần nói rõ trước

AWPS hiện là HTML/CSS/JS tĩnh, chưa mở Runtime (`AGENTS.md` mục 2: chỉ chạy `python -I tests/check_package.py` và git cục bộ). Chưa có công cụ template/include để "sửa 1 chỗ, tự động ra khắp nơi" theo đúng nghĩa kỹ thuật (việc đó cần mở Runtime, xem U-007 trong `governance/DECISIONS.md`). Cơ chế ở mục 4-5 đạt cùng mục tiêu bằng **kỷ luật bắt buộc + kiểm chứng tự động (đọc, không sửa)**, không phải tự động hoá hoàn toàn.

## 4. Hai loại Core theo cách lưu

| Loại | Core thuộc nhóm nào | Lưu ở đâu | Ai sửa |
| --- | --- | --- | --- |
| Core bố cục/hình ảnh (có mã) | Global (GLB), Layout (LAY), Section (SEC), Component (CMP), Feature (FEA) | `library/core/<nhom>/<core-id>/source.html` (HTML + class dùng token từ `tokens.css`) | `html-build` |
| Core nội dung/cấu trúc (không phải mã) | Content (CNT), Taxonomy (TAX), Data (DAT) | `library/core/<nhom>/<core-id>/schema.md` (danh sách trường bắt buộc, không phải văn bản mẫu) | `landing-page-content` |
| Core thiết kế/tiêu chuẩn | Design (DSG), Motion (MOT), SEO, Delivery (DEL) | `library/core/<nhom>/<core-id>/standard.md` hoặc tham chiếu `standards/*.md` | Skill tương ứng |

Core bố cục bắt buộc đánh dấu bằng comment HTML ở đầu và cuối khối, ngay trong `source.html` lẫn trong mọi trang thật sự dùng nó:

```html
<!-- CORE:footer v1 -->
...HTML của khối...
<!-- /CORE:footer -->
```

`v1`, `v2`... tăng lên mỗi lần sửa nội dung/cấu trúc bên trong (không tăng khi chỉ đổi dữ liệu như số điện thoại từng site).

### Vùng dữ liệu riêng từng site (SLOT)

Nhiều Core có phần **cấu trúc giống nhau** (bố cục, class CSS) nhưng **dữ liệu khác nhau** mỗi site (SĐT, địa chỉ, tên công ty, link mạng xã hội...). Dùng `<!-- SLOT:tên -->...<!-- /SLOT:tên -->` để đánh dấu vùng dữ liệu riêng:

```html
<!-- CORE:footer v1 -->
<footer class="site-footer">
  <div class="footer-contact">
    <!-- SLOT:phone --><a href="tel:0931423233">0931.423.233</a><!-- /SLOT:phone -->
    <!-- SLOT:address -->28/18 Phạm Quý Thích, Tân Quý, Tân Phú<!-- /SLOT:address -->
  </div>
  <div class="footer-links">...</div>
</footer>
<!-- /CORE:footer -->
```

Kiểm Q31 sẽ **bỏ qua nội dung bên trong SLOT** khi so khớp — chỉ so cấu trúc HTML bên ngoài. Nhờ vậy:
- Footer site A có SĐT khác site B → vẫn PASS (cấu trúc giống)
- Footer site A bị xóa mất một `<div>` → FAIL (cấu trúc lệch)

### Rủi ro đã biết và cách phòng

| # | Tình huống | Mức | Cách phòng đã có |
| --- | --- | --- | --- |
| R1 | Gõ nhầm Core ID (`foter` thay vì `footer`) | CAO | Q31 FAIL nếu ID không có trong REGISTRY.md (thay vì im lặng bỏ qua) |
| R2 | Core nội dung (schema.md) không có kiểm tự động | CAO | Chưa giải quyết — cần kiểm thủ công (ĐỌC). Khi mở Runtime có thể viết kiểm schema |
| R3 | Quên ghi bảng "Dùng ở" → sót trang khi sửa Core | CAO | Q31 cảnh báo khi trang dùng Core mà tên tệp không xuất hiện trong REGISTRY.md |
| R4 | Dữ liệu riêng site (SĐT, địa chỉ) khác source gốc | CAO | Dùng `<!-- SLOT:tên -->` đánh dấu — Q31 chỉ so cấu trúc, bỏ qua slot |
| R5 | PO gọi tên mới không khớp alias nào | TB | AI hỏi lại PO; sau đó bổ sung alias vào REGISTRY.md |
| R6 | Sửa Core gốc mà quên tăng version | TB | Kiểm thủ công; đưa vào Tự kiểm của `html-build` |
| R7 | Whitespace/indent khác giữa source và trang | TB | Q31 strip() trước khi so; nếu vẫn lệch do format thì chuẩn hoá lại source |

## 5. Quy trình sửa một Core dùng chung (Footer, Header...)

1. PO yêu cầu chỉnh — bằng bất kỳ cách nào trong ba cách:
   - **Gọi tên** (nếu nhớ): "sửa Core Footer, đổi thành 2 cột"
   - **Miêu tả bằng lời**: "cái phần dưới cùng, đổi thành 2 cột"
   - **Chụp hình + miêu tả**: gửi ảnh chụp màn hình (khoanh vùng nếu muốn), nói cần chỉnh gì
   
   AI tra cột "PO gọi thế nào cũng được" trong `REGISTRY.md` để khớp đúng Core. Không chắc → hỏi lại PO một câu.
2. `html-build` (hoặc `landing-page-content` nếu là Core nội dung) sửa đúng `source.html`/`schema.md` gốc trong `library/core/`, tăng version trong comment.
3. Tra cột "Dùng ở" trong `REGISTRY.md`: liệt kê mọi trang (mọi site) đang có khối `<!-- CORE:<id> ... -->`. Áp lại đúng y nguyên bản gốc mới vào từng trang đó, cập nhật version trong comment ở trang.
4. Chạy `python -I tests/check_package.py <thư-mục-gói>` — mục Q31 (`tests/QA-CHECKLIST.md`) tự động so khớp từng khối `CORE:` trên trang với bản gốc trong `library/core/`; FAIL nếu còn trang nào lệch (version khác, hoặc nội dung khác bản gốc cùng version).
5. Cập nhật `80-changes.md` của từng site bị ảnh hưởng (một dòng, không viết báo cáo dài) theo `governance/CHANGE-REQUEST.md`.

Không sửa riêng từng trang rồi quên áp lại Core gốc — làm vậy Core gốc và các bản trên trang sẽ lệch nhau ngay từ lần sửa tiếp theo.

## 6. Core khởi động (5 cái PO đã nêu tên, bắt đầu từ đây thay vì cả danh mục)

| Core ID | Nhóm | Prefix | Tên | Loại lưu | Skill làm chủ |
| --- | --- | --- | --- | --- | --- |
| `footer` | Global | GLB-02 | Footer / Chân trang | source.html | `html-build` |
| `header` | Global | GLB-01 | Header / Đầu trang | source.html | `html-build` |
| `seo-article` | Content | CNT-01 | Core bài viết chuẩn SEO | schema.md | `landing-page-content` |
| `product-content` | Content | CNT-02 | Core nội dung sản phẩm | schema.md | `landing-page-content` |
| `latest-articles` | Section | SEC-05 | Layout khối "bài viết mới nhất" | source.html | `html-build` |

Trạng thái ban đầu của cả 5: `NOT_BUILT` — thư mục và README mô tả đã tạo ở `library/core/`, nhưng `source.html`/`schema.md` thật chỉ viết khi có site thật đầu tiên cần dùng (tránh viết mã/schema không ai kiểm chứng). Xem chi tiết từng Core trong `library/core/REGISTRY.md`.

## 7. Registry

Danh sách đầy đủ, trạng thái, và "Dùng ở" của từng Core nằm ở `library/core/REGISTRY.md` — đây là **nguồn duy nhất** để biết Core nào đã có, ai làm chủ, và trang nào đang dùng. Mọi Skill tạo hoặc dùng Core phải cập nhật đúng tệp này, không ghi danh sách riêng ở nơi khác.
