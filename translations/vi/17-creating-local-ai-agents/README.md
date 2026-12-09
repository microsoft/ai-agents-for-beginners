# Tạo tác tử AI cục bộ bằng Microsoft Foundry Local và Qwen

![Tạo tác tử AI cục bộ](../../../translated_images/vi/lesson-17-thumbnail.f86434c595a408fc.webp)

Bài học trước đã mở rộng quy mô tác tử *lên* đám mây. Bài học này đưa chúng *xuống* một máy duy nhất. Khi hoàn thành, bạn sẽ có một trợ lý kỹ thuật hoạt động được, có khả năng suy luận, gọi công cụ, đọc tệp và tìm kiếm tài liệu — **mà không thực hiện bất kỳ lệnh suy luận nào trên đám mây.**

Tại sao bạn lại muốn làm vậy? Có ba lý do thường xuyên xuất hiện trong công việc kỹ thuật thực tế:

- **Quyền riêng tư.** Mã và tài liệu không bao giờ rời khỏi máy. Không lời nhắc, đoạn mã hay dữ liệu khách hàng nào vượt qua ranh giới mạng.
- **Chi phí.** Suy luận cục bộ không mất phí theo token. Bạn có thể lặp lại cả ngày chỉ với chi phí tiền điện.
- **Ngoại tuyến.** Trên máy bay, trong cơ sở bảo mật hoặc khi xảy ra sự cố, tác tử vẫn hoạt động.

Điểm đánh đổi là bạn thay mô hình đám mây tiên tiến bằng một **Mô hình Ngôn ngữ Nhỏ (SLM)** chạy trên CPU, GPU hoặc NPU của mình. Bài học này hướng dẫn cách xây dựng những tác tử *hoạt động tốt* trong giới hạn đó, thay vì giả vờ như giới hạn ấy không tồn tại.

## Giới thiệu

Bài học này sẽ đề cập đến:

- **Mô hình Ngôn ngữ Nhỏ (SLM)** — chúng là gì, phát huy thế mạnh ở đâu và hạn chế ở đâu.
- **Microsoft Foundry Local** — môi trường chạy tải xuống và cung cấp mô hình trên thiết bị thông qua **API tương thích với OpenAI**.
- **Các mô hình Qwen hỗ trợ gọi hàm** — những SLM tạo ra lệnh gọi công cụ một cách đáng tin cậy, nhờ đó có thể xây dựng *tác tử* cục bộ (chứ không chỉ trò chuyện cục bộ).
- **Công cụ, RAG và MCP cục bộ** — cung cấp khả năng cho tác tử mà không cần đám mây.
- **Mẫu kết hợp** — khi nào nên giữ mọi thứ ở cục bộ và khi nào nên dùng đám mây.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Giải thích các điểm đánh đổi của SLM và lựa chọn những trường hợp sử dụng tác tử cục bộ phù hợp.
- Cung cấp một mô hình Qwen cục bộ bằng Foundry Local và kết nối với mô hình qua điểm cuối tương thích với OpenAI.
- Xây dựng một tác tử gọi công cụ chạy hoàn toàn trên máy trạm của bạn.
- Thêm RAG cục bộ trên tài liệu của riêng bạn bằng cơ sở dữ liệu vector cục bộ (Chroma).
- Kết nối tác tử với máy chủ MCP cục bộ và phân tích các thiết kế kết hợp cục bộ/đám mây.

## Điều kiện tiên quyết

Bài học này giả định bạn đã hoàn thành các bài học trước và thành thạo những nội dung sau:

- [Sử dụng công cụ](../04-tool-use/README.md) (Bài học 4) và [RAG tác tử](../05-agentic-rag/README.md) (Bài học 5).
- [Giao thức tác tử / MCP](../11-agentic-protocols/README.md) (Bài học 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Bài học 14).

Bạn cũng sẽ cần:

- Máy trạm dành cho nhà phát triển. **8 GB RAM là mức tối thiểu thực tế**; 16 GB trở lên sẽ thoải mái. GPU hoặc NPU sẽ hữu ích nhưng không bắt buộc.
- Đã cài đặt **Microsoft Foundry Local** (xem phần thiết lập bên dưới).
- Python 3.12+ và các gói trong kho lưu trữ [`requirements.txt`](../../../requirements.txt), cùng với `foundry-local-sdk` (2.x), `openai` và `chromadb` cho bài học này.

## Mô hình Ngôn ngữ Nhỏ: Công cụ phù hợp cho công việc cục bộ

Một mô hình đám mây tiên tiến có hàng trăm tỷ tham số và được hỗ trợ bởi trung tâm dữ liệu. Một SLM có vài tỷ tham số và phải vừa với RAM máy tính xách tay của bạn. Sự khác biệt đó tạo nên những kỳ vọng rõ ràng.

**SLM làm tốt các việc sau:**

- Các tác vụ có cấu trúc, phạm vi giới hạn — phân loại, trích xuất, tóm tắt một tài liệu đã biết.
- **Gọi công cụ** — quyết định cần gọi hàm nào và dùng đối số nào.
- Lặp lại nhanh chóng, ít tốn kém và riêng tư trên dữ liệu của chính bạn.

**SLM yếu hơn ở các việc sau:**

- Suy luận mở, nhiều bước trên ngữ cảnh lớn.
- Kiến thức thế giới rộng (chúng đã tiếp nhận ít hơn và cũng quên nhiều hơn).

Vì vậy, chiến lược hiệu quả cho tác tử cục bộ là: **để SLM điều phối, còn công cụ đảm nhiệm phần việc nặng.** Mô hình không cần *biết* về kho mã của bạn — nó cần biết khi nào nên gọi `read_file` và `search_docs`. Điều đó khai thác trực tiếp thế mạnh của SLM.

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

**Microsoft Foundry Local** là một môi trường chạy gọn nhẹ, tải xuống, quản lý và cung cấp mô hình hoàn toàn trên máy của bạn. Tính năng quan trọng nhất đối với chúng ta là nó cung cấp một **điểm cuối HTTP tương thích với OpenAI** — nghĩa là OpenAI SDK và OpenAI client của Microsoft Agent Framework đều có thể sử dụng nó chỉ bằng cách thay đổi `base_url`. Mọi thứ bạn đã học về xây dựng tác tử đều được áp dụng trực tiếp; chỉ có điểm cuối được chuyển từ đám mây sang `localhost`.

Foundry Local cũng tự động chọn bản dựng mô hình phù hợp nhất với phần cứng của bạn — bản dựng CPU, CUDA/GPU hoặc NPU — để bạn không phải tự tối ưu hóa cho từng máy.

### Thiết lập

Cài đặt Foundry Local (xem [tài liệu](https://learn.microsoft.com/azure/foundry-local/get-started) dành cho hệ điều hành của bạn), sau đó xác nhận rằng chương trình hoạt động:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Khi dịch vụ đang chạy, bạn sẽ có một điểm cuối cục bộ tương thích với OpenAI (thường là `http://localhost:PORT/v1`). Notebook sử dụng `foundry-local-sdk` để tải xuống và nạp mô hình, cũng như tự khởi chạy điểm cuối, sau đó lấy URL từ SDK, vì vậy bạn không cần ghi cứng cổng.

## Gọi hàm với Qwen: Vì sao điều này quan trọng

Tác tử chỉ thực sự là tác tử nếu có thể gọi công cụ. Nhiều SLM có thể trò chuyện nhưng lại tạo ra các lệnh gọi công cụ không đáng tin cậy hoặc sai định dạng. Các mô hình **Qwen** được huấn luyện để gọi hàm và luôn tạo ra cấu trúc lệnh gọi công cụ đúng định dạng một cách nhất quán — chính điều đó biến mô hình trò chuyện cục bộ thành một *tác tử* cục bộ.

Luồng hoạt động là vòng lặp gọi công cụ tiêu chuẩn mà bạn đã biết, chỉ khác là chạy trên thiết bị:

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

## RAG cục bộ

Tìm kiếm tài liệu là nơi tác tử cục bộ phát huy giá trị. Thay vì hy vọng SLM đã ghi nhớ tài liệu của framework, bạn nhúng tài liệu vào **cơ sở dữ liệu vector cục bộ** và để tác tử truy xuất các đoạn liên quan khi cần.

Chúng ta dùng **Chroma**, một kho lưu trữ vector nhúng chạy trong cùng tiến trình mà không cần quản lý máy chủ. Toàn bộ quy trình đều diễn ra cục bộ: mô hình nhúng cục bộ → vector cục bộ → truy xuất cục bộ → SLM cục bộ.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Đây là cùng một mẫu RAG tác tử trong Bài học 5 — điểm khác biệt duy nhất là mọi thành phần đều chạy trên máy của bạn.

## Máy chủ MCP cục bộ

[MCP](../11-agentic-protocols/README.md) là một giao thức truyền tải, không phải dịch vụ đám mây. Máy chủ MCP có thể chạy dưới dạng tiến trình cục bộ trên `stdio`, cung cấp công cụ cho tác tử qua giao thức tiêu chuẩn. Nhờ đó, bạn có thể tái sử dụng hệ sinh thái máy chủ MCP đang phát triển — truy cập hệ thống tệp, thao tác git, truy vấn cơ sở dữ liệu — hoàn toàn ngoại tuyến.

Mô hình bảo mật khác với trên đám mây, nhưng không có nghĩa là không cần bảo mật: máy chủ MCP cục bộ vẫn chạy với quyền của người dùng, vì vậy hãy giới hạn phạm vi mà nó có thể truy cập (một thư mục dự án, không phải toàn bộ thư mục nhà) và xem đầu ra của nó là dữ liệu đầu vào cần xác thực.

## Mẫu kết hợp đám mây và cục bộ

Ưu tiên cục bộ không có nghĩa là chỉ dùng cục bộ. Các hệ thống trưởng thành định tuyến theo độ nhạy cảm và độ khó:

| Tình huống | Nơi chạy |
| --- | --- |
| Mã / dữ liệu nhạy cảm hoặc khi ngoại tuyến | **SLM cục bộ** |
| Tác vụ đơn giản, có phạm vi giới hạn | **SLM cục bộ** (ít tốn kém, nhanh) |
| Suy luận nhiều bước khó trên dữ liệu không nhạy cảm | **Mô hình đám mây** |
| Mọi thứ trong thời gian xảy ra sự cố | **SLM cục bộ** (suy giảm linh hoạt) |

Điều này tương tự ý tưởng **định tuyến mô hình** trong Bài học 16 — chỉ khác là giờ đây một trong những “mô hình” chính là máy của bạn. Một thiết kế vững chắc sẽ chuyển sang cục bộ khi đám mây không khả dụng, nhờ vậy chất lượng của tác tử giảm dần thay vì ngừng hoạt động hoàn toàn.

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

## Thực hành: Trợ lý kỹ thuật cục bộ

Mở [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) và làm theo hướng dẫn. Bạn sẽ xây dựng một **trợ lý kỹ thuật cục bộ** chạy hoàn toàn trên máy trạm của mình và có thể:

1. **Gọi công cụ** — thông qua tính năng gọi hàm Qwen bằng Foundry Local.
2. **Thực hiện thao tác tệp cục bộ** — liệt kê và đọc tệp trong một thư mục dự án.
3. **Phân tích mã** — báo cáo các chỉ số cơ bản của một tệp mã nguồn.
4. **Tìm kiếm tài liệu** — RAG cục bộ trên thư mục tài liệu bằng Chroma.
5. **Sử dụng MCP** — kết nối với máy chủ MCP cục bộ (bỏ qua một cách linh hoạt nếu chưa cấu hình máy chủ nào).

Không sử dụng suy luận trên đám mây ở bất kỳ bước nào.

### Hướng dẫn

Trợ lý kết nối với Foundry Local thông qua điểm cuối tương thích với OpenAI, vì vậy mã tác tử trông gần như giống hệt các bài học về đám mây — chỉ có client thay đổi:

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

Các công cụ là những hàm Python thông thường, được giới hạn trong một thư mục dự án:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Hãy chú ý đến bước kiểm tra vùng sandbox — ngay cả trên máy cục bộ, một công cụ đọc được các đường dẫn tùy ý cũng là một rủi ro. Notebook giới hạn phạm vi của mọi công cụ trong một thư mục gốc duy nhất của dự án.

## Kiểm tra kiến thức

Hãy kiểm tra mức độ hiểu bài trước khi chuyển sang bài tập.

**1. Nêu hai lý do cụ thể để chạy tác tử cục bộ thay vì trên đám mây.**

<details>
<summary>Đáp án</summary>

Bất kỳ hai lý do nào sau đây: **quyền riêng tư** (mã và dữ liệu không bao giờ rời khỏi máy), **chi phí** (không mất phí suy luận theo token) và **khả năng hoạt động ngoại tuyến** (hoạt động khi không có mạng — trên máy bay, trong cơ sở bảo mật hoặc khi xảy ra sự cố). Các yêu cầu pháp lý/tuân thủ không cho phép gửi dữ liệu ra khỏi thiết bị cũng thường là động lực dẫn đến lý do về quyền riêng tư.
</details>

**2. Cách phân chia công việc được khuyến nghị giữa SLM và các công cụ trong một tác tử cục bộ là gì, và tại sao?**

<details>
<summary>Đáp án</summary>

Để SLM **điều phối** (quyết định gọi công cụ nào và dùng đối số nào), còn để **công cụ đảm nhiệm phần việc nặng** (đọc tệp, truy xuất tài liệu, tính toán kết quả). SLM làm tốt các quyết định có giới hạn như chọn công cụ nhưng yếu hơn về kiến thức rộng và suy luận nhiều bước dài, vì vậy dựa vào công cụ sẽ phát huy thế mạnh của chúng.
</details>

**3. Điều gì cho phép tái sử dụng mã tác tử trên đám mây với Foundry Local?**

<details>
<summary>Đáp án</summary>

Foundry Local cung cấp một **điểm cuối HTTP tương thích với OpenAI**. OpenAI SDK và OpenAI client của Agent Framework có thể sử dụng nó chỉ bằng cách thay đổi `base_url` (và dùng một khóa API giữ chỗ cục bộ). Mọi phần khác trong mã tác tử vẫn giữ nguyên.
</details>

**4. Tại sao chúng ta đặc biệt sử dụng mô hình Qwen hỗ trợ gọi hàm thay vì bất kỳ SLM nào?**

<details>
<summary>Đáp án</summary>

Vì tác tử phải tạo ra **lệnh gọi công cụ** đáng tin cậy và đúng định dạng. Nhiều SLM có thể trò chuyện nhưng tạo ra cấu trúc lệnh gọi công cụ sai định dạng hoặc không nhất quán. Các mô hình Qwen được huấn luyện để gọi hàm và tạo lệnh gọi công cụ nhất quán, nhờ đó biến mô hình trò chuyện cục bộ thành một tác tử cục bộ hoạt động được.
</details>

**5. Trong quy trình RAG cục bộ, những thành phần nào chạy trên máy?**

<details>
<summary>Đáp án</summary>

Tất cả các thành phần: mô hình nhúng, cơ sở dữ liệu vector (Chroma, lưu trên đĩa), bước truy xuất và SLM. Tài liệu được nhúng cục bộ, lưu trữ cục bộ, truy xuất cục bộ và được mô hình cục bộ dùng để suy luận — không thành phần nào truy cập đám mây.
</details>

**6. Máy chủ MCP cục bộ chạy trên máy của bạn. Điều đó có khiến nó tự động an toàn không? Bạn vẫn nên thực hiện biện pháp phòng ngừa nào?**

<details>
<summary>Đáp án</summary>

Không. Máy chủ MCP cục bộ chạy với quyền của người dùng, vì vậy nó có thể truy cập mọi thứ bạn có thể truy cập. Hãy giới hạn phạm vi vào những gì nó cần (ví dụ: một thư mục dự án duy nhất thay vì toàn bộ thư mục nhà) và xem đầu ra của nó là dữ liệu đầu vào cần xác thực trước khi thực hiện hành động.
</details>

**7. Mô tả một quy tắc định tuyến kết hợp hợp lý có sử dụng mô hình cục bộ.**

<details>
<summary>Đáp án</summary>

Định tuyến yêu cầu nhạy cảm hoặc ngoại tuyến đến SLM cục bộ; định tuyến tác vụ đơn giản, có giới hạn đến SLM cục bộ để tăng tốc độ và giảm chi phí; định tuyến các yêu cầu suy luận nhiều bước khó trên dữ liệu không nhạy cảm đến mô hình đám mây; và chuyển về SLM cục bộ nếu đám mây không khả dụng để tác tử suy giảm linh hoạt thay vì ngừng hoạt động. Đây là định tuyến mô hình (Bài học 16), trong đó máy cục bộ là một trong các mô hình.
</details>

**8. Mức RAM tối thiểu thực tế để chạy tác tử cục bộ trong bài học này là bao nhiêu, và nhiều RAM hơn mang lại lợi ích gì?**

<details>
<summary>Đáp án</summary>

Khoảng **8 GB** là mức tối thiểu thực tế; 16 GB trở lên sẽ thoải mái. RAM nhiều hơn cho phép bạn chạy các mô hình lớn hơn, mạnh hơn và giữ nhiều ngữ cảnh hơn trong bộ nhớ. GPU hoặc NPU giúp tăng tốc suy luận nhưng không bắt buộc — Foundry Local sẽ chọn bản dựng CPU khi không có bộ tăng tốc.
</details>

## Bài tập

Mở rộng trợ lý kỹ thuật cục bộ thành một **công cụ đánh giá tài liệu cục bộ** cho một dự án nhỏ do bạn chọn (nếu muốn, hãy dùng một trong các thư mục bài học của kho lưu trữ này).

Bài nộp của bạn cần:

1. **Lập chỉ mục một thư mục tài liệu/mã thực tế** vào Chroma (ít nhất năm tệp).
2. **Thêm một công cụ `find_todos`** quét dự án để tìm các nhận xét `TODO`/`FIXME` và trả về chúng kèm tên tệp và số dòng — đồng thời giữ nguyên bước kiểm tra sandbox như `read_file`.
3. **Đặt cho tác tử ba câu hỏi** buộc nó phải kết hợp các công cụ: một câu hỏi RAG thuần túy, một câu hỏi yêu cầu đọc một tệp cụ thể và một câu hỏi yêu cầu tìm các mục TODO.
4. **Đo lường**: tính thời gian cho từng câu trả lời trong ba câu và ghi lại trong một ô markdown. Nhận xét liệu độ trễ có chấp nhận được cho quy trình làm việc dự kiến của bạn hay không.

Sau đó viết một đoạn văn ngắn về **những gì bạn sẽ chuyển lên đám mây và những gì bạn sẽ giữ lại cục bộ** cho công cụ rà soát này, và lý do. Bạn được đánh giá dựa trên việc các thành phần cục bộ có được kết nối với nhau đúng cách hay không và lập luận về mô hình lai có vững chắc hay không — chứ không phải chất lượng mô hình.

## Tóm tắt

Trong bài học này, bạn đã xây dựng một tác tử chạy hoàn toàn trên máy của mình:

- **SLM** đánh đổi độ bao quát để có quyền riêng tư, chi phí thấp và khả năng hoạt động ngoại tuyến — đồng thời phát huy hiệu quả khi **điều phối các công cụ** thay vì tự mình nắm giữ toàn bộ kiến thức.
- **Foundry Local** cung cấp mô hình ngay trên thiết bị thông qua **điểm cuối tương thích với OpenAI**, vì vậy mã tác tử trên đám mây của bạn có thể được chuyển đổi chỉ bằng một thay đổi dòng lệnh.
- **Các mô hình Qwen hỗ trợ gọi hàm** giúp việc gọi công cụ cục bộ trở nên đáng tin cậy — và nhờ đó cho phép xây dựng *tác tử* cục bộ.
- **RAG cục bộ** (Chroma) và **MCP cục bộ** cung cấp khả năng cho tác tử mà không cần rời khỏi máy.
- **Các mô hình lai** cho phép bạn định tuyến dựa trên độ nhạy cảm và độ khó, đồng thời dùng cục bộ làm phương án dự phòng linh hoạt.

Như vậy là hoàn tất lộ trình triển khai: Bài học 16 mở rộng quy mô tác tử trên Microsoft Foundry, còn bài học này thu nhỏ chúng xuống một máy trạm duy nhất. Bài học tiếp theo sẽ tập trung vào việc giữ an toàn cho các tác tử đã triển khai.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Tài liệu Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Tài liệu Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Tài liệu về tính năng gọi hàm của Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Giao thức Ngữ cảnh Mô hình (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Cơ sở dữ liệu vector Chroma</a>

## Bài học trước

[Triển khai các tác tử có khả năng mở rộng](../16-deploying-scalable-agents/README.md)

## Bài học tiếp theo

[Bảo mật các tác tử AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->