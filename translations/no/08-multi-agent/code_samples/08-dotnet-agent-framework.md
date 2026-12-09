# 🤝 Multiagentsystemer for virksomheter (.NET)

## 📋 Læringsmål

Denne notatboken demonstrerer hvordan du bygger avanserte multiagentsystemer på bedriftsnivå ved hjelp av Microsoft Agent Framework i .NET med Microsoft Foundry (Responses API). Du lærer å koordinere flere spesialiserte agenter som samarbeider gjennom strukturerte arbeidsflyter, og utnytter .NETs funksjoner for virksomheter til å lage produksjonsklare løsninger.

**Funksjoner for multiagentsystemer for virksomheter som du skal bygge:**
- 👥 **Agentsamarbeid**: Typesikker koordinering av agenter med validering ved kompilering
- 🔄 **Arbeidsflytorkestrering**: Deklarativ definisjon av arbeidsflyt med .NETs asynkrone mønstre
- 🎭 **Spesialisering av roller**: Sterkt typede agentpersonligheter og ekspertiseområder
- 🏢 **Integrering for virksomheter**: Produksjonsklare mønstre med overvåking og feilbehandling

## ⚙️ Forutsetninger og oppsett

Agentene i dette eksemplet kjører i prosessen. De kaller prosjektets Responses API for modellinferens; de er ikke registrerte agentversjoner i Foundry. De fastlåste SDK-pakkene markerer enkelte Responses- og verktøytyper som eksperimentelle; eksemplene aktiverer uttrykkelig disse diagnostikkmeldingene.

**Utviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med støtte for .NET 10 eller VS Code med C#-utvidelsen
- Microsoft Foundry-prosjekt med en Responses-kompatibel modelldistribusjon; logg på med `az login`

**Nødvendige NuGet-pakker:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljøkonfigurasjon** (skallvariabler eller en fil som ikke spores av versjonskontroll, `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kodeeksempel

Den komplette, fungerende koden for denne leksjonen finnes i den tilhørende C#-filen: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Slik kjører du eksemplet:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Eller ved hjelp av .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Hva dette eksemplet demonstrerer

Dette systemet for arbeidsflyt med flere agenter oppretter en tjeneste for hotellanbefalinger med to spesialiserte agenter:

1. **FrontDesk-agent**: En reiseagent som anbefaler aktiviteter og steder
2. **Concierge-agent**: Gjennomgår anbefalinger for å sikre autentiske opplevelser uten typiske turistattraksjoner

Agentene samarbeider i en arbeidsflyt der:
- FrontDesk-agenten mottar den opprinnelige reiseforespørselen
- Concierge-agenten gjennomgår og forbedrer anbefalingen
- Arbeidsflyten strømmer svar i sanntid

## Nøkkelbegreper

### Agentkoordinering
Eksemplet demonstrerer typesikker agentkoordinering ved hjelp av Microsoft Agent Framework, med validering ved kompilering.

### Arbeidsflytorkestrering
Bruker en deklarativ definisjon av arbeidsflyt med .NETs asynkrone mønstre for å koble sammen flere agenter i en pipeline.

### Strømming av svar
Implementerer strømming av agentsvar i sanntid ved hjelp av asynkrone enumerables og hendelsesdrevet arkitektur.

### Integrering for virksomheter
Viser produksjonsklare mønstre, inkludert:
- Konfigurasjon med miljøvariabler
- Sikker håndtering av legitimasjon
- Feilbehandling
- Asynkron hendelsesbehandling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->