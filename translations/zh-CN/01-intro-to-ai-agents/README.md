[![AI 代理简介](../../../translated_images/zh-CN/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(点击上方图片观看本课视频)_

# AI 代理及其应用案例简介

欢迎来到<strong>AI 代理入门</strong>课程！本课程将为您提供基础知识——以及实际可用的代码——帮助您从零开始构建 AI 代理。

来<a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord 社区</a>打个招呼吧——这里聚集了许多学习者和 AI 构建者，乐于回答您的问题。

在开始动手构建之前，让我们先确认一下什么是 AI 代理，以及什么时候适合使用它。

---

## 简介

本课内容包括：

- 什么是 AI 代理，以及它们的不同类型
- AI 代理最适合处理的任务类型
- 设计代理解决方案时会用到的核心构建模块

## 学习目标

完成本课后，您应该能够：

- 解释 AI 代理是什么，以及它与普通 AI 解决方案的区别
- 了解何时应该使用 AI 代理（以及何时不该使用）
- 为现实问题绘制一个基本的代理解决方案设计方案

---

## AI 代理的定义及类型

### 什么是 AI 代理？

下面是一个简单的理解方式：

> **AI 代理是使大型语言模型（LLM）能够真正“做事”的系统——它们赋予模型工具和知识，使其能对世界采取行动，而不仅仅是回应提示。**

让我们详细拆解一下：

- <strong>系统</strong> — AI 代理不仅仅是一个单一事物。它是多个组件协同工作的集合。每个代理核心都拥有三部分：
  - <strong>环境</strong> — 代理工作的空间。以旅行预订代理为例，这就是预订平台本身。
  - <strong>传感器</strong> — 代理如何读取当前环境状态。我们的旅行代理可能会检查酒店空房或机票价格。
  - <strong>执行器</strong> — 代理如何采取行动。旅行代理可能预订房间、发送确认或取消预订。

![什么是 AI 代理？](../../../translated_images/zh-CN/what-are-ai-agents.1ec8c4d548af601a.webp)

- <strong>大型语言模型</strong> — 代理存在于 LLM 出现之前，但正是 LLM 让现代代理如此强大。它们能理解自然语言，基于上下文推理，并将模糊的用户请求转化为具体的行动计划。

- <strong>执行动作</strong> — 没有代理系统时，LLM 仅仅生成文本。在代理系统中，LLM 能真正<em>执行</em>步骤——搜索数据库、调用 API、发送消息。

- <strong>访问工具</strong> — 代理能使用哪些工具取决于（1）其运行环境和（2）开发者为其赋予的权限。旅行代理可能能搜索航班但不能编辑客户记录——这取决于你如何配置。

- **记忆 + 知识** — 代理可以拥有短期记忆（当前对话）和长期记忆（客户数据库、过往互动）。旅行代理可能“记得”你偏爱靠窗座位。

---

### AI 代理的不同类型

并非所有代理都是相同构建的。下面以旅行预订代理为例，介绍主要类型：

| <strong>代理类型</strong> | <strong>功能说明</strong> | <strong>旅行代理示例</strong> |
|---|---|---|
| <strong>简单反射代理</strong> | 遵循硬编码规则——无记忆，无规划。 | 看到投诉邮件 → 转发给客户服务。仅此而已。 |
| <strong>基于模型的反射代理</strong> | 保持一个世界内部模型，并随变化更新。 | 跟踪历史航班价格，标记突然变贵的航线。 |
| <strong>目标导向代理</strong> | 有具体目标，逐步规划如何达成。 | 预订完整行程（机票、汽车、酒店），从当前位置出发抵达目的地。 |
| <strong>效用型代理</strong> | 不仅找到<em>一个</em>解决方案，而是权衡得失找到<em>最佳</em>方案。 | 在成本与便利间权衡，找到最符合你偏好的行程。 |
| <strong>学习代理</strong> | 通过反馈不断改进表现。 | 根据行程后调查结果调整未来预订推荐。 |
| <strong>分层代理</strong> | 高级代理将任务分解给低级代理处理。 | “取消行程”请求拆分为：取消航班、取消酒店、取消租车——各由子代理处理。 |
| **多代理系统（MAS）** | 多个独立代理协作或竞争。 | 合作型：各代理分别管理酒店、航班和娱乐。竞争型：多代理竞价出售酒店房间。 |

微软平台还根据谁负责协调——决定下一步动作的逻辑——对代理进行分类。这些平台选择与上述基于行为的类型是独立的：你的旅行助手可以使用微软的协调机制，也可以使用你的自定义代码。可参考[第二课微软代理类型一览](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)比较各选项。

---

## 何时使用 AI 代理

仅仅因为你<em>能</em>用 AI 代理，不代表你总是<em>应该</em>用。以下情境是代理特别擅长的：

![何时使用 AI 代理？](../../../translated_images/zh-CN/when-to-use-ai-agents.54becb3bed74a479.webp)

- <strong>开放性问题</strong> — 解决步骤无法预先编程时。你需要 LLM 动态找到解决路径。
- <strong>多步骤流程</strong> — 需要多轮使用工具的任务，而非单次查询或生成。
- <strong>持续改进</strong> — 希望系统根据用户反馈或环境信号变得更智能。

我们将在课程后续的<strong>构建可信 AI 代理</strong>一课中深入探讨何时（及何时<em>不</em>）适用 AI 代理。

---

## 代理解决方案基础

### 代理开发

构建代理时，首先要定义<em>它能做什么</em>——它的工具、动作和行为。

本课程使用<strong>Microsoft Foundry Agent Service</strong>作为主要平台。它支持：

- 来自 OpenAI、Mistral、Meta（Llama）等供应商的模型
- 来自 Tripadvisor 等供应商的授权数据
- 标准化的 OpenAPI 3.0 工具定义

### 代理模式

你通过提示与 LLM 交互。使用代理时，不能总是手工编写每个提示——代理需要跨多步执行操作。这时就用到了<strong>代理模式</strong>。它们是可重用的提示与协调 LLM 的策略，更加可扩展、可靠。

本课程围绕最常用和最有用的代理模式展开。

### 代理框架

代理框架为开发者提供现成模板、工具和基础设施，帮助构建代理。它简化了：

- 连接工具和功能
- 观察代理行为（及调试异常）
- 多代理间协作

本课程侧重于面向生产应用的<strong>Microsoft Agent Framework (MAF)</strong>。

---

## 代码示例

准备好实操了吗？以下是本课的代码示例：

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## 有疑问吗？

加入 [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)，与其他学习者交流，参加办公室时间，并向社区提问 AI 代理相关问题。


---

## 代理烟雾测试（可选）

在你学会在[第16课](../16-deploying-scalable-agents/README.md)部署代理后，可以为本课的 `TravelAgent` 添加一个快速的部署后健康检查，使用现成目录 [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json)。详情请见 [`tests/README.md`](../tests/README.md)。

---

## 上一课

[课程设置](../00-course-setup/README.md)

## 下一课

[探索代理框架](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->