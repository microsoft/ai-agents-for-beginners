# 智能体冒烟测试

此文件夹包含 <strong>冒烟测试目录</strong> 用于本课程中构建的智能体。
冒烟测试是一种成本低、速度快的检查，用于确认 **已部署的 Microsoft Foundry 托管
智能体** 可访问、能够响应，并遵循其最基本的提示
预期。这是第一道关卡——不能替代完整评估
流程，相关内容请参见 [第10课](../10-ai-agents-production/README.md) 和
[第16课](../16-deploying-scalable-agents/README.md).

这些目录供 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action 通过 [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
工作流使用。

## 如何运行

1. <strong>部署该课程的智能体</strong> 作为托管智能体部署到 Microsoft Foundry (参见
   第16课了解部署工作流)。请记下 <strong>智能体名称</strong> 以及你的
   **Foundry 项目端点**.
2. 添加以下仓库机密 (设置 → 机密和变量 → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`。联合
   身份仅调用已部署的智能体；请分配 **Foundry Agent Consumer**
   角色；如果要测试多个智能体，也可以在项目范围内分配。它不
   需要开发者的 **Foundry User** 角色。参见 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. 从 **Actions 选项卡中** 运行 **Smoke-test hosted agents** 并选择
   `tests_file` 该课程对应的，然后提供匹配的 `agent_name` 和
   `project_endpoint`.

## 目录 → 课程 → 智能体名称

| 目录 | 课程 | 将智能体部署为 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI 智能体简介](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – 工具使用](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – 智能体 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – 部署可扩展的智能体](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## 哪些课程包含冒烟测试？

冒烟测试适用于以下课程：你会在这些课程中 **部署一个智能体，** 其文本回复可以
与已知内容进行断言比对。概念性课程、仅在本地运行的课程，
或会生成非确定性创意输出的课程会被有意排除：

- **第17课 (创建本地 AI 智能体)** 完全在你的工作站上运行，使用
  Foundry Local，且不会 <strong>向外</strong> 提供 Foundry Responses 端点，因此此
  操作不适用。请在本地运行笔记本进行验证。
- 设计模式和理论课程 (02, 03, 06, 07, 09, 12) 不会提供一个可
  部署的智能体供冒烟测试。

## 目录架构 (快速参考)

每个目录都是一个 JSON 文档，包含顶层 `tests` 数组。每个条目都会 POST
一个提示，并对回复进行断言：

| 字段 | 含义 |
|-------|---------|
| `id` | 打印在日志中的唯一步骤标识符。 |
| `description` | 人类可读的用途说明。 |
| `prompt` | 发送给智能体的消息。 |
| `assertions.status` | 预期的 HTTP 状态码 (默认值为 200). |
| `assertions.contains_any` | 回复包含以下任一子字符串即通过。 |
| `assertions.contains_all` | 回复包含所有子字符串即通过。 |
| `assertions.contains_none` | 回复不包含其中任何子字符串即通过。 |
| `save_response_id_as` | 保存回复 ID，供后续多轮步骤使用。 |
| `use_previous_response_id` | 将本轮消息与已保存的回复 ID 链接后发送。 |

断言采用不区分大小写的子字符串检查。请参见
[操作文档](https://github.com/marketplace/actions/ai-smoke-test) 了解
完整架构，包括由 Foundry 管理的对话资源。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->