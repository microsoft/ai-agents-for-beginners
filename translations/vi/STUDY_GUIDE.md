# Hướng dẫn học tập dành cho người mới bắt đầu về AI Agents

Hãy dùng hướng dẫn này như một tài liệu đồng hành thực tế trong khi bạn học khóa học. Hướng dẫn
này không nhằm thay thế các bài học. Nó giúp bạn quyết định nên bắt đầu từ đâu, cần
tìm hiểu điều gì trong mỗi bài học và cách kết nối các ý tưởng để xây dựng một bản demo agent nhỏ
.

Nếu đây là lần đầu bạn học khóa này, hãy bắt đầu đơn giản:

1. Đọc [Thiết lập khóa học](./00-course-setup/README.md).
2. Hoàn thành lần lượt các Bài 01-06.
3. Trong lúc học, hãy luôn nghĩ đến một ý tưởng demo nhỏ.
4. Sau mỗi bài học, hãy tự hỏi: “Giờ agent của mình có thể làm được điều gì mà trước đây nó
   chưa làm được?”

## Một bản demo đơn giản để luôn ghi nhớ

Một cách hay để tìm hiểu về agent là theo dõi một ý tưởng demo xuyên suốt khóa học.

Ví dụ về bản demo: **một agent trợ lý khóa học**.

Người dùng hỏi:

> “Tôi muốn tìm hiểu cách agent sử dụng công cụ. Hãy tìm các bài học phù hợp, tóm tắt những gì
> tôi nên đọc trước và giao cho tôi một bài tập thực hành ngắn.”

Một chatbot thông thường có thể trả lời dựa trên những gì nó đã biết. Agent có thể làm nhiều hơn:

1. **Đọc hoặc tìm kiếm các tệp khóa học** để tìm các bài học phù hợp.
2. **Sử dụng công cụ** để lấy liên kết bài học, ví dụ hoặc tài liệu hỗ trợ.
3. **Lập kế hoạch** cho một lộ trình học ngắn thay vì đưa ra một câu trả lời dài.
4. **Sử dụng ngữ cảnh** từ cuộc trò chuyện hiện tại để tập trung vào
   mục tiêu của người học.
5. **Ghi nhớ các tùy chọn hữu ích** nếu ứng dụng hỗ trợ bộ nhớ.
6. **Hiển thị dấu vết, trích dẫn hoặc nhật ký** để người dùng hiểu được những gì đã xảy ra.
7. **Áp dụng các rào chắn an toàn** trước khi thực hiện hành động rủi ro hoặc sử dụng dữ liệu nhạy cảm.

Khi học từng bài, hãy quay lại với bản demo này và tự hỏi: bài học này sẽ bổ sung khả năng
mới nào?

## Bạn sẽ hướng tới việc xây dựng gì

Cuối khóa học, bạn sẽ có thể giải thích và xây dựng các hệ thống agent
kết hợp những thành phần sau:

| Thành phần | Ý nghĩa dễ hiểu | Trong bản demo |
|------|------------------------|-------------|
| Mô hình | Công cụ suy luận diễn giải yêu cầu của người dùng | Hiểu rằng người học muốn tìm các bài học về sử dụng công cụ |
| Công cụ | Hàm, API, tệp, trình duyệt hoặc dịch vụ mà agent có thể sử dụng | Tìm kiếm trong repo hoặc truy xuất nội dung bài học |
| Tri thức | Tài liệu hoặc dữ liệu dùng làm căn cứ cho câu trả lời | Các tệp README và tài liệu bài học của khóa học |
| Ngữ cảnh | Thông tin được đưa vào lần gọi mô hình tiếp theo | Mục tiêu của người dùng và kết quả từ công cụ |
| Bộ nhớ | Thông tin được lưu để sử dụng sau này | Người học thích các ví dụ Python thực hành |
| Lập kế hoạch | Chia một mục tiêu lớn thành các bước nhỏ hơn | Tìm bài học, tóm tắt và đề xuất bài thực hành |
| Điều phối | Phân tuyến công việc qua các công cụ, bước hoặc agent | Một bộ lập kế hoạch gọi công cụ tìm kiếm, rồi đến bộ tóm tắt |
| Độ tin cậy | An toàn, bảo mật, đánh giá và khả năng quan sát | Ghi nhật ký các lần gọi công cụ và hỏi ý kiến trước khi thực hiện hành động có tác động lớn |

## Mô hình, nhà cung cấp và đăng nhập

Hầu hết các ví dụ Python trên đám mây đều sử dụng **Microsoft Agent Framework (MAF)** cùng với
`FoundryChatClient` và một bản triển khai mô hình trong một dự án **Microsoft Foundry** .
Mã agent và công cụ chạy trong ứng dụng hoặc kernel notebook của bạn; việc gọi
`as_agent()` không tạo ra một agent Foundry đã lưu. Một số bài học gọi trực tiếp Azure
OpenAI thông qua Responses API, trong khi Bài 17 chạy cục bộ với
Foundry Local. Hãy làm theo các điều kiện tiên quyết của từng bài học và [Thiết lập khóa học](./00-course-setup/README.md).

Đối với Foundry, hãy đăng nhập bằng `az login` trong cùng môi trường với
kernel Jupyter của bạn. Có hỗ trợ tài khoản Microsoft cá nhân kèm gói đăng ký Azure;
bạn không cần tài khoản cơ quan hoặc trường học hay một tenant mới. Dự án Foundry
phải thuộc tenant và gói đăng ký đã chọn, đồng thời người dùng đã đăng nhập cần có
vai trò **Foundry User** hoặc (trước đây là **Azure AI User**) hoặc quyền data-plane tương đương
trên dự án. Tài liệu Thiết lập khóa học giải thích cách chọn tenant, tùy chọn
`AZURE_TENANT_ID`gán vai trò và xác minh thiết lập.

Khóa học ghim các phần phụ thuộc SDK cốt lõi trong [`requirements.txt`](../../requirements.txt).
Một số bài học có các điều kiện tiên quyết riêng. Ví dụ, quy trình làm việc trong Bài 11
minh họa sự cộng tác trong cùng tiến trình và không yêu cầu A2A SDK; chỉ cài đặt
các phần phụ thuộc A2A tùy chọn được ghim riêng [các yêu cầu A2A tùy chọn](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
khi kết nối với một agent A2A từ xa.

Hãy chọn nhà cung cấp dựa trên bài học và môi trường của bạn:

- **Microsoft Foundry** — lộ trình đám mây chính dành cho các notebook agent-framework.
- **Azure OpenAI** — được một số mẫu cụ thể sử dụng trực tiếp; endpoint và thiết lập
  bản triển khai của dịch vụ này tách biệt với thiết lập dự án Foundry.
- **Foundry Local** — chạy mô hình trên thiết bị thông qua API tương thích với OpenAI,
  không cần dự án đám mây. Xem [Thiết lập khóa học](./00-course-setup/README.md).
- **MiniMax** — nhà cung cấp tùy chọn tương thích với OpenAI cho một số mẫu được chọn.

Các mẫu trong khóa học hiện không còn sử dụng GitHub Models, dịch vụ đã ngừng hoạt động vào tháng 7 năm 2026 và
không hỗ trợ Responses API. Ghi chú phát hành trước đây vẫn có thể đề cập đến
quá trình chuyển đổi.

Để so sánh **các prompt agent của Foundry**, **agent được lưu trữ**, và
**môi trường chạy Microsoft Copilot harness** tùy chọn, hãy bắt đầu với [tổng quan về các loại agent trong Bài 02
các loại agent](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness là một lựa chọn môi trường chạy cho prompt agent, không phải một loại agent riêng;
tính năng này vẫn đang ở giai đoạn xem trước và không được khuyến nghị cho khối lượng công việc sản xuất.

## Chọn lộ trình học tập

Bạn có thể học toàn bộ khóa học theo thứ tự hoặc chuyển đến một lộ trình dựa trên điều bạn muốn
xây dựng.

| Nếu mục tiêu của bạn là... | Hãy bắt đầu với | Sau đó học |
|-----------------------|------------|------------|
| Hiểu agent là gì | 01, 02, 03 | 04, 05, 06 |
| Xây dựng agent sử dụng công cụ | 04 | 05, 07, 14 |
| Xây dựng agent dựa trên RAG | 05 | 04, 06, 12 |
| Thiết kế quy trình làm việc nhiều bước | 07 | 08, 09, 14 |
| Hiểu các hệ thống đa agent | 08 | 07, 09, 11 |
| Chuẩn bị agent cho môi trường sản xuất | 06, 10 | 12, 13, 16, 18 |
| Triển khai và mở rộng quy mô agent trên Foundry | 10, 16 | 06, 13, 18 |
| Xây dựng agent cục bộ / ưu tiên hoạt động ngoại tuyến | 17 | 04, 05, 11 |
| Tìm hiểu giao thức và tự động hóa trình duyệt | 11, 15 | 10, 18 |

Mẹo: nếu bạn mới làm quen với agent, đừng bỏ qua các Bài 01-06. Những bài này cung cấp
các thuật ngữ bạn sẽ cần trong phần còn lại của khóa học.

## Hướng dẫn từng bài học

| Bài học | Nội dung bạn học | Thử làm việc này sau bài học |
|--------|----------------|---------------------------|
| [01 - Giới thiệu về AI Agents](./01-intro-to-ai-agents/README.md) | Điều gì khiến agent khác với chatbot cơ bản. | Mô tả ý tưởng demo của bạn như một agent, không chỉ là ứng dụng trò chuyện. |
| [02 - Các framework agent](./02-explore-agentic-frameworks/README.md) | Cách các framework hỗ trợ mô hình, công cụ, trạng thái, quy trình làm việc và sự khác biệt giữa các loại agent của Microsoft. | Chọn xem bản demo của bạn cần agent trong cùng tiến trình, prompt agent đã lưu, môi trường chạy harness đang xem trước hay agent được lưu trữ. |
| [03 - Các mẫu thiết kế agent](./03-agentic-design-patterns/README.md) | Các mẫu phổ biến để thiết kế hành vi của agent. | Phác thảo hành trình người dùng trước khi viết mã. |
| [04 - Sử dụng công cụ](./04-tool-use/README.md) | Cách agent gọi công cụ để lấy dữ liệu hoặc thực hiện hành động. | Xác định một công cụ mà agent trong bản demo của bạn cần. |
| [05 - RAG cho agent](./05-agentic-rag/README.md) | Cách truy xuất giúp câu trả lời của agent dựa trên tài liệu hoặc dữ liệu. | Quyết định nguồn tri thức nào mà bản demo của bạn nên tìm kiếm. |
| [06 - Agent đáng tin cậy](./06-building-trustworthy-agents/README.md) | Cách bổ sung rào chắn an toàn, giám sát và hành vi an toàn hơn. | Thêm một quy tắc xác định khi nào agent nên hỏi người dùng trước. |
| [07 - Thiết kế lập kế hoạch](./07-planning-design/README.md) | Cách agent chia mục tiêu lớn thành các bước nhỏ hơn. | Viết kế hoạch ba bước cho yêu cầu trong bản demo của bạn. |
| [08 - Thiết kế đa agent](./08-multi-agent/README.md) | Cách các phụ thuộc tuần tự và quy trình phân nhánh đồng thời/rồi hội tụ điều phối các agent chuyên biệt. | Quyết định xem các agent có thể hoạt động độc lập hay một agent phải nhận đầu ra của agent khác. |
| [09 - Siêu nhận thức](./09-metacognition/README.md) | Cách agent có thể xem xét và cải thiện đầu ra của chính mình. | Thêm bước tự kiểm tra cuối cùng trước khi agent trả lời. |
| [10 - AI Agents trong môi trường sản xuất](./10-ai-agents-production/README.md) | Điều gì thay đổi khi agent chuyển từ bản demo sang môi trường sản xuất. | Liệt kê những gì bạn sẽ giám sát: chất lượng, chi phí, độ trễ, lỗi. |
| [11 - Giao thức cho agent](./11-agentic-protocols/README.md) | Cách MCP, A2A và NLWeb kết nối agent với công cụ, dữ liệu và các agent khác. Các ví dụ MCP sử dụng Python SDK 2.x hiện hành; quy trình làm việc trong notebook chạy trong cùng tiến trình, còn các phần phụ thuộc A2A từ xa là tùy chọn. | Xác định vị trí mà một giao thức tiêu chuẩn có thể đơn giản hóa việc tích hợp, đồng thời phân biệt sự cộng tác cục bộ với giao tiếp A2A từ xa. |
| [12 - Kỹ thuật ngữ cảnh](./12-context-engineering/README.md) | Cách lựa chọn, rút gọn, cô lập và quản lý ngữ cảnh. | Quyết định nội dung nào nên đưa vào prompt và nội dung nào nên để bên ngoài. |
| [13 - Bộ nhớ của agent](./13-agent-memory/README.md) | Cách agent lưu thông tin hữu ích qua nhiều lần tương tác. | Chọn một tùy chọn an toàn mà bản demo của bạn có thể ghi nhớ. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Các khối xây dựng dành riêng cho framework để tạo agent và quy trình làm việc, cùng với khả năng lưu trữ các agent LangChain/và LangGraph trên Microsoft Foundry. | Ánh xạ các bước trong bản demo của bạn sang các khái niệm của framework. |
| [15 - Agent sử dụng máy tính](./15-browser-use/README.md) | Cách agent tương tác với trình duyệt hoặc giao diện người dùng, bao gồm các ví dụ thực tế như Microsoft Project Opal. | Chọn một tác vụ trình duyệt vẫn cần người dùng xác nhận. |
| [16 - Triển khai agent có khả năng mở rộng](./16-deploying-scalable-agents/README.md) | Cách đưa agent từ nguyên mẫu đến bản triển khai sản xuất có khả năng mở rộng và quan sát được trên Microsoft Foundry (agent được lưu trữ, định tuyến mô hình, bộ nhớ đệm, cổng đánh giá, kiểm thử khói). | Liệt kê những vấn đề trong môi trường sản xuất mà bản demo của bạn vẫn cần giải quyết: lưu trữ, định tuyến, chi phí, đánh giá. |
| [17 - Tạo AI Agents cục bộ](./17-creating-local-ai-agents/README.md) | Cách xây dựng agent ưu tiên chạy cục bộ hoàn toàn trên máy của bạn bằng Foundry Local và Qwen (công cụ cục bộ, RAG cục bộ, MCP cục bộ). | Quyết định phần nào trong bản demo nên được giữ riêng tư và chạy cục bộ. |
| [18 - Bảo mật AI Agents](./18-securing-ai-agents/README.md) | Cách giúp các hành động của agent dễ kiểm tra hơn và có thể phát hiện việc can thiệp. | Quyết định những hành động nào trong bản demo cần được ghi nhật ký hoặc cấp biên nhận. |

## Xác thực agent đã triển khai bằng kiểm thử khói

Khi triển khai một agent (Bài 16), một **kiểm thử khói** là bước kiểm tra đầu tiên ít tốn kém nhất để
xác nhận rằng bản triển khai thực sự trả lời. Repo này cung cấp các danh mục sẵn sàng chạy
trong [tests/](./tests/README.md) dành cho các agent có thể triển khai trong Bài
01, 04, 05 và 16, được kết nối với
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Hãy chạy chúng từ thẻ **Actions** sau khi triển khai agent của bài học.
Kiểm thử khói là cổng kiểm tra đầu tiên — đánh giá ngoại tuyến và trực tuyến trong (Bài 10 và 16)
sẽ cho bạn biết *agent hoạt động* tốt đến mức nào.

## Các ý chính được giải thích đơn giản

### Công cụ

Công cụ là thứ mà agent có thể gọi để thực hiện công việc bên ngoài mô hình. Một công cụ tốt
có tên rõ ràng, nhiệm vụ cụ thể, đầu vào có kiểu, đầu ra dễ dự đoán và cách xử lý lỗi
an toàn.

Trong bản demo trợ lý khóa học, một công cụ có thể là:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG và tri thức

RAG giúp agent trả lời dựa trên tài liệu nguồn thay vì đoán mò. Trong
khóa học này, tài liệu nguồn có thể là các tệp README của bài học, mẫu mã hoặc tài nguyên bên ngoài
được liên kết trong các bài học.

Hãy dùng RAG khi câu trả lời cần dựa trên tài liệu, dữ liệu hoặc các tệp dự án
hiện tại.

### Lập kế hoạch

Lập kế hoạch rất hữu ích khi yêu cầu có nhiều hơn một bước. Hãy giữ kế hoạch ngắn gọn và
đủ rõ ràng để nhà phát triển hoặc người dùng có thể xem xét.

Trong bản demo, kế hoạch có thể là:

1. Tìm các bài học liên quan đến việc sử dụng công cụ.
2. Tóm tắt những bài học phù hợp nhất.
3. Đề xuất một bài tập thực hành.

### Ngữ cảnh

Ngữ cảnh là những gì mô hình nhìn thấy ngay lúc này. Quá ít ngữ cảnh có thể khiến agent
bỏ sót các chi tiết quan trọng. Quá nhiều ngữ cảnh có thể khiến agent chậm hơn, tốn kém hơn
hoặc dễ bị nhầm lẫn hơn.

Kỹ thuật ngữ cảnh tốt là chọn đúng thông tin cho lần gọi mô hình
tiếp theo.

### Bộ nhớ

Bộ nhớ là thông tin được lưu để dùng sau này. Đừng lưu mọi thứ. Chỉ lưu thông tin
khi thông tin đó hữu ích, an toàn và dễ cập nhật hoặc xóa.

Ví dụ, ghi nhớ “người học thích các ví dụ Python” có thể hữu ích.
Thông thường, không nên ghi nhớ dữ liệu cá nhân nhạy cảm.

### Đánh giá và khả năng quan sát

Đánh giá đặt câu hỏi: tác nhân có làm đúng việc không?

Khả năng quan sát đặt câu hỏi: chúng ta có thể thấy sự việc diễn ra như thế nào không?

Với các tác nhân trong môi trường sản xuất, hãy theo dõi các lệnh gọi mô hình, lệnh gọi công cụ, ngữ cảnh được truy xuất,
độ trễ, chi phí, lỗi và phản hồi của người dùng.

### Độ tin cậy và bảo mật

Để đáng tin cậy, tác nhân cần nhiều hơn một lời nhắc hữu ích. Hãy dùng các công cụ với quyền tối thiểu,
yêu cầu con người phê duyệt các hành động có tác động lớn, ẩn dữ liệu khi cần và lưu nhật ký hoặc
biên nhận cho các hành động cần được kiểm toán.

## Quy trình ôn tập 15 phút

Hãy thực hiện quy trình này sau mỗi bài học:

1. **Tóm tắt bài học trong một câu.**
2. **Nêu khả năng mới của tác nhân.** Ví dụ: sử dụng công cụ, truy xuất,
   lập kế hoạch, bộ nhớ, khả năng quan sát hoặc bảo mật.
3. **Thêm khả năng đó vào bản demo trợ lý khóa học.** Bản demo thay đổi như thế nào?
4. **Tìm rủi ro.** Điều gì có thể xảy ra nếu khả năng này bị sử dụng sai mục đích?
5. **Viết một câu hỏi kiểm thử.** Bạn sẽ kiểm tra thế nào để đảm bảo tác nhân hoạt động tốt?

## Tự kiểm tra nhanh

Trước khi tiếp tục, hãy thử trả lời những câu hỏi sau:

1. Tác nhân có thể làm gì mà chatbot thông thường không thể tự làm?
2. Tác nhân của bạn cần công cụ nào trước tiên, và vì sao?
3. Nguồn kiến thức nào nên làm cơ sở cho câu trả lời của tác nhân?
4. Nên đưa ngữ cảnh nào vào lệnh gọi mô hình tiếp theo?
5. Tác nhân nên ghi nhớ điều gì và nên tránh lưu trữ điều gì?
6. Khi nào tác nhân nên yêu cầu con người phê duyệt?
7. Những nhật ký, dấu vết hoặc biên nhận nào sẽ giúp bạn gỡ lỗi hoặc kiểm toán tác nhân sau này?

## Bài tập tổng kết gợi ý

Cuối khóa học, hãy xây dựng một tác nhân nhỏ giúp người học khám phá
kho lưu trữ này.

Phiên bản tối thiểu:

- Nhận một chủ đề từ người dùng.
- Tìm các bài học liên quan nhất.
- Tóm tắt nội dung nên đọc trước.
- Đề xuất một bài thực hành thực tế.
- Cho biết những tệp bài học hoặc liên kết nào đã được sử dụng.

Phiên bản mở rộng:

- Ghi nhớ ngôn ngữ lập trình mà người học ưa thích.
- Lập một kế hoạch đơn giản trước khi trả lời.
- Thêm bước tự kiểm tra trước câu trả lời cuối cùng.
- Ghi nhật ký các lệnh gọi công cụ và nguồn được truy xuất.
- Yêu cầu xác nhận trước khi thực hiện các tác vụ mở trình duyệt hoặc tự động hóa giao diện người dùng.

Bài tập này mang đến cho bạn một cách thực hành nhỏ nhưng thực tế về công cụ, RAG, lập kế hoạch,
ngữ cảnh, bộ nhớ, khả năng quan sát và độ tin cậy trong cùng một dự án.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->