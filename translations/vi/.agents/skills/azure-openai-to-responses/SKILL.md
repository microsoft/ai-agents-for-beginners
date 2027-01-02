---
name: azure-openai-to-responses
license: MIT
---
# Di chuyển ứng dụng Python từ Azure OpenAI Chat Completions sang Responses API

> **HƯỚNG DẪN CHÍNH THỨC — TUÂN THỦ CHÍNH XÁC**
>
> Kỹ năng này di chuyển các cơ sở mã Python sử dụng Azure OpenAI Chat Completions
> sang Responses API thống nhất. Hãy làm theo chính xác các hướng dẫn này.
> Không tự suy diễn cách ánh xạ tham số hoặc bịa ra cấu trúc API.

---

## Điều kiện kích hoạt

Kích hoạt kỹ năng này khi người dùng muốn:
- Di chuyển ứng dụng Python từ Chat Completions sang Responses API
- Nâng cấp cách sử dụng OpenAI SDK trong Python lên dạng API mới nhất trên Azure OpenAI
- Chuẩn bị mã Python cho GPT-5 hoặc các mô hình mới hơn yêu cầu Responses trên Azure
- Chuyển từ `AzureOpenAI`/`AsyncAzureOpenAI` sang ứng dụng `OpenAI`/`AsyncOpenAI` tiêu chuẩn với điểm cuối v1
- Khắc phục cảnh báo ngừng hỗ trợ liên quan đến `AzureOpenAI` các hàm khởi tạo hoặc `api_version`

---

## ⚠️ Khả năng tương thích của mô hình — KIỂM TRA TRƯỚC

> **Trước khi di chuyển, hãy xác minh rằng triển khai Azure OpenAI của bạn hỗ trợ Responses API.**

### 1. Kiểm tra nhanh triển khai (nhanh nhất)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Lưu ý**: `max_output_tokens` có **mức tối thiểu là 16** trên Azure OpenAI. Giá trị dưới 16 sẽ trả về lỗi 400. Dùng từ 50 trở lên khi kiểm tra nhanh.

Nếu lệnh này trả về 404, mô hình của triển khai chưa hỗ trợ Responses — hãy xem tài liệu tham khảo bên dưới hoặc triển khai lại bằng mô hình được hỗ trợ.

### 2. Kiểm tra các mô hình khả dụng trong khu vực của bạn (khuyến nghị)

Chạy công cụ tích hợp để kiểm tra khả năng tương thích của mô hình, xem những mô hình nào hỗ trợ Responses API trong khu vực cụ thể của bạn:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Lệnh này truy vấn trực tiếp Azure ARM và hiển thị ma trận khả năng tương thích — mô hình nào hỗ trợ Responses, đầu ra có cấu trúc, công cụ, v.v. Dùng `--filter gpt-5.1,gpt-5.2` để thu hẹp kết quả hoặc `--json` để viết tập lệnh.

### 3. Tài liệu tham khảo đầy đủ về khả năng hỗ trợ mô hình

- **Truy vấn trực tiếp**: `python migrate.py models` (xem ở trên — tùy theo khu vực, luôn được cập nhật)
- **Duyệt khả năng sẵn có**: [Bảng tóm tắt mô hình và khả năng sẵn có theo khu vực](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Hướng dẫn bắt đầu nhanh**: **https://aka.ms/openai/start**

### ⚠️ Hạn chế của các mô hình cũ

> **CẢNH BÁO**: Các mô hình cũ (những mô hình ra đời trước `gpt-4.1`) có thể không hỗ trợ đầy đủ mọi tính năng của Responses API.
>
> Các hạn chế đã biết của mô hình cũ:
> - **`reasoning` tham số**: Không được nhiều mô hình không suy luận hỗ trợ. Chỉ di chuyển `reasoning` nếu tham số này đã có trong mã ban đầu.
> - **`seed` tham số**: Hoàn toàn không được Responses API hỗ trợ — hãy xóa khỏi tất cả yêu cầu.
> - **Đầu ra có cấu trúc thông qua `text.format`**: Các mô hình cũ có thể không tuân thủ `strict: true` các lược đồ JSON một cách đáng tin cậy.
> - **Điều phối công cụ**: GPT-5+ điều phối các lệnh gọi công cụ như một phần của quá trình suy luận nội bộ. Các mô hình cũ hơn khi dùng Responses vẫn hoạt động nhưng thiếu sự tích hợp sâu này.
> - **Ràng buộc về nhiệt độ**: Khi di chuyển sang `gpt-5`, phải bỏ qua temperature hoặc đặt thành `1`. Các mô hình cũ không có ràng buộc này.

### Các mô hình suy luận dòng O (o1, o3-mini, o3, o4-mini)

Các mô hình dòng O có những ràng buộc tham số riêng. Khi di chuyển ứng dụng nhắm đến các mô hình dòng O:

- **`temperature`**: Phải là `1` (hoặc bỏ qua). Các mô hình dòng O không chấp nhận giá trị khác.
- **`max_completion_tokens` → `max_output_tokens`**: Ứng dụng dùng `max_completion_tokens` đặc thù Azure `max_output_tokens`phải chuyển sang (4096+) . Hãy đặt giá trị cao
- **`reasoning_effort`**: vì token suy luận được tính vào giới hạn. `reasoning_effort` (Nếu ứng dụng sử dụng/low/medium)high
- **, hãy giữ nguyên — Responses API hỗ trợ tham số này cho các mô hình dòng O.**: Hành vi truyền dữ liệu trực tuyến `response.output_text.delta` Các mô hình dòng O có thể đệm đầu ra cho đến khi hoàn tất suy luận rồi mới phát các sự kiện delta văn bản. Tính năng truyền dữ liệu trực tuyến vẫn hoạt động, nhưng
- **`top_p`**: đầu tiên có thể xuất hiện trễ hơn so với các mô hình GPT.
- **Không được hỗ trợ trên dòng O — hãy xóa nếu có.**: Sử dụng công cụ

**Các mô hình dòng O hỗ trợ công cụ thông qua Responses API tương tự các mô hình GPT, nhưng chất lượng điều phối lệnh gọi công cụ khác nhau tùy mô hình.**: Hành động — chủ động tư vấn về mô hình (Trong giai đoạn quét, hãy kiểm tra ứng dụng đang nhắm đến mô hình nào)tên triển khai, biến môi trường, cấu hình `gpt-4.1` (. Nếu mô hình có trước)không phải gpt-4.1 trở lên
- , hãy chủ động thông báo cho người dùng:
- Việc di chuyển vẫn hoạt động với văn bản cơ bản, trò chuyện, truyền dữ liệu trực tuyến và công cụ trên mô hình hiện tại của họ. (`gpt-5.1`, `gpt-5.2`) Các mô hình mới hơn
- có khả năng điều phối công cụ, thực thi đầu ra có cấu trúc, suy luận và khả năng triển khai đa khu vực tốt hơn.

Họ nên cân nhắc nâng cấp triển khai khi sẵn sàng — việc này không cản trở quá trình di chuyển.

### Không chặn hoặc từ chối di chuyển dựa trên phiên bản mô hình. Đây chỉ là thông tin tư vấn.

> **GitHub Models KHÔNG hỗ trợ Responses API (`models.github.ai`, `models.inference.ai.azure.com`) GitHub Models.**

không hỗ trợ Responses API (Nếu cơ sở mã có nhánh mã dành cho GitHub Models `base_url` hãy tìm `models.github.ai` trỏ đến `models.inference.ai.azure.com`), **hoặc** xóa hoàn toàn (trong quá trình di chuyển. Responses API yêu cầu Azure OpenAI, OpenAI hoặc một điểm cuối cục bộ tương thích).

ví dụ Ollama có hỗ trợ Responses
- Hành động trong quá trình quét:

---

## Đánh dấu mọi nhánh mã GitHub Models để xóa.

Di chuyển framework

### Nhiều ứng dụng sử dụng framework cấp cao hơn dựa trên OpenAI. Khi di chuyển các ứng dụng này, API riêng của framework cũng thay đổi — không chỉ các lệnh gọi OpenAI nền tảng. (Microsoft Agent Framework)

**MAF** Trước tiên, hãy kiểm tra phiên bản MAF/— việc di chuyển phụ thuộc vào việc bạn đang dùng MAF 1.0.0+ hay bản beta trước 1.0.0

#### rc. (MAF 1.0.0+ >= 1.0.0)

`OpenAIChatClient` **agent-framework-openai** đã sử dụng Responses API `OpenAIChatCompletionClient` (— không cần di chuyển. Nếu cơ sở mã sử dụng thành phần cũ `chat.completions.create`)dùng `OpenAIChatClient`.

| , hãy thay bằng | Trước |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Sau `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### Để kiểm tra phiên bản: (MAF trước 1.0.0/bản beta)

các bản phát hành rc `OpenAIChatClient` Trong MAF trước 1.0.0, `agent-framework-openai>=1.0.0` sử dụng Chat Completions. Hãy nâng cấp lên `OpenAIChatClient` nơi

sử dụng Responses API theo mặc định. `Agent` Không cần thay đổi gì khác — các API

### và công cụ vẫn giữ nguyên. (`langchain-openai`)

LangChain `use_responses_api=True` Thêm `ChatOpenAI()`vào `.content` . Đồng thời cập nhật cách truy cập phản hồi từ `.text`.

| thành | Trước |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Sau/Để xem ví dụ mã đầy đủ trước [và sau, hãy xem](./references/cheat-sheet.md).

---

## cheat-sheet.md

> **Hướng dẫn di chuyển giao diện người dùng.** Responses API là mối quan tâm ở phía máy chủ

### `@microsoft/ai-chat-protocol` Hãy di chuyển phần phụ trợ Python; hợp đồng HTTP của giao diện người dùng nên giữ nguyên, trừ khi phần phụ trợ chỉ chuyển tiếp dữ liệu — trong trường hợp đó, hãy cân nhắc dùng dạng yêu cầu Responses để loại bỏ một lớp chuyển đổi. Nếu giao diện gọi trực tiếp OpenAI bằng khóa phía máy khách, trước tiên hãy chuyển các lệnh gọi đó sang phần phụ trợ.

không còn được hỗ trợ `@microsoft/ai-chat-protocol` Gói [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)npm đã ngừng hỗ trợ và nên được thay thế bằng

1. . Nếu gặp gói này ở giao diện người dùng:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
Thay thẻ script CDN: `AIChatProtocolClient` 2. Xóa phần (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. khởi tạo `client.getStreamedCompletion(messages)` Thay `fetch()` bằng một lệnh gọi trực tiếp
4. đến điểm cuối truyền dữ liệu trực tuyến của phần phụ trợ. `for await (const response of result)` Thay `for await (const chunk of readNDJSONStream(response.body))`.
5. bằng `response.delta.content` / `response.error` Cập nhật cách truy cập thuộc tính từ `chunk.delta.content` / `chunk.error`.

---

## sang

- Mục tiêu
- Liệt kê tất cả vị trí gọi trong Python sử dụng Chat Completions hoặc Completions cũ với Azure OpenAI.
- Đề xuất kế hoạch di chuyển và thứ tự thực hiện cho cơ sở mã Python.
- Áp dụng các chỉnh sửa an toàn, tối thiểu để chuyển sang Responses API.
- Cập nhật bên gọi để sử dụng lược đồ đầu ra của Responses; không tạo lớp bao tương thích ngược./Chạy kiểm thử
- và linter; sửa các lỗi nhỏ phát sinh do quá trình di chuyển. (Chuẩn bị các tập thay đổi nhỏ, dễ xem xét và cung cấp bản tóm tắt cuối cùng kèm các diff).

---

## không commit

- Các rào chắn
- Chỉ sửa đổi tệp bên trong không gian làm việc git. Không bao giờ ghi dữ liệu ra bên ngoài.
- Không giữ lại các lớp tương thích ngược; hãy di chuyển mã sang dạng API mới./Không để lại các bình luận chuyển tiếp
- hoặc tệp sao lưu đã lỗi thời.
- Giữ nguyên ngữ nghĩa truyền dữ liệu trực tuyến nếu trước đây có sử dụng; nếu không thì dùng chế độ không truyền trực tuyến.
- Yêu cầu phê duyệt trước khi chạy lệnh hoặc gọi mạng nếu đang ở chế độ phê duyệt. `git add`/`git commit`/`git push`Không chạy

---

## ; chỉ tạo các chỉnh sửa trong cây làm việc. (Bước 0: Di chuyển Azure OpenAI Client)

Điều kiện tiên quyết `AzureOpenAI` Nếu cơ sở mã sử dụng `AsyncAzureOpenAI` hoặc `OpenAI` / `AsyncOpenAI` các hàm khởi tạo, trước tiên hãy chuyển sang các hàm khởi tạo `openai>=1.108.1`.

### tiêu chuẩn. Các hàm khởi tạo đặc thù Azure đã ngừng hỗ trợ trong

Vì sao dùng đường dẫn API v1? `/openai/v1` Điểm cuối mới `OpenAI()` sử dụng client `AzureOpenAI()`tiêu chuẩn thay vì `api_version` , không cần tham số

### và hoạt động giống hệt nhau trên OpenAI và Azure OpenAI. Cùng một mã client sẽ tương thích với tương lai — không cần quản lý phiên bản.

| Các thay đổi chính | Trước |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Sau |

### Xóa hoàn toàn

- Danh sách kiểm tra dọn dẹp `api_version` Xóa
- đối số khỏi phần khởi tạo client. `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` Xóa `.env`các biến môi trường khỏi/, cài đặt ứng dụng và các tệp Bicep
- hạ tầng. `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` Đổi tên `.env`trong/, cài đặt ứng dụng, Bicep (hạ tầng và dữ liệu kiểm thử).
- theo quy ước SDK Azure Identity tiêu chuẩn `openai>=1.108.1` Đảm bảo `requirements.txt` trong `pyproject.toml`.

### hoặc

| Di chuyển biến môi trường | Biến môi trường cũ | Hành động |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Ghi chú** | Xóa `api_version` Không cần |
| `AZURE_OPENAI_API_VERSION` | **với điểm cuối v1** | Xóa |
| `AZURE_OPENAI_CLIENT_ID` | **Như trên** → `AZURE_CLIENT_ID` | Đổi tên `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Quy ước SDK Azure Identity tiêu chuẩn cho** | Giữ lại `base_url` Vẫn cần cho |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **khởi tạo** | Giữ lại `model` Được dùng làm tham số `responses.create` |
| `AZURE_OPENAI_API_KEY` | **trong** | Giữ lại `api_key` Được dùng làm |

để xác thực bằng khóa (Để xem ví dụ mã thiết lập client)đồng bộ, bất đồng bộ, EntraID, khóa API, nhiều đối tượng thuê [, hãy xem](./references/cheat-sheet.md).

---

## cheat-sheet.md

Bước 1: Phát hiện các vị trí gọi cũ [detect_legacyChạy tập lệnh](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) .py

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

để tìm tất cả vị trí gọi cần di chuyển:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Hoặc tự chạy các lệnh tìm kiếm này — mọi kết quả khớp đều là mục tiêu cần di chuyển: (Phương pháp phỏng đoán)

- **phát hiện và viết lại**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Client Chat Completions**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Các hàm khởi tạo Azure client**: Công cụ (`{"type": "function", "function": {"name": ...}}`) chuyển đổi định nghĩa công cụ gọi hàm từ định dạng lồng nhau (`{"type": "function", "name": ...}`)sang định dạng Responses phẳng `tool_choice`; dùng `{"type": "function_call_output", "call_id": ..., "output": ...}` ; trả kết quả công cụ dưới dạng các mục (chứ không phải `{"role": "tool", ...}`).
- **Các lượt gọi công cụ khứ hồi**: khi mô hình trả về các lệnh gọi hàm, hãy thêm `response.output` các mục vào cuộc hội thoại (không phải một `{"role": "assistant", "tool_calls": [...]}` dict), sau đó thêm `function_call_output` các mục cho từng kết quả.
- **Ví dụ công cụ few-shot**: nếu cuộc hội thoại có các ví dụ lệnh gọi công cụ được mã hóa cứng, hãy chuyển chúng thành `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` các mục. ID phải bắt đầu bằng `fc_`.
- **`pydantic_function_tool()`**: helper này vẫn tạo định dạng lồng nhau cũ và **không tương thích** với `responses.create()`. Hãy thay bằng định nghĩa công cụ thủ công hoặc một wrapper làm phẳng.
- **Nhiều lượt**: duy trì lịch sử hội thoại trong ứng dụng; truyền các lượt trước qua `input` các mục.
- **Định dạng**: thay `response_format` cấp cao nhất của Chat bằng `text.format` trong Responses. Cấu trúc chuẩn: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Các mục nội dung**: thay Chat `content[].type: "text"` bằng Responses `content[].type: "input_text"` cho lượt người dùng/và hệ thống.
- **Các mục nội dung hình ảnh**: thay Chat `content[].type: "image_url"` bằng Responses `content[].type: "input_image"`. Trường `image_url` chuyển từ một đối tượng lồng nhau `{"url": "..."}` thành một chuỗi phẳng. Xem bảng tóm tắt để biết ví dụ trước/và sau khi chuyển đổi.
- **Mức độ suy luận**: **chỉ chuyển đổi `reasoning` nếu nó đã có trong mã gốc**.
- **Xử lý lỗi bộ lọc nội dung**: cấu trúc nội dung lỗi đã thay đổi. Chat Completions sử dụng `error.body["innererror"]["content_filter_result"]` (dạng số ít); API Responses sử dụng `error.body["content_filters"][0]["content_filter_results"]` (dạng số nhiều, bên trong một mảng). Mã truy cập `innererror` sẽ phát sinh lỗi `KeyError`. Viết lại để dùng đường dẫn mới.
- **Lệnh gọi HTTP thô**: nếu ứng dụng gọi trực tiếp API Azure OpenAI REST (thông qua `requests`, `httpx`, v.v.) bằng cách sử dụng `/openai/deployments/{name}/chat/completions?api-version=...`, hãy viết lại thành `/openai/v1/responses`. Nội dung phần thân yêu cầu thay đổi: `messages` → `input`, thêm `max_output_tokens` và `store: false`, xóa `api-version` tham số truy vấn. Nội dung phần thân phản hồi thay đổi: `choices[0].message.content` → `output[0].content[0].text` (lưu ý: `output_text` là thuộc tính tiện ích của SDK, không có trong JSON REST thô).

---

## Bước 2: Áp dụng quá trình di chuyển

### Ghi chú về quá trình di chuyển (Chat Completions → Responses)

- **Lý do di chuyển**: Responses là API thống nhất cho văn bản, công cụ và phát trực tuyến; Chat Completions đã cũ. Với GPT-5, cần dùng Responses để đạt hiệu suất tốt nhất.
- **HTTP**: điểm cuối Azure chuyển từ `/openai/deployments/{name}/chat/completions` sang `/openai/v1/responses`.
- **Các trường**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` vẫn giữ nguyên.
- **Định dạng**: `response_format` → `text.format` thành một đối tượng đúng định dạng.
- **Các mục nội dung**: Thay Chat `content[].type: "text"` bằng Responses `content[].type: "input_text"` cho các lượt hệ thống/và người dùng.
- **Các mục nội dung hình ảnh**: Thay Chat `content[].type: "image_url"` bằng Responses `content[].type: "input_image"`. Làm phẳng trường `image_url` từ `{"image_url": {"url": "..."}}` thành `{"image_url": "..."}` (một chuỗi thuần — hoặc URL HTTPS hoặc một `data:image/...;base64,...` URI dữ liệu).

### Bảng tham chiếu ánh xạ tham số

| Chat Completions | API Responses |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (mảng các mục) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (đối tượng) |
| `temperature` | `temperature` (không thay đổi) |
| `stop` | `stop` (không thay đổi) |
| `frequency_penalty` | `frequency_penalty` (không thay đổi) |
| `presence_penalty` | `presence_penalty` (không thay đổi) |
| `tools` / gọi hàm | `tools` (không thay đổi) |
| `seed` | **Xóa** (không được hỗ trợ) |
| `store` | `store` (đặt thành `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (chuỗi phẳng) |

Để xem các ví dụ mã đầy đủ trước/và sau khi chuyển đổi, hãy xem [cheat-sheet.md](./references/cheat-sheet.md).

Để biết cách di chuyển hạ tầng kiểm thử (mocks, snapshots, assertions), hãy xem [test-migration.md](./references/test-migration.md).

Để khắc phục sự cố và biết các điểm cần lưu ý, hãy xem [troubleshooting.md](./references/troubleshooting.md).

---

## Lưu giữ dữ liệu và trạng thái

- Đặt `store: false` trong tất cả yêu cầu Responses.
- Không dựa vào ID thông báo trước đó hoặc ngữ cảnh được lưu trữ trên máy chủ; hãy quản lý trạng thái ở phía máy khách và giảm thiểu siêu dữ liệu.

---

## Tiêu chí nghiệm thu

### Điều kiện kiểm tra ở cấp mã (tất cả đều phải đạt)

- [ ] Không có kết quả khớp nào cho `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` trong các tệp đã di chuyển.
- [ ] Không có kết quả khớp nào cho `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — tất cả hàm khởi tạo đều dùng `OpenAI`/`AsyncOpenAI` với điểm cuối v1.
- [ ] Không có kết quả khớp nào cho `rg "models\.github\.ai|models\.inference\.ai\.azure"` — các đường dẫn mã GitHub Models đã bị loại bỏ.
- [ ] Không có kết quả khớp nào cho `rg "OpenAIChatCompletionClient"` — mã MAF 1.0.0+ sử dụng `OpenAIChatClient` (dùng Responses API). Với phiên bản trước 1.0.0, hãy nâng cấp lên `agent-framework-openai>=1.0.0`.
- [ ] Tất cả lời gọi `ChatOpenAI(...)` đều bao gồm `use_responses_api=True`.
- [ ] Không có kết quả khớp nào cho `rg "choices\[0\]"` — mọi thao tác truy cập phản hồi đều dùng `resp.output_text` hoặc lược đồ đầu ra Responses.
- [ ] Không có `response_format` ở cấp cao nhất; mọi đầu ra có cấu trúc đều dùng `text={"format": {...}}`.
- [ ] `openai>=1.108.1` và `azure-identity` trong `requirements.txt` hoặc `pyproject.toml`; đã cài đặt lại các phần phụ thuộc.
- [ ] `store=False` được đặt trong mọi lời gọi `responses.create` .
- [ ] Không có `api_version` trong quá trình khởi tạo máy khách; `AZURE_OPENAI_API_VERSION` đã được xóa khỏi các tệp môi trường và hạ tầng.

### Điều kiện kiểm tra hạ tầng kiểm thử (tất cả đều phải đạt)

- [ ] Không có kết quả khớp nào cho `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Không có kết quả khớp nào cho `rg "_azure_ad_token_provider" tests/` — các xác nhận đã được cập nhật để kiểm tra `isinstance(client, AsyncOpenAI)` hoặc `base_url`.
- [ ] Không có kết quả khớp nào cho `rg "prompt_filter_results|content_filter_results" tests/` — đã xóa các mock bộ lọc dành riêng cho Azure.
- [ ] Các fixture mock sử dụng `kwargs.get("input")` không phải `kwargs.get("messages")`.
- [ ] Snapshot / các tệp golden đã được cập nhật theo cấu trúc phát trực tuyến của Responses (không có `choices[0]`, `function_call`, `logprobs`, v.v.).
- [ ] `pytest` đạt với không lỗi nào sau khi hoàn tất mọi cập nhật kiểm thử.

### Điều kiện kiểm tra hành vi (xác minh thủ công hoặc bằng bộ khung kiểm thử)

- [ ] **Hoàn tất cơ bản**: không phát trực tuyến `responses.create` trả về nội dung không rỗng `output_text`.
- [ ] **Tương đương phát trực tuyến**: nếu mã gốc dùng phát trực tuyến, mã sau khi di chuyển cũng phát trực tuyến và tạo ra `response.output_text.delta` các sự kiện có phần delta không rỗng.
- [ ] **Đầu ra có cấu trúc**: nếu sử dụng `text.format` với `json_schema`, `json.loads(resp.output_text)` thì thành công và khớp với lược đồ.
- [ ] **Vòng lặp gọi công cụ**: nếu sử dụng công cụ, mô hình sẽ gọi công cụ, ứng dụng thực thi chúng và yêu cầu tiếp theo trả về phản hồi cuối cùng `output_text` (không có vòng lặp vô hạn).
- [ ] **Tương đương bất đồng bộ**: nếu đã sử dụng `AsyncAzureOpenAI` , thì `AsyncOpenAI` hoạt động tương đương với `await`.
- [ ] **Tỷ lệ lỗi**: không có lỗi 400 hoặc/401/404 mới so với mức cơ sở trước khi di chuyển.

### Sản phẩm bàn giao

- Bản tóm tắt liệt kê các tệp đã chỉnh sửa, số lượng vị trí gọi cũ trước/và sau khi chuyển đổi, cùng các bước tiếp theo.
- Các thay đổi chỉ là chỉnh sửa trong working tree (không có commit).

---

## Yêu cầu phiên bản SDK

| Gói | Phiên bản tối thiểu |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Mới nhất (để xác thực EntraID) |

---

## Tài liệu tham khảo

- [Bảng tóm tắt — tất cả đoạn mã mẫu](./references/cheat-sheet.md)
- [Di chuyển kiểm thử — mocks, snapshots, assertions](./references/test-migration.md)
- [Khắc phục sự cố — lỗi, bảng rủi ro, điểm cần lưu ý](./references/troubleshooting.md)
- [detect_legacy.py — trình quét tự động](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Bộ khởi động Azure OpenAI](https://aka.ms/openai/start)
- [Tài liệu Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Vòng đời phiên bản API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Tài liệu tham khảo OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->