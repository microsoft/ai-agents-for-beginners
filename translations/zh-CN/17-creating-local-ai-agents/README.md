# 使用 Microsoft Foundry Local 和 Qwen 创建本地 AI 智能体

![创建本地 AI 智能体](../../../translated_images/zh-CN/lesson-17-thumbnail.f86434c595a408fc.webp)

上一课将智能体扩展 <em>到云端</em> 这一课则将它们带 <em>回本地</em> 并运行在单台机器上。学完后，你将拥有一个可用的工程助手，它能够推理、调用工具、读取文件并搜索文档—— **完全不进行云端推理.**

为什么要这样做？在实际工程工作中，以下三个原因经常会遇到：

- **隐私.** 代码和文档不会离开本机。没有提示词、代码片段或客户数据会越过网络边界。
- **成本.** 本地推理没有按 token 计费。你可以整天反复试验，成本只有电费。
- **离线.** 在飞机上、安全设施中或发生服务中断时，智能体仍然可以工作。

但你需要用一个 **小型语言模型 (SLM)** 来替代前沿云模型，让它在 CPU、GPU 或 NPU 上运行。本课讲的是如何构建在这一限制下表现 <em>出色</em> 的智能体，而不是假装这种限制不存在。

## 简介

本课将介绍：

- **小型语言模型 (SLM)** ——它们是什么、擅长什么，以及不擅长什么。
- **Microsoft Foundry Local** ——一个可在设备上下载并提供模型服务的运行时，通过 **兼容 OpenAI 的 API**.
- **Qwen 函数调用模型** ——能够可靠生成工具调用的 SLM，这正是让本地 <em>智能体</em> (而不只是本地聊天) 成为可能的关键。
- **本地工具、本地 RAG 和本地 MCP** ——无需云端即可赋予智能体能力。
- <strong>混合模式</strong> ——何时使用本地方案，何时使用云端方案。

## 学习目标

完成本课后，你将了解如何：

- 说明 SLM 的权衡取舍，并选择合适的本地智能体使用场景。
- 使用 Foundry Local 在本地提供 Qwen 模型服务，并通过兼容 OpenAI 的端点连接它。
- 构建完全在工作站上运行的工具调用智能体。
- 使用本地向量数据库，为自己的文档添加本地 RAG (Chroma).
- 将智能体连接到本地 MCP 服务器，并思考混合本地/云端架构。

## 先修条件

本课假定你已完成前面的课程，并且熟悉以下内容：

- [工具使用](../04-tool-use/README.md) (第 4 课) 和 [智能体式 RAG](../05-agentic-rag/README.md) (第 5 课).
- [智能体协议 / MCP](../11-agentic-protocols/README.md) (第 11 课).
- Microsoft [Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 课).

你还需要：

- 一台开发工作站。 **8 GB 内存是较为现实的最低要求**; 16 GB 及以上用起来更从容。GPU 或 NPU 会有帮助，但不是必需的。
- **Microsoft Foundry Local** 已安装 (请参阅下方的设置部分).
- Python 3.12+ 以及仓库中的软件包 [`requirements.txt`](../../../requirements.txt)，以及 `foundry-local-sdk` (2.x), `openai`，还有 `chromadb` 本课所需的软件包。

## 小型语言模型：本地工作的合适工具

前沿云模型拥有数千亿个参数，背后还有一座数据中心。SLM 只有几十亿个参数，而且必须装进笔记本电脑的内存。这种差异意味着我们需要设定明确的预期。

**SLM 擅长:**

- 结构明确、范围有限的任务——分类、提取，以及对已知文档进行摘要。
- <strong>工具调用</strong> ——决定要调用哪个函数，以及传入哪些参数。
- 针对你自己的数据进行快速、低成本且私密的迭代。

**SLM 较弱的方面:**

- 开放式、多跳推理，以及对大型上下文进行推理。
- 广泛的世界知识 (它们见过的内容较少，也更容易遗忘).

因此，本地智能体的制胜策略是： **让 SLM 负责协调，让工具承担繁重工作.** 模型不需要 <em>了解</em> 你的代码库——它只需要知道何时调用 `read_file` 以及 `search_docs`。这正好发挥了 SLM 的优势。

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** 是一款轻量级运行时，可在你的设备上下载、管理并提供模型服务。对我们来说，它最重要的特性是提供了一个 **兼容 OpenAI 的 HTTP 端点** ——这意味着 OpenAI SDK 和 Microsoft Agent Framework 的 OpenAI 客户端只需更改 `base_url`即可使用。你学过的智能体构建知识都可以直接迁移；唯一的变化是端点从云端切换到了 `localhost`.

Foundry Local 还会自动为你的硬件选择最合适的模型版本——CPU 版本、CUDA/GPU 版本或 NPU 版本——因此你不必针对每台机器手动优化。

### 设置

安装 Foundry Local (请参阅 [文档](https://learn.microsoft.com/azure/foundry-local/get-started) 了解适用于你操作系统的说明)然后确认其正常运行：

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

服务运行后，你就有了一个本地的、兼容 OpenAI 的端点 (通常是 `http://localhost:PORT/v1`)。此笔记本会使用 `foundry-local-sdk` 下载并加载模型、启动端点，然后从 SDK 读取 URL，因此你不必对端口进行硬编码。

## Qwen 函数调用：为何重要

智能体只有能够调用工具，才称得上智能体。许多 SLM 可以聊天，但生成的工具调用并不可靠，格式也可能错误。 **Qwen** 模型经过函数调用训练，能够持续生成格式正确的工具调用结构——这正是将本地聊天模型变成本地 <em>智能体</em>.

的关键。流程还是你熟悉的标准工具调用循环，只不过是在设备上运行：

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## 本地 RAG

文档搜索是本地智能体大显身手的地方。与其寄希望于 SLM 记住框架文档，不如将这些文档嵌入到一个 <strong>本地向量数据库</strong> 中，让智能体按需检索相关内容块。

我们使用 **Chroma**, 这是一款嵌入式向量存储，无需管理服务器即可在进程内运行。整个流程完全在本地进行：本地嵌入模型 → 本地向量 → 本地检索 → 本地 SLM。

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

这与第 5 课中的智能体式 RAG 模式相同——唯一的变化是所有组件都在你的设备上运行。

## 本地 MCP 服务器

[MCP](../11-agentic-protocols/README.md) 是一种传输协议，而不是云服务。MCP 服务器可以作为本地进程运行在 `stdio`上，通过标准协议向智能体公开工具。这样你就可以完全离线地重复使用日益丰富的 MCP 服务器生态系统，包括文件系统访问、git 操作和数据库查询。

其安全状况与云端不同，但并非没有风险：本地 MCP 服务器仍以你的用户权限运行，因此要限制它可以访问的内容 (例如只允许访问项目目录，而不是整个主目录) 并将其输出视为需要验证的输入。

## 云端与本地的混合模式

本地优先不等于只能本地运行。成熟的系统会根据敏感程度和任务难度进行路由：

| 场景 | 运行位置 |
| --- | --- |
| 敏感代码 / 数据，或离线时 | **本地 SLM** |
| 简单、范围明确的任务 | **本地 SLM** (成本低、速度快) |
| 针对非敏感数据的高难度多跳推理 | <strong>云模型</strong> |
| 发生服务中断时的所有任务 | **本地 SLM** (平稳降级) |

这与第 16 课中的 <strong>模型路由</strong> 理念相同——只不过现在其中一个“模型”就是你自己的机器。稳健的设计会在云端不可用时回退到本地，因此智能体只是性能下降，而不会彻底失效。

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## 动手实验：本地工程助手

打开 [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) 并完成练习。你将构建一个 <strong>本地工程助手</strong> 它完全在你的工作站上运行，并且能够：

1. <strong>调用工具</strong> ——通过 Foundry Local 使用 Qwen 函数调用。
2. <strong>执行本地文件操作</strong> ——列出并读取项目目录中的文件。
3. <strong>分析代码</strong> ——报告源文件的基本指标。
4. <strong>搜索文档</strong> ——使用 Chroma 对文档文件夹进行本地 RAG。
5. **使用 MCP** ——连接到本地 MCP 服务器 (如果未配置服务器，则优雅地跳过).

整个过程中不会使用云端推理。

### 演练

助手通过兼容 OpenAI 的端点连接到 Foundry Local，因此智能体代码看起来几乎与云端课程中的代码完全相同——只有客户端发生变化：

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

这些工具是普通的 Python 函数，作用范围限定在项目目录内：

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

请注意沙箱检查——即使在本地，能够读取任意路径的工具也会带来风险。此笔记本会将每个工具的作用范围都限制在单个项目根目录内。

## 知识检查

在开始作业前，先测试一下你对内容的理解。

**1. 列举两个在本地而非云端运行智能体的具体理由.**

<details>
<summary>答案</summary>

以下任意两项： <strong>隐私</strong> (代码和数据不会离开设备), <strong>成本</strong> (无需按 token 支付推理费用)以及 <strong>离线能力</strong> (无需网络即可工作——例如在飞机上、安全设施中或服务中断期间)。法规/要求禁止将数据发送到设备外的合规限制，也是隐私方面的常见原因。
</details>

**2. 本地智能体中，SLM 与其工具之间推荐如何分工？为什么？?**

<details>
<summary>答案</summary>

让 SLM 负责 <strong>协调</strong> (决定调用哪个工具以及传入哪些参数) 并让 <strong>工具承担繁重工作</strong> (例如读取文件、检索文档和计算结果)。SLM 擅长工具选择等范围明确的决策，但不擅长广泛的知识和长链多跳推理，因此借助工具正好能发挥它们的优势。
</details>

**3. 是什么让云端智能体代码能够与 Foundry Local 搭配使用？?**

<details>
<summary>答案</summary>

Foundry Local 提供了一个 **兼容 OpenAI 的 HTTP 端点**. 只需更改 `base_url` (并使用本地占位 API 密钥)，OpenAI SDK 和 Agent Framework 的 OpenAI 客户端就能与之配合使用。智能体代码的其他部分都保持不变。
</details>

**4. 为什么我们特意使用 Qwen 函数调用模型，而不是任意一种 SLM？?**

<details>
<summary>答案</summary>

因为智能体必须能够可靠地生成格式正确的 <strong>工具调用</strong>. 许多 SLM 可以聊天，但生成的工具调用结构可能格式错误或不一致。Qwen 模型经过函数调用训练，能够持续生成一致的工具调用，这正是将本地聊天模型变成可用的本地智能体的关键。
</details>

**5. 在本地 RAG 流程中，哪些组件在本机上运行？?**

<details>
<summary>答案</summary>

所有组件：嵌入模型、向量数据库 (Chroma，存储在磁盘上)、检索步骤以及 SLM。文档在本地进行嵌入、存储和检索，再由本地模型进行推理——没有任何组件会接触云端。
</details>

**6. 本地 MCP 服务器在你的机器上运行。这是否意味着它自动就是安全的？你仍然应该采取什么预防措施？?**

<details>
<summary>答案</summary>

不是。本地 MCP 服务器以你的用户权限运行，因此你能访问的内容，它也可能访问。请将其访问范围限制在所需内容内 (例如，仅允许访问单个项目目录，而不是整个主目录) 并在采取行动前将其输出视为需要验证的输入。
</details>

**7. 描述一条合理的混合路由规则，其中包含本地模型.**

<details>
<summary>答案</summary>

将敏感请求或离线请求路由到本地 SLM；为了速度和成本，将简单且范围明确的任务路由到本地 SLM；将针对非敏感数据的高难度多跳推理路由到云模型；如果云端不可用，则回退到本地 SLM，使智能体平稳降级而不是失效。这就是第 16 课中的模型路由 (第 16 课) 只不过将本地机器作为其中一个模型。
</details>

**8. 运行本课本地智能体所需的现实最低内存是多少？增加内存又有什么好处？?**

<details>
<summary>答案</summary>

大约 **8 GB** 是较为现实的最低要求；16 GB 及以上用起来更从容。更多内存能让你运行更大、能力更强的模型，并在内存中保留更多上下文。GPU 或 NPU 可以加快推理速度，但并非必需——没有可用加速器时，Foundry Local 会选择 CPU 版本。
</details>

## 作业

将本地工程助手扩展为一个 <strong>本地文档审查助手</strong> 用于你选择的小型项目 (如果愿意，也可以使用此仓库中的某个课程文件夹).

提交内容应包括：

1. **将一个实际的文档/代码文件夹** 编入 Chroma 索引 (至少包含五个文件).
2. **添加一个 `find_todos` 工具**，扫描项目中的 `TODO`/`FIXME` 注释，并返回它们及其文件和行号 — 保持与 `read_file` 相同的沙盒检查。
3. <strong>向代理提出三个问题</strong>，促使它组合使用工具：一个纯 RAG 问题，一个需要读取特定文件的问题，以及一个需要查找 TODO 的问题。
4. <strong>进行测量</strong>：记录三个响应各自的耗时，并将其记在一个 Markdown 单元格中。评论一下对于你的预期工作流而言，这种延迟是否可以接受。

然后写一小段文字，说明对于这个审查器，**你会将哪些内容迁移到云端，哪些内容保留在本地**，以及原因。评估依据是本地组件是否正确连接，以及你的混合推理是否合理 — 而不是模型质量。

## 总结

在本课中，你构建了一个完全在自己的计算机上运行的代理：

- **SLM** 以牺牲覆盖广度为代价，换取隐私、低成本和离线运行能力 — 当它们负责<strong>编排工具</strong>而不是独自承载所有知识时，表现尤为出色。
- **Foundry Local** 通过<strong>兼容 OpenAI 的终端节点</strong>在设备上提供模型服务，因此只需一行代码改动，你的云端代理代码就可以迁移使用。
- <strong>Qwen 函数调用模型</strong>使可靠的本地工具调用 — 进而使本地<em>代理</em> — 成为可能。
- **本地 RAG**（Chroma）和<strong>本地 MCP</strong>让代理无需离开计算机即可获得能力。
- <strong>混合模式</strong>可以根据敏感性和难度进行路由，并在本地提供平稳的故障回退。

至此，部署历程告一段落：第 16 课将代理扩展到 Microsoft Foundry，而本课则将它们缩小到单台工作站。下一课将转向如何保障已部署代理的安全。

## 更多资源

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Microsoft Foundry Local 文档</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文档</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen 函数调用文档</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">模型上下文协议（MCP）</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma 向量数据库</a>

## 上一课

[部署可扩展的代理](../16-deploying-scalable-agents/README.md)

## 下一课

[保障 AI 代理的安全](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->