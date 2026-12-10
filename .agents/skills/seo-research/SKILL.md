---
name: seo-research
description: Nghiên cứu từ khóa, search intent, GEO (được AI trích dẫn), đối thủ có cấu trúc, và đề xuất danh sách trang, hướng chuyển đổi cho một website từ 00-brief.md; dùng trước khi viết content, không viết nội dung trang.
license: proprietary
compatibility: Cần 00-brief.md đã đủ ngành, địa bàn, khách mục tiêu.
metadata:
  version: "0.2"
  status: approved
  owner-group: content-seo
---

# seo-research

## Mục đích
Cho Content biết viết cho ai, từ khóa nào, mỗi trang phục vụ search intent gì, và hành động chuyển đổi đặt ở đâu.

## Khi dùng
Sau `00-brief.md`, trước `landing-page-content`. Không viết nội dung trang.

## Đầu vào
`00-brief.md` (ngành, địa bàn, khách mục tiêu, đối thủ); `.agents/skills/landing-page-content/references/seo-checklist.md`.

## Cách làm
1. Liệt kê từ khóa chính và phụ theo cụm, mỗi cụm một search intent (thông tin, điều hướng, so sánh, giao dịch).
2. Gắn mỗi cụm vào một trang; đề xuất danh sách trang và trang ưu tiên.
3. Ghi đối thủ đã xem, điều nên học, điều nên tránh theo 5 nhóm khoảng trống ở `standards/seo.md` mục 7 (sơ sài / không nguồn / thiếu góc nhìn / đã cũ / thiếu cấu trúc), mỗi mục kèm mức ưu tiên. Không chép nhận diện hay nội dung.
4. Đề xuất hướng chuyển đổi cho từng trang (gọi, Zalo, form, giỏ hàng).
5. Với trang quan trọng, ghi chú vị trí dự kiến đặt "khối trả lời" GEO (SEO-19, `standards/seo.md` mục 6) để `landing-page-content` viết đúng chỗ — không viết nội dung khối đó, chỉ đánh dấu vị trí và ý chính.
6. Số liệu tìm kiếm chỉ ghi khi có nguồn công cụ và ngày lấy; không có thì để UNKNOWN. Việc cần công cụ AWPS chưa có (thứ hạng thật, lưu lượng, trích dẫn AI Overviews) ghi UNKNOWN theo `standards/seo.md` mục 8, không tự đoán số.

## Đầu ra (tệp chủ)
`22-seo-plan.md` theo `templates/seo-plan.md`.

## Tiêu chuẩn
`standards/seo.md` SEO-01, SEO-19, SEO-20, mục 7 (phân tích đối thủ), mục 8 (việc cần công cụ).

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "Không có công cụ đo thứ hạng thật, thôi ước lượng đại cho có số" | Số ước lượng không nguồn còn tệ hơn để trống: khách hoặc Content sẽ tưởng là số thật. Ghi UNKNOWN, nói rõ cần công cụ nào. |
| "Hai trang hơi trùng từ khóa nhưng chắc không sao, khách ít khi để ý" | Hai trang tranh cùng từ khóa làm cả hai yếu đi khi lên mạng thật (keyword cannibalization) — việc này do AWPS gây ra, khách không thấy lúc duyệt bản nháp nhưng ảnh hưởng về sau. Sửa ngay ở bước này, rẻ hơn sửa sau khi đã viết content. |
| "Ghi khoảng trống đối thủ chung chung cho nhanh, Content tự hiểu" | Content không mở lại trang đối thủ; "viết hay hơn" không phải hướng dẫn dùng được. Phải nói rõ sơ sài ở đâu, thiếu góc nhìn nào. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Có trang nào trong sơ đồ chia sẻ cụm từ khóa chính với trang khác không?
- Mỗi khoảng trống đối thủ đã gán đúng một trong 5 nhóm ở `standards/seo.md` mục 7 chưa, hay còn ghi chung chung?
- Có số liệu nào trong báo cáo không ghi nguồn và ngày lấy không?

## Tự kiểm
- Mỗi trang có đúng một cụm từ khóa chính, không hai trang tranh cùng từ khóa.
- Không có số liệu tìm kiếm thiếu nguồn.
- Danh sách trang khớp hoặc giải thích khác biệt với brief.
- Trang quan trọng có ghi vị trí khối trả lời GEO dự kiến.

## Dừng khi
Brief thiếu ngành, địa bàn hoặc khách mục tiêu. Trả về Đầu bài.
