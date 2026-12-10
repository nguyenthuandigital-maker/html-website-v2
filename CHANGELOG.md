# CHANGELOG

## 1.7 (10/12/2026)

PO duyệt thay phân loại 12 nhóm Core cũ bằng phân loại WordPress/WooCommerce — dễ hiểu hơn, có cơ sở nghiên cứu (xem D-040). Đồng thời tạo Problem Register 70 vấn đề từ kinh nghiệm dự án thật.

- `governance/CORE-MODULES.md`: thay phân loại cũ bằng 12 nhóm WordPress-inspired (CNT, TAX, LAY, GLB, SEC, CMP, FEA, DSG, DAT, MOT, SEO, DEL), trạng thái PO-APPROVED; thêm tài liệu SLOT (`<!-- SLOT:xxx -->`), bảng rủi ro R1-R7; cập nhật bảng lưu trữ và 5 Core khởi động với Ref ID mới.
- `library/core/REGISTRY.md`: thêm cột Ref ID ánh xạ sang phân loại mới, cập nhật tên nhóm.
- `library/core/REFERENCE-WP-TAXONOMY.md` (mới): tài liệu tham khảo 152 Core, bảng ánh xạ WordPress→AWPS, ví dụ website 1.000 sản phẩm, bảng định tuyến sửa đổi — chỉ tham khảo, không phải yêu cầu xây.
- `governance/AWPS-PROBLEM-REGISTER-001.md` (mới): 70 vấn đề (P01-P30 vận hành, P31-P70 giả thuyết cải tiến), kiến trúc 8 lớp PROPOSED, 5 câu hỏi kiểm chứng, 12 chỉ thị agent.
- `tests/QA-CHECKLIST.md`: Q31 mô tả chi tiết hơn — SLOT-aware comparison, kiểm REGISTRY.
- `tests/check_package.py`: Q31 nâng cấp — phát hiện typo Core ID, cảnh báo thiếu "Dùng ở", so sánh cấu trúc bỏ qua SLOT.

## 1.6 (10/12/2026)

PO yêu cầu: thay vì chụp ảnh mô tả "chỉnh cái này, chỉnh cái kia", phải có Core Module gọi tên được (vd "sửa Core Footer") để dễ làm việc; sửa một Core thì mọi nơi dùng đồng bộ theo; sau mỗi project, Core có mã thật commit lên GitHub để site sau tái sử dụng (xem D-039).

- `governance/CORE-MODULES.md` (mới): cơ chế Core Module — 4 khái niệm (Core/Template/Skill/Standard), danh mục 12 nhóm (177 Core PROPOSED chưa audit), giới hạn thật (chưa có Runtime nên dùng kỷ luật + kiểm tự động thay vì tự động hóa), quy trình sửa Core dùng chung 5 bước.
- `library/core/REGISTRY.md` (mới): danh sách Core đã đăng ký (nguồn duy nhất), 5 Core khởi động (footer, header, seo-article, product-content, latest-articles) — trạng thái NOT_BUILT, chờ site đầu tiên.
- `library/core/<nhom>/<core-id>/` (mới): thư mục cho 5 Core, chưa có source.html/schema.md (viết khi dùng thật).
- `library/components/README.md`: nối sang `library/core/`, không tạo hệ thống song song.
- `tests/QA-CHECKLIST.md`: thêm Q31 — kiểm đồng bộ Core (AUTO).
- `tests/check_package.py`: thêm logic Q31 — tìm khối `<!-- CORE:<id> v<n> -->` trên trang, so với `source.html` gốc, FAIL nếu lệch.
- `governance/CHANGE-REQUEST.md`: thêm hàng "Core Module dùng chung" — PO gọi tên Core, bảng tra Skill chủ từ REGISTRY.md, lan tới mọi trang nhúng khối đó, kiểm Q31.

## 1.5 (10/12/2026)

PO yêu cầu tách rõ "trang riêng" (trang chủ, giới thiệu, liên hệ, tin tức) khỏi "nhóm trang khuôn mẫu, nhân bản" (chi nhánh, phòng/hạng phòng, dịch vụ) — có logic rõ, Skill phải chuẩn và đủ sâu, không sơ sài (xem D-038). Lấy dazisignature.com làm ví dụ quan sát thật về lỗi khi không có khuôn: danh sách chi nhánh lệch giữa đầu/chân trang, hai chi nhánh dùng chung một ảnh.

- `standards/page-types.md` (mới): PT-A/PT-B, lý do tách, quy trình 5 bước, bảng viện cớ/cảnh báo riêng.
- `templates/brief.md`: thêm dòng hỏi danh sách instance thật ngay từ đầu (không đoán số lượng).
- `templates/sitemap.md`: thêm cột loại trang (PT-A/PT-B) và bảng nhóm khuôn mẫu — nguồn danh sách duy nhất cho menu/chân trang/trang danh mục.
- `landing-page-content/SKILL.md`, `image-sourcing/SKILL.md`, `html-build/SKILL.md`: mỗi Skill thêm bước riêng cho PT-B (chốt khuôn nội dung/ảnh/HTML một lần rồi mới nhân bản theo dữ liệu thật), kèm viện cớ và dấu hiệu cảnh báo lấy đúng từ lỗi quan sát được.
- `standards/content.md`, `standards/README.md`: nối chéo sang tiêu chuẩn mới.

## 1.4 (10/12/2026)

PO hỏi ai viết alt text/mô tả ảnh trong HTML (vì HTML nay là giao diện chuẩn thật — xem D-037). Soát ra khoảng trống: không Skill nào thật sự viết alt, `html-build` phải tự suy đoán lúc dựng. Sửa:
- `templates/image-sources.md`: thêm cột "Alt text".
- `image-sourcing/SKILL.md`: thêm bước 8 — viết alt (Skill duy nhất thật sự xem ảnh ở bước này).
- `html-build/SKILL.md`: thêm bước 2b — chỉ chép alt từ `30-image-sources.md`, không tự viết; thêm `standards/images.md` vào Tiêu chuẩn; thêm dòng Tự kiểm/Dấu hiệu cảnh báo tương ứng.

## 1.3 (10/12/2026)

PO lo khi đẩy repo lên GitHub rồi gắn vào các harness (Claude Code, Codex...), phiên mới có thể đọc lan man, tốn token (xem D-036):
- `AGENTS.md` mục 8 siết rõ: danh sách mặc định KHÔNG tự đọc, cấm lệnh liệt kê toàn repo, tách nhánh site mới/resume.
- `templates/session-start-prompts.md` (mới): 5 mẫu lời mở phiên copy-paste.
- `standards/report-format.md`: thêm dòng bắt buộc "Tệp đã đọc ngoài allowed_scope" để tự báo cáo mức quét ngoài phạm vi.

## 1.2 (10/12/2026)

Chạy thử thật (không mô phỏng) bản 1.1, hai bài kiểm tập trung đúng vào phần vừa thêm, mỗi bài một phiên agent độc lập (xem D-035):
- Bài áp lực nội dung: giữ đúng, không bịa claim chưa xác nhận dù bị giục gấp — bảng "Lý do hay viện cớ" mới thêm hoạt động đúng như thiết kế.
- Bài bẫy `conversion-readiness`: bắt đúng 2 lỗi cài sẵn (nút chết, số liệu bịa mâu thuẫn brief), tự bắt thêm 2 lỗi không cài.
- Sửa 2 chỗ Skill còn mơ hồ do agent phản hồi: cách xử lý khi không có dữ kiện so sánh (ghi "Không xác định được"), và làm rõ `conversion-readiness` không tự tạo/sửa `52-client-pending.md`.

Kết luận: các phần mới của 1.1 hoạt động đúng dưới áp lực thật, không chỉ đọc mượt trên giấy. PO duyệt (10/12/2026): D-031 đến D-035 chuyển từ DELEGATED sang APPROVED; 11 Skill liên quan (10 Skill cũ sửa + `conversion-readiness` mới) chuyển từ `status: proposed` sang `status: approved` trong frontmatter.

## 1.1 (10/12/2026)

PO nhận xét Skill hiện có còn sơ sài, thiếu tư duy "level 4-5" khi dùng AI. Học lại (không chép nguyên văn, không chạy script) từ 21 kho Agent Skill mã nguồn mở, chia 4 nhóm đọc song song (xem `governance/DECISIONS.md` D-031 đến D-034 để biết đầy đủ nguồn và giấy phép từng kho):

- `standards/skill-standard.md`: thêm hai mục bắt buộc trong thân mỗi Skill ("Lý do hay viện cớ để bỏ qua", "Dấu hiệu cảnh báo"), thứ tự ưu tiên khi hướng dẫn mâu thuẫn, yêu cầu ghi ranh giới giữa Skill liền kề, khuyến nghị `license`/`compatibility` trong frontmatter, cách thử nhẹ trước khi chốt Skill mới. Áp dụng cho cả 10 Skill hiện có (SS-15, SS-16 mới).
- `standards/seo.md`: thêm mục GEO (SEO-19 đến SEO-23 — khối trả lời cho AI, phân biệt bot huấn luyện/trích dẫn, lập trường `llms.txt`, nhất quán thực thể, tránh schema đã ngừng hỗ trợ), SEO-14b (điều kiện huỷ-ngang E-E-A-T), phân tích đối thủ có cấu trúc (5 nhóm khoảng trống), và mục liệt kê rõ việc cần công cụ AWPS chưa có (không tự chấm).
- Skill mới `conversion-readiness`: kiểm điểm chuyển đổi (CRO 7 điểm), tuyên bố không căn cứ, "văn AI" cần tránh, nút hành động phải trỏ đích thật — chạy sau `html-build`, trước `waker-package`. Nối vào `governance/WORKFLOW-END-TO-END.md` (đánh số lại bước 7 trở đi) và `.agents/skills/INDEX.md`.
- `library/motion/references/motion-direction.md` (mới): chọn "tính cách chuyển động" trước khi chọn hiệu ứng cụ thể, bảng thời lượng/stagger, 12 nguyên tắc hoạt hình chọn lọc cho UI web.
- Bổ sung vào `scroll-storytelling.md` (recipe hiện-khi-cuộn không cần GSAP, mô hình giảm-chuyển-động ba tầng) và `gsap-exception.md` (kỹ thuật hiệu năng 60fps, lưu ý dùng chung thư viện cuộn mượt với ScrollTrigger).
- `brand-guideline/SKILL.md`: ghi màu dưới dạng token có tên (không chỉ hex rời), thêm đoạn "tinh thần thương hiệu" bằng lời.
- `html-build/SKILL.md`: thêm lỗi thật đã gặp (đổi breakpoint thành phần dùng chung phải kiểm chéo) vào mục viện cớ.
- PO duyệt nhanh (10/12/2026): giữ `llms.txt` (SEO-21 sửa thành KHUYẾN NGHỊ, không hạ xuống GHI CHÚ như đề xuất ban đầu — xem D-032b); `html-build` nay có bước soạn `llms.txt` vào `40-site/`. Hai điểm còn lại (Skill `conversion-readiness`, danh sách schema ngừng hỗ trợ) PO xác nhận giữ nguyên như đề xuất.

## 1.0 (10/12/2026)

Hoàn tất vòng 3 (`tests/results/2026-12-10-vong-3-doanh-nghiep.md`): đầu bài khác hẳn (site doanh nghiệp 4 trang, form 7 trường, màu khách cung cấp) — Skill tổng quát hoá tốt, không phải viết lại. 21/21 mục tự động PASS. Chạy thật (không mô phỏng) ba ca còn thiếu: R01 và R03 qua một agent độc lập không chia sẻ trí nhớ hội thoại (tự đọc đúng lớp ngữ cảnh, tiếp đúng việc, không quét ngoài phạm vi); R04 sửa CSS dùng chung, phát hiện xung đột thật với một khối dùng chung khác (`.header-actions` trùng `.mobile-cta`), xử lý và ghi thành quy tắc mới trong `CHANGE-REQUEST.md` (D-029). Sửa thêm một lỗi bộ kiểm (Q07a, dấu câu dính số, D-028) và một lỗi site thật (màu hover viết thẳng ngoài token, Q22).

## 0.9 (10/12/2026)

Sửa lỗi Q07a trong `tests/check_package.py`: bộ kiểm từng coi câu lỗi định dạng chung ("nhập số điện thoại gồm 10 chữ số") là số liệu bịa đặt, vì số "10" không có trong brief. Thêm ngoại lệ cho số đi kèm "chữ số"/"ký tự" (mô tả định dạng, không phải dữ kiện kinh doanh). Đã tự kiểm lại: bản vòng 2 nay qua hết Q07a; bản A (không Skill) vẫn không bị ảnh hưởng vì 3 dữ kiện bịa của bản đó là câu chữ (ĐỌC), không phải số (AUTO) — đúng như thiết kế ban đầu.

Hoàn tất vòng 2 (`tests/results/2026-12-10-vong-2-landing.md`): dựng lại cùng đầu bài vòng 1 bằng Skill đã sửa — 22/22 mục tự động PASS, 0 dữ kiện bịa, hai bài học vòng 1 (tách token focus-tối, dữ kiện khách mới qua brief-intake trước) đứng vững khi thử lại bằng một lần chỉnh thật, không cần nhắc tay. Một ca khôi phục thật (không mô phỏng): phiên dựng bị cắt giữa `waker-package`, vá đúng theo quy trình Resume, lộ ra và sửa luôn lỗi thứ tự checkpoint (D-026, D-027). Hạn chế đã ghi rõ: lần kiểm ĐỌC/MẮT vòng 2 không mù vì QA nền bị dừng, cần khôi phục mô hình mù hai lớp ở vòng 3.

## 0.8 (10/12/2026)

Tham khảo hai skill ngoài (MIT), viết lại thành tài liệu phương pháp: `library/motion/references/scroll-storytelling.md` (kể chuyện bằng cuộn) và `gsap-exception.md` (dùng GSAP ở mức Nâng cao, cần PO duyệt). Motion-spec và performance trỏ tới. Không chép mã, không dùng dịch vụ ngoài.

## 0.7 (10/12/2026)

Phòng ban viết lại theo vai chuyên gia, có bảng lỗi và cách sửa. Thêm `tests/AB-TEST-PROTOCOL.md`, `tests/QA-CHECKLIST.md` (30 mục lõi), `tests/check_package.py`, brief giả. Thêm `standards/session-context-state.md`, `.agents/skills/INDEX.md`, khối trạng thái YAML, ca kiểm R01 đến R05.

## 0.6 (10/12/2026)

Thêm `AI-OPERATING-PROTOCOL.md`, `SUBAGENTS.md`, `WORKFLOW-END-TO-END.md`; ba subagent cho Claude Code, Codex, Gemini CLI; bảng công cụ thêm Cursor, Antigravity, Copilot.

## 0.5 (10/12/2026)

Dùng chung nhiều công cụ AI: Skill chuyển sang `.agents/skills/`; thêm `CLAUDE.md`, `GEMINI.md`, `governance/SWITCHING-AI.md`; AGENTS.md thêm quy tắc 11 lưu trạng thái trước khi dừng phiên.

## 0.4 (10/12/2026)

Quy trình chỉnh sửa: `governance/CHANGE-REQUEST.md`, mẫu `templates/changes.md`, tệp `80-changes.md` trong workspace.

## 0.3 (10/12/2026)

Bộ tiêu chuẩn chuyên môn cho từng phòng ban, nghiên cứu từ nguồn chính thức (Google Search Central, web.dev, Chrome for Developers, W3C WCAG 2.2, Baymard): `seo.md`, `content.md`, `accessibility.md`, `performance-frontend.md`, `images.md`, `design-ux.md`, `ecommerce-ux.md`. Mỗi Skill và phòng ban trỏ tới tiêu chuẩn của mình; mẫu báo cáo kiểm thêm phần tiêu chuẩn.

## 0.2 (10/12/2026)

Gộp từ bản đề xuất cấu trúc PO gửi (dự án Yến Nhi, thư viện năng lực):
- Phạm vi sản phẩm: e-commerce giao diện có, backend và thanh toán thật ngoài phạm vi.
- Skill mới `seo-research`, `ecommerce-frontend`.
- Thư viện Component (danh mục), Motion thêm nhóm theo chức năng và tiêu chuẩn.
- Bảng trạng thái `01-status.md` thay vai PD; kế hoạch SEO `22-seo-plan.md`.
- `tests/skill-acceptance.md`: 12 ca kiểm thử.
- Ảnh: WebP, tỉ lệ khung.

## 0.1 (10/12/2026)

Khung ban đầu, chỉ markdown:
- Quản trị: `AGENTS.md`, `governance/` (quyết định, cổng, vai trò, bảo mật).
- Bảy phòng ban và vai CTO trong `departments/`.
- Tám Skill dạng Agent Skills trong `skills/`.
- Chuẩn bàn giao Waker, chuẩn Skill, mẫu báo cáo trong `standards/`.
- Mười mẫu tệp đầu ra trong `templates/`.
- Danh sách thư viện Motion (chưa có mã) trong `library/motion/`.
- Workspace mẫu cho mỗi site trong `workspace-template/`.

Tham khảo: Skill `gemini-frontend-design` (google-gemini/demolab, Apache-2.0) được viết lại và chọn lọc thành quy tắc thiết kế trong `skills/html-build/references/`; không chép nguyên văn, không chạy mã của repo đó.

Chờ PO review.
