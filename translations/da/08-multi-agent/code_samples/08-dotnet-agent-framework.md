# 🤝 Multiagent-arbejdsgangssystemer til virksomheder (.NET)

## 📋 Læringsmål

Denne notesbog demonstrerer, hvordan man bygger avancerede multiagentsystemer i virksomhedsklasse ved hjælp af Microsoft Agent Framework i .NET med Microsoft Foundry (Responses API). Du lærer at orkestrere flere specialiserede agenter, der arbejder sammen gennem strukturerede arbejdsgange, og udnytte .NETs virksomhedsfunktioner til produktionsklare løsninger.

**Multiagentfunktioner til virksomheder, som du vil bygge:**
- 👥 **Agentsamarbejde**: Typesikker koordinering af agenter med validering ved kompilering
- 🔄 **Arbejdsgangsorkestrering**: Deklarativ definition af arbejdsgange med .NETs asynkrone mønstre
- 🎭 **Rollespecialisering**: Stærkt typede agentpersonligheder og ekspertiseområder
- 🏢 **Virksomhedsintegration**: Produktionsklare mønstre med overvågning og fejlhåndtering

## ⚙️ Forudsætninger og konfiguration

Agenterne i dette eksempel kører i processen. De kalder projektets Responses API til modelinferens; de er ikke registrerede agentversioner i Foundry. De fastlåste SDK-pakker markerer nogle Responses- og værktøjstyper som eksperimentelle; eksemplerne tilvælger eksplicit disse diagnosticeringer.

**Udviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med understøttelse af .NET 10 eller VS Code med C#-udvidelsen
- Et Microsoft Foundry-projekt med en modelinstallation, der understøtter Responses; log ind med `az login`

**Påkrævede NuGet-pakker:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljøkonfiguration** (shellvariabler eller en ikke-sporet `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kodeeksempel

Den komplette fungerende kode til denne lektion findes i den tilhørende C#-fil: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Sådan kører du eksemplet:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Eller ved hjælp af .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Hvad dette eksempel demonstrerer

Dette multiagent-arbejdsgangssystem opretter en tjeneste til rejseanbefalinger for hotelgæster med to specialiserede agenter:

1. **FrontDesk-agenten**: Et rejsebureau, der anbefaler aktiviteter og steder
2. **Concierge-agenten**: Gennemgår anbefalingerne for at sikre autentiske oplevelser, der ikke er turistede

Agenterne arbejder sammen i en arbejdsgang, hvor:
- FrontDesk-agenten modtager den oprindelige rejseforespørgsel
- Concierge-agenten gennemgår og forfiner anbefalingen
- Arbejdsgangen sender svarene løbende i realtid

## Centrale begreber

### Agentkoordinering
Eksemplet demonstrerer typesikker koordinering af agenter ved hjælp af Microsoft Agent Framework med validering ved kompilering.

### Arbejdsgangsorkestrering
Bruger deklarativ definition af arbejdsgange med .NETs asynkrone mønstre til at forbinde flere agenter i en pipeline.

### Streaming af svar
Implementerer streaming af agentsvar i realtid ved hjælp af asynkrone enumerables og hændelsesdrevet arkitektur.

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