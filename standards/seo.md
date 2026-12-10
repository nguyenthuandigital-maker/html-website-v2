# Tiêu chuẩn SEO

Nguồn: Google Search Central (SEO Starter Guide, Title links, Snippets, Images, Structured data guidelines, Ecommerce structured data, Creating helpful content). Checklist nội bộ của PO ở `.agents/skills/landing-page-content/references/seo-checklist.md`.

Lưu ý Waker: bản xem thử trên Vercel bắt buộc có `noindex, nofollow`; title, meta mỗi trang nằm trong sơ đồ trang và được nhập vào Waker. Phần SEO trên site thật do Waker quyết. Vì vậy các mục dưới đây là chuẩn cho nội dung và HTML trong gói, không phải để kiểm index trên preview.

## 1. Cấu trúc site và URL

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| SEO-01 | Mỗi trang phục vụ một cụm từ khóa chính và một search intent; không hai trang tranh cùng từ khóa | BẮT BUỘC |
| SEO-02 | Tên tệp, URL chữ thường không dấu, nối gạch ngang, mô tả nội dung (`dich-vu-cuu-ho.html`) | BẮT BUỘC (Waker) |
| SEO-03 | Liên kết nội bộ dùng thẻ `<a href>` thật, không dùng sự kiện JS để chuyển trang | BẮT BUỘC |
| SEO-04 | Điều hướng có breadcrumb ở trang cấp 2 trở xuống khi site có hơn một cấp | KHUYẾN NGHỊ |

## 2. Title và meta description

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| SEO-05 | Mỗi trang có `<title>` riêng, mô tả đúng nội dung, không chung chung kiểu "Trang chủ" | BẮT BUỘC |
| SEO-06 | Không nhồi từ khóa trong title; không lặp một cụm nhiều lần | BẮT BUỘC |
| SEO-07 | Từ quan trọng phân biệt trang đặt đầu title; tên thương hiệu đặt cuối | KHUYẾN NGHỊ |
| SEO-08 | Title gọn: Google không giới hạn độ dài nhưng sẽ cắt theo bề ngang màn hình; dùng khoảng 50 đến 60 ký tự làm mốc | KHUYẾN NGHỊ |
| SEO-09 | Mỗi trang có meta description riêng, tóm tắt đúng trang, có lời mời hành động | BẮT BUỘC |
| SEO-10 | H1 duy nhất mỗi trang, khớp ý với title | BẮT BUỘC |

## 3. Nội dung và E-E-A-T

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| SEO-11 | Nội dung viết cho người đọc trước (people-first), theo `content.md` | BẮT BUỘC |
| SEO-12 | Thể hiện kinh nghiệm thật: ảnh thật, dự án thật, quy trình thật của khách khi có | KHUYẾN NGHỊ |
| SEO-13 | Có trang hoặc khối giới thiệu doanh nghiệp, thông tin liên hệ rõ, dễ tìm | BẮT BUỘC |
| SEO-14 | Câu hỏi thường gặp dạng hỏi, đáp ngay bên dưới (answer-first) | KHUYẾN NGHỊ |
| SEO-14b | Điều kiện huỷ-ngang (veto): tác giả ẩn danh cho nội dung dạng tư vấn sức khoẻ/tài chính/pháp lý, hoặc có nhận định không nguồn, hoặc có liên kết tiếp thị không ghi rõ — chặn không cho qua dù các điểm khác đạt, không chỉ trừ điểm | BẮT BUỘC |

## 4. Hình ảnh cho SEO

Xem `images.md`: ảnh nội dung dùng thẻ `<img>` (Google không index ảnh nền CSS), alt mô tả, tên tệp mô tả, không nhồi từ khóa vào alt.

## 5. Structured data

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| SEO-15 | Dùng JSON-LD | KHUYẾN NGHỊ |
| SEO-16 | Chỉ đánh dấu nội dung hiện trên trang; dữ liệu trong JSON-LD phải khớp chữ trên trang | BẮT BUỘC nếu dùng |
| SEO-17 | Doanh nghiệp có địa điểm: `LocalBusiness` (hoặc loại con); site bán hàng: `Product`, `BreadcrumbList`, `Organization` | KHUYẾN NGHỊ |
| SEO-18 | Không đưa giá, đánh giá, sao giả vào structured data | BẮT BUỘC |

UNKNOWN: Waker có giữ JSON-LD trong gói HTML khi dựng theme hay tự sinh. Cần hỏi IT trước khi viết JSON-LD cho site thật (thêm vào việc còn mở).

## 6. GEO — tối ưu cho công cụ trả lời bằng AI (ChatGPT, Gemini, Google AI Overviews, Perplexity)

GEO (Generative Engine Optimization) khác SEO cổ điển: mục tiêu không chỉ là xếp hạng, mà là được các mô hình AI **trích dẫn** khi trả lời. Các mục dưới học lại từ nhiều kho Skill SEO/GEO mã nguồn mở đã rà (xem `governance/DECISIONS.md` D-032) — không phải quy tắc Google chính thức, trừ khi ghi rõ nguồn Google.

| ID | Yêu cầu | Mức |
| --- | --- | --- |
| SEO-19 | Mỗi trang quan trọng có một "khối trả lời" tự đủ nghĩa gần đầu trang (trong khoảng 30% đầu nội dung): câu mở kiểu định nghĩa ("X là..."), dài khoảng 130-170 chữ, ít đại từ mơ hồ, có ít nhất một số liệu hoặc tên riêng cụ thể nếu có thật | KHUYẾN NGHỊ |
| SEO-20 | Phân biệt rõ hai loại bot AI trong `robots.txt`/tư duy khi viết: bot **huấn luyện** (GPTBot, Google-Extended, CCBot, Applebot-Extended) khác bot **tìm-trích dẫn** (OAI-SearchBot, Googlebot, PerplexityBot, Applebot, Claude-SearchBot). Chặn bot huấn luyện không làm mất khả năng được trích dẫn nếu bot tìm-trích dẫn vẫn được phép | KHUYẾN NGHỊ |
| SEO-21 | Vẫn tạo `llms.txt` cho site (PO quyết định giữ, 10/12/2026): tóm tắt trang, dịch vụ chính, dữ kiện cốt lõi bằng Markdown gọn ở `/llms.txt`. Ghi rõ với khách/IT đây không có bằng chứng Google dùng để xếp hạng hay xét trích dẫn (Google Search Central nói không ảnh hưởng tới xếp hạng/hiển thị) — tạo vì có thể giúp một số công cụ AI khác đọc nhanh hơn, không phải vì lợi ích SEO đã xác nhận. Không thay thế SEO-01 đến SEO-18 | KHUYẾN NGHỊ |
| SEO-22 | Nhất quán thực thể thương hiệu: tên, logo, số điện thoại, `@id` trong JSON-LD phải giống nhau giữa các trang trong cùng site; hồ sơ mạng xã hội/Wikipedia (nếu khách có) nên khớp tên và thông tin với site | KHUYẾN NGHỊ |
| SEO-23 | Loại schema.org đã bị Google ngừng hỗ trợ rich result thì không đề xuất dùng mới (xem danh sách dưới); kiểm tra lại định kỳ vì danh sách này đổi theo thời gian | BẮT BUỘC khi chọn loại schema mới |

Danh sách schema cần tránh (ghi theo thời điểm rà 12-2026, phải kiểm tra lại trước khi dùng vì Google có thể đổi): `FAQPage` rich result bị Google rút cho mọi site (hiệu lực 2026-05-07, vẫn có thể dùng JSON-LD nhưng đừng kỳ vọng rich result); `HowTo` rich result đã gỡ 2023; `SpecialAnnouncement` ngừng hỗ trợ từ tháng 7/2025.

## 7. Phân tích đối thủ có cấu trúc (cho `seo-research`)

Khi ghi "đối thủ đã xem, điều nên học, điều nên tránh" (xem `seo-research/SKILL.md`), phân loại khoảng trống của đối thủ theo một trong năm nhóm thay vì ghi chung chung: (1) đoạn quá sơ sài, (2) nhận định không có nguồn, (3) thiếu góc nhìn (vd thiếu phần giá, thiếu phần bảo hành), (4) thông tin đã cũ, (5) thiếu cấu trúc (không có mục lục, không chia bước rõ). Mỗi mục ghi thêm mức ưu tiên (cao/vừa/thấp) nếu AWPS định khai thác khoảng trống đó cho khách.

## 8. Việc cần công cụ, hiện UNKNOWN (không tự đánh giá bằng mắt)

Các mục sau cần công cụ có dữ liệu thật (Search Console, CrUX, công cụ theo dõi thứ hạng, công cụ backlink...); AWPS hiện không có quyền truy cập các công cụ này khi dựng site, nên **không tự chấm hay tự khẳng định** các mục này đạt hay không đạt — ghi UNKNOWN, để khách hoặc IT tự kiểm bằng công cụ của họ nếu cần: Core Web Vitals theo dữ liệu người dùng thật (field data, khác với đo bằng Lighthouse một lần), đối chiếu canonical trên Google Search Console, phát hiện từ khóa giẫm nhau (cannibalization) theo trùng lặp top-10 kết quả tìm kiếm thật, có được AI Overviews trích dẫn hay không theo từ khóa cụ thể, phân tích liên kết trỏ về (backlink) và độ uy tín tên miền.

## 9. Kiểm nhanh trước khi giao

- [ ] Sơ đồ trang đủ URL, từ khóa chính, title, meta cho mọi trang
- [ ] Không trùng title, không trùng meta, không trùng từ khóa chính giữa các trang
- [ ] Một H1 mỗi trang
- [ ] Liên kết nội bộ là `<a href>`
- [ ] Ảnh nội dung có alt
- [ ] Trang quan trọng có khối trả lời tự đủ nghĩa gần đầu trang (SEO-19)
- [ ] Không đề xuất loại schema đã bị Google ngừng hỗ trợ (SEO-23)
- [ ] Có `llms.txt` ở gốc gói, chỉ lấy dữ kiện từ nội dung đã viết (SEO-21)
