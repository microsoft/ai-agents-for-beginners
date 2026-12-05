# 🎯 Azure OpenAI (Responses API) తో ప్లానింగ్ & డిజైన్ ప్యాటర్న్స్ (.NET)

## 📋 నేర్చుకునే లక్ష్యాలు

ఈ నోట్బుక్ .NET లో Microsoft Agent Framework ఉపయోగించి Azure OpenAI (Responses API) తో తెలివైన ఏజెంట్లను నిర్మించడంలో ఎంటర్‌ప్రైజ్ స్థాయి ప్లానింగ్ మరియు డిజైన్ ప్యాటర్న్లను చూపిస్తుంది. మీరు కఠినమైన సమస్యలను విరగడచేయగలిగే, బహుళ-దశల పరిష్కారాలను ప్రణాళిక చేయగలిగే మరియు .NET యొక్క ఎంటర్‌ప్రైజ్ ఫీచర్లతో సున్నితమైన వర్క్‌ఫ్లోలను అమలు చేయగలిగే ఏజెంట్లను సృష్టించడం నేర్చుకుంటారు.

## ⚙️ ముందస్తు అవసరాలు & సెటప్

**డెవలప్మెంట్ వాతావరణం:**
- .NET 9.0 SDK లేదా అంతకంటే పై
- Visual Studio 2022 లేదా C# ఎక్స్టెన్షన్ ఉన్న VS Code
- Azure OpenAI వనరుతో Azure సబ్‌స్క్రిప్షన్ మరియు మోడల్ డిప్లాయ్‌మెంట్
- Azure CLI — తో సైన్ ఇన్ చేయండి `az login`

**అవసరమైన డిపెండెన్సీలు:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**వాతావరణ కాంఫిగరేషన్ (.env ఫైలు):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## కోడ్ నడిపించడం

ఈ పాఠం ఒక .NET సింగిల్ ఫైల్ యాప్ అమలు చూపిస్తుంది. దాన్ని నడపడానికి:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

లేదా dotnet run కమాండ్ ఉపయోగించండి:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## కోడ్ అమలు

పూర్తి అమలు `07-dotnet-agent-framework.cs` లో అందుబాటులో ఉంది, ఇది చూపిస్తుంది:

- DotNetEnv తో వాతావరణ కాంఫిగరేషన్ లోడ్ చేయడం
- Azure OpenAI క్లయింట్‌ను కాంఫిగర్ చేసి `GetChatClient().AsAIAgent()` ఉపయోగించి ఎఐ ఏజెంట్ సృష్టించడం
- JSON సీరియలైజేషన్ తో నిర్మాణాత్మక డేటా మోడళ్లను నిర్వచించడం (Plan మరియు TravelPlan)
- JSON స్కీమ్ ఉపయోగించి నిర్మాణాత్మక అవుట్పుట్‌తో ఎఐ ఏజెంట్ సృష్టించడం
- టైప్-సేఫ్ ప్రతిస్పందనలతో ప్లానింగ్ అభ్యర్థనలను అమలు చేయడం

## ముఖ్యమైన ఆలోచనలు

### టైప్-సేఫ్ మోడళ్లతో నిర్మాణాత్మక ప్లానింగ్

ఏజెంట్ ప్లానింగ్ అవుట్పుట్‌లు సృష్టించడానికి C# తరగతులను ఉపయోగిస్తుంది:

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

### నిర్మాణాత్మక అవుట్పుట్‌ల కోసం JSON స్కీమ్

ఏజెంట్ TravelPlan స్కీమాకు సరిపోలే ప్రతిస్పందనలను తిరిగి ఇచ్చేందుకు కాంఫిగర్ చేయబడింది:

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

### ప్లానింగ్ ఏజెంట్ సూచనాలు

ప్లానర్ కి దాని రౌటింగ్ సూచనలను `ChatOptions.Instructions` ద్వారా అందిస్తారు మరియు అవి క్రింద పొంద ప్రదేశ్ ఏజెంట్లకు ఉపకార్యాలు అనుక్రమించాలని ఉపయోగిస్తారు.

- FlightBooking: విమానాలు బుక్ చేయడం మరియు విమాన సమాచారం అందించడం కోసం
- HotelBooking: హోటల్స్ బుక్ చేయడం మరియు హోటల్ సమాచారం అందించడం కోసం
- CarRental: కార్లు బుక్ చేయడం మరియు కార్ల రిజర్వేషన్ సమాచారం అందించడం కోసం
- ActivitiesBooking: కార్యకలాపాలు బుక్ చేయడం మరియు కార్యకలాప సమాచారం అందించడం కోసం
- DestinationInfo: గమ్య స్థలాల గురించి సమాచారం అందించడం కోసం
- DefaultAgent: సాధారణ అభ్యర్థనలను నిర్వహించటం కోసం

## అంచనావేసిన అవుట్పుట్

మీరు ట్రావెల్ ప్లానింగ్ అభ్యర్థనతో ఏజెంట్ నడిపిస్తే, అది ఆ అభ్యర్థనను విశ్లేషించి, TravelPlan స్కీమాకు అనుగుణంగా JSONలో సరిపోయే ప్రత్యేక ఏజెంట్లకు కేటాయించిన అనుకూలమైన టాస్క్‌లు కలిగిన నిర్మాణాత్మక ప్రణాళికను రూపొందిస్తుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->