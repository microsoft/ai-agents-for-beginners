# 🎯 使用 Microsoft Foundry（Responses API）进行规划与设计模式（.NET）

## 📋 学习目标

本笔记本演示了如何在 .NET 中使用 Microsoft Agent Framework 和 Microsoft Foundry（Responses API）构建智能代理的企业级规划与设计模式。你将学习如何创建能够分解复杂问题、规划多步骤解决方案，并利用 .NET 的企业级功能执行复杂工作流的代理。

## ⚙️ 先决条件与设置

此示例中的代理在进程内运行。它们调用项目 Responses API 进行模型推理；它们不是 Foundry 中注册的代理版本。固定版本的 SDK 包将某些 Responses 和工具类型标记为实验性；示例会明确选择启用这些诊断信息。

**开发环境：**
- .NET 10 SDK 或更高版本
- 支持 .NET 10 的 Visual Studio，或安装了 C# 扩展的 VS Code
- 拥有 Microsoft Foundry 项目和支持 Responses 的模型部署的 Azure 订阅
- Azure CLI — 使用 `az login` 登录

**必需的依赖项：**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**环境配置（.env 文件）：**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 运行代码

本课程包含一个 .NET 单文件应用实现。运行方法如下：

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

或使用 dotnet run 命令：

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## 代码实现

完整实现位于 `07-dotnet-agent-framework.cs`，其中演示了：

- 使用 DotNetEnv 加载环境配置
- 配置 Microsoft Foundry 客户端，并使用 `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` 创建 AI 代理
- 使用 JSON 序列化定义结构化数据模型（Plan 和 TravelPlan）
- 使用 JSON 架构创建具有结构化输出的 AI 代理
- 使用类型安全的响应执行规划请求

## 核心概念

### 使用类型安全模型进行结构化规划

代理使用 C# 类来定义规划输出的结构：

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### 用于结构化输出的 JSON 架构

代理经过配置，可返回符合 TravelPlan 架构的响应：

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### 规划代理指令

规划器通过 `ChatOptions.Instructions` 接收路由指令，并据此将子任务分配给下方列出的代理。

- FlightBooking：用于预订航班并提供航班信息
- HotelBooking：用于预订酒店并提供酒店信息
- CarRental：用于租车并提供租车信息
- ActivitiesBooking：用于预订活动并提供活动信息
- DestinationInfo：用于提供目的地信息
- DefaultAgent：用于处理一般请求

## 预期输出

使用旅行规划请求运行代理时，它会分析请求并生成结构化计划，将任务恰当地分配给专业代理，并以符合 TravelPlan 架构的 JSON 格式呈现。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->