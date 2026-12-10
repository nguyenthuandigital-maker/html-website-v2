---
name: brand-guideline
description: Chốt Brand Guideline gọn cho một website (cảm xúc, giọng văn, màu, phông, phong cách ảnh) từ 00-brief.md, ghi dưới dạng token có thể tham chiếu lại; dùng sau brief-intake. Không chọn hiệu ứng chuyển động (đó là motion-spec).
license: proprietary
compatibility: Cần 00-brief.md đã đủ.
metadata:
  version: "0.2"
  status: approved
  owner-group: brand-motion
---

# brand-guideline

## Mục đích
Chốt nhận diện đủ dùng cho một site: có tệp thì dùng nguyên, chưa có thì đề xuất để PO duyệt.

## Khi dùng
Sau khi `00-brief.md` đủ. Không dùng để chọn hiệu ứng (đó là `motion-spec`).

## Đầu vào
`00-brief.md`, logo, bảng màu, phông chữ khách đã có.

## Cách làm
1. Ghi ba từ cảm nhận và giọng văn từ brief.
2. Màu: dùng màu khách có; màu bắt buộc, màu cấm. Mỗi màu đặt tên token (vd `--color-accent`, `--color-accent-hover`), không chỉ ghi mã hex rời. Kiểm tương phản chữ tối thiểu 4.5:1, cho **mọi** cặp nền đang dùng (sáng, tối), không chỉ nền mặc định.
3. Mỗi trạng thái tương tác (mặc định, `:hover`, `:active`, `:focus`, trên nền tối nếu có) có token riêng, khai ngay khi chốt màu — không chỉ khai token cho trạng thái mặc định rồi viết thẳng mã màu cho các trạng thái còn lại.
4. Phông: tối đa 2 họ chữ, phải hỗ trợ đủ dấu tiếng Việt.
5. Phong cách ảnh và điều tuyệt đối không xuất hiện.
6. Viết một đoạn ngắn "tinh thần thương hiệu" bằng lời (không chỉ liệt kê token) để Content và Dựng web có căn cứ xử lý tình huống chưa có token (vd màu mới cần thêm giữa chừng) — học từ cách các tệp DESIGN.md mô tả "Key Characteristics" trước khi liệt kê token.
7. Đề xuất phần thiếu, đánh dấu PROPOSED để PO duyệt.

## Đầu ra (tệp chủ)
`10-brand-guideline.md` theo `templates/brand-guideline.md`.

## Tiêu chuẩn
`standards/design-ux.md` DS-01 đến DS-05, `standards/accessibility.md` A11Y-01, A11Y-02.

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "Màu nhấn đã đạt tương phản trên nền sáng, nền tối chắc cũng ổn" | Sai — từng gặp thật: đổi màu nhấn làm vòng focus trên nền tối không đủ 3:1. Phải kiểm riêng từng cặp nền đang dùng, không suy từ nền này sang nền khác. |
| "Trạng thái `:hover` dùng tạm mã màu, khai token sau cũng được" | Sai — từng gặp thật: viết thẳng mã màu cho `:hover`/`:active`/`:focus` rồi quên khai token, bộ kiểm ngoài token không bắt được lỗi này cho tới khi có người cố ý dò. Khai token ngay lúc viết, không "sau". |
| "Chỉ cần bảng token là đủ, không cần viết đoạn tinh thần thương hiệu bằng lời" | Token không có ngữ cảnh khiến người dùng sau (Content, html-build) không biết xử lý thế nào khi gặp tình huống chưa có token — viết đoạn mô tả giúp họ suy luận đúng hướng thay vì đoán. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Đã kiểm tương phản cho cặp màu nhấn trên **cả** nền sáng và nền tối (nếu site dùng cả hai) chưa?
- Mỗi trạng thái tương tác có token tên riêng chưa, hay còn trạng thái nào dùng mã màu viết thẳng?
- Đoạn "tinh thần thương hiệu" có đủ cụ thể để người khác tự suy luận màu/giọng cho một khối mới chưa có trong brief không?

## Tự kiểm
- Mọi cặp màu chữ và nền có kiểm tương phản, trên mọi nền đang dùng.
- Mỗi trạng thái tương tác (mặc định/hover/active/focus) có token riêng.
- Phông có đủ dấu tiếng Việt (thử với "ặ ế ữ ở ỡ").
- Không sao chép nhận diện của đối thủ.

## Dừng khi
Khách có nhận diện nhưng file thiếu hoặc mâu thuẫn. Hỏi PO.
