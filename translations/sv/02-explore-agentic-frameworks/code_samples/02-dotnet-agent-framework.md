# 🔍 Utforska Microsoft Agent Framework – grundläggande agent (.NET)

## 📋 Lärandemål

I det här exemplet utforskar vi de grundläggande koncepten i Microsoft Agent Framework genom en enkel agentimplementation i .NET. Du får lära dig centrala agentmönster och förstå hur intelligenta agenter fungerar under huven med C# och .NET-ekosystemet.

### Det här får du upptäcka

- 🏗️ **Agentarkitektur**: Förstå den grundläggande strukturen hos AI-agenter i .NET
- 🛠️ **Verktygsintegration**: Hur agenter använder externa funktioner för att utöka sina möjligheter  
- 💬 **Konversationsflöde**: Hantera konversationer med flera turer och kontext med sessionshantering
- 🔧 **Konfigurationsmönster**: Bästa praxis för konfiguration och hantering av agenter i .NET

## 🎯 Viktiga begrepp som behandlas

### Principer för agentramverk

- **Autonomi**: Hur agenter fattar självständiga beslut med hjälp av AI-abstraktioner i .NET
- **Reaktivitet**: Reagera på förändringar i omgivningen och användarinmatning
- **Proaktivitet**: Ta initiativ utifrån mål och kontext
- **Social förmåga**: Interagera via naturligt språk med agentsessioner

### Tekniska komponenter

- **AIAgent**: Grundläggande agentorkestrering och konversationshantering (.NET)
- **Verktygsfunktioner**: Utöka agentens möjligheter med C#-metoder och attribut
- **Microsoft Foundry-integration**: Utnyttja språkmodeller via Microsoft Foundry Responses API
- **Säker konfiguration**: Miljöbaserad hantering av slutpunkter

## 🔧 Teknikstack

### Kärntekniker

- Microsoft Agent Framework (.NET)
- Integration med Microsoft Foundry (Responses API)
- Klientmönster för Azure.AI.Projects
- Miljöbaserad konfiguration från processmiljön

### Agentfunktioner

- Förståelse och generering av naturligt språk
- Funktionsanrop och verktygsanvändning med C#-attribut
- Kontextmedvetna svar med konversationssessioner
- Utbyggbar arkitektur med mönster för beroendeinjektion

## 📚 Jämförelse av ramverk

Det här exemplet visar Microsoft Agent Framework-metoden i jämförelse med andra agentramverk:

| Funktion | Microsoft Agent Framework | Andra ramverk |
|---------|-------------------------|------------------|
| **Integration** | Ursprungligt Microsoft-ekosystem | Varierande kompatibilitet |
| **Enkelhet** | Rent, intuitivt API | Ofta komplex konfiguration |
| **Utbyggbarhet** | Enkel verktygsintegration | Beror på ramverket |
| **Redo för företag** | Utformat för produktion | Varierar mellan ramverk |

## 🚀 Kom igång

Agenterna i det här exemplet körs i processen. De anropar projektets Responses API för modellinferens; de är inte registrerade agentversioner i Foundry. De låsta SDK-paketen markerar vissa Responses- och verktygstyper som experimentella; exemplen aktiverar uttryckligen dessa diagnostikmeddelanden.

### Förutsättningar

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller senare
- En [Azure-prenumeration](https://azure.microsoft.com/free/) med ett Microsoft Foundry-projekt och en modelldistribution som stöder Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — logga in med `az login`

### Nödvändiga miljövariabler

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

Så här kör du kodexemplet:

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Eller med dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Se [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) för den fullständiga koden.

## 🎓 Viktiga slutsatser

1. **Agentarkitektur**: Microsoft Agent Framework erbjuder ett rent, typsäkert sätt att bygga AI-agenter i .NET
2. **Verktygsintegration**: Funktioner som dekorerats med `[Description]`-attribut blir tillgängliga verktyg för agenten
3. **Konversationskontext**: Sessionshantering möjliggör konversationer med flera turer och fullständig kontextmedvetenhet
4. **Konfigurationshantering**: Miljövariabler och säker hantering av autentiseringsuppgifter följer bästa praxis för .NET
5. **Microsoft Foundry Responses API**: Agenten använder Microsoft Foundry Responses API via Azure.AI.Projects SDK

## 🔗 Ytterligare resurser

- [Dokumentation för Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK:er](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET-appar med en enda fil](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->