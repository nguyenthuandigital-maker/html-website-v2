# Subagent: khi nào dùng và kiểm soát thế nào

Subagent là một phiên AI phụ có ngữ cảnh riêng, do phiên chính giao việc và nhận lại kết quả. Codex, Claude Code, Gemini CLI, Cursor đều có. Trong AWPS, subagent là cách rẻ nhất để có **kiểm độc lập** (D-006) và để **giữ ngữ cảnh phiên chính gọn**.

## 1. Dùng khi nào

| Dùng | Ví dụ |
| --- | --- |
| Kiểm độc lập (bắt buộc cho STANDARD, ADVANCED) | Reviewer đọc gói, chạy `waker-compliance-check`, không thấy quá trình dựng |
| Nghiên cứu đọc nhiều | Đọc 10 trang đối thủ cho `seo-research`, trả về bảng tóm tắt |
| Việc độc lập chạy song song, chỉ đọc | Một subagent kiểm SEO, một subagent kiểm accessibility trên cùng gói |

| Không dùng | Lý do |
| --- | --- |
| Việc FAST (sửa chữ, đổi màu) | Tốn hơn tự làm |
| Hai subagent cùng sửa một tệp | Phá quy tắc một tệp một chủ, dễ ghi đè nhau |
| Chuỗi việc phụ thuộc chặt (brand xong mới dựng) | Phải chờ nhau, không lợi gì |
| Subagent gọi tiếp subagent | Mất kiểm soát; đặt độ sâu tối đa 1 |

## 2. Năm quy tắc kiểm soát

1. **Giao việc rõ**: mỗi lần giao gồm mục tiêu, tệp được đọc, tệp được viết (nếu có), tiêu chí đạt, định dạng trả về theo `standards/report-format.md`.
2. **Quyền tối thiểu**: reviewer và researcher chỉ đọc. Subagent sản xuất chỉ viết tệp chủ của đúng Skill được giao.
3. **Độc lập thật**: reviewer chỉ nhận yêu cầu gốc (`00-brief.md`, `standards/`) và sản phẩm (`60-delivery/`), không nhận lời giải thích hay báo cáo của người dựng. Hai agent cùng model không tự đảm bảo độc lập; ưu tiên kiểm bằng phép kiểm xác định (đếm, so khớp, đọc mã) hơn là nhận xét.
4. **Giới hạn**: tối đa 1 tầng, tối đa 3 subagent chạy cùng lúc, mỗi subagent tối đa 2 lần thử lại; quá thì dừng và báo.
5. **Phiên chính chịu trách nhiệm**: phiên chính đọc kết quả, đối chiếu bằng chứng, rồi mới ghi vào `70-qa/qa-report.md` hay `01-status.md`. Không chép nguyên văn báo cáo subagent thành PASS.

## 3. Ba subagent chuẩn của AWPS

| Tên | Việc | Quyền | Đầu vào | Trả về |
| --- | --- | --- | --- | --- |
| `awps-reviewer` | Kiểm độc lập gói theo W01 đến W07 và mục BẮT BUỘC trong `standards/` | Chỉ đọc | `00-brief.md`, `60-delivery/`, `standards/`, `governance/GATES.md` | Bảng PASS, FAIL, BLOCKED, NOT TESTED kèm tệp, dòng, Skill chủ |
| `awps-researcher` | Nghiên cứu đối thủ, từ khóa, tài liệu chuẩn | Chỉ đọc, được tìm web nếu công cụ cho phép | Câu hỏi cụ thể | Tóm tắt ngắn, có nguồn, phân biệt sự thật và suy luận |
| `awps-change-impact` | Từ một yêu cầu chỉnh, liệt kê tệp, Skill, mục cần kiểm lại | Chỉ đọc | Lời PO, `CHANGE-REQUEST.md`, workspace site | Các dòng cho `80-changes.md` |

## 4. Tệp định nghĩa theo từng công cụ

Nội dung chuẩn nằm ở tệp này; các tệp dưới chỉ là vỏ trỏ về đây, để sửa một chỗ là đủ.

| Công cụ | Thư mục | Ghi chú |
| --- | --- | --- |
| Claude Code | `.claude/agents/*.md` | Giới hạn công cụ bằng trường `tools` |
| Codex | `.codex/agents/*.toml` | Đặt chế độ chỉ đọc bằng cấu hình sandbox của agent; kiểm tên trường theo tài liệu Codex bản đang dùng |
| Gemini CLI | `.gemini/agents/*.md` | Kiểm trường frontmatter theo tài liệu Gemini CLI bản đang dùng |

Các tệp vỏ chưa được thử chạy (giai đoạn hiện tại không chạy công cụ). Lần đầu dùng: gọi thử với một site giả, kiểm subagent có thật sự chỉ đọc không.
