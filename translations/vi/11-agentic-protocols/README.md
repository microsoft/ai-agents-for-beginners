# Sử dụng các giao thức tác tử (MCP, A2A và NLWeb)

[![Các giao thức tác tử](../../../translated_images/vi/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Nhấp vào hình ảnh phía trên để xem video bài học này)_

Khi việc sử dụng các tác tử AI ngày càng tăng, nhu cầu về các giao thức bảo đảm tính tiêu chuẩn hóa, bảo mật và hỗ trợ đổi mới mở cũng tăng theo. Trong bài học này, chúng ta sẽ tìm hiểu 3 giao thức nhằm đáp ứng nhu cầu đó: Giao thức Ngữ cảnh Mô hình (MCP), Tác tử với Tác tử (A2A) và Web Ngôn ngữ Tự nhiên (NLWeb).

## Giới thiệu

Trong bài học này, chúng ta sẽ tìm hiểu:

• Cách **MCP** cho phép các tác tử AI truy cập vào công cụ và dữ liệu bên ngoài để hoàn thành tác vụ của người dùng.

• Cách **A2A** cho phép các tác tử AI khác nhau giao tiếp và cộng tác với nhau.

• Cách **NLWeb** đưa giao diện ngôn ngữ tự nhiên lên mọi trang web, giúp các tác tử AI khám phá và tương tác với nội dung.

## Mục tiêu học tập

• **Xác định** mục đích cốt lõi và lợi ích của MCP, A2A và NLWeb trong bối cảnh các tác tử AI.

• **Giải thích** cách mỗi giao thức hỗ trợ giao tiếp và tương tác giữa LLM, công cụ và các tác tử khác.

• **Nhận biết** vai trò riêng biệt của từng giao thức trong việc xây dựng các hệ thống tác tử phức tạp.

## Giao thức Ngữ cảnh Mô hình

Giao thức **Ngữ cảnh Mô hình (MCP)** là một tiêu chuẩn mở cung cấp cách thức tiêu chuẩn hóa để các ứng dụng cung cấp ngữ cảnh và công cụ cho LLM. Nhờ đó, nó đóng vai trò như một "bộ chuyển đổi phổ dụng" cho nhiều nguồn dữ liệu và công cụ, giúp các tác tử AI kết nối theo một cách nhất quán.

Hãy cùng tìm hiểu các thành phần của MCP, lợi ích so với việc sử dụng API trực tiếp và ví dụ về cách các tác tử AI có thể sử dụng máy chủ MCP.

### Các thành phần cốt lõi của MCP

MCP hoạt động theo **kiến trúc máy khách-máy chủ** với các thành phần cốt lõi sau:

• **Máy chủ** là các ứng dụng LLM (ví dụ như trình soạn thảo mã như VSCode) khởi tạo kết nối với Máy chủ MCP.

• **Máy khách** là các thành phần bên trong ứng dụng máy chủ, duy trì các kết nối một-một với máy chủ.

• **Máy chủ** là các chương trình gọn nhẹ cung cấp những chức năng cụ thể.

Giao thức bao gồm ba nguyên thủy cốt lõi, tức là các chức năng của Máy chủ MCP:

• **Công cụ**: Đây là các hành động hoặc hàm riêng biệt mà tác tử AI có thể gọi để thực hiện một tác vụ. Ví dụ: dịch vụ thời tiết có thể cung cấp công cụ "get weather", hoặc máy chủ thương mại điện tử có thể cung cấp công cụ "purchase product". Máy chủ MCP công bố tên, mô tả và đầu vào của từng công cụ/cùng lược đồ đầu ra trong danh sách chức năng của chúng.

• **Tài nguyên**: Đây là các mục dữ liệu hoặc tài liệu chỉ đọc mà máy chủ MCP có thể cung cấp và máy khách có thể truy xuất khi cần. Ví dụ gồm nội dung tệp, bản ghi cơ sở dữ liệu hoặc tệp nhật ký. Tài nguyên có thể là văn bản (chẳng hạn như mã hoặc JSON) hoặc dữ liệu nhị phân (chẳng hạn như hình ảnh hoặc PDF).

• **Lời nhắc**: Đây là các mẫu được xác định trước, cung cấp lời nhắc gợi ý và hỗ trợ quy trình làm việc phức tạp hơn.

### Lợi ích của MCP

MCP mang lại những lợi ích đáng kể cho các tác tử AI:

• **Khám phá công cụ linh hoạt**: Tác tử có thể nhận linh hoạt danh sách các công cụ hiện có từ máy chủ, kèm theo mô tả chức năng của chúng. Điều này khác với API truyền thống, thường yêu cầu mã tích hợp cố định, nghĩa là mọi thay đổi API đều cần cập nhật mã. MCP áp dụng cách tiếp cận "tích hợp một lần", giúp tăng khả năng thích ứng.

• **Khả năng tương tác giữa các LLM**: MCP hoạt động với nhiều LLM khác nhau, cho phép linh hoạt chuyển đổi mô hình cốt lõi để đánh giá và tìm ra mô hình có hiệu suất tốt hơn.

• **Bảo mật được tiêu chuẩn hóa**: MCP có phương thức xác thực tiêu chuẩn, giúp mở rộng quy mô dễ dàng hơn khi bổ sung quyền truy cập vào các máy chủ MCP khác. Cách này đơn giản hơn việc quản lý các khóa và loại xác thực khác nhau cho nhiều API truyền thống.

### Ví dụ về MCP

![Sơ đồ MCP](../../../translated_images/vi/mcp-diagram.e4ca1cbd551444a1.webp)

Hãy tưởng tượng người dùng muốn đặt vé máy bay bằng trợ lý AI được hỗ trợ bởi MCP.

1. **Kết nối**: Trợ lý AI (máy khách MCP) kết nối với máy chủ MCP do một hãng hàng không cung cấp.

2. **Khám phá công cụ**: Máy khách hỏi máy chủ MCP của hãng hàng không: "Bạn có những công cụ nào?" Máy chủ trả lời bằng các công cụ như "search flights" và "book flights".

3. **Gọi công cụ**: Sau đó, bạn yêu cầu trợ lý AI: "Vui lòng tìm chuyến bay từ Portland đến Honolulu." Trợ lý AI sử dụng LLM để xác định cần gọi công cụ "search flights" và truyền các tham số liên quan (điểm đi, điểm đến) đến máy chủ MCP.

4. **Thực thi và phản hồi**: Máy chủ MCP, hoạt động như một lớp bao bọc, thực hiện lệnh gọi thực tế đến API đặt vé nội bộ của hãng hàng không. Sau đó, máy chủ nhận thông tin chuyến bay (ví dụ: dữ liệu JSON) và gửi lại cho trợ lý AI.

5. **Tương tác tiếp theo**: Trợ lý AI trình bày các lựa chọn chuyến bay. Sau khi bạn chọn chuyến bay, trợ lý có thể gọi công cụ "book flight" trên cùng máy chủ MCP để hoàn tất việc đặt vé.

## Giao thức Tác tử với Tác tử (A2A)

Trong khi MCP tập trung vào việc kết nối LLM với công cụ, thì giao thức **Tác tử với Tác tử (A2A) này** tiến thêm một bước bằng cách cho phép các tác tử AI khác nhau giao tiếp và cộng tác. A2A kết nối các tác tử AI giữa nhiều tổ chức, môi trường và nền tảng công nghệ khác nhau để hoàn thành một nhiệm vụ chung.

Chúng ta sẽ tìm hiểu các thành phần và lợi ích của A2A, cùng với ví dụ về cách áp dụng giao thức này trong ứng dụng du lịch của chúng ta.

Sổ tay [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) chuyển tiếp thông điệp giữa các tác tử trong cùng một tiến trình Python. Sổ tay sử dụng [cấu hình khóa học tiêu chuẩn](../00-course-setup/README.md), chứ không phải máy khách hay máy chủ A2A.

Để kết nối với một tác tử A2A từ xa, hãy cài đặt các [yêu cầu tùy chọn cho A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) trong cùng môi trường. Từ thư mục gốc của kho lưu trữ, chạy `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`Thao tác này cài đặt bản xem trước của Microsoft `agent-framework-a2a` bộ điều hợp và thư viện giao thức tương thích. Xem `a2a-sdk` để biết ví dụ về máy khách. [Kết nối với tác tử A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) để xem ví dụ về máy khách.

### Các thành phần cốt lõi của A2A

A2A tập trung vào việc hỗ trợ giao tiếp giữa các tác tử và giúp chúng phối hợp hoàn thành một tác vụ phụ của người dùng. Mỗi thành phần của giao thức đều góp phần vào việc này:

#### Thẻ tác tử

Tương tự như cách máy chủ MCP chia sẻ danh sách công cụ, Thẻ tác tử có các thông tin sau:
- Tên của tác tử.
- Mô tả **các tác vụ tổng quát** mà tác tử thực hiện.
- Danh sách **các kỹ năng cụ thể** kèm mô tả để giúp các tác tử khác (hoặc thậm chí người dùng) hiểu khi nào và vì sao họ muốn gọi tác tử đó.
- URL điểm cuối **hiện tại** của tác tử
- Phiên bản **và** các chức năng **của tác tử, chẳng hạn như phản hồi dạng luồng và thông báo đẩy.** của tác tử.

#### Bộ thực thi tác tử

Bộ thực thi tác tử chịu trách nhiệm **chuyển ngữ cảnh cuộc trò chuyện của người dùng đến tác tử từ xa**, Tác tử từ xa cần thông tin này để hiểu tác vụ cần hoàn thành. Trong máy chủ A2A, một tác tử sử dụng Mô hình Ngôn ngữ Lớn của riêng nó (LLM) để phân tích yêu cầu đến và thực hiện tác vụ bằng các công cụ nội bộ của nó.

#### Hiện vật

Khi tác tử từ xa hoàn thành tác vụ được yêu cầu, sản phẩm công việc của tác tử sẽ được tạo thành một hiện vật. Hiện vật **chứa kết quả công việc của tác tử**, một **mô tả về những gì đã hoàn thành**, và **ngữ cảnh văn bản** được gửi qua giao thức. Sau khi hiện vật được gửi, kết nối với tác tử từ xa sẽ đóng cho đến khi cần dùng lại.

#### Hàng đợi sự kiện

Thành phần này được dùng để **xử lý cập nhật và chuyển tiếp thông điệp**. Thành phần này đặc biệt quan trọng trong môi trường sản xuất đối với các hệ thống tác tử, nhằm ngăn kết nối giữa các tác tử bị đóng trước khi tác vụ hoàn tất, nhất là khi thời gian hoàn thành tác vụ có thể kéo dài.

### Lợi ích của A2A

• **Tăng cường cộng tác**: Giao thức cho phép các tác tử từ nhiều nhà cung cấp và nền tảng khác nhau tương tác, chia sẻ ngữ cảnh và phối hợp làm việc, hỗ trợ tự động hóa liền mạch giữa những hệ thống vốn không kết nối với nhau.

• **Linh hoạt lựa chọn mô hình**: Mỗi tác tử A2A có thể tự quyết định sử dụng LLM nào để xử lý yêu cầu, nhờ đó có thể tối ưu hóa hoặc tinh chỉnh mô hình cho từng tác tử; khác với việc chỉ kết nối một LLM trong một số tình huống MCP.

• **Xác thực tích hợp**: Xác thực được tích hợp trực tiếp vào giao thức A2A, cung cấp một khung bảo mật vững chắc cho hoạt động tương tác giữa các tác tử.

### Ví dụ về A2A

![Sơ đồ A2A](../../../translated_images/vi/A2A-Diagram.8666928d648acc26.webp)

Hãy mở rộng tình huống đặt chuyến đi của chúng ta, nhưng lần này sử dụng A2A.

1. **Yêu cầu của người dùng gửi đến nhiều tác tử**: Người dùng tương tác với một máy khách A2A "Travel Agent"/có thể bằng cách nói: "Vui lòng đặt trọn chuyến đi đến Honolulu cho tuần tới, bao gồm chuyến bay, khách sạn và xe thuê."

2. **Điều phối bởi Travel Agent**: Travel Agent tiếp nhận yêu cầu phức tạp này. Tác tử sử dụng LLM để suy luận về tác vụ và xác định cần tương tác với các tác tử chuyên biệt khác.

3. **Giao tiếp giữa các tác tử**: Sau đó, Travel Agent sử dụng giao thức A2A để kết nối với các tác tử cấp dưới, chẳng hạn như "Airline Agent", "Hotel Agent" và "Car Rental Agent" do các công ty khác nhau tạo ra.

4. **Thực thi tác vụ được ủy quyền**: Travel Agent gửi các tác vụ cụ thể đến những tác tử chuyên biệt này (ví dụ: "Tìm chuyến bay đến Honolulu", "Đặt khách sạn", "Thuê xe"). Mỗi tác tử chuyên biệt này, chạy LLM riêng và sử dụng các công cụ của riêng mình (có thể chính là các máy chủ MCP), sẽ thực hiện phần việc cụ thể của mình trong quy trình đặt chuyến đi.

5. **Tổng hợp phản hồi**: Khi tất cả tác tử cấp dưới hoàn thành tác vụ, Travel Agent tổng hợp kết quả (thông tin chuyến bay, xác nhận khách sạn, đặt thuê xe) và gửi lại cho người dùng phản hồi toàn diện theo dạng trò chuyện.

## Web Ngôn ngữ Tự nhiên (NLWeb)

Từ lâu, các trang web đã là phương thức chủ yếu để người dùng truy cập thông tin và dữ liệu trên internet.

Hãy cùng tìm hiểu các thành phần và lợi ích của NLWeb, cũng như ví dụ về cách NLWeb hoạt động thông qua ứng dụng du lịch của chúng ta.

### Các thành phần của NLWeb

- **Ứng dụng NLWeb (Mã dịch vụ cốt lõi)**: Hệ thống xử lý các câu hỏi bằng ngôn ngữ tự nhiên. Hệ thống kết nối các phần khác nhau của nền tảng để tạo câu trả lời. Bạn có thể hình dung đây là **động cơ cung cấp các tính năng ngôn ngữ tự nhiên** cho một trang web.

- **Giao thức NLWeb**: Đây là **bộ quy tắc cơ bản cho tương tác bằng ngôn ngữ tự nhiên** với một trang web. Giao thức trả về phản hồi ở định dạng JSON (thường sử dụng Schema.org). Mục đích của giao thức là tạo nền tảng đơn giản cho “Web AI”, tương tự như cách HTML giúp chia sẻ tài liệu trực tuyến.

- **Máy chủ MCP (Điểm cuối Model Context Protocol)**: Mỗi cấu hình NLWeb cũng hoạt động như một **máy chủ MCP**. Điều này có nghĩa là NLWeb có thể **chia sẻ công cụ (chẳng hạn như phương thức “ask”) và dữ liệu** với các hệ thống AI khác. Trên thực tế, điều này giúp các tác tử AI sử dụng được nội dung và chức năng của trang web, cho phép trang web trở thành một phần của “hệ sinh thái tác tử” rộng lớn hơn.

- **Mô hình nhúng**: Các mô hình này được dùng để **chuyển nội dung trang web thành các biểu diễn số gọi là vectơ** (các phần nhúng). Những vectơ này nắm bắt ý nghĩa theo cách mà máy tính có thể so sánh và tìm kiếm. Chúng được lưu trong một cơ sở dữ liệu đặc biệt, và người dùng có thể chọn mô hình nhúng muốn sử dụng.

- **Cơ sở dữ liệu vectơ (Cơ chế truy xuất)**: Cơ sở dữ liệu này **lưu trữ các phần nhúng của nội dung trang web**. Khi có người đặt câu hỏi, NLWeb kiểm tra cơ sở dữ liệu vectơ để nhanh chóng tìm thông tin phù hợp nhất. Hệ thống đưa ra danh sách các câu trả lời khả dĩ theo thứ tự mức độ tương đồng. NLWeb hoạt động với nhiều hệ thống lưu trữ vectơ như Qdrant, Snowflake, Milvus, Azure AI Search và Elasticsearch.

### NLWeb qua ví dụ

![NLWeb](../../../translated_images/vi/nlweb-diagram.c1e2390b310e5fe4.webp)

Hãy xem lại trang web đặt chuyến đi của chúng ta, nhưng lần này trang web được hỗ trợ bởi NLWeb.

1. **Nạp dữ liệu**: Các danh mục sản phẩm hiện có của trang web du lịch (ví dụ: danh sách chuyến bay, mô tả khách sạn, gói tour) được định dạng bằng Schema.org hoặc tải qua nguồn cấp dữ liệu RSS. Các công cụ của NLWeb nạp dữ liệu có cấu trúc này, tạo các phần nhúng và lưu trữ chúng trong cơ sở dữ liệu vectơ cục bộ hoặc từ xa.

2. **Truy vấn bằng ngôn ngữ tự nhiên (Con người)**: Người dùng truy cập trang web và thay vì điều hướng qua các menu, họ nhập vào giao diện trò chuyện: "Tìm cho tôi một khách sạn phù hợp với gia đình ở Honolulu có hồ bơi cho tuần tới."

3. **NLWeb xử lý**: Ứng dụng NLWeb nhận truy vấn này. Ứng dụng gửi truy vấn đến LLM để diễn giải, đồng thời tìm kiếm trong cơ sở dữ liệu vectơ các danh sách khách sạn liên quan.

4. **Kết quả chính xác**: LLM giúp diễn giải kết quả tìm kiếm từ cơ sở dữ liệu, xác định các lựa chọn phù hợp nhất dựa trên tiêu chí "phù hợp với gia đình", "hồ bơi" và "Honolulu", sau đó tạo câu trả lời bằng ngôn ngữ tự nhiên. Điều quan trọng là phản hồi đề cập đến khách sạn thực tế trong danh mục của trang web, tránh đưa ra thông tin bịa đặt.

5. **Tương tác với tác tử AI**: Vì NLWeb hoạt động như một máy chủ MCP, một tác tử du lịch AI bên ngoài cũng có thể kết nối với phiên bản NLWeb của trang web này. Sau đó, tác tử AI có thể sử dụng `ask` phương thức MCP để truy vấn trực tiếp trang web: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Phiên bản NLWeb sẽ xử lý yêu cầu này bằng cách sử dụng cơ sở dữ liệu thông tin nhà hàng (nếu đã được tải), rồi trả về phản hồi JSON có cấu trúc.

### Bạn còn câu hỏi nào về MCP/A2A/NLWeb không?

Hãy tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ hỗ trợ và nhận giải đáp cho các câu hỏi về tác tử AI.

## Tài nguyên

- [MCP dành cho người mới bắt đầu](https://aka.ms/mcp-for-beginners)  
- [Công cụ MCP của Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Chuyển sang MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Kho lưu trữ NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Bài học trước

[Tác nhân AI trong môi trường thực tế](../10-ai-agents-production/README.md)

## Bài học tiếp theo

[Kỹ thuật ngữ cảnh cho tác nhân AI](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->