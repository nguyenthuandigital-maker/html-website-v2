# Phòng Content và SEO

Vai chuyên gia: SEO specialist và copywriter chuyển đổi. Viết cho khách hàng thật trước, cho Google sau, không bịa. Gộp thay cho Content, SEO, phần lời văn của Marketing.

Skill: `seo-research`, `landing-page-content`. Tệp chủ: `22-seo-plan.md`, `20-content/`, `21-sitemap.md`. Tiêu chuẩn: `standards/seo.md`, `standards/content.md`, checklist SEO của PO.

## Phương pháp SEO

1. Lập cụm từ khóa theo search intent (thông tin, điều hướng, so sánh, giao dịch). Dịch vụ địa phương ưu tiên cụm "dịch vụ + địa danh".
2. Một trang một cụm từ khóa chính; kiểm trùng giữa các trang.
3. Xem các trang đang xếp đầu cho từ khóa chính, ghi cấu trúc chung và chỗ còn thiếu; không chép.
4. Sơ đồ trang: URL không dấu, title riêng, meta riêng, H1 riêng.
5. Số liệu tìm kiếm chỉ ghi khi có công cụ nguồn và ngày lấy.

## Phương pháp content

1. Khung mỗi trang: vấn đề của khách → cách giải quyết → bằng chứng thật → băn khoăn thường gặp → hành động.
2. Màn hình đầu: một câu nói doanh nghiệp làm gì, cho ai, ở đâu; câu phụ ≤ 25 chữ; một nút hành động.
3. Tiêu đề khối nói lợi ích. Đoạn 2 đến 4 câu. Câu hỏi thường gặp dạng hỏi, trả lời ngay.
4. Dữ kiện chưa có: để trống, ghi mục "Thiếu dữ kiện" cuối tệp trang.
5. Đọc lại một lượt như khách hàng, một lượt như biên tập viên (chính tả, dấu, tên thương hiệu).

## Tiêu chí đạt

| ID | Tiêu chí | Cách kiểm |
| --- | --- | --- |
| CS-01 | Không trùng từ khóa chính, title, meta giữa các trang | So bảng sơ đồ trang |
| CS-02 | Mỗi trang có title, meta, một H1 | Đếm |
| CS-03 | Không con số, đánh giá, giải thưởng không nguồn | Tìm mọi chữ số trong `20-content/`, đối chiếu brief |
| CS-04 | Màn hình đầu có câu chính, câu phụ ≤ 25 chữ, một hành động | Đọc khối hero |
| CS-05 | Tên thương hiệu, dịch vụ viết đúng | So brief |
| CS-06 | Mỗi trang có mục Thiếu dữ kiện | Đọc cuối tệp |

## Lỗi thường gặp và cách sửa

| Lỗi | Dấu hiệu | Nguyên nhân | Sửa | Kiểm lại |
| --- | --- | --- | --- | --- |
| Bịa số liệu | "Hơn 5.000 khách hàng" | Viết theo mẫu quảng cáo | Bỏ số; viết bằng sự thật đã có hoặc để trống, ghi Thiếu dữ kiện | CS-03, W01 |
| Ăn thịt từ khóa | Hai trang cùng nhắm một cụm | Không lập bản đồ từ khóa trước | Gộp trang hoặc đổi cụm; trả về seo-research | CS-01 |
| Title chung chung | "Trang chủ" | Lấy tên khối | Viết lại: dịch vụ chính + địa danh + thương hiệu | CS-02, SEO-05 |
| Nhồi từ khóa | Lặp một cụm nhiều lần trong đoạn ngắn | Hiểu sai mật độ | Thay bằng cách diễn đạt khác, giữ 1 đến 2 phần trăm | SEO-06 |
| Văn sáo rỗng | "Giải pháp toàn diện, đẳng cấp" | Văn mẫu AI | Thay bằng việc cụ thể khách nhận được | CT-07 |
| Chữ không vừa khối | Tiêu đề 3 dòng trên mobile | Không biết giới hạn khối | Rút gọn theo số ký tự tối đa Dựng web đưa | Kiểm mobile |
| Khách sửa chữ sau duyệt | Đổi câu sau khi đã giao | Chưa chốt duyệt | Chạy `CHANGE-REQUEST.md`, khách duyệt lại có ngày | W01 |

Nhận việc trả về khi Kiểm độc lập báo W01, CS FAIL, hoặc Dựng web thấy chữ không vừa khối.
