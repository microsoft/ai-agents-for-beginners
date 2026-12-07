# 🎯 Azure OpenAI (Responses API) உடன் திட்டமிடல் மற்றும் வடிவமைப்புக் கட்டமைப்புகள் (.NET)

## 📋 கற்கும் நோக்கங்கள்

இந்த நோட்புக், .NET-இல் Azure OpenAI (Responses API) மற்றும் Microsoft Agent Framework ஆகியவற்றைப் பயன்படுத்தி நுண்ணறிவுள்ள முகவர்களை உருவாக்குவதற்கான நிறுவனத் தரத்திலான திட்டமிடல் மற்றும் வடிவமைப்பு முறைகளை விளக்குகிறது. சிக்கலான பிரச்சினைகளைச் சிறு பகுதிகளாகப் பிரிக்கவும், பல படிகளைக் கொண்ட தீர்வுகளைத் திட்டமிடவும், .NET-இன் நிறுவன அம்சங்களைப் பயன்படுத்திச் சிக்கலான பணிப்பாய்வுகளைச் செயல்படுத்தவும் கூடிய முகவர்களை உருவாக்கக் கற்றுக்கொள்வீர்கள்.

## ⚙️ முன்தேவைகளும் அமைப்பும்

**ஆரம்பிக்கும் சூழல்:**
- .NET 9.0 SDK அல்லது அதற்கு மேல்
- Visual Studio 2022 அல்லது C# விரிவுக்கூட்டத்துடன் VS Code
- Azure OpenAI வளத்துடன் Azure சந்தா மற்றும் மாடல் பிரிவு
- Azure CLI — `az login` உடன் உள்நுழையவும்

**தேவையான சார்புகள்:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**சூழல் கட்டமைப்பு (.env கோப்பு):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## குறியீட்டை இயக்குவது

இது .NET ஒற்றை கோப்பு பயன்பாட்டை கொண்ட பாடமாகும். இதை இயக்க:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

அல்லது dotnet run கட்டளையை பயன்படுத்துங்கள்:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## குறியீட்டின் செயல்படுத்தல்

முழு செயல்படுத்தல் `07-dotnet-agent-framework.cs` இல் கிடைக்கிறது, இதில்:

- DotNetEnv கொண்டு சூழல் கட்டமைப்பை ஏற்றுதல்
- Azure OpenAI கிளையன்டை தயார் செய்து `GetChatClient().AsAIAgent()` மூலம் AI முகவரியை உருவாக்குதல்
- JSON தொடர் வடிவத்தில் கட்டமைக்கப்பட்ட தரவுக் மாதிரிகள் (Plan மற்றும் TravelPlan) வரையறுக்கல்
- JSON திட்டத்துடன் கட்டமைக்கப்பட்ட வெளியீட்டுடன் AI முகவரியை உருவாக்குதல்
- வகை-பாதுகாக்கப்பட்ட பதில்களுடன் திட்டமிடல் கோரிக்கைகளை செயல்படுத்துதல்

## முக்கியக் கருத்துக்கள்

### வகை-பாதுகாக்கப்பட்ட மாதிரிகளுடன் கட்டமைக்கப்பட்ட திட்டமிடல்

முகவரி திட்டமிடல் வெளியீட்டின் கட்டமைப்பை C# வகுப்புகளைப் பயன்படுத்தி வரையறுக்கிறது:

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

### கட்டமைக்கப்பட்ட வெளியீடுகளுக்கான JSON திட்டம்

முகவரி TravelPlan திட்டத்துடன் பொருந்தும் பதில்களை திருப்பவும் அமைக்கப்பட்டுள்ளது:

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

### திட்டமிடல் முகவரி உத்தரவுகள்

திட்டமிடும் முகவர், பணிகளை எந்த முகவருக்கு அனுப்ப வேண்டும் என்பதற்கான வழிமுறைகளை `ChatOptions.Instructions` மூலம் பெறுகிறது. அவற்றின்படி கீழே பட்டியலிடப்பட்டுள்ள முகவர்களுக்குத் துணைப் பணிகளை ஒதுக்குகிறது.

- FlightBooking: விமானங்களை முன்பதிவு செய்து விமானத் தகவல்களை வழங்க
- HotelBooking: ஹோட்டல்களை முன்பதிவு செய்து ஹோட்டல் தகவல்களை வழங்க
- CarRental: கார்கள் வாடகைக்கு முன்பதிவு செய்து வாடகை தகவல்களை வழங்க
- ActivitiesBooking: நடவடிக்கைகள் முன்பதிவு செய்து நடவடிக்கை தகவல்களை வழங்க
- DestinationInfo: இலக்குகளைப் பற்றிய தகவல்களை வழங்க
- DefaultAgent: பொதுவான கோரிக்கைகளை கையாள

## எதிர்பார்க்கப்படும் வெளியீடு

பயணத் திட்டமிடல் கோரிக்கையுடன் முகவரியை இயக்கும்போது, அது கோரிக்கையை பகுப்பாய்வு செய்து பயனுள்ள பணி ஒதுக்கீடாக்களுடன் கட்டமைக்கப்பட்ட திட்டத்தை உருவாக்கும், இது JSON வடிவில் TravelPlan திட்டத்துக்கு ஏற்ப இருக்கும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->