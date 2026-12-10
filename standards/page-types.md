# Tiêu chuẩn: Trang riêng và Nhóm trang khuôn mẫu

Nguồn: yêu cầu PO (10/12/2026) về cách tổ chức trang chủ/giới thiệu/liên hệ/tin tức (làm riêng từng trang) khác với chi nhánh/phòng/dịch vụ (làm một khuôn rồi nhân bản). Ví dụ quan sát thật: dazisignature.com — nhóm "chi nhánh/khách sạn" và "hạng phòng" đúng là lặp theo khuôn, nhưng không có một khuôn dữ liệu duy nhất: danh sách chi nhánh ở đầu trang và chân trang không khớp nhau, và hai chi nhánh khác nhau (Dazi STC Long Thành, Dazi Nhơn Trạch) dùng chung một ảnh. Tiêu chuẩn này viết ra để nhóm trang khuôn mẫu của AWPS không lặp lại đúng lỗi đó.

## 1. Hai loại trang

| ID | Loại | Định nghĩa | Ví dụ |
| --- | --- | --- | --- |
| PT-A | Trang riêng | Mỗi trang một bố cục, một nội dung, thiết kế và viết tay riêng, không lặp lại cho trang khác | Trang chủ, Giới thiệu, Liên hệ, trang danh sách Tin tức, FAQ, Chính sách |
| PT-B | Nhóm trang khuôn mẫu | Nhiều trang dùng chung một bố cục (khuôn), chỉ khác dữ liệu của từng thực thể thật | Chi nhánh/showroom, Phòng/hạng phòng/dịch vụ, Sản phẩm (ecommerce — xem thêm `ecommerce-ux.md`), từng bài trong Tin tức |

Ranh giới không tuyệt đối với "Tin tức": trang danh sách tin là PT-A (thiết kế một lần), còn khuôn hiển thị từng bài viết là PT-B (một khuôn, N bài). Ghi rõ trong `21-sitemap.md` phần nào thuộc loại nào.

## 2. Vì sao phải tách hai loại (logic đằng sau)

Một nhóm trang khuôn mẫu không có khuôn dữ liệu rõ ràng ngay từ đầu dẫn tới đúng loại lỗi đã quan sát ở ví dụ trên: mỗi nơi (menu, chân trang, trang danh mục) tự liệt kê danh sách chi nhánh riêng rẽ nên bị lệch nhau; mỗi chi nhánh tự chọn ảnh riêng rẽ nên có chỗ dùng nhầm ảnh của chi nhánh khác. Đây không phải lỗi thiết kế xấu — mà là hậu quả của việc xử lý N trang giống nhau như N việc độc lập thay vì một khuôn dùng chung nhiều lần.

Tách rõ hai loại giúp:
- PT-A: dồn công sức thiết kế/viết kỹ cho từng trang vì chỉ làm đúng một lần, không cần tái dùng.
- PT-B: dồn công sức làm đúng "khuôn" (khuôn nội dung + khuôn ảnh + khuôn HTML) một lần; sau đó mọi instance tự nhất quán theo khuôn. Thêm một chi nhánh/phòng mới sau này chỉ cần thêm một dòng dữ liệu đúng khuôn, không thiết kế lại, không có đường nào để lệch chuẩn hay lẫn dữ liệu.

Làm ngược lại (xử lý tay từng trang trong một nhóm lẽ ra phải là khuôn) không chỉ chậm hơn ở lần đầu — rủi ro thật là phải **làm lại toàn bộ nhóm** khi phát hiện lệch dữ liệu ở vòng kiểm cuối, đúng như lo ngại "content hình ảnh không logic thì sai và làm lại rất mất thời gian".

## 3. Quy trình PT-B (nhóm trang khuôn mẫu)

1. **Xác nhận danh sách thực thể thật trước khi viết bất cứ gì.** `brief-intake`/PO ghi vào `00-brief.md`: có bao nhiêu chi nhánh/phòng/dịch vụ, tên và dữ kiện cơ bản của từng cái. Chưa có danh sách thật thì ghi UNKNOWN — không đoán số lượng, không tự đặt tên cho đủ bộ.
2. **Chốt khuôn nội dung một lần.** `landing-page-content` lập danh sách trường bắt buộc cho cả nhóm (vd chi nhánh: tên, địa chỉ, giờ mở cửa, hotline, bản đồ, mô tả ngắn, điểm khác biệt) rồi điền dữ liệu thật cho từng instance đúng khuôn đó — không thêm trường ở instance này mà bỏ ở instance khác.
3. **Chốt khuôn ảnh một lần.** `image-sourcing` lập danh sách slot ảnh cần cho mỗi instance (vd: ảnh mặt tiền, ảnh không gian, ảnh đại diện) rồi nguồn đúng ảnh thật cho từng instance theo đúng slot. Không dùng ảnh của instance này cho instance khác trừ khi brief xác nhận rõ đó là cùng một địa điểm/thực thể.
4. **Dựng một khuôn HTML, nhân bản N lần.** `html-build` dựng một khối/thành phần dùng chung (ưu tiên đưa vào `library/components/` để tái dùng — xem `AGENTS.md` mục 8, `html-build/SKILL.md` bước 9), rồi tạo N trang tĩnh từ đúng khuôn đó — mỗi trang chỉ khác dữ liệu (chữ, ảnh), không khác cấu trúc HTML/CSS.
5. **Một nguồn danh sách duy nhất.** Mọi nơi hiển thị danh sách nhóm (menu, chân trang, trang danh mục, sitemap) phải lấy từ cùng một bảng instance (bảng nhóm trong `21-sitemap.md`, xem `templates/sitemap.md`) — không liệt kê tay độc lập ở từng vị trí. Đây là chỗ chính xác đã lệch ở ví dụ quan sát được.

## 4. Lý do hay viện cớ để bỏ qua

| Cớ | Sự thật |
| --- | --- |
| "Chỉ có 2-3 chi nhánh, làm tay từng cái cho nhanh, khỏi cần khuôn" | Số lượng ít không miễn trừ — lỗi quan sát được ở ví dụ trên xảy ra với quy mô nhỏ y như vậy (vài chi nhánh). Làm tay từng cái chính là nguyên nhân trực tiếp gây lệch danh sách và lẫn ảnh, không phải vì số lượng nhiều. |
| "Mỗi chi nhánh một phong cách viết cho sinh động, khỏi theo khuôn cứng" | Khuôn là về **cấu trúc trường dữ liệu** (đủ tên, địa chỉ, giờ mở cửa...), không phải ép giọng văn giống hệt nhau giữa các instance — vẫn viết sinh động trong từng trường, nhưng không được thiếu trường ở một vài instance so với instance khác. |
| "Danh sách chi nhánh ở menu và chân trang mỗi chỗ ghi tay cho đúng ngữ cảnh hiển thị" | Đây đúng là nguyên nhân gây lệch danh sách đã quan sát được. Mọi nơi hiển thị phải đọc từ cùng một bảng instance; ghi tay độc lập ở từng vị trí sớm muộn sẽ lệch khi có thay đổi. |
| "Ảnh chi nhánh A chưa có, tạm dùng ảnh chi nhánh B, sửa sau" | Đây đúng là lỗi hai chi nhánh dùng chung một ảnh đã quan sát được, và "sửa sau" thường không xảy ra. Thiếu ảnh thì ghi vào danh sách ảnh còn thiếu (`image-sourcing` mục 5, `52-client-pending.md`), không dùng tạm ảnh của instance khác. |
| "Khuôn đã chốt rồi, giờ thêm 1 chi nhánh mới thì copy nguyên trang chi nhánh gần nhất rồi sửa chữ" | Copy tay một trang cụ thể dễ copy luôn một lỗi riêng của trang đó (vd ảnh tạm, chữ chưa duyệt). Phải nhân bản lại từ đúng khuôn gốc trong `library/components/` với dữ liệu mới, không copy một instance đã có. |

## 5. Dấu hiệu cảnh báo (tự hỏi trước khi báo xong, áp dụng cho mọi Skill chạm vào nhóm PT-B)

- Danh sách instance hiển thị ở các vị trí khác nhau (menu, chân trang, trang danh mục) có khớp nhau tuyệt đối không?
- Có instance nào thiếu một trường dữ liệu mà instance khác trong cùng nhóm có không?
- Có ảnh nào đang dùng chung cho hai instance khác nhau mà chưa được brief xác nhận đó là cùng một địa điểm/thực thể không?
- Có instance nào được thêm vào mà không có trong danh sách thật PO đã xác nhận ở bước 1 không?
- Cấu trúc HTML/CSS của các trang trong nhóm có khác nhau ở trang nào không (nếu khác, đó không còn là khuôn mẫu)?

## 6. Khi nào KHÔNG cần khuôn

Nhóm chỉ có một instance (vd công ty chỉ có một trụ sở, không có chi nhánh khác) thì xử lý như trang riêng (PT-A), không tạo khuôn cho một nhóm chỉ có một phần tử — tránh làm phức tạp hóa khi chưa cần.

## 7. Áp dụng ở Skill nào

`00-brief.md` (bước 1) → `landing-page-content` (bước 2, xem SKILL.md mục riêng) → `image-sourcing` (bước 3, xem SKILL.md mục riêng) → `html-build` (bước 4-5, xem SKILL.md mục riêng). Sửa một khuôn đã dựng ảnh hưởng mọi instance dùng khuôn đó — áp quy tắc "sửa component dùng chung" trong `standards/session-context-state.md` §5 và `governance/CHANGE-REQUEST.md`.
