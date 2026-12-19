# Tạo tác tử AI cục bộ bằng Microsoft Foundry Local và Qwen

![Tạo tác tử AI cục bộ](../../../translated_images/vi/lesson-17-thumbnail.f86434c595a408fc.webp)

Bài học trước đã mở rộng các tác tử *lên* đám mây. Bài học này đưa chúng *xuống* một máy duy nhất. Khi hoàn thành, bạn sẽ có một trợ lý kỹ thuật hoạt động được, có khả năng suy luận, gọi công cụ, đọc tệp và tìm kiếm tài liệu của bạn — **mà không cần bất kỳ lời gọi suy luận nào lên đám mây.**

Tại sao bạn lại muốn làm điều đó? Có ba lý do thường xuyên xuất hiện trong công việc kỹ thuật thực tế:

- **Quyền riêng tư.** Mã và tài liệu không bao giờ rời khỏi máy. Không lời nhắc, đoạn mã hay dữ liệu khách hàng nào vượt qua ranh giới mạng.
- **Chi phí.** Suy luận cục bộ không tính phí theo token. Bạn có thể lặp lại cả ngày chỉ với chi phí tiền điện.
- **Ngoại tuyến.** Trên máy bay, trong cơ sở bảo mật hoặc khi mất điện, tác tử vẫn hoạt động.

Điểm đánh đổi là bạn thay mô hình đám mây tiên tiến bằng một **Mô hình ngôn ngữ nhỏ (SLM)** chạy trên CPU, GPU hoặc NPU của bạn. Bài học này nói về cách xây dựng các tác tử *hoạt động tốt* trong giới hạn đó, thay vì giả vờ như giới hạn ấy không tồn tại.

## Giới thiệu

Bài học này sẽ trình bày:

- **Mô hình ngôn ngữ nhỏ (SLM)** — chúng là gì, phát huy tốt ở đâu và không tốt ở đâu.
- **Microsoft Foundry Local** — một môi trường chạy tải xuống và cung cấp mô hình ngay trên thiết bị thông qua **API tương thích với OpenAI**.
- **Các mô hình Qwen hỗ trợ gọi hàm** — các SLM tạo ra lời gọi công cụ đáng tin cậy, nhờ đó các *tác tử* (không chỉ là trò chuyện cục bộ) trở nên khả thi.
- **Công cụ cục bộ, RAG cục bộ và MCP cục bộ** — cung cấp năng lực cho tác tử mà không cần đám mây.
- **Mô hình kết hợp** — khi nào nên giữ mọi thứ cục bộ và khi nào nên dùng đám mây.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết cách:

- Giải thích những điểm đánh đổi của SLM và chọn các trường hợp sử dụng tác tử cục bộ phù hợp.
- Cung cấp mô hình Qwen cục bộ bằng Foundry Local và kết nối với mô hình qua điểm cuối tương thích với OpenAI.
- Xây dựng tác tử gọi công cụ chạy hoàn toàn trên máy trạm của bạn.
- Bổ sung RAG cục bộ trên tài liệu của bạn bằng cơ sở dữ liệu vector cục bộ (Chroma).
- Kết nối tác tử với máy chủ MCP cục bộ và suy xét về các thiết kế kết hợp cục bộ/và đám mây.

## Điều kiện tiên quyết

Bài học này giả định rằng bạn đã hoàn thành các bài học trước và thành thạo:

- [Sử dụng công cụ](../04-tool-use/README.md) (Bài học 4) và [RAG tác tử](../05-agentic-rag/README.md) (Bài học 5).
- [Giao thức tác tử / MCP](../11-agentic-protocols/README.md) (Bài học 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Bài học 14).

Bạn cũng sẽ cần:

- Một máy trạm dành cho nhà phát triển. **8 GB RAM là mức tối thiểu thực tế**; 16 GB trở lên sẽ thoải mái. GPU hoặc NPU sẽ hữu ích nhưng không bắt buộc.
- **Microsoft Foundry Local** đã cài đặt (xem phần thiết lập bên dưới).
- Python 3.12 trở lên và các gói trong kho lưu trữ [`requirements.txt`](../../../requirements.txt), cùng với `foundry-local-sdk` (2.x), `openai`và `chromadb` cho bài học này.

## Mô hình ngôn ngữ nhỏ: Công cụ phù hợp cho công việc cục bộ

Một mô hình đám mây tiên tiến có hàng trăm tỷ tham số và được hỗ trợ bởi một trung tâm dữ liệu. SLM có vài tỷ tham số và phải nằm vừa trong RAM máy tính xách tay của bạn. Sự khác biệt đó đặt ra những kỳ vọng rõ ràng.

**SLM có thế mạnh ở:**

- Các tác vụ có cấu trúc, phạm vi giới hạn — phân loại, trích xuất, tóm tắt một tài liệu xác định.
- **Gọi công cụ** — quyết định gọi hàm nào và dùng đối số gì.
- Lặp lại nhanh chóng, chi phí thấp và riêng tư trên dữ liệu của bạn.

**SLM yếu hơn ở:**

- Suy luận mở, nhiều bước trên ngữ cảnh lớn.
- Kiến thức thế giới rộng (chúng đã thấy ít hơn và cũng quên nhiều hơn).

Vì vậy, chiến lược hiệu quả cho tác tử cục bộ là: **để SLM điều phối, còn công cụ đảm nhiệm phần việc nặng.** Mô hình không cần *biết* cơ sở mã của bạn — nó cần biết khi nào nên gọi `read_file` và `search_docs`. Cách này phát huy trực tiếp thế mạnh của SLM.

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

**Microsoft Foundry Local** là một môi trường chạy gọn nhẹ, tải xuống, quản lý và cung cấp mô hình hoàn toàn trên máy của bạn. Tính năng quan trọng nhất đối với chúng ta là nó cung cấp một **điểm cuối HTTP tương thích với OpenAI** — nghĩa là OpenAI SDK và ứng dụng khách OpenAI của Microsoft Agent Framework có thể hoạt động với nó chỉ bằng cách thay đổi `base_url`. Mọi điều bạn đã học về xây dựng tác tử đều có thể áp dụng trực tiếp; chỉ có điểm cuối chuyển từ đám mây sang `localhost`.

Foundry Local cũng tự động chọn bản dựng mô hình phù hợp nhất với phần cứng của bạn — bản dựng CPU, CUDA/cho GPU hoặc bản dựng NPU — vì vậy bạn không cần tối ưu thủ công cho từng máy.

### Thiết lập

Cài đặt Foundry Local (xem [tài liệu](https://learn.microsoft.com/azure/foundry-local/get-started) cho hệ điều hành của bạn), sau đó xác nhận rằng ứng dụng hoạt động:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Khi dịch vụ chạy, bạn sẽ có một điểm cuối cục bộ tương thích với OpenAI (thường là `http://localhost:PORT/v1`). Sổ tay sử dụng `foundry-local-sdk` để tải xuống và nạp mô hình, cũng như khởi động chính điểm cuối, sau đó lấy URL từ SDK, vì vậy bạn không cần ghi cứng cổng.

## Gọi hàm bằng Qwen: Tại sao điều này quan trọng

Một tác tử chỉ thực sự là tác tử nếu nó có thể gọi công cụ. Nhiều SLM có thể trò chuyện nhưng tạo ra lời gọi công cụ không đáng tin cậy, sai định dạng. **Các mô hình** Qwen được huấn luyện để gọi hàm và liên tục tạo ra cấu trúc lời gọi công cụ đúng định dạng — đây chính là yếu tố biến mô hình trò chuyện cục bộ thành *tác tử*.

Luồng xử lý là vòng lặp gọi công cụ tiêu chuẩn mà bạn đã biết, chỉ khác là chạy ngay trên thiết bị:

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

Tìm kiếm tài liệu là nơi các tác tử cục bộ phát huy tác dụng. Thay vì hy vọng SLM đã ghi nhớ tài liệu của framework, bạn nhúng tài liệu đó vào một **cơ sở dữ liệu vector cục bộ** và để tác tử truy xuất các đoạn liên quan khi cần.

Chúng ta dùng **Chroma**, một kho vector nhúng chạy trong cùng tiến trình, không cần quản lý máy chủ. Quy trình hoàn toàn cục bộ: mô hình nhúng cục bộ → vector cục bộ → truy xuất cục bộ → SLM cục bộ.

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

[MCP](../11-agentic-protocols/README.md) là một giao thức truyền tải, không phải dịch vụ đám mây. Máy chủ MCP có thể chạy như một tiến trình cục bộ trên `stdio`, cung cấp công cụ cho tác tử của bạn qua giao thức tiêu chuẩn. Nhờ vậy, bạn có thể dùng lại hệ sinh thái máy chủ MCP đang phát triển — truy cập hệ thống tệp, thao tác git, truy vấn cơ sở dữ liệu — hoàn toàn ngoại tuyến.

Tình thế bảo mật khác với đám mây, nhưng không có nghĩa là không cần bảo mật: máy chủ MCP cục bộ vẫn chạy với quyền của người dùng, vì vậy hãy giới hạn phạm vi những gì nó có thể truy cập (một thư mục dự án, không phải toàn bộ thư mục chính) và xem đầu ra của nó là dữ liệu đầu vào cần xác thực.

## Mô hình kết hợp đám mây và cục bộ

Ưu tiên cục bộ không có nghĩa là chỉ dùng cục bộ. Các hệ thống hoàn thiện định tuyến theo độ nhạy và độ khó:

| Tình huống | Nơi chạy |
| --- | --- |
| Mã nhạy cảm / dữ liệu hoặc khi ngoại tuyến | **SLM cục bộ** |
| Tác vụ đơn giản, phạm vi giới hạn | **SLM cục bộ** (rẻ, nhanh) |
| Suy luận nhiều bước khó trên dữ liệu không nhạy cảm | **Mô hình đám mây** |
| Mọi tác vụ khi xảy ra sự cố ngừng hoạt động | **SLM cục bộ** (suy giảm có kiểm soát) |

Điều này phản ánh ý tưởng **định tuyến mô hình** trong Bài học 16 — ngoại trừ việc một trong các “mô hình” giờ đây chính là máy của bạn. Một thiết kế vững chắc sẽ chuyển sang cục bộ khi đám mây không khả dụng, để chất lượng của tác tử suy giảm thay vì thất bại hoàn toàn.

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

Mở [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) và thực hiện theo hướng dẫn. Bạn sẽ xây dựng một **trợ lý kỹ thuật cục bộ** chạy hoàn toàn trên máy trạm của bạn và có thể:

1. **Gọi công cụ** — thông qua tính năng gọi hàm Qwen bằng Foundry Local.
2. **Thực hiện thao tác với tệp cục bộ** — liệt kê và đọc tệp trong thư mục dự án.
3. **Phân tích mã** — báo cáo các chỉ số cơ bản của một tệp mã nguồn.
4. **Tìm kiếm tài liệu** — RAG cục bộ trên thư mục tài liệu bằng Chroma.
5. **Dùng MCP** — kết nối với máy chủ MCP cục bộ (và bỏ qua một cách an toàn nếu chưa cấu hình máy chủ nào).

Không sử dụng suy luận đám mây ở bất kỳ bước nào.

### Hướng dẫn từng bước

Trợ lý kết nối với Foundry Local qua điểm cuối tương thích với OpenAI, vì vậy mã tác tử gần như giống hệt các bài học về đám mây — chỉ ứng dụng khách thay đổi:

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

Hãy chú ý bước kiểm tra sandbox — ngay cả khi chạy cục bộ, một công cụ có thể đọc tùy ý các đường dẫn cũng tiềm ẩn rủi ro. Sổ tay giới hạn mọi công cụ trong một thư mục gốc của dự án duy nhất.

## Kiểm tra kiến thức

Kiểm tra mức độ hiểu bài trước khi chuyển sang bài tập.

**1. Nêu hai lý do cụ thể để chạy tác tử cục bộ thay vì trên đám mây.**

<details>
<summary>Đáp án</summary>

Bất kỳ hai lý do nào sau đây: **quyền riêng tư** (mã và dữ liệu không bao giờ rời khỏi máy), **chi phí** (không có phí suy luận theo token), và **khả năng hoạt động ngoại tuyến** (hoạt động không cần mạng — trên máy bay, trong cơ sở bảo mật hoặc khi mất điện). Các quy định/cấm gửi dữ liệu ra khỏi thiết bị là động lực phổ biến cho lý do về quyền riêng tư.
</details>

**2. Cách phân chia công việc được khuyến nghị giữa SLM và các công cụ trong một tác tử cục bộ là gì, và tại sao?**

<details>
<summary>Đáp án</summary>

Để SLM **điều phối** (quyết định gọi công cụ nào và dùng đối số gì) còn **công cụ đảm nhiệm phần việc nặng** (đọc tệp, truy xuất tài liệu, tính toán kết quả). SLM mạnh ở các quyết định có phạm vi giới hạn như chọn công cụ nhưng yếu hơn về kiến thức rộng và suy luận nhiều bước kéo dài, vì vậy dựa vào công cụ sẽ tận dụng thế mạnh của chúng.
</details>

**3. Điều gì giúp có thể dùng lại mã tác tử trên đám mây với Foundry Local?**

<details>
<summary>Đáp án</summary>

Foundry Local cung cấp một **điểm cuối HTTP tương thích với OpenAI**. OpenAI SDK và ứng dụng khách OpenAI của Agent Framework đều hoạt động với nó khi chỉ cần thay đổi `base_url` (và sử dụng khóa API giữ chỗ cục bộ). Mọi thứ khác trong mã tác tử vẫn giữ nguyên.
</details>

**4. Tại sao chúng ta đặc biệt sử dụng mô hình Qwen hỗ trợ gọi hàm thay vì bất kỳ SLM nào?**

<details>
<summary>Đáp án</summary>

Vì một tác tử phải tạo ra **lời gọi công cụ**. đáng tin cậy và đúng định dạng. Nhiều SLM có thể trò chuyện nhưng tạo ra cấu trúc lời gọi công cụ sai định dạng hoặc không nhất quán. Các mô hình Qwen được huấn luyện để gọi hàm và tạo lời gọi công cụ nhất quán, qua đó biến mô hình trò chuyện cục bộ thành một tác tử cục bộ hoạt động được.
</details>

**5. Trong quy trình RAG cục bộ, những thành phần nào chạy trên máy?**

<details>
<summary>Đáp án</summary>

Tất cả: mô hình nhúng, cơ sở dữ liệu vector (Chroma, trên đĩa), bước truy xuất và SLM. Tài liệu được nhúng cục bộ, lưu trữ cục bộ, truy xuất cục bộ và được một mô hình cục bộ dùng để suy luận — không thành phần nào truy cập đám mây.
</details>

**6. Máy chủ MCP cục bộ chạy trên máy của bạn. Điều đó có khiến nó tự động an toàn không? Bạn vẫn cần thực hiện biện pháp phòng ngừa nào?**

<details>
<summary>Đáp án</summary>

Không. Máy chủ MCP cục bộ chạy với quyền của người dùng, nên nó có thể truy cập mọi thứ bạn có thể truy cập. Hãy giới hạn phạm vi của nó ở những gì cần thiết (ví dụ như chỉ một thư mục dự án thay vì toàn bộ thư mục chính) và xem đầu ra của nó là dữ liệu đầu vào cần xác thực trước khi hành động.
</details>

**7. Mô tả một quy tắc định tuyến kết hợp hợp lý có sử dụng mô hình cục bộ.**

<details>
<summary>Đáp án</summary>

Định tuyến yêu cầu nhạy cảm hoặc ngoại tuyến đến SLM cục bộ; định tuyến các tác vụ đơn giản, có phạm vi giới hạn đến SLM cục bộ để tăng tốc độ và giảm chi phí; định tuyến suy luận nhiều bước khó trên dữ liệu không nhạy cảm đến mô hình đám mây; và chuyển về SLM cục bộ nếu đám mây không khả dụng để tác tử suy giảm một cách có kiểm soát thay vì thất bại. Đây là định tuyến mô hình (Bài học 16) với máy cục bộ là một trong các mô hình.
</details>

**8. Mức RAM tối thiểu thực tế để chạy tác tử cục bộ trong bài học này là bao nhiêu, và RAM nhiều hơn sẽ mang lại lợi ích gì?**

<details>
<summary>Đáp án</summary>

Khoảng **8 GB** là mức tối thiểu thực tế; 16 GB trở lên sẽ thoải mái. RAM nhiều hơn cho phép bạn chạy các mô hình lớn hơn, có năng lực hơn và giữ nhiều ngữ cảnh hơn trong bộ nhớ. GPU hoặc NPU giúp tăng tốc suy luận nhưng không bắt buộc — Foundry Local sẽ chọn bản dựng CPU khi không có bộ tăng tốc.
</details>

## Bài tập

Mở rộng trợ lý kỹ thuật cục bộ thành một **công cụ rà soát tài liệu cục bộ** cho một dự án nhỏ mà bạn chọn (nếu muốn, hãy dùng một thư mục bài học trong kho lưu trữ này).

Bài nộp của bạn cần:

1. **Lập chỉ mục một thư mục tài liệu/mã nguồn thực tế** vào Chroma (với ít nhất năm tệp).
2. **Thêm một `find_todos` công cụ** quét dự án để tìm `TODO`/`FIXME` các chú thích và trả về chúng kèm tên tệp và số dòng — đồng thời giữ nguyên bước kiểm tra sandbox như `read_file`.
3. **Đặt cho tác tử ba câu hỏi** buộc nó phải kết hợp các công cụ: một câu hỏi RAG thuần túy, một câu hỏi yêu cầu đọc một tệp cụ thể và một câu hỏi yêu cầu tìm các mục TODO.
4. **Đo lường hiệu năng**: tính thời gian cho từng câu trả lời trong ba câu và ghi lại trong một ô Markdown. Nhận xét xem độ trễ có chấp nhận được với quy trình làm việc dự định của bạn hay không.

Sau đó, viết một đoạn văn ngắn về **những gì bạn sẽ chuyển lên đám mây và những gì bạn sẽ giữ cục bộ** đối với trình đánh giá này, và lý do. Bạn được đánh giá dựa trên việc các thành phần cục bộ có được kết nối chính xác với nhau hay không và khả năng suy luận kết hợp của bạn có hợp lý hay không — chứ không phải chất lượng mô hình.

## Tóm tắt

Trong bài học này, bạn đã xây dựng một tác tử chạy hoàn toàn trên máy của mình:

- **SLM** đánh đổi độ bao quát để lấy quyền riêng tư, chi phí thấp và khả năng hoạt động ngoại tuyến — đồng thời phát huy thế mạnh khi chúng **điều phối công cụ** thay vì tự mình nắm giữ toàn bộ kiến thức.
- **Foundry Local** cung cấp mô hình trên thiết bị thông qua một **điểm cuối tương thích với OpenAI**, để mã tác tử trên đám mây của bạn có thể được chuyển đổi chỉ bằng một thay đổi nhỏ.
- **Các mô hình Qwen hỗ trợ gọi hàm** giúp việc gọi công cụ cục bộ trở nên đáng tin cậy — và nhờ đó, việc xây dựng *tác tử* cục bộ trở nên khả thi.
- **RAG cục bộ** (Chroma) và **MCP cục bộ** cung cấp năng lực cho tác tử mà không cần dữ liệu rời khỏi máy.
- **Các mẫu kết hợp** cho phép định tuyến dựa trên độ nhạy cảm và độ khó, đồng thời dùng cục bộ làm phương án dự phòng linh hoạt.

Bài học này hoàn tất lộ trình triển khai: Bài học 16 mở rộng quy mô tác tử bằng Microsoft Foundry, còn bài học này thu gọn chúng để chạy trên một máy trạm duy nhất. Bài học tiếp theo sẽ chuyển sang chủ đề bảo mật cho các tác tử đã triển khai.

## Tài nguyên bổ sung

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Tài liệu về Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Tài liệu về Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Tài liệu về gọi hàm của Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Cơ sở dữ liệu vector Chroma</a>

## Bài học trước

[Triển khai tác tử có khả năng mở rộng](../16-deploying-scalable-agents/README.md)

## Bài học tiếp theo

[Bảo mật tác tử AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->