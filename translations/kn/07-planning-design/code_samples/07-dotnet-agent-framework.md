# 🎯 Azure OpenAI (Responses API) (.NET) ಜೊತೆಗೆ ಯೋಜನೆ ಮತ್ತು ವಿನ್ಯಾಸ ಮಾದರಿಗಳು

## 📋 ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ನೋಟ್ಬುಕ್‌ವು .NET ನಲ್ಲಿ Microsoft Agent Framework ಅನ್ನು ಬಳಸಿಕೊಂಡು Azure OpenAI (Responses API) ಸಹಿತ ಬುದ್ಧಿವಂತ ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಉದ್ಯಮ ಮಟ್ಟದ ಯೋಜನೆ ಮತ್ತು ವಿನ್ಯಾಸ ಮಾದರಿಗಳನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ. ನೀವು ಸಂಕೀರ್ಣ ಸಮಸ್ಯೆಗಳನ್ನು ವಿಭಜಿಸುವ, ಬಹುಹಂತ ಪರಿಹಾರಗಳನ್ನು ಯೋಜಿಸುವ, ಮತ್ತು .NET ನ ಉದ್ಯಮ ಲಕ್ಷಣಗಳೊಂದಿಗೆ ಜಟಿಲ ಕಾರ್ಯಪ್ರವಾಹಗಳನ್ನು ನಿರ್ವಹಿಸುವ ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸಲು ಕಲಿಯುತ್ತೀರಿ.

## ⚙️ ಪೂರ್ವಶರತ್ತುಗಳು ಮತ್ತು ಸೆಟಪ್

**ವಿಕಸನ ಪರಿಸರ:**
- .NET 9.0 SDK ಅಥವಾ ಅದಕ್ಕೆ ಮೆರೆಗೆ
- Visual Studio 2022 ಅಥವಾ C# ವಿಸ್ತರಣೆ ಹೊಂದಿರುವ VS Code
- Azure OpenAI ಸಂಪನ್ಮೂಲ ಮತ್ತು ಮಾದರಿ ನಿಯೋಜನೆಯೊಂದಿಗೆ Azure ಸಬ್ಸ್ಕ್ರಿಪ್ಷನ್
- Azure CLI — `az login` ಬಳಸಿ ಸೈನ್ ಇನ್ ಮಾಡಿ

**ಅಗತ್ಯ ಅವಲಂಬನಗಳು:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**ಪರಿಸರ ಸಂರಚನೆ (.env ಕಡತ):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## ಕೋಡ್ ಚಲಾಯಿಸುವುದು

ಈ ಪಾಠದಲ್ಲಿ .NET ಸಿಂಗಲ್ ಫೈಲ್ ಅಪ್ಲಿಕೇಶನ್ ಕಾರ್ಯನಿರ್ವಹಣೆ ಸೇರಿದೆ. ಅದನ್ನು ಚಲಾಯಿಸಲು:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

ಅಥವಾ dotnet run ಕಮಾಂಡ್ ಬಳಸಿ:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## ಕೋಡ್ ಜಾರಿ

ಸಂಪೂರ್ಣ ಜಾರಿ `07-dotnet-agent-framework.cs`ನಲ್ಲಿ ಲಭ್ಯವಿದೆ, ಇದು ತೋರಿಸುತ್ತದೆ:

- DotNetEnv ಮೂಲಕ ಪರಿಸರ ಸಂರಚನೆ ಲೋಡ್ ಮಾಡುವುದು
- Azure OpenAI ಗ್ರಾಹಕ ಸಂರಚಿಸುವುದು ಮತ್ತು `GetChatClient().AsAIAgent()` ಬಳಸಿ AI ಏಜೆಂಟ್ ರಚಿಸುವುದು
- JSON ಸರಣಿಗೆಟ್ ಬಳಸಿ ರಚಿಸಿದ ಡೇಟಾ ಮಾದರಿಗಳನ್ನು (ಯೋಜನೆ ಮತ್ತು ಪ್ರಯಾಣಯೋಜನೆ) ವ್ಯಾಖ್ಯಾನಿಸುವುದು
- JSON ಸ್ಕೆಮಾ ಉಪಯೋಗಿಸಿ ರಚಿಸಿದ ಆಂತರಿಕ ಔಟ್‌ಪುಟ್‌ನೊಂದಿಗೆ AI ಏಜೆಂಟ್ ರಚಿಸುವುದು
- ಪ್ರಕಾರ-ಹೆಚ್ಚಾಗಿ ಪ್ರತಿಕ್ರಿಯೆಗಳೊಂದಿಗೆ ಯೋಜನೆ ವಿನಂತಿಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದು

## ಮುಖ್ಯ ಕಲ್ಪನೆಗಳು

### ಪ್ರಕಾರ-ಹೆಚ್ಚಾಗಿ ಮಾದರಿಗಳೊಂದಿಗೆ ರಚಿತ ಯೋಜನೆ

ಏಜೆಂಟ್ ಯೋಜನೆ ಔಟ್‌ಪೂಟ್‌ಗಳ ರಚನೆಯನ್ನು ವಿವರಣೆ ಮಾಡಲು C# ಕ್ಲಾಸುಗಳನ್ನು ಬಳಸುತದೆ:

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

### ರಚಿತ ಔಟ್‌ಪುಟ್‌ಗಳಿಗೆ JSON ಸ್ಕೆಮಾ

ಏಜೆಂಟ್ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು TravelPlan ಸ್ಕೆಮಾದನ್ನು ಅನುಸರಿಸುವಂತೆ ಸಂರಚಿಸಲಾಗಿದೆ:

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

### ಯೋಜನೆ ಏಜೆಂಟ್ ಸೂಚನೆಗಳು

ನಿರ್ದಿಷ್ಟ ಟಾಸ್ಕ್‌ಗಳನ್ನು ಕೆಳಗಿನ ಏಜೆಂಟ್‌ಗಳಿಗೆ ವರ್ಗಾಯಿಸಲು ಯೋಜಕರಿಗೆ `ChatOptions.Instructions` ಮೂಲಕ ರೌಟಿಂಗ್ ಸೂಚನೆಗಳು ನಿಗದಿಯಾಗುತ್ತವೆ.

- FlightBooking: ವಿಮಾನ ಎReservation ಮತ್ತು ವಿಮಾನ ಮಾಹಿತಿಗಾಗಿ
- HotelBooking: ಹೋಟೆಲ್ ಎReservation ಮತ್ತು ಹೋಟೆಲ್ ಮಾಹಿತಿಗಾಗಿ
- CarRental: ಕಾರು ಬಾಡಿಗೆ ಮತ್ತು ಕಾರು ಬಾಡಿಗೆ ಮಾಹಿತಿಗಾಗಿ
- ActivitiesBooking: ಚಟುವಟಿಕೆಗಳ ಎReservation ಮತ್ತು ಚಟುವಟಿಕೆ ಮಾಹಿತಿಗಾಗಿ
- DestinationInfo: ಗಮ್ಯಸ್ಥಲಗಳ ಮಾಹಿತಿ ನೀಡಲು
- DefaultAgent: ಸಾಮಾನ್ಯ ವಿನಂತಿಗಳನ್ನು ನಿರ್ವಹಿಸಲು

## ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್

ನೀವು ಏಜೆಂಟ್ ಅನ್ನು ಪ್ರಯಾಣ ಯೋಜನೆ ವಿನಂತಿಯೊಂದಿಗೆ ಚಲಾಯಿಸಿದಾಗ, ಅದು ವಿನಂತಿಯನ್ನು ವಿಶ್ಲೇಷಿಸಿ TravelPlan ಸ್ಕೆಮಾಗೆ ಅನುಗುಣವಾಗಿ JSON ರೂಪದಲ್ಲಿ ವಿಶೇಷ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಟಾಸ್ಕ್ ನಿಗದಿಮಾಡಿದ ರಚಿತ ಯೋಜನೆಯನ್ನು ಉತ್ಪತ್ತಿ ಮಾಡುತ್ತದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->