---
name: deploying-scalable-agents
license: MIT
description: 'Đưa nguyên mẫu agent đang hoạt động thành một triển khai sản xuất có
  khả năng mở rộng và dễ quan sát trên Microsoft Foundry. Bao gồm các mô hình triển
  khai (agent do client lưu trữ, agent được lưu trữ, quy trình agent), vòng đời agent,
  định tuyến mô hình, bộ nhớ đệm phản hồi, cổng đánh giá, phê duyệt có con người tham
  gia, khả năng quan sát với OpenTelemetry, tối ưu hóa chi phí và kiểm thử nhanh các
  agent đã triển khai bằng tác vụ AI Smoke Test. Dựa trên Bài học 16 của AI Agents
  for Beginners. USE FOR: triển khai agent vào môi trường sản xuất, mở rộng agent,
  agent được lưu trữ trên Microsoft Foundry, Foundry Agent Service, định tuyến mô
  hình, bộ nhớ đệm phản hồi, cổng đánh giá, cổng phát hành, quy trình phê duyệt của
  con người, khả năng quan sát agent, theo dõi agent, tối ưu hóa chi phí agent, kiểm
  thử nhanh agent được lưu trữ, agent hỗ trợ khách hàng trong môi trường sản xuất.
  DO NOT USE FOR: xây dựng agent đầu tiên của bạn (bắt đầu với Bài học 01), chạy agent
  cục bộ trên thiết bị (dùng local-ai-agents / Bài học 17), cấp phát hạ tầng Azure
  không liên quan đến agent, các mục tiêu triển khai không thuộc Foundry.'
---
# Triển khai tác tử có khả năng mở rộng với Microsoft Foundry

> Kỹ năng đồng hành cho [Bài học 16 – Triển khai tác tử có khả năng mở rộng](../../../16-deploying-scalable-agents/README.md).
> Dùng kỹ năng này để giúp người học đưa một tác tử từ nguyên mẫu đến một bản triển khai
> production có khả năng mở rộng và quan sát được. Mọi đề xuất phải dựa trên nội dung bài học và
> sổ tay có thể chạy; không bịa ra API của Foundry.

## Điều kiện kích hoạt

Kích hoạt kỹ năng này khi người học muốn:
- Triển khai tác tử lên Microsoft Foundry dưới dạng **tác tử được lưu trữ** và quản lý phiên bản/khả năng quan sát.
- Chọn giữa các kiểu triển khai **do máy khách lưu trữ, tác tử được lưu trữ và quy trình tác tử**.
- Thêm **định tuyến mô hình**, **bộ nhớ đệm phản hồi** hoặc **đồng thời có giới hạn** để kiểm soát độ trễ và chi phí.
- Thêm **cổng đánh giá** để phiên bản tác tử kém chất lượng không thể được phát hành.
- Thêm bước **phê duyệt có sự tham gia của con người** cho các hành động có rủi ro cao.
- Gắn công cụ đo lường cho tác tử bằng tính năng truy vết **OpenTelemetry** để hỗ trợ khả năng quan sát trong production.
- **Kiểm thử nhanh** một tác tử đã triển khai như một cổng kiểm tra nhanh sau triển khai.

## Mô hình tư duy cốt lõi

Một tác tử production chủ yếu là bộ khung vận hành *xung quanh* mô hình (~80%),
chứ không phải bản thân mô hình. Gắn mọi đề xuất với một trong những mối quan tâm sau:

| Mối quan tâm | Nguyên mẫu → Production |
|---------|------------------------|
| Lưu trữ | sổ tay → dịch vụ được lưu trữ có quản lý phiên bản |
| Danh tính | `az login` của bạn → danh tính được quản lý + RBAC có phạm vi |
| Trạng thái | trong bộ nhớ → kho lưu trữ luồng/bộ nhớ ngoài |
| Lỗi | dấu vết ngăn xếp → thử lại, phương án dự phòng, cảnh báo |
| Chi phí | "vài xu" → được theo dõi, định tuyến, lưu vào bộ nhớ đệm, lập ngân sách |
| Chất lượng | đánh giá bằng mắt → cổng đánh giá tự động |
| Độ tin cậy | bạn phê duyệt → chính sách + con người tham gia vào quy trình |

## Kiểu triển khai (chọn một hoặc kết hợp)

1. **Do máy khách lưu trữ** — vòng lặp suy luận chạy trong quy trình của bạn. Kiểm soát tối đa; bạn chịu trách nhiệm về khả năng mở rộng/trạng thái.
2. **Tác tử được lưu trữ (Foundry Agent Service)** — Foundry lưu trữ vòng lặp, lưu các luồng, thực thi RBAC/an toàn nội dung, hiển thị tác tử trong cổng thông tin. Ít quyền kiểm soát hơn nhưng giảm đáng kể gánh nặng vận hành.
3. **Quy trình tác tử** — kết hợp nhiều tác tử/công cụ thành một đồ thị có nhánh, nút phê duyệt và điểm kiểm tra bền vững.

## Vòng đời (chu trình đưa tác tử vào vận hành)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Đánh giá ngoại tuyến là một cổng kiểm soát, không phải việc làm sau cùng** — một phiên bản sẽ không được phát hành
trừ khi đạt ngưỡng. Khả năng quan sát trực tuyến đưa các lỗi thực tế trở lại
bộ kiểm thử ngoại tuyến.

## Các đòn bẩy về khả năng mở rộng và chi phí (theo thứ tự ưu tiên)

1. **Chọn kích thước mô hình phù hợp** — dùng mô hình nhỏ nhất vượt qua cổng đánh giá.
2. **Định tuyến theo độ phức tạp** — dùng mô hình nhỏ/nhanh cho yêu cầu đơn giản, mô hình lớn cho tác vụ suy luận thực sự (bộ phân loại tự xây dựng hoặc Foundry Model Router).
3. **Lưu vào bộ nhớ đệm** — xử lý các yêu cầu gần trùng lặp mà không cần gọi mô hình.
4. **Thiết kế phi trạng thái + đồng thời có giới hạn** — đưa trạng thái ra bên ngoài; thử lại với thời gian chờ tăng dần.

## Các mẫu chính cần tái tạo

Chỉ người học đến các phần này trong sổ tay
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Trình xử lý yêu cầu**: bộ nhớ đệm → định tuyến theo độ phức tạp → span truy vết → chạy → bộ nhớ đệm.
- **Cổng đánh giá**: chấm điểm bộ kiểm thử ngoại tuyến; trả về `pass_rate >= threshold` và chỉ triển khai nếu giá trị là true.
- **Phê duyệt của con người**: `@tool(approval_mode="always_require")` cho các hành động như hoàn tiền khoản lớn.
- **Truy vết**: bọc mỗi yêu cầu trong `tracer.start_as_current_span(...)` và đặt các thuộc tính như `routed.model`, `customer.id`.

## Kiểm thử nhanh tác tử đã triển khai

Sau khi triển khai, hãy xác minh rằng điểm cuối thực sự trả lời (một lần triển khai báo thành công vẫn có thể
im lặng). Dùng tác vụ [Kiểm thử khói AI](https://github.com/marketplace/actions/ai-smoke-test)
qua [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
với danh mục trong [`tests/`](../../../tests/README.md). Bộ chạy gửi POST từng
lời nhắc đến `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
và xác nhận nội dung văn bản trả lời. Dùng **Foundry Agent Consumer** cho tác tử hoặc
cho dự án nếu có nhiều tác tử. Yêu cầu token dành cho đối tượng người nhận Foundry.

Phân tầng các cổng kiểm soát: **kiểm thử nhanh** (có thể truy cập/có phản hồi, mọi lần triển khai) → **đánh giá
ngoại tuyến** (đủ tốt để phát hành, trước khi nâng cấp) → **đánh giá trực tuyến** (hiệu quả
trong thực tế ra sao, liên tục).

## Kiểm soát dành cho doanh nghiệp

- **RBAC**: cấp cho mỗi tác tử được lưu trữ một danh tính được quản lý với quyền tối thiểu cần thiết.
- **MCP trong production**: xem mọi máy chủ MCP là một ranh giới không đáng tin cậy — ghim phiên bản, giới hạn phạm vi danh tính, xác thực đầu ra, giới hạn tốc độ, tuyệt đối không để lộ bí mật.

## Rào chắn cho trợ lý

- Ưu tiên mẫu chuẩn `FoundryChatClient(...)` + `provider.as_agent(...)` được sử dụng xuyên suốt khóa học.
- Không hứa hẹn kết quả trực tiếp trên Azure mà bạn chưa xác minh; hãy đề xuất quy trình kiểm thử nhanh để xác nhận việc triển khai.
- Gắn kết các đề xuất về đánh giá và chi phí: đánh giá đặt ra ngưỡng chất lượng tối thiểu, định tuyến/lưu vào bộ nhớ đệm giúp giữ chi phí gần ngưỡng đó.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->