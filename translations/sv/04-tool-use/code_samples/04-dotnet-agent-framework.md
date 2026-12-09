# 🛠️ Avancerad användning av verktyg med Microsoft Foundry (Responses API) (.NET)

## 📋 Lärandemål

Den här anteckningsboken demonstrerar integrationsmönster för verktyg på företagsnivå med Microsoft Agent Framework i .NET och Microsoft Foundry (Responses API). Du får lära dig att bygga avancerade agenter med flera specialiserade verktyg och dra nytta av C#-språkets starka typning och .NET:s funktioner för företag.

### Avancerade verktygsfunktioner du kommer att behärska

- 🔧 **Arkitektur med flera verktyg**: Bygga agenter med flera specialiserade funktioner
- 🎯 **Typsäker verktygskörning**: Dra nytta av C#-språkets validering vid kompilering
- 📊 **Verktygsmönster för företag**: Produktionsklara verktygsdesigner och felhantering
- 🔗 **Verktygskomposition**: Kombinera verktyg för komplexa arbetsflöden

## 🎯 Fördelar med .NET-verktygsarkitektur

### Funktioner för företagsverktyg

- **Validering vid kompilering**: Stark typning säkerställer att verktygsparametrarna är korrekta
- **Beroendeinjektion**: Integration med IoC-containrar för verktygshantering
- **Async/await-mönster**: Icke-blockerande verktygskörning med korrekt resurshantering
- **Strukturerad loggning**: Inbyggd loggningsintegration för övervakning av verktygskörning

### Produktionsklara mönster

- **Undantagshantering**: Omfattande felhantering med typade undantag
- **Resurshantering**: Korrekt hantering av frigöring och minne
- **Prestandaövervakning**: Inbyggda mätvärden och prestandaräknare
- **Konfigurationshantering**: Typsäker konfiguration med validering

## 🔧 Teknisk arkitektur

### Centrala .NET-verktygskomponenter

- **Microsoft.Extensions.AI**: Enhetligt abstraktionslager för verktyg
- **Microsoft.Agents.AI**: Orkestrering av verktyg på företagsnivå
- **Microsoft Foundry (Responses API)**: Högpresterande API-klient med anslutningspoolning

### Pipeline för verktygskörning

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Verktygskategorier och mönster

### 1. **Databehandlingsverktyg**

- **Indatavalidering**: Stark typning med dataanteckningar
- **Transformationsåtgärder**: Typsäker datakonvertering och formatering
- **Affärslogik**: Verktyg för domänspecifika beräkningar och analyser
- **Utdataformatering**: Generering av strukturerade svar

### 2. **Integrationsverktyg** 

- **API-anslutningar**: Integration med REST-tjänster via HttpClient
- **Databasverktyg**: Entity Framework-integration för dataåtkomst
- **Filåtgärder**: Säker hantering av filsystem med validering
- **Externa tjänster**: Integrationsmönster för tredjepartstjänster

### 3. **Verktyg för allmänna ändamål**

- **Textbearbetning**: Verktyg för strängmanipulering och formatering
- **Datum- och tidsåtgärder**: Kulturmedvetna datum- och tidsberäkningar
- **Matematiska verktyg**: Precisionsberäkningar och statistiska åtgärder
- **Valideringsverktyg**: Validering av affärsregler och dataverifiering

Redo att bygga agenter på företagsnivå med kraftfulla, typsäkra verktygsfunktioner i .NET? Låt oss utforma några lösningar av professionell kvalitet! 🏢⚡

## 🚀 Kom igång

Agenterna i det här exemplet körs i processen. De anropar projektets Responses API för modellinferens; de är inte registrerade agentversioner i Foundry. De låsta SDK-paketen markerar vissa Responses- och verktygstyper som experimentella; exemplen väljer uttryckligen att aktivera dessa diagnostikmeddelanden.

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Eller med dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Se [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) för den fullständiga koden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->