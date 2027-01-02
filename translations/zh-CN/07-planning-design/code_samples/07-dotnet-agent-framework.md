# 🎯 使用 Microsoft Foundry 进行规划与设计模式 (Responses API) (.NET)

## 📋 学习目标

本笔记本演示了企业级规划和设计模式，展示如何使用 Microsoft Agent Framework 在 .NET 中结合 Microsoft Foundry (Responses API)。你将学习如何创建能够分解复杂问题、规划多步解决方案并利用 .NET 企业级功能执行复杂工作流的智能代理。

## ⚙️ 先决条件与设置

此示例中的代理在进程内运行。它们调用项目 Responses API 进行模型推理；它们不是 Foundry 中注册的代理版本。固定版本的 SDK 包将某些 Responses 和工具类型标记为实验性；示例会显式选择启用这些诊断。

**开发环境:**
- .NET 10 SDK 或更高版本
- 支持 .NET 10 的 Visual Studio，或使用带有 C# 扩展的 VS Code
- 具有 Microsoft Foundry 项目和支持 Responses 的模型部署的 Azure 订阅
- Azure CLI — 使用以下命令登录 `az login`

**必需的依赖项:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**环境配置 (.env 文件):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## 运行代码

本课程包含一个 .NET 单文件应用实现。运行方法：

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

或者使用 dotnet run 命令：

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## 代码实现

完整实现位于 `07-dotnet-agent-framework.cs`，其中演示了：

- 使用 DotNetEnv 加载环境配置
- 配置 Microsoft Foundry 客户端，并使用以下内容创建 AI 代理： `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- 定义结构化数据模型 (Plan 和 TravelPlan) 并使用 JSON 序列化
- 使用 JSON schema 创建具有结构化输出的 AI 代理
- 执行规划请求并获取类型安全的响应

## 关键概念

### 使用类型安全模型进行结构化规划

该代理使用 C# 类定义规划输出的结构：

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

### 用于结构化输出的 JSON Schema

代理经过配置，可返回符合 TravelPlan schema 的响应：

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

规划器通过 `ChatOptions.Instructions` 获取路由指令，并使用这些指令将子任务分配给下列代理。

- FlightBooking：用于预订航班并提供航班信息
- HotelBooking：用于预订酒店并提供酒店信息
- CarRental：用于租车并提供租车信息
- ActivitiesBooking：用于预订活动并提供活动信息
- DestinationInfo：用于提供目的地信息
- DefaultAgent：用于处理一般请求

## 预期输出

使用旅行规划请求运行代理时，它会分析该请求并生成结构化计划，将任务分配给适当的专用代理，并以符合 TravelPlan schema 的 JSON 格式呈现。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->