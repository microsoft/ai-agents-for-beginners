# 課程設定

## 簡介

本課程會講解如何執行課程中的程式碼範例。

## 加入其他學員並取得協助

開始複製你的 repo 前，請先加入 [AI Agents For Beginners Discord 頻道](https://aka.ms/ai-agents/discord) 以便取得設定方面的協助、詢問課程相關問題，或與其他學員交流。

## 複製或 Fork 此 repo

首先，請複製或 fork 此 GitHub Repository。這樣便會建立一份屬於你的課程教材副本，讓你可以執行、測試及修改程式碼!

你可以按以下連結 <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork 此 repo</a>

現在，你應該可以在以下連結找到屬於自己的課程 fork 版本：

![Fork 後的 Repo](../../../translated_images/zh-HK/forked-repo.33f27ca1901baa6a.webp)

### 淺層複製 (工作坊建議使用 / Codespaces)

  >完整的 repository 可能相當大 (~3 GB) 下載完整歷史記錄和所有檔案時便會如此。如果你只參加工作坊，或只需要幾個課堂資料夾，淺層複製 (或稀疏複製) 所需下載內容會少得多。

#### 快速淺層複製 — 最少歷史記錄，包含所有檔案

將以下指令中的 `<your-username>` 替換為你的 fork URL (如有需要，也可以使用 upstream URL).

只複製最新的提交記錄 (下載量較小):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

複製指定分支：

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### 部分 (稀疏) 複製 — 最少 blob，只包含選取的資料夾

此方法會使用 partial clone 和 sparse-checkout (需要 Git 2.25 或以上版本，並建議使用支援 partial clone 的較新 Git 版本):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

進入 repo 資料夾：

```bash
cd ai-agents-for-beginners
```

然後指定你需要的資料夾 (以下範例顯示兩個資料夾):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

複製並確認檔案後，如果你只需要檔案並想騰出空間 (沒有 git 歷史記錄)，請刪除 repository 中繼資料 (💀無法復原 — 你將無法再使用任何 Git 功能):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### 使用 GitHub Codespaces (建議使用，避免在本機下載大型檔案)

- 透過此 repo 的 [GitHub UI](https://github.com/codespaces).  

- 在新建立的 codespace 終端機中，執行以上其中一個淺層/稀疏複製指令，將你需要的課堂資料夾載入 Codespace 工作區。
- 可選：在 Codespaces 內複製後，移除 .git 以騰出額外空間 (請參閱以上移除指令).
- 注意：如果你想直接在 Codespaces 中開啟 repo (而不額外複製一份)，請注意 Codespaces 會建立 devcontainer 環境，因此仍可能配置超出你所需的資源。

#### 提示

- 如果你想修改並提交變更，請務必將複製 URL 替換為你的 fork。/提交。
- 如果之後需要更多歷史記錄或檔案，可以擷取這些內容，或調整 sparse-checkout 以包含其他資料夾。

## 執行程式碼

本課程提供一系列 Jupyter Notebooks，讓你透過實作建立 AI Agents。

Foundry notebooks 使用 **Microsoft Agent Framework (MAF)**. `FoundryChatClient` 向你的 Foundry 專案中的 **Responses API**. Agent 及其 Python 工具會在 kernel 中執行；呼叫 `as_agent()` 不會發布託管式 agent。

以下指示適用於 `*-python-agent-framework.ipynb` notebooks。其他 Python 範例，包括獨立的 Azure OpenAI 和本機模型 notebooks，均有各自的先決條件。

## 要求

- Python 3.12 或以上版本
  - <strong>注意</strong>: 如果尚未安裝 Python3.12，請先安裝。然後使用 python3.12 建立 venv，確保從 requirements.txt 檔案安裝正確版本。
  
    >範例

    建立 Python venv 目錄：

    ```bash
    python -m venv venv
    ```

    然後啟用以下 venv 環境：

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 或以上版本：如要執行使用 .NET 的程式碼範例，請確保已安裝 [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本。然後檢查已安裝的 .NET SDK 版本：

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — 驗證時必須使用。請從 [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure 訂用帳戶** — 用於存取 Microsoft Foundry 和 Microsoft Foundry Agent Service。
- **Microsoft Foundry 專案** — 已部署模型的專案 (例如 `gpt-5-mini`)。請參閱下方的 [步驟 1](#step-1-create-a-microsoft-foundry-project) 。

我們已在此 repository 根目錄加入一個 `requirements.txt` 檔案，內含執行程式碼範例所需的所有 Python 套件。

你可以在 repository 根目錄的終端機中執行以下指令來安裝：

```bash
pip install -r requirements.txt
```

我們建議建立 Python 虛擬環境，以避免衝突和問題。

## 設定 VSCode

請確保在 VSCode 中使用正確版本的 Python。

![圖片](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## 設定 Microsoft Foundry 和 Microsoft Foundry Agent Service

### 步驟 1：建立 Microsoft Foundry 專案

你需要一個 Microsoft Foundry <strong>專案</strong> 並在其中部署模型，才能執行 notebooks。如果你已取得其中一個專案的存取權，請跳至步驟 2。否則，請在目前的 Microsoft Foundry 體驗中建立專案；無需 hub。

1. 前往 [ai.azure.com](https://ai.azure.com) 並使用你的 Azure 帳戶登入。
2. 選取 <strong>建立專案</strong> 並按照提示建立專案。
3. 在專案中，前往 <strong>建置</strong> → <strong>模型</strong>, 選取支援的模型並部署。

### 步驟 2：取得專案端點和模型部署名稱

在 Microsoft Foundry 入口網站中開啟你的專案：

- <strong>專案端點</strong> — 前往 <strong>概觀</strong> 頁面並複製端點 URL。

![專案連接字串](../../../translated_images/zh-HK/project-endpoint.8cf04c9975bbfbf1.webp)

- <strong>模型部署名稱</strong> — 前往 <strong>建置</strong> → <strong>模型</strong>, 選取已部署的模型，並記下其部署名稱。

### 步驟 3：使用以下方式登入 Azure `az login`

在終端機中執行 `az login` 指令 **在執行 Jupyter kernel 的電腦或 Codespace 上**. 選取包含步驟 1 所建立專案的訂用帳戶。

#### 個人 Microsoft 帳戶

個人 Microsoft 帳戶 (例如 `@hotmail.com` 或 `@outlook.com`) 可使用 Azure 免費或隨用隨付訂用帳戶執行這些 notebooks。你 <strong>不</strong> 需要工作或學校帳戶，也不需要建立新的 tenant。你的訂用帳戶已與 Microsoft Entra tenant（通常稱為 **Default Directory**. ）建立關聯。你仍需要可用的模型部署和配額；呼叫模型可能會產生費用。

在 Azure 入口網站中，切換至包含你訂用帳戶的目錄，並複製 **Microsoft Entra ID → 概觀 → Tenant ID**. 如果 CLI 已選取正確的訂用帳戶， `az account show --query tenantId -o tsv` 會傳回相同的 ID。請替換以下預留位置 (包括尖括號):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **為甚麼 `az login`?** 這些 notebooks 使用 `AzureCliCredential` 因此會使用你選取的 CLI 身分，而不是編輯器中快取的其他帳戶。無需模型 API 金鑰。一般情況下，你 <strong>不</strong> 需要傳入 `--scope`：SDK 會向服務要求 token。如果 CLI 明確要求你重新登入 Foundry audience，請使用 `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`。請保留 `https://` 前綴。

#### 授予學員專案存取權

要使用現有部署執行這些 notebooks，請使用 **Foundry User** (此角色先前稱為 **Azure AI User**) 並授予至 **Foundry 專案**, 或由其父資源繼承的同等資料平面權限。此角色支援專案推論和建立 agents。單純獲授 Azure 資源的檢視或管理權限，並不會自動取得資料平面存取權。在步驟 1 建立專案和部署模型屬於獨立的管理工作。

在專案的 **存取控制 (IAM)**, 中，先檢查學員的存取權，再新增角色。如有需要，請向有權在該範圍指派角色的人員提出要求 (例如具有 **Owner** 權限的人員) 來執行以下指令。請使用學員在專案 tenant 中的 **使用者物件 ID**, 而非其電郵地址、tenant ID 或訂用帳戶 ID。學員登入後可以使用 `az ad signed-in-user show --query id -o tsv`取得此 ID。請從入口網站屬性中複製專案的完整 Azure **資源 ID** (其結尾為 `/accounts/<account>/projects/<project>`) ；請注意，這 <strong>不是</strong> HTTPS 端點。

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

這是 [Microsoft Learn：Foundry 的角色型存取控制](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)所建議的穩定角色 ID。新指派可能需要幾分鐘才會生效。

### 步驟 4：建立你的 `.env` 檔案

複製範例檔案：

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

開啟 `.env` 並填入以下兩個值：

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| 變數 | 查找位置 |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry 入口網站 → 你的專案 → <strong>概觀</strong> 頁面 |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry 入口網站 → <strong>建置</strong> → <strong>模型</strong> → 已部署模型的部署名稱 |
| `AZURE_TENANT_ID` (可選) | 設為步驟 3 中的 tenant ID，將 token 要求固定至專案的目錄。留空則使用目前啟用的 CLI 目錄。 |

大部分課堂的設定到此為止! notebooks 會透過你的 `az login` 工作階段自動驗證。

### 步驟 5：安裝 Python 相依項目

```bash
pip install -r requirements.txt
```

請在先前建立的虛擬環境中執行此操作，然後選取該環境作為 notebook 的 Jupyter kernel。

### 確認設定

- [ ] 在 kernel 的環境中執行 `az account show` 。檢查 `tenantId` 和訂用帳戶 `id` 是否與 Azure 入口網站中 Foundry 專案所顯示的目錄和訂用帳戶相符。
- [ ] 執行 `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`。出現時間戳記表示 Entra 已發出 Foundry token；此查詢不會列印 token 本身。這 <strong>不會</strong> 測試專案權限。
- [ ] 開啟該訂用帳戶中的 Foundry 資源和專案。比較其 **概觀 → 專案端點** 與你的 `AZURE_AI_PROJECT_ENDPOINT` 中的設定 `.env`，包括帳戶主機名稱和 `/api/projects/<project-name>`。請在同一個專案中檢查部署名稱。URL 本身無法識別訂用帳戶或 tenant。
- [ ] 完成 `az login`, `az account set` 或 `.env` 修改後，請重新啟動 Jupyter kernel，然後從第一個儲存格開始執行 notebook。預先檢查會驗證設定和 token 取得；首次執行 agent 則會檢查服務存取權。尋求協助時，請勿分享 token 或未遮蓋個人資料的帳戶輸出。

## 可選設定：Foundry IQ (Azure AI Search；課堂 5 和 16)

課堂 5 和 16 預設會使用 <strong>記憶體內知識庫</strong> 。課堂 5 不會連接 Search 服務。只有在 <strong>兩者</strong> `AZURE_SEARCH_SERVICE_ENDPOINT` 和 `AZURE_SEARCH_API_KEY` 均已設定時，課堂 16 才會改用現有索引。它只會查詢索引，因此請使用 <strong>查詢金鑰</strong>, 而非管理員金鑰。請參閱 [課堂 16 的先決條件](../16-deploying-scalable-agents/README.md#prerequisites) 了解索引欄位。

以下 RBAC 步驟適用於獨立的索引建立指南和你自己的程式碼。課堂 notebooks 不需要這些步驟；這些步驟不會在課堂 16 中啟用無金鑰 Search。

1. <strong>啟用角色型存取</strong> 於你的 Search 服務：

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. <strong>指派所需角色給自己</strong> (以建立/及載入索引和查詢):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. <strong>將端點</strong> 加入你的 `.env` 檔案：

| 變數 | 查找位置 |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure 入口網站 → 你的 **Azure AI Search** 資源 → <strong>概觀</strong> → URL |
| `AZURE_SEARCH_API_KEY` | 如要選用課堂 16 整合：Azure 入口網站 → 你的 Search 服務 → <strong>設定</strong> → <strong>金鑰</strong> → <strong>管理查詢金鑰</strong> |

> **為何使用無金鑰驗證?** 管理員金鑰會授予 Search 服務完整寫入權限，而且可能透過 `.env` 檔案外洩。使用 RBAC 時，改為使用你的 `az login` 身分 — 這與課程 notebooks 使用的無金鑰 Entra ID 模式相同 (透過 `AzureCliCredential` / `DefaultAzureCredential`)。請參閱 [使用角色連線至 Azure AI Search](https://learn.microsoft.com/azure/search/search-security-rbac).

請參閱 [Azure AI Search 設定指南](./AzureSearch.md) 以查看完整的 Python 和 .NET 索引建立範例。

## 直接呼叫 Azure OpenAI 的 Notebooks 額外設定

第 2 課中的 Azure OpenAI 版本，以及第 6 課中的系統訊息筆記本會直接呼叫 **Azure OpenAI** ，而非透過 Foundry 專案。只為會用到以下變數的範例設定這些變數；使用 `*-python-agent-framework.ipynb`.

| 變數 | 查找位置 |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure 入口網站 → 你的 **Azure OpenAI** 資源 → <strong>金鑰與端點</strong> 端點 (例如 `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | 已部署模型的名稱 (例如 `gpt-5-mini`) 支援 Responses API |
| `AZURE_OPENAI_API_KEY` | 選用 — 僅在使用以金鑰為基礎的驗證，而非 `az login` / Entra ID |

> Responses API 使用穩定的 `/openai/v1/` 端點，因此不需要 `api-version` 。使用 `az login` 以採用無金鑰的 Entra ID 驗證。

## 替代供應商：MiniMax (OpenAI 相容)

[MiniMax](https://platform.minimaxi.com/) 提供大型上下文模型 (最高 204K 個 token) 透過 OpenAI 相容 API。由於 Microsoft Agent Framework 的 `OpenAIChatClient` 可與任何 OpenAI 相容端點搭配使用，因此你可以將 MiniMax 作為使用 `OpenAIChatClient`.

將以下變數加入你的 `.env` 檔案：

| 變數 | 查找位置 |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax 平台](https://platform.minimaxi.com/) → API 金鑰 |
| `MINIMAX_BASE_URL` | 使用 `https://api.minimax.io/v1` (預設值) |
| `MINIMAX_MODEL_ID` | 要使用的模型名稱 (例如， `MiniMax-M3`) |

<strong>範例模型</strong>: `MiniMax-M3` (建議), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (回應速度更快)。模型名稱和供應情況可能會隨時間改變，而能否使用特定模型亦可能取決於你的帳戶。

使用 `OpenAIChatClient` (例如，第 14 課的酒店預訂工作流程) 會在設定 `MINIMAX_API_KEY` 時自動偵測並使用你的 MiniMax 設定。

## 替代供應商：Novita AI (OpenAI 相容)

[Novita AI](https://novita.ai/llm-api) 為開源及前沿 LLM 提供 OpenAI 相容 API (DeepSeek、Llama、Qwen 等)。由於 Microsoft Agent Framework 的 `OpenAIChatClient` 可與任何 OpenAI 相容端點搭配使用，因此你可以將 Novita AI 作為 Azure OpenAI 或 OpenAI 的即用替代方案。

將以下變數加入你的 `.env` 檔案：

| 變數 | 查找位置 |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI 控制面板](https://novita.ai/settings/key-management) → API 金鑰 |
| `NOVITA_BASE_URL` | 使用 `https://api.novita.ai/openai/v1` (預設值) |
| `NOVITA_MODEL_ID` | 要使用的模型名稱 (例如， `moonshotai/kimi-k3`) |

<strong>範例模型</strong>: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`。Novita AI 亦託管許多其他開源模型系列 (Llama、Qwen、GLM 等) — 請查看 [Novita AI 模型庫](https://novita.ai/llm-api) 以查閱目前可用模型及其模型 ID 清單。

目前的範例不會自動使用 `NOVITA_*` 變數。若要使用 Novita AI，請在建構 `OpenAIChatClient` 時，於你執行的範例中明確傳入這些值。

## 替代供應商：Foundry Local (在裝置上執行模型)

[Foundry Local](https://foundrylocal.ai) 是一款輕量級執行環境，可下載、管理及提供語言模型 <strong>完全在你自己的電腦上</strong> 透過 OpenAI 相容 API 執行 — 無需雲端。

由於 Microsoft Agent Framework 的 `OpenAIChatClient` 可與任何 OpenAI 相容端點搭配使用，因此 Foundry Local 是 Azure OpenAI 的即用本機替代方案。

**1. 安裝 Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. 下載並執行模型** (這也會啟動本機服務):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. 安裝 Python SDK** 用來載入模型並啟動本機端點：

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. 將 Microsoft Agent Framework 指向你的本機模型:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **注意:** Foundry Local 提供 OpenAI 相容的 **Chat Completions** 端點。請用於本機開發及離線情境。如需完整的 **Responses API** 功能集 (具狀態的對話等)，請使用 Azure OpenAI 或 Microsoft Foundry 專案。

## 第 8 課的額外設定 (Bing Grounding 工作流程)

第 8 課中的條件式工作流程範例使用 **Grounding with Bing Search**. 這需要連接至 Foundry 專案的獨立付費 Bing 資源，以及支援該工具的模型部署。請專案管理員配置並連接資源；一般筆記本使用者只需獲准使用現有的專案連線。請參閱 [使用 Bing Search 工具建立 Grounding 代理程式](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) 以查閱最新的設定步驟。

如果你打算執行此範例，請在 `.env` 中設定此變數：

| 變數 | 查找位置 |
|----------|-----------------|
| `BING_CONNECTION_ID` | 在 Foundry 專案中，開啟 <strong>連線</strong>, 選取 Bing Search 連線，並複製其完整的專案連線 ID。請參閱 [Bing Search 設定指南](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## 疑難排解

### 「對租用戶驗證失敗」或 AADSTS 錯誤

檢查專案的目錄，然後執行 `az login --tenant "<tenant-id>"` 並重新選取其訂用帳戶。如果你設定了 `AZURE_TENANT_ID`，該值必須相符。完成任何互動式 MFA 或同意提示。如果錯誤仍然存在，請使用特定的 AADSTS 代碼進行診斷；建立新目錄不會授予對現有專案的存取權。

### 401 或 403 PermissionDenied

HTTP 狀態碼 **401** 通常表示服務未接受權杖：請在 [驗證你的設定](#verify-your-setup)。成功取得權杖後若出現 **403** ，通常表示已登入的主體在該專案上缺少 **Foundry User** 角色。重試前，請檢查生效中的角色指派、範圍及傳播時間。直接呼叫 Azure OpenAI 模型成功，並不能證明你有權存取 Foundry Agent Service。

### 終端機可正常運作，但筆記本不行

在 VS Code 中，使用 <strong>選取核心</strong> 來選擇已安裝 `requirements.txt`的 Python 環境。如有疑問，請在筆記本中檢查 `import sys; print(sys.executable)` 。本機終端機、遠端核心和 Codespace 各自可能有不同的 CLI 工作階段。請在核心執行的位置登入，檢查是否有過時的 shell 變數覆寫了 `.env`，重新啟動核心，並從第一個儲存格重新執行。VS Code Azure 帳戶可能與 `az account show`不同；這些筆記本刻意使用後者。

如果另一個範例使用 `DefaultAzureCredential`, [其認證鏈](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) 可能會在 CLI 之前選取由環境設定的服務主體、受控識別或快取的 VS Code 身分識別。請檢查哪個身分識別具備專案角色。若要進行本機 CLI 練習，請使用 `AzureCliCredential` ，而非將權限指派給非預期的身分識別。

### Windows 上的登入視窗失敗或無法遠端開啟

若遇到 Windows Web Account Manager (WAM) 錯誤，請嘗試使用瀏覽器登入：執行 `az config set core.enable_broker_on_windows=false`，然後執行 `az login --tenant "<tenant-id>"`。將選項設回 `true` 以還原 WAM。若使用 Codespaces、SSH 或其他沒有瀏覽器的環境，請在 `az login --tenant "<tenant-id>" --use-device-code` <strong>遠端終端機中</strong> 執行並按照指示操作。請參閱 [Azure CLI 互動式登入](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS 上的 SSL 憑證驗證錯誤

如果你使用 macOS 並遇到類似以下的錯誤：

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

這是 macOS 上 Python 的已知問題：系統 SSL 憑證不會自動設為信任。請依序嘗試以下解決方法：

**選項 1：執行 Python 的 Install Certificates 指令碼 (建議)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**選項 2：安裝並使用 `truststore`**

```bash
pip install truststore
```

然後在進行任何網絡呼叫前，將以下內容加到筆記本或指令碼的開頭：

```python
import truststore
truststore.inject_into_ssl()
```

## 遇到問題？

如果執行此設定時遇到任何問題，歡迎加入我們的 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> 或 <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">建立問題回報</a>.

## 下一課

你現在已準備好執行本課程的程式碼。祝你進一步探索 AI 代理的世界，學習愉快! 

[AI 代理簡介及代理使用案例](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->