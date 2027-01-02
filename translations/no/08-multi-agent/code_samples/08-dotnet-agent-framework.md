# 🤝 Arbeidsflytsystemer med flere agenter for virksomheter (.NET)

## 📋 Læringsmål

Denne notatboken viser hvordan du bygger avanserte systemer med flere agenter for virksomheter ved hjelp av Microsoft Agent Framework i .NET med Microsoft Foundry (Responses API). Du lærer å koordinere flere spesialiserte agenter som samarbeider gjennom strukturerte arbeidsflyter, og utnytte .NET-funksjoner for virksomheter til produksjonsklare løsninger.

**Funksjoner for arbeidsflyter med flere agenter for virksomheter som du skal bygge:**
- 👥 **Samarbeid mellom agenter**: Typesikker koordinering av agenter med validering ved kompilering
- 🔄 **Orkestrering av arbeidsflyter**: Deklarativ definisjon av arbeidsflyter med .NETs asynkrone mønstre
- 🎭 **Spesialisering av roller**: Sterkt typede agentpersonligheter og ekspertiseområder
- 🏢 **Integrasjon for virksomheter**: Produksjonsklare mønstre med overvåking og feilhåndtering

## ⚙️ Forutsetninger og oppsett

Agentene i dette eksemplet kjører i prosessen. De bruker prosjektets Responses API til modellinferens; de er ikke registrerte agentversjoner i Foundry. De låste SDK-pakkene markerer noen Responses- og verktøytyper som eksperimentelle; eksemplene slår uttrykkelig på disse diagnostikkmeldingene.

**Utviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med støtte for .NET 10 eller VS Code med C# utvidelse
- Microsoft Foundry-prosjekt med en modelldistribusjon som støtter Responses; logg på med `az login`

**Nødvendige NuGet-pakker:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljøkonfigurasjon** (skallvariabler eller en fil som ikke spores `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Kodeeksempel

Den komplette, fungerende koden for denne leksjonen er tilgjengelig i den tilhørende C# fil: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Slik kjører du eksemplet:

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

## Hva dette eksemplet viser

Dette arbeidsflytsystemet med flere agenter oppretter en tjeneste som gir reiseanbefalinger for hotellopphold, med to spesialiserte agenter:

1. **FrontDesk-agenten**: En reiseagent som gir anbefalinger om aktiviteter og steder
2. **Concierge-agenten**: Går gjennom anbefalingene for å sikre at opplevelsene er autentiske og ikke typiske turistfeller

Agentene samarbeider i en arbeidsflyt der:
- FrontDesk-agenten mottar den opprinnelige reiseforespørselen
- Concierge-agenten går gjennom anbefalingen og forbedrer den
- Arbeidsflyten strømmer svar i sanntid

## Sentrale begreper

### Koordinering av agenter
Eksemplet viser typesikker koordinering av agenter ved hjelp av Microsoft Agent Framework, med validering ved kompilering.

### Orkestrering av arbeidsflyter
Bruker deklarativ definisjon av arbeidsflyter med .NETs asynkrone mønstre for å koble flere agenter sammen i en kjede.

### Strømming av svar
Implementerer strømming av agentsvar i sanntid ved hjelp av asynkrone enumererbare samlinger og en hendelsesstyrt arkitektur.

### Integrasjon for virksomheter
Viser produksjonsklare mønstre, blant annet:
- Konfigurasjon med miljøvariabler
- Sikker håndtering av legitimasjon
- Feilhåndtering
- Asynkron behandling av hendelser

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->