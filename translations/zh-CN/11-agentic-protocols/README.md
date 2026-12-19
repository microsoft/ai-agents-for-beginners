# 使用智能体协议 (MCP、A2A 和 NLWeb)

[![智能体协议](../../../translated_images/zh-CN/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(点击上方图片观看本课视频)_

随着 AI 智能体的使用日益普及，对确保标准化、安全性并支持开放式创新的协议的需求也随之增加。本课将介绍旨在满足这一需求的 3 种协议——模型上下文协议 (MCP)、智能体到智能体 (A2A) 和自然语言网络 (NLWeb).

## 简介

本课将介绍：

• **MCP** 如何让 AI 智能体访问外部工具和数据，以完成用户任务。

• **A2A** 如何实现不同 AI 智能体之间的通信与协作。

• **NLWeb** 如何为任何网站提供自然语言界面，让 AI 智能体能够发现内容并与之交互。

## 学习目标

• <strong>识别</strong> MCP、A2A 和 NLWeb 在 AI 智能体场景中的核心用途及优势。

• <strong>说明</strong> 每种协议如何促进 LLM、工具和其他智能体之间的通信与交互。

• <strong>认识</strong> 每种协议在构建复杂智能体系统时所发挥的不同作用。

## 模型上下文协议

模型上下文协议 **模型上下文协议 (MCP)** 是一种开放标准，为应用程序提供了向 LLM 提供上下文和工具的标准化方式。这使得 AI 智能体能够以一致的方式连接到不同的数据源和工具，充当它们之间的“通用适配器”。

下面来了解 MCP 的组件、相较于直接使用 API 的优势，以及 AI 智能体如何使用 MCP 服务器的示例。

### MCP 核心组件

MCP 采用 **客户端-服务器架构** ，其核心组件包括：

• <strong>主机</strong> 是 LLM 应用程序， (例如 VSCode 这样的代码编辑器，) 负责启动与 MCP 服务器的连接。

• <strong>客户端</strong> 是主机应用程序中的组件，负责与服务器保持一对一连接。

• <strong>服务器</strong> 是能够提供特定功能的轻量级程序。

该协议包含三种核心原语，它们代表 MCP 服务器提供的功能：

• <strong>工具</strong>: 这些是 AI 智能体可以调用以执行操作的独立操作或函数。例如，天气服务可能提供“查询天气”工具，电子商务服务器可能提供“购买商品”工具。MCP 服务器会在其功能列表中公布每个工具的名称、描述以及输入/和输出架构。

• <strong>资源</strong>: 这些是 MCP 服务器可以提供、客户端可按需检索的只读数据项或文档。示例包括文件内容、数据库记录或日志文件。资源可以是文本， (例如代码或 JSON，) 也可以是二进制数据， (例如图像或 PDF。).

• <strong>提示</strong>: 这些是预定义模板，可提供建议提示，从而支持更复杂的工作流。

### MCP 的优势

MCP 为 AI 智能体带来了显著优势：

• <strong>动态发现工具</strong>: 智能体可以动态接收服务器提供的可用工具列表及其功能说明。这与传统 API 不同，传统 API 通常需要通过静态编码来完成集成，这意味着 API 一旦发生变化，就必须更新代码。MCP 提供“一次集成”的方式，使系统更具适应性。

• **跨 LLM 互操作**: MCP 可与不同的 LLM 配合使用，因此可以灵活切换核心模型，以评估并选择性能更好的模型。

• <strong>标准化安全</strong>: MCP 包含标准身份验证方法，在增加对其他 MCP 服务器的访问权限时更易于扩展。与管理各种传统 API 的不同密钥和身份验证类型相比，这种方式更加简单。

### MCP 示例

![MCP 示意图](../../../translated_images/zh-CN/mcp-diagram.e4ca1cbd551444a1.webp)

设想用户想通过由 MCP 驱动的 AI 助手预订航班。

1. <strong>连接</strong>: AI 助手 (即 MCP 客户端) 连接到航空公司提供的 MCP 服务器。

2. <strong>发现工具</strong>: 客户端向航空公司的 MCP 服务器询问：“你提供哪些可用工具？”服务器会回复诸如“搜索航班”和“预订航班”等工具。

3. <strong>调用工具</strong>: 接下来，你向 AI 助手提出请求：“请搜索从波特兰到檀香山的航班。”AI 助手利用其 LLM 判断需要调用“搜索航班”工具，并将相关参数 (出发地、目的地) 传递给 MCP 服务器。

4. <strong>执行并响应</strong>: MCP 服务器充当封装层，调用航空公司的内部预订 API。随后，它会收到航班信息， (例如 JSON 数据，) 并将其发送回 AI 助手。

5. <strong>进一步交互</strong>: AI 助手会显示航班选项。你选定航班后，助手可能会在同一 MCP 服务器上调用“预订航班”工具，完成预订。

## 智能体到智能体协议 (A2A)

MCP 专注于将 LLM 连接到工具，而 **智能体到智能体 (A2A) 协议** 则更进一步，实现不同 AI 智能体之间的通信与协作。A2A 将不同组织、环境和技术栈中的 AI 智能体连接起来，以共同完成一项任务。

我们将了解 A2A 的组件和优势，并通过一个示例看看它如何应用于我们的旅行应用程序。

该 [travel-agent notebook](./code_samples/11-a2a-agent-framework.ipynb) 在一个 Python 进程中传递智能体之间的消息。它使用 [课程标准配置](../00-course-setup/README.md)，而不是 A2A 客户端或服务器。

若要改为连接远程 A2A 智能体，请安装 [可选的 A2A 依赖项](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) 到同一环境中。在代码库根目录下运行 `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`。这将安装 Microsoft 的预览版 `agent-framework-a2a` 适配器以及兼容的 `a2a-sdk` 协议库。请参阅 [连接到 A2A 智能体](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) 了解客户端示例。

### A2A 核心组件

A2A 致力于实现智能体之间的通信，并让它们协同完成用户任务中的子任务。协议中的每个组件都对此有所贡献：

#### 智能体卡片

与 MCP 服务器共享工具列表的方式类似，智能体卡片包含：
- 智能体名称。
- 智能体所完成的常见任务的 <strong>描述</strong> 。
- 一份 **具体技能列表，** 并附有说明，帮助其他智能体 (甚至人类用户) 了解何时以及为何需要调用该智能体。
- 智能体当前的 **端点 URL** 。
- 智能体的 <strong>版本</strong> 和 **功能，** 例如流式响应和推送通知。

#### 智能体执行器

智能体执行器负责 **将用户聊天的上下文传递给远程智能体；**, 远程智能体需要这些信息来理解待完成的任务。在 A2A 服务器中，智能体使用自己的大语言模型， (即 LLM，) 解析传入请求，并使用自己的内部工具执行任务。

#### 产物

远程智能体完成请求的任务后，会将其工作成果创建为一个产物。产物 **包含智能体的工作结果、**, 已完成内容的 <strong>描述</strong>, 以及通过协议发送的 **文本上下文。** 发送产物后，与远程智能体的连接会关闭，直到再次需要时才重新建立。

#### 事件队列

此组件用于 **处理更新并传递消息。**. 在生产环境中的智能体系统中，这一点尤为重要，可避免智能体之间的连接在任务完成前关闭，特别是在任务可能需要较长时间才能完成时。

### A2A 的优势

• <strong>增强协作</strong>: 它使来自不同供应商和平台的智能体能够交互、共享上下文并协同工作，从而在以往彼此隔离的系统之间实现无缝自动化。

• <strong>灵活选择模型</strong>: 每个 A2A 智能体都可以自行决定使用哪个 LLM 来处理请求，因此可以为每个智能体选择经过优化或微调的模型；这与某些 MCP 场景中单一 LLM 连接的方式不同。

• <strong>内置身份验证</strong>: 身份验证直接集成在 A2A 协议中，为智能体交互提供了可靠的安全框架。

### A2A 示例

![A2A 示意图](../../../translated_images/zh-CN/A2A-Diagram.8666928d648acc26.webp)

现在扩展一下旅行预订场景，不过这次使用 A2A。

1. <strong>用户向多智能体系统发出请求</strong>: 用户与“旅行智能体”A2A 客户端进行交互，/例如提出：“请帮我预订下周去檀香山的完整行程，包括航班、酒店和租车。”

2. <strong>旅行智能体进行编排</strong>: 旅行智能体收到这个复杂请求后，会利用其 LLM 分析任务并确定需要与其他专业智能体交互。

3. <strong>智能体间通信</strong>: 接着，旅行智能体使用 A2A 协议连接下游智能体，例如由不同公司创建的“航空公司智能体”、“酒店智能体”和“租车智能体”。

4. <strong>委派任务执行</strong>: 旅行智能体向这些专业智能体发送具体任务， (例如“查找前往檀香山的航班”“预订酒店”“租车”)。这些专业智能体各自运行自己的 LLM 并使用自己的工具， (这些工具本身也可能是 MCP 服务器，)各自完成预订流程中的相应部分。

5. <strong>汇总响应</strong>: 所有下游智能体完成任务后，旅行智能体会汇总结果， (包括航班详情、酒店确认信息和租车预订信息，) 并以完整的聊天式回复发送给用户。

## 自然语言网络 (NLWeb)

长期以来，网站一直是用户访问互联网信息和数据的主要方式。

下面通过我们的旅行应用程序，了解 NLWeb 的不同组件、优势以及其工作示例。

### NLWeb 的组件

- **NLWeb 应用程序 (核心服务代码)**: 用于处理自然语言问题的系统。它连接平台的不同部分以生成回复。你可以把它看作网站中 <strong>为自然语言功能提供动力的引擎</strong> 。

- **NLWeb 协议**: 这是一套用于通过自然语言与网站交互的 **基本规则。** 它以 JSON 格式返回响应， (通常使用 Schema.org，)其目的是为“AI 网络”奠定一个简单的基础，就像 HTML 让在线共享文档成为可能一样。

- **MCP 服务器 (模型上下文协议端点)**: 每个 NLWeb 配置也可作为一个 **MCP 服务器。**. 这意味着它可以向其他 AI 系统 **共享工具， (例如“询问”方法，) 以及数据。** 在实践中，这使 AI 智能体能够使用网站的内容和功能，让该网站成为更广泛的“智能体生态系统”的一部分。

- <strong>嵌入模型</strong>: 这些模型用于将网站内容 **转换为称为向量的数值表示，** (即嵌入。)这些向量以计算机可比较和搜索的方式表示含义。它们存储在专用数据库中，用户可以选择想要使用的嵌入模型。

- **向量数据库 (检索机制)**: 该数据库 **存储网站内容的嵌入。**. 有人提出问题时，NLWeb 会检查向量数据库，快速查找最相关的信息。它会按相似度排序，快速列出可能的答案。NLWeb 支持多种向量存储系统，例如 Qdrant、Snowflake、Milvus、Azure AI Search 和 Elasticsearch。

### NLWeb 示例

![NLWeb](../../../translated_images/zh-CN/nlweb-diagram.c1e2390b310e5fe4.webp)

再来看看我们的旅行预订网站，不过这次由 NLWeb 提供支持。

1. <strong>数据导入</strong>: 旅行网站现有的产品目录， (例如航班列表、酒店介绍、旅游套餐，) 会采用 Schema.org 格式，或通过 RSS 源加载。NLWeb 工具会导入这些结构化数据，创建嵌入，并将其存储在本地或远程向量数据库中。

2. **自然语言查询 (人类)**: 用户访问网站后，无需浏览菜单，而是在聊天界面中输入：“帮我找一间下周在檀香山、适合家庭入住且带泳池的酒店。”

3. **NLWeb 处理**: NLWeb 应用程序接收该查询，将其发送给 LLM 进行理解，同时搜索向量数据库以查找相关酒店信息。

4. <strong>准确结果</strong>: LLM 帮助解读数据库中的搜索结果，根据“适合家庭入住”“泳池”和“檀香山”等条件找出最佳匹配项，然后生成自然语言回复。重要的是，回复提及的是真实存在于网站目录中的酒店，不会编造信息。

5. **AI 智能体交互**: 由于 NLWeb 充当 MCP 服务器，外部 AI 旅行智能体也可以连接到该网站的 NLWeb 实例。随后，AI 智能体可以使用 `ask` MCP 方法直接查询网站： `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`。NLWeb 实例会处理该请求，利用其餐厅信息数据库 (（如果已加载）)并返回结构化的 JSON 响应。

### 还有更多关于 MCP 的问题/A2A/或 NLWeb？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 与其他学习者交流、参加答疑时间，并获得有关 AI 智能体问题的解答。

## 资源

- [MCP 入门指南](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP 工具](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [迁移到 MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb 仓库](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## 上一课

[生产环境中的 AI 智能体](../10-ai-agents-production/README.md)

## 下一课

[AI 智能体的上下文工程](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->