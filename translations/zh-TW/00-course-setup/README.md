# 課程設定

## 簡介

本課程將介紹如何執行課程中的程式碼範例。

## 加入其他學員並取得協助

在開始複製你的 repo 之前，請加入 [AI Agents For Beginners Discord 頻道](https://aka.ms/ai-agents/discord) 以取得設定方面的協助、詢問課程相關問題，或與其他學員交流。

## 複製或建立此 Repo 的分支

首先，請複製或建立 GitHub Repository 的分支。這樣你就會有一份自己的課程教材，可用來執行、測試及調整程式碼!

你可以點選連結 <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">建立 repo 的分支</a>

現在你應該已經有自己的課程分支版本，網址如下：

![已建立分支的 Repo](../../../translated_images/zh-TW/forked-repo.33f27ca1901baa6a.webp)

### 淺層複製 (建議用於工作坊 / Codespaces)

  >完整的 repository 可能很大 (~3 GB) 如果下載完整歷史記錄和所有檔案，就會佔用這麼多空間。如果你只參加工作坊，或只需要幾個課程資料夾，淺層複製 (或稀疏複製) 所需的下載量會少得多。

#### 快速淺層複製 — 最少歷史記錄、包含所有檔案

將下列指令中的 `<your-username>` 替換為你的分支 URL (或是你偏好的上游 URL).

若要只複製最新的提交歷史記錄 (下載量小):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

若要複製特定分支：

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### 部分 (稀疏) 複製 — 最少 blob，且只包含選取的資料夾

這會使用部分複製和 sparse-checkout (需要 Git 2.25+，建議使用支援部分複製的新版 Git):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

進入 repo 資料夾：

```bash
cd ai-agents-for-beginners
```

接著指定你想要的資料夾 (以下範例展示兩個資料夾):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

複製並確認檔案後，如果你只需要檔案並想釋出空間 (不需要 git 歷史記錄)，請刪除 repository 中繼資料 (💀無法復原 — 你將失去所有 Git 功能):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### 使用 GitHub Codespaces (建議採用，以避免在本機下載大型檔案)

- 透過 [GitHub UI](https://github.com/codespaces).  

- 在新建立的 Codespace 終端機中，執行上述其中一個淺層/或稀疏複製指令，將你需要的課程資料夾帶入 Codespace 工作區。
- 選擇性步驟：在 Codespaces 內複製後，移除 .git 以釋出額外空間 (請參閱上方的移除指令).
- 注意：如果你偏好直接在 Codespaces 中開啟 repo (而不另外複製)，請注意 Codespaces 會建置 devcontainer 環境，可能仍會配置超出需求的資源。

#### 提示

- 如果你想編輯並提交變更，請務必將複製 URL 替換為你的分支。/提交變更。
- 如果之後需要更多歷史記錄或檔案，可以擷取這些內容，或調整 sparse-checkout 以納入其他資料夾。

## 執行程式碼

本課程提供一系列 Jupyter Notebooks，讓你透過實作來累積建置 AI Agent 的經驗。

Foundry notebooks 使用 **Microsoft Agent Framework (MAF)**. `FoundryChatClient` 向 Foundry 專案中的 **Responses API 傳送要求**. 代理程式及其 Python 工具會在 kernel 中執行；呼叫 `as_agent()` 不會發佈代管的代理程式。

以下指示適用於 `*-python-agent-framework.ipynb` notebooks。其他 Python 範例，包括獨立的 Azure OpenAI 和本機模型 notebooks，皆有各自的先決條件。

## 需求

- Python 3.12+
  - <strong>注意</strong>: 如果尚未安裝 Python3.12，請先安裝。接著使用 python3.12 建立 venv，以確保從 requirements.txt 安裝正確的版本。
  
    >範例

    建立 Python venv 目錄：

    ```bash
    python -m venv venv
    ```

    接著啟用以下環境的 venv：

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+：若要執行使用 .NET 的程式碼範例，請務必安裝 [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本。接著檢查已安裝的 .NET SDK 版本：

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — 驗證時需要使用。請從以下位置安裝： [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure 訂用帳戶** — 用於存取 Microsoft Foundry 和 Microsoft Foundry Agent Service。
- **Microsoft Foundry 專案** — 已部署模型的專案 (例如， `gpt-5-mini`)。請參閱下方的 [步驟 1](#step-1-create-a-microsoft-foundry-project) 。

我們在此 repo 的根目錄中附上了 `requirements.txt` 檔案，其中包含執行程式碼範例所需的所有 Python 套件。

你可以在 repo 根目錄的終端機中執行下列指令來安裝這些套件：

```bash
pip install -r requirements.txt
```

我們建議建立 Python 虛擬環境，以避免衝突和問題。

## 設定 VSCode

請確認你在 VSCode 中使用正確版本的 Python。

![圖片](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## 設定 Microsoft Foundry 和 Microsoft Foundry Agent Service

### 步驟 1：建立 Microsoft Foundry 專案

你需要有一個 Microsoft Foundry <strong>專案</strong> 並部署模型，才能執行 notebooks。如果你已經有權存取專案，請跳至步驟 2。否則，請在目前的 Microsoft Foundry 體驗中建立專案；不需要 hub。

1. 前往 [ai.azure.com](https://ai.azure.com) 並使用 Azure 帳戶登入。
2. 選取 <strong>建立專案</strong> 並依照提示建立專案。
3. 在專案中，前往 <strong>建置</strong> → <strong>模型</strong>, 選取支援的模型並加以部署。

### 步驟 2：取得專案端點和模型部署名稱

在 Microsoft Foundry 入口網站中開啟你的專案：

- <strong>專案端點</strong> — 前往 <strong>概觀</strong> 頁面並複製端點 URL。

![專案連接字串](../../../translated_images/zh-TW/project-endpoint.8cf04c9975bbfbf1.webp)

- <strong>模型部署名稱</strong> — 前往 <strong>建置</strong> → <strong>模型</strong>, 選取已部署的模型並記下其部署名稱。

### 步驟 3：使用以下項目登入 Azure： `az login`

在終端機中執行 `az login` 在終端機中 **於執行 Jupyter kernel 的電腦或 Codespace 上**. 選擇包含步驟 1 中專案的訂用帳戶。

#### 個人 Microsoft 帳戶

個人 Microsoft 帳戶 (例如 `@hotmail.com` 或 `@outlook.com`) 搭配 Azure 免費或隨用隨付訂用帳戶，可以使用這些 notebooks。你 <strong>不</strong> 需要公司或學校帳戶，也不需要建立新的租用戶。你的訂用帳戶已與 Microsoft Entra 租用戶建立關聯，通常稱為 <strong>預設目錄</strong>. 你仍需要可用的模型部署和配額；模型呼叫可能會產生費用。

在 Azure 入口網站中，切換至包含訂用帳戶的目錄，並複製 **Microsoft Entra ID → 概觀 → 租用戶 ID**. 如果 CLI 已選取正確的訂用帳戶， `az account show --query tenantId -o tsv` 會傳回相同的 ID。請替換下方的預留位置 (包括尖括號):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **為什麼 `az login`?** 這些 notebooks 使用 `AzureCliCredential` 因此會使用你選擇的 CLI 身分，而不是編輯器中快取的其他帳戶。不需要模型 API 金鑰。通常你不 <strong>需要</strong> 傳入 `--scope`：SDK 會向服務要求權杖。如果 CLI 明確要求你為 Foundry 受眾重新登入，請使用 `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`。請保留 `https://` 前綴。

#### 授予學員專案存取權

若要透過現有部署執行這些 notebooks，請使用 **Foundry 使用者** (先前稱為 **Azure AI 使用者**) 角色，並指派於 **Foundry 專案**, 或從其父資源繼承的等效資料平面權限。此角色支援專案推論和代理程式建置。僅有檢視或管理 Azure 資源的權限，並不會自動授予資料平面存取權。在步驟 1 建立專案和部署模型是另外的管理工作。

在專案的 **存取控制 (IAM)**, 中，先檢查學員的存取權，再新增角色。如有需要，請找有權在該範圍指派角色的人員 (例如，具備 <strong>擁有者</strong> 角色的人員) 來執行下列指令。請使用學員的 **專案租用戶中的使用者物件 ID**, 而非其電子郵件、租用戶 ID 或訂用帳戶 ID。學員登入後可使用以下方式取得此 ID `az ad signed-in-user show --query id -o tsv`。請從入口網站屬性複製專案完整的 Azure **資源 ID** (結尾為 `/accounts/<account>/projects/<project>`) ，它 <strong>不是</strong> HTTPS 端點。

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

這是以下文件建議使用的穩定角色 ID： [Microsoft Learn：Foundry 的角色型存取控制](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)。新指派的權限可能需要幾分鐘才會生效。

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

| 變數 | 查詢位置 |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry 入口網站 → 你的專案 → <strong>概觀</strong> 頁面 |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry 入口網站 → <strong>建置</strong> → <strong>模型</strong> → 已部署模型的部署名稱 |
| `AZURE_TENANT_ID` (選用) | 設為步驟 3 中的租用戶 ID，將權杖要求固定至專案的目錄。若要使用目前啟用的 CLI 目錄，請留空。 |

大多數課程到這裡就完成了! notebooks 會透過你的 `az login` 工作階段自動驗證。

### 步驟 5：安裝 Python 相依套件

```bash
pip install -r requirements.txt
```

請在先前建立的虛擬環境中執行此指令，然後將該環境選為 notebook 的 Jupyter kernel。

### 確認你的設定

- [ ] 執行 `az account show` 並在 kernel 的環境中檢查。確認 `tenantId` 以及訂用帳戶 `id` 與 Azure 入口網站中 Foundry 專案所顯示的目錄和訂用帳戶相符。
- [ ] 執行 `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`。如果有時間戳記，表示 Entra 已核發 Foundry 權杖；此查詢不會輸出權杖本身。這 <strong>不會</strong> 測試專案權限。
- [ ] 開啟該訂用帳戶中的 Foundry 資源和專案。比較其 **概觀 → 專案端點** 與你在 `AZURE_AI_PROJECT_ENDPOINT` 中的 `.env`，包括帳戶主機名稱和 `/api/projects/<project-name>`。在同一個專案中確認部署名稱。僅憑 URL 無法辨識訂用帳戶或租用戶。
- [ ] 在 `az login`, `az account set` 或 `.env` 編輯後，請重新啟動 Jupyter kernel，然後從第一個儲存格開始執行 notebook。預先檢查會確認設定和權杖取得狀況；第一次執行代理程式則會檢查服務存取權。尋求協助時，請勿分享權杖或未遮蔽帳戶資訊的輸出。

## 選擇性設定：Foundry IQ (Azure AI Search；第 5 和第 16 課)

第 5 和第 16 課預設使用 <strong>記憶體內知識庫</strong> 。第 5 課不會連線至 Search 服務。只有在 <strong>兩者</strong> `AZURE_SEARCH_SERVICE_ENDPOINT` 和 `AZURE_SEARCH_API_KEY` 都已設定時，第 16 課才會改用現有索引。它只會查詢索引，因此請使用 <strong>查詢金鑰</strong>, 而非管理員金鑰。請參閱 [第 16 課先決條件](../16-deploying-scalable-agents/README.md#prerequisites) 以了解索引欄位。

以下 RBAC 步驟適用於獨立的索引建立指南和你自己的程式碼。若要執行課程 notebooks，請略過這些步驟；這些步驟不會在第 16 課啟用無金鑰 Search。

1. <strong>啟用角色型存取</strong> 以存取 Search 服務：

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. <strong>為自己指派必要角色</strong> (建立/載入索引並進行查詢):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. <strong>將端點</strong> 新增至你的 `.env` 檔案：

| 變數 | 查詢位置 |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure 入口網站 → 你的 **Azure AI Search** 資源 → <strong>概觀</strong> → URL |
| `AZURE_SEARCH_API_KEY` | 第 16 課選用整合：Azure 入口網站 → 你的 Search 服務 → <strong>設定</strong> → <strong>金鑰</strong> → <strong>管理查詢金鑰</strong> |

> **為何使用無金鑰驗證?** 管理員金鑰具有 Search 服務的完整寫入權限，而且可能會透過 `.env` 檔案外洩。使用 RBAC 時，改用你的 `az login` 身分 — 與課程 notebooks 使用的 Entra ID 無金鑰模式相同 (透過 `AzureCliCredential` / `DefaultAzureCredential`)。請參閱 [使用角色連線至 Azure AI Search](https://learn.microsoft.com/azure/search/search-security-rbac).

請參閱 [Azure AI Search 設定指南](./AzureSearch.md) 以取得完整的 Python 和 .NET 索引建立範例。

## 直接呼叫 Azure OpenAI 的 Notebooks 額外設定

第 2 課的 Azure OpenAI 版本和第 6 課的系統訊息筆記本會直接呼叫 **Azure OpenAI** ，而不是透過 Foundry 專案。僅需為使用下列變數的範例設定這些變數；以下項目不需要這些變數： `*-python-agent-framework.ipynb`.

| 變數 | 取得位置 |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure 入口網站 → 您的 **Azure OpenAI** 資源 → <strong>金鑰與端點</strong> → 端點 (例如 `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | 已部署模型的名稱 (例如 `gpt-5-mini`) ，該模型須支援 Responses API |
| `AZURE_OPENAI_API_KEY` | 選用——僅在使用金鑰型驗證而非 `az login` / Entra ID 時需要 |

> Responses API 使用穩定的 `/openai/v1/` 端點，因此不需要 `api-version` 。請使用 `az login` 登入，以使用無金鑰的 Entra ID 驗證。

## 替代供應商：MiniMax (相容 OpenAI)

[MiniMax](https://platform.minimaxi.com/) 透過相容 OpenAI 的 API 提供長上下文模型 (最多 204K 個 token) 。由於 Microsoft Agent Framework 的 `OpenAIChatClient` 可搭配任何相容 OpenAI 的端點使用，因此在使用以下項目的課程中，您可以直接以 MiniMax 作為替代方案： `OpenAIChatClient`.

將這些變數新增至您的 `.env` 檔案：

| 變數 | 取得位置 |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | 使用 `https://api.minimax.io/v1` (預設值) |
| `MINIMAX_MODEL_ID` | 要使用的模型名稱 (例如， `MiniMax-M3`) |

<strong>模型範例</strong>: `MiniMax-M3` (建議), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (回應較快)。模型名稱及可用性可能隨時間變更，特定模型的存取權限也可能取決於您的帳戶。

使用 `OpenAIChatClient` (例如第 14 課的飯店預訂工作流程) 的程式碼範例，會在設定 `MINIMAX_API_KEY` 後自動偵測並使用您的 MiniMax 設定。

## 替代供應商：Novita AI (相容 OpenAI)

[Novita AI](https://novita.ai/llm-api) 為開放原始碼及前沿 LLM 提供相容 OpenAI 的 API (DeepSeek、Llama、Qwen 等)。由於 Microsoft Agent Framework 的 `OpenAIChatClient` 可搭配任何相容 OpenAI 的端點使用，因此您可以直接以 Novita AI 作為 Azure OpenAI 或 OpenAI 的替代方案。

將這些變數新增至您的 `.env` 檔案：

| 變數 | 取得位置 |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | 使用 `https://api.novita.ai/openai/v1` (預設值) |
| `NOVITA_MODEL_ID` | 要使用的模型名稱 (例如， `moonshotai/kimi-k3`) |

<strong>模型範例</strong>: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`。Novita AI 也提供許多其他開放原始碼模型系列 (Llama、Qwen、GLM 等) ——請查看 [Novita AI 模型庫](https://novita.ai/llm-api) ，以取得目前可用模型及其模型 ID 的清單。

目前的範例不會自動讀取 `NOVITA_*` 變數。若要使用 Novita AI，請在您執行的範例中建構 `OpenAIChatClient` 時明確傳入這些值。

## 替代供應商：Foundry Local (在裝置上執行模型)

[Foundry Local](https://foundrylocal.ai) 是一個輕量級執行環境，可透過相容 OpenAI 的 API <strong>完全在您自己的電腦上</strong> 下載、管理及提供語言模型服務，無須使用雲端。

由於 Microsoft Agent Framework 的 `OpenAIChatClient` 可搭配任何相容 OpenAI 的端點使用，Foundry Local 因此可在本機直接取代 Azure OpenAI。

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

**3. 安裝 Python SDK** ，用來載入模型並啟動本機端點：

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. 將 Microsoft Agent Framework 指向您的本機模型:**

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

> **注意:** Foundry Local 提供相容 OpenAI 的 **Chat Completions** 端點，可用於本機開發和離線情境。若需要完整的 **Responses API** 功能 (例如具狀態的對話)，請使用 Azure OpenAI 或 Microsoft Foundry 專案。

## 第 8 課的額外設定 (Bing Grounding 工作流程)

第 8 課的條件式工作流程範例使用 **Grounding with Bing Search**. 這需要將獨立的付費 Bing 資源連接至您的 Foundry 專案，以及部署支援該工具的模型。請專案管理員佈建並連接資源；日常使用筆記本的使用者只需要有權使用現有的專案連線。請參閱 [使用 Bing Search 工具為代理程式提供 Grounding](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) ，以取得目前的設定步驟。

如果您打算執行此範例，請在 `.env` 中設定此變數：

| 變數 | 取得位置 |
|----------|-----------------|
| `BING_CONNECTION_ID` | 在您的 Foundry 專案中開啟 <strong>連線</strong>, ，選取 Bing Search 連線，然後複製其完整的專案連線 ID。請參閱 [Bing Search 設定指南](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## 疑難排解

### 「Authentication failed against tenant」或 AADSTS 錯誤

檢查專案的目錄，然後執行 `az login --tenant "<tenant-id>"` 並重新選取其訂用帳戶。如果您設定了 `AZURE_TENANT_ID`，其值必須相符。請完成任何互動式 MFA 或同意提示。如果錯誤持續發生，請使用具體的 AADSTS 錯誤碼進行診斷；建立新目錄不會授予現有專案的存取權。

### 401 或 403 PermissionDenied

出現 **401** 通常表示服務未接受權杖：請依照 [驗證您的設定](#verify-your-setup)檢查登入狀態、租用戶、專案端點和權杖對象。成功取得權杖後出現 **403** ，通常表示登入的主體缺少該專案的 **Foundry User** 角色。重試前請檢查有效的角色指派、範圍和傳播時間。成功直接呼叫 Azure OpenAI 模型並不代表擁有 Foundry Agent Service 的存取權。

### 終端機可用，但筆記本無法運作

在 VS Code 中，使用 <strong>選取核心</strong> 選擇安裝了以下項目的 Python 環境： `requirements.txt`。若不確定，請在筆記本中檢查 `import sys; print(sys.executable)` 。本機終端機、遠端核心和 Codespace 可能各自使用不同的 CLI 工作階段。請在核心執行的位置登入，檢查是否有過時的殼層變數覆寫 `.env`，然後重新啟動核心並從第一個儲存格重新執行。VS Code Azure 帳戶可能與 `az account show`不同；這些筆記本刻意使用後者。

如果其他範例使用 `DefaultAzureCredential`, [其認證鏈](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) 可能會在 CLI 之前選用透過環境設定的服務主體、受控識別或快取的 VS Code 身分識別。請檢查哪個身分識別具有專案角色。若要進行以本機 CLI 為基礎的練習，請使用 `AzureCliCredential` ，而非將權限指派給非預期的身分識別。

### 登入視窗在 Windows 上失敗或無法在遠端開啟

如果發生 Windows Web Account Manager (WAM) 錯誤，請嘗試透過瀏覽器登入：先執行 `az config set core.enable_broker_on_windows=false`，然後執行 `az login --tenant "<tenant-id>"`。將選項設回 `true` 即可恢復 WAM。對於 Codespaces、SSH 或其他沒有瀏覽器的環境，請 `az login --tenant "<tenant-id>" --use-device-code` <strong>在遠端終端機中</strong> 執行並依照指示操作。請參閱 [互動式 Azure CLI 登入](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS 上的 SSL 憑證驗證錯誤

如果您使用 macOS 並遇到如下錯誤：

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

這是 macOS 上 Python 的已知問題，系統 SSL 憑證不會自動受到信任。請依序嘗試下列解決方案：

**選項 1：執行 Python 的 Install Certificates 指令碼 (建議)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**選項 2：安裝並使用 `truststore`**

```bash
pip install truststore
```

接著在進行任何網路呼叫之前，將下列內容新增至筆記本或指令碼的頂端：

```python
import truststore
truststore.inject_into_ssl()
```

## 遇到困難了嗎？

如果執行此設定時遇到任何問題，歡迎加入我們的 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> 或 <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">建立 issue</a>.

## 下一課

您現在已準備好執行本課程的程式碼。祝您愉快探索 AI 代理程式的世界! 

[AI 代理程式與代理程式使用案例簡介](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->