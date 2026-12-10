# AGENTS.md

Quy tắc cho mọi AI làm việc trong repo này. Giữ ngắn; chi tiết nằm ở `governance/` và `.agents/skills/`.

1. Tài liệu là ngữ cảnh, không phải quyền thực thi. Việc nào cần quyền chạy, cài, deploy, xóa phải qua cổng (`governance/GATES.md`, `governance/SECURITY.md`).
2. Giai đoạn hiện tại: viết và sửa tệp trong workspace của site. Chỉ được chạy hai thứ ở mức L1: `python -I tests/check_package.py` (chỉ đọc tệp) và lệnh git cục bộ để checkpoint (`status`, `diff`, `add`, `commit`, `tag`). Không chạy script khác, không cài dependency, không deploy, không gọi mạng ngoài danh sách cho phép.
3. Không sửa repo AWPS cũ (AWPS 0.1.1-pilot) và không sửa thư mục `workspace/` của site khác.
4. Mỗi tệp có một chủ (xem `workspace-template/OWNERS.md`). Chỉ chủ mới sửa. Thấy lỗi ở tệp người khác thì ghi lỗi trả về chủ, kèm tệp và dòng.
5. Phân biệt rõ: PO_REQUIREMENT (PO yêu cầu), APPROVED (đã duyệt), PROPOSED (đề xuất), UNKNOWN (chưa biết). Không biến PROPOSED thành APPROVED.
6. Không quyết thay PO các việc ghi UNKNOWN trong `governance/DECISIONS.md` (ngân sách, người đóng vai, chính sách dữ liệu lâu dài, quyền đẩy link).
7. Không bịa dữ kiện kinh doanh. Thiếu thì để trống, ghi vào `51-placeholder-register.md` hoặc `52-client-pending.md`.
8. Nạp ngữ cảnh theo lớp L0 đến L5 (`standards/session-context-state.md`): `AGENTS.md` → khối trạng thái `01-status.md` → task → `.agents/skills/INDEX.md` → đúng một `SKILL.md` → tệp trong `allowed_scope`. Không quét cả repo, không đọc lịch sử chat.
   - Mặc định KHÔNG tự đọc (chỉ đọc khi đúng Skill đang làm yêu cầu, hoặc PO/bước L5 Điều tra yêu cầu): `README.md`, `departments/`, `library/`, `templates/`, `tests/`, bất kỳ `standards/*.md` ngoài tệp đúng Skill trỏ tới.
   - Không chạy lệnh liệt kê toàn repo (`ls -R`, `find .`, `tree`) trừ khi được yêu cầu rõ; dùng đúng đường dẫn đã biết từ `INDEX.md`/`OWNERS.md`.
   - Site mới: đọc `governance/WORKFLOW-END-TO-END.md` rồi bắt đầu bước 1, không đọc hết `governance/` trước. Site đang làm (resume): chỉ đọc khối trạng thái `01-status.md`, theo `STD-RECOVERY` trong `standards/session-context-state.md` §6.
   - Mẫu lời mở phiên copy-paste theo từng tình huống: `templates/session-start-prompts.md`.
9. Báo cáo theo `standards/report-format.md`, ngắn.
10. Dừng và hỏi PO khi: đầu bài mâu thuẫn, cần quyền vượt phạm vi, dữ liệu khách nhạy cảm, hoặc việc không thể hoàn tác.
11. Checkpoint sau mỗi task đạt tự kiểm (commit, tag `cp/<task>-v<n>`). Trước khi dừng phiên: cập nhật khối trạng thái. Khi tiếp tục: làm đúng quy trình Resume, có thay đổi ngoài `allowed_scope` thì BLOCKED.
12. Chọn chế độ FAST, STANDARD, ADVANCED theo `governance/AI-OPERATING-PROTOCOL.md`; kiểm độc lập dùng subagent theo `governance/SUBAGENTS.md`.
