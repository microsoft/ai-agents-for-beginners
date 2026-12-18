---
name: azure-openai-to-responses
license: MIT
---
# 將 Azure OpenAI Chat Completions Python 應用程式遷移至 Responses API

> **權威指引 — 必須嚴格遵從**
>
> 此技能可將使用 Azure OpenAI Chat Completions 的 Python 程式碼庫
> 遷移至統一的 Responses API。請準確遵從以下指示。
> 不要自行推測參數對應方式，亦不要虛構 API 格式。

---

## 觸發條件

使用者想要以下操作時，啟用此技能：
- 將 Python 應用程式從 Azure OpenAI Chat Completions 遷移至 Responses API
- 將 Python OpenAI SDK 用法升級為適用於 Azure OpenAI 的最新 API 格式
- 為需要在 Azure 上使用 Responses 的 GPT-5 或更新型號準備 Python 程式碼
- 由 `AzureOpenAI`/`AsyncAzureOpenAI` 切換至標準的 `OpenAI`/`AsyncOpenAI` 搭配 v1 endpoint 的 client
- 修正與以下項目相關的棄用警告： `AzureOpenAI` 建構函式或 `api_version`

---

## ⚠️ 型號相容性 — 請先檢查

> **遷移前，請確認你的 Azure OpenAI 部署支援 Responses API.**

### 1. 對部署進行冒煙測試 (最快)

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

> <strong>注意</strong>: `max_output_tokens` 在 Azure OpenAI 上， **最低值為 16** 。低於 16 的值會回傳 400 錯誤。冒煙測試請使用 50 或以上。

如果回傳 404，代表部署的型號尚未支援 Responses — 請查看下方參考資料，或使用支援的型號重新部署。

### 2. 查看你所在區域可用的型號 (建議)

執行內置的型號相容性工具，查看你所在區域有哪些型號支援 Responses API：

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

此工具會即時查詢 Azure ARM，並顯示相容性矩陣 — 列出哪些型號支援 Responses、結構化輸出、工具等。使用 `--filter gpt-5.1,gpt-5.2` 縮窄結果，或使用 `--json` 編寫指令碼。

### 3. 型號支援完整參考資料

- <strong>即時查詢</strong>: `python migrate.py models` (見上文 — 按區域而異，並會保持最新)
- <strong>瀏覽可用性</strong>: [型號摘要表及區域可用性](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- <strong>快速入門及指引</strong>: **https://aka.ms/openai/start**

### ⚠️ 舊型號的限制

> <strong>警告</strong>: 較舊型號 (即早於 `gpt-4.1`) 可能無法完整支援 Responses API 的所有功能。
>
> 已知的舊型號限制：
> - **`reasoning` 參數**: 許多非推理型號均不支援。只有在原始程式碼已使用 `reasoning` 時，才遷移此參數。
> - **`seed` 參數**: Responses API 完全不支援 — 請從所有要求中移除。
> - **透過以下方式提供結構化輸出： `text.format`**: 舊型號可能無法可靠地遵守 `strict: true` JSON 結構描述。
> - <strong>工具協調</strong>: GPT-5+ 會在內部推理過程中協調工具呼叫。舊型號使用 Responses 仍可運作，但缺少這種深度整合。
> - **Temperature 限制**: 遷移至 `gpt-5`時，temperature 必須省略或設為 `1`。舊型號沒有此限制。

### O 系列推理型號 (o1、o3-mini、o3、o4-mini)

O 系列型號有獨特的參數限制。遷移以 O 系列型號為目標的應用程式時：

- **`temperature`**: 必須為 `1` (或省略)。O 系列型號不接受其他值。
- **`max_completion_tokens` → `max_output_tokens`**: 使用 Azure 專用的 `max_completion_tokens` 的應用程式必須改用 `max_output_tokens`。請設定較高的值 (4096+) ，因為推理 token 會計入上限。
- **`reasoning_effort`**: 如果應用程式使用 `reasoning_effort` (低/中/高)，請保留此設定 — Responses API 支援 O 系列型號使用此參數。
- <strong>串流行為</strong>: O 系列型號可能會先緩衝輸出，待推理完成後才發出文字增量事件。串流仍可運作，但第一個 `response.output_text.delta` 可能會比使用 GPT 型號時延遲更久才送達。
- **`top_p`**: O 系列不支援 — 如有使用，請移除。
- <strong>使用工具</strong>: O 系列型號與 GPT 型號一樣，透過 Responses API 支援工具，但工具呼叫協調的品質因型號而異。

**行動 — 主動提供型號建議**: 在掃描階段，檢查應用程式的目標型號 (部署名稱、環境變數、設定)。如果型號早於 `gpt-4.1` (並非 gpt-4.1+)，請主動告知使用者：
- 遷移後，現有型號仍可處理基本文字、聊天、串流及工具。
- 較新型號 (`gpt-5.1`, `gpt-5.2`) 在工具協調、結構化輸出遵從度、推理及跨區域可用性方面表現更佳。
- 準備好時，他們應考慮升級部署 — 但這不會阻礙遷移。

不要因型號版本而阻止或拒絕遷移。此建議僅供參考。

### GitHub Models 不支援 Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) 不支援 Responses API.**

如果程式碼庫有 GitHub Models 的程式碼路徑 (請搜尋 `base_url` 指向 `models.github.ai` 或 `models.inference.ai.azure.com`), <strong>在遷移期間將其完全移除</strong> 。Responses API 必須使用 Azure OpenAI、OpenAI 或相容的本機 endpoint (例如支援 Responses 的 Ollama).

掃描期間的行動：
- 標示所有要移除的 GitHub Models 程式碼路徑。

---

## 框架遷移

許多應用程式會在 OpenAI 之上使用較高層級的框架。遷移這些應用程式時，改變的不只是底層 OpenAI 呼叫，框架本身的 API 亦會改變。

### Microsoft Agent Framework (MAF)

**先檢查 MAF 版本** — 遷移方式取決於你使用的是 MAF 1.0.0+，還是 1.0.0 之前的 beta/rc。

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **已使用 Responses API** — 無需遷移。如果程式碼庫使用舊版的 `OpenAIChatCompletionClient` (（使用 `chat.completions.create`)），請將其替換為 `OpenAIChatClient`.

| 之前 | 之後 |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

檢查版本的方法： `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 之前 (beta/rc 版本)

在 MAF 1.0.0 之前的版本中， `OpenAIChatClient` 使用 Chat Completions。請升級至 `agent-framework-openai>=1.0.0` ，當中 `OpenAIChatClient` 預設使用 Responses API。

無需其他變更 — `Agent` 及工具 API 維持不變。

### LangChain (`langchain-openai`)

加入 `use_responses_api=True` 至 `ChatOpenAI()`。亦請將回應存取方式從 `.content` 更新為 `.text`.

| 之前 | 之後 |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

完整的前後/程式碼範例，請參閱 [cheat-sheet.md](./references/cheat-sheet.md).

---

## 前端遷移指引

> **Responses API 是伺服器端的事項.** 遷移你的 Python 後端；除非後端只是薄薄一層轉接程式，否則前端 HTTP 合約應維持不變 — 若屬此情況，可考慮採用 Responses 要求格式，以消除轉換層。如果前端使用用戶端金鑰直接呼叫 OpenAI，請先將這些呼叫移至後端。

### `@microsoft/ai-chat-protocol` 棄用

此 `@microsoft/ai-chat-protocol` npm 套件已棄用，應替換為 [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)。如果在前端遇到此套件：

1. 替換 CDN script 標籤：
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. 移除 `AIChatProtocolClient` 的實例化 (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. 將 `client.getStreamedCompletion(messages)` 替換為直接 `fetch()` 呼叫後端串流 endpoint。
4. 將 `for await (const response of result)` 替換為 `for await (const chunk of readNDJSONStream(response.body))`.
5. 將屬性存取方式由 `response.delta.content` / `response.error` 更新為 `chunk.delta.content` / `chunk.error`.

---

## 目標

- 列出所有在 Azure OpenAI 上使用 Chat Completions 或舊版 Completions 的 Python 呼叫位置。
- 提出 Python 程式碼庫的遷移計劃及執行次序。
- 套用安全且精簡的修改，以切換至 Responses API。
- 更新呼叫端以讀取 Responses 輸出結構描述；不要加入向後相容包裝程式。
- 執行測試/及 lint；修正遷移所引入的簡單問題。
- 準備小型且易於審閱的變更集，並提供包含差異的最終摘要 (不要提交).

---

## 防護原則

- 只修改 git 工作區內的檔案。絕不可在工作區外寫入。
- 不要保留向後相容的墊片；將程式碼遷移至新的 API 格式。
- 不要留下已廢棄的/過渡註解或備份檔案。
- 如先前使用串流，請保留串流語義；否則使用非串流方式。
- 若處於核准模式，執行指令或網絡呼叫前先徵求核准。
- 不要執行 `git add`/`git commit`/`git push`；只修改工作樹中的檔案。

---

## 步驟 0：Azure OpenAI 用戶端遷移 (先決條件)

如果程式碼庫使用 `AzureOpenAI` 或 `AsyncAzureOpenAI` 建構函式，請先遷移至標準的 `OpenAI` / `AsyncOpenAI` 建構函式。Azure 專用建構函式已在以下版本中棄用： `openai>=1.108.1`.

### 為何使用 v1 API 路徑？

新的 `/openai/v1` endpoint 使用標準的 `OpenAI()` 用戶端，而非 `AzureOpenAI()`，亦無需 `api_version` 參數，而且在 OpenAI 和 Azure OpenAI 上的運作方式完全相同。同一份用戶端程式碼可確保面向未來 — 無需管理版本。

### 主要變更

| 之前 | 之後 |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | 完全移除 |

### 清理檢查清單

- 移除 `api_version` 用戶端建構時的引數。
- 移除 `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` 環境變數（包括 `.env`、應用程式設定及 Bicep/基礎架構檔案）。
- 重新命名 `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` 於 `.env`、應用程式設定、Bicep/基礎架構及測試固定資料中 (遵循標準 Azure Identity SDK 慣例).
- 確保 `openai>=1.108.1` 位於 `requirements.txt` 或 `pyproject.toml`.

### 環境變數遷移

| 舊環境變數 | 操作 | 備註 |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | <strong>移除</strong> | 使用 v1 endpoint 時不需要 `api_version` 設定 |
| `AZURE_OPENAI_API_VERSION` | <strong>移除</strong> | 同上 |
| `AZURE_OPENAI_CLIENT_ID` | <strong>重新命名</strong> → `AZURE_CLIENT_ID` | 這是標準 Azure Identity SDK 慣例，適用於 `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | <strong>保留</strong> | 建構仍需要 `base_url` 此項 |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | <strong>保留</strong> | 用作 `model` 在 `responses.create` |
| `AZURE_OPENAI_API_KEY` | <strong>保留</strong> | 用作 `api_key` 以金鑰進行驗證時的 |

如需用戶端設定程式碼範例 (（同步、非同步、EntraID、API 金鑰、多租戶）)，請參閱 [cheat-sheet.md](./references/cheat-sheet.md).

---

## 步驟 1：偵測舊版呼叫位置

執行 [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) 指令碼，找出所有需要遷移的呼叫位置：

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

或者手動執行以下搜尋 — 每個匹配項目都是遷移目標：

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

### 判斷準則 (偵測及改寫)

- **Chat Completions 用戶端**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure 用戶端建構函式**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- <strong>工具</strong>: 將函式呼叫工具定義從巢狀格式 (`{"type": "function", "function": {"name": ...}}`) 轉換為 Responses 的扁平格式 (`{"type": "function", "name": ...}`)；使用 `tool_choice`；將工具結果以 `{"type": "function_call_output", "call_id": ..., "output": ...}` 項目回傳 (而非 `{"role": "tool", ...}`).
- <strong>工具往返</strong>: 當模型傳回函數呼叫時，附加 `response.output` 個項目至對話 (而非手動 `{"role": "assistant", "tool_calls": [...]}` dict)，然後為每個結果附加 `function_call_output` 個項目。
- **Few-shot 工具範例**: 如果對話包含硬編碼的工具呼叫範例，請將它們轉換為 `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` 個項目。ID 必須以 `fc_`.
- **`pydantic_function_tool()`**: 此 helper 仍會產生舊的巢狀格式，而且 <strong>不相容</strong> 於 `responses.create()`。請改用手動工具定義或扁平化 wrapper。
- <strong>多輪對話</strong>: 在應用程式中維護對話歷史記錄；透過 `input` 個項目傳入先前回合。
- <strong>格式</strong>: 將 Chat 頂層的 `response_format` 改為 `text.format` （Responses）中的。標準格式： `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- <strong>內容項目</strong>: 將 Chat `content[].type: "text"` 改為 Responses `content[].type: "input_text"` 適用於 user/和 system 回合。
- <strong>圖像內容項目</strong>: 將 Chat `content[].type: "image_url"` 改為 Responses `content[].type: "input_image"`。 `image_url` 欄位由巢狀物件 `{"url": "..."}` 變為扁平字串。請參閱速查表中的遷移前/和遷移後範例。
- <strong>推理力度</strong>: **只遷移 `reasoning` 原始程式碼中已有的項目**.
- <strong>內容篩選錯誤處理</strong>: 錯誤本文結構已變更。Chat Completions 使用 `error.body["innererror"]["content_filter_result"]` (單數形式)；Responses API 使用 `error.body["content_filters"][0]["content_filter_results"]` (複數形式，並置於陣列內)。存取 `innererror` 的程式碼會引發 `KeyError`。請改寫為使用新路徑。
- **原始 HTTP 呼叫**: 如果應用程式直接呼叫 Azure OpenAI REST API (透過 `requests`, `httpx`等方式，) 使用 `/openai/deployments/{name}/chat/completions?api-version=...`的部分請改寫為 `/openai/v1/responses`。要求本文有所變更： `messages` → `input`，加入 `max_output_tokens` 和 `store: false`，移除 `api-version` 查詢參數。回應本文有所變更： `choices[0].message.content` → `output[0].content[0].text` (注意： `output_text` 是 SDK 的便利屬性，原始 REST JSON 中不存在).

---

## 步驟 2：套用遷移

### 遷移注意事項 (Chat Completions → Responses)

- <strong>遷移原因</strong>: Responses 是文字、工具及串流的統一 API；Chat Completions 已屬舊版。使用 GPT-5 時，必須使用 Responses 才能獲得最佳效能。
- **HTTP**: Azure 端點由 `/openai/deployments/{name}/chat/completions` 切換至 `/openai/v1/responses`.
- <strong>欄位</strong>: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` 維持不變。
- <strong>格式</strong>: `response_format` → `text.format` 並使用正確的物件。
- <strong>內容項目</strong>: 將 Chat `content[].type: "text"` 改為 Responses `content[].type: "input_text"` 適用於 system/和 user 回合。
- <strong>圖像內容項目</strong>: 將 Chat `content[].type: "image_url"` 改為 Responses `content[].type: "input_image"`。將 `image_url` 欄位由 `{"image_url": {"url": "..."}}` 改為 `{"image_url": "..."}` (純文字字串——可以是 HTTPS URL 或 `data:image/...;base64,...` data URI).

### 參數對應參考

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (項目陣列) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (物件) |
| `temperature` | `temperature` (不變) |
| `stop` | `stop` (不變) |
| `frequency_penalty` | `frequency_penalty` (不變) |
| `presence_penalty` | `presence_penalty` (不變) |
| `tools` / 函數呼叫 | `tools` (不變) |
| `seed` | <strong>移除</strong> (不支援) |
| `store` | `store` (設為 `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (扁平字串) |

如需完整的遷移前/和遷移後程式碼範例，請參閱 [cheat-sheet.md](./references/cheat-sheet.md).

如需測試基建遷移 (mocks、快照、斷言)，請參閱 [test-migration.md](./references/test-migration.md).

如需錯誤及注意事項的疑難排解，請參閱 [troubleshooting.md](./references/troubleshooting.md).

---

## 資料保留與狀態

- 在所有 Responses 要求上設定 `store: false` 。
- 不要依賴先前的訊息 ID 或伺服器儲存的上下文；由用戶端管理狀態，並盡量減少中繼資料。

---

## 驗收準則

### 程式碼層級閘門 (必須全部通過)

- [ ] 搜尋結果為零： `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` （於已遷移的檔案中）。
- [ ] 搜尋結果為零： `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — 所有建構函數均使用 `OpenAI`/`AsyncOpenAI` 及 v1 端點。
- [ ] 搜尋結果為零： `rg "models\.github\.ai|models\.inference\.ai\.azure"` — 已移除 GitHub Models 程式碼路徑。
- [ ] 搜尋結果為零： `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ 程式碼使用 `OpenAIChatClient` (，其使用 Responses API)。在 1.0.0 之前的版本，請升級至 `agent-framework-openai>=1.0.0`.
- [ ] 所有 `ChatOpenAI(...)` 呼叫均包含 `use_responses_api=True`.
- [ ] 搜尋結果為零： `rg "choices\[0\]"` — 所有回應存取均使用 `resp.output_text` 或 Responses 輸出結構描述。
- [ ] 頂層不得有 `response_format` ；所有結構化輸出均使用 `text={"format": {...}}`.
- [ ] `openai>=1.108.1` 及 `azure-identity` 於 `requirements.txt` 或 `pyproject.toml`；重新安裝相依性。
- [ ] `store=False` 每次 `responses.create` 呼叫均已設定。
- [ ] 用戶端建構時不得有 `api_version` ； `AZURE_OPENAI_API_VERSION` 已從環境檔案及基建中移除。

### 測試基建閘門 (必須全部通過)

- [ ] 搜尋結果為零： `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] 搜尋結果為零： `rg "_azure_ad_token_provider" tests/` — 已更新斷言，以檢查 `isinstance(client, AsyncOpenAI)` 或 `base_url`.
- [ ] 搜尋結果為零： `rg "prompt_filter_results|content_filter_results" tests/` — 已移除 Azure 專用的篩選器 mocks。
- [ ] Mock fixture 使用 `kwargs.get("input")` 而非 `kwargs.get("messages")`.
- [ ] 快照 / golden files 已更新為 Responses 串流格式 (沒有 `choices[0]`, `function_call`, `logprobs`等。).
- [ ] `pytest` 所有測試更新完成後，執行結果為零失敗。

### 行為閘門 (需手動或透過測試 harness 驗證)

- [ ] <strong>基本完成</strong>: 非串流 `responses.create` 傳回非空的 `output_text`.
- [ ] <strong>串流一致性</strong>: 如果原始程式碼使用串流，遷移後的程式碼亦會串流並產生 `response.output_text.delta` delta 非空的事件。
- [ ] <strong>結構化輸出</strong>: 如果使用 `text.format` 配合 `json_schema`, `json.loads(resp.output_text)` 執行成功並符合結構描述。
- [ ] <strong>工具呼叫循環</strong>: 如果使用工具，模型會發出工具呼叫，應用程式會執行它們，而後續要求會傳回最終 `output_text` (不會無限循環).
- [ ] <strong>非同步一致性</strong>: 如果曾使用 `AsyncAzureOpenAI` ， `AsyncOpenAI` 可透過 `await`.
- [ ] <strong>錯誤率</strong>: 沒有新增 400 或/401/404 錯誤，相較於遷移前的基準。

### 交付項目

- 摘要包括已編輯的檔案、遷移前/與遷移後的舊版呼叫位置數量，以及後續步驟。
- 變更僅限工作樹編輯 (不建立提交).

---

## SDK 版本要求

| 套件 | 最低版本 |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | 最新版本 (用於 EntraID 驗證) |

---

## 參考資料

- [速查表 — 所有程式碼片段](./references/cheat-sheet.md)
- [測試遷移 — mocks、快照、斷言](./references/test-migration.md)
- [疑難排解 — 錯誤、風險表、注意事項](./references/troubleshooting.md)
- [detect_legacy.py — 自動掃描器](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API 文件](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API 版本生命週期](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API 參考](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->