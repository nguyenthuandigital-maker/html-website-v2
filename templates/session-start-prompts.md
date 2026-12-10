# Mẫu lời mở phiên (copy-paste)

Mục đích: đỡ anh phải gõ tự do mỗi lần — câu mở phiên rõ ràng giúp AI đi thẳng vào đúng lớp ngữ cảnh (`AGENTS.md` mục 8), không dò tìm lan man, đỡ tốn token. Dán một trong các mẫu dưới, thay phần `<...>`, ở phiên chat mới đã gắn repo AWPS.

## 1. Site hoàn toàn mới

```
Bắt đầu site mới tên <TEN SITE>. Theo đúng AGENTS.md và governance/WORKFLOW-END-TO-END.md,
không đọc README.md/departments/library ngoài những gì Skill đang làm yêu cầu.

Brief:
<dán brief thật của khách ở đây — ngành, địa bàn, dịch vụ, dữ kiện đã xác nhận,
những gì CHƯA xác nhận, portfolio/khách hàng cũ nếu có>
```

## 2. Tiếp tục site đang làm (resume sau khi ngắt phiên)

```
Resume site <TEN SITE>. Đọc workspace/<TEN SITE>/01-status.md (khối trạng thái) trước,
làm đúng quy trình Resume ở standards/session-context-state.md §6.
Không làm lại phần đã completed, không đọc lại toàn bộ workspace.
```

## 3. Sửa một việc nhỏ trên site đã xong/gần xong

```
Site <TEN SITE> đã dựng xong. Cần sửa: <mô tả cụ thể, ví dụ "đổi màu nút CTA ở trang chủ">.
Theo governance/CHANGE-REQUEST.md: chỉ mở đúng Skill/tệp làm chủ phần này, kiểm lại
đúng vùng bị ảnh hưởng, không mở lại toàn site.
```

## 4. Hỏi tiến độ / xem đang ở đâu (không làm gì thêm)

```
Site <TEN SITE> đang ở bước nào rồi? Chỉ đọc khối trạng thái 01-status.md, không làm
tiếp, chỉ báo cáo ngắn.
```

## 5. Sửa chính Skill/chuẩn của AWPS (không phải một site cụ thể)

```
Cần sửa <tên Skill hoặc standards/...> vì <lý do, ví dụ lỗi vừa gặp ở site X>.
Chỉ đọc đúng Skill/tiêu chuẩn đó và governance/DECISIONS.md phần liên quan, không
quét toàn bộ .agents/skills/. Ghi quyết định vào governance/DECISIONS.md nếu PO duyệt.
```

Mẫu nào cũng có thể rút gọn hơn nếu site quen thuộc; phần quan trọng nhất cần giữ là dòng
nhắc "không đọc/không quét ngoài phạm vi" — câu đó là thứ thật sự cắt token, không phải độ
dài của prompt.
