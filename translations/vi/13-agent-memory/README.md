# Bộ nhớ cho tác nhân AI 
[![Bộ nhớ tác nhân](../../../translated_images/vi/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Khi bàn về những lợi ích riêng biệt của việc tạo tác nhân AI, người ta chủ yếu đề cập đến hai khả năng: gọi công cụ để hoàn thành nhiệm vụ và cải thiện theo thời gian. Bộ nhớ là nền tảng để tạo ra các tác nhân có khả năng tự cải thiện, từ đó mang lại trải nghiệm tốt hơn cho người dùng.

Trong bài học này, chúng ta sẽ tìm hiểu bộ nhớ dành cho tác nhân AI là gì, cũng như cách quản lý và sử dụng bộ nhớ để phục vụ các ứng dụng của mình.

## Giới thiệu

Bài học này sẽ đề cập đến:

• **Tìm hiểu về bộ nhớ của tác nhân AI**: Bộ nhớ là gì và vì sao nó thiết yếu đối với tác nhân.

• **Triển khai và lưu trữ bộ nhớ**: Các phương pháp thực tế để bổ sung khả năng ghi nhớ cho tác nhân AI, tập trung vào bộ nhớ ngắn hạn và dài hạn.

• **Giúp tác nhân AI tự cải thiện**: Cách bộ nhớ giúp tác nhân học hỏi từ những tương tác trước đây và cải thiện theo thời gian.

## Các cách triển khai hiện có

Bài học này có hai hướng dẫn toàn diện dưới dạng notebook:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Triển khai bộ nhớ bằng Mem0 và Azure AI Search với Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Triển khai bộ nhớ có cấu trúc bằng Cognee, tự động xây dựng đồ thị tri thức dựa trên embedding, trực quan hóa đồ thị và truy xuất thông minh

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

• **Phân biệt các loại bộ nhớ khác nhau của tác nhân AI**, bao gồm bộ nhớ làm việc, ngắn hạn và dài hạn, cũng như các dạng chuyên biệt như bộ nhớ nhân cách và bộ nhớ theo tập.

• **Triển khai và quản lý bộ nhớ ngắn hạn và dài hạn cho tác nhân AI** bằng Microsoft Agent Framework, tận dụng các công cụ như Mem0, Cognee, bộ nhớ Whiteboard và tích hợp với Azure AI Search.

• **Hiểu các nguyên tắc đằng sau tác nhân AI tự cải thiện** và cách các hệ thống quản lý bộ nhớ mạnh mẽ góp phần vào việc học tập và thích ứng liên tục.

## Tìm hiểu về bộ nhớ của tác nhân AI

Về cốt lõi, **bộ nhớ của tác nhân AI là các cơ chế cho phép chúng lưu giữ và nhớ lại thông tin**. Thông tin này có thể là các chi tiết cụ thể về một cuộc trò chuyện, sở thích của người dùng, hành động trước đây hoặc thậm chí là các mẫu đã học được.

Không có bộ nhớ, các ứng dụng AI thường không lưu trạng thái, nghĩa là mỗi lần tương tác đều bắt đầu lại từ đầu. Điều này tạo nên trải nghiệm lặp đi lặp lại và gây khó chịu cho người dùng, khi tác nhân “quên” ngữ cảnh hoặc sở thích trước đó.

### Vì sao bộ nhớ lại quan trọng?

Trí thông minh của tác nhân gắn chặt với khả năng nhớ lại và sử dụng thông tin trong quá khứ. Bộ nhớ giúp tác nhân có thể:

• **Biết suy ngẫm**: Học hỏi từ các hành động và kết quả trước đây.

• **Tương tác**: Duy trì ngữ cảnh trong suốt cuộc trò chuyện.

• **Chủ động và phản ứng linh hoạt**: Dự đoán nhu cầu hoặc phản hồi phù hợp dựa trên dữ liệu lịch sử.

• **Tự chủ**: Hoạt động độc lập hơn bằng cách tận dụng kiến thức đã lưu trữ.

Mục tiêu của việc triển khai bộ nhớ là giúp tác nhân **đáng tin cậy và có năng lực hơn**.

### Các loại bộ nhớ

#### Bộ nhớ làm việc

Hãy hình dung đây như một tờ giấy nháp mà tác nhân sử dụng trong một nhiệm vụ hoặc quá trình suy nghĩ đang diễn ra. Nó lưu giữ thông tin tức thời cần thiết để tính toán bước tiếp theo.

Đối với tác nhân AI, bộ nhớ làm việc thường nắm bắt những thông tin phù hợp nhất trong cuộc trò chuyện, ngay cả khi toàn bộ lịch sử trò chuyện dài hoặc bị cắt bớt. Bộ nhớ này tập trung trích xuất các yếu tố chính như yêu cầu, đề xuất, quyết định và hành động.

**Ví dụ về bộ nhớ làm việc**

Trong một tác nhân đặt chuyến du lịch, bộ nhớ làm việc có thể ghi lại yêu cầu hiện tại của người dùng, chẳng hạn như “Tôi muốn đặt chuyến đi đến Paris”. Yêu cầu cụ thể này được lưu trong ngữ cảnh tức thời của tác nhân để định hướng tương tác hiện tại.

#### Bộ nhớ ngắn hạn

Loại bộ nhớ này lưu giữ thông tin trong thời gian diễn ra một cuộc trò chuyện hoặc phiên làm việc. Đây là ngữ cảnh của cuộc trò chuyện hiện tại, cho phép tác nhân tham chiếu lại các lượt trao đổi trước đó.

Trong các mẫu của [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python SDK, phần này tương ứng với `AgentSession`, được tạo bằng `agent.create_session()`. Phiên làm việc là bộ nhớ ngắn hạn tích hợp sẵn của framework: phiên này giữ ngữ cảnh cuộc trò chuyện khả dụng khi được dùng lại, nhưng ngữ cảnh đó sẽ không được lưu lại khi phiên kết thúc hoặc ứng dụng khởi động lại. Hãy dùng bộ nhớ dài hạn cho các dữ kiện và sở thích cần được giữ lại qua nhiều phiên, thường thông qua cơ sở dữ liệu, chỉ mục vector hoặc một kho lưu trữ lâu bền khác.

**Ví dụ về bộ nhớ ngắn hạn**

Nếu người dùng hỏi “Chuyến bay đến Paris giá bao nhiêu?” rồi hỏi tiếp “Thế còn chỗ ở tại đó thì sao?”, bộ nhớ ngắn hạn giúp tác nhân hiểu rằng “tại đó” là “Paris” trong cùng cuộc trò chuyện.

#### Bộ nhớ dài hạn

Đây là thông tin được duy trì qua nhiều cuộc trò chuyện hoặc phiên làm việc. Bộ nhớ này cho phép tác nhân ghi nhớ sở thích của người dùng, các tương tác trước đây hoặc kiến thức chung trong thời gian dài. Đây là yếu tố quan trọng để cá nhân hóa.

**Ví dụ về bộ nhớ dài hạn**

Bộ nhớ dài hạn có thể lưu rằng “Ben thích trượt tuyết và các hoạt động ngoài trời, thích uống cà phê với khung cảnh núi non và muốn tránh các đường trượt tuyết nâng cao do từng bị chấn thương”. Thông tin này, được ghi nhận từ các tương tác trước đây, ảnh hưởng đến các đề xuất trong những phiên lên kế hoạch du lịch sau này, giúp chúng được cá nhân hóa sâu hơn.

#### Bộ nhớ nhân cách

Loại bộ nhớ chuyên biệt này giúp tác nhân phát triển một “tính cách” hoặc “nhân cách” nhất quán. Nó cho phép tác nhân ghi nhớ các chi tiết về bản thân hoặc vai trò được giao, giúp tương tác trôi chảy và tập trung hơn.

**Ví dụ về bộ nhớ nhân cách**
Nếu tác nhân du lịch được thiết kế với vai trò “chuyên gia lên kế hoạch trượt tuyết”, bộ nhớ nhân cách có thể củng cố vai trò này, khiến các phản hồi phù hợp với giọng điệu và kiến thức của một chuyên gia.

#### Quy trình/Bộ nhớ theo tập

Bộ nhớ này lưu lại trình tự các bước mà tác nhân thực hiện trong một nhiệm vụ phức tạp, bao gồm cả thành công lẫn thất bại. Có thể hình dung đây là việc ghi nhớ những “tập” hoặc trải nghiệm cụ thể trong quá khứ để rút kinh nghiệm.

**Ví dụ về bộ nhớ theo tập**

Nếu tác nhân đã thử đặt một chuyến bay cụ thể nhưng thất bại do hết chỗ, bộ nhớ theo tập có thể ghi lại thất bại này, giúp tác nhân thử các chuyến bay thay thế hoặc thông báo cho người dùng về vấn đề một cách đầy đủ thông tin hơn trong lần thử sau.

#### Bộ nhớ thực thể

Loại bộ nhớ này trích xuất và ghi nhớ các thực thể cụ thể (như người, địa điểm hoặc sự vật) cùng các sự kiện từ cuộc trò chuyện. Nhờ đó, tác nhân có thể xây dựng hiểu biết có cấu trúc về những yếu tố chính được thảo luận.

**Ví dụ về bộ nhớ thực thể**

Từ cuộc trò chuyện về một chuyến đi trước đây, tác nhân có thể trích xuất “Paris”, “Tháp Eiffel” và “bữa tối tại nhà hàng Le Chat Noir” làm các thực thể. Trong lần tương tác sau, tác nhân có thể nhớ lại “Le Chat Noir” và đề nghị đặt chỗ mới tại đó.

#### RAG có cấu trúc (Tạo sinh tăng cường bằng truy xuất)

Mặc dù RAG là một kỹ thuật rộng hơn, “RAG có cấu trúc” được nhấn mạnh như một công nghệ bộ nhớ mạnh mẽ. Kỹ thuật này trích xuất thông tin có cấu trúc, giàu chi tiết từ nhiều nguồn khác nhau (như cuộc trò chuyện, email, hình ảnh) và dùng thông tin đó để nâng cao độ chính xác, khả năng truy xuất và tốc độ phản hồi. Khác với RAG cổ điển vốn chỉ dựa vào độ tương đồng ngữ nghĩa, RAG có cấu trúc khai thác cấu trúc vốn có của thông tin.

**Ví dụ về RAG có cấu trúc**

Thay vì chỉ so khớp từ khóa, RAG có cấu trúc có thể phân tích chi tiết chuyến bay (như điểm đến, ngày, giờ, hãng hàng không) từ email và lưu trữ chúng theo cách có cấu trúc. Nhờ đó, có thể truy vấn chính xác như “Thứ Ba tôi đã đặt chuyến bay nào đến Paris?”.

## Triển khai và lưu trữ bộ nhớ

Việc triển khai bộ nhớ cho tác nhân AI bao gồm một quy trình có hệ thống để **quản lý bộ nhớ**, trong đó có tạo, lưu trữ, truy xuất, tích hợp, cập nhật và thậm chí là “quên” (hoặc xóa) thông tin. Truy xuất là một khía cạnh đặc biệt quan trọng.

### Các công cụ bộ nhớ chuyên dụng

#### Mem0

Một cách để lưu trữ và quản lý bộ nhớ tác nhân là sử dụng các công cụ chuyên dụng như Mem0. Mem0 hoạt động như một lớp bộ nhớ lâu bền, cho phép tác nhân nhớ lại các tương tác phù hợp, lưu trữ sở thích của người dùng và ngữ cảnh thực tế, đồng thời học hỏi từ thành công và thất bại theo thời gian. Ý tưởng ở đây là biến các tác nhân không lưu trạng thái thành tác nhân có lưu trạng thái.

Công cụ này hoạt động thông qua **quy trình bộ nhớ hai giai đoạn: trích xuất và cập nhật**. Trước tiên, các tin nhắn được thêm vào luồng hội thoại của tác nhân sẽ được gửi đến dịch vụ Mem0, dịch vụ này sử dụng một Mô hình Ngôn ngữ Lớn (LLM) để tóm tắt lịch sử hội thoại và trích xuất ký ức mới. Tiếp đó, giai đoạn cập nhật do LLM điều khiển sẽ xác định nên thêm, sửa đổi hay xóa những ký ức này, rồi lưu chúng trong kho dữ liệu kết hợp có thể bao gồm cơ sở dữ liệu vector, đồ thị và khóa-giá trị. Hệ thống này cũng hỗ trợ nhiều loại bộ nhớ và có thể tích hợp bộ nhớ đồ thị để quản lý mối quan hệ giữa các thực thể.

#### Cognee

Một phương pháp mạnh mẽ khác là sử dụng **Cognee**, một giải pháp bộ nhớ ngữ nghĩa mã nguồn mở dành cho tác nhân AI, chuyển đổi dữ liệu có cấu trúc và phi cấu trúc thành đồ thị tri thức có thể truy vấn, được hỗ trợ bởi embedding. Cognee cung cấp **kiến trúc hai kho lưu trữ** kết hợp tìm kiếm độ tương đồng vector với các mối quan hệ trong đồ thị, giúp tác nhân hiểu không chỉ thông tin nào tương đồng mà còn cả cách các khái niệm liên hệ với nhau.

Giải pháp này nổi bật với khả năng **truy xuất kết hợp** kết hợp độ tương đồng vector, cấu trúc đồ thị và khả năng suy luận của LLM — từ tra cứu các đoạn dữ liệu thô đến trả lời câu hỏi có nhận biết đồ thị. Hệ thống duy trì **bộ nhớ sống** không ngừng phát triển và mở rộng nhưng vẫn có thể truy vấn như một đồ thị liên kết thống nhất, hỗ trợ cả ngữ cảnh phiên ngắn hạn lẫn bộ nhớ dài hạn lâu bền.

Hướng dẫn notebook Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) minh họa cách xây dựng lớp bộ nhớ thống nhất này, kèm các ví dụ thực tế về việc nạp nhiều nguồn dữ liệu khác nhau, trực quan hóa đồ thị tri thức và truy vấn bằng các chiến lược tìm kiếm khác nhau phù hợp với nhu cầu cụ thể của tác nhân.

### Lưu trữ bộ nhớ bằng RAG

Ngoài các công cụ bộ nhớ chuyên dụng như Mem0, bạn có thể tận dụng các dịch vụ tìm kiếm mạnh mẽ như **Azure AI Search làm backend để lưu trữ và truy xuất ký ức**, đặc biệt là cho RAG có cấu trúc.

Điều này cho phép bạn dựa trên dữ liệu của riêng mình để tạo phản hồi cho tác nhân, đảm bảo câu trả lời phù hợp và chính xác hơn. Có thể dùng Azure AI Search để lưu trữ ký ức du lịch riêng của người dùng, danh mục sản phẩm hoặc bất kỳ kiến thức chuyên biệt nào khác.

Azure AI Search hỗ trợ các khả năng như **RAG có cấu trúc**, vốn đặc biệt hiệu quả trong việc trích xuất và truy xuất thông tin có cấu trúc, giàu chi tiết từ các tập dữ liệu lớn như lịch sử hội thoại, email hoặc thậm chí hình ảnh. So với các phương pháp chia văn bản thành đoạn và tạo embedding truyền thống, cách này mang lại “độ chính xác và khả năng truy xuất siêu phàm”.

## Giúp tác nhân AI tự cải thiện

Một mô hình phổ biến để xây dựng tác nhân tự cải thiện là đưa vào một **"tác nhân tri thức"**. Tác nhân riêng biệt này quan sát cuộc trò chuyện chính giữa người dùng và tác nhân chủ đạo. Vai trò của nó là:

1. **Xác định thông tin có giá trị**: Xác định xem phần nào trong cuộc trò chuyện đáng được lưu làm kiến thức chung hay sở thích cụ thể của người dùng.

2. **Trích xuất và tóm tắt**: Chắt lọc bài học hoặc sở thích thiết yếu từ cuộc trò chuyện.

3. **Lưu vào cơ sở tri thức**: Lưu trữ lâu dài thông tin đã trích xuất này, thường trong cơ sở dữ liệu vector, để có thể truy xuất sau đó.

4. **Bổ sung thông tin cho các truy vấn sau**: Khi người dùng bắt đầu một truy vấn mới, tác nhân tri thức truy xuất thông tin liên quan đã lưu và bổ sung thông tin đó vào lời nhắc của người dùng, cung cấp ngữ cảnh quan trọng cho tác nhân chủ đạo (tương tự như RAG).

### Tối ưu hóa bộ nhớ

• **Quản lý độ trễ**: Để tránh làm chậm tương tác của người dùng, ban đầu có thể dùng một mô hình rẻ hơn và nhanh hơn để nhanh chóng kiểm tra xem thông tin có đáng lưu trữ hay truy xuất hay không, và chỉ gọi quy trình trích xuất phức tạp hơn/hoặc quy trình truy xuất khi cần thiết.

• **Bảo trì cơ sở tri thức**: Khi cơ sở tri thức ngày càng phát triển, có thể chuyển những thông tin ít được sử dụng sang “lưu trữ lạnh” để quản lý chi phí.

## Bạn còn câu hỏi về bộ nhớ tác nhân?

Hãy tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và nhận lời giải đáp cho các câu hỏi về tác nhân AI.
## Bài học trước

[Kỹ thuật ngữ cảnh cho tác nhân AI](../12-context-engineering/README.md)

## Bài học tiếp theo

[Khám phá Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->