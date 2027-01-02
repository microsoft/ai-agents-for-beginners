[![Giới thiệu về Tác nhân AI](../../../translated_images/vi/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

# Giới thiệu về Tác nhân AI và các trường hợp sử dụng tác nhân

Chào mừng bạn đến với khóa học **Tác nhân AI dành cho người mới bắt đầu** này! Khóa học này cung cấp kiến thức nền tảng — cùng với mã thực tế có thể chạy — để bạn bắt đầu xây dựng Tác nhân AI từ đầu.

Hãy ghé thăm <a href="https://discord.gg/kzRShWzttr" target="_blank">Cộng đồng Azure AI trên Discord</a> — nơi có rất nhiều người học và nhà phát triển AI sẵn lòng giải đáp thắc mắc.

Trước khi bắt tay vào xây dựng, hãy đảm bảo rằng chúng ta thực sự hiểu Tác nhân AI *là gì* và khi nào thì nên sử dụng chúng.

---

## Giới thiệu

Bài học này bao gồm:

- Tác nhân AI là gì và có những loại nào
- Những loại tác vụ nào phù hợp nhất với Tác nhân AI
- Các thành phần nền tảng bạn sẽ sử dụng khi thiết kế giải pháp dựa trên tác nhân

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Giải thích Tác nhân AI là gì và chúng khác với giải pháp AI thông thường như thế nào
- Biết khi nào nên sử dụng Tác nhân AI (và khi nào thì không)
- Phác thảo thiết kế giải pháp dựa trên tác nhân cơ bản cho một vấn đề thực tế

---

## Định nghĩa Tác nhân AI và các loại Tác nhân AI

### Tác nhân AI là gì?

Có thể hiểu đơn giản như sau:

> **Tác nhân AI là các hệ thống cho phép Mô hình ngôn ngữ lớn (LLM) thực sự *thực hiện hành động* — bằng cách cung cấp cho chúng các công cụ và kiến thức để tác động đến thế giới, chứ không chỉ phản hồi lời nhắc.**

Hãy cùng tìm hiểu kỹ hơn:

- **Hệ thống** — Tác nhân AI không chỉ là một thành phần duy nhất. Đó là tập hợp các bộ phận phối hợp với nhau. Về cơ bản, mọi tác nhân đều có ba thành phần:
  - **Môi trường** — Không gian mà tác nhân hoạt động. Với tác nhân đặt chỗ du lịch, đó chính là nền tảng đặt chỗ.
  - **Cảm biến** — Cách tác nhân đọc trạng thái hiện tại của môi trường. Tác nhân du lịch của chúng ta có thể kiểm tra tình trạng phòng khách sạn hoặc giá vé máy bay.
  - **Bộ truyền động** — Cách tác nhân thực hiện hành động. Tác nhân du lịch có thể đặt phòng, gửi xác nhận hoặc hủy đặt chỗ.

![Tác nhân AI là gì?](../../../translated_images/vi/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Mô hình ngôn ngữ lớn** — Tác nhân đã tồn tại trước LLM, nhưng chính LLM đã giúp các tác nhân hiện đại trở nên mạnh mẽ. Chúng có thể hiểu ngôn ngữ tự nhiên, suy luận dựa trên ngữ cảnh và chuyển yêu cầu mơ hồ của người dùng thành kế hoạch hành động cụ thể.

- **Thực hiện hành động** — Nếu không có hệ thống tác nhân, LLM chỉ tạo ra văn bản. Trong một hệ thống tác nhân, LLM thực sự có thể *thực thi* các bước — tìm kiếm cơ sở dữ liệu, gọi API, gửi tin nhắn.

- **Truy cập công cụ** — Những công cụ mà tác nhân có thể sử dụng tùy thuộc vào (1) môi trường mà nó đang chạy và (2) những gì nhà phát triển quyết định cung cấp cho nó. Tác nhân du lịch có thể tìm chuyến bay nhưng không chỉnh sửa hồ sơ khách hàng — tất cả tùy thuộc vào những gì bạn tích hợp.

- **Bộ nhớ + Kiến thức** — Tác nhân có thể có bộ nhớ ngắn hạn (cuộc hội thoại hiện tại) và bộ nhớ dài hạn (cơ sở dữ liệu khách hàng, các tương tác trước đây). Tác nhân du lịch có thể “nhớ” rằng bạn thích ghế cạnh cửa sổ.

---

### Các loại Tác nhân AI khác nhau

Không phải tác nhân nào cũng được xây dựng giống nhau. Dưới đây là tổng quan về các loại chính, lấy tác nhân đặt chỗ du lịch làm ví dụ xuyên suốt:

| **Loại tác nhân** | **Chức năng** | **Ví dụ về tác nhân du lịch** |
|---|---|---|
| **Tác nhân phản xạ đơn giản** | Tuân theo các quy tắc được lập trình cố định — không có bộ nhớ, không lập kế hoạch. | Nhận được email khiếu nại → chuyển tiếp đến bộ phận dịch vụ khách hàng. Chỉ vậy thôi. |
| **Tác nhân phản xạ dựa trên mô hình** | Duy trì mô hình nội bộ về thế giới và cập nhật mô hình khi mọi thứ thay đổi. | Theo dõi giá vé máy bay trong quá khứ và cảnh báo các tuyến bay đột nhiên đắt đỏ. |
| **Tác nhân dựa trên mục tiêu** | Có mục tiêu cụ thể và tìm cách đạt được mục tiêu đó từng bước. | Đặt trọn chuyến đi (chuyến bay, xe hơi, khách sạn) bắt đầu từ vị trí hiện tại của bạn để đưa bạn đến điểm đến. |
| **Tác nhân dựa trên độ hữu dụng** | Không chỉ tìm một *giải pháp* — mà còn tìm ra giải pháp *tốt nhất* bằng cách cân nhắc các yếu tố đánh đổi. | Cân bằng chi phí và sự tiện lợi để tìm chuyến đi đạt điểm cao nhất theo sở thích của bạn. |
| **Tác nhân học tập** | Cải thiện theo thời gian bằng cách học từ phản hồi. | Điều chỉnh các đề xuất đặt chỗ trong tương lai dựa trên kết quả khảo sát sau chuyến đi. |
| **Tác nhân phân cấp** | Tác nhân cấp cao chia công việc thành các tác vụ con và giao cho các tác nhân cấp thấp hơn. | Yêu cầu “hủy chuyến đi” được chia thành: hủy chuyến bay, hủy khách sạn, hủy thuê xe — mỗi việc do một tác nhân con xử lý. |
| **Hệ thống đa tác nhân (MAS)** | Nhiều tác nhân độc lập cùng phối hợp (hoặc cạnh tranh). | Phối hợp: các tác nhân riêng biệt xử lý khách sạn, chuyến bay và hoạt động giải trí. Cạnh tranh: nhiều tác nhân cạnh tranh để đặt phòng khách sạn với giá tốt nhất. |

Các nền tảng của Microsoft cũng phân loại tác nhân theo đơn vị điều phối — tức logic quyết định bước tiếp theo. Những lựa chọn nền tảng này khác với các loại tác nhân dựa trên hành vi ở trên: trợ lý du lịch của bạn có thể dùng cơ chế điều phối của Microsoft hoặc mã do bạn tự viết. So sánh các lựa chọn trong bài [Tổng quan các loại tác nhân của Microsoft ở Bài học 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Khi nào nên sử dụng Tác nhân AI

Chỉ vì bạn *có thể* sử dụng Tác nhân AI không có nghĩa là lúc nào bạn cũng *nên*. Dưới đây là những tình huống mà tác nhân phát huy hiệu quả nhất:

![Khi nào nên sử dụng Tác nhân AI?](../../../translated_images/vi/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Vấn đề mở** — Khi không thể lập trình sẵn các bước giải quyết vấn đề. Bạn cần LLM tự xác định lộ trình một cách linh hoạt.
- **Quy trình nhiều bước** — Các tác vụ cần sử dụng công cụ qua nhiều lượt, chứ không chỉ tra cứu hay tạo nội dung một lần.
- **Cải thiện theo thời gian** — Khi bạn muốn hệ thống trở nên thông minh hơn dựa trên phản hồi của người dùng hoặc các tín hiệu từ môi trường.

Chúng ta sẽ tìm hiểu sâu hơn về thời điểm (và khi nào thì *không nên*) sử dụng Tác nhân AI trong bài học **Xây dựng Tác nhân AI đáng tin cậy** ở phần sau của khóa học.

---

## Kiến thức cơ bản về giải pháp dựa trên tác nhân

### Phát triển tác nhân

Việc đầu tiên cần làm khi xây dựng tác nhân là xác định *những gì nó có thể làm* — tức các công cụ, hành động và hành vi của nó.

Trong khóa học này, chúng ta sử dụng **Microsoft Foundry Agent Service** làm nền tảng chính. Dịch vụ này hỗ trợ:

- Các mô hình của những nhà cung cấp như OpenAI, Mistral và Meta (Llama)
- Dữ liệu được cấp phép từ các nhà cung cấp như Tripadvisor
- Định nghĩa công cụ OpenAPI 3.0 được chuẩn hóa

### Các mẫu thiết kế dựa trên tác nhân

Bạn giao tiếp với LLM thông qua lời nhắc. Với tác nhân, không phải lúc nào bạn cũng có thể tự soạn từng lời nhắc — tác nhân cần thực hiện hành động qua nhiều bước. Đây chính là lúc **Các mẫu thiết kế dựa trên tác nhân** phát huy tác dụng. Đây là những chiến lược có thể tái sử dụng để tạo lời nhắc và điều phối LLM theo cách có khả năng mở rộng và đáng tin cậy hơn.

Khóa học này được xây dựng xoay quanh những mẫu thiết kế dựa trên tác nhân phổ biến và hữu ích nhất.

### Khung làm việc cho tác nhân

Khung làm việc cho tác nhân cung cấp cho nhà phát triển các mẫu, công cụ và cơ sở hạ tầng có sẵn để xây dựng tác nhân. Chúng giúp bạn dễ dàng hơn trong việc:

- Kết nối công cụ và khả năng
- Quan sát hoạt động của tác nhân (và gỡ lỗi khi có sự cố)
- Phối hợp giữa nhiều tác nhân

Trong khóa học này, chúng ta tập trung vào **Microsoft Agent Framework (MAF)** để xây dựng các tác nhân sẵn sàng cho môi trường sản xuất.

---

## Mẫu mã

Trước khi chạy sổ tay Python, hãy hoàn tất [các bước thiết lập khóa học và kiểm tra đăng nhập](../00-course-setup/README.md#verify-your-setup). Tài khoản Microsoft cá nhân có quyền truy cập vào dự án Foundry là đủ.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Bạn có câu hỏi?

Tham gia [Discord của Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để kết nối với những người học khác, tham dự giờ tư vấn và nhận câu trả lời cho các câu hỏi về Tác nhân AI từ cộng đồng.


---

## Kiểm thử nhanh tác nhân này (Không bắt buộc)

Sau khi tìm hiểu cách triển khai tác nhân trong [Bài học 16](../16-deploying-scalable-agents/README.md), bạn có thể thêm bước kiểm tra tình trạng nhanh sau triển khai cho `TravelAgent` bài học này bằng danh mục có sẵn [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Xem [`tests/README.md`](../tests/README.md) để biết cách chạy.

---

## Bài học trước

[Thiết lập khóa học](../00-course-setup/README.md)

## Bài học tiếp theo

[Tìm hiểu về các khung làm việc cho tác nhân](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->