# 🔍 Enterprise-RAG med Microsoft Foundry (.NET)

## 📋 Læringsmål

Brug Microsoft Agent Framework og en versionsstyret Microsoft Foundry-agent til at besvare et spørgsmål om rejseforsikring ud fra den angivne `document.md`.

- Upload dokumentet, og vent, indtil indekseringen i et vektorlager er færdig.
- Giv agenten et File Search-værktøj, der er afgrænset til dette lager.
- Bed om et svar med kildehenvisninger. Prøv et uvedkommende spørgsmål for at se, om agenten følger sin instruktion om at afvise det.
- Fjern den uploadede fil, vektorlageret og agentversionen efter øvelsen.

## 🎯 Enterprise-RAG-arkitektur

### Centrale enterprise-komponenter
- **Microsoft Foundry**: Administreret AI-platform til virksomheder med sikkerhed og overholdelse af regler
- **Versionsstyrede agenter**: En deklarativ Foundry-agentdefinition knytter File Search til denne kørsels vektorlager
- **Administration af vektorlager**: Dokumentindeksering og -søgning i enterprise-kvalitet
- **Identitetsintegration**: Microsoft Entra ID-godkendelse og rollebaseret adgangskontrol

### Enterprise-fordele ved .NET
- **Typesikkerhed**: Validering af RAG-operationer og datastrukturer på kompileringstidspunktet
- **Asynkron ydeevne**: Ikke-blokerende dokumentbehandling og søgning
- **Hukommelsesadministration**: Effektiv ressourceudnyttelse for store dokumentsamlinger
- **Integrationsmønstre**: Indbygget Azure-tjenesteintegration med dependency injection

## 🏗️ Teknisk arkitektur

### Enterprise-RAG-pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Centrale .NET-komponenter
- **Azure.AI.Projects**: Opret en versionsstyret agent, og hent projektomfangsbegrænsede klienter til filer, vektorlager og Responses.
- **Azure.Identity**: Brug `AzureCliCredential` efter `az login`.
- **Microsoft Agent Framework**: Tilpas den versionsbundne Responses-klient til en `AIAgent` og stil spørgsmålet i en `AgentSession`.

## 🔧 Enterprise-funktioner og -fordele

Afsnittene om sikkerhed, skalering og udrulning beskriver overvejelser i forbindelse med udvidelse af dette eksempel, ikke kontroller, der er implementeret i demonstrationen.

### Sikkerhed og overholdelse af regler
- **Microsoft Entra ID-integration**: Identitetsadministration og -godkendelse til virksomheder
- **Rollebaseret adgang**: Finkornede tilladelser til dokumentadgang og -handlinger
- **Databeskyttelse**: Kryptering af følsomme dokumenter under lagring og overførsel
- **Revisionslogning**: Omfattende aktivitetssporing til overholdelse af krav

### Ydeevne og skalerbarhed
- **Forbindelsespuljer**: Effektiv administration af forbindelser til Azure-tjenester
- **Asynkron behandling**: Ikke-blokerende handlinger til scenarier med høj gennemstrømning
- **Strategier for caching**: Intelligent caching af dokumenter, der tilgås ofte
- **Belastningsfordeling**: Distribueret behandling til udrulninger i stor skala

### Administration og overvågning
- **Tilstandskontroller**: Indbygget overvågning af RAG-systemkomponenter
- **Ydeevnemålinger**: Detaljerede analyser af søgekvalitet og svartider
- **Fejlhåndtering**: Omfattende håndtering af undtagelser med genforsøgspolitikker
- **Konfigurationsadministration**: Miljøspecifikke indstillinger med validering

## ⚙️ Forudsætninger og konfiguration

Kør fra `05-agentic-rag/code_samples` så `document.md` løses. Brug en C# (.NET Interactive) kerne til notesbogen. De fastlåste SDK-pakker markerer nogle Responses- og værktøjstyper som eksperimentelle; eksemplerne tilvælger eksplicit disse diagnostikmeddelelser.

**Udviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med understøttelse af .NET 10 eller VS Code med C## udvidelse
- Azure-abonnement med adgang til Microsoft Foundry

**Påkrævede NuGet-pakker:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljø og tilladelser:** Log på med `az login`. Din identitet skal have rollen **Foundry User** på projektet for at oprette agentversionen og bruge File Search. Følg [Kursuskonfiguration](../../00-course-setup/README.md) for at bekræfte projektadgangen. Angiv disse shellvariabler, eller læg dem i en ikke-sporet `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Udrulningen skal understøtte Responses og File Search. Appen uploader kun den angivne `document.md`, venter på indeksering og forespørger derefter på den version, den har oprettet. Den forsøger at slette denne version, vektorlageret og den uploadede fil i `finally`. Hvis en kørsel afbrydes, skal du kontrollere, om der er rester i projektet.

## 📊 Enterprise-RAG-mønstre

### Mønstre for dokumentadministration
- **Masseoverførsel**: Effektiv behandling af store dokumentsamlinger
- **Trinvise opdateringer**: Tilføjelse og ændring af dokumenter i realtid
- **Versionsstyring**: Versionsstyring af dokumenter og ændringssporing
- **Metadataadministration**: Omfattende dokumentattributter og taksonomi

### Søge- og genfindingsmønstre
- **Hybridsøgning**: Kombination af semantisk søgning og søgning efter nøgleord for at opnå optimale resultater
- **Facetteret søgning**: Flerdimensionel filtrering og kategorisering
- **Justering af relevans**: Brugerdefinerede scoringsalgoritmer til domænespecifikke behov
- **Resultatrangering**: Avanceret rangering med integration af forretningslogik

### Sikkerhedsmønstre
- **Sikkerhed på dokumentniveau**: Finkornet adgangskontrol for hvert dokument
- **Dataklassificering**: Automatisk mærkning og beskyttelse af følsomhed
- **Revisionsspor**: Omfattende logning af alle RAG-handlinger
- **Beskyttelse af personlige oplysninger**: Funktioner til registrering og redigering af personhenførbare oplysninger

## 🔒 Enterprise-sikkerhedsfunktioner

### Godkendelse og autorisation
`AIProjectClient` bruger din Azure CLI-identitet. Tildelinger af projektrettigheder – ikke instruktioner i prompten – bestemmer, hvem der kan oprette agenter eller læse uploadede filer.

### Databeskyttelse
- **Kryptering**: Kryptering fra start til slut af dokumenter og søgeindekser
- **Adgangskontroller**: Integration med Microsoft Entra ID til bruger- og gruppetilladelser
- **Datalokalitet**: Kontrol over geografisk placering af data med henblik på overholdelse af regler
- **Sikkerhedskopiering og gendannelse**: Automatiserede funktioner til sikkerhedskopiering og gendannelse efter nedbrud

## 📈 Optimering af ydeevne

### Mønstre for asynkron behandling
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Hukommelsesadministration
- **Streambaseret behandling**: Håndter store dokumenter uden hukommelsesproblemer
- **Ressourcepuljer**: Effektiv genbrug af ressourcekrævende ressourcer
- **Affaldsindsamling**: Optimerede mønstre for hukommelsesallokering
- **Forbindelsesadministration**: Korrekt livscyklushåndtering af forbindelser til Azure-tjenester

### Strategier for caching
- **Forespørgselscaching**: Cache ofte udførte søgninger
- **Dokumentcaching**: Hukommelsesbaseret caching af ofte anvendte dokumenter
- **Indekscaching**: Optimeret caching af vektorindekser
- **Resultatcaching**: Intelligent caching af genererede svar

## 📊 Anvendelsestilfælde i virksomheder

### Vidensadministration
- **Virksomhedswiki**: Intelligent søgning på tværs af virksomhedens vidensbaser
- **Politikker og procedurer**: Automatiseret vejledning om overholdelse af regler og procedurer
- **Undervisningsmaterialer**: Intelligent støtte til læring og udvikling
- **Forskningsdatabaser**: Systemer til analyse af akademiske artikler og forskningsartikler

### Kundesupport
- **Vidensbase til support**: Automatiserede svar til kundeservice
- **Produktdokumentation**: Intelligent genfinding af produktoplysninger
- **Fejlfindingsvejledninger**: Kontekstuel hjælp til problemløsning
- **FAQ-systemer**: Dynamisk generering af ofte stillede spørgsmål fra dokumentsamlinger

### Overholdelse af lovgivning
- **Analyse af juridiske dokumenter**: Intelligent behandling af kontrakter og juridiske dokumenter
- **Overvågning af overholdelse**: Automatiseret kontrol af overholdelse af lovgivning
- **Risikovurdering**: Dokumentbaseret risikoanalyse og -rapportering
- **Revisionssupport**: Intelligent dokumentfinding i forbindelse med revisioner

## 🚀 Produktionsudrulning

### Overvågning og observerbarhed
- **Application Insights**: Detaljeret telemetri og overvågning af ydeevne
- **Brugerdefinerede målinger**: Sporing og alarmering af virksomhedsspecifikke KPI'er
- **Distribueret sporing**: Sporing af anmodninger fra start til slut på tværs af tjenester
- **Tilstandsdashboards**: Visualisering af systemtilstand og ydeevne i realtid

### Skalerbarhed og pålidelighed
- **Automatisk skalering**: Automatisk skalering baseret på belastning og ydeevnemålinger
- **Høj tilgængelighed**: Udrulning i flere regioner med failover-funktioner
- **Belastningstest**: Validering af ydeevne under enterprise-belastning
- **Katastrofeberedskab**: Automatiserede procedurer for sikkerhedskopiering og gendannelse

Klar til at bygge RAG-systemer i enterprise-kvalitet, der kan håndtere følsomme dokumenter i stor skala? Lad os udforme intelligente videnssystemer til virksomheder! 🏢📖✨

## Kodeimplementering

[Notesbogsversion](./05-dotnet-agent-framework.ipynb) · [Filbaseret app](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Sådan kører du eksemplet:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Eller brug `dotnet run` direkte:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Koden demonstrerer:

1. **Installation af pakker**: Installation af påkrævede NuGet-pakker til Azure AI Agents
2. **Miljøkonfiguration**: Indlæsning af Microsoft Foundry-slutpunkt og modelindstillinger
3. **Dokumentoverførsel**: Overførsel af et dokument til RAG-behandling
4. **Oprettelse af vektorlager**: Oprettelse af et vektorlager til semantisk søgning
5. **Agentkonfiguration**: Konfiguration af en AI-agent med funktioner til filsøgning
6. **Udførelse af forespørgsler**: Kørsel af forespørgsler mod det uploadede dokument

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->