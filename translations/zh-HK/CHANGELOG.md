# 變更記錄

所有 **AI Agents for Beginners** 課程的重要變更均記錄於此檔案。

## [Released] — 2026-12-07

### 新增

- **個人帳戶 Azure 登入指引** 至 [課程設定](./00-course-setup/README.md)，包括選擇租用戶、選擇性固定租用戶、存取 Foundry 專案、驗證設定，以及疑難排解身份驗證問題。
- **可執行的 Foundry 提示代理程式和 Copilot harness 範例** 已加入第 02 課，並附有比較提示、託管及其他 Microsoft 代理程式類型的指引。
- **選用的遠端 A2A 依賴項** 已加入 [第 11 課](./11-agentic-protocols/README.md)，並與預設課程安裝分開，因為其工作流程筆記本示範了程序內協作。
- **已更正第 08 課的並行旅遊範例** 讓規劃器可獨立運作、每個串流答案均標示其執行器 ID，並使指南與筆記本的 fan-out 圖表一致，同時說明何時應使用循序依賴項。

### 變更

- <strong>更新課程概覽和學習指引</strong> 已更新主要 README 和 [學習指南](./STUDY_GUIDE.md)，釐清 Foundry、直接使用 Azure OpenAI 及本機提供者的途徑，並連結至各課程的先修要求。
- **統一 Foundry 支援的 Python Agent Framework 筆記本的身份驗證方式** 改用 Azure CLI 認證，支援選擇性指定租用戶，並提供實用的預檢。當中不含任何即時 Azure 設定或認證資料。
- **更新預設 SDK 依賴項固定版本** 並分別記錄選用的 A2A 配接器和 SDK，見 `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **將第 11 課 MCP 伺服器遷移至 MCP SDK 2.x `MCPServer` API**, 更新其直接用戶端以配合 `streamable_http_client`，並將 Chainlit 示範所需的 MCP 1.x 依賴項組獨立處理。通訊協定範例示範進度和引導輸入，不再使用已棄用的伺服器端發起抽樣或記錄通知。
- <strong>更正冒煙測試的授權指引</strong> 改為為工作負載身份使用 Foundry Agent Consumer，而非開發人員的 Foundry User 角色。

### 驗證和限制

- 目前的根目錄及獨立 Chainlit 依賴項組均已成功解析，使用 `pip install --dry-run`；已發布的套件索引確認固定版本的 Agent Framework、Azure 和 MCP 均為目前版本。
- 六項 MCP 事件儲存測試全部通過。使用 MCP SDK 2.3.0 進行的迴路整合測試列出工具、接受引導輸入、執行全部三個伺服器工具並接收進度回呼；並行旅遊圖表亦在使用本機測試代理程式的 Agent Framework Core 1.26.0 上通過測試。
- 較早前的即時驗證涵蓋十個核心 Python Agent Framework 筆記本，以及第 02 課的提示代理程式和 harness 範例，另有五項針對身份驗證的測試通過。這些驗證早於目前的依賴項更新，並不能證明所有筆記本均能使用目前的固定版本通過測試。
- 選用的 A2A 套件組通過依賴項檢查，並成功在本機建構用戶端。未有測試遠端 A2A 互通性。
- 未有即時測試個人帳戶登入、託管 Foundry 執行、Azure 支援的筆記本執行、第 08 課的 Bing 連線工作流程，以及託管代理程式部署；第 08 課的工作流程則使用本機測試代理程式進行測試。
- 沒有加入任何即時專案設定或認證資料，亦沒有更改翻譯檔案。

## [Released] — 2026-12-02

### 新增

- **Microsoft 代理程式類型概覽** 至 [第 02 課](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)：比較表涵蓋 Microsoft 365 Copilot 宣告式/自訂引擎代理程式，以及 Microsoft Foundry 提示、語音提示和託管代理程式；Microsoft Copilot harness (預覽版) 執行階段指引；選擇指南及三條知識檢查問題。
- <strong>交叉連結</strong> 來自 [第 01 課](./01-intro-to-ai-agents/README.md), [第 14 課](./14-microsoft-agent-framework/README.md)，以及 [第 16 課](./16-deploying-scalable-agents/README.md)，另附第 12 和 13 課的情境工程與記憶體連結。

### 變更

- **第 02 課的服務指引** 現改用 Microsoft Foundry Agent Service (（前稱 Azure AI Agent Service）)，移除一概標示為公開預覽的說法，並區分課程的 V2 技術堆疊與舊版 thread/run SDK 範例，並連結至目前的文件。
- **第 16 課的託管指引** 現已區分在託管代理程式中自行負責協調流程，與在提示代理程式中由 Foundry 管理協調流程。Microsoft Copilot harness 預覽版不建議用於正式工作負載。
- <strong>根據目前來源作出的修正</strong> 包括在受支援的 Microsoft 365 宣告式代理程式情境中，建議使用 Work IQ Dev Tools 作為專業程式碼途徑；以及 Copilot Studio 可選擇從標準 harness 代理程式建立由 harness 支援的代理程式。

### 備註和已知限制

- Foundry 宣告式工作流程預覽版 (預覽版) 已於 **2026 年 12 月 1 日**; 終止；概覽改為指向 Microsoft Agent Framework 程式碼式協調流程及遷移指引。
- 來源檢查日期： **2026 年 12 月 2 日**. 程式碼範例、筆記本、依賴項和 CI 均未更改。翻譯及翻譯後的圖片將在合併後交由 Co-op Translator 處理。

## [Released] — 2026-07-14

此版本讓課程不再使用兩個新近棄用的模型，將其餘課程筆記本遷移至穩定版 Microsoft Agent Framework API，並使用即時 Microsoft Foundry 部署驗證 Python 筆記本。

### 變更

- **停止使用已棄用的模型 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** 和 `gpt-4.1` 均已棄用 `gpt-4.1-mini` ；其 (公布的退役日期為 **2026 年 10 月 14 日**)。已將課程內所有引用 (文件、 `.env.example`、Python/.NET 筆記本和範例) 替換為未棄用的 `gpt-5-mini`。第 16 課的模型路由範例保留小型與/大型的對比，使用 `gpt-5-nano` (小型) 和 `gpt-5-mini` (大型)。已維持第三方隨附檔案 ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))、歷史 GitHub Models 文字，以及 `azure-openai-to-responses` 技能的功能說明不變。
- **第 14 課交接筆記本已遷移至穩定版 API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) 現改用 `agent_framework.orchestrations.HandoffBuilder` ，並使用 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`式串流，以及 `FoundryChatClient` (取代已移除的 1.0 前 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` 符號).
- **第 14 課 human-in-the-loop 筆記本已遷移至穩定版 API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) 現會透過 `ctx.request_info(...)` + `@response_handler` (暫停，取代已移除的 `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)，使用 `WorkflowBuilder(start_executor=..., output_executors=[...])`建構，透過 `default_options={"response_format": ...}`處理結構化輸出，並使用指令碼化答案，讓筆記本可在無人值守的情況下執行 (不會阻塞 `input()`).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：已將模型部署名稱改為 `gpt-5-mini`；新增 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (第 16 課路由) 及先前遺漏的 `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (第 15 課 browser-use).
- <strong>依賴項</strong> ([requirements.txt](../../requirements.txt))：固定 `agent-framework`, `agent-framework-foundry`和 `agent-framework-openai` 至 `~=1.10.0` ，以確保套件組一致並通過驗證 (1.11.0 對這些課程使用的介面帶來實驗性破壞性變更).

### 備註和已知限制

- **已使用即時 Microsoft Foundry 驗證.** Python 筆記本以無介面方式執行，使用 `nbconvert` 連接至 Microsoft Foundry 專案，並採用 `gpt-5-mini` (和 `gpt-5-nano` 作為第 16 課路由模型)。請在自己的專案中部署相應的未棄用模型；筆記本會從讀取部署名稱 `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **部分課程仍需額外資源.** 第 05 課需要 Azure AI Search；第 08 課的 Bing grounding 工作流程 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) 需要 Bing 連線和 Microsoft Foundry Agent Service 託管工具；第 13 課的 (Cognee) 及第 17 課的 (Foundry Local) 亦需要各自的執行階段。

## [Released] — 2026-07-13

此版本新增兩課，完成部署學習流程——將代理程式擴展至 Microsoft Foundry，以及縮小至單一工作站——另加入冒煙測試管道、更新課程導覽、新增學習者技能及更新品牌形象。

### 新增

- **第 16 課 — 使用 Microsoft Foundry 部署可擴展的代理程式.** 新課程 [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) 及可執行的筆記本 [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) 內容為建構生產環境客戶支援代理程式 (工具、RAG、記憶體、模型路由、回應快取、人手審批、評估關卡及 OpenTelemetry 追蹤)，並附有開發、/部署/執行階段 Mermaid 圖表、知識檢查、作業及挑戰。
- **第 17 課 — 使用 Foundry Local 和 Qwen 建立本機 AI 代理程式.** 新課程 [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) 及筆記本 [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) 內容為建構完全在裝置上執行的工程助理 (透過 Foundry Local 使用 Qwen 函式呼叫、沙盒化檔案工具、使用 Chroma 的本機 RAG、選用的本機 MCP)，並附有僅限本機的 / 本機 RAG / 工具呼叫圖表、知識檢查、作業及挑戰。
- **冒煙測試管道.** 新增 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 工作流程 [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) 以及位於以下位置的各課程目錄 [tests/](./tests/README.md) 供第 01、04、05 和 16 課可部署的代理程式使用，並新增索引 README，將各目錄對應至其課程及託管代理程式名稱。第 16 課新增「使用冒煙測試驗證已部署的代理程式」一節；第 01/04/和 05 課則新增選用的冒煙測試連結。
- **學習者技能.** 在以下位置新增 Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (整理第 16 和 17 課的指引)，以及 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (說明如何使用即時 Microsoft Foundry 驗證筆記本範例 / Azure OpenAI 設定).
- **筆記本驗證執行程式.** 新增 [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) 以無介面方式使用 `nbconvert` 執行每個 Python 筆記本，並輸出 PASS/FAIL 矩陣 (以及 `results.json`)。程式會自動偵測 repo 根目錄和 Python，排除非課程筆記本 (`.venv`, `site-packages`, `translations`、技能範本資產) 及 `.NET` 預設排除 notebooks，並支援 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`和 `-Python`.
- **課程導覽.** 新增上一課和/下一課連結至第 11–15 課 (（先前遺漏）) 令整個課程可雙向串接，從 00 至 18。
- **新增縮圖.** 第 16 和 17 課的縮圖，以及更新後的 repo 社交圖片 [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (現會宣傳兩個新課程，以及 `aka.ms/ai-agents-beginners` URL).
- <strong>依賴項</strong> ([requirements.txt](../../requirements.txt))：新增 `foundry-local-sdk` 和 `chromadb` 供第 17 課使用。

### 變更

- **主 [README.md](./README.md)** 課程表格：第 16 和 17 課現已連結至其內容 (（先前標示為「即將推出」）)；repo 圖片已更新至 `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 已在逐課指南和學習路徑中加入第 16 和 17 課，以及「驗證已部署的代理程式的冒煙測試」一節。
- **[AGENTS.md](./AGENTS.md)**: 已更新課程數目/說明 (00–18)，新增冒煙測試驗證一節，並加入第 16 課和/第 17 課的範例命名方式。
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "「上一課」現指向第 17 課 (（原為第 15 課）)，完成整個課程鏈。
- **標準化非已棄用模型的模型參照.** 將所有 `gpt-4o` / `gpt-4o-mini` 參照替換為課程各處的 (文件、 `.env.example`、Python/.NET 筆記本和範例) 為 `gpt-4.1-mini` — `gpt-4o` (所有版本) 將於 2026 年停用。第 16 課的模型路由範例保留小型/與大型模型作對比，使用 `gpt-4.1-mini` (小型) 和 `gpt-4.1` (大型)。Python 筆記本現在會從環境變數選取模型 (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) 而非將模型名稱寫死。

### 備註及已知限制

- **冒煙測試授權.** 設定 Azure OIDC 密碼 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) 並為每個目標代理程式指派工作負載身分 **Foundry Agent Consumer** ，或在測試多個代理程式時於專案範圍指派。工作流程身分不需要開發人員的 **Foundry User** 角色。請參閱 [測試/README.md](./tests/README.md).
- **第 17 課僅限本機使用.** 它沒有 Foundry Responses 端點，因此不適用冒煙測試動作；請在工作站上執行筆記本以作驗證。

## [Released] — 2026-07-06

此版本將課程遷移至 **Azure OpenAI Responses API**, 將產品命名統一為 **Microsoft Foundry** 及 **Microsoft Agent Framework (MAF)**, ，並停用 GitHub Models、更新 SDK 版本，以及新增本機模型和在 Foundry 上託管其他架構的內容。

### 新增

- <strong>遷移技能</strong> — 安裝了 [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (（來自 [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ）至 `.agents/skills/`，包括其參照資料和掃描器指令碼。
- **Foundry Local (在裝置上執行模型)** — 新增「替代提供者：Foundry Local」章節至 [00-course-setup/README.md](./00-course-setup/README.md) ，涵蓋安裝 (`winget` / `brew`), `foundry model run`、 `foundry-local-sdk`以及將其連接 `FoundryLocalManager` 至 Microsoft Agent Framework，使用 `OpenAIChatClient`.
- **在 Microsoft Foundry 上託管 LangChain / 和 LangGraph 代理程式** — 新增章節至 [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ，另附可執行的範例 [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 使用 `langchain-azure-ai[hosting]` 和 `ResponsesHostServer` (該 `/responses` 通訊協定)，根據 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — 新增「真實案例：Microsoft Project Opal」章節至 [15-browser-use/README.md](./15-browser-use/README.md) ，將 Opal 定位為企業級電腦使用代理程式，並將其對應至課程概念 (human-in-the-loop、信任/安全性、規劃、Skills).
- **第 02 課的第二個 Python 範例** — 新增 [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (請參閱「變更」— 從先前的 Semantic Kernel 筆記本遷移而來) 並在課程 README 中加入連結。
- <strong>模型和提供者</strong> 章節已新增至 [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 已變更

- **Chat Completions → Responses API (Python).** 直接呼叫模型的範例已從 Chat Completions 遷移至 Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)，使用 `OpenAI` 用戶端連接穩定的 Azure OpenAI `/openai/v1/` 端點 (，不再使用 `api_version`)。受影響的範例包括：
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — 完整的函式呼叫教學 (工具結構描述已轉換為 Responses 格式，工具結果會以 `function_call_output`, `max_output_tokens`等格式傳回。).
- **GitHub Models → Azure OpenAI.** GitHub Models 已棄用 (，將於 **2026 年 7 月**) 停用，而且不支援 Responses API。所有 GitHub Models 程式碼路徑均已轉換為 Azure OpenAI / 和 Microsoft Foundry，涵蓋 Python 和 .NET 範例：
  - Python：第 08 課工作流程筆記本 (`01`–`03`)、第 14 課 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET： `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` 及配套 `.md` 文件，以及第 08 課 dotNET 工作流程筆記本/`.md` (`01`–`03`) 現在使用 `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` 搭配 `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** 先前的 `02-semantic-kernel.ipynb` 已改寫為使用 Microsoft Agent Framework 搭配 Azure OpenAI (Responses API) ，並重新命名為 `02-python-agent-framework-azure-openai.ipynb`.
- **統一採用 `FoundryChatClient` + `as_agent`.** README 和筆記本程式碼中提及 `AzureAIProjectAgentProvider` 的部分，現已統一採用第 01 課及該架構自有範例使用的標準模式： `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` 搭配 `provider.as_agent(...)`。已更新第 02 至 14 課的 README 和筆記本 (例如第 13 課記憶功能、第 14 課的所有筆記本， `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **產品命名.** 已在英文內容中全面重新命名：
  - 「Azure AI Foundry」 / 「Azure AI Studio」→ **Microsoft Foundry**
  - 「Azure AI Agent Service」→ **Microsoft Foundry Agent Service**
  - (以下名稱維持不變：「Azure OpenAI」、「Azure AI Search」、「Azure AI Inference」及環境變數名稱。)
- <strong>相依項目</strong> ([requirements.txt](../../requirements.txt)):
  - 已固定版本 `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - 已固定版本 `openai>=1.108.1` (為 Responses API 設定最低版本).
  - 已移除 `azure-ai-inference` (它只用於已遷移的 GitHub Models 範例).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：已移除 GitHub Models 變數 (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)；已新增 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`及可選的 `AZURE_OPENAI_API_KEY`；並將命名更新為 Microsoft Foundry。
- <strong>文件</strong> — 已更新 [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)及 [STUDY_GUIDE.md](./STUDY_GUIDE.md) 以配合上述內容 (設定環境變數、驗證程式碼片段、提供者指引及命名).

### 已移除

- 設定文件中的 GitHub Models 入門步驟和環境變數 (已由 Azure OpenAI / 和 Microsoft Foundry 取代).

### 安全性 / 私隱 (公開分享清理)

- 已清除 Jupyter 筆記本的執行輸出，其中曾洩漏真實的 **Azure 訂用帳戶 ID**, 資源群組、 / 資源名稱和 Bing 連線 ID，以及開發人員的 <strong>本機檔案路徑和使用者名稱</strong>, ，涉及：
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 已確認受追蹤的英文內容中沒有 API 金鑰、權杖、訂用帳戶 ID 或個人路徑 (仍保留的 `GITHUB_TOKEN` 參照是工作流程中的 GitHub Actions 權杖，以及第 11 課設定中的 GitHub MCP 伺服器 PAT；兩者均屬正當用途，且與 GitHub Models 無關).

### 備註及已知限制

- **未執行/或編譯.** 這些是為更新 API/命名準確度而修改的教學範例；它們並未連接即時 Azure 資源執行，而這個環境亦未有編譯 .NET 範例。請使用自己的 Microsoft Foundry / Azure OpenAI 部署進行驗證。
- **模型部署必須支援 Responses API.** 請使用例如 `gpt-4.1-mini`, `gpt-4.1`的部署，或使用 `gpt-5.x` 模型。較舊的模型支援 Responses 的核心功能，但未必支援所有功能。
- **代理程式架構版本.** 範例以最新的 MAF (`>=1.10.0`)為目標。標準的代理程式建立呼叫為 `client.as_agent(...)`；API 已根據架構發布的文件和已安裝的版本進行驗證。如果你固定使用其他版本，請確認方法是否可用 (`as_agent` ，相對於 `create_agent`).
- **第 08 課工作流程筆記本 04** 刻意保留 `AzureAIAgentClient` (（來自 `agent-framework-azure-ai`) ），因為它使用 Microsoft Foundry Agent Service 託管工具 (Bing grounding、code interpreter)；它本身已使用 Responses API。
- **..NET 預設部署.** 兩個第 08 課 dotNET 工作流程範例先前將特定模型寫死；現在預設使用 `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)。如果範例依賴多模態/視覺輸入，請將 `AZURE_OPENAI_DEPLOYMENT` 設定為合適的模型。
- **Foundry Local** 提供與 OpenAI 相容的 **Chat Completions** 端點，並適用於本機開發；如要使用完整 Responses API 功能集，請使用 Azure OpenAI / 或 Microsoft Foundry。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->