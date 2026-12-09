# 🔍 Enterprise-RAG med Microsoft Foundry (.NET)

## 📋 Læringsmål

Bruk Microsoft Agent Framework og en versjonsstyrt Microsoft Foundry-agent til å svare på et spørsmål om reiseforsikring ved hjelp av den oppgitte `document.md`.

- Last opp dokumentet og vent til det er ferdig indeksert i et vektorarkiv.
- Gi agenten et File Search-verktøy som er begrenset til dette arkivet.
- Be om et svar med kildehenvisninger. Prøv et urelatert spørsmål for å se om agenten følger instruksjonen om å avslå.
- Fjern den opplastede filen, arkivet og agentversjonen etter øvelsen.

## 🎯 Arkitektur for Enterprise-RAG

### Sentrale enterprise-komponenter
- **Microsoft Foundry**: Administrert AI-plattform for virksomheter med sikkerhet og samsvar
- **Versjonsstyrte agenter**: En deklarativ Foundry-agentdefinisjon knytter File Search til vektorarkivet for denne kjøringen
- **Administrasjon av vektorarkiv**: Dokumentindeksering og -henting på enterprise-nivå
- **Identitetsintegrasjon**: Microsoft Entra ID-autentisering og rollebasert tilgangskontroll

### Fordeler med .NET for virksomheter
- **Typesikkerhet**: Validering ved kompilering av RAG-operasjoner og datastrukturer
- **Asynkron ytelse**: Ikke-blokkerende dokumentbehandling og søkeoperasjoner
- **Minnehåndtering**: Effektiv ressursutnyttelse for store dokumentsamlinger
- **Integrasjonsmønstre**: Integrering med Azure-tjenester med avhengighetsinjisering

## 🏗️ Teknisk arkitektur

### Enterprise-RAG-pipeline
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Sentrale .NET-komponenter
- **Azure.AI.Projects**: Opprett en versjonsstyrt agent, og hent prosjektavgrensede klienter for filer, vektorarkiv og Responses.
- **Azure.Identity**: Bruk `AzureCliCredential` etter `az login`.
- **Microsoft Agent Framework**: Tilpass den versjonsbundne Responses-klienten til en `AIAgent`, og still spørsmålet i en `AgentSession`.

## 🔧 Enterprise-funksjoner og -fordeler

Avsnittene om sikkerhet, skalering og distribusjon beskriver hensyn ved utvidelse av dette eksemplet, ikke kontroller som demonstrasjonen implementerer.

### Sikkerhet og samsvar
- **Microsoft Entra ID-integrasjon**: Identitetsadministrasjon og autentisering for virksomheter
- **Rollebasert tilgang**: Detaljerte tillatelser for dokumenttilgang og operasjoner
- **Databeskyttelse**: Kryptering av sensitive dokumenter i ro og under overføring
- **Revisjonslogging**: Omfattende aktivitetssporing for samsvarskrav

### Ytelse og skalerbarhet
- **Tilkoblingsutvalg**: Effektiv administrasjon av tilkoblinger til Azure-tjenester
- **Asynkron behandling**: Ikke-blokkerende operasjoner for scenarier med høy gjennomstrømning
- **Bufringsstrategier**: Intelligent bufring av dokumenter som åpnes ofte
- **Lastbalansering**: Distribuert behandling for distribusjoner i stor skala

### Administrasjon og overvåking
- **Tilstandskontroller**: Innebygd overvåking av RAG-systemkomponenter
- **Ytelsesmålinger**: Detaljert analyse av søkekvalitet og responstider
- **Feilhåndtering**: Omfattende unntakshåndtering med nye forsøk
- **Konfigurasjonsadministrasjon**: Miljøspesifikke innstillinger med validering

## ⚙️ Forutsetninger og oppsett

Kjør fra `05-agentic-rag/code_samples` slik at `document.md` blir funnet. Bruk en C#-kjerne (.NET Interactive) for notatblokken. De fastlåste SDK-pakkene merker enkelte Responses- og verktøytyper som eksperimentelle; eksemplene gir uttrykkelig samtykke til disse diagnostikkmeldingene.

**Utviklingsmiljø:**
- .NET 10 SDK eller nyere
- Visual Studio med støtte for .NET 10 eller VS Code med C#-utvidelsen
- Azure-abonnement med tilgang til Microsoft Foundry

**Nødvendige NuGet-pakker:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Miljø og tillatelser:** Logg på med `az login`. Identiteten din må ha rollen **Foundry User** på prosjektet for å opprette agentversjonen og bruke File Search. Følg [Kursoppsett](../../00-course-setup/README.md) for å bekrefte prosjekttilgangen. Angi disse skallvariablene, eller legg dem i en ikke-sporet `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Distribusjonen må støtte Responses og File Search. Appen laster bare opp den oppgitte `document.md`, venter på indeksering og sender deretter spørringer til versjonen den opprettet. Den forsøker å slette denne versjonen, vektorarkivet og den opplastede filen i `finally`. Hvis en kjøring blir avbrutt, må du se etter rester i prosjektet.

## 📊 RAG-mønstre for virksomheter

### Mønstre for dokumentadministrasjon
- **Masseopplasting**: Effektiv behandling av store dokumentsamlinger
- **Trinnvise oppdateringer**: Dokumenttillegg og -endringer i sanntid
- **Versjonskontroll**: Dokumentversjonering og endringssporing
- **Metadataadministrasjon**: Omfattende dokumentattributter og taksonomi

### Mønstre for søk og henting
- **Hybridsøk**: Kombinering av semantisk søk og søk etter nøkkelord for optimale resultater
- **Fasettert søk**: Flerdimensjonal filtrering og kategorisering
- **Relevansjustering**: Tilpassede rangeringsalgoritmer for domenespesifikke behov
- **Resultatrangering**: Avansert rangering med integrering av forretningslogikk

### Sikkerhetsmønstre
- **Sikkerhet på dokumentnivå**: Detaljert tilgangskontroll for hvert dokument
- **Dataklassifisering**: Automatisk merking av sensitivitet og beskyttelse
- **Revisjonsspor**: Omfattende logging av alle RAG-operasjoner
- **Personvern**: Funksjoner for å oppdage og redigere personopplysninger

## 🔒 Sikkerhetsfunksjoner for virksomheter

### Autentisering og autorisasjon
`AIProjectClient` bruker identiteten din fra Azure CLI. Rolletilordninger i prosjektet, ikke instruksjoner i ledeteksten, styrer hvem som kan opprette agenter eller lese opplastede filer.

### Databeskyttelse
- **Kryptering**: Ende-til-ende-kryptering for dokumenter og søkeindekser
- **Tilgangskontroller**: Integrering med Microsoft Entra ID for bruker- og gruppetillatelser
- **Datalagringssted**: Kontroller for geografisk plassering av data for samsvar
- **Sikkerhetskopiering og gjenoppretting**: Funksjoner for automatisert sikkerhetskopiering og katastrofegjenoppretting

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
- **Strømmebehandling**: Behandle store dokumenter uten minneproblemer
- **Ressurspooling**: Effektiv gjenbruk av kostbare ressurser
- **Søppelrydding**: Optimaliserte mønstre for minneallokering
- **Tilkoblingsadministrasjon**: Riktig livssyklushåndtering av tilkoblinger til Azure-tjenester

### Bufringsstrategier
- **Spørringsbufring**: Bufre søk som utføres ofte
- **Dokumentbufring**: Bufring av ofte brukte dokumenter i minnet
- **Indeksbufring**: Optimalisert bufring av vektorindekser
- **Resultatbufring**: Intelligent bufring av genererte svar

## 📊 Bruksområder for RAG i virksomheter

### Kunnskapsadministrasjon
- **Bedriftswiki**: Intelligent søk på tvers av bedriftens kunnskapsbaser
- **Retningslinjer og prosedyrer**: Automatisert veiledning om samsvar og prosedyrer
- **Opplæringsmateriell**: Intelligent støtte til læring og utvikling
- **Forskningsdatabaser**: Analysesystemer for akademiske artikler og forskningsartikler

### Kundestøtte
- **Kunnskapsbase for kundestøtte**: Automatiserte svar på kundehenvendelser
- **Produktdokumentasjon**: Intelligent henting av produktinformasjon
- **Feilsøkingsveiledninger**: Kontekstuell hjelp til problemløsning
- **FAQ-systemer**: Dynamisk generering av ofte stilte spørsmål fra dokumentsamlinger

### Regelverkssamsvar
- **Juridisk dokumentanalyse**: Intelligens for kontrakter og juridiske dokumenter
- **Samsvarsovervåking**: Automatisert kontroll av samsvar med regelverk
- **Risikovurdering**: Dokumentbasert risikoanalyse og rapportering
- **Revisjonsstøtte**: Intelligent dokumentsøk ved revisjoner

## 🚀 Produksjonsdistribusjon

### Overvåking og observerbarhet
- **Application Insights**: Detaljert telemetri og ytelsesovervåking
- **Egendefinerte måledata**: Sporing og varsling av virksomhetsspesifikke KPI-er
- **Distribuert sporing**: Sporing av forespørsler fra ende til ende på tvers av tjenester
- **Tilstandsdashbord**: Visualisering av systemtilstand og ytelse i sanntid

### Skalerbarhet og pålitelighet
- **Automatisk skalering**: Automatisk skalering basert på belastning og ytelsesmålinger
- **Høy tilgjengelighet**: Distribusjon i flere regioner med funksjoner for failover
- **Belastningstesting**: Validering av ytelse under belastningsforhold på enterprise-nivå
- **Katastrofegjenoppretting**: Automatiserte prosedyrer for sikkerhetskopiering og gjenoppretting

Klar til å bygge RAG-systemer på enterprise-nivå som kan håndtere sensitive dokumenter i stor skala? La oss utforme intelligente kunnskapssystemer for virksomheter! 🏢📖✨

## Kodeimplementering

[Notatblokkutgave](./05-dotnet-agent-framework.ipynb) · [Filbasert app](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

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
2. **Miljøkonfigurasjon**: Innlasting av endepunkt- og modellinnstillinger for Microsoft Foundry
3. **Dokumentopplasting**: Opplasting av et dokument for RAG-behandling
4. **Opprettelse av vektorarkiv**: Opprettelse av et vektorarkiv for semantisk søk
5. **Agentkonfigurasjon**: Oppsett av en AI-agent med funksjoner for filsøk
6. **Spørringskjøring**: Kjøring av spørringer mot det opplastede dokumentet

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->