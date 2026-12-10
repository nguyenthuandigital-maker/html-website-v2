# Tổng hợp 3 vòng chạy thử AWPS v2

Ngày 10/12/2026. Ba vòng: vòng 1 và 2 cùng đầu bài landing page cứu hộ xe (một trang), vòng 3 đầu bài khác hẳn (site doanh nghiệp 4 trang, form 7 trường). Nguồn chi tiết: `tests/results/2026-12-10-vong-1-landing.md`, `-vong-2-landing.md`, `-vong-3-doanh-nghiep.md`.

## Bảng lỗi phát sinh và hiệu chỉnh, cả 3 vòng

| # | Vòng | Phát sinh | Nguyên nhân gốc (Workflow / Agent / Harness) | Đã sửa ở đâu |
| --- | --- | --- | --- | --- |
| 1 | 1 | Đổi màu nhấn làm vòng focus trên nền tối tụt dưới 3:1 | Workflow: phân tích ảnh hưởng chưa yêu cầu kiểm mọi nền | `CHANGE-REQUEST.md`, `brand-guideline/SKILL.md` |
| 2 | 1 | Dữ kiện khách mới bị bộ kiểm coi là bịa (chưa qua brief-intake) | Workflow: thiếu bước ghi dữ kiện khách mới vào brief trước khi dùng | `CHANGE-REQUEST.md` |
| 3 | 1 | Tài liệu gói trỏ tới tệp nội bộ không gửi kèm | Agent: Skill đóng gói không nhắc | `waker-package/SKILL.md` |
| 4 | 1 | Câu chèn từ khóa gượng, chữ dễ hiểu nhầm, title rút tên thương hiệu | Agent: Skill content thiếu cảnh báo | `landing-page-content/SKILL.md` |
| 5 | 1 | Header có thể chật ở 768–920px | Agent | `html-build/SKILL.md` |
| 6 | 1 | Số điện thoại trong thông báo form chưa thành link; `autocomplete` sai mục đích | Agent, bộ kiểm quá lỏng | Sửa site; Q20 siết lại; `waker-compliance-check/SKILL.md` |
| 7 | 1 | Bộ kiểm báo nhầm 3 lần (tên README, logo tưởng là hero, số ví dụ trong brief) | Harness | `check_package.py` |
| 8 | 1 | QA thiếu bảng W01–W07, chấm sai phạm vi một mục | Agent (vai QA) | `waker-compliance-check/SKILL.md`, `QA-CHECKLIST.md` |
| 9 | 2 | Phiên dựng bị cắt giữa `waker-package`; khối trạng thái ghi checkpoint chưa thật sự tồn tại (chưa commit, chưa tag, gói chưa lắp lại) | Workflow: chưa quy định thứ tự checkpoint | `session-context-state.md` (quy tắc "commit → tag → mới ghi last_checkpoint") |
| 10 | 2 | Q07a coi câu lỗi định dạng chung ("10 chữ số") là số bịa | Harness | `check_package.py` (ngoại lệ "chữ số"/"ký tự") |
| 11 | 2 | Kiểm dữ kiện khách mới bằng cách trỏ nhầm `--brief` vào brief gốc thay vì `00-brief.md` sống | Agent (người kiểm) | `waker-compliance-check/SKILL.md` |
| 12 | 3 | Q07a bắt nhầm số dính dấu phẩy cuối câu ("năm 2019,") | Harness | `check_package.py` (so khớp bỏ dấu câu cuối) |
| 13 | 3 | Màu hover viết thẳng ngoài token | Agent: quên khai token cho trạng thái `:hover` | `brand-guideline/SKILL.md` |
| 14 | 3 | Nới điểm gãy một khối dùng chung (`.mobile-cta`) kéo theo trùng lặp với khối dùng chung khác (`.header-actions`) không ai nhắc tới | Workflow: đổi khối dùng chung chưa yêu cầu rà khối dùng chung khác cùng vùng màn hình | `CHANGE-REQUEST.md` |

**Thống kê**: 5 lỗi do Workflow (quy trình thiếu bước), 6 lỗi do Agent (Skill/người thực thi bỏ sót), 3 lỗi do Harness (chính bộ kiểm tự động sai). Không có lỗi nào lặp lại giữa các vòng theo đúng dạng cũ — các bài học vòng trước (token focus-tối, autocomplete, dữ kiện khách qua brief-intake trước) đứng vững khi thử lại ở vòng 2 và áp dụng đúng ngay từ đầu ở vòng 3.

## Ca khôi phục và phiên đã thử, cả 3 vòng

| Ca | Vòng | Cách thử | Kết quả |
| --- | --- | --- | --- |
| R02 (sửa ngoài phạm vi) | 1 | Giả lập | PASS |
| R05 (khôi phục một tệp) | 1 | Giả lập | PASS |
| Resume thật (ngoài kế hoạch) | 2 | Thật — phiên dựng bị cắt vì hết hạn mức | PASS sau khi vá lỗ hổng thứ tự checkpoint |
| R01 (phiên khác tiếp đúng việc) | 3 | Thật — agent độc lập không chia sẻ trí nhớ hội thoại | PASS |
| R03 (chỉ đọc đúng phạm vi) | 3 | Thật — cùng agent trên, tự báo cáo 25 lượt đọc, không ra ngoài phạm vi | PASS |
| R04 (sửa CSS dùng chung, kiểm lan tỏa) | 3 | Thật — đổi điểm gãy `.mobile-cta` trên site 4 trang | PASS, phát hiện và xử lý thêm một xung đột ẩn |

5 trong 5 ca thiết kế (R01–R05) đã được thử ít nhất một lần, phần lớn bằng tình huống thật chứ không chỉ giả lập.

## Những gì chưa kiểm được (NOT TESTED hoặc UNKNOWN, không phải lỗi)

- Q27, Q28, Q30 (phím tắt, không tràn ngang, focus không bị che) cần trình duyệt thật — Runtime/G2 chưa mở ở cả 3 vòng.
- Chưa có khách hàng, PO, hay người dùng thật nào tương tác với bản xem thử — toàn bộ "khách", "PO" trong 3 vòng đều do phiên AI đóng vai theo kịch bản đã chuẩn bị trước, kể cả khi mô phỏng kỹ (blind A/B, QC độc lập). Phản ứng của khách thật có thể khác.
- Chưa thử site có thanh toán hoặc tài khoản người dùng thật (`product-scope.md` loại các việc này khỏi phạm vi AWPS, không phải thiếu sót của bài kiểm).
- U-001 đến U-007 trong `governance/DECISIONS.md` vẫn UNKNOWN: ngân sách, ai đóng vai CTO/QA/QC thật, chính sách dữ liệu khách lâu dài, ai được đẩy link Vercel/Drive, ngưỡng hiệu năng chính thức, mã nguồn thư viện Motion thật, Waker tự sinh hay giữ JSON-LD.
- Chưa thử trên Codex hay Gemini CLI thật (chỉ Claude Code); R01/R03 xác nhận qua một agent độc lập cùng dòng công cụ, không phải một công cụ AI khác hẳn.
- Chưa có Security Audit riêng cho site có form nhạy cảm hơn (vòng 3 có 7 trường thông tin công ty) — `governance/GATES.md` đề cập mức rủi ro tăng theo form nhưng chưa có vòng kiểm bảo mật chuyên sâu nào chạy thật.

## Kết luận: có sẵn sàng đưa vào dự án thật chưa?

**Sẵn sàng có điều kiện** cho loại việc đã kiểm (site giới thiệu/dịch vụ dạng HTML tĩnh, 1 đến vài trang, có hoặc không form liên hệ/báo giá chưa nối), với các điều kiện:

1. Vẫn cần người ở các việc UNKNOWN: ai đóng vai CTO/QA/QC thật (U-002), ai duyệt G1, ai đẩy Vercel/Drive (U-004) — AWPS không tự quyết thay.
2. Trước khi gửi khách bất kỳ gói nào: phải mở Runtime thật để kiểm Q27/Q28/Q30 bằng trình duyệt — ba vòng chạy thử đều để NOT TESTED đúng quy định, chưa từng xác nhận bằng mắt thật.
3. Site có thanh toán, tài khoản người dùng, hoặc dữ liệu khách hàng nhạy cảm hơn mức đã thử (ví dụ form thu thập CMND, thẻ ngân hàng) nên có một vòng Security Audit riêng trước khi dùng, không chỉ dựa vào `check_package.py`.
4. Nên thử thật trên ít nhất một dự án thật có khách hàng thật, quy mô nhỏ, trước khi dùng cho dự án lớn hoặc nhiều khách cùng lúc — cả 3 vòng đều dùng đầu bài giả và vai giả lập, chưa có phản hồi của người thật ngoài phiên AI.
5. Việc chuyển đổi công cụ AI (Codex ↔ Claude Code ↔ Gemini CLI) mới được xác nhận một phần (qua agent độc lập cùng dòng), nên vẫn cẩn trọng khi thật sự đổi hẳn sang công cụ khác — theo dõi sát lần đầu dùng thật.

Những gì **đã đủ bằng chứng để tin**: không bịa dữ kiện kinh doanh qua 3 vòng và nhiều lần kiểm độc lập; cấu trúc Skill/tiêu chuẩn đứng vững khi đổi hẳn loại site (landing page → doanh nghiệp nhiều trang); quy trình Resume và nạp ngữ cảnh theo lớp hoạt động đúng trên một ca gián đoạn thật, không chỉ lý thuyết; bộ kiểm tự động được chính nó kiểm nhiều lần (tự phát hiện 3 lỗi của chính mình qua 3 vòng, đều đã sửa và xác nhận không gây hiệu ứng phụ).
