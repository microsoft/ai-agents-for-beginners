# 🌍 AI-reiseagent med Microsoft Agent Framework (.NET)

## 📋 Scenariooversikt

Dette eksemplet viser hvordan du bygger en intelligent reiseplanleggingsagent ved hjelp av Microsoft Agent Framework for .NET. Agenten kan automatisk generere personlige reiseruter for dagsturer til tilfeldige reisemål rundt om i verden.

### Viktige funksjoner:

- 🎲 **Valg av tilfeldig reisemål**: Bruker et tilpasset verktøy til å velge feriesteder
- 🗺️ **Intelligent reiseplanlegging**: Lager detaljerte reiseruter dag for dag
- 🔄 **Strømming i sanntid**: Støtter både umiddelbare svar og strømmende svar
- 🛠️ **Integrasjon av tilpassede verktøy**: Viser hvordan du kan utvide agentens funksjoner

## 🔧 Teknisk arkitektur

### Kjerneteknologier

- **Microsoft Agent Framework**: Den nyeste .NET-implementasjonen for utvikling av AI-agenter
- **Microsoft Foundry (Responses API)**: Bruker Microsoft Foundry Responses API til modellinferens
- **Azure Identity**: Sikker pålogging via `AzureCliCredential` (`az login`)
- **Sikker konfigurasjon**: Miljøbasert håndtering av endepunkter

### Viktige komponenter

1. **AIAgent**: Hovedorkestratoren for agenten som håndterer samtaleflyten
2. **Tilpassede verktøy**: `GetRandomDestination()`-funksjon som er tilgjengelig for agenten
3. **Responses-klient**: Samtalegrensesnitt basert på Microsoft Foundry Responses
4. **Støtte for strømming**: Mulighet for å generere svar i sanntid

### Integrasjonsmønster

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Kom i gang

Agentene i dette eksemplet kjører i prosessen. De kaller prosjektets Responses API for modellinferens; de er ikke registrerte agentversjoner i Foundry. De fastlåste SDK-pakkene merker noen Responses- og verktøytyper som eksperimentelle; eksemplene aktiverer eksplisitt disse diagnostikkmeldingene.

### Forutsetninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere
- Et [Azure-abonnement](https://azure.microsoft.com/free/) med et Microsoft Foundry-prosjekt og en modelldistribusjon som støtter Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — logg på med `az login`

### Nødvendige miljøvariabler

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

Slik kjører du kodeeksemplet:

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Eller ved hjelp av dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Se [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) for den fullstendige koden.

## 🎓 Viktige læringspunkter

1. **Agentarkitektur**: Microsoft Agent Framework gir en ryddig, typesikker tilnærming til å bygge AI-agenter i .NET
2. **Verktøyintegrasjon**: Funksjoner dekorert med `[Description]`-attributter blir tilgjengelige verktøy for agenten
3. **Konfigurasjonsadministrasjon**: Miljøvariabler og sikker håndtering av legitimasjon følger anbefalte fremgangsmåter for .NET
4. **Microsoft Foundry Responses API**: Agenten bruker Microsoft Foundry Responses API gjennom Azure.AI.Projects SDK

## 🔗 Flere ressurser

- [Dokumentasjon for Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-er](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-apper med én fil](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->