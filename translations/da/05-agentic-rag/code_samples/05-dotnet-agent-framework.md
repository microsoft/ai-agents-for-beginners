# 🔍 Enterprise-RAG med Microsoft Foundry (.NET)

## 📋 Læringsmål

Brug Microsoft Agent Framework og en versionsstyret Microsoft Foundry-agent til at besvare et spørgsmål om rejseforsikring ud fra den medfølgende `document.md`.

- Upload dokumentet, og vent, indtil det er færdigindekseret i et vektorlager.
- Giv agenten et File Search-værktøj, der er afgrænset til dette lager.
- Bed om et svar med kildehenvisninger. Prøv et uvedkommende spørgsmål for at se, om agenten følger sin instruktion om at afvise det.
- Fjern den uploadede fil, lageret og agentversionen efter øvelsen.

## 🎯 Enterprise-RAG-arkitektur

### Centrale enterprise-komponenter
- **Microsoft Foundry**: Administreret AI-platform til virksomheder med sikkerhed og overholdelse af regler
- **Versionsstyrede agenter**: En deklarativ Foundry-agentdefinition knytter File Search til dette kørsels vektorlager
- **Administration af vektorlager**: Dokumentindeksering og -hentning i enterprise-klassen
- **Identitetsintegration**: Microsoft Entra ID-godkendelse og rollebaseret adgangskontrol

### Fordele ved .NET til virksomheder
- **Typesikkerhed**: Validering på kompileringstidspunktet af RAG-handlinger og datastrukturer
- **Asynkron ydeevne**: Ikke-blokerende dokumentbehandling og søgehandlinger
- **Hukommelsesadministration**: Effektiv ressourceudnyttelse til store dokumentsamlinger
- **Integrationsmønstre**: Indbygget integration med Azure-tjenester ved hjælp af afhængighedsinjektion

## 🏗️ Teknisk arkitektur

### Enterprise-RAG-pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Centrale .NET-komponenter
- **Azure.AI.Projects**: Opret en versionsstyret agent, og få projektomfattede klienter til filer, vektorlager og Responses.
- **Azure.Identity**: Brug `AzureCliCredential` efter `az login`.
- **Microsoft Agent Framework**: Tilpas den versionsbundne Responses-klient til en `AIAgent`, og stil spørgsmålet i en `AgentSession`.

## 🔧 Enterprise-funktioner og -fordele

Afsnittene om sikkerhed, skalering og udrulning beskriver overvejelser om udvidelse af dette eksempel, ikke kontroller, der er implementeret af demoen.

### Sikkerhed og overholdelse af regler
- **Microsoft Entra ID-integration**: Identitetsadministration og godkendelse til virksomheder
- **Rollebaseret adgang**: Finkornede tilladelser til dokumentadgang og -handlinger
- **Databeskyttelse**: Kryptering af følsomme dokumenter i hvile og under overførsel
- **Revisionslogning**: Omfattende aktivitetssporing, der opfylder krav til overholdelse af regler

### Ydeevne og skalerbarhed
- **Forbindelsespooling**: Effektiv administration af forbindelser til Azure-tjenester
- **Asynkron behandling**: Ikke-blokerende handlinger til scenarier med høj gennemstrømning
- **Cachelagringsstrategier**: Intelligent cachelagring af ofte tilgåede dokumenter
- **Belastningsfordeling**: Distribueret behandling til udrulninger i stor skala

### Administration og overvågning
- **Tilstandskontroller**: Indbygget overvågning af RAG-systemkomponenter
- **Ydeevnemålinger**: Detaljeret analyse af søgekvalitet og svartider
- **Fejlhåndtering**: Omfattende undtagelseshåndtering med politikker for genforsøg
- **Konfigurationsadministration**: Miljøspecifikke indstillinger med validering

## ⚙️ Forudsætninger og opsætning

Kør fra `05-agentic-rag/code_samples`, så `document.md` kan slås op. Brug en C#-kerne (.NET Interactive) til notesbogen. De fastlåste SDK-pakker markerer nogle Responses- og værktøjstyper som eksperimentelle; eksemplerne tilvælger eksplicit disse diagnostikmeddelelser.

**Udviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med understøttelse af .NET 10 eller VS Code med C#-udvidelsen
- Azure-abonnement med adgang til Microsoft Foundry

**Påkrævede NuGet-pakker:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljø og tilladelser:** Log på med `az login`. Din identitet skal have rollen **Foundry User** på projektet for at kunne oprette agentversionen og bruge File Search. Følg [Kursusopsætning](../../00-course-setup/README.md) for at bekræfte projektadgangen. Angiv disse shellvariabler, eller læg dem i en ikke-sporet `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Udrulningen skal understøtte Responses og File Search. Appen uploader kun den medfølgende `document.md`, venter på indeksering og forespørger derefter den version, den har oprettet. Den forsøger at slette denne version, vektorlageret og den uploadede fil i `finally`. Hvis en kørsel afbrydes, skal du kontrollere projektet for efterladte elementer.

## 📊 Enterprise-RAG-mønstre

### Mønstre for dokumentadministration
- **Masseupload**: Effektiv behandling af store dokumentsamlinger
- **Trinvise opdateringer**: Tilføjelse og ændring af dokumenter i realtid
- **Versionsstyring**: Dokumentversionering og ændringssporing
- **Metadataadministration**: Omfattende dokumentattributter og taksonomi

### Mønstre for søgning og hentning
- **Hybridsøgning**: Kombination af semantisk søgning og søgning efter nøgleord for at opnå optimale resultater
- **Facetsøgning**: Filtrering og kategorisering i flere dimensioner
- **Relevansjustering**: Brugerdefinerede scoringsalgoritmer til domænespecifikke behov
- **Resultatrangering**: Avanceret rangering med integration af forretningslogik

### Sikkerhedsmønstre
- **Sikkerhed på dokumentniveau**: Finkornet adgangskontrol for hvert dokument
- **Dataklassificering**: Automatisk følsomhedsmærkning og -beskyttelse
- **Revisionsspor**: Omfattende logning af alle RAG-handlinger
- **Beskyttelse af personlige oplysninger**: Muligheder for registrering og redigering af personhenførbare oplysninger

## 🔒 Enterprise-sikkerhedsfunktioner

### Godkendelse og autorisation
`AIProjectClient` bruger din Azure CLI-identitet. Tildeling af projektroller, ikke instruktionerne i prompten, afgør, hvem der kan oprette agenter eller læse uploadede filer.

### Databeskyttelse
- **Kryptering**: Ende-til-ende-kryptering af dokumenter og søgeindekser
- **Adgangskontroller**: Integration med Microsoft Entra ID for bruger- og gruppetilladelser
- **Datalokalitet**: Kontrol af geografisk placering af data af hensyn til overholdelse af regler
- **Sikkerhedskopiering og gendannelse**: Automatiseret sikkerhedskopiering og katastrofeberedskab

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
- **Streamingbehandling**: Håndtering af store dokumenter uden hukommelsesproblemer
- **Ressourcepooling**: Effektiv genbrug af ressourcekrævende ressourcer
- **Garbage collection**: Optimerede mønstre for hukommelsesallokering
- **Forbindelsesadministration**: Korrekt livscyklusstyring af forbindelser til Azure-tjenester

### Cachelagringsstrategier
- **Forespørgselscache**: Cachelagring af ofte udførte søgninger
- **Dokumentcache**: Cachelagring af populære dokumenter i hukommelsen
- **Indekscache**: Optimeret cachelagring af vektorindekser
- **Resultatcache**: Intelligent cachelagring af genererede svar

## 📊 Enterprise-anvendelsestilfælde

### Vidensadministration
- **Virksomhedswiki**: Intelligent søgning på tværs af virksomhedens vidensbaser
- **Politikker og procedurer**: Automatiseret vejledning om overholdelse af regler og procedurer
- **Undervisningsmaterialer**: Intelligent hjælp til læring og udvikling
- **Forskningsdatabaser**: Analysesystemer til akademiske artikler og forskningsartikler

### Kundesupport
- **Supportvidensbase**: Automatiserede kundeservicesvar
- **Produktdokumentation**: Intelligent hentning af produktoplysninger
- **Fejlfindingsvejledninger**: Kontekstuel hjælp til problemløsning
- **FAQ-systemer**: Dynamisk generering af ofte stillede spørgsmål ud fra dokumentsamlinger

### Overholdelse af lovgivning
- **Analyse af juridiske dokumenter**: Intelligens til kontrakter og juridiske dokumenter
- **Overvågning af overholdelse**: Automatiseret kontrol af overholdelse af lovgivning
- **Risikovurdering**: Dokumentbaseret risikoanalyse og -rapportering
- **Revisionsstøtte**: Intelligent dokumentsøgning til revisioner

## 🚀 Produktionsudrulning

### Overvågning og observerbarhed
- **Application Insights**: Detaljeret telemetri og overvågning af ydeevne
- **Brugerdefinerede målepunkter**: Sporing og alarmering for virksomhedsspecifikke KPI'er
- **Distribueret sporing**: Sporing af anmodninger fra ende til ende på tværs af tjenester
- **Tilstandsdashboards**: Visualisering af systemtilstand og ydeevne i realtid

### Skalerbarhed og pålidelighed
- **Automatisk skalering**: Automatisk skalering baseret på belastning og ydeevnemålinger
- **Høj tilgængelighed**: Udrulning i flere regioner med failover-funktioner
- **Belastningstest**: Validering af ydeevne under belastningsforhold i enterprise-klassen
- **Katastrofeberedskab**: Automatiserede procedurer for sikkerhedskopiering og gendannelse

Klar til at bygge RAG-systemer i enterprise-klassen, der kan håndtere følsomme dokumenter i stor skala? Lad os designe intelligente videnssystemer til virksomheder! 🏢📖✨

## Kodeimplementering

[Notesbogsudgave](./05-dotnet-agent-framework.ipynb) · [Filbaseret app](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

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

1. **Pakkeinstallation**: Installation af de påkrævede NuGet-pakker til Azure AI Agents
2. **Miljøkonfiguration**: Indlæsning af indstillinger for Microsoft Foundry-slutpunkt og model
3. **Dokumentupload**: Upload af et dokument til RAG-behandling
4. **Oprettelse af vektorlager**: Oprettelse af et vektorlager til semantisk søgning
5. **Agentkonfiguration**: Opsætning af en AI-agent med funktioner til filsøgning
6. **Udførelse af forespørgsler**: Kørsel af forespørgsler mod det uploadede dokument

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->