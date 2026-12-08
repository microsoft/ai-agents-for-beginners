# 🎯 Microsoft Foundry (Responses API)తో ప్రణాళిక మరియు డిజైన్ నమూనాలు (.NET)

## 📋 అభ్యాస లక్ష్యాలు

ఈ నోట్‌బుక్, Microsoft Foundry (Responses API)తో .NETలో Microsoft Agent Framework ఉపయోగించి తెలివైన ఏజెంట్లను రూపొందించడానికి ఎంటర్‌ప్రైజ్-స్థాయి ప్రణాళిక మరియు డిజైన్ నమూనాలను ప్రదర్శిస్తుంది. సంక్లిష్ట సమస్యలను విభజించి, బహుళ-దశల పరిష్కారాలను ప్రణాళిక చేసి, .NET ఎంటర్‌ప్రైజ్ ఫీచర్‌లతో అధునాతన వర్క్‌ఫ్లోలను అమలు చేయగల ఏజెంట్లను ఎలా సృష్టించాలో మీరు నేర్చుకుంటారు.

## ⚙️ ముందస్తు అవసరాలు మరియు సెటప్

ఈ నమూనాలోని ఏజెంట్లు ప్రాసెస్‌లోనే నడుస్తాయి. మోడల్ ఇన్‌ఫరెన్స్ కోసం అవి ప్రాజెక్ట్ Responses APIని పిలుస్తాయి; అవి Foundryలో నమోదు చేయబడిన ఏజెంట్ వెర్షన్‌లు కావు. పిన్ చేసిన SDK ప్యాకేజీలలోని కొన్ని Responses మరియు టూల్ రకాలు ప్రయోగాత్మకమైనవిగా గుర్తించబడ్డాయి; ఉదాహరణలు ఆ డయాగ్నస్టిక్‌లకు స్పష్టంగా అనుమతిస్తాయి.

**డెవలప్‌మెంట్ వాతావరణం:**
- .NET 10 SDK లేదా అంతకంటే ఎక్కువ
- .NET 10 మద్దతుతో Visual Studio లేదా C# ఎక్స్‌టెన్షన్‌తో VS Code
- Microsoft Foundry ప్రాజెక్ట్ మరియు Responses-సామర్థ్యం గల మోడల్ డిప్లాయ్‌మెంట్ ఉన్న Azure సబ్‌స్క్రిప్షన్
- Azure CLI — `az login`తో సైన్ ఇన్ చేయండి

**అవసరమైన డిపెండెన్సీలు:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**పర్యావరణ కాన్ఫిగరేషన్ (.env ఫైల్):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## కోడ్‌ను నడపడం

ఈ పాఠంలో .NET సింగిల్ ఫైల్ యాప్ అమలు ఉంది. దీన్ని నడపడానికి:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

లేదా dotnet run కమాండ్‌ను ఉపయోగించండి:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## కోడ్ అమలు

పూర్తి అమలు `07-dotnet-agent-framework.cs`లో అందుబాటులో ఉంది; ఇది వీటిని ప్రదర్శిస్తుంది:

- DotNetEnvతో పర్యావరణ కాన్ఫిగరేషన్‌ను లోడ్ చేయడం
- Microsoft Foundry క్లయింట్‌ను కాన్ఫిగర్ చేసి, `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` ఉపయోగించి AI ఏజెంట్‌ను సృష్టించడం
- JSON సీరియలైజేషన్‌తో నిర్మిత డేటా మోడళ్లను (Plan మరియు TravelPlan) నిర్వచించడం
- JSON స్కీమాను ఉపయోగించి నిర్మిత అవుట్‌పుట్‌తో AI ఏజెంట్‌ను సృష్టించడం
- టైప్-సేఫ్ ప్రతిస్పందనలతో ప్రణాళిక అభ్యర్థనలను అమలు చేయడం

## ముఖ్య భావనలు

### టైప్-సేఫ్ మోడళ్లతో నిర్మిత ప్రణాళిక

ప్రణాళిక అవుట్‌పుట్‌ల నిర్మాణాన్ని నిర్వచించడానికి ఏజెంట్ C# క్లాస్‌లను ఉపయోగిస్తుంది:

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

### నిర్మిత అవుట్‌పుట్‌ల కోసం JSON స్కీమా

TravelPlan స్కీమాకు సరిపోలే ప్రతిస్పందనలను అందించేలా ఏజెంట్ కాన్ఫిగర్ చేయబడింది:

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

### ప్రణాళిక ఏజెంట్ సూచనలు

ప్రణాళిక ఏజెంట్ తన రూటింగ్ సూచనలను `ChatOptions.Instructions` ద్వారా స్వీకరిస్తుంది; వాటిని ఉపయోగించి కింద జాబితా చేసిన ఏజెంట్లకు ఉప-పనులను కేటాయిస్తుంది.

- FlightBooking: విమానాలను బుక్ చేయడానికి మరియు విమాన సమాచారం అందించడానికి
- HotelBooking: హోటళ్లను బుక్ చేయడానికి మరియు హోటల్ సమాచారం అందించడానికి
- CarRental: కార్లను బుక్ చేయడానికి మరియు కారు అద్దె సమాచారం అందించడానికి
- ActivitiesBooking: కార్యకలాపాలను బుక్ చేయడానికి మరియు కార్యకలాపాల సమాచారం అందించడానికి
- DestinationInfo: గమ్యస్థానాల గురించి సమాచారం అందించడానికి
- DefaultAgent: సాధారణ అభ్యర్థనలను నిర్వహించడానికి

## ఆశించదగిన అవుట్‌పుట్

ప్రయాణ ప్రణాళిక అభ్యర్థనతో ఏజెంట్‌ను నడిపినప్పుడు, అది అభ్యర్థనను విశ్లేషించి, ప్రత్యేక ఏజెంట్లకు తగిన పనులను కేటాయించే నిర్మిత ప్రణాళికను రూపొందిస్తుంది; అది TravelPlan స్కీమాకు అనుగుణమైన JSON రూపంలో ఉంటుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->