# Tư duy sử dụng AI trong AWPS

Nguồn: "TƯ DUY SỬ DỤNG AI — Universal AI Operating Protocol" v1.0 của PO (bản Draft). Tệp này không chép lại 28 điều khoản; chỉ chỉ ra cách AWPS áp dụng. Khi mâu thuẫn: quyết định PO trong `DECISIONS.md` → chuẩn Waker → tệp này.

Câu gốc: **Con người quyết định. AI thực thi. Bằng chứng kiểm chứng. Tri thức tích lũy. Giá trị đo thành công.**

## 1. Chọn chế độ theo việc (đừng dùng quy trình nặng cho việc nhẹ)

| Chế độ | Khi nào trong AWPS | Luồng |
| --- | --- | --- |
| FAST | Sửa chữ, đổi màu, chỉnh một hiệu ứng, trả lời câu hỏi | Hiểu → làm → tự kiểm → cập nhật `80-changes.md` |
| STANDARD | Thêm trang, thêm khối, đổi mức motion, viết lại content một trang | Phân tích → phương án → làm → kiểm độc lập phần bị ảnh hưởng → báo cáo ngắn |
| ADVANCED | Site mới, site bán hàng, đổi quy trình AWPS, thêm Skill hay phòng ban | Brainstorm → brief → G0 đến G6 đầy đủ → kiểm độc lập → PO nghiệm thu → bài học |

Không chắc chế độ nào: chọn mức thấp hơn và nói rõ, trừ khi việc chạm vào dữ liệu khách, quyền chạy, hoặc gói bàn giao (khi đó ít nhất STANDARD).

## 2. Mười hai nguyên tắc, áp vào AWPS

| Nguyên tắc | Trong AWPS là |
| --- | --- |
| Human Authority | PO duyệt brief, brand, motion, nghiệm thu; AI không tự mở cổng cần PO |
| Objective First | Mỗi site bắt đầu từ mục đích và hành động chuyển đổi trong brief |
| Domain First | Làm theo `standards/` (SEO, UX, accessibility, hiệu năng) trước khi sáng tạo |
| Evidence First | Không bịa số liệu; PASS phải có bằng chứng |
| Brainstorming First | Site mới phải qua bộ câu hỏi brainstorm brand và motion |
| Reuse First | Dùng thư viện Motion, Component, Skill có sẵn trước khi tạo mới |
| Simplicity First | CSS và JS thuần; không thêm thư viện, Skill, phòng ban nếu không cần |
| Quality by Design | Tiêu chuẩn và cách kiểm ghi trong Skill trước khi làm |
| Verify Before Scale | Thử với site giả trước khi dùng cho khách thật |
| Cost Efficiency | Nạp ít ngữ cảnh; sửa đúng chỗ; không chạy lại cả quy trình |
| Security and Privacy | `governance/SECURITY.md`; che dữ liệu cá nhân |
| Continuous Improvement | `90-lessons.md` sau mỗi site; đưa vào mẫu gốc khi PO đồng ý |

## 3. Mười ba bước ánh xạ vào cổng

| Bước | AWPS |
| --- | --- |
| 1 Understand, 2 Define, 3 Validate | brief-intake, cổng G0 |
| 4 Brainstorm, 5 Specify | Bộ câu hỏi brainstorm, `00-brief.md`, cổng G1 |
| 6 Design, 7 Route | `ROLES.md` chọn Skill; `SUBAGENTS.md` chọn có dùng subagent không |
| 8 Execute | Các Skill sản xuất, mỗi Skill sửa đúng tệp chủ; cổng G2 nếu cần quyền chạy |
| 9 Verify | Tự kiểm (G3), kiểm độc lập (G4) |
| 10 Correct | `CHANGE-REQUEST.md`: trả về chủ, kiểm lại phần bị ảnh hưởng |
| 11 Accept | PO nghiệm thu (G5), bàn giao (G6) |
| 12 Measure | Số vòng sửa, số FAIL ở lần kiểm đầu, thời gian; chỉ ghi số đo thật |
| 13 Learn & Reuse | `90-lessons.md`, cập nhật Skill, chuẩn, thư viện |

## 4. Giao việc cho AI (Task Spec rút gọn)

Việc STANDARD trở lên ghi đủ 8 dòng, trong `80-changes.md` hoặc lời giao việc:

Mục tiêu · Đầu vào (tệp nào) · Phạm vi · Ngoài phạm vi · Đầu ra (tệp chủ) · Tiêu chí đạt (mục nào trong `standards/`) · Mức rủi ro (L0 đến L3) · Ai duyệt.

Không dùng tiêu chí mơ hồ như "đẹp", "chuyên nghiệp" mà không chỉ ra tiêu chuẩn cụ thể.

## 5. Khi có lỗi: chẩn đoán theo thứ tự

1. **Workflow**: đầu bài, thứ tự bước, tiêu chuẩn, tệp đầu vào có sai không.
2. **Agent**: Skill, ngữ cảnh nạp vào, model có phù hợp không.
3. **Harness**: công cụ, quyền, môi trường có giới hạn gì không.

Không đổi model hay viết lại Skill ngẫu nhiên. Cùng một cách thất bại hai lần thì dừng, báo PO.

## 6. Phân loại thông tin khi ghi tệp

Đã xác minh · Lấy từ nguồn · PO đã duyệt · Giả định · Suy luận · Đề xuất. Không ghi suy luận của AI như sự thật; không biến đề xuất thành quy định.

## 7. Checkpoint

Việc nhiều bước luôn giữ trạng thái trong tệp (`01-status.md`, `80-changes.md`). Khi tiếp tục, kiểm tra tệp thật trước, không tin báo cáo cũ.
