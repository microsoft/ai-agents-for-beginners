# 🌍 Microsoft Agent Framework‌తో AI ట్రావెల్ ఏజెంట్ (.NET)

## 📋 సందర్భం యొక్క అవలోకనం

ఈ ఉదాహరణ .NET కోసం Microsoft Agent Framework‌ను ఉపయోగించి తెలివైన ప్రయాణ ప్రణాళిక ఏజెంట్‌ను ఎలా రూపొందించాలో చూపిస్తుంది. ప్రపంచవ్యాప్తంగా యాదృచ్ఛిక గమ్యస్థానాల కోసం వ్యక్తిగతీకరించిన ఒకరోజు పర్యటనల ప్రణాళికలను ఏజెంట్ స్వయంచాలకంగా రూపొందించగలదు.

### ముఖ్య సామర్థ్యాలు:

- 🎲 **యాదృచ్ఛిక గమ్యస్థాన ఎంపిక**: విహారయాత్ర స్థలాలను ఎంచుకోవడానికి అనుకూల సాధనాన్ని ఉపయోగిస్తుంది
- 🗺️ **తెలివైన పర్యటన ప్రణాళిక**: రోజువారీ వివరాలతో కూడిన పర్యటన ప్రణాళికలను రూపొందిస్తుంది
- 🔄 **నిజ-సమయ స్ట్రీమింగ్**: తక్షణ మరియు స్ట్రీమింగ్ ప్రతిస్పందనలకు మద్దతు ఇస్తుంది
- 🛠️ **అనుకూల సాధన అనుసంధానం**: ఏజెంట్ సామర్థ్యాలను ఎలా విస్తరించాలో చూపిస్తుంది

## 🔧 సాంకేతిక నిర్మాణం

### ప్రధాన సాంకేతికతలు

- **Microsoft Agent Framework**: AI ఏజెంట్ అభివృద్ధి కోసం తాజా .NET అమలు
- **Microsoft Foundry (Responses API)**: మోడల్ ఇన్‌ఫరెన్స్ కోసం Microsoft Foundry Responses APIని ఉపయోగిస్తుంది
- **Azure Identity**: ద్వారా సురక్షితంగా సైన్ ఇన్ చేయండి `AzureCliCredential` (`az login`)
- **సురక్షిత కాన్ఫిగరేషన్**: పర్యావరణ-ఆధారిత ఎండ్‌పాయింట్ నిర్వహణ

### ప్రధాన భాగాలు

1. **AIAgent**: సంభాషణ ప్రవాహాన్ని నిర్వహించే ప్రధాన ఏజెంట్ ఆర్కెస్ట్రేటర్
2. **అనుకూల సాధనాలు**: `GetRandomDestination()` ఏజెంట్‌కు అందుబాటులో ఉండే ఫంక్షన్
3. **Responses క్లయింట్**: Microsoft Foundry Responses ఆధారిత సంభాషణ ఇంటర్‌ఫేస్
4. **స్ట్రీమింగ్ మద్దతు**: నిజ-సమయ ప్రతిస్పందనల ఉత్పత్తి సామర్థ్యాలు

### అనుసంధాన నమూనా

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 ప్రారంభించడం

ఈ నమూనాలోని ఏజెంట్లు ప్రాసెస్‌లోనే నడుస్తాయి. మోడల్ ఇన్‌ఫరెన్స్ కోసం అవి ప్రాజెక్ట్ Responses APIని పిలుస్తాయి; Foundryలో నమోదు చేయబడిన ఏజెంట్ వెర్షన్లు కావు. పిన్ చేసిన SDK ప్యాకేజీల్లోని కొన్ని Responses మరియు సాధన రకాలు ప్రయోగాత్మకమైనవిగా గుర్తించబడ్డాయి; ఈ ఉదాహరణలు ఆ నిర్ధారణల కోసం స్పష్టంగా అనుమతి ఇస్తాయి.

### అవసరాలు

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) లేదా అంతకంటే పై వెర్షన్
- ఒక [Azure సబ్‌స్క్రిప్షన్](https://azure.microsoft.com/free/) Microsoft Foundry ప్రాజెక్ట్ మరియు Responses‌కు మద్దతు ఇచ్చే మోడల్ డిప్లాయ్‌మెంట్‌తో
- ఈ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — దీనితో సైన్ ఇన్ చేయండి `az login`

### అవసరమైన పర్యావరణ వేరియబుల్స్

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### నమూనా కోడ్

కోడ్ ఉదాహరణను అమలు చేయడానికి,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

లేదా dotnet CLI ఉపయోగించి:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

చూడండి [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) పూర్తి కోడ్ కోసం.

## 🎓 ముఖ్యమైన అంశాలు

1. **ఏజెంట్ నిర్మాణం**: Microsoft Agent Framework .NETలో AI ఏజెంట్లను రూపొందించడానికి స్పష్టమైన, టైప్-సురక్షిత విధానాన్ని అందిస్తుంది
2. **సాధన అనుసంధానం**: దీనితో అలంకరించిన ఫంక్షన్లు `[Description]` లక్షణాలు ఏజెంట్‌కు అందుబాటులో ఉండే సాధనాలుగా మారతాయి
3. **కాన్ఫిగరేషన్ నిర్వహణ**: .NET ఉత్తమ పద్ధతులను అనుసరించి పర్యావరణ వేరియబుల్స్ మరియు సురక్షిత ఆధారాల నిర్వహణ జరుగుతుంది
4. **Microsoft Foundry Responses API**: Azure.AI.Projects SDK ద్వారా ఏజెంట్ Microsoft Foundry Responses APIని ఉపయోగిస్తుంది

## 🔗 అదనపు వనరులు

- [Microsoft Agent Framework డాక్యుమెంటేషన్](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKలు](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET సింగిల్ ఫైల్ యాప్‌లు](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->