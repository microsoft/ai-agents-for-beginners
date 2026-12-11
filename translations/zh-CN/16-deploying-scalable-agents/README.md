# 使用 Microsoft Foundry 部署可扩展智能体

![部署可扩展智能体](../../../translated_images/zh-CN/lesson-16-thumbnail.d78cace536bc5d50.webp)

到目前为止，在本课程中，你已经构建了在笔记本电脑上、笔记本中运行，并由 `az login` 和少量环境变量驱动的智能体。这正是学习的正确方式。但这并不是运行一个凌晨 3 点有数千名客户依赖的智能体的正确方式。

本课将讲解如何跨越“在我的机器上能运行”和“在生产环境中可靠且经济地运行”之间的差距。我们将使用 **Microsoft Foundry** 和 **Microsoft Foundry Agent Service**, 来弥合这一差距，并构建一个具有工具、检索、记忆、评估和监控功能的真实客户支持智能体。

## 简介

本课将介绍：

- 以下两者之间的区别： <strong>原型智能体</strong> 和 <strong>已部署的智能体</strong>, 以及为何这种转变主要关乎模型 <em>周边</em> 的一切。
- <strong>智能体部署模式</strong> ：客户端托管、服务托管 (托管智能体)以及工作流编排。
- Microsoft Foundry 上的 <strong>智能体生命周期</strong> ——创建、版本管理、部署、评估、观测和退役。
- <strong>扩展策略</strong>: 模型路由、缓存、并发和无状态设计。
- <strong>可观测性</strong> ——使用 OpenTelemetry 和 Foundry 跟踪。
- <strong>成本优化</strong> ——通过模型选择、路由和评估门控实现。
- <strong>企业考量</strong>: 包括治理、人工审批，以及如何在生产环境中安全运行 MCP 服务器。

## 学习目标

完成本课后，你将了解如何：

- 为给定的智能体工作负载选择合适的部署模式。
- 将智能体部署到 Microsoft Foundry Agent Service，使其具备版本管理、治理和可观测性。
- 为智能体添加跟踪检测，并配置一个在每次发布前运行的评估管道。
- 应用模型路由和缓存，在规模化运行时控制延迟和成本。
- 为高风险操作添加人工审批门，并以生产安全的方式集成 MCP 服务器。

## 先决条件

本课假定你已完成前面的课程，并熟悉以下内容：

- 使用 [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (第 14 课).
- [工具使用](../04-tool-use/README.md) (第 4 课) 以及 [智能体式 RAG](../05-agentic-rag/README.md) (第 5 课).
- [智能体记忆](../13-agent-memory/README.md) (第 13 课) 以及 [智能体协议 / MCP](../11-agentic-protocols/README.md) (第 11 课).
- [可观测性与评估](../10-ai-agents-production/README.md) (第 10 课) ——本课将直接以此为基础。

你还需要：

- 一个 **Azure 订阅** 以及一个 **Microsoft Foundry 项目** 其中至少部署了一个聊天模型。
- Azure CLI **Azure CLI** 已登录到该项目的目录，并且在项目中具有 **Foundry User** 角色。请按照 [课程设置和登录检查](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ 以及仓库中的软件包 [`requirements.txt`](../../../requirements.txt).

整个笔记本只需一个部署和内存中的策略数据。若要尝试两个路由层级，请将 `AZURE_AI_SMALL_MODEL` 和 `AZURE_AI_LARGE_MODEL` 设置为同一项目中实际的部署名称。若要使用可选的 Azure AI Search，请提供 `AZURE_SEARCH_SERVICE_ENDPOINT` 以及只读查询密钥，填入 `AZURE_SEARCH_API_KEY`。现有索引 (`contoso-policies`或 `AZURE_SEARCH_INDEX_NAME`) 必须包含可搜索的策略文本，并在可检索的 `content` 字段中返回文本。笔记本会查询索引，但不会创建或填充索引。

## 从原型到生产环境：实际有哪些变化

原型智能体和生产智能体共享相同的核心循环——推理、调用工具、响应。发生变化的是围绕这个循环的一切。模型在生产智能体中可能只占 20%；其余 80% 是运行所需的骨架。

| 关注点 | 原型 | 生产环境 |
| --- | --- | --- |
| <strong>托管</strong> | 在笔记本中运行 | 作为托管服务运行，支持版本管理和逐步推出 |
| <strong>身份</strong> | 你的 `az login` 令牌 | 具有范围限制的 RBAC 的托管标识 |
| <strong>状态</strong> | 存储在内存中，重启后丢失 | 外部化存储 (线程存储、记忆服务) |
| <strong>故障</strong> | 你会看到回溯信息 | 重试、回退、死信、警报 |
| <strong>成本</strong> | “只要几分钱” | 按请求跟踪、路由、缓存并设置预算 |
| <strong>质量</strong> | 你人工检查输出 | 每次发布前自动评估 |
| <strong>信任</strong> | 你审批每项操作 | 对高风险操作实施策略 + 人在回路 |

请记住这张表。下面的每个部分都对应其中一行。

## 智能体部署模式

你将使用三种模式，通常会组合使用。

在选择生产运行时之前，请比较 [第 02 课中的 Microsoft 智能体类型一览](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)。如果模型、指令和工具已足够，请选择 Foundry 提示智能体；如果需要自己的框架、状态、中间件或多智能体编排，则选择托管智能体。带有 Microsoft Copilot 执行框架的提示智能体 (预览版) 可提供托管的多步骤文件、工具和技能操作，但 Microsoft 不建议在生产工作负载中使用此预览版。执行框架是提示智能体的一种运行时选择，而不是一种单独的智能体类型。

### 1. 客户端托管的智能体

智能体对象位于 <em>你的</em> 应用程序进程中。你的代码直接调用模型提供商；推理循环在你的服务中运行。前面的每一课都是这样做的。

- <strong>适用场景</strong> 你需要完全控制循环、使用自定义中间件，或者要将智能体嵌入现有后端。
- <strong>权衡</strong>: 你需要自行负责扩展、状态和弹性。

### 2. 托管智能体 (Foundry Agent Service)

将自己的智能体代码和框架打包到容器中。你的代码负责推理循环和编排；Foundry 运行容器，并提供终结点、标识、扩展和可观测性。这与提示智能体不同，后者的编排也由 Foundry 负责。

- <strong>适用场景</strong> 你需要自己的框架、状态、中间件或多智能体编排，同时由 Foundry 托管。
- <strong>权衡</strong>: 即使由 Foundry 管理托管，你仍需维护智能体逻辑和依赖项。

### 3. 智能体工作流

多个智能体 (和工具) 被组合成一个具有明确控制流的图——包括顺序步骤、分支、人工审批节点，以及可暂停和恢复的持久检查点。这是 Microsoft Agent Framework 的 <strong>工作流</strong> 功能在部署规模上的应用。

- <strong>适用场景</strong> 单个任务涵盖多个专业智能体，或需要在中途进行审批。
- <strong>权衡</strong>: 涉及更多组件；需要在编排层面实现可观测性。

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

部署智能体并非一次性的 `push`。这是一个循环，和软件发布周期非常相似，因为它本质上就是如此。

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

从 [第 10 课](../10-ai-agents-production/README.md): **沿用的关键理念是：离线评估是一道门槛，而不是事后补充.** 只有达到评估阈值，新版本的智能体才会发布。随后，在线可观测性会将真实世界的故障反馈到离线测试集中。这就是完整的循环。

## 扩展策略

扩展智能体与扩展无状态 Web API 不同，因为每个请求都可能触发多个成本高昂的模型调用和工具调用。以下四种技术可以应对大部分负载。

**无状态请求处理.** 不要在进程内存中保留任何用户状态。将对话线程持久化到 Foundry 线程存储或记忆服务中，这样任意实例都能处理任意请求。这让你能够水平扩展——增加实例，无需粘性会话。

**模型路由.** 并非每个请求都需要你能力最强且 (最昂贵的) 模型。将意图分类、简短事实回答等简单请求路由到小型快速模型，并将大型模型留给真正需要推理的请求。Foundry 的 **Model Router** 可以替你完成这项工作，也可以自行实现一个轻量级分类器。你将在实验环节中构建 DIY 版本。

**响应缓存.** 许多支持查询都大同小异 (“如何重置我的密码？”)。缓存常见问题的答案，无需调用模型即可直接提供。即使缓存命中率不高，也能显著降低成本和延迟。

**并发与背压.** 模型提供商设有速率限制。请限制并发量，使用带指数退避的重试，并优雅地处理失败 (排队后回复“我们正在处理”也比返回 500 错误强).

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

无法观察，就无法运维。正如第 10 课所述，Microsoft Agent Framework 会原生生成 **OpenTelemetry** 跟踪——每次模型调用、工具调用和编排步骤都会成为一个 span。在生产环境中，你可以将这些 span 导出到 Microsoft Foundry (或任何兼容 OTel 的后端) 以便：

- 跨越每次模型和工具调用，端到端跟踪单个客户投诉。
- 监控 p50/p95 延迟和每个请求的成本随时间的变化。
- 在用户 (或财务团队) 察觉之前，对错误率激增和成本异常发出警报。

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

像 `customer.tier` 和 `routed.model` 这样的属性，能让一大堆跟踪数据变成可回答的问题 (“企业客户是否过于频繁地被路由到小型模型？”).

## 成本优化

生产智能体的成本主要由令牌决定。按影响大小排序，有三个杠杆：

1. **选择合适规模的模型.** 能通过评估门槛的小型模型，几乎总是比同样能通过的大型模型便宜。使用评估来 <em>证明</em> 小型模型已经足够好，而不是出于谨慎默认选择最大的模型。
2. **根据复杂度进行路由.** 如上所述——只有需要大型模型推理的请求才支付大型模型的价格。
3. **积极使用缓存.** 最便宜的模型调用，就是你根本没有发起的调用。

评估门控和成本控制是同一套方法的两个视角：评估告诉你 <em>质量下限</em>, 路由和缓存则让成本尽可能接近这一 <em>下限</em> 。

## 企业部署注意事项

**治理.** 托管智能体会继承 Foundry 的 RBAC、内容安全和审计日志。为每个智能体分配一个仅具备所需最低权限的托管标识——对知识库的只读访问、对工单 API 的受限访问，仅此而已。

**人在回路.** 有些操作影响重大，不适合完全自动化——例如发放退款、删除帐户或升级给法务团队处理。Microsoft Agent Framework 支持 <strong>需要审批</strong> 的工具：智能体提出操作后暂停执行，由人工批准或拒绝，然后工作流继续运行。你在 [第 6 课](../06-building-trustworthy-agents/README.md)中见过这个基本机制；现在要将它部署起来。

**在生产环境中使用 MCP.** [MCP](../11-agentic-protocols/README.md) 可让你的智能体通过标准接口使用外部工具。在生产环境中，应将每个 MCP 服务器视为不受信任的边界：固定服务器版本、使用范围受限的标识运行、验证其输出，绝不要向其暴露机密。MCP 服务器是一项依赖，而依赖项需要打补丁、接受审计并受到速率限制。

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

这三张图——开发、部署、运行时——展示的是同一个智能体在其生命周期中的三个阶段。接下来的实验将指导你构建它。

## 动手实验：构建可用于生产环境的客户支持智能体

打开 [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) 并从头到尾完成练习。你将构建一个 **Contoso 客户支持智能体** 并接入所有生产环境所需的功能：

1. <strong>工具调用</strong> ——查询订单状态并创建支持工单。
2. **RAG** ——从知识库回答策略问题 (使用 Azure AI Search，并提供内存回退方案，以便无需 Search 资源也能运行笔记本).
3. <strong>记忆</strong> ——在多轮对话中记住客户信息。
4. <strong>模型路由</strong> ——复杂度分类器将每个请求路由到小型或大型模型。
5. <strong>响应缓存</strong> ——重复的问题从缓存中提供答案。
6. <strong>人工审批</strong> ——超过阈值的退款会暂停，等待人工签字批准。
7. <strong>评估管道</strong> ——使用小型离线测试集为智能体评分，并将其作为发布门槛。
8. <strong>可观测性</strong> ——围绕每个请求进行 OpenTelemetry 跟踪。

### 操作步骤

笔记本经过组织，每个生产环境相关事项都对应一个独立且可运行的部分。其核心是将路由与缓存结合的请求处理程序：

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

用于保护发布的评估门如下所示：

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

请逐行阅读——笔记本刻意将基本机制保持得很简单，确保没有任何内容被隐藏在框架调用背后。

## 使用冒烟测试验证已部署的智能体

上面的评估门针对智能体对象 <em>离线</em> 运行。将智能体部署为托管智能体后，你还需要再做一项成本更低的检查： **已部署的终结点是否确实在响应?**

“成功”部署只能证明控制平面接受了定义，并不能证明代理会响应。缺少依赖项、模型路由错误或连接过期，都可能导致部署显示绿色状态却不返回任何内容。 <strong>冒烟测试</strong> 可以在几秒钟内发现这些问题，并在每次部署时运行，无需承担完整评估的成本。

此代码库提供了一条开箱即用的冒烟测试流水线，基于 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action 构建：

- <strong>目录</strong> — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) 中包含适用于 Contoso 支持代理的提示和断言 (包括基于政策的回答、订单查询、保持主题相关以及多轮对话的连续性)。其他课程代理的目录也在旁边，详见 [`tests/README.md`](../tests/README.md).
- <strong>工作流</strong> — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) 使用 Azure OIDC 登录，并将每条提示 POST 到代理的 Responses 端点；任何断言未通过都会导致作业失败。

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

代理部署后，从 **Actions** 选项卡运行它，并提供 Foundry 项目端点和代理名称。联合身份会调用端点而不修改代理：请为代理授予 **Foundry Agent Consumer** 角色，或者在项目级别授予该角色以测试多个代理。可以把这些层级想象成一座金字塔：冒烟测试 (是否可访问并能响应？) 在每次部署时运行；离线评估 (是否足以发布？) 在晋级前运行；在线评估 (它在实际环境中的表现如何？) 则持续运行。

## 知识检查

在开始作业前，测试一下你对内容的理解。

**1. 在生产代理中，“模型”大约占多少？其余部分是什么?**

<details>
<summary>答案</summary>

模型只是系统的一小部分，通常认为约占 20%。其余部分是运行所需的骨架：托管和版本管理、身份与 RBAC、外部化状态、故障处理、成本跟踪、评估以及人在环路中的控制。从原型迈向生产，主要是构建围绕推理循环的所有部分 <em>周围</em> 的基础设施。
</details>

**2. 什么时候应该选择托管代理，而不是客户端托管代理?**

<details>
<summary>答案</summary>

如果你想保留自己的框架和推理循环，同时由 Foundry 管理容器托管、端点、扩展、身份和可观测性，就选择托管代理。你仍需维护自己的代码和依赖项。如果代码必须留在自己的应用进程中，就选择客户端托管；如果希望 Foundry 也负责编排，则选择提示代理。
</details>

**3. 为什么可扩展的代理必须在其进程内存中保持无状态?**

<details>
<summary>答案</summary>

这样任何实例都能处理任何请求，才能实现横向扩展而无需粘性会话。每位用户的对话状态会外部化到线程存储或记忆服务中。如果状态保存在进程内存中，重启时就会丢失，也无法自由地分配负载。
</details>

**4. 模型路由解决什么问题？它与评估有什么关系?**

<details>
<summary>答案</summary>

路由会将简单请求发送给小型、低成本、快速的模型，并将大型模型留给真正需要推理的请求，从而同时控制延迟和成本。它与评估相关，因为评估能够 <em>证明</em> 小模型足以处理某一类请求——没有评估的路由只是在猜测。
</details>

**5. 什么是“评估门槛”？它在生命周期的哪个环节?**

<details>
<summary>答案</summary>

评估门槛会针对新版本的代理运行一组离线测试，只有通过率达到阈值才允许部署。它位于生命周期中的“版本”与“部署”之间，将质量设为发布的前提，而不是发布后才检查。
</details>

**6. 为什么在生产环境中应将 MCP 服务器视为不可信边界?**

<details>
<summary>答案</summary>

因为它是代理会调用的外部依赖项。你应该固定其版本，使用权限受限的身份运行它，验证其输出，对其进行速率限制，并且绝不要向它暴露机密——这与对待任何第三方依赖项时应遵循的原则相同。它的输出会进入代理的推理过程，因此未经验证的信任会带来安全风险。
</details>

**7. 哪项单一改动通常对生产代理成本影响最大？为什么?**

<details>
<summary>答案</summary>

选择合适规模的模型——使用仍能通过评估门槛的最小模型。成本主要由令牌数决定，而满足质量要求的小模型几乎总比大模型便宜。缓存和路由还能进一步降低成本，但选择合适的基础模型带来的首要影响最大。
</details>

**8. span 属性（例如 `customer.tier` 和 `routed.model` ）在可观测性中发挥什么作用?**

<details>
<summary>答案</summary>

它们能将原始跟踪数据转化为可回答的业务问题。没有属性时，你看到的只是一堆 span；有了属性，就可以询问“企业客户是否过于频繁地被路由到小模型？”或“哪个模型处理的请求最慢？”属性让你能够根据运营中重要的维度筛选遥测数据。
</details>

## 作业

将实验中的客户支持代理用于特定场景，并对其进行强化： **一家 SaaS 公司的订阅计费支持代理.**

提交内容应包括：

1. <strong>将工具</strong> 替换为与计费相关的工具： `get_subscription_status`, `get_invoice`以及 `issue_credit` (超过 50 的额度需要人工审批 $50).
2. **添加三份 RAG 文档** 涵盖公司的退款政策、计费周期和取消政策。
3. <strong>将评估集扩展</strong> 至至少八个案例，其中至少两个案例 <em>应</em> 触发人工审批路径，并确认评估门槛能够正确通过或失败。
4. <strong>添加一份成本报告</strong>: 在代理中运行十次混合查询后，打印发送到小模型的查询数、发送到大模型的查询数，以及从缓存提供服务的查询数。

写一段简短的文字 (放在 Markdown 单元格中) 解释你选择了哪条模型路由规则，以及会如何用真实流量验证它。没有唯一正确答案——评估重点是你是否能将这些生产考量连贯地结合起来。

## 总结

在本课中，你使用 Microsoft Foundry 将代理从原型推进到生产环境：

- 迈向生产主要是构建模型周围的 <strong>运行骨架</strong> ——托管、身份、状态、故障处理、成本、质量和信任。
- 你了解了三种 <strong>部署模式</strong> ——客户端托管、托管代理和代理工作流，以及它们各自适用的场景。
- 你学习了 <strong>代理生命周期</strong>, 其中离线 <strong>评估充当发布门槛</strong> 而在线可观测性会将故障反馈到测试集中。
- 你应用了 <strong>扩展策略</strong> ——无状态设计、模型路由、缓存和受限并发——并将它们与 <strong>成本优化</strong>.
- 结合起来。你还接入了 <strong>企业级控制</strong>: 包括 RBAC、人在环路中的审批，以及适用于生产环境的 MCP 集成。
- 你构建了一个 <strong>可用于生产的客户支持代理</strong> 并通过可运行代码将上述所有考量结合起来。

下一课将踏上相反的旅程：不再将代理扩展到云端，而是将其带回 <em>本地</em> 开发者机器上，并完全在本地运行。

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

你已经了解了生产代理周围的运行骨架：部署模式、评估门槛、可观测性、成本控制和企业级防护。本课程的第 17 课和第 18 课将继续介绍本地代理和代理安全。若想通过一个独立的端到端生产实践，将这些做法应用到同一个代理上，请查看：

**[从零构建生产级 AI 代理](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** 本课程按顺序讲解，并贯穿一个示例： <strong>开发者入职代理</strong>. 它将带你了解该代理的完整生命周期：

- <strong>设计</strong>, 然后 **使用 Microsoft Agent Framework** 进行构建。
- **在 Microsoft Foundry 中进行评估，沿用本课介绍的相同发布门槛理念。** 评估
- <strong>部署</strong> 为托管代理，并做好生产准备：治理、记忆、基于 MCP 的工具箱和 A2A。

本课程通过一个代理的完整生命周期，将此处介绍的生产考量串联起来。

## 上一课

[构建计算机使用代理 (CUA)](../15-browser-use/README.md)

## 下一课

[创建本地 AI 代理](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->