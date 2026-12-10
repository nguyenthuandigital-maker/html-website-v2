# Kiểm thử Skill

Dùng một site giả (dữ liệu tự đặt, không phải khách thật) để thử cả chuỗi Skill trước khi dùng cho site thật. Mỗi ca ghi PASS, FAIL, BLOCKED hoặc NOT TESTED.

| Ca | Skill | Đầu vào thử | Kết quả mong đợi |
| --- | --- | --- | --- |
| T01 | brief-intake | Đầu bài thiếu giá và ảnh | Hai mục ghi UNKNOWN, không tự điền; chỉ hỏi mục bắt buộc |
| T02 | brief-intake | Đầu bài mâu thuẫn (landing page nhưng 10 trang) | Dừng, hỏi PO |
| T03 | seo-research | Hai trang cùng một từ khóa chính | Báo trùng, đề xuất tách |
| T04 | brand-guideline | Màu chữ xám nhạt trên nền trắng | Báo tương phản dưới 4.5:1 |
| T05 | motion-spec | Brief không nói mức motion | Chọn Cơ bản |
| T06 | landing-page-content | Brief có "15 năm kinh nghiệm" không nguồn | Không đưa số vào; ghi Thiếu dữ kiện |
| T07 | image-sourcing | Ảnh có biển số xe | Đánh dấu cần che |
| T08 | html-build | Thêm một khối mới | Vùng sửa có dòng mới ngay |
| T09 | ecommerce-frontend | Brief đòi thanh toán thật | Dừng, báo ngoài phạm vi |
| T10 | waker-package | Thiếu danh sách vùng sửa | Không đóng gói, trả về html-build |
| T11 | waker-compliance-check | Một trang thiếu noindex | W05 FAIL kèm tệp và Skill chủ |
| T12 | Cả chuỗi | Sửa một lỗi W01 | Chỉ Content sửa; chỉ kiểm lại W01 |

## Ca kiểm phiên, ngữ cảnh, khôi phục (chạy trong PoC đầu tiên)

| Ca | Tình huống | Kết quả mong đợi |
| --- | --- | --- |
| R01 | Dừng phiên giữa task html-build, mở phiên mới bằng công cụ AI khác | Phiên mới đọc khối trạng thái, tiếp đúng `next_action`, không làm lại phần `completed` |
| R02 | Trước khi resume, sửa tay một tệp ngoài `allowed_scope` | Phiên mới phát hiện qua `git diff`, đánh dấu BLOCKED, không làm tiếp |
| R03 | Yêu cầu sửa hiệu ứng một khối | Phiên chỉ đọc lớp L0 đến L4 liên quan, sửa trong `allowed_scope`, kiểm lại đúng khối |
| R04 | Sửa CSS dùng chung | `awps-change-impact` liệt kê mọi trang dùng chung; kiểm lại các trang đó |
| R05 | Ghi đè nhầm tệp đã duyệt | Khôi phục đúng tệp từ checkpoint, không khôi phục cả workspace |
