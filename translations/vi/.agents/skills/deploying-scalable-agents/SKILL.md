---
name: deploying-scalable-agents
license: MIT
---
# Triển khai tác tử có khả năng mở rộng bằng Microsoft Foundry

> Kỹ năng đồng hành cho [Bài học 16 – Triển khai tác tử có khả năng mở rộng](../../../16-deploying-scalable-agents/README.md).
> Dùng kỹ năng này để giúp người học chuyển tác tử từ nguyên mẫu sang môi trường triển khai
> sản xuất có khả năng mở rộng và dễ quan sát. Căn cứ mọi đề xuất vào nội dung bài học và
> notebook có thể chạy; không tự tạo ra API Foundry.

## Điều kiện kích hoạt

Kích hoạt kỹ năng này khi người học muốn:
- Triển khai tác tử lên Microsoft Foundry dưới dạng **tác tử được lưu trữ** và quản lý phiên bản/cũng như khả năng quan sát.
- Chọn giữa các kiểu triển khai **do máy khách lưu trữ, tác tử được lưu trữ và quy trình tác tử** .
- Bổ sung **định tuyến mô hình**, **bộ nhớ đệm phản hồi**, hoặc **mức đồng thời có giới hạn** để kiểm soát độ trễ và chi phí.
- Bổ sung **cổng đánh giá** để ngăn phiên bản tác tử kém chất lượng được phát hành.
- Bổ sung một bước **phê duyệt có sự tham gia của con người** cho các hành động rủi ro cao.
- Gắn khả năng theo dõi cho tác tử bằng **OpenTelemetry** để quan sát trong môi trường sản xuất.
- **Kiểm thử nhanh** tác tử đã triển khai như một bước kiểm tra nhanh sau khi triển khai.

## Mô hình tư duy cốt lõi

Tác tử trong môi trường sản xuất chủ yếu là bộ khung vận hành *bao quanh* mô hình (~80%),
chứ không phải bản thân mô hình. Hãy liên kết mọi đề xuất với một trong các mối quan tâm sau:

| Mối quan tâm | Nguyên mẫu → Sản xuất |
|---------|------------------------|
| Lưu trữ | notebook → dịch vụ được lưu trữ có quản lý phiên bản |
| Danh tính | của bạn `az login` → danh tính được quản lý + RBAC có phạm vi giới hạn |
| Trạng thái | trong bộ nhớ → luồng hội thoại bên ngoài/kho lưu trữ bộ nhớ |
| Lỗi | dấu vết ngăn xếp → thử lại, dự phòng, cảnh báo |
| Chi phí | “vài xu” → được theo dõi, định tuyến, lưu vào bộ nhớ đệm và lập ngân sách |
| Chất lượng | đánh giá bằng mắt → cổng đánh giá tự động |
| Độ tin cậy | bạn phê duyệt → chính sách + sự tham gia của con người |

## Kiểu triển khai (chọn một kiểu hoặc kết hợp)

1. **Do máy khách lưu trữ** — vòng lặp suy luận chạy trong tiến trình của bạn. Kiểm soát tối đa; bạn tự quản lý việc mở rộng/quy mô và trạng thái.
2. **Tác tử được lưu trữ (Foundry Agent Service)** — Foundry lưu trữ vòng lặp, lưu các luồng hội thoại, thực thi RBAC/và an toàn nội dung, đồng thời hiển thị tác tử trong cổng thông tin. Ít quyền kiểm soát hơn, nhưng giảm đáng kể phần việc vận hành.
3. **Quy trình tác tử** — nhiều tác tử/và công cụ được kết hợp thành một đồ thị có nhánh, nút phê duyệt và điểm kiểm tra bền vững.

## Vòng đời (vòng lặp đưa tác tử vào sản xuất)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Đánh giá ngoại tuyến là một cổng kiểm soát, không phải việc để làm sau** — một phiên bản sẽ không được phát hành
trừ khi vượt qua ngưỡng. Khả năng quan sát trực tuyến đưa các lỗi thực tế trở lại
bộ kiểm thử ngoại tuyến.

## Các yếu tố điều chỉnh khả năng mở rộng và chi phí (theo thứ tự ưu tiên)

1. **Chọn kích thước mô hình phù hợp** — dùng mô hình nhỏ nhất vượt qua cổng đánh giá.
2. **Định tuyến theo độ phức tạp** — mô hình nhỏ,/nhanh cho yêu cầu đơn giản, mô hình lớn cho suy luận thực sự (bộ phân loại tự xây dựng hoặc Foundry Model Router).
3. **Lưu vào bộ nhớ đệm** — xử lý các yêu cầu gần như trùng lặp mà không cần gọi mô hình.
4. **Thiết kế phi trạng thái + mức đồng thời có giới hạn** — đưa trạng thái ra bên ngoài; thử lại với thời gian chờ tăng dần.

## Các mẫu chính cần tái hiện

Hướng người học đến các nội dung này trong notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Trình xử lý yêu cầu**: bộ nhớ đệm → định tuyến theo độ phức tạp → span theo dõi → chạy → lưu vào bộ nhớ đệm.
- **Cổng đánh giá**: chấm điểm bộ kiểm thử ngoại tuyến; trả về `pass_rate >= threshold` và chỉ triển khai nếu đúng.
- **Phê duyệt của con người**: `@tool(approval_mode="always_require")` cho các hành động như hoàn tiền số tiền lớn.
- **Theo dõi**: bọc mỗi yêu cầu trong `tracer.start_as_current_span(...)` và đặt các thuộc tính như `routed.model`, `customer.id`.

## Kiểm thử nhanh tác tử đã triển khai

Sau khi triển khai, xác minh rằng điểm cuối thực sự phản hồi (một lần triển khai thành công vẫn có thể
im lặng). Dùng [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
hành động thông qua [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
với danh mục trong [`tests/`](../../../tests/README.md). Trình chạy gửi POST từng
prompt đến `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
và xác nhận nội dung văn bản phản hồi. Dùng **Foundry Agent Consumer** trên tác tử, hoặc
trên dự án nếu có nhiều tác tử. Yêu cầu mã thông báo dành cho đối tượng Foundry.

Kết hợp các cổng kiểm soát: **kiểm thử nhanh** (có thể truy cập/đang phản hồi; mỗi lần triển khai) → **đánh giá
ngoại tuyến** (đủ tốt để phát hành trước khi nâng cấp) → **đánh giá trực tuyến** (tình hình
hoạt động thực tế ra sao, liên tục).

## Các biện pháp kiểm soát doanh nghiệp

- **RBAC**: cấp cho mỗi tác tử được lưu trữ một danh tính được quản lý với quyền tối thiểu cần thiết.
- **MCP trong môi trường sản xuất**: coi mọi máy chủ MCP là một ranh giới không đáng tin cậy — ghim phiên bản, giới hạn phạm vi danh tính, xác thực đầu ra, giới hạn tốc độ và tuyệt đối không để lộ bí mật.

## Rào chắn bảo vệ cho trợ lý

- Ưu tiên `FoundryChatClient(...)` + `provider.as_agent(...)` mẫu chuẩn được dùng xuyên suốt khóa học.
- Không hứa hẹn kết quả trực tiếp trên Azure nếu bạn chưa xác minh; hãy đề xuất quy trình kiểm thử nhanh để xác nhận việc triển khai.
- Gắn kết lời khuyên về đánh giá và chi phí: đánh giá thiết lập mức chất lượng tối thiểu, còn định tuyến/và lưu vào bộ nhớ đệm giúp giữ chi phí gần mức tối thiểu đó.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->