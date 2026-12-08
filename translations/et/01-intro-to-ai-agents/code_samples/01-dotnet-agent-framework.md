# 🌍 Microsoft Agent Frameworki (.NET) kasutav tehisintellektiga reisiagent

## 📋 Stsenaariumi ülevaade

See näide näitab, kuidas luua Microsoft Agent Frameworki .NET-i versiooni abil nutikas reisiplaneerimise agent. Agent saab automaatselt koostada isikupärastatud ühepäevareise juhuslikesse sihtkohtadesse üle maailma.

### Peamised võimalused:

- 🎲 **Juhusliku sihtkoha valimine**: kasutab puhkusekohtade valimiseks kohandatud tööriista
- 🗺️ **Nutikas reisiplaneerimine**: koostab üksikasjalikud päevapõhised reisikavad
- 🔄 **Reaalajas voogedastus**: toetab nii viivitamatuid kui ka voogedastatavaid vastuseid
- 🛠️ **Kohandatud tööriistade integreerimine**: näitab, kuidas agendi võimalusi laiendada

## 🔧 Tehniline arhitektuur

### Põhitehnoloogiad

- **Microsoft Agent Framework**: uusim .NET-i teostus tehisintellektiagentide arendamiseks
- **Microsoft Foundry (Responses API)**: kasutab mudeli järelduste tegemiseks Microsoft Foundry Responses API-t
- **Azure Identity**: turvaline sisselogimine `AzureCliCredential` kaudu (`az login`)
- **Turvaline konfiguratsioon**: keskkonnapõhine lõpp-punktide haldus

### Põhikomponendid

1. **AIAgent**: peamine agentide orkestreerija, mis haldab vestluse kulgu
2. **Kohandatud tööriistad**: agendile kättesaadav funktsioon `GetRandomDestination()`
3. **Responses Client**: Microsoft Foundry Responsesil põhinev vestlusliides
4. **Voogedastuse tugi**: reaalajas vastuste genereerimise võimalused

### Integreerimismuster

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Alustamine

Selle näite agendid töötavad protsessi sees. Mudeli järelduste tegemiseks kasutavad nad projekti Responses API-t; need pole Foundrys registreeritud agendiversioonid. Kinnitatud SDK paketid märgivad mõned Responses'i ja tööriistade tüübid eksperimentaalseteks; näidetes lubatakse need diagnostikateated selgesõnaliselt.

### Eeltingimused

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem
- [Azure'i tellimus](https://azure.microsoft.com/free/), millel on Microsoft Foundry projekt ja Responses API-t toetav mudelijuurutus
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — logige sisse käsuga `az login`

### Nõutavad keskkonnamuutujad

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

### Näidiskood

Koodinäite käivitamiseks

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Või kasutades dotnet CLI-t:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Täieliku koodi leiate failist [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Peamised järeldused

1. **Agendi arhitektuur**: Microsoft Agent Framework pakub puhast ja tüübikindlat lähenemist tehisintellektiagentide loomisele .NET-is
2. **Tööriistade integreerimine**: atribuutidega `[Description]` kaunistatud funktsioonid muutuvad agendile kättesaadavateks tööriistadeks
3. **Konfiguratsiooni haldamine**: keskkonnamuutujate kasutamine ja mandaatide turvaline käsitlemine järgivad .NET-i parimaid tavasid
4. **Microsoft Foundry Responses API**: agent kasutab Microsoft Foundry Responses API-t Azure.AI.Projects SDK kaudu

## 🔗 Lisateabeallikad

- [Microsoft Agent Frameworki dokumentatsioon](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-d](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-i ühe failiga rakendused](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->