# Website Core Library — WordPress-inspired Taxonomy

> Trạng thái: **TÀI LIỆU THAM CHIẾU** (không phải đặc tả xây dựng)
> Nguồn tham chiếu: WordPress Developer Resources, WooCommerce Developer Docs
> Ngày tạo: 10/12/2026

**Quy tắc sử dụng:**
- Đây là danh mục phân loại tham chiếu, KHÔNG phải yêu cầu xây 160 module
- Core chỉ được đăng ký vào REGISTRY.md khi có site thực tế cần dùng
- Mỗi Core cần ≥2 lần sử dụng (hoặc PO chấp thuận) trước khi đưa vào thư viện chính thức
- Học kiến trúc và cách phân loại của WordPress, không xây dựng lại WordPress

---

## Ánh xạ WordPress → AWPS

| WordPress | AWPS | Ví dụ |
| --- | --- | --- |
| Post Types | Content Core (CNT) | Bài SEO, bài sản phẩm |
| Taxonomies | Taxonomy Core (TAX) | Danh mục, thương hiệu |
| Templates | Layout Core (LAY) | Layout bài viết, layout sản phẩm |
| Template Parts | Global Core (GLB) | Header, footer |
| Patterns | Section Core (SEC) | Hero, FAQ, bảng giá |
| Blocks | Component Core (CMP) | Button, heading, gallery |
| Global Styles | Design Core (DSG) | Font, màu, spacing |
| Plugins | Feature Core (FEA) | Giỏ hàng, bộ lọc, form |
| Custom Fields | Data Core (DAT) | Giá, SKU, thông số |

Bổ sung 3 nhóm riêng cho AWPS (không có trong WordPress): Motion Core, SEO Core, Delivery Core.

---

## 1. Content Core (CNT) — Loại nội dung

Học theo Post Types. Mỗi loại nội dung có cấu trúc dữ liệu riêng.

| ID | Core | Chức năng |
| --- | --- | --- |
| CNT-01 | Article Core | Bài viết SEO |
| CNT-02 | Product Core | Bài sản phẩm |
| CNT-03 | Service Core | Bài dịch vụ |
| CNT-04 | Page Core | Trang nội dung tĩnh |
| CNT-05 | Landing Page Core | Nội dung trang quảng cáo |
| CNT-06 | Project Core | Bài dự án, công trình |
| CNT-07 | News Core | Bài tin tức |
| CNT-08 | Policy Core | Bài chính sách |

## 2. Taxonomy Core (TAX) — Phân loại nội dung

Học theo Taxonomies của WordPress/WooCommerce.

| ID | Core |
| --- | --- |
| TAX-01 | Danh mục bài viết |
| TAX-02 | Thẻ bài viết |
| TAX-03 | Danh mục sản phẩm |
| TAX-04 | Thẻ sản phẩm |
| TAX-05 | Thương hiệu sản phẩm |
| TAX-06 | Thuộc tính sản phẩm |
| TAX-07 | Danh mục dịch vụ |
| TAX-08 | Danh mục dự án |

## 3. Layout Core (LAY) — Bố cục trang

Học theo Template Hierarchy và WooCommerce Store Templates.

| ID | Core Layout |
| --- | --- |
| LAY-01 | Trang chủ |
| LAY-02 | Trang giới thiệu |
| LAY-03 | Trang nội dung tĩnh |
| LAY-04 | Chi tiết bài viết SEO |
| LAY-05 | Danh sách bài viết |
| LAY-06 | Danh mục bài viết |
| LAY-07 | Chi tiết sản phẩm |
| LAY-08 | Danh sách sản phẩm |
| LAY-09 | Danh mục sản phẩm |
| LAY-10 | Thương hiệu sản phẩm |
| LAY-11 | Chi tiết dịch vụ |
| LAY-12 | Danh sách dịch vụ |
| LAY-13 | Landing Page |
| LAY-14 | Chi tiết dự án |
| LAY-15 | Danh sách dự án |
| LAY-16 | Trang tìm kiếm |
| LAY-17 | Trang liên hệ |
| LAY-18 | Trang giỏ hàng |
| LAY-19 | Trang thanh toán |
| LAY-20 | Trang xác nhận đơn hàng |
| LAY-21 | Trang tài khoản |
| LAY-22 | Trang 404 |

> Các loại tương đồng có thể dùng chung một template nền, không cần 22 bộ source độc lập.

## 4. Global Core (GLB) — Thành phần toàn website

Tương đương Template Parts trong WordPress.

| ID | Core |
| --- | --- |
| GLB-01 | Header |
| GLB-02 | Footer |
| GLB-03 | Top Bar |
| GLB-04 | Navigation |
| GLB-05 | Mega Menu |
| GLB-06 | Mobile Menu |
| GLB-07 | Sidebar |
| GLB-08 | Breadcrumb |
| GLB-09 | Floating Contact |
| GLB-10 | Mobile Bottom Bar |

## 5. Section Core (SEC) — Khối giao diện

Tương tự Patterns của WordPress.

| ID | Core |
| --- | --- |
| SEC-01 | Hero Banner |
| SEC-02 | Giới thiệu |
| SEC-03 | Danh sách dịch vụ |
| SEC-04 | Danh sách sản phẩm |
| SEC-05 | Danh sách bài viết |
| SEC-06 | Lợi ích |
| SEC-07 | Điểm khác biệt |
| SEC-08 | Quy trình |
| SEC-09 | Bảng giá |
| SEC-10 | Đánh giá khách hàng |
| SEC-11 | FAQ |
| SEC-12 | Đối tác |
| SEC-13 | Chứng nhận |
| SEC-14 | Hình ảnh |
| SEC-15 | Video |
| SEC-16 | Dự án thực tế |
| SEC-17 | Đội ngũ |
| SEC-18 | Liên hệ |
| SEC-19 | CTA |
| SEC-20 | Khuyến mãi |

## 6. Component Core (CMP) — Thành phần nhỏ

Tương tự Blocks, triển khai bằng HTML/CSS/JS.

| ID | Core |
| --- | --- |
| CMP-01 | Button |
| CMP-02 | Heading |
| CMP-03 | Paragraph |
| CMP-04 | Image |
| CMP-05 | Icon |
| CMP-06 | Product Card |
| CMP-07 | Article Card |
| CMP-08 | Service Card |
| CMP-09 | Input |
| CMP-10 | Select |
| CMP-11 | Checkbox |
| CMP-12 | Radio |
| CMP-13 | Tabs |
| CMP-14 | Accordion |
| CMP-15 | Modal |
| CMP-16 | Drawer |
| CMP-17 | Carousel |
| CMP-18 | Pagination |
| CMP-19 | Badge |
| CMP-20 | Toast |

## 7. Feature Core (FEA) — Chức năng website

Học theo tư duy Plugin: chức năng tách khỏi giao diện.

| ID | Core |
| --- | --- |
| FEA-01 | Tìm kiếm |
| FEA-02 | Bộ lọc sản phẩm |
| FEA-03 | Sắp xếp sản phẩm |
| FEA-04 | Product Gallery |
| FEA-05 | Product Zoom |
| FEA-06 | Product Variant |
| FEA-07 | Product Quick View |
| FEA-08 | Product Compare |
| FEA-09 | Wishlist |
| FEA-10 | Add to Cart |
| FEA-11 | Cart Management |
| FEA-12 | Checkout Interaction |
| FEA-13 | Form Validation |
| FEA-14 | Booking Form |
| FEA-15 | Quote Form |
| FEA-16 | Contact Form |
| FEA-17 | Contact Popup |
| FEA-18 | Related Products |
| FEA-19 | Recently Viewed |
| FEA-20 | Conversion Tracking Interface |

> AWPS chỉ xây phần frontend và giao diện tích hợp. Không mặc định xây hệ thống xử lý đơn hàng, thanh toán hay lưu trữ dữ liệu thật.

## 8. Design Core (DSG) — Hệ thống thiết kế

Học theo Global Styles và theme.json.

| ID | Core |
| --- | --- |
| DSG-01 | Color System |
| DSG-02 | Typography System |
| DSG-03 | Spacing System |
| DSG-04 | Grid System |
| DSG-05 | Responsive System |
| DSG-06 | Border & Radius |
| DSG-07 | Icon System |
| DSG-08 | Image Ratio System |
| DSG-09 | Accessibility |
| DSG-10 | Theme Variations |

## 9. Data Core (DAT) — Cấu trúc dữ liệu

Học theo Custom Fields, Post Meta.

| ID | Core |
| --- | --- |
| DAT-01 | Business Data |
| DAT-02 | Article Data |
| DAT-03 | Product Data |
| DAT-04 | Service Data |
| DAT-05 | Category Data |
| DAT-06 | Media Data |
| DAT-07 | SEO Metadata |
| DAT-08 | Navigation Data |
| DAT-09 | Global Configuration |
| DAT-10 | Editable Region Mapping |

## 10. Motion Core — Hiệu ứng (riêng AWPS)

| ID | Core |
| --- | --- |
| MOT-01 | Scroll Reveal |
| MOT-02 | Hover Effects |
| MOT-03 | Parallax |
| MOT-04 | Stagger Animation |
| MOT-05 | Page Transition |
| MOT-06 | Text Animation |
| MOT-07 | Micro-interaction |
| MOT-08 | Reduced Motion |

## 11. SEO Core — SEO kỹ thuật (riêng AWPS)

| ID | Core |
| --- | --- |
| SEO-01 | Metadata |
| SEO-02 | Canonical |
| SEO-03 | Schema Markup |
| SEO-04 | Sitemap |
| SEO-05 | Robots |
| SEO-06 | Internal Linking |
| SEO-07 | Semantic HTML |
| SEO-08 | Image SEO |

## 12. Delivery Core — Bàn giao (riêng AWPS)

| ID | Core |
| --- | --- |
| DEL-01 | HTML Package |
| DEL-02 | Design Documentation |
| DEL-03 | Editable Regions |
| DEL-04 | Asset Sources |
| DEL-05 | Placeholder Register |
| DEL-06 | Client Pending |
| DEL-07 | Preview Validation |
| DEL-08 | Delivery Checklist |

---

## Tổng hợp

| Nhóm | Prefix | Số lượng |
| --- | --- | --- |
| Content | CNT | 8 |
| Taxonomy | TAX | 8 |
| Layout | LAY | 22 |
| Global | GLB | 10 |
| Section | SEC | 20 |
| Component | CMP | 20 |
| Feature | FEA | 20 |
| Design | DSG | 10 |
| Data | DAT | 10 |
| Motion | MOT | 8 |
| SEO | SEO | 8 |
| Delivery | DEL | 8 |
| **Tổng** | | **152** |

> Một số nhóm có thể hợp nhất hoặc dùng chung implementation sau khi audit.

---

## Phân cấp giao diện (tư duy Flatsome UX Builder)

```
Website → Page Layout → Section → Row → Column → Component
```

Content, Data, Feature và Motion là các năng lực được gắn vào cấu trúc này.

---

## Ví dụ thực tế: Website có 1.000 sản phẩm

```
Product Content Core (CNT-02)
  → Tiêu chuẩn viết nội dung sản phẩm

Product Data Core (DAT-03)
  → Sản phẩm 001: dữ liệu riêng
  → Sản phẩm 002: dữ liệu riêng
  → ...
  → Sản phẩm 1000: dữ liệu riêng

Single Product Layout Core (LAY-07)
  → Gallery + Price + Description + Variants + Add to Cart + Related
  → 1.000 trang: khác dữ liệu, dùng chung cấu trúc
```

| Yêu cầu chỉnh sửa | Nơi sửa |
| --- | --- |
| Đổi giá một sản phẩm | Product Data (DAT-03) |
| Đổi nội dung một sản phẩm | Product Content (CNT-02) |
| Đổi layout tất cả sản phẩm | Product Layout (LAY-07) |
| Đổi hiệu ứng zoom ảnh | Product Gallery Feature (FEA-04) |
| Đổi màu toàn website | Design Tokens (DSG-01) |
| Đổi hotline toàn website | Global Configuration (DAT-09) |
| Đổi giao diện thẻ sản phẩm | Product Card Component (CMP-06) |

---

## Nguồn nghiên cứu chính thức

| Nguồn | Nội dung |
| --- | --- |
| WordPress Template Hierarchy | Phân loại bố cục trang |
| WordPress Theme Structure | Tổ chức thư viện giao diện |
| WordPress Template Parts | Thành phần dùng chung |
| WordPress Content Modeling | Post Types, Taxonomies, Custom Fields |
| WooCommerce Template Hierarchy | Kiến trúc trang thương mại điện tử |
| WooCommerce Product Taxonomies | Danh mục, thẻ, thuộc tính sản phẩm |

## Hướng nghiên cứu tiếp theo (PROPOSED)

| Nguồn tham chiếu | Năng lực AWPS cần học |
| --- | --- |
| WordPress | Kiến trúc website và quản lý nội dung |
| WooCommerce | Sản phẩm và chức năng E-commerce |
| Flatsome | Layout, Section, UX Block |
| Elementor | Component và hệ thống thiết kế |
| ACF / SCF | Cấu trúc dữ liệu linh hoạt |
| Rank Math / Yoast | Tiêu chuẩn và quy trình SEO |
| Waker | Chuẩn đầu ra và khả năng tích hợp |
