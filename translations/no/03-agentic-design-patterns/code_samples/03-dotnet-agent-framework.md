# 🎨 Agentiske designmønstre med Microsoft Foundry (Responses API) (.NET)

## 📋 Læringsmål

Dette eksemplet demonstrerer designmønstre på bedriftsnivå for å bygge intelligente agenter med Microsoft Agent Framework i .NET og Microsoft Foundry (Responses API) -integrasjon. Du lærer profesjonelle mønstre og arkitektoniske tilnærminger som gjør agenter klare for produksjon, vedlikeholdbare og skalerbare.

### Designmønstre for bedrifter

- 🏭 **Fabrikkmønster**: Standardisert opprettelse av agenter med avhengighetsinjeksjon
- 🔧 **Byggermønster**: Flytende konfigurasjon og oppsett av agenter
- 🧵 **Trådsikre mønstre**: Samtalehåndtering for samtidige forespørsler
- 📋 **Repository-mønster**: Organisert håndtering av verktøy og funksjoner

## 🎯 Arkitektoniske fordeler spesifikke for .NET

### Funksjoner for bedrifter

- **Sterk typing**: Validering ved kompilering og støtte for IntelliSense
- **Avhengighetsinjeksjon**: Integrasjon med innebygd DI-container
- **Konfigurasjonsadministrasjon**: IConfiguration- og Options-mønstre
- **Async/Await**: Førsteklasses støtte for asynkron programmering

### Mønstre klare for produksjon

- **Loggingsintegrasjon**: Støtte for ILogger og strukturert logging
- **Tilstandskontroller**: Innebygd overvåking og diagnostikk
- **Konfigurasjonsvalidering**: Sterk typing med dataannotasjoner
- **Feilhåndtering**: Strukturert håndtering av unntak

## 🔧 Teknisk arkitektur

### Kjernekomponenter i .NET

- **Microsoft.Extensions.AI**: Enhetlige abstraksjoner for AI-tjenester
- **Microsoft.Agents.AI**: Orkestreringsrammeverk for agenter på bedriftsnivå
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

- **Agentfabrikk**: Sentralisert opprettelse av agenter med konsekvent konfigurasjon
- **Byggermønster**: Flytende API for kompleks konfigurasjon av agenter
- **Singleton-mønster**: Delte ressurser og konfigurasjonsadministrasjon
- **Avhengighetsinjeksjon**: Løs kobling og testbarhet

### 2. **Atferdsmønstre**

- **Strategimønster**: Utskiftbare strategier for verktøyutførelse
- **Kommandomønster**: Innlemmede agentoperasjoner med angrefunksjon/gjør om
- **Observatørmønster**: Hendelsesdrevet administrasjon av agentens livssyklus
- **Malmetode**: Standardiserte arbeidsflyter for agentutførelse

### 3. **Strukturelle mønstre**

- **Adaptermønster**: Microsoft Foundry (Responses API) integrasjonslag
- **Dekoratørmønster**: Utvidelse av agentfunksjoner
- **Fasademønster**: Forenklede grensesnitt for samhandling med agenter
- **Proxy-mønster**: Lazy lasting og bufring for bedre ytelse

## 📚 Designprinsipper for .NET

### SOLID-prinsippene

- **Enkeltansvar**: Hver komponent har ett tydelig formål
- **Åpen/Lukket**: Kan utvides uten endringer
- **Liskov-substitusjon**: Grensesnittbaserte implementeringer av verktøy
- **Grensesnittsegregering**: Fokuserte, sammenhengende grensesnitt
- **Avhengighetsinversjon**: Avheng av abstraksjoner, ikke konkrete implementasjoner

### Ren arkitektur

- **Domenelag**: Kjerneabstraksjoner for agenter og verktøy
- **Applikasjonslag**: Orkestrering av agenter og arbeidsflyter
- **Infrastrukturlag**: Microsoft Foundry (Responses API) integrasjon og eksterne tjenester
- **Presentasjonslag**: Brukersamhandling og formatering av svar

## 🔒 Hensyn for bedrifter

### Sikkerhet

- **Legitimasjonsadministrasjon**: Sikker håndtering av API-nøkler med IConfiguration
- **Validering av inndata**: Sterk typing og validering av dataannotasjoner
- **Sanering av utdata**: Sikker behandling og filtrering av svar
- **Revisjonslogging**: Omfattende sporing av operasjoner

### Ytelse

- **Asynkrone mønstre**: Ikke-blokkerende I/O-operasjoner
- **Tilkoblingspooling**: Effektiv administrasjon av HTTP-klienter
- **Bufring**: Bufring av svar for bedre ytelse
- **Ressursadministrasjon**: Mønstre for korrekt frigjøring og opprydding

### Skalerbarhet

- **Trådsikkerhet**: Støtte for samtidig kjøring av agenter
- **Ressurspooling**: Effektiv ressursutnyttelse
- **Lastadministrasjon**: Håndtering av hastighetsbegrensning og mottrykk
- **Overvåking**: Ytelsesmålinger og tilstandskontroller

## 🚀 Produksjonsdistribusjon

- **Konfigurasjonsadministrasjon**: Miljøspesifikke innstillinger
- **Loggingsstrategi**: Strukturert logging med korrelasjons-ID-er
- **Feilhåndtering**: Global håndtering av unntak med korrekt gjenoppretting
- **Overvåking**: Programinnsikt og ytelsestellere
- **Testing**: Mønstre for enhetstester, integrasjonstester og belastningstesting

Klar til å bygge intelligente agenter på bedriftsnivå med .NET? La oss utforme en robust løsning! 🏢✨

## 🚀 Kom i gang

Agentene i dette eksemplet kjører i prosessen. De kaller prosjektets Responses API for modellinferens; de er ikke registrerte agentversjoner i Foundry. De låste SDK-pakkene merker enkelte Responses- og verktøytyper som eksperimentelle; eksemplene aktiverer eksplisitt disse diagnostikkmeldingene.

### Forutsetninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere
- Et [Azure-abonnement](https://azure.microsoft.com/free/) med et Microsoft Foundry-prosjekt og en modelldistribusjon som støtter Responses
- Azure CLI [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) – logg på med `az login`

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