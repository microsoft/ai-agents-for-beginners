# Arbetsflödessystem för flera agenter i företag (.NET)

## 📋 Lärandemål

Den här notebooken visar hur du bygger avancerade arbetsflödessystem för flera agenter på företagsnivå med Microsoft Agent Framework i .NET och Microsoft Foundry (Responses API). Du får lära dig att samordna flera specialiserade agenter som samarbetar genom strukturerade arbetsflöden och dra nytta av .NET:s företagsfunktioner för produktionsklara lösningar.

**Funktioner för flera agenter på företagsnivå som du får bygga:**
- 👥 **Samarbete mellan agenter**: Typsäker samordning av agenter med validering vid kompilering
- 🔄 **Orkestrering av arbetsflöden**: Deklarativ definition av arbetsflöden med .NET:s asynkrona mönster
- 🎭 **Specialisering av roller**: Starkt typade agentpersonligheter och expertisområden
- 🏢 **Företagsintegration**: Produktionsklara mönster med övervakning och felhantering

## ⚙️ Förutsättningar och konfiguration

Agenterna i det här exemplet körs i processen. De anropar projektets Responses API för modellinferens; de är inte registrerade agentversioner i Foundry. De låsta SDK-paketen markerar vissa Responses- och verktygstyper som experimentella; exemplen väljer uttryckligen att aktivera dessa diagnostikmeddelanden.

**Utvecklingsmiljö:**
- .NET 10 SDK eller senare
- Visual Studio med stöd för .NET 10 eller VS Code med C# tillägget
- Microsoft Foundry-projekt med en modelldistribution som stöder Responses; logga in med `az login`

**Nödvändiga NuGet-paket:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljökonfiguration** (skalmiljövariabler eller en ej versionshanterad `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kodexempel

Den fullständiga fungerande koden för den här lektionen finns i den tillhörande C# fil: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Så här kör du exemplet:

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

## Vad det här exemplet visar

Det här arbetsflödessystemet med flera agenter skapar en tjänst som rekommenderar hotell och resmål med två specialiserade agenter:

1. **FrontDesk-agenten**: En reseagent som rekommenderar aktiviteter och platser
2. **Concierge-agenten**: Granskar rekommendationer för att säkerställa att upplevelserna känns genuina och inte turistiga

Agenterna samarbetar i ett arbetsflöde där:
- FrontDesk-agenten tar emot den ursprungliga reseförfrågan
- Concierge-agenten granskar och förfinar rekommendationen
- Arbetsflödet strömmar svar i realtid

## Viktiga begrepp

### Samordning av agenter
Exemplet visar typsäker samordning av agenter med Microsoft Agent Framework och validering vid kompilering.

### Orkestrering av arbetsflöden
Använder deklarativ definition av arbetsflöden med .NET:s asynkrona mönster för att koppla samman flera agenter i en pipeline.

### Strömmande svar
Implementerar strömning av agentsvar i realtid med asynkrona uppräkningsbara samlingar och händelsestyrd arkitektur.

### Företagsintegration
Visar produktionsklara mönster, bland annat:
- Konfiguration med miljövariabler
- Säker hantering av autentiseringsuppgifter
- Felhantering
- Asynkron händelsebearbetning

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->