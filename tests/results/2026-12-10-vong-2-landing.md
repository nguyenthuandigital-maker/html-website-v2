# Vòng 2: landing page cứu hộ (cùng đầu bài vòng 1)

Ngày 10/12/2026. Mục tiêu: dựng lại bản Skill-guided (bản B) từ đầu, cùng đầu bài vòng 1 (`tests/fixtures/brief-cuu-ho-mau.md`), bằng Skill đã sửa sau vòng 1, để đo xem lỗi và việc sửa qua lại có giảm không — và thử thật quy trình Resume khi một phiên dựng bị cắt giữa chừng.

## Khác với vòng 1 về cách làm (giới hạn cần nói rõ)

- Vòng 1: hai người thực thi (A, B) và hai vòng kiểm độc lập (QA mù, rồi QC kiểm QA) đều là phiên AI riêng, không biết trước gói nào là gói nào.
- Vòng 2: do phiên QA chạy nền bị dừng giữa chừng (hết hạn mức), phần kiểm ĐỌC/MẮT ở báo cáo này do chính phiên đã dựng site tự làm lại, không mù. Bằng chứng tự động (`check_package.py`) không bị ảnh hưởng vì chạy độc lập với nhận định người; nhưng phần nhận định bằng mắt/đọc trong báo cáo này có độ tin cậy thấp hơn vòng 1 vì không có người kiểm độc lập thật sự xác nhận lại. Vòng 3 cần khôi phục đúng mô hình mù hai lớp.

## Kết quả

| Chỉ số | Vòng 1 (bản B, trước chỉnh) | Vòng 2 (bản B mới, trước chỉnh) |
| --- | --- | --- |
| Bộ kiểm tự động: FAIL khi lắp gói lần đầu | 0 | 0 |
| Vòng trả về trong lúc dựng (Content ↔ html-build/waker-package tự bắt, chưa tới QA) | không ghi riêng (gộp vào QA) | 3: `21-sitemap.md` trỏ tệp nội bộ; số ví dụ 0912345678 lộ trong câu lỗi form; câu phụ hero vượt 25 chữ (Q26) |
| Dữ kiện bịa | 0 | 0 |
| Lỗi tự phát sinh của chính bộ kiểm (không phải lỗi site) | 3 (vòng 1 tự sửa) | 2 mới (Q07a bắt nhầm "10 chữ số"; `--brief` trỏ sai brief khi kiểm dữ kiện mới) |
| Kết luận sau khi lắp gói | Nghiệm thu có điều kiện | Nghiệm thu có điều kiện |

## Thử lại hai bài học vòng 1 bằng một lần chỉnh thật (không chỉ đọc lại tài liệu)

| # | Thử gì | Kết quả |
| --- | --- | --- |
| 1 | Đổi màu nhấn đậm hơn (y hệt kịch bản vòng 1 từng vỡ) | Không lặp lỗi: kiến trúc đã tách token `--color-focus-dark` khỏi `--color-accent` ngay từ bản dựng đầu (không cần nhắc), nên đổi màu nhấn không đụng tới vòng focus trên nền tối. `brand-guideline/SKILL.md` áp dụng đúng — không chỉ là dòng nhắc, mà đã thành cấu trúc |
| 2 | Khách đưa dữ kiện mới ("có mặt trong khoảng 20 phút nội thành") giữa chừng | Đưa đúng qua `00-brief.md` (nguồn, ngày) trước khi Content dùng — đúng quy trình `CHANGE-REQUEST.md`. Nhưng phát sinh lỗi mới #2 bên dưới khi kiểm |

## Phát sinh và hiệu chỉnh (riêng vòng 2)

| # | Phát sinh | Nguyên nhân gốc | Đã sửa ở đâu |
| --- | --- | --- | --- |
| 1 | Phiên dựng nền bị cắt giữa `waker-package`: khối trạng thái ghi `last_checkpoint` chưa từng tồn tại (tag chưa tạo, sửa Q26 chưa commit, `package/`/`60-delivery/` chưa lắp lại) | Workflow: chưa quy định rõ thứ tự checkpoint | Vá thủ công đúng thứ tự; thêm quy tắc "commit → tag → mới ghi last_checkpoint" vào `standards/session-context-state.md` |
| 2 | `check_package.py` Q07a coi "10 chữ số" (câu lỗi định dạng số điện thoại) là số liệu bịa | Harness: bộ kiểm chưa loại số đi kèm mô tả định dạng | Thêm ngoại lệ "chữ số"/"ký tự"; tự kiểm lại trên vòng 2 và bản A, không mất khả năng bắt lỗi thật (D-026) |
| 3 | Khi mô phỏng dữ kiện khách mới, chạy `check_package.py --brief` trỏ nhầm vào brief gốc của khách (brief cố định dùng kiểm thử) thay vì `00-brief.md` sống của site, khiến Q07a báo sai FAIL | Agent: người kiểm (ở đây là chính phiên dựng) chưa theo đúng câu đã ghi sẵn trong `CHANGE-REQUEST.md` | Thêm dòng cụ thể vào `waker-compliance-check/SKILL.md`: luôn trỏ `--brief` vào `00-brief.md` của site, không phải brief gốc bên ngoài (D-027) |

## Ca khôi phục thật (không mô phỏng)

Phiên dựng bị cắt khi hết hạn mức giữa `waker-package`. Thay vì dựng lại từ đầu: đọc khối trạng thái, `git diff` so checkpoint ghi sẵn → phát hiện checkpoint đó chưa thật sự tồn tại → hoàn tất đúng thứ tự (commit, tag, lắp lại `package/` và `60-delivery/` từ `40-site/`, kiểm lại PASS, mới cập nhật `last_checkpoint`). Đây là lần đầu quy trình Resume được thử trên một lần gián đoạn thật, không phải ca R02/R05 dàn dựng của vòng 1. Kết quả: quy trình giữ được việc đã làm, không mất gì, nhưng lộ ra lỗ hổng thứ tự chưa từng viết thành quy tắc — nay đã vá.

## Hai lần chỉnh sau khi lắp gói (giả lập khách, `80-changes.md`)

9 dòng vòng 1, 2 dòng vòng 2 (ít hơn vì vòng 2 chủ đích thử lại đúng hai kịch bản đã vỡ ở vòng 1, không lặp toàn bộ danh sách góp ý). Cả hai đóng, không phát sinh FAIL mới sau khi kiểm lại đúng cột "Kiểm lại" trong `CHANGE-REQUEST.md`. 4 checkpoint git cho vòng chỉnh (2 đổi màu, 2 cập nhật khối trạng thái).

## PO nghiệm thu (vai PO)

Nghiệm thu có điều kiện, như vòng 1: 22/22 mục tự động PASS, mục ĐỌC đã tự kiểm lại đạt (Q07, Q08, Q09, Q10, Q26, Q29), mục MẮT (Q27, Q28, Q30) vẫn NOT TESTED vì chưa mở Runtime — đúng thiết kế, không phải thiếu sót. Điểm cần nói rõ với PO: lần kiểm ĐỌC/MẮT vòng này không mù (do phiên QA độc lập bị dừng giữa chừng), nên độ tin cậy thấp hơn vòng 1; khuyến nghị vòng 3 khôi phục đúng mô hình hai lớp độc lập.

## Kết luận tạm (chờ vòng 3)

Những gì vòng 1 sửa vào Skill (tách token focus-tối, quy tắc dữ kiện khách mới vào brief trước, bảng W01–W07, v.v.) đã đứng vững khi dựng lại từ đầu trên cùng đầu bài, không cần nhắc lại thủ công. Lỗi phát sinh ở vòng 2 đều là lỗi hạ tầng kiểm thử (bộ kiểm, thứ tự checkpoint) chứ không phải lỗi quay lại của sản phẩm — dấu hiệu tốt. Vòng 3 cần đổi sang đầu bài khác (đã có `brief-ve-sinh-mau.md`) và khôi phục đúng mô hình QA mù + QC kiểm QA, đồng thời chủ động thử các ca R01, R03, R04 (chưa thử ở vòng 1 và 2).
