# 🎯 Microsoft Foundryతో ప్రణాళిక మరియు డిజైన్ నమూనాలు (Responses API) (.NET)

## 📋 అభ్యాస లక్ష్యాలు

ఈ నోట్‌బుక్, Microsoft Foundryతో .NETలో Microsoft Agent Frameworkను ఉపయోగించి తెలివైన ఏజెంట్లను నిర్మించడానికి ఎంటర్‌ప్రైజ్-స్థాయి ప్రణాళిక మరియు డిజైన్ నమూనాలను ప్రదర్శిస్తుంది (Responses API). సంక్లిష్ట సమస్యలను విడగొట్టి, బహుళ-దశల పరిష్కారాలను రూపొందించి, .NET ఎంటర్‌ప్రైజ్ ఫీచర్‌లతో అధునాతన వర్క్‌ఫ్లోలను అమలు చేయగల ఏజెంట్లను ఎలా సృష్టించాలో మీరు నేర్చుకుంటారు.

## ⚙️ ముందస్తు అవసరాలు మరియు సెటప్

ఈ నమూనాలోని ఏజెంట్లు ప్రాసెస్‌లోనే నడుస్తాయి. మోడల్ ఇన్‌ఫరెన్స్ కోసం అవి ప్రాజెక్ట్ Responses APIని పిలుస్తాయి; అవి Foundryలో నమోదు చేసిన ఏజెంట్ వెర్షన్‌లు కావు. పిన్ చేసిన SDK ప్యాకేజీల్లోని కొన్ని Responses మరియు tool రకాలు ప్రయోగాత్మకమైనవిగా గుర్తించబడ్డాయి; ఉదాహరణలు ఆ డయాగ్నస్టిక్‌లను స్పష్టంగా అనుమతిస్తాయి.

**అభివృద్ధి వాతావరణం:**
- .NET 10 SDK లేదా అంతకంటే కొత్తది
- .NET 10కు మద్దతుతో Visual Studio లేదా C# ఎక్స్‌టెన్షన్‌తో
- Microsoft Foundry ప్రాజెక్ట్ మరియు Responsesకు మద్దతిచ్చే మోడల్ డిప్లాయ్‌మెంట్ ఉన్న Azure సబ్‌స్క్రిప్షన్
- Azure CLI — దీనితో సైన్ ఇన్ చేయండి `az login`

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

## కోడ్‌ను అమలు చేయడం

ఈ పాఠంలో .NET Single File App అమలు ఉంది. దీన్ని అమలు చేయడానికి:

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

పూర్తి అమలు ఇక్కడ అందుబాటులో ఉంది `07-dotnet-agent-framework.cs`, ఇది వీటిని ప్రదర్శిస్తుంది:

- DotNetEnvతో పర్యావరణ కాన్ఫిగరేషన్‌ను లోడ్ చేయడం
- Microsoft Foundry క్లయింట్‌ను కాన్ఫిగర్ చేసి, దీన్ని ఉపయోగించి AI ఏజెంట్‌ను సృష్టించడం `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- నిర్మిత డేటా మోడళ్లను నిర్వచించడం (Plan మరియు TravelPlan) JSON సీరియలైజేషన్‌తో
- JSON schemaను ఉపయోగించి నిర్మిత అవుట్‌పుట్‌తో AI ఏజెంట్‌ను సృష్టించడం
- రకం-సురక్షిత ప్రతిస్పందనలతో ప్రణాళిక అభ్యర్థనలను అమలు చేయడం

## ముఖ్య భావనలు

### రకం-సురక్షిత మోడళ్లతో నిర్మిత ప్రణాళిక

ఏజెంట్ C# # తరగతులను ఉపయోగించి ప్రణాళిక అవుట్‌పుట్‌ల నిర్మాణాన్ని నిర్వచిస్తుంది:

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

### నిర్మిత అవుట్‌పుట్‌ల కోసం JSON Schema

TravelPlan స్కీమాకు సరిపడే ప్రతిస్పందనలను అందించేలా ఏజెంట్ కాన్ఫిగర్ చేయబడింది:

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

క్రింది ఏజెంట్లకు ఉపపనులను కేటాయించడానికి ప్లానర్ తన రూటింగ్ సూచనలను `ChatOptions.Instructions` ద్వారా స్వీకరిస్తుంది.

- FlightBooking: విమానాలను బుక్ చేయడానికి, విమానాల గురించి సమాచారం అందించడానికి
- HotelBooking: హోటళ్లను బుక్ చేయడానికి, హోటళ్ల గురించి సమాచారం అందించడానికి
- CarRental: కార్లను బుక్ చేయడానికి, కారు అద్దె గురించి సమాచారం అందించడానికి
- ActivitiesBooking: కార్యకలాపాలను బుక్ చేయడానికి, వాటి గురించి సమాచారం అందించడానికి
- DestinationInfo: గమ్యస్థానాల గురించి సమాచారం అందించడానికి
- DefaultAgent: సాధారణ అభ్యర్థనలను నిర్వహించడానికి

## ఆశించబడే అవుట్‌పుట్

ప్రయాణ ప్రణాళిక అభ్యర్థనతో ఏజెంట్‌ను అమలు చేసినప్పుడు, అది అభ్యర్థనను విశ్లేషించి, ప్రత్యేక ఏజెంట్లకు తగిన పనులను కేటాయించే నిర్మిత ప్రణాళికను రూపొందిస్తుంది. ఈ ప్రణాళిక TravelPlan స్కీమాకు అనుగుణంగా JSONగా ఫార్మాట్ చేయబడుతుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->