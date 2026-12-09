# 🎯 Microsoft Foundry (Responses API) உடன் திட்டமிடல் மற்றும் வடிவமைப்பு முறைகள் (.NET)

## 📋 கற்றல் நோக்கங்கள்

Microsoft Foundry (Responses API) உடன் .NET-இல் Microsoft Agent Framework-ஐப் பயன்படுத்தி அறிவார்ந்த முகவர்களை உருவாக்குவதற்கான நிறுவனத் தர திட்டமிடல் மற்றும் வடிவமைப்பு முறைகளை இந்த நோட்புக் விளக்குகிறது. சிக்கலான சிக்கல்களைப் பிரிக்கவும், பல-படி தீர்வுகளைத் திட்டமிடவும், .NET-இன் நிறுவன அம்சங்களுடன் நுட்பமான பணிப்பாய்வுகளைச் செயல்படுத்தவும் கூடிய முகவர்களை உருவாக்க நீங்கள் கற்றுக்கொள்வீர்கள்.

## ⚙️ முன்தேவைகள் மற்றும் அமைப்பு

இந்த எடுத்துக்காட்டில் உள்ள முகவர்கள் செயல்முறைக்குள் இயங்குகின்றனர். மாதிரி ஊகத்திற்கு அவர்கள் திட்டத்தின் Responses API-ஐ அழைக்கின்றனர்; அவர்கள் Foundry-இல் பதிவுசெய்யப்பட்ட முகவர் பதிப்புகள் அல்ல. பின் செய்யப்பட்ட SDK தொகுப்புகள் சில Responses மற்றும் கருவி வகைகளைச் சோதனைநிலை எனக் குறிக்கின்றன; எடுத்துக்காட்டுகள் அந்தக் கண்டறிதல்களுக்குத் தெளிவாக ஒப்புதல் அளிக்கின்றன.

**மேம்பாட்டுச் சூழல்:**
- .NET 10 SDK அல்லது அதற்கு மேற்பட்டது
- .NET 10 ஆதரவுள்ள Visual Studio அல்லது C# நீட்சியுடன் VS Code
- Microsoft Foundry திட்டமும் Responses-ஐ ஆதரிக்கும் மாதிரி வரிசைப்படுத்தலும் கொண்ட Azure சந்தா
- Azure CLI — `az login` மூலம் உள்நுழையவும்

**தேவையான சார்புகள்:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**சூழல் உள்ளமைவு (.env கோப்பு):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## குறியீட்டை இயக்குதல்

இந்தப் பாடத்தில் .NET Single File App செயலாக்கம் உள்ளது. இதை இயக்க:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

அல்லது dotnet run கட்டளையைப் பயன்படுத்தவும்:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## குறியீட்டு செயலாக்கம்

முழுமையான செயலாக்கம் `07-dotnet-agent-framework.cs` இல் கிடைக்கிறது; இது பின்வருவனவற்றை விளக்குகிறது:

- DotNetEnv மூலம் சூழல் உள்ளமைவை ஏற்றுதல்
- Microsoft Foundry கிளையண்டை உள்ளமைத்து, `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` பயன்படுத்தி AI முகவரை உருவாக்குதல்
- JSON வரிசைப்படுத்தலுடன் கட்டமைக்கப்பட்ட தரவு மாதிரிகளை (Plan மற்றும் TravelPlan) வரையறுத்தல்
- JSON schema-ஐப் பயன்படுத்தி கட்டமைக்கப்பட்ட வெளியீட்டுடன் AI முகவரை உருவாக்குதல்
- வகை-பாதுகாப்பான பதில்களுடன் திட்டமிடல் கோரிக்கைகளைச் செயல்படுத்துதல்

## முக்கிய கருத்துகள்

### வகை-பாதுகாப்பான மாதிரிகளுடன் கட்டமைக்கப்பட்ட திட்டமிடல்

திட்டமிடல் வெளியீடுகளின் கட்டமைப்பை வரையறுக்க முகவர் C# வகுப்புகளைப் பயன்படுத்துகிறார்:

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

### கட்டமைக்கப்பட்ட வெளியீடுகளுக்கான JSON Schema

TravelPlan schema-வுடன் பொருந்தும் பதில்களை வழங்குமாறு முகவர் உள்ளமைக்கப்பட்டுள்ளார்:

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

### திட்டமிடல் முகவர் வழிமுறைகள்

திட்டமிடுபவர் தனது வழிமாற்று வழிமுறைகளை `ChatOptions.Instructions` மூலம் பெறுகிறார்; கீழே பட்டியலிடப்பட்டுள்ள முகவர்களுக்குப் பணிகளை ஒதுக்க அவற்றைப் பயன்படுத்துகிறார்.

- FlightBooking: விமானங்களை முன்பதிவு செய்வதற்கும் விமானத் தகவல்களை வழங்குவதற்கும்
- HotelBooking: விடுதிகளை முன்பதிவு செய்வதற்கும் விடுதி தகவல்களை வழங்குவதற்கும்
- CarRental: கார்களை முன்பதிவு செய்வதற்கும் கார் வாடகைத் தகவல்களை வழங்குவதற்கும்
- ActivitiesBooking: செயல்பாடுகளை முன்பதிவு செய்வதற்கும் செயல்பாடுகள் பற்றிய தகவல்களை வழங்குவதற்கும்
- DestinationInfo: இலக்கிடங்கள் பற்றிய தகவல்களை வழங்குவதற்கு
- DefaultAgent: பொதுவான கோரிக்கைகளைக் கையாள்வதற்கு

## எதிர்பார்க்கப்படும் வெளியீடு

பயணத் திட்டமிடல் கோரிக்கையுடன் முகவரை இயக்கும்போது, அது கோரிக்கையைப் பகுப்பாய்வு செய்து, சிறப்பு முகவர்களுக்குப் பொருத்தமான பணிகளை ஒதுக்கும் கட்டமைக்கப்பட்ட திட்டத்தை உருவாக்கும்; அது TravelPlan schema-வுக்கு இணங்கும் JSON வடிவத்தில் இருக்கும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->