# Triển khai các tác tử có khả năng mở rộng với Microsoft Foundry

![Triển khai các tác tử có khả năng mở rộng](../../../translated_images/vi/lesson-16-thumbnail.d78cace536bc5d50.webp)

Cho đến thời điểm này trong khóa học, bạn đã xây dựng các tác tử chạy trên máy tính xách tay của mình, bên trong notebook, được điều khiển bằng `az login` và một vài biến môi trường. Đó chính xác là cách học phù hợp. Nhưng đó không phải là cách phù hợp để vận hành một tác tử mà hàng nghìn khách hàng phụ thuộc vào lúc 3 giờ sáng.

Bài học này nói về khoảng cách giữa “chạy được trên máy tôi” và “chạy ổn định, với chi phí hợp lý trong môi trường production”. Chúng ta thu hẹp khoảng cách đó bằng **Microsoft Foundry** và **Microsoft Foundry Agent Service**, thông qua việc xây dựng một tác tử hỗ trợ khách hàng thực tế có công cụ, khả năng truy xuất, bộ nhớ, đánh giá và giám sát.

## Giới thiệu

Bài học này sẽ đề cập đến:

- Sự khác biệt giữa **tác tử nguyên mẫu** và **tác tử đã triển khai**, và lý do quá trình chuyển đổi chủ yếu liên quan đến mọi thứ *xung quanh* mô hình.
- **Các mẫu triển khai** cho tác tử: lưu trữ ở phía máy khách, lưu trữ ở phía dịch vụ (Hosted Agents) và điều phối bằng quy trình làm việc.
- **Vòng đời của tác tử** trên Microsoft Foundry — tạo, tạo phiên bản, triển khai, đánh giá, quan sát, ngừng hoạt động.
- **Chiến lược mở rộng quy mô**: định tuyến mô hình, bộ nhớ đệm, đồng thời và thiết kế phi trạng thái.
- **Khả năng quan sát** bằng OpenTelemetry và tính năng theo dõi của Foundry.
- **Tối ưu chi phí** thông qua lựa chọn mô hình, định tuyến và cổng đánh giá.
- **Các cân nhắc dành cho doanh nghiệp**: quản trị, phê duyệt của con người và vận hành máy chủ MCP an toàn trong môi trường production.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Chọn mẫu triển khai phù hợp cho một khối lượng công việc tác tử nhất định.
- Triển khai tác tử lên Microsoft Foundry Agent Service để tác tử được quản lý phiên bản, quản trị và có thể quan sát.
- Gắn công cụ đo đạc cho tác tử để theo dõi và thiết lập quy trình đánh giá chạy trước mỗi lần phát hành.
- Áp dụng định tuyến mô hình và bộ nhớ đệm để kiểm soát độ trễ và chi phí khi mở rộng quy mô.
- Thêm cổng phê duyệt của con người cho các hành động rủi ro cao và tích hợp máy chủ MCP theo cách an toàn cho môi trường production.

## Điều kiện tiên quyết

Bài học này giả định bạn đã hoàn thành các bài học trước và cảm thấy thoải mái với:

- Xây dựng tác tử bằng [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Bài học 14).
- [Sử dụng công cụ](../04-tool-use/README.md) (Bài học 4) và [RAG dạng tác tử](../05-agentic-rag/README.md) (Bài học 5).
- [Bộ nhớ của tác tử](../13-agent-memory/README.md) (Bài học 13) và [Giao thức tác tử / MCP](../11-agentic-protocols/README.md) (Bài học 11).
- [Khả năng quan sát và đánh giá](../10-ai-agents-production/README.md) (Bài học 10) — bài học này được xây dựng trực tiếp dựa trên nội dung đó.

Bạn cũng sẽ cần:

- Một **gói đăng ký Azure** và một **dự án Microsoft Foundry** có ít nhất một mô hình trò chuyện đã triển khai.
- **Azure CLI** đã đăng nhập vào thư mục của dự án, với vai trò **Foundry User** trong dự án. Hãy làm theo [các bước thiết lập khóa học và kiểm tra đăng nhập](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ và các gói trong kho lưu trữ [`requirements.txt`](../../../requirements.txt).

Chỉ cần một bản triển khai và dữ liệu chính sách trong bộ nhớ là đủ cho toàn bộ notebook. Để thử hai cấp định tuyến, hãy đặt `AZURE_AI_SMALL_MODEL` và `AZURE_AI_LARGE_MODEL` thành tên bản triển khai thực tế trong cùng một dự án. Để dùng Azure AI Search tùy chọn, hãy cung cấp cả `AZURE_SEARCH_SERVICE_ENDPOINT` và khóa truy vấn chỉ đọc trong `AZURE_SEARCH_API_KEY`. Chỉ mục hiện có (`contoso-policies` hoặc `AZURE_SEARCH_INDEX_NAME`) phải chứa văn bản chính sách có thể tìm kiếm và trả về văn bản đó trong trường `content` có thể truy xuất. Notebook truy vấn chỉ mục; không tạo hoặc điền dữ liệu vào chỉ mục.

## Từ nguyên mẫu đến production: Điều gì thực sự thay đổi

Tác tử nguyên mẫu và tác tử production có cùng vòng lặp cốt lõi — suy luận, gọi công cụ, phản hồi. Điều thay đổi là mọi thứ bao quanh vòng lặp đó. Mô hình có lẽ chỉ chiếm 20% trong một tác tử production; 80% còn lại là bộ khung vận hành.

| Mối quan tâm | Nguyên mẫu | Production |
| --- | --- | --- |
| **Lưu trữ** | Chạy trong notebook của bạn | Chạy dưới dạng dịch vụ được lưu trữ, có quản lý phiên bản và triển khai theo từng đợt |
| **Danh tính** | Mã thông báo `az login` của bạn | Danh tính được quản lý với RBAC giới hạn phạm vi |
| **Trạng thái** | Trong bộ nhớ, mất khi khởi động lại | Được lưu trữ bên ngoài (kho luồng, dịch vụ bộ nhớ) |
| **Lỗi** | Bạn thấy dấu vết lỗi | Thử lại, dự phòng, hàng đợi thư lỗi, cảnh báo |
| **Chi phí** | “Chỉ tốn vài xu” | Được theo dõi theo từng yêu cầu, định tuyến, lưu vào bộ nhớ đệm, lập ngân sách |
| **Chất lượng** | Bạn tự xem xét đầu ra | Được đánh giá tự động trước mỗi lần phát hành |
| **Độ tin cậy** | Bạn phê duyệt mọi hành động | Chính sách + sự tham gia của con người đối với các hành động rủi ro |

Hãy ghi nhớ bảng này. Mỗi phần bên dưới đều tương ứng với một hàng trong bảng.

## Các mẫu triển khai tác tử

Có ba mẫu bạn sẽ sử dụng, thường là kết hợp với nhau.

Trước khi chọn môi trường chạy production, hãy xem [tổng quan nhanh các loại tác tử của Microsoft trong Bài học 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Chọn tác tử prompt của Foundry khi mô hình, hướng dẫn và công cụ là đủ; hoặc chọn Hosted Agent khi bạn cần framework, trạng thái, middleware hoặc khả năng điều phối nhiều tác tử của riêng mình. Tác tử prompt dùng bộ điều phối Microsoft Copilot (bản xem trước) bổ sung khả năng quản lý các tác vụ nhiều bước với tệp, công cụ và kỹ năng, nhưng Microsoft không khuyến nghị dùng bản xem trước này cho khối lượng công việc production. Bộ điều phối là lựa chọn môi trường chạy cho một tác tử prompt, không phải một loại tác tử riêng biệt.

### 1. Tác tử lưu trữ ở phía máy khách

Đối tượng tác tử nằm bên trong quy trình ứng dụng *của bạn*. Mã của bạn gọi trực tiếp nhà cung cấp mô hình; vòng lặp suy luận chạy trong dịch vụ của bạn. Đây là cách thực hiện trong mọi bài học trước.

- **Dùng khi** bạn cần toàn quyền kiểm soát vòng lặp, middleware tùy chỉnh hoặc muốn nhúng tác tử vào một phần phụ trợ hiện có.
- **Đánh đổi**: bạn tự chịu trách nhiệm mở rộng quy mô, trạng thái và khả năng phục hồi.

### 2. Hosted Agents (Foundry Agent Service)

Đóng gói mã tác tử và framework của riêng bạn vào một container. Mã của bạn sở hữu vòng lặp suy luận và việc điều phối; Foundry chạy container và cung cấp điểm cuối, danh tính, khả năng mở rộng quy mô và khả năng quan sát. Cách này khác với tác tử prompt, trong đó Foundry cũng đảm nhiệm việc điều phối.

- **Dùng khi** bạn cần framework, trạng thái, middleware hoặc khả năng điều phối nhiều tác tử của riêng mình cùng dịch vụ lưu trữ do Foundry quản lý.
- **Đánh đổi**: bạn vẫn duy trì logic tác tử và các phần phụ thuộc, dù Foundry quản lý dịch vụ lưu trữ.

### 3. Quy trình làm việc của tác tử

Nhiều tác tử (và công cụ) được kết hợp thành một đồ thị có luồng điều khiển rõ ràng — các bước tuần tự, phân nhánh, nút phê duyệt của con người và điểm kiểm tra bền vững có thể tạm dừng rồi tiếp tục. Đây là khả năng **Workflows** của Microsoft Agent Framework được áp dụng ở quy mô triển khai.

- **Dùng khi** một tác vụ đơn lẻ bao gồm nhiều tác tử chuyên biệt hoặc cần một bước phê duyệt ở giữa.
- **Đánh đổi**: có nhiều thành phần cần xử lý hơn; cần khả năng quan sát ở cấp điều phối.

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

## Vòng đời của tác tử trên Microsoft Foundry

Triển khai tác tử không phải là việc `push` chỉ thực hiện một lần. Đó là một vòng lặp, trông rất giống chu kỳ phát hành phần mềm vì thực chất nó chính là như vậy.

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

Ý tưởng then chốt, được tiếp nối từ [Bài học 10](../10-ai-agents-production/README.md): **đánh giá ngoại tuyến là một cổng kiểm soát, không phải việc làm sau cùng.** Phiên bản tác tử mới sẽ không được phát hành nếu chưa đạt các ngưỡng đánh giá của bạn. Sau đó, khả năng quan sát trực tuyến đưa các lỗi trong thực tế trở lại tập kiểm thử ngoại tuyến. Đó là toàn bộ vòng lặp.

## Chiến lược mở rộng quy mô

Mở rộng quy mô tác tử khác với mở rộng một API web phi trạng thái, vì mỗi yêu cầu có thể kích hoạt nhiều lần gọi mô hình và công cụ tốn kém. Bốn kỹ thuật sẽ gánh phần lớn tải.

**Xử lý yêu cầu phi trạng thái.** Không lưu trạng thái của từng người dùng trong bộ nhớ quy trình. Lưu các luồng hội thoại vào kho luồng Foundry hoặc dịch vụ bộ nhớ để bất kỳ phiên bản nào cũng có thể xử lý bất kỳ yêu cầu nào. Nhờ vậy, bạn có thể mở rộng theo chiều ngang — thêm phiên bản mà không cần phiên dính.

**Định tuyến mô hình.** Không phải yêu cầu nào cũng cần mô hình mạnh nhất (và đắt nhất) của bạn. Định tuyến các yêu cầu đơn giản — phân loại ý định, câu trả lời ngắn dựa trên dữ kiện — đến mô hình nhỏ, nhanh; dành mô hình lớn cho những yêu cầu thực sự cần suy luận. **Model Router** của Foundry có thể thực hiện việc này cho bạn, hoặc bạn có thể tự triển khai một bộ phân loại đơn giản. Bạn sẽ xây dựng phiên bản tự triển khai trong bài thực hành.

**Lưu câu trả lời vào bộ nhớ đệm.** Nhiều câu hỏi hỗ trợ gần như trùng lặp (“làm thế nào để đặt lại mật khẩu?”). Lưu câu trả lời cho các câu hỏi thường gặp vào bộ nhớ đệm và trả về chúng mà không cần gọi mô hình. Ngay cả tỷ lệ truy cập bộ nhớ đệm ở mức vừa phải cũng giúp giảm đáng kể chi phí và độ trễ.

**Tính đồng thời và kiểm soát luồng ngược.** Nhà cung cấp mô hình có giới hạn tốc độ. Hãy giới hạn số yêu cầu đồng thời, dùng cơ chế thử lại với thời gian chờ tăng theo cấp số nhân và xử lý lỗi một cách ổn thỏa (phản hồi “chúng tôi đang xử lý” được đưa vào hàng đợi vẫn tốt hơn lỗi 500).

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

## Khả năng quan sát trong môi trường production

Bạn không thể vận hành những gì mình không nhìn thấy. Như đã trình bày trong Bài học 10, Microsoft Agent Framework phát ra dấu vết **OpenTelemetry** theo cách tích hợp sẵn — mỗi lần gọi mô hình, gọi công cụ và bước điều phối đều trở thành một span. Trong môi trường production, bạn xuất các span đó sang Microsoft Foundry (hoặc bất kỳ phần phụ trợ nào tương thích với OTel) để có thể:

- Theo dõi đầu cuối một khiếu nại của khách hàng qua mọi lần gọi mô hình và công cụ.
- Theo dõi độ trễ p50/p95 và chi phí trên mỗi yêu cầu theo thời gian.
- Cảnh báo khi tỷ lệ lỗi tăng đột biến và chi phí bất thường trước khi người dùng (hoặc nhóm tài chính) nhận ra.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Các thuộc tính như `customer.tier` và `routed.model` biến một bức tường dấu vết thành những câu hỏi có thể trả lời (“khách hàng doanh nghiệp có bị định tuyến đến mô hình nhỏ quá thường xuyên không?”).

## Tối ưu chi phí

Chi phí của tác tử production chủ yếu đến từ token. Ba đòn bẩy, theo thứ tự tác động:

1. **Chọn mô hình có kích thước phù hợp.** Mô hình nhỏ vượt qua cổng đánh giá của bạn hầu như luôn rẻ hơn mô hình lớn cũng vượt qua cổng đó. Hãy dùng đánh giá để *chứng minh* mô hình nhỏ là đủ tốt, thay vì vì thận trọng mà mặc định chọn mô hình lớn nhất.
2. **Định tuyến theo độ phức tạp.** Như trên — chỉ trả chi phí của mô hình lớn cho những yêu cầu cần khả năng suy luận của mô hình lớn.
3. **Tích cực sử dụng bộ nhớ đệm.** Lần gọi mô hình rẻ nhất là lần gọi mà bạn không cần thực hiện.

Cổng đánh giá và kiểm soát chi phí là cùng một nguyên tắc được nhìn từ hai góc độ: đánh giá cho bạn biết *mức chất lượng tối thiểu*, còn định tuyến và bộ nhớ đệm giúp bạn giữ *chi phí* sát mức tối thiểu đó nhất có thể.

## Các cân nhắc khi triển khai cho doanh nghiệp

**Quản trị.** Hosted Agents kế thừa RBAC, tính năng an toàn nội dung và ghi nhật ký kiểm tra của Foundry. Cấp cho mỗi tác tử một danh tính được quản lý với đặc quyền tối thiểu cần thiết — quyền chỉ đọc đối với cơ sở tri thức, quyền truy cập giới hạn phạm vi vào API quản lý phiếu hỗ trợ, không cấp thêm quyền nào khác.

**Con người tham gia vào quy trình.** Một số hành động quá hệ trọng để tự động hóa hoàn toàn — hoàn tiền, xóa tài khoản, chuyển vụ việc lên nhóm pháp lý. Microsoft Agent Framework hỗ trợ các công cụ **yêu cầu phê duyệt**: tác tử đề xuất hành động, quá trình thực thi tạm dừng, một người phê duyệt hoặc từ chối, rồi quy trình làm việc tiếp tục. Bạn đã thấy thành phần cơ bản này trong [Bài học 6](../06-building-trustworthy-agents/README.md); ở đây, bạn sẽ triển khai nó.

**MCP trong môi trường production.** [MCP](../11-agentic-protocols/README.md) cho phép tác tử sử dụng các công cụ bên ngoài thông qua một giao diện tiêu chuẩn. Trong môi trường production, hãy coi mọi máy chủ MCP là một ranh giới không đáng tin cậy: cố định phiên bản máy chủ, chạy nó bằng danh tính có phạm vi giới hạn, xác thực đầu ra và không bao giờ để lộ bí mật cho máy chủ. Máy chủ MCP là một phần phụ thuộc, và các phần phụ thuộc cần được vá lỗi, kiểm tra và giới hạn tốc độ.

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

## Bài thực hành: Tác tử hỗ trợ khách hàng sẵn sàng cho production

Mở [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) và thực hiện từ đầu đến cuối. Bạn sẽ lắp ráp một **tác tử hỗ trợ khách hàng Contoso** với mọi mối quan tâm về production được tích hợp sẵn:

1. **Gọi công cụ** — tra cứu trạng thái đơn hàng và mở phiếu hỗ trợ.
2. **RAG** — trả lời câu hỏi về chính sách từ cơ sở tri thức (Azure AI Search, kèm phương án dự phòng trong bộ nhớ để notebook chạy được mà không cần tài nguyên Search).
3. **Bộ nhớ** — ghi nhớ khách hàng qua các lượt hội thoại.
4. **Định tuyến mô hình** — bộ phân loại độ phức tạp định tuyến từng yêu cầu đến mô hình nhỏ hoặc lớn.
5. **Lưu câu trả lời vào bộ nhớ đệm** — trả lời các câu hỏi lặp lại từ bộ nhớ đệm.
6. **Phê duyệt của con người** — tạm dừng các khoản hoàn tiền vượt ngưỡng để chờ con người phê duyệt.
7. **Quy trình đánh giá** — tập kiểm thử ngoại tuyến nhỏ chấm điểm tác tử và đóng vai trò là cổng phát hành.
8. **Khả năng quan sát** — theo dõi OpenTelemetry cho mọi yêu cầu.

### Hướng dẫn thực hiện

Notebook được sắp xếp để mỗi mối quan tâm về production nằm trong một phần riêng, có thể chạy độc lập. Trọng tâm là trình xử lý yêu cầu kết hợp định tuyến và bộ nhớ đệm:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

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

Hãy đọc từng dòng — notebook cố ý giữ các thành phần cơ bản thật đơn giản để không có gì bị ẩn sau lời gọi framework.

## Xác thực tác tử đã triển khai bằng kiểm thử smoke

Cổng đánh giá ở trên chạy *ngoại tuyến* trên đối tượng tác tử của bạn. Sau khi tác tử được triển khai dưới dạng Hosted Agent, bạn cần thêm một bước kiểm tra nữa, thậm chí còn rẻ hơn: **điểm cuối đã triển khai có thực sự trả lời hay không?**

Việc triển khai "thành công" chỉ chứng minh rằng mặt phẳng điều khiển đã chấp nhận định nghĩa — chứ không chứng minh tác tử phản hồi. Thiếu một phần phụ thuộc, định tuyến mô hình sai hoặc kết nối hết hạn có thể khiến bản triển khai hiển thị màu xanh nhưng không trả về gì. **Kiểm thử smoke** phát hiện điều đó chỉ trong vài giây, ở mỗi lần triển khai, mà không tốn chi phí cho một lượt đánh giá toàn diện.

Kho lưu trữ này cung cấp một quy trình kiểm thử smoke sẵn dùng được xây dựng trên [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Danh mục** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) chứa các câu lệnh và xác nhận dành cho tác tử hỗ trợ Contoso (câu trả lời chính sách có căn cứ, tra cứu đơn hàng, duy trì đúng chủ đề và tính liên tục của hội thoại nhiều lượt). Danh mục dành cho tác tử của các bài học khác nằm cùng vị trí — xem [`tests/README.md`](../tests/README.md).
- **Quy trình** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) đăng nhập bằng Azure OIDC và POST từng câu lệnh đến điểm cuối Responses của tác tử, đồng thời đánh dấu công việc thất bại nếu bất kỳ xác nhận nào không đạt.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Chạy quy trình này từ thẻ **Actions** sau khi tác tử của bạn được triển khai, cung cấp điểm cuối dự án Foundry và tên tác tử. Danh tính liên kết gọi điểm cuối mà không sửa đổi tác tử: cấp cho danh tính đó quyền **Foundry Agent Consumer** trên tác tử hoặc trên dự án nếu muốn kiểm thử nhiều tác tử. Hãy hình dung các lớp như một kim tự tháp: kiểm thử smoke (có thể truy cập và phản hồi không?) chạy ở mỗi lần triển khai, đánh giá ngoại tuyến (đủ tốt để phát hành chưa?) chạy trước khi nâng cấp, và đánh giá trực tuyến (hoạt động trong thực tế ra sao?) chạy liên tục.

## Kiểm tra kiến thức

Hãy kiểm tra mức độ hiểu của bạn trước khi chuyển sang bài tập.

**1. Ước tính, "mô hình" chiếm bao nhiêu phần trong một tác tử thực tế, và phần còn lại là gì?**

<details>
<summary>Đáp án</summary>

Mô hình chỉ chiếm phần nhỏ trong hệ thống — thường được ước tính khoảng 20%. Phần còn lại là bộ khung vận hành: lưu trữ và quản lý phiên bản, danh tính và RBAC, trạng thái được lưu bên ngoài, xử lý lỗi, theo dõi chi phí, đánh giá và các cơ chế kiểm soát có sự tham gia của con người. Việc đưa vào môi trường thực tế chủ yếu là xây dựng mọi thứ *xung quanh* vòng lặp suy luận.
</details>

**2. Khi nào bạn nên chọn Hosted Agent thay vì tác tử được lưu trữ phía máy khách?**

<details>
<summary>Đáp án</summary>

Chọn tác tử được lưu trữ khi bạn muốn giữ lại framework và vòng lặp suy luận của riêng mình, trong khi Foundry quản lý việc lưu trữ container, điểm cuối, khả năng mở rộng, danh tính và khả năng quan sát. Bạn vẫn duy trì mã và các phần phụ thuộc của mình. Chọn tác tử được lưu trữ phía máy khách khi mã đó cần nằm trong quy trình ứng dụng của riêng bạn; chọn tác tử prompt khi bạn muốn Foundry cũng quản lý việc điều phối.
</details>

**3. Vì sao một tác tử có khả năng mở rộng phải không lưu trạng thái trong bộ nhớ quy trình của chính nó?**

<details>
<summary>Đáp án</summary>

Nhờ vậy, mọi phiên bản đều có thể xử lý mọi yêu cầu, cho phép mở rộng theo chiều ngang mà không cần phiên cố định. Trạng thái hội thoại theo từng người dùng được lưu bên ngoài trong kho lưu trữ luồng hoặc dịch vụ bộ nhớ. Nếu trạng thái nằm trong bộ nhớ quy trình, bạn sẽ mất trạng thái đó khi khởi động lại và không thể tự do phân phối tải.
</details>

**4. Định tuyến mô hình giải quyết vấn đề gì và liên quan thế nào đến đánh giá?**

<details>
<summary>Đáp án</summary>

Định tuyến gửi các yêu cầu đơn giản đến mô hình nhỏ, rẻ và nhanh, đồng thời dành mô hình lớn cho các tác vụ suy luận thực sự, qua đó kiểm soát cả độ trễ lẫn chi phí. Việc này liên quan đến đánh giá vì đánh giá mới *chứng minh* mô hình nhỏ đủ tốt cho một nhóm yêu cầu — định tuyến mà không đánh giá chỉ là phỏng đoán.
</details>

**5. "Cổng đánh giá" là gì và nó nằm ở đâu trong vòng đời?**

<details>
<summary>Đáp án</summary>

Cổng đánh giá chạy một bộ kiểm thử ngoại tuyến với phiên bản tác tử mới và chặn triển khai trừ khi tỷ lệ đạt vượt qua ngưỡng. Cổng này nằm giữa "tạo phiên bản" và "triển khai" trong vòng đời, biến chất lượng thành điều kiện tiên quyết để phát hành thay vì điều chỉ được kiểm tra sau khi đưa vào sử dụng.
</details>

**6. Vì sao nên xem máy chủ MCP là một ranh giới không đáng tin cậy trong môi trường thực tế?**

<details>
<summary>Đáp án</summary>

Vì đây là một phần phụ thuộc bên ngoài mà tác tử của bạn gọi đến. Bạn nên cố định phiên bản, chạy nó với danh tính có phạm vi quyền hạn hạn chế, xác thực đầu ra, giới hạn tốc độ và tuyệt đối không để lộ bí mật cho nó — áp dụng cùng một kỷ luật như với mọi phần phụ thuộc của bên thứ ba. Đầu ra của nó đi vào quá trình suy luận của tác tử, vì vậy tin tưởng mà không xác thực là một rủi ro bảo mật.
</details>

**7. Thay đổi đơn lẻ nào thường có tác động lớn nhất đến chi phí của tác tử trong môi trường thực tế, và vì sao?**

<details>
<summary>Đáp án</summary>

Chọn mô hình có kích thước phù hợp — dùng mô hình nhỏ nhất vẫn vượt qua cổng đánh giá của bạn. Chi phí chủ yếu do token quyết định, và một mô hình nhỏ hơn đáp ứng ngưỡng chất lượng hầu như luôn rẻ hơn mô hình lớn hơn. Bộ nhớ đệm và định tuyến sau đó tiếp tục giảm chi phí, nhưng chọn đúng mô hình cơ sở có tác động trực tiếp lớn nhất.
</details>

**8. Các thuộc tính span như `customer.tier` và `routed.model` đóng vai trò gì trong khả năng quan sát?**

<details>
<summary>Đáp án</summary>

Chúng biến các dấu vết thô thành những câu hỏi nghiệp vụ có thể trả lời. Không có thuộc tính, bạn chỉ có một bức tường các span; có chúng, bạn có thể hỏi "khách hàng doanh nghiệp có bị định tuyến đến mô hình nhỏ quá thường xuyên không?" hoặc "mô hình nào xử lý các yêu cầu chậm nhất của chúng ta?" Thuộc tính giúp phân tích dữ liệu đo từ xa theo những khía cạnh quan trọng đối với hoạt động của bạn.
</details>

## Bài tập

Hãy lấy tác tử hỗ trợ khách hàng trong bài thực hành và củng cố nó cho một tình huống cụ thể: **tác tử hỗ trợ thanh toán thuê bao cho một công ty SaaS.**

Bài nộp của bạn cần:

1. **Thay thế các công cụ** bằng những công cụ phù hợp với thanh toán: `get_subscription_status`, `get_invoice` và `issue_credit` (các khoản tín dụng trên $50 cần được con người phê duyệt).
2. **Thêm ba tài liệu RAG** đề cập đến chính sách hoàn tiền, chu kỳ thanh toán và chính sách hủy của công ty.
3. **Mở rộng tập đánh giá** lên ít nhất tám trường hợp, trong đó có ít nhất hai trường hợp *cần* kích hoạt quy trình phê duyệt của con người, đồng thời xác nhận rằng cổng đánh giá của bạn cho kết quả đạt hoặc không đạt chính xác.
4. **Thêm một báo cáo chi phí**: sau khi chạy mười truy vấn hỗn hợp qua tác tử, hãy in số lượng truy vấn được gửi đến mô hình nhỏ, số lượng được gửi đến mô hình lớn và số lượng được phục vụ từ bộ nhớ đệm.

Viết một đoạn văn ngắn (trong ô markdown) giải thích quy tắc định tuyến mô hình bạn đã chọn và cách bạn sẽ xác thực quy tắc đó bằng lưu lượng thực tế. Không có câu trả lời duy nhất đúng — bạn sẽ được đánh giá dựa trên việc các mối quan tâm về môi trường thực tế được kết nối với nhau một cách mạch lạc hay không.

## Tóm tắt

Trong bài học này, bạn đã chuyển một tác tử từ giai đoạn nguyên mẫu sang môi trường thực tế bằng Microsoft Foundry:

- Bước chuyển sang môi trường thực tế chủ yếu là xây dựng **bộ khung vận hành** xung quanh mô hình — lưu trữ, danh tính, trạng thái, xử lý lỗi, chi phí, chất lượng và độ tin cậy.
- Bạn đã tìm hiểu ba **mô hình triển khai** — lưu trữ phía máy khách, Hosted Agents và Agent Workflows — cũng như thời điểm phù hợp để dùng từng mô hình.
- Bạn đã tìm hiểu **vòng đời tác tử**, trong đó **đánh giá ngoại tuyến đóng vai trò cổng phát hành** và khả năng quan sát trực tuyến đưa các lỗi trở lại bộ kiểm thử.
- Bạn đã áp dụng **các chiến lược mở rộng quy mô** — thiết kế không lưu trạng thái, định tuyến mô hình, lưu vào bộ nhớ đệm và giới hạn đồng thời — đồng thời kết nối chúng với **tối ưu hóa chi phí**.
- Bạn đã tích hợp **các biện pháp kiểm soát cho doanh nghiệp**: RBAC, phê duyệt có sự tham gia của con người và tích hợp MCP an toàn cho môi trường thực tế.
- Bạn đã xây dựng một **tác tử hỗ trợ khách hàng sẵn sàng cho môi trường thực tế**, kết nối tất cả những mối quan tâm này trong mã có thể chạy được.

Bài học tiếp theo sẽ đi theo hành trình ngược lại: thay vì mở rộng tác tử lên đám mây, bạn sẽ đưa chúng *xuống* một máy tính duy nhất dành cho nhà phát triển và chạy hoàn toàn cục bộ.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Tài liệu Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Tổng quan về Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router trong Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Giao thức Ngữ cảnh Mô hình (MCP)</a>

## Bài học trước

[Xây dựng tác tử điều khiển máy tính (CUA)](../15-browser-use/README.md)

## Bài học tiếp theo

[Tạo tác tử AI cục bộ](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->