[![Giới thiệu về Tác nhân AI](../../../translated_images/vi/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

# Giới thiệu về Tác nhân AI và các trường hợp sử dụng tác nhân

Chào mừng bạn đến với khóa học **Tác nhân AI dành cho người mới bắt đầu**! Khóa học này cung cấp cho bạn kiến thức nền tảng — cùng với mã hoạt động thực tế — để bắt đầu xây dựng Tác nhân AI từ đầu.

Hãy ghé qua chào hỏi trong <a href="https://discord.gg/kzRShWzttr" target="_blank">Cộng đồng Discord Azure AI</a> — nơi quy tụ nhiều người học và nhà phát triển AI sẵn sàng trả lời câu hỏi.

Trước khi bắt tay vào xây dựng, hãy chắc chắn rằng chúng ta thực sự hiểu Tác nhân AI *là gì* và khi nào nên sử dụng.

---

## Giới thiệu

Bài học này bao gồm:

- Tác nhân AI là gì và có những loại nào
- Những loại nhiệm vụ nào phù hợp nhất với Tác nhân AI
- Các khối cấu thành cốt lõi bạn sẽ dùng khi thiết kế giải pháp dựa trên tác nhân

## Mục tiêu học tập

Đến cuối bài học này, bạn sẽ có thể:

- Giải thích Tác nhân AI là gì và khác với giải pháp AI thông thường như thế nào
- Biết khi nào nên sử dụng Tác nhân AI (và khi nào thì không)
- Phác thảo thiết kế giải pháp dựa trên tác nhân cơ bản cho một vấn đề trong thế giới thực

---

## Định nghĩa về Tác nhân AI và các loại Tác nhân AI

### Tác nhân AI là gì?

Sau đây là cách hiểu đơn giản:

> **Tác nhân AI là các hệ thống cho phép Mô hình ngôn ngữ lớn (LLM) thực sự *thực hiện hành động* — bằng cách cung cấp cho chúng công cụ và kiến thức để tác động đến thế giới, chứ không chỉ phản hồi lời nhắc.**

Hãy cùng phân tích kỹ hơn:

- **Hệ thống** — Tác nhân AI không chỉ là một thứ đơn lẻ. Đó là tập hợp các thành phần phối hợp với nhau. Về cốt lõi, mọi tác nhân đều có ba phần:
  - **Môi trường** — Không gian mà tác nhân hoạt động. Với tác nhân đặt chuyến du lịch, đây sẽ là chính nền tảng đặt chỗ.
  - **Cảm biến** — Cách tác nhân đọc trạng thái hiện tại của môi trường. Tác nhân du lịch của chúng ta có thể kiểm tra tình trạng phòng khách sạn hoặc giá vé máy bay.
  - **Bộ truyền động** — Cách tác nhân thực hiện hành động. Tác nhân du lịch có thể đặt phòng, gửi xác nhận hoặc hủy đặt chỗ.

![Tác nhân AI là gì?](../../../translated_images/vi/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Mô hình ngôn ngữ lớn** — Tác nhân đã tồn tại trước khi có LLM, nhưng chính LLM đã khiến các tác nhân hiện đại trở nên mạnh mẽ đến vậy. Chúng có thể hiểu ngôn ngữ tự nhiên, suy luận theo ngữ cảnh và biến yêu cầu mơ hồ của người dùng thành kế hoạch hành động cụ thể.

- **Thực hiện hành động** — Không có hệ thống tác nhân, LLM chỉ tạo ra văn bản. Trong một hệ thống tác nhân, LLM có thể thực sự *thực thi* các bước — tìm kiếm cơ sở dữ liệu, gọi API, gửi tin nhắn.

- **Quyền truy cập công cụ** — Công cụ mà tác nhân có thể sử dụng phụ thuộc vào (1) môi trường nơi nó chạy và (2) những gì nhà phát triển cấp cho nó. Tác nhân du lịch có thể tìm kiếm chuyến bay nhưng không chỉnh sửa hồ sơ khách hàng — tất cả tùy thuộc vào những gì bạn kết nối.

- **Bộ nhớ + Kiến thức** — Tác nhân có thể có bộ nhớ ngắn hạn (cuộc trò chuyện hiện tại) và bộ nhớ dài hạn (cơ sở dữ liệu khách hàng, các tương tác trước đây). Tác nhân du lịch có thể "nhớ" rằng bạn thích ghế cạnh cửa sổ.

---

### Các loại Tác nhân AI khác nhau

Không phải tác nhân nào cũng được xây dựng giống nhau. Dưới đây là phân tích các loại chính, với tác nhân đặt chuyến du lịch làm ví dụ xuyên suốt:

| **Loại tác nhân** | **Chức năng** | **Ví dụ về tác nhân du lịch** |
|---|---|---|
| **Tác nhân phản xạ đơn giản** | Tuân theo các quy tắc được lập trình sẵn — không có bộ nhớ, không lập kế hoạch. | Nhận được email phàn nàn → chuyển tiếp đến bộ phận dịch vụ khách hàng. Chỉ vậy thôi. |
| **Tác nhân phản xạ dựa trên mô hình** | Duy trì mô hình nội bộ về thế giới và cập nhật mô hình khi mọi thứ thay đổi. | Theo dõi giá vé máy bay trong quá khứ và đánh dấu các tuyến bay đột nhiên trở nên đắt đỏ. |
| **Tác nhân dựa trên mục tiêu** | Có mục tiêu và tìm cách đạt được mục tiêu đó theo từng bước. | Đặt trọn chuyến đi (vé máy bay, ô tô, khách sạn), bắt đầu từ vị trí hiện tại của bạn để đưa bạn đến điểm đến. |
| **Tác nhân dựa trên tiện ích** | Không chỉ tìm *một* giải pháp — mà tìm giải pháp *tốt nhất* bằng cách cân nhắc các đánh đổi. | Cân bằng chi phí với sự tiện lợi để tìm chuyến đi có điểm số cao nhất theo sở thích của bạn. |
| **Tác nhân học tập** | Cải thiện theo thời gian bằng cách học từ phản hồi. | Điều chỉnh các gợi ý đặt chỗ trong tương lai dựa trên kết quả khảo sát sau chuyến đi. |
| **Tác nhân phân cấp** | Một tác nhân cấp cao chia công việc thành các nhiệm vụ con và giao cho các tác nhân cấp thấp hơn. | Yêu cầu "hủy chuyến đi" được chia thành: hủy chuyến bay, hủy khách sạn, hủy xe thuê — mỗi việc do một tác nhân con xử lý. |
| **Hệ thống đa tác nhân (MAS)** | Nhiều tác nhân độc lập phối hợp (hoặc cạnh tranh) với nhau. | Hợp tác: các tác nhân riêng biệt xử lý khách sạn, chuyến bay và hoạt động giải trí. Cạnh tranh: nhiều tác nhân cạnh tranh để đặt phòng khách sạn với giá tốt nhất. |

Các nền tảng của Microsoft cũng phân loại tác nhân dựa trên việc ai điều phối — tức là logic quyết định bước tiếp theo. Các lựa chọn nền tảng này khác với những loại dựa trên hành vi ở trên: trợ lý du lịch của bạn có thể sử dụng cơ chế điều phối của Microsoft hoặc mã riêng của bạn. So sánh các lựa chọn trong [Tổng quan nhanh về các loại tác nhân của Microsoft ở Bài học 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Khi nào nên sử dụng Tác nhân AI

Chỉ vì bạn *có thể* sử dụng Tác nhân AI không có nghĩa là lúc nào bạn cũng *nên* dùng. Dưới đây là những tình huống mà tác nhân thực sự phát huy hiệu quả:

![Khi nào nên sử dụng Tác nhân AI?](../../../translated_images/vi/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Vấn đề mở** — Khi không thể lập trình sẵn các bước giải quyết vấn đề. Bạn cần LLM tự xác định hướng xử lý.
- **Quy trình nhiều bước** — Các nhiệm vụ đòi hỏi sử dụng công cụ qua nhiều lượt, chứ không chỉ tra cứu hoặc tạo nội dung một lần.
- **Cải thiện theo thời gian** — Khi bạn muốn hệ thống trở nên thông minh hơn dựa trên phản hồi của người dùng hoặc tín hiệu từ môi trường.

Chúng ta sẽ tìm hiểu sâu hơn về thời điểm nên (và *không nên*) sử dụng Tác nhân AI trong bài học **Xây dựng Tác nhân AI đáng tin cậy** ở phần sau của khóa học.

---

## Những kiến thức cơ bản về giải pháp dựa trên tác nhân

### Phát triển tác nhân

Điều đầu tiên cần làm khi xây dựng tác nhân là xác định *nó có thể làm gì* — các công cụ, hành động và hành vi của nó.

Trong khóa học này, chúng ta sử dụng **Microsoft Foundry Agent Service** làm nền tảng chính. Nền tảng này hỗ trợ:

- Các mô hình từ những nhà cung cấp như OpenAI, Mistral và Meta (Llama)
- Dữ liệu được cấp phép từ các nhà cung cấp như Tripadvisor
- Các định nghĩa công cụ OpenAPI 3.0 tiêu chuẩn hóa

### Các mẫu tác nhân

Bạn giao tiếp với LLM thông qua lời nhắc. Với tác nhân, không phải lúc nào bạn cũng có thể tự soạn từng lời nhắc — tác nhân cần thực hiện hành động qua nhiều bước. Đây là lúc **Các mẫu tác nhân** phát huy tác dụng. Đó là những chiến lược có thể tái sử dụng để nhắc và điều phối LLM theo cách có khả năng mở rộng và đáng tin cậy hơn.

Khóa học này được xây dựng xoay quanh những mẫu tác nhân phổ biến và hữu ích nhất.

### Khung tác nhân

Khung tác nhân cung cấp cho nhà phát triển các mẫu, công cụ và cơ sở hạ tầng có sẵn để xây dựng tác nhân. Chúng giúp việc sau đây dễ dàng hơn:

- Kết nối công cụ và khả năng
- Quan sát tác nhân đang làm gì (và gỡ lỗi khi xảy ra sự cố)
- Phối hợp giữa nhiều tác nhân

Trong khóa học này, chúng ta tập trung vào **Microsoft Agent Framework (MAF)** để xây dựng các tác nhân sẵn sàng đưa vào môi trường sản xuất.

---

## Mẫu mã

Trước khi chạy sổ tay Python, hãy hoàn tất [các bước thiết lập khóa học và kiểm tra đăng nhập](../00-course-setup/README.md#verify-your-setup). Chỉ cần có tài khoản Microsoft cá nhân được cấp quyền truy cập vào dự án Foundry là đủ.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Bạn có câu hỏi?

Tham gia [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) để kết nối với những người học khác, tham dự giờ tư vấn và nhận câu trả lời từ cộng đồng cho các câu hỏi về Tác nhân AI của bạn.


---

## Kiểm tra nhanh tác nhân này (Tùy chọn)

Sau khi học cách triển khai tác nhân trong [Bài học 16](../16-deploying-scalable-agents/README.md), bạn có thể thêm bước kiểm tra tình trạng nhanh sau khi triển khai cho `TravelAgent` của bài học này bằng danh mục có sẵn [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Xem [`tests/README.md`](../tests/README.md) để biết cách chạy.

---

## Bài học trước

[Thiết lập khóa học](../00-course-setup/README.md)

## Bài học tiếp theo

[Khám phá các khung tác nhân](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->