# 🎯 Microsoft Foundry (Responses API) ಜೊತೆಗೆ ಯೋಜನೆ ಮತ್ತು ವಿನ್ಯಾಸ ಮಾದರಿಗಳು (.NET)

## 📋 ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ನೋಟ್‌ಬುಕ್, Microsoft Foundry (Responses API) ಜೊತೆಗೆ .NET ನಲ್ಲಿ Microsoft Agent Framework ಬಳಸಿ ಬುದ್ಧಿವಂತ ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದಕ್ಕಾಗಿ ಉದ್ಯಮ-ಮಟ್ಟದ ಯೋಜನೆ ಮತ್ತು ವಿನ್ಯಾಸ ಮಾದರಿಗಳನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ. ಸಂಕೀರ್ಣ ಸಮಸ್ಯೆಗಳನ್ನು ವಿಭಜಿಸಿ, ಬಹು-ಹಂತದ ಪರಿಹಾರಗಳನ್ನು ಯೋಜಿಸಿ, ಮತ್ತು .NET ನ ಉದ್ಯಮ ವೈಶಿಷ್ಟ್ಯಗಳೊಂದಿಗೆ ಅತ್ಯಾಧುನಿಕ ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಬಲ್ಲ ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸುವುದನ್ನು ನೀವು ಕಲಿಯುವಿರಿ.

## ⚙️ ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಮತ್ತು ಸೆಟಪ್

ಈ ಮಾದರಿಯಲ್ಲಿನ ಏಜೆಂಟ್‌ಗಳು ಪ್ರಕ್ರಿಯೆಯೊಳಗೆ ರನ್ ಆಗುತ್ತವೆ. ಮಾದರಿಯ ನಿರ್ಣಯಕ್ಕಾಗಿ ಅವು ಪ್ರಾಜೆಕ್ಟ್ Responses API ಅನ್ನು ಕರೆಯುತ್ತವೆ; ಅವು Foundry ನಲ್ಲಿ ನೋಂದಾಯಿತ ಏಜೆಂಟ್ ಆವೃತ್ತಿಗಳಲ್ಲ. ಪಿನ್ ಮಾಡಲಾದ SDK ಪ್ಯಾಕೇಜ್‌ಗಳು ಕೆಲವು Responses ಮತ್ತು tool ಪ್ರಕಾರಗಳನ್ನು ಪ್ರಾಯೋಗಿಕವೆಂದು ಗುರುತಿಸುತ್ತವೆ; ಉದಾಹರಣೆಗಳು ಆ ಡಯಾಗ್ನೋಸ್ಟಿಕ್‌ಗಳಿಗೆ ಸ್ಪಷ್ಟವಾಗಿ ಸಮ್ಮತಿಸುತ್ತವೆ.

**ಅಭಿವೃದ್ಧಿ ಪರಿಸರ:**
- .NET 10 SDK ಅಥವಾ ಹೆಚ್ಚಿನದು
- .NET 10 ಬೆಂಬಲವಿರುವ Visual Studio ಅಥವಾ C# ವಿಸ್ತರಣೆಯಿರುವ VS Code
- Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು Responses-ಸಾಮರ್ಥ್ಯವಿರುವ ಮಾದರಿ ನಿಯೋಜನೆಯಿರುವ Azure ಚಂದಾದಾರಿಕೆ
- Azure CLI — `az login` ಬಳಸಿ ಸೈನ್ ಇನ್ ಮಾಡಿ

**ಅಗತ್ಯವಿರುವ ಅವಲಂಬನೆಗಳು:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**ಪರಿಸರ ಸಂರಚನೆ (.env ಫೈಲ್):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## ಕೋಡ್ ಅನ್ನು ರನ್ ಮಾಡುವುದು

ಈ ಪಾಠವು .NET Single File App ಅನುಷ್ಠಾನವನ್ನು ಒಳಗೊಂಡಿದೆ. ಅದನ್ನು ರನ್ ಮಾಡಲು:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

ಅಥವಾ dotnet run ಆಜ್ಞೆಯನ್ನು ಬಳಸಿ:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## ಕೋಡ್ ಅನುಷ್ಠಾನ

ಸಂಪೂರ್ಣ ಅನುಷ್ಠಾನವು `07-dotnet-agent-framework.cs` ನಲ್ಲಿ ಲಭ್ಯವಿದೆ; ಅದು ಇವುಗಳನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ:

- DotNetEnv ಬಳಸಿ ಪರಿಸರ ಸಂರಚನೆಯನ್ನು ಲೋಡ್ ಮಾಡುವುದು
- Microsoft Foundry ಕ್ಲೈಂಟ್ ಅನ್ನು ಸಂರಚಿಸುವುದು ಮತ್ತು `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` ಬಳಸಿ AI ಏಜೆಂಟ್ ರಚಿಸುವುದು
- JSON ಸೀರಿಯಲೈಸೇಶನ್‌ನೊಂದಿಗೆ ರಚನಾತ್ಮಕ ಡೇಟಾ ಮಾದರಿಗಳನ್ನು (Plan ಮತ್ತು TravelPlan) ವ್ಯಾಖ್ಯಾನಿಸುವುದು
- JSON schema ಬಳಸಿ ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್ ಹೊಂದಿರುವ AI ಏಜೆಂಟ್ ರಚಿಸುವುದು
- ಪ್ರಕಾರ-ಸುರಕ್ಷಿತ ಪ್ರತಿಕ್ರಿಯೆಗಳೊಂದಿಗೆ ಯೋಜನಾ ವಿನಂತಿಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದು

## ಮುಖ್ಯ ಪರಿಕಲ್ಪನೆಗಳು

### ಪ್ರಕಾರ-ಸುರಕ್ಷಿತ ಮಾದರಿಗಳೊಂದಿಗೆ ರಚನಾತ್ಮಕ ಯೋಜನೆ

ಯೋಜನಾ ಔಟ್‌ಪುಟ್‌ಗಳ ರಚನೆಯನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲು ಏಜೆಂಟ್ C# ತರಗತಿಗಳನ್ನು ಬಳಸುತ್ತದೆ:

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

### ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್‌ಗಳಿಗಾಗಿ JSON Schema

TravelPlan schema ಗೆ ಹೊಂದುವ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಹಿಂತಿರುಗಿಸುವಂತೆ ಏಜೆಂಟ್ ಅನ್ನು ಸಂರಚಿಸಲಾಗಿದೆ:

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

### ಯೋಜನಾ ಏಜೆಂಟ್ ಸೂಚನೆಗಳು

ಯೋಜಕನು `ChatOptions.Instructions` ಮೂಲಕ ತನ್ನ ರೂಟಿಂಗ್ ಸೂಚನೆಗಳನ್ನು ಪಡೆಯುತ್ತಾನೆ ಮತ್ತು ಕೆಳಗೆ ಪಟ್ಟಿ ಮಾಡಲಾದ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಉಪಕಾರ್ಯಗಳನ್ನು ನಿಯೋಜಿಸಲು ಅವುಗಳನ್ನು ಬಳಸುತ್ತಾನೆ.

- FlightBooking: ವಿಮಾನಗಳನ್ನು ಬುಕ್ ಮಾಡಲು ಮತ್ತು ವಿಮಾನ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸಲು
- HotelBooking: ಹೋಟೆಲ್‌ಗಳನ್ನು ಬುಕ್ ಮಾಡಲು ಮತ್ತು ಹೋಟೆಲ್ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸಲು
- CarRental: ಕಾರುಗಳನ್ನು ಬುಕ್ ಮಾಡಲು ಮತ್ತು ಕಾರು ಬಾಡಿಗೆ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸಲು
- ActivitiesBooking: ಚಟುವಟಿಕೆಗಳನ್ನು ಬುಕ್ ಮಾಡಲು ಮತ್ತು ಚಟುವಟಿಕೆ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸಲು
- DestinationInfo: ಗಮ್ಯಸ್ಥಾನಗಳ ಬಗ್ಗೆ ಮಾಹಿತಿಯನ್ನು ಒದಗಿಸಲು
- DefaultAgent: ಸಾಮಾನ್ಯ ವಿನಂತಿಗಳನ್ನು ನಿರ್ವಹಿಸಲು

## ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್

ಪ್ರಯಾಣ ಯೋಜನಾ ವಿನಂತಿಯೊಂದಿಗೆ ನೀವು ಏಜೆಂಟ್ ಅನ್ನು ರನ್ ಮಾಡಿದಾಗ, ಅದು ವಿನಂತಿಯನ್ನು ವಿಶ್ಲೇಷಿಸಿ, ವಿಶೇಷ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಸೂಕ್ತ ಕಾರ್ಯಗಳನ್ನು ನಿಯೋಜಿಸುವ ರಚನಾತ್ಮಕ ಯೋಜನೆಯನ್ನು ರಚಿಸುತ್ತದೆ; ಈ ಯೋಜನೆಯು TravelPlan schema ಗೆ ಅನುಗುಣವಾದ JSON ರೂಪದಲ್ಲಿರುತ್ತದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->