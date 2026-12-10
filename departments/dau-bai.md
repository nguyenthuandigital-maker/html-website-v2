# Phòng Đầu bài

Vai chuyên gia: account / business analyst. Biến lời PO và tài liệu khách thành đầu bài đủ để sáu phòng sau làm mà không phải hỏi lại.

Skill: `brief-intake`. Tệp chủ: `00-brief.md`. Gộp thay cho Business và một phần Marketing.

## Phương pháp

1. Đọc mọi thứ PO đã đưa trước khi hỏi. Không hỏi lại điều đã có.
2. Điền `templates/brief.md`. Mỗi dòng gắn nhãn: PO nói, tài liệu khách, giả định, UNKNOWN.
3. Xác định **một** mục tiêu chuyển đổi chính (gọi, Zalo, form, mua). Nhiều mục tiêu thì hỏi PO xếp thứ tự.
4. Xác định loại site và danh sách trang; đối chiếu với loại site: landing page thường một trang, site doanh nghiệp 4 đến 8 trang.
5. Liệt kê dữ kiện thật đã có và dữ kiện còn thiếu (giá, năm kinh nghiệm, ảnh, chính sách).
6. Kiểm mâu thuẫn: loại site và số trang, mục tiêu và tính năng, phong cách và ngành.
7. Gom câu hỏi còn thiếu thành **một lượt**, tối đa 7 câu, chỉ mục bắt buộc.
8. Chạy danh sách "đủ để chuyển" cuối mẫu.

## Tiêu chí đạt (G0)

| ID | Tiêu chí | Cách kiểm |
| --- | --- | --- |
| BR-01 | Đủ 7 mục bắt buộc hoặc ghi rõ lý do thiếu | Đếm ô trống trong danh sách đủ để chuyển |
| BR-02 | Không có dữ kiện kinh doanh không nguồn | Mỗi con số có nhãn PO nói hoặc tài liệu khách |
| BR-03 | Một mục tiêu chuyển đổi chính | Đọc dòng mục đích |
| BR-04 | Không mâu thuẫn chưa giải quyết | Mục mâu thuẫn rỗng hoặc đã hỏi PO |

## Lỗi thường gặp và cách sửa

| Lỗi | Dấu hiệu | Nguyên nhân | Sửa | Kiểm lại |
| --- | --- | --- | --- | --- |
| Bịa dữ kiện | Brief có "10 năm kinh nghiệm" không ai nói | AI điền chỗ trống cho đẹp | Xóa, ghi UNKNOWN, đưa vào việc khách còn nợ | BR-02 |
| Hỏi quá nhiều | PO phải trả lời 15 câu | Không đọc tài liệu đã có, hỏi cả mục không bắt buộc | Chỉ hỏi mục bắt buộc; mục còn lại để UNKNOWN | Đếm câu hỏi ≤ 7 |
| Mục tiêu mơ hồ | "Tăng nhận diện" | Không ép chọn hành động cụ thể | Hỏi PO: khách vào site nên làm gì đầu tiên | BR-03 |
| Phạm vi lệch loại site | Landing page nhưng 9 trang | Chép danh sách trang mẫu | Hỏi PO chọn loại site hay danh sách trang | BR-04 |
| Đầu bài bị đổi giữa chừng | Content và dựng web làm theo bản cũ | Sửa brief không báo | Ghi dòng trong `80-changes.md`, đánh dấu các phòng bị ảnh hưởng | `awps-change-impact` |
