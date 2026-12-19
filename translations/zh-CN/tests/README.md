# 智能体冒烟测试

## Notebook 运行器回归检查

使用 `python -m unittest discover -s tests -p test_validate_notebooks.py` 运行
PATH 中的 PowerShell。 (`pwsh`) 这些离线检查使用存根解释器和
临时 Notebook；它们不会执行 Notebook 单元格、使用 Azure 凭据，
也不需要课程依赖项。它们会验证执行需要明确的
信任和选择，同时 `-List` 绝不会启动 Python。实时 Notebook 执行
是另一项操作，需要先检查运行器和所选 Notebook；请参阅
这份 [验证指南](../.agents/skills/testing-course-samples/SKILL.md).

## 托管智能体冒烟测试

此文件夹存放 <strong>冒烟测试目录</strong> 供你在课程中构建的智能体使用。
冒烟测试是一种低成本、快速的检查，用于确认 **已部署的 Microsoft Foundry 托管
智能体** 可访问、能够响应，并遵循最基本的提示要求。
这是第一道关卡——不能替代你将在
中学习的完整评估 [第 10 课](../10-ai-agents-production/README.md) 以及
[第 16 课](../16-deploying-scalable-agents/README.md).

这些目录由以下工具使用： [AI 冒烟测试](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action，通过 [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
工作流。

## 如何运行

1. <strong>将本课的智能体</strong> 部署到 Microsoft Foundry，作为托管智能体 (请参阅
   第 16 课中的部署工作流)。记下 <strong>智能体名称</strong> 以及你的
   **Foundry 项目终结点**.
2. 添加以下仓库机密 (设置 → 机密和变量 → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`。联合
   身份仅调用已部署的智能体；请在智能体范围内分配 **Foundry Agent Consumer**
   角色；如果要测试多个智能体，也可以在项目范围内分配。它不
   需要开发者的 **Foundry User** 角色。请参阅 [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. 在 **Actions** 选项卡中，运行 <strong>托管智能体冒烟测试</strong> 并选择
   `tests_file` 对应的课程，然后提供匹配的 `agent_name` 以及
   `project_endpoint`.

## 目录 → 课程 → 智能体名称

| 目录 | 课程 | 将智能体部署为 |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI 智能体简介](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – 工具使用](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – 智能体 RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – 部署可扩展的智能体](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## 哪些课程有冒烟测试？

冒烟测试适用于以下课程：你会在这些课程中 <strong>部署智能体</strong> 其文本回复可以
与已知内容进行断言验证。概念性课程、仅在本地运行的课程，
或生成非确定性创意内容的课程则有意排除在外：

- **第 17 课 (创建本地 AI 智能体)** 完全在你的工作站上运行，使用
  Foundry Local，且不会 <strong>向外提供</strong> Foundry Responses 终结点，因此此
  操作不适用。请在本地运行 Notebook 来验证。
- 设计模式和理论课程 (02, 03, 06, 07, 09, 12) 不会附带单个
  可部署的智能体供冒烟测试。

## 目录架构 (快速参考)

每个目录都是一个 JSON 文档，其中包含顶层 `tests` 数组。每个条目都会 POST
一条提示，并对回复进行断言：

| 字段 | 含义 |
|-------|---------|
| `id` | 显示在日志中的唯一步骤标识符。 |
| `description` | 面向用户的用途说明。 |
| `prompt` | 发送给智能体的消息。 |
| `assertions.status` | 预期的 HTTP 状态码 (默认值为 200). |
| `assertions.contains_any` | 如果回复包含以下任一子字符串，则通过。 |
| `assertions.contains_all` | 如果回复包含以下所有子字符串，则通过。 |
| `assertions.contains_none` | 如果回复不包含以下任何子字符串，则通过。 |
| `save_response_id_as` | 保存回复 ID，供后续多轮步骤使用。 |
| `use_previous_response_id` | 将此轮消息与已保存的回复 ID 关联后发送。 |

断言使用不区分大小写的子字符串检查。请参阅
[操作文档](https://github.com/marketplace/actions/ai-smoke-test) 以了解
完整架构，包括 Foundry 管理的对话资源。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->