# 🌍 使用 Microsoft Agent Framework 构建 AI 旅行规划代理 (.NET)

## 📋 场景概述

此示例演示如何使用 Microsoft Agent Framework for .NET 构建智能旅行规划代理。该代理可以自动为世界各地的随机目的地生成个性化的一日游行程。

### 主要功能：

- 🎲 <strong>随机选择目的地</strong>: 使用自定义工具挑选度假地点
- 🗺️ <strong>智能行程规划</strong>: 创建详细的逐日行程
- 🔄 <strong>实时流式传输</strong>: 支持即时响应和流式响应
- 🛠️ <strong>自定义工具集成</strong>: 演示如何扩展代理的功能

## 🔧 技术架构

### 核心技术

- **Microsoft Agent Framework**: 用于 AI 代理开发的最新 .NET 实现
- **Microsoft Foundry (Responses API)**: 使用 Microsoft Foundry Responses API 进行模型推理
- **Azure Identity**: 通过以下方式安全登录： `AzureCliCredential` (`az login`)
- <strong>安全配置</strong>: 基于环境的终结点管理

### 关键组件

1. **AIAgent**: 负责处理对话流程的主要代理协调器
2. <strong>自定义工具</strong>: `GetRandomDestination()` 可供代理使用的 function
3. **Responses 客户端**: 基于 Microsoft Foundry Responses 的对话接口
4. <strong>流式传输支持</strong>: 实时生成响应的能力

### 集成模式

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 入门

此示例中的代理在进程内运行。它们调用项目 Responses API 进行模型推理；它们不是在 Foundry 中注册的代理版本。固定版本的 SDK 包将某些 Responses 和工具类型标记为实验性；这些示例会显式选择启用相应的诊断。

### 先决条件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) 或更高版本
- 一个 [Azure 订阅](https://azure.microsoft.com/free/) 其中包含 Microsoft Foundry 项目和支持 Responses 的模型部署
- 通过 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — 使用以下方式登录 `az login`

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

要运行代码示例，

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

或者使用 dotnet CLI：

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

请参阅 [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) 获取完整代码。

## 🎓 重要要点

1. <strong>代理架构</strong>: Microsoft Agent Framework 为在 .NET 中构建 AI 代理提供了一种简洁且类型安全的方式
2. <strong>工具集成</strong>: 使用以下内容修饰的函数： `[Description]` 属性会成为代理可用的工具
3. <strong>配置管理</strong>: 环境变量和安全凭据处理遵循 .NET 最佳实践
4. **Microsoft Foundry Responses API**: 该代理通过 Azure.AI.Projects SDK 使用 Microsoft Foundry Responses API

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