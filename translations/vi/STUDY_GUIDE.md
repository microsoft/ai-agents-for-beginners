# Tác tử AI cho người mới bắt đầu - Hướng dẫn học tập

Hãy dùng hướng dẫn này như một tài liệu đồng hành thực tế khi học khóa học. Tài liệu
không nhằm thay thế các bài học. Nó giúp bạn quyết định bắt đầu từ đâu, cần
chú ý điều gì trong từng bài và cách kết nối các ý tưởng thành một bản demo tác tử
nhỏ hoạt động được.

Nếu đây là lần đầu bạn đến đây, hãy bắt đầu đơn giản:

1. Đọc phần [Thiết lập khóa học](./00-course-setup/README.md).
2. Hoàn thành Bài 01-06 theo thứ tự.
3. Ghi nhớ một ý tưởng demo nhỏ trong khi học.
4. Sau mỗi bài, hãy tự hỏi: "Giờ tác tử của tôi có thể làm được gì mà
   trước đây không làm được?"

## Một bản demo đơn giản để ghi nhớ

Một cách hay để học về tác tử là theo đuổi một ý tưởng demo xuyên suốt khóa học.

Ví dụ demo: **một tác tử hỗ trợ khóa học**.

Người dùng hỏi:

> "Tôi muốn tìm hiểu cách tác tử sử dụng công cụ. Hãy tìm các bài học phù hợp, tóm tắt những gì
> tôi nên đọc trước và đưa cho tôi một bài thực hành ngắn."

Một chatbot thông thường có thể trả lời dựa trên những gì nó đã biết. Một tác tử có thể làm nhiều hơn:

1. **Đọc hoặc tìm kiếm các tệp của khóa học** để tìm những bài học phù hợp.
2. **Sử dụng công cụ** để lấy liên kết bài học, ví dụ hoặc tài liệu hỗ trợ.
3. **Lập kế hoạch** cho một lộ trình học ngắn thay vì đưa ra một câu trả lời dài.
4. **Sử dụng ngữ cảnh** từ cuộc trò chuyện hiện tại để tập trung vào
   mục tiêu của người học.
5. **Ghi nhớ các sở thích hữu ích** nếu ứng dụng hỗ trợ bộ nhớ.
6. **Hiển thị dấu vết, trích dẫn hoặc nhật ký** để người dùng hiểu những gì đã diễn ra.
7. **Áp dụng các biện pháp bảo vệ** trước khi thực hiện hành động rủi ro hoặc sử dụng dữ liệu nhạy cảm.

Khi học từng bài, hãy quay lại bản demo này và tự hỏi: bài học này sẽ bổ sung
khả năng mới nào?

## Bạn đang hướng tới xây dựng điều gì

Đến cuối khóa học, bạn sẽ có thể giải thích và xây dựng các hệ thống tác tử
kết hợp những thành phần sau:

| Thành phần | Ý nghĩa dễ hiểu | Trong bản demo |
|------|------------------------|-------------|
| Mô hình | Bộ máy suy luận diễn giải yêu cầu của người dùng | Hiểu rằng người học muốn tìm các bài về sử dụng công cụ |
| Công cụ | Các hàm, API, tệp, trình duyệt hoặc dịch vụ mà tác tử có thể dùng | Tìm kiếm trong repo hoặc lấy nội dung bài học |
| Tri thức | Tài liệu hoặc dữ liệu làm căn cứ cho câu trả lời | Các tệp README của khóa học và tài liệu bài học |
| Ngữ cảnh | Thông tin được đưa vào lần gọi mô hình tiếp theo | Mục tiêu của người dùng và kết quả từ công cụ |
| Bộ nhớ | Thông tin được lưu để sử dụng về sau | Người học thích các ví dụ Python thực hành |
| Lập kế hoạch | Chia mục tiêu lớn thành các bước nhỏ hơn | Tìm bài học, tóm tắt và đề xuất bài thực hành |
| Điều phối | Phân phối công việc giữa các công cụ, bước hoặc tác tử | Một bộ lập kế hoạch gọi công cụ tìm kiếm, rồi gọi bộ tóm tắt |
| Độ tin cậy | An toàn, bảo mật, đánh giá và khả năng quan sát | Ghi nhật ký các lần gọi công cụ và hỏi trước khi thực hiện hành động có tác động lớn |

## Mô hình, nhà cung cấp và đăng nhập

Hầu hết ví dụ Python trên đám mây sử dụng **Microsoft Agent Framework (MAF)** với
`FoundryChatClient` và một bản triển khai mô hình trong dự án **Microsoft Foundry** .
Mã tác tử và các công cụ chạy trong ứng dụng hoặc kernel notebook của bạn; việc gọi
`as_agent()` không tạo ra một tác tử Foundry được lưu. Một số bài học gọi Azure
OpenAI trực tiếp qua Responses API, trong khi Bài 17 chạy cục bộ với
Foundry Local. Hãy làm theo các điều kiện tiên quyết của từng bài và phần [Thiết lập khóa học](./00-course-setup/README.md).

Đối với Foundry, hãy đăng nhập bằng `az login` trong cùng môi trường với kernel Jupyter
của bạn. Tài khoản Microsoft cá nhân có đăng ký Azure được hỗ trợ;
bạn không cần tài khoản cơ quan, trường học hay một tenant mới. Dự án Foundry
phải nằm trong tenant và đăng ký đã chọn, và người dùng đã đăng nhập cần có
vai trò **Foundry User** trên dự án (trước đây là **Azure AI User**) hoặc các quyền trên mặt phẳng dữ liệu
tương đương. Phần Thiết lập khóa học giải thích cách chọn tenant,
`AZURE_TENANT_ID`tùy chọn, phân công vai trò và xác minh thiết lập.

Khóa học cố định phiên bản các phụ thuộc SDK cốt lõi trong [`requirements.txt`](../../requirements.txt).
Một số bài có điều kiện tiên quyết riêng. Ví dụ, workflow của Bài 11
minh họa việc cộng tác trong cùng tiến trình và không yêu cầu A2A SDK; hãy cài đặt
các [yêu cầu A2A tùy chọn được cố định phiên bản riêng](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
chỉ khi kết nối với một tác tử A2A từ xa.

Chọn nhà cung cấp dựa trên bài học và môi trường của bạn:

- **Microsoft Foundry** — lựa chọn đám mây chính cho các notebook agent-framework.
- **Azure OpenAI** — được một số mẫu cụ thể sử dụng trực tiếp; cài đặt endpoint và bản triển khai
  của nó tách biệt với cài đặt dự án Foundry.
- **Foundry Local** — chạy mô hình trên thiết bị thông qua API tương thích OpenAI,
  không cần dự án đám mây. Xem [Thiết lập khóa học](./00-course-setup/README.md).
- **MiniMax** — nhà cung cấp tùy chọn tương thích OpenAI cho một số mẫu.

Các mẫu của khóa học không còn sử dụng GitHub Models, dịch vụ đã ngừng hoạt động vào tháng 7 năm 2026 và
không hỗ trợ Responses API. Các ghi chú phát hành cũ vẫn có thể đề cập đến
việc chuyển đổi.

Để so sánh **các tác tử prompt Foundry**, **các tác tử được lưu trữ**, và runtime tùy chọn
**Microsoft Copilot harness** , hãy bắt đầu với [tổng quan về các loại tác tử
trong Bài 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness là một lựa chọn runtime cho tác tử prompt, không phải một loại tác tử riêng;
nó vẫn đang ở giai đoạn xem trước và không được khuyến nghị cho khối lượng công việc production.

## Chọn lộ trình học của bạn

Bạn có thể học toàn bộ khóa học theo thứ tự hoặc chuyển đến một lộ trình dựa trên điều bạn muốn
xây dựng.

| Nếu mục tiêu của bạn là... | Bắt đầu với | Sau đó học |
|-----------------------|------------|------------|
| Hiểu tác tử là gì | 01, 02, 03 | 04, 05, 06 |
| Xây dựng tác tử sử dụng công cụ | 04 | 05, 07, 14 |
| Xây dựng tác tử dựa trên RAG | 05 | 04, 06, 12 |
| Thiết kế workflow nhiều bước | 07 | 08, 09, 14 |
| Hiểu hệ thống đa tác tử | 08 | 07, 09, 11 |
| Chuẩn bị tác tử cho môi trường production | 06, 10 | 12, 13, 16, 18 |
| Triển khai và mở rộng tác tử trên Foundry | 10, 16 | 06, 13, 18 |
| Xây dựng tác tử cục bộ / ưu tiên hoạt động ngoại tuyến | 17 | 04, 05, 11 |
| Khám phá giao thức và tự động hóa trình duyệt | 11, 15 | 10, 18 |

Mẹo: nếu bạn mới làm quen với tác tử, đừng bỏ qua Bài 01-06. Các bài này cung cấp
vốn từ vựng bạn sẽ cần cho phần còn lại của khóa học.

## Hướng dẫn theo từng bài học

| Bài học | Bạn sẽ học gì | Hãy thử sau bài học |
|--------|----------------|---------------------------|
| [01 - Giới thiệu về tác tử AI](./01-intro-to-ai-agents/README.md) | Điều gì khiến tác tử khác với chatbot cơ bản. | Giải thích ý tưởng demo của bạn dưới dạng một tác tử, không chỉ là ứng dụng chat. |
| [02 - Các framework tác tử](./02-explore-agentic-frameworks/README.md) | Cách framework hỗ trợ mô hình, công cụ, trạng thái, workflow và sự khác biệt giữa các loại tác tử Microsoft. | Chọn xem bản demo của bạn cần tác tử trong cùng tiến trình, tác tử prompt được lưu, runtime harness bản xem trước hay tác tử được lưu trữ. |
| [03 - Các mẫu thiết kế tác tử](./03-agentic-design-patterns/README.md) | Các mẫu phổ biến để thiết kế hành vi tác tử. | Phác thảo hành trình người dùng trước khi viết mã. |
| [04 - Sử dụng công cụ](./04-tool-use/README.md) | Cách tác tử gọi công cụ để lấy dữ liệu hoặc thực hiện hành động. | Xác định một công cụ mà tác tử demo của bạn cần. |
| [05 - RAG tác tử](./05-agentic-rag/README.md) | Cách truy xuất giúp câu trả lời của tác tử dựa trên tài liệu hoặc dữ liệu. | Quyết định nguồn tri thức mà bản demo của bạn nên tìm kiếm. |
| [06 - Tác tử đáng tin cậy](./06-building-trustworthy-agents/README.md) | Cách bổ sung các biện pháp bảo vệ, giám sát và hành vi an toàn hơn. | Thêm một quy tắc xác định khi nào tác tử nên hỏi người dùng trước. |
| [07 - Thiết kế lập kế hoạch](./07-planning-design/README.md) | Cách tác tử chia mục tiêu lớn thành các bước nhỏ hơn. | Viết kế hoạch ba bước cho yêu cầu trong bản demo. |
| [08 - Thiết kế đa tác tử](./08-multi-agent/README.md) | Cách các quan hệ phụ thuộc tuần tự và workflow phân nhánh đồng thời/hội tụ phối hợp các tác tử chuyên biệt. | Quyết định liệu các tác tử có thể làm việc độc lập hay một tác tử phải nhận đầu ra của tác tử khác. |
| [09 - Siêu nhận thức](./09-metacognition/README.md) | Cách tác tử có thể xem xét và cải thiện đầu ra của chính mình. | Thêm bước tự kiểm tra cuối cùng trước khi tác tử trả lời. |
| [10 - Tác tử AI trong production](./10-ai-agents-production/README.md) | Những gì thay đổi khi tác tử chuyển từ demo sang production. | Liệt kê những gì bạn sẽ giám sát: chất lượng, chi phí, độ trễ, lỗi. |
| [11 - Giao thức tác tử](./11-agentic-protocols/README.md) | Cách MCP, A2A và NLWeb kết nối tác tử với công cụ, dữ liệu và các tác tử khác. Các ví dụ MCP sử dụng Python SDK 2.x hiện tại; workflow trong notebook chạy trong cùng tiến trình và các phụ thuộc A2A từ xa là tùy chọn. | Xác định nơi một giao thức tiêu chuẩn có thể đơn giản hóa việc tích hợp và phân biệt cộng tác cục bộ với giao tiếp A2A từ xa. |
| [12 - Kỹ thuật ngữ cảnh](./12-context-engineering/README.md) | Cách lựa chọn, cắt giảm, cô lập và quản lý ngữ cảnh. | Quyết định thông tin nào nên đưa vào prompt và thông tin nào nên để ngoài. |
| [13 - Bộ nhớ tác tử](./13-agent-memory/README.md) | Cách tác tử có thể lưu thông tin hữu ích qua các lần tương tác. | Chọn một sở thích an toàn mà bản demo có thể ghi nhớ. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Các khối xây dựng đặc thù của framework cho tác tử và workflow, cùng với việc lưu trữ các tác tử LangChain/LangGraph trên Microsoft Foundry. | Ánh xạ các bước trong bản demo vào các khái niệm của framework. |
| [15 - Tác tử sử dụng máy tính](./15-browser-use/README.md) | Cách tác tử tương tác với trình duyệt hoặc giao diện người dùng, bao gồm các ví dụ thực tế như Microsoft Project Opal. | Chọn một tác vụ trình duyệt vẫn cần người dùng xác nhận. |
| [16 - Triển khai tác tử có khả năng mở rộng](./16-deploying-scalable-agents/README.md) | Cách đưa tác tử từ nguyên mẫu đến bản triển khai production có khả năng mở rộng và quan sát trên Microsoft Foundry (tác tử được lưu trữ, định tuyến mô hình, bộ nhớ đệm, các cổng đánh giá, smoke test). | Liệt kê các vấn đề production mà bản demo còn cần giải quyết: lưu trữ, định tuyến, chi phí, đánh giá. |
| [17 - Tạo tác tử AI cục bộ](./17-creating-local-ai-agents/README.md) | Cách xây dựng tác tử ưu tiên cục bộ chạy hoàn toàn trên máy của bạn với Foundry Local và Qwen (công cụ cục bộ, RAG cục bộ, MCP cục bộ). | Quyết định phần nào của bản demo nên được giữ riêng tư và chạy cục bộ. |
| [18 - Bảo mật tác tử AI](./18-securing-ai-agents/README.md) | Cách giúp các hành động của tác tử dễ kiểm toán hơn và dễ phát hiện can thiệp trái phép. | Quyết định hành động nào trong bản demo nên được ghi nhật ký hoặc tạo biên nhận. |

## Xác thực tác tử đã triển khai bằng smoke test

Khi bạn triển khai tác tử (Bài 16), một **smoke test** là bước kiểm tra đầu tiên ít tốn kém nhất
để xác nhận bản triển khai thực sự có phản hồi. Repo này cung cấp các danh mục sẵn sàng chạy
trong [tests/](./tests/README.md) cho các tác tử có thể triển khai trong Bài
01, 04, 05 và 16, được kết nối với
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) trên GitHub
Action. Hãy chạy chúng từ thẻ **Actions** sau khi triển khai tác tử của bài học.
Smoke test là cổng kiểm tra đầu tiên — việc đánh giá ngoại tuyến và trực tuyến (Bài 10 và 16)
cho bạn biết tác tử *tốt* đến mức nào.

## Các ý tưởng chính bằng ngôn ngữ dễ hiểu cho người mới

### Công cụ

Công cụ là thứ mà tác tử có thể gọi để thực hiện công việc bên ngoài mô hình. Một công cụ tốt
có tên rõ ràng, nhiệm vụ cụ thể, đầu vào có kiểu, đầu ra có thể dự đoán và cách
xử lý lỗi an toàn.

Đối với bản demo hỗ trợ khóa học, công cụ có thể là:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG và tri thức

RAG giúp tác tử trả lời dựa trên tài liệu nguồn thay vì phỏng đoán. Trong
khóa học này, tài liệu nguồn có thể là README của bài học, mẫu mã hoặc các
tài nguyên bên ngoài được liên kết từ bài học.

Sử dụng RAG khi câu trả lời cần dựa trên tài liệu, dữ liệu hoặc các
tệp dự án hiện tại.

### Lập kế hoạch

Lập kế hoạch hữu ích khi yêu cầu có nhiều hơn một bước. Hãy giữ kế hoạch ngắn gọn và
đủ rõ ràng để nhà phát triển hoặc người dùng có thể kiểm tra.

Đối với bản demo, một kế hoạch có thể là:

1. Tìm các bài học liên quan đến việc sử dụng công cụ.
2. Tóm tắt những bài học phù hợp nhất.
3. Đề xuất một bài thực hành.

### Ngữ cảnh

Ngữ cảnh là những gì mô hình nhìn thấy tại thời điểm hiện tại. Quá ít ngữ cảnh có thể khiến tác tử
bỏ sót chi tiết quan trọng. Quá nhiều ngữ cảnh có thể khiến tác tử chậm hơn, tốn kém hơn
hoặc dễ bị nhầm lẫn hơn.

Kỹ thuật ngữ cảnh tốt có nghĩa là chọn đúng thông tin cho lần gọi mô hình
tiếp theo.

### Bộ nhớ

Bộ nhớ là thông tin được lưu để dùng về sau. Đừng lưu mọi thứ. Chỉ lưu thông tin
khi nó hữu ích, an toàn và dễ cập nhật hoặc xóa.

Ví dụ, việc ghi nhớ "người học thích các ví dụ Python" có thể hữu ích.
Thường thì không nên ghi nhớ dữ liệu cá nhân nhạy cảm.

### Đánh giá và khả năng quan sát

Đánh giá đặt câu hỏi: tác tử có làm đúng việc không?

Khả năng quan sát đặt câu hỏi: chúng ta có thể thấy việc đó diễn ra như thế nào không?

Với các tác tử trong môi trường thực tế, hãy theo dõi các lệnh gọi mô hình, lệnh gọi công cụ, ngữ cảnh được truy xuất,
độ trễ, chi phí, lỗi và phản hồi của người dùng.

### Niềm tin và bảo mật

Tác tử đáng tin cậy cần nhiều hơn một prompt hữu ích. Hãy sử dụng công cụ với quyền tối thiểu,
yêu cầu con người phê duyệt các hành động có tác động lớn, che giấu dữ liệu khi cần thiết và ghi nhật ký hoặc
lưu biên nhận cho các hành động cần được kiểm toán.

## Quy trình ôn tập 15 phút

Hãy áp dụng quy trình này sau mỗi bài học:

1. **Tóm tắt bài học trong một câu.**
2. **Nêu khả năng mới của tác tử.** Ví dụ: sử dụng công cụ, truy xuất,
   lập kế hoạch, bộ nhớ, khả năng quan sát hoặc bảo mật.
3. **Thêm khả năng đó vào bản demo trợ lý khóa học.** Giờ đây bản demo thay đổi như thế nào?
4. **Tìm rủi ro.** Điều gì có thể xảy ra nếu khả năng này bị sử dụng sai mục đích?
5. **Viết một câu hỏi kiểm thử.** Bạn sẽ kiểm tra thế nào để đảm bảo tác tử hoạt động tốt?

## Tự kiểm tra nhanh

Trước khi tiếp tục, hãy thử trả lời những câu hỏi sau:

1. Tác tử có thể tự làm được điều gì mà chatbot thông thường không thể?
2. Tác tử của bạn cần công cụ nào trước tiên, và tại sao?
3. Nguồn kiến thức nào nên làm căn cứ cho câu trả lời của tác tử?
4. Nên đưa ngữ cảnh nào vào lệnh gọi mô hình tiếp theo?
5. Tác tử nên ghi nhớ điều gì, và nên tránh lưu trữ điều gì?
6. Khi nào tác tử nên yêu cầu con người phê duyệt?
7. Những nhật ký, dấu vết hoặc biên nhận nào sẽ giúp bạn gỡ lỗi hoặc kiểm toán tác tử sau này?

## Bài tập tổng kết được đề xuất

Cuối khóa học, hãy xây dựng một tác tử nhỏ giúp người học điều hướng kho lưu trữ này.


Phiên bản tối thiểu:

- Nhận một chủ đề từ người dùng.
- Tìm các bài học phù hợp nhất.
- Tóm tắt nội dung nên đọc trước.
- Đề xuất một bài thực hành.
- Cho biết những tệp bài học hoặc liên kết nào đã được sử dụng.

Phiên bản mở rộng:

- Ghi nhớ ngôn ngữ lập trình mà người học ưa thích.
- Lập một kế hoạch đơn giản trước khi trả lời.
- Thêm bước tự kiểm tra trước khi đưa ra câu trả lời cuối cùng.
- Ghi nhật ký các lệnh gọi công cụ và nguồn được truy xuất.
- Yêu cầu xác nhận trước khi mở trình duyệt hoặc thực hiện tác vụ tự động hóa giao diện người dùng.

Đây là một cách nhỏ nhưng thực tế để thực hành công cụ, RAG, lập kế hoạch,
ngữ cảnh, bộ nhớ, khả năng quan sát và niềm tin trong một dự án.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->