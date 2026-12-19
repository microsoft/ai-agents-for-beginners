# 變更記錄

本檔案記錄 **AI Agents for Beginners** 課程的所有重大變更。

## [Released] — 2026-12-07

### 新增

- **個人帳戶 Azure 登入指南** ，位於 [課程設定](./00-course-setup/README.md)，內容包括租用戶選取、選擇性租用戶固定、Foundry 專案存取、設定驗證及驗證問題疑難排解。
- **可執行的 Foundry 提示代理程式與 Copilot harness 範例** 新增至 Lesson 02，並附上提示、託管及其他 Microsoft 代理程式類型的比較指南。
- **選擇性遠端 A2A 相依性** 新增至 [Lesson 11](./11-agentic-protocols/README.md)，並與預設課程安裝分開，因為其工作流程筆記本示範了程序內協作。
- **修正 Lesson 08 的並行旅遊範例** 讓規劃器能獨立運作、每個串流答案都標示其執行器 ID，且指南與筆記本的扇出圖相符，並說明何時應使用循序相依性。

### 已變更

- **更新主要 README 中的課程概覽與學習指南，以及** 中的內容 [學習指南](./STUDY_GUIDE.md)，釐清 Foundry、直接使用 Azure OpenAI 及本機提供者的路徑，並連結至各課程的先備條件。
- **統一 Foundry 支援的 Python Agent Framework 筆記本驗證方式** 改用 Azure CLI 認證，並支援選擇性指定租用戶與提供可採取行動的預先檢查。未包含任何即時 Azure 設定或認證。
- **更新預設 SDK 相依性固定版本** 並在 `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **將 Lesson 11 MCP 伺服器遷移至 MCP SDK 2.x `MCPServer` API**, 更新其直接用戶端，以使用 `streamable_http_client`，並隔離 Chainlit 示範的 MCP 1.x 相依性集合。通訊協定範例示範進度與引導輸入，不再使用已棄用的伺服器啟動取樣或記錄通知。
- <strong>修正冒煙測試的授權指南</strong> 改用 Foundry Agent Consumer 作為工作負載身分，而非開發人員的 Foundry User 角色。

### 驗證與限制

- 目前根目錄與隔離的 Chainlit 相依性集合已成功解析，並使用 `pip install --dry-run`；已發布的套件索引確認固定版本的 Agent Framework、Azure 與 MCP 套件皆為最新版本。
- 六項 MCP 事件存放區測試通過。在 MCP SDK 2.3.0 上執行的迴路介面整合測試列出工具、接受引導輸入、執行全部三個伺服器工具，並收到進度回呼；並行旅遊圖也使用本機測試代理程式，在 Agent Framework Core 1.26.0 上通過測試。
- 較早的即時驗證涵蓋十個核心 Python Agent Framework 筆記本，以及 Lesson 02 的提示代理程式與 harness 範例，並有五項重點驗證測試通過。這些測試早於目前的相依性更新，因此無法證明所有筆記本都能使用目前的固定版本通過測試。
- 選擇性的 A2A 套件組合通過相依性檢查與本機用戶端建構測試。未測試遠端 A2A 互通性。
- 未對個人帳戶登入、託管 Foundry 執行、Azure 支援的筆記本執行、Lesson 08 Bing 連線工作流程及託管代理程式部署進行即時測試；Lesson 08 的工作流程則使用本機測試代理程式進行測試。
- 未新增任何即時專案設定或認證，也未變更翻譯檔案。

## [Released] — 2026-12-02

### 新增

- **Microsoft 代理程式類型概覽** 至 [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)：比較表涵蓋 Microsoft 365 Copilot 宣告式/自訂引擎代理程式，以及 Microsoft Foundry 提示、語音提示與託管代理程式；Microsoft Copilot harness (預覽版) 執行階段指南；選擇指南與三道知識檢核題。
- <strong>交叉連結</strong> 新增自 [Lesson 01](./01-intro-to-ai-agents/README.md), [和](./14-microsoft-agent-framework/README.md)至 [Lesson 16](./16-deploying-scalable-agents/README.md)，並連結至 Lesson 12 和 13 中的情境工程與記憶體內容。

### 已變更

- **Lesson 02 的服務指南** 現在使用 Microsoft Foundry Agent Service (先前稱為 Azure AI Agent Service)，移除一概標示為公開預覽的說法，並區分課程的 V2 堆疊與舊版 thread/run SDK 範例，並連結至目前文件。
- **Lesson 16 的託管指南** 現在區分在託管代理程式中自行負責協調，與在提示代理程式中由 Foundry 管理協調。Microsoft Copilot harness 預覽版不建議用於正式工作負載。
- <strong>依據最新來源修正的內容</strong> 包括將 Work IQ Dev Tools 列為受支援 Microsoft 365 宣告式代理程式情境的建議專業程式碼路徑，以及 Copilot Studio 可從標準 harness 代理程式建立 harness 支援代理程式的選項。

### 備註與已知限制

- Foundry 宣告式工作流程預覽版 (預覽版) 已於 **2026 年 12 月 1 日**; 停止提供；概覽改為指向 Microsoft Agent Framework 的程式碼式協調與遷移指南。
- 來源檢查日期： **2026 年 12 月 2 日**. 程式碼範例、筆記本、相依性與 CI 均未變更。翻譯及翻譯後的圖片將在合併後交由 Co-op Translator 處理。

## [Released] — 2026-07-14

此版本讓課程不再使用兩個新近遭棄用的模型，將剩餘 Lesson 筆記本遷移至穩定版 Microsoft Agent Framework API，並使用即時 Microsoft Foundry 部署驗證 Python 筆記本。

### 已變更

- **不再使用已棄用的模型 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** 兩者 `gpt-4.1` 與 `gpt-4.1-mini` 現已棄用 (公布的停用日期為 **2026 年 10 月 14 日**)。已將課程中所有相關參照 (文件、 `.env.example`、Python/.NET 筆記本與範例) 替換為未遭棄用的 `gpt-5-mini`。Lesson 16 的模型路由範例保留了簡短的/大型對照，使用 `gpt-5-nano` (小型) 與 `gpt-5-mini` (大型)。第三方隨附檔案 ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))、歷史版 GitHub Models 文字，以及 `azure-openai-to-responses` 技能的功能說明則刻意維持不變。
- **Lesson 14 交接筆記本已遷移至穩定版 API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) 現在使用 `agent_framework.orchestrations.HandoffBuilder` 進行 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`式串流，並 `FoundryChatClient` (取代已移除的 1.0 之前 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` 符號).
- **Lesson 14 人機互動筆記本已遷移至穩定版 API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) 現在透過 `ctx.request_info(...)` + `@response_handler` (暫停，以取代已移除的 `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)，使用 `WorkflowBuilder(start_executor=..., output_executors=[...])`建置，透過 `default_options={"response_format": ...}`處理結構化輸出，並使用指令碼化答案，讓筆記本能在無人值守的情況下執行 (不會阻塞 `input()`).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：將模型部署名稱改為 `gpt-5-mini`；新增 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 路由) 以及先前遺漏的 `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 瀏覽器使用).
- <strong>相依性</strong> ([requirements.txt](../../requirements.txt))：固定 `agent-framework`, `agent-framework-foundry`和 `agent-framework-openai` 至 `~=1.10.0` 以取得一致且經驗證的版本組合 (1.11.0 對這些課程使用的介面推出了實驗性重大變更).

### 備註與已知限制

- **已使用即時 Microsoft Foundry 驗證.** Python 筆記本以無頭模式搭配 `nbconvert` 執行，並使用 Microsoft Foundry 專案及 `gpt-5-mini` (與 `gpt-5-nano` 作為 Lesson 16 路由)。請在自己的專案中部署相當的未遭棄用模型；筆記本會從 `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **部分課程仍需要額外資源.** Lesson 05 需要 Azure AI Search；Lesson 08 的 Bing grounding 工作流程 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) 需要 Bing 連線與 Microsoft Foundry Agent Service 託管工具；Lesson 13 的 (Cognee) 以及 Lesson 17 的 (Foundry Local) 則需要各自的執行階段。

## [Released] — 2026-07-13

此版本新增兩堂課，補完部署脈絡——將代理程式擴展至 Microsoft Foundry，以及精簡至單一工作站——另外還新增冒煙測試管線、更新課程導覽、新增學習者技能並更新品牌識別。

### 新增

- **Lesson 16 — 使用 Microsoft Foundry 部署可擴展代理程式.** 新課程 [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) 及可執行的筆記本 [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) 用來建置正式環境的客戶支援代理程式 (工具、RAG、記憶體、模型路由、回應快取、人工核准、評估閘門與 OpenTelemetry 追蹤)，並附有開發/部署/執行階段 Mermaid 圖、知識檢核、作業與挑戰。
- **Lesson 17 — 使用 Foundry Local 與 Qwen 建立本機 AI 代理程式.** 新課程 [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) 及筆記本 [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) 用來建置完全在裝置上運作的工程助理 (透過 Foundry Local 使用 Qwen 函式呼叫、沙箱化檔案工具、使用 Chroma 的本機 RAG、選用的本機 MCP)，並附有僅限本機的 / 本機 RAG / 工具呼叫圖、知識檢核、作業與挑戰。
- **冒煙測試管線.** 新增 [AI 冒煙測試](https://github.com/marketplace/actions/ai-smoke-test) 工作流程 [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) 以及各課程的目錄，位於 [tests/](./tests/README.md) ，涵蓋 Lesson 01、04、05 和 16 中可部署的代理程式，並提供索引 README，將每個目錄對應至其課程與託管代理程式名稱。Lesson 16 新增「使用冒煙測試驗證已部署的代理程式」一節；Lesson 01/04/和 05 則新增選用的冒煙測試參照。
- **學習者技能.** 在 `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (下新增 Agent Skills，整理 Lesson 16 和 17 的指南)，以及 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (說明如何使用即時 Microsoft Foundry / Azure OpenAI 設定來驗證筆記本範例).
- **筆記本驗證執行工具.** 新增 [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ，可使用 `nbconvert` 執行所有 Python 筆記本的無頭測試，並輸出 PASS/FAIL 對照表 (以及 `results.json`)。它會自動偵測儲存庫根目錄與 Python，排除非課程筆記本 (`.venv`, `site-packages`, `translations`及技能範本資產) ，並 `.NET` 預設納入筆記本，也支援 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`和 `-Python`.
- **課程導覽.** 新增了上一課/與 Lesson 11–15 的下一課連結 (（先前遺漏）) 讓整個課程能以 00 → 18 雙向串接。
- **新增縮圖.** 新增 Lesson 16 和 17 的課程縮圖，並更新儲存庫社群圖片 [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (現在展示兩堂新課程與 `aka.ms/ai-agents-beginners` URL).
- <strong>相依性</strong> ([requirements.txt](../../requirements.txt))：新增 `foundry-local-sdk` 與 `chromadb` 供 Lesson 17 使用。

### 已變更

- **主 [README.md](./README.md)** 課程表：Lesson 16 和 17 現在連結至其課程內容 (先前標示為「即將推出」)；儲存庫圖片已更新至 `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 已將 Lesson 16 和 17 加入逐課指南與學習路徑，並新增「使用冒煙測試驗證已部署的代理程式」一節。
- **[AGENTS.md](./AGENTS.md)**: 已更新課程數量/說明 (00–18)，新增冒煙測試驗證一節，以及 Lesson 16/和 17 的範例命名方式。
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "「上一課」現在指向 Lesson 17 (原先指向 Lesson 15)，完成課程串接。
- **將模型參照統一為未淘汰的模型.** 將所有 `gpt-4o` / `gpt-4o-mini` 參照替換為整個課程中的新參照 (文件、 `.env.example`、Python/.NET 筆記本和範例) 改用 `gpt-4.1-mini` — `gpt-4o` (所有版本) 將於 2026 年停止支援。第 16 課的模型路由範例保留了小型/大型模型的對照，使用 `gpt-4.1-mini` (小型) 和 `gpt-4.1` (大型)。Python 筆記本現在會從環境變數選取模型 (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) 而非將模型名稱寫死。

### 注意事項與已知限制

- **授權冒煙測試.** 設定 Azure OIDC 密鑰 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) 並將工作負載身分指派給 **Foundry Agent Consumer** 角色至每個目標代理程式；若要測試多個代理程式，也可以在專案範圍指派。工作流程身分不需要開發人員的 **Foundry User** 角色。請參閱 [測試/README.md](./tests/README.md).
- **第 17 課僅限本機執行.** 此課程沒有 Foundry Responses 端點，因此不適用冒煙測試動作；請在工作站上執行筆記本進行驗證。

## [Released] — 2026-07-06

此版本將課程遷移至 **Azure OpenAI Responses API**, 將產品名稱統一為 **Microsoft Foundry** 和 **Microsoft Agent Framework (MAF)**, 淘汰 GitHub Models、更新 SDK 版本，並新增本機模型及在 Foundry 上託管其他框架的內容。

### 新增

- <strong>遷移技能</strong> — 安裝了 [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (，來源為 [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ，位於 `.agents/skills/`，包含其參考資料和掃描器指令碼。
- **Foundry Local (在裝置上執行模型)** — 在 [00-course-setup/README.md](./00-course-setup/README.md) 新增「替代提供者：Foundry Local」章節，涵蓋安裝 (`winget` / `brew`), `foundry model run`、 `foundry-local-sdk`，以及透過 `FoundryLocalManager` 與 Microsoft Agent Framework 串接。 `OpenAIChatClient`.
- **在 Microsoft Foundry 上託管 LangChain / 和 LangGraph 代理程式** — 在 [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) 新增章節和可執行範例 [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 使用 `langchain-azure-ai[hosting]` 和 `ResponsesHostServer` (此 `/responses` 通訊協定)，並以 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — 在 [15-browser-use/README.md](./15-browser-use/README.md) 新增「實際案例：Microsoft Project Opal」章節，將 Opal 定位為企業級電腦操作代理程式，並對應至課程概念 (人在迴圈中、信任/安全性、規劃、Skills).
- **第 02 課的第二個 Python 範例** — 新增 [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (請參閱「變更」— 從先前的 Semantic Kernel 筆記本遷移而來) 並在課程 README 中加入連結。
- <strong>模型與提供者</strong> 新增至 [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 變更

- **Chat Completions → Responses API (Python).** 直接呼叫模型的範例已從 Chat Completions 遷移至 Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)，使用 `OpenAI` 用戶端搭配穩定版 Azure OpenAI `/openai/v1/` 端點 (的範例。受影響的範例包括： `api_version`)。受影響的範例包括：
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — 完整的函式呼叫教學 (工具結構描述已簡化為 Responses 格式，工具結果則以 `function_call_output`, `max_output_tokens`等格式傳回。).
- **GitHub Models → Azure OpenAI.** GitHub Models 已棄用 (並將於 **2026 年 7 月**) 停止支援，且不支援 Responses API。所有 GitHub Models 程式碼路徑均已轉換為 Azure OpenAI / Microsoft Foundry，涵蓋 Python 和 .NET 範例：
  - Python：第 08 課工作流程筆記本 (`01`–`03`)，第 14 課 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET： `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` 及其搭配的 `.md` 文件，以及第 08 課 dotNET 工作流程筆記本/`.md` (`01`–`03`) 現在皆使用 `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` 搭配 `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** 先前的 `02-semantic-kernel.ipynb` 已改寫為使用 Microsoft Agent Framework 搭配 Azure OpenAI (Responses API) 並重新命名為 `02-python-agent-framework-azure-openai.ipynb`.
- **統一採用 `FoundryChatClient` + `as_agent`.** README 和筆記本程式碼中提及 `AzureAIProjectAgentProvider` 的部分，均已統一為第 01 課和框架本身範例所使用的標準模式： `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` 搭配 `provider.as_agent(...)`。已更新第 02 至 14 課的 README 和筆記本 (例如第 13 課的記憶功能、第 14 課的所有筆記本、 `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **產品命名.** 已在英文內容中全面更名：
  - 「Azure AI Foundry」 / 「Azure AI Studio」→ **Microsoft Foundry**
  - 「Azure AI Agent Service」→ **Microsoft Foundry Agent Service**
  - (維持不變：「Azure OpenAI」、「Azure AI Search」、「Azure AI Inference」及環境變數名稱。)
- <strong>相依性</strong> ([requirements.txt](../../requirements.txt)):
  - 已固定版本 `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - 已固定版本 `openai>=1.108.1` (為 Responses API 所需的最低版本).
  - 已移除 `azure-ai-inference` (此項目僅用於已遷移的 GitHub Models 範例).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：移除了 GitHub Models 變數 (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)；新增 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`和選用的 `AZURE_OPENAI_API_KEY`；更新名稱以使用 Microsoft Foundry。
- <strong>文件</strong> — 已更新 [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)和 [STUDY_GUIDE.md](./STUDY_GUIDE.md) ，以配合上述內容 (設定環境變數、驗證程式碼片段、提供者指引及命名).

### 已移除

- 設定文件中的 GitHub Models 入門步驟和環境變數 (由 Azure OpenAI / Microsoft Foundry 取代).

### 安全性 / 隱私權 (公開分享內容清理)

- 清除了 Jupyter 筆記本的執行輸出，其中曾洩漏真實的 **Azure 訂用帳戶 ID**, 資源群組 / 資源名稱和 Bing 連線 ID，以及開發人員的 <strong>本機檔案路徑和使用者名稱</strong>, ，出現在：
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 已確認受追蹤的英文內容中不再包含 API 金鑰、權杖、訂用帳戶 ID 或個人路徑 (其中 `GITHUB_TOKEN` 仍保留的參照為工作流程中的 GitHub Actions 權杖，以及第 11 課設定中的 GitHub MCP 伺服器 PAT；兩者皆屬合理用途，且與 GitHub Models 無關).

### 注意事項與已知限制

- **未執行/未編譯.** 這些是為了更新 API/和命名正確性而更新的教學範例；並未在即時 Azure 資源上執行，且此環境中未編譯 .NET 範例。請使用自己的 Microsoft Foundry / Azure OpenAI 部署進行驗證。
- **模型部署必須支援 Responses API.** 請使用例如 `gpt-4.1-mini`, `gpt-4.1`的部署，或使用 `gpt-5.x` 模型。較舊的模型支援 Responses 的核心功能，但不支援所有功能。
- **代理程式框架版本.** 範例以最新的 MAF 為目標 (`>=1.10.0`)。標準的代理程式建立呼叫為 `client.as_agent(...)`；已根據框架發佈的文件和安裝版本驗證 API。若指定其他版本，請確認方法是否可用 (`as_agent` 與 `create_agent`).
- **第 08 課工作流程筆記本 04** 刻意保留 `AzureAIAgentClient` (來自 `agent-framework-azure-ai`) ，因為它使用 Microsoft Foundry Agent Service 託管工具 (Bing grounding、程式碼解譯器)；它本身已採用 Responses API。
- **..NET 預設部署.** 先前有兩個第 08 課 dotNET 工作流程範例將特定模型寫死；現在預設使用 `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)。如果範例使用多模態/視覺輸入，請將 `AZURE_OPENAI_DEPLOYMENT` 設定為合適的模型。
- **Foundry Local** 提供與 OpenAI 相容的 **Chat Completions** 端點，適用於本機開發；如需完整的 Responses API 功能集，請使用 Azure OpenAI / Microsoft Foundry。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->