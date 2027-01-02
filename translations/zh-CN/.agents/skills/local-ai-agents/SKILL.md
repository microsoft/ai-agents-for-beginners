---
name: local-ai-agents
license: MIT
description: 构建完全运行在开发者工作站上的本地优先 AI 智能体，使用 Microsoft Foundry Local 和支持 Qwen 函数调用的模型。涵盖小型语言模型
  (SLM)、兼容 OpenAI 的本地端点、沙盒化本地工具、使用 Chroma 的本地 RAG、本地 MCP 服务器、混合云端/本地路由，以及隐私、成本和离线方面的权衡。基于《AI
  Agents for Beginners》第 17 课。适用于：在本地运行智能体、离线智能体、设备端智能体、Foundry Local、Qwen 函数调用、本地工具调用、本地
  RAG、Chroma 向量数据库、本地 MCP 服务器、保护隐私的智能体、本地与云端混合智能体、小型语言模型智能体、在我的机器上运行的工程助手。不适用于：大规模将智能体部署到云端（使用
  deploying-scalable-agents / 第 16 课）、构建你的第一个智能体概念（第 01 课）、Foundry（云端）托管的智能体、GPU 集群
  / 服务端推理资源配置。
---
# 使用 Foundry Local 和 Qwen 创建本地 AI 智能体

> 《 [第 17 课——创建本地 AI 智能体](../../../17-creating-local-ai-agents/README.md).
> 使用它帮助学习者构建一个能够推理、调用工具并搜索文档的智能体
> 完全在自己的机器上运行——无需云端推理。所有建议都应以课程内容和可运行的笔记本为依据。
> 。

## 触发条件

当学习者希望进行以下操作时，启用此技能：
- 运行智能体 <strong>完全在设备本地</strong> 以满足隐私、成本或离线使用方面的需求。
- 使用 **Foundry Local** 在本地提供模型，并通过兼容 OpenAI 的端点连接。
- 使用 **支持函数调用的 Qwen** 模型来可靠地执行本地工具调用。
- 添加 **本地 RAG** (Chroma) 或 **本地 MCP 服务器**.
- 设计 <strong>混合</strong> 本地//云端路由策略。

## 核心思维模型

小型语言模型（SLM）以牺牲知识广度为代价，换取隐私、低成本和离线运行能力。制胜
策略是： **让 SLM 负责协调，让工具承担繁重工作.** 。
模型不必 <em>了解</em> 代码库——它只需知道何时调用
`read_file` 以及 `search_docs`。这正好发挥了 SLM 的优势 (有限范围的决策
，例如选择工具) ，并避开其弱项 (，即广泛的知识和漫长的多跳
推理).

## 为何选择这些特定组件

- **Foundry Local** 提供一个 **兼容 OpenAI 的 HTTP 端点**, ，因此云端智能体代码只需更改 `base_url` (并使用本地占位 API 密钥)即可迁移。它还会自动为机器选择最佳构建版本 (CPU/GPU/NPU) 。
- **Qwen** 模型经过函数调用训练，能够持续生成格式良好的工具调用——这正是将本地 <em>聊天</em> 模型转变为本地 <em>智能体</em>.
- **Chroma** 在进程内运行并将向量存储在磁盘上，因此整个 RAG 流程 (嵌入 → 存储 → 检索 → 推理) 都在本地进行。
- **MCP** 是一种传输协议，而不是云服务：MCP 服务器可以在本地通过 `stdio`.

## 基本设置

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM 是较为现实的最低配置；GPU/或 NPU 有帮助，但并非必需。

## 需要复现的关键模式

引导学习者查看笔记本
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- <strong>沙盒化工具</strong>: 每个文件工具都会解析路径，并拒绝访问单个项目根目录之外的任何内容——即使在本地运行，工具也会使用用户的权限。
- <strong>工具调用循环</strong>: 使用 OpenAI 工具架构注册工具，在本地执行所请求的工具，将结果反馈回去并重复此过程，直到生成最终答案。
- **本地 RAG**: 将文档插入 Chroma 集合； `search_docs` 返回排名前 k 的文本块。
- **本地 MCP**: 通过以下方式连接到本地服务器： `stdio`；将其范围限制在项目目录内，并验证其输出。

## 混合路由 (将本地模型作为可选模型之一)

| 情况 | 运行位置 |
|-----------|---------------|
| 敏感数据 / 离线 | 本地 SLM |
| 简单且范围明确的任务 | 本地 SLM (便宜、快速) |
| 对非敏感数据进行困难的多跳推理 | 云端模型 |
| 云服务中断 | 本地 SLM (优雅降级) |

这与第 16 课中的模型路由理念相似，只是将工作站作为其中一个
路由选项。优先采用可回退到本地的设计，这样智能体会逐渐降低
质量，而不是彻底失效。

## 助手的防护措施

- 确保每个文件/工具操作都限定在沙盒化的项目目录中。
- 如果学习者明确表示目标是保护隐私，/或离线使用，就不要将代码或数据发送到云端——让整个流程都在本地运行。
- 对 SLM 的质量设定现实的预期；应依靠工具和 RAG，而不是依赖模型记忆的知识。
- 请注意，第 17 课 <strong>没有</strong> Foundry Responses 端点，因此不适用云端冒烟测试操作——请在本地运行笔记本进行验证。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->