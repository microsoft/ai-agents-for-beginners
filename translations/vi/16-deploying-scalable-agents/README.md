# Triển khai các tác nhân có khả năng mở rộng với Microsoft Foundry

![Deploying Scalable Agents](../../../translated_images/vi/lesson-16-thumbnail.d78cace536bc5d50.webp)

Cho đến thời điểm này trong khóa học, bạn đã xây dựng các tác nhân chạy trên máy tính xách tay của bạn, bên trong một notebook, được điều khiển bằng `az login` và một vài biến môi trường. Đó chính xác là cách học đúng. Nhưng đó không phải là cách phù hợp để chạy một tác nhân mà hàng ngàn khách hàng phụ thuộc vào lúc 3 giờ sáng.

Bài học này nói về khoảng cách giữa "nó hoạt động trên máy của tôi" và "nó hoạt động một cách đáng tin cậy và hợp lý về chi phí trong môi trường sản xuất." Chúng ta thu hẹp khoảng cách đó bằng cách sử dụng **Microsoft Foundry** và **Dịch vụ Tác nhân Microsoft Foundry**, và chúng ta làm điều đó bằng cách xây dựng một tác nhân hỗ trợ khách hàng thực sự có các công cụ, tìm kiếm, bộ nhớ, đánh giá và giám sát.

## Giới thiệu

Bài học này sẽ đề cập đến:

- Sự khác biệt giữa một **tác nhân nguyên mẫu** và một **tác nhân đã triển khai**, và tại sao việc chuyển đổi chủ yếu liên quan đến mọi thứ *xung quanh* mô hình.
- **Mô hình triển khai** cho các tác nhân: lưu trữ trên máy khách, lưu trữ dịch vụ (Tác nhân lưu trữ), và điều phối luồng công việc.
- **Vòng đời tác nhân** trên Microsoft Foundry — tạo, phiên bản, triển khai, đánh giá, quan sát, nghỉ hưu.
- **Chiến lược mở rộng**: định tuyến mô hình, lưu bộ nhớ đệm, xử lý đồng thời, và thiết kế không trạng thái.
- **Khả năng quan sát** với OpenTelemetry và truy vết Foundry.
- **Tối ưu hóa chi phí** thông qua lựa chọn mô hình, định tuyến và cổng đánh giá.
- **Xem xét doanh nghiệp**: quản trị, phê duyệt con người, và vận hành máy chủ MCP an toàn trong môi trường sản xuất.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Lựa chọn mô hình triển khai phù hợp cho khối lượng công việc tác nhân cụ thể.
- Triển khai một tác nhân đến Dịch vụ Tác nhân Microsoft Foundry để nó được phiên bản hóa, quản trị và quan sát được.
- Đo lường tác nhân cho việc truy vết và kết nối một quy trình đánh giá chạy trước mỗi lần phát hành.
- Áp dụng định tuyến mô hình và lưu bộ nhớ đệm để giữ cho độ trễ và chi phí được kiểm soát ở quy mô lớn.
- Thêm cổng phê duyệt con người cho các hành động có rủi ro cao và tích hợp máy chủ MCP một cách an toàn trong môi trường sản xuất.

## Yêu cầu trước

Bài học này giả định bạn đã hoàn thành các bài học trước đó và thoải mái với:

- Xây dựng tác nhân với [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Bài học 14).
- [Sử dụng Công cụ](../04-tool-use/README.md) (Bài học 4) và [Agentic RAG](../05-agentic-rag/README.md) (Bài học 5).
- [Bộ nhớ Tác nhân](../13-agent-memory/README.md) (Bài học 13) và [Giao thức Agentic / MCP](../11-agentic-protocols/README.md) (Bài học 11).
- [Khả năng quan sát và Đánh giá](../10-ai-agents-production/README.md) (Bài học 10) — bài học này xây dựng trực tiếp dựa trên đó.

Bạn cũng sẽ cần:

- Một **đăng ký Azure** và một **dự án Microsoft Foundry** với ít nhất một mô hình trò chuyện đã triển khai.
- **Azure CLI** đã xác thực (`az login`).
- Python 3.12+ và các gói trong kho lưu trữ [`requirements.txt`](../../../requirements.txt).

## Từ Nguyên mẫu đến Sản xuất: Điều gì Thực sự Thay đổi

Một đại lý nguyên mẫu và một đại lý sản xuất chia sẻ cùng một vòng lặp cốt lõi — suy luận, gọi công cụ, phản hồi. Điều thay đổi là tất cả những gì bao quanh vòng lặp đó. Mô hình có thể chiếm khoảng 20% đại lý sản xuất; 80% còn lại là khung vận hành.

| Mối quan tâm | Nguyên mẫu | Sản xuất |
| --- | --- | --- |
| **Lưu trữ** | Chạy trong sổ tay của bạn | Chạy như dịch vụ lưu trữ, có phiên bản và được triển khai |
| **Danh tính** | Mã thông báo `az login` của bạn | Danh tính được quản lý với RBAC có phạm vi |
| **Trạng thái** | Trong bộ nhớ, mất khi khởi động lại | Lưu ngoài (cửa hàng luồng, dịch vụ bộ nhớ) |
| **Thất bại** | Bạn thấy dấu vết lỗi | Thử lại, dự phòng, thư chết, cảnh báo |
| **Chi phí** | "Chỉ vài xu" | Theo dõi theo yêu cầu, định tuyến, lưu cache, lập ngân sách |
| **Chất lượng** | Bạn nhìn bằng mắt thường | Đánh giá tự động trước mỗi lần phát hành |
| **Tin tưởng** | Bạn phê duyệt mọi hành động | Chính sách + con người tham gia cho các hành động rủi ro |

Hãy nhớ bảng này. Mỗi phần dưới đây tương ứng với một trong các hàng này.

## Mẫu Triển khai Đại lý

Có ba mẫu bạn sẽ sử dụng, thường kết hợp với nhau.

Trước khi chọn môi trường chạy sản xuất, so sánh [Các loại đại lý Microsoft nhìn tổng quan trong Bài học 02](../02-explore-agentic-frameworks/README.md#các-loại-đại-lý-microsoft-trong-nháy-mắt). Chọn đại lý prompt Foundry khi mô hình, hướng dẫn và công cụ đủ, hoặc đại lý được lưu trữ khi bạn cần khung riêng, trạng thái, phần mềm trung gian hoặc phối hợp đa đại lý. Đại lý prompt với công cụ Microsoft Copilot (xem trước) thêm các bước làm việc có quản lý đa bước với tập tin, công cụ, và kỹ năng, nhưng Microsoft không khuyến nghị bản xem trước này cho khối lượng công việc sản xuất. Công cụ này là lựa chọn môi trường chạy cho đại lý prompt, không phải loại đại lý riêng.

### 1. Đại lý Lưu trữ phía Khách hàng

Đối tượng đại lý sống bên trong tiến trình ứng dụng *của bạn*. Mã của bạn gọi trực tiếp nhà cung cấp mô hình; vòng lặp suy luận chạy trong dịch vụ của bạn. Đây là những gì mỗi bài học trước đã làm.

- **Sử dụng khi** bạn cần kiểm soát hoàn toàn vòng lặp, phần mềm trung gian tùy chỉnh, hoặc bạn nhúng đại lý vào backend hiện có.
- **Đánh đổi**: bạn tự mình quản lý việc mở rộng, trạng thái và khả năng phục hồi.

### 2. Đại lý Được Lưu trữ (Dịch vụ Đại lý Foundry)

Đóng gói mã và khung đại lý của bạn trong một container. Mã của bạn sở hữu vòng lặp suy luận và phối hợp; Foundry chạy container và cung cấp điểm cuối, danh tính, mở rộng và khả năng quan sát. Điều này khác với đại lý prompt, nơi Foundry cũng sở hữu việc phối hợp.

- **Sử dụng khi** bạn cần khung riêng, trạng thái, phần mềm trung gian, hoặc phối hợp đa đại lý với lưu trữ do Foundry quản lý.
- **Đánh đổi**: bạn vẫn duy trì logic và phụ thuộc đại lý, dù Foundry quản lý lưu trữ.

### 3. Luồng công việc của Đại lý

Nhiều đại lý (và công cụ) được kết hợp thành một đồ thị với luồng điều khiển rõ ràng — các bước tuần tự, phân nhánh, nút phê duyệt con người, và các điểm kiểm soát bền bỉ có thể tạm dừng và tiếp tục. Đây là khả năng **Workflows** của Microsoft Agent Framework áp dụng ở quy mô triển khai.

- **Sử dụng khi** một nhiệm vụ đơn trải dài qua nhiều đại lý chuyên biệt hoặc cần bước phê duyệt ở giữa.
- **Đánh đổi**: nhiều phần chuyển động hơn; cần khả năng quan sát cấp phối hợp.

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

## Chu trình vòng đời Đại lý trên Microsoft Foundry

Triển khai đại lý không phải là một `push` một lần. Đó là một vòng lặp, và nó rất giống chu trình phát hành phần mềm vì thực tế nó là như vậy.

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

Ý tưởng chính, kế thừa từ [Bài học 10](../10-ai-agents-production/README.md): **đánh giá ngoại tuyến là cửa ải, không phải suy nghĩ muộn màng.** Phiên bản đại lý mới không phát hành trừ khi vượt qua ngưỡng đánh giá của bạn. Khả năng quan sát trực tuyến sau đó cho phản hồi sự cố thực tế vào bộ kiểm thử ngoại tuyến của bạn. Đó là toàn bộ vòng lặp.

## Chiến lược Mở rộng

Mở rộng một đại lý khác với mở rộng API web không trạng thái, vì mỗi yêu cầu có thể kích hoạt nhiều cuộc gọi mô hình và công cụ đắt tiền. Bốn kỹ thuật chịu phần lớn tải.

**Xử lý yêu cầu không trạng thái.** Không giữ trạng thái người dùng trong bộ nhớ tiến trình của bạn. Lưu trữ các luồng hội thoại trong cửa hàng luồng Foundry hoặc dịch vụ bộ nhớ để bất kỳ phiên bản nào cũng có thể xử lý bất kỳ yêu cầu nào. Đây là yếu tố cho phép bạn mở rộng theo chiều ngang — thêm phiên bản, không cần phiên làm việc cố định.

**Định tuyến mô hình.** Không phải yêu cầu nào cũng cần mô hình mạnh nhất (và đắt nhất). Định tuyến các yêu cầu đơn giản — phân loại ý định, trả lời ngắn các sự kiện — đến mô hình nhỏ, nhanh, và dành mô hình lớn cho suy luận thực sự. **Model Router** của Foundry có thể làm điều này cho bạn, hoặc bạn có thể tự xây dựng bộ phân loại nhẹ. Bạn sẽ xây phiên bản tự làm trong phòng thực hành.

**Lưu cache phản hồi.** Nhiều câu hỏi hỗ trợ gần như trùng lặp ("làm sao để đặt lại mật khẩu?"). Lưu câu trả lời cho các câu hỏi thường gặp và phục vụ mà không cần gọi mô hình. Tỷ lệ trúng cache dù nhỏ cũng giảm đáng kể chi phí và độ trễ.

**Đồng thời và nghịch áp.** Nhà cung cấp mô hình có giới hạn tốc độ. Giới hạn đồng thời, dùng thử lại với lùi lại mũ, và thất bại một cách nhẹ nhàng (phản hồi xếp hàng "chúng tôi đang xử lý" tốt hơn lỗi 500).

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

## Khả năng quan sát trong Sản xuất

Bạn không thể vận hành điều bạn không thể thấy. Như đã đề cập trong Bài 10, Microsoft Agent Framework phát ra **OpenTelemetry** traces nguyên gốc — mỗi cuộc gọi mô hình, gọi công cụ và bước phối hợp trở thành một khoảng thời gian. Trong sản xuất, bạn xuất các khoảng thời gian đó tới Microsoft Foundry (hoặc backend tương thích OTel) để có thể:

- Theo dõi khiếu nại của khách hàng từ đầu đến cuối qua mọi cuộc gọi mô hình và công cụ.
- Xem độ trễ p50/p95 và chi phí mỗi yêu cầu theo thời gian.
- Cảnh báo khi có tăng đột biến lỗi và bất thường chi phí trước khi người dùng (hoặc nhóm tài chính) của bạn nhận thấy.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Các thuộc tính như `customer.tier` và `routed.model` chính là thứ biến một bức tường dấu vết thành các câu hỏi trả lời được ("khách hàng doanh nghiệp có thường xuyên bị định tuyến sang mô hình nhỏ quá không?").

## Tối Ưu Chi Phí

Chi phí trong đại lý sản xuất chủ yếu là token. Ba đòn bẩy, theo thứ tự ảnh hưởng:

1. **Chọn kích thước mô hình phù hợp.** Mô hình nhỏ vượt qua cửa ải đánh giá thường rẻ hơn mô hình lớn cũng vượt qua. Dùng đánh giá để *chứng minh* mô hình nhỏ là đủ thay vì mặc định chọn mô hình lớn nhất để cẩn trọng.
2. **Định tuyến theo độ phức tạp.** Như trên — chỉ trả giá mô hình lớn với yêu cầu cần suy luận mô hình lớn.
3. **Lưu cache tích cực.** Cuộc gọi mô hình rẻ nhất là cuộc gọi bạn không phải thực hiện.

Cửa ải đánh giá và kiểm soát chi phí là cùng một kỷ luật nhìn từ hai góc khác nhau: đánh giá cho bạn *mức chất lượng tối thiểu*, định tuyến và lưu cache giúp bạn giữ *chi phí* càng sát mức đó càng tốt.

## Cân nhắc Triển khai Doanh nghiệp

**Quản trị.** Đại lý lưu trữ thừa hưởng RBAC, an toàn nội dung và ghi nhật ký kiểm tra của Foundry. Cấp cho mỗi đại lý một danh tính được quản lý với đặc quyền tối thiểu cần thiết — quyền đọc kiến thức, truy cập có phạm vi API hỗ trợ, không hơn.

**Con người trong vòng lặp.** Một số hành động quá quan trọng không thể tự động hóa hoàn toàn — hoàn tiền, xóa tài khoản, chuyển lên đội pháp lý. Microsoft Agent Framework hỗ trợ công cụ **cần phê duyệt**: đại lý đề xuất hành động, thực thi tạm dừng, con người phê duyệt hoặc từ chối, luồng công việc tiếp tục. Bạn thấy nguyên thủy này trong [Bài 6](../06-building-trustworthy-agents/README.md); giờ bạn triển khai nó.

**MCP trong sản xuất.** [MCP](../11-agentic-protocols/README.md) cho phép đại lý của bạn tiêu thụ công cụ bên ngoài qua giao diện chuẩn. Trong sản xuất, coi mỗi máy chủ MCP là ranh giới không tin cậy: khoá phiên bản máy chủ, chạy với danh tính có phạm vi, xác thực kết quả, và không bao giờ tiết lộ bí mật. Máy chủ MCP là phụ thuộc, và phụ thuộc được cập nhật, kiểm toán và giới hạn tốc độ.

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

Ba sơ đồ đó — phát triển, triển khai, chạy thời gian thực — là cùng một đại lý ở ba giai đoạn đời sống. Phòng thực hành tiếp theo sẽ hướng dẫn bạn xây dựng nó.

## Phòng Thực Hành: Đại Lý Hỗ Trợ Khách Hàng Sẵn Sàng Sản Xuất

Mở [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) và làm theo từ đầu đến cuối. Bạn sẽ tập hợp một **đại lý hỗ trợ khách hàng Contoso** với mọi mối quan tâm sản xuất được tích hợp:

1. **Gọi công cụ** — tra cứu trạng thái đơn hàng và mở phiếu hỗ trợ.
2. **RAG** — trả lời câu hỏi chính sách từ cơ sở tri thức (Azure AI Search, với phương án dự phòng bộ nhớ để sổ tay chạy mà không cần tài nguyên Search).
3. **Bộ nhớ** — nhớ khách hàng qua các lượt hội thoại.
4. **Định tuyến mô hình** — bộ phân loại độ phức tạp định tuyến mỗi yêu cầu đến mô hình nhỏ hoặc lớn.
5. **Lưu cache phản hồi** — câu hỏi lặp lại được phục vụ từ cache.
6. **Phê duyệt con người** — hoàn tiền trên ngưỡng tạm dừng để phê duyệt.
7. **Đường ống đánh giá** — bộ kiểm thử nhỏ ngoại tuyến đánh giá đại lý và làm cửa ải phát hành.
8. **Khả năng quan sát** — theo dấu OpenTelemetry quanh mỗi yêu cầu.

### Hướng dẫn

Sổ tay được tổ chức sao cho mỗi mối quan tâm sản xuất là một phần riêng biệt, có thể chạy được. Trọng tâm là bộ xử lý yêu cầu kèm định tuyến và lưu cache:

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

Cửa ải đánh giá bảo vệ một phát hành trông như thế này:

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

Đọc từng dòng — sổ tay giữ các nguyên thủy nhỏ để không có gì bị ẩn sau một cuộc gọi khung.

## Xác thực Đại lý Đã Triển khai bằng Kiểm thử Khói

Cửa ải đánh giá ở trên chạy *ngoại tuyến* với đối tượng đại lý của bạn. Khi đại lý đã được triển khai như Đại lý Được Lưu trữ, bạn cần thêm một kiểm tra rẻ hơn: **điểm cuối triển khai có thực sự trả lời không?**

Triển khai "thành công" chỉ chứng minh mặt điều khiển chấp nhận định nghĩa — không chứng minh đại lý phản hồi. Một phụ thuộc mất, định tuyến mô hình lỗi, hoặc kết nối hết hạn có thể để lại một triển khai màu xanh nhưng không trả lời gì. Một **kiểm thử khói** phát hiện điều đó trong vài giây, mỗi lần triển khai, không tốn kém như đánh giá toàn bộ.

Kho lưu trữ này cung cấp một đường ống kiểm thử khói sẵn dùng trên GitHub Action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Danh mục** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) chứa các lời nhắc và khẳng định cho đại lý hỗ trợ Contoso (câu trả lời chính sách dựa trên cơ sở, tra cứu đơn hàng, giữ chủ đề, và duy trì liên tục trong chuỗi đa lượt). Các danh mục cho các đại lý bài học khác được đặt cạnh nó — xem [`tests/README.md`](../tests/README.md).
- **Quy trình làm việc** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) đăng nhập với Azure OIDC và gửi POST mỗi lời nhắc tới điểm cuối Responses của đại lý, thất bại công việc nếu có bất kỳ khẳng định nào không đúng.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Chạy nó từ tab **Actions** sau khi đại lý của bạn được triển khai, cung cấp điểm cuối dự án Foundry và tên đại lý của bạn. Định danh liên kết cần vai trò **Azure AI User** ở phạm vi dự án Foundry. Hãy tưởng tượng các lớp như một kim tự tháp: kiểm tra khói (có thể tiếp cận và phản hồi?) chạy mỗi lần triển khai, đánh giá ngoại tuyến (đủ tốt để phát hành?) chạy trước khi thăng cấp, và đánh giá trực tuyến (hiệu quả ra sao khi sử dụng thực tế?) chạy liên tục.

## Kiểm tra kiến thức

Kiểm tra hiểu biết của bạn trước khi chuyển sang bài tập.

**1. Đại khái, "mô hình" chiếm bao nhiêu phần của đại lý sản xuất, và phần còn lại là gì?**

<details>
<summary>Trả lời</summary>

Mô hình chỉ là phần nhỏ trong hệ thống — thường được trích dẫn khoảng 20%. Phần còn lại là bộ khung vận hành: lưu trữ và quản lý phiên bản, định danh và RBAC, trạng thái bên ngoài, xử lý lỗi, theo dõi chi phí, đánh giá, và kiểm soát người dùng can thiệp. Việc chuyển sang sản xuất chủ yếu liên quan đến xây dựng mọi thứ *xung quanh* vòng suy luận.
</details>

**2. Khi nào bạn chọn Đại lý được lưu trữ thay vì đại lý lưu trữ phía khách?**

<details>
<summary>Trả lời</summary>

Chọn đại lý được lưu trữ khi bạn muốn giữ khung và vòng suy luận của riêng mình trong khi Foundry quản lý lưu trữ container, điểm cuối, mở rộng, định danh, và quan sát. Bạn vẫn duy trì mã và phụ thuộc. Chọn đại lý lưu trữ phía khách khi mã đó cần giữ trong tiến trình ứng dụng của bạn; chọn đại lý lời nhắc khi bạn muốn Foundry cũng điều phối.
</details>

**3. Tại sao một đại lý có thể mở rộng cần phải không trạng thái trong bộ nhớ tiến trình riêng của nó?**

<details>
<summary>Trả lời</summary>

Để bất kỳ phiên bản nào cũng có thể xử lý bất kỳ yêu cầu nào, điều này cho phép mở rộng theo chiều ngang mà không cần phiên dính. Trạng thái cuộc trò chuyện theo người dùng được đưa ra ngoài lưu trữ chủ đề hoặc dịch vụ bộ nhớ. Nếu trạng thái nằm trong bộ nhớ tiến trình, bạn sẽ mất nó khi khởi động lại và không thể phân phối tải tự do.
</details>

**4. Vấn đề gì mà định tuyến mô hình giải quyết, và nó liên quan thế nào đến đánh giá?**

<details>
<summary>Trả lời</summary>

Định tuyến gửi các yêu cầu đơn giản đến mô hình nhỏ, rẻ, nhanh và dành mô hình lớn cho việc suy luận thực thụ, kiểm soát cả độ trễ và chi phí. Nó liên quan đến đánh giá vì đánh giá là thứ *chứng minh* mô hình nhỏ đủ tốt cho một loại yêu cầu — định tuyến mà không có đánh giá là phỏng đoán.
</details>

**5. "Cổng đánh giá" là gì và nó nằm ở đâu trong vòng đời?**

<details>
<summary>Trả lời</summary>

Cổng đánh giá chạy tập kiểm thử ngoại tuyến trên phiên bản đại lý mới và ngăn triển khai nếu tỷ lệ vượt qua không đạt ngưỡng. Nó nằm giữa "phiên bản" và "triển khai" trong vòng đời, biến chất lượng thành điều kiện tiên quyết để phát hành thay vì thứ bạn kiểm tra sau khi phát hành.
</details>

**6. Tại sao máy chủ MCP nên được coi là biên giới không tin cậy trong môi trường sản xuất?**

<details>
<summary>Trả lời</summary>

Vì nó là một phụ thuộc bên ngoài mà đại lý của bạn gọi đến. Bạn nên cố định phiên bản của nó, chạy với định danh giới hạn, xác thực đầu ra, giới hạn tỷ lệ, và không bao giờ tiết lộ bí mật cho nó — kỷ luật tương tự như với bất kỳ phụ thuộc bên thứ ba nào. Đầu ra của nó ảnh hưởng đến suy luận của đại lý, nên tin tưởng không xác thực là rủi ro bảo mật.
</details>

**7. Thay đổi đơn lẻ nào thường có tác động lớn nhất đến chi phí đại lý sản xuất, và tại sao?**

<details>
<summary>Trả lời</summary>

Kích thước mô hình phù hợp — sử dụng mô hình nhỏ nhất vẫn vượt qua cổng đánh giá của bạn. Chi phí chi phối bởi số token, và mô hình nhỏ hơn mà đạt chuẩn chất lượng gần như luôn rẻ hơn mô hình lớn. Bộ nhớ đệm và định tuyến sau đó giảm chi phí hơn nữa, nhưng chọn mô hình cơ sở phù hợp có ảnh hưởng lớn nhất ngay từ đầu.
</details>

**8. Thuộc tính span như `customer.tier` và `routed.model` đóng vai trò gì trong quan sát?**

<details>
<summary>Trả lời</summary>

Chúng biến các truy vết thô thành các câu hỏi kinh doanh có thể trả lời. Không có thuộc tính bạn chỉ có một bức tường các spans; có thuộc tính bạn có thể hỏi "khách hàng doanh nghiệp có bị định tuyến quá nhiều đến mô hình nhỏ không?" hoặc "mô hình nào xử lý các yêu cầu chậm nhất của chúng ta?" Thuộc tính là cách bạn phân đoạn dữ liệu theo các chiều quan trọng với vận hành của bạn.
</details>

## Bài tập

Lấy đại lý hỗ trợ khách hàng từ phòng lab và gia cố cho một kịch bản cụ thể: **một đại lý hỗ trợ thanh toán đăng ký cho một công ty SaaS.**

Bài nộp của bạn nên:

1. **Thay thế công cụ** bằng các công cụ liên quan đến thanh toán: `get_subscription_status`, `get_invoice`, và `issue_credit` (khoản tín dụng trên $50 yêu cầu phê duyệt con người).
2. **Thêm ba tài liệu RAG** bao phủ chính sách hoàn tiền của công ty, chu kỳ thanh toán và chính sách hủy.
3. **Mở rộng tập đánh giá** ít nhất tám trường hợp, bao gồm ít nhất hai trường hợp *nên* kích hoạt con đường phê duyệt con người, và xác nhận cổng đánh giá của bạn đúng khi cho phép hoặc không.
4. **Thêm một báo cáo chi phí**: sau khi chạy mười truy vấn hỗn hợp qua đại lý, in ra bao nhiêu chuyển đến mô hình nhỏ, bao nhiêu đến mô hình lớn, và bao nhiêu được phục vụ từ bộ nhớ đệm.

Viết một đoạn văn ngắn (trong ô markdown) giải thích luật định tuyến mô hình bạn chọn và cách bạn xác thực nó với lưu lượng thực. Không có câu trả lời đúng duy nhất — bạn được đánh giá dựa trên việc các mối quan ngại sản xuất được liên kết đồng bộ.

## Tóm tắt

Trong bài học này, bạn đã chuyển một đại lý từ nguyên mẫu sang sản xuất với Microsoft Foundry:

- Việc chuyển sang sản xuất chủ yếu là về **khung vận hành** xung quanh mô hình — lưu trữ, định danh, trạng thái, xử lý lỗi, chi phí, chất lượng, và niềm tin.
- Bạn đã học ba **mẫu triển khai** — lưu trữ phía khách, Đại lý được lưu trữ, và Quy trình Đại lý — và khi nào dùng từng loại.
- Bạn đã đi qua **vòng đời đại lý**, nơi đánh giá ngoại tuyến **đóng vai trò cổng phát hành** và quan sát trực tuyến giúp đưa lỗi trở lại tập kiểm thử.
- Bạn đã áp dụng **chiến lược mở rộng** — thiết kế không trạng thái, định tuyến mô hình, bộ nhớ đệm, và đồng thời giới hạn — và liên kết chúng với **tối ưu chi phí**.
- Bạn đã kết nối **kiểm soát doanh nghiệp**: RBAC, phê duyệt người dùng can thiệp, và tích hợp MCP an toàn trong sản xuất.
- Bạn đã xây dựng một **đại lý hỗ trợ khách hàng sẵn sàng sản xuất** liên kết tất cả các mối quan ngại này thành mã có thể chạy được.

Bài học tiếp theo sẽ đi theo chiều ngược lại: thay vì mở rộng đại lý lên đám mây, bạn sẽ đưa chúng *xuống* một máy phát triển đơn và chạy hoàn toàn cục bộ.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Tài liệu Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Tổng quan Dịch vụ Đại lý Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Khung Đại lý Microsoft</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Bộ định tuyến Mô hình trong Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Hành động GitHub Kiểm tra Khói AI</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Giao thức Ngữ cảnh Mô hình (MCP)</a>

## Bài học trước

[Xây dựng Đại lý Sử dụng Máy tính (CUA)](../15-browser-use/README.md)

## Bài học tiếp theo

[Tạo Đại lý AI Cục bộ](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->