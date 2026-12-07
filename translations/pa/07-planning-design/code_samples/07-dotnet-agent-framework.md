# 🎯 Azure OpenAI (Responses API) ਨਾਲ ਯੋਜਨਾ ਅਤੇ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ (.NET)

## 📋 ਸਿੱਖਣ ਦੇ ਲਕੜੀ

ਇਹ ਨੋਟਬੁੱਕ ਐਜੰਟ ਬਣਾਉਣ ਲਈ ਮਾਇਕ੍ਰੋਸੋਫਟ ਏਜੰਟ ਫਰੇਮਵਰਕ ਨੂੰ .NET ਵਿੱਚ Azure OpenAI (Responses API) ਨਾਲ ਉੱਚ-ਸਤਰ ਦੀ ਯੋਜਨਾ ਅਤੇ ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ ਦਰਸਾਉਂਦਾ ਹੈ। ਤੁਸੀਂ ਐਜੰਟ ਬਣਾਉਣਾ ਸਿੱਖੋਗੇ ਜੋ ਜਟਿਲ ਸਮੱਸਿਆਵਾਂ ਨੂੰ ਵੰਡ ਸਕਦੇ ਹਨ, ਬਹੁ-ਕਦਮੀ ਹੱਲ ਦੀ ਯੋਜਨਾ ਬਣਾ ਸਕਦੇ ਹਨ ਅਤੇ .NET ਦੀਆਂ ਉੱਚ-ਸਤਰ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨਾਲ ਸੁਖਦਾਈ ਕਾਰਜ-ਪ੍ਰਵਾਹ ਚਲਾ ਸਕਦੇ ਹਨ।

## ⚙️ ਲੋੜੀਂਦੇ ਤੱਤ ਅਤੇ ਸੈਟਅਪ

**ਡੀਵੈਲਪਮੈਂਟ ਮਾਹੌਲ:**
- .NET 9.0 SDK ਜਾਂ ਉਸ ਤੋਂ ਵੱਧ
- Visual Studio 2022 ਜਾਂ VS ਕੋਡ ਜਿਸ ਵਿੱਚ C# ਐਕਸਟੈਂਸ਼ਨ ਹੋਵੇ
- ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਜਿਸ ਵਿੱਚ Azure OpenAI ਸਰੋਤ ਅਤੇ ਮਾਡਲ ਡੀਪਲੋਇਮੈਂਟ ਹੋਵੇ
- Azure CLI — ਸਾਈਨ ਇਨ ਕਰੋ `az login` ਨਾਲ

**ਲੋੜੀਂਦੇ ਡਿਪੈਂਡੇਂਸੀਜ਼:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**ਮਾਹੌਲ ਸੰਰਚਨਾ (.env ਫਾਇਲ):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## ਕੋਡ ਚਲਾਉਣਾ

ਇਸ ਪਾਠ ਵਿੱਚ .NET ਸਿੰਗਲ ਫਾਇਲ ਐਪ ਦੀ ਪ੍ਰਤਿਬਿੰਬਤਾ ਸ਼ਾਮਲ ਹੈ। ਇਸਨੂੰ ਚਲਾਉਣ ਲਈ:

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

## ਕੋਡ ਕੰਮਕਾਜ

ਪੂਰਾ ਅਮਲ `07-dotnet-agent-framework.cs` ਵਿੱਚ ਉਪਲਬਧ ਹੈ, ਜੋ ਦਰਸਾਉਂਦਾ ਹੈ:

- DotNetEnv ਨਾਲ ਮਾਹੌਲ ਸੰਰਚਨਾ ਲੋਡ ਕਰਨਾ
- Azure OpenAI ਕਲਾਇੰਟ ਸੰਰਚਿਤ ਕਰਨਾ ਅਤੇ AI ਏਜੰਟ ਬਣਾਉਣਾ `GetChatClient().AsAIAgent()` ਦੀ ਵਰਤੋਂ ਨਾਲ
- ਸੰਰਚਿਤ ਡਾਟਾ ਮਾਡਲ (Plan ਅਤੇ TravelPlan) ਨੂੰ JSON ਸੀਰੀਅਲਾਈਜ਼ੇਸ਼ਨ ਨਾਲ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨਾ
- JSON schema ਦੀ ਵਰਤੋਂ ਨਾਲ ਸੰਰਚਿਤ ਆઉਟਪੁੱਟ ਵਾਲਾ AI ਏਜੰਟ ਬਣਾਉਣਾ
- ਟਾਈਪ-ਸੇਫ਼ ਰਿਸਪਾਂਸਾਂ ਨਾਲ ਯੋਜਨਾ ਬਨਾਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਨੂੰ ਚਲਾਉਣਾ

## ਮੁੱਖ ਧਾਰਣਾਵਾਂ

### ਟਾਈਪ-ਸੇਫ਼ ਮਾਡਲਾਂ ਨਾਲ ਸੰਰਚਿਤ ਯੋਜਨਾ

ਏਜੰਟ ਪ੍ਰੋਗ੍ਰਾਮਿੰਗ ਲਈ C# ਕਲਾਸਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਯੋਜਨਾ ਆਉਟਪੁੱਟ ਦੀ ਸੰਰਚਨਾ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ:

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

### ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ ਲਈ JSON ਸਕੀਮਾ

ਏਜੰਟ TravelPlan schema ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਜਵਾਬ ਵਾਪਸ ਕਰਨ ਲਈ ਸੰਰਚਿਤ ਕੀਤਾ ਗਿਆ ਹੈ:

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

### ਯੋਜਨਾ ਏਜੰਟ ਦੇ ਹੁਕਮ

ਯੋਜਨਾਕਾਰ ਨੂੰ ਆਪਣੀਆਂ ਰਾਊਟਿੰਗ ਹਿਦਾਇਤਾਂ `ChatOptions.Instructions` ਰਾਹੀਂ ਮਿਲਦੀਆਂ ਹਨ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਹੇਠਾਂ ਦਿੱਤੇ ਐਜੰਟਾਂ ਨੂੰ ਸਬਟਾਸਕ ਸੌਂਪਣ ਲਈ ਵਰਤਦਾ ਹੈ।

- FlightBooking: ਉਡਾਣਾਂ ਦੀ ਬੁਕਿੰਗ ਅਤੇ ਉਡਾਣ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- HotelBooking: ਹੋਟਲਾਂ ਦੀ ਬੁਕਿੰਗ ਅਤੇ ਹੋਟਲ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- CarRental: ਕਾਰਾਂ ਦੀ ਬੁਕਿੰਗ ਅਤੇ ਕਾਰ ਕਿਰਾਇਆ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- ActivitiesBooking: ਗਤੀਵਿਧੀਆਂ ਦੀ ਬੁਕਿੰਗ ਅਤੇ ਗਤੀਵਿਧੀ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- DestinationInfo: ਮੰਜਿਲਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ
- DefaultAgent: ਸਧਾਰਣ ਬੇਨਤੀਆਂ ਨੂੰ ਸੰਭਾਲਣ ਲਈ

## ਉਮੀਦ ਕੀਤੀ ਆਉਟਪੁੱਟ

ਜਦੋਂ ਤੁਸੀਂ ਯਾਤਰਾ ਯੋਜਨਾ ਬਨਾਉਣ ਵਾਲੀ ਬੇਨਤੀ ਨਾਲ ਏਜੰਟ ਨੂੰ ਚਲਾਓਗੇ, ਤਾਂ ਇਹ ਬੇਨਤੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੇਗਾ ਅਤੇ ਵਿਸ਼ੇਸ਼ ਐਜੰਟਾਂ ਨੂੰ ਉਚਿਤ ਟਾਸਕ ਸੌਂਪ ਕੇ ਇੱਕ ਸੰਰਚਿਤ ਯੋਜਨਾ ਤਿਆਰ ਕਰੇਗਾ, ਜੋ TravelPlan ਸਕੀਮਾ ਦੇ ਅਨੁਕੂਲ JSON ਵਿੱਚ ਹੋਵੇਗੀ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->