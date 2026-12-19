[![AI 智能体简介](../../../translated_images/zh-CN/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(点击上方图片观看本课视频)_

# AI 智能体简介与智能体用例

欢迎参加 **面向初学者的 AI 智能体** 课程! 本课程将为你提供基础知识和可实际运行的代码，帮助你从零开始构建 AI 智能体。

欢迎来 <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社区</a> 打个招呼——这里有许多学习者和 AI 开发者，他们很乐意回答问题。

在开始构建之前，我们先确保真正理解 AI 智能体 <em>是什么</em> 以及何时适合使用它。

---

## 简介

本课涵盖：

- 什么是 AI 智能体，以及它有哪些不同类型
- AI 智能体最适合处理哪些类型的任务
- 设计智能体解决方案时会用到的核心构建模块

## 学习目标

学完本课后，你应该能够：

- 解释什么是 AI 智能体，以及它与常规 AI 解决方案有何不同
- 了解何时应该使用 AI 智能体 (以及何时不该使用)
- 针对现实问题勾勒出基本的智能体解决方案设计

---

## 定义 AI 智能体及其类型

### 什么是 AI 智能体？

可以这样简单理解：

> **AI 智能体是让大型语言模型 (LLM) 真正 <em>采取行动</em> 的系统——通过赋予它们工具和知识，让它们能够对世界采取行动，而不仅仅是回复提示.**

我们来详细看看：

- <strong>系统</strong> ——AI 智能体并非单一事物，而是由多个协同工作的部分组成。每个智能体的核心都包含三个部分：
  - <strong>环境</strong> ——智能体工作的空间。对于旅行预订智能体来说，这就是预订平台本身。
  - <strong>传感器</strong> ——智能体读取其环境当前状态的方式。我们的旅行智能体可能会查询酒店空房情况或机票价格。
  - <strong>执行器</strong> ——智能体采取行动的方式。旅行智能体可能会预订房间、发送确认信息或取消预订。

![什么是 AI 智能体？](../../../translated_images/zh-CN/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型语言模型</strong> ——LLM 出现之前就已经有智能体，但正是 LLM 让现代智能体变得如此强大。它们能够理解自然语言、推理上下文，并将模糊的用户请求转化为具体的行动计划。

- <strong>执行操作</strong> ——没有智能体系统时，LLM 只能生成文本。在智能体系统中，LLM 可以真正 <em>执行</em> 各项步骤——例如搜索数据库、调用 API、发送消息。

- <strong>访问工具</strong> ——智能体能够使用哪些工具，取决于 (1) 它运行的环境，以及 (2) 开发者选择提供给它的工具。旅行智能体或许可以搜索航班，但不能编辑客户记录——关键在于你为它接入了什么。

- **记忆 + 知识** ——智能体可以拥有短期记忆 (即当前对话，) 以及长期记忆 (例如客户数据库、过往交互记录)。旅行智能体可能会“记住”你喜欢靠窗座位。

---

### 不同类型的 AI 智能体

并非所有智能体的构建方式都相同。下面以旅行预订智能体为例，介绍几种主要类型：

| <strong>智能体类型</strong> | <strong>功能</strong> | <strong>旅行智能体示例</strong> |
|---|---|---|
| <strong>简单反射型智能体</strong> | 遵循硬编码规则——没有记忆，也不会规划。 | 看到投诉邮件 → 转发给客服。就这么简单。 |
| <strong>基于模型的反射型智能体</strong> | 维护一个关于世界的内部模型，并随着情况变化进行更新。 | 跟踪历史机票价格，并标记价格突然上涨的航线。 |
| <strong>基于目标的智能体</strong> | 心中有一个目标，并逐步想出如何实现它。 | 预订完整行程 (包括航班、租车和酒店，) 从你当前的位置出发，将你送达目的地。 |
| <strong>基于效用的智能体</strong> | 不只是寻找 <em>一个</em> 解决方案，而是通过权衡取舍找到 <em>最佳</em> 方案。 | 权衡成本与便利性，找到最符合你偏好的行程。 |
| <strong>学习型智能体</strong> | 通过从反馈中学习而不断改进。 | 根据行程结束后的调查结果调整未来的预订建议。 |
| <strong>分层智能体</strong> | 高层智能体将工作拆分为子任务，并委派给低层智能体。 | “取消行程”请求会被拆分为：取消航班、取消酒店、取消租车——分别由子智能体处理。 |
| **多智能体系统 (MAS)** | 多个独立智能体协同工作 (或相互竞争). | 协作型：不同智能体分别处理酒店、航班和娱乐活动。竞争型：多个智能体竞相以最优价格预订酒店房间。 |

Microsoft 平台还会根据谁负责运行编排来划分智能体——也就是决定下一步执行哪个步骤的逻辑。这些平台选项与上文按行为划分的类型不同：你的旅行助手可以使用 Microsoft 的编排功能，也可以使用自己的代码。请在 [第 02 课的 Microsoft 智能体类型一览](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## 何时使用 AI 智能体

你 <em>能</em> 使用 AI 智能体，并不意味着你总是 <em>应该</em>. 使用。以下情况最能发挥智能体的优势：

![何时使用 AI 智能体？](../../../translated_images/zh-CN/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>开放式问题</strong> ——解决问题的步骤无法预先编程时，需要 LLM 动态确定解决路径。
- <strong>多步骤流程</strong> ——需要在多个轮次中使用工具的任务，而不只是进行一次查询或生成。
- <strong>持续改进</strong> ——希望系统根据用户反馈或环境信号变得更智能时。

稍后我们将在 (以及何时 <em>不</em>) 使用 AI 智能体的 **构建可信赖的 AI 智能体** 课程中深入探讨这个话题。

---

## 智能体解决方案基础

### 智能体开发

构建智能体时，首先要定义 <em>它能做什么</em> ——包括它的工具、操作和行为。

本课程使用 **Microsoft Foundry Agent Service** 作为主要平台。它支持：

- 来自 OpenAI、Mistral 和 Meta 等提供商的模型 (Llama)
- 来自 Tripadvisor 等提供商的授权数据
- 标准化的 OpenAPI 3.0 工具定义

### 智能体模式

你通过提示与 LLM 交互。使用智能体时，你无法总是手动精心编写每一条提示——智能体需要在多个步骤中采取行动。这时就需要 <strong>智能体模式</strong> 。它们是可复用的策略，可用于以更具扩展性和可靠性的方式提示和编排 LLM。

本课程围绕最常见、最实用的智能体模式展开。

### 智能体框架

智能体框架为开发者提供现成的模板、工具和基础设施，用于构建智能体。它们让以下工作更轻松：

- 连接工具和功能
- 观察智能体正在执行的操作 (并在出现问题时进行调试)
- 支持多个智能体协作

本课程将重点介绍 **Microsoft Agent Framework (MAF)** 以构建可用于生产环境的智能体。

---

## 代码示例

运行 Python 笔记本之前，请完成 [课程设置和登录检查](../00-course-setup/README.md#verify-your-setup)。拥有可访问 Foundry 项目的个人 Microsoft 帐户即可。

- 🐍 Python： [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET： [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有疑问？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) 与其他学习者交流、参加办公时间，并在社区中获得有关 AI 智能体问题的解答。


---

## 对本智能体进行冒烟测试 (可选)

学会在 [第 16 课](../16-deploying-scalable-agents/README.md)中部署智能体后，你可以为本课的智能体添加快速的部署后健康检查， `TravelAgent` 使用现成目录 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json)。请参阅 [`tests/README.md`](../tests/README.md) 了解如何运行。

---

## 上一课

[课程设置](../00-course-setup/README.md)

## 下一课

[探索智能体框架](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->