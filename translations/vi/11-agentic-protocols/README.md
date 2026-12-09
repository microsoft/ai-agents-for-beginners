# Sử dụng các giao thức tác tử (MCP, A2A và NLWeb)

[![Các giao thức tác tử](../../../translated_images/vi/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

Khi việc sử dụng các tác tử AI ngày càng tăng, nhu cầu về các giao thức đảm bảo tính chuẩn hóa, bảo mật và hỗ trợ đổi mới mở cũng tăng theo. Trong bài học này, chúng ta sẽ tìm hiểu 3 giao thức nhằm đáp ứng nhu cầu đó - Model Context Protocol (MCP), Agent to Agent (A2A) và Natural Language Web (NLWeb).

## Giới thiệu

Trong bài học này, chúng ta sẽ tìm hiểu:

• Cách **MCP** cho phép các tác tử AI truy cập công cụ và dữ liệu bên ngoài để hoàn thành tác vụ của người dùng.

•  Cách **A2A** cho phép các tác tử AI khác nhau giao tiếp và cộng tác với nhau.

• Cách **NLWeb** đưa giao diện ngôn ngữ tự nhiên lên mọi trang web, cho phép các tác tử AI khám phá và tương tác với nội dung.

## Mục tiêu học tập

• **Xác định** mục đích cốt lõi và lợi ích của MCP, A2A và NLWeb trong bối cảnh các tác tử AI.

• **Giải thích** cách mỗi giao thức hỗ trợ việc giao tiếp và tương tác giữa các LLM, công cụ và tác tử khác.

• **Nhận biết** vai trò riêng biệt của từng giao thức trong việc xây dựng các hệ thống tác tử phức tạp.

## Model Context Protocol

**Model Context Protocol (MCP)** là một tiêu chuẩn mở cung cấp cách thức chuẩn hóa để các ứng dụng cung cấp ngữ cảnh và công cụ cho LLM. Điều này tạo ra một “bộ chuyển đổi phổ quát” cho các nguồn dữ liệu và công cụ khác nhau mà các tác tử AI có thể kết nối theo một cách nhất quán.

Hãy cùng tìm hiểu các thành phần của MCP, lợi ích so với việc sử dụng API trực tiếp và một ví dụ về cách các tác tử AI có thể sử dụng máy chủ MCP.

### Các thành phần cốt lõi của MCP

MCP hoạt động theo **kiến trúc máy khách-máy chủ** và có các thành phần cốt lõi sau:

• **Máy chủ lưu trữ** là các ứng dụng LLM (ví dụ: trình soạn thảo mã như VSCode) khởi tạo kết nối với máy chủ MCP.

• **Máy khách** là các thành phần bên trong ứng dụng máy chủ lưu trữ, duy trì kết nối một-một với các máy chủ.

• **Máy chủ** là các chương trình gọn nhẹ cung cấp những khả năng cụ thể.

Giao thức này bao gồm ba nguyên thủy cốt lõi, chính là các khả năng của máy chủ MCP:

• **Công cụ**: Đây là các hành động hoặc hàm riêng biệt mà tác tử AI có thể gọi để thực hiện một hành động. Ví dụ: dịch vụ thời tiết có thể cung cấp công cụ “get weather” hoặc máy chủ thương mại điện tử có thể cung cấp công cụ “purchase product”. Máy chủ MCP công bố tên, mô tả và lược đồ đầu vào/đầu ra của từng công cụ trong danh sách khả năng của mình.

• **Tài nguyên**: Đây là các mục dữ liệu hoặc tài liệu chỉ đọc mà máy chủ MCP có thể cung cấp và máy khách có thể truy xuất theo yêu cầu. Ví dụ bao gồm nội dung tệp, bản ghi cơ sở dữ liệu hoặc tệp nhật ký. Tài nguyên có thể là văn bản (như mã hoặc JSON) hoặc dữ liệu nhị phân (như hình ảnh hoặc PDF).

• **Lời nhắc**: Đây là các mẫu được xác định trước, cung cấp những lời nhắc đề xuất, cho phép thực hiện các quy trình phức tạp hơn.

### Lợi ích của MCP

MCP mang lại những lợi ích đáng kể cho các tác tử AI:

• **Khám phá công cụ linh hoạt**: Các tác tử có thể nhận động danh sách các công cụ hiện có từ máy chủ cùng với mô tả về chức năng của chúng. Điều này khác với API truyền thống, vốn thường yêu cầu lập trình tích hợp cố định, nghĩa là mọi thay đổi API đều cần cập nhật mã. MCP cung cấp phương pháp “tích hợp một lần”, giúp tăng khả năng thích ứng.

• **Khả năng tương tác giữa các LLM**: MCP hoạt động với nhiều LLM khác nhau, cho phép linh hoạt chuyển đổi các mô hình cốt lõi để đánh giá và tìm ra hiệu suất tốt hơn.

• **Bảo mật được chuẩn hóa**: MCP có phương thức xác thực tiêu chuẩn, giúp cải thiện khả năng mở rộng khi bổ sung quyền truy cập vào các máy chủ MCP khác. Cách này đơn giản hơn việc quản lý nhiều khóa và kiểu xác thực khác nhau cho các API truyền thống.

### Ví dụ về MCP

![Sơ đồ MCP](../../../translated_images/vi/mcp-diagram.e4ca1cbd551444a1.webp)

Hãy tưởng tượng một người dùng muốn đặt vé máy bay bằng trợ lý AI chạy trên MCP.

1. **Kết nối**: Trợ lý AI (máy khách MCP) kết nối với máy chủ MCP do một hãng hàng không cung cấp.

2. **Khám phá công cụ**: Máy khách hỏi máy chủ MCP của hãng hàng không: “Bạn có những công cụ nào?” Máy chủ trả lời với các công cụ như “search flights” và “book flights”.

3. **Gọi công cụ**: Sau đó, bạn yêu cầu trợ lý AI: “Vui lòng tìm chuyến bay từ Portland đến Honolulu.” Trợ lý AI sử dụng LLM của mình để xác định cần gọi công cụ “search flights” và truyền các tham số liên quan (điểm đi, điểm đến) đến máy chủ MCP.

4. **Thực thi và phản hồi**: Máy chủ MCP, đóng vai trò là lớp bao bọc, thực hiện lệnh gọi thực tế đến API đặt vé nội bộ của hãng hàng không. Sau đó, máy chủ nhận thông tin chuyến bay (ví dụ: dữ liệu JSON) và gửi lại cho trợ lý AI.

5. **Tương tác tiếp theo**: Trợ lý AI trình bày các lựa chọn chuyến bay. Khi bạn chọn một chuyến, trợ lý có thể gọi công cụ “book flight” trên cùng máy chủ MCP để hoàn tất việc đặt vé.

## Giao thức Agent-to-Agent (A2A)

Trong khi MCP tập trung vào việc kết nối LLM với các công cụ, **giao thức Agent-to-Agent (A2A)** tiến thêm một bước bằng cách cho phép các tác tử AI khác nhau giao tiếp và cộng tác. A2A kết nối các tác tử AI giữa các tổ chức, môi trường và nền tảng công nghệ khác nhau để hoàn thành một tác vụ chung.

Chúng ta sẽ xem xét các thành phần và lợi ích của A2A, cùng với ví dụ về cách áp dụng giao thức này trong ứng dụng du lịch.

[Sổ tay travel-agent](./code_samples/11-a2a-agent-framework.ipynb) chuyển tiếp thông điệp giữa các tác tử trong một tiến trình Python. Sổ tay này sử dụng [thiết lập khóa học tiêu chuẩn](../00-course-setup/README.md), không phải máy khách hay máy chủ A2A.

Để thay vào đó kết nối với một tác tử A2A từ xa, hãy cài đặt [các yêu cầu A2A tùy chọn](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) trong cùng môi trường. Từ thư mục gốc của kho lưu trữ, chạy `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Thao tác này cài đặt bộ chuyển đổi xem trước `agent-framework-a2a` của Microsoft và thư viện giao thức tương thích `a2a-sdk`. Xem [Kết nối với tác tử A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) để biết ví dụ về máy khách.

### Các thành phần cốt lõi của A2A

A2A tập trung vào việc hỗ trợ giao tiếp giữa các tác tử và giúp chúng phối hợp để hoàn thành một tác vụ phụ của người dùng. Mỗi thành phần của giao thức đều góp phần vào việc này:

#### Thẻ tác tử

Tương tự như cách máy chủ MCP chia sẻ danh sách công cụ, Thẻ tác tử có:
- Tên của tác tử .
- **Mô tả các tác vụ tổng quát** mà tác tử thực hiện.
- **Danh sách các kỹ năng cụ thể** cùng mô tả để giúp các tác tử khác (hoặc cả người dùng) hiểu khi nào và vì sao họ muốn gọi tác tử đó.
- **URL điểm cuối hiện tại** của tác tử
- **Phiên bản** và **khả năng** của tác tử, chẳng hạn như phản hồi dạng luồng và thông báo đẩy.

#### Bộ thực thi tác tử

Bộ thực thi tác tử chịu trách nhiệm **chuyển ngữ cảnh cuộc trò chuyện của người dùng đến tác tử từ xa**; tác tử từ xa cần ngữ cảnh này để hiểu nhiệm vụ cần hoàn thành. Trong máy chủ A2A, tác tử sử dụng Mô hình Ngôn ngữ Lớn (LLM) của riêng mình để phân tích các yêu cầu đến và thực hiện tác vụ bằng các công cụ nội bộ của nó.

#### Tạo phẩm

Sau khi tác tử từ xa hoàn thành tác vụ được yêu cầu, sản phẩm công việc của tác tử được tạo thành một tạo phẩm. Tạo phẩm **chứa kết quả công việc của tác tử**, **mô tả những gì đã hoàn thành** và **ngữ cảnh văn bản** được gửi qua giao thức. Sau khi tạo phẩm được gửi đi, kết nối với tác tử từ xa sẽ đóng cho đến khi cần dùng lại.

#### Hàng đợi sự kiện

Thành phần này được dùng để **xử lý các cập nhật và chuyển tiếp thông điệp**. Thành phần này đặc biệt quan trọng trong môi trường sản xuất, giúp các hệ thống tác tử ngăn kết nối giữa các tác tử bị đóng trước khi tác vụ hoàn thành, nhất là khi thời gian hoàn thành tác vụ có thể kéo dài.

### Lợi ích của A2A

• **Tăng cường cộng tác**: Cho phép các tác tử từ những nhà cung cấp và nền tảng khác nhau tương tác, chia sẻ ngữ cảnh và phối hợp làm việc, hỗ trợ tự động hóa liền mạch giữa các hệ thống vốn không kết nối với nhau.

• **Linh hoạt trong lựa chọn mô hình**: Mỗi tác tử A2A có thể quyết định LLM nào sẽ xử lý các yêu cầu của mình, cho phép tối ưu hóa hoặc tinh chỉnh mô hình cho từng tác tử, khác với việc chỉ kết nối một LLM trong một số tình huống MCP.

• **Xác thực tích hợp sẵn**: Xác thực được tích hợp trực tiếp vào giao thức A2A, cung cấp một khuôn khổ bảo mật vững chắc cho các tương tác giữa tác tử.

### Ví dụ về A2A

![Sơ đồ A2A](../../../translated_images/vi/A2A-Diagram.8666928d648acc26.webp)

Hãy mở rộng tình huống đặt chuyến du lịch của chúng ta, nhưng lần này sử dụng A2A.

1. **Yêu cầu của người dùng gửi đến hệ thống đa tác tử**: Người dùng tương tác với một máy khách/tác tử A2A “Travel Agent”, chẳng hạn bằng cách nói: “Vui lòng đặt trọn chuyến đi đến Honolulu vào tuần tới, bao gồm vé máy bay, khách sạn và xe thuê”.

2. **Travel Agent điều phối**: Travel Agent nhận yêu cầu phức tạp này. Tác tử sử dụng LLM để suy luận về tác vụ và xác định cần tương tác với các tác tử chuyên biệt khác.

3. **Giao tiếp giữa các tác tử**: Sau đó, Travel Agent sử dụng giao thức A2A để kết nối với các tác tử phụ trợ, chẳng hạn như “Airline Agent”, “Hotel Agent” và “Car Rental Agent” do các công ty khác nhau tạo ra.

4. **Thực thi tác vụ được ủy quyền**: Travel Agent gửi các tác vụ cụ thể đến những tác tử chuyên biệt này (ví dụ: “Tìm chuyến bay đến Honolulu”, “Đặt khách sạn”, “Thuê xe”). Mỗi tác tử chuyên biệt này, chạy LLM riêng và sử dụng các công cụ riêng (có thể chính là các máy chủ MCP), sẽ thực hiện phần việc cụ thể của mình trong quá trình đặt chuyến đi.

5. **Phản hồi tổng hợp**: Sau khi tất cả tác tử phụ trợ hoàn thành nhiệm vụ, Travel Agent tổng hợp kết quả (chi tiết chuyến bay, xác nhận khách sạn, đặt xe thuê) rồi gửi lại cho người dùng một phản hồi toàn diện theo dạng hội thoại.

## Natural Language Web (NLWeb)

Từ lâu, các trang web đã là phương thức chủ yếu để người dùng truy cập thông tin và dữ liệu trên internet.

Hãy cùng tìm hiểu các thành phần và lợi ích của NLWeb, cũng như xem ví dụ về cách NLWeb hoạt động thông qua ứng dụng du lịch của chúng ta.

### Các thành phần của NLWeb

- **Ứng dụng NLWeb (mã dịch vụ cốt lõi)**: Hệ thống xử lý các câu hỏi bằng ngôn ngữ tự nhiên. Hệ thống kết nối các phần khác nhau của nền tảng để tạo phản hồi. Bạn có thể hình dung đây là **động cơ vận hành các tính năng ngôn ngữ tự nhiên** của một trang web.

- **Giao thức NLWeb**: Đây là **bộ quy tắc cơ bản để tương tác bằng ngôn ngữ tự nhiên** với một trang web. Giao thức trả về phản hồi ở định dạng JSON (thường sử dụng Schema.org). Mục đích của giao thức là tạo nền tảng đơn giản cho “Web AI”, tương tự như cách HTML giúp chia sẻ tài liệu trực tuyến.

- **Máy chủ MCP (điểm cuối Model Context Protocol)**: Mỗi thiết lập NLWeb cũng hoạt động như một **máy chủ MCP**. Điều này có nghĩa là hệ thống có thể **chia sẻ công cụ (như phương thức “ask”) và dữ liệu** với các hệ thống AI khác. Trên thực tế, nhờ đó, các tác tử AI có thể sử dụng nội dung và khả năng của trang web, giúp trang web trở thành một phần của “hệ sinh thái tác tử” rộng lớn hơn.

- **Mô hình nhúng**: Các mô hình này được dùng để **chuyển đổi nội dung trang web thành các biểu diễn số gọi là vectơ** (các nhúng). Những vectơ này nắm bắt ý nghĩa theo cách mà máy tính có thể so sánh và tìm kiếm. Chúng được lưu trữ trong một cơ sở dữ liệu đặc biệt, và người dùng có thể chọn mô hình nhúng mình muốn sử dụng.

- **Cơ sở dữ liệu vectơ (cơ chế truy xuất)**: Cơ sở dữ liệu này **lưu trữ các nhúng của nội dung trang web**. Khi có người đặt câu hỏi, NLWeb kiểm tra cơ sở dữ liệu vectơ để nhanh chóng tìm thông tin phù hợp nhất. Hệ thống đưa ra danh sách câu trả lời tiềm năng một cách nhanh chóng, xếp hạng theo độ tương đồng. NLWeb hoạt động với nhiều hệ thống lưu trữ vectơ như Qdrant, Snowflake, Milvus, Azure AI Search và Elasticsearch.

### NLWeb qua ví dụ

![NLWeb](../../../translated_images/vi/nlweb-diagram.c1e2390b310e5fe4.webp)

Hãy xem lại trang web đặt chuyến du lịch của chúng ta, nhưng lần này trang web được vận hành bằng NLWeb.

1. **Nhập dữ liệu**: Danh mục sản phẩm hiện có của trang web du lịch (ví dụ: danh sách chuyến bay, mô tả khách sạn, gói tham quan) được định dạng bằng Schema.org hoặc tải qua nguồn cấp dữ liệu RSS. Các công cụ của NLWeb nhập dữ liệu có cấu trúc này, tạo nhúng và lưu trữ chúng trong cơ sở dữ liệu vectơ cục bộ hoặc từ xa.

2. **Truy vấn bằng ngôn ngữ tự nhiên (con người)**: Người dùng truy cập trang web và thay vì điều hướng qua các menu, họ nhập vào giao diện trò chuyện: “Tìm giúp tôi một khách sạn phù hợp cho gia đình ở Honolulu có hồ bơi vào tuần tới”.

3. **Xử lý bằng NLWeb**: Ứng dụng NLWeb nhận truy vấn này. Ứng dụng gửi truy vấn đến LLM để hiểu nội dung, đồng thời tìm kiếm trong cơ sở dữ liệu vectơ để tìm các danh sách khách sạn phù hợp.

4. **Kết quả chính xác**: LLM giúp diễn giải kết quả tìm kiếm từ cơ sở dữ liệu, xác định các kết quả phù hợp nhất dựa trên tiêu chí “phù hợp cho gia đình”, “hồ bơi” và “Honolulu”, rồi định dạng phản hồi bằng ngôn ngữ tự nhiên. Quan trọng là phản hồi đề cập đến các khách sạn thực sự có trong danh mục của trang web, tránh đưa ra thông tin bịa đặt.

5. **Tương tác với tác tử AI**: Vì NLWeb hoạt động như một máy chủ MCP, một tác tử du lịch AI bên ngoài cũng có thể kết nối với phiên bản NLWeb của trang web này. Sau đó, tác tử AI có thể sử dụng phương thức MCP `ask` để truy vấn trực tiếp trang web: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Phiên bản NLWeb sẽ xử lý yêu cầu này, tận dụng cơ sở dữ liệu thông tin nhà hàng (nếu đã được tải) và trả về phản hồi JSON có cấu trúc.

### Còn câu hỏi nào về MCP/A2A/NLWeb?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ hỗ trợ và được giải đáp thắc mắc về các tác tử AI.

## Tài nguyên

- [MCP dành cho người mới bắt đầu](https://aka.ms/mcp-for-beginners)  
- [Các công cụ MCP của Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Chuyển sang MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Kho lưu trữ NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Bài học trước

[Các tác nhân AI trong môi trường sản xuất](../10-ai-agents-production/README.md)

## Bài học tiếp theo

[Kỹ thuật ngữ cảnh cho tác nhân AI](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->