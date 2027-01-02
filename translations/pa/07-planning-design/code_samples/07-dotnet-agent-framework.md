# 🎯 Microsoft Foundry ਨਾਲ ਯੋਜਨਾ ਬਣਾਉਣ ਅਤੇ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ (Responses API) (.NET)

## 📋 ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਹ ਨੋਟਬੁੱਕ .NET ਵਿੱਚ Microsoft Agent Framework ਅਤੇ Microsoft Foundry ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਬੁੱਧੀਮਾਨ ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਐਂਟਰਪ੍ਰਾਈਜ਼-ਪੱਧਰੀ ਯੋਜਨਾ ਬਣਾਉਣ ਅਤੇ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ ਦਿਖਾਉਂਦੀ ਹੈ (Responses API). ਤੁਸੀਂ ਸਿੱਖੋਗੇ ਕਿ ਅਜਿਹੇ ਏਜੰਟ ਕਿਵੇਂ ਬਣਾਉਣੇ ਹਨ ਜੋ ਗੁੰਝਲਦਾਰ ਸਮੱਸਿਆਵਾਂ ਨੂੰ ਛੋਟੇ ਹਿੱਸਿਆਂ ਵਿੱਚ ਵੰਡ ਸਕਣ, ਕਈ ਪੜਾਵਾਂ ਵਾਲੇ ਹੱਲਾਂ ਦੀ ਯੋਜਨਾ ਬਣਾ ਸਕਣ ਅਤੇ .NET ਦੀਆਂ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨਾਲ ਉੱਨਤ ਵਰਕਫਲੋ ਚਲਾ ਸਕਣ।

## ⚙️ ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਸੈੱਟਅੱਪ

ਇਸ ਨਮੂਨੇ ਦੇ ਏਜੰਟ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਚੱਲਦੇ ਹਨ। ਮਾਡਲ ਇਨਫਰੈਂਸ ਲਈ ਇਹ ਪ੍ਰੋਜੈਕਟ Responses API ਨੂੰ ਕਾਲ ਕਰਦੇ ਹਨ; ਇਹ Foundry ਵਿੱਚ ਰਜਿਸਟਰ ਕੀਤੇ ਏਜੰਟ ਸੰਸਕਰਣ ਨਹੀਂ ਹਨ। ਪਿੰਨ ਕੀਤੇ SDK ਪੈਕੇਜ ਕੁਝ Responses ਅਤੇ tool ਕਿਸਮਾਂ ਨੂੰ ਪ੍ਰਯੋਗਾਤਮਕ ਦਰਸਾਉਂਦੇ ਹਨ; ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਇਨ੍ਹਾਂ ਡਾਇਗਨੌਸਟਿਕਸ ਲਈ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸਹਿਮਤੀ ਦਿੱਤੀ ਗਈ ਹੈ।

**ਵਿਕਾਸ ਵਾਤਾਵਰਣ:**
- .NET 10 SDK ਜਾਂ ਇਸ ਤੋਂ ਉੱਚਾ ਸੰਸਕਰਣ
- .NET 10 ਸਹਾਇਤਾ ਵਾਲਾ Visual Studio ਜਾਂ C ਵਾਲਾ VS Code# ਐਕਸਟੈਂਸ਼ਨ
- Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਅਤੇ Responses-ਸਮਰੱਥ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਵਾਲੀ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ
- Azure CLI — ਇਸ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ `az login`

**ਲੋੜੀਂਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**ਵਾਤਾਵਰਣ ਸੰਰਚਨਾ (.env ਫ਼ਾਈਲ):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## ਕੋਡ ਚਲਾਉਣਾ

ਇਸ ਪਾਠ ਵਿੱਚ .NET Single File App ਦਾ ਲਾਗੂਕਰਨ ਸ਼ਾਮਲ ਹੈ। ਇਸਨੂੰ ਚਲਾਉਣ ਲਈ:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

ਜਾਂ dotnet run ਕਮਾਂਡ ਵਰਤੋ:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## ਕੋਡ ਲਾਗੂਕਰਨ

ਪੂਰਾ ਲਾਗੂਕਰਨ ਇੱਥੇ ਉਪਲਬਧ ਹੈ `07-dotnet-agent-framework.cs`, ਜੋ ਇਹ ਦਿਖਾਉਂਦਾ ਹੈ:

- DotNetEnv ਨਾਲ ਵਾਤਾਵਰਣ ਸੰਰਚਨਾ ਲੋਡ ਕਰਨੀ
- Microsoft Foundry ਕਲਾਇੰਟ ਸੰਰਚਿਤ ਕਰਨਾ ਅਤੇ ਇਸਦੀ ਵਰਤੋਂ ਕਰਕੇ AI ਏਜੰਟ ਬਣਾਉਣਾ `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- ਸੰਰਚਿਤ ਡਾਟਾ ਮਾਡਲ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨਾ (Plan ਅਤੇ TravelPlan) JSON ਸੀਰੀਅਲਾਈਜ਼ੇਸ਼ਨ ਨਾਲ
- JSON schema ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ ਵਾਲਾ AI ਏਜੰਟ ਬਣਾਉਣਾ
- ਟਾਈਪ-ਸੁਰੱਖਿਅਤ ਜਵਾਬਾਂ ਨਾਲ ਯੋਜਨਾ ਬਣਾਉਣ ਦੀਆਂ ਬੇਨਤੀਆਂ ਚਲਾਉਣਾ

## ਮੁੱਖ ਧਾਰਨਾਵਾਂ

### ਟਾਈਪ-ਸੁਰੱਖਿਅਤ ਮਾਡਲਾਂ ਨਾਲ ਸੰਰਚਿਤ ਯੋਜਨਾ ਬਣਾਉਣਾ

ਏਜੰਟ C# ਕਲਾਸਾਂ ਦੀ ਵਰਤੋਂ ਯੋਜਨਾ ਆਉਟਪੁੱਟ ਦੀ ਬਣਤਰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਲਈ ਕਰਦਾ ਹੈ:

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

### ਸੰਰਚਿਤ ਆਉਟਪੁੱਟਾਂ ਲਈ JSON Schema

ਏਜੰਟ ਨੂੰ TravelPlan schema ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਜਵਾਬ ਦੇਣ ਲਈ ਸੰਰਚਿਤ ਕੀਤਾ ਗਿਆ ਹੈ:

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

### ਯੋਜਨਾ ਬਣਾਉਣ ਵਾਲੇ ਏਜੰਟ ਦੀਆਂ ਹਦਾਇਤਾਂ

ਯੋਜਨਾ ਬਣਾਉਣ ਵਾਲੇ ਏਜੰਟ ਨੂੰ ਆਪਣੀਆਂ ਰੂਟਿੰਗ ਹਦਾਇਤਾਂ ਇੱਥੋਂ ਮਿਲਦੀਆਂ ਹਨ `ChatOptions.Instructions` ਅਤੇ ਉਹ ਹੇਠਾਂ ਸੂਚੀਬੱਧ ਏਜੰਟਾਂ ਨੂੰ ਉਪ-ਕਾਰਜ ਸੌਂਪਣ ਲਈ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ।

- FlightBooking: ਉਡਾਣਾਂ ਬੁੱਕ ਕਰਨ ਅਤੇ ਉਡਾਣਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- HotelBooking: ਹੋਟਲ ਬੁੱਕ ਕਰਨ ਅਤੇ ਹੋਟਲਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- CarRental: ਕਾਰਾਂ ਬੁੱਕ ਕਰਨ ਅਤੇ ਕਾਰ ਕਿਰਾਏ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- ActivitiesBooking: ਗਤੀਵਿਧੀਆਂ ਬੁੱਕ ਕਰਨ ਅਤੇ ਉਨ੍ਹਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- DestinationInfo: ਮੰਜ਼ਿਲਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- DefaultAgent: ਆਮ ਬੇਨਤੀਆਂ ਸੰਭਾਲਣ ਲਈ

## ਉਮੀਦ ਕੀਤਾ ਆਉਟਪੁੱਟ

ਜਦੋਂ ਤੁਸੀਂ ਯਾਤਰਾ ਦੀ ਯੋਜਨਾ ਬਣਾਉਣ ਵਾਲੀ ਬੇਨਤੀ ਨਾਲ ਏਜੰਟ ਚਲਾਉਂਦੇ ਹੋ, ਤਾਂ ਇਹ ਬੇਨਤੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੇਗਾ ਅਤੇ ਵਿਸ਼ੇਸ਼ ਏਜੰਟਾਂ ਨੂੰ ਢੁਕਵੇਂ ਕਾਰਜ ਸੌਂਪਣ ਵਾਲੀ ਸੰਰਚਿਤ ਯੋਜਨਾ ਤਿਆਰ ਕਰੇਗਾ। ਇਹ ਯੋਜਨਾ TravelPlan schema ਦੇ ਅਨੁਕੂਲ JSON ਵਜੋਂ ਫਾਰਮੈਟ ਕੀਤੀ ਹੋਵੇਗੀ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->