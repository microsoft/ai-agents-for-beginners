[![Cách thiết kế các tác tử AI tốt](../../../translated_images/vi/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Nhấp vào hình ảnh phía trên để xem video về bài học này)_
# Các nguyên tắc thiết kế tác tử AI

## Giới thiệu

Có nhiều cách để nghĩ về việc xây dựng các hệ thống tác tử AI. Vì tính mơ hồ là một đặc điểm chứ không phải lỗi trong thiết kế AI tạo sinh, đôi khi các kỹ sư khó xác định nên bắt đầu từ đâu. Chúng tôi đã tạo ra một tập hợp các nguyên tắc thiết kế UX lấy con người làm trung tâm, giúp nhà phát triển xây dựng các hệ thống tác tử lấy khách hàng làm trung tâm để đáp ứng nhu cầu kinh doanh. Những nguyên tắc thiết kế này không phải là một kiến trúc mang tính quy định mà là điểm khởi đầu cho các nhóm đang xác định và xây dựng trải nghiệm tác tử.

Nhìn chung, các tác tử nên:

- Mở rộng và nâng cao năng lực của con người (động não, giải quyết vấn đề, tự động hóa, v.v.)
- Bù đắp những thiếu hụt kiến thức (giúp tôi nhanh chóng nắm bắt các lĩnh vực kiến thức, dịch thuật, v.v.)
- Tạo điều kiện và hỗ trợ cộng tác theo cách mà mỗi cá nhân chúng ta muốn làm việc với người khác
- Giúp chúng ta trở thành phiên bản tốt hơn của chính mình (ví dụ: huấn luyện viên cuộc sống/người quản lý nhiệm vụ, giúp chúng ta học cách điều hòa cảm xúc và rèn luyện chánh niệm, xây dựng khả năng phục hồi, v.v.)

## Bài học này sẽ đề cập đến

- Các nguyên tắc thiết kế tác tử là gì
- Một số hướng dẫn cần tuân theo khi triển khai các nguyên tắc thiết kế này
- Một số ví dụ về việc sử dụng các nguyên tắc thiết kế

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

1. Giải thích các nguyên tắc thiết kế tác tử là gì
2. Giải thích các hướng dẫn sử dụng nguyên tắc thiết kế tác tử
3. Hiểu cách xây dựng tác tử bằng cách sử dụng các nguyên tắc thiết kế tác tử

## Các nguyên tắc thiết kế tác tử

![Các nguyên tắc thiết kế tác tử](../../../translated_images/vi/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Tác tử (Không gian)

Đây là môi trường nơi tác tử hoạt động. Những nguyên tắc này định hướng cách chúng ta thiết kế tác tử để tương tác trong thế giới vật lý và kỹ thuật số.

- **Kết nối, không tách rời** – giúp kết nối mọi người với nhau, với các sự kiện và kiến thức có thể hành động để tạo điều kiện cho sự cộng tác và kết nối.
- Tác tử giúp kết nối các sự kiện, kiến thức và con người.
- Tác tử đưa mọi người xích lại gần nhau hơn. Chúng không được thiết kế để thay thế hay xem thường con người.
- **Dễ dàng truy cập nhưng đôi khi vô hình** – tác tử phần lớn hoạt động ở chế độ nền và chỉ nhắc chúng ta khi điều đó phù hợp và cần thiết.
  - Người dùng được ủy quyền có thể dễ dàng tìm thấy và truy cập tác tử trên mọi thiết bị hoặc nền tảng.
  - Tác tử hỗ trợ đầu vào và đầu ra đa phương thức (âm thanh, giọng nói, văn bản, v.v.).
  - Tác tử có thể chuyển đổi liền mạch giữa tiền cảnh và nền; giữa chủ động và phản hồi, tùy theo khả năng nhận biết nhu cầu của người dùng.
  - Tác tử có thể hoạt động ở dạng vô hình, nhưng đường dẫn quy trình nền và sự cộng tác với các Tác tử khác vẫn minh bạch và có thể được người dùng kiểm soát.

### Tác tử (Thời gian)

Đây là cách tác tử hoạt động theo thời gian. Những nguyên tắc này định hướng cách chúng ta thiết kế tác tử tương tác với quá khứ, hiện tại và tương lai.

- **Quá khứ**: Suy ngẫm về lịch sử bao gồm cả trạng thái và ngữ cảnh.
  - Tác tử cung cấp kết quả phù hợp hơn dựa trên việc phân tích dữ liệu lịch sử phong phú hơn, không chỉ giới hạn ở sự kiện, con người hoặc trạng thái.
  - Tác tử tạo kết nối từ các sự kiện trong quá khứ và chủ động suy ngẫm về ký ức để tương tác với các tình huống hiện tại.
- **Hiện tại**: Đưa ra lời nhắc thay vì chỉ gửi thông báo.
  - Tác tử áp dụng cách tiếp cận toàn diện khi tương tác với mọi người. Khi một sự kiện xảy ra, Tác tử không chỉ dừng lại ở thông báo tĩnh hay những hình thức trang trọng khác. Tác tử có thể đơn giản hóa quy trình hoặc tự động tạo tín hiệu để hướng sự chú ý của người dùng vào đúng thời điểm.
  - Tác tử cung cấp thông tin dựa trên môi trường ngữ cảnh, những thay đổi về xã hội và văn hóa, đồng thời phù hợp với ý định của người dùng.
  - Tương tác với tác tử có thể diễn ra từ từ, phát triển/tăng độ phức tạp để trao quyền cho người dùng về lâu dài.
- **Tương lai**: Thích ứng và phát triển.
  - Tác tử thích ứng với nhiều thiết bị, nền tảng và phương thức khác nhau.
  - Tác tử thích ứng với hành vi và nhu cầu về khả năng truy cập của người dùng, đồng thời có thể được tùy chỉnh tự do.
  - Tác tử được định hình và phát triển thông qua tương tác liên tục với người dùng.

### Tác tử (Cốt lõi)

Đây là những yếu tố chính trong cốt lõi thiết kế của tác tử.

- **Chấp nhận sự không chắc chắn nhưng xây dựng niềm tin**.
  - Tác tử được kỳ vọng sẽ có một mức độ không chắc chắn nhất định. Sự không chắc chắn là yếu tố then chốt trong thiết kế tác tử.
  - Niềm tin và tính minh bạch là những nền tảng cơ bản trong thiết kế tác tử.
  - Con người kiểm soát thời điểm bật/tắt Tác tử và trạng thái của Tác tử luôn hiển thị rõ ràng.

## Hướng dẫn triển khai các nguyên tắc này

Khi áp dụng các nguyên tắc thiết kế trên, hãy làm theo những hướng dẫn sau:

1. **Tính minh bạch**: Thông báo cho người dùng biết có AI tham gia, cách AI hoạt động (bao gồm các hành động trước đây) và cách gửi phản hồi cũng như sửa đổi hệ thống.
2. **Quyền kiểm soát**: Cho phép người dùng tùy chỉnh, thiết lập tùy chọn và cá nhân hóa, đồng thời kiểm soát hệ thống và các thuộc tính của hệ thống (bao gồm khả năng quên).
3. **Tính nhất quán**: Hướng đến trải nghiệm đa phương thức nhất quán trên các thiết bị và điểm cuối. Sử dụng các thành phần UI/UX quen thuộc khi có thể (ví dụ: biểu tượng micrô cho tương tác bằng giọng nói) và giảm tải nhận thức cho khách hàng nhiều nhất có thể (ví dụ: hướng đến câu trả lời ngắn gọn, phương tiện trực quan và nội dung ‘Tìm hiểu thêm’).

## Cách thiết kế một tác tử du lịch bằng các nguyên tắc và hướng dẫn này

Hãy tưởng tượng bạn đang thiết kế một tác tử du lịch; sau đây là cách bạn có thể nghĩ về việc áp dụng các Nguyên tắc và Hướng dẫn thiết kế:

1. **Tính minh bạch** – Cho người dùng biết tác tử du lịch là một Tác tử có AI hỗ trợ. Cung cấp một số hướng dẫn cơ bản để bắt đầu (ví dụ: lời chào “Xin chào”, các câu lệnh mẫu). Ghi rõ thông tin này trên trang sản phẩm. Hiển thị danh sách các câu lệnh mà người dùng đã yêu cầu trước đây. Nêu rõ cách gửi phản hồi (nhấn thích và không thích, nút Gửi phản hồi, v.v.). Nêu rõ liệu Tác tử có giới hạn về cách sử dụng hoặc chủ đề hay không.
2. **Quyền kiểm soát** – Đảm bảo người dùng hiểu rõ cách sửa đổi Tác tử sau khi tạo, chẳng hạn như bằng System Prompt. Cho phép người dùng chọn mức độ dài dòng, phong cách viết và mọi điều cần tránh khi Tác tử trò chuyện. Cho phép người dùng xem và xóa mọi tệp hoặc dữ liệu, câu lệnh và cuộc trò chuyện trước đây có liên quan.
3. **Tính nhất quán** – Đảm bảo các biểu tượng Chia sẻ câu lệnh, thêm tệp hoặc ảnh, và gắn thẻ ai đó hoặc thứ gì đó là tiêu chuẩn và dễ nhận biết. Dùng biểu tượng kẹp giấy để biểu thị việc tải lên/chia sẻ tệp với Tác tử, và biểu tượng hình ảnh để biểu thị việc tải lên đồ họa.

## Mã mẫu

Sử dụng cùng thông tin đăng nhập CLI, dự án Foundry và triển khai mô hình như trong Bài học 01 và 02. Nếu xảy ra lỗi thông tin xác thực, hãy kiểm tra [vai trò đối tượng thuê, gói đăng ký và dự án](../00-course-setup/README.md#verify-your-setup) trước khi thay đổi tài khoản.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Bạn còn câu hỏi nào về các mẫu thiết kế tác tử AI không?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và nhận câu trả lời cho các câu hỏi về Tác tử AI.

## Tài nguyên bổ sung

- <a href="https://openai.com" target="_blank">Các phương pháp quản trị hệ thống AI tác tử | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Dự án Bộ công cụ HAX - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Bộ công cụ AI có trách nhiệm</a>

## Bài học trước

[Khám phá các khung tác tử](../02-explore-agentic-frameworks/README.md)

## Bài học tiếp theo

[Mẫu thiết kế sử dụng công cụ](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->