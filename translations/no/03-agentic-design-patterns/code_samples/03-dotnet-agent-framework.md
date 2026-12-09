# 🎨 Agentbaserte designmønstre med Microsoft Foundry (Responses API) (.NET)

## 📋 Læringsmål

Dette eksemplet viser designmønstre på bedriftsnivå for å bygge intelligente agenter ved hjelp av Microsoft Agent Framework i .NET med integrasjon av Microsoft Foundry (Responses API). Du lærer profesjonelle mønstre og arkitektoniske tilnærminger som gjør agenter klare for produksjon, vedlikeholdbare og skalerbare.

### Designmønstre for bedrifter

- 🏭 **Factory-mønsteret**: Standardisert opprettelse av agenter med avhengighetsinjeksjon
- 🔧 **Builder-mønsteret**: Smidig konfigurasjon og oppsett av agenter
- 🧵 **Trådsikre mønstre**: Samtidig håndtering av samtaler
- 📋 **Repository-mønsteret**: Organisert administrasjon av verktøy og funksjoner

## 🎯 Arkitektoniske fordeler som er spesifikke for .NET

### Funksjoner for bedrifter

- **Sterk typede**: Validering ved kompilering og støtte for IntelliSense
- **Avhengighetsinjeksjon**: Innebygd integrasjon med DI-container
- **Konfigurasjonsadministrasjon**: Mønstrene IConfiguration og Options
- **Async/Await**: Førsteklasses støtte for asynkron programmering

### Mønstre klare for produksjon

- **Loggingsintegrasjon**: Støtte for ILogger og strukturert logging
- **Helsesjekker**: Innebygd overvåking og diagnostikk
- **Konfigurasjonsvalidering**: Sterk typing med dataannotasjoner
- **Feilhåndtering**: Strukturert administrasjon av unntak

## 🔧 Teknisk arkitektur

### Sentrale .NET-komponenter

- **Microsoft.Extensions.AI**: Samlede abstraksjoner for AI-tjenester
- **Microsoft.Agents.AI**: Rammeverk for orkestrering av agenter for bedrifter
- **Microsoft Foundry (Responses API)**: Mønstre for API-klienter med høy ytelse
- **Konfigurasjonssystem**: Integrasjon med appsettings.json og miljøvariabler

### Implementering av designmønstre

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Demonstrerte mønstre for bedrifter

### 1. **Opprettelsesmønstre**

- **Agent Factory**: Sentralisert opprettelse av agenter med konsekvent konfigurasjon
- **Builder-mønsteret**: Smidig API for kompleks konfigurering av agenter
- **Singleton-mønsteret**: Delte ressurser og konfigurasjonsadministrasjon
- **Avhengighetsinjeksjon**: Løs kobling og testbarhet

### 2. **Atferdsmønstre**

- **Strategy-mønsteret**: Utskiftbare strategier for verktøyutførelse
- **Command-mønsteret**: Innkapslede agentoperasjoner med angre/gjenta
- **Observer-mønsteret**: Hendelsesdrevet administrasjon av agentens livssyklus
- **Template Method**: Standardiserte arbeidsflyter for agentutførelse

### 3. **Strukturelle mønstre**

- **Adapter-mønsteret**: Integrasjonslag for Microsoft Foundry (Responses API)
- **Decorator-mønsteret**: Utvidelse av agentens funksjoner
- **Facade-mønsteret**: Forenklede grensesnitt for samhandling med agenter
- **Proxy-mønsteret**: Lazy loading og bufring for bedre ytelse

## 📚 .NET-designprinsipper

### SOLID-prinsippene

- **Ett ansvar**: Hver komponent har ett tydelig formål
- **Åpen/lukket**: Kan utvides uten endringer
- **Liskov-substitusjon**: Verktøyimplementeringer basert på grensesnitt
- **Grensesnittsegregering**: Fokuserte, sammenhengende grensesnitt
- **Avhengighetsinversjon**: Avheng av abstraksjoner, ikke konkrete implementasjoner

### Ren arkitektur

- **Domenelag**: Sentrale abstraksjoner for agenter og verktøy
- **Applikasjonslag**: Orkestrering og arbeidsflyter for agenter
- **Infrastrukturlag**: Integrasjon med Microsoft Foundry (Responses API) og eksterne tjenester
- **Presentasjonslag**: Brukerinteraksjon og formatering av svar

## 🔒 Hensyn for bedrifter

### Sikkerhet

- **Legitimasjonsadministrasjon**: Sikker håndtering av API-nøkler med IConfiguration
- **Validering av inndata**: Sterk typing og validering av dataannotasjoner
- **Sanitering av utdata**: Sikker behandling og filtrering av svar
- **Revisjonslogging**: Omfattende sporing av operasjoner

### Ytelse

- **Asynkrone mønstre**: Ikke-blokkerende I/O-operasjoner
- **Tilkoblingspooling**: Effektiv administrasjon av HTTP-klienter
- **Bufring**: Bufring av svar for bedre ytelse
- **Ressursadministrasjon**: Riktig frigjøring og opprydding av ressurser

### Skalerbarhet

- **Trådsikkerhet**: Støtte for samtidig kjøring av agenter
- **Ressurspooling**: Effektiv utnyttelse av ressurser
- **Lastadministrasjon**: Hastighetsbegrensning og håndtering av mottrykk
- **Overvåking**: Ytelsesmålinger og helsesjekker

## 🚀 Produksjonsutrulling

- **Konfigurasjonsadministrasjon**: Miljøspesifikke innstillinger
- **Loggingsstrategi**: Strukturert logging med korrelasjons-ID-er
- **Feilhåndtering**: Global håndtering av unntak med riktig gjenoppretting
- **Overvåking**: Application Insights og ytelsestellere
- **Testing**: Enhetstester, integrasjonstester og mønstre for belastningstesting

Klar for å bygge intelligente agenter på bedriftsnivå med .NET? La oss utforme noe robust! 🏢✨

## 🚀 Kom i gang

Agentene i dette eksemplet kjører i prosessen. De kaller prosjektets Responses API for modellinferens; de er ikke registrerte agentversjoner i Foundry. De fastlåste SDK-pakkene markerer enkelte Responses- og verktøytyper som eksperimentelle; eksemplene velger uttrykkelig å aktivere disse diagnostikkmeldingene.

### Forutsetninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere
- Et [Azure-abonnement](https://azure.microsoft.com/free/) med et Microsoft Foundry-prosjekt og en modellutrulling som støtter Responses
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

Slik kjører du kodeeksemplet,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Eller med dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Se [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) for den fullstendige koden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->