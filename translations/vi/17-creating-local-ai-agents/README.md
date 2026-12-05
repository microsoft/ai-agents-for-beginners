# Tạo các Đại lý AI Cục bộ Sử dụng Microsoft Foundry Local và Qwen

![Tạo các Đại lý AI Cục bộ](../../../translated_images/vi/lesson-17-thumbnail.f86434c595a408fc.webp)

Bài học trước đây đã mở rộng các đại lý *lên* đám mây. Bài học này đưa chúng *xuống* trên một máy duy nhất. Cuối cùng, bạn sẽ có một trợ lý kỹ thuật hoạt động, có khả năng suy luận, gọi công cụ, đọc các tập tin của bạn và tìm kiếm tài liệu — **mà không một lần gọi suy luận trên đám mây.**

Tại sao bạn lại muốn điều đó? Ba lý do thường xuyên xuất hiện trong công việc kỹ thuật thực tế:

- **Quyền riêng tư.** Mã và tài liệu không bao giờ rời khỏi máy. Không có lời nhắc, đoạn mã hoặc dữ liệu khách hàng nào vượt qua ranh giới mạng.
- **Chi phí.** Suy luận cục bộ không tính phí theo token. Bạn có thể lặp lại cả ngày với chi phí điện năng.
- **Ngoại tuyến.** Trên máy bay, trong cơ sở bảo mật hoặc khi mất mạng, đại lý vẫn hoạt động.

Điều cần lưu ý là bạn đang đổi một mô hình đám mây tiên tiến lấy một **Mô Hình Ngôn Ngữ Nhỏ (SLM)** chạy trên CPU, GPU hoặc NPU của bạn. Bài học này nói về việc xây dựng các đại lý *tốt* trong giới hạn đó thay vì giả vờ không có giới hạn.

## Giới thiệu

Bài học này sẽ đề cập đến:

- **Mô Hình Ngôn Ngữ Nhỏ (SLMs)** — chúng là gì, điểm mạnh và điểm yếu của chúng.
- **Microsoft Foundry Local** — môi trường chạy tải xuống và phục vụ mô hình ngay trên thiết bị qua **API tương thích OpenAI**.
- **Mô hình gọi hàm Qwen** — các SLM đáng tin cậy tạo ra các cuộc gọi công cụ, điều này giúp các *đại lý* cục bộ (không chỉ là chat cục bộ) trở nên khả thi.
- **Công cụ cục bộ, RAG cục bộ, và MCP cục bộ** — mang đến khả năng cho đại lý mà không cần đám mây.
- **Mẫu lai** — khi nào giữ mọi thứ cục bộ và khi nào cần sử dụng đám mây.

## Mục tiêu học tập

Sau khi hoàn thành bài học, bạn sẽ biết cách:

- Giải thích các đánh đổi của SLM và chọn trường hợp sử dụng đại lý cục bộ phù hợp.
- Phục vụ mô hình Qwen cục bộ với Foundry Local và kết nối qua endpoint tương thích OpenAI.
- Xây dựng một đại lý gọi công cụ chạy hoàn toàn trên trạm làm việc của bạn.
- Thêm RAG cục bộ qua tài liệu của bạn bằng cơ sở dữ liệu vector cục bộ (Chroma).
- Kết nối đại lý với máy chủ MCP cục bộ và suy nghĩ về thiết kế lai giữa cục bộ và đám mây.

## Điều kiện tiên quyết

Bài học này giả định bạn đã hoàn thành các bài học trước và thành thạo:

- [Sử dụng Công cụ](../04-tool-use/README.md) (Bài 4) và [Agentic RAG](../05-agentic-rag/README.md) (Bài 5).
- [Giao thức Agentic / MCP](../11-agentic-protocols/README.md) (Bài 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Bài 14).

Bạn cũng sẽ cần:

- Một trạm làm việc phát triển. **8 GB RAM là mức tối thiểu thực tế**; 16 GB trở lên thì thoải mái. GPU hoặc NPU giúp tăng tốc nhưng không bắt buộc.
- Cài đặt **Microsoft Foundry Local** (xem phần thiết lập bên dưới).
- Python 3.12+ và các gói trong kho lưu trữ [`requirements.txt`](../../../requirements.txt), cùng `foundry-local-sdk` (2.x), `openai` và `chromadb` cho bài học này.

## Mô hình Ngôn ngữ Nhỏ: Công cụ Phù hợp cho Công việc Cục bộ

Một mô hình đám mây tiên tiến có hàng trăm tỷ tham số và được chạy trong trung tâm dữ liệu. Một SLM có vài tỷ tham số và phải vừa trong RAM của laptop bạn. Sự khác biệt này thiết lập kỳ vọng rõ ràng.

**SLMs mạnh về:**

- Nhiệm vụ có cấu trúc, giới hạn — phân loại, trích xuất, tóm tắt tài liệu đã biết.
- **Gọi công cụ** — quyết định chức năng nào được gọi và với các tham số nào.
- Lặp nhanh, rẻ, và riêng tư trên dữ liệu của bạn.

**SLMs yếu hơn ở:**

- Suy luận mở, đa bước qua ngữ cảnh lớn.
- Kiến thức thế giới rộng (do đã thấy ít hơn, và dễ quên hơn).

Chiến lược thắng cuộc cho các đại lý cục bộ là: **để SLM điều phối, và để công cụ đảm nhận công việc nặng.** Mô hình không cần *biết* codebase bạn — nó chỉ cần biết khi nào gọi `read_file` và `search_docs`. Điều này tận dụng điểm mạnh của SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** là một môi trường chạy nhẹ tải xuống, quản lý và phục vụ mô hình hoàn toàn trên máy của bạn. Tính năng quan trọng nhất với chúng ta là nó cung cấp một **endpoint HTTP tương thích OpenAI** — nghĩa là SDK OpenAI và client OpenAI trong Microsoft Agent Framework hoạt động với nó chỉ bằng cách thay đổi `base_url`. Mọi thứ bạn học về xây dựng đại lý chuyển sang trực tiếp; chỉ endpoint chuyển từ đám mây sang `localhost`.

Foundry Local cũng tự động chọn bản dựng mô hình phù hợp nhất cho phần cứng của bạn — bản dựng CPU, CUDA/GPU hay NPU — vì vậy bạn không cần tự tối ưu theo máy.

### Thiết lập

Cài đặt Foundry Local (xem [tài liệu](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) cho hệ điều hành của bạn), rồi xác nhận nó hoạt động:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Khi dịch vụ chạy, bạn sẽ có một endpoint tương thích OpenAI cục bộ (thường là `http://localhost:PORT/v1`). Notebook dùng `foundry-local-sdk` để tải và tải mô hình rồi khởi động endpoint, sau đó lấy URL từ SDK, bạn không cần cứng mã số cổng.

## Gọi hàm Qwen: Tại sao Quan trọng

Một đại lý chỉ là đại lý khi nó có thể gọi công cụ. Nhiều SLM có thể chat nhưng tạo ra các cuộc gọi công cụ không đáng tin cậy và không hợp lệ. Mô hình **Qwen** được huấn luyện cho gọi hàm và tạo ra cấu trúc cuộc gọi công cụ đúng chuẩn đều đặn — điều này làm cho mô hình chat cục bộ trở thành đại lý *cục bộ*.

Quy trình là vòng gọi công cụ chuẩn mà bạn đã biết, chỉ chạy trên thiết bị:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## RAG Cục bộ

Tìm kiếm tài liệu là nơi đại lý cục bộ phát huy hiệu quả. Thay vì hi vọng SLM đã ghi nhớ tài liệu framework của bạn, bạn nhúng những tài liệu đó vào một **cơ sở dữ liệu vector cục bộ** và để đại lý truy xuất các đoạn liên quan theo yêu cầu.

Chúng ta dùng **Chroma**, một kho vector nhúng chạy cùng tiến trình không cần máy chủ quản lý. Toàn bộ quy trình là cục bộ: mô hình nhúng cục bộ → vector cục bộ → truy xuất cục bộ → SLM cục bộ.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Đây là mẫu Agentic RAG giống như Bài 5 — chỉ khác là mọi thành phần chạy trên máy bạn.

## Máy chủ MCP Cục bộ

[MCP](../11-agentic-protocols/README.md) là một cơ chế truyền tải, không phải dịch vụ đám mây. Máy chủ MCP có thể chạy như một tiến trình cục bộ trên `stdio`, cung cấp công cụ cho đại lý của bạn qua giao thức chuẩn. Điều này cho phép bạn tận dụng hệ sinh thái MCP ngày càng lớn — truy cập hệ thống tệp, thao tác git, truy vấn cơ sở dữ liệu — hoàn toàn ngoại tuyến.

Tư thế an ninh khác với đám mây nhưng không mất tích: máy chủ MCP cục bộ vẫn chạy với quyền của người dùng bạn, vì vậy hãy giới hạn phạm vi chạm của nó (một thư mục dự án, không phải toàn bộ thư mục home) và coi đầu ra của nó là đầu vào để kiểm tra trước.

## Mẫu Lai Đám mây và Cục bộ

Ưu tiên cục bộ không có nghĩa là chỉ cục bộ. Hệ thống trưởng thành sẽ định tuyến theo tính nhạy cảm và độ khó:

| Tình huống | Nơi chạy |
| --- | --- |
| Mã / dữ liệu nhạy cảm, hoặc ngoại tuyến | **SLM Cục bộ** |
| Nhiệm vụ đơn giản, giới hạn | **SLM Cục bộ** (rẻ, nhanh) |
| Suy luận đa bước khó trên dữ liệu không nhạy cảm | **Mô hình đám mây** |
| Mọi thứ khi mất mạng | **SLM Cục bộ** (giảm chất lượng một cách mềm mại) |

Điều này phản chiếu ý tưởng **định tuyến mô hình** từ Bài 16 — ngoại trừ "một trong các mô hình" giờ là máy của bạn. Thiết kế chắc chắn sẽ tự chuyển về cục bộ khi đám mây không sẵn có, để đại lý giảm chất lượng thay vì hỏng hoàn toàn.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Thực hành: Trợ lý Kỹ thuật Cục bộ

Mở [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) và làm theo. Bạn sẽ xây dựng một **trợ lý kỹ thuật cục bộ** chạy hoàn toàn trên trạm làm việc của bạn và có thể:

1. **Gọi công cụ** — qua gọi hàm Qwen qua Foundry Local.
2. **Thực hiện thao tác tệp cục bộ** — liệt kê và đọc các tệp trong thư mục dự án.
3. **Phân tích mã** — báo cáo các chỉ số cơ bản của tệp nguồn.
4. **Tìm kiếm tài liệu** — RAG cục bộ qua thư mục tài liệu với Chroma.
5. **Sử dụng MCP** — kết nối với máy chủ MCP cục bộ (bỏ qua nhẹ nhàng nếu không có cấu hình).

Không sử dụng suy luận đám mây ở bất kỳ điểm nào.

### Hướng dẫn

Trợ lý kết nối với Foundry Local qua endpoint tương thích OpenAI, nên mã đại lý gần như giống hệt bài học đám mây — chỉ thay client:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Các công cụ là các hàm Python thông thường giới hạn trong thư mục dự án:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Lưu ý kiểm tra sandbox — ngay cả ở cấp cục bộ, một công cụ đọc đường dẫn tùy ý là rủi ro. Notebook giữ mọi công cụ giới hạn trong một thư mục gốc dự án.

## Kiểm tra kiến thức

Kiểm tra hiểu biết của bạn trước khi tiếp tục bài tập.

**1. Hãy nêu hai lý do cụ thể để chạy đại lý cục bộ thay vì trên đám mây.**

<details>
<summary>Đáp án</summary>

Bất kỳ hai trong số: **quyền riêng tư** (mã và dữ liệu không rời khỏi máy), **chi phí** (không tính phí suy luận theo token), và **khả năng ngoại tuyến** (hoạt động khi không có mạng — trên máy bay, trong cơ sở bảo mật, hoặc khi mất điện). Các hạn chế tuân thủ/chính sách cấm gửi dữ liệu ra ngoài thiết bị là lý do phổ biến cho quyền riêng tư.
</details>

**2. Phân công công việc được khuyến nghị giữa SLM và công cụ của nó trong đại lý cục bộ là gì, và vì sao?**

<details>
<summary>Đáp án</summary>

Để SLM **điều phối** (quyết định công cụ nào gọi và với tham số gì) và để **công cụ thực hiện công việc nặng** (đọc tập tin, truy xuất tài liệu, tính toán kết quả). SLM mạnh trong các quyết định giới hạn như chọn công cụ nhưng yếu hơn về kiến thức rộng và suy luận dài, nên dựa vào công cụ tận dụng điểm mạnh.
</details>

**3. Điều gì làm cho bạn có thể tái sử dụng mã đại lý đám mây với Foundry Local?**

<details>
<summary>Đáp án</summary>

Foundry Local cung cấp **endpoint HTTP tương thích OpenAI**. SDK OpenAI và client OpenAI trong Agent Framework chỉ cần đổi `base_url` (và dùng khóa API giả cục bộ). Mọi phần còn lại trong mã đại lý giữ nguyên.
</details>

**4. Tại sao chúng ta dùng mô hình gọi hàm Qwen thay vì bất kỳ SLM nào?**

<details>
<summary>Đáp án</summary>

Vì một đại lý phải tạo ra các **cuộc gọi công cụ** đáng tin cậy và đúng dạng. Nhiều SLM có thể chat nhưng phát ra các cuộc gọi công cụ không đúng hoặc không nhất quán. Mô hình Qwen được huấn luyện gọi hàm và tạo cuộc gọi công cụ ổn định, biến mô hình chat cục bộ thành đại lý cục bộ.
</details>

**5. Trong quy trình RAG cục bộ, thành phần nào chạy trên máy?**

<details>
<summary>Đáp án</summary>

Tất cả: mô hình nhúng, cơ sở dữ liệu vector (Chroma, trên đĩa), bước truy xuất, và SLM. Tài liệu được nhúng, lưu trữ, truy xuất và suy luận hoàn toàn cục bộ — không thành phần nào chạm tới đám mây.
</details>

**6. Máy chủ MCP cục bộ chạy trên máy bạn. Liệu nó có tự động an toàn? Bạn nên cẩn trọng ra sao?**

<details>
<summary>Đáp án</summary>

Không. Máy chủ MCP cục bộ chạy với quyền người dùng của bạn, nên có thể truy cập mọi thứ bạn có thể. Giới hạn phạm vi nó cần (ví dụ: một thư mục dự án thôi, không phải thư mục home toàn bộ) và coi đầu ra của nó như đầu vào để kiểm tra trước khi xử lý.
</details>

**7. Mô tả một quy tắc định tuyến lai hợp lý bao gồm mô hình cục bộ.**

<details>
<summary>Đáp án</summary>

Định tuyến các yêu cầu nhạy cảm hoặc ngoại tuyến đến SLM cục bộ; định tuyến các tác vụ đơn giản, giới hạn đến SLM cục bộ để nhanh và tiết kiệm; định tuyến suy luận đa bước khó trên dữ liệu không nhạy cảm đến mô hình đám mây; và chuyển về SLM cục bộ nếu đám mây không sẵn có để đại lý giảm chất lượng nhẹ nhàng thay vì lỗi hoàn toàn. Đây là định tuyến mô hình (Bài 16) với máy cục bộ là một mô hình.
</details>

**8. Mức RAM tối thiểu thực tế để chạy đại lý cục bộ trong bài học là bao nhiêu? Nhiều RAM hơn mang lại lợi ích gì?**

<details>
<summary>Đáp án</summary>

Khoảng **8 GB** là tối thiểu thực tế; 16 GB trở lên thì thoải mái. Nhiều RAM hơn cho phép chạy các mô hình lớn và năng lực hơn cũng như giữ nhiều ngữ cảnh trong bộ nhớ. GPU hoặc NPU tăng tốc suy luận nhưng không bắt buộc — Foundry Local chọn bản dựng CPU nếu không có bộ gia tốc.
</details>

## Bài tập

Mở rộng trợ lý kỹ thuật cục bộ thành một **người đánh giá tài liệu cục bộ** cho một dự án nhỏ bạn chọn (có thể dùng một trong các thư mục bài học của kho này).

Bài nộp của bạn nên:

1. **Lập chỉ mục thư mục tài liệu/mã thực tế** vào Chroma (ít nhất năm tệp).
2. **Thêm công cụ `find_todos`** quét dự án để tìm các bình luận `TODO`/`FIXME` và trả về chúng kèm theo file và số dòng — giữ nguyên kiểm tra sandbox như `read_file`.
3. **Đặt cho agent ba câu hỏi** buộc nó phải kết hợp công cụ: một câu hỏi RAG thuần túy, một câu hỏi yêu cầu đọc một file cụ thể, và một câu hỏi yêu cầu tìm TODOs.
4. **Đo lường nó**: đo thời gian cho mỗi trong ba câu trả lời và ghi chú chúng trong một ô markdown. Bình luận liệu độ trễ có chấp nhận được với quy trình làm việc của bạn hay không.

Sau đó viết một đoạn ngắn về **những gì bạn sẽ di chuyển lên đám mây và những gì sẽ giữ lại cục bộ** cho reviewer này, và lý do tại sao. Bạn được đánh giá dựa trên việc các thành phần cục bộ được kết nối đúng cách và liệu cách suy luận kết hợp của bạn có hợp lý — không phải dựa trên chất lượng mô hình.

## Tóm tắt

Trong bài học này, bạn đã xây dựng một agent chạy hoàn toàn trên máy của bạn:

- **SLMs** đánh đổi phạm vi cho bảo mật, chi phí và hoạt động ngoại tuyến — và nổi bật khi chúng **điều phối công cụ** thay vì tự mang toàn bộ kiến thức.
- **Foundry Local** phục vụ các mô hình trên thiết bị phía sau **điểm cuối tương thích OpenAI**, vì vậy mã agent trên đám mây của bạn chỉ cần thay đổi một dòng.
- **Mô hình gọi hàm Qwen** giúp việc gọi công cụ cục bộ trở nên đáng tin cậy — và do đó làm cho các *agent* cục bộ khả thi.
- **Local RAG** (Chroma) và **MCP cục bộ** mang lại khả năng cho agent mà không phải rời khỏi máy.
- **Mẫu lai** cho phép bạn định tuyến theo độ nhạy và độ khó, với giải pháp dự phòng cục bộ mượt mà.

Điều này hoàn thành vòng triển khai: Bài học 16 mở rộng các agent vào Microsoft Foundry, và bài học này thu nhỏ chúng xuống một workstation duy nhất. Bài học tiếp theo sẽ tập trung vào bảo mật các agent đã triển khai.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Tài liệu Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Tài liệu Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Tài liệu gọi hàm Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Cơ sở dữ liệu vector Chroma</a>

## Bài học trước

[Triển khai Agent có thể mở rộng](../16-deploying-scalable-agents/README.md)

## Bài học tiếp theo

[Bảo mật Agent AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->