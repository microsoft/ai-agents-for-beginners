# Triển khai tác tử có khả năng mở rộng bằng Microsoft Foundry

![Triển khai tác tử có khả năng mở rộng](../../../translated_images/vi/lesson-16-thumbnail.d78cace536bc5d50.webp)

Đến thời điểm này trong khóa học, bạn đã xây dựng các tác tử chạy trên máy tính xách tay, bên trong sổ tay, được điều khiển bằng `az login` và một vài biến môi trường. Đó chính xác là cách phù hợp để học. Nhưng đó không phải cách phù hợp để vận hành một tác tử mà hàng nghìn khách hàng phụ thuộc vào lúc 3 giờ sáng.

Bài học này nói về khoảng cách giữa “chạy được trên máy tôi” và “chạy ổn định, với chi phí hợp lý trong môi trường sản xuất”. Chúng ta thu hẹp khoảng cách đó bằng cách sử dụng **Microsoft Foundry** và **Microsoft Foundry Agent Service**, và thực hiện điều đó bằng cách xây dựng một tác tử hỗ trợ khách hàng thực tế có công cụ, khả năng truy xuất, bộ nhớ, đánh giá và giám sát.

## Giới thiệu

Bài học này sẽ đề cập đến:

- Sự khác nhau giữa một **tác tử nguyên mẫu** và một **tác tử được triển khai**, và lý do vì sao quá trình chuyển đổi chủ yếu liên quan đến mọi thứ *xung quanh* mô hình.
- **Các mẫu triển khai** cho tác tử: lưu trữ phía máy khách, lưu trữ phía dịch vụ (Hosted Agents), và điều phối theo quy trình.
- Vòng đời **của tác tử** trên Microsoft Foundry — tạo, lập phiên bản, triển khai, đánh giá, quan sát, ngừng hoạt động.
- **Chiến lược mở rộng quy mô**: định tuyến mô hình, bộ nhớ đệm, xử lý đồng thời và thiết kế phi trạng thái.
- **Khả năng quan sát** với OpenTelemetry và tính năng truy vết của Foundry.
- **Tối ưu chi phí** thông qua lựa chọn mô hình, định tuyến và các cổng đánh giá.
- **Các cân nhắc dành cho doanh nghiệp**: quản trị, phê duyệt của con người và vận hành an toàn máy chủ MCP trong môi trường sản xuất.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Chọn mẫu triển khai phù hợp cho khối lượng công việc của một tác tử cụ thể.
- Triển khai tác tử lên Microsoft Foundry Agent Service để tác tử được lập phiên bản, quản trị và có thể quan sát.
- Thêm khả năng truy vết cho tác tử và thiết lập quy trình đánh giá chạy trước mỗi lần phát hành.
- Áp dụng định tuyến mô hình và bộ nhớ đệm để kiểm soát độ trễ và chi phí ở quy mô lớn.
- Thêm cổng phê duyệt của con người cho các hành động rủi ro cao và tích hợp máy chủ MCP theo cách an toàn cho môi trường sản xuất.

## Điều kiện tiên quyết

Bài học này giả định bạn đã hoàn thành các bài học trước và cảm thấy thoải mái với:

- Xây dựng tác tử bằng [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Bài học 14).
- [Sử dụng công cụ](../04-tool-use/README.md) (Bài học 4) và [RAG tác tử](../05-agentic-rag/README.md) (Bài học 5).
- [Bộ nhớ tác tử](../13-agent-memory/README.md) (Bài học 13) và [Các giao thức tác tử / MCP](../11-agentic-protocols/README.md) (Bài học 11).
- [Khả năng quan sát và đánh giá](../10-ai-agents-production/README.md) (Bài học 10) — bài học này tiếp nối trực tiếp nội dung đó.

Bạn cũng sẽ cần:

- Một **gói đăng ký Azure** và một **dự án Microsoft Foundry** có ít nhất một mô hình trò chuyện đã triển khai.
- Azure CLI **đã đăng nhập vào thư mục của dự án, với vai trò** được cấp trong dự án **Foundry User** . Hãy làm theo [các bước thiết lập khóa học và kiểm tra đăng nhập](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ và các gói trong kho lưu trữ [`requirements.txt`](../../../requirements.txt).

Một bản triển khai và dữ liệu chính sách trong bộ nhớ là đủ cho toàn bộ sổ tay. Để thử hai tầng định tuyến, hãy đặt `AZURE_AI_SMALL_MODEL` và `AZURE_AI_LARGE_MODEL` thành tên triển khai thực tế trong cùng một dự án, chẳng hạn như `gpt-6-luna` cho tầng nhỏ và `gpt-5-mini` cho tầng lớn. Hãy kiểm tra [lịch ngừng cung cấp mô hình Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) trước khi chọn. Nếu dùng Azure AI Search tùy chọn, hãy cung cấp cả hai `AZURE_SEARCH_SERVICE_ENDPOINT` và khóa truy vấn chỉ đọc trong `AZURE_SEARCH_API_KEY`. Chỉ mục hiện có (`contoso-policies`, hoặc `AZURE_SEARCH_INDEX_NAME`) phải chứa văn bản chính sách có thể tìm kiếm và trả về nội dung đó trong trường có thể truy xuất `content` . Sổ tay truy vấn chỉ mục; sổ tay không tạo hoặc nạp dữ liệu vào chỉ mục.

## Từ nguyên mẫu đến môi trường sản xuất: Điều gì thực sự thay đổi

Tác tử nguyên mẫu và tác tử sản xuất có chung vòng lặp cốt lõi — suy luận, gọi công cụ, phản hồi. Điều thay đổi là mọi thứ bao quanh vòng lặp đó. Mô hình có thể chỉ chiếm 20% của một tác tử sản xuất; 80% còn lại là khung vận hành.

| Khía cạnh | Nguyên mẫu | Môi trường sản xuất |
| --- | --- | --- |
| **Lưu trữ** | Chạy trong sổ tay của bạn | Chạy dưới dạng dịch vụ được lưu trữ, có lập phiên bản và triển khai theo từng đợt |
| **Danh tính** | Mã thông báo `az login` của bạn | Danh tính được quản lý với RBAC có phạm vi giới hạn |
| **Trạng thái** | Lưu trong bộ nhớ, mất khi khởi động lại | Được lưu trữ bên ngoài (kho lưu trữ luồng, dịch vụ bộ nhớ) |
| **Lỗi** | Bạn thấy dấu vết ngăn xếp | Thử lại, phương án dự phòng, hàng đợi thư lỗi, cảnh báo |
| **Chi phí** | “Chỉ tốn vài xu” | Được theo dõi theo từng yêu cầu, định tuyến, lưu vào bộ nhớ đệm, lập ngân sách |
| **Chất lượng** | Bạn tự xem xét đầu ra | Được đánh giá tự động trước mỗi lần phát hành |
| **Độ tin cậy** | Bạn phê duyệt mọi hành động | Chính sách + có con người tham gia quy trình đối với các hành động rủi ro |

Hãy ghi nhớ bảng này. Mỗi phần bên dưới tương ứng với một hàng trong bảng.

## Các mẫu triển khai tác tử

Có ba mẫu bạn sẽ sử dụng, thường là kết hợp với nhau.

Trước khi chọn môi trường chạy trong sản xuất, hãy so sánh [các loại tác tử của Microsoft qua phần tổng quan trong Bài học 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Chọn tác tử prompt Foundry khi mô hình, hướng dẫn và công cụ là đủ; hoặc chọn tác tử được lưu trữ khi bạn cần framework, trạng thái, middleware hoặc điều phối nhiều tác tử của riêng mình. Tác tử prompt có bộ điều phối Microsoft Copilot (bản xem trước) bổ sung khả năng quản lý quy trình nhiều bước với tệp, công cụ và kỹ năng, nhưng Microsoft không khuyến nghị sử dụng bản xem trước này cho khối lượng công việc sản xuất. Bộ điều phối là lựa chọn môi trường chạy cho tác tử prompt, không phải một loại tác tử riêng.

### 1. Tác tử được lưu trữ phía máy khách

Đối tượng tác tử nằm bên trong *ứng dụng* của bạn. Mã của bạn gọi trực tiếp nhà cung cấp mô hình; vòng lặp suy luận chạy trong dịch vụ của bạn. Đây là cách thực hiện trong mọi bài học trước.

- **Sử dụng khi** bạn cần toàn quyền kiểm soát vòng lặp, middleware tùy chỉnh hoặc muốn nhúng tác tử vào một phần phụ trợ hiện có.
- **Đánh đổi**: bạn tự chịu trách nhiệm về khả năng mở rộng, trạng thái và khả năng phục hồi.

### 2. Tác tử được lưu trữ (Foundry Agent Service)

Đóng gói mã tác tử và framework của riêng bạn trong một bộ chứa. Mã của bạn sở hữu vòng lặp suy luận và hoạt động điều phối; Foundry chạy bộ chứa và cung cấp điểm cuối, danh tính, khả năng mở rộng và khả năng quan sát. Điều này khác với tác tử prompt, nơi Foundry cũng chịu trách nhiệm điều phối.

- **Sử dụng khi** bạn cần framework, trạng thái, middleware hoặc hoạt động điều phối nhiều tác tử của riêng mình, với dịch vụ lưu trữ do Foundry quản lý.
- **Đánh đổi**: bạn vẫn duy trì logic tác tử và các phần phụ thuộc, dù Foundry quản lý dịch vụ lưu trữ.

### 3. Quy trình tác tử

Nhiều tác tử (và công cụ) được kết hợp thành một đồ thị với luồng điều khiển tường minh — các bước tuần tự, nhánh rẽ, nút phê duyệt của con người và các điểm kiểm tra bền vững có thể tạm dừng rồi tiếp tục. Đây là khả năng **Workflows** của Microsoft Agent Framework được áp dụng ở quy mô triển khai.

- **Sử dụng khi** một tác vụ đơn lẻ trải qua nhiều tác tử chuyên biệt hoặc cần một bước phê duyệt ở giữa.
- **Đánh đổi**: có nhiều thành phần cần quản lý hơn; cần khả năng quan sát ở cấp độ điều phối.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Vòng đời tác tử trên Microsoft Foundry

Triển khai tác tử không phải là việc làm một lần `push`. Đó là một vòng lặp, trông rất giống chu kỳ phát hành phần mềm vì thực chất chính là như vậy.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Ý tưởng then chốt, tiếp nối từ [Bài học 10](../10-ai-agents-production/README.md): **là đánh giá ngoại tuyến đóng vai trò như một cổng kiểm soát, chứ không phải việc làm sau cùng.** Phiên bản tác tử mới sẽ không được phát hành trừ khi vượt qua các ngưỡng đánh giá của bạn. Sau đó, khả năng quan sát trực tuyến đưa các lỗi trong thực tế trở lại bộ kiểm thử ngoại tuyến. Đó là toàn bộ vòng lặp.

## Chiến lược mở rộng quy mô

Mở rộng quy mô tác tử khác với mở rộng một API web phi trạng thái, vì mỗi yêu cầu có thể kích hoạt nhiều lệnh gọi mô hình và công cụ tốn kém. Bốn kỹ thuật sau xử lý phần lớn khối lượng.

**Xử lý yêu cầu phi trạng thái.** Không lưu trạng thái theo từng người dùng trong bộ nhớ của tiến trình. Lưu các luồng hội thoại vào kho lưu trữ luồng của Foundry hoặc dịch vụ bộ nhớ để bất kỳ phiên bản nào cũng có thể xử lý bất kỳ yêu cầu nào. Cách này cho phép bạn mở rộng theo chiều ngang — thêm phiên bản mà không cần phiên cố định.

**Định tuyến mô hình.** Không phải yêu cầu nào cũng cần đến mô hình có năng lực cao nhất (và đắt nhất) . Hãy định tuyến các yêu cầu đơn giản — phân loại ý định, câu trả lời ngắn mang tính thực tế — đến một mô hình nhỏ, nhanh, và dành mô hình lớn cho các tác vụ thực sự cần suy luận. Tính năng **Model Router** của Foundry có thể làm việc này cho bạn, hoặc bạn có thể tự triển khai một bộ phân loại nhẹ. Bạn sẽ xây dựng phiên bản tự làm trong bài thực hành.

**Bộ nhớ đệm phản hồi.** Nhiều truy vấn hỗ trợ gần như trùng lặp (“làm thế nào để đặt lại mật khẩu?”). Hãy lưu câu trả lời cho các câu hỏi thường gặp vào bộ nhớ đệm và trả lời mà không cần gọi mô hình. Ngay cả tỷ lệ truy cập bộ nhớ đệm khiêm tốn cũng giúp giảm đáng kể chi phí và độ trễ.

**Tính đồng thời và kiểm soát áp lực ngược.** Các nhà cung cấp mô hình giới hạn tốc độ. Hãy giới hạn mức độ đồng thời, thử lại với thời gian chờ tăng theo cấp số nhân và xử lý lỗi một cách phù hợp (phản hồi “yêu cầu đã được xếp hàng, chúng tôi đang xử lý” tốt hơn lỗi 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Khả năng quan sát trong môi trường sản xuất

Bạn không thể vận hành những gì mình không nhìn thấy. Như đã đề cập trong Bài học 10, Microsoft Agent Framework phát ra **OpenTelemetry** trace một cách tự nhiên — mỗi lần gọi mô hình, gọi công cụ và bước điều phối đều trở thành một span. Trong môi trường sản xuất, bạn xuất các span đó sang Microsoft Foundry (hoặc bất kỳ phần phụ trợ nào tương thích với OTel) để có thể:

- Truy vết từ đầu đến cuối một khiếu nại của khách hàng qua mọi lần gọi mô hình và công cụ.
- Theo dõi độ trễ p50/p95 và chi phí trên mỗi yêu cầu theo thời gian.
- Cảnh báo về mức tăng đột biến của tỷ lệ lỗi và bất thường về chi phí trước khi người dùng (hoặc đội ngũ tài chính) nhận ra.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Các thuộc tính như `customer.tier` và `routed.model` giúp biến một loạt trace thành những câu hỏi có thể trả lời (“khách hàng doanh nghiệp có bị định tuyến đến mô hình nhỏ quá thường xuyên không?”).

## Tối ưu chi phí

Chi phí trong các tác tử sản xuất chủ yếu đến từ token. Ba đòn bẩy, theo thứ tự mức độ ảnh hưởng:

1. **Chọn mô hình có kích cỡ phù hợp.** Một mô hình nhỏ vượt qua cổng đánh giá của bạn hầu như luôn rẻ hơn mô hình lớn cũng vượt qua cổng đó. Hãy dùng đánh giá để *chứng minh* mô hình nhỏ đủ tốt, thay vì mặc định chọn mô hình lớn nhất vì quá thận trọng.
2. **Định tuyến theo độ phức tạp.** Như trên — chỉ trả mức giá của mô hình lớn cho những yêu cầu cần khả năng suy luận của mô hình lớn.
3. **Tích cực sử dụng bộ nhớ đệm.** Lệnh gọi mô hình rẻ nhất là lệnh gọi mà bạn không bao giờ thực hiện.

Cổng đánh giá và kiểm soát chi phí là cùng một kỷ luật nhìn từ hai góc độ: đánh giá cho bạn biết *ngưỡng chất lượng tối thiểu*, còn định tuyến và bộ nhớ đệm giúp bạn giữ chi phí *gần với ngưỡng đó* nhất có thể.

## Các cân nhắc khi triển khai cho doanh nghiệp

**Quản trị.** Hosted Agents kế thừa RBAC, tính năng an toàn nội dung và ghi nhật ký kiểm tra của Foundry. Cấp cho mỗi tác tử một danh tính được quản lý với đặc quyền tối thiểu cần thiết — quyền chỉ đọc vào cơ sở tri thức, quyền truy cập có phạm vi giới hạn vào API quản lý phiếu hỗ trợ, không cấp thêm quyền nào khác.

**Con người tham gia quy trình.** Một số hành động có hậu quả quá lớn để tự động hóa hoàn toàn — hoàn tiền, xóa tài khoản, chuyển vụ việc cho đội ngũ pháp lý. Microsoft Agent Framework hỗ trợ các công cụ **yêu cầu phê duyệt** : tác tử đề xuất hành động, quá trình thực thi tạm dừng, con người phê duyệt hoặc từ chối, rồi quy trình tiếp tục. Bạn đã thấy thành phần cơ bản này trong [Bài học 6](../06-building-trustworthy-agents/README.md); ở đây, bạn sẽ triển khai nó.

**MCP trong môi trường sản xuất.** [MCP](../11-agentic-protocols/README.md) cho phép tác tử sử dụng các công cụ bên ngoài thông qua giao diện tiêu chuẩn. Trong môi trường sản xuất, hãy xem mọi máy chủ MCP là một ranh giới không đáng tin cậy: cố định phiên bản máy chủ, chạy máy chủ bằng danh tính có phạm vi giới hạn, xác thực đầu ra và tuyệt đối không để lộ bí mật cho máy chủ. Máy chủ MCP là một phần phụ thuộc, và các phần phụ thuộc cần được vá lỗi, kiểm tra và giới hạn tốc độ.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Ba sơ đồ đó — phát triển, triển khai, thời gian chạy — là cùng một tác tử ở ba giai đoạn trong vòng đời. Bài thực hành tiếp theo sẽ hướng dẫn bạn xây dựng tác tử này.

## Bài thực hành: Tác tử hỗ trợ khách hàng sẵn sàng cho môi trường sản xuất

Mở [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) và thực hiện từ đầu đến cuối. Bạn sẽ lắp ráp một **tác tử hỗ trợ khách hàng Contoso** được tích hợp đầy đủ mọi yếu tố cần thiết cho môi trường sản xuất:

1. **Gọi công cụ** — tra cứu trạng thái đơn hàng và mở phiếu hỗ trợ.
2. **RAG** — trả lời câu hỏi về chính sách từ cơ sở tri thức (Azure AI Search, với phương án dự phòng trong bộ nhớ để sổ tay chạy được mà không cần tài nguyên Search).
3. **Bộ nhớ** — ghi nhớ khách hàng qua các lượt hội thoại.
4. **Định tuyến mô hình** — bộ phân loại độ phức tạp định tuyến từng yêu cầu đến mô hình nhỏ hoặc lớn.
5. **Bộ nhớ đệm phản hồi** — các câu hỏi lặp lại được trả lời từ bộ nhớ đệm.
6. **Phê duyệt của con người** — mọi yêu cầu hoàn tiền đều tạm dừng để chờ quyết định, còn các khoản hoàn tiền vượt ngưỡng sẽ được chuyển cho người có thẩm quyền phê duyệt.
7. **Quy trình đánh giá** — một bộ kiểm thử ngoại tuyến nhỏ chấm điểm tác tử và đóng vai trò cổng kiểm soát phát hành.
8. **Khả năng quan sát** — truy vết OpenTelemetry cho mọi yêu cầu.

### Hướng dẫn từng bước

Sổ tay được tổ chức sao cho mỗi yếu tố cần thiết cho môi trường sản xuất nằm trong một phần độc lập có thể chạy được. Trọng tâm là trình xử lý yêu cầu kết hợp định tuyến và bộ nhớ đệm:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Cổng đánh giá bảo vệ một lần phát hành trông như sau:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Hãy đọc từng dòng — sổ tay cố ý giữ các thành phần cơ bản thật gọn để không có gì bị ẩn sau một lệnh gọi framework.

## Xác thực Agent đã triển khai bằng Smoke Test

Cổng đánh giá ở trên chạy *ngoại tuyến* với đối tượng agent của bạn. Sau khi agent được triển khai dưới dạng Hosted Agent, bạn cần thêm một bước kiểm tra nữa, thậm chí ít tốn kém hơn: **endpoint đã triển khai có thực sự phản hồi hay không?**

Việc triển khai “thành công” chỉ chứng minh rằng mặt phẳng điều khiển đã chấp nhận định nghĩa — chứ không chứng minh agent phản hồi. Thiếu phần phụ thuộc, định tuyến mô hình sai hoặc kết nối hết hạn có thể khiến trạng thái triển khai vẫn màu xanh nhưng không trả về gì. Một **smoke test** sẽ phát hiện điều đó chỉ trong vài giây ở mỗi lần triển khai, mà không tốn chi phí cho một lượt đánh giá đầy đủ.

Kho lưu trữ này cung cấp sẵn một quy trình smoke test có thể sử dụng ngay, được xây dựng trên [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Danh mục** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) chứa các lời nhắc và xác nhận cho agent hỗ trợ Contoso (các câu trả lời chính sách dựa trên nguồn, tra cứu đơn hàng, giữ đúng chủ đề và duy trì tính liên tục của hội thoại nhiều lượt). Danh mục dành cho agent của các bài học khác cũng nằm cạnh đó — xem [`tests/README.md`](../tests/README.md).
- **Quy trình** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) đăng nhập bằng Azure OIDC và gửi POST từng lời nhắc đến endpoint Responses của agent, đồng thời đánh dấu công việc thất bại nếu bất kỳ xác nhận nào không đạt.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Chạy quy trình này từ thẻ **Actions** sau khi agent đã được triển khai, đồng thời cung cấp endpoint dự án Foundry và tên agent. Danh tính liên kết gọi endpoint mà không sửa đổi agent: hãy cấp quyền **Foundry Agent Consumer** cho agent hoặc cho dự án nếu muốn kiểm tra nhiều agent. Hãy hình dung các lớp như một kim tự tháp: smoke test kiểm tra (có thể truy cập và phản hồi không?) chạy ở mỗi lần triển khai, đánh giá ngoại tuyến kiểm tra (đủ tốt để phát hành chưa?) chạy trước khi thăng cấp, còn đánh giá trực tuyến kiểm tra (hoạt động thế nào trong thực tế?) chạy liên tục.

## Kiểm tra kiến thức

Hãy kiểm tra mức độ hiểu bài trước khi chuyển sang bài tập.

**1. Xấp xỉ bao nhiêu phần của một agent dùng trong môi trường production là “mô hình”, và phần còn lại là gì?**

<details>
<summary>Đáp án</summary>

Mô hình chỉ chiếm một phần nhỏ của hệ thống — thường được cho là khoảng 20%. Phần còn lại là bộ khung vận hành: lưu trữ và quản lý phiên bản, danh tính và RBAC, trạng thái bên ngoài, xử lý lỗi, theo dõi chi phí, đánh giá và các cơ chế kiểm soát có con người tham gia. Việc đưa vào production chủ yếu là xây dựng mọi thứ *xung quanh* vòng lặp suy luận.
</details>

**2. Khi nào bạn nên chọn Hosted Agent thay vì agent được lưu trữ trên máy khách?**

<details>
<summary>Đáp án</summary>

Chọn Hosted Agent khi bạn muốn giữ framework và vòng lặp suy luận của riêng mình, đồng thời để Foundry quản lý việc lưu trữ container, endpoint, khả năng mở rộng, danh tính và khả năng quan sát. Bạn vẫn duy trì mã và các phần phụ thuộc của mình. Chọn agent được lưu trữ trên máy khách khi mã cần chạy trong quy trình ứng dụng của riêng bạn; chọn prompt agent khi bạn cũng muốn Foundry quản lý việc điều phối.
</details>

**3. Vì sao một agent có khả năng mở rộng phải không lưu trạng thái trong bộ nhớ quy trình của chính nó?**

<details>
<summary>Đáp án</summary>

Để bất kỳ phiên bản nào cũng có thể xử lý bất kỳ yêu cầu nào, nhờ đó mở rộng theo chiều ngang mà không cần phiên cố định. Trạng thái hội thoại của từng người dùng được lưu bên ngoài trong kho thread hoặc dịch vụ bộ nhớ. Nếu trạng thái nằm trong bộ nhớ quy trình, bạn sẽ mất nó khi khởi động lại và không thể tự do phân phối tải.
</details>

**4. Định tuyến mô hình giải quyết vấn đề gì và liên quan thế nào đến đánh giá?**

<details>
<summary>Đáp án</summary>

Định tuyến chuyển các yêu cầu đơn giản đến mô hình nhỏ, rẻ và nhanh, đồng thời dành mô hình lớn cho những yêu cầu thực sự cần suy luận, qua đó kiểm soát cả độ trễ lẫn chi phí. Điều này liên quan đến đánh giá vì đánh giá là cách *chứng minh* mô hình nhỏ đủ tốt cho một nhóm yêu cầu — định tuyến mà không đánh giá chỉ là phỏng đoán.
</details>

**5. “Cổng đánh giá” là gì và nằm ở đâu trong vòng đời?**

<details>
<summary>Đáp án</summary>

Cổng đánh giá chạy một bộ kiểm thử ngoại tuyến với phiên bản agent mới và chặn triển khai nếu tỷ lệ đạt không vượt ngưỡng. Cổng này nằm giữa “phiên bản” và “triển khai” trong vòng đời, biến chất lượng thành điều kiện tiên quyết để phát hành thay vì chỉ kiểm tra sau khi phát hành.
</details>

**6. Vì sao máy chủ MCP cần được xem là ranh giới không đáng tin cậy trong môi trường production?**

<details>
<summary>Đáp án</summary>

Vì đó là một phần phụ thuộc bên ngoài mà agent của bạn gọi đến. Bạn nên ghim phiên bản, chạy bằng danh tính có phạm vi quyền hạn giới hạn, xác thực đầu ra, giới hạn tần suất và tuyệt đối không để lộ bí mật cho nó — cũng như cách bạn xử lý mọi phần phụ thuộc của bên thứ ba. Đầu ra của nó được đưa vào quá trình suy luận của agent, vì vậy tin tưởng mà không xác thực là một rủi ro bảo mật.
</details>

**7. Thay đổi riêng lẻ nào thường tác động lớn nhất đến chi phí của agent trong môi trường production, và vì sao?**

<details>
<summary>Đáp án</summary>

Chọn mô hình có kích thước phù hợp — dùng mô hình nhỏ nhất vẫn vượt qua cổng đánh giá. Chi phí chủ yếu bị chi phối bởi token, và mô hình nhỏ hơn đáp ứng ngưỡng chất lượng hầu như luôn rẻ hơn mô hình lớn hơn. Bộ nhớ đệm và định tuyến tiếp tục giảm chi phí, nhưng chọn đúng mô hình cơ sở tạo ra tác động lớn nhất ngay từ đầu.
</details>

**8. Các thuộc tính span như `customer.tier` và `routed.model` đóng vai trò gì trong khả năng quan sát?**

<details>
<summary>Đáp án</summary>

Chúng biến các dấu vết thô thành những câu hỏi nghiệp vụ có thể trả lời. Không có thuộc tính, bạn chỉ thấy một loạt span; có chúng, bạn có thể hỏi “khách hàng doanh nghiệp có bị định tuyến đến mô hình nhỏ quá thường xuyên không?” hoặc “mô hình nào xử lý các yêu cầu chậm nhất của chúng ta?” Thuộc tính giúp bạn phân tích dữ liệu đo lường theo những chiều quan trọng đối với hoạt động của mình.
</details>

## Bài tập

Hãy lấy agent hỗ trợ khách hàng trong phòng thực hành và củng cố nó cho một tình huống cụ thể: **agent hỗ trợ thanh toán đăng ký thuê bao cho một công ty SaaS.**

Bài nộp của bạn cần:

1. **Thay thế các công cụ** bằng những công cụ phù hợp với thanh toán: `get_subscription_status`, `get_invoice`, và `issue_credit` (các khoản tín dụng trên mức $50 cần có sự phê duyệt của con người).
2. **Thêm ba tài liệu RAG** về chính sách hoàn tiền, chu kỳ thanh toán và chính sách hủy của công ty.
3. **Mở rộng bộ đánh giá** lên ít nhất tám trường hợp, trong đó có ít nhất hai trường hợp *nên* kích hoạt luồng phê duyệt của con người, đồng thời xác nhận cổng đánh giá của bạn cho kết quả đạt hoặc không đạt chính xác.
4. **Thêm một báo cáo chi phí**: sau khi chạy mười truy vấn hỗn hợp qua agent, hãy in ra số truy vấn được xử lý bằng mô hình nhỏ, mô hình lớn và bộ nhớ đệm.

Viết một đoạn văn ngắn (trong một ô markdown) giải thích quy tắc định tuyến mô hình bạn đã chọn và cách bạn sẽ xác thực quy tắc đó bằng lưu lượng thực tế. Không có đáp án duy nhất — bạn sẽ được đánh giá dựa trên mức độ kết nối mạch lạc các mối quan tâm về production.

## Tóm tắt

Trong bài học này, bạn đã đưa một agent từ nguyên mẫu lên production bằng Microsoft Foundry:

- Bước chuyển sang production chủ yếu xoay quanh **bộ khung vận hành** bao quanh mô hình — lưu trữ, danh tính, trạng thái, xử lý lỗi, chi phí, chất lượng và độ tin cậy.
- Bạn đã tìm hiểu ba **mô hình triển khai** — lưu trữ trên máy khách, Hosted Agents và Agent Workflows — cùng trường hợp phù hợp với từng mô hình.
- Bạn đã đi qua **vòng đời agent**, trong đó đánh giá **ngoại tuyến đóng vai trò là cổng phát hành** và khả năng quan sát trực tuyến đưa các lỗi trở lại bộ kiểm thử.
- Bạn đã áp dụng **các chiến lược mở rộng** — thiết kế không lưu trạng thái, định tuyến mô hình, bộ nhớ đệm và giới hạn tính đồng thời — và kết nối chúng với **tối ưu hóa chi phí**.
- Bạn đã tích hợp **các biện pháp kiểm soát doanh nghiệp**: RBAC, phê duyệt có con người tham gia và tích hợp MCP an toàn cho production.
- Bạn đã xây dựng một **agent hỗ trợ khách hàng sẵn sàng cho production** kết nối mọi mối quan tâm này trong mã có thể chạy được.

Bài học tiếp theo đi theo hành trình ngược lại: thay vì mở rộng agent lên đám mây, bạn sẽ đưa chúng *xuống* một máy của nhà phát triển và chạy hoàn toàn tại chỗ.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Tài liệu Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Tổng quan về Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router trong Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Sẵn sàng phát hành chưa?

Bạn đã tìm hiểu bộ khung vận hành của một agent production: các mô hình triển khai, cổng đánh giá, khả năng quan sát, kiểm soát chi phí và biện pháp bảo vệ doanh nghiệp. Bài 17 và 18 tiếp tục khóa học với agent chạy cục bộ và bảo mật agent. Nếu muốn tìm hiểu riêng một hành trình production đầu-cuối kết hợp các thực hành này trên một agent, hãy khám phá:

**[Xây dựng AI Agent từ con số không đến production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** được thiết kế để học theo trình tự, sử dụng một ví dụ duy nhất: agent **hướng dẫn cho nhà phát triển mới**. Khóa học đưa agent đó đi qua toàn bộ vòng đời:

- **Thiết kế**, sau đó **xây dựng** bằng Microsoft Agent Framework.
- **Đánh giá** trong Microsoft Foundry, với cùng ý tưởng cổng phát hành mà bạn đã áp dụng trong bài học này.
- **Triển khai** dưới dạng hosted agent và chuẩn bị để đưa vào production: quản trị, bộ nhớ, bộ công cụ qua MCP và A2A.

Khóa học kết nối các mối quan tâm về production được đề cập ở đây xuyên suốt vòng đời của một agent.

## Bài học trước

[Xây dựng Agent Điều khiển Máy tính (CUA)](../15-browser-use/README.md)

## Bài học tiếp theo

[Tạo AI Agent cục bộ](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->