---
name: conversion-readiness
description: Kiểm điểm chuyển đổi (CRO) và tính trung thực của chữ trên trang đã dựng xong — nút hành động, phân cấp thị giác, lời kêu gọi, tín hiệu tin cậy — trước khi đóng gói bàn giao. Dùng sau html-build, trước waker-package. Không viết lại nội dung (trả về landing-page-content), không sửa mã (trả về html-build), không đo được dữ liệu cần công cụ ngoài (ghi UNKNOWN).
license: proprietary
compatibility: Cần 40-site/ đã dựng xong (ít nhất bản nháp có thể xem được).
metadata:
  version: "0.2"
  status: approved
  owner-group: content-seo
---

# conversion-readiness

Học lại phương pháp (không chép nguyên văn) từ `coreyhaines31/marketingskills` (`cro`, `copywriting`, giấy phép MIT) và `aaron-he-zhu/aaron-marketing-skills` (`ad/orchestrate/landing-experience-checker`, giấy phép Apache-2.0). Xem `governance/DECISIONS.md` D-033.

## Mục đích
Bắt các lỗi làm giảm tỉ lệ chuyển đổi và các câu chữ phóng đại/thiếu căn cứ còn sót lại sau khi trang đã dựng xong — việc mà `landing-page-content` kiểm lúc viết chữ nhưng chưa thấy được trong bối cảnh trang thật (bố cục, màu, vị trí nút).

## Khi dùng
Sau `html-build`, trước `waker-package`. Không dùng để viết lại chữ (trả về `landing-page-content`), không dùng để sửa CSS/HTML (trả về `html-build`), không thay cho `waker-compliance-check` (đây là kiểm chuyển đổi, không phải kiểm tuân thủ Waker).

## Đầu vào
`40-site/` (bản đã dựng), `00-brief.md` (lời chào bán/ưu đãi đã chốt), `10-brand-guideline.md` (giọng văn).

## Cách làm

### 1. Danh sách kiểm 7 điểm, mỗi điểm chấm Đạt / Một phần / Cần sửa
1. **Rõ giá trị cốt lõi** — đọc 5 giây đầu trang, có hiểu site bán gì, cho ai không?
2. **Tiêu đề chính** — nói đúng lợi ích/kết quả, không chỉ tên công ty.
3. **Phân cấp nút hành động** — một nút chính nổi bật nhất trang, nút phụ không tranh thị giác với nút chính.
4. **Phân cấp thị giác tổng thể** — mắt có đi đúng thứ tự: vấn đề → giải pháp → hành động không?
5. **Tín hiệu tin cậy** — có chỗ đặt thông tin liên hệ thật, dự án/khách hàng thật (nếu có) gần nút hành động.
6. **Xử lý phản đối** — có trả lời được câu hỏi/lo ngại thường gặp của khách mục tiêu không (giá, thời gian, bảo hành)?
7. **Rào cản thao tác** — form có hỏi nhiều hơn mức cần để liên hệ lần đầu không?

Mỗi điểm "Cần sửa" ghi rõ vị trí (trang, khối) và cách sửa cụ thể, không ghi chung chung "cải thiện thêm".

### 2. Tự kiểm chữ: bốn kiểu tuyên bố không căn cứ
Đọc lại toàn bộ chữ hiển thị trên trang (không phải bản thảo ở `20-content/`, vì html-build có thể đã rút gọn/đổi chỗ), tìm bốn kiểu sau — đây là việc đã làm ở `landing-page-content`, lặp lại ở đây vì chữ trong bối cảnh trang thật đôi khi đọc ra nghĩa khác bản thảo:
- Bỏ bớt điều kiện kèm theo ("miễn phí" thiếu điều kiện đi kèm đã có trong brief).
- Ngụ ý điều chưa xác nhận như đã xác nhận.
- Nói giảm nhẹ một điều khách đã từ chối ghi.
- Gán chứng nhận/danh hiệu/con số không có trong brief hoặc xác nhận của khách.

Kiểu "nói giảm nhẹ một điều khách đã từ chối ghi" chỉ kiểm được khi brief hoặc `80-changes.md` có ghi rõ điều khách đã từ chối; phần lớn brief không liệt kê việc này. Không có dữ kiện để so sánh thì ghi "Không xác định được" trong báo cáo (không ghi "Đạt" và cũng không ghi "Có gặp"), không tự suy diễn khách đã từ chối điều gì.

### 3. Danh sách "văn AI" cần tránh — tự kiểm trước khi báo xong
Đọc lại, đánh dấu nếu gặp: câu đối lập giả tạo ("Không chỉ... mà còn..."), liệt kê phủ định lặp ba lần trở lên, câu hỏi tự đặt tự trả lời ngay sau, mở bài sáo rỗng ("Trong thế giới hiện đại..."), dùng gạch ngang dài (—) thay dấu câu thường quá nhiều lần. Có thì trả về `landing-page-content` sửa, không tự sửa ở đây (ngoài phạm vi Skill này).

### 4. Nút hành động phải hoạt động thật trên trang khách sẽ nhìn
Nút hành động chính của mỗi trang phải trỏ tới một đích thật trên site (mục/trang có sẵn) hoặc một khối dự phòng ngay trên trang (vd số điện thoại, Zalo) — không phải `#`, không phải nút vô hiệu, không phải placeholder. Thiếu đích thật (vd chưa có link đặt lịch) thì liệt kê vào kết luận của báo cáo (mục "Việc chuyển vào `52-client-pending.md`") để `waker-package` gom vào tệp đó; Skill này không tự tạo hay sửa `52-client-pending.md` (tệp đó do `waker-package` làm chủ, có thể chưa tồn tại ở bước này) — không để nút chết trong khi vẫn báo "Đạt".

## Đầu ra (tệp chủ)
`70-qa/conversion-report.md` theo `templates/conversion-report.md`.

## Tiêu chuẩn
`standards/content.md`, `standards/seo.md` SEO-14b.

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "Đã kiểm chữ lúc viết content rồi, giờ dựng xong chắc không đổi" | Chữ trong bối cảnh trang thật (gần ảnh, gần nút, trong bố cục thật) đọc khác bản thảo — đây là lý do Skill này tồn tại riêng, không trùng lặp `landing-page-content`. |
| "7 điểm CRO nghe như ý kiến chủ quan, chấm đại cho xong" | Mỗi điểm phải ghi vị trí cụ thể và cách sửa cụ thể nếu chấm "Cần sửa"; chấm mà không ghi vị trí thì chưa đủ, không được tính là đã kiểm. |
| "Nút hành động trỏ `#` tạm, trong báo cáo vẫn ghi Đạt vì nội dung nút đúng" | Nút không hoạt động là "Cần sửa" dù chữ trên nút đúng — nội dung và đường dẫn là hai việc khác nhau, cả hai đều phải đạt. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Có điểm nào trong 7 điểm chấm "Cần sửa" mà không ghi vị trí cụ thể không?
- Có nút hành động nào trỏ tới `#`, `javascript:void(0)`, hay không trỏ đi đâu mà vẫn được chấm Đạt không?
- Việc cần công cụ ngoài (vd đo tỉ lệ chuyển đổi thật, A/B test) có bị nhầm thành việc tự chấm được không — những việc này ghi UNKNOWN, không tự đoán.

## Tự kiểm
- Đủ 7 điểm, mỗi điểm có trạng thái và vị trí khi "Cần sửa".
- Đủ bốn kiểu tuyên bố không căn cứ đã rà qua chữ thật trên trang.
- Mọi nút hành động chính đã xác nhận trỏ tới đích thật hoặc đã ghi vào `52-client-pending.md`.

## Dừng khi
Chữ trên trang khác bản thảo đã duyệt mà không rõ vì sao (html-build có thể đã tự đổi). Báo PO, không tự sửa chữ ở Skill này.
