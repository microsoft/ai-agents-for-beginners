# Khắc phục sự cố, Bảng rủi ro & Các lỗi thường gặp

## Khắc phục lỗi 400

| Lỗi | Cách khắc phục |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Định nghĩa tool sử dụng định dạng lồng cũ của Chat Completions | Chuyển cấu trúc phẳng từ `{"type": "function", "function": {"name": ...}}` sang `{"type": "function", "name": ..., "parameters": ...}` — name, description, parameters được đặt ở cấp cao nhất |
| `unknown_parameter: input[N].tool_calls` | Kết quả tool nhiều lượt sử dụng định dạng cũ của Chat Completions | Thay `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` bằng `response.output` các items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` thiếu tool `required` mảng | Khi `strict: true`mọi thuộc tính phải được liệt kê trong `required` và `additionalProperties: false` phải được đặt |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` thiếu tool `additionalProperties: false` | Thêm `"additionalProperties": false` vào đối tượng parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID có tiền tố sai | ID lệnh gọi hàm phải bắt đầu bằng `fc_` (ví dụ: `fc_example1`), không phải `call_` |
| `missing_required_parameter: text.format.name` | Thêm `"name"` khóa vào dict định dạng (ví dụ: `"name": "Output"`) |
| `invalid_type: text.format` | Đảm bảo `text.format` là dict có các `type`, `name`, `strict`, `schema` khóa — không phải chuỗi |
| `invalid input content type` | Dùng `input_text`/`output_text` các loại nội dung thay cho Chat `text` |
| `invalid input content type` (image) | Nội dung hình ảnh vẫn dùng `"type": "image_url"` | Đổi thành `"type": "input_image"` |
| `Expected object, got string` trên `image_url` | `image_url` vẫn là một đối tượng lồng `{"url": "..."}` | Chuyển thành chuỗi thuần: `"image_url": "https://..."` hoặc `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` cho `max_output_tokens` | Tối thiểu là **16** trên Azure OpenAI. Dùng 50+ cho kiểm thử, 1000+ cho môi trường production. |
| `429 Too Many Requests` trong quá trình streaming | Bị giới hạn tốc độ. Bọc streaming trong `try/except`, yield JSON lỗi cho frontend, triển khai backoff/thử lại. |
| `KeyError: 'innererror'` khi có lỗi bộ lọc nội dung | Cấu trúc phần thân lỗi bộ lọc nội dung đã thay đổi trong Responses API | Chat Completions dùng `error.body["innererror"]["content_filter_result"]`; Responses API dùng `error.body["content_filters"][0]["content_filter_results"]` (dạng số nhiều, bên trong một mảng). Viết lại toàn bộ quyền `innererror` truy cập. |

---

## Bảng rủi ro khi di chuyển

| Triệu chứng | Lỗi có khả năng xảy ra | Cách khắc phục |
|---------|---------------|-----|
| Trống `output_text` / phản hồi bị cắt cụt | `max_output_tokens` quá thấp đối với các mô hình suy luận | Đặt `max_output_tokens=1000` hoặc cao hơn — token suy luận được tính vào giới hạn |
| `400 invalid_type: text.format` | Đã truyền `response_format` chuỗi thay vì `text.format` dict | Dùng `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` trên `/openai/v1/responses` | Sai `base_url` — thiếu hậu tố `/openai/v1/` hậu tố | Đảm bảo `base_url=f"{endpoint}/openai/v1/"` (có dấu gạch chéo ở cuối) |
| `401 Unauthorized` sau khi chuyển sang `OpenAI()` | `api_key` chưa được đặt hoặc token provider không được truyền đúng cách | Với EntraID: `api_key=token_provider` (có thể gọi được). Với API key: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Mô hình trả về `deployment not found` | `model` tham số không khớp với tên deployment Azure của bạn | Dùng `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — đây là tên deployment, không phải tên mô hình |
| `json.loads(resp.output_text)` gây ra lỗi `JSONDecodeError` | Schema không được áp dụng hoặc mô hình không hỗ trợ JSON nghiêm ngặt | Đảm bảo `"strict": True` có trong schema và xác minh mô hình hỗ trợ structured output |
| Streaming không tạo ra sự kiện `delta` nào | Kiểm tra sai loại sự kiện | Lọc theo `event.type == "response.output_text.delta"`, không phải `chat.completion.chunk` |
| `400` lỗi khi nhập hình ảnh sau khi di chuyển | Loại nội dung hình ảnh chưa được cập nhật | Đổi `"type": "image_url"` → `"type": "input_image"` và chuyển thành chuỗi thuần `"image_url": {"url": "..."}` → `"image_url": "..."` (chuỗi thuần) |
| Vòng lặp lệnh gọi tool vô hạn | Thiếu kết quả tool trong lượt tiếp theo `input` | Sau khi thực thi một tool, hãy thêm một `{"type": "function_call_output", "call_id": ..., "output": ...}` item vào `input` trong yêu cầu tiếp theo |
| `temperature` lỗi với GPT-5 hoặc dòng o-series | Giá trị tường minh của `temperature` khác 1 | Xóa `temperature` hoặc đặt thành `1` cho các mô hình GPT-5 và o-series (o1, o3-mini, o3, o4-mini) |
| `top_p` lỗi với o-series | `top_p` không được hỗ trợ | Xóa `top_p` khi nhắm đến các mô hình o-series |
| `max_completion_tokens` không được nhận diện | Dùng tham số dành riêng cho Azure | Thay `max_completion_tokens` bằng `max_output_tokens`. Đặt thành 4096+ cho o-series (token suy luận được tính vào giới hạn). |
| Trống/đầu ra o-series bị cắt cụt | `max_output_tokens` quá thấp | O-series sử dụng token suy luận nội bộ. Đặt `max_output_tokens=4096` hoặc cao hơn — không phải 500–1000. |
| `400 integer_below_min_value` cho `max_output_tokens` | Giá trị dưới 16 | Azure OpenAI áp dụng mức tối thiểu `max_output_tokens >= 16`. Dùng 50+ cho kiểm thử nhanh, 1000+ cho môi trường production. |
| `429 Too Many Requests` giữa luồng | Bị Azure OpenAI giới hạn tốc độ | Luồng bị ngắt âm thầm nếu không xử lý lỗi. Luôn bọc `async for event in await coroutine:` trong `try/except` và yield `{"error": str(e)}` cho frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Sai tenant hoặc chưa đăng nhập | Truyền `tenant_id=os.getenv("AZURE_TENANT_ID")` một cách tường minh. Chạy `azd auth login --tenant <tenant-id>` trên máy cục bộ. |
| `404 Not Found` khi dùng GitHub Models (`models.github.ai`) | GitHub Models không hỗ trợ Responses API | Xóa hoàn toàn nhánh mã GitHub Models. Dùng Azure OpenAI, OpenAI hoặc một endpoint cục bộ tương thích (ví dụ: Ollama có hỗ trợ Responses). |
| MAF `OpenAIChatCompletionClient` vẫn dùng Chat Completions | Dùng MAF client cũ trong phiên bản 1.0.0 trở lên | Trong MAF 1.0.0 trở lên, `OpenAIChatClient` mặc định dùng Responses API. Thay `OpenAIChatCompletionClient` bằng `OpenAIChatClient`. Với phiên bản trước 1.0.0, nâng cấp lên `agent-framework-openai>=1.0.0`. |
| LangChain agent trả về rỗng hoặc lỗi khi gọi tool | `ChatOpenAI` không dùng Responses API | Thêm `use_responses_api=True` vào `ChatOpenAI(...)`. Đồng thời đổi `.content` → `.text` trên các thông điệp phản hồi. |
| `KeyError: 'innererror'` trong trình xử lý lỗi bộ lọc nội dung | Cấu trúc phần thân lỗi đã thay đổi trong Responses API | Viết lại `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Phần `innererror` wrapper đã bị loại bỏ; chi tiết bộ lọc nội dung hiện nằm trong một mảng `content_filters` ở cấp cao nhất có `content_filter_results` (dạng số nhiều) bên trong mỗi mục. |
| Lệnh gọi HTTP thô tới `/openai/deployments/.../chat/completions` trả về 404 | Endpoint REST cũ của Chat Completions | Viết lại URL thành `/openai/v1/responses`. Thay đổi phần thân yêu cầu: `messages` → `input`, thêm `max_output_tokens` + `store: false`, bỏ `api-version` tham số truy vấn. Thay đổi cách phân tích phản hồi: `choices[0].message.content` → `output[0].content[0].text` (lưu ý: `output_text` là thuộc tính tiện ích của SDK, không có trong JSON REST thô). |

---

## Các lỗi thường gặp

1. Nếu trước đây bạn dùng Chat Completions để quản lý trạng thái hội thoại, hãy tự quản lý trạng thái một cách tường minh bằng Responses.
2. Ưu tiên `max_output_tokens` hơn `max_tokens`.
3. Khi di chuyển sang `gpt-5`, hãy đảm bảo `temperature` không được chỉ định hoặc được đặt thành `1`.
4. Thay Chat `content[].type: "text"` bằng Responses `content[].type: "input_text"` cho đầu vào người dùng/và hệ thống.
5. Với `text.format`, hãy cung cấp dict hợp lệ (ví dụ: `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), không phải chuỗi thuần.
6. Tham số `seed` không được hỗ trợ trong Responses; hãy xóa khỏi các yêu cầu.
7. **Suy luận**: Chỉ đưa vào `reasoning` nếu mã ban đầu đã sử dụng nó. Đừng thêm `reasoning` vào các lệnh gọi API vốn không có tham số này — nhiều mô hình không hỗ trợ suy luận không hỗ trợ tham số này.
8. **`max_output_tokens` giới hạn**: Với các mô hình suy luận (GPT-5-mini, GPT-5, o-series), hãy dùng `max_output_tokens=4096` hoặc cao hơn — không phải 50–1000. Mô hình sử dụng token suy luận nội bộ trước khi tạo đầu ra hiển thị; giới hạn quá thấp khiến phản hồi bị cắt cụt hoặc để trống.
9. **O-series `max_completion_tokens`**: Nếu mã ban đầu sử dụng `max_completion_tokens` (tham số dành riêng cho Azure đối với o-series), hãy thay bằng `max_output_tokens`. Responses API không chấp nhận `max_completion_tokens`.
10. **O-series `reasoning_effort`**: Nếu mã ban đầu sử dụng `reasoning_effort` (thấp/trung bình/cao), hãy chuyển sang `reasoning={"effort": "<value>"}` trong lệnh gọi Responses API.
11. **Độ trễ streaming của O-series**: Các mô hình O-series thực hiện suy luận nội bộ trước khi tạo đầu ra. Khi streaming, hãy dự kiến sẽ có độ trễ lâu hơn trước sự kiện `response.output_text.delta` . Điều này bình thường — mô hình đang suy luận, không bị treo.
9. **`_azure_ad_token_provider` đã bị loại bỏ**: `AsyncOpenAI` / `OpenAI` không có thuộc tính `_azure_ad_token_provider` . Các bài kiểm thử hoặc mã truy cập thuộc tính này sẽ gặp lỗi `AttributeError`. Token provider được truyền dưới dạng `api_key` và không thể kiểm tra trên đối tượng client.
10. **Snapshot / các tệp golden**: Nếu bộ kiểm thử dùng kiểm thử snapshot, **tất cả** các tệp snapshot chứa cấu trúc streaming của Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, v.v.) phải được cập nhật sang cấu trúc Responses mới. Việc này dễ bị bỏ sót và gây lỗi xác nhận snapshot.
11. **Đường dẫn mock monkeypatch**: Đích monkeypatch thay đổi từ `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (hoặc `Responses.create` đối với gọi đồng bộ). Dùng đường dẫn cũ sẽ âm thầm không có tác dụng — mock không chặn được lệnh gọi, khiến các bài kiểm thử gọi API thật hoặc thất bại.
12. **`input` không `messages`**: Các hàm mock phải đọc `kwargs.get("input")` chứ không phải `kwargs.get("messages")`. Responses API dùng `input` cho lịch sử hội thoại.
13. **Cách đặt tên biến môi trường**: Azure Identity SDK dùng `AZURE_CLIENT_ID` (không dùng `AZURE_OPENAI_CLIENT_ID`) cho `ManagedIdentityCredential(client_id=...)`. Đổi tên trong các bài kiểm thử, `.env` tệp, cài đặt ứng dụng và Bicep/hạ tầng.
14. **`max_output_tokens` mức tối thiểu là 16**: Azure OpenAI từ chối các giá trị dưới 16 với lỗi `400 integer_below_min_value`. Dùng `50` cho kiểm thử nhanh, `1000`+ cho môi trường production. Cũ `max_tokens` không có mức tối thiểu như vậy.
15. **`tenant_id` cho `AzureDeveloperCliCredential`**: Khi tài nguyên Azure OpenAI nằm trong tenant khác, bạn **phải** truyền `tenant_id` một cách tường minh — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Nếu không, thông tin xác thực sẽ âm thầm dùng sai tenant và trả về `401`.
16. **Giới hạn tốc độ biểu hiện khác nhau khi streaming**: Với Chat Completions, lỗi 429 thường ngăn luồng bắt đầu. Với streaming của Responses API, lỗi 429 có thể xảy ra **giữa luồng** — async iterator sẽ phát sinh ngoại lệ. Luôn bọc vòng lặp streaming trong `try/except` và yield một dòng JSON lỗi để frontend xử lý một cách thích hợp.
17. **Bắt buộc phải xử lý lỗi streaming trong ứng dụng web**: Mẫu `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` rất quan trọng. Nếu thiếu nó, luồng SSE/JSONL sẽ âm thầm dừng khi có bất kỳ lỗi phía máy chủ nào và frontend bị treo.
18. **Định nghĩa tool phải dùng định dạng phẳng**: Responses API yêu cầu `{"type": "function", "name": ..., "parameters": ...}` — không phải định dạng lồng của Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Đây là lỗi di chuyển phổ biến nhất đối với mã gọi hàm.
19. **`pydantic_function_tool()` không tương thích**: Helper `openai.pydantic_function_tool()` vẫn tạo định dạng lồng cũ. Đừng dùng nó với `responses.create()`. Hãy tự định nghĩa schema tool hoặc chuyển đầu ra thành cấu trúc phẳng.
20. **Kết quả công cụ sử dụng `function_call_output`, chứ không phải `role: tool`**: Sau khi thực thi một công cụ, hãy thêm `{"type": "function_call_output", "call_id": ..., "output": ...}` — không phải `{"role": "tool", "tool_call_id": ..., "content": ...}`Đối với yêu cầu công cụ của trợ lý, hãy dùng `messages.extend(response.output)` — không phải một `{"role": "assistant", "tool_calls": [...]}` từ điển.
21. **`strict: true` yêu cầu `required` + `additionalProperties: false`**: Khi sử dụng `strict: true` trên một công cụ, mọi thuộc tính phải được liệt kê trong `required` mảng và `additionalProperties` phải là `false`. Thiếu một trong hai sẽ gây ra lỗi 400.
22. **ID lệnh gọi hàm có các tiền tố cụ thể**: Khi cung cấp `function_call` các mục few-shot trong `input`, trường `id` phải bắt đầu bằng `fc_` và trường `call_id` phải bắt đầu bằng `call_` (ví dụ, `"id": "fc_example1", "call_id": "call_example1"`). Việc sử dụng tiền tố `call_` cũ của Chat Completions cho `id` sẽ bị từ chối.
23. **GitHub Models không hỗ trợ Responses API**: Nếu ứng dụng có đường dẫn mã GitHub Models (`base_url` trỏ đến `models.github.ai` hoặc `models.inference.ai.azure.com`), hãy xóa hoàn toàn đường dẫn đó. Không có cách chuyển đổi — hãy chuyển sang Azure OpenAI, OpenAI hoặc một điểm cuối cục bộ tương thích.
24. **Cấu trúc nội dung lỗi bộ lọc nội dung đã thay đổi**: Lỗi Chat Completions sử dụng `error.body["innererror"]["content_filter_result"]` (dạng số ít). Lỗi Responses API sử dụng `error.body["content_filters"][0]["content_filter_results"]` (dạng số nhiều, bên trong một mảng). Khóa `innererror` không còn tồn tại. Mã truy cập trực tiếp `innererror` sẽ phát sinh lỗi `KeyError` khi chạy — điều này rất dễ bị bỏ sót trong quá trình di chuyển vì chỉ xuất hiện khi bộ lọc nội dung thực sự được kích hoạt. Luôn tìm kiếm `innererror` trong quá trình di chuyển.
25. **Các lệnh gọi HTTP thô cần viết lại URL + nội dung phần thân**: Các ứng dụng gọi trực tiếp Azure OpenAI REST (thông qua `requests`, `httpx`, `aiohttp`) sử dụng `/openai/deployments/{name}/chat/completions?api-version=...` phải chuyển sang `/openai/v1/responses`. Nội dung phần thân yêu cầu sử dụng `input` thay vì `messages`, yêu cầu `max_output_tokens` và `store`, còn tham số `api-version` truy vấn bị loại bỏ. Văn bản nội dung phản hồi nằm tại `output[0].content[0].text` — **chứ không phải** `output_text`, đây là thuộc tính tiện ích của SDK không có trong JSON REST thô.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->