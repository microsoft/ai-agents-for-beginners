# 在 Microsoft Foundry 中创建代理

在本练习中，你将在 Microsoft Foundry 项目中创建一个提示代理，并使用虚构的航班信息对其进行测试。Foundry 会存储模型、指令和工具的一个版本，并在你调用代理时运行提示代理循环。本练习不会连接真实航空公司，也不会预订航班。

## 先决条件

- Azure 订阅，以及一个已部署聊天模型的 Microsoft Foundry 项目。
- 项目中分配了 **Foundry 用户** 角色。请按照 [课程设置](../00-course-setup/README.md) 中的说明登录并验证访问权限。
- 项目所在区域中有可用的模型部署。模型调用可能会产生费用。

## 创建提示代理

1. 打开 [Microsoft Foundry](https://ai.azure.com) 并选择你的项目。
2. 在项目主页的 <strong>构建代理</strong>, 下，选择 <strong>创建代理</strong>.
3. 输入一个唯一的代理名称，例如 `flight-assistant-demo`.
4. 选择一个已部署的模型。
5. 添加如下指令：

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. 选择 <strong>创建</strong> 以打开代理操场。如果系统提示，请查看并保存代理定义。

## 测试多轮对话

1. 提问： `What time does Northstar 204 depart?`
2. 提出后续问题： `Which cities does it connect?`
3. 确认代理的回答基于虚构的指令，并且能在同一对话中理解后续问题。

该代理没有实时航班数据。它的回答用于演示由指令驱动的提示代理的行为，并非旅行信息。

## 试用 Microsoft Copilot harness 预览版

Microsoft Copilot harness 是一种可选运行时，适用于 <strong>新的提示代理</strong>, 并非一种单独的代理类型。要在门户中试用，请再创建一个提示代理，并在创建时选择 **使用 Microsoft Copilot harness** 。在当前预览版中，你无法将现有代理切换到此运行时。

项目必须位于受支持的区域，并且使用支持推理和工具调用的模型。默认情况下，预览版会启用隔离工作区工具，但须遵守服务和组织策略。请使用虚构数据进行测试，查看 [Copilot harness 指南](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)中的预览版限制，并且不要将此预览版用于生产工作负载。

有关 SDK 操作方式，请参阅可运行的 [提示代理 harness 示例](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)。该示例会创建一个名称唯一的代理，通过代理范围的 Responses 终结点调用它，然后删除对话和代理。

## 需要使用自有代码时，请选择托管代理

托管代理采用不同的部署方式：你提供应用程序代码和框架，Foundry 则运行生成的服务。部署需要额外的项目权限和服务设置；提示代理定义或单独的本地 `ResponsesHostServer` 并不会部署代码。

请按照最新的 [托管代理快速入门](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) 及其 [Microsoft Agent Framework Responses 示例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)进行操作。该文档介绍了项目权限、模型和跟踪先决条件、部署、调用和清理。有关本地框架代理与已部署代理的区别，请参阅 [第 16 课](../16-deploying-scalable-agents/README.md).

## 清理

如果不再需要，请仅删除你创建的演示代理。如果其他课程或学习者仍在使用共享项目和模型部署，请保留它们。SDK harness 示例会自动删除其创建的版本和对话。

## 延伸阅读

- [创建提示代理](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry 中的提示代理](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [将 Microsoft Copilot harness 与提示代理配合使用 (预览版)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [部署托管代理](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry 基于角色的访问控制](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->