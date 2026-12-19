# Kiểm tra smoke test cho tác tử

## Kiểm tra hồi quy trình chạy sổ tay

Chạy `python -m unittest discover -s tests -p test_validate_notebooks.py` với
PowerShell (`pwsh`) có trong PATH. Các kiểm tra ngoại tuyến này sử dụng trình thông dịch giả lập và
sổ tay tạm thời; chúng không thực thi ô trong sổ tay, sử dụng thông tin xác thực Azure,
hoặc yêu cầu các phần phụ thuộc của khóa học. Chúng xác minh rằng việc thực thi đòi hỏi phải chỉ định rõ
mức độ tin cậy và nội dung được chọn, trong khi `-List` không bao giờ khởi chạy Python. Việc thực thi sổ tay trực tiếp
được tiến hành riêng và cần xem xét trình chạy cùng các sổ tay được chọn trước; xem
hướng dẫn [xác thực](../.agents/skills/testing-course-samples/SKILL.md).

## Kiểm tra smoke test cho tác tử trên môi trường lưu trữ

Thư mục này chứa **các danh mục smoke test** dành cho những tác tử bạn xây dựng trong khóa học.
Smoke test là một phép kiểm tra nhanh, ít tốn kém để xác nhận rằng **một
tác tử** được triển khai trên Microsoft Foundry và lưu trữ tại đó có thể truy cập, phản hồi và tuân theo những kỳ vọng cơ bản nhất đối với lời nhắc
Đây là bước kiểm tra đầu tiên — không thay thế cho quy trình đánh giá đầy đủ
mà bạn sẽ học trong [Bài học 10](../10-ai-agents-production/README.md) và
[Bài học 16](../16-deploying-scalable-agents/README.md).

Các danh mục này được sử dụng bởi [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action thông qua [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
quy trình làm việc.

## Cách chạy

1. **Triển khai tác tử của bài học** lên Microsoft Foundry dưới dạng một tác tử được lưu trữ (xem
   Bài học 16 để biết quy trình triển khai). Ghi lại **tên tác tử** và
   **điểm cuối dự án Foundry của bạn**.
2. Thêm các bí mật này vào kho lưu trữ (Cài đặt → Bí mật và biến → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Danh tính liên kết
   chỉ gọi tác tử đã triển khai; hãy gán vai trò **Foundry Agent Consumer**
   ở phạm vi tác tử, hoặc ở phạm vi dự án nếu kiểm tra nhiều tác tử. Vai trò này không
   cần vai trò **Foundry User** của nhà phát triển. Xem [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Từ tab **Actions** , chạy **Smoke-test hosted agents** rồi chọn
   `tests_file` cho bài học, sau đó cung cấp thông tin tương ứng `agent_name` với
   `project_endpoint`.

## Catalog → bài học → tên tác tử

| Danh mục | Bài học | Triển khai tác tử dưới dạng |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Giới thiệu về tác tử AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Sử dụng công cụ](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG tác tử](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Triển khai tác tử có khả năng mở rộng](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Những bài học nào có smoke test?

Smoke test áp dụng cho những bài học mà bạn **triển khai một tác tử** có câu trả lời dạng văn bản có thể
được đối chiếu với nội dung đã biết. Các bài học mang tính khái niệm, chỉ chạy cục bộ,
hoặc tạo ra nội dung sáng tạo không xác định trước được cố ý không đưa vào:

- **Bài học 17 (Tạo tác tử AI cục bộ)** chạy hoàn toàn trên máy trạm của bạn bằng
  Foundry Local và không **cung cấp** điểm cuối Foundry Responses, vì vậy
  action này không áp dụng. Hãy xác thực bằng cách chạy sổ tay cục bộ.
- Các bài học về mẫu thiết kế và lý thuyết (02, 03, 06, 07, 09, 12) không cung cấp một
  tác tử duy nhất có thể triển khai để chạy smoke test.

## Lược đồ danh mục (tham khảo nhanh)

Mỗi danh mục là một tài liệu JSON có `tests` mảng ở cấp cao nhất. Mỗi mục gửi POST
một lời nhắc và kiểm tra câu trả lời:

| Trường | Ý nghĩa |
|-------|---------|
| `id` | Mã định danh bước duy nhất được in trong nhật ký. |
| `description` | Mục đích dễ hiểu. |
| `prompt` | Thông điệp được gửi đến tác tử. |
| `assertions.status` | Mã trạng thái HTTP mong đợi (mặc định là 200). |
| `assertions.contains_any` | Đạt nếu câu trả lời chứa bất kỳ chuỗi con nào trong số này. |
| `assertions.contains_all` | Đạt nếu câu trả lời chứa tất cả các chuỗi con. |
| `assertions.contains_none` | Đạt nếu câu trả lời không chứa chuỗi con nào trong số này. |
| `save_response_id_as` | Lưu mã định danh câu trả lời để dùng trong bước nhiều lượt sau đó. |
| `use_previous_response_id` | Gửi lượt này, liên kết với một mã định danh câu trả lời đã lưu. |

Các phép kiểm tra xác nhận chuỗi con không phân biệt chữ hoa chữ thường. Xem
[tài liệu về action](https://github.com/marketplace/actions/ai-smoke-test) để biết
lược đồ đầy đủ, bao gồm cả tài nguyên hội thoại do Foundry quản lý.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->