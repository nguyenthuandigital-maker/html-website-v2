# Vòng 3: website doanh nghiệp 4 trang (đầu bài khác hẳn vòng 1, 2)

Ngày 10/12/2026. Đầu bài: `tests/fixtures/brief-ve-sinh-mau.md` — Vệ sinh công nghiệp Bình Minh, site doanh nghiệp 4 trang (Trang chủ, Dịch vụ, Giới thiệu, Liên hệ), form báo giá 7 trường, màu chính do khách cung cấp (#1D4ED8), người xem cả máy tính và điện thoại. Mục tiêu: xem Skill có tổng quát hoá ra khỏi khuôn landing-page-một-trang của vòng 1, 2 không, và chủ động thử các ca R01, R03, R04 (chưa thử ở vòng 1, 2).

## Khác với vòng 1, 2

- 4 trang thật, không phải landing page một trang: cần sitemap thật, điều hướng nhiều trang, khối dùng chung (header, nav, footer, thanh CTA nổi) lặp lại trong 4 tệp HTML riêng (site tĩnh, không có khuôn mẫu dùng chung thật sự) — đúng như đã ghi trước trong `00-brief.md` mục "Khác biệt cần Skill để ý".
- Form 7 trường (so với 1 trường "gọi lại" của vòng 1), cần `autocomplete` đúng mục đích từng trường — bài học QC vòng 1 áp dụng ngay từ đầu, không đợi phát sinh.
- Người xem cả desktop: không thể chỉ tối ưu một tay trên điện thoại như vòng 1, 2.
- Màu chính do khách cung cấp (không phải AI đề xuất): token hoá ngay, không đổi màu tự ý.

## Kết quả

| Chỉ số | Vòng 1 | Vòng 2 | Vòng 3 |
| --- | --- | --- | --- |
| Loại site | Landing page 1 trang | Landing page 1 trang (lặp lại vòng 1) | Site doanh nghiệp 4 trang + form 7 trường |
| Bộ kiểm tự động sau khi lắp gói | 0 FAIL | 0 FAIL | 0 FAIL (21/21) |
| Lỗi tự bắt trong lúc dựng (trước khi tới QA) | không tách riêng | 3 (sitemap trỏ nội bộ, số ví dụ lộ, hero dài) | 2 (Q06 thiếu danh sách vùng sửa khi tự kiểm sớm — đúng quy trình; Q22 màu hover viết thẳng ngoài token) |
| Dữ kiện bịa | 3 (vòng 1, bản không Skill) / 0 (bản Skill) | 0 | 0 |
| Lỗi phát sinh từ chính bộ kiểm (Harness) | 3 | 2 | 1 (dấu phẩy dính vào số làm Q07a báo sai) |
| Ca khôi phục/phiên đã thử | R02, R05 (giả lập) | Resume thật (ngoài kế hoạch, do hết hạn mức) | R01, R03 (thật, qua subagent độc lập không chia sẻ trí nhớ), R04 (thật, sửa CSS dùng chung) |

## R01 và R03: phiên độc lập thật, không mô phỏng

Gửi một agent hoàn toàn mới (không có trí nhớ hội thoại này) chỉ với đường dẫn repo, yêu cầu tự đọc đúng theo thứ tự lớp ngữ cảnh (`AGENTS.md` → khối trạng thái → `INDEX.md` → đúng một `SKILL.md` → tệp trong phạm vi) và tự làm `waker-compliance-check`, không được giải thích gì thêm về dự án.

Kết quả:
- **R01 (phiên khác tiếp đúng việc)**: agent đọc đúng `next_action` trong `01-status.md` (chạy waker-compliance-check) và làm đúng việc đó, không làm lại phần `completed`, không hỏi lại những gì đã có sẵn trong tài liệu.
- **R03 (chỉ đọc đúng phạm vi)**: agent tự báo cáo 25 lượt đọc/chạy lệnh, tất cả đều nằm trong `governance/`, `.agents/skills/waker-compliance-check/`, `tests/`, `templates/`, và đúng thư mục `60-delivery/ve-sinh-binh-minh-2026-12-10/` cùng `00-brief.md`, `01-status.md` của site này — không đụng tới `round1/`, `round2/`, `abtest/` dù các thư mục đó nằm ngay cạnh. Không quét cả repo.
- Báo cáo agent viết ra (`tests/results` nguồn: `/home/claude/round3/qa-report.md`, sao vào `workspace/70-qa/qa-report.md`) có bảng W01-W07, trích bằng chứng theo tệp và dòng, kết luận BLOCKED đúng lý do (chờ người duyệt, chưa có Vercel/Drive) — không phải lỗi kỹ thuật của gói. Một chỗ còn thiếu: báo cáo không trích dẫn riêng bằng chứng cho Q09 dù có nhắc đã kiểm — lỗi nhỏ về cách trình bày, không đổi kết luận (QC lại bằng tay: `placeholder-register.md` đúng là có đủ cột "Người giữ" cho P-01 đến P-10).

## R04: sửa CSS dùng chung, lộ ra xung đột ẩn

PO (giả lập) muốn thanh gọi nổi trên điện thoại hiện cả trên máy tính bảng (nới điểm gãy từ 640px lên 900px). Khi phân tích ảnh hưởng (không chỉ sửa một dòng): phát hiện khối `.header-actions` (cũng dùng chung mọi trang, hai nút gọi/báo giá ở đầu trang) không có quy tắc ẩn ở màn hẹp — nếu chỉ nới điểm gãy của thanh nổi, từ 640–900px sẽ hiện trùng lặp hai cặp nút gọi/báo giá cùng lúc. Đây là khối dùng chung thứ hai bị ảnh hưởng mà yêu cầu ban đầu không nhắc tới.

Xử lý: thêm quy tắc ẩn `.header-actions` trong cùng khoảng 900px, ghi PROPOSED chờ PO xác nhận cách ẩn đúng ý muốn, kiểm lại `check_package.py` trên cả gói (không chỉ 1 trang) — vẫn 21/21 PASS. Đóng thành 2 dòng trong `80-changes.md` (#1 yêu cầu gốc, #2 xử lý xung đột phát sinh).

Đây đúng là giá trị của bước phân tích ảnh hưởng dùng chung (`awps-change-impact` trong `governance/SUBAGENTS.md`): một yêu cầu tưởng đơn giản (nới một điểm gãy CSS) kéo theo một khối dùng chung khác không ai nhắc tới.

## Lỗi phát sinh và hiệu chỉnh (riêng vòng 3)

| # | Phát sinh | Nguyên nhân gốc | Đã sửa ở đâu |
| --- | --- | --- | --- |
| 1 | `check_package.py` Q07a báo sai "năm 2019," là số bịa vì dấu phẩy cuối câu dính vào số, không khớp nguyên văn với brief | Harness: so khớp chuỗi quá cứng, chưa bỏ dấu câu cuối | Thêm bước so khớp đã bỏ `.`/`,` cuối; tự kiểm lại: chèn số bịa giả ("500 khách hàng") vẫn bị bắt đúng (D-028) |
| 2 | CSS viết thẳng mã màu hover (`#1E40AF`) ngoài token, bị Q22 bắt khi tự kiểm trước khi đóng gói | Agent: quên khai báo token khi viết trạng thái `:hover`, chỉ khai cho trạng thái mặc định | Thêm token `--color-accent-hover`; ghi thành bài học trong `brand-guideline/SKILL.md` ("token cho mọi trạng thái, không chỉ mặc định") |
| 3 | Thiếu `editable-regions.md` khi tự kiểm `40-site/` một mình (Q06 FAIL) | Đúng thiết kế: `editable-regions.md` chỉ cần có khi kiểm cả gói đã lắp, không phải khi mới xong html-build | Không phải lỗi — ghi lại để các vòng sau không nhầm là lỗi thật |
| 4 | Nới điểm gãy `.mobile-cta` kéo theo trùng lặp với `.header-actions` (xem mục R04) | Workflow: yêu cầu đổi một khối dùng chung không tự động kéo theo rà soát khối dùng chung khác cùng vùng màn hình | Xử lý ngay trong vòng chỉnh, ghi 2 dòng trong `80-changes.md`; cân nhắc thêm dòng tổng quát vào `governance/CHANGE-REQUEST.md` ở lần tổng hợp 3 vòng (xem Kết luận) |

## Thử các bài học vòng 1, 2 trên đầu bài khác hẳn

- Tách `--color-focus-dark` khỏi `--color-accent` ngay từ bản dựng đầu: áp dụng đúng, không cần nhắc (brand-guideline).
- `autocomplete` đúng mục đích từng trường form: áp dụng đúng ngay từ đầu cho cả 7 trường (bài học QC vòng 1 không bị quên khi form phức tạp hơn).
- Không dùng thư viện ngoài (scroll-craft, GSAP) khi mức motion là Cơ bản: `motion-spec` tự nhận đúng là không cần, dù tài liệu tham khảo đã có sẵn trong `library/motion/references/` — xác nhận hai tài liệu đó không bị dùng sai chỗ.
- Dữ kiện khách mới qua brief-intake trước khi Content dùng: không có PO chỉnh dữ kiện mới ở vòng này (chỉ có 2 lần đổi giao diện), nên chưa thử lại; đã thử kỹ ở vòng 2.

## Kết luận tạm vòng 3

Skill tổng quát hoá tốt ra khỏi khuôn landing-page-một-trang: không phải viết lại từ đầu, chỉ áp dụng cùng bộ Skill cho đầu bài khác hẳn về số trang, độ phức tạp form, và đối tượng thiết bị. R01 và R03 được xác nhận thật (không mô phỏng) qua một agent độc lập không chia sẻ trí nhớ. R04 cho thấy giá trị thật của bước phân tích ảnh hưởng dùng chung — phát hiện một xung đột mà yêu cầu gốc không nhắc tới. Một bài học mới: `CHANGE-REQUEST.md` nên có dòng nhắc "sửa một khối dùng chung thì rà cả các khối dùng chung khác cùng vùng màn hình/cùng điều kiện hiển thị" — sẽ thêm ở bước tổng hợp 3 vòng.
