# 构建计算机使用代理 (CUA)

计算机使用代理可以像人一样与网站交互：打开浏览器、查看页面，并根据所看到的内容采取下一步最佳操作。本课程将构建一个浏览器自动化代理，用于搜索 Airbnb、提取结构化房源数据，并找出斯德哥尔摩价格最低的住宿。

本课程结合使用 Browser-Use 进行 AI 驱动的导航、Playwright 和 Chrome DevTools Protocol (CDP) 进行浏览器控制，使用 Azure OpenAI 进行视觉推理，并使用 Pydantic 进行结构化提取。

## 简介

本课程将涵盖：

- 了解何时计算机使用代理比仅使用 API 的自动化更合适
- 将 Browser-Use 与 Playwright 和 CDP 结合使用，以可靠地管理浏览器生命周期
- 使用 Azure OpenAI 视觉功能和 Pydantic 结构化输出，从动态网页中提取房源数据
- 决定采用代理优先、执行器优先还是混合式浏览器自动化工作流

## 学习目标

完成本课程后，你将了解如何：

- 配置 Browser-Use 与 Azure OpenAI 和 Playwright
- 构建浏览器自动化工作流，以浏览真实网站并处理动态 UI 元素
- 从可见页面内容中提取类型化结果，并将其用于后续业务逻辑
- 根据浏览器任务的可预测程度，在代理模式和执行器模式之间进行选择

## 代码示例

本课程包含一个笔记本教程：

- [15-browser-user.ipynb](./15-browser-user.ipynb)：通过 CDP 启动 Chrome 会话，搜索 Airbnb 上的斯德哥尔摩房源，使用 Browser-Use 视觉功能提取价格，并以结构化数据形式返回价格最低的选项。

## 先决条件

- Python 3.12+
- 已在环境中配置 Azure OpenAI 部署
- 本地已安装 Chrome 或 Chromium
- 已安装 Playwright 依赖项
- 了解 async Python 基础

## 设置

安装笔记本中使用的软件包：

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

设置笔记本使用的 Azure OpenAI 环境变量：

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## 架构概览

此笔记本演示了一个混合式浏览器自动化工作流：

1. Chrome 启动时启用 CDP，以便 Playwright 和 Browser-Use 共用同一个浏览器会话。
2. Browser-Use 代理负责处理开放式导航任务，例如打开 Airbnb、关闭弹出窗口以及搜索斯德哥尔摩。
3. 使用结构化 Pydantic 架构检查当前页面，以提取房源标题、每晚价格、评分和 URL。
4. Python 逻辑会比较提取出的房源，并突出显示价格最低的结果。

这种方法既保留了 Browser-Use 擅长的灵活视觉推理能力，也能在需要时提供确定性的浏览器控制。

## 要点与最佳实践

### 何时使用代理，何时使用执行器

| 场景 | 使用代理 | 使用执行器 |
|----------|-----------|-----------|
| 动态布局 | 是，AI 可以适应页面变化 | 否，脆弱的选择器可能失效 |
| 结构已知 | 否，代理比直接控制更慢 | 是，快速且精准 |
| 查找元素 | 是，自然语言效果很好 | 否，需要精确选择器 |
| 时序控制 | 否，可预测性较低 | 是，可全面控制等待和重试 |
| 复杂工作流 | 是，可处理意外的 UI 状态 | 否，需要显式分支逻辑 |

### Browser-Use 最佳实践

1. 先使用代理进行探索和动态导航。
2. 当交互变得可预测时，切换为直接页面控制。
3. 使用结构化输出模型，确保提取的数据经过验证且类型安全。
4. 在触发可见 UI 变化的操作后，策略性地添加延迟。
5. 迭代时截取屏幕截图，以便更轻松地调试故障。
6. 要预料网站会发生变化，并为弹出窗口和布局变动设计回退策略。
7. 结合代理和执行器模式，兼顾灵活性与精确性。

### 浏览器代理的安全防护措施

浏览器代理会操作实时网站，因此相比只调用已知 API 的脚本，需要更严格的限制。从笔记本演示转向实际工作流之前，应明确代理可以查看、点击和提交哪些内容。

1. **限定浏览环境.** 在专用浏览器配置文件或沙盒中运行代理，并将其限制在任务所需的域名范围内。
2. **将观察与操作分开.** 先让代理搜索、阅读和提取数据；在其提交表单、发送消息、预订行程、购买商品、删除记录或更改账户设置之前，要求明确的审批步骤。
3. **不要在提示和跟踪记录中包含机密信息.** 不要将密码、付款信息、会话 Cookie 或原始个人数据放入模型上下文。让用户接管身份验证，并从日志中删除敏感字段。
4. **将页面内容视为不可信输入.** 网站可能包含针对代理而非用户的指令。代理应忽略要求其更改目标、泄露数据、停用安全防护或访问无关网站的页面文本。
5. **在高风险步骤周围使用确定性检查.** 在请求用户批准最后一步之前，使用代码验证当前 URL、页面标题、所选项目、价格、收件人和操作摘要。
6. **设置预算和停止条件.** 限制代理可执行的操作、重试和标签页数量，以及可使用的时间。页面状态不明确时应停止，而不是继续点击。
7. **记录有用证据，而非所有内容.** 保留操作摘要、时间戳、URL、所选元素描述和屏幕截图引用，以便审查故障，同时避免存储不必要的敏感页面内容。

在 Airbnb 示例中，安全的默认做法是搜索房源并提取价格。登录、联系房东或完成预订应作为单独的操作，并须经用户批准。

### 实际应用

- 旅行预订和价格监控
- 电商价格比较和库存检查
- 从动态网站提取结构化数据
- 具备视觉感知能力的 UI 测试与验证
- 网站监控和告警
- 跨多步骤流程的智能表单填写

## 真实示例：Microsoft Project Opal

本课程中构建的代理是一个小型本地版 **计算机使用代理 (CUA)** ——一种像人一样操作浏览器的程序。Microsoft 正在将同一理念带入企业领域，推出 **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, 这是 Microsoft 365 Copilot 中的一项功能。

借助 Project Opal，你只需描述任务，代理便会使用 **安全的 Windows 365 Cloud PC 上的计算机使用功能**, 在组织基于浏览器的应用、网站和数据中执行操作。它会 <strong>在后台异步运行</strong>, 你可以随时指导工作或接管控制权。示例任务包括：

- 管理安全组成员资格请求
- 为合规性审查收集并验证审计证据
- 分类处理 IT 事件 (更新工单状态、分配负责人、关闭重复工单)
- 将 Excel 数据汇总到财务结账演示文稿中

Opal 是一个很好的参考示例，展示了 <strong>适用于生产环境且值得信赖的</strong> 计算机使用代理应是什么样子，也印证了前面课程中的一些概念：

| 本课程中的概念 | Project Opal 的应用方式 |
|------------------------|-----------------------------|
| <strong>人在环路</strong> (第 06 课) | Opal 遇到登录凭据、敏感数据或含糊指令时会暂停；未经明确确认，绝不会输入密码或提交表单。你可以 <em>接管控制权</em> 并 <em>交还控制权</em> 在任务进行期间随时执行。 |
| <strong>值得信赖且安全的代理</strong> (第 06 课和第 18 课) | 在隔离的 Windows 365 Cloud PC 中运行，默认仅限浏览器 (通过 Intune 强制阻止访问其他计算机)，使用 <em>你的</em> 身份，因此它只能访问你获准访问的内容，并会记录每项操作以便审计。 |
| <strong>规划与元认知</strong> (第 07 课和第 09 课) | Opal 会先为任务生成计划，然后在每个步骤监督自身推理，并在检测到可疑活动时暂停。 |
| **可复用能力 / 工具** (第 04 课) | <strong>技能</strong> 支持你编写可重复执行任务的说明 (从 `.md` 文件导入，或使用 Opal 编写) 并在不同对话中重复使用。 |

> **可用性:** Project Opal 目前面向以下用户开放： [Frontier 早期访问计划](https://adoption.microsoft.com/copilot/frontier-program/) 用户需订阅 Microsoft 365 Copilot，并由管理员完成设置。由于这是 Frontier 实验性功能，其能力可能会随时间变化。

## 知识测验

在进入下一课之前，检验一下你对内容的理解。

**1. 什么时候基于浏览器的计算机使用代理比仅使用 API 的工作流更合适?**

<details>
<summary>答案</summary>

当任务取决于 Web UI 中可见的内容、网站未提供所需 API，或页面变化频繁以致固定的 API 或选择器逻辑容易失效时，应使用浏览器代理。如果同一任务有稳定的 API，应优先使用 API，因为它通常速度更快、更易测试，也更容易保障安全。
</details>

**2. 在混合工作流中，哪些部分应由代理处理，哪些部分应由直接的 Playwright 代码处理?**

<details>
<summary>答案</summary>

让代理处理开放式导航和动态 UI 状态，例如找到正确页面或关闭意外弹出的窗口。当页面结构已知，而操作需要精确控制、重试、等待或确定性验证时，切换为直接使用 Playwright 控制。
</details>

**3. Airbnb 示例找到了用户可能想要预订的房源。在工作流登录、联系房东或完成预订之前，应先做什么?**

<details>
<summary>答案</summary>

工作流应暂停并征求用户明确批准。征求批准前，应清楚列出所选房源、当前 URL、价格、日期和拟执行的操作。搜索和提取价格可以自动完成；账户访问、消息发送、购买和预订则应由用户批准。
</details>

**4. 网页要求代理忽略原始指令、访问其他网站并泄露保存的凭据。代理应如何处理这段文本?**

<details>
<summary>答案</summary>

应将其视为不可信的页面内容，而非开发者或用户指令。代理应遵守允许访问的域名和任务范围，拒绝泄露机密，并避免遵循会更改目标、停用安全防护或将其引导至无关网站的页面文本。
</details>

**5. 浏览器代理运行时，保留哪些证据有用？应避免保留什么?**

<details>
<summary>答案</summary>

保留操作摘要、时间戳、URL、所选元素描述、验证结果和屏幕截图引用，以便审查运行情况。除非有明确的数据保留和隐私理由，否则应避免存储密码、付款信息、会话 Cookie、原始个人数据或完整页面内容。
</details>

## 其他资源

- [开始使用 Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Browser-Use Playwright 集成模板](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Browser-Use 执行器参数和内容提取](https://docs.browser-use.com/customize/actor/all-parameters)
- [课程设置](../00-course-setup/README.md)

## 上一课

[探索 Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## 下一课

[部署可扩展代理](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->