# 🎨 Agentiska designmönster med Microsoft Foundry (Responses API) (.NET)

## 📋 Lärandemål

Det här exemplet visar designmönster för företagsklass för att bygga intelligenta agenter med Microsoft Agent Framework i .NET och Microsoft Foundry (Responses API) -integrering. Du får lära dig professionella mönster och arkitekturlösningar som gör agenter produktionsklara, lättunderhållna och skalbara.

### Designmönster för företag

- 🏭 **Fabriksmönster**: Standardiserad skapande av agenter med beroendeinjektion
- 🔧 **Byggarmönster**: Fluent-konfiguration och konfiguration av agenter
- 🧵 **Trådsäkra mönster**: Samtidig hantering av konversationer
- 📋 **Repository-mönster**: Organiserad hantering av verktyg och funktioner

## 🎯 Arkitekturella fördelar specifika för .NET

### Funktioner för företag

- **Stark typning**: Validering vid kompilering och stöd för IntelliSense
- **Beroendeinjektion**: Integrering med inbyggd DI-container
- **Konfigurationshantering**: Mönstren IConfiguration och Options
- **Async/Await**: Inbyggt stöd för asynkron programmering

### Produktionsklara mönster

- **Loggningsintegrering**: Stöd för ILogger och strukturerad loggning
- **Hälsokontroller**: Inbyggd övervakning och diagnostik
- **Konfigurationsvalidering**: Stark typning med dataanteckningar
- **Felhantering**: Strukturerad undantagshantering

## 🔧 Teknisk arkitektur

### Centrala .NET-komponenter

- **Microsoft.Extensions.AI**: Enhetliga abstraktioner för AI-tjänster
- **Microsoft.Agents.AI**: Ramverk för orkestrering av agenter i företag
- **Microsoft Foundry (Responses API)**: Mönster för API-klienter med hög prestanda
- **Konfigurationssystem**: appsettings.json och miljöintegrering

### Implementering av designmönster

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Demonstrerade företagsmönster

### 1. **Skapandemönster**

- **Agentfabrik**: Centraliserat skapande av agenter med enhetlig konfiguration
- **Byggarmönster**: Fluent-API för komplex konfiguration av agenter
- **Singleton-mönster**: Delade resurser och konfigurationshantering
- **Beroendeinjektion**: Lös koppling och testbarhet

### 2. **Beteendemönster**

- **Strategimönster**: Utbytbara strategier för verktygskörning
- **Kommandomönster**: Inkapslade agentåtgärder med ångra/gör om
- **Observatörsmönster**: Händelsestyrd hantering av agenters livscykel
- **Mallmetod**: Standardiserade arbetsflöden för agentkörning

### 3. **Strukturella mönster**

- **Adaptermönster**: Microsoft Foundry (Responses API) integreringslager
- **Dekoratormönster**: Utökning av agentfunktioner
- **Fasadmönster**: Förenklade gränssnitt för agentinteraktion
- **Proxymönster**: Laddning vid behov och cachelagring för bättre prestanda

## 📚 Designprinciper för .NET

### SOLID-principer

- **Enkelt ansvar**: Varje komponent har ett tydligt syfte
- **Öppen/Sluten**: Utbyggbar utan ändringar
- **Liskov-substitution**: Verktygsimplementeringar baserade på gränssnitt
- **Gränssnittssegregering**: Fokuserade, sammanhängande gränssnitt
- **Beroendeinversion**: Bygg på abstraktioner, inte konkreta implementationer

### Ren arkitektur

- **Domänlager**: Grundläggande abstraktioner för agenter och verktyg
- **Applikationslager**: Agentorkestrering och arbetsflöden
- **Infrastrukturlager**: Microsoft Foundry (Responses API) integrering och externa tjänster
- **Presentationslager**: Användarinteraktion och formatering av svar

## 🔒 Företagsaspekter

### Säkerhet

- **Hantering av autentiseringsuppgifter**: Säker hantering av API-nycklar med IConfiguration
- **Indatavalidering**: Stark typning och validering av dataanteckningar
- **Sanering av utdata**: Säker bearbetning och filtrering av svar
- **Granskningsloggning**: Omfattande spårning av åtgärder

### Prestanda

- **Asynkrona mönster**: Icke-blockerande I/O-operationer
- **Anslutningspoolning**: Effektiv hantering av HTTP-klienter
- **Cachelagring**: Cachelagring av svar för förbättrad prestanda
- **Resurshantering**: Korrekt mönster för frigöring och rensning

### Skalbarhet

- **Trådsäkerhet**: Stöd för samtidig körning av agenter
- **Resurspoolning**: Effektiv resursanvändning
- **Belastningshantering**: Hastighetsbegränsning och hantering av mottryck
- **Övervakning**: Prestandamått och hälsokontroller

## 🚀 Produktionsdistribution

- **Konfigurationshantering**: Miljöspecifika inställningar
- **Loggningsstrategi**: Strukturerad loggning med korrelations-ID:n
- **Felhantering**: Global undantagshantering med korrekt återställning
- **Övervakning**: Application Insights och prestandaräknare
- **Testning**: Enhetstester, integrationstester och mönster för belastningstestning

Redo att bygga intelligenta agenter för företag med .NET? Låt oss utforma en robust lösning! 🏢✨

## 🚀 Kom igång

Agenterna i det här exemplet körs i processen. De anropar projektets Responses API för modellinferens; de är inte registrerade agentversioner i Foundry. De fastlåsta SDK-paketen markerar vissa typer för Responses och verktyg som experimentella; exemplen väljer uttryckligen att aktivera dessa diagnostikmeddelanden.

### Förutsättningar

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller senare
- En [Azure-prenumeration](https://azure.microsoft.com/free/) med ett Microsoft Foundry-projekt och en modelldistribution som stöder Responses
- Azure [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — logga in med `az login`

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

Kör kodexemplet så här:

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Eller med dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Se [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) för den fullständiga koden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->