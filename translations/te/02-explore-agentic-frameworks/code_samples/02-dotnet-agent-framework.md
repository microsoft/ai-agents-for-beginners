# 🔍 Microsoft Agent Framework‌ను అన్వేషించడం - ప్రాథమిక Agent (.NET)

## 📋 అభ్యసన లక్ష్యాలు

ఈ ఉదాహరణ .NETలో ప్రాథమిక agent అమలు ద్వారా Microsoft Agent Framework యొక్క ప్రాథమిక భావనలను అన్వేషిస్తుంది. మీరు agentic నమూనాల మూల సూత్రాలను నేర్చుకుంటారు, అలాగే C# మరియు .NET ఎకోసిస్టమ్‌ను ఉపయోగించి తెలివైన agentలు అంతర్గతంగా ఎలా పనిచేస్తాయో అర్థం చేసుకుంటారు.

### మీరు ఏమి తెలుసుకుంటారు

- 🏗️ **Agent నిర్మాణం**: .NETలో AI agentల ప్రాథమిక నిర్మాణాన్ని అర్థం చేసుకోవడం
- 🛠️ **సాధనాల అనుసంధానం**: సామర్థ్యాలను విస్తరించడానికి agentలు బాహ్య ఫంక్షన్‌లను ఎలా ఉపయోగిస్తాయి  
- 💬 **సంభాషణ ప్రవాహం**: సెషన్ నిర్వహణతో బహుళ-మలుపుల సంభాషణలు మరియు సందర్భాన్ని నిర్వహించడం
- 🔧 **కాన్ఫిగరేషన్ నమూనాలు**: .NETలో agentల సెటప్ మరియు నిర్వహణకు ఉత్తమ పద్ధతులు

## 🎯 ఇందులోని ముఖ్య భావనలు

### Agentic Framework సూత్రాలు

- **స్వయంప్రతిపత్తి**: .NET AI అబ్‌స్ట్రాక్షన్‌లను ఉపయోగించి agentలు స్వతంత్రంగా నిర్ణయాలు ఎలా తీసుకుంటాయి
- **ప్రతిస్పందనాత్మకత**: పర్యావరణ మార్పులు మరియు వినియోగదారు ఇన్‌పుట్‌లకు స్పందించడం
- **చొరవ**: లక్ష్యాలు మరియు సందర్భం ఆధారంగా ముందడుగు వేయడం
- **సామాజిక సామర్థ్యం**: agent సెషన్‌లతో సహజ భాషలో పరస్పర చర్య చేయడం

### సాంకేతిక భాగాలు

- **AIAgent**: ప్రధాన agent ఆర్కెస్ట్రేషన్ మరియు సంభాషణ నిర్వహణ (.NET)
- **సాధన ఫంక్షన్‌లు**: C# మెథడ్‌లు మరియు అట్రిబ్యూట్‌లతో agent సామర్థ్యాలను విస్తరించడం
- **Microsoft Foundry అనుసంధానం**: Microsoft Foundry Responses API ద్వారా భాషా మోడళ్లను ఉపయోగించడం
- **సురక్షిత కాన్ఫిగరేషన్**: పర్యావరణ-ఆధారిత ఎండ్‌పాయింట్ నిర్వహణ

## 🔧 సాంకేతిక స్టాక్

### ప్రధాన సాంకేతికతలు

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) అనుసంధానం
- Azure.AI.Projects క్లయింట్ నమూనాలు
- ప్రాసెస్ పర్యావరణం నుండి పర్యావరణ-ఆధారిత కాన్ఫిగరేషన్

### Agent సామర్థ్యాలు

- సహజ భాషను అర్థం చేసుకోవడం మరియు రూపొందించడం
- C# అట్రిబ్యూట్‌లతో ఫంక్షన్‌లను పిలవడం మరియు సాధనాలను ఉపయోగించడం
- సంభాషణ సెషన్‌లతో సందర్భాన్ని పరిగణించే ప్రతిస్పందనలు
- డిపెండెన్సీ ఇంజెక్షన్ నమూనాలతో విస్తరించగల నిర్మాణం

## 📚 Frameworkల పోలిక

ఇతర agentic frameworkలతో పోలిస్తే Microsoft Agent Framework విధానాన్ని ఈ ఉదాహరణ చూపిస్తుంది:

| లక్షణం | Microsoft Agent Framework | ఇతర Frameworkలు |
|---------|-------------------------|------------------|
| **అనుసంధానం** | స్థానిక Microsoft ఎకోసిస్టమ్ | విభిన్న అనుకూలత |
| **సరళత** | స్పష్టమైన, సహజమైన API | తరచుగా సంక్లిష్టమైన సెటప్ |
| **విస్తరణ సామర్థ్యం** | సులభమైన సాధనాల అనుసంధానం | Frameworkపై ఆధారపడి ఉంటుంది |
| **ఎంటర్‌ప్రైజ్‌కు సిద్ధం** | ఉత్పత్తి వినియోగం కోసం నిర్మించబడింది | Frameworkను బట్టి మారుతుంది |

## 🚀 ప్రారంభించడం

ఈ నమూనాలోని agentలు ప్రాసెస్‌లోనే నడుస్తాయి. మోడల్ ఇన్‌ఫరెన్స్ కోసం అవి ప్రాజెక్ట్ Responses APIని పిలుస్తాయి; అవి Foundryలో నమోదు చేసిన agent సంస్కరణలు కావు. పిన్ చేసిన SDK ప్యాకేజీల్లోని కొన్ని Responses మరియు సాధన రకాలు ప్రయోగాత్మకమైనవిగా గుర్తించబడ్డాయి; ఉదాహరణలు ఆ డయాగ్నోస్టిక్‌లను స్పష్టంగా అనుమతిస్తాయి.

### ముందస్తు అవసరాలు

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) లేదా అంతకంటే కొత్తది
- Microsoft Foundry ప్రాజెక్ట్ మరియు Responses‌కు మద్దతు ఇచ్చే మోడల్ డిప్లాయ్‌మెంట్ ఉన్న [Azure సబ్‌స్క్రిప్షన్](https://azure.microsoft.com/free/)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login`తో సైన్ ఇన్ చేయండి

### అవసరమైన పర్యావరణ వేరియబుల్‌లు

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

లేదా dotnet CLIని ఉపయోగించి:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

పూర్తి కోడ్ కోసం [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) చూడండి.

## 🎓 ముఖ్యాంశాలు

1. **Agent నిర్మాణం**: Microsoft Agent Framework .NETలో AI agentలను నిర్మించడానికి స్పష్టమైన, టైప్-సురక్షితమైన విధానాన్ని అందిస్తుంది
2. **సాధనాల అనుసంధానం**: `[Description]` అట్రిబ్యూట్‌లతో అలంకరించిన ఫంక్షన్‌లు agentకు అందుబాటులో ఉన్న సాధనాలుగా మారతాయి
3. **సంభాషణ సందర్భం**: సెషన్ నిర్వహణ పూర్తి సందర్భ అవగాహనతో బహుళ-మలుపుల సంభాషణలను సాధ్యం చేస్తుంది
4. **కాన్ఫిగరేషన్ నిర్వహణ**: పర్యావరణ వేరియబుల్‌లు మరియు సురక్షిత ఆధారాల నిర్వహణ .NET ఉత్తమ పద్ధతులను అనుసరిస్తాయి
5. **Microsoft Foundry Responses API**: Azure.AI.Projects SDK ద్వారా agent Microsoft Foundry Responses APIని ఉపయోగిస్తుంది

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