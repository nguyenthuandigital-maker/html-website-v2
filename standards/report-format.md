# Báo cáo

Mặc định ngắn, tối đa một màn hình. Chỉ ba mục:

1. Kết quả: làm được gì, tệp nào đã tạo hoặc sửa.
2. Bằng chứng: kiểm bằng cách nào, kết quả PASS, FAIL, BLOCKED hoặc NOT TESTED.
3. Việc còn mở: UNKNOWN, lỗi chưa sửa, câu hỏi cho PO.

Không kể lại các bước đã làm. Không lặp lại nội dung tệp. Báo cáo dài hơn chỉ khi PO yêu cầu (ví dụ báo cáo sáu phần: mức hiểu, yêu cầu bắt buộc, việc cần nghiên cứu, rủi ro, đề xuất tinh gọn, thông tin cần từ PO).

Nhãn kết quả:
- PASS: đạt, có bằng chứng.
- FAIL: không đạt, ghi tệp và dòng.
- BLOCKED: không kiểm được, ghi lý do.
- NOT TESTED: chưa kiểm.

Cuối báo cáo, thêm một dòng "Tệp đã đọc ngoài allowed_scope": liệt kê tệp đọc thêm ngoài phạm vi L0-L4 mặc định (vd đọc cả `README.md` hay một `standards/*.md` khác) và lý do — hoặc ghi "không có" nếu không đọc thêm gì. Dòng này cho PO/CTO thấy phiên có quét rộng hơn cần thiết hay không (nuôi KPI "số tệp đọc" ở `standards/session-context-state.md` §10, hiện ghi UNKNOWN vì chưa có log runtime).
