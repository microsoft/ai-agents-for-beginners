# 🛠️ Avansert bruk av verktøy med Microsoft Foundry (Responses API) (.NET)

## 📋 Læringsmål

Denne notatblokken demonstrerer mønstre for verktøyintegrering på bedriftsnivå med Microsoft Agent Framework i .NET og Microsoft Foundry (Responses API). Du lærer å bygge avanserte agenter med flere spesialiserte verktøy, ved å utnytte C#-s sterke typing og bedriftsfunksjonene i .NET.

### Avanserte verktøyfunksjoner du vil mestre

- 🔧 **Arkitektur med flere verktøy**: Bygge agenter med flere spesialiserte funksjoner
- 🎯 **Typesikker verktøyutførelse**: Utnytte validering ved kompilering i C#
- 📊 **Verktøymønstre for bedrifter**: Verktøydesign og feilhåndtering klare for produksjon
- 🔗 **Verktøysammensetning**: Kombinere verktøy for komplekse arbeidsflyter i bedrifter

## 🎯 Fordeler med .NET-verktøyarkitektur

### Verktøyfunksjoner for bedrifter

- **Validering ved kompilering**: Sterk typing sikrer at verktøyparametere er korrekte
- **Avhengighetsinjeksjon**: Integrering med IoC-beholder for verktøyadministrasjon
- **Async/Await-mønstre**: Ikke-blokkerende verktøyutførelse med riktig ressursadministrasjon
- **Strukturert logging**: Innebygd loggingsintegrering for overvåking av verktøyutførelse

### Mønstre klare for produksjon

- **Unntakshåndtering**: Omfattende feiladministrasjon med typede unntak
- **Ressursadministrasjon**: Riktige mønstre for frigjøring og minneadministrasjon
- **Ytelsesovervåking**: Innebygde måleverdier og ytelsestellere
- **Konfigurasjonsadministrasjon**: Typesikker konfigurasjon med validering

## 🔧 Teknisk arkitektur

### Sentrale .NET-verktøykomponenter

- **Microsoft.Extensions.AI**: Samlet abstraksjonslag for verktøy
- **Microsoft.Agents.AI**: Verktøyorkestrering på bedriftsnivå
- **Microsoft Foundry (Responses API)**: API-klient med høy ytelse og tilkoblingspooling

### Pipeline for verktøyutførelse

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

## 🛠️ Verktøykategorier og -mønstre

### 1. **Databehandlingsverktøy**

- **Validering av inndata**: Sterk typing med dataannotasjoner
- **Transformasjonsoperasjoner**: Typesikker datakonvertering og formatering
- **Forretningslogikk**: Domenespesifikke verktøy for beregning og analyse
- **Formatering av utdata**: Generering av strukturerte svar

### 2. **Integreringsverktøy** 

- **API-koblinger**: Integrering med RESTful-tjenester ved hjelp av HttpClient
- **Databaseverktøy**: Entity Framework-integrering for datatilgang
- **Filoperasjoner**: Sikre filsystemoperasjoner med validering
- **Eksterne tjenester**: Mønstre for integrering med tredjepartstjenester

### 3. **Hjelpeverktøy**

- **Tekstbehandling**: Verktøy for strengmanipulering og formatering
- **Dato-/klokkeslettoperasjoner**: Kultursensitive dato- og klokkeslettberegninger
- **Matematiske verktøy**: Presisjonsberegninger og statistiske operasjoner
- **Valideringsverktøy**: Validering av forretningsregler og dataverifisering

Klar for å bygge agenter på bedriftsnivå med kraftige, typesikre verktøyfunksjoner i .NET? La oss utforme noen profesjonelle løsninger! 🏢⚡

## 🚀 Kom i gang

Agentene i dette eksemplet kjører i prosessen. De bruker prosjektets Responses API til modellinferens; de er ikke registrerte agentversjoner i Foundry. De fastlåste SDK-pakkene markerer noen Responses- og verktøytyper som eksperimentelle; eksemplene velger uttrykkelig å godta disse diagnostikkmeldingene.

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

Slik kjører du kodeeksemplet,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Eller ved hjelp av dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Se [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) for hele koden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->