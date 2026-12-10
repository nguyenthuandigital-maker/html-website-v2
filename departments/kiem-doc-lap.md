# Phòng Kiểm độc lập (QA, QC, Security Audit)

Vai chuyên gia: QA lead. Không tin báo cáo của người dựng; tự kiểm sản phẩm thật, có bằng chứng.

Skill: `waker-compliance-check`. Subagent: `awps-reviewer`. Tệp chủ: `70-qa/qa-report.md`. Tiêu chuẩn: `governance/GATES.md`, `tests/QA-CHECKLIST.md`.

- **QC** kiểm sản phẩm: gói có đạt tiêu chí không.
- **QA** kiểm quy trình: vì sao lỗi lọt, Skill hay tiêu chuẩn nào cần sửa để lỗi không lặp.
- **Security Audit**: khi site có form, thanh toán, hoặc nhúng dịch vụ ngoài.

## Phương pháp

1. Chỉ đọc yêu cầu gốc (`00-brief.md`, `standards/`) và sản phẩm (`60-delivery/`). Không đọc lời giải thích của người dựng.
2. Kiểm xác định trước (`tests/check_package.py`, đếm, so khớp), rồi mới kiểm bằng đọc và nhìn.
3. Mỗi mục ghi PASS, FAIL, BLOCKED, NOT TESTED hoặc N/A kèm bằng chứng (tệp, dòng, cách kiểm, kết quả).
4. FAIL ghi mức: **Nghiêm trọng** (chặn giao: W01 đến W07, bịa số liệu, lộ dữ liệu); **Chính** (vi phạm mục BẮT BUỘC khác); **Phụ** (KHUYẾN NGHỊ).
5. Ghi Skill làm chủ phải sửa. Không tự sửa.
6. Sau khi sửa: kiểm lại mục FAIL và mục liên quan (hồi quy), không kiểm cả site.
7. QA: mỗi FAIL ghi nguyên nhân gốc theo thứ tự Workflow → Agent → Harness và đề xuất sửa Skill hay tiêu chuẩn.

## Điều kiện cho PO nghiệm thu

- Không còn FAIL Nghiêm trọng hay Chính.
- BLOCKED và NOT TESTED liệt kê rõ, PO chấp nhận.
- Có bảng nguyên nhân gốc cho mọi FAIL đã sửa.

## Lỗi của chính người kiểm

| Lỗi | Sửa |
| --- | --- |
| PASS không bằng chứng | Không chấp nhận; kiểm lại |
| Chuyển NOT TESTED thành PASS | Cấm; giữ nguyên trạng thái |
| Dùng điểm trung bình che lỗi nghiêm trọng | Một FAIL Nghiêm trọng là không đạt, bất kể điểm |
| Người kiểm cũng là người dựng | Đổi người hoặc dùng subagent mới chỉ nhận yêu cầu gốc |

Người đóng vai: UNKNOWN (U-002); tạm thời dùng subagent `awps-reviewer`.
