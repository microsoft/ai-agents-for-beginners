# 🤝 Virksomhedssystemer til arbejdsgange med flere agenter (.NET)

## 📋 Læringsmål

Denne notesbog viser, hvordan man bygger avancerede multiagentsystemer til virksomheder ved hjælp af Microsoft Agent Framework i .NET med Microsoft Foundry (Responses API). Du lærer at orkestrere flere specialiserede agenter, der arbejder sammen gennem strukturerede arbejdsgange, og udnytte .NETs virksomhedsfunktioner til produktionsklare løsninger.

**Virksomhedsfunktioner med flere agenter, som du kommer til at bygge:**
- 👥 **Agentsamarbejde**: Typesikker koordinering af agenter med validering ved kompilering
- 🔄 **Orkestrering af arbejdsgange**: Deklarativ definition af arbejdsgange med .NETs asynkrone mønstre
- 🎭 **Specialisering af roller**: Stærkt typede agentpersonligheder og ekspertiseområder
- 🏢 **Virksomhedsintegration**: Produktionsklare mønstre med overvågning og fejlhåndtering

## ⚙️ Forudsætninger og opsætning

Agenterne i dette eksempel kører i processen. De kalder projektets Responses API for modelinferens; de er ikke registrerede agentversioner i Foundry. De fastlåste SDK-pakker markerer nogle Responses- og værktøjstyper som eksperimentelle; eksemplerne tilvælger udtrykkeligt disse diagnosticeringer.

**Udviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med understøttelse af .NET 10 eller VS Code med C# udvidelse
- Microsoft Foundry-projekt med en modelinstallation, der understøtter Responses; log ind med `az login`

**Påkrævede NuGet-pakker:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljøkonfiguration** (shellvariabler eller en fil, der ikke spores i versionsstyringen `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kodeeksempel

Den komplette, fungerende kode til denne lektion findes i den tilhørende C# fil: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Sådan kører du eksemplet:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Eller med .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Hvad dette eksempel viser

Dette workflow-system med flere agenter opretter en tjeneste, der anbefaler hoteller og rejser, med to specialiserede agenter:

1. **FrontDesk-agent**: En rejseagent, der anbefaler aktiviteter og steder
2. **Concierge-agent**: Gennemgår anbefalinger for at sikre autentiske oplevelser, der ikke er præget af turisme

Agenterne arbejder sammen i en arbejdsgang, hvor:
- FrontDesk-agenten modtager den oprindelige rejseforespørgsel
- Concierge-agenten gennemgår og forbedrer anbefalingen
- Arbejdsgangen sender svar løbende i realtid

## Nøglebegreber

### Agentkoordinering
Eksemplet viser typesikker koordinering af agenter med Microsoft Agent Framework og validering ved kompilering.

### Orkestrering af arbejdsgange
Bruger en deklarativ definition af arbejdsgange med .NETs asynkrone mønstre til at forbinde flere agenter i en pipeline.

### Streaming af svar
Implementerer streaming af agentsvar i realtid ved hjælp af asynkrone enumerables og en hændelsesdrevet arkitektur.

### Virksomhedsintegration
Viser produktionsklare mønstre, herunder:
- Konfiguration af miljøvariabler
- Sikker håndtering af legitimationsoplysninger
- Fejlhåndtering
- Asynkron hændelsesbehandling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->