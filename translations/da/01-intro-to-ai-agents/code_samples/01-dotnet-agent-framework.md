# 🌍 AI-rejseagent med Microsoft Agent Framework (.NET)

## 📋 Scenarieoversigt

Dette eksempel viser, hvordan man bygger en intelligent rejseplanlægningsagent ved hjælp af Microsoft Agent Framework til .NET. Agenten kan automatisk generere personlige dagsudflugtsplaner for tilfældige destinationer rundt om i verden.

### Vigtige funktioner:

- 🎲 **Valg af tilfældig destination**: Bruger et brugerdefineret værktøj til at vælge feriedestinationer
- 🗺️ **Intelligent rejseplanlægning**: Opretter detaljerede rejseplaner dag for dag
- 🔄 **Streaming i realtid**: Understøtter både øjeblikkelige svar og streaming-svar
- 🛠️ **Integration af brugerdefinerede værktøjer**: Viser, hvordan agentens funktioner kan udvides

## 🔧 Teknisk arkitektur

### Kerneteknologier

- **Microsoft Agent Framework**: Den nyeste .NET-implementering til udvikling af AI-agenter
- **Microsoft Foundry (Responses API)**: Bruger Microsoft Foundry Responses API til modelinferens
- **Azure Identity**: Sikker logon via `AzureCliCredential` (`az login`)
- **Sikker konfiguration**: Administration af endpoints baseret på miljøvariabler

### Nøglekomponenter

1. **AIAgent**: Den primære agentorkestrator, der håndterer samtaleforløbet
2. **Brugerdefinerede værktøjer**: `GetRandomDestination()` funktion, der er tilgængelig for agenten
3. **Responses-klient**: Samtalegrænseflade baseret på Microsoft Foundry Responses
4. **Understøttelse af streaming**: Mulighed for generering af svar i realtid

### Integrationsmønster

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Kom godt i gang

Agenterne i dette eksempel kører i processen. De kalder projektets Responses API til modelinferens; de er ikke registrerede agentversioner i Foundry. De fastlåste SDK-pakker markerer visse Responses- og værktøjstyper som eksperimentelle; eksemplerne tilvælger udtrykkeligt disse diagnostikmeddelelser.

### Forudsætninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere
- Et [Azure-abonnement](https://azure.microsoft.com/free/) med et Microsoft Foundry-projekt og en modelimplementering, der understøtter Responses
- Azure [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — log på med `az login`

### Påkrævede miljøvariabler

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

### Eksempelkode

Sådan kører du kodeeksemplet,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Eller med dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Se [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) for den komplette kode.

## 🎓 Vigtige pointer

1. **Agentarkitektur**: Microsoft Agent Framework tilbyder en enkel, typesikker tilgang til at bygge AI-agenter i .NET
2. **Værktøjsintegration**: Funktioner, der er dekoreret med `[Description]` attributter, bliver tilgængelige værktøjer for agenten
3. **Konfigurationsstyring**: Miljøvariabler og sikker håndtering af legitimationsoplysninger følger .NET's bedste praksis
4. **Microsoft Foundry Responses API**: Agenten bruger Microsoft Foundry Responses API via Azure.AI.Projects SDK

## 🔗 Yderligere ressourcer

- [Dokumentation til Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK'er](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-apps med én fil](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->