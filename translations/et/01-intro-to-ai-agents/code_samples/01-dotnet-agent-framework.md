# 🌍 Tehisintellekti reisiplaneerija Microsoft Agent Frameworkiga (.NET)

## 📋 Stsenaariumi ülevaade

See näide näitab, kuidas luua Microsoft Agent Frameworki for .NET abil intelligentne reisiplaneerimise agent. Agent saab automaatselt koostada isikupärastatud ühepäevareiside marsruute juhuslikesse sihtkohtadesse üle maailma.

### Peamised võimalused:

- 🎲 **Juhusliku sihtkoha valimine**: Kasutab kohandatud tööriista puhkuse sihtkohtade valimiseks
- 🗺️ **Intelligentne reisi planeerimine**: Koostab üksikasjalikke päevapõhiseid marsruute
- 🔄 **Reaalajas voogedastus**: Toetab nii koheseid kui ka voogedastatavaid vastuseid
- 🛠️ **Kohandatud tööriistade integreerimine**: Näitab, kuidas agendi võimalusi laiendada

## 🔧 Tehniline arhitektuur

### Põhitehnoloogiad

- **Microsoft Agent Framework**: Uusim .NET-i teostus tehisintellekti agentide arendamiseks
- **Microsoft Foundry (Responses API)**: Kasutab mudeli järelduste tegemiseks Microsoft Foundry Responses API-t
- **Azure Identity**: Turvaline sisselogimine teenuse `AzureCliCredential` (`az login`)
- **Turvaline konfiguratsioon**: Keskkonnapõhine lõpp-punktide haldus

### Põhikomponendid

1. **AIAgent**: Peamine agentide orkestreerija, mis haldab vestluse kulgu
2. **Kohandatud tööriistad**: `GetRandomDestination()` funktsioon, mis on agendile saadaval
3. **Responses-klient**: Microsoft Foundry Responsesil põhinev vestlusliides
4. **Voogedastuse tugi**: Võimaldab vastuseid reaalajas genereerida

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

Selle näite agendid töötavad protsessi sees. Mudeli järelduste tegemiseks kasutavad nad projekti Responses API-t; need ei ole Foundrys registreeritud agendiversioonid. Kinnitatud SDK paketid märgivad osa Responsesi ja tööriistade tüüpe eksperimentaalseteks; näidetes lubatakse need diagnostikateated selgesõnaliselt.

### Eeltingimused

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) või uuem
- Kehtiv [Azure'i tellimus](https://azure.microsoft.com/free/) millel on Microsoft Foundry projekt ja Responses API-t toetav mudelijuurutus
- Kasutage [Azure CLI-d](https://learn.microsoft.com/cli/azure/install-azure-cli) — logige sisse käsuga `az login`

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

Või dotnet CLI-d kasutades:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Vaadake [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) täielikku koodi.

## 🎓 Peamised järeldused

1. **Agendi arhitektuur**: Microsoft Agent Framework pakub .NET-is tehisintellekti agentide loomiseks selget ja tüübikindlat lähenemist
2. **Tööriistade integreerimine**: Dekoraatoriga `[Description]` atribuudid tähistatud funktsioonid muutuvad agendi jaoks kättesaadavateks tööriistadeks
3. **Konfiguratsiooni haldamine**: Keskkonnamuutujate ja turvaliste mandaatide haldamisel järgitakse .NET-i parimaid tavasid
4. **Microsoft Foundry Responses API**: Agent kasutab Microsoft Foundry Responses API-t Azure.AI.Projects SDK kaudu

## 🔗 Lisateave

- [Microsoft Agent Frameworki dokumentatsioon](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-d](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-i ühefailirakendused](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->