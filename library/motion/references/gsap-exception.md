# Dùng GSAP như một ngoại lệ (mức Nâng cao)

Tham khảo: bộ skill chính thức của GreenSock (repo greensock/gsap-skills, giấy phép MIT): gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-performance, gsap-plugins, gsap-react. Bản này viết lại nguyên tắc; không chép mã. Trạng thái: PROPOSED.

## Vị trí trong AWPS

Chuẩn Waker đang đề xuất "CSS, JS thuần, không thêm thư viện ngoài" (chờ PO duyệt). GSAP là thư viện ngoài, nên **mặc định không dùng**. Chỉ dùng khi:

1. PO duyệt ngoại lệ, ghi vào `00-brief.md` và `11-motion-spec.md`.
2. Hiệu ứng cần GSAP thật sự không làm được gọn bằng CSS (ví dụ ScrollTrigger pin, scrub theo cuộn phức tạp, timeline nhiều bước đồng bộ).
3. IT xác nhận Waker cho phép nhúng tệp JS của thư viện trong gói, hoặc tự host; không phụ thuộc CDN lạ ngoài danh sách cho phép (đối chiếu SEC, `standards/performance-frontend.md` FE-06).

Nếu ba điều trên chưa đủ, làm bằng CSS ở mức Chuẩn.

## Nếu đã được duyệt: nguyên tắc dùng đúng

Từ gsap-performance và gsap-scrolltrigger, phần khớp với tiêu chuẩn AWPS:

- **Chỉ animate `transform` và `opacity`** (x, y, scale, rotation, autoAlpha). Tránh animate `width`, `height`, `top`, `left`, `margin` vì gây layout thrashing. Trùng với PF-08.
- **`will-change: transform`** cho phần tử sắp chạy, bỏ sau khi xong; không đặt tràn lan.
- **Stagger** thay cho nhiều tween delay thủ công; danh sách dài thì chỉ chạy phần nhìn thấy.
- **`gsap.quickTo()`** cho thứ cập nhật liên tục (theo chuột), thay vì tạo tween mới mỗi khung.
- **ScrollTrigger**: dùng `clamp()` để giữ trong biên trang; gọi `ScrollTrigger.refresh()` khi layout đổi; `pin` phải chừa chỗ, không che nút hành động.
- **Dọn dẹp**: hủy timeline và ScrollTrigger khi không cần (quan trọng nếu site có phần tải động); tránh tạo timeline mỗi khung.

## Bắt buộc giữ, dù dùng GSAP

- `prefers-reduced-motion: reduce`: tắt hoặc thay bằng chuyển cảnh tối giản. Trang phải đọc được khi không có animation (A11Y-11).
- Không chặn hiện nút hành động và ảnh hero (PF-01).
- Không gây xô lệch bố cục (CLS, PF-03, PF-05).
- Tải JS có `defer`; thư viện không chặn hiện nội dung chính.

## Dù dùng GSAP hay CSS thuần: nguyên tắc hiệu năng chạy mượt (bổ sung, học từ `iart-ai/web-animation-skills` `60fps-animation`, MIT)

- Chỉ animate thuộc tính "rẻ" cho trình duyệt: `transform` và `opacity` (đã nói ở trên). Thuộc tính "đắt" như `width`, `height`, `top`, `left`, `box-shadow` gây vẽ lại toàn trang mỗi khung hình.
- Cần đổ bóng động (hover nổi lên) mà không đụng `box-shadow` trực tiếp: dùng một lớp giả (pseudo-element) có sẵn bóng, chỉ đổi `opacity` của lớp đó.
- Cần đổi `height`/kích thước (mở accordion, mở rộng thẻ) mà vẫn mượt: đo chiều cao đích trước bằng JS, animate bằng `transform: scaleY()` hoặc dùng kỹ thuật FLIP (đo vị trí trước-sau, animate bằng transform, không animate thuộc tính layout trực tiếp).
- Việc trên là kỹ thuật chung, áp dụng được cả khi không dùng GSAP (mức Cơ bản/Chuẩn bằng CSS thuần).

## Nếu site có dùng thư viện cuộn mượt (Lenis hoặc tương đương) cùng ScrollTrigger

Hai thư viện phải đồng bộ với nhau (cuộn mượt làm lệch vị trí ScrollTrigger tính toán nếu không nối chúng lại). Khi PO duyệt dùng cả hai, Skill phải ghi rõ trong `11-motion-spec.md` cách đã nối (vd gọi `ScrollTrigger.update()` theo sự kiện cuộn của thư viện cuộn mượt) để người sau không tưởng ScrollTrigger bị lỗi khi thấy lệch. Đây vẫn là Advanced, cần PO duyệt riêng như chính GSAP.

## Ghi vào đâu

- Ngoại lệ dùng GSAP: `11-motion-spec.md`, mục "Thư viện ngoài", kèm ngày PO duyệt.
- Phiên bản GSAP và nơi lấy tệp: `51-placeholder-register.md` hoặc ghi chú cho IT.
