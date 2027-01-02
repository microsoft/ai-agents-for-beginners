# Kỹ thuật xây dựng ngữ cảnh cho tác tử AI

[![Kỹ thuật xây dựng ngữ cảnh](../../../translated_images/vi/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Nhấp vào hình ảnh phía trên để xem video bài học này)_

Hiểu rõ độ phức tạp của ứng dụng mà bạn đang xây dựng tác tử AI cho là điều quan trọng để tạo ra một tác tử đáng tin cậy. Chúng ta cần xây dựng các tác tử AI có thể quản lý thông tin hiệu quả, đáp ứng những nhu cầu phức tạp vượt xa việc thiết kế prompt.

Trong bài học này, chúng ta sẽ tìm hiểu kỹ thuật xây dựng ngữ cảnh là gì và vai trò của nó trong việc xây dựng tác tử AI.

## Giới thiệu

Bài học này sẽ đề cập đến:

• **Kỹ thuật xây dựng ngữ cảnh là gì** và vì sao kỹ thuật này khác với thiết kế prompt.

• **Các chiến lược xây dựng ngữ cảnh hiệu quả**, bao gồm cách viết, lựa chọn, nén và cô lập thông tin.

• **Các lỗi ngữ cảnh thường gặp** có thể khiến tác tử AI của bạn chệch hướng và cách khắc phục.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ hiểu cách:

• **Định nghĩa kỹ thuật xây dựng ngữ cảnh** và phân biệt kỹ thuật này với thiết kế prompt.

• **Xác định các thành phần chính của ngữ cảnh** trong ứng dụng Mô hình ngôn ngữ lớn (LLM) .

• **Áp dụng các chiến lược viết, lựa chọn, nén và cô lập ngữ cảnh** để cải thiện hiệu suất của tác tử.

• **Nhận biết các lỗi ngữ cảnh thường gặp** như đầu độc, gây xao nhãng, gây nhầm lẫn và xung đột, đồng thời áp dụng các kỹ thuật giảm thiểu.

## Kỹ thuật xây dựng ngữ cảnh là gì?

Đối với tác tử AI, ngữ cảnh là yếu tố thúc đẩy việc lập kế hoạch để tác tử AI thực hiện những hành động nhất định. Kỹ thuật xây dựng ngữ cảnh là thực hành đảm bảo tác tử AI có đúng thông tin để hoàn thành bước tiếp theo của nhiệm vụ. Cửa sổ ngữ cảnh có kích thước giới hạn, vì vậy với tư cách là người xây dựng tác tử, chúng ta cần tạo ra các hệ thống và quy trình để quản lý việc thêm, xóa và cô đọng thông tin trong cửa sổ ngữ cảnh.

### Thiết kế prompt và kỹ thuật xây dựng ngữ cảnh

Thiết kế prompt tập trung vào một tập hợp chỉ dẫn tĩnh duy nhất để hướng dẫn tác tử AI hiệu quả bằng các quy tắc. Kỹ thuật xây dựng ngữ cảnh là cách quản lý một tập hợp thông tin động, bao gồm cả prompt ban đầu, nhằm đảm bảo tác tử AI luôn có những gì cần thiết theo thời gian. Ý tưởng chính của kỹ thuật xây dựng ngữ cảnh là khiến quy trình này có thể lặp lại và đáng tin cậy.

### Các loại ngữ cảnh

[![Các loại ngữ cảnh](../../../translated_images/vi/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Điều quan trọng cần nhớ là ngữ cảnh không chỉ gồm một yếu tố. Thông tin mà tác tử AI cần có thể đến từ nhiều nguồn khác nhau, và chúng ta cần đảm bảo tác tử có thể truy cập những nguồn này:

Các loại ngữ cảnh mà tác tử AI có thể cần quản lý bao gồm:

• **Chỉ dẫn:** Đây giống như các “quy tắc” của tác tử – prompt, thông điệp hệ thống, ví dụ few-shot (cho AI thấy cách thực hiện một việc nào đó), và mô tả về các công cụ mà tác tử có thể sử dụng. Đây là điểm giao thoa giữa trọng tâm của thiết kế prompt và kỹ thuật xây dựng ngữ cảnh.

• **Kiến thức:** Bao gồm sự kiện, thông tin được truy xuất từ cơ sở dữ liệu hoặc ký ức dài hạn mà tác tử đã tích lũy. Phần này cũng bao gồm việc tích hợp hệ thống Tạo sinh tăng cường truy xuất (RAG) nếu tác tử cần truy cập nhiều kho kiến thức và cơ sở dữ liệu khác nhau.

• **Công cụ:** Đây là các định nghĩa về hàm bên ngoài, API và Máy chủ MCP mà tác tử có thể gọi, cùng với phản hồi (kết quả) mà tác tử nhận được khi sử dụng chúng.

• **Lịch sử hội thoại:** Cuộc đối thoại đang diễn ra với người dùng. Theo thời gian, các cuộc hội thoại này trở nên dài hơn và phức tạp hơn, chiếm nhiều dung lượng trong cửa sổ ngữ cảnh.

• **Sở thích của người dùng:** Thông tin được tích lũy theo thời gian về những điều người dùng thích hoặc không thích. Có thể lưu trữ và sử dụng thông tin này khi đưa ra các quyết định quan trọng để hỗ trợ người dùng.

## Các chiến lược xây dựng ngữ cảnh hiệu quả

### Chiến lược lập kế hoạch

[![Các phương pháp hay nhất về kỹ thuật xây dựng ngữ cảnh](../../../translated_images/vi/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Kỹ thuật xây dựng ngữ cảnh hiệu quả bắt đầu từ việc lập kế hoạch tốt. Sau đây là một cách tiếp cận giúp bạn bắt đầu suy nghĩ về cách áp dụng khái niệm này:

1. **Xác định kết quả rõ ràng** - Cần xác định rõ kết quả của những nhiệm vụ được giao cho tác tử AI. Hãy trả lời câu hỏi: “Thế giới sẽ như thế nào khi tác tử AI hoàn thành nhiệm vụ?” Nói cách khác, sau khi tương tác với tác tử AI, người dùng sẽ nhận được thay đổi, thông tin hoặc phản hồi nào?
2. **Lập bản đồ ngữ cảnh** - Sau khi xác định kết quả của tác tử AI, bạn cần trả lời câu hỏi: “Tác tử AI cần thông tin gì để hoàn thành nhiệm vụ này?” Nhờ vậy, bạn có thể bắt đầu lập bản đồ vị trí của thông tin đó.
3. **Tạo quy trình xử lý ngữ cảnh** - Khi đã biết thông tin nằm ở đâu, bạn cần trả lời câu hỏi: “Tác tử sẽ lấy thông tin này bằng cách nào?” Có thể thực hiện theo nhiều cách, bao gồm RAG, sử dụng máy chủ MCP và các công cụ khác.

### Các chiến lược thực tiễn

Lập kế hoạch rất quan trọng, nhưng khi thông tin bắt đầu chảy vào cửa sổ ngữ cảnh của tác tử, chúng ta cần có các chiến lược thực tiễn để quản lý thông tin đó:

#### Quản lý ngữ cảnh

Một số thông tin sẽ được tự động thêm vào cửa sổ ngữ cảnh, nhưng kỹ thuật xây dựng ngữ cảnh đòi hỏi chúng ta chủ động hơn trong việc quản lý thông tin này. Có thể thực hiện điều đó bằng một số chiến lược:

 1. **Bản ghi chú tạm của tác tử**
 Cách này cho phép tác tử AI ghi chú những thông tin liên quan đến nhiệm vụ hiện tại và tương tác với người dùng trong một phiên duy nhất. Bản ghi chú này nên nằm ngoài cửa sổ ngữ cảnh, trong một tệp hoặc đối tượng thời gian chạy để tác tử có thể truy xuất lại khi cần trong phiên đó.

 2. **Ký ức**
 Bản ghi chú tạm hữu ích để quản lý thông tin bên ngoài cửa sổ ngữ cảnh trong một phiên duy nhất. Ký ức cho phép tác tử lưu trữ và truy xuất thông tin liên quan qua nhiều phiên. Thông tin này có thể bao gồm bản tóm tắt, sở thích của người dùng và phản hồi để cải thiện trong tương lai.

 3. **Nén ngữ cảnh**
  Khi cửa sổ ngữ cảnh mở rộng và sắp đạt giới hạn, có thể áp dụng các kỹ thuật như tóm tắt và cắt bớt. Việc này bao gồm chỉ giữ lại thông tin phù hợp nhất hoặc xóa các thông điệp cũ hơn.
  
 4. **Hệ thống đa tác tử**
  Xây dựng hệ thống đa tác tử cũng là một hình thức kỹ thuật xây dựng ngữ cảnh vì mỗi tác tử có cửa sổ ngữ cảnh riêng. Cách chia sẻ và chuyển ngữ cảnh giữa các tác tử khác nhau là một vấn đề khác cần lên kế hoạch khi xây dựng các hệ thống này.
  
 5. **Môi trường hộp cát**
  Nếu tác tử cần chạy mã hoặc xử lý lượng lớn thông tin trong một tài liệu, việc xử lý kết quả có thể tiêu tốn rất nhiều token. Thay vì lưu tất cả trong cửa sổ ngữ cảnh, tác tử có thể sử dụng môi trường hộp cát để chạy mã rồi chỉ đọc kết quả và những thông tin liên quan khác.
  
 6. **Đối tượng trạng thái thời gian chạy**
   Cách này được thực hiện bằng việc tạo các vùng chứa thông tin để quản lý những tình huống tác tử cần truy cập một số thông tin nhất định. Với một nhiệm vụ phức tạp, tác tử có thể lưu trữ kết quả của từng bước nhiệm vụ con, nhờ đó ngữ cảnh chỉ cần gắn với nhiệm vụ con cụ thể đó.

#### Kiểm tra ngữ cảnh

Sau khi áp dụng một trong các chiến lược này, bạn nên kiểm tra xem lời gọi mô hình tiếp theo thực sự nhận được những gì. Một câu hỏi hữu ích để gỡ lỗi là:

> Tác tử đã tải quá nhiều ngữ cảnh, tải sai ngữ cảnh hay bỏ sót ngữ cảnh cần thiết?

Bạn không cần ghi nhật ký prompt thô, đầu ra công cụ hay nội dung ký ức để trả lời câu hỏi đó. Trong môi trường thực tế, hãy ưu tiên các bản ghi kiểm tra ngữ cảnh ngắn gọn, ghi lại số lượng, mã định danh, mã băm và nhãn chính sách:

- **Lựa chọn:** Theo dõi số lượng đoạn dữ liệu, công cụ hoặc ký ức tiềm năng đã được xem xét, số lượng được chọn, cũng như quy tắc hoặc điểm số khiến những mục còn lại bị lọc.
- **Nén:** Ghi lại phạm vi nguồn hoặc mã theo dõi, mã định danh bản tóm tắt, số token ước tính trước và sau khi nén, cũng như nội dung thô có bị loại khỏi lời gọi tiếp theo hay không.
- **Cô lập:** Ghi chú nhiệm vụ con nào chạy trong một tác tử, phiên hoặc hộp cát riêng, bản tóm tắt có giới hạn nào được trả về và đầu ra công cụ lớn có nằm ngoài ngữ cảnh của tác tử chính hay không.
- **Ký ức và RAG:** Lưu mã định danh tài liệu truy xuất, mã định danh ký ức, điểm số, mã định danh được chọn và trạng thái che thông tin thay vì toàn bộ văn bản được truy xuất.
- **An toàn và quyền riêng tư:** Ưu tiên mã băm, mã định danh, nhóm token và nhãn chính sách thay vì văn bản prompt nhạy cảm, đối số công cụ, kết quả công cụ hoặc nội dung ký ức của người dùng.

Mục tiêu không phải là giữ lại nhiều ngữ cảnh hơn. Mục tiêu là lưu đủ bằng chứng để nhà phát triển có thể biết chiến lược ngữ cảnh nào đã chạy và liệu chiến lược đó có thay đổi lời gọi mô hình tiếp theo theo đúng dự định hay không.

### Ví dụ về kỹ thuật xây dựng ngữ cảnh

Giả sử chúng ta muốn một tác tử AI **"Đặt cho tôi một chuyến đi đến Paris."**

• Một tác tử đơn giản chỉ dùng thiết kế prompt có thể chỉ trả lời: **"Được, bạn muốn đi Paris khi nào?**". Tác tử chỉ xử lý câu hỏi trực tiếp của bạn tại thời điểm người dùng đặt câu hỏi.

• Một tác tử sử dụng các chiến lược kỹ thuật xây dựng ngữ cảnh đã nêu sẽ làm được nhiều hơn thế. Trước cả khi trả lời, hệ thống có thể:

  ◦ **Kiểm tra lịch của bạn** để tìm ngày còn trống (bằng cách truy xuất dữ liệu theo thời gian thực).

 ◦ **Nhớ lại các sở thích du lịch trước đây** (từ bộ nhớ dài hạn) chẳng hạn như hãng hàng không bạn thích, ngân sách hoặc việc bạn có thích chuyến bay thẳng hay không.

 ◦ **Xác định các công cụ sẵn có** để đặt vé máy bay và khách sạn.

- Sau đó, một câu trả lời mẫu có thể là: “Chào [Your Name]! Tôi thấy bạn rảnh vào tuần đầu tiên của tháng 10. Bạn có muốn tôi tìm chuyến bay thẳng đến Paris vào [Preferred Airline] trong mức ngân sách thường dùng của bạn là [Budget]không?”. Câu trả lời phong phú hơn, có nhận biết ngữ cảnh này cho thấy sức mạnh của kỹ thuật xây dựng ngữ cảnh.

## Các lỗi ngữ cảnh thường gặp

### Đầu độc ngữ cảnh

**Là gì:** Khi một thông tin bịa đặt (thông tin sai do LLM tạo ra) hoặc một lỗi xâm nhập vào ngữ cảnh và liên tục được tham chiếu, khiến tác tử theo đuổi các mục tiêu bất khả thi hoặc hình thành những chiến lược vô nghĩa.

**Cách xử lý:** Triển khai **xác thực ngữ cảnh** và **cách ly**. Xác thực thông tin trước khi thêm vào bộ nhớ dài hạn. Nếu phát hiện dấu hiệu đầu độc, hãy bắt đầu các luồng ngữ cảnh mới để ngăn thông tin sai lan rộng.

**Ví dụ đặt vé du lịch:** Tác tử của bạn bịa ra một **chuyến bay thẳng từ một sân bay địa phương nhỏ đến một thành phố quốc tế xa xôi** dù sân bay đó thực tế không có chuyến bay quốc tế. Chi tiết chuyến bay không tồn tại này được lưu vào ngữ cảnh. Sau đó, khi bạn yêu cầu tác tử đặt vé, nó liên tục tìm vé cho tuyến bay bất khả thi này, dẫn đến lỗi lặp đi lặp lại.

**Giải pháp:** Triển khai một bước **xác thực sự tồn tại của chuyến bay và tuyến bay bằng API thời gian thực** _trước khi_ thêm chi tiết chuyến bay vào ngữ cảnh làm việc của tác tử. Nếu xác thực thất bại, thông tin sai sẽ bị “cách ly” và không được sử dụng nữa.

### Ngữ cảnh gây xao nhãng

**Là gì:** Khi ngữ cảnh trở nên quá lớn, khiến mô hình tập trung quá nhiều vào lịch sử tích lũy thay vì vận dụng những gì đã học trong quá trình huấn luyện, dẫn đến các hành động lặp lại hoặc không hữu ích. Mô hình có thể bắt đầu mắc lỗi ngay cả trước khi cửa sổ ngữ cảnh đầy.

**Cách xử lý:** Sử dụng **tóm tắt ngữ cảnh**. Định kỳ cô đọng thông tin tích lũy thành các bản tóm tắt ngắn hơn, giữ lại chi tiết quan trọng đồng thời loại bỏ lịch sử dư thừa. Cách này giúp “đặt lại” trọng tâm.

**Ví dụ đặt vé du lịch:** Bạn đã thảo luận về nhiều điểm đến mơ ước trong một thời gian dài, bao gồm cả lời kể chi tiết về chuyến đi du lịch bụi cách đây hai năm. Khi cuối cùng bạn yêu cầu **"tìm cho tôi chuyến bay giá rẻ đến** **tháng tới****,"** tác tử bị sa lầy trong những chi tiết cũ không liên quan và liên tục hỏi về dụng cụ du lịch bụi hoặc lịch trình trước đây, bỏ qua yêu cầu hiện tại của bạn.

**Giải pháp:** Sau một số lượt trò chuyện nhất định hoặc khi ngữ cảnh trở nên quá lớn, tác tử nên **tóm tắt những phần gần đây và phù hợp nhất của cuộc trò chuyện** – tập trung vào ngày đi và điểm đến hiện tại của bạn – rồi dùng bản tóm tắt cô đọng đó cho lời gọi LLM tiếp theo, loại bỏ những đoạn trò chuyện lịch sử ít liên quan hơn.

### Ngữ cảnh gây nhầm lẫn

**Là gì:** Khi ngữ cảnh không cần thiết, thường là do có quá nhiều công cụ khả dụng, khiến mô hình tạo phản hồi không tốt hoặc gọi các công cụ không liên quan. Các mô hình nhỏ đặc biệt dễ gặp vấn đề này.

**Cách xử lý:** Triển khai **quản lý bộ công cụ được nạp** bằng kỹ thuật RAG. Lưu mô tả công cụ trong cơ sở dữ liệu vector và chọn _chỉ_ những công cụ phù hợp nhất với từng nhiệm vụ cụ thể. Nghiên cứu cho thấy nên giới hạn lựa chọn công cụ ở mức dưới 30.

**Ví dụ đặt vé du lịch:** Tác tử của bạn có quyền truy cập hàng chục công cụ: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, v.v. Bạn hỏi, **"Cách tốt nhất để đi lại ở Paris là gì?"** Do có quá nhiều công cụ, tác tử bị nhầm lẫn và cố gọi `book_flight` _trong_ Paris, hoặc `rent_car` dù bạn thích phương tiện giao thông công cộng, vì mô tả công cụ có thể trùng lặp hoặc đơn giản là tác tử không thể xác định công cụ phù hợp nhất.

**Giải pháp:** Sử dụng **RAG trên các mô tả công cụ**. Khi bạn hỏi về cách đi lại ở Paris, hệ thống sẽ tự động truy xuất _chỉ_ những công cụ phù hợp nhất như `rent_car` hoặc `public_transport_info` dựa trên truy vấn của bạn, cung cấp cho LLM một “bộ công cụ” tập trung.

### Xung đột ngữ cảnh

**Là gì:** Khi ngữ cảnh chứa thông tin mâu thuẫn, dẫn đến suy luận không nhất quán hoặc phản hồi cuối cùng không tốt. Điều này thường xảy ra khi thông tin được đưa vào theo từng giai đoạn, còn các giả định ban đầu không chính xác vẫn nằm lại trong ngữ cảnh.

**Cách xử lý:** Sử dụng **tinh lọc ngữ cảnh** và **chuyển tải**. Tinh lọc nghĩa là loại bỏ thông tin lỗi thời hoặc mâu thuẫn khi có chi tiết mới. Chuyển tải cung cấp cho mô hình một không gian làm việc “ghi chú tạm” riêng để xử lý thông tin mà không làm lộn xộn ngữ cảnh chính.

**Ví dụ về đặt vé du lịch:** Ban đầu, bạn nói với tác nhân của mình, **"Tôi muốn bay hạng phổ thông."** Sau đó, trong cuộc trò chuyện, bạn đổi ý và nói, **"Thật ra, chuyến đi này chúng ta hãy đi hạng thương gia."** Nếu cả hai chỉ dẫn vẫn còn trong ngữ cảnh, tác nhân có thể nhận được kết quả tìm kiếm mâu thuẫn hoặc bối rối không biết nên ưu tiên sở thích nào.

**Giải pháp:** Triển khai **việc cắt tỉa ngữ cảnh**. Khi một chỉ dẫn mới mâu thuẫn với chỉ dẫn cũ, chỉ dẫn cũ sẽ bị xóa hoặc được ghi đè rõ ràng trong ngữ cảnh. Ngoài ra, tác nhân có thể dùng một **sổ nháp** để dung hòa các sở thích mâu thuẫn trước khi quyết định, đảm bảo chỉ dẫn cuối cùng nhất quán sẽ định hướng hành động của tác nhân.

## Bạn còn câu hỏi nào về kỹ thuật xây dựng ngữ cảnh?

Tham gia [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) để gặp gỡ những người học khác, tham dự giờ tư vấn và được giải đáp các câu hỏi về AI Agents.
## Bài học trước

[Các giao thức tác nhân](../11-agentic-protocols/README.md)

## Bài học tiếp theo

[Bộ nhớ cho AI Agents](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->