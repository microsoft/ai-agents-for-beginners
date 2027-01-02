# 更新日志

对以下内容的所有重要变更 **AI Agents for Beginners** 课程均记录在此文件中。

## [Released] — 2026-12-07

### 新增

- **个人账户 Azure 登录指南** 位于 [课程设置](./00-course-setup/README.md)，其中包括租户选择、可选的租户固定、Foundry 项目访问、设置验证和身份验证故障排除。
- **可运行的 Foundry 提示代理和 Copilot harness 示例** 位于第 02 课，并提供比较提示代理、托管代理及其他 Microsoft 代理类型的指南。
- **可选的远程 A2A 依赖项** 位于 [第 11 课](./11-agentic-protocols/README.md)，并与默认课程安装分开，因为其工作流笔记本演示了进程内协作。
- **更正第 08 课的并发旅行示例** 使规划器能够独立运行，为每个流式回答标注其执行器 ID，并使指南与笔记本的扇出图一致，同时说明何时应使用顺序依赖关系。

### 变更

- <strong>更新课程概览和学习指南</strong> 主 README 和 [学习指南](./STUDY_GUIDE.md)，阐明 Foundry、直接 Azure OpenAI 和本地提供程序路径，并链接到课程先修内容。
- **标准化 Foundry 支持的 Python Agent Framework 笔记本的身份验证** 使用 Azure CLI 凭据，并支持可选的租户定位和实用的预检。未包含实时 Azure 设置或凭据。
- **更新默认 SDK 依赖项固定版本** 并在 `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **将第 11 课 MCP 服务器迁移到 MCP SDK 2.x `MCPServer` API**, ，并 `streamable_http_client`，同时隔离 Chainlit 演示所需的 MCP 1.x 依赖项集。协议示例演示进度和信息收集，不使用已弃用的服务器发起采样或日志通知。
- <strong>更正冒烟测试授权指南</strong> 将工作负载身份的角色设为 Foundry Agent Consumer，而非开发者的 Foundry User 角色。

### 验证和限制

- 当前根目录和隔离的 Chainlit 依赖项集已成功解析，使用 `pip install --dry-run`；已发布的软件包索引确认固定的 Agent Framework、Azure 和 MCP 版本均为最新版本。
- 六项 MCP 事件存储测试通过。在 MCP SDK 2.3.0 上运行的环回集成测试列出了工具、接受了信息收集、运行了全部三个服务器工具，并收到了进度回调；并发旅行图也通过了使用本地测试代理在 Agent Framework Core 1.26.0 上的测试。
- 此前的实时验证涵盖了十个核心 Python Agent Framework 笔记本，以及第 02 课的提示代理和 harness 示例，五项针对身份验证的测试也全部通过。这些验证早于当前依赖项更新，并不能证明每个笔记本都能在当前固定版本下通过。
- 可选的 A2A 软件包组合通过了依赖项检查和本地客户端构建测试。未测试远程 A2A 互操作性。
- 未对个人账户登录、托管 Foundry 执行、基于 Azure 的笔记本运行、第 08 课的 Bing 连接工作流以及托管代理部署进行实时测试；第 08 课的工作流使用本地测试代理进行了测试。
- 未添加实时项目设置或凭据，也未更改翻译文件。

## [Released] — 2026-12-02

### 新增

- **Microsoft 代理类型概览** 位于 [第 02 课](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)：比较表涵盖 Microsoft 365 Copilot 声明式/自定义引擎代理，以及 Microsoft Foundry 提示代理、语音提示代理和托管代理；Microsoft Copilot harness (预览版) 运行时指南；选择指南和三个知识检查问题。
- <strong>交叉链接</strong> 来自 [第 01 课](./01-intro-to-ai-agents/README.md), [第 14 课](./14-microsoft-agent-framework/README.md)，以及 [第 16 课](./16-deploying-scalable-agents/README.md)，并链接到第 12 和第 13 课中的上下文工程与记忆内容。

### 变更

- **第 02 课的服务指南** 现使用 Microsoft Foundry Agent Service (原名 Azure AI Agent Service)，删除了笼统的公开预览声明，区分课程使用的 V2 技术栈与旧版 thread/run SDK 示例，并链接到当前文档。
- **第 16 课的托管指南** 现在区分托管代理中的自有编排与提示代理中的 Foundry 托管编排。不建议将 Microsoft Copilot harness 预览版用于生产工作负载。
- <strong>基于当前来源的更正</strong> 包括将 Work IQ Dev Tools 列为受支持的 Microsoft 365 声明式代理场景的推荐专业代码路径，以及 Copilot Studio 提供的选项：从标准 harness 代理创建由 harness 驱动的代理。

### 说明和已知限制

- Foundry 声明式工作流 (预览版) 已于 **2026 年 12 月 1 日**; 停用；概览改为指向 Microsoft Agent Framework 基于代码的编排和迁移指南。
- 来源核查日期： **2026 年 12 月 2 日**. 代码示例、笔记本、依赖项和 CI 均未更改。翻译和翻译后的图像将在合并后交由 Co-op Translator 处理。

## [Released] — 2026-07-14

此版本将课程从两个新近弃用的模型迁出，将其余课程笔记本迁移到稳定版 Microsoft Agent Framework API，并针对实时 Microsoft Foundry 部署验证了 Python 笔记本。

### 变更

- **迁离已弃用模型 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** 这两个模型 `gpt-4.1` 和 `gpt-4.1-mini` 现已弃用 (公布的停用日期为 **2026 年 10 月 14 日**)。课程中的所有引用均已替换为 (文档、 `.env.example`、Python/.NET 笔记本和示例) 中未弃用的 `gpt-5-mini`模型。第 16 课的模型路由示例保留了使用/和 `gpt-5-nano` (的小型与大型对比。) 小型 `gpt-5-mini` (和大型)。第三方 vendored 文件 ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))、历史 GitHub Models 文本，以及 `azure-openai-to-responses` 技能的功能说明均有意保持不变。
- **第 14 课交接笔记本已迁移到稳定版 API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) 现在使用 `agent_framework.orchestrations.HandoffBuilder` 进行 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`流式传输，并 `FoundryChatClient` (替换已移除的 pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` 符号).
- **第 14 课人机协作笔记本已迁移到稳定版 API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) 现在通过 `ctx.request_info(...)` + `@response_handler` (暂停，替换已移除的 `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)，使用 `WorkflowBuilder(start_executor=..., output_executors=[...])`构建，并通过 `default_options={"response_format": ...}`驱动结构化输出，同时使用脚本化回答使笔记本能够无人值守运行 (而无需阻塞 `input()`).
- <strong>环境配置</strong> ([.env.example](../../.env.example))：已将模型部署名称改为 `gpt-5-mini`；新增 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (第 16 课路由) 以及此前遗漏的 `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (第 15 课浏览器使用).
- <strong>依赖项</strong> ([requirements.txt](../../requirements.txt))：固定了 `agent-framework`, `agent-framework-foundry`和 `agent-framework-openai` 为 `~=1.10.0` ，形成一致且经过验证的依赖项集合 (1.11.0 对这些课程所用的接口带来了实验性破坏性变更).

### 说明和已知限制

- **已针对实时 Microsoft Foundry 验证.** Python 笔记本使用以下工具以无头模式运行： `nbconvert` ，针对的 Microsoft Foundry 项目使用 `gpt-5-mini` (和 `gpt-5-nano` 用于第 16 课路由)。请在自己的项目中部署等效的未弃用模型；笔记本从以下位置读取部署名称： `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **部分课程仍需要额外资源.** 第 05 课需要 Azure AI Search；第 08 课的 Bing grounding 工作流 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) 需要 Bing 连接和 Microsoft Foundry Agent Service 托管工具；第 13 课 (Cognee) 以及第 17 课的 (Foundry Local) 需要各自的运行时。

## [Released] — 2026-07-13

此版本新增两节课程，完善部署学习路径——向上扩展代理至 Microsoft Foundry，向下部署至单台工作站——并新增冒烟测试流水线、更新课程导航、新增学习者技能及更新品牌形象。

### 新增

- **第 16 课 — 使用 Microsoft Foundry 部署可扩展代理.** 新课程 [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) 和可运行的笔记本 [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) 用于构建生产级客户支持代理 (包含工具、RAG、记忆、模型路由、响应缓存、人工审批、评估关卡和 OpenTelemetry 跟踪)，并附有开发/部署/运行时 Mermaid 图、知识检查、作业和挑战。
- **第 17 课 — 使用 Foundry Local 和 Qwen 创建本地 AI 代理.** 新课程 [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) 和笔记本 [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) 用于构建完全在设备上运行的工程助理 (通过 Foundry Local 使用 Qwen 函数调用、沙盒文件工具、基于 Chroma 的本地 RAG、可选的本地 MCP)，并提供仅限本地的 / 本地 RAG / 工具调用图、知识检查、作业和挑战。
- **冒烟测试流水线.** 新增 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) 工作流 [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) 以及各课程目录下的目录文件 [tests/](./tests/README.md) 用于第 01、04、05 和 16 课中可部署的代理，并新增索引 README，将每个目录文件对应到其课程和托管代理名称。第 16 课新增“使用冒烟测试验证已部署的代理”部分；第 01 课/04/和第 05 课新增可选的冒烟测试指引。
- **学习者技能.** 在以下位置新增 Agent Skills： `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (用于整理第 16 和第 17 课指南)，以及 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (用于说明如何针对实时 Microsoft Foundry 验证笔记本示例 / Azure OpenAI 设置).
- **笔记本验证运行器.** 新增 [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ，使用以下工具以无头模式执行每个 Python 笔记本： `nbconvert` 并输出通过/失败矩阵 (以及 `results.json`)。它会自动检测仓库根目录和 Python，排除非课程笔记本 (`.venv`, `site-packages`, `translations`及技能模板资源) ，并默认排除 `.NET` 笔记本，同时支持 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`和 `-Python`.
- **课程导航.** 新增“上一课”和/“下一课”链接，覆盖第 11 至 15 课 (此前缺失的链接) 使整个课程能够双向串联，从 00 到 18。
- **新增缩略图.** 新增第 16 和第 17 课的课程缩略图，并更新仓库社交图片 [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (现在展示两节新课程和 `aka.ms/ai-agents-beginners` URL).
- <strong>依赖项</strong> ([requirements.txt](../../requirements.txt))：新增 `foundry-local-sdk` 和 `chromadb` ，供第 17 课使用。

### 变更

- **主 [README.md](./README.md)** 课程表：第 16 和第 17 课现已链接到各自的课程内容 (此前标注为“即将推出”)；仓库图片更新为 `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 在逐课指南和学习路径中新增第 16 和第 17 课，并新增“使用冒烟测试验证已部署的代理”部分。
- **[AGENTS.md](./AGENTS.md)**: 更新了课程数量/说明 (00–18)，新增冒烟测试验证部分，并新增第 16 课和/第 17 课的示例命名。
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "“上一课”现指向第 17 课 (此前指向第 15 课)，课程链路现已完整。
- **在非弃用模型上统一模型引用.** 将所有 `gpt-4o` / `gpt-4o-mini` 引用替换为课程中的 (文档、 `.env.example`Python/.NET 笔记本和示例) 替换为 `gpt-4.1-mini` — `gpt-4o` (所有版本) 将于 2026 年退役。第 16 课的模型路由示例保留了一个小型/大小模型对比，使用 `gpt-4.1-mini` (小型模型) 和 `gpt-4.1` (大型模型)。Python 笔记本现在从环境变量中选择模型 (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) 而不是将模型名称硬编码。

### 说明和已知限制

- **冒烟测试授权.** 配置 Azure OIDC 密钥 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) 并为每个目标代理分配工作负载标识 **Foundry Agent Consumer** 角色；如果要测试多个代理，也可以在项目范围内分配。工作流标识无需开发者的 **Foundry User** 角色。参见 [tests/README.md](./tests/README.md).
- **第 17 课仅限本地运行.** 它没有 Foundry Responses 终结点，因此不适用冒烟测试操作；请在工作站上运行笔记本进行验证。

## [Released] — 2026-07-06

此版本将课程迁移到 **Azure OpenAI Responses API**, 将产品名称统一为 **Microsoft Foundry** 和 **Microsoft Agent Framework (MAF)**, ，弃用 GitHub Models，更新 SDK 版本，并新增有关本地模型以及在 Foundry 上托管其他框架的内容。

### 新增内容

- <strong>迁移技能</strong> — 安装了 [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (，来源为 [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) ，位于 `.agents/skills/`，其中包含其参考资料和扫描器脚本。
- **Foundry Local (在设备上运行模型)** — 在 [00-course-setup/README.md](./00-course-setup/README.md) 中新增“替代提供商：Foundry Local”部分，介绍安装 (`winget` / `brew`), `foundry model run`、 `foundry-local-sdk`以及如何通过 `FoundryLocalManager` 与 Microsoft Agent Framework 连接 `OpenAIChatClient`.
- **在 Microsoft Foundry 上托管 LangChain / 和 LangGraph 代理** — 在 [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) 中新增部分，并提供可运行示例 [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ，使用 `langchain-azure-ai[hosting]` 和 `ResponsesHostServer` (该 `/responses` 协议)，内容基于 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — 在 [15-browser-use/README.md](./15-browser-use/README.md) 中新增“真实案例：Microsoft Project Opal”部分，将 Opal 定位为企业级计算机使用代理，并将其与课程概念对应起来 (人在回路、信任/安全性、规划、Skills).
- **第二个第 02 课 Python 示例** — 新增 [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (，参见“已更改”——从原有的 Semantic Kernel 笔记本迁移而来) ，并在课程 README 中添加了链接。
- <strong>模型和提供商</strong> 新增部分，位于 [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 已更改

- **Chat Completions → Responses API (Python).** 直接调用模型的示例已从 Chat Completions 迁移到 Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)，使用 `OpenAI` 客户端和稳定版 Azure OpenAI `/openai/v1/` 终结点 (非 `api_version`)。受影响的示例包括：
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) ——完整的函数调用演练 (工具架构已转换为 Responses 格式，工具结果以 `function_call_output`, `max_output_tokens`等形式返回。).
- **GitHub Models → Azure OpenAI.** GitHub Models 已弃用 (将于 **2026 年 7 月**) 退役，且不支持 Responses API。所有 GitHub Models 代码路径均已转换为 Azure OpenAI / ，适用于 Python 和 .NET 示例：
  - Python：第 08 课工作流笔记本 (`01`–`03`)，第 14 课 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET： `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` 以及配套的 `.md` 文档和第 08 课 dotNET 工作流笔记本/`.md` (`01`–`03`) 现在使用 `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` 和 `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** 原有的 `02-semantic-kernel.ipynb` 已重写为使用 Microsoft Agent Framework 和 Azure OpenAI (Responses API) ，并重命名为 `02-python-agent-framework-azure-openai.ipynb`.
- **统一使用 `FoundryChatClient` + `as_agent`.** README 和笔记本中引用 `AzureAIProjectAgentProvider` 的代码，统一改为第 01 课和该框架自身示例所采用的规范模式： `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` 使用 `provider.as_agent(...)`。已在第 02 至 14 课的 README 和笔记本中更新 (（例如第 13 课的记忆功能、第 14 课的所有笔记本） `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **产品名称.** 已在英文内容中统一重命名：
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (保持不变：“Azure OpenAI”、“Azure AI Search”、“Azure AI Inference”以及环境变量名称。)
- <strong>依赖项</strong> ([requirements.txt](../../requirements.txt)):
  - 已固定版本 `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - 已固定版本 `openai>=1.108.1` (Responses API 所需的最低版本).
  - 已移除 `azure-ai-inference` (它仅用于已迁移的 GitHub Models 示例).
- <strong>环境配置</strong> ([.env.example](../../.env.example))：移除了 GitHub Models 变量 (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)；新增 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`以及可选的 `AZURE_OPENAI_API_KEY`；更新名称以统一使用 Microsoft Foundry。
- <strong>文档</strong> — 已更新 [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)以及 [STUDY_GUIDE.md](./STUDY_GUIDE.md) 以反映上述 (设置环境变量、验证代码片段、提供商指南和名称).

### 已移除

- 设置文档中的 GitHub Models 入门步骤和环境变量 (，改用 Azure OpenAI / Microsoft Foundry).

### 安全 / 隐私 (公开共享内容清理)

- 清除了 Jupyter 笔记本的执行输出，其中泄露了真实的 **Azure 订阅 ID**, 资源组 / 资源名称和 Bing 连接 ID，以及开发者的 <strong>本地文件路径和用户名</strong>, ，涉及：
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 已验证受跟踪的英文内容中不再包含 API 密钥、令牌、订阅 ID 或个人路径 (；其中 `GITHUB_TOKEN` 仍保留的引用是工作流中的 GitHub Actions 令牌和第 11 课设置中的 GitHub MCP 服务器 PAT——二者均属合理用途，与 GitHub Models 无关).

### 说明和已知限制

- **未执行/未编译.** 这些是针对 API/名称准确性进行更新的教学示例；它们并未针对实时 Azure 资源运行，且此环境中未编译 .NET 示例。请根据你自己的 Microsoft Foundry / Azure OpenAI 部署进行验证。
- **模型部署必须支持 Responses API.** 请使用如下部署： `gpt-4.1-mini`, `gpt-4.1`，或使用 `gpt-5.x` 模型。较旧的模型支持 Responses 的核心功能，但并非支持所有功能。
- **代理框架版本.** 这些示例针对最新的 MAF (`>=1.10.0`)。规范的代理创建调用是 `client.as_agent(...)`；已根据框架发布的文档和已安装的构建版本验证 API。如果固定使用其他版本，请确认方法是否可用 (`as_agent` 与 `create_agent`).
- **第 08 课工作流笔记本 04** 有意保留 `AzureAIAgentClient` (来自 `agent-framework-azure-ai`) ，因为它使用 Microsoft Foundry Agent Service 托管工具 (Bing grounding、代码解释器)；它已经基于 Responses API。
- **..NET 默认部署.** 此前有两个第 08 课 dotNET 工作流示例将特定模型硬编码；现在默认使用 `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)。如果示例依赖多模态/视觉输入，请将 `AZURE_OPENAI_DEPLOYMENT` 设置为合适的模型。
- **Foundry Local** 提供与 OpenAI 兼容的 **Chat Completions** 终结点，适用于本地开发；如需使用完整的 Responses API 功能集，请使用 Azure OpenAI / Microsoft Foundry。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->