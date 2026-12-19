# 🤝 企业级多智能体工作流系统 (.NET)

## 📋 学习目标

本笔记本将演示如何使用 Microsoft Agent Framework for .NET 和 Microsoft Foundry (Responses API)构建复杂的企业级多智能体系统。你将学习如何通过结构化工作流编排多个协同工作的专用智能体，并利用 .NET 的企业级功能构建可用于生产环境的解决方案。

**你将构建的企业级多智能体能力:**
- 👥 <strong>智能体协作</strong>: 具备编译时验证的类型安全智能体协调
- 🔄 <strong>工作流编排</strong>: 使用 .NET 异步模式声明式定义工作流
- 🎭 <strong>角色专精</strong>: 强类型智能体个性与专业领域
- 🏢 <strong>企业集成</strong>: 包含监控和错误处理的生产就绪模式

## ⚙️ 前提条件与设置

此示例中的智能体在进程内运行。它们调用项目的 Responses API 进行模型推理；它们并不是在 Foundry 中注册的智能体版本。固定版本的 SDK 包将部分 Responses 和工具类型标记为实验性；示例会显式选择启用这些诊断。

**开发环境:**
- .NET 10 SDK 或更高版本
- 支持 .NET 10 的 Visual Studio，或安装了 C# # 扩展的 VS Code
- 包含支持 Responses 的模型部署的 Microsoft Foundry 项目；使用以下方式登录 `az login`

**必需的 NuGet 包:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

<strong>环境配置</strong> (shell 变量或未纳入版本控制的 `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 代码示例

本课程的完整可运行代码位于配套的 C# 文件： [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

运行示例：

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

或者使用 .NET CLI：

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## 此示例演示的内容

此多智能体工作流系统构建了一项酒店旅行推荐服务，其中包含两个专用智能体：

1. <strong>前台智能体</strong>: 提供活动和地点推荐的旅行顾问
2. <strong>礼宾智能体</strong>: 审核推荐内容，确保体验真实且不流于游客化

这些智能体在以下工作流中协同工作：
- 前台智能体接收初始旅行请求
- 礼宾智能体审核并完善推荐内容
- 工作流实时流式传输响应

## 关键概念

### 智能体协调
此示例演示了如何使用 Microsoft Agent Framework 实现类型安全的智能体协调，并进行编译时验证。

### 工作流编排
使用 .NET 异步模式的声明式工作流定义，将多个智能体连接成一个流水线。

### 流式响应
使用异步可枚举对象和事件驱动架构，实现智能体响应的实时流式传输。

### 企业集成
展示了生产就绪模式，包括：
- 环境变量配置
- 安全凭据管理
- 错误处理
- 异步事件处理

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->