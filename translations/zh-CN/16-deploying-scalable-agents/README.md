# 使用 Microsoft Foundry 部署可扩展代理

![部署可扩展代理](../../../translated_images/zh-CN/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前为止，在本课程中，你已经构建了在笔记本电脑上运行、位于笔记本中，并由以下内容驱动的代理： `az login` 以及少量环境变量。这正是学习的正确方式，但并不适合运行一个在凌晨 3 点仍有数千名客户依赖的代理。

本课将探讨“它在我的机器上能运行”和“它能在生产环境中可靠且经济地运行”之间的差距。我们将使用 **Microsoft Foundry** 和 **Microsoft Foundry Agent Service**, 来弥合这一差距，并构建一个真正的客户支持代理，其中包含工具、检索、记忆、评估和监控。

## 简介

本课将涵盖：

- 以下两者之间的差异： <strong>原型代理</strong> 和 <strong>已部署的代理</strong>, 以及为什么这种转变主要涉及模型 <em>周边</em> 的一切。
- <strong>代理部署模式</strong> ：客户端托管、服务托管 (托管代理)以及工作流编排。
- Microsoft Foundry 上的 <strong>代理生命周期</strong> — 创建、版本管理、部署、评估、观测、退役。
- <strong>扩展策略</strong>: 模型路由、缓存、并发和无状态设计。
- <strong>可观测性</strong> 使用 OpenTelemetry 和 Foundry 跟踪。
- <strong>成本优化</strong> 通过模型选择、路由和评估门禁实现。
- <strong>企业注意事项</strong>: 治理、人工审批，以及如何在生产环境中安全运行 MCP 服务器。

## 学习目标

完成本课后，你将了解如何：

- 针对给定的代理工作负载选择合适的部署模式。
- 将代理部署到 Microsoft Foundry Agent Service，使其具备版本管理、治理和可观测性。
- 为代理添加跟踪检测，并配置一个在每次发布前运行的评估管道。
- 应用模型路由和缓存，在大规模场景下控制延迟和成本。
- 为高风险操作添加人工审批门禁，并以安全适用于生产环境的方式集成 MCP 服务器。

## 先修要求

本课假定你已完成前面的课程，并熟悉以下内容：

- 使用以下内容构建代理： [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 课).
- [工具使用](../04-tool-use/README.md) (第 4 课) 和 [代理式 RAG](../05-agentic-rag/README.md) (第 5 课).
- [代理记忆](../13-agent-memory/README.md) (第 13 课) 以及 [代理协议 / MCP](../11-agentic-protocols/README.md) (第 11 课).
- [可观测性与评估](../10-ai-agents-production/README.md) (第 10 课) — 本课直接以此为基础。

你还需要：

- 一个 **Azure 订阅** 以及一个 **Microsoft Foundry 项目** 其中至少部署了一个聊天模型。
- 已登录项目目录的 **Azure CLI** 并且在项目中具有 **Foundry User** 角色。请按照 [课程设置和登录检查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ 以及存储库中的软件包 [`requirements.txt`](../../../requirements.txt).

整个笔记本只需一个部署和内存中的策略数据。若要尝试两个路由层级，请将 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 设置为同一项目中的实际部署名称，例如 `gpt-6-luna` 用于小型层级， `gpt-5-mini` 用于大型层级。选择模型前，请查看 [Foundry 模型退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 。如需使用可选的 Azure AI Search，请同时提供 `AZURE_SEARCH_SERVICE_ENDPOINT` 以及位于 `AZURE_SEARCH_API_KEY`中的只读查询密钥。现有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必须包含可搜索的策略文本，并在可检索的 `content` 字段中返回这些文本。笔记本会查询索引，但不会创建或填充索引。

## 从原型到生产环境：究竟有哪些变化

原型代理和生产代理共享相同的核心循环——推理、调用工具、响应。变化在于这个循环周围的一切。模型可能只占生产代理的 20%；其余 80% 是运维骨架。

| 关注点 | 原型 | 生产环境 |
| --- | --- | --- |
| <strong>托管</strong> | 在笔记本中运行 | 作为托管服务运行，具有版本管理并逐步推出 |
| <strong>身份</strong> | 你的 `az login` 令牌 | 具有作用域 RBAC 的托管标识 |
| <strong>状态</strong> | 存储在内存中，重启后丢失 | 外部化 (线程存储、记忆服务) |
| <strong>故障</strong> | 你会看到回溯信息 | 重试、回退、死信、警报 |
| <strong>成本</strong> | “只要几美分” | 按请求跟踪、路由、缓存并设置预算 |
| <strong>质量</strong> | 你亲自检查输出 | 每次发布前自动评估 |
| <strong>信任</strong> | 你批准每项操作 | 对有风险的操作采用策略 + 人工介入 |

请记住这张表。下面的每个部分都对应其中的一行。

## 代理部署模式

你会使用三种模式，通常会组合使用。

在选择生产运行时之前，请比较 [第 02 课中的 Microsoft 代理类型概览](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指令和工具已足够，请选择 Foundry 提示代理；如果需要自己的框架、状态、中间件或多代理编排，请选择托管代理。带有 Microsoft Copilot 执行框架的提示代理 (预览版) 可添加由托管方式管理的多步骤文件、工具和技能处理，但 Microsoft 不建议在生产工作负载中使用此预览版。该执行框架是提示代理的一种运行时选择，并非独立的代理类型。

### 1. 客户端托管代理

代理对象位于 <em>你的</em> 应用程序进程中。你的代码直接调用模型提供程序；推理循环在你的服务中运行。之前每一课都是这样做的。

- <strong>适用场景</strong> 你需要完全控制循环、使用自定义中间件，或者要将代理嵌入现有后端。
- <strong>权衡</strong>: 你需要自行负责扩展、状态和弹性。

### 2. 托管代理 (Foundry Agent Service)

将自己的代理代码和框架打包到容器中。你的代码负责推理循环和编排；Foundry 运行容器，并提供终结点、身份、扩展能力和可观测性。这与提示代理不同，后者的编排也由 Foundry 负责。

- <strong>适用场景</strong> 你需要自己的框架、状态、中间件或多代理编排，同时由 Foundry 托管。
- <strong>权衡</strong>: 即使 Foundry 管理托管，你仍需维护代理逻辑和依赖项。

### 3. 代理工作流

多个代理 (和工具) 被组合成一个具有显式控制流的图——包括顺序步骤、分支、人工审批节点，以及可暂停和恢复的持久检查点。这是 Microsoft Agent Framework 的 <strong>工作流</strong> 能力在部署规模上的应用。

- <strong>适用场景</strong> 单个任务涉及多个专业代理，或需要在中途经过审批步骤。
- <strong>权衡</strong>: 环节更多；需要编排级别的可观测性。

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Microsoft Foundry 上的代理生命周期

部署代理并非一次性的 `push`。它是一个循环，和软件发布周期非常相似，因为它本质上就是软件发布周期。

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

沿用自 [第 10 课](../10-ai-agents-production/README.md): **的关键理念：离线评估是门禁，而非事后补充.** 新的代理版本只有通过评估阈值才会发布。随后，在线可观测性会将真实世界的故障反馈到离线测试集中。这就是整个循环。

## 扩展策略

扩展代理不同于扩展无状态 Web API，因为每个请求都可能触发多个成本高昂的模型和工具调用。四种技术可以应对大部分负载。

**无状态请求处理.** 不要在进程内存中保留任何按用户划分的状态。将对话线程持久化到 Foundry 线程存储或记忆服务中，这样任何实例都能处理任何请求。这让你可以水平扩展——增加实例，而无需粘性会话。

**模型路由.** 并非每个请求都需要你能力最强 (且成本最高的) 模型。将意图分类、简短事实回答等简单请求路由到小型快速模型，并将大型模型留给真正需要推理的场景。Foundry 的 **Model Router** 可以替你完成此事，你也可以自行实现轻量级分类器。你将在实验中构建 DIY 版本。

**响应缓存.** 许多支持查询都大同小异 (“如何重置我的密码？”)。缓存常见问题的答案，直接提供，而完全不调用模型。即使缓存命中率适中，也能显著降低成本和延迟。

**并发与背压.** 模型提供程序都有速率限制。限制并发，使用带指数退避的重试，并优雅地处理失败 (返回排队中的“我们正在处理”，总比返回 500 错误好).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## 生产环境中的可观测性

看不到的东西就无法运维。正如第 10 课所述，Microsoft Agent Framework 会原生发出 **OpenTelemetry** 跟踪——每次模型调用、工具调用和编排步骤都会成为一个 span。在生产环境中，你可以将这些 span 导出到 Microsoft Foundry (或任何兼容 OTel 的后端) 以便：

- 跨越每次模型和工具调用，端到端跟踪单个客户投诉。
- 监控 p50/和 p95 延迟以及随时间变化的每请求成本。
- 在错误率激增和成本异常时发出警报，赶在用户 (或财务团队) 察觉之前。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

诸如 `customer.tier` 和 `routed.model` 之类的属性，能将一堆跟踪数据转化为可解答的问题 (“企业客户是否过于频繁地被路由到小型模型？”).

## 成本优化

生产环境中代理的成本主要由令牌决定。按影响大小排序，有三个杠杆：

1. **选择合适规模的模型.** 通过评估门禁的小型模型，几乎总是比同样通过门禁的大型模型便宜。使用评估来 <em>证明</em> 小型模型已经足够好，而不是出于谨慎默认选择最大的模型。
2. **按复杂度路由.** 如上所述——只有需要大型模型推理的请求才支付大型模型的价格。
3. **积极缓存.** 最便宜的模型调用，就是你从未发起的调用。

评估门禁和成本控制是同一套方法的两个视角：评估告诉你 <em>质量下限</em>, 而路由和缓存则让你的 <em>成本</em> 尽可能接近该下限。

## 企业部署注意事项

**治理.** 托管代理会继承 Foundry 的 RBAC、内容安全和审计日志记录功能。为每个代理分配所需的最小权限托管标识——对知识库只读访问、对工单 API 的限定范围访问，仅此而已。

**人工介入.** 有些操作后果重大，不宜完全自动化——例如退款、删除账户、升级至法律团队。Microsoft Agent Framework 支持 <strong>需要审批的</strong> 工具：代理提出操作建议后，执行会暂停，由人工批准或拒绝，然后工作流继续运行。你已在 [第 6 课](../06-building-trustworthy-agents/README.md)中见过这个基本机制；这里将把它部署起来。

**生产环境中的 MCP.** [MCP](../11-agentic-protocols/README.md) 允许代理通过标准接口使用外部工具。在生产环境中，应将每个 MCP 服务器视为不可信边界：固定服务器版本，使用限定范围的身份运行，验证其输出，绝不向其暴露机密。MCP 服务器是一项依赖，而依赖项需要打补丁、审计并进行速率限制。

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

这三张图——开发、部署、运行时——展示的是代理在生命周期三个阶段的状态。接下来的实验将引导你构建它。

## 动手实验：可用于生产环境的客户支持代理

打开 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 并从头到尾完成练习。你将组装一个 **Contoso 客户支持代理** 并接入所有生产环境所需的功能：

1. <strong>工具调用</strong> — 查询订单状态并创建支持工单。
2. **RAG** — 从知识库中回答策略问题 (Azure AI Search，并提供内存回退方案，使笔记本无需 Search 资源也能运行).
3. <strong>记忆</strong> — 在多轮对话中记住客户信息。
4. <strong>模型路由</strong> — 复杂度分类器将每个请求路由到小型或大型模型。
5. <strong>响应缓存</strong> — 从缓存中响应重复问题。
6. <strong>人工审批</strong> — 每笔退款都会暂停以等待决策，超过阈值的退款则交由人员签字批准。
7. <strong>评估管道</strong> — 小型离线测试集为代理评分，并作为发布门禁。
8. <strong>可观测性</strong> — 为每个请求添加 OpenTelemetry 跟踪。

### 演练

笔记本经过组织，每个生产环境关注点都对应一个独立且可运行的部分。其核心是结合路由与缓存的请求处理程序：

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

用于把关发布的评估门禁如下所示：

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

请逐行阅读——笔记本刻意让这些基本构件保持简洁，避免将任何内容隐藏在框架调用之后。

## 使用冒烟测试验证已部署的智能体

上方的评估门禁会 <em>离线</em> 针对你的智能体对象运行。智能体作为托管智能体部署后，还需要再做一次成本更低的检查： **已部署的端点是否确实有响应?**

“成功”部署仅能证明控制平面接受了定义，并不能证明智能体会响应。缺少依赖项、模型路由配置错误或连接过期，都可能导致部署显示绿色却没有任何返回。一个 <strong>冒烟测试</strong> 可以在几秒内捕获这些问题，并在每次部署时运行，成本远低于完整评估。

本仓库提供了一个开箱即用的冒烟测试流水线，基于 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action：

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含适用于 Contoso 支持智能体的提示和断言 (基于政策的回答、订单查询、保持主题相关，以及多轮对话的连续性)。其他课程智能体的目录也放在旁边——参见 [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登录，并将每条提示 POST 到智能体的 Responses 端点；任何断言未通过都会使作业失败。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

部署智能体后，从 **Actions** 选项卡运行它，并提供 Foundry 项目端点和智能体名称。联合身份可调用该端点，而不会修改智能体：为其授予 **Foundry Agent Consumer** 对智能体的权限，或对项目授予该权限以测试多个智能体。可以把这些层级看作金字塔：冒烟测试 (是否可访问且有响应？) 每次部署时运行；离线评估 (是否足以发布？) 在晋级前运行；在线评估 (在实际运行中表现如何？) 持续运行。

## 知识检查

在开始作业之前，测试一下你对内容的理解。

**1. 生产环境中的智能体大约有多少部分是“模型”，其余部分是什么?**

<details>
<summary>答案</summary>

模型只是整个系统中的一小部分——常被认为约占 20%。其余部分是运行所需的骨架：托管和版本管理、身份与 RBAC、外部化状态、故障处理、成本跟踪、评估，以及人机协同控制。转向生产环境，主要是围绕 <em>推理循环</em> 构建其他所有部分。
</details>

**2. 什么时候应该选择托管智能体，而不是客户端托管的智能体?**

<details>
<summary>答案</summary>

如果你希望保留自己的框架和推理循环，同时让 Foundry 管理容器托管、端点、扩展、身份和可观测性，就选择托管智能体。你仍需维护自己的代码和依赖项。如果代码必须留在你自己的应用进程中，就选择客户端托管；如果还希望 Foundry 负责编排，则选择提示智能体。
</details>

**3. 为什么可扩展的智能体必须在自身进程内存中保持无状态?**

<details>
<summary>答案</summary>

这样任何实例都能处理任何请求，从而实现水平扩展而无需粘性会话。每位用户的对话状态会外部化到线程存储或记忆服务中。如果状态保存在进程内存中，重启时就会丢失，而且无法自由分配负载。
</details>

**4. 模型路由解决什么问题，它与评估有什么关系?**

<details>
<summary>答案</summary>

路由会将简单请求发送给小型、低成本、快速的模型，并将大型模型留给真正需要推理的请求，从而同时控制延迟和成本。它与评估有关，因为评估能够 <em>证明</em> 小型模型足以处理某一类请求——未经评估的路由只是在猜测。
</details>

**5. 什么是“评估门禁”，它在生命周期中的哪个环节?**

<details>
<summary>答案</summary>

评估门禁会针对新版本的智能体运行离线测试集，并在通过率未达到阈值时阻止部署。它位于生命周期中“版本”和“部署”之间，使质量成为发布的前提，而不是发布后才检查的事项。
</details>

**6. 为什么在生产环境中应将 MCP 服务器视为不可信边界?**

<details>
<summary>答案</summary>

因为它是智能体会调用的外部依赖项。你应该固定其版本、使用范围受限的身份运行它、验证其输出、对其进行速率限制，并且绝不向它暴露机密——对待它应与对待任何第三方依赖项一样谨慎。它的输出会进入智能体的推理过程，因此未经验证就信任它会带来安全风险。
</details>

**7. 通常哪一项单独的变更对生产智能体成本影响最大，为什么?**

<details>
<summary>答案</summary>

选择合适规模的模型——使用能够通过评估门禁的最小模型。成本主要由令牌数决定，而满足质量要求的小型模型几乎总比大型模型便宜。缓存和路由还能进一步降低成本，但选择合适的基础模型带来的首要影响最大。
</details>

**8. 像这样的跨度属性 `customer.tier` 和 `routed.model` 在可观测性中起什么作用?**

<details>
<summary>答案</summary>

它们能将原始跟踪数据转化为可解答的业务问题。没有属性时，你看到的只是一大片跨度；有了属性，你就可以询问“企业客户是否过于频繁地被路由到小型模型？”或“哪个模型处理的请求最慢？”属性能让你按照对运营至关重要的维度切分遥测数据。
</details>

## 作业

将实验中的客户支持智能体加固，以适用于特定场景： **一家 SaaS 公司的订阅账单支持智能体.**

提交内容应包括：

1. <strong>替换工具</strong> 使其与账单相关： `get_subscription_status`, `get_invoice`和 `issue_credit` (超过 $50 美元需要人工审批).
2. **添加三份 RAG 文档** 涵盖公司的退款政策、账单周期和取消政策。
3. <strong>将评估集扩展</strong> 至少包含八个案例，其中至少两个 <em>应当</em> 触发人工审批流程，并确认评估门禁能正确通过或失败。
4. <strong>添加一份成本报告</strong>: 通过智能体运行十个混合查询后，打印出发送给小型模型、发送给大型模型以及由缓存响应的查询数量。

写一段简短文字 (放在 Markdown 单元格中) 说明你选择了哪条模型路由规则，以及将如何使用真实流量验证它。没有唯一正确答案——评估将关注你是否能把生产环境相关事项连贯地衔接起来。

## 总结

本课程中，你使用 Microsoft Foundry 将智能体从原型推进到了生产环境：

- 迈向生产环境，主要是构建模型周围的 <strong>运行骨架</strong> ——托管、身份、状态、故障处理、成本、质量和信任。
- 你了解了三种 <strong>部署模式</strong> ——客户端托管、托管智能体和 Agent Workflows——以及各自适用的场景。
- 你梳理了 <strong>智能体生命周期</strong>, ，其中离线 <strong>评估充当发布门禁</strong> ，在线可观测性则会将故障反馈到测试集中。
- 你应用了 <strong>扩展策略</strong> ——无状态设计、模型路由、缓存和有界并发——并将它们与 <strong>成本优化</strong>.
- 你接入了 <strong>企业控制措施</strong>: 包括 RBAC、人机协同审批，以及适用于生产环境的 MCP 集成。
- 你构建了一个 <strong>可用于生产环境的客户支持智能体</strong> ，通过可运行的代码将上述所有事项串联起来。

下一课将踏上相反的旅程：你不会把智能体扩展到云端，而是会将其 <em>迁回</em> 一台开发者机器，并完全在本地运行。

## 其他资源

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文档</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概述</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry 中的 Model Router</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 准备好发布了吗？

你已经了解了生产智能体周围的运行骨架：部署模式、评估门禁、可观测性、成本控制和企业级保护措施。第 17 和第 18 课将继续介绍本课程中的本地智能体和智能体安全。若想通过一个独立的端到端生产实践，将这些做法应用于同一个智能体，可以探索：

**[从零到生产环境构建 AI 智能体](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 课程按顺序展开，并始终围绕一个示例：一个 <strong>开发者入职智能体</strong>. 课程将带领该智能体走完整个生命周期：

- <strong>设计</strong>, ，然后 <strong>构建</strong> 并使用 Microsoft Agent Framework。
- **在 Microsoft Foundry 中** 评估，采用本课中使用的同一种发布门禁理念。
- <strong>部署</strong> 为托管智能体并使其做好生产准备：治理、记忆、基于 MCP 的工具箱以及 A2A。

本课程通过一个智能体的完整生命周期，将这里介绍的生产环境相关事项串联起来。

## 上一课

[构建计算机使用智能体 (CUA)](../15-browser-use/README.md)

## 下一课

[创建本地 AI 智能体](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->