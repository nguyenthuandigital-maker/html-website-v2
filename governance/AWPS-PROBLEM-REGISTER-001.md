# AWPS Problem Register 001

> Trạng thái: **PO-APPROVED** (phân loại ưu tiên)
> Ngày tạo: 10/12/2026
> Nguồn: Tổng hợp từ lịch sử vận hành AWPS Wave 1–2, Cơ Khí Vinh Thi, NT Car Rental, CASE-002 Duy Đoan
> Mục đích: Đầu vào cho Research, Audit và Technical Design của AWPS thế hệ tiếp theo

**Lưu ý quan trọng:** Một vấn đề chưa được coi là giải quyết chỉ vì đã viết ra giải pháp. Mỗi vấn đề cần: nguyên nhân gốc, bằng chứng, giải pháp đã triển khai, người chịu trách nhiệm, tiêu chí nghiệm thu và trạng thái xử lý.

---

## Phân loại ưu tiên (PO-APPROVED)

| Mức | Số lượng | Ý nghĩa |
| --- | --- | --- |
| P0 — Critical | 10 | Xử lý trước khi đưa kiến trúc mới vào sản xuất |
| P1 — High | 12 | Xử lý trong quá trình xây dựng và kiểm chứng PoC |
| P2 — Improvement | 8 | Tối ưu dần dựa trên dữ liệu vận hành |

**P0:** P04, P08, P13, P14, P16, P23, P24, P26, P27, P30
**P1:** P01, P02, P03, P05, P09, P10, P11, P12, P18, P19, P20, P21
**P2:** P06, P07, P15, P17, P22, P25, P28, P29

> Một số vấn đề P2 vẫn phải kiểm tra ngay trong PoC nếu trực tiếp cản trở thực thi hoặc kiểm thử.

---

## I. Quản trị và điều phối hệ thống

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P01 | P1 | Quy trình quá phức tạp. Nhiều bước quản trị nhưng sản phẩm thực tế tiến triển chậm. | Lean Workflow, giảm thủ tục không tạo giá trị | OPEN |
| P02 | P1 | Human PO phải can thiệp quá nhiều. Liên tục copy báo cáo, chuyển task, xác nhận công việc nhỏ. | Phân quyền theo mức rủi ro, tự động hóa công việc thường lệ | OPEN |
| P03 | P1 | Phụ thuộc quá nhiều vào Handoff. Agent mất thời gian đọc và chuyển giao context. | Skill-first, Shared Workspace, bàn giao bằng dữ liệu có cấu trúc | OPEN |
| P04 | P0 | Agent tự kết thúc khi chưa hoàn thành nhiệm vụ. Đã gặp trong Wave 2. | Completion Contract, điều kiện dừng và trạng thái BLOCKED rõ ràng | OPEN |
| P05 | P1 | Phạm vi và quyền hạn chưa linh hoạt. Phát sinh file cần sửa lại phải điều chỉnh contract nhiều lần. | Phân loại quyền theo module, task và mức rủi ro; quản lý ngoại lệ | OPEN |

## II. Session, Context và quản lý dữ liệu

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P06 | P2 | Context quá dài. Agent phải xử lý nhiều thông tin không liên quan đến nhiệm vụ hiện tại. | Progressive Context Loading | PARTIAL — L0–L5 đã có trong `session-context-state.md` |
| P07 | P2 | Đọc dữ liệu lặp lại. Phiên mới có nguy cơ phải tìm kiếm và đọc lại tài liệu cũ. | Context Router, Skill Index, Artifact Index | PARTIAL — `INDEX.md` đã có |
| P08 | P0 | Mất trạng thái khi Session bị gián đoạn. Hết hạn mức, tắt phiên hoặc mất kết nối. | Persistent State, Checkpoint và Resume Protocol | PARTIAL — `01-status.md` + checkpoint tag đã có |
| P09 | P1 | Chưa chuẩn hóa cách phân chia Session, Task và Section. Khó xác định phạm vi công việc và chỉnh sửa. | Session Management Standard và Section Registry | OPEN |
| P10 | P1 | Nhầm lẫn phiên bản sản phẩm. CASE-002 từng phải dừng 14 preview cũ để tránh xem nhầm. | Candidate Registry, Version Control, một preview chính thức cho mỗi candidate | OPEN |

## III. Skill, Core Module và khả năng tái sử dụng

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P11 | P1 | Chưa có thư viện Skill chuyên môn đủ chuẩn. Chất lượng phụ thuộc nhiều vào khả năng suy luận của từng agent. | Xây dựng Skill theo tiêu chuẩn nghiệp vụ | PARTIAL — `.agents/skills/` đã có cấu trúc |
| P12 | P1 | Thiếu thư viện Core Module đã kiểm chứng. Nguy cơ viết lại những thành phần website giống nhau. | Core Module Library có phiên bản và bộ test | PARTIAL — `library/core/` + REGISTRY + Q31 đã có |
| P13 | P0 | Thiếu tiêu chuẩn đầu vào và đầu ra thống nhất. Agent có thể hiểu khác nhau về cùng một nhiệm vụ. | Input Contract, Output Contract, Acceptance Criteria | OPEN |
| P14 | P0 | Thiếu cơ chế kiểm soát dependency. Wave 1 từng bỏ sót dependency gián tiếp. | Dependency Registry và Impact Analysis | OPEN |
| P15 | P2 | Chưa có quy trình tích lũy năng lực sau mỗi dự án. Lỗi đã sửa ở website này có thể xuất hiện lại ở website khác. | Lessons Learned, Skill Improvement và Regression Library | OPEN |

## IV. Chất lượng sản xuất website

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P16 | P0 | Sai lệch dữ liệu nghiệp vụ. CASE-002 từng phát hiện giá sai trong meta description trang Tây Ninh. | Single Source of Truth cho giá, hotline, dịch vụ và thông tin doanh nghiệp | OPEN |
| P17 | P2 | Giao diện thiếu nhất quán giữa các trang. Khó nhân bản từ trang mẫu mà vẫn giữ đúng chất lượng. | Design System, Design Tokens, Page Layout và Section Core | PARTIAL — `tokens.css` + Q22 đã có |
| P18 | P1 | Responsive còn nhiều lỗi. Từng gặp CTA chồng lấn, footer lỗi và form vỡ bố cục tablet. | Responsive Standard, Component Test và Browser Regression | PARTIAL — Q27, Q28 kiểm cơ bản |
| P19 | P1 | Chức năng tương tác chưa được kiểm soát đầy đủ. Popup, CTA, Zalo, form và Motion có thể hoạt động khác nhau trên từng thiết bị. | Interaction Standard, Functional Core và test theo thiết bị | OPEN |
| P20 | P1 | Chưa phân biệt rõ chức năng thật và chức năng demo. Form hoặc trang cảm ơn không chứng minh lead đã được tiếp nhận. | Mock Function Registry, Data Binding Specification và Waker Delivery Standard | OPEN |

## V. QA/QC và kiểm soát chất lượng

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P21 | P1 | Phát hiện lỗi quá muộn. Nhiều lỗi chỉ được tìm thấy sau khi sản xuất xong. | Quality by Design, Standard-first, Skill Self-validation | PARTIAL — QA-CHECKLIST + check_package.py |
| P22 | P2 | QA/QC có nguy cơ phải kiểm tra lại quá nhiều dữ liệu. Tốn context, thời gian và token. | Evidence-based QA, Risk-based Validation | OPEN |
| P23 | P0 | False PASS — báo đạt khi thực tế chưa đạt. Đã xảy ra với test runner Wave 1. | Fail-closed, test oracle độc lập, xác minh exit code và evidence | PARTIAL — Q31 typo detection |
| P24 | P0 | Tính độc lập của QA/QC chưa được bảo đảm đầy đủ. Từng thiếu bằng chứng phiên độc lập và kết quả kiểm định gốc. | Independent Session, Evidence Provenance, Blind Verification | PARTIAL — `SUBAGENTS.md` có rule |
| P25 | P2 | Thiếu cơ chế kiểm thử theo phạm vi thay đổi. Sửa một lỗi nhỏ có thể dẫn đến kiểm tra lại nhiều phần không liên quan. | Change-based Testing, Regression Test Selection, Dependency Analysis | OPEN |

## VI. Bảo mật, Runtime và chi phí

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P26 | P0 | Chưa quan sát và kiểm soát đầy đủ script chạy nền. Human PO khó biết AI đang thực thi những gì. | CTO Security Gate, Process Monitoring, Emergency Stop | PARTIAL — `SECURITY.md` + `GATES.md` |
| P27 | P0 | Thay đổi ngoài phạm vi cho phép. Wave 2 từng phát sinh file .pyc ngoài allowlist. | Filesystem Boundary, Sandbox, Diff Validation | PARTIAL — AGENTS.md rule 2 |
| P28 | P2 | Phụ thuộc môi trường thực thi. Đường dẫn Playwright cũ từng khiến 50 browser test không được thực hiện. | Runtime Discovery, Environment Preflight, Dependency Standard | OPEN |
| P29 | P2 | Chưa đo được chính xác token và chi phí. Nhiều báo cáo vẫn ghi UNKNOWN. | Metrics Standard, Telemetry và Benchmark | OPEN |
| P30 | P0 | Đầu tư phát triển hệ thống vượt trước giá trị kinh doanh được kiểm chứng. Wave 2 phải tạm dừng khi chưa hoàn thành. | PoC-first, ROI Gate, Timebox, ưu tiên sản xuất thực tế | OPEN |

---

## Bài học thực tế đã gặp

| Dự án | Bài học |
| --- | --- |
| AWPS Wave 1 | False PASS, context lộ raw state, thiếu dependency, thiếu evidence gốc |
| AWPS Wave 2 | Agent gián đoạn, quyền hạn, file ngoài allowlist, runtime lỗi, thiếu QA/QC độc lập |
| Cơ Khí Vinh Thi | Nhiều vòng chỉnh sửa CTA, popup và giao diện |
| NT Car Rental | Lỗi Zalo trên mobile, logo hiển thị trùng, hình ảnh hero phải chỉnh sửa nhiều lần |
| CASE-002 Duy Đoan | Sai giá metadata, responsive, CTA chồng lấn, canonical, quản lý preview, thiếu nguồn tái sử dụng và dependency chưa giải quyết |

> Wave 2 của AWPS Core đã phải tạm dừng để ưu tiên kiểm chứng giá trị kinh doanh bằng dự án website thực tế. Đây là bài học quan trọng về việc không phát triển hệ thống quá xa trước khi chứng minh được hiệu quả.

---

## 8 năng lực cốt lõi đề xuất (PROPOSED)

Thay vì 30 giải pháp riêng biệt, gom thành 8 năng lực:

| # | Năng lực | Mô tả |
| --- | --- | --- |
| 1 | Lean Orchestration | Điều phối tinh gọn |
| 2 | Context Engine | Đọc đúng dữ liệu cần thiết |
| 3 | State & Recovery | Quản lý phiên, khôi phục |
| 4 | Standards Library | Tiêu chuẩn chất lượng |
| 5 | Skill & Core Library | Năng lực tái sử dụng |
| 6 | Quality Engine | Self-check, QA/QC |
| 7 | Security Control | CTO và quyền thực thi |
| 8 | Metrics & ROI | Token, thời gian, chi phí |

> Ưu tiên sử dụng khả năng native của Codex, Claude, Git, công cụ kiểm thử và runtime hiện có trước khi tự xây dựng.

---

## KPI đánh giá (PROPOSED)

| KPI | Mục tiêu |
| --- | --- |
| First-pass Acceptance | Tăng tỷ lệ đạt ngay lần đầu |
| Defect Rate | Giảm lỗi sản xuất |
| Rework Rate | Giảm số lần sửa lại |
| Token/Website | Giảm tổng token trên sản phẩm đạt chuẩn |
| QA Token | Giảm chi phí kiểm định không cần thiết |
| Production Time | Rút ngắn thời gian sản xuất |
| Context Read | Giảm dữ liệu đọc dư thừa |
| Human Intervention | Giảm thao tác thủ công của PO |
| Unauthorized Changes | Không chấp nhận thay đổi trái phép |
| False PASS | Không chấp nhận nghiệm thu sai |
| Recovery Rate | Tăng khả năng tiếp tục sau gián đoạn |
| Core Reuse Rate | Tăng tỷ lệ tái sử dụng |
| Cost per Website | Giảm chi phí trên website đạt chuẩn |

---

## Chuyển đổi tư duy

| Trước | Sau |
| --- | --- |
| Làm xong rồi kiểm tra | Có tiêu chuẩn trước khi làm |
| Sai rồi sửa | Ngăn lỗi ngay từ nguồn |
| Viết mới | Tái sử dụng Core |
| Prompt theo từng task | Đóng gói Skill |
| Đọc nhiều để hiểu | Đọc đúng dữ liệu cần thiết |
| Quản lý bằng lịch sử chat | Quản lý bằng Workspace |
| Gián đoạn thì làm lại | Resume từ checkpoint |
| QA kiểm tra dàn trải | QA theo tiêu chuẩn và rủi ro |
| Xây hệ thống trước | Kiểm chứng giá trị kinh doanh trước |
| PO quản lý từng agent | PO quản lý mục tiêu và kết quả |

---

## Bổ sung: P31–P70 — Vấn đề cải tiến năng lực (PROPOSED)

> 40 vấn đề dưới đây là **giả thuyết cải tiến kiến trúc**, không phải lỗi đã xác minh. Chưa audit trên Repo thực tế. Mỗi vấn đề cần Research & Audit trước khi triển khai.

### VII. Kiến trúc sản xuất website

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P31 | — | Chưa chuẩn hóa cấu trúc website theo loại hình doanh nghiệp | Website Architecture Standard | HYPOTHESIS |
| P32 | — | Chưa tách biệt dữ liệu, nội dung, giao diện và chức năng | Tham chiếu WordPress Architecture | HYPOTHESIS |
| P33 | — | Sửa một trang nhưng phải sửa thủ công nhiều trang tương tự | Shared Template, Single Source of Truth | HYPOTHESIS |
| P34 | — | Chưa có cơ chế nhân bản hàng loạt trang dịch vụ, sản phẩm, bài viết | Data-driven Page Generation | HYPOTHESIS |
| P35 | — | Chưa quản lý rõ quan hệ giữa Page, Layout, Section và Component | Component Hierarchy | HYPOTHESIS |
| P36 | — | Chưa có cơ chế tùy biến Core theo từng khách hàng mà không sửa Core gốc | Configuration & Override System | HYPOTHESIS |
| P37 | — | Chưa có tiêu chuẩn tương thích giữa các phiên bản Core | Version Compatibility | HYPOTHESIS |
| P38 | — | Chưa có cơ chế xác định những trang cần build lại sau khi chỉnh sửa | Dependency-based Build | HYPOTHESIS |

### VIII. Năng lực thiết kế UI/UX

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P39 | — | Giao diện AI dễ bị rập khuôn, AI-slop | Anti AI-slop Design Standard | HYPOTHESIS |
| P40 | — | Chưa có thư viện phong cách thiết kế theo ngành nghề | Design Style Library | HYPOTHESIS |
| P41 | — | Chưa có hệ thống tham chiếu giao diện chất lượng cao | Design Reference Library | HYPOTHESIS |
| P42 | — | Chưa chuẩn hóa cách phân tích giao diện đối thủ | Design Research Skill | HYPOTHESIS |
| P43 | — | Chưa có thư viện bố cục đa dạng cho cùng một Section | Section Variants Library | HYPOTHESIS |
| P44 | — | Chưa chuẩn hóa Motion và hiệu ứng tương tác | Motion Library | HYPOTHESIS |
| P45 | — | Thiếu tiêu chuẩn đánh giá thẩm mỹ và phân cấp thị giác | Visual Quality Standard | HYPOTHESIS |
| P46 | — | Chưa đánh giá đầy đủ hành trình người dùng và chuyển đổi | UX & Conversion Standard | HYPOTHESIS |

### IX. Năng lực Marketing, Content và SEO

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P47 | — | AI dễ bắt đầu thiết kế khi chưa hiểu mô hình kinh doanh | Business Discovery Standard | HYPOTHESIS |
| P48 | — | Chưa chuẩn hóa nghiên cứu thị trường và đối thủ | Market Research Skill | HYPOTHESIS |
| P49 | — | Chưa có cơ chế mapping Keyword – Search Intent – URL | SEO Architecture | HYPOTHESIS |
| P50 | — | Chưa phân biệt đầy đủ nội dung SEO, Ads và Branding | Content Strategy Library | HYPOTHESIS |
| P51 | — | Nguy cơ trùng lặp nội dung khi nhân bản nhiều Landing Page | Content Uniqueness Validation | HYPOTHESIS |
| P52 | — | Chưa chuẩn hóa quản lý hình ảnh, tỷ lệ, nguồn và bản quyền | Image Production Standard | HYPOTHESIS |
| P53 | — | AI có nguy cơ tự tạo thông tin, đánh giá và số liệu doanh nghiệp | Business Fact Validation | HYPOTHESIS |
| P54 | — | Chưa kiểm soát đầy đủ liên kết nội bộ giữa các trang | Internal Linking Architecture | HYPOTHESIS |

### X. Khả năng bảo trì và chỉnh sửa website

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P55 | — | Chưa phân biệt thay đổi toàn website và thay đổi riêng một trang | Global & Local Scope | HYPOTHESIS |
| P56 | — | Sửa giao diện có nguy cơ làm hỏng chức năng đang hoạt động | Regression Protection | HYPOTHESIS |
| P57 | — | Sửa nội dung có nguy cơ làm vỡ bố cục | Content Stress Testing | HYPOTHESIS |
| P58 | — | Chưa chuẩn hóa vùng nội dung được phép chỉnh sửa | Editable Region Standard | PARTIAL — `data-region` + Q06 |
| P59 | — | Chưa có cơ chế xác định nguyên nhân gốc trước khi sửa lỗi | Root Cause Analysis | HYPOTHESIS |
| P60 | — | Chưa kiểm soát đầy đủ code thừa, CSS trùng và JS không sử dụng | Code Health Standard | HYPOTHESIS |
| P61 | — | Chưa chuẩn hóa việc loại bỏ Core hoặc component lỗi thời | Deprecation Management | HYPOTHESIS |
| P62 | — | Chưa có quy trình bảo trì website sau khi bàn giao | Maintenance Workflow | HYPOTHESIS |

### XI. Năng lực quản lý tri thức AI

| ID | Mức | Vấn đề | Giải pháp định hướng | Trạng thái |
| --- | --- | --- | --- | --- |
| P63 | — | Kiến thức từ các dự án cũ chưa được tích lũy có hệ thống | Knowledge Library | HYPOTHESIS |
| P64 | — | Chưa phân biệt kiến thức dùng chung và dữ liệu riêng khách hàng | Knowledge Isolation | HYPOTHESIS |
| P65 | — | Chưa có cơ chế đánh giá Skill nào thực sự hiệu quả | Skill Benchmark | HYPOTHESIS |
| P66 | — | Chưa quản lý nguồn, phiên bản và độ tin cậy của kiến thức | Knowledge Provenance | HYPOTHESIS |
| P67 | — | Chưa có quy trình cập nhật Skill khi tiêu chuẩn ngành thay đổi | Skill Lifecycle Management | HYPOTHESIS |
| P68 | — | Chưa có cơ chế lựa chọn model phù hợp từng loại công việc | Model Routing | HYPOTHESIS |
| P69 | — | Chưa chuẩn hóa cách chuyển đổi giữa Codex, Claude và các agent khác | Cross-agent Compatibility | HYPOTHESIS |
| P70 | — | Chưa có bộ dự án mẫu chuẩn để kiểm chứng năng lực toàn hệ thống | Golden Reference Projects | HYPOTHESIS |

> P31–P70 chưa phân loại ưu tiên (cột Mức để "—"). Cần PO xác nhận sau khi Research & Audit.

---

## Tổng hợp 70 vấn đề

| Nhóm | Phạm vi | Số lượng |
| --- | --- | --- |
| I. Quản trị và điều phối | Vận hành | 5 |
| II. Session và Context | Vận hành | 5 |
| III. Skill và tái sử dụng | Vận hành | 5 |
| IV. Chất lượng website | Vận hành | 5 |
| V. QA/QC | Vận hành | 5 |
| VI. Security và Runtime | Vận hành | 5 |
| VII. Kiến trúc sản xuất | Cải tiến | 8 |
| VIII. UI/UX và Motion | Cải tiến | 8 |
| IX. Marketing và SEO | Cải tiến | 8 |
| X. Bảo trì website | Cải tiến | 8 |
| XI. Quản lý tri thức | Cải tiến | 8 |
| **Tổng** | | **70** |

---

## Kiến trúc 8 tầng AWPS (PROPOSED)

| Tầng | Tên | Mô tả |
| --- | --- | --- |
| 08 | Business & Economics | ROI, chi phí, năng suất, giá trị kinh doanh |
| 07 | Governance & Security | Human PO, PD, CTO, quyền hạn, bảo mật |
| 06 | Quality Assurance | Standard, Self-check, QA/QC, Regression |
| 05 | Orchestration | Workflow, phòng ban, Task, Session |
| 04 | Skill Library | Marketing, Content, Design, Motion, Frontend |
| 03 | Website Core Library | Content, Layout, Section, Component, Feature |
| 02 | Knowledge & Data | Business Data, Research, References, Standards |
| 01 | Execution Foundation | Workspace, Context, Runtime, Git, Recovery |

> Đây là 8 tầng kiến trúc logic, không phải 8 phần mềm cần xây mới. Ưu tiên native capabilities trước khi đề xuất custom harness.

---

## Hệ thống tham chiếu cần nghiên cứu

| Hệ thống | Năng lực cần học |
| --- | --- |
| WordPress | Kiến trúc website, Content Type, Template |
| WooCommerce | Sản phẩm, danh mục, biến thể, E-commerce |
| Flatsome | UX Builder, UX Block, Layout |
| Elementor | Component, Global Style, Template |
| Webflow | Design System, CMS Collection, Responsive |
| Shopify | Section, Block, Theme Architecture |
| Storybook | Phát triển và kiểm thử Component độc lập |
| Figma | Design System, Variables, Component Variants |
| Tailwind CSS | Design Tokens và tính nhất quán |
| GSAP | Motion và Animation |
| Rank Math / Yoast | Tiêu chuẩn SEO |
| Playwright | Browser Testing |
| Lighthouse | Performance và Accessibility |
| Git | Version Control, Diff, Recovery |
| Waker | Tiêu chuẩn đầu ra và tích hợp |

> Nghiên cứu để học kiến trúc, tiêu chuẩn và phương pháp. Không mặc định phải cài đặt tất cả.

---

## 5 câu hỏi kiểm chứng mọi cải tiến

Mọi cải tiến AWPS phải trả lời được:

1. Có giúp website đẹp hơn không?
2. Có giúp website ít lỗi hơn không?
3. Có giúp sản xuất nhanh hơn không?
4. Có giúp giảm token và chi phí không?
5. Có giúp dễ chỉnh sửa, nhân bản và bàn giao hơn không?

> Nếu không chứng minh được giá trị hoặc không phải yêu cầu kiểm soát rủi ro bắt buộc thì chưa cần xây.

---

## Chỉ đạo Agent

1. Audit kiến trúc và năng lực hiện có của AWPS Core Repo
2. Đối chiếu 70 vấn đề với source thực tế
3. Phân biệt: lỗi đã có bằng chứng / năng lực còn thiếu / rủi ro giả định / cơ hội cải tiến
4. Xác định nguyên nhân gốc thay vì chỉ xử lý triệu chứng
5. Xác định năng lực đã có và có thể tái sử dụng
6. Nghiên cứu hệ thống tham chiếu, ưu tiên tài liệu chính thức
7. Phát hiện vấn đề trùng lặp và gom nhóm giải pháp
8. Ưu tiên native capabilities trước khi đề xuất custom harness
9. Đánh giá tác động đến token, thời gian, chất lượng, chi phí bảo trì và ROI
10. Xác định tiêu chí nghiệm thu có thể kiểm chứng cho từng nhóm vấn đề
11. Đề xuất phạm vi MVP và các năng lực cần triển khai theo giai đoạn
12. Chủ động phản biện kiến trúc do PD đề xuất

> Không mặc định 70 vấn đề = 70 module/Skill/công cụ mới. Không tự phê duyệt kiến trúc hoặc mở Development Gate. Trình Human PO các quyết định quan trọng trước khi thực thi.
