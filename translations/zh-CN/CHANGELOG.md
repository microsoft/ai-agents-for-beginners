# 变更日志

本文件记录了 **AI Agents for Beginners** 课程的所有重要变更。

## [Released] — 2026-12-07

### 新增

- **个人帐户 Azure 登录指南** 位于 [课程设置](./00-course-setup/README.md)，包括租户选择、可选的租户固定、Foundry 项目访问、设置验证和身份验证故障排查。
- **可运行的 Foundry 提示代理和 Copilot harness 示例** 位于第 02 课，同时提供比较提示代理、托管代理和其他 Microsoft 代理类型的指南。
- **可选的远程 A2A 依赖项** 位于 [第 11 课](./11-agentic-protocols/README.md)，与课程的默认安装分开，因为其工作流笔记本演示的是进程内协作。
- **修正了第 08 课中的并发旅行示例** 使规划器能够独立工作、为每个流式答案标注其执行器 ID，并使指南与笔记本的 fan-out 图一致，同时说明何时应使用顺序依赖项。

### 变更

- <strong>更新了课程概览和学习指南</strong> 位于主 README 和 [学习指南](./STUDY_GUIDE.md)中，明确说明 Foundry、直接 Azure OpenAI 和本地提供程序路径，并链接到各课的先修要求。
- **统一了由 Foundry 提供支持的 Python Agent Framework 笔记本的身份验证方式** 改为使用 Azure CLI 凭据，支持可选的租户指定，并提供可执行的预检。未包含任何实时 Azure 设置或凭据。
- **更新了默认 SDK 依赖项固定版本** 并分别记录了可选的 A2A 适配器和 SDK： `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **将第 11 课 MCP 服务器迁移到了 MCP SDK 2.x `MCPServer` API**, 并更新其直接客户端以使用 `streamable_http_client`，同时隔离了 Chainlit 演示所需的 MCP 1.x 依赖项集合。协议示例演示了进度和信息征询，不再使用已弃用的服务器发起采样或日志通知。
- <strong>修正了冒烟测试授权指南</strong> 要求工作负载标识使用 Foundry Agent Consumer，而不是开发者的 Foundry User 角色。

### 验证和限制

- 当前根目录和隔离的 Chainlit 依赖项集合已成功解析，使用的命令为 `pip install --dry-run`；已发布的软件包索引确认固定版本的 Agent Framework、Azure 和 MCP 均为当前版本。
- 六项 MCP 事件存储测试均已通过。在 MCP SDK 2.3.0 上运行的环回集成测试列出了工具、接受了信息征询、运行了全部三个服务器工具，并收到了进度回调；并发旅行图也已在使用本地测试代理的 Agent Framework Core 1.26.0 上通过测试。
- 先前的实时验证覆盖了十个核心 Python Agent Framework 笔记本，以及第 02 课的提示代理和 harness 示例，并有五项重点身份验证测试通过。该验证早于当前依赖项更新，不能证明所有笔记本都能使用当前固定版本通过测试。
- 可选的 A2A 软件包组合通过了依赖项检查和本地客户端构造测试。未测试远程 A2A 互操作性。
- 未对个人帐户登录、托管 Foundry 执行、Azure 支持的笔记本运行、第 08 课 Bing 连接工作流和托管代理部署进行实时测试；第 08 课工作流已使用本地测试代理进行测试。
- 未添加任何实时项目设置或凭据，也未更改翻译文件。

## [Released] — 2026-12-02

### 新增

- **Microsoft 代理类型概览** 位于 [第 02 课](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)：对比表涵盖 Microsoft 365 Copilot 声明式/自定义引擎代理，以及 Microsoft Foundry 提示代理、语音提示代理和托管代理；Microsoft Copilot harness (预览版) 运行时指南；选择指南和三道知识检查题。
- <strong>交叉链接</strong> 来自 [第 01 课](./01-intro-to-ai-agents/README.md), [第 14 课](./14-microsoft-agent-framework/README.md)和 [第 16 课](./16-deploying-scalable-agents/README.md)，以及指向第 12 课和第 13 课中上下文工程与记忆内容的链接。

### 变更

- **第 02 课的服务指南** 现使用 Microsoft Foundry Agent Service (原名 Azure AI Agent Service)，移除了笼统的公共预览版声明，并区分了课程使用的 V2 技术栈与旧版 thread/run SDK 示例，同时链接到当前文档。
- **第 16 课的托管指南** 现已区分由托管代理自行负责编排与由 Foundry 为提示代理管理编排。Microsoft Copilot harness 预览版不建议用于生产工作负载。
- <strong>根据当前来源修正的内容</strong> 包括：对于受支持的 Microsoft 365 声明式代理场景，推荐使用 Work IQ Dev Tools 作为专业代码开发路径；以及 Copilot Studio 提供了从标准 harness 代理创建 harness 驱动代理的选项。

### 说明和已知限制

- Foundry 声明式工作流 (预览版) 已于 **2026 年 12 月 1 日**; 停止提供；概览改为指向 Microsoft Agent Framework 基于代码的编排和迁移指南。
- 来源核查日期： **2026 年 12 月 2 日**. 代码示例、笔记本、依赖项和 CI 均未更改。合并后，翻译和翻译后的图像将交由 Co-op Translator 处理。

## [Released] — 2026-07-14

此版本将课程从两个刚被弃用的模型迁移开来，将剩余的课程笔记本迁移到稳定版 Microsoft Agent Framework API，并针对实时 Microsoft Foundry 部署验证了 Python 笔记本。

### 变更

- **弃用模型迁移 (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** 和 `gpt-4.1` 现在均已弃用 `gpt-4.1-mini` 。 (公布的退役日期为 **2026 年 10 月 14 日**)。课程中所有相关引用均已替换 (文档、 `.env.example`Python/.NET 笔记本和示例) 为未弃用的 `gpt-5-mini`。第 16 课的模型路由示例保留了小型与/大型的对比，使用 `gpt-5-nano` (small) 和 `gpt-5-mini` (large)。供应商提供的第三方文件 ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))、历史 GitHub Models 文本以及该 `azure-openai-to-responses` 技能的功能说明均有意保持不变。
- **第 14 课交接笔记本已迁移到稳定版 API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) 现使用 `agent_framework.orchestrations.HandoffBuilder` 和基于 `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`的流式处理，并 `FoundryChatClient` (替换了已移除的 1.0 之前版本 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` 符号).
- **第 14 课人工参与环节笔记本已迁移到稳定版 API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) 现通过 `ctx.request_info(...)` + `@response_handler` (暂停，以替换已移除的 `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)，使用 `WorkflowBuilder(start_executor=..., output_executors=[...])`构建，并通过 `default_options={"response_format": ...}`驱动结构化输出；同时使用脚本化答案，使笔记本能够无人值守运行 (，不会阻塞 `input()`).
- <strong>环境配置</strong> ([.env.example](../../.env.example))：将模型部署名称改为 `gpt-5-mini`；新增 `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (第 16 课路由) 以及之前缺失的 `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (第 15 课浏览器使用).
- <strong>依赖项</strong> ([requirements.txt](../../requirements.txt))：固定了 `agent-framework`, `agent-framework-foundry`和 `agent-framework-openai` 的版本为 `~=1.10.0` ，形成自洽且经过验证的依赖项集合 (1.11.0 在这些课程使用的接口中引入了实验性破坏性变更).

### 说明和已知限制

- **已针对实时 Microsoft Foundry 完成验证.** Python 笔记本以无头方式运行，使用 `nbconvert` 针对采用以下配置的 Microsoft Foundry 项目： `gpt-5-mini` (和 `gpt-5-nano` （用于第 16 课路由）)。请在自己的项目中部署对应的未弃用模型；笔记本会从以下位置读取部署名称： `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **部分课程仍需要额外资源.** 第 05 课需要 Azure AI Search；第 08 课的 Bing grounding 工作流 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) 需要 Bing 连接和 Microsoft Foundry Agent Service 托管工具；第 13 课的 (Cognee) 以及第 17 课的 (Foundry Local) 需要各自的运行时。

## [Released] — 2026-07-13

此版本新增了两节课程，完善了部署路径——向上扩展代理至 Microsoft Foundry，向下精简代理至单台工作站——并新增了冒烟测试管道、更新了课程导航、添加了学习者技能并更新了品牌形象。

### 新增

- **第 16 课——使用 Microsoft Foundry 部署可扩展代理.** 新课程 [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) 以及可运行的笔记本 [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ，用于构建生产级客户支持代理 (涵盖工具、RAG、记忆、模型路由、响应缓存、人工审批、评估关卡和 OpenTelemetry 跟踪)，并包含开发/部署/运行时 Mermaid 图、知识检查、作业和挑战。
- **第 17 课——使用 Foundry Local 和 Qwen 创建本地 AI 代理.** 新课程 [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) 和笔记本 [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) ，用于构建完全在设备上运行的工程助手 (通过 Foundry Local 实现 Qwen 函数调用、沙盒文件工具、使用 Chroma 的本地 RAG，以及可选的本地 MCP)，并包含仅限本地的 / 本地 RAG / 工具调用图、知识检查、作业和挑战。
- **冒烟测试管道.** 新增的 [AI 冒烟测试](https://github.com/marketplace/actions/ai-smoke-test) 工作流 [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) 以及以下课程中可部署代理的各课程目录： [tests/](./tests/README.md) 用于第 01、04、05 和 16 课中的可部署代理，并提供索引 README，将各目录映射到对应课程和托管代理名称。第 16 课新增了“使用冒烟测试验证已部署的代理”一节；第 01 课/04/和第 05 课新增了可选的冒烟测试指引。
- **学习者技能.** 在以下位置新增了 Agent Skills： `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (用于整理第 16 和第 17 课的指南)，以及 [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (介绍如何针对实时 Microsoft Foundry 验证笔记本示例 / Azure OpenAI 设置).
- **笔记本验证运行程序.** 新增 [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ，该脚本使用 `nbconvert` 以无头方式执行每个 Python 笔记本，并输出通过/失败矩阵 (以及 `results.json`)。它会自动检测仓库根目录和 Python，排除非课程笔记本 (`.venv`, `site-packages`, `translations`及技能模板资源) ，并且 `.NET` 默认处理笔记本，支持 `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`，以及 `-Python`.
- **课程导航.** 新增了“上一课”和“下一课”链接，指向第 11 至 15 课/（此前缺失） (，使整门课程能够通过链接双向串联，从 00 到 18。) 。
- **新增缩略图.** 新增了第 16 和第 17 课的课程缩略图，并更新了仓库社交媒体图片 [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (现已宣传两门新课程以及 `aka.ms/ai-agents-beginners` URL).
- <strong>依赖项</strong> ([requirements.txt](../../requirements.txt))：新增 `foundry-local-sdk` 和 `chromadb` ，供第 17 课使用。

### 变更

- **主 [README.md](./README.md)** 课程表：第 16 和第 17 课现已链接到各自的课程内容 (此前标注为“即将推出”)；仓库图片已更新为 `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: 已将第 16 和第 17 课添加到逐课指南和学习路径，并新增“使用冒烟测试验证已部署代理”一节。
- **[AGENTS.md](./AGENTS.md)**: 已更新课程数量/说明 (00–18)，新增冒烟测试验证一节，并添加了第 16 课和第/17 课的示例命名。
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "“上一课”现指向第 17 课 (此前指向第 15 课)，课程链接链现已闭合。
- **将模型引用统一为未弃用的模型.** 将整个课程中所有 `gpt-4o` / `gpt-4o-mini` 引用替换为 (文档、 `.env.example`Python/.NET 笔记本和示例) 使用 `gpt-4.1-mini` — `gpt-4o` (所有版本) 将于 2026 年停止使用。第 16 课的模型路由示例仍保留 small/和 large 的对比，使用 `gpt-4.1-mini` (small) 和 `gpt-4.1` (large)。Python 笔记本现在从环境变量中选择模型 (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) 而不是将模型名称硬编码。

### 备注和已知限制

- **冒烟测试授权.** 配置 Azure OIDC 密钥 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) 并为每个目标代理分配工作负载标识 **Foundry Agent Consumer** 角色；如果要测试多个代理，也可以在项目范围内分配。工作流标识无需开发者的 **Foundry User** 角色。请参阅 [测试/README.md](./tests/README.md).
- **第 17 课仅在本地运行.** 它没有 Foundry Responses 端点，因此不适用冒烟测试操作；请在工作站上运行笔记本进行验证。

## [Released] — 2026-07-06

此版本将课程迁移到 **Azure OpenAI Responses API**, 将产品名称统一为 **Microsoft Foundry** 和 **Microsoft Agent Framework (MAF)**, 弃用 GitHub Models，更新 SDK 版本，并新增有关本地模型以及在 Foundry 上托管其他框架的内容。

### 新增内容

- <strong>迁移技能</strong> — 已安装 [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (，来自 [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) 目录下 `.agents/skills/`，包括其参考资料和扫描器脚本。
- **Foundry Local (在设备上运行模型)** — 新增“替代提供程序：Foundry Local”章节，位于 [00-course-setup/README.md](./00-course-setup/README.md) 中，涵盖安装 (`winget` / `brew`), `foundry model run`、 `foundry-local-sdk`以及如何通过 `FoundryLocalManager` 将其接入 Microsoft Agent Framework `OpenAIChatClient`.
- **在 Microsoft Foundry 上托管 LangChain / 和 LangGraph 代理** — 新增章节，位于 [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) 中，另附可运行示例 [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) 使用 `langchain-azure-ai[hosting]` 和 `ResponsesHostServer` (协议 `/responses` 协议)，内容基于 [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — 新增“真实案例：Microsoft Project Opal”章节，位于 [15-browser-use/README.md](./15-browser-use/README.md) 中，将 Opal 定位为企业级计算机操作代理，并将其与课程概念对应起来 (人在回路、信任/安全、规划、Skills).
- **第 02 课的第二个 Python 示例** — 新增 [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (参见“变更”——从之前的 Semantic Kernel 笔记本迁移而来) 并在课程 README 中添加了链接。
- **Models and Providers** 章节已添加到 [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### 变更

- **Chat Completions → Responses API (Python).** 直接调用模型的示例已从 Chat Completions 迁移到 Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)，使用 `OpenAI` 客户端连接稳定版 Azure OpenAI `/openai/v1/` 端点 (（不 `api_version`)）。受影响的示例包括：
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) ——完整的函数调用演练 (工具架构已扁平化为 Responses 格式，工具结果以 `function_call_output`, `max_output_tokens`等格式返回。).
- **GitHub Models → Azure OpenAI.** GitHub Models 已弃用 (，将于 **2026 年 7 月**) 停止使用，且不支持 Responses API。所有 GitHub Models 代码路径均已在 Python 和 .NET 示例中改为使用 Azure OpenAI / 和 Microsoft Foundry：
  - Python：第 08 课工作流笔记本 (`01`–`03`)、第 14 课 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET： `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` 及配套 `.md` 文档，以及第 08 课的 dotNET 工作流笔记本/`.md` (`01`–`03`) 现在使用 `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` 搭配 `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** 此前的 `02-semantic-kernel.ipynb` 已重写为使用 Microsoft Agent Framework 和 Azure OpenAI (Responses API) 并更名为 `02-python-agent-framework-azure-openai.ipynb`.
- **统一采用 `FoundryChatClient` + `as_agent`.** README 和笔记本中引用 `AzureAIProjectAgentProvider` 的代码均已统一为第 01 课及该框架自身示例所采用的规范模式： `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` 使用 `provider.as_agent(...)`。已在第 02–14 课的 README 和笔记本中更新 (例如第 13 课的记忆功能、第 14 课的所有笔记本， `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **产品命名.** 已在英文内容中全面更名：
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (以下名称保持不变：“Azure OpenAI”、“Azure AI Search”、“Azure AI Inference”以及环境变量名称。)
- <strong>依赖项</strong> ([requirements.txt](../../requirements.txt)):
  - 已固定版本 `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - 已固定版本 `openai>=1.108.1` (为 Responses API 所需的最低版本).
  - 已移除 `azure-ai-inference` (它仅用于已迁移的 GitHub Models 示例).
- <strong>环境配置</strong> ([.env.example](../../.env.example))：已移除 GitHub Models 变量 (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)；新增 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`以及可选的 `AZURE_OPENAI_API_KEY`；并更新为 Microsoft Foundry 命名。
- <strong>文档</strong> — 已更新 [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)和 [STUDY_GUIDE.md](./STUDY_GUIDE.md) 以反映上述 (设置环境变量、验证代码片段、提供程序指南和命名).

### 已移除

- 设置文档中的 GitHub Models 入门步骤和环境变量 (它们已由 Azure OpenAI / 和 Microsoft Foundry 取代).

### 安全 / 隐私 (公开共享内容清理)

- 清除了 Jupyter 笔记本的执行输出，其中曾泄露真实的 **Azure 订阅 ID**, 资源组名称、 / 资源名称和 Bing 连接 ID，以及开发者的 <strong>本地文件路径和用户名</strong>, ，涉及以下文件：
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- 已确认受跟踪的英文内容中不再包含 API 密钥、令牌、订阅 ID 或个人路径 (仍保留的 `GITHUB_TOKEN` 引用包括工作流中的 GitHub Actions 令牌和第 11 课设置中的 GitHub MCP 服务器 PAT——两者均属正常用途，与 GitHub Models 无关).

### 备注和已知限制

- **未运行/未编译.** 这些是用于教学的示例，更新是为了确保 API/和命名准确；它们未针对实时 Azure 资源运行，且本环境未编译 .NET 示例。请使用你自己的 Microsoft Foundry / Azure OpenAI 部署进行验证。
- **模型部署必须支持 Responses API.** 请使用如下部署： `gpt-4.1-mini`, `gpt-4.1`，或使用 `gpt-5.x` 模型。较旧的模型支持 Responses 的核心功能，但并不支持所有功能。
- **代理框架版本.** 这些示例面向最新的 MAF 版本 (`>=1.10.0`)。规范的代理创建调用为 `client.as_agent(...)`；已根据该框架发布的文档和已安装的构建版本验证 API。如果固定使用其他版本，请确认方法是否可用 (`as_agent` 以及 `create_agent`).
- **第 08 课工作流笔记本 04** 有意保留 `AzureAIAgentClient` (，其来源是 `agent-framework-azure-ai`) ，因为它使用 Microsoft Foundry Agent Service 托管工具 (Bing grounding、代码解释器)；它已经基于 Responses API。
- **..NET 默认部署.** 此前，第 08 课的两个 dotNET 工作流示例将特定模型硬编码；现在默认使用 `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)。如果示例依赖多模态/视觉输入，请将 `AZURE_OPENAI_DEPLOYMENT` 设置为合适的模型。
- **Foundry Local** 提供兼容 OpenAI 的 **Chat Completions** 端点，适用于本地开发；如需使用完整的 Responses API 功能集，请使用 Azure OpenAI / 和 Microsoft Foundry。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->