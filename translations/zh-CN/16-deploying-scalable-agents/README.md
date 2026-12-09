# 使用 Microsoft Foundry 部署可扩展智能体

![部署可扩展智能体](../../../translated_images/zh-CN/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前为止，在本课程中，你已经构建了在笔记本电脑上运行、位于笔记本中，并由 `az login` 和少量环境变量驱动的智能体。这正是学习的正确方式。但对于凌晨 3 点有数千名客户依赖的智能体来说，这并不是正确的运行方式。

本课将讲解如何跨越“在我的机器上能运行”和“在生产环境中可靠且经济地运行”之间的差距。我们将使用 **Microsoft Foundry** 和 **Microsoft Foundry Agent Service**, 来弥合这一差距，方法是构建一个配备工具、检索、记忆、评估和监控功能的真实客户支持智能体。

## 简介

本课将涵盖：

- 了解 <strong>原型智能体</strong> 与 <strong>已部署智能体</strong>, 之间的区别，以及为什么转变的重点主要在于 <em>模型</em> 周边的一切。
- <strong>智能体部署模式</strong> ：客户端托管、服务托管 (托管智能体)以及工作流编排。
- Microsoft Foundry 上的 <strong>智能体生命周期</strong> ——创建、版本管理、部署、评估、观测、退役。
- <strong>扩展策略</strong>: 模型路由、缓存、并发和无状态设计。
- <strong>可观测性</strong> ：使用 OpenTelemetry 和 Foundry 跟踪。
- <strong>成本优化</strong> ：通过模型选择、路由和评估门禁实现。
- <strong>企业注意事项</strong>: ：治理、人工审批，以及在生产环境中安全运行 MCP 服务器。

## 学习目标

完成本课后，你将了解如何：

- 为给定的智能体工作负载选择合适的部署模式。
- 将智能体部署到 Microsoft Foundry Agent Service，使其具备版本管理、治理和可观测性。
- 为智能体添加跟踪功能，并接入一个在每次发布前运行的评估流水线。
- 应用模型路由和缓存，在大规模运行时控制延迟和成本。
- 为高风险操作添加人工审批门，并以安全的生产方式集成 MCP 服务器。

## 先修条件

本课假设你已完成前面的课程，并熟悉以下内容：

- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 课).
- [工具使用](../04-tool-use/README.md) (第 4 课) 和 [智能体 RAG](../05-agentic-rag/README.md) (第 5 课).
- [智能体记忆](../13-agent-memory/README.md) (第 13 课) 和 [智能体协议 / MCP](../11-agentic-protocols/README.md) (第 11 课).
- [可观测性与评估](../10-ai-agents-production/README.md) (第 10 课) ——本课将直接以此为基础展开。

你还需要：

- 一个 **Azure 订阅** 以及一个 **Microsoft Foundry 项目** 其中至少部署了一个聊天模型。
- 已登录到该项目所在目录的 **Azure CLI** ，并且在项目中拥有 **Foundry User** 角色。请按照 [课程设置和登录检查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+，以及存储库中的软件包 [`requirements.txt`](../../../requirements.txt).

整个笔记本只需一个部署和内存中的策略数据。若要尝试两个路由层级，请将 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 设置为同一项目中的实际部署名称。若要选择使用 Azure AI Search，请同时提供 `AZURE_SEARCH_SERVICE_ENDPOINT` 以及只读查询密钥，填入 `AZURE_SEARCH_API_KEY`。现有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必须包含可搜索的策略文本，并在可检索的 `content` 字段中返回这些文本。笔记本会查询索引，但不会创建或填充索引。

## 从原型到生产环境：究竟有哪些变化

原型智能体和生产智能体共享相同的核心循环——推理、调用工具、作出响应。变化的是围绕这个循环的一切。模型或许只占生产智能体的 20%；其余 80% 都是运营支撑结构。

| 关注点 | 原型 | 生产环境 |
| --- | --- | --- |
| <strong>托管</strong> | 在笔记本中运行 | 作为托管服务运行，具有版本管理并可逐步推出 |
| <strong>身份</strong> | 你的 `az login` 令牌 | 具有范围限制的 RBAC 的托管标识 |
| <strong>状态</strong> | 存储在内存中，重启后丢失 | 外部化存储 (线程存储、记忆服务) |
| <strong>故障</strong> | 你会看到回溯信息 | 重试、回退、死信处理、警报 |
| <strong>成本</strong> | “才几分钱” | 按请求跟踪、路由、缓存和预算管理 |
| <strong>质量</strong> | 你凭肉眼检查输出 | 每次发布前自动评估 |
| <strong>信任</strong> | 你批准每一项操作 | 对高风险操作采用策略控制和人在环路 |

请记住这张表。以下每个部分都对应其中一行。

## 智能体部署模式

你将使用三种模式，而且通常会组合使用。

选择生产运行时之前，请比较 [第 02 课中的 Microsoft 智能体类型一览](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指令和工具已足够，可选择 Foundry 提示智能体；如果需要自己的框架、状态、中间件或多智能体编排，则可选择托管智能体。使用 Microsoft Copilot 执行框架的提示智能体 (预览版) 增加了托管式的多步骤文件、工具和技能处理，但 Microsoft 不建议在生产工作负载中使用此预览版。执行框架是提示智能体的一种运行时选择，并非独立的智能体类型。

### 1. 客户端托管智能体

智能体对象位于 <em>你的</em> 应用程序进程中。你的代码直接调用模型提供商；推理循环在你的服务中运行。此前每一课都是这样做的。

- <strong>适用场景</strong> 需要完全控制循环、使用自定义中间件，或要将智能体嵌入现有后端时。
- <strong>权衡</strong>: 扩展、状态和弹性都由你自行负责。

### 2. 托管智能体 (Foundry Agent Service)

将自己的智能体代码和框架打包到容器中。你的代码负责推理循环和编排；Foundry 运行容器并提供终结点、身份、扩展和可观测性。这不同于提示智能体，后者的编排也由 Foundry 负责。

- <strong>适用场景</strong> 需要自己的框架、状态、中间件或多智能体编排，同时使用 Foundry 托管服务时。
- <strong>权衡</strong>: 即使 Foundry 管理托管，你仍需维护智能体逻辑及其依赖项。

### 3. 智能体工作流

多个智能体 (和工具) 通过明确的控制流组合成图——包括顺序步骤、分支、人工审批节点，以及可暂停和恢复的持久检查点。这是 Microsoft Agent Framework 的 <strong>工作流</strong> 能力在部署规模上的应用。

- <strong>适用场景</strong> 单个任务涉及多个专用智能体，或需要在流程中途进行审批时。
- <strong>权衡</strong>: 组件更多；需要工作流编排层面的可观测性。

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

## Microsoft Foundry 上的智能体生命周期

部署智能体并不是一次性的 `push`操作。它是一个循环，与软件发布周期非常相似，因为它本质上就是软件发布周期。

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

这个关键理念沿用了 [第 10 课](../10-ai-agents-production/README.md): **的内容：离线评估是门禁，而不是事后补充.** 除非新版本的智能体通过你的评估阈值，否则不会发布。在线可观测性随后会将真实世界中的故障反馈到离线测试集中。这就是完整的循环。

## 扩展策略

扩展智能体不同于扩展无状态 Web API，因为每个请求都可能触发多次昂贵的模型和工具调用。四种技术可以解决大部分扩展问题。

**无状态请求处理.** 不要在进程内存中保留任何用户状态。将对话线程持久化到 Foundry 线程存储或记忆服务中，这样任何实例都能处理任何请求。这使你可以水平扩展——增加实例，而无需粘性会话。

**模型路由.** 并非每个请求都需要能力最强、 (价格最高的) 模型。将简单请求——意图分类、简短的事实性回答——路由到小型快速模型，并将大型模型留给真正需要推理的请求。Foundry 的 **Model Router** 可以帮你完成这项工作，你也可以自己实现一个轻量级分类器。你将在实验中构建 DIY 版本。

**响应缓存.** 许多支持查询都大同小异 (“如何重置密码？”)。缓存常见问题的答案，无需调用模型即可直接返回。即使缓存命中率不高，也能显著降低成本和延迟。

**并发和背压.** 模型提供商设有速率限制。控制并发量，使用带指数退避的重试，并优雅地处理失败 (排队后回复“我们正在处理”，也胜过返回 500 错误).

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

看不到就无法运维。正如第 10 课所述，Microsoft Agent Framework 会原生发出 **OpenTelemetry** 跟踪——每次模型调用、工具调用和编排步骤都会成为一个 span。在生产环境中，你可以将这些 span 导出到 Microsoft Foundry (或任何兼容 OTel 的后端) 以便：

- 端到端跟踪单个客户投诉，涵盖每次模型调用和工具调用。
- 持续监控 p50/p95 延迟和每个请求的成本。
- 在用户 (或财务团队) 察觉之前，就对错误率飙升和成本异常发出警报。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

诸如 `customer.tier` 和 `routed.model` 之类的属性，能让大量跟踪数据变成可解答的问题 (“企业客户是否过于频繁地被路由到小型模型？”).

## 成本优化

生产智能体的成本主要由令牌决定。以下三个杠杆按影响大小排序：

1. **选择合适规格的模型.** 能通过评估门禁的小型模型，几乎总是比同样能通过的大型模型便宜。使用评估来 <em>证明</em> 小型模型已经足够好，而不是出于谨慎默认选择最大的模型。
2. **按复杂度路由.** 如上所述——只有需要大型模型推理的请求才支付大型模型的价格。
3. **积极缓存.** 最便宜的模型调用，就是根本不必进行的那一次。

评估门禁和成本控制是同一套实践的两个侧面：评估告诉你 <em>质量下限</em>, 路由和缓存则让你尽可能贴近该下限的 <em>成本</em> 水平。

## 企业部署注意事项

**治理.** 托管智能体会继承 Foundry 的 RBAC、内容安全和审核日志功能。为每个智能体分配一个仅具备所需最低权限的托管标识——对知识库只读访问、对票务 API 的范围受限访问，除此之外不授予更多权限。

**人在环路.** 有些操作后果重大，不宜完全自动化——例如退款、删除账户或升级给法律团队处理。Microsoft Agent Framework 支持 <strong>需要审批的</strong> 工具：智能体提出操作建议后，执行暂停，由人工批准或拒绝，然后工作流恢复。你已在 [第 6 课](../06-building-trustworthy-agents/README.md)中了解过这一基本机制；现在要把它部署起来。

**在生产环境中使用 MCP.** [MCP](../11-agentic-protocols/README.md) 允许智能体通过标准接口使用外部工具。在生产环境中，应将每个 MCP 服务器视为不可信边界：固定服务器版本，使用范围受限的身份运行，验证其输出，并且绝不向其暴露机密。MCP 服务器是一项依赖项，而依赖项需要打补丁、接受审计并进行速率限制。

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

这三张图——开发、部署、运行时——展示的是同一个智能体在其生命周期的三个阶段。接下来的实验将带你逐步构建它。

## 动手实验：构建可用于生产的客户支持智能体

打开 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 并从头到尾完成练习。你将构建一个具备所有生产环境所需功能的 **Contoso 客户支持智能体** ：

1. <strong>工具调用</strong> ——查询订单状态并创建支持工单。
2. **RAG** ——从知识库中回答策略相关问题 (使用 Azure AI Search，并提供内存回退方案，这样无需 Search 资源也能运行笔记本).
3. <strong>记忆</strong> ——在多轮对话中记住客户信息。
4. <strong>模型路由</strong> ——复杂度分类器会将每个请求路由到小型或大型模型。
5. <strong>响应缓存</strong> ——从缓存中返回重复问题的答案。
6. <strong>人工审批</strong> ——超过阈值的退款会暂停，等待人工签字批准。
7. <strong>评估流水线</strong> ——使用小型离线测试集为智能体评分，并作为发布门禁。
8. <strong>可观测性</strong> ——为每个请求添加 OpenTelemetry 跟踪。

### 操作说明

笔记本经过组织，将每项生产环境关注点安排为一个独立且可运行的部分。其核心是将路由与缓存结合起来的请求处理程序：

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

用于保护发布的评估门禁如下所示：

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

逐行阅读——笔记本中的基本机制刻意保持精简，因此不会把任何内容隐藏在框架调用之后。

## 使用冒烟测试验证已部署的智能体

上面的评估门禁会在 <em>离线</em> 模式下针对你的智能体对象运行。将智能体部署为托管智能体后，你还需要再进行一项成本更低的检查： **已部署的终结点是否真的能够响应?**

“成功”部署只能证明控制平面接受了定义，并不能证明代理能够响应。缺少依赖项、模型路由配置错误或连接已过期，都可能导致部署状态显示为绿色，却没有任何返回。 <strong>冒烟测试</strong> 能在每次部署时于几秒内发现这些问题，而且无需承担完整评估的成本。

此存储库提供了一条开箱即用的冒烟测试流水线，基于 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action 构建：

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 包含 Contoso 支持代理的提示和断言 (有依据的政策回答、订单查询、保持主题相关，以及多轮对话线程的连续性)。其他课程代理的目录也放在相应位置——请参阅 [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登录，并将每条提示 POST 到代理的 Responses 端点；任何断言未通过都会导致作业失败。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

代理部署完成后，可从 **Actions** 选项卡运行此流程，并提供 Foundry 项目端点和代理名称。联合身份会调用端点，但不会修改代理：为其授予 **Foundry Agent Consumer** 角色（授予代理本身，或授予项目以测试多个代理）。可以把这些层次想象成一座金字塔：冒烟测试检查 (是否可访问且能响应？) 每次部署时运行；离线评估检查 (是否足以发布？) 在晋级前运行；在线评估检查 (在实际使用中表现如何？) 并持续运行。

## 知识测验

开始作业前，先检验你对内容的理解。

**1. 生产级代理中，“模型”大约占多少？其余部分是什么?**

<details>
<summary>答案</summary>

模型只是整个系统的一小部分——常见说法是约占 20%。其余部分是运行所需的骨架：托管与版本控制、身份与 RBAC、外部化状态、故障处理、成本跟踪、评估以及人在回路中的控制。迈向生产环境，主要是构建围绕 <em>推理循环</em> 的所有部分。
</details>

**2. 什么时候应该选择托管代理，而不是由客户端托管的代理?**

<details>
<summary>答案</summary>

如果你希望保留自己的框架和推理循环，同时由 Foundry 管理容器托管、端点、扩缩、身份和可观测性，就选择托管代理。你仍需维护自己的代码和依赖项。如果代码必须留在你自己的应用进程中，就选择客户端托管；如果希望 Foundry 也负责编排，则选择提示代理。
</details>

**3. 为什么可扩缩的代理必须在自身进程内存中保持无状态?**

<details>
<summary>答案</summary>

这样任意实例都能处理任意请求，从而无需粘性会话即可横向扩缩。每个用户的对话状态会外部化到线程存储或记忆服务中。如果状态存放在进程内存中，重启时就会丢失，也无法自由分配负载。
</details>

**4. 模型路由解决了什么问题？它与评估有什么关系?**

<details>
<summary>答案</summary>

路由会将简单请求发送给小型、低成本、快速的模型，并将大型模型留给真正需要推理的任务，从而同时控制延迟和成本。它与评估有关，因为评估能够 <em>证明</em> 小模型足以处理某一类请求——没有评估的路由只是在猜测。
</details>

**5. 什么是“评估门控”？它在生命周期中的哪个环节?**

<details>
<summary>答案</summary>

评估门控会针对新版本的代理运行一组离线测试，只有通过率达到阈值才允许部署。它位于生命周期中“版本”和“部署”之间，让质量成为发布的前提，而不是发布后才检查的事项。
</details>

**6. 为什么在生产环境中应将 MCP 服务器视为不可信边界?**

<details>
<summary>答案</summary>

因为它是代理会调用的外部依赖项。你应固定其版本、使用权限受限的身份运行它、验证其输出、限制其速率，并且绝不向其暴露机密——对待它的方式应与对待任何第三方依赖项一样。它的输出会进入代理的推理过程，因此未经验证便信任它会带来安全风险。
</details>

**7. 哪一项单独的改动通常对生产代理成本影响最大？为什么?**

<details>
<summary>答案</summary>

为模型选择合适的规格——使用仍能通过评估门控的最小模型。成本主要由 token 数量决定，而满足质量标准的小模型几乎总是比大模型便宜。缓存和路由还能进一步降低成本，但选择合适的基础模型带来的首要影响最大。
</details>

**8. 等 span 属性 `customer.tier` 和 `routed.model` 在可观测性中发挥什么作用?**

<details>
<summary>答案</summary>

它们能将原始追踪数据转化为可回答的业务问题。没有属性时，你看到的只是一片 span；有了属性，你就可以询问“企业客户是否过于频繁地被路由到小模型？”或“哪个模型处理的请求最慢？”属性让你能按运营中重要的维度对遥测数据进行切片分析。
</details>

## 作业

将实验中的客户支持代理针对一个特定场景进行强化： **一家 SaaS 公司的订阅账单支持代理.**

提交内容应包括：

1. <strong>替换工具</strong> ，改为与账单相关的工具： `get_subscription_status`, `get_invoice`以及 `issue_credit` (超过以下额度的额度返还 $50 必须经人工审批).
2. **添加三份 RAG 文档** 涵盖公司的退款政策、账单周期和取消政策。
3. <strong>将评估集扩展</strong> 到至少八个案例，其中至少两个 <em>应该</em> 触发人工审批流程，并确认评估门控能够正确通过或失败。
4. <strong>添加一份成本报告</strong>: 在代理中运行十个混合查询后，打印发送到小模型的数量、发送到大模型的数量，以及由缓存提供服务的数量。

写一段简短文字 (放在 Markdown 单元格中) 说明你选择了哪条模型路由规则，以及如何用真实流量验证它。没有唯一正确的答案——评估将看你是否把各项生产环境考量连贯地整合起来。

## 总结

本课程中，你使用 Microsoft Foundry 将代理从原型推进到了生产环境：

- 迈向生产环境，主要是构建模型周围的 <strong>运行骨架</strong> ——托管、身份、状态、故障处理、成本、质量和信任。
- 你了解了三种 <strong>部署模式</strong> ——客户端托管、托管代理和代理工作流——以及各自适用的场景。
- 你梳理了 <strong>代理生命周期</strong>, ，其中离线 <strong>评估充当发布门控</strong> ，在线可观测性则将故障反馈到测试集中。
- 你应用了 <strong>扩缩策略</strong> ——无状态设计、模型路由、缓存和受限并发——并将它们与 <strong>成本优化</strong>.
- 你接入了 <strong>企业级控制</strong>: RBAC、人在回路中的审批，以及适用于生产环境的安全 MCP 集成。
- 你构建了一个 <strong>可用于生产环境的客户支持代理</strong> 通过可运行的代码将上述各项考量整合在一起。

下一课将踏上相反的旅程：你不会把代理扩展到云端，而是会将它们带回 <em>本地</em> 开发者机器，并完全在本地运行。

## 其他资源

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Microsoft Foundry 文档</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service 概览</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Microsoft Foundry 中的模型路由器</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## 上一课

[构建计算机使用代理 (CUA)](../15-browser-use/README.md)

## 下一课

[创建本地 AI 代理](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->