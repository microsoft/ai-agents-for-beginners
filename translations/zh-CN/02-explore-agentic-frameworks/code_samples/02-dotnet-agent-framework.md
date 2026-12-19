# 🔍 探索 Microsoft Agent Framework - 基础代理 (.NET)

## 📋 学习目标

本示例通过在 .NET 中实现一个基础代理，探索 Microsoft Agent Framework 的基本概念。你将学习核心代理模式，并了解智能代理如何在底层利用 C# 和 .NET 生态系统运行。

### 你将了解

- 🏗️ <strong>代理架构</strong>: 了解 .NET 中 AI 代理的基本结构
- 🛠️ <strong>工具集成</strong>: 了解代理如何使用外部函数来扩展功能  
- 💬 <strong>对话流程</strong>: 通过会话管理多轮对话和上下文
- 🔧 <strong>配置模式</strong>: 在 .NET 中设置和管理代理的最佳实践

## 🎯 涵盖的关键概念

### 代理框架原则

- <strong>自主性</strong>: 代理如何使用 .NET AI 抽象独立做出决策
- <strong>反应性</strong>: 响应环境变化和用户输入
- <strong>主动性</strong>: 根据目标和上下文主动采取行动
- <strong>社交能力</strong>: 通过代理会话使用自然语言进行交互

### 技术组件

- **AIAgent**: 核心代理编排和对话管理 (.NET)
- <strong>工具函数</strong>: 使用 C 扩展代理功能# 方法和特性
- **Microsoft Foundry 集成**: 通过 Microsoft Foundry Responses API 利用语言模型
- <strong>安全配置</strong>: 基于环境的终结点管理

## 🔧 技术栈

### 核心技术

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) 集成
- Azure.AI.Projects 客户端模式
- 从进程环境进行基于环境的配置

### 代理功能

- 自然语言理解与生成
- 使用 C 进行函数调用和工具使用# 特性
- 通过对话会话提供上下文感知的响应
- 采用依赖注入模式的可扩展架构

## 📚 框架比较

本示例展示了 Microsoft Agent Framework 与其他代理框架相比的实现方式：

| 特性 | Microsoft Agent Framework | 其他框架 |
|---------|-------------------------|------------------|
| <strong>集成</strong> | 原生 Microsoft 生态系统 | 兼容性各不相同 |
| <strong>简洁性</strong> | 简洁直观的 API | 设置通常较复杂 |
| <strong>可扩展性</strong> | 轻松集成工具 | 取决于框架 |
| <strong>企业就绪</strong> | 专为生产环境打造 | 因框架而异 |

## 🚀 入门

此示例中的代理在进程内运行。它们调用项目 Responses API 进行模型推理；它们不是 Foundry 中注册的代理版本。固定版本的 SDK 包将某些 Responses 和工具类型标记为实验性；这些示例会明确启用相应诊断。

### 先决条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更高版本
- 一个 [Azure 订阅](https://azure.microsoft.com/free/) 其中包含一个 Microsoft Foundry 项目和一个支持 Responses 的模型部署
- 该 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用以下命令登录 `az login`

### 必需的环境变量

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

或者使用 dotnet CLI：

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

请参阅 [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) 以查看完整代码。

## 🎓 关键要点

1. <strong>代理架构</strong>: Microsoft Agent Framework 提供了一种简洁、类型安全的方法，可用于在 .NET 中构建 AI 代理
2. <strong>工具集成</strong>: 用以下内容修饰的函数： `[Description]` 特性会成为代理可用的工具
3. <strong>对话上下文</strong>: 会话管理支持具备完整上下文感知能力的多轮对话
4. <strong>配置管理</strong>: 环境变量和安全凭据处理遵循 .NET 最佳实践
5. **Microsoft Foundry Responses API**: 代理通过 Azure.AI.Projects SDK 使用 Microsoft Foundry Responses API

## 🔗 更多资源

- [Microsoft Agent Framework 文档](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET 单文件应用](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->