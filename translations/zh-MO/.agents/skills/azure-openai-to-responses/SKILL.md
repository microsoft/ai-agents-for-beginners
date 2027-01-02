---
name: azure-openai-to-responses
license: MIT
description: 將 Python 應用程式由 Azure OpenAI Chat Completions 遷移至 Responses API。涵蓋 AzureOpenAI/AsyncAzureOpenAI
  用戶端遷移至 v1 端點、串流、工具、結構化輸出、多輪對話、EntraID 驗證，以及模型相容性檢查。專注於 Python，並特別針對 Azure OpenAI。適用於：遷移至
  Responses API、由 Chat Completions 切換、OpenAI Responses、升級 OpenAI SDK、Responses API
  遷移、由 Completions 轉用 Responses、gpt-5 遷移、Azure OpenAI Python 遷移、由 Chat Completions
  遷移至 Responses、由 AzureOpenAI 遷移至 OpenAI 用戶端、升級 Python Azure OpenAI。不適用於：從零開始建立新應用程式（直接使用
  Responses）、遷移 Node/TypeScript/C#/Java/Go（此技能僅適用於 Python）、設定 Azure 基礎架構（使用 azure-prepare）、部署模型（使用
  microsoft-foundry）。
---
# 將 Azure OpenAI Chat Completions 的 Python 應用程式遷移至 Responses API

> **權威指引 — 請嚴格遵從**
>
> 此技能會將使用 Azure OpenAI Chat Completions 的 Python 程式碼庫
> 遷移至統一的 Responses API。請準確遵循以下指示。
> 請勿自行推斷參數對應方式或虛構 API 格式。

---

## 觸發條件

當使用者希望進行以下操作時，啟用此技能：
- 將 Python 應用程式從 Azure OpenAI Chat Completions 遷移至 Responses API
- 將 Python OpenAI SDK 用法升級至適用於 Azure OpenAI 的最新 API 格式
- 為需要在 Azure 上使用 Responses 的 GPT-5 或更新模型準備 Python 程式碼
- 從 `AzureOpenAI`/`AsyncAzureOpenAI` 切換至標準 `OpenAI`/`AsyncOpenAI` 搭配 v1 端點的用戶端
- 修正與 `AzureOpenAI` 建構函式相關的棄用警告，或 `api_version`

---

## ⚠️ 模型相容性 — 請先檢查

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

> <strong>注意</strong>: `max_output_tokens` 在 Azure OpenAI 上的最小值為 **16** 。低於 16 的值會傳回 400 錯誤。冒煙測試請使用 50 或以上。

如果傳回 404，表示該部署的模型尚未支援 Responses — 請查看下方參考資料，或重新部署支援的模型。

### 2. 查看你所在區域可用的模型 (建議)

執行內置的模型相容性工具，查看你所在特定區域有哪些模型支援 Responses API：

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

此工具會即時查詢 Azure ARM，並顯示相容性矩陣 — 哪些模型支援 Responses、結構化輸出、工具等。使用 `--filter gpt-5.1,gpt-5.2` 縮窄結果，或使用 `--json` 進行指令碼處理。

### 3. 完整模型支援參考資料

- <strong>即時查詢</strong>: `python migrate.py models` (見上文 — 依區域而異，並會保持最新)
- <strong>瀏覽可用性</strong>: [模型摘要表及區域可用性](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- <strong>快速入門與指引</strong>: **https://aka.ms/openai/start**

### ⚠️ 舊款模型的限制

> <strong>警告</strong>: 舊款模型 (即早於 `gpt-4.1`) 可能無法全面支援 Responses API 的所有功能。
>
> 舊款模型的已知限制：
> - **`reasoning` 參數**: 許多非推理模型不支援。只有在原始程式碼中已存在 `reasoning` 時，才進行遷移。
> - **`seed` 參數**: Responses API 完全不支援 — 請從所有請求中移除。
> - **透過 `text.format`**: 進行結構化輸出時，舊款模型可能無法可靠地遵守 `strict: true` JSON 結構描述。
> - <strong>工具協調</strong>: GPT-5+ 會將工具呼叫納入內部推理流程。舊款模型仍可透過 Responses 使用，但缺少這種深度整合。
> - <strong>溫度限制</strong>: 遷移至 `gpt-5`時，temperature 必須省略或設為 `1`。舊款模型沒有此限制。

### O 系列推理模型 (o1、o3-mini、o3、o4-mini)

O 系列模型有獨特的參數限制。遷移以 O 系列模型為目標的應用程式時：

- **`temperature`**: 必須為 `1` (或省略)。O 系列模型不接受其他值。
- **`max_completion_tokens` → `max_output_tokens`**: 使用 Azure 專用 `max_completion_tokens` 的應用程式必須改用 `max_output_tokens`。請設定較高的值 (4096+) ，因為推理 token 會計入上限。
- **`reasoning_effort`**: 如果應用程式使用 `reasoning_effort` (low/medium/high)，請保留 — Responses API 支援 O 系列模型使用此參數。
- <strong>串流行為</strong>: O 系列模型可能會在推理完成前緩衝輸出，然後才發出文字增量事件。串流仍可正常運作，但第一個 `response.output_text.delta` 可能會比使用 GPT 模型時延遲更久才到達。
- **`top_p`**: O 系列模型不支援 — 如有使用，請移除。
- <strong>工具使用</strong>: O 系列模型與 GPT 模型一樣，支援透過 Responses API 使用工具，但工具呼叫協調品質會因模型而異。

**操作 — 主動提供模型建議**: 在掃描階段，檢查應用程式使用的模型 (部署名稱、環境變數、設定)。如果該模型早於 `gpt-4.1` (而非 gpt-4.1+)，請主動告知使用者：
- 遷移後，現有模型仍可處理基本文字、聊天、串流及工具。
- 較新的模型 (`gpt-5.1`, `gpt-5.2`) 提供更佳的工具協調、結構化輸出遵從能力、推理功能及跨區域可用性。
- 他們可在準備好時考慮升級部署 — 這不會阻礙遷移。

請勿因模型版本而阻止或拒絕遷移。此建議僅供參考。

### GitHub Models 不支援 Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) 不支援 Responses API.**

如果程式碼庫中有 GitHub Models 的程式碼路徑 (請尋找 `base_url` 指向 `models.github.ai` 或 `models.inference.ai.azure.com`), <strong>並在遷移期間將其完全移除</strong> 。Responses API 需要 Azure OpenAI、OpenAI 或相容的本機端點 (例如支援 Responses 的 Ollama).

掃描期間的操作：
- 標示所有需要移除的 GitHub Models 程式碼路徑。

---

## 框架遷移

許多應用程式會在 OpenAI 之上使用較高階的框架。遷移這些應用程式時，需要變更框架本身的 API，而不只是底層的 OpenAI 呼叫。

### Microsoft Agent Framework (MAF)

**先檢查 MAF 版本** — 遷移方式取決於你使用的是 MAF 1.0.0+，還是 1.0.0 之前的 beta/rc。

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **已使用 Responses API** — 無需遷移。如果程式碼庫使用舊版 `OpenAIChatCompletionClient` (，該版本使用 `chat.completions.create`)，請將其替換為 `OpenAIChatClient`.

| 遷移前 | 遷移後 |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

若要檢查版本： `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 之前 (beta/rc 版本)

在 1.0.0 之前的 MAF 中， `OpenAIChatClient` 使用 Chat Completions。請升級至 `agent-framework-openai>=1.0.0` ，其中 `OpenAIChatClient` 預設使用 Responses API。

無需進行其他變更 — `Agent` 及工具 API 維持不變。

### LangChain (`langchain-openai`)

新增 `use_responses_api=True` 至 `ChatOpenAI()`。另外，將回應存取方式由 `.content` 改為 `.text`.

| 遷移前 | 遷移後 |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

完整的遷移前後/程式碼範例，請參閱 [cheat-sheet.md](./references/cheat-sheet.md).

---

## 前端遷移指引

> **Responses API 是伺服器端的事項.** 請遷移 Python 後端；除非你的後端只是薄層轉接，否則前端的 HTTP 合約應維持不變 — 若屬於薄層轉接，請考慮採用 Responses 請求格式，以移除轉換層。如果前端使用用戶端金鑰直接呼叫 OpenAI，請先將這些呼叫移至後端。

### `@microsoft/ai-chat-protocol` 棄用

此 `@microsoft/ai-chat-protocol` npm 套件已棄用，應替換為 [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)。如果你在前端遇到此套件：

1. 替換 CDN script 標籤：
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. 移除 `AIChatProtocolClient` 實例化 (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. 將 `client.getStreamedCompletion(messages)` 替換為直接 `fetch()` 呼叫後端串流端點。
4. 將 `for await (const response of result)` 替換為 `for await (const chunk of readNDJSONStream(response.body))`.
5. 將屬性存取方式由 `response.delta.content` / `response.error` 改為 `chunk.delta.content` / `chunk.error`.

---

## 目標

- 列出所有使用 Azure OpenAI 的 Chat Completions 或舊版 Completions 的 Python 呼叫位置。
- 提出 Python 程式碼庫的遷移計劃及執行次序。
- 套用安全且精簡的修改，以切換至 Responses API。
- 更新呼叫端以使用 Responses 輸出結構描述；不加入向後相容包裝程式。
- 執行測試/及 lint；修正遷移所引入的簡單問題。
- 準備小型且易於審查的變更集，並提供附有差異內容的最終摘要 (不要提交).

---

## 防護措施

- 只修改 git 工作區內的檔案。絕不在工作區外寫入。
- 不要保留向後相容的替代層；請將程式碼遷移至新的 API 格式。
- 不要留下已廢棄的/過渡註解或備份檔案。
- 如先前使用串流，請保留其語義；否則使用非串流方式。
- 若處於核准模式，執行指令或網絡呼叫前請先徵求批准。
- 不要執行 `git add`/`git commit`/`git push`；只修改工作樹中的檔案。

---

## 步驟 0：Azure OpenAI 用戶端遷移 (先決條件)

如果程式碼庫使用 `AzureOpenAI` 或 `AsyncAzureOpenAI` 建構函式，請先遷移至標準 `OpenAI` / `AsyncOpenAI` 建構函式。Azure 專用建構函式已在 `openai>=1.108.1`.

### 為何使用 v1 API 路徑？

新的 `/openai/v1` 端點使用標準 `OpenAI()` 用戶端，而非 `AzureOpenAI()`，不需要 `api_version` 參數，而且在 OpenAI 與 Azure OpenAI 上的運作方式完全相同。同一套用戶端程式碼可面向未來 — 無需管理版本。

### 主要變更

| 遷移前 | 遷移後 |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | 完全移除 |

### 清理檢查清單

- 移除用戶端建構時的 `api_version` 引數。
- 移除 `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` 環境變數，涵蓋 `.env`、應用程式設定及 Bicep/基礎架構檔案。
- 重新命名 `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` 於 `.env`、應用程式設定、Bicep/基礎架構及測試固定資料中 (標準 Azure Identity SDK 慣例).
- 確保 `openai>=1.108.1` 於 `requirements.txt` 或 `pyproject.toml`.

### 環境變數遷移

| 舊環境變數 | 操作 | 備註 |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | <strong>移除</strong> | 使用 v1 端點時不需要 `api_version` 。 |
| `AZURE_OPENAI_API_VERSION` | <strong>移除</strong> | 同上 |
| `AZURE_OPENAI_CLIENT_ID` | <strong>重新命名</strong> → `AZURE_CLIENT_ID` | Azure Identity SDK 對 `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | <strong>的標準慣例</strong> | 保留 `base_url` 建構時仍需要 |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | <strong>保留</strong> | 用作 `model` 中的參數 `responses.create` |
| `AZURE_OPENAI_API_KEY` | <strong>保留</strong> | 用作 `api_key` 金鑰驗證的參數 |

如需用戶端設定程式碼範例 (包括同步、非同步、EntraID、API 金鑰、多租戶)，請參閱 [cheat-sheet.md](./references/cheat-sheet.md).

---

## 步驟 1：偵測舊版呼叫位置

執行 [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) 指令碼，找出所有需要遷移的呼叫位置：

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

或者手動執行以下搜尋 — 每個符合項目都是遷移目標：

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

### 判斷準則 (偵測及重寫)

- **Chat Completions 用戶端**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure 用戶端建構函式**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- <strong>工具</strong>: 將函數呼叫工具定義由巢狀格式 (`{"type": "function", "function": {"name": ...}}`) 轉換為 Responses 的扁平格式 (`{"type": "function", "name": ...}`)；使用 `tool_choice`；將工具結果作為 `{"type": "function_call_output", "call_id": ..., "output": ...}` 項目傳回 (而非 `{"role": "tool", ...}`).
- <strong>工具往返</strong>: 當模型傳回函數呼叫時，附加 `response.output` 項目至對話 (手動建立的 `{"role": "assistant", "tool_calls": [...]}` dict)，然後為每個結果附加 `function_call_output` 項目。
- <strong>少樣本工具範例</strong>: 如果對話包含硬編碼的工具呼叫範例，請將其轉換為 `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` 項目。ID 必須以 `fc_`.
- **`pydantic_function_tool()`**: 此輔助程式仍會產生舊的巢狀格式，且 <strong>不相容</strong> 於 `responses.create()`。請改用手動工具定義或扁平化包裝程式。
- <strong>多輪對話</strong>: 在應用程式中維護對話記錄；透過 `input` 項目傳入先前輪次。
- <strong>格式</strong>: 將 Chat 頂層的 `response_format` 改為 `text.format` Responses 中的格式。標準形式： `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- <strong>內容項目</strong>: 將 Chat `content[].type: "text"` 改為 Responses `content[].type: "input_text"` 用於 user/和 system 輪次。
- <strong>圖像內容項目</strong>: 將 Chat `content[].type: "image_url"` 改為 Responses `content[].type: "input_image"`。 `image_url` 欄位會由巢狀物件 `{"url": "..."}` 改為純字串。請參閱速查表中的遷移前/及遷移後範例。
- <strong>推理力度</strong>: **僅在原始程式碼中已存在時才遷移 `reasoning` 。**.
- <strong>內容篩選錯誤處理</strong>: 錯誤主體結構已變更。Chat Completions 使用 `error.body["innererror"]["content_filter_result"]` (單數形式)；Responses API 則使用 `error.body["content_filters"][0]["content_filter_results"]` (複數形式，並置於陣列中)。存取 `innererror` 的程式碼會引發 `KeyError`。請改寫為使用新的路徑。
- **原始 HTTP 呼叫**: 如果應用程式直接呼叫 Azure OpenAI REST API (透過 `requests`, `httpx`等方式) 使用 `/openai/deployments/{name}/chat/completions?api-version=...`，請改寫為 `/openai/v1/responses`。要求主體有所變更： `messages` → `input`，加入 `max_output_tokens` 及 `store: false`，移除 `api-version` 查詢參數。回應主體有所變更： `choices[0].message.content` → `output[0].content[0].text` (注意： `output_text` 是 SDK 提供的便利屬性，在原始 REST JSON 中並不存在).

---

## 步驟 2：套用遷移

### 遷移注意事項 (Chat Completions → Responses)

- <strong>遷移原因</strong>: Responses 是文字、工具及串流功能的統一 API；Chat Completions 已屬舊版。使用 GPT-5 時，必須使用 Responses 才能獲得最佳效能。
- **HTTP**: Azure 端點由 `/openai/deployments/{name}/chat/completions` 切換為 `/openai/v1/responses`.
- <strong>欄位</strong>: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` 維持不變。
- <strong>格式</strong>: `response_format` → `text.format` 並使用正確的物件。
- <strong>內容項目</strong>: 將 Chat `content[].type: "text"` 改為 Responses `content[].type: "input_text"` 用於 system/和 user 輪次。
- <strong>圖像內容項目</strong>: 將 Chat `content[].type: "image_url"` 改為 Responses `content[].type: "input_image"`。將 `image_url` 欄位由 `{"image_url": {"url": "..."}}` 扁平化為 `{"image_url": "..."}` (純字串，即 HTTPS URL 或 `data:image/...;base64,...` 資料 URI).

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

如需完整的遷移前/及遷移後程式碼範例，請參閱 [cheat-sheet.md](./references/cheat-sheet.md).

如需測試基礎設施遷移 (模擬物件、快照、斷言)，請參閱 [test-migration.md](./references/test-migration.md).

如需錯誤及注意事項的疑難排解，請參閱 [troubleshooting.md](./references/troubleshooting.md).

---

## 資料保留與狀態

- 在所有 Responses 要求中設定 `store: false` 。
- 請勿依賴先前訊息 ID 或伺服器儲存的內容；由用戶端管理狀態，並盡量減少中繼資料。

---

## 驗收準則

### 程式碼層級閘門 (必須全部通過)

- [ ] 搜尋結果為零： `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` （於已遷移的檔案中）。
- [ ] 搜尋結果為零： `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — 所有建構函式均使用 `OpenAI`/`AsyncOpenAI` 及 v1 端點。
- [ ] 搜尋結果為零： `rg "models\.github\.ai|models\.inference\.ai\.azure"` — 已移除 GitHub Models 程式碼路徑。
- [ ] 搜尋結果為零： `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ 程式碼使用 `OpenAIChatClient` (（使用 Responses API）)。若使用 1.0.0 之前的版本，請升級至 `agent-framework-openai>=1.0.0`.
- [ ] 所有 `ChatOpenAI(...)` 呼叫均包含 `use_responses_api=True`.
- [ ] 搜尋結果為零： `rg "choices\[0\]"` — 所有回應存取均使用 `resp.output_text` 或 Responses 輸出結構描述。
- [ ] 頂層不得有 `response_format` ；所有結構化輸出均使用 `text={"format": {...}}`.
- [ ] `openai>=1.108.1` 及 `azure-identity` ，並置於 `requirements.txt` 或 `pyproject.toml`中；並重新安裝相依性。
- [ ] `store=False` 每次 `responses.create` 呼叫均須設定。
- [ ] 用戶端建構時不得有 `api_version` ； `AZURE_OPENAI_API_VERSION` 已從環境檔案及基礎設施中移除。

### 測試基礎設施閘門 (必須全部通過)

- [ ] 搜尋結果為零： `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] 搜尋結果為零： `rg "_azure_ad_token_provider" tests/` — 已更新斷言，以檢查 `isinstance(client, AsyncOpenAI)` 或 `base_url`.
- [ ] 搜尋結果為零： `rg "prompt_filter_results|content_filter_results" tests/` — 已移除 Azure 專用篩選器模擬物件。
- [ ] 模擬資料使用 `kwargs.get("input")` 而非 `kwargs.get("messages")`.
- [ ] 快照 / 基準檔案已更新為 Responses 串流格式 (不含 `choices[0]`, `function_call`, `logprobs`等項目。).
- [ ] `pytest` 所有測試更新完成後，測試須以零失敗通過。

### 行為閘門 (手動或透過測試工具驗證)

- [ ] <strong>基本完成</strong>: 非串流 `responses.create` 會傳回非空的 `output_text`.
- [ ] <strong>串流一致性</strong>: 如果原始程式碼使用串流，遷移後的程式碼也須進行串流，並產生 `response.output_text.delta` 具有非空增量的事件。
- [ ] <strong>結構化輸出</strong>: 若使用 `text.format` 及 `json_schema`, `json.loads(resp.output_text)` ，操作須成功且符合結構描述。
- [ ] <strong>工具呼叫迴圈</strong>: 若使用工具，模型會發出工具呼叫，應用程式會執行這些呼叫，而後續要求會傳回最終 `output_text` (結果，且不會陷入無限迴圈).
- [ ] <strong>非同步一致性</strong>: 如果曾使用 `AsyncAzureOpenAI` ，則 `AsyncOpenAI` 的同等功能也須適用於 `await`.
- [ ] <strong>錯誤率</strong>: 不得新增 400 或/401/404 錯誤（與遷移前的基準相比）。

### 交付項目

- 摘要包括已編輯檔案、舊呼叫位置的遷移前/及遷移後數量，以及後續步驟。
- 變更僅限於工作目錄中的編輯 (不建立提交).

---

## SDK 版本要求

| 套件 | 最低版本 |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | 最新版本 (（用於 EntraID 驗證）) |

---

## 參考資料

- [速查表 — 所有程式碼片段](./references/cheat-sheet.md)
- [測試遷移 — 模擬物件、快照、斷言](./references/test-migration.md)
- [疑難排解 — 錯誤、風險表、注意事項](./references/troubleshooting.md)
- [detect_legacy.py — 自動掃描器](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API 文件](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API 版本生命週期](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API 參考資料](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->