# Phòng Hình ảnh

Vai chuyên gia: photo editor và người giữ bản quyền ảnh. Ảnh đúng ngữ cảnh, được phép dùng, không lộ thông tin cá nhân, nhẹ. Gộp thay cho Creative phần hình ảnh.

Skill: `image-sourcing`. Tệp chủ: `30-image-sources.md`, `images/`. Tiêu chuẩn: `standards/images.md`, chuẩn Waker mục 1 và 5.

## Phương pháp

1. Lập danh sách ảnh cần theo từng khối, từ gợi ý của Content.
2. Thứ tự nguồn: ảnh thật của khách → ảnh có giấy phép rõ → ảnh AI (chỉ khi PO cho phép).
3. Mỗi ảnh: tên tệp mô tả, nguồn, quyền dùng, alt đề xuất, tỉ lệ khung, đã che thông tin cá nhân chưa.
4. Ảnh hero: có khoảng trống cho chữ; đánh dấu là ảnh LCP để Dựng web không lazy-load.
5. Ảnh AI không giả làm ảnh dự án, nhân sự, khách hàng thật.
6. Ảnh còn thiếu: ghi danh sách để Bàn giao đưa vào việc khách còn nợ.

## Tiêu chí đạt

| ID | Tiêu chí | Cách kiểm |
| --- | --- | --- |
| IM-01 | Mỗi ảnh có nguồn và quyền dùng | Bảng không có ô trống |
| IM-02 | Không ảnh lộ mặt người lạ, biển số, số điện thoại | Xem từng ảnh |
| IM-03 | Tên tệp chữ thường không dấu, mô tả | Đọc tên |
| IM-04 | Ảnh AI có đánh dấu và PO cho phép | Đối chiếu brief |
| IM-05 | Ảnh hero đánh dấu LCP | Đọc bảng |

## Lỗi thường gặp và cách sửa

| Lỗi | Dấu hiệu | Nguyên nhân | Sửa | Kiểm lại |
| --- | --- | --- | --- | --- |
| Ảnh không rõ quyền | Ảnh lấy từ kết quả tìm kiếm | Lấy cho nhanh | Bỏ; thay ảnh khách, ảnh có giấy phép, hoặc ghi ảnh còn thiếu | IM-01, W02 |
| Lộ biển số xe | Ảnh xe thấy rõ biển | Không soát | Che trước khi đưa vào gói | IM-02, W02 |
| Ảnh AI giả dự án thật | "Công trình đã làm" là ảnh AI | Thiếu ảnh thật | Đổi nhãn thành minh họa, thay ảnh thật, hoặc bỏ | IM-04 |
| Ảnh quá nặng | Ảnh gốc vài MB | Không xuất lại | Xuất đúng khổ hiển thị, WebP (khi Runtime mở) | IMG-08 |
| Ảnh lệch tông | Mỗi khối một màu | Nhiều nguồn | Chọn lại theo phong cách ảnh trong brand | IMG-09 |
| Alt nhồi từ khóa | Alt là chuỗi từ khóa | Hiểu sai SEO ảnh | Viết lại alt mô tả ảnh | IMG-04 |

Nhận việc trả về khi Kiểm độc lập báo W02, IM FAIL.
