# 🌍 Kelionių agentas su Microsoft Agent Framework (.NET)

## 📋 Scenarijaus apžvalga

Šiame pavyzdyje parodoma, kaip naudojant Microsoft Agent Framework for .NET sukurti išmanų kelionių planavimo agentą. Agentas gali automatiškai sudaryti suasmenintus vienos dienos kelionių maršrutus į atsitiktinai parinktas vietas visame pasaulyje.

### Pagrindinės galimybės:

- 🎲 **Atsitiktinės kelionės vietos parinkimas**: Naudojamas pasirinktinis įrankis atostogų vietoms parinkti
- 🗺️ **Išmanus kelionės planavimas**: Sudaromi išsamūs kiekvienos dienos maršrutai
- 🔄 **Srautinis atsakymų teikimas realiuoju laiku**: Palaikomi tiek momentiniai, tiek srautiniai atsakymai
- 🛠️ **Pasirinktinių įrankių integravimas**: Parodoma, kaip išplėsti agento galimybes

## 🔧 Techninė architektūra

### Pagrindinės technologijos

- **Microsoft Agent Framework**: Naujausia .NET realizacija, skirta DI agentams kurti
- **Microsoft Foundry (Responses API)**: Modelio išvadoms gauti naudojama Microsoft Foundry Responses API
- **Azure Identity**: Saugus prisijungimas naudojant `AzureCliCredential` (`az login`)
- **Saugi konfigūracija**: Galinių punktų valdymas pagal aplinką

### Pagrindiniai komponentai

1. **AIAgent**: Pagrindinis agentų orkestratorius, valdantis pokalbio eigą
2. **Pasirinktiniai įrankiai**: `GetRandomDestination()` agentui prieinama funkcija
3. **Responses klientas**: Pokalbio sąsaja, pagrįsta Microsoft Foundry Responses
4. **Srautinis atsakymų teikimas**: Galimybė generuoti atsakymus realiuoju laiku

### Integravimo šablonas

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Darbo pradžia

Šiame pavyzdyje agentai veikia tame pačiame procese. Modelio išvadoms gauti jie iškviečia projekto Responses API; tai nėra Foundry užregistruotos agentų versijos. Kai kurie prisegtų SDK paketų Responses ir įrankių tipai pažymėti kaip eksperimentiniai; pavyzdžiuose aiškiai įjungiama šių diagnostikos pranešimų išimtis.

### Būtinosios sąlygos

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) arba naujesnė versija
- Turėkite [Azure prenumeratą](https://azure.microsoft.com/free/) su Microsoft Foundry projektu ir Responses palaikančiu modelio dieginiu
- Naudokite [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) – prisijunkite naudodami `az login`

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

arba naudodami dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Žr. [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) visą kodą.

## 🎓 Pagrindinės išvados

1. **Agento architektūra**: Microsoft Agent Framework suteikia aiškų, tipų sauga pagrįstą būdą kurti DI agentus .NET aplinkoje
2. **Įrankių integravimas**: Funkcijos su dekoratoriumi `[Description]` atributais tampa agentui prieinamais įrankiais
3. **Konfigūracijos valdymas**: Aplinkos kintamieji ir saugus kredencialų tvarkymas atitinka geriausią .NET praktiką
4. **Microsoft Foundry Responses API**: Agentas naudoja Microsoft Foundry Responses API per Azure.AI.Projects SDK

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