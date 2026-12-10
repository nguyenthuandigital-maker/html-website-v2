---
name: landing-page-content
description: Viết nội dung từng trang, sơ đồ trang và meta cho một website dựa trên brief và brand, không bịa dữ kiện; dùng sau brand-guideline. Không chọn ảnh (image-sourcing), không dựng HTML (html-build), không kiểm điểm chuyển đổi (conversion-readiness làm sau khi dựng xong).
license: proprietary
compatibility: Cần 00-brief.md, 10-brand-guideline.md, 22-seo-plan.md đã có.
metadata:
  version: "0.3"
  status: approved
  owner-group: content
---

# landing-page-content

## Mục đích
Viết chữ trên trang, title, meta description, sơ đồ trang, đúng giọng và đúng dữ kiện thật.

## Khi dùng
Sau `00-brief.md` và `10-brand-guideline.md`. Không dùng để chọn ảnh hay dựng HTML.

## Đầu vào
`00-brief.md`, `10-brand-guideline.md`, `22-seo-plan.md`, dữ kiện thật; `references/seo-checklist.md`.

## Cách làm
1. Lập `21-sitemap.md`: mỗi trang một dòng gồm URL, loại (PT-A/PT-B), từ khóa chính, title, meta description.
2. Viết từng trang PT-A vào `20-content/<trang>.md` theo giọng đã chốt và checklist SEO.
3. Dữ kiện chưa có (giá, số năm, số khách, giải thưởng, chứng nhận): để trống, ghi vào mục "Thiếu dữ kiện" cuối tệp trang.
4. Gợi ý ảnh cần cho từng khối để `image-sourcing` dùng.
5. Với nhóm trang khuôn mẫu (PT-B — chi nhánh, phòng/hạng phòng, dịch vụ...): trước khi viết, kiểm `00-brief.md` đã có danh sách instance thật chưa (tên, dữ kiện cơ bản từng cái). Chưa có thì dừng, hỏi PO — không tự đặt tên/số lượng instance. Có rồi thì chốt **khuôn nội dung** một lần (danh sách trường bắt buộc, vd chi nhánh: tên, địa chỉ, giờ mở cửa, hotline, mô tả ngắn, điểm khác biệt), ghi khuôn đó ở đầu `20-content/<nhom>.md`, rồi viết nội dung từng instance đúng đủ khuôn — không thiếu trường ở instance này so với instance khác. Điền bảng nhóm trong `21-sitemap.md` (nguồn danh sách duy nhất, xem `standards/page-types.md`).

## Đầu ra (tệp chủ)
`20-content/` và `21-sitemap.md`.

## Tiêu chuẩn
`standards/content.md`, `standards/seo.md` SEO-05 đến SEO-14, SEO-14b, SEO-19, `standards/page-types.md` khi có nhóm PT-B.

## Lỗi đã gặp khi chạy thử
- Câu chèn từ khóa kiểu "<từ khóa> của <tên thương hiệu>": viết lại thành câu tự nhiên, thương hiệu làm chủ ngữ.
- Chữ nhiều nghĩa trong tiếng Việt ("một số hotline" đọc thành "vài số"): đọc lại câu như khách, đổi cách nói.
- Title phải có tên thương hiệu đầy đủ như brief, không rút gọn.

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "Khách chắc chắn có hơn 10 năm kinh nghiệm, ghi đại số tròn cho mượt câu" | Đây chính là bịa dữ kiện (SS-03). Con số dù "chắc đúng" vẫn phải có trong brief hoặc do khách xác nhận; không có thì để trống, ghi vào "Thiếu dữ kiện". |
| "Câu này nghe hơi giống quảng cáo nhưng không hẳn là bịa, chắc không sao" | Bốn kiểu bịa thường gặp: bỏ bớt điều kiện kèm theo một con số (vd "miễn phí" mà thật ra có điều kiện), ngụ ý một điều chưa xác nhận như thể đã xác nhận, nói giảm nhẹ một tuyên bố khách đã từ chối, gán một chứng nhận/danh hiệu khách không có. Đọc lại câu theo 4 kiểu này trước khi cho qua. |
| "Trang chưa có nút hành động thật, để tạm `#` hay `javascript:void(0)`, Waker nối sau" | Nút hành động phải trỏ tới nơi thật (trang/mục có sẵn trên site) hoặc một khối dự phòng ngay trên trang; không để trống/giả. Thiếu đường dẫn thật thì ghi rõ vào "Thiếu dữ kiện" kèm ghi chú bàn giao, không để nút chết. |
| "Giọng văn na ná vài câu quen thuộc kiểu AI, chắc khách không để ý" | Các dấu hiệu "văn AI" dễ thấy: câu đối lập giả tạo ("Không chỉ... mà còn..."), liệt kê phủ định ba lần, câu hỏi tự đặt tự trả lời, mở bài sáo rỗng, gạch ngang dài (—) thay dấu câu thường. Đọc lại và sửa trước khi cho qua, không chờ khách phát hiện. |
| "Nhóm chi nhánh/phòng chỉ có vài cái, viết tay từng trang cho nhanh, khỏi lập khuôn nội dung" | Lỗi quan sát được trên site thật quy mô nhỏ y vậy (vài chi nhánh) vẫn thiếu trường lệch nhau giữa các instance. Lập khuôn trước (`standards/page-types.md`) rồi điền, không viết tay độc lập từng trang. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Có câu nào nêu con số, giải thưởng, chứng nhận mà không lật lại được trong brief hoặc xác nhận của khách không?
- Nút hành động chính của mỗi trang có trỏ tới nơi thật chưa, hay còn là placeholder?
- Đọc to từng câu như một người lạ: có nghe ra nghĩa khác không mong muốn không (xem mục "Lỗi đã gặp khi chạy thử")?
- Với nhóm PT-B: có instance nào thiếu trường mà instance khác trong cùng nhóm có không? Danh sách instance trong `21-sitemap.md` có phải nguồn duy nhất (không viết tay riêng ở nơi khác) không?

## Tự kiểm
- Không có con số, đánh giá, giải thưởng, chứng nhận nào không có nguồn.
- Từ khóa không nhồi; mỗi trang có title và meta.
- Mỗi trang có mục "Thiếu dữ kiện" (có thể rỗng).
- Nút hành động chính mỗi trang trỏ tới nơi thật hoặc được ghi rõ là thiếu, không để placeholder chết.
- Chữ cần khách duyệt, ghi ngày duyệt khi có (W01).
- Mỗi nhóm PT-B có khuôn nội dung ghi rõ ở đầu tệp, mọi instance điền đủ khuôn đó.

## Dừng khi
Thiếu từ khóa hoặc đối tượng mà không thể suy ra từ brief. Hỏi PO.
