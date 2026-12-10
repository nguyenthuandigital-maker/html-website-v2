# Quy tắc thiết kế giao diện (tham khảo)

Nguồn tham khảo: Skill `gemini-frontend-design` trong repo google-gemini/demolab (giấy phép Apache-2.0). Bản này viết lại bằng lời của AWPS, chọn lọc và điều chỉnh cho gói HTML Waker; không sao chép nguyên văn, không dùng mã hay công cụ của repo đó. Trạng thái: PROPOSED, chờ PO duyệt.

Thứ tự ưu tiên khi mâu thuẫn: yêu cầu PO trong `00-brief.md` → Brand Guideline và Motion Spec của site → chuẩn Waker → các quy tắc dưới đây.

## 1. Hướng giao diện

- Theo đúng phong cách PO yêu cầu. Nếu để mở, lấy màu và nhịp bố cục từ chất liệu, môi trường, khách hàng thật của ngành, không theo phản xạ chung.
- Tránh lối mòn của AI: be kem với nâu đất, hoặc nền xám đậm với tím neon, trừ khi brief yêu cầu.
- Token màu tối thiểu: nền, nền phụ, chữ chính, chữ phụ (tương phản AA 4.5:1), một màu nhấn. Màu trạng thái chỉ cho trạng thái thật.

## 2. Chữ

- Tối đa 2 họ chữ, đủ dấu tiếng Việt. Số dùng `font-variant-numeric: tabular-nums` thay vì thêm phông.
- Phần thân trang tối đa 3 cỡ chữ; phân biệt tiêu đề phụ, nút, nhãn bằng độ đậm và màu. Tiêu đề hero và logo chữ không tính vào giới hạn này.
- Không đặt chữ nhỏ hơn 13px trong màn hình đầu.
- Đoạn văn và danh sách cùng một cỡ; dòng văn tối đa khoảng 65 ký tự.

## 3. Màn hình đầu

- Trang cần vào việc ngay (tin tức, blog, danh mục, công cụ) mở thẳng vào nội dung, không có banner che hết màn hình.
- Trang cần hero (thương hiệu, sản phẩm, dịch vụ, sự kiện): để tiêu đề và hình chính chiếm trọn chiều ngang hoặc chiều sâu, tránh khuôn chia đôi chữ trái ảnh phải quen thuộc.
- Chữ phụ dưới tiêu đề hero ngắn (khoảng 25 chữ), một nút hành động chính.
- Giữ cùng mức chăm chút từ màn hình đầu đến chân trang, không rơi về hàng ba thẻ giống nhau.

## 4. Hình ảnh và chuyển động

- Ảnh theo `30-image-sources.md`; không chèn URL ảnh đoán mò, không đường dẫn trên máy cá nhân.
- Ảnh hero chừa khoảng trống để chữ đè lên vẫn đủ tương phản, không phủ lớp tối đục cả màn hình.
- Chuyển động tương tác nhanh (khoảng 140 đến 240ms), dùng ease-out; chỉ animate `transform`, `opacity`, `clip-path`; không dùng `transition: all`; không vòng lặp nhấp nhô vô ích.
- Luôn tôn trọng `prefers-reduced-motion`. Tiêu đề phải đọc được khi đứng yên, không kẹt ở opacity 0.
- Thông số cụ thể của site lấy từ `11-motion-spec.md`, ưu tiên hơn các con số ở đây.

## 5. Mẫu nên tránh

- Nhãn trang trí phía trên tiêu đề, chip hoặc badge không bấm được.
- Dải chỉ số dưới đáy hero.
- Quá một nút chính mỗi khu vực; lựa chọn (kích cỡ, chế độ) dùng tab, toggle, radio thay vì nhiều nút rời.
- Thẻ lồng trong thẻ; đánh số 01, 02 trang trí khi không phải quy trình thật.
- Lời văn sáo rỗng; tiêu đề nói lợi ích thay vì thông số khô.

## 6. Tự kiểm trước khi báo xong

- [ ] Màn hình đầu đúng loại trang
- [ ] Tối đa 2 họ chữ, 3 cỡ chữ thân trang, không chữ dưới 13px ở màn hình đầu
- [ ] Không chip, badge, nhãn trang trí; tối đa một nút chính mỗi khu vực
- [ ] Không `transition: all`; có `prefers-reduced-motion`
- [ ] Xem thử desktop và mobile 390x844 khi có trình duyệt được phép dùng (chưa có thì ghi NOT TESTED)

## Chỗ có thể mâu thuẫn, cần PO quyết

| Quy tắc tham khảo | Có thể vướng | Đề xuất |
| --- | --- | --- |
| Không badge, không dải chỉ số ở hero | Site thương mại, dịch vụ (kiểu Duy Đoan) hay dùng badge ưu đãi, số năm kinh nghiệm | Cho phép khi là thông tin thật, có bằng chứng, PO duyệt |
| Tối đa một nút chính mỗi khu vực | Site cần cả "Gọi ngay" và "Zalo" | Cho phép hai hành động liên hệ khi brief ghi rõ |
| Tránh khuôn hero chia đôi | Một số ngành cần ảnh sản phẩm cạnh lời chào | Theo Brand Guideline của site |
