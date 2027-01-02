# 課程環境設定

## 簡介

本課程將介紹如何執行課程中的程式碼範例。

## 加入其他學習者並取得協助

在開始複製存放庫之前，請先加入 [AI Agents For Beginners Discord 頻道](https://aka.ms/ai-agents/discord) 以取得環境設定方面的協助、詢問課程相關問題，或與其他學習者交流。

## 複製或分支此存放庫

首先，請複製或分支 GitHub 存放庫。這會建立一份屬於您自己的課程教材版本，讓您能執行、測試並調整程式碼。!

您可以點選連結來 <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">分支此存放庫</a>

現在您應該已經在以下連結中擁有這門課程的分支版本：

![分支存放庫](../../../translated_images/zh-TW/forked-repo.33f27ca1901baa6a.webp)

### 淺層複製 (工作坊建議方式 / Codespaces)

  >完整存放庫可能相當大 (~3 GB) 若下載完整歷史記錄和所有檔案時尤其如此。如果您只參加工作坊，或只需要幾個課程資料夾，淺層複製 (或部分複製) 下載的內容會少得多。

#### 快速淺層複製 — 最少歷史記錄、所有檔案

將 `<your-username>` 以下指令中的內容替換成您的分支 URL (或您偏好的上游 URL).

若只複製最新的提交歷史記錄 (下載量小):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

若要複製特定分支：

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### 部分 (稀疏) 複製 — 最少檔案內容 + 僅選取的資料夾

此方式會使用部分複製與稀疏檢出 (需要 Git 2.25 以上版本，並建議使用支援部分複製的新版 Git):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

進入存放庫資料夾：

```bash
cd ai-agents-for-beginners
```

接著指定您要的資料夾 (以下範例顯示兩個資料夾):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

複製並確認檔案後，如果您只需要檔案並想釋放空間 (不需要 Git 歷史記錄)，請刪除存放庫中繼資料 (💀無法復原 — 您將失去所有 Git 功能):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### 使用 GitHub Codespaces (建議用來避免在本機下載大型檔案)

- 透過以下方式為此存放庫建立新的 Codespace： [GitHub 介面](https://github.com/codespaces).  

- 在新建立的 Codespace 終端機中，執行上述其中一個淺層/或稀疏複製指令，將您需要的課程資料夾複製到 Codespace 工作區。
- 選用：在 Codespaces 中完成複製後，移除 .git 以釋出額外空間 (請參閱上方的移除指令).
- 注意：如果您偏好直接在 Codespaces 中開啟存放庫 (而不另外複製)請注意，Codespaces 會建置 devcontainer 環境，可能仍會配置超出您所需的資源。

#### 提示

- 如果您想編輯內容，請務必將複製 URL 替換為您的分支/並提交變更。
- 如果之後需要更多歷史記錄或檔案，可以擷取這些內容，或調整稀疏檢出以納入其他資料夾。

## 執行程式碼

本課程提供一系列 Jupyter Notebooks，您可以執行這些筆記本，親自體驗建置 AI Agents。

Foundry 筆記本使用 **Microsoft Agent Framework (MAF)**. `FoundryChatClient` 向 Foundry 專案中的 **Responses API 傳送要求**. 代理程式及其 Python 工具會在核心中執行；呼叫 `as_agent()` 不會發佈代管的代理程式。

以下指示適用於 `*-python-agent-framework.ipynb` 筆記本。其他 Python 範例（包括獨立的 Azure OpenAI 和本機模型筆記本）各有其必要條件。

## 需求

- Python 3.12 以上版本
  - <strong>注意</strong>: 如果尚未安裝 Python3.12，請務必安裝。接著使用 python3.12 建立 venv，確保從 requirements.txt 檔案安裝正確版本。
  
    >範例

    建立 Python venv 目錄：

    ```bash
    python -m venv venv
    ```

    接著啟用以下項目的 venv 環境：

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 以上版本：若要使用 .NET 範例程式碼，請務必安裝 [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更新版本。接著檢查已安裝的 .NET SDK 版本：

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — 驗證時需要。請從 [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure 訂用帳戶** — 用於存取 Microsoft Foundry 和 Microsoft Foundry Agent Service。
- **Microsoft Foundry 專案** — 已部署模型的專案 (例如， `gpt-5-mini`)。請參閱下方的 [步驟 1](#step-1-create-a-microsoft-foundry-project) 。

我們已在此存放庫的根目錄中附上 `requirements.txt` 檔案，其中包含執行程式碼範例所需的所有 Python 套件。

您可以在存放庫根目錄的終端機中執行以下指令來安裝：

```bash
pip install -r requirements.txt
```

我們建議建立 Python 虛擬環境，以避免衝突和問題。

## 設定 VSCode

請確認您在 VSCode 中使用正確版本的 Python。

![圖片](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## 設定 Microsoft Foundry 和 Microsoft Foundry Agent Service

### 步驟 1：建立 Microsoft Foundry 專案

您需要一個已部署模型的 Microsoft Foundry <strong>專案</strong> 才能執行筆記本。如果您已經能存取專案，請直接前往步驟 2。否則，請在目前的 Microsoft Foundry 介面中建立專案；不需要 hub。

1. 前往 [ai.azure.com](https://ai.azure.com) 並使用您的 Azure 帳戶登入。
2. 選取 <strong>建立專案</strong> 並依照提示建立專案。
3. 在專案中，前往 <strong>建置</strong> → <strong>模型</strong>, 選取支援的模型並部署。

### 步驟 2：取得專案端點和模型部署名稱

在 Microsoft Foundry 入口網站中開啟您的專案：

- <strong>專案端點</strong> — 前往 <strong>概觀</strong> 頁面並複製端點 URL。

![專案連接字串](../../../translated_images/zh-TW/project-endpoint.8cf04c9975bbfbf1.webp)

- <strong>模型部署名稱</strong> — 前往 <strong>建置</strong> → <strong>模型</strong>, 選取已部署的模型並記下其部署名稱。

### 步驟 3：使用以下方式登入 Azure： `az login`

在終端機中執行 `az login` 指令 **於執行 Jupyter 核心的電腦或 Codespace 上**. 選擇包含步驟 1 專案的訂用帳戶。

#### 個人 Microsoft 帳戶

個人 Microsoft 帳戶 (例如 `@hotmail.com` 或 `@outlook.com`) 具備 Azure 免費或隨用隨付訂用帳戶的帳戶，可以使用這些筆記本。您 <strong>不</strong> 需要公司或學校帳戶，也不需要新的租用戶。您的訂用帳戶已與 Microsoft Entra 租用戶建立關聯，通常稱為 <strong>預設目錄</strong>. 您仍需要可用的模型部署和配額；模型呼叫可能會產生費用。

在 Azure 入口網站中，切換至包含您訂用帳戶的目錄，並複製 **Microsoft Entra ID → 概觀 → 租用戶 ID**. 如果 CLI 已選取正確的訂用帳戶， `az account show --query tenantId -o tsv` 會傳回相同的 ID。請替換下方的預留位置 (包括角括號):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **原因 `az login`?** 這些筆記本使用 `AzureCliCredential` 因此會使用您選擇的 CLI 身分識別，而非編輯器快取的其他帳戶。不需要模型 API 金鑰。一般情況下，您 <strong>不</strong> 會傳入 `--scope`：SDK 會向服務要求權杖。如果 CLI 明確要求您為 Foundry 目標再次登入，請使用 `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`。請保留 `https://` 前綴。

#### 授予學習者專案存取權

若要使用現有部署執行這些筆記本，請使用 **Foundry 使用者** (先前稱為 **Azure AI 使用者**) 角色，指派於 **Foundry 專案**, 或從其父資源繼承的同等資料平面權限。此角色支援專案推論和代理程式建置。僅有檢視或管理 Azure 資源的權限，本身並不會授予資料平面存取權。步驟 1 中建立專案和部署模型是另外的管理工作。

在專案的 **存取控制 (IAM)**, 中，先檢查學習者的存取權，再新增角色。如有需要，請具有該範圍角色指派權限的人員協助 (例如具有 <strong>擁有者</strong> 角色的人員) 執行以下指令。請使用學習者的 **專案租用戶中的使用者物件 ID**, 而非其電子郵件、租用戶 ID 或訂用帳戶 ID。學習者登入後可以使用 `az ad signed-in-user show --query id -o tsv`取得該 ID。複製專案完整的 Azure **資源 ID** (結尾為 `/accounts/<account>/projects/<project>`) 的值，可在入口網站屬性中找到；它 <strong>不是</strong> HTTPS 端點。

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

這是 [Microsoft Learn：Foundry 的角色型存取控制](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)中建議使用的穩定角色 ID。新指派的權限可能需要幾分鐘才會生效。

### 步驟 4：建立您的 `.env` 檔案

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
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry 入口網站 → 您的專案 → <strong>概觀</strong> 頁面 |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry 入口網站 → <strong>建置</strong> → <strong>模型</strong> → 已部署模型的部署名稱 |
| `AZURE_TENANT_ID` (選用) | 設為步驟 3 中的租用戶 ID，將權杖要求固定至專案的目錄。若要使用作用中的 CLI 目錄，請留白。 |

大多數課程到這裡就完成了! 筆記本會透過您的 `az login` 工作階段自動驗證。

### 步驟 5：安裝 Python 相依性

```bash
pip install -r requirements.txt
```

在先前建立的虛擬環境中執行此操作，然後將該環境選為筆記本的 Jupyter 核心。

### 確認您的設定

- [ ] 在核心的環境中執行 `az account show` 。確認 `tenantId` 和訂用帳戶 `id` 與 Azure 入口網站中 Foundry 專案所顯示的目錄和訂用帳戶相符。
- [ ] 執行 `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`。出現時間戳記表示 Entra 已核發 Foundry 權杖；此查詢不會輸出權杖本身。這 <strong>不會</strong> 測試專案權限。
- [ ] 開啟該訂用帳戶中的 Foundry 資源和專案。將其 **概觀 → 專案端點** 與您 `AZURE_AI_PROJECT_ENDPOINT` 中的 `.env`比對，包括帳戶主機名稱和 `/api/projects/<project-name>`。確認同一個專案中的部署名稱。僅憑 URL 無法判斷訂用帳戶或租用戶。
- [ ] 在 `az login`, `az account set` 或 `.env` 編輯後，請重新啟動 Jupyter 核心，然後從第一個儲存格執行筆記本。預先檢查會驗證設定和權杖取得；第一次執行代理程式時則會檢查服務存取權。尋求協助時，請勿分享權杖或未遮蔽的帳戶輸出。

## 選用設定：Foundry IQ (Azure AI Search；第 5 和第 16 課)

第 5 和第 16 課預設使用 <strong>記憶體內知識庫</strong> 。第 5 課不會連線至 Search 服務。第 16 課只有在 <strong>兩者</strong> `AZURE_SEARCH_SERVICE_ENDPOINT` 和 `AZURE_SEARCH_API_KEY` 都已設定時才會切換至現有索引。它只會查詢索引，因此請使用 <strong>查詢金鑰</strong>, 而非管理員金鑰。請參閱 [第 16 課的必要條件](../16-deploying-scalable-agents/README.md#prerequisites) 以瞭解索引欄位。

以下 RBAC 步驟適用於獨立的索引建立指南和您自己的程式碼。課程筆記本可略過這些步驟；它們不會在第 16 課啟用無金鑰 Search。

1. <strong>啟用角色型存取</strong> 並套用至您的 Search 服務：

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. <strong>指派所需角色給自己</strong> (建立/載入索引並查詢):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. <strong>將端點</strong> 新增至您的 `.env` 檔案：

| 變數 | 查詢位置 |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure 入口網站 → 您的 **Azure AI Search** 資源 → <strong>概觀</strong> → URL |
| `AZURE_SEARCH_API_KEY` | 選用的第 16 課整合：Azure 入口網站 → 您的 Search 服務 → <strong>設定</strong> → <strong>金鑰</strong> → <strong>管理查詢金鑰</strong> |

> **為何不使用金鑰?** 管理員金鑰會授予 Search 服務完整的寫入權限，而且可能透過 `.env` 檔案外洩。使用 RBAC 時，改用您的 `az login` 身分識別 — 與課程筆記本使用的無金鑰 Entra ID 模式相同 (透過 `AzureCliCredential` / `DefaultAzureCredential`)。請參閱 [使用角色連線至 Azure AI Search](https://learn.microsoft.com/azure/search/search-security-rbac).

請參閱 [Azure AI Search 設定指南](./AzureSearch.md) 以取得 Python 和 .NET 的完整索引建立範例。

## 直接呼叫 Azure OpenAI 的筆記本所需的其他設定

第 2 課中的 Azure OpenAI 版本，以及第 6 課中的系統訊息 notebook，會直接呼叫 **Azure OpenAI** ，而不是透過 Foundry 專案。只有使用這些項目的範例才需要設定下列變數；其他情況不需要設定 `*-python-agent-framework.ipynb`.

| 變數 | 查詢位置 |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure 入口網站 → 您的 **Azure OpenAI** 資源 → <strong>金鑰和端點</strong> → 端點 (例如 `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | 已部署模型的名稱 (例如 `gpt-5-mini`) 支援 Responses API |
| `AZURE_OPENAI_API_KEY` | 選用 — 只有在使用金鑰驗證，而非 `az login` / Entra ID |

> Responses API 使用穩定的 `/openai/v1/` 端點，因此不需要 `api-version` 。使用 `az login` 登入即可採用無金鑰的 Entra ID 驗證。

## 替代提供者：MiniMax (相容於 OpenAI)

[MiniMax](https://platform.minimaxi.com/) 提供具備大型上下文的模型 (最高可達 204K 個 token) ，透過相容於 OpenAI 的 API 提供。由於 Microsoft Agent Framework 的 `OpenAIChatClient` 可搭配任何相容於 OpenAI 的端點，因此您可以在使用 `OpenAIChatClient`.

將這些變數加入您的 `.env` 檔案：

| 變數 | 查詢位置 |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API 金鑰 |
| `MINIMAX_BASE_URL` | 使用 `https://api.minimax.io/v1` (預設值) |
| `MINIMAX_MODEL_ID` | 要使用的模型名稱 (例如， `MiniMax-M3`) |

<strong>範例模型</strong>: `MiniMax-M3` (建議使用), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (回應速度較快)。模型名稱和供應情況可能會隨時間變動，能否使用特定模型也可能取決於您的帳戶。

使用 `OpenAIChatClient` (的程式碼範例（例如第 14 課的飯店預訂工作流程）) 會在設定 `MINIMAX_API_KEY` 時自動偵測並使用您的 MiniMax 設定。

## 替代提供者：Novita AI (相容於 OpenAI)

[Novita AI](https://novita.ai/llm-api) 為開放原始碼及前沿大型語言模型提供相容於 OpenAI 的 API (包括 DeepSeek、Llama、Qwen 等)。由於 Microsoft Agent Framework 的 `OpenAIChatClient` 可搭配任何相容於 OpenAI 的端點，因此您可以使用 Novita AI，直接替代 Azure OpenAI 或 OpenAI。

將這些變數加入您的 `.env` 檔案：

| 變數 | 查詢位置 |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API 金鑰 |
| `NOVITA_BASE_URL` | 使用 `https://api.novita.ai/openai/v1` (預設值) |
| `NOVITA_MODEL_ID` | 要使用的模型名稱 (例如， `moonshotai/kimi-k3`) |

<strong>範例模型</strong>: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`。Novita AI 也代管許多其他開放原始碼模型系列 (包括 Llama、Qwen、GLM 等) — 請查看 [Novita AI 模型庫](https://novita.ai/llm-api) 以取得目前可用模型及其模型 ID 清單。

目前的範例不會自動使用 `NOVITA_*` 變數。若要使用 Novita AI，請在建構 `OpenAIChatClient` 時，將這些值明確傳入您正在執行的範例。

## 替代提供者：Foundry Local (在裝置上執行模型)

[Foundry Local](https://foundrylocal.ai) 是一種輕量級執行階段，可下載、管理及提供語言模型 <strong>完全在您自己的電腦上</strong> 透過相容於 OpenAI 的 API 提供服務 — 無須使用雲端。

由於 Microsoft Agent Framework 的 `OpenAIChatClient` 可搭配任何相容於 OpenAI 的端點，因此 Foundry Local 可作為 Azure OpenAI 的本機替代方案，直接取代使用。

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

> **注意:** Foundry Local 提供相容於 OpenAI 的 **Chat Completions** 端點。此端點適用於本機開發和離線情境。若要使用完整的 **Responses API** 功能集 (例如具狀態的對話等)，請使用 Azure OpenAI 或 Microsoft Foundry 專案。

## 第 8 課的其他設定 (Bing Grounding 工作流程)

第 8 課中的條件式工作流程範例會使用 **Grounding with Bing Search**. 它需要將另一個付費 Bing 資源連線至您的 Foundry 專案，並且需要支援該工具的模型部署。請專案管理員佈建並連線此資源；日常使用 notebook 的使用者只需要有權使用現有的專案連線。請參閱 [使用 Bing Search 工具建立 Grounding 代理程式](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) 以查看目前的設定步驟。

如果您打算執行此範例，請在 `.env` 中設定此變數：

| 變數 | 查詢位置 |
|----------|-----------------|
| `BING_CONNECTION_ID` | 在您的 Foundry 專案中，開啟 <strong>連線</strong>, 選取 Bing Search 連線，並複製其完整的專案連線 ID。請參閱 [Bing Search 設定指南](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## 疑難排解

### 「對租用戶驗證失敗」或 AADSTS 錯誤

檢查專案的目錄，然後執行 `az login --tenant "<tenant-id>"` 並再次選取其訂用帳戶。如果您設定了 `AZURE_TENANT_ID`，此值必須相符。完成任何互動式 MFA 或同意提示。如果錯誤仍然存在，請使用特定的 AADSTS 代碼進行診斷；建立新目錄並不會授予您存取現有專案的權限。

### 401 或 403 PermissionDenied

401 **401** 通常表示服務未接受權杖：請在 [驗證您的設定](#verify-your-setup)中檢查登入狀態、租用戶、專案端點和權杖對象。 **403** 成功取得權杖後若出現 403 **Foundry User** 通常表示已登入的主體缺少該專案的權限。請在重試前確認有效的指派、範圍和權限傳播時間。直接呼叫 Azure OpenAI 模型成功，並不代表您能存取 Foundry Agent Service。

### 終端機可以運作，但 notebook 不行

在 VS Code 中，使用 <strong>選取核心</strong> 來選擇您安裝了 `requirements.txt`的 Python 環境。如果不確定，請在 notebook 中檢查 `import sys; print(sys.executable)` 。本機終端機、遠端核心和 Codespace 可能各自使用不同的 CLI 工作階段。請在核心執行所在的位置登入，並檢查是否有過期的 shell 變數覆寫 `.env`，然後重新啟動核心並從第一個儲存格重新執行。VS Code Azure 帳戶可能與 `az account show`不同；這些 notebook 刻意使用後者。

如果其他範例使用 `DefaultAzureCredential`, [其認證鏈](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) 可能會在 CLI 之前選取由環境設定的服務主體、受控識別或快取的 VS Code 身分識別。請確認哪個身分識別具有專案角色。在以本機 CLI 為基礎的練習中，請使用 `AzureCliCredential` ，而不是將權限指派給非預期的身分識別。

### Windows 上的登入視窗失敗或無法遠端開啟

若遇到 Windows Web Account Manager (WAM) 錯誤，請嘗試使用瀏覽器登入：執行 `az config set core.enable_broker_on_windows=false`，然後執行 `az login --tenant "<tenant-id>"`。將選項設回 `true` 即可還原 WAM。在 Codespaces、SSH 或其他無法使用瀏覽器的環境中，請在遠端終端機中執行 `az login --tenant "<tenant-id>" --use-device-code` **，並依照指示操作。請參閱** 。 [互動式 Azure CLI 登入](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS 上的 SSL 憑證驗證錯誤

如果您使用 macOS，並遇到類似以下的錯誤：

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

接著，在進行任何網路呼叫之前，將下列內容加到 notebook 或指令碼的最上方：

```python
import truststore
truststore.inject_into_ssl()
```

## 遇到問題了嗎？

如果您在執行此設定時遇到任何問題，歡迎加入我們的 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> 或 <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">建立問題</a>.

## 下一課

您現在已準備好執行本課程的程式碼。祝您深入探索 AI 代理程式的世界，學習愉快! 

[AI 代理程式簡介與代理程式使用案例](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->