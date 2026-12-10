# AWPS v2: Skill-first cho website HTML chuẩn Waker

Luồng: PO ra đầu bài, các nhóm Skill làm trong một chỗ làm việc chung, kiểm độc lập, PO nghiệm thu, IT đẩy gói HTML lên CMS Waker.

Trạng thái: KHUNG BAN ĐẦU, mọi thứ là PROPOSED cho đến khi PO duyệt trong `governance/DECISIONS.md`. Repo này chỉ chứa markdown. Không có script, không cài gì, không deploy.

## Đọc theo thứ tự

1. `AGENTS.md`: quy tắc cho AI, ngắn.
2. `governance/DECISIONS.md`: các quyết định PO đã duyệt, đã ủy quyền, còn UNKNOWN.
3. `governance/ROLES.md`: sáu nhóm Skill và ai báo cáo ai.
4. `departments/`: bảy phòng ban, vai CTO, các phòng chưa mở.
5. `.agents/skills/`: mỗi Skill một thư mục có `SKILL.md`.
6. `standards/README.md`: bộ tiêu chuẩn chuyên môn (SEO, nội dung, accessibility, hiệu năng, hình ảnh, thiết kế, e-commerce) và `standards/waker-handover.md`: chuẩn bàn giao Waker (nguồn PO cung cấp 02/12/2026).
7. `standards/product-scope.md`: phạm vi sản phẩm (có e-commerce giao diện, không backend).
8. `templates/`: mẫu đầu bài và các tệp đầu ra.
9. `library/`: thư viện Motion và Component (chưa có mã).
10. `tests/`: ca kiểm thử Skill bằng site giả.
11. `workspace-template/`: cấu trúc chỗ làm việc cho mỗi website mới.

Dùng được với Codex, Claude Code, Gemini CLI: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, Skill ở `.agents/skills/`. Đổi công cụ giữa chừng: `governance/SWITCHING-AI.md`.

Bắt đầu từ: `governance/WORKFLOW-END-TO-END.md` (quy trình một site), `governance/AI-OPERATING-PROTOCOL.md` (tư duy dùng AI), `governance/SUBAGENTS.md` (subagent và rà soát).

Muốn chỉnh content, motion, giao diện sau khi đã làm: xem `governance/CHANGE-REQUEST.md`.

## Quy ước

- Mỗi tệp đầu ra có đúng một Skill làm chủ. Skill khác chỉ đọc.
- Lỗi trả về Skill làm chủ tệp. Sửa xong chỉ kiểm lại vùng bị ảnh hưởng.
- Chưa biết thì ghi UNKNOWN. Không bịa giá, số liệu, giải thưởng, chứng nhận.
- Báo cáo ngắn: kết quả, bằng chứng, việc còn mở.
