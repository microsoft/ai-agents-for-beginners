# 🛠️ Avanceret brug af værktøjer med Microsoft Foundry (Responses API) (.NET)

## 📋 Læringsmål

Denne notesbog demonstrerer integrationsmønstre for værktøjer på virksomhedsniveau ved hjælp af Microsoft Agent Framework i .NET med Microsoft Foundry (Responses API). Du lærer at bygge avancerede agenter med flere specialiserede værktøjer ved at udnytte C#'s stærke typning og .NET's funktioner til virksomheder.

### Avancerede værktøjsfunktioner, du mestrer

- 🔧 **Arkitektur med flere værktøjer**: Opbygning af agenter med flere specialiserede funktioner
- 🎯 **Typesikker værktøjsudførelse**: Udnyttelse af C#'s validering ved kompilering
- 📊 **Værktøjsmønstre til virksomheder**: Produktionsklare værktøjsdesigns og fejlhåndtering
- 🔗 **Værktøjssammensætning**: Kombination af værktøjer til komplekse forretningsarbejdsgange

## 🎯 Fordele ved .NET-værktøjsarkitektur

### Værktøjsfunktioner til virksomheder

- **Validering ved kompilering**: Stærk typning sikrer, at værktøjsparametrene er korrekte
- **Afhængighedsinjektion**: Integration med IoC-container til værktøjshåndtering
- **Async/Await-mønstre**: Ikke-blokerende værktøjsudførelse med korrekt ressourcestyring
- **Struktureret logning**: Indbygget logningsintegration til overvågning af værktøjsudførelse

### Produktionsklare mønstre

- **Undtagelseshåndtering**: Omfattende fejlhåndtering med typede undtagelser
- **Ressourcestyring**: Korrekte frigivelsesmønstre og hukommelsesstyring
- **Performanceovervågning**: Indbyggede målepunkter og performanceoptællere
- **Konfigurationsstyring**: Typesikker konfiguration med validering

## 🔧 Teknisk arkitektur

### Centrale .NET-værktøjskomponenter

- **Microsoft.Extensions.AI**: Samlet abstraktionslag for værktøjer
- **Microsoft.Agents.AI**: Orkestrering af værktøjer på virksomhedsniveau
- **Microsoft Foundry (Responses API)**: Højtydende API-klient med forbindelsespooling

### Pipeline til værktøjsudførelse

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

## 🛠️ Værktøjskategorier og -mønstre

### 1. **Databehandlingsværktøjer**

- **Inputvalidering**: Stærk typning med dataannoteringer
- **Transformationshandlinger**: Typesikker datakonvertering og -formatering
- **Forretningslogik**: Domænespecifikke beregnings- og analyseværktøjer
- **Outputformatering**: Generering af strukturerede svar

### 2. **Integrationsværktøjer** 

- **API-forbindelser**: Integration med RESTful-tjenester via HttpClient
- **Databaseværktøjer**: Entity Framework-integration til dataadgang
- **Filhandlinger**: Sikre filsystemhandlinger med validering
- **Eksterne tjenester**: Mønstre til integration med tredjepartstjenester

### 3. **Hjælpeværktøjer**

- **Tekstbehandling**: Hjælpefunktioner til strengmanipulation og -formatering
- **Dato- og klokkeslætsoperationer**: Kulturbevidste dato- og klokkeslætsberegninger
- **Matematiske værktøjer**: Præcisionsberegninger og statistiske operationer
- **Valideringsværktøjer**: Validering af forretningsregler og dataverificering

Klar til at bygge agenter på virksomhedsniveau med stærke, typesikre værktøjsfunktioner i .NET? Lad os designe nogle professionelle løsninger! 🏢⚡

## 🚀 Kom godt i gang

Agenterne i dette eksempel kører i processen. De kalder projektets Responses API for modelinferens; de er ikke registrerede agentversioner i Foundry. De fastlåste SDK-pakker markerer nogle Responses- og værktøjstyper som eksperimentelle; eksemplerne tilvælger eksplicit disse diagnostiske meddelelser.

### Forudsætninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) eller nyere
- Et [Azure-abonnement](https://azure.microsoft.com/free/) med et Microsoft Foundry-projekt og en modeludrulning, der understøtter Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — log ind med `az login`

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
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Eller ved hjælp af dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Se [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) for den komplette kode.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->