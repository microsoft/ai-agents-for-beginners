# 🌍 AI kelionių agentas su Microsoft Agent Framework (.NET)

## 📋 Scenarijaus apžvalga

Šiame pavyzdyje parodoma, kaip naudojant Microsoft Agent Framework for .NET sukurti išmanų kelionių planavimo agentą. Agentas gali automatiškai sudaryti suasmenintus vienos dienos kelionių maršrutus į atsitiktines pasaulio vietas.

### Pagrindinės galimybės:

- 🎲 **Atsitiktinės kelionės vietos parinkimas**: naudoja pasirinktinį įrankį atostogų vietoms parinkti
- 🗺️ **Išmanus kelionės planavimas**: sudaro išsamius diena po dienos maršrutus
- 🔄 **Srautinis perdavimas realiuoju laiku**: palaiko tiek tiesioginius, tiek srautinius atsakymus
- 🛠️ **Pasirinktinių įrankių integravimas**: parodo, kaip išplėsti agento galimybes

## 🔧 Techninė architektūra

### Pagrindinės technologijos

- **Microsoft Agent Framework**: naujausia .NET realizacija, skirta AI agentams kurti
- **Microsoft Foundry (Responses API)**: modelio išvadoms generuoti naudojama Microsoft Foundry Responses API
- **Azure Identity**: saugus prisijungimas naudojant `AzureCliCredential` (`az login`)
- **Saugi konfigūracija**: galinių punktų valdymas pagal aplinką

### Pagrindiniai komponentai

1. **AIAgent**: pagrindinis agento koordinatorius, valdantis pokalbio eigą
2. **Pasirinktiniai įrankiai**: agentui pasiekiama funkcija `GetRandomDestination()`
3. **Responses klientas**: pokalbių sąsaja, pagrįsta Microsoft Foundry Responses
4. **Srautinio perdavimo palaikymas**: atsakymų generavimo realiuoju laiku galimybės

### Integravimo šablonas

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Pradžia

Šiame pavyzdyje pateikti agentai vykdomi tame pačiame procese. Modelio išvadoms generuoti jie iškviečia projekto Responses API; jie nėra Foundry užregistruotos agentų versijos. Prisegtieji SDK paketai kai kuriuos Responses ir įrankių tipus žymi kaip eksperimentinius; pavyzdžiuose aiškiai įjungiamas šių diagnostikos pranešimų rodymas.

### Būtinosios sąlygos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnė versija
- [Azure prenumerata](https://azure.microsoft.com/free/) su Microsoft Foundry projektu ir Responses palaikančiu modelio diegimu
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — prisijunkite naudodami `az login`

### Būtini aplinkos kintamieji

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

### Pavyzdinis kodas

Norėdami paleisti kodo pavyzdį,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Arba naudodami dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Visą kodą rasite čia: [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs).

## 🎓 Pagrindinės išvados

1. **Agento architektūra**: Microsoft Agent Framework suteikia aiškų ir tipų saugumą užtikrinantį būdą kurti AI agentus naudojant .NET
2. **Įrankių integravimas**: funkcijos, pažymėtos `[Description]` atributais, tampa agentui prieinamais įrankiais
3. **Konfigūracijos valdymas**: aplinkos kintamųjų naudojimas ir saugus kredencialų tvarkymas atitinka geriausią .NET praktiką
4. **Microsoft Foundry Responses API**: agentas naudoja Microsoft Foundry Responses API per Azure.AI.Projects SDK

## 🔗 Papildomi ištekliai

- [Microsoft Agent Framework dokumentacija](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET vieno failo programos](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->