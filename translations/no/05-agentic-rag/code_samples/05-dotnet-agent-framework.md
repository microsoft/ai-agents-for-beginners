# 🔍 Enterprise-RAG med Microsoft Foundry (.NET)

## 📋 Læringsmål

Bruk Microsoft Agent Framework og en versjonert Microsoft Foundry-agent til å svare på et spørsmål om reiseforsikring basert på det angitte `document.md`.

- Last opp dokumentet, og vent til det er ferdig indeksert i et vektorlager.
- Gi agenten et File Search-verktøy som er begrenset til dette lageret.
- Be om et svar med kildehenvisninger. Prøv et spørsmål som ikke er relatert, for å se om agenten følger instruksjonen om å avslå.
- Fjern den opplastede filen, lageret og agentversjonen etter øvelsen.

## 🎯 Enterprise-RAG-arkitektur

### Sentrale enterprise-komponenter
- **Microsoft Foundry**: Administrert AI-plattform for virksomheter med sikkerhet og samsvar
- **Versjonerte agenter**: En deklarativ Foundry-agentdefinisjon knytter File Search til vektorlagret for denne kjøringen
- **Administrasjon av vektorlager**: Dokumentindeksering og -gjenfinning på enterprise-nivå
- **Identitetsintegrasjon**: Microsoft Entra ID-autentisering og rollebasert tilgangskontroll

### Fordeler med .NET for virksomheter
- **Typesikkerhet**: Validering ved kompilering av RAG-operasjoner og datastrukturer
- **Asynkron ytelse**: Ikke-blokkerende dokumentbehandling og søkeoperasjoner
- **Minnehåndtering**: Effektiv ressursutnyttelse for store dokumentsamlinger
- **Integrasjonsmønstre**: Opprinnelig integrasjon med Azure-tjenester og avhengighetsinjeksjon

## 🏗️ Teknisk arkitektur

### Enterprise-RAG-pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Sentrale .NET-komponenter
- **Azure.AI.Projects**: Opprett en versjonert agent, og hent prosjektavgrensede klienter for filer, vektorlager og Responses.
- **Azure.Identity**: Bruk `AzureCliCredential` etter `az login`.
- **Microsoft Agent Framework**: Tilpass den versjonsbundne Responses-klienten til en `AIAgent` og still spørsmålet i en `AgentSession`.

## 🔧 Enterprise-funksjoner og fordeler

Avsnittene om sikkerhet, skalering og distribusjon beskriver hensyn ved utvidelse av dette eksemplet, ikke kontroller som er implementert i demonstrasjonen.

### Sikkerhet og samsvar
- **Microsoft Entra ID-integrasjon**: Identitetsadministrasjon og autentisering for virksomheter
- **Rollebasert tilgang**: Detaljerte tillatelser for dokumenttilgang og operasjoner
- **Databeskyttelse**: Kryptering av sensitive dokumenter i ro og under overføring
- **Revisjonslogging**: Omfattende aktivitetssporing for å oppfylle samsvarskrav

### Ytelse og skalerbarhet
- **Tilkoblingspooling**: Effektiv administrasjon av tilkoblinger til Azure-tjenester
- **Asynkron behandling**: Ikke-blokkerende operasjoner for scenarier med høy gjennomstrømning
- **Strategier for hurtigbufring**: Intelligent hurtigbufring av dokumenter som åpnes ofte
- **Lastbalansering**: Distribuert behandling for storskala distribusjoner

### Administrasjon og overvåking
- **Tilstandskontroller**: Innebygd overvåking av RAG-systemkomponenter
- **Ytelsesmålinger**: Detaljert analyse av søkekvalitet og svartider
- **Feilhåndtering**: Omfattende unntakshåndtering med nye forsøk
- **Konfigurasjonsadministrasjon**: Miljøspesifikke innstillinger med validering

## ⚙️ Forutsetninger og oppsett

Kjør fra `05-agentic-rag/code_samples` slik at `document.md` løses. Bruk en C# (.NET Interactive) kjerne for notatblokken. De fastlåste SDK-pakkene merker enkelte Responses- og verktøytyper som eksperimentelle; eksemplene aktiverer eksplisitt disse diagnostikkmeldingene.

**Utviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med støtte for .NET 10 eller VS Code med C# utvidelse
- Azure-abonnement med tilgang til Microsoft Foundry

**Nødvendige NuGet-pakker:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljø og tillatelser:** Logg på med `az login`. Identiteten din trenger **Foundry User** -rollen på prosjektet for å opprette agentversjonen og bruke File Search. Følg [Kursoppsett](../../00-course-setup/README.md) for å bekrefte prosjekttilgangen. Angi disse skallvariablene, eller legg dem i en fil som ikke spores av versjonskontroll `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Distribusjonen må støtte Responses og File Search. Appen laster bare opp den angitte `document.md`, venter på indeksering og sender deretter spørringer til versjonen den opprettet. Den prøver å slette denne versjonen, vektorlagret og den opplastede filen i `finally`. Hvis en kjøring avbrytes, må du kontrollere om det ligger igjen ressurser i prosjektet.

## 📊 Enterprise-RAG-mønstre

### Mønstre for dokumentadministrasjon
- **Masseopplasting**: Effektiv behandling av store dokumentsamlinger
- **Trinnvise oppdateringer**: Sanntidsbasert tillegg og endring av dokumenter
- **Versjonskontroll**: Dokumentversjonering og endringssporing
- **Metadataadministrasjon**: Detaljerte dokumentattributter og taksonomi

### Mønstre for søk og gjenfinning
- **Hybrid søk**: Kombinering av semantisk søk og nøkkelordsøk for best mulige resultater
- **Fasettert søk**: Filtrering og kategorisering i flere dimensjoner
- **Justering av relevans**: Tilpassede poengsettingsalgoritmer for domenespesifikke behov
- **Resultatrangering**: Avansert rangering med integrering av forretningslogikk

### Sikkerhetsmønstre
- **Sikkerhet på dokumentnivå**: Detaljert tilgangskontroll for hvert dokument
- **Dataklassifisering**: Automatisk merking og beskyttelse etter sensitivitet
- **Revisjonsspor**: Omfattende logging av alle RAG-operasjoner
- **Personvern**: Funksjoner for oppdaging og maskering av personopplysninger

## 🔒 Sikkerhetsfunksjoner for virksomheter

### Autentisering og autorisasjon
`AIProjectClient` bruker identiteten din fra Azure CLI. Rolletilordninger i prosjektet, ikke instruksjoner i ledeteksten, avgjør hvem som kan opprette agenter eller lese opplastede filer.

### Databeskyttelse
- **Kryptering**: Fullstendig kryptering av dokumenter og søkeindekser
- **Tilgangskontroller**: Integrering med Microsoft Entra ID for bruker- og gruppetillatelser
- **Datalagringssted**: Kontroll over geografisk plassering av data for å oppfylle samsvarskrav
- **Sikkerhetskopiering og gjenoppretting**: Automatisert sikkerhetskopiering og funksjoner for nødgjenoppretting

## 📈 Ytelsesoptimalisering

### Mønstre for asynkron behandling
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Minnehåndtering
- **Strømmebehandling**: Håndter store dokumenter uten minneproblemer
- **Ressurspooling**: Effektiv gjenbruk av ressurskrevende ressurser
- **Garbage collection**: Optimaliserte mønstre for minneallokering
- **Tilkoblingsadministrasjon**: Riktig livssyklushåndtering av tilkoblinger til Azure-tjenester

### Strategier for hurtigbufring
- **Hurtigbufring av spørringer**: Bufre søk som kjøres ofte
- **Hurtigbufring av dokumenter**: Hurtigbufring i minnet for ofte brukte dokumenter
- **Hurtigbufring av indekser**: Optimalisert hurtigbufring av vektorindekser
- **Hurtigbufring av resultater**: Intelligent hurtigbufring av genererte svar

## 📊 Bruksområder for virksomheter

### Kunnskapsadministrasjon
- **Bedriftswiki**: Intelligent søk i bedriftens kunnskapsbaser
- **Retningslinjer og prosedyrer**: Automatisert veiledning om samsvar og prosedyrer
- **Opplæringsmateriell**: Intelligent støtte for læring og utvikling
- **Forskningsdatabaser**: Systemer for analyse av akademiske artikler og forskningsartikler

### Kundestøtte
- **Kunnskapsbase for kundestøtte**: Automatiserte kundeservicesvar
- **Produktdokumentasjon**: Intelligent gjenfinning av produktinformasjon
- **Feilsøkingsveiledninger**: Kontekstuell problemløsningsstøtte
- **Spørsmål og svar-systemer**: Dynamisk generering av vanlige spørsmål fra dokumentsamlinger

### Regelverksetterlevelse
- **Juridisk dokumentanalyse**: Intelligent analyse av kontrakter og juridiske dokumenter
- **Samsvarsovervåking**: Automatisert kontroll av regelverksetterlevelse
- **Risikovurdering**: Dokumentbasert risikoanalyse og rapportering
- **Revisjonsstøtte**: Intelligent dokumentgjenfinning for revisjoner

## 🚀 Produksjonsdistribusjon

### Overvåking og observerbarhet
- **Application Insights**: Detaljert telemetri og ytelsesovervåking
- **Tilpassede måleverdier**: Sporing og varsling av virksomhetsspesifikke KPI-er
- **Distribuert sporing**: Sporing av forespørsler fra ende til ende på tvers av tjenester
- **Tilstandsdashbord**: Visualisering av systemtilstand og ytelse i sanntid

### Skalerbarhet og pålitelighet
- **Automatisk skalering**: Automatisk skalering basert på belastning og ytelsesmålinger
- **Høy tilgjengelighet**: Distribusjon i flere regioner med funksjoner for redundans
- **Lasttesting**: Validering av ytelse under belastning på enterprise-nivå
- **Nødgjenoppretting**: Automatiserte prosedyrer for sikkerhetskopiering og gjenoppretting

Klar til å bygge RAG-systemer på enterprise-nivå som kan håndtere sensitive dokumenter i stor skala? La oss utforme intelligente kunnskapssystemer for virksomheten! 🏢📖✨

## Kodeimplementering

[Notatblokkversjon](./05-dotnet-agent-framework.ipynb) · [Filbasert app](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Slik kjører du eksemplet:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Eller bruk `dotnet run` direkte:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Koden demonstrerer:

1. **Pakkeinstallasjon**: Installering av nødvendige NuGet-pakker for Azure AI Agents
2. **Miljøkonfigurasjon**: Innlasting av innstillinger for Microsoft Foundry-endepunkt og modell
3. **Dokumentopplasting**: Opplasting av et dokument for RAG-behandling
4. **Oppretting av vektorlager**: Oppretting av et vektorlager for semantisk søk
5. **Agentkonfigurasjon**: Oppsett av en AI-agent med funksjoner for filsøk
6. **Spørringskjøring**: Kjøring av spørringer mot det opplastede dokumentet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->