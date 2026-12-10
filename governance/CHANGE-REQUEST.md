# Khi PO muốn chỉnh

PO nói bằng lời thường. AI ghi thành một dòng trong `workspace/<site>/80-changes.md`, chuyển cho đúng Skill làm chủ, chỉ sửa và kiểm lại phần bị ảnh hưởng. Không chạy lại cả quy trình, không viết báo cáo chuyển giao.

## Chỉnh cái gì thì ai sửa, và lan tới đâu

| PO muốn chỉnh | Skill làm chủ sửa | Tệp đổi | Lan sang | Kiểm lại |
| --- | --- | --- | --- | --- |
| Dữ kiện mới từ khách (địa chỉ, giá, thời gian) | brief-intake, rồi landing-page-content | `00-brief.md`, `20-content/` | html-build, vùng sửa, việc khách còn nợ | Q07, W01, W03 |
| Chữ một khối, một trang | landing-page-content | `20-content/<trang>.md` | html-build thay chữ đúng khối đó | W01, CT, khách duyệt lại chữ |
| Title, meta, từ khóa | landing-page-content (seo-research nếu đổi từ khóa chính) | `21-sitemap.md` | html-build cập nhật `<title>`, meta | SEO-05 đến SEO-10 |
| Giọng văn cả site | brand-guideline, rồi landing-page-content | `10-brand-guideline.md`, `20-content/` | html-build thay chữ | W01, CT |
| Motion một hiệu ứng (nhanh hơn, nhẹ hơn, bỏ) | motion-spec | `11-motion-spec.md` | html-build đổi biến motion trong `tokens.css` | A11Y-10, A11Y-11, PF-08 |
| Đổi mức motion (Cơ bản lên Chuẩn) | motion-spec | `11-motion-spec.md` | html-build thêm hoặc bỏ hiệu ứng | Như trên, cộng FE-07 |
| Màu, phông, khoảng cách | brand-guideline | `10-brand-guideline.md` | html-build đổi `tokens.css`; mọi khối dùng token đó | A11Y-01, A11Y-02 cho mọi cặp có token đó (nền sáng, nền tối, focus), DS |
| Bố cục một khối (đổi thứ tự, thêm, bỏ khối) | html-build | `40-site/<trang>.html` | Thêm khối có chữ mới thì Content viết chữ trước; ảnh mới thì Hình ảnh | `50-editable-regions.md` (W03), UX, A11Y |
| Ảnh | image-sourcing | `30-image-sources.md`, `images/` | html-build thay ảnh | W02, IMG, PF-01 nếu là ảnh hero |
| **Core Module dùng chung** (Footer, Header, khối Section lặp...) — PO gọi đúng tên Core, vd "sửa Core Footer" | Skill chủ ghi trong `library/core/REGISTRY.md` | `library/core/<nhom>/<core-id>/source.html` hoặc `schema.md` gốc → áp lại mọi trang trong cột "Dùng ở" | Mọi trang đang nhúng khối `<!-- CORE:<id> -->` đó; xem danh sách trong `REGISTRY.md` | **Q31** (AUTO — kiểm đồng bộ Core), cộng kiểm riêng cột "Kiểm lại" của từng khối bị ảnh hưởng |
| Thêm, bỏ trang | brief-intake ghi lại phạm vi, rồi seo-research | `00-brief.md`, `22-seo-plan.md` | Content, html-build, vùng sửa | Cả trang mới, W03, W04 |

## Hai quy tắc rút ra từ chạy thử vòng 1

- **Dữ kiện mới do khách đưa** (địa chỉ, thời gian, giá): brief-intake ghi vào `00-brief.md` trước, có nguồn và ngày, rồi Content mới dùng. Bộ kiểm đối chiếu số liệu với `00-brief.md`; bỏ bước này thì báo FAIL Q07.
- **Đổi màu token**: tính lại tương phản **mọi** cặp dùng token đó, kể cả vòng focus và chữ trên nền tối (chân trang, thanh gọi). Vòng 1: làm đậm màu nhấn khiến vòng focus trên nền tối tụt từ 3.08 xuống 2.18.
- **Đổi một khối dùng chung (CSS, điểm gãy màn hình, thành phần lặp lại trên nhiều trang)**: rà cả các khối dùng chung khác cùng vùng màn hình hoặc cùng điều kiện hiển thị, không chỉ khối được nêu tên. Vòng 3 (site 4 trang): nới điểm gãy hiện của thanh gọi nổi (`.mobile-cta`) từ 640px lên 900px kéo theo trùng lặp với nút gọi/báo giá ở đầu trang (`.header-actions`), vì khối đó không có quy tắc ẩn ở màn hẹp và không ai nhắc tới khi nêu yêu cầu.

## Cách làm một lần chỉnh

PO không cần nhớ tên Core. Ba cách đều được:

- **Gọi tên** (nếu nhớ): "sửa Core Footer, đổi thành 2 cột"
- **Miêu tả bằng lời**: "cái phần dưới cùng có số điện thoại, đổi thành 2 cột"
- **Chụp hình + miêu tả**: gửi ảnh chụp màn hình (hoặc khoanh vùng), kèm nói muốn chỉnh gì

AI tra cột "PO gọi thế nào cũng được" trong `library/core/REGISTRY.md` để khớp đúng Core. Không chắc → hỏi lại PO một câu trước khi sửa.

1. PO nói/chụp/miêu tả, ví dụ: "trang chủ, banner chữ dài quá, bỏ hiệu ứng nhấp nháy ở nút gọi, đưa khối dịch vụ lên trên khối giới thiệu".
2. AI tách thành từng dòng trong `80-changes.md`, mỗi dòng ghi Skill làm chủ (nếu là Core Module thì ghi luôn Core ID). Câu nào mơ hồ thì hỏi lại một lượt.
3. Skill làm chủ sửa tệp của mình trước; Skill phía sau chỉ sửa đúng chỗ bị ảnh hưởng.
4. Kiểm độc lập kiểm lại đúng các mục trong cột "Kiểm lại", không kiểm cả site.
5. Đẩy lại bản xem thử nếu đã có; gói bàn giao cập nhật nếu đã giao.
6. PO xem, đóng dòng.

Đổi chữ sau khi khách đã duyệt thì khách phải duyệt lại (W01). Đổi khối thì phải cập nhật danh sách vùng sửa (W03), nếu không IT sẽ trả gói.
