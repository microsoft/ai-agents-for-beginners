# Kiểm thử khói cho agent

Thư mục này chứa **các danh mục kiểm thử khói** dành cho các agent bạn xây dựng trong khóa học.
Kiểm thử khói là một phép kiểm tra nhanh, ít tốn kém để xác nhận rằng **agent được lưu trữ trên Microsoft Foundry đã triển khai
** có thể truy cập, phản hồi và tuân theo những kỳ vọng cơ bản nhất về prompt.
Đây là bước kiểm tra đầu tiên — không thay thế cho quy trình đánh giá đầy đủ
mà bạn học trong [Bài học 10](../10-ai-agents-production/README.md) và
[Bài học 16](../16-deploying-scalable-agents/README.md).

Các danh mục được [Tác vụ GitHub Kiểm thử khói AI](https://github.com/marketplace/actions/ai-smoke-test)
sử dụng thông qua workflow [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml).


## Cách chạy

1. **Triển khai agent của bài học** lên Microsoft Foundry dưới dạng agent được lưu trữ (xem
   Bài học 16 để biết quy trình triển khai). Ghi lại **tên agent** và
   **điểm cuối dự án Foundry** của bạn.
2. Thêm các bí mật của kho lưu trữ này (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Danh tính liên kết
   chỉ gọi agent đã triển khai; hãy cấp quyền **Foundry Agent Consumer**
   ở phạm vi agent, hoặc ở phạm vi dự án nếu kiểm thử nhiều agent. Danh tính này không
   cần vai trò **Foundry User** của nhà phát triển. Xem [RBAC của Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Trong thẻ **Actions**, chạy **Kiểm thử khói các agent được lưu trữ** và chọn
   `tests_file` cho bài học, sau đó cung cấp `agent_name` và
   `project_endpoint` tương ứng.

## Danh mục → bài học → tên agent

| Danh mục | Bài học | Triển khai agent với tên |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Giới thiệu về AI Agent](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Sử dụng công cụ](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG tác tử](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Triển khai các agent có khả năng mở rộng](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Những bài học nào có kiểm thử khói?

Kiểm thử khói áp dụng cho những bài học mà bạn **triển khai một agent** có thể kiểm tra
các câu trả lời bằng văn bản dựa trên nội dung đã biết. Những bài học mang tính khái niệm, chỉ chạy cục bộ,
hoặc tạo ra nội dung sáng tạo không xác định trước sẽ được cố ý loại trừ:

- **Bài học 17 (Tạo AI Agent cục bộ)** chạy hoàn toàn trên máy trạm của bạn với
  Foundry Local và **không** cung cấp điểm cuối Foundry Responses, vì vậy tác vụ này
  không áp dụng. Hãy xác thực bằng cách chạy sổ tay ở máy cục bộ.
- Các bài học về mẫu thiết kế và lý thuyết (02, 03, 06, 07, 09, 12) không cung cấp một
  agent có thể triển khai duy nhất để kiểm thử khói.

## Lược đồ danh mục (tham khảo nhanh)

Mỗi danh mục là một tài liệu JSON có mảng `tests` ở cấp cao nhất. Mỗi mục gửi
một prompt và kiểm tra câu trả lời:

| Trường | Ý nghĩa |
|-------|---------|
| `id` | Mã định danh bước duy nhất được in trong nhật ký. |
| `description` | Mục đích dễ hiểu. |
| `prompt` | Thông điệp được gửi đến agent. |
| `assertions.status` | Trạng thái HTTP mong đợi (mặc định là 200). |
| `assertions.contains_any` | Đạt nếu câu trả lời chứa bất kỳ chuỗi con nào trong số này. |
| `assertions.contains_all` | Đạt nếu câu trả lời chứa tất cả các chuỗi con. |
| `assertions.contains_none` | Đạt nếu câu trả lời không chứa chuỗi con nào trong số này. |
| `save_response_id_as` | Lưu mã id câu trả lời để dùng cho bước nhiều lượt sau. |
| `use_previous_response_id` | Gửi lượt này nối tiếp với mã id câu trả lời đã lưu. |

Các phép kiểm tra xác nhận chuỗi con không phân biệt chữ hoa chữ thường. Xem
[tài liệu về tác vụ](https://github.com/marketplace/actions/ai-smoke-test) để biết
lược đồ đầy đủ, bao gồm cả tài nguyên hội thoại do Foundry quản lý.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->