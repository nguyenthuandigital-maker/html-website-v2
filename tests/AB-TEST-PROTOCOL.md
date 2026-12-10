# Giao thức A/B test cho AWPS

Mục đích: chứng minh bằng số rằng làm theo Skill AWPS cho kết quả tốt hơn làm không có Skill, và tìm Skill hay tiêu chuẩn nào cần sửa. Đây là A/B cho **quy trình sản xuất**, không phải A/B cho người dùng thật (A/B người dùng thật chỉ làm được sau khi site lên Waker và có lượt truy cập).

## Thiết kế

| Hạng mục | Quy định |
| --- | --- |
| Đầu bài | Cùng một brief giả, dữ liệu tự đặt, ghi rõ là mẫu (`tests/fixtures/`) |
| Bản A | AI làm site chỉ với brief và yêu cầu "gói HTML chuẩn Waker", không đọc Skill, tiêu chuẩn |
| Bản B | AI làm theo đủ quy trình AWPS: Skill, tiêu chuẩn, tự kiểm |
| Người chấm | Bộ kiểm tự động + một reviewer độc lập, không biết bản nào là A hay B (đặt tên ngẫu nhiên X, Y) |
| Thang chấm | `tests/QA-CHECKLIST.md`: mỗi mục PASS, FAIL, NOT TESTED, N/A; mức Nghiêm trọng, Chính, Phụ |
| Lặp | Tối thiểu 1 vòng cho mỗi loại site (landing, doanh nghiệp, bán hàng); kết luận chắc hơn khi có 3 vòng mỗi loại |

## Chỉ số

| Chỉ số | Cách tính |
| --- | --- |
| FAIL Nghiêm trọng | Số mục FAIL mức Nghiêm trọng ở lần kiểm đầu |
| FAIL Chính | Số mục FAIL mức Chính ở lần kiểm đầu |
| Tỉ lệ đạt lần đầu | Mục PASS / (PASS + FAIL), bỏ NOT TESTED và N/A |
| Số vòng sửa | Số lần trả về đến khi không còn FAIL Nghiêm trọng, Chính |
| Dữ kiện bịa | Số con số, đánh giá, giải thưởng không có trong brief |
| Kích thước gói | Tổng dung lượng HTML, CSS, JS |
| Token, thời gian | Chỉ ghi khi công cụ đo được; không ước đoán |

## Quy tắc kết luận

- B tốt hơn A khi: ít FAIL Nghiêm trọng hơn **và** không tệ hơn ở FAIL Chính.
- Một vòng chỉ là tín hiệu, chưa đủ kết luận chung; ghi rõ số vòng.
- Mục nào B vẫn FAIL: ghi nguyên nhân gốc, sửa Skill hay tiêu chuẩn, chạy lại vòng sau.
- Mục nào A và B đều PASS mà tốn công kiểm: cân nhắc bỏ khỏi bộ lõi.

## Kết quả

Ghi mỗi vòng vào `tests/results/<ngay>-<loai-site>.md`.
