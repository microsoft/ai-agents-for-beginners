# 🎨 Agentiske designmønstre med Microsoft Foundry (Responses API) (.NET)

## 📋 Læringsmål

Dette eksempel demonstrerer designmønstre i virksomhedsklasse til opbygning af intelligente agenter ved hjælp af Microsoft Agent Framework i .NET med integration til Microsoft Foundry (Responses API). Du lærer professionelle mønstre og arkitektoniske tilgange, der gør agenter produktionsklare, nemme at vedligeholde og skalerbare.

### Designmønstre til virksomheder

- 🏭 **Factory-mønster**: Standardiseret oprettelse af agenter med afhængighedsinjektion
- 🔧 **Builder-mønster**: Flydende konfiguration og opsætning af agenter
- 🧵 **Trådsikre mønstre**: Samtidig håndtering af samtaler
- 📋 **Repository-mønster**: Organiseret håndtering af værktøjer og funktioner

## 🎯 Arkitektoniske fordele specifikke for .NET

### Virksomhedsfunktioner

- **Stærk typning**: Validering ved kompilering og IntelliSense-understøttelse
- **Afhængighedsinjektion**: Indbygget integration med DI-container
- **Konfigurationsstyring**: IConfiguration- og Options-mønstre
- **Async/Await**: Førsteklasses understøttelse af asynkron programmering

### Produktionsklare mønstre

- **Logningsintegration**: Understøttelse af ILogger og struktureret logning
- **Tilstandstjek**: Indbygget overvågning og diagnosticering
- **Konfigurationsvalidering**: Stærk typning med dataannoteringer
- **Fejlhåndtering**: Struktureret håndtering af undtagelser

## 🔧 Teknisk arkitektur

### Centrale .NET-komponenter

- **Microsoft.Extensions.AI**: Samlede abstraktioner for AI-tjenester
- **Microsoft.Agents.AI**: Orkestreringsframework til agenter i virksomhedsklasse
- **Microsoft Foundry (Responses API)**: Mønstre for API-klienter med høj ydeevne
- **Konfigurationssystem**: appsettings.json og miljøintegration

### Implementering af designmønstre

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Demonstrerede mønstre til virksomheder

### 1. **Skabelsesmønstre**

- **Agent Factory**: Centraliseret oprettelse af agenter med ensartet konfiguration
- **Builder-mønster**: Flydende API til kompleks konfiguration af agenter
- **Singleton-mønster**: Delte ressourcer og konfigurationsstyring
- **Afhængighedsinjektion**: Løs kobling og testbarhed

### 2. **Adfærdsmønstre**

- **Strategy-mønster**: Udskiftelige strategier til værktøjsudførelse
- **Command-mønster**: Indkapslede agenthandlinger med fortryd/gentag
- **Observer-mønster**: Hændelsesdrevet styring af agentlivscyklus
- **Template Method**: Standardiserede arbejdsgange for agentudførelse

### 3. **Strukturelle mønstre**

- **Adapter-mønster**: Integrationslag til Microsoft Foundry (Responses API)
- **Decorator-mønster**: Forbedring af agentfunktioner
- **Facade-mønster**: Forenklede grænseflader til interaktion med agenter
- **Proxy-mønster**: Indlæsning efter behov og caching for bedre ydeevne

## 📚 .NET-designprincipper

### SOLID-principper

- **Enkelt ansvar**: Hver komponent har ét tydeligt formål
- **Åben/lukket**: Kan udvides uden ændringer
- **Liskovs substitutionsprincip**: Værktøjsimplementeringer baseret på grænseflader
- **Grænsefladesegregering**: Fokuserede, sammenhængende grænseflader
- **Afhængighedsinversion**: Afhæng af abstraktioner, ikke konkrete implementeringer

### Ren arkitektur

- **Domænelag**: Centrale abstraktioner for agenter og værktøjer
- **Applikationslag**: Orkestrering af agenter og arbejdsgange
- **Infrastrukturlag**: Integration med Microsoft Foundry (Responses API) og eksterne tjenester
- **Præsentationslag**: Brugerinteraktion og formatering af svar

## 🔒 Overvejelser for virksomheder

### Sikkerhed

- **Legitimationsoplysninger**: Sikker håndtering af API-nøgler med IConfiguration
- **Inputvalidering**: Stærk typning og validering af dataannoteringer
- **Rensning af output**: Sikker behandling og filtrering af svar
- **Revisionslogning**: Omfattende sporing af handlinger

### Ydeevne

- **Asynkrone mønstre**: Ikke-blokerende I/O-handlinger
- **Forbindelsespooling**: Effektiv håndtering af HTTP-klienter
- **Caching**: Cachelagring af svar for bedre ydeevne
- **Ressourcestyring**: Korrekte mønstre for frigivelse og oprydning

### Skalerbarhed

- **Trådsikkerhed**: Understøttelse af samtidig agentudførelse
- **Ressourcepooling**: Effektiv udnyttelse af ressourcer
- **Belastningsstyring**: Begrænsning af anmodningshastighed og håndtering af modtryk
- **Overvågning**: Ydeevnemålinger og tilstandstjek

## 🚀 Produktionsudrulning

- **Konfigurationsstyring**: Miljøspecifikke indstillinger
- **Logningsstrategi**: Struktureret logning med korrelations-id'er
- **Fejlhåndtering**: Global håndtering af undtagelser med korrekt genopretning
- **Overvågning**: Application Insights og ydeevnetællere
- **Test**: Mønstre for enhedstest, integrationstest og belastningstest

Klar til at bygge intelligente agenter i virksomhedsklasse med .NET? Lad os designe noget robust! 🏢✨

## 🚀 Kom godt i gang

Agenterne i dette eksempel kører i processen. De kalder projektets Responses API til modelinferens; de er ikke registrerede agentversioner i Foundry. De fastlåste SDK-pakker markerer nogle Responses- og værktøjstyper som eksperimentelle; eksemplerne tilvælger udtrykkeligt disse diagnosticeringsmeddelelser.

### Forudsætninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere
- Et [Azure-abonnement](https://azure.microsoft.com/free/) med et Microsoft Foundry-projekt og en modelinstallation, der understøtter Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — log på med `az login`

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

Sådan kører du kodeeksemplet:

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Eller med dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Se [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) for den komplette kode.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->