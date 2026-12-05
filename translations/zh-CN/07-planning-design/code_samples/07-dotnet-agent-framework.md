# 🎯 使用 Azure OpenAI （Responses API）进行规划与设计模式 (.NET)

## 📋 学习目标

本笔记本演示了使用 Microsoft Agent Framework 结合 .NET 和 Azure OpenAI（Responses API）构建智能代理的企业级规划与设计模式。您将学习如何创建能够拆解复杂问题、规划多步解决方案并利用 .NET 企业功能执行复杂工作流的代理。

## ⚙️ 前置条件及设置

**开发环境：**
- .NET 9.0 SDK 或更高版本
- Visual Studio 2022 或带有 C# 扩展的 VS Code
- 拥有 Azure OpenAI 资源和模型部署的 Azure 订阅
- Azure CLI —— 使用 `az login` 登录

**所需依赖：**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**环境配置 (.env 文件)：**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## 运行代码

本课包含一个 .NET 单文件应用实现。运行方法：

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

完整实现可在 `07-dotnet-agent-framework.cs` 找到，示例内容包括：

- 使用 DotNetEnv 加载环境配置
- 配置 Azure OpenAI 客户端并使用 `GetChatClient().AsAIAgent()` 创建 AI 代理
- 定义带有 JSON 序列化的结构化数据模型（Plan 和 TravelPlan）
- 使用 JSON Schema 创建带结构化输出的 AI 代理
- 执行带类型安全响应的规划请求

## 关键概念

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

### 用于结构化输出的 JSON Schema

代理被配置为返回符合 TravelPlan 架构的响应：

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### 规划代理说明

规划者通过 `ChatOptions.Instructions` 接收路由指令，并使用这些指令将子任务分配给以下代理。

- FlightBooking：用于预订航班和提供航班信息
- HotelBooking：用于预订酒店和提供酒店信息
- CarRental：用于预订汽车和提供租车信息
- ActivitiesBooking：用于预订活动和提供活动信息
- DestinationInfo：用于提供目的地信息
- DefaultAgent：用于处理一般请求

## 预期输出

当您运行该代理处理旅行规划请求时，它将分析请求并生成一个结构化计划，合理分配任务给各个专业代理，输出格式为符合 TravelPlan 架构的 JSON。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->