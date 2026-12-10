---
name: image-sourcing
description: Lập danh sách ảnh cho website với nguồn từng ảnh, che thông tin cá nhân, chỉ ảnh được phép dùng; dùng sau landing-page-content. Không dựng HTML (html-build), không chọn phong cách ảnh (brand-guideline đã chốt).
license: proprietary
compatibility: Cần 10-brand-guideline.md và 20-content/ đã có.
metadata:
  version: "0.4"
  status: approved
  owner-group: hinh-anh
---

# image-sourcing

## Mục đích
Chốt ảnh dùng cho từng khối, ghi nguồn, bảo đảm được phép dùng.

## Khi dùng
Sau `20-content/` và `10-brand-guideline.md`. Không dựng HTML.

## Đầu vào
`10-brand-guideline.md` (phong cách ảnh), `20-content/` (gợi ý ảnh), ảnh khách đã có.

## Cách làm
1. Ưu tiên ảnh thật của khách.
2. Ảnh có bản quyền: ghi nguồn và điều kiện dùng.
3. Ảnh AI chỉ dùng khi PO cho phép (đã ghi trong brief); ghi rõ là ảnh AI.
4. Ảnh có thông tin cá nhân (mặt người lạ, biển số xe, số điện thoại) phải che.
5. Ảnh còn thiếu thì ghi vào danh sách thiếu để `waker-package` đưa vào việc khách còn nợ.
6. Tên tệp ảnh chữ thường không dấu, nối bằng gạch ngang.
7. Ảnh hiển thị dùng WebP, đúng tỉ lệ khung chứa (16:9, 4:5, 3:2, 1:1), giữ ánh sáng và tông màu đồng nhất trong một bộ. Việc chuyển đổi định dạng cần công cụ, chỉ làm khi Runtime được mở; trước đó ghi "chưa tối ưu" trong bảng nguồn.
8. Viết cột Alt text cho từng ảnh trong `30-image-sources.md`: mô tả đúng ảnh đang xem, trong đúng ngữ cảnh trang/khối sẽ dùng, ngắn, không nhồi từ khóa (`standards/images.md` IMG-04). Ảnh trang trí thuần thì ghi rõ để `html-build` để `alt=""`. Đây là Skill duy nhất thật sự xem ảnh ở bước này — không để trống cho `html-build` tự đoán.
9. Với nhóm trang khuôn mẫu (PT-B — chi nhánh, phòng/hạng phòng, dịch vụ...): chốt **khuôn ảnh** một lần trước — danh sách slot ảnh mọi instance đều cần (vd chi nhánh: ảnh mặt tiền, ảnh không gian, ảnh đại diện) — rồi nguồn đúng ảnh thật riêng cho từng instance theo đúng slot. Không dùng ảnh của instance này cho instance khác trừ khi `00-brief.md` xác nhận rõ đó là cùng một địa điểm/thực thể (xem `standards/page-types.md`).

## Đầu ra (tệp chủ)
`30-image-sources.md` theo `templates/image-sources.md`, và thư mục `images/`.

## Tiêu chuẩn
`standards/images.md`, `standards/page-types.md` khi có nhóm PT-B.

## Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "Ảnh stock này chắc miễn phí, nhìn quen quen" | "Nhìn quen" không phải nguồn. Không xác nhận được điều kiện dùng thì không dùng, báo PO — kể cả khi ảnh có vẻ phổ biến. |
| "Mặt người trong ảnh hơi xa, chắc không cần che" | Quy tắc là che mặt người lạ, không phải "che mặt rõ". Khoảng cách xa không đổi việc đó vẫn là thông tin cá nhân nhận diện được; che theo quy tắc, không tự ước lượng mức độ rõ. |
| "Chưa có ảnh thật của khách, lấy tạm ảnh AI cho đủ bộ, hỏi PO sau" | Sai thứ tự — ảnh AI chỉ dùng khi đã ghi phép trong brief, không phải dùng trước xin phép sau. Thiếu ảnh thì ghi vào danh sách thiếu, không tự thay bằng AI. |
| "Chi nhánh B chưa có ảnh, tạm lấy ảnh chi nhánh A dùng đỡ, có ảnh thật thì đổi sau" | Đây đúng là lỗi hai chi nhánh dùng chung một ảnh đã quan sát được trên site thật (xem `standards/page-types.md`) — "đổi sau" thường không xảy ra và khách sẽ thấy ngay. Thiếu ảnh instance nào thì ghi vào danh sách ảnh còn thiếu của đúng instance đó, không mượn ảnh instance khác. |

## Dấu hiệu cảnh báo (tự hỏi trước khi báo xong)
- Có ảnh nào trong bộ chưa xác nhận được quyền dùng mà vẫn đưa vào `images/` không?
- Ảnh nào có mặt người, biển số xe, số điện thoại mà chưa che?
- Với nhóm PT-B: có ảnh nào đang dùng chung cho hai instance khác nhau mà chưa được brief xác nhận là cùng một địa điểm/thực thể không? Mỗi instance có đủ ảnh theo đúng khuôn slot chưa?

## Tự kiểm
- Mỗi ảnh có nguồn và quyền dùng.
- Không ảnh nào còn thông tin cá nhân chưa che.
- Ảnh AI có đánh dấu và có PO cho phép.
- Mỗi nhóm PT-B có khuôn slot ảnh ghi rõ, mọi instance có đủ ảnh theo khuôn, không instance nào mượn ảnh của instance khác.

## Dừng khi
Không rõ quyền dùng một ảnh. Không dùng ảnh đó, báo PO.
