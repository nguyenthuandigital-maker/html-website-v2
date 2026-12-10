@AGENTS.md

## Riêng cho Claude Code

- Skill của repo nằm ở `.agents/skills/<ten>/SKILL.md`. Claude Code tự tìm Skill ở `.claude/skills/`, không tự tìm ở `.agents/skills/`. Khi làm việc của một phòng, đọc `governance/ROLES.md` để biết Skill nào, rồi mở đúng `SKILL.md` đó.
- Muốn Claude Code tự nhận Skill: tạo liên kết `.claude/skills` trỏ tới `.agents/skills` (trên Windows cần bật Developer Mode, hoặc chép thư mục và nhớ chép lại khi Skill đổi).
