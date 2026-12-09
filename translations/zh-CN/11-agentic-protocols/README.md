# 使用智能体协议（MCP、A2A 和 NLWeb）

[![智能体协议](../../../translated_images/zh-CN/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(点击上方图片观看本课视频)_

随着 AI 智能体的应用日益广泛，对确保标准化、安全性并支持开放式创新的协议的需求也随之增长。在本课中，我们将介绍旨在满足这一需求的 3 种协议：模型上下文协议（MCP）、智能体到智能体协议（A2A）和自然语言 Web（NLWeb）。

## 简介

本课将介绍：

• **MCP** 如何让 AI 智能体访问外部工具和数据，以完成用户任务。

•  **A2A** 如何支持不同 AI 智能体之间的通信与协作。

• **NLWeb** 如何为任何网站提供自然语言界面，使 AI 智能体能够发现并与其内容交互。

## 学习目标

• 在 AI 智能体的背景下，<strong>识别</strong> MCP、A2A 和 NLWeb 的核心用途及优势。

• <strong>说明</strong>每种协议如何促进 LLM、工具和其他智能体之间的通信与交互。

• <strong>认识到</strong>每种协议在构建复杂智能体系统中发挥的不同作用。

## 模型上下文协议

<strong>模型上下文协议（MCP）</strong>是一种开放标准，为应用程序向 LLM 提供上下文和工具提供了一种标准化方式。这使得一种“通用适配器”能够连接到不同的数据源和工具，让 AI 智能体以一致的方式与其连接。

接下来，我们来了解 MCP 的组件、与直接使用 API 相比的优势，以及 AI 智能体可能如何使用 MCP 服务器的示例。

### MCP 核心组件

MCP 采用<strong>客户端-服务器架构</strong>，其核心组件包括：

• <strong>主机</strong>是启动与 MCP 服务器连接的 LLM 应用程序（例如 VSCode 这类代码编辑器）。

• <strong>客户端</strong>是主机应用程序中的组件，负责与服务器保持一对一连接。

• <strong>服务器</strong>是提供特定功能的轻量级程序。

该协议包含三种核心原语，它们是 MCP 服务器所具备的功能：

• <strong>工具</strong>：这是 AI 智能体可以调用以执行操作的独立操作或函数。例如，天气服务可以提供“查询天气”工具，电子商务服务器可以提供“购买商品”工具。MCP 服务器会在其功能列表中公布每个工具的名称、描述以及输入/输出架构。

• <strong>资源</strong>：这是 MCP 服务器可以提供、客户端可按需检索的只读数据项或文档。例如，文件内容、数据库记录或日志文件。资源可以是文本（如代码或 JSON），也可以是二进制数据（如图像或 PDF）。

• <strong>提示</strong>：这是预定义的模板，用于提供建议的提示，从而支持更复杂的工作流。

### MCP 的优势

MCP 为 AI 智能体带来了显著优势：

• <strong>动态发现工具</strong>：智能体可以动态地从服务器获取可用工具列表及其功能描述。这与传统 API 不同，传统 API 通常需要通过静态编码来完成集成，这意味着任何 API 变更都需要更新代码。MCP 提供“一次集成”的方式，因此适应性更强。

• **跨 LLM 互操作性**：MCP 可用于不同的 LLM，让你能够灵活切换核心模型，以评估并获得更好的性能。

• <strong>标准化安全机制</strong>：MCP 包含标准身份验证方法，在增加对其他 MCP 服务器的访问权限时更易扩展。与管理各种传统 API 不同的密钥和身份验证类型相比，这种方式更简单。

### MCP 示例

![MCP 示意图](../../../translated_images/zh-CN/mcp-diagram.e4ca1cbd551444a1.webp)

假设用户想使用由 MCP 提供支持的 AI 助手预订机票。

1. <strong>连接</strong>：AI 助手（MCP 客户端）连接到航空公司提供的 MCP 服务器。

2. <strong>发现工具</strong>：客户端向航空公司的 MCP 服务器询问：“你有哪些可用工具？”服务器会返回“搜索航班”和“预订航班”等工具。

3. <strong>调用工具</strong>：然后你向 AI 助手提出请求：“请搜索从波特兰到檀香山的航班。”AI 助手使用其 LLM 判断需要调用“搜索航班”工具，并将相关参数（出发地、目的地）传递给 MCP 服务器。

4. <strong>执行与响应</strong>：MCP 服务器充当封装层，向航空公司的内部预订 API 发起实际调用。随后，它接收航班信息（例如 JSON 数据），并将其发送回 AI 助手。

5. <strong>进一步交互</strong>：AI 助手会展示航班选项。你选择航班后，助手可能会调用同一 MCP 服务器上的“预订航班”工具，完成预订。

## 智能体到智能体协议（A2A）

MCP 专注于将 LLM 连接到工具，而<strong>智能体到智能体（A2A）协议</strong>则更进一步，支持不同 AI 智能体之间的通信与协作。A2A 将不同组织、环境和技术栈中的 AI 智能体连接起来，以共同完成任务。

我们将了解 A2A 的组件和优势，并通过一个示例来看看它如何应用于我们的旅行应用程序。

[旅行智能体笔记本](./code_samples/11-a2a-agent-framework.ipynb)在一个 Python 进程中传递智能体之间的消息。它使用[课程标准设置](../00-course-setup/README.md)，而非 A2A 客户端或服务器。

如果要连接到远程 A2A 智能体，请在同一环境中安装[可选 A2A 依赖项](../../../11-agentic-protocols/code_samples/requirements-a2a.txt)。在仓库根目录下运行 `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`。这会安装 Microsoft 的预览版 `agent-framework-a2a` 适配器以及兼容的 `a2a-sdk` 协议库。请参阅[连接到 A2A 智能体](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python)，了解客户端示例。

### A2A 核心组件

A2A 专注于支持智能体之间的通信，并让它们协同完成用户的子任务。该协议的每个组件都为此发挥作用：

#### 智能体卡片

与 MCP 服务器共享工具列表类似，智能体卡片包含：
- 智能体名称。
- 它所完成的<strong>一般任务描述</strong>。
- <strong>特定技能列表</strong>及其描述，帮助其他智能体（甚至人类用户）了解何时以及为何要调用该智能体。
- 智能体的<strong>当前端点 URL</strong>
- 智能体的<strong>版本</strong>和<strong>功能</strong>，例如流式响应和推送通知。

#### 智能体执行器

智能体执行器负责<strong>将用户聊天的上下文传递给远程智能体</strong>，远程智能体需要这些上下文来理解要完成的任务。在 A2A 服务器中，智能体使用自己的大型语言模型（LLM）解析传入请求，并使用自己的内部工具执行任务。

#### 工件

远程智能体完成请求的任务后，其工作成果会作为工件生成。工件<strong>包含智能体工作的结果</strong>、<strong>已完成内容的描述</strong>以及通过协议发送的<strong>文本上下文</strong>。工件发送后，与远程智能体的连接会关闭，直到再次需要它时才重新连接。

#### 事件队列

此组件用于<strong>处理更新和传递消息</strong>。在生产环境的智能体系统中，这一点尤为重要，因为它可以防止智能体之间的连接在任务完成之前关闭，特别是当任务需要较长时间才能完成时。

### A2A 的优势

• <strong>增强协作</strong>：它支持来自不同供应商和平台的智能体进行交互、共享上下文并协同工作，从而促进传统上彼此隔离的系统之间实现无缝自动化。

• <strong>模型选择灵活性</strong>：每个 A2A 智能体都可以自行选择用于处理请求的 LLM，因此可以为每个智能体优化或微调模型；而在某些 MCP 场景中，所有请求都连接到同一个 LLM。

• <strong>内置身份验证</strong>：身份验证直接集成在 A2A 协议中，为智能体交互提供了可靠的安全框架。

### A2A 示例

![A2A 示意图](../../../translated_images/zh-CN/A2A-Diagram.8666928d648acc26.webp)

让我们扩展机票预订场景，这次使用 A2A。

1. <strong>用户向多智能体系统发出请求</strong>：用户与“旅行智能体”A2A 客户端/智能体交互，例如说：“请预订下周去檀香山的整个行程，包括机票、酒店和租车。”

2. <strong>旅行智能体进行编排</strong>：旅行智能体收到这个复杂请求后，会使用其 LLM 推理任务，并确定需要与其他专用智能体交互。

3. <strong>智能体间通信</strong>：随后，旅行智能体使用 A2A 协议连接下游智能体，例如由不同公司创建的“航空公司智能体”“酒店智能体”和“租车智能体”。

4. <strong>委派任务执行</strong>：旅行智能体向这些专用智能体发送具体任务（例如“查找去檀香山的航班”“预订酒店”“租一辆车”）。这些专用智能体使用各自的 LLM 并调用自己的工具（这些工具本身也可能是 MCP 服务器），完成预订中的相应部分。

5. <strong>汇总响应</strong>：所有下游智能体完成任务后，旅行智能体会汇总结果（航班详情、酒店确认信息、租车预订信息），并向用户发送一份完整的聊天式回复。

## 自然语言 Web（NLWeb）

长期以来，网站一直是用户访问互联网上信息和数据的主要方式。

让我们通过旅行应用程序的示例，了解 NLWeb 的不同组件、优势，以及 NLWeb 的工作方式。

### NLWeb 的组件

- **NLWeb 应用程序（核心服务代码）**：用于处理自然语言问题的系统。它连接平台的不同部分以生成响应。你可以将其视为网站<strong>自然语言功能的驱动引擎</strong>。

- **NLWeb 协议**：这是网站进行<strong>自然语言交互的一组基本规则</strong>。它以 JSON 格式（通常使用 Schema.org）返回响应。它旨在为“AI Web”建立一个简单的基础，就像 HTML 让在线共享文档成为可能一样。

- **MCP 服务器（模型上下文协议端点）**：每个 NLWeb 部署也可以充当 **MCP 服务器**。这意味着它可以与其他 AI 系统<strong>共享工具（例如“ask”方法）和数据</strong>。在实践中，这使 AI 智能体能够使用网站的内容和功能，让该网站成为更广泛的“智能体生态系统”的一部分。

- <strong>嵌入模型</strong>：这些模型用于<strong>将网站内容转换为称为向量的数值表示</strong>（嵌入）。这些向量以计算机可比较和搜索的方式捕捉含义。它们存储在专用数据库中，用户可以选择要使用的嵌入模型。

- **向量数据库（检索机制）**：此数据库<strong>存储网站内容的嵌入</strong>。有人提问时，NLWeb 会检查向量数据库，快速查找最相关的信息。它会按相似度排序，快速列出可能的答案。NLWeb 支持多种向量存储系统，例如 Qdrant、Snowflake、Milvus、Azure AI Search 和 Elasticsearch。

### NLWeb 示例

![NLWeb](../../../translated_images/zh-CN/nlweb-diagram.c1e2390b310e5fe4.webp)

再次考虑我们的旅行预订网站，不过这次它由 NLWeb 提供支持。

1. <strong>数据摄取</strong>：旅行网站现有的产品目录（例如航班列表、酒店介绍、旅行套餐）使用 Schema.org 格式化，或通过 RSS 源加载。NLWeb 的工具会摄取这些结构化数据，创建嵌入，并将其存储在本地或远程向量数据库中。

2. **自然语言查询（用户）**：用户访问网站后，不再浏览菜单，而是在聊天界面中输入：“帮我找一家下周在檀香山、适合家庭入住并带泳池的酒店。”

3. **NLWeb 处理**：NLWeb 应用程序接收此查询后，会将其发送给 LLM 进行理解，同时搜索自己的向量数据库，查找相关酒店信息。

4. <strong>准确结果</strong>：LLM 帮助解读数据库中的搜索结果，根据“适合家庭入住”“泳池”和“檀香山”等条件找出最佳匹配项，然后生成自然语言回复。关键在于，回复会引用网站目录中的真实酒店，避免编造信息。

5. **AI 智能体交互**：由于 NLWeb 充当 MCP 服务器，外部 AI 旅行智能体也可以连接到该网站的 NLWeb 实例。随后，AI 智能体可以使用 `ask` MCP 方法直接查询网站：`ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`。NLWeb 实例会处理该请求，利用其餐厅信息数据库（如果已加载），并返回结构化 JSON 响应。

### 对 MCP/A2A/NLWeb 还有更多疑问？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，与其他学习者交流、参加办公时间答疑，并获取 AI 智能体相关问题的解答。

## 资源

- [MCP 入门](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [迁移到 MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb 仓库](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## 上一课

[生产环境中的 AI 智能体](../10-ai-agents-production/README.md)

## 下一课

[面向 AI 智能体的上下文工程](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->