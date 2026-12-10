---
name: motion-spec
description: Chọn mức motion, tính cách chuyển động và danh sách hiệu ứng từ thư viện Motion cho một website, chốt thông số riêng; dùng sau brand-guideline. Không viết mã, không dựng HTML (việc của html-build).
license: proprietary
compatibility: Cần 00-brief.md và 10-brand-guideline.md đã có trước.
metadata:
  version: "0.2"
  status: approved
  owner-group: brand-motion
---

# motion-spec

## Mục đích
Chốt motion cho một site: tính cách chuyển động, mức, hiệu ứng được dùng, hiệu ứng cấm, thông số.

## Khi dùng
Sau `10-brand-guideline.md`. Không viết mã hay CSS thật (đó là `html-build`); không chọn màu/phông (đó là `brand-guideline`).

## Đầu vào
`00-brief.md`, `10-brand-guideline.md`, `library/motion/README.md`, `library/motion/references/motion-direction.md`, `library/motion/references/scroll-storytelling.md`, `library/motion/references/gsap-exception.md`.

## Cách làm
1. Trả lời 8 câu hỏi "tính cách chuyển động" ở `motion-direction.md` mục 1, chọn một tính cách chủ đạo (mục 2). Ghi vào `11-motion-spec.md` trước khi chọn hiệu ứng.
2. Mặc định mức Cơ bản. Chuẩn hoặc Nâng cao (V3) chỉ khi PO yêu cầu rõ.
3. Chọn hiệu ứng từ thư viện theo mức, khớp tính cách đã chọn ở bước 1. Ngành chưa có hiệu ứng riêng thì đề xuất hiệu ứng mới, PO duyệt rồi mới thêm vào thư viện.
4. Ghi thông số riêng của site, tham chiếu bảng thời lượng/stagger ở `motion-direction.md` mục 3. Số của Duy Đoan (dịch chuyển tối đa 14px, accordion 220ms, Hero Sweep 0,5 giây mỗi 4,5 giây) chỉ là tham chiếu quan sát, không phải ngưỡng đã duyệt.
5. Hiệu ứng chạy liên tục (marquee, sweep) phải có nút bật/tắt và dừng khi người dùng bật giảm chuyển động.
6. Hỗ trợ `prefers-reduced-motion` là bắt buộc, theo mô hình ba tầng ở `scroll-storytelling.md` mục 8 (không phải tắt tất cả theo kiểu tất-cả-hoặc-không).
7. Ưu tiên CSS và JS thuần (xem cách hiện-khi-cuộn không cần thư viện ở `scroll-storytelling.md` mục 7). Thư viện ngoài (GSAP) chỉ khi PO duyệt ngoại lệ: theo `library/motion/references/gsap-exception.md`.
8. Site muốn kể chuyện bằng cuộn: theo `library/motion/references/scroll-storytelling.md` (một đỉnh, một signature move, chữ thật, bố cục mobile riêng).

## Đầu ra (tệp chủ)
`11-motion-spec.md` theo `templates/motion-spec.md`.

## Tiêu chuẩn
`standards/accessibility.md` A11Y-10, A11Y-11, `standards/performance-frontend.md` PF-08.

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "Site này đơn giản, bỏ qua bước chọn tính cách chuyển động cũng được" | Bỏ bước này là lý do các site làm trước đây có hiệu ứng không nhất quán (ease-out dứt khoát trộn nảy vui nhộn). Bước chỉ mất vài dòng, không đáng bỏ. |
| "`prefers-reduced-motion` để `html-build` lo, mình chỉ chọn hiệu ứng" | `html-build` làm theo đúng mô tả trong `11-motion-spec.md`; nếu Skill này không ghi rõ hiệu ứng nào thuộc tầng nào (mục 8 `scroll-storytelling.md`), `html-build` không có căn cứ để quyết, dễ tắt nhầm hoặc giữ nhầm. |
| "Khách thích hiệu ứng nảy mạnh, chiều theo luôn" | Vẫn ghi vào mục thông số và nói rõ đây là lựa chọn khách, không phải mặc định của tính cách đã chọn ở bước 1 — để lần sửa sau biết lý do khác thường. |
| "GSAP làm nhanh hơn, dùng luôn cho tiện, xin duyệt sau" | Sai thứ tự. `gsap-exception.md` yêu cầu PO duyệt trước khi ghi vào `11-motion-spec.md`, không phải ghi trước xin sau. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Có hiệu ứng nào trong danh sách không khớp tính cách chuyển động đã chọn ở bước 1 mà không ghi lý do khác thường không?
- Mọi hiệu ứng chạy liên tục đã có cách tắt chưa, hay chỉ ghi "có nút tắt" mà chưa nói tắt bằng cách nào?
- Nếu site có dùng cả thư viện cuộn mượt và ScrollTrigger, đã ghi cách nối hai thư viện chưa (xem `gsap-exception.md` mục nối Lenis/ScrollTrigger)?

## Tự kiểm
- Có mục "Tính cách chuyển động" trả lời đủ ở `11-motion-spec.md`.
- Mỗi hiệu ứng được chọn có trong thư viện hoặc đánh dấu PROPOSED.
- Có hiệu ứng cấm dùng (có thể là "không có").
- Có cách tắt cho hiệu ứng chạy liên tục.
- Mỗi hiệu ứng đã gán vào một trong ba tầng giảm-chuyển-động ở `scroll-storytelling.md` mục 8.

## Dừng khi
Thư viện chưa có mã và demo mà site cần hiệu ứng cụ thể. Ghi vào việc còn mở, hỏi PO.
