[![Giới thiệu về AI Agents](../../../translated_images/vi/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Nhấp vào hình ảnh phía trên để xem video cho bài học này)_

# Giới thiệu về AI Agents và Các Trường Hợp Sử Dụng Agent

Chào mừng bạn đến với khóa học **AI Agents cho Người Mới Bắt Đầu**! Khóa học này cung cấp cho bạn kiến thức nền tảng — và mã hoạt động thực tế — để bắt đầu xây dựng các AI Agents từ đầu.

Hãy đến chào hỏi tại <a href="https://discord.gg/kzRShWzttr" target="_blank">Cộng đồng Discord Azure AI</a> — nơi đầy những người học và nhà xây dựng AI sẵn sàng trả lời câu hỏi của bạn.

Trước khi chúng ta bước vào xây dựng, hãy đảm bảo bạn thực sự hiểu AI Agent *là gì* và khi nào thì nên sử dụng nó.

---

## Giới thiệu

Bài học này bao gồm:

- AI Agents là gì và các loại khác nhau tồn tại
- Những loại tác vụ mà AI Agents phù hợp nhất
- Các thành phần cốt lõi bạn sẽ dùng khi thiết kế một giải pháp Agentic

## Mục tiêu học tập

Sau bài học này, bạn nên có khả năng:

- Giải thích AI Agent là gì và nó khác giải pháp AI thông thường như thế nào
- Biết khi nào nên sử dụng AI Agent (và khi nào không nên)
- Phác thảo thiết kế cơ bản cho một giải pháp Agentic cho một vấn đề thực tế

---

## Định nghĩa AI Agents và Các Loại AI Agents

### AI Agents là gì?

Đây là cách đơn giản để nghĩ về nó:

> **AI Agents là các hệ thống cho phép các Mô hình Ngôn ngữ Lớn (LLMs) thực sự *làm việc* — bằng cách cung cấp cho chúng công cụ và kiến thức để tác động đến thế giới, không chỉ phản hồi các truy vấn.**

Hãy cùng phân tích kỹ hơn:

- **Hệ thống** — Một AI Agent không chỉ là một thứ duy nhất. Nó là tập hợp các phần làm việc cùng nhau. Ở cốt lõi, mỗi agent có ba thành phần:
  - **Môi trường** — Không gian mà agent làm việc. Với một đại lý đặt chỗ du lịch, đây sẽ là nền tảng đặt chỗ.
  - **Cảm biến** — Cách agent đọc trạng thái hiện tại của môi trường. Đại lý du lịch có thể kiểm tra thông tin khách sạn hoặc giá vé máy bay.
  - **Bộ thực thi** — Cách agent thực hiện hành động. Đại lý đặt phòng có thể đặt phòng, gửi xác nhận hoặc hủy đặt chỗ.

![AI Agents là gì?](../../../translated_images/vi/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Mô hình Ngôn ngữ Lớn** — Agents đã tồn tại trước khi có LLMs, nhưng LLMs là điều làm cho các agent hiện đại mạnh mẽ. Chúng có thể hiểu ngôn ngữ tự nhiên, suy luận theo ngữ cảnh, và biến yêu cầu chưa cụ thể của người dùng thành kế hoạch hành động cụ thể.

- **Thực hiện Hành động** — Không có hệ thống agent, LLM chỉ tạo ra văn bản. Trong hệ thống agent, LLM có thể thực sự *thực thi* các bước — tìm kiếm cơ sở dữ liệu, gọi API, gửi tin nhắn.

- **Truy cập Công cụ** — Công cụ mà agent có thể dùng phụ thuộc vào (1) môi trường nó hoạt động và (2) những gì nhà phát triển cho phép. Đại lý du lịch có thể tìm chuyến bay nhưng không thể sửa hồ sơ khách hàng — tất cả phụ thuộc vào cách bạn liên kết.

- **Bộ nhớ + Kiến thức** — Agents có thể có bộ nhớ ngắn hạn (cuộc trò chuyện hiện tại) và bộ nhớ dài hạn (cơ sở dữ liệu khách hàng, tương tác trước đó). Đại lý du lịch có thể "nhớ" rằng bạn thích chỗ ngồi cạnh cửa sổ.

---

### Các Loại AI Agents Khác Nhau

Không phải agent nào cũng được xây dựng giống nhau. Đây là phân loại các loại chính, lấy ví dụ đại lý đặt chuyến bay:

| **Loại Agent** | **Chức năng** | **Ví dụ Đại lý Du lịch** |
|---|---|---|
| **Simple Reflex Agents** | Tuân theo các quy tắc cứng nhắc — không bộ nhớ, không lập kế hoạch. | Nhận email khiếu nại → chuyển tiếp đến bộ phận chăm sóc khách hàng. Chỉ vậy thôi. |
| **Model-Based Reflex Agents** | Giữ một mô hình nội tại về thế giới và cập nhật khi mọi thứ thay đổi. | Theo dõi giá vé máy bay lịch sử và đánh dấu những tuyến đường bất ngờ đắt. |
| **Goal-Based Agents** | Có mục tiêu và tìm cách đạt được nó từng bước một. | Đặt toàn bộ chuyến đi (chuyến bay, xe, khách sạn) bắt đầu từ vị trí hiện tại để đến điểm đến. |
| **Utility-Based Agents** | Không chỉ tìm *một* giải pháp — mà tìm *giải pháp tốt nhất* bằng cách đánh giá các yếu tố cân nhắc. | Cân bằng chi phí và tiện lợi để tìm chuyến đi phù hợp nhất với sở thích của bạn. |
| **Learning Agents** | Cải thiện theo thời gian dựa trên phản hồi. | Điều chỉnh gợi ý đặt chỗ tương lai dựa trên kết quả khảo sát sau chuyến đi. |
| **Hierarchical Agents** | Một agent cấp cao chia công việc thành các nhiệm vụ phụ và giao cho agent cấp thấp hơn. | Yêu cầu "hủy chuyến đi" được chia thành: hủy chuyến bay, hủy khách sạn, hủy thuê xe — mỗi phần do agent phụ xử lý. |
| **Multi-Agent Systems (MAS)** | Nhiều agent độc lập làm việc cùng nhau (hoặc cạnh tranh). | Hợp tác: các agent riêng biệt xử lý khách sạn, chuyến bay, giải trí. Cạnh tranh: nhiều agent cạnh tranh để fill phòng khách sạn với giá tốt nhất. |

Các nền tảng Microsoft cũng phân loại agent dựa trên ai điều phối — logic quyết định bước tiếp theo là gì. Những lựa chọn nền tảng này khác với các loại dựa trên hành vi đã nêu trên: trợ lý du lịch của bạn có thể dùng điều phối của Microsoft hoặc mã của bạn. So sánh các lựa chọn trong [Các loại agent Microsoft trong Bài học 02](../02-explore-agentic-frameworks/README.md#các-loại-đại-lý-microsoft-trong-nháy-mắt).

---

## Khi nào sử dụng AI Agents

Chỉ vì bạn *có thể* dùng AI Agent không có nghĩa lúc nào bạn cũng *nên* dùng. Dưới đây là các tình huống mà agent thực sự phát huy tác dụng:

![Khi nào nên dùng AI Agents?](../../../translated_images/vi/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Vấn đề Mở Rộng** — Khi các bước để giải quyết không thể được lập trình sẵn. Bạn cần LLM tìm ra con đường một cách linh hoạt.
- **Quy trình Nhiều bước** — Nhiệm vụ cần dùng công cụ qua nhiều lượt, không chỉ tra cứu hoặc tạo ra một lần.
- **Cải thiện theo thời gian** — Khi bạn muốn hệ thống thông minh hơn dựa trên phản hồi hoặc tín hiệu môi trường.

Chúng ta sẽ đi sâu hơn khi nào (và khi nào *không*) dùng AI Agents trong bài học **Xây dựng AI Agents Đáng tin cậy** sau trong khóa học.

---

## Kiến thức cơ bản về Giải pháp Agentic

### Phát triển Agent

Điều đầu tiên bạn làm khi xây dựng agent là xác định *nó có thể làm gì* — công cụ, hành động và hành vi của nó.

Trong khóa học này, chúng tôi sử dụng **Dịch vụ Microsoft Foundry Agent** làm nền tảng chính. Nó hỗ trợ:

- Mô hình từ các nhà cung cấp như OpenAI, Mistral và Meta (Llama)
- Dữ liệu có giấy phép từ các nhà cung cấp như Tripadvisor
- Định nghĩa công cụ chuẩn OpenAPI 3.0

### Các mẫu Agentic

Bạn tương tác với LLM qua các prompt. Với agent, bạn không thể tự tay tạo từng prompt một cách thủ công — agent cần thực hiện hành động qua nhiều bước. Đó là lý do có **Các mẫu Agentic**. Chúng là các chiến lược tái sử dụng để gợi prompt và điều phối LLM một cách dễ mở rộng, đáng tin cậy hơn.

Khóa học này được cấu trúc quanh các mẫu agentic phổ biến và hữu ích nhất.

### Các framework Agentic

Các framework Agentic cung cấp cho nhà phát triển các mẫu sẵn có, công cụ và hạ tầng để xây dựng agent. Chúng giúp bạn dễ dàng hơn để:

- Liên kết công cụ và khả năng
- Quan sát agent đang làm gì (và gỡ lỗi khi xảy ra lỗi)
- Hợp tác giữa nhiều agent

Trong khóa học này, chúng tôi tập trung vào **Microsoft Agent Framework (MAF)** để xây dựng agent sẵn sàng sản xuất.

---

## Mẫu mã nguồn

Sẵn sàng xem nó hoạt động? Đây là mẫu mã cho bài học này:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Có câu hỏi?

Tham gia [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) để kết nối với những người học khác, tham dự giờ làm việc, và được cộng đồng giải đáp thắc mắc về AI Agent.


---

## Kiểm thử Nhanh agent này (Tùy chọn)

Khi bạn học cách triển khai agent trong [Bài học 16](../16-deploying-scalable-agents/README.md), bạn có thể thêm một kiểm tra sức khỏe nhanh sau khi triển khai cho `TravelAgent` của bài học này với catalog sẵn sàng dùng [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Xem [`tests/README.md`](../tests/README.md) để biết cách chạy.

---

## Bài học trước

[Thiết lập Khóa học](../00-course-setup/README.md)

## Bài học tiếp theo

[Khám phá Các Framework Agentic](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->