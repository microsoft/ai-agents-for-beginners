[![Cách thiết kế các tác nhân AI tốt](../../../translated_images/vi/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Nhấp vào hình ảnh phía trên để xem video về bài học này)_
# Các nguyên tắc thiết kế tác nhân AI

## Giới thiệu

Có nhiều cách để suy nghĩ về việc xây dựng các hệ thống tác nhân AI. Vì sự mơ hồ là một đặc tính chứ không phải lỗi trong thiết kế AI tạo sinh, đôi khi các kỹ sư khó biết nên bắt đầu từ đâu. Chúng tôi đã xây dựng một bộ nguyên tắc thiết kế UX lấy con người làm trung tâm để giúp nhà phát triển xây dựng các hệ thống tác nhân lấy khách hàng làm trọng tâm, đáp ứng nhu cầu kinh doanh. Những nguyên tắc thiết kế này không phải là kiến trúc mang tính áp đặt, mà là điểm khởi đầu cho các nhóm đang xác định và xây dựng trải nghiệm với tác nhân.

Nhìn chung, các tác nhân nên:

- Mở rộng và tăng cường năng lực của con người (chẳng hạn như động não, giải quyết vấn đề, tự động hóa, v.v.)
- Bù đắp những khoảng trống kiến thức (giúp tôi nhanh chóng nắm bắt các lĩnh vực kiến thức, dịch thuật, v.v.)
- Tạo điều kiện và hỗ trợ cộng tác theo cách mỗi cá nhân chúng ta muốn làm việc với người khác
- Giúp chúng ta trở thành phiên bản tốt hơn của chính mình (ví dụ: huấn luyện viên cuộc sống/người hướng dẫn hoàn thành công việc, giúp chúng ta học cách điều hòa cảm xúc và thực hành chánh niệm, xây dựng khả năng phục hồi, v.v.)

## Bài học này sẽ đề cập đến

- Các nguyên tắc thiết kế tác nhân là gì
- Một số hướng dẫn cần tuân theo khi triển khai các nguyên tắc thiết kế này
- Một số ví dụ về việc áp dụng các nguyên tắc thiết kế

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

1. Giải thích các nguyên tắc thiết kế tác nhân là gì
2. Giải thích các hướng dẫn áp dụng nguyên tắc thiết kế tác nhân
3. Hiểu cách xây dựng tác nhân bằng các nguyên tắc thiết kế tác nhân

## Các nguyên tắc thiết kế tác nhân

![Các nguyên tắc thiết kế tác nhân](../../../translated_images/vi/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Không gian (của tác nhân)

Đây là môi trường nơi tác nhân hoạt động. Những nguyên tắc này định hướng cách chúng ta thiết kế tác nhân để tương tác trong thế giới vật lý và kỹ thuật số.

- **Kết nối, không thay thế** – giúp kết nối mọi người với nhau, với các sự kiện và kiến thức có thể áp dụng để thúc đẩy cộng tác và kết nối.
- Tác nhân giúp kết nối các sự kiện, kiến thức và con người.
- Tác nhân giúp mọi người gắn kết với nhau hơn. Chúng không được thiết kế để thay thế hay xem nhẹ con người.
- **Dễ tiếp cận nhưng đôi lúc không hiển thị** – tác nhân phần lớn hoạt động ngầm và chỉ đưa ra gợi ý khi phù hợp và cần thiết.
  - Người dùng được cấp quyền có thể dễ dàng tìm thấy và truy cập tác nhân trên mọi thiết bị hoặc nền tảng.
  - Tác nhân hỗ trợ đầu vào và đầu ra đa phương thức (âm thanh, giọng nói, văn bản, v.v.).
  - Tác nhân có thể chuyển đổi liền mạch giữa chế độ nền trước và nền sau, cũng như giữa chủ động và phản ứng, tùy theo khả năng cảm nhận nhu cầu của người dùng.
  - Tác nhân có thể hoạt động ở chế độ ẩn, nhưng người dùng vẫn có thể thấy rõ và kiểm soát được quy trình nền cũng như cách tác nhân cộng tác với các tác nhân khác.

### Thời gian (của tác nhân)

Đây là cách tác nhân hoạt động theo thời gian. Những nguyên tắc này định hướng cách chúng ta thiết kế tác nhân tương tác với quá khứ, hiện tại và tương lai.

- **Quá khứ**: Nhìn lại lịch sử, bao gồm cả trạng thái và ngữ cảnh.
  - Tác nhân đưa ra kết quả phù hợp hơn dựa trên phân tích dữ liệu lịch sử phong phú hơn, không chỉ giới hạn ở sự kiện, con người hoặc trạng thái.
  - Tác nhân tạo kết nối từ các sự kiện trong quá khứ và chủ động nhìn lại ký ức để tương tác với tình huống hiện tại.
- **Hiện tại**: Gợi ý thay vì chỉ thông báo.
  - Tác nhân áp dụng cách tiếp cận toàn diện để tương tác với mọi người. Khi một sự kiện xảy ra, tác nhân không chỉ gửi thông báo tĩnh hay thực hiện một hình thức thủ tục cứng nhắc khác. Tác nhân có thể đơn giản hóa quy trình hoặc linh hoạt tạo tín hiệu để hướng sự chú ý của người dùng vào đúng thời điểm.
  - Tác nhân cung cấp thông tin dựa trên môi trường ngữ cảnh, những thay đổi xã hội và văn hóa, đồng thời điều chỉnh theo ý định của người dùng.
  - Tương tác với tác nhân có thể diễn ra từng bước và dần phát triển/ngày càng phức tạp để trao quyền cho người dùng trong dài hạn.
- **Tương lai**: Thích ứng và phát triển.
  - Tác nhân thích ứng với nhiều thiết bị, nền tảng và phương thức khác nhau.
  - Tác nhân thích ứng với hành vi và nhu cầu hỗ trợ tiếp cận của người dùng, đồng thời cho phép tùy chỉnh linh hoạt.
  - Tác nhân được định hình và phát triển thông qua tương tác liên tục với người dùng.

### Phần cốt lõi (của tác nhân)

Đây là những yếu tố then chốt trong phần cốt lõi của thiết kế tác nhân.

- **Chấp nhận sự không chắc chắn nhưng xây dựng lòng tin**.
  - Có thể dự kiến tác nhân sẽ có một mức độ không chắc chắn nhất định. Sự không chắc chắn là yếu tố then chốt trong thiết kế tác nhân.
  - Lòng tin và tính minh bạch là những nền tảng cơ bản trong thiết kế tác nhân.
  - Con người kiểm soát thời điểm tác nhân được bật/hay tắt, và trạng thái của tác nhân luôn hiển thị rõ ràng.

## Hướng dẫn triển khai các nguyên tắc này

Khi áp dụng các nguyên tắc thiết kế trên, hãy làm theo những hướng dẫn sau:

1. **Tính minh bạch**: Thông báo cho người dùng biết có sử dụng AI hay không và cách AI hoạt động (bao gồm cả các hành động trước đây), cũng như cách gửi phản hồi và điều chỉnh hệ thống.
2. **Quyền kiểm soát**: Cho phép người dùng tùy chỉnh, nêu rõ tùy chọn và cá nhân hóa, đồng thời kiểm soát hệ thống cùng các thuộc tính của hệ thống (bao gồm cả khả năng xóa thông tin đã ghi nhớ).
3. **Tính nhất quán**: Hướng đến trải nghiệm đa phương thức nhất quán trên các thiết bị và điểm cuối. Sử dụng các yếu tố giao diện người dùng quen thuộc/và trải nghiệm người dùng khi có thể (ví dụ: biểu tượng micrô cho tương tác bằng giọng nói) và giảm tải nhận thức cho khách hàng nhiều nhất có thể (ví dụ: hướng đến câu trả lời ngắn gọn, hỗ trợ trực quan và nội dung “Tìm hiểu thêm”).

## Cách thiết kế tác nhân du lịch theo các nguyên tắc và hướng dẫn này

Hãy hình dung bạn đang thiết kế một tác nhân du lịch. Sau đây là cách bạn có thể suy nghĩ về việc áp dụng các nguyên tắc và hướng dẫn thiết kế:

1. **Tính minh bạch** – Cho người dùng biết tác nhân du lịch được hỗ trợ bởi AI. Cung cấp một số hướng dẫn cơ bản để bắt đầu (ví dụ: lời chào “Xin chào” và các câu lệnh mẫu). Ghi rõ thông tin này trên trang sản phẩm. Hiển thị danh sách các câu lệnh người dùng đã gửi trước đây. Nêu rõ cách gửi phản hồi (chẳng hạn như nút thích và không thích, nút Gửi phản hồi, v.v.). Nêu rõ các giới hạn về cách sử dụng hoặc chủ đề của tác nhân.
2. **Quyền kiểm soát** – Đảm bảo người dùng biết rõ cách sửa đổi tác nhân sau khi tạo, chẳng hạn như chỉnh sửa Lời nhắc hệ thống. Cho phép người dùng chọn độ dài câu trả lời, văn phong và những điều tác nhân không nên đề cập. Cho phép người dùng xem và xóa mọi tệp hoặc dữ liệu, câu lệnh và cuộc trò chuyện trước đây có liên quan.
3. **Tính nhất quán** – Đảm bảo các biểu tượng Chia sẻ câu lệnh, thêm tệp hoặc ảnh, và gắn thẻ ai đó hoặc nội dung nào đó là tiêu chuẩn và dễ nhận biết. Dùng biểu tượng kẹp giấy để biểu thị việc tải tệp lên/để chia sẻ với tác nhân, và biểu tượng hình ảnh để biểu thị việc tải đồ họa lên.

## Mã mẫu

Sử dụng cùng thông tin đăng nhập CLI, dự án Foundry và triển khai mô hình như trong Bài học 01 và 02. Nếu xảy ra lỗi thông tin xác thực, hãy kiểm tra [vai trò đối với tenant, đăng ký và dự án](../00-course-setup/README.md#verify-your-setup) trước khi chuyển đổi tài khoản.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Bạn còn câu hỏi nào về các mẫu thiết kế tác nhân AI không?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về tác nhân AI.

## Tài nguyên bổ sung

- <a href="https://openai.com" target="_blank">Các phương pháp quản trị hệ thống AI tác nhân | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Dự án Bộ công cụ HAX - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Hộp công cụ AI có trách nhiệm</a>

## Bài học trước

[Khám phá các khung tác nhân](../02-explore-agentic-frameworks/README.md)

## Bài học tiếp theo

[Mẫu thiết kế sử dụng công cụ](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->