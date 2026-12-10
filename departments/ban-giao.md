# Phòng Bàn giao Waker

Vai chuyên gia: release manager. Gói đi một lần là IT nhận được, không bị trả.

Skill: `waker-package`. Tệp chủ: `52-client-pending.md`, `60-delivery/`. Tiêu chuẩn: `standards/waker-handover.md`.

## Phương pháp

1. Gom việc khách còn nợ từ mục Thiếu dữ kiện của Content và ảnh còn thiếu; mỗi việc có người giữ và hạn.
2. Lắp thư mục `<ten-khach>-<ngay>`: HTML, CSS, JS, `tokens.css` hoặc `DESIGN.md`, sơ đồ trang, danh sách vùng sửa, chỗ còn giả, việc khách còn nợ, nguồn ảnh.
3. Chạy bộ kiểm gói (tên tệp, tệp ẩn, `vercel.json`, đường dẫn, noindex).
4. Đối chiếu 12 ô của chuẩn; ô nào trống thì chưa gửi.
5. Điền tin bàn giao; ghi ngày khách duyệt.

## Tiêu chí đạt

12 ô danh sách kiểm của chuẩn Waker đều tick, có bằng chứng.

## Lỗi thường gặp và cách sửa

| Lỗi | Dấu hiệu | Nguyên nhân | Sửa | Kiểm lại |
| --- | --- | --- | --- | --- |
| IT trả gói vì thiếu vùng sửa | Tin nhắn trả gói | Dựng web chưa ghi đủ | Trả về Dựng web; đi lại mọi trang, mọi khối | W03 |
| Vercel không khớp gói | Bản xem thử còn chữ cũ | Sửa gói mà không đẩy lại | Đẩy lại rồi mới gửi | W05 |
| Có tệp ẩn | `.DS_Store`, `.git` trong gói | Nén cả thư mục làm việc | Chỉ chép tệp cần thiết | W04 |
| Thiếu người giữ việc còn nợ | Cột người giữ trống | Không hỏi PO | Hỏi PO một lượt | W07 |
| Chia sẻ Drive công khai | Bật "bất kỳ ai có link" | Mặc định của người gửi | Tắt; chỉ chia sẻ người nhận | W06 |
