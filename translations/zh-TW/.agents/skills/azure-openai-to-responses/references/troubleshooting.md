# 疑難排解、風險表與注意事項

## 400 錯誤疑難排解

| 錯誤 | 修正方式 |
|-------|-----|
| `missing_required_parameter: tools[0].name` | 工具定義使用舊版 Chat Completions 巢狀格式 | 將 `{"type": "function", "function": {"name": ...}}` 改為 `{"type": "function", "name": ..., "parameters": ...}` — name、description、parameters 放在最上層 |
| `unknown_parameter: input[N].tool_calls` | 多輪工具結果使用舊版 Chat Completions 格式 | 將 `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` 替換為 `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` 缺少 tool `required` 陣列 | 當 `strict: true`時，所有屬性都必須列在 `required` 中，且 `additionalProperties: false` 必須設為 |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` 缺少 tool `additionalProperties: false` | 將 `"additionalProperties": false` 加入 parameters 物件 |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID 前綴錯誤 | Function call ID 必須以 `fc_` (例如， `fc_example1`)開頭，而不是 `call_` |
| `missing_required_parameter: text.format.name` | 將 `"name"` 鍵加入格式字典 (例如， `"name": "Output"`) |
| `invalid_type: text.format` | 請確保 `text.format` 是包含以下項目的字典： `type`, `name`, `strict`, `schema` 鍵，而不是字串 |
| `invalid input content type` | 使用 `input_text`/`output_text` content 類型，而非 Chat `text` |
| `invalid input content type` (image) | 映像內容仍使用 `"type": "image_url"` | 請改為 `"type": "input_image"` |
| `Expected object, got string` 位於 `image_url` | `image_url` 仍是巢狀物件 `{"url": "..."}` | 攤平成一般字串： `"image_url": "https://..."` 或 `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` 至少 `max_output_tokens` | Azure OpenAI 的最低值為 **16** 。測試請使用 50 以上，正式環境請使用 1000 以上。 |
| `429 Too Many Requests` 串流期間 | 受到速率限制。請將串流包在 `try/except`中，將錯誤 JSON 傳送給前端，並實作退避機制/重試。 |
| `KeyError: 'innererror'` 發生內容篩選器錯誤時 | Responses API 的內容篩選器錯誤本文結構已變更 | Chat Completions 使用 `error.body["innererror"]["content_filter_result"]`；Responses API 使用 `error.body["content_filters"][0]["content_filter_results"]` (複數形式，且位於陣列內)。請重寫所有 `innererror` 存取方式。 |

---

## 遷移風險表

| 症狀 | 可能的錯誤 | 修正方式 |
|---------|---------------|-----|
| 空白 `output_text` / 回應遭截斷 | `max_output_tokens` 對推理模型而言太低 | 設為 `max_output_tokens=1000` 或更高 — 推理 token 也會計入上限 |
| `400 invalid_type: text.format` | 傳入了 `response_format` 字串，而不是 `text.format` 字典 | 使用 `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` 位於 `/openai/v1/responses` | 錯誤的 `base_url` — 缺少 `/openai/v1/` 後綴 | 請確保 `base_url=f"{endpoint}/openai/v1/"` (結尾有斜線) |
| `401 Unauthorized` 切換至 `OpenAI()` | `api_key` 未設定，或未正確傳入 token 提供者 | 對於 EntraID： `api_key=token_provider` (可呼叫物件)。對於 API 金鑰： `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| 模型回傳 `deployment not found` | `model` 參數與 Azure 部署名稱不符 | 使用 `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — 這是部署名稱，而非模型名稱 |
| `json.loads(resp.output_text)` 引發 `JSONDecodeError` | 未強制執行結構描述，或模型不支援嚴格 JSON | 請確保 `"strict": True` 已在結構描述中設定，並確認模型支援結構化輸出 |
| 串流未產生任何 `delta` 事件 | 檢查了錯誤的事件類型 | 請篩選 `event.type == "response.output_text.delta"`，而不是 Chat 的 `chat.completion.chunk` |
| `400` 遷移後輸入映像時發生錯誤 | 映像內容類型未更新 | 請變更 `"type": "image_url"` → `"type": "input_image"` 並攤平 `"image_url": {"url": "..."}` → `"image_url": "..."` (一般字串) |
| 工具呼叫無限循環 | 後續請求中缺少工具結果 `input` | 執行工具後，請將一個 `{"type": "function_call_output", "call_id": ..., "output": ...}` 項目附加至下一個請求中的 `input` 內容 |
| `temperature` 使用 GPT-5 或 o 系列時發生錯誤 | 明確設定的 `temperature` 值不是 1 | 移除 `temperature` 或設為 `1` 以供 GPT-5 和 o 系列模型使用 (o1、o3-mini、o3、o4-mini) |
| `top_p` 使用 o 系列時發生錯誤 | `top_p` 不支援 | 以 o 系列模型為目標時，請移除 `top_p` 未辨識 |
| `max_completion_tokens` 使用 Azure 專用參數 | 替換 | 為 `max_completion_tokens` 。o 系列請設為 4096 以上 `max_output_tokens`推理 token 也會計入上限 (空白). |
| o 系列輸出遭截斷/太低 | `max_output_tokens` o 系列會在內部使用推理 token。請設為 | 或更高 — 不要設為 500–1000。 `max_output_tokens=4096` 適用於 |
| `400 integer_below_min_value` 低於 16 的值 `max_output_tokens` | Azure OpenAI 強制要求 | 。冒煙測試請使用 50 以上，正式環境請使用 1000 以上。 `max_output_tokens >= 16`串流中途 |
| `429 Too Many Requests` 受到 Azure OpenAI 的速率限制 | 若未處理錯誤，串流會無聲中斷。請務必將 | 包在 `async for event in await coroutine:` 中，並將 `try/except` 傳送 `{"error": str(e)}` 給前端。 |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | 租用戶錯誤或尚未登入 | 明確傳入 `tenant_id=os.getenv("AZURE_TENANT_ID")` 。請在本機執行 `azd auth login --tenant <tenant-id>` 。 |
| `404 Not Found` 使用 GitHub Models (`models.github.ai`) | GitHub Models 不支援 Responses API | 請完全移除 GitHub Models 程式碼路徑。改用 Azure OpenAI、OpenAI 或相容的本機端點 (例如支援 Responses 的 Ollama). |
| MAF `OpenAIChatCompletionClient` 仍在使用 Chat Completions | 在 1.0.0+ 中使用舊版 MAF 用戶端 | 在 MAF 1.0.0+ 中， `OpenAIChatClient` 預設使用 Responses API。請將 `OpenAIChatCompletionClient` 替換為 `OpenAIChatClient`。若使用 1.0.0 之前的版本，請升級至 `agent-framework-openai>=1.0.0`. |
| LangChain 代理程式回傳空結果，或在工具呼叫時失敗 | `ChatOpenAI` 未使用 Responses API | 加入 `use_responses_api=True` 至 `ChatOpenAI(...)`。另外也請變更 `.content` → `.text` 回應訊息上的設定。 |
| `KeyError: 'innererror'` 在內容篩選器錯誤處理常式中 | 錯誤本文結構已在 Responses API 中變更 | 請重寫 `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`。 `innererror` 包裝層已移除；內容篩選器詳細資料現在位於頂層的 `content_filters` 陣列中，並以 `content_filter_results` (複數形式) 放在各項目內。 |
| 原始 HTTP 呼叫至 `/openai/deployments/.../chat/completions` 回傳 404 | 舊版 Chat Completions REST 端點 | 請將 URL 改寫為 `/openai/v1/responses`。變更請求本文： `messages` → `input`，加入 `max_output_tokens` + `store: false`，移除 `api-version` 查詢參數。變更回應解析方式： `choices[0].message.content` → `output[0].content[0].text` (注意： `output_text` 是 SDK 提供的便利屬性，不存在於原始 REST JSON 中). |

---

## 注意事項

1. 如果先前使用 Chat Completions 管理對話狀態，請改用 Responses 明確管理自己的狀態。
2. 優先使用 `max_output_tokens` 而非舊版 `max_tokens`.
3. 遷移至 `gpt-5`時，請確保 `temperature` 未指定，或設為 `1`.
4. 將 Chat `content[].type: "text"` 替換為 Responses `content[].type: "input_text"` 作為使用者/／系統輸入。
5. 對於 `text.format`請提供正確的字典 (例如， `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)而不是一般字串。
6. Responses 中不支援 `seed` 參數；請從請求中移除。
7. <strong>推理</strong>: 只有在原始程式碼已使用 `reasoning` 時才加入。請勿將 `reasoning` 加入原本沒有此參數的 API 呼叫 — 許多非推理模型不支援此參數。
8. **`max_output_tokens` 大小設定**: 對於推理模型 (GPT-5-mini、GPT-5、o 系列)請使用 `max_output_tokens=4096` 或更高 — 不要使用 50–1000。模型會在產生可見輸出前於內部使用推理 token；上限過低會導致回應遭截斷或變成空白。
9. **o 系列 `max_completion_tokens`**: 如果原始程式碼使用了 `max_completion_tokens` (o 系列專用的 Azure 參數)請替換為 `max_output_tokens`。Responses API 不接受 `max_completion_tokens`.
10. **o 系列 `reasoning_effort`**: 如果原始程式碼使用 `reasoning_effort` (low/medium/high)請在 Responses API 呼叫中改用 `reasoning={"effort": "<value>"}` 。
11. **o 系列串流延遲**: o 系列模型會在產生輸出前進行內部推理。使用串流時，第一個 `response.output_text.delta` 事件出現前的延遲會較長。這是正常現象 — 模型正在推理，並非當機。
9. **`_azure_ad_token_provider` 已移除**: `AsyncOpenAI` / `OpenAI` 沒有 `_azure_ad_token_provider` 屬性。存取此屬性的測試或程式碼會因 `AttributeError`而失敗。Token 提供者會以 `api_key` 傳入，且無法透過用戶端物件檢視。
10. **快照 / 基準檔案**: 如果測試套件使用快照測試， <strong>所有</strong> 包含 Chat Completions 串流資料形狀的快照檔案 (`choices[0]`, `content_filter_results`, `function_call`等) 都必須更新為新的 Responses 資料形狀。這很容易被忽略，並導致快照斷言失敗。
11. **Mock monkeypatch 路徑**: monkeypatch 目標會從 `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (或 `Responses.create` （同步）)變更。使用舊路徑會無聲無息地失效 — mock 不會攔截呼叫，測試便會呼叫真實 API 或失敗。
12. **`input` 而非 `messages`**: Mock 函式必須讀取 `kwargs.get("input")` 而非 `kwargs.get("messages")`。Responses API 使用 `input` 作為對話歷程。
13. <strong>環境變數命名</strong>: Azure Identity SDK 使用 `AZURE_CLIENT_ID` (而不是 `AZURE_OPENAI_CLIENT_ID`) 。 `ManagedIdentityCredential(client_id=...)`請在測試、 `.env` 檔案、應用程式設定和 Bicep/基礎架構中重新命名。
14. **`max_output_tokens` 最低值為 16**: Azure OpenAI 會因低於 16 的值而拒絕請求，並回傳 `400 integer_below_min_value`。冒煙測試請使用 `50` ，正式環境請使用 `1000`以上。舊版 `max_tokens` 沒有此最低值限制。
15. **`tenant_id` 適用於 `AzureDeveloperCliCredential`**: 當 Azure OpenAI 資源位於不同的租用戶時，您 <strong>必須</strong> 明確傳入 `tenant_id` — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`。若未傳入，認證會無聲地使用錯誤的租用戶並回傳 `401`.
16. <strong>串流中的速率限制呈現方式不同</strong>: 使用 Chat Completions 時，429 通常會阻止串流開始。使用 Responses API 串流時，429 可能會在 <strong>串流中途</strong> 發生 — 非同步迭代器會引發例外狀況。請務必將串流迴圈包在 `try/except` 中，並傳送錯誤 JSON 行，讓前端能妥善處理。
17. **Web 應用程式必須處理串流錯誤**: 此模式 `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` 至關重要。若缺少此模式，SSE/JSONL 串流會在任何伺服器端錯誤發生時無聲中斷，導致前端卡住。
18. <strong>工具定義必須使用扁平格式</strong>: Responses API 預期使用 `{"type": "function", "name": ..., "parameters": ...}` — 而非 Chat Completions 的巢狀 `{"type": "function", "function": {"name": ..., "parameters": ...}}`。這是函式呼叫程式碼最常見的遷移錯誤。
19. **`pydantic_function_tool()` 不相容**: 此 `openai.pydantic_function_tool()` 輔助程式仍會產生舊版巢狀格式。請勿搭配 `responses.create()`使用。請手動定義工具結構描述，或將輸出攤平。
20. **工具結果使用 `function_call_output`，而非 `role: tool`**: 執行工具後，附加 `{"type": "function_call_output", "call_id": ..., "output": ...}` — 而非 `{"role": "tool", "tool_call_id": ..., "content": ...}`對於助理的工具請求，使用 `messages.extend(response.output)` — 而非手動 `{"role": "assistant", "tool_calls": [...]}` 字典。
21. **`strict: true` 需要 `required` + `additionalProperties: false`**: 使用 `strict: true` 時，對工具的每個屬性都必須列在 `required` 陣列中，且 `additionalProperties` 必須是 `false`。缺少任一項都會導致 400 錯誤。
22. **函式呼叫 ID 有特定前綴**: 提供 few-shot `function_call` 項目時，在 `input`中的 `id` 欄位必須以 `fc_` 而 `call_id` 欄位必須以 `call_` (例如， `"id": "fc_example1", "call_id": "call_example1"`)。使用舊版 Chat Completions `call_` 的前綴於 `id` 會遭拒。
23. **GitHub Models 不支援 Responses API**: 如果應用程式有 GitHub Models 程式碼路徑 (`base_url` 指向 `models.github.ai` 或 `models.inference.ai.azure.com`)，請完全移除。沒有遷移途徑 — 請改用 Azure OpenAI、OpenAI 或相容的本機端點。
24. <strong>內容篩選器錯誤本文結構已變更</strong>: Chat Completions 錯誤使用 `error.body["innererror"]["content_filter_result"]` (單數形式)Responses API 錯誤則使用 `error.body["content_filters"][0]["content_filter_results"]` (複數形式，並置於陣列中)。 `innererror` 鍵已不存在。直接存取 `innererror` 將在執行階段引發 `KeyError` 。遷移時很容易忽略這點，因為只有在內容篩選器實際觸發時才會顯現。遷移期間務必搜尋 `innererror` ，並在遷移期間進行。
25. **原始 HTTP 呼叫需要改寫 URL 和本文**: 直接呼叫 Azure OpenAI REST 的應用程式 (透過 `requests`, `httpx`, `aiohttp`) 使用 `/openai/deployments/{name}/chat/completions?api-version=...` 必須改用 `/openai/v1/responses`要求本文使用 `input` 取代 `messages`必須包含 `max_output_tokens` 以及 `store`而且 `api-version` 查詢參數已移除。回應本文文字位於 `output[0].content[0].text` — <strong>而非</strong> `output_text`這是 SDK 提供的便利屬性，原始 REST JSON 中不存在。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->