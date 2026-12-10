# Kể chuyện bằng cuộn trang (phương pháp)

Tham khảo: skill `scroll-craft` của Nate Herk (repo nateherkai/scroll-craft, giấy phép MIT). Bản này viết lại bằng lời AWPS, chọn phần hợp chuẩn Waker; không chép mã, không dùng dịch vụ tạo ảnh ngoài (kie.ai) của repo đó. Trạng thái: PROPOSED.

Dùng cho mức Chuẩn và Nâng cao, khi brief muốn trang "có trải nghiệm" chứ không chỉ là trang tài liệu. Không bắt buộc; trang dịch vụ đơn giản vẫn ưu tiên rõ ràng và chuyển đổi.

## 1. Cuộn là một dòng thời gian

Xem thanh cuộn như nút tua phim: mỗi khu vực cư xử khác nhau đủ để người xem tò mò đi tiếp. Nhưng chữ phải là chữ thật (HTML), không phải ảnh chụp chữ, để còn đọc được, dịch được, và SEO.

## 2. Đường cảm xúc và một đỉnh

- Vẽ đường cảm xúc cho cả trang: mở bằng tò mò, qua vài trạng thái (nhận ra, tin, muốn), tới một **đỉnh** duy nhất rồi hạ xuống hành động.
- Chỉ một đỉnh mỗi trang. Nhiều đỉnh thành không có đỉnh nào.
- Với site cứu hộ, đỉnh có thể là khoảnh khắc "xe kéo tới nơi"; với vệ sinh công nghiệp là "trước và sau khi làm sạch".

## 3. Một "signature move"

Mỗi site có đúng một chuyển động đặc trưng, làm kỹ, đặt ở đỉnh. Phần còn lại tiết chế. Đây là thứ khiến người xem kể cho người khác, cũng là thứ phân biệt với site mẫu.

## 4. Ràng buộc Waker đặt lên phương pháp này

| Nguyên tắc scroll-craft | Áp vào AWPS |
| --- | --- |
| Chữ thật nằm trên, không phải ảnh | Bắt buộc. SEO và truy cập cần chữ thật |
| Chuyển động tiết chế | Giữ. Mức Cơ bản vẫn mặc định |
| Hero nhiều lớp theo chiều sâu | Được, nhưng bằng CSS, ảnh có `width`/`height`, lớp nền không chặn nút hành động |
| Tạo ảnh photoreal bằng dịch vụ ngoài | Không dùng trong AWPS; ảnh theo `standards/images.md`, ảnh AI chỉ khi PO duyệt |
| Kiểm bằng cách chụp màn hình khi cuộn | Lấy, thành bước kiểm (mục 6) |

## 5. Bố cục mobile riêng, không phải thu nhỏ desktop

scroll-craft tách hẳn bố cục mobile. AWPS theo tinh thần đó: mobile không phải desktop bóp nhỏ. Hiệu ứng chỉ chạy được bằng con trỏ (hover, theo chuột) phải có phiên bản chạm hoặc tắt trên mobile và khi giảm chuyển động.

## 6. Kiểm bằng cách cuộn thật

Khi mở được trình duyệt (cổng G2), chụp màn hình ở nhiều vị trí cuộn, ở ba trạng thái: desktop, mobile 390x844, và `prefers-reduced-motion: reduce`. Dưới reduced-motion, trang phải vẫn đọc được: không khối nào kẹt ở trạng thái ẩn, không mất điều hướng.

Lưu ý trung thực (rút từ verify.md của repo đó): trình duyệt headless không tái hiện được máy iPhone thật (bộ giải mã video, chế độ tiết kiệm pin, cảm ứng). Vì vậy kết quả chụp tự động chỉ là một phần; chỗ cần máy thật thì ghi NOT TESTED, không ghi PASS.

## 7. Hiện khi cuộn tới, không cần thư viện (bổ sung, học từ MengTo/Skills `animation-on-scroll`, MIT)

Mức Cơ bản và Chuẩn dùng cách này thay vì ScrollTrigger của GSAP:

1. Một `IntersectionObserver` theo dõi các phần tử có lớp đánh dấu (vd `.reveal`), `threshold` khoảng 0,15-0,2.
2. Khi phần tử vào khung nhìn: thêm lớp `is-visible`, chỉ đổi `opacity` và `transform: translateY()` (không đổi `height`/`top`, theo PF-08).
3. Bỏ theo dõi phần tử ngay sau khi đã hiện một lần (`observer.unobserve(el)`) — tránh phần tử chạy lại nhiều lần khi cuộn lên xuống, trừ khi hiệu ứng đó được thiết kế để lặp.
4. Phần tử phải hiện được (không ẩn vĩnh viễn) khi JavaScript tắt hoặc lỗi: đặt trạng thái hiện là mặc định trong CSS, lớp `.reveal` (chưa `is-visible`) mới là trạng thái ẩn tạm, gán bằng JS sau khi xác nhận JS chạy được.

## 8. Mô hình "giảm chuyển động" ba tầng (bổ sung, học từ `iart-ai/web-animation-skills` `accessible-animation`, MIT)

`prefers-reduced-motion: reduce` không nhất thiết phải tắt hết chuyển động; chia theo ba tầng cho dễ quyết:

| Tầng | Khi nào giữ | Ví dụ |
| --- | --- | --- |
| Luôn tắt | Chuyển động chỉ để trang trí, không mang thông tin | Marquee nền, hiệu ứng lấp lánh |
| Rút gọn | Chuyển động giúp hiểu thao tác, nhưng có thể làm tức thì thay vì có hoạt hình | Hiện/ẩn menu, chuyển tab |
| Vẫn giữ (rất hạn chế) | Chuyển động chính là nội dung, không có nó thì mất thông tin | Biểu đồ minh hoạ số liệu thay đổi theo thời gian (hiếm gặp ở site AWPS) |

Mặc định cho site AWPS: hầu hết hiệu ứng thuộc tầng "Luôn tắt" hoặc "Rút gọn". Tầng "Vẫn giữ" chỉ dùng khi PO xác nhận rõ, vì rất hiếm khi cần ở landing page/site doanh nghiệp.
