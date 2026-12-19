# 🛠️ 使用 Microsoft Foundry 进行高级工具调用 (Responses API) (.NET)

## 📋 学习目标

本笔记本演示如何在 .NET 中使用 Microsoft Agent Framework 和 Microsoft Foundry 构建企业级工具集成模式 (Responses API)。你将学习如何构建具有多个专用工具的复杂智能体，并利用 C#的强类型特性和 .NET 的企业级功能。

### 你将掌握的高级工具功能

- 🔧 <strong>多工具架构</strong>: 构建具备多种专用功能的智能体
- 🎯 <strong>类型安全的工具执行</strong>: 充分利用 C#的编译时验证
- 📊 <strong>企业级工具模式</strong>: 适用于生产环境的工具设计和错误处理
- 🔗 <strong>工具组合</strong>: 组合工具以处理复杂的业务工作流

## 🎯 .NET 工具架构优势

### 企业级工具功能

- <strong>编译时验证</strong>: 强类型确保工具参数正确无误
- <strong>依赖注入</strong>: 集成 IoC 容器以管理工具
- **异步/等待模式**: 非阻塞式工具执行，并妥善管理资源
- <strong>结构化日志记录</strong>: 内置日志集成，用于监控工具执行

### 适用于生产环境的模式

- <strong>异常处理</strong>: 使用类型化异常进行全面的错误管理
- <strong>资源管理</strong>: 恰当的释放模式和内存管理
- <strong>性能监控</strong>: 内置指标和性能计数器
- <strong>配置管理</strong>: 具有验证功能的类型安全配置

## 🔧 技术架构

### 核心 .NET 工具组件

- **Microsoft.Extensions.AI**: 统一的工具抽象层
- **Microsoft.Agents.AI**: 企业级工具编排
- **Microsoft Foundry (Responses API)**: 具有连接池的高性能 API 客户端

### 工具执行管道

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ 工具类别与模式

### 1. <strong>数据处理工具</strong>

- <strong>输入验证</strong>: 使用数据注释实现强类型
- <strong>转换操作</strong>: 类型安全的数据转换和格式化
- <strong>业务逻辑</strong>: 特定领域的计算和分析工具
- <strong>输出格式化</strong>: 结构化响应生成

### 2. <strong>集成工具</strong> 

- **API 连接器**: 使用 HttpClient 集成 RESTful 服务
- <strong>数据库工具</strong>: 使用 Entity Framework 进行数据访问
- <strong>文件操作</strong>: 经过验证的安全文件系统操作
- <strong>外部服务</strong>: 第三方服务集成模式

### 3. <strong>实用工具</strong>

- <strong>文本处理</strong>: 字符串操作和格式化实用程序
- **日期/时间操作**: 考虑区域性设置的日期/和时间计算
- <strong>数学工具</strong>: 精确计算和统计运算
- <strong>验证工具</strong>: 业务规则验证和数据校验

准备好在 .NET 中构建具备强大类型安全工具功能的企业级智能体了吗？让我们来设计一些专业级解决方案! 🏢⚡

## 🚀 入门

此示例中的智能体在进程内运行。它们调用项目的 Responses API 进行模型推理；它们并非在 Foundry 中注册的智能体版本。固定版本的 SDK 包将某些 Responses 和工具类型标记为实验性；示例会显式启用这些诊断项。

### 先决条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更高版本
- 一个 [Azure 订阅](https://azure.microsoft.com/free/) 其中包含 Microsoft Foundry 项目和支持 Responses 的模型部署
- Azure [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用以下命令登录 `az login`

### 所需环境变量

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### 示例代码

若要运行代码示例，

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

或者使用 dotnet CLI：

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

请参阅 [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) 以查看完整代码。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->