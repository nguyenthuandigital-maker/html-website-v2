# ROLES

Sáu nhóm Skill báo cáo trực tiếp PO. Nhóm là tập Skill, không phải agent cố định. CTO giữ cổng kỹ thuật và bảo mật. Kiểm độc lập do người hoặc phiên AI khác người dựng.

| Nhóm | Skill | Tệp chủ |
| --- | --- | --- |
| Đầu bài | `brief-intake` | `00-brief.md` |
| Brand và Motion | `brand-guideline`, `motion-spec` | `10-brand-guideline.md`, `11-motion-spec.md` |
| Content và SEO | `seo-research`, `landing-page-content` | `22-seo-plan.md`, `20-content/`, `21-sitemap.md` |
| Hình ảnh | `image-sourcing` | `30-image-sources.md`, `images/` |
| Dựng web | `html-build`, `ecommerce-frontend` | `40-site/`, `50-editable-regions.md`, `51-placeholder-register.md` |
| Bàn giao Waker | `waker-package` | `52-client-pending.md`, `60-delivery/` |
| Kiểm độc lập | `waker-compliance-check` | `70-qa/qa-report.md` |

## Thứ tự

`brief-intake` → `seo-research` → `brand-guideline` và `motion-spec` → `landing-page-content` → `image-sourcing` → `html-build` → `waker-package` → `waker-compliance-check` → PO nghiệm thu → IT đẩy lên CMS.

Mỗi Skill cập nhật dòng của mình trong `01-status.md`; PO xem bảng này thay cho báo cáo của PD.

Skill sau đọc thẳng tệp chủ của Skill trước. Không viết báo cáo chuyển giao.

## Vai người

| Vai | Ai | Trạng thái |
| --- | --- | --- |
| PO | Anh (người) | Quyền cao nhất |
| CTO | UNKNOWN (U-002) | Cổng kỹ thuật và bảo mật |
| QA, QC | UNKNOWN (U-002) | Khác người dựng |
| IT | Do PO chỉ định | Nhận gói, dựng theme, đẩy lên CMS |
| Fago QA | Theo chuẩn Waker | Bấm thử từng vùng sau khi dựng theme |

Backend và IT/DevOps chưa mở. Chỉ thêm khi có site cần tính năng động.
