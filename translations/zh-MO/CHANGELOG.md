# 更新日誌

所有值得注意的 **AI Agents for Beginners** 課程變更均記錄於此文件中。

## [Released] — 2026-12-07

### 新增

- **個人帳戶 Azure 登入指引** 於 [課程設定](./00-course-setup/README.md)中，包括租用戶選擇、可選的租用戶指定、Foundry 專案存取、設定驗證及驗證疑難排解。
- **可執行的 Foundry 提示詞代理及 Copilot harness 範例** 已加入第 02 課，並附有提示詞、託管及其他 Microsoft 代理類型的比較指引。
- **可選的遠端 A2A 相依套件** 於 [第 11 課](./11-agentic-protocols/README.md)中與預設課程安裝分開，因為其工作流程 notebook 示範的是程序內協作。
- **修正第 08 課的並行旅遊範例** 使規劃器獨立運作、每個串流回答均以執行器 ID 標示，並使指南與 notebook 的扇出圖一致，以及說明何時使用順序相依關係。

### 變更

- <strong>更新課程概覽及學習指引</strong> 於主要 README 及 [學習指南](./STUDY_GUIDE.md)中，釐清 Foundry、直接使用 Azure OpenAI 及本機提供者的路徑，並連結至各課的先修要求。
- **統一由 Foundry 支援的 Python Agent Framework notebook 驗證方式** 採用 Azure CLI 憑證，支援可選的租用戶指定及可供採取行動的執行前檢查。不包含實際 Azure 設定或憑證。
- **更新預設 SDK 相依套件的固定版本** 並另行記錄可選的 A2A 介接器及 SDK，見 `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **將第 11 課的 MCP 伺服器遷移至 MCP SDK 2.x `MCPServer` API**, 更新其直接用戶端以配合 `streamable_http_client`，並隔離 Chainlit 示範的 MCP 1.x 相依套件組。協定範例示範進度及資訊徵詢功能，不使用已棄用的伺服器發起取樣或日誌通知。
- <strong>修正冒煙測試授權指引</strong> 工作負載身分應使用 Foundry Agent Consumer，而非開發者的 Foundry User 角色。

### 驗證及限制

- 目前根目錄及隔離的 Chainlit 相依套件組均已使用 `pip install --dry-run`成功解析；已發佈的套件索引確認固定的 Agent Framework、Azure 及 MCP 版本均為最新版本。
- 六項 MCP 事件儲存測試已通過。使用 MCP SDK 2.3.0 的回送整合測試列出了工具、接受了資訊徵詢、執行了全部三個伺服器工具並收到進度回呼；並行旅遊圖亦使用本機測試代理在 Agent Framework Core 1.26.0 上通過測試。
- 較早前的實際環境驗證涵蓋十個核心 Python Agent Framework notebook，以及第 02 課的提示詞代理和 harness 範例，並通過五項針對性驗證測試。該驗證早於目前的相依套件更新，不能證明每個 notebook 均能以目前固定版本通過測試。
- 可選的 A2A 套件組合通過相依性檢查及本機用戶端建構測試。未測試遠端 A2A 互通性。
- 個人帳戶登入、託管 Foundry 執行、由 Azure 支援的 notebook 執行、第 08 課的 Bing 連線工作流程及託管代理部署均未經實際環境測試；第 08 課的工作流程已使用本機測試代理測試。
- 沒有加入實際專案設定或憑證，亦沒有修改翻譯檔案。

## [Released] — 2026-12-02

### 新增

- **Microsoft 代理類型概覽** 於 [第 02 課](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)中：Microsoft 365 Copilot 宣告式代理/自訂引擎代理，以及 Microsoft Foundry 提示詞、語音提示詞及託管代理的比較表；Microsoft Copilot harness (預覽版) 執行階段指引；選擇指南及三條知識測驗題。
- <strong>交叉連結</strong> 由 [第 01 課](./01-intro-to-ai-agents/README.md), [第 14 課](./14-microsoft-agent-framework/README.md)及 [第 16 課](./16-deploying-scalable-agents/README.md)提供，另有第 12 及 13 課中關於情境工程及記憶的連結。

### 變更

- **第 02 課服務指引** 現使用 Microsoft Foundry Agent Service (前稱 Azure AI Agent Service)，移除一概視為公開預覽版的說明，區分課程的 V2 技術堆疊與舊版 thread/run SDK 範例，並連結至最新文件。
- **第 16 課託管指引** 現區分託管代理自行負責協調與提示詞代理由 Foundry 管理協調的方式。不建議在正式工作負載中使用 Microsoft Copilot harness 預覽版。
- <strong>依據最新資料作出的修正</strong> 包括將 Work IQ Dev Tools 列為支援的 Microsoft 365 宣告式代理情境中建議的專業程式開發路徑，以及 Copilot Studio 從標準 harness 代理建立由 harness 驅動的代理的選項。

### 備註及已知限制

- Foundry 宣告式工作流程 (預覽版) 已於 **2026 年 12 月 1 日**; 停用；概覽提供 Microsoft Agent Framework 程式碼協調及遷移指引。
- 資料來源查核日期： **2026 年 12 月 2 日**. 程式碼範例、notebook、相依套件及 CI 均無變更。翻譯及已翻譯圖片留待合併後由 Co-op Translator 處理。

## [Released] — 2026-07-14

此版本將課程遷離兩個新近棄用的模型，把餘下課程的 notebook 遷移至穩定版 Microsoft Agent Framework API，並針對實際 Microsoft Foundry 部署驗證 Python notebook。

### 變更

- **遷離已棄用的模型 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** 兩者： `gpt-4.1` 及 `gpt-4.1-mini` 現已棄用 (公佈的停用日期為 **2026 年 10 月 14 日**)。已將課程中所有引用 (文件、 `.env.example`、Python/.NET notebook 及範例) 替換為未棄用的 `gpt-5-mini`。第 16 課的模型路由範例保留小型/大型模型的對比，使用 `gpt-5-nano` (小型) 及 `gpt-5-mini` (大型)。隨附的第三方檔案 ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))、歷史 GitHub Models 文字及 `azure-openai-to-responses` 技能的功能說明均刻意保持不變。
- **第 14 課交接 notebook 已遷移至穩定版 API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) 現使用 `agent_framework.orchestrations.HandoffBuilder` 配合 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`的串流，以及 `FoundryChatClient` (取代已移除的 1.0 版之前的 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` 符號).
- **第 14 課人工參與迴圈 notebook 已遷移至穩定版 API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) 現透過以下方式暫停： `ctx.request_info(...)` + `@response_handler` (取代已移除的 `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)；以以下方式建構： `WorkflowBuilder(start_executor=..., output_executors=[...])`；透過以下方式處理結構化輸出： `default_options={"response_format": ...}`；並使用預設腳本回答，讓 notebook 可無人值守執行 (不會阻塞於 `input()`).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：將模型部署名稱改為 `gpt-5-mini`；新增 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (第 16 課路由) 及先前缺少的 `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (第 15 課瀏覽器使用).
- <strong>相依套件</strong> ([requirements.txt](../../requirements.txt))：將 `agent-framework`, `agent-framework-foundry`及 `agent-framework-openai` 固定為 `~=1.10.0` ，組成相互一致且經驗證的版本組合 (1.11.0 對這些課程使用的介面引入了實驗性的破壞性變更).

### 備註及已知限制

- **已針對實際 Microsoft Foundry 環境驗證.** Python notebook 已使用 `nbconvert` 以無介面模式執行，對象為使用以下模型的 Microsoft Foundry 專案： `gpt-5-mini` (及 `gpt-5-nano` 用於第 16 課路由)。請在自己的專案中部署同等且未棄用的模型；notebook 從以下位置讀取部署名稱： `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **部分課程仍需要額外資源.** 第 05 課需要 Azure AI Search；第 08 課的 Bing 接地工作流程 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) 需要 Bing 連線及 Microsoft Foundry Agent Service 託管工具；第 13 課 (Cognee) 及第 17 課 (Foundry Local) 需要各自的執行環境。

## [Released] — 2026-07-13

此版本新增兩課，涵蓋完整部署範圍：向上擴展至 Microsoft Foundry，以及向下部署至單一工作站；同時新增冒煙測試管線、更新課程導覽、新增學習者技能並更新品牌形象。

### 新增

- **第 16 課 — 使用 Microsoft Foundry 部署可擴展代理.** 新課程 [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) 及可執行 notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ，用以建構正式環境客戶支援代理 (工具、RAG、記憶、模型路由、回應快取、人工核准、評估關卡及 OpenTelemetry 追蹤)，並附有開發/部署/執行階段的 Mermaid 圖、知識測驗、作業及挑戰。
- **第 17 課 — 使用 Foundry Local 及 Qwen 建立本機 AI 代理.** 新課程 [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) 及 notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) ，用以建構完全在裝置上運作的工程助理 (透過 Foundry Local 進行 Qwen 函式呼叫、沙盒檔案工具、使用 Chroma 的本機 RAG、可選的本機 MCP)，並附有純本機 / 本機 RAG / 工具呼叫圖、知識測驗、作業及挑戰。
- **冒煙測試管線.** 新增 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 工作流程 [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) 以及以下位置的各課目錄： [tests/](./tests/README.md) ，適用於第 01、04、05 及 16 課的可部署代理，並附有索引 README，將每個目錄對應至其課程及託管代理名稱。第 16 課新增「使用冒煙測試驗證已部署代理」章節；第 01/04/05 課新增可選的冒煙測試指引。
- **學習者技能.** 以下位置新增 Agent Skills： `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (封裝第 16 及 17 課的指引)，以及 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (如何針對實際 Microsoft Foundry / Azure OpenAI 設定驗證 notebook 範例).
- **Notebook 驗證執行器.** 新增 [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ，使用以下工具以無介面模式執行所有 Python notebook： `nbconvert` ，並輸出 PASS/FAIL 矩陣 (另加 `results.json`)。它會自動偵測儲存庫根目錄及 Python，預設排除非課程 notebook (`.venv`, `site-packages`, `translations`、技能範本資產) 及 `.NET` notebook，並支援 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`及 `-Python`.
- **課程導覽.** 新增上一課/下一課連結至第 11–15 課 (先前缺少) 使整個課程從 00 → 18 在兩個方向均連接起來。
- **新縮圖.** 第 16 及 17 課的課程縮圖，以及更新的儲存庫社交分享圖片 [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (現宣傳兩個新課程及 `aka.ms/ai-agents-beginners` 網址).
- <strong>相依套件</strong> ([requirements.txt](../../requirements.txt))：新增 `foundry-local-sdk` 及 `chromadb` 供第 17 課使用。

### 變更

- **主要 [README.md](./README.md)** 課程表：第 16 及 17 課現已連結至其內容 (先前顯示為「即將推出」)；儲存庫圖片已更新為 `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 在逐課指南及學習路徑中加入第 16 及 17 課，並新增「使用冒煙測試驗證已部署代理」章節。
- **[AGENTS.md](./AGENTS.md)**: 更新課程數量/說明 (00–18)，新增冒煙測試驗證章節，並加入第 16/17 課的範例命名示例。
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "上一課」現指向第 17 課 (原為第 15 課)，完成課程連結。
- **將模型參照統一為未棄用的模型.** 將所有 `gpt-4o` / `gpt-4o-mini` 參照替換為課程中 (的文件、 `.env.example`Python/.NET 筆記本和範例) 為 `gpt-4.1-mini` — `gpt-4o` (所有版本) 將於 2026 年退役。第 16 課的模型路由範例保留小型模型與大型模型的/大型模型對比，使用 `gpt-4.1-mini` (小型模型) 及 `gpt-4.1` (大型模型)。Python 筆記本現在會從環境變數選取模型 (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) 而非將模型名稱寫死。

### 備註及已知限制

- **冒煙測試授權.** 設定 Azure OIDC 密碼 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) 並將工作負載身分指派 **Foundry Agent Consumer** 給每個目標代理程式；若要測試多個代理程式，亦可在專案層級指派。工作流程身分不需要開發人員的 **Foundry User** 角色。請參閱 [測試/README.md](./tests/README.md).
- **第 17 課僅限本機使用.** 此課程沒有 Foundry Responses 端點，因此不適用冒煙測試動作；請在工作站上執行筆記本以作驗證。

## [Released] — 2026-07-06

此版本將課程遷移至 **Azure OpenAI Responses API**, 統一產品命名為 **Microsoft Foundry** 及 **Microsoft Agent Framework (MAF)**, ，並淘汰 GitHub Models、更新 SDK 版本，以及新增有關本機模型和在 Foundry 上託管其他架構的內容。

### 新增內容

- <strong>遷移技能</strong> — 已安裝 [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (，來自 [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ，位於 `.agents/skills/`，包括其參考資料和掃描器指令碼。
- **Foundry Local (在裝置上執行模型)** — 在 [00-course-setup/README.md](./00-course-setup/README.md) 新增「替代提供者：Foundry Local」一節，涵蓋安裝 (`winget` / `brew`), `foundry model run`、 `foundry-local-sdk`，以及透過 `FoundryLocalManager` 連接至 Microsoft Agent Framework `OpenAIChatClient`.
- **在 Microsoft Foundry 上託管 LangChain / 和 LangGraph 代理程式** — 在 [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) 新增一節，另附可執行範例 [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 使用 `langchain-azure-ai[hosting]` 及 `ResponsesHostServer` (的 `/responses` 通訊協定)，內容根據 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — 在 [15-browser-use/README.md](./15-browser-use/README.md) 新增「真實世界範例：Microsoft Project Opal」一節，將 Opal 定位為企業級電腦操作代理程式，並對應至課程概念 (人機迴圈、信任/安全性、規劃、Skills).
- **第二個 Lesson 02 Python 範例** — 新增 [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (請參閱「已變更」— 從先前的 Semantic Kernel 筆記本遷移而來) ，並在課程 README 中加入連結。
- <strong>模型與提供者</strong> 一節已新增至 [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 已變更

- **Chat Completions → Responses API (Python).** 直接呼叫模型的範例已從 Chat Completions 遷移至 Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)，使用 `OpenAI` 用戶端連接至穩定版 Azure OpenAI `/openai/v1/` 端點 (，不含 `api_version`)。受影響的範例包括：
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — 完整的函式呼叫逐步教學 (工具結構描述已轉換為 Responses 格式，工具結果會以 `function_call_output`, `max_output_tokens`等格式傳回。).
- **GitHub Models → Azure OpenAI.** GitHub Models 已棄用 (，並將於 **2026 年 7 月**) 退役，且不支援 Responses API。所有 GitHub Models 程式碼路徑均已轉換為 Azure OpenAI / ，適用於 Python 和 .NET 範例：
  - Python：第 08 課工作流程筆記本 (`01`–`03`)，以及第 14 課 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET： `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` 和配套的 `.md` 文件，以及第 08 課 dotNET 工作流程筆記本/`.md` (`01`–`03`) 現在使用 `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` 及 `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** 先前的 `02-semantic-kernel.ipynb` 已重寫為使用 Microsoft Agent Framework 和 Azure OpenAI (Responses API) ，並重新命名為 `02-python-agent-framework-azure-openai.ipynb`.
- **統一採用 `FoundryChatClient` + `as_agent`.** README 和筆記本程式碼中引用 `AzureAIProjectAgentProvider` 的部分，已統一為第 01 課及架構本身範例所採用的標準模式： `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` 搭配 `provider.as_agent(...)`。已在第 02 至 14 課的 README 和筆記本中更新 (例如第 13 課的記憶體功能，以及第 14 課的所有筆記本； `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **產品命名.** 已在英文內容中全面重新命名：
  - 「Azure AI Foundry」 / 「Azure AI Studio」→ **Microsoft Foundry**
  - 「Azure AI Agent Service」→ **Microsoft Foundry Agent Service**
  - (「Azure OpenAI」、「Azure AI Search」、「Azure AI Inference」及環境變數名稱維持不變。)
- <strong>相依項目</strong> ([requirements.txt](../../requirements.txt)):
  - 已固定版本 `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - 已固定版本 `openai>=1.108.1` (Responses API 所需的最低版本).
  - 已移除 `azure-ai-inference` (僅供已遷移的 GitHub Models 範例使用).
- <strong>環境設定</strong> ([.env.example](../../.env.example))：已移除 GitHub Models 變數 (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)；新增 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`及選用的 `AZURE_OPENAI_API_KEY`；已更新為 Microsoft Foundry 命名。
- <strong>文件</strong> — 已更新 [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)及 [STUDY_GUIDE.md](./STUDY_GUIDE.md) 以涵蓋上述 (設定環境變數、驗證程式碼片段、提供者指引及命名).

### 已移除

- 設定文件中的 GitHub Models 入門步驟和環境變數 (，由 Azure OpenAI / Microsoft Foundry).

### 安全性 / 私隱 (公開分享清理)

- 已清除 Jupyter 筆記本的執行輸出，其中曾洩漏真實的 **Azure 訂用帳戶 ID**, 資源群組、 / 資源名稱和 Bing 連線 ID，以及開發人員的 <strong>本機檔案路徑和使用者名稱</strong>, ，涉及：
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 已確認受追蹤的英文內容中不再包含 API 金鑰、權杖、訂用帳戶 ID 或個人路徑 (仍保留的 `GITHUB_TOKEN` 參照包括工作流程中的 GitHub Actions 權杖，以及第 11 課設定中的 GitHub MCP 伺服器 PAT；兩者均為合理用途，且與 GitHub Models 無關).

### 備註及已知限制

- **未執行/或編譯.** 這些是為教學用途而更新 API/命名正確性的範例；未有在即時 Azure 資源上執行，而 .NET 範例亦未在此環境中編譯。請使用你自己的 Microsoft Foundry / Azure OpenAI 部署進行驗證。
- **模型部署必須支援 Responses API.** 請使用例如 `gpt-4.1-mini`, `gpt-4.1`的部署，或使用 `gpt-5.x` 模型。較舊的模型支援 Responses 的核心功能，但並非所有功能。
- **代理程式架構版本.** 範例使用最新的 MAF (`>=1.10.0`)。標準的代理程式建立呼叫為 `client.as_agent(...)`；API 已根據架構發布的文件及已安裝版本進行驗證。若固定使用其他版本，請確認方法是否可用 (`as_agent` ，而非 `create_agent`).
- **第 08 課工作流程筆記本 04** 刻意保留 `AzureAIAgentClient` (，來自 `agent-framework-azure-ai`) ，因為它使用 Microsoft Foundry Agent Service 託管工具 (Bing grounding、程式碼解譯器)；它已使用 Responses API。
- **..NET 預設部署.** 兩個第 08 課 .NET 工作流程範例先前將特定模型寫死；現在預設使用 `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)。若範例使用多模態/視覺輸入，請將 `AZURE_OPENAI_DEPLOYMENT` 設為合適的模型。
- **Foundry Local** 提供與 OpenAI 相容的 **Chat Completions** 端點，適用於本機開發；如需完整的 Responses API 功能集，請使用 Azure OpenAI / Microsoft Foundry。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->