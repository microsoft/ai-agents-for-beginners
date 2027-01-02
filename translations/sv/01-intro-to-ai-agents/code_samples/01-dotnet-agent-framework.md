# 🌍 AI-reseagent med Microsoft Agent Framework (.NET)

## 📋 Scenarioöversikt

Det här exemplet visar hur du kan skapa en intelligent reseplaneringsagent med Microsoft Agent Framework för .NET. Agenten kan automatiskt skapa personligt anpassade dagsutflyktsplaner för slumpmässigt valda resmål runt om i världen.

### Viktiga funktioner:

- 🎲 **Slumpmässigt val av resmål**: Använder ett anpassat verktyg för att välja semesterresmål
- 🗺️ **Intelligent reseplanering**: Skapar detaljerade resplaner dag för dag
- 🔄 **Strömning i realtid**: Stöder både omedelbara svar och strömmande svar
- 🛠️ **Integration av anpassade verktyg**: Visar hur du kan utöka agentens funktioner

## 🔧 Teknisk arkitektur

### Kärntekniker

- **Microsoft Agent Framework**: Den senaste .NET-implementeringen för utveckling av AI-agenter
- **Microsoft Foundry (Responses API)**: Använder Microsoft Foundrys Responses API för modellinferens
- **Azure Identity**: Säker inloggning via `AzureCliCredential` (`az login`)
- **Säker konfiguration**: Hantering av slutpunkter baserad på miljön

### Viktiga komponenter

1. **AIAgent**: Den centrala agentorkestreraren som hanterar konversationsflödet
2. **Anpassade verktyg**: `GetRandomDestination()` funktion som är tillgänglig för agenten
3. **Responses-klient**: Konversationsgränssnitt baserat på Microsoft Foundry Responses
4. **Stöd för strömning**: Funktioner för att generera svar i realtid

### Integrationsmönster

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Kom igång

Agenterna i det här exemplet körs i processen. De anropar projektets Responses API för modellinferens; de är inte registrerade agentversioner i Foundry. De låsta SDK-paketen markerar vissa Responses- och verktygstyper som experimentella; exemplen väljer uttryckligen att aktivera dessa diagnostikmeddelanden.

### Förutsättningar

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller senare
- En [Azure-prenumeration](https://azure.microsoft.com/free/) med ett Microsoft Foundry-projekt och en modelldistribution som stöder Responses
- Azure [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — logga in med `az login`

### Obligatoriska miljövariabler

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

### Exempelkod

Så här kör du kodexemplet,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Eller med dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Se [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) för den fullständiga koden.

## 🎓 Viktiga slutsatser

1. **Agentarkitektur**: Microsoft Agent Framework erbjuder ett tydligt, typsäkert sätt att skapa AI-agenter i .NET
2. **Verktygsintegration**: Funktioner som dekorerats med `[Description]` attribut blir tillgängliga verktyg för agenten
3. **Konfigurationshantering**: Miljövariabler och säker hantering av autentiseringsuppgifter följer bästa praxis för .NET
4. **Microsoft Foundry Responses API**: Agenten använder Microsoft Foundrys Responses API via SDK:t Azure.AI.Projects

## 🔗 Ytterligare resurser

- [Dokumentation för Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK:er](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Enfilsappar för .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->