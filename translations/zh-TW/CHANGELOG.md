# 變更記錄

所有 **AI Agents for Beginners** 課程的重要變更都記錄在此檔案中。

## [Released] — 2026-12-07

### 新增

- **個人帳戶 Azure 登入指南** 位於 [課程設定](./00-course-setup/README.md)，內容包括租用戶選擇、選擇性固定租用戶、Foundry 專案存取、設定驗證及驗證疑難排解。
- **可執行的 Foundry 提示代理程式與 Copilot harness 範例** 位於 Lesson 02，並附上提示、託管及其他 Microsoft 代理程式類型的比較指南。
- **選用的遠端 A2A 相依套件** 位於 [Lesson 11](./11-agentic-protocols/README.md)，與預設課程安裝分開，因為其工作流程筆記本示範了程序內協作。
- **修正 Lesson 08 的並行旅遊範例** 讓規劃器可獨立運作、每個串流回答都標示其執行器 ID，並使指南符合筆記本的扇出圖，同時說明何時應使用循序相依性。

### 變更

- <strong>更新課程概覽與學習指南</strong> 位於主要 README 和 [學習指南](./STUDY_GUIDE.md)，釐清 Foundry、直接使用 Azure OpenAI 及本機提供者的方式，並連結至各課程的先備條件。
- **統一 Foundry 支援的 Python Agent Framework 筆記本驗證方式** 改用 Azure CLI 認證，並支援選擇性指定租用戶及提供可採取行動的前置檢查。不包含任何即時 Azure 設定或認證。
- **更新預設 SDK 相依套件的固定版本** 並分別記錄選用的 A2A 配接器與 SDK，位於 `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **將 Lesson 11 MCP 伺服器遷移至 MCP SDK 2.x `MCPServer` API**, 並更新其直接用戶端以使用 `streamable_http_client`，同時隔離 Chainlit 示範所需的 MCP 1.x 相依套件組。通訊協定範例示範進度與引導式輸入，不使用已棄用的伺服器啟動取樣或記錄通知。
- <strong>修正冒煙測試授權指南</strong> 改用 Foundry Agent Consumer 作為工作負載身分，而非開發人員的 Foundry User 角色。

### 驗證與限制

- 目前根目錄及隔離的 Chainlit 相依套件組已成功解析，使用 `pip install --dry-run`；已發布的套件索引確認固定版本的 Agent Framework、Azure 及 MCP 套件皆為最新版本。
- 六項 MCP 事件存放區測試通過。在 MCP SDK 2.3.0 上執行的迴路整合測試列出工具、接受引導式輸入、執行全部三項伺服器工具並收到進度回呼；並行旅遊圖也在使用本機測試代理程式的 Agent Framework Core 1.26.0 上通過測試。
- 先前的即時驗證涵蓋十個核心 Python Agent Framework 筆記本，以及 Lesson 02 的提示代理程式與 harness 範例，另有五項重點驗證測試通過。此驗證早於目前的相依套件更新，並不能證明所有筆記本都能在目前的固定版本上通過。
- 選用的 A2A 套件組通過相依性檢查及本機用戶端建構測試。未測試遠端 A2A 互通性。
- 未進行個人帳戶登入、託管 Foundry 執行、Azure 支援的筆記本執行、Lesson 08 Bing 連線工作流程及託管代理程式部署的即時測試；Lesson 08 工作流程使用本機測試代理程式進行演練。
- 未加入任何即時專案設定或認證，也未變更翻譯檔案。

## [Released] — 2026-12-02

### 新增

- **Microsoft 代理程式類型概覽** 位於 [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)：比較表涵蓋 Microsoft 365 Copilot 宣告式/自訂引擎代理程式，以及 Microsoft Foundry 提示、語音提示與託管代理程式；Microsoft Copilot harness (預覽版) 執行階段指南、選擇指南及三道知識檢核題。
- <strong>交叉連結</strong> 來自 [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)，以及 [Lesson 16](./16-deploying-scalable-agents/README.md)，另提供通往 Lesson 12 和 13 中情境工程與記憶體內容的連結。

### 變更

- **Lesson 02 的服務指南** 現改用 Microsoft Foundry Agent Service (先前稱為 Azure AI Agent Service)，移除一概宣稱為公開預覽版的說法，並區分課程使用的 V2 堆疊與舊版 thread/run SDK 範例，並連結至目前的文件。
- **Lesson 16 託管指南** 現在會區分在託管代理程式中自行負責協調流程，以及由 Foundry 管理提示代理程式的協調流程。不建議在正式環境工作負載中使用 Microsoft Copilot harness 預覽版。
- <strong>依據目前來源進行修正</strong> 包括將 Work IQ Dev Tools 列為適用 Microsoft 365 宣告式代理程式情境的建議專業程式碼開發途徑，以及 Copilot Studio 可從標準 harness 代理程式建立由 harness 驅動的代理程式。

### 備註與已知限制

- Foundry 宣告式工作流程預覽版 (預覽版) 已於 **2026 年 12 月 1 日**; 終止；概覽改為指向 Microsoft Agent Framework 的程式碼型協調流程及遷移指南。
- 來源檢查日期： **2026 年 12 月 2 日**. 程式碼範例、筆記本、相依套件及 CI 均未變更。翻譯與翻譯後的圖片將在合併後交由 Co-op Translator 處理。

## [Released] — 2026-07-14

此版本將課程從兩個新近棄用的模型移開，將其餘 Lesson 筆記本遷移至穩定版 Microsoft Agent Framework API，並使用即時 Microsoft Foundry 部署驗證 Python 筆記本。

### 變更

- **停止使用已棄用的模型 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** 兩者 `gpt-4.1` 與 `gpt-4.1-mini` 現已棄用 (公告的退役日期為 **2026 年 10 月 14 日**)。已將課程中所有提及 (文件、 `.env.example`Python/.NET 筆記本與範例) 的內容替換為未棄用的 `gpt-5-mini`。Lesson 16 的模型路由範例保留了小型與/大型的對比，使用 `gpt-5-nano` (小型) 和 `gpt-5-mini` (大型)。第三方隨附檔案 ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))、歷史版 GitHub Models 文字，以及 `azure-openai-to-responses` skill 的功能說明則刻意維持不變。
- **Lesson 14 交接筆記本已遷移至穩定版 API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) 現在使用 `agent_framework.orchestrations.HandoffBuilder` 搭配 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`型串流，並且 `FoundryChatClient` (取代已移除的 pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` 符號).
- **Lesson 14 人機協作筆記本已遷移至穩定版 API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) 現在透過 `ctx.request_info(...)` + `@response_handler` (暫停，取代已移除的 `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)，使用 `WorkflowBuilder(start_executor=..., output_executors=[...])`建構，並透過 `default_options={"response_format": ...}`處理結構化輸出，且使用腳本化回答，讓筆記本可無人值守地執行 (不會阻塞 `input()`).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：已將模型部署名稱改為 `gpt-5-mini`；新增 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 路由) 以及先前遺漏的 `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use).
- <strong>相依套件</strong> ([requirements.txt](../../requirements.txt))：固定 `agent-framework`, `agent-framework-foundry`、以及 `agent-framework-openai` 為 `~=1.10.0` 以建立一致且經過驗證的套件組 (1.11.0 在這些 Lesson 使用的介面中引入了實驗性破壞性變更).

### 備註與已知限制

- **已使用即時 Microsoft Foundry 進行驗證.** Python 筆記本以無介面模式搭配 `nbconvert` 執行，並使用以下項目連線至 Microsoft Foundry 專案： `gpt-5-mini` (和 `gpt-5-nano` 供 Lesson 16 路由使用)。請在自己的專案中部署等效且未棄用的模型；筆記本會從以下位置讀取部署名稱： `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **部分 Lesson 仍需要額外資源.** Lesson 05 需要 Azure AI Search；Lesson 08 的 Bing grounding 工作流程 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) 需要 Bing 連線及 Microsoft Foundry Agent Service 託管工具；Lesson 13 (Cognee) 與 Lesson 17 (Foundry Local) 則需要各自的執行階段。

## [Released] — 2026-07-13

此版本新增兩個課程，補完部署的學習脈絡——向上擴展代理程式至 Microsoft Foundry，以及向下精簡至單一工作站——並新增冒煙測試管線、更新課程導覽、新增學習者技能及更新品牌設計。

### 新增

- **Lesson 16 — 使用 Microsoft Foundry 部署可擴充的代理程式.** 新課程 [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) 及可執行的筆記本 [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) 建構正式環境客戶支援代理程式 (工具、RAG、記憶體、模型路由、回應快取、人工作業核准、評估閘道及 OpenTelemetry 追蹤)，並附上開發、/部署/執行階段 Mermaid 圖、知識檢核、作業及挑戰。
- **Lesson 17 — 使用 Foundry Local 與 Qwen 建立本機 AI 代理程式.** 新課程 [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) 及筆記本 [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) 建構完全在裝置上執行的工程助理 (透過 Foundry Local 使用 Qwen 函式呼叫、沙箱化檔案工具、使用 Chroma 的本機 RAG、選用的本機 MCP)，並附上僅限本機的 / 本機 RAG / 工具呼叫圖、知識檢核、作業及挑戰。
- **冒煙測試管線.** 新增 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 工作流程 [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) 以及各課程的目錄，位於 [tests/](./tests/README.md) 供 Lesson 01、04、05 和 16 的可部署代理程式使用，並附上索引 README，將各目錄對應至其課程與託管代理程式名稱。Lesson 16 新增「使用冒煙測試驗證已部署的代理程式」章節；Lesson 01/04/與 05 新增選用的冒煙測試參考連結。
- **學習者技能.** 新增 Agent Skills，位於 `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (整理 Lesson 16 和 17 的指南)，以及 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (說明如何使用即時 Microsoft Foundry 驗證筆記本範例 / Azure OpenAI 設定).
- **筆記本驗證執行器.** 新增 [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) 以無介面模式搭配 `nbconvert` 執行所有 Python 筆記本，並輸出 PASS/／FAIL 矩陣 (以及 `results.json`)。此工具會自動偵測儲存庫根目錄與 Python，排除非課程筆記本 (`.venv`, `site-packages`, `translations`及 skill 範本資產) ，並預設排除 `.NET` 筆記本，且支援 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`，以及 `-Python`.
- **課程導覽.** 新增上一課/／下一課連結至 Lesson 11–15 (（先前遺漏）) 因此整門課程可雙向串接，從 00 到 18。
- **新增縮圖.** Lesson 16 和 17 的課程縮圖，以及更新後的儲存庫社群圖片 [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (現在宣傳兩個新課程及其 `aka.ms/ai-agents-beginners` URL).
- <strong>相依套件</strong> ([requirements.txt](../../requirements.txt))：新增 `foundry-local-sdk` 及 `chromadb` 供 Lesson 17 使用。

### 變更

- **主 [README.md](./README.md)** 課程表：Lesson 16 和 17 現已連結至各自的課程內容 (先前標示為「即將推出」)；儲存庫圖片更新為 `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 在逐課指南與學習路徑中新增 Lesson 16 和 17，並新增「使用冒煙測試驗證已部署的代理程式」章節。
- **[AGENTS.md](./AGENTS.md)**: 已更新課程數量/說明 (00–18)，新增冒煙測試驗證章節，並加入 Lesson 16/和 17 的範例命名示例。
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "「上一課」現在指向 Lesson 17 (先前指向 Lesson 15)，完成整個課程鏈結。
- **標準化模型參照，改用未棄用的模型.** 將所有 `gpt-4o` / `gpt-4o-mini` 課程中的參照 (文件、 `.env.example`Python/.NET 筆記本與範例) 替換為 `gpt-4.1-mini` — `gpt-4o` (所有版本) 將於 2026 年退役。第 16 課的模型路由範例保留 small/與 large 的對照，使用 `gpt-4.1-mini` (small) 和 `gpt-4.1` (large)。Python 筆記本現在會從環境變數選取模型 (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) 而非將模型名稱寫死。

### 備註與已知限制

- **冒煙測試授權.** 設定 Azure OIDC 密碼 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) 並將工作負載身分指派 **Foundry Agent Consumer** 到每個目標代理程式，或在測試多個代理程式時指派至專案範圍。工作流程身分不需要開發人員的 **Foundry User** 角色。請參閱 [tests/README.md](./tests/README.md).
- **第 17 課僅限本機.** 沒有 Foundry Responses 端點，因此不適用冒煙測試動作；請在工作站執行筆記本以進行驗證。

## [Released] — 2026-07-06

本次發行將課程遷移至 **Azure OpenAI Responses API**, 將產品名稱標準化為 **Microsoft Foundry** 和 **Microsoft Agent Framework (MAF)**, 並淘汰 GitHub Models、更新 SDK 版本，並新增有關本機模型及在 Foundry 上代管其他架構的內容。

### 新增

- <strong>遷移技能</strong> — 已安裝 [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (來自 [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) 位於 `.agents/skills/`，包含其參考資料和掃描器指令碼。
- **Foundry Local (在裝置上執行模型)** — 在 [00-course-setup/README.md](./00-course-setup/README.md) 中新增「替代提供者：Foundry Local」一節，涵蓋安裝 (`winget` / `brew`), `foundry model run`、 `foundry-local-sdk`，以及透過 `FoundryLocalManager` 與 Microsoft Agent Framework 串接 `OpenAIChatClient`.
- **代管 LangChain / 在 Microsoft Foundry 上代管 LangChain／LangGraph 代理程式** — 在 [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) 中新增一節，另附可執行範例 [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 使用 `langchain-azure-ai[hosting]` 和 `ResponsesHostServer` (該 `/responses` 通訊協定)，依據 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — 在 [15-browser-use/README.md](./15-browser-use/README.md) 中新增「真實案例：Microsoft Project Opal」一節，將 Opal 定位為企業級電腦操作代理程式，並對應至課程概念 (人機迴圈、信任/安全性、規劃、技能).
- **第二個 Lesson 02 Python 範例** — 新增 [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (請參閱「變更」— 從先前的 Semantic Kernel 筆記本遷移而來) 並在課程 README 中連結該筆記本。
- <strong>模型與提供者</strong> 一節已新增至 [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 已變更

- **Chat Completions → Responses API (Python).** 直接呼叫模型的範例已從 Chat Completions 遷移至 Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)，使用 `OpenAI` 穩定版 Azure OpenAI 的用戶端 `/openai/v1/` 端點 (否 `api_version`)。受影響的範例包括：
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — 完整的函式呼叫逐步解說 (工具結構描述已攤平為 Responses 格式，工具結果以 `function_call_output`, `max_output_tokens`等格式傳回。).
- **GitHub Models → Azure OpenAI.** GitHub Models 已棄用 (將於 **2026 年 7 月**) 退役，且不支援 Responses API。所有 GitHub Models 程式碼路徑均已轉換為 Azure OpenAI / 並在 Python 和 .NET 範例中改用 Microsoft Foundry：
  - Python：第 08 課工作流程筆記本 (`01`–`03`)，第 14 課 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET： `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + 對應 `.md` 文件，以及第 08 課 dotNET 工作流程筆記本/`.md` (`01`–`03`) 現在使用 `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` 搭配 `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** 原本的 `02-semantic-kernel.ipynb` 已改寫為使用 Microsoft Agent Framework 搭配 Azure OpenAI (Responses API) 並重新命名為 `02-python-agent-framework-azure-openai.ipynb`.
- **統一採用 `FoundryChatClient` + `as_agent`.** README 和筆記本中提及 `AzureAIProjectAgentProvider` 的程式碼，均已統一為第 01 課及架構本身範例所用的標準模式： `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` 搭配 `provider.as_agent(...)`。已更新第 02 至 14 課的 README 和筆記本 (（例如第 13 課記憶功能、所有第 14 課筆記本、 `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **產品名稱.** 已在英文內容中全面重新命名：
  - 「Azure AI Foundry」 / 「Azure AI Studio」→ **Microsoft Foundry**
  - 「Azure AI Agent Service」→ **Microsoft Foundry Agent Service**
  - (未變更：「Azure OpenAI」、「Azure AI Search」、「Azure AI Inference」及環境變數名稱。)
- <strong>相依性</strong> ([requirements.txt](../../requirements.txt)):
  - 固定版本 `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - 固定版本 `openai>=1.108.1` (Responses API 所需的最低版本).
  - 已移除 `azure-ai-inference` (僅供已遷移的 GitHub Models 範例使用).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：移除 GitHub Models 變數 (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)；新增 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`，以及選用的 `AZURE_OPENAI_API_KEY`；更新名稱為 Microsoft Foundry。
- <strong>文件</strong> — 更新 [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)，以及 [STUDY_GUIDE.md](./STUDY_GUIDE.md) 上述內容的 (設定環境變數、驗證程式碼片段、提供者指引、命名).

### 已移除

- 設定文件中的 GitHub Models 入門步驟和環境變數 (已由 Azure OpenAI / Microsoft Foundry 取代).

### 安全性 / 隱私權 (公開分享清理)

- 清除 Jupyter 筆記本執行輸出，其中暴露了真實的 **Azure 訂用帳戶 ID**, 資源群組 / 資源名稱和 Bing 連線 ID，以及開發人員的 <strong>本機檔案路徑和使用者名稱</strong>, 於：
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 已確認追蹤中的英文內容不再包含 API 金鑰、權杖、訂用帳戶 ID 或個人路徑 (此外， `GITHUB_TOKEN` 仍保留的參照是工作流程中的 GitHub Actions 權杖，以及第 11 課設定中的 GitHub MCP 伺服器 PAT——兩者皆屬合理用途，且與 GitHub Models 無關).

### 備註與已知限制

- **未執行/或編譯.** 這些是為了 API/命名正確性而更新的教學範例；並未在即時 Azure 資源上執行，而 .NET 範例也未在此環境中編譯。請使用您自己的 Microsoft Foundry / Azure OpenAI 部署進行驗證。
- **模型部署必須支援 Responses API.** 請使用例如 `gpt-4.1-mini`, `gpt-4.1`的部署，或 `gpt-5.x` 模型。較舊的模型支援 Responses 核心功能，但不支援所有功能。
- **Agent Framework 版本.** 範例以最新 MAF 為目標版本 (`>=1.10.0`)。標準的代理程式建立呼叫為 `client.as_agent(...)`；API 已根據架構發佈文件及已安裝的組建進行驗證。若固定使用不同版本，請確認方法是否可用 (`as_agent` 而非 `create_agent`).
- **第 08 課工作流程筆記本 04** 刻意保留 `AzureAIAgentClient` (來自 `agent-framework-azure-ai`) 因為它使用 Microsoft Foundry Agent Service 代管工具 (Bing grounding、程式碼解譯器)；它已採用 Responses API。
- **..NET 預設部署.** 兩個第 08 課 .NET 工作流程範例先前將特定模型寫死；現在預設使用 `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)。如果範例依賴多模態/視覺輸入，請將 `AZURE_OPENAI_DEPLOYMENT` 設為合適的模型。
- **Foundry Local** 提供與 OpenAI 相容的 **Chat Completions** 端點，供本機開發使用；如需完整的 Responses API 功能集，請使用 Azure OpenAI / Microsoft Foundry。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->