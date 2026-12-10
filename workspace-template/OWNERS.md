# Chủ của từng tệp

Mỗi tệp một chủ. Skill khác chỉ đọc. Thấy lỗi thì trả về chủ kèm tệp và dòng; chủ sửa, rồi chỉ kiểm lại vùng bị ảnh hưởng.

| Tệp | Skill làm chủ |
| --- | --- |
| `00-brief.md` | brief-intake |
| `01-status.md` | mỗi Skill chỉ sửa dòng của mình |
| `10-brand-guideline.md` | brand-guideline |
| `11-motion-spec.md` | motion-spec |
| `20-content/` | landing-page-content |
| `21-sitemap.md` | landing-page-content |
| `22-seo-plan.md` | seo-research |
| `30-image-sources.md`, `images/` | image-sourcing |
| `40-site/` (gồm `tokens.css`, trang bán hàng) | html-build, ecommerce-frontend |
| `50-editable-regions.md` | html-build |
| `51-placeholder-register.md` | html-build |
| `52-client-pending.md` | waker-package |
| `60-delivery/` | waker-package |
| `70-qa/qa-report.md` | waker-compliance-check |
| `80-changes.md` | PO nói, AI ghi; mỗi Skill chỉ cập nhật trạng thái dòng của mình |
| `90-lessons.md` | PO (người) |
