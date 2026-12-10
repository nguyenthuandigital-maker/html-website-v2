# Chọn "tính cách" chuyển động cho một site (phương pháp)

Tham khảo: nội dung phương pháp (không phải định dạng Lottie) trong `lottiefiles/motion-design-skill` (giấy phép MIT), và một phần từ `iart-ai/web-animation-skills` (`accessible-animation`, MIT) và `MengTo/Skills` (`animation-on-scroll`, `optimize-web-animations`, MIT). Bản này viết lại bằng lời AWPS; không dùng định dạng Lottie (JSON + trình phát runtime) vì AWPS dựng HTML tĩnh, không có bước xuất từ After Effects. Trạng thái: PROPOSED.

Tài liệu này trả lời câu hỏi **"site này nên chuyển động như thế nào"** trước khi `motion-spec` chọn hiệu ứng cụ thể — giúp các lựa chọn hiệu ứng nhất quán với nhau thay vì mỗi hiệu ứng một kiểu.

## 1. Tám câu hỏi trước khi chọn hiệu ứng đầu tiên

1. Ngành của khách nghiêm túc hay vui vẻ? (y tế/cứu hộ khác thời trang/giải trí)
2. Khách mục tiêu quen công nghệ ở mức nào? (ảnh hưởng độ tinh tế được phép)
3. Cảm xúc muốn gợi ở khoảnh khắc chính là gì? (tin tưởng, phấn khích, yên tâm...)
4. Thương hiệu đã có "tính cách chuyển động" chưa, hay AWPS đang đặt nền đầu tiên?
5. Thiết bị khách mục tiêu dùng chủ yếu là gì? (ảnh hưởng ngân sách hiệu năng, mục 4)
6. Site có mấy khoảnh khắc cần nhấn? (không phải mọi khối đều cần hiệu ứng)
7. Có hiệu ứng nào đối thủ dùng mà khách muốn tránh giống không?
8. Có hiệu ứng nào tuyệt đối cấm theo ngành (vd rung lắc mạnh cho site y tế) không?

Ghi câu trả lời ngắn vào `11-motion-spec.md`, mục "Tính cách chuyển động", trước khi liệt kê hiệu ứng.

## 2. Bốn "tính cách chuyển động" tham khảo (không phải danh mục đóng)

| Tính cách | Easing xu hướng | Tốc độ xu hướng | Hợp ngành |
| --- | --- | --- | --- |
| Tự tin, chắc chắn | ease-out rõ, ít nảy | Nhanh, dứt khoát | Cứu hộ, pháp lý, tài chính |
| Ấm áp, thân thiện | ease-in-out mềm | Vừa phải | Dịch vụ gia đình, giáo dục trẻ em |
| Cao cấp, tinh tế | ease rất mượt, gần như không nảy | Chậm, có chủ ý | Nội thất cao cấp, làm đẹp |
| Năng động, vui | có nảy nhẹ (overshoot nhỏ) | Nhanh, có nhịp | Sự kiện, F&B, giải trí |

Một site chọn **một** tính cách chủ đạo; không trộn ease-out dứt khoát với nảy vui nhộn trong cùng site. Ngành chưa khớp cột nào thì PO chọn tính cách gần nhất, ghi lý do.

## 3. Ngân sách thời lượng, độ trễ xếp tầng (stagger) — bảng tham chiếu

| Việc | Thời lượng gợi ý | Ghi chú |
| --- | --- | --- |
| Hiện/ẩn một phần tử nhỏ (nút, icon) | 150-250ms | Khớp số của Duy Đoan đã có (accordion 220ms) |
| Hiện một khối nội dung khi cuộn tới | 400-600ms | Dài hơn gây cảm giác chờ |
| Stagger giữa các phần tử trong một nhóm (thẻ, danh sách) | 40-80ms mỗi phần tử | Nhóm quá 8-10 phần tử: giảm còn 20-40ms hoặc bỏ stagger |
| Chuyển cảnh toàn trang / Hero Sweep | Theo số đã ghi trong `motion-spec/SKILL.md` (0,5 giây mỗi 4,5 giây) — đây vẫn là quan sát, không phải ngưỡng đã duyệt |

Vượt các mốc trên không phải lỗi, nhưng phải có lý do ghi lại (vd khách yêu cầu chậm rãi vì ngành cao cấp).

## 4. Mười hai nguyên tắc hoạt hình cổ điển, chọn lọc phần hợp UI web

Từ 12 nguyên tắc hoạt hình của Disney, phần còn hợp khi chuyển sang chuyển động giao diện web (không phải phim hoạt hình):

- **Ease in/ease out**: không dùng chuyển động tuyến tính (linear) cho thứ người dùng cảm nhận trực tiếp; tuyến tính chỉ hợp cho thứ chạy nền liên tục đều (marquee).
- **Dự báo (anticipation)**: một chuyển động nhỏ ngược hướng trước khi vào hành động chính giúp mắt bắt kịp — dùng tiết chế, không lạm dụng.
- **Theo sau và chồng lấn (follow-through/overlap)**: các phần tử trong một nhóm không nên bắt đầu và kết thúc cùng lúc; stagger (mục 3) chính là áp dụng nguyên tắc này.
- **Phóng đại (exaggeration)**: dùng rất ít trong UI nghiêm túc; có thể dùng ở các site "năng động, vui" (mục 2) cho micro-interaction nhỏ (nút, icon), không dùng cho nội dung chính.
- Các nguyên tắc còn lại (squash/stretch, arcs, solid drawing, appeal...) thuộc về hoạt hình nhân vật, không áp trực tiếp vào chuyển động giao diện — bỏ qua.

## 5. Ngân sách hiệu năng theo tầng thiết bị

| Tầng thiết bị | Số hiệu ứng chạy đồng thời tối đa | Ghi chú |
| --- | --- | --- |
| Máy tính, điện thoại đời mới | Không giới hạn cứng, vẫn theo PF-08 | |
| Điện thoại tầm trung/cũ (ước lượng theo đối tượng khách mục tiêu nếu brief có nói) | Giảm còn hiệu ứng thiết yếu (hiện/ẩn khi cuộn); bỏ hiệu ứng trang trí thuần tuý | Không có cách đo tự động trong AWPS hiện tại; PO/Content quyết theo mô tả khách hàng trong brief |

## 6. Ghi vào đâu

Mục "Tính cách chuyển động" và bảng thời lượng/stagger đã chọn: `11-motion-spec.md`. Không tạo tệp mới; đây là phần bổ sung cho mục đã có trong `templates/motion-spec.md`.
