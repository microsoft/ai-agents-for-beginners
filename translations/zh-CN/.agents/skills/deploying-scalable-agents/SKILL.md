---
name: deploying-scalable-agents
license: MIT
---
# 使用 Microsoft Foundry 部署可扩展代理

> 配套技能，适用于 [第 16 课——部署可扩展代理](../../../16-deploying-scalable-agents/README.md).
> 使用它帮助学习者将代理从原型迁移到可扩展、可观测的
> 生产部署。每条建议都应以课程内容和
> 可运行的笔记本为依据；不要编造 Foundry API。

## 触发条件

当学习者希望执行以下操作时，启用此技能：
- 将代理部署到 Microsoft Foundry，作为 <strong>托管代理</strong> 并进行版本管理和/可观测性。
- 在以下部署模式之间进行选择： **客户端托管、托管代理和代理工作流** 部署模式。
- 添加 <strong>模型路由</strong>, <strong>响应缓存</strong>, 或 <strong>有界并发</strong> 以控制延迟和成本。
- 添加 <strong>评估关卡</strong> 以防止不合格的代理版本上线。
- 添加 <strong>人工审批</strong> 步骤，用于高风险操作。
- 使用 **OpenTelemetry** 跟踪为代理添加检测，以便在生产环境中实现可观测性。
- <strong>对</strong> 已部署的代理进行冒烟测试，作为快速的部署后关卡。

## 核心思维模型

生产级代理的大部分内容都是其运营骨架， <em>围绕着</em> 模型构建， (~80%),
而不是模型本身。将每条建议对应到以下某项关注点：

| 关注点 | 从原型到生产 |
|---------|------------------------|
| 托管 | 笔记本 → 受版本管理的托管服务 |
| 身份 | 你的 `az login` → 托管标识 + 限定范围的 RBAC |
| 状态 | 内存中 → 外部化的线程/存储 |
| 故障 | 堆栈跟踪 → 重试、回退、警报 |
| 成本 | “几分钱” → 跟踪、路由、缓存、预算管理 |
| 质量 | 凭感觉评估 → 自动化评估关卡 |
| 信任 | 由你审批 → 策略 + 人工参与 |

## 部署模式 (选择一种，也可以组合使用)

1. <strong>客户端托管</strong> — 推理循环在你的进程中运行。控制力最大；扩展和/状态由你负责。
2. **托管代理 (Foundry Agent Service)** — 推理循环由 Foundry 托管，线程由 Foundry 存储，RBAC 和/内容安全由 Foundry 强制执行，且代理会显示在门户中。控制力较弱，但运维负担小得多。
3. <strong>代理工作流</strong> — 将多个代理/和工具组合成图，其中包含分支、审批节点和持久检查点。

## 生命周期 (代理从开发到上线的循环)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**离线评估是关卡，而不是事后补充** — 版本必须
达到阈值才能上线。在线可观测性会将真实故障反馈
到离线测试集中。

## 扩展和成本优化手段 (按优先级排序)

1. <strong>选择合适大小的模型</strong> — 使用能够通过评估关卡的最小模型。
2. <strong>根据复杂度路由</strong> — 简单请求使用小型/快速模型，真正需要推理时使用大型模型 (自建分类器或 Foundry Model Router).
3. <strong>缓存</strong> — 无需调用模型即可处理近似重复的请求。
4. **无状态设计 + 有界并发** — 将状态外部化；采用退避策略进行重试。

## 可复现的关键模式

引导学习者参考笔记本中的以下内容
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- <strong>请求处理程序</strong>: 缓存 → 按复杂度路由 → 跟踪 span → 执行 → 缓存。
- <strong>评估关卡</strong>: 对离线测试集评分；返回 `pass_rate >= threshold` ，并且仅在结果为真时部署。
- <strong>人工审批</strong>: `@tool(approval_mode="always_require")` 适用于大额退款等操作。
- <strong>跟踪</strong>: 将每个请求包装在 `tracer.start_as_current_span(...)` 中，并设置诸如 `routed.model`, `customer.id`.

## 对已部署的代理进行冒烟测试

部署后，确认端点确实能够响应 (即使部署显示成功，也可能仍然
没有响应)。使用 [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
操作，通过 [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
使用目录中的 [`tests/`](../../../tests/README.md)。运行器会将每条
提示发送到 `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
并断言回复文本符合预期。使用 **Foundry Agent Consumer** 作用于代理，或者使用
作用于包含多个代理的项目。请为 Foundry 受众请求令牌。

分层设置关卡： <strong>冒烟测试</strong> (端点可访问，/且有响应；每次部署都要执行) → **离线
评估<strong> (确认质量足以发布，然后再进行升级) → </strong>在线评估** (了解
它在实际环境中的表现，并持续监测).

## 企业控制

- **RBAC**: 为每个托管代理分配具有最小权限的托管标识。
- **在生产环境中使用 MCP**: 将每个 MCP 服务器视为不可信边界——固定版本、限定其标识权限范围、验证输出、限制速率，绝不暴露机密。

## 面向助手的防护措施

- 优先采用课程中通用的 `FoundryChatClient(...)` + `provider.as_agent(...)` 标准模式。
- 不要承诺未经验证的实时 Azure 结果；建议使用冒烟测试工作流来确认部署。
- 将评估建议与成本建议结合起来：评估集设定质量底线，路由和/缓存有助于将成本控制在接近该底线的水平。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->