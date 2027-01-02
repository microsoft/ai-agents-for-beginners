# 🔍 Udforsk Microsoft Agent Framework – grundlæggende agent (.NET)

## 📋 Læringsmål

Dette eksempel udforsker de grundlæggende begreber i Microsoft Agent Framework gennem en grundlæggende agentimplementering i .NET. Du lærer centrale agentmønstre og får en forståelse af, hvordan intelligente agenter fungerer under motorhjelmen ved hjælp af C# og .NET-økosystemet.

### Dette vil du lære

- 🏗️ **Agentarkitektur**: Forstå den grundlæggende struktur af AI-agenter i .NET
- 🛠️ **Værktøjsintegration**: Hvordan agenter bruger eksterne funktioner til at udvide deres muligheder  
- 💬 **Samtaleflow**: Håndtering af samtaler med flere turtagninger og kontekst med sessionsstyring
- 🔧 **Konfigurationsmønstre**: Bedste praksis for opsætning og administration af agenter i .NET

## 🎯 Centrale begreber

### Principper for agentiske frameworks

- **Autonomi**: Hvordan agenter træffer selvstændige beslutninger ved hjælp af .NET AI-abstraktioner
- **Reaktivitet**: Reaktion på ændringer i omgivelserne og brugerinput
- **Proaktivitet**: At tage initiativ ud fra mål og kontekst
- **Social evne**: Interaktion via naturligt sprog med agentsessioner

### Tekniske komponenter

- **AIAgent**: Central orkestrering af agenter og styring af samtaler (.NET)
- **Værktøjsfunktioner**: Udvidelse af agentens funktioner med C# metoder og attributter
- **Integration med Microsoft Foundry**: Udnyttelse af sprogmodeller via Microsoft Foundry Responses API
- **Sikker konfiguration**: Miljøbaseret administration af slutpunkter

## 🔧 Teknologistak

### Kerneteknologier

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) integration
- Azure.AI.Projects-klientmønstre
- Miljøbaseret konfiguration fra procesmiljøet

### Agentfunktioner

- Forståelse og generering af naturligt sprog
- Funktionskald og brug af værktøjer med C# attributter
- Kontekstbevidste svar med samtalesessioner
- Udvidelig arkitektur med mønstre for afhængighedsinjektion

## 📚 Sammenligning af frameworks

Dette eksempel viser Microsoft Agent Framework-tilgangen sammenlignet med andre agentiske frameworks:

| Funktion | Microsoft Agent Framework | Andre frameworks |
|---------|-------------------------|------------------|
| **Integration** | Indbygget i Microsoft-økosystemet | Varierende kompatibilitet |
| **Enkelhed** | Ren og intuitiv API | Ofte kompliceret opsætning |
| **Udvidelighed** | Nem integration af værktøjer | Afhænger af frameworket |
| **Klar til virksomheder** | Udviklet til produktion | Varierer fra framework til framework |

## 🚀 Kom godt i gang

Agenterne i dette eksempel kører i processen. De kalder projektets Responses API til modelinferens; de er ikke registrerede agentversioner i Foundry. De fastlåste SDK-pakker markerer nogle Responses- og værktøjstyper som eksperimentelle; eksemplerne tilvælger udtrykkeligt disse diagnosticeringer.

### Forudsætninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere
- Et [Azure-abonnement](https://azure.microsoft.com/free/) med et Microsoft Foundry-projekt og en modelinstallation, der understøtter Responses
- Brug [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — log ind med `az login`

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

Hvis du vil køre kodeeksemplet,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Eller ved hjælp af dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Se [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) for den komplette kode.

## 🎓 Vigtigste pointer

1. **Agentarkitektur**: Microsoft Agent Framework giver en ren, typesikker tilgang til at bygge AI-agenter i .NET
2. **Værktøjsintegration**: Funktioner, der er dekoreret med `[Description]` attributter, bliver tilgængelige værktøjer for agenten
3. **Samtalekontekst**: Sessionsstyring gør det muligt at føre samtaler med flere turtagninger og fuld kontekstforståelse
4. **Konfigurationsstyring**: Miljøvariabler og sikker håndtering af legitimationsoplysninger følger bedste praksis for .NET
5. **Microsoft Foundry Responses API**: Agenten bruger Microsoft Foundry Responses API via Azure.AI.Projects SDK

## 🔗 Yderligere ressourcer

- [Dokumentation til Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK'er](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->