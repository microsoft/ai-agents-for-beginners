# 變更記錄

所有重要變更均會在 **AI Agents for Beginners** 課程的此檔案中記錄。

## [Released] — 2026-12-07

### 新增

- **個人帳戶 Azure 登入指南** 於 [課程設定](./00-course-setup/README.md)中，內容包括租用戶選擇、可選的租用戶固定設定、Foundry 專案存取、設定驗證及驗證疑難排解。
- **可執行的 Foundry 提示代理程式及 Copilot harness 範例** 加入第 02 課，並提供提示代理程式、託管代理程式及其他 Microsoft 代理程式類型的比較指引。
- **可選的遠端 A2A 相依項目** 加入 [第 11 課](./11-agentic-protocols/README.md)，並與預設課程安裝分開，因為其工作流程筆記本示範的是程序內協作。
- **修正第 08 課的並行旅遊範例** 以便規劃器能獨立運作、每個串流回答均標示其執行器 ID，而且指南與筆記本的扇出圖相符，並說明何時應使用循序相依項目。

### 變更

- <strong>更新課程概覽及學習指南</strong> 主 README 和 [學習指南](./STUDY_GUIDE.md)中的內容，釐清 Foundry、直接使用 Azure OpenAI 及本機提供者的路徑，並連結至各課程的先修要求。
- **統一 Foundry 支援的 Python Agent Framework 筆記本驗證方式** 改用 Azure CLI 認證，並提供可選的租用戶指定及具體可行的預檢。當中不包含任何即時 Azure 設定或認證資料。
- **更新預設 SDK 相依項目的固定版本** 並分別在 `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **將第 11 課 MCP 伺服器遷移至 MCP SDK 2.x `MCPServer` API**, 更新其直接客戶端以使用 `streamable_http_client`，並將 Chainlit 示範的 MCP 1.x 相依項目集隔離。通訊協定範例示範進度和引導式資料收集，不再使用已棄用的伺服器發起抽樣或記錄通知。
- <strong>修正冒煙測試的授權指引</strong> 改用 Foundry Agent Consumer 作為工作負載身分的角色，而非開發人員的 Foundry User 角色。

### 驗證及限制

- 目前根目錄及隔離的 Chainlit 相依項目集均已成功解析，並且 `pip install --dry-run`；已發佈的套件索引確認固定版本的 Agent Framework、Azure 及 MCP 均為最新版本。
- 六項 MCP 事件存放區測試全部通過。在 MCP SDK 2.3.0 上進行的迴路整合測試列出了工具、接受了引導式資料收集、執行全部三個伺服器工具，並收到進度回呼；並行旅遊圖亦在使用本機測試代理程式的 Agent Framework Core 1.26.0 上通過。
- 較早前的即時驗證涵蓋十個核心 Python Agent Framework 筆記本，以及第 02 課的提示代理程式和 harness 範例，另有五項專項驗證測試通過。該驗證早於目前的相依項目更新，不能證明所有筆記本均能在目前的固定版本上通過。
- 可選的 A2A 套件組合通過相依項目檢查及本機客戶端建構測試。未有測試遠端 A2A 互通性。
- 未有即時測試個人帳戶登入、託管 Foundry 執行、Azure 支援的筆記本執行、第 08 課 Bing 連線工作流程，以及託管代理程式部署；第 08 課的工作流程則使用本機測試代理程式進行測試。
- 未加入任何即時專案設定或認證資料，亦未更改翻譯檔案。

## [Released] — 2026-12-02

### 新增

- **Microsoft 代理程式類型概覽** 於 [第 02 課](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)：比較表涵蓋 Microsoft 365 Copilot 宣告式/自訂引擎代理程式，以及 Microsoft Foundry 提示、語音提示及託管代理程式；Microsoft Copilot harness (預覽版) 執行階段指引、選擇指南及三道知識檢核題。
- <strong>交叉連結</strong> 來自 [第 01 課](./01-intro-to-ai-agents/README.md), [第 14 課](./14-microsoft-agent-framework/README.md)，以及 [第 16 課](./16-deploying-scalable-agents/README.md)，另連結至第 12 和 13 課的情境工程及記憶內容。

### 變更

- **第 02 課的服務指引** 現改用 Microsoft Foundry Agent Service (前稱 Azure AI Agent Service)，刪除籠統的公開預覽聲明，並區分課程的 V2 技術堆疊與舊版 thread/run SDK 範例，並連結至目前的文件。
- **第 16 課的託管指引** 現會區分託管代理程式自行擁有協調流程，與提示代理程式由 Foundry 管理協調流程。Microsoft Copilot harness 預覽版不建議用於正式工作負載。
- <strong>根據目前來源修正的內容</strong> 包括建議在支援的 Microsoft 365 宣告式代理程式情境中使用 Work IQ Dev Tools 作為專業程式碼開發途徑，以及 Copilot Studio 可從標準 harness 代理程式建立以 harness 為支援的代理程式。

### 備註及已知限制

- Foundry 宣告式工作流程 (預覽版) 已於 **2026 年 12 月 1 日**; 終止；概覽改為指向 Microsoft Agent Framework 程式碼式協調流程及遷移指引。
- 來源查核日期： **2026 年 12 月 2 日**. 程式碼範例、筆記本、相依項目及 CI 均未更改。合併後的翻譯及已翻譯圖片將交由 Co-op Translator 處理。

## [Released] — 2026-07-14

此版本讓課程不再使用兩個新近棄用的模型，將其餘課程筆記本遷移至穩定版 Microsoft Agent Framework API，並以即時 Microsoft Foundry 部署驗證 Python 筆記本。

### 變更

- **改用非棄用模型 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** 兩個模型 `gpt-4.1` 和 `gpt-4.1-mini` 現已棄用 (公佈的淘汰日期為 **2026 年 10 月 14 日**)。已將課程中所有相關引用 (文件、 `.env.example`、Python/.NET 筆記本及範例) 替換為未棄用的模型 `gpt-5-mini`。第 16 課的模型路由範例保留了小型與/大型模型之間的對比，使用 `gpt-5-nano` (小型) 和 `gpt-5-mini` (大型)。第三方隨附檔案 ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))、歷史 GitHub Models 文字，以及該 `azure-openai-to-responses` 技能的功能說明則刻意維持不變。
- **第 14 課交接筆記本已遷移至穩定版 API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) 現已使用 `agent_framework.orchestrations.HandoffBuilder` 進行串流，並以 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`為基礎，且 `FoundryChatClient` (取代已移除的 1.0 之前 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` 符號).
- **第 14 課人機協作筆記本已遷移至穩定版 API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) 現會透過 `ctx.request_info(...)` + `@response_handler` (暫停，以取代已移除的 `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)，並使用 `WorkflowBuilder(start_executor=..., output_executors=[...])`建構、透過 `default_options={"response_format": ...}`處理結構化輸出，且使用預設答案，讓筆記本可在無人操作下執行 (不會阻塞 `input()`).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：已將模型部署名稱改為 `gpt-5-mini`；新增 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (第 16 課路由) 及先前缺少的 `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (第 15 課瀏覽器使用).
- <strong>相依項目</strong> ([requirements.txt](../../requirements.txt))：固定 `agent-framework`, `agent-framework-foundry`及 `agent-framework-openai` 至 `~=1.10.0` ，構成一致且經驗證的套件組合 (1.11.0 對這些課程使用的介面帶來實驗性破壞性變更).

### 備註及已知限制

- **已使用即時 Microsoft Foundry 進行驗證.** Python 筆記本已在無介面模式下執行，使用 `nbconvert` 連接至 Microsoft Foundry 專案，並採用 `gpt-5-mini` (及 `gpt-5-nano` 供第 16 課路由使用)。請在自己的專案中部署等效的非棄用模型；筆記本會從 `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **部分課程仍需額外資源.** 第 05 課需要 Azure AI Search；第 08 課的 Bing grounding 工作流程 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) 需要 Bing 連線及 Microsoft Foundry Agent Service 託管工具；第 13 課的 (Cognee) 及第 17 課的 (Foundry Local) 則需要各自的執行環境。

## [Released] — 2026-07-13

此版本新增兩課，完整呈現部署流程——將代理程式擴展至 Microsoft Foundry，以及縮小至單一工作站——並加入冒煙測試管道、更新課程導覽、新增學習者技能及更新品牌形象。

### 新增

- **第 16 課——使用 Microsoft Foundry 部署可擴展的代理程式.** 新課程 [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) 及可執行的筆記本 [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) 建構正式環境用的客戶支援代理程式 (包括工具、RAG、記憶、模型路由、回應快取、人為核准、評估閘門及 OpenTelemetry 追蹤)，並附有開發/部署/執行階段 Mermaid 圖、知識檢核、作業及挑戰。
- **第 17 課——使用 Foundry Local 和 Qwen 建立本機 AI 代理程式.** 新課程 [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) 及筆記本 [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) 建構完全在裝置上運作的工程助理 (透過 Foundry Local 使用 Qwen 函式呼叫、沙盒檔案工具、使用 Chroma 的本機 RAG，以及可選的本機 MCP)，並附有僅限本機的 / 本機 RAG / 工具呼叫圖、知識檢核、作業及挑戰。
- **冒煙測試管道.** 新增 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 工作流程 [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) 以及位於 [tests/](./tests/README.md) 下的逐課目錄，涵蓋第 01、04、05 及 16 課中可部署的代理程式，並新增索引 README，將每個目錄對應至其課程及託管代理程式名稱。第 16 課新增「使用冒煙測試驗證已部署代理程式」一節；第 01/04/及 05 課則新增可選的冒煙測試參考連結。
- **學習者技能.** 在 `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (下新增 Agent Skills，整理第 16 及 17 課的指引)，以及 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (，說明如何使用即時 Microsoft Foundry / 及 Azure OpenAI 設定驗證筆記本範例).
- **筆記本驗證執行工具.** 新增 [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ，可在無介面模式下使用 `nbconvert` 執行每個 Python 筆記本，並輸出 PASS/／FAIL 矩陣 (，以及 `results.json`)。它會自動偵測存放庫根目錄及 Python，排除非課程筆記本 (`.venv`, `site-packages`, `translations`、技能範本資產) 及 `.NET` 預設不包含的筆記本，並支援 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`及 `-Python`.
- **課程導覽.** 新增第 11 至 15 課的上一課及/下一課連結 (（先前遺漏）) ，讓整個課程能以 00 → 18 的順序雙向串連。
- **新增縮圖.** 第 16 及 17 課的課程縮圖，以及更新後的存放庫社交圖片 [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (現會宣傳兩個新課程及其 `aka.ms/ai-agents-beginners` URL).
- <strong>相依項目</strong> ([requirements.txt](../../requirements.txt))：新增 `foundry-local-sdk` 及 `chromadb` 供第 17 課使用。

### 變更

- **主 [README.md](./README.md)** 課程表：第 16 及 17 課現已連結至其課程內容 (（先前標示為「即將推出」）)；存放庫圖片已更新至 `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 已在逐課指南及學習路徑中加入第 16 及 17 課，並新增「驗證已部署代理程式的冒煙測試」一節。
- **[AGENTS.md](./AGENTS.md)**: 已更新課程數量/說明 (00–18)，新增冒煙測試驗證一節，並加入第 16/及 17 課的範例命名示例。
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "「上一課」現已指向第 17 課 (（原為第 15 課）)，完成課程串連。
- **將非棄用模型的參照統一.** 以 `gpt-4o` / `gpt-4o-mini` 取代課程各處的參照 (文件、 `.env.example`Python/.NET 筆記本及範例) ，改用 `gpt-4.1-mini` — `gpt-4o` (所有版本) 將於 2026 年停用。第 16 課的模型路由範例保留小型/大型對比，使用 `gpt-4.1-mini` (小型) 及 `gpt-4.1` (大型)。Python 筆記本現在會從環境變數選取模型 (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) 而非將模型名稱寫死。

### 備註及已知限制

- **冒煙測試授權.** 設定 Azure OIDC 密碼 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) 並將工作負載身分 **Foundry Agent Consumer** 指派給每個目標代理程式；測試多個代理程式時，也可在專案層級指派。工作流程身分不需要開發人員的 **Foundry User** 角色。請參閱 [tests/README.md](./tests/README.md).
- **第 17 課僅限本機執行.** 此課程沒有 Foundry Responses 端點，因此不適用冒煙測試動作；請在工作站上執行筆記本以作驗證。

## [Released] — 2026-07-06

此版本將課程遷移至 **Azure OpenAI Responses API**, 將產品名稱統一為 **Microsoft Foundry** 及 **Microsoft Agent Framework (MAF)**, ，停用 GitHub Models、更新 SDK 版本，並新增有關本機模型及在 Foundry 上託管其他框架的內容。

### 新增

- <strong>遷移技能</strong> — 已安裝 [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (，來自 [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ，位於 `.agents/skills/`，包括其參照資料及掃描器指令碼。
- **Foundry Local (在裝置上執行模型)** — 在 [00-course-setup/README.md](./00-course-setup/README.md) 新增「替代提供者：Foundry Local」一節，涵蓋安裝 (`winget` / `brew`), `foundry model run`、 `foundry-local-sdk`，以及如何透過 `FoundryLocalManager` 將其連接至 Microsoft Agent Framework `OpenAIChatClient`.
- **在 Microsoft Foundry 上託管 LangChain / 及 LangGraph 代理程式** — 在 [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) 新增一節及可執行範例 [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ，使用 `langchain-azure-ai[hosting]` 及 `ResponsesHostServer` (該 `/responses` 通訊協定)，內容參考自 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — 在 [15-browser-use/README.md](./15-browser-use/README.md) 新增「真實案例：Microsoft Project Opal」一節，將 Opal 定位為企業級電腦操作代理程式，並對應至課程概念 (人在迴圈中、信任/安全性、規劃、技能).
- **第 02 課的第二個 Python 範例** — 新增 [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (（請參閱「變更」一節）— 從先前的 Semantic Kernel 筆記本遷移而來) ，並在課程 README 中加入連結。
- <strong>模型及提供者</strong> 一節已新增至 [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 變更

- **Chat Completions → Responses API (Python).** 直接呼叫模型的範例已由 Chat Completions 遷移至 Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)，使用 `OpenAI` 用戶端連接至穩定版 Azure OpenAI `/openai/v1/` 端點 (無 `api_version`)。受影響的範例包括：
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — 完整的函數呼叫操作說明 (工具結構描述已扁平化為 Responses 格式，工具結果則以 `function_call_output`, `max_output_tokens`等格式傳回。).
- **GitHub Models → Azure OpenAI.** GitHub Models 已棄用 (，將於 **2026 年 7 月**) 停用，且不支援 Responses API。所有 GitHub Models 程式碼路徑均已轉換為 Azure OpenAI / Microsoft Foundry，涵蓋 Python 及 .NET 範例：
  - Python：第 08 課工作流程筆記本 (`01`–`03`)、第 14 課 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET： `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` 及配套 `.md` 文件，以及第 08 課的 dotNET 工作流程筆記本/`.md` (`01`–`03`) 現已使用 `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` 搭配 `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** 先前的 `02-semantic-kernel.ipynb` 已改寫為使用 Microsoft Agent Framework 搭配 Azure OpenAI (Responses API) ，並重新命名為 `02-python-agent-framework-azure-openai.ipynb`.
- **統一使用 `FoundryChatClient` + `as_agent`.** README 及筆記本程式碼中提及 `AzureAIProjectAgentProvider` 的地方，現已統一為第 01 課及框架範例所採用的標準模式： `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` 搭配 `provider.as_agent(...)`。已更新第 02 至 14 課的 README 及筆記本 (（例如第 13 課的記憶功能、第 14 課的所有筆記本） `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **產品名稱.** 已在英文內容中統一重新命名：
  - 「Azure AI Foundry」 / 「Azure AI Studio」→ **Microsoft Foundry**
  - 「Azure AI Agent Service」→ **Microsoft Foundry Agent Service**
  - (保持不變：「Azure OpenAI」、「Azure AI Search」、「Azure AI Inference」及環境變數名稱。)
- <strong>相依項目</strong> ([requirements.txt](../../requirements.txt)):
  - 已固定版本 `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - 已固定版本 `openai>=1.108.1` (為支援 Responses API 的最低版本).
  - 已移除 `azure-ai-inference` (此項目僅用於已遷移的 GitHub Models 範例).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：移除 GitHub Models 變數 (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)；新增 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`及選用的 `AZURE_OPENAI_API_KEY`；更新名稱以統一為 Microsoft Foundry。
- <strong>文件</strong> — 已更新 [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)及 [STUDY_GUIDE.md](./STUDY_GUIDE.md) 以反映上述 (設定環境變數、驗證程式碼片段、提供者指引及名稱).

### 已移除

- 設定文件中的 GitHub Models 入門步驟及環境變數 (現已由 Azure OpenAI / Microsoft Foundry).

### 安全性 / 私隱 (公開分享資料清理)

- 已清除 Jupyter 筆記本的執行輸出，其中曾洩漏真實的 **Azure 訂閱 ID**, 資源群組、 / 資源名稱及 Bing 連線 ID，以及開發人員的 <strong>本機檔案路徑及使用者名稱</strong>, ，涉及：
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 已確認受追蹤的英文內容中不再包含 API 金鑰、權杖、訂閱 ID 或個人路徑 (； `GITHUB_TOKEN` 仍保留的參照是工作流程中的 GitHub Actions 權杖，以及第 11 課設定中的 GitHub MCP 伺服器 PAT——兩者均屬合理用途，且與 GitHub Models 無關).

### 備註及已知限制

- **未執行/未編譯.** 這些是為教學用途而更新的範例，著重於 API/及名稱的正確性；它們未有連接即時 Azure 資源執行，而 .NET 範例亦未在此環境中編譯。請使用自己的 Microsoft Foundry / Azure OpenAI 部署進行驗證。
- **模型部署必須支援 Responses API.** 請使用類似 `gpt-4.1-mini`, `gpt-4.1`的部署，或使用 `gpt-5.x` 模型。較舊的模型支援 Responses 的核心功能，但並非支援所有功能。
- **代理程式框架版本.** 範例使用最新的 MAF (`>=1.10.0`)。標準的代理程式建立呼叫為 `client.as_agent(...)`；已根據框架已發布的文件及已安裝版本驗證 API。若固定使用其他版本，請確認方法是否可用 (`as_agent` ，而非 `create_agent`).
- **第 08 課工作流程筆記本 04** 刻意保留 `AzureAIAgentClient` (，來源為 `agent-framework-azure-ai`) 因為它使用 Microsoft Foundry Agent Service 託管工具 (Bing grounding、code interpreter)；該筆記本本身已採用 Responses API。
- **..NET 預設部署.** 兩個第 08 課的 dotNET 工作流程範例先前將特定模型寫死；現在預設使用 `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)。如果範例依賴多模態/視覺輸入，請將 `AZURE_OPENAI_DEPLOYMENT` 設為合適的模型。
- **Foundry Local** 提供與 OpenAI 相容的 **Chat Completions** 端點，適用於本機開發；如需完整的 Responses API 功能集，請使用 Azure OpenAI / Microsoft Foundry。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->