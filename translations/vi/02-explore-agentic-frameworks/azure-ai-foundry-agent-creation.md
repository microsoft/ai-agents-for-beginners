# Tạo tác tử trong Microsoft Foundry

Trong bài tập này, bạn sẽ tạo một tác tử prompt trong dự án Microsoft Foundry và thử nghiệm tác tử với thông tin chuyến bay hư cấu. Foundry lưu trữ một phiên bản mô hình, hướng dẫn và công cụ, sau đó chạy vòng lặp của tác tử prompt khi bạn gọi tác tử. Bài tập này không kết nối với hãng hàng không thật hoặc đặt chuyến bay.

## Điều kiện tiên quyết

- Gói đăng ký Azure và dự án Microsoft Foundry có mô hình chat đã triển khai.
- Vai trò **Foundry User** trên dự án. Hãy làm theo [Hướng dẫn thiết lập khóa học](../00-course-setup/README.md) để đăng nhập và xác minh quyền truy cập.
- Một mô hình đã triển khai và khả dụng trong khu vực của dự án. Các lệnh gọi mô hình có thể phát sinh phí.

## Tạo tác tử prompt

1. Mở [Microsoft Foundry](https://ai.azure.com) và chọn dự án của bạn.
2. Trên trang chủ dự án, trong mục **Xây dựng tác tử**, hãy chọn **Tạo tác tử**.
3. Nhập tên tác tử duy nhất, chẳng hạn như `flight-assistant-demo`.
4. Chọn một mô hình đã triển khai.
5. Thêm hướng dẫn, chẳng hạn như:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Chọn **Tạo** để mở sân chơi tác tử. Xem lại và lưu định nghĩa tác tử nếu được nhắc.

## Thử nghiệm cuộc trò chuyện nhiều lượt

1. Đặt câu hỏi: `What time does Northstar 204 depart?`
2. Đặt câu hỏi tiếp theo: `Which cities does it connect?`
3. Xác nhận rằng tác tử trả lời dựa trên các hướng dẫn hư cấu và hiểu câu hỏi tiếp theo trong cùng cuộc trò chuyện.

Tác tử không có dữ liệu chuyến bay theo thời gian thực. Câu trả lời của tác tử minh họa cách một tác tử prompt được hướng dẫn hoạt động; đó không phải thông tin du lịch.

## Thử bản xem trước Microsoft Copilot harness

Microsoft Copilot harness là một môi trường chạy tùy chọn dành cho **tác tử prompt mới**, chứ không phải một loại tác tử riêng. Để thử trong cổng thông tin, hãy tạo một tác tử prompt khác và chọn **Sử dụng Microsoft Copilot harness** trong quá trình tạo. Trong bản xem trước hiện tại, bạn không thể chuyển một tác tử hiện có sang môi trường chạy này.

Dự án phải nằm trong khu vực được hỗ trợ và có mô hình hỗ trợ suy luận cũng như gọi công cụ. Theo mặc định, bản xem trước bật các công cụ không gian làm việc cô lập, tùy thuộc vào chính sách dịch vụ và tổ chức. Hãy thử nghiệm với dữ liệu hư cấu, xem các giới hạn của bản xem trước trong [hướng dẫn Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), và không sử dụng bản xem trước này cho khối lượng công việc sản xuất.

Để xem cách sử dụng SDK, hãy tham khảo [mẫu harness của tác tử prompt](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)có thể chạy được. Mẫu này tạo một tác tử có tên duy nhất, gọi tác tử thông qua điểm cuối Responses dành riêng cho tác tử, rồi xóa cuộc trò chuyện và tác tử.

## Chọn tác tử được lưu trữ khi bạn cần dùng mã của riêng mình

Tác tử được lưu trữ là một phương thức triển khai khác: bạn cung cấp mã ứng dụng và khung làm việc, còn Foundry chạy dịch vụ được tạo ra. Việc triển khai yêu cầu thêm quyền đối với dự án và thiết lập dịch vụ; định nghĩa tác tử prompt hoặc chỉ riêng một `ResponsesHostServer` cục bộ cũng không triển khai mã.

Làm theo hướng dẫn hiện hành về [bắt đầu nhanh với tác tử được lưu trữ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) và [mẫu Responses của Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Tài liệu này trình bày quyền dự án, các điều kiện tiên quyết về mô hình và truy vết, cách triển khai, gọi và dọn dẹp. Để biết sự khác biệt giữa tác tử khung làm việc cục bộ và tác tử đã triển khai, hãy xem [Bài học 16](../16-deploying-scalable-agents/README.md).

## Dọn dẹp

Chỉ xóa tác tử minh họa bạn đã tạo nếu không còn cần đến nó. Giữ lại dự án dùng chung và mô hình đã triển khai nếu chúng được các bài học hoặc học viên khác sử dụng. Mẫu harness SDK tự động xóa phiên bản và cuộc trò chuyện mà mẫu đã tạo.

## Tài liệu đọc thêm

- [Tạo tác tử prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Tác tử prompt trong Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Sử dụng Microsoft Copilot harness với tác tử prompt (bản xem trước)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Triển khai tác tử được lưu trữ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Kiểm soát truy cập dựa trên vai trò trong Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->