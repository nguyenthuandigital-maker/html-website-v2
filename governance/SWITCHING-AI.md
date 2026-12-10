# Đổi công cụ AI giữa chừng (Codex, Claude Code, Gemini CLI)

Repo dùng hai chuẩn mở để mọi công cụ đọc được: `AGENTS.md` (quy tắc chung) và Agent Skills (`SKILL.md`). Trạng thái công việc nằm trong tệp, không nằm trong lịch sử chat, nên công cụ mới đọc tệp là nắm được.

## Mỗi công cụ đọc gì

| Công cụ | Quy tắc chung | Skill |
| --- | --- | --- |
| Codex | `AGENTS.md` | Tự tìm ở `.agents/skills/` |
| Claude Code | `CLAUDE.md` (nhập `@AGENTS.md`) | Tự tìm ở `.claude/skills/`; repo hướng dẫn đọc `.agents/skills/` qua `CLAUDE.md` |
| Gemini CLI | `GEMINI.md` (nhập `@./AGENTS.md`) | Tự tìm ở `.agents/skills/` |
| Cursor | `AGENTS.md` | Tự tìm ở `.agents/skills/` |
| Antigravity | `AGENTS.md` | Tự tìm ở `.agents/skills/` |
| GitHub Copilot | `AGENTS.md` | Tự tìm ở `.agents/skills/` |

Công cụ khác: nếu đọc `AGENTS.md` và chuẩn Agent Skills thì dùng được; nếu không, câu mở đầu dưới đây vẫn đủ để nó tự đọc tệp.

## Quy tắc để đổi công cụ không mất việc

1. Trước khi dừng (sắp hết token, hết phiên): cập nhật dòng của mình trong `01-status.md` và dòng đang làm trong `80-changes.md`, ghi rõ đang dở ở tệp nào, bước nào.
2. Sửa xong một tệp mới sang tệp khác; không để nhiều tệp sửa dở.
3. Dùng git: commit sau mỗi bước xong. Hết token giữa chừng thì công cụ mới xem `git status` và `git diff` để biết chỗ dở.
4. Công cụ mới bắt đầu bằng: đọc `AGENTS.md`, `01-status.md`, `80-changes.md` của site, rồi chỉ mở tệp của Skill đang làm. Không đọc lại toàn bộ repo.
5. Không có gì quan trọng chỉ nằm trong chat. Quyết định của PO ghi vào `governance/DECISIONS.md` hoặc `00-brief.md`.

## Câu mở đầu khi chuyển sang công cụ mới

"Đọc AGENTS.md, rồi đọc workspace/<ten-site>/01-status.md và 80-changes.md. Tiếp tục đúng bước đang dở, không làm lại phần đã xong."

## Subagent

Mỗi công cụ để định nghĩa subagent ở thư mục riêng (`.claude/agents/`, `.codex/agents/`, `.gemini/agents/`); repo có sẵn ba subagent cho cả ba, cùng trỏ về `governance/SUBAGENTS.md`.

## Khác biệt còn lại

- Mỗi model viết văn, dựng giao diện khác nhau một chút; vì vậy chất lượng do tiêu chuẩn trong `standards/` và kiểm độc lập giữ, không dựa vào model.
- Lệnh và quyền chạy của từng công cụ khác nhau; giai đoạn hiện tại chỉ viết markdown nên chưa ảnh hưởng.
