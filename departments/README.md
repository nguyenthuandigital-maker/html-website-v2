# Phòng ban

Phòng ban là nhóm Skill, không phải agent chạy thường trực. Mỗi phòng ban báo cáo trực tiếp PO. Một phiên AI có thể làm nhiều phòng ban, miễn không vừa dựng vừa kiểm cùng một gói.

| Phòng ban | Tệp | Trạng thái |
| --- | --- | --- |
| Đầu bài | `dau-bai.md` | Mở |
| Brand và Motion | `brand-motion.md` | Mở |
| Content và SEO | `content.md` | Mở |
| Hình ảnh | `hinh-anh.md` | Mở |
| Dựng web (gồm UI/UX và Frontend) | `dung-web.md` | Mở |
| Bàn giao Waker | `ban-giao.md` | Mở |
| Kiểm độc lập (QA, QC, Security Audit) | `kiem-doc-lap.md` | Mở |
| CTO | `cto.md` | Vai người, chưa chỉ định |
| Business, Marketing, Backend, IT/DevOps | `chua-mo.md` | Chưa mở |

Skill để chung một thư mục `.agents/skills/` thay vì chia theo phòng (`ui-ux/skills/...`), vì công cụ AI tìm Skill trong một thư mục; tệp phòng ban ghi phòng nào dùng Skill nào. Kiến thức, chuẩn, mẫu, kiểm thử dùng chung ở `standards/`, `library/`, `templates/`, `tests/`.

Mỗi tệp phòng ban ghi: vai trò, Skill, tệp chủ, chuẩn tham chiếu, khi nào trả việc về phòng khác.
