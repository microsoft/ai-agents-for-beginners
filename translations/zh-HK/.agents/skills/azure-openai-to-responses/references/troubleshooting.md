# 疑難排解、風險表及注意事項

## 400 錯誤疑難排解

| 錯誤 | 修正方法 |
|-------|-----|
| `missing_required_parameter: tools[0].name` | 工具定義使用了舊版 Chat Completions 巢狀格式 | 將 `{"type": "function", "function": {"name": ...}}` 改為 `{"type": "function", "name": ..., "parameters": ...}` — 名稱、描述及參數都放在頂層 |
| `unknown_parameter: input[N].tool_calls` | 多輪工具結果使用了舊版 Chat Completions 格式 | 將 `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` 改為 `response.output` items 加上 `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` 工具缺少 `required` 陣列 | 當 `strict: true`時，所有屬性都必須列在 `required` 而且 `additionalProperties: false` 必須設為 |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` 工具缺少 `additionalProperties: false` | 將 `"additionalProperties": false` 加入參數物件 |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID 前綴錯誤 | 函數呼叫 ID 必須以 `fc_` (例如 `fc_example1`)開頭，而不是 `call_` |
| `missing_required_parameter: text.format.name` | 將 `"name"` 鍵加入 format 字典 (例如 `"name": "Output"`) |
| `invalid_type: text.format` | 確保 `text.format` 是包含 `type`, `name`, `strict`, `schema` 鍵的字典，而不是字串 |
| `invalid input content type` | 使用 `input_text`/`output_text` 內容類型，而非 Chat `text` |
| `invalid input content type` (image) | 圖片內容仍然使用 `"type": "image_url"` | 改為 `"type": "input_image"` |
| `Expected object, got string` 在 `image_url` | `image_url` 仍然是巢狀物件 `{"url": "..."}` | 攤平成純字串： `"image_url": "https://..."` 或 `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` 的 `max_output_tokens` | 最低值為 **16** 適用於 Azure OpenAI。測試請使用 50 或以上，正式環境請使用 1000 或以上。 |
| `429 Too Many Requests` 在串流期間 | 受到速率限制。請將串流包在 `try/except`中，向前端輸出錯誤 JSON，並實作退避機制/重試。 |
| `KeyError: 'innererror'` 內容篩選器錯誤時的 | Responses API 中的內容篩選器錯誤主體結構已變更 | Chat Completions 使用 `error.body["innererror"]["content_filter_result"]`；Responses API 使用 `error.body["content_filters"][0]["content_filter_results"]` (複數形式，並放在陣列內)。請改寫所有 `innererror` 存取方式。 |

---

## 遷移風險表

| 症狀 | 可能的錯誤 | 修正方法 |
|---------|---------------|-----|
| 空白 `output_text` / 遭截斷的回應 | `max_output_tokens` 對推理模型而言太低 | 將 `max_output_tokens=1000` 設為或高於此值 — 推理 token 會計入上限 |
| `400 invalid_type: text.format` | 傳入了 `response_format` 字串，而不是 `text.format` 字典 | 使用 `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` 在 `/openai/v1/responses` | 錯誤的 `base_url` — 缺少 `/openai/v1/` 後綴 | 確保 `base_url=f"{endpoint}/openai/v1/"` (結尾有斜線) |
| `401 Unauthorized` 切換至 `OpenAI()` | `api_key` 未設定，或未正確傳入 token provider | 使用 EntraID 時： `api_key=token_provider` (可呼叫物件)。使用 API key 時： `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| 模型傳回 `deployment not found` | `model` 參數與你的 Azure 部署名稱不符 | 使用 `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — 這是部署名稱，不是模型名稱 |
| `json.loads(resp.output_text)` 引發 `JSONDecodeError` | 未有強制執行 Schema，或模型不支援 strict JSON | 確保 `"strict": True` 已在 schema 中設定，並確認模型支援結構化輸出 |
| 串流沒有產生 `delta` 事件 | 檢查了錯誤的事件類型 | 篩選 `event.type == "response.output_text.delta"`，而不是 Chat 的 `chat.completion.chunk` |
| `400` 遷移後輸入圖片時出現錯誤 | 圖片內容類型未有更新 | 改為 `"type": "image_url"` → `"type": "input_image"` 並攤平 `"image_url": {"url": "..."}` → `"image_url": "..."` (純字串) |
| 工具呼叫無限循環 | 後續請求缺少工具結果 `input` | 執行工具後，在下一個請求的 `{"type": "function_call_output", "call_id": ..., "output": ...}` 中加入一個 `input` 項目 |
| `temperature` 使用 GPT-5 或 o-series 時出錯 | 明確設定了 `temperature` 不是 1 的值 | 移除 `temperature` 或將其設為 `1` ，適用於 GPT-5 和 o-series 模型 (o1、o3-mini、o3、o4-mini) |
| `top_p` 使用 o-series 時出錯 | `top_p` 不支援 | 使用 o-series 模型時移除 `top_p` 即可 |
| `max_completion_tokens` 無法識別 | 使用 Azure 專用參數 | 將 `max_completion_tokens` 改為 `max_output_tokens`。o-series 請設為 4096 或以上 (推理 token 會計入上限). |
| 空白/o-series 輸出遭截斷 | `max_output_tokens` 太低 | O-series 會在內部使用推理 token。請將 `max_output_tokens=4096` 設為或高於此值 — 不要設為 500–1000。 |
| `400 integer_below_min_value` 適用於 `max_output_tokens` | 值低於 16 | Azure OpenAI 強制要求 `max_output_tokens >= 16`。冒煙測試請使用 50 或以上，正式環境請使用 1000 或以上。 |
| `429 Too Many Requests` 串流中途 | 受到 Azure OpenAI 的速率限制 | 串流會在沒有錯誤處理的情況下無聲中斷。請務必將 `async for event in await coroutine:` 包在 `try/except` 中，並將 `{"error": str(e)}` 輸出至前端。 |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | 租用戶錯誤或尚未登入 | 明確傳入 `tenant_id=os.getenv("AZURE_TENANT_ID")` 。在本機執行 `azd auth login --tenant <tenant-id>` 。 |
| `404 Not Found` 使用 GitHub Models (`models.github.ai`) | GitHub Models 不支援 Responses API | 完全移除 GitHub Models 的程式碼路徑。請使用 Azure OpenAI、OpenAI 或相容的本機端點 (例如支援 Responses 的 Ollama). |
| MAF `OpenAIChatCompletionClient` 仍然使用 Chat Completions | 在 1.0.0+ 中使用舊版 MAF 用戶端 | 在 MAF 1.0.0+ 中， `OpenAIChatClient` 預設使用 Responses API。請將 `OpenAIChatCompletionClient` 改為 `OpenAIChatClient`。若使用 1.0.0 之前的版本，請升級至 `agent-framework-openai>=1.0.0`. |
| LangChain agent 傳回空白結果或在工具呼叫時失敗 | `ChatOpenAI` 未使用 Responses API | 加入 `use_responses_api=True` 至 `ChatOpenAI(...)`。另外，請在回應訊息上將 `.content` → `.text` 也改為。 |
| `KeyError: 'innererror'` 在內容篩選器錯誤處理常式中 | 錯誤主體結構已在 Responses API 中變更 | 請改寫 `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`。該 `innererror` 包裝結構已移除；內容篩選器詳細資料現在位於頂層的 `content_filters` 陣列中，並使用 `content_filter_results` (複數形式) 放在每個項目內。 |
| 直接 HTTP 呼叫 `/openai/deployments/.../chat/completions` 會傳回 404 | 舊版 Chat Completions REST 端點 | 將 URL 改寫為 `/openai/v1/responses`。變更請求主體： `messages` → `input`，加入 `max_output_tokens` + `store: false`，移除 `api-version` 查詢參數。變更回應解析方式： `choices[0].message.content` → `output[0].content[0].text` (注意： `output_text` 是 SDK 提供的便利屬性，不在原始 REST JSON 內). |

---

## 注意事項

1. 如果之前使用 Chat Completions 管理對話狀態，請透過 Responses 明確管理自己的狀態。
2. 優先使用 `max_output_tokens` 而非舊版 `max_tokens`.
3. 遷移至 `gpt-5`時，請確保 `temperature` 未有指定，或已設為 `1`.
4. 將 Chat `content[].type: "text"` 改為 Responses `content[].type: "input_text"` 用於 user/和 system 輸入。
5. 對於 `text.format`請提供正確的字典 (例如 `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)，而不是純字串。
6. 這個 `seed` 參數在 Responses 中不受支援；請從請求中移除。
7. <strong>推理</strong>: 只包含 `reasoning` 前提是原始程式碼已使用它。請勿在原本沒有此參數的 API 呼叫中加入 `reasoning` — 許多非推理模型都不支援此參數。
8. **`max_output_tokens` 設定**: 對於推理模型 (GPT-5-mini、GPT-5、o-series)請使用 `max_output_tokens=4096` 或更高的值 — 不要使用 50–1000。模型會在產生可見輸出前於內部使用推理 token；上限太低會導致回應遭截斷或變成空白。
9. **O-series `max_completion_tokens`**: 如果原始程式碼使用了 `max_completion_tokens` (o-series 專用的 Azure 參數)請改為 `max_output_tokens`。Responses API 不接受 `max_completion_tokens`.
10. **O-series `reasoning_effort`**: 如果原始程式碼使用 `reasoning_effort` (low/medium/high)請在 Responses API 呼叫中改用 `reasoning={"effort": "<value>"}` 。
11. **O-series 串流延遲**: O-series 模型會在產生輸出前進行內部推理。使用串流時，預期第一個 `response.output_text.delta` 事件出現前會有較長延遲。這是正常情況 — 模型正在推理，並非掛起。
9. **`_azure_ad_token_provider` 已移除**: `AsyncOpenAI` / `OpenAI` 沒有 `_azure_ad_token_provider` 屬性。存取此屬性的測試或程式碼會因 `AttributeError`而失敗。Token provider 會以 `api_key` 形式傳入，無法在用戶端物件上檢視。
10. **快照 / 基準檔案**: 如果測試套件使用快照測試， <strong>所有</strong> 包含 Chat Completions 串流格式的快照檔案 (`choices[0]`, `content_filter_results`, `function_call`等) 都必須更新為新的 Responses 格式。這很容易漏掉，並會導致快照斷言失敗。
11. **Mock monkeypatch 路徑**: monkeypatch 目標會由 `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (或 `Responses.create` （同步）)變更。沿用舊路徑會無聲失效 — mock 不會攔截請求，測試會呼叫真正的 API 或失敗。
12. **`input` 不會 `messages`**: Mock 函數必須讀取 `kwargs.get("input")` 而不是 `kwargs.get("messages")`。Responses API 使用 `input` 作為對話記錄。
13. <strong>環境變數命名</strong>: Azure Identity SDK 使用 `AZURE_CLIENT_ID` (而不是 `AZURE_OPENAI_CLIENT_ID`) 來表示 `ManagedIdentityCredential(client_id=...)`。請在測試、 `.env` 檔案、應用程式設定及 Bicep/基礎架構中重新命名。
14. **`max_output_tokens` 最低值為 16**: Azure OpenAI 遇到低於 16 的值時會拒絕請求，並傳回 `400 integer_below_min_value`。冒煙測試請使用 `50` ，正式環境請使用 `1000`或以上。舊版 `max_tokens` 沒有這個最低值。
15. **`tenant_id` 用於 `AzureDeveloperCliCredential`**: 當 Azure OpenAI 資源位於不同租用戶時，你 <strong>必須</strong> 明確傳入 `tenant_id` — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`。若未傳入，憑證會無聲地使用錯誤的租用戶並傳回 `401`.
16. <strong>串流中的速率限制會以不同方式呈現</strong>: 使用 Chat Completions 時，429 通常會令串流無法開始。使用 Responses API 串流時，429 則可能在 <strong>串流中途</strong> 出現 — 非同步迭代器會引發例外。請務必將串流迴圈包在 `try/except` 中，並輸出一行錯誤 JSON，讓前端可以妥善處理。
17. <strong>網頁應用程式必須處理串流錯誤</strong>: 此模式 `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` 至關重要。若沒有它，SSE/JSONL 串流會在任何伺服器端錯誤發生時無聲終止，令前端一直等候。
18. <strong>工具定義必須使用扁平格式</strong>: Responses API 預期使用 `{"type": "function", "name": ..., "parameters": ...}` ，而不是 Chat Completions 的巢狀 `{"type": "function", "function": {"name": ..., "parameters": ...}}`。這是函數呼叫程式碼遷移時最常見的錯誤。
19. **`pydantic_function_tool()` 不相容**: 這個 `openai.pydantic_function_tool()` helper 仍會產生舊版巢狀格式。請勿將它與 `responses.create()`搭配使用。請手動定義工具 schema，或將輸出攤平。
20. **工具結果使用 `function_call_output`，而非 `role: tool`**: 執行工具後，請附加 `{"type": "function_call_output", "call_id": ..., "output": ...}` ——而非 `{"role": "tool", "tool_call_id": ..., "content": ...}`助理的工具請求則使用 `messages.extend(response.output)` ——而非手動建立的 `{"role": "assistant", "tool_calls": [...]}` 字典
21. **`strict: true` 需要 `required` + `additionalProperties: false`**: 使用 `strict: true` 於工具上時，每個屬性都必須列於 `required` 陣列中，而且 `additionalProperties` 必須是 `false`。遺漏其中任何一項都會導致 400 錯誤。
22. **函式呼叫 ID 有特定的前綴**: 提供 few-shot `function_call` 項目時，在 `input`該 `id` 欄位必須以 `fc_` 而 `call_id` 欄位必須以 `call_` (例如， `"id": "fc_example1", "call_id": "call_example1"`)。使用舊版 Chat Completions `call_` 前綴處理 `id` 會被拒絕。
23. **GitHub Models 不支援 Responses API**: 如果應用程式有一條 GitHub Models 程式碼路徑 (`base_url` 指向 `models.github.ai` 或 `models.inference.ai.azure.com`)，請將其完全移除。沒有遷移途徑——請改用 Azure OpenAI、OpenAI 或相容的本機端點。
24. <strong>內容篩選器錯誤本文結構已變更</strong>: Chat Completions 錯誤使用 `error.body["innererror"]["content_filter_result"]` (單數形式)。Responses API 錯誤則使用 `error.body["content_filters"][0]["content_filter_results"]` (複數形式，並置於陣列內)。 `innererror` 鍵已不存在。直接存取 `innererror` 的程式碼會在執行時引發 `KeyError` ——遷移時很容易忽略這點，因為只有在內容篩選器實際觸發時才會顯現。遷移期間務必搜尋 `innererror` 。
25. **原始 HTTP 呼叫需要改寫 URL 和本文**: 直接呼叫 Azure OpenAI REST 的應用程式 (透過 `requests`, `httpx`, `aiohttp`) 並使用 `/openai/deployments/{name}/chat/completions?api-version=...` 必須改用 `/openai/v1/responses`請求本文使用 `input` 而非 `messages`並需要 `max_output_tokens` 以及 `store`查詢參數會被移除。回應本文文字位於 `api-version` —— `output[0].content[0].text` — <strong>而非</strong> `output_text`，這是 SDK 提供的便利屬性，原始 REST JSON 中並不存在。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->