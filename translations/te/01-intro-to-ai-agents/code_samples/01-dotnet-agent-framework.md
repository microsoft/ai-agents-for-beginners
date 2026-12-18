# 🌍 Microsoft Agent Framework‌తో AI ప్రయాణ ఏజెంట్ (.NET)

## 📋 సందర్భం యొక్క అవలోకనం

ఈ ఉదాహరణ .NET కోసం Microsoft Agent Framework‌ను ఉపయోగించి తెలివైన ప్రయాణ ప్రణాళిక ఏజెంట్‌ను ఎలా రూపొందించాలో చూపిస్తుంది. ప్రపంచవ్యాప్తంగా యాదృచ్ఛిక గమ్యస్థానాల కోసం వ్యక్తిగతీకరించిన ఒకరోజు పర్యటనల కార్యక్రమాలను ఏజెంట్ స్వయంచాలకంగా రూపొందించగలదు.

### ముఖ్య సామర్థ్యాలు:

- 🎲 **యాదృచ్ఛిక గమ్యస్థాన ఎంపిక**: విహారయాత్ర స్థలాలను ఎంచుకోవడానికి అనుకూల సాధనాన్ని ఉపయోగిస్తుంది
- 🗺️ **తెలివైన పర్యటన ప్రణాళిక**: రోజువారీ వివరాలతో కూడిన పర్యటనల కార్యక్రమాలను రూపొందిస్తుంది
- 🔄 **నిజ-సమయ స్ట్రీమింగ్**: తక్షణ మరియు స్ట్రీమింగ్ ప్రతిస్పందనలకు మద్దతు ఇస్తుంది
- 🛠️ **అనుకూల సాధనాల సమీకరణ**: ఏజెంట్ సామర్థ్యాలను ఎలా విస్తరించాలో చూపిస్తుంది

## 🔧 సాంకేతిక నిర్మాణం

### ప్రధాన సాంకేతికతలు

- **Microsoft Agent Framework**: .NETలో AI ఏజెంట్‌ల అభివృద్ధి కోసం తాజా అమలు
- **Microsoft Foundry (Responses API)**: మోడల్ ఇన్‌ఫరెన్స్ కోసం Microsoft Foundry Responses APIని ఉపయోగిస్తుంది
- **Azure Identity**: ద్వారా సురక్షిత సైన్-ఇన్ `AzureCliCredential` (`az login`)
- **సురక్షిత కాన్ఫిగరేషన్**: ఎండ్‌పాయింట్ నిర్వహణ పర్యావరణ వేరియబుల్స్ ఆధారంగా ఉంటుంది

### ప్రధాన భాగాలు

1. **AIAgent**: సంభాషణ ప్రవాహాన్ని నిర్వహించే ప్రధాన ఏజెంట్ ఆర్కెస్ట్రేటర్
2. **అనుకూల సాధనాలు**: `GetRandomDestination()` ఏజెంట్‌కు అందుబాటులో ఉండే ఫంక్షన్
3. **Responses క్లయింట్**: Microsoft Foundry Responses ఆధారిత సంభాషణ ఇంటర్‌ఫేస్
4. **స్ట్రీమింగ్ మద్దతు**: నిజ-సమయ ప్రతిస్పందనలను రూపొందించే సామర్థ్యాలు

### సమీకరణ నమూనా

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 ప్రారంభించడం

ఈ నమూనాలోని ఏజెంట్‌లు ప్రాసెస్‌లోనే నడుస్తాయి. మోడల్ ఇన్‌ఫరెన్స్ కోసం అవి ప్రాజెక్ట్ Responses APIని పిలుస్తాయి; Foundryలో నమోదైన ఏజెంట్ వెర్షన్‌లు కావు. పిన్ చేసిన SDK ప్యాకేజీలలోని కొన్ని Responses మరియు సాధన రకాలు ప్రయోగాత్మకమైనవిగా గుర్తించబడ్డాయి; ఈ ఉదాహరణలు ఆ డయాగ్నోస్టిక్‌లను స్పష్టంగా అంగీకరిస్తాయి.

### ముందస్తు అవసరాలు

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) లేదా అంతకంటే కొత్తది
- ఒక [Azure సబ్‌స్క్రిప్షన్](https://azure.microsoft.com/free/) Microsoft Foundry ప్రాజెక్ట్ మరియు Responses‌కు మద్దతిచ్చే మోడల్ డిప్లాయ్‌మెంట్‌తో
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

లేదా dotnet CLIని ఉపయోగించి:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

చూడండి [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) పూర్తి కోడ్ కోసం.

## 🎓 ముఖ్యాంశాలు

1. **ఏజెంట్ నిర్మాణం**: .NETలో AI ఏజెంట్‌లను రూపొందించడానికి Microsoft Agent Framework సరళమైన, టైప్-సురక్షిత విధానాన్ని అందిస్తుంది
2. **సాధనాల సమీకరణ**: దీనితో అలంకరించిన ఫంక్షన్‌లు `[Description]` అట్రిబ్యూట్‌లు ఏజెంట్‌కు అందుబాటులో ఉన్న సాధనాలుగా మారతాయి
3. **కాన్ఫిగరేషన్ నిర్వహణ**: పర్యావరణ వేరియబుల్స్ మరియు సురక్షిత ఆధారాల నిర్వహణ .NET ఉత్తమ పద్ధతులను అనుసరిస్తాయి
4. **Microsoft Foundry Responses API**: Azure.AI.Projects SDK ద్వారా ఏజెంట్ Microsoft Foundry Responses APIని ఉపయోగిస్తుంది

## 🔗 అదనపు వనరులు

- [Microsoft Agent Framework డాక్యుమెంటేషన్](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKలు](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->