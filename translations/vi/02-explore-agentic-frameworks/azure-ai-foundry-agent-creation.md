# Tạo tác nhân trong Microsoft Foundry

Trong bài thực hành này, bạn tạo một tác nhân lời nhắc trong dự án Microsoft Foundry và kiểm thử tác nhân bằng thông tin chuyến bay hư cấu. Foundry lưu trữ một phiên bản mô hình, hướng dẫn và công cụ, sau đó chạy vòng lặp tác nhân lời nhắc khi bạn gọi tác nhân. Bài thực hành này không kết nối với hãng hàng không thực tế hoặc đặt chuyến bay.

## Điều kiện tiên quyết

- Một đăng ký Azure và một dự án Microsoft Foundry có mô hình trò chuyện đã triển khai.
- Vai trò **Foundry User** trên dự án. Làm theo [Thiết lập khóa học](../00-course-setup/README.md) để đăng nhập và xác minh quyền truy cập.
- Một triển khai mô hình khả dụng trong khu vực của dự án. Các lệnh gọi mô hình có thể phát sinh phí.

## Tạo tác nhân lời nhắc

1. Mở [Microsoft Foundry](https://ai.azure.com) và chọn dự án của bạn.
2. Trên trang chủ dự án, trong mục **Build an agent**, chọn **Create an agent**.
3. Nhập tên tác nhân duy nhất, chẳng hạn như `flight-assistant-demo`.
4. Chọn một mô hình đã triển khai.
5. Thêm hướng dẫn, chẳng hạn như:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Chọn **Create** để mở khu vực thử nghiệm tác nhân. Xem lại và lưu định nghĩa tác nhân nếu được nhắc.

## Kiểm thử cuộc trò chuyện nhiều lượt

1. Hỏi: `What time does Northstar 204 depart?`
2. Hỏi tiếp: `Which cities does it connect?`
3. Xác nhận rằng tác nhân trả lời dựa trên các hướng dẫn hư cấu và hiểu câu hỏi tiếp theo trong cùng cuộc trò chuyện.

Tác nhân không có dữ liệu chuyến bay theo thời gian thực. Các câu trả lời của tác nhân minh họa cách hoạt động của tác nhân lời nhắc dựa trên hướng dẫn; chúng không phải thông tin du lịch.

## Dùng thử bản xem trước Microsoft Copilot harness

Microsoft Copilot harness là môi trường chạy tùy chọn dành cho **tác nhân lời nhắc mới**, không phải một loại tác nhân riêng biệt. Để dùng thử trong cổng thông tin, hãy tạo một tác nhân lời nhắc khác và chọn **Use the Microsoft Copilot harness** trong quá trình tạo. Trong bản xem trước hiện tại, bạn không thể chuyển một tác nhân hiện có sang môi trường chạy này.

Dự án phải nằm trong khu vực được hỗ trợ và có mô hình hỗ trợ khả năng suy luận và gọi công cụ. Theo mặc định, bản xem trước bật các công cụ không gian làm việc biệt lập, tùy thuộc vào chính sách dịch vụ và tổ chức. Hãy kiểm thử bằng dữ liệu hư cấu, xem các giới hạn của bản xem trước trong [hướng dẫn Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) và không sử dụng bản xem trước này cho khối lượng công việc sản xuất.

Để thực hiện bằng SDK, hãy xem [mẫu prompt-agent harness có thể chạy](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Mẫu này tạo một tác nhân có tên duy nhất, gọi tác nhân thông qua điểm cuối Responses dành riêng cho tác nhân và xóa cuộc trò chuyện cùng tác nhân.

## Chọn tác nhân được lưu trữ khi bạn cần dùng mã của riêng mình

Tác nhân được lưu trữ là một phương thức triển khai khác: bạn cung cấp mã ứng dụng và khung làm việc, còn Foundry chạy dịch vụ được tạo ra. Việc triển khai yêu cầu thêm quyền dự án và thiết lập dịch vụ; chỉ riêng định nghĩa tác nhân lời nhắc hoặc `ResponsesHostServer` chạy cục bộ không triển khai mã.

Làm theo [hướng dẫn bắt đầu nhanh về tác nhân được lưu trữ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) hiện hành và [mẫu Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) đi kèm. Tài liệu này trình bày quyền dự án, các điều kiện tiên quyết về mô hình và theo dõi, việc triển khai, gọi tác nhân và dọn dẹp. Để phân biệt tác nhân khung làm việc chạy cục bộ với tác nhân đã triển khai, hãy xem [Bài học 16](../16-deploying-scalable-agents/README.md).

## Dọn dẹp

Nếu không còn cần đến tác nhân minh họa mà bạn đã tạo, chỉ xóa tác nhân đó. Giữ lại dự án dùng chung và triển khai mô hình nếu các bài học hoặc người học khác đang sử dụng chúng. Mẫu SDK harness tự động xóa phiên bản và cuộc trò chuyện mà mẫu đã tạo.

## Đọc thêm

- [Tạo tác nhân lời nhắc](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Tác nhân lời nhắc trong Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Dùng Microsoft Copilot harness với tác nhân lời nhắc (bản xem trước)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Triển khai tác nhân được lưu trữ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Kiểm soát truy cập dựa trên vai trò của Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->