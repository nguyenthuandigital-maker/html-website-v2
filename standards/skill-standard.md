# Chuẩn Skill

Dùng định dạng Agent Skills: mỗi Skill một thư mục `.agents/skills/<name>/SKILL.md`.

Frontmatter bắt buộc: `name` (chữ thường, gạch ngang, trùng tên thư mục) và `description` (khi nào dùng). Khuyến nghị thêm: `license` (giấy phép nội dung Skill, vd `proprietary` hoặc tên giấy phép đã rà), `compatibility` (môi trường/điều kiện cần có, tối đa ~500 ký tự, vd "cần tệp 00-brief.md đã đủ"). Tùy chọn: `metadata` (chuỗi sang chuỗi). Các trường riêng của AWPS (tệp chủ, đầu vào, đầu ra, dừng khi) đặt trong thân, không đặt trong frontmatter. Nguồn: agentskills.io `docs/specification.mdx` (bảng frontmatter hợp lệ).

Lý do giữ `SKILL.md` ngắn: AI chỉ nạp `name` và `description` lúc đầu, đọc thân khi việc khớp, và chỉ mở `references/` khi cần (progressive disclosure: Discovery → Activation → Execution). Vì vậy `description` phải nói rõ làm gì và khi nào dùng; tránh câu chung chung như "xử lý dữ liệu", và nói thẳng cả trường hợp **không** dùng khi dễ nhầm với Skill khác. Nguồn: agentskills.io; Anthropic `anthropics/skills` (`skills/skill-creator/SKILL.md`).

Thân `SKILL.md` gồm: Mục đích, Khi dùng và không dùng, Đầu vào, Cách làm, Đầu ra (tệp chủ), Tiêu chuẩn, **Lý do hay viện cớ để bỏ qua** (bảng cớ → sự thật), **Dấu hiệu cảnh báo** (tự hỏi trước khi báo xong), Tự kiểm, Dừng khi. Giữ dưới khoảng 500 dòng (phần dài chuyển sang `references/`); mỗi Skill nên gọn trong khoảng 60-100 dòng ở thân chính.

## Vì sao có hai mục mới (Lý do viện cớ, Dấu hiệu cảnh báo)

Một quy tắc viết dạng "không được bịa số liệu" rất dễ bị lách khi có áp lực thật (khách giục giao sớm, thiếu một dữ kiện nhỏ, task tưởng chừng đơn giản). Cách chống lách hiệu quả hơn là: (1) viết sẵn ra những lý do hay được viện ra để bỏ qua quy tắc, kèm sự thật phản bác; (2) cho AI một danh sách câu tự hỏi ngắn để tự bắt mình giữa chừng. Hai mục này không thay thế Tự kiểm (Tự kiểm là kiểm *kết quả*; hai mục mới là kiểm *tư duy* ngay khi đang làm). Nguồn: obra/superpowers `skills/writing-skills/SKILL.md` (RED-GREEN-REFACTOR cho tài liệu quy trình, bảng cớ→sự thật, "Red Flags"); addyosmani/agent-skills `docs/skill-anatomy.md` (mục "Common Rationalizations", "Red Flags" là chuẩn bắt buộc); Quegenx/agent-skills (mục "Gotchas", mẫu sai→đúng).

Viết "Lý do viện cớ" theo khuôn: **Cớ** (câu sẽ tự nói với mình) → **Sự thật** (vì sao cớ đó sai trong trường hợp AWPS). Không viết chung chung; lấy từ lỗi thật đã gặp khi chạy thử nếu có (mục "Lỗi đã gặp khi chạy thử" cũ có thể gộp vào đây).

Viết "Dấu hiệu cảnh báo" dạng câu hỏi ngắn, trả lời được có/không, hỏi ngay trước khi đánh dấu Skill xong — không phải quy tắc dài dòng.

## Thứ tự ưu tiên khi hướng dẫn mâu thuẫn

Khi brief, brand-guideline, tiêu chuẩn và thói quen chung đá nhau, theo thứ tự: (1) yêu cầu rõ của PO/khách trong phiên này → (2) dữ kiện đã xác nhận (ảnh thật, số liệu có nguồn) → (3) tiêu chuẩn trong `standards/` đúng bản đang dùng → (4) quyết định đã ghi trong `governance/DECISIONS.md` cho site tương tự → (5) mẫu đã dùng ở site khác cùng ngành → (6) thói quen chung/kinh nghiệm. Việc không giải quyết được ở bước nào thì dừng, hỏi PO, không tự chọn tiếp xuống bước sau. Nguồn: Quegenx/agent-skills (`skill-authoring`, trích dẫn thứ tự "Decision Authority" của Vercel).

## Ranh giới giữa các Skill

Mỗi Skill nói rõ việc nào **không** làm và Skill nào làm việc đó, ngay trong "Khi dùng". Ví dụ: `motion-spec` không viết mã (việc của `html-build`); `brand-guideline` không chọn hiệu ứng (việc của `motion-spec`). Khi thêm Skill mới, kiểm không trùng phạm vi với Skill đã có; trùng thì sáp nhập hoặc chia lại ranh giới, không để hai Skill cùng làm một việc. Nguồn: jakubkrehel/skills (ranh giới `better-accessibility` so với `better-colors`, `better-motion`).

## Thử trước khi chốt (kiểm nhẹ, không cần hệ thống lớn)

Trước khi một Skill mới hoặc sửa lớn được PO duyệt, thử nhanh 2-3 tình huống thật có thể gặp (kể cả tình huống có áp lực: khách giục, thiếu dữ kiện, deadline gấp) và xem Skill có giữ đúng quy tắc không. Ghi lại tình huống và kết quả vào `governance/DECISIONS.md` hoặc `90-lessons.md` của site thử. Không cần phần mềm chấm điểm tự động; một người đọc kỹ kết quả là đủ ở quy mô hiện tại của AWPS. Nguồn: anthropics/skills (`skill-creator`, vòng lặp viết-thử-sửa); addyosmani/agent-skills (ba tầng kiểm, tầng "Behavioral" tương ứng cách làm này); obra/superpowers ("NO SKILL WITHOUT A FAILING TEST FIRST", áp dụng tinh thần, không áp dụng nguyên văn vì AWPS chưa có hạ tầng eval tự động).

## Yêu cầu mỗi Skill

| ID | Yêu cầu |
| --- | --- |
| SS-01 | Một mục đích rõ |
| SS-02 | Kiểm đủ đầu vào trước khi làm |
| SS-03 | Không bịa; thiếu thì UNKNOWN |
| SS-04 | Tham chiếu đúng chuẩn và phiên bản |
| SS-05 | Dùng lại tài sản đã có trước khi tạo mới |
| SS-06 | Đầu ra đúng tệp chủ và phạm vi |
| SS-07 | Tự kiểm trước khi báo xong |
| SS-08 | Không vượt quyền |
| SS-09 | Nạp ngữ cảnh tối thiểu |
| SS-10 | Lỗi: thử lại có giới hạn, rồi dừng |
| SS-11 | Có phiên bản và ghi thay đổi |
| SS-12 | Tiêu chí kiểm thử được |
| SS-15 | Có mục "Lý do viện cớ" và "Dấu hiệu cảnh báo" trong thân Skill |
| SS-16 | Nói rõ ranh giới với Skill liền kề (việc không làm, Skill nào làm) |

SS-13 (observability) và SS-14 (recovery) chỉ áp dụng khi mở Runtime.

Các yêu cầu trên là đề xuất, chưa phải chính sách đã duyệt.

## Nguồn tham khảo đã rà (12-2026)

Các mẫu trên được học lại (không chép nguyên văn) từ các kho Agent Skill mã nguồn mở sau, đọc chỉ để lấy phương pháp, không chạy script của kho nào: `anthropics/skills` (giấy phép theo từng Skill con, phần lớn Apache-2.0), `obra/superpowers` (MIT), `addyosmani/agent-skills` (MIT), `agentskills/agentskills` — đặc tả agentskills.io (Apache-2.0/CC-BY-4.0), `janestreet/agent_skills` (MIT), `Quegenx/agent-skills` (chưa rõ giấy phép — chỉ học cách làm, không trích nguyên văn), `jakubkrehel/skills` (MIT), `voltagent/awesome-design-md` (MIT). Xem chi tiết và còn những gì chưa áp dụng ở `governance/DECISIONS.md` (từ D-031).
