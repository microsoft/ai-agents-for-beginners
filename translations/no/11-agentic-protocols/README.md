# Bruk av agentiske protokoller (MCP, A2A og NLWeb)

[![Agentiske protokoller](../../../translated_images/no/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_

Etter hvert som bruken av AI-agenter øker, øker også behovet for protokoller som sikrer standardisering, sikkerhet og støtte for åpen innovasjon. I denne leksjonen skal vi gå gjennom tre protokoller som tar sikte på å dekke dette behovet – Model Context Protocol (MCP), Agent to Agent (A2A) og Natural Language Web (NLWeb).

## Innledning

I denne leksjonen skal vi gå gjennom:

• Hvordan **MCP** lar AI-agenter få tilgang til eksterne verktøy og data for å fullføre brukeroppgaver.

• Hvordan **A2A** muliggjør kommunikasjon og samarbeid mellom ulike AI-agenter.

• Hvordan **NLWeb** bringer grensesnitt på naturlig språk til alle nettsteder, slik at AI-agenter kan oppdage og samhandle med innholdet.

## Læringsmål

• **Identifisere** hovedformålet med og fordelene ved MCP, A2A og NLWeb i forbindelse med AI-agenter.

• **Forklare** hvordan hver protokoll legger til rette for kommunikasjon og samhandling mellom LLM-er, verktøy og andre agenter.

• **Gjenkjenne** de ulike rollene hver protokoll har i utviklingen av komplekse agentiske systemer.

## Model Context Protocol

Den **Model Context Protocol (MCP)** er en åpen standard som gir applikasjoner en standardisert måte å gi LLM-er kontekst og verktøy på. Dette gjør det mulig å bruke en «universell adapter» til ulike datakilder og verktøy som AI-agenter kan koble seg til på en konsekvent måte.

La oss se på komponentene i MCP, fordelene sammenlignet med direkte bruk av API-er, og et eksempel på hvordan AI-agenter kan bruke en MCP-server.

### Kjernekomponenter i MCP

MCP bruker en **klient-server-arkitektur** med følgende kjernekomponenter:

• **Verter** er LLM-applikasjoner (for eksempel et koderedigeringsprogram som VSCode) som oppretter forbindelsene til en MCP-server.

• **Klienter** er komponenter i vertsprogrammet som opprettholder én-til-én-forbindelser med servere.

• **Servere** er lette programmer som tilbyr bestemte funksjoner.

Protokollen omfatter tre grunnleggende primitiver, som er funksjonene en MCP-server kan tilby:

• **Verktøy**: Dette er avgrensede handlinger eller funksjoner en AI-agent kan kalle for å utføre en handling. En værtjeneste kan for eksempel tilby et «hent vær»-verktøy, eller en e-handelstjener kan tilby et «kjøp produkt»-verktøy. MCP-servere oppgir navnet og beskrivelsen til hvert verktøy samt skjemaet for inndata/og utdata i oversikten over funksjonene sine.

• **Ressurser**: Dette er skrivebeskyttede dataelementer eller dokumenter som en MCP-server kan tilby, og som klienter kan hente ved behov. Eksempler er filinnhold, databaseoppføringer eller loggfiler. Ressurser kan være tekst (som kode eller JSON) eller binærdata (som bilder eller PDF-filer).

• **Forespørsler**: Dette er forhåndsdefinerte maler med foreslåtte forespørsler, som gjør det mulig å utføre mer komplekse arbeidsflyter.

### Fordeler med MCP

MCP gir betydelige fordeler for AI-agenter:

• **Dynamisk oppdagelse av verktøy**: Agenter kan dynamisk motta en liste over tilgjengelige verktøy fra en server, sammen med beskrivelser av hva de gjør. Dette skiller seg fra tradisjonelle API-er, som ofte krever statisk koding for integrasjoner. Det betyr at enhver API-endring krever kodeoppdateringer. MCP gir en tilnærming der man «integrerer én gang», noe som gir større tilpasningsevne.

• **Samvirking mellom ulike LLM-er**: MCP fungerer på tvers av ulike LLM-er, noe som gir fleksibilitet til å bytte kjernemodell for å vurdere hvilken som gir best ytelse.

• **Standardisert sikkerhet**: MCP har en standardisert autentiseringsmetode, noe som gjør det enklere å skalere når man legger til tilgang til flere MCP-servere. Dette er enklere enn å håndtere ulike nøkler og autentiseringstyper for forskjellige tradisjonelle API-er.

### MCP-eksempel

![MCP-diagram](../../../translated_images/no/mcp-diagram.e4ca1cbd551444a1.webp)

Se for deg at en bruker vil bestille en flyreise ved hjelp av en AI-assistent som drives av MCP.

1. **Tilkobling**: AI-assistenten (MCP-klienten) kobler seg til en MCP-server som tilbys av et flyselskap.

2. **Oppdagelse av verktøy**: Klienten spør flyselskapets MCP-server: «Hvilke verktøy har dere tilgjengelig?» Serveren svarer med verktøy som «søk etter flyreiser» og «bestill flyreiser».

3. **Kall av verktøy**: Deretter ber du AI-assistenten: «Søk etter en flyreise fra Portland til Honolulu.» AI-assistenten bruker LLM-en sin til å finne ut at den må kalle verktøyet «søk etter flyreiser», og sender de relevante parameterne (avreisested, reisemål) til MCP-serveren.

4. **Utførelse og svar**: MCP-serveren fungerer som et omslag og foretar det faktiske kallet til flyselskapets interne bestillings-API. Deretter mottar den flyinformasjonen (f.eks. JSON-data) og sender den tilbake til AI-assistenten.

5. **Videre samhandling**: AI-assistenten viser flyalternativene. Når du har valgt en flyreise, kan assistenten kalle verktøyet «bestill flyreise» på den samme MCP-serveren og fullføre bestillingen.

## Agent-til-agent-protokoll (A2A)

Mens MCP fokuserer på å koble LLM-er til verktøy, tar **Agent-to-Agent (A2A) protokollen** det et skritt videre ved å muliggjøre kommunikasjon og samarbeid mellom ulike AI-agenter. A2A kobler sammen AI-agenter på tvers av ulike organisasjoner, miljøer og teknologistabler for å fullføre en felles oppgave.

Vi skal se på komponentene og fordelene ved A2A, samt et eksempel på hvordan det kan brukes i reiseapplikasjonen vår.

Den [reiseagent-notatboken](./code_samples/11-a2a-agent-framework.ipynb) videresender meldinger mellom agenter i én Python-prosess. Den bruker [standardoppsettet for kurset](../00-course-setup/README.md), ikke en A2A-klient eller -server.

Hvis du i stedet vil koble til en ekstern A2A-agent, installerer du [de valgfrie A2A-avhengighetene](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) i det samme miljøet. Kjør følgende fra roten av repositoriet: `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Dette installerer Microsofts forhåndsversjon av `agent-framework-a2a` adapteren og det kompatible `a2a-sdk` protokollbiblioteket. Se [Koble til en A2A-agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) for et eksempel på en klient.

### Kjernekomponenter i A2A

A2A fokuserer på å muliggjøre kommunikasjon mellom agenter og få dem til å samarbeide om å fullføre en deloppgave for brukeren. Hver komponent i protokollen bidrar til dette:

#### Agentkort

I likhet med hvordan en MCP-server deler en liste over verktøy, inneholder et agentkort:
- Agentens navn.
- En **beskrivelse av de generelle oppgavene** den utfører.
- En **liste over bestemte ferdigheter** med beskrivelser som hjelper andre agenter (eller til og med menneskelige brukere) med å forstå når og hvorfor de bør kalle denne agenten.
- Agentens **gjeldende endepunkt-URL** for agenten
- Agentens **versjon** og **funksjoner** som strømming av svar og push-varsler.

#### Agentutfører

Agentutføreren har ansvaret for å **sende konteksten fra brukerens samtale videre til den eksterne agenten**, Den eksterne agenten trenger dette for å forstå oppgaven som skal utføres. På en A2A-server bruker en agent sin egen store språkmodell (LLM) til å tolke innkommende forespørsler og utføre oppgaver ved hjelp av sine egne interne verktøy.

#### Artefakt

Når en ekstern agent har fullført den forespurte oppgaven, opprettes arbeidsresultatet som et artefakt. Et artefakt **inneholder resultatet av agentens arbeid**, en **beskrivelse av hva som ble fullført**, og **tekstlig kontekst** som sendes gjennom protokollen. Når artefaktet er sendt, lukkes forbindelsen til den eksterne agenten til den trengs igjen.

#### Hendelseskø

Denne komponenten brukes til å **håndtere oppdateringer og videresende meldinger**. Den er særlig viktig i produksjonsmiljøer for agentiske systemer, slik at forbindelsen mellom agenter ikke lukkes før en oppgave er fullført. Dette er spesielt viktig når det tar lang tid å fullføre oppgaver.

### Fordeler med A2A

• **Bedre samarbeid**: Det gjør det mulig for agenter fra ulike leverandører og plattformer å samhandle, dele kontekst og samarbeide, og legger til rette for sømløs automatisering på tvers av systemer som tradisjonelt ikke har vært tilkoblet.

• **Fleksibilitet i valg av modell**: Hver A2A-agent kan velge hvilken LLM den bruker til å behandle forespørslene sine. Dermed kan hver agent bruke en optimalisert eller finjustert modell, i motsetning til én enkelt LLM-tilkobling i enkelte MCP-scenarioer.

• **Innebygd autentisering**: Autentisering er integrert direkte i A2A-protokollen, som gir et robust sikkerhetsrammeverk for samhandling mellom agenter.

### A2A-eksempel

![A2A-diagram](../../../translated_images/no/A2A-Diagram.8666928d648acc26.webp)

La oss utvide eksempelet med reisebestilling, men denne gangen bruke A2A.

1. **Brukerforespørsel til flere agenter**: En bruker samhandler med en A2A-klient kalt «Reiseagent»/agent, for eksempel ved å si: «Bestill en hel reise til Honolulu for neste uke, inkludert fly, hotell og leiebil».

2. **Orkestrering utført av reiseagenten**: Reiseagenten mottar denne komplekse forespørselen. Den bruker LLM-en sin til å resonnere om oppgaven og finne ut at den må samhandle med andre spesialiserte agenter.

3. **Kommunikasjon mellom agenter**: Reiseagenten bruker deretter A2A-protokollen til å koble seg til underordnede agenter, for eksempel en «Flyselskapsagent», en «Hotellagent» og en «Bilutleieagent» som er opprettet av ulike selskaper.

4. **Delegert oppgaveutførelse**: Reiseagenten sender bestemte oppgaver til disse spesialiserte agentene (f.eks. «Finn flyreiser til Honolulu», «Bestill hotell», «Lei en bil»). Hver av disse spesialiserte agentene kjører sine egne LLM-er og bruker sine egne verktøy (som selv kan være MCP-servere), og utfører sin bestemte del av bestillingen.

5. **Samlet svar**: Når alle underordnede agenter har fullført oppgavene sine, sammenstiller reiseagenten resultatene (flydetaljer, hotellbekreftelse, leiebilbestilling) og sender et omfattende svar i samtalestil tilbake til brukeren.

## Natural Language Web (NLWeb)

Nettsteder har lenge vært den viktigste måten brukere får tilgang til informasjon og data på internett.

La oss se på de ulike komponentene i NLWeb, fordelene ved NLWeb og et eksempel på hvordan NLWeb fungerer, ved å ta utgangspunkt i reiseapplikasjonen vår.

### Komponenter i NLWeb

- **NLWeb-applikasjon (Kjernetjenestekode)**: Systemet som behandler spørsmål på naturlig språk. Det kobler sammen de ulike delene av plattformen for å lage svar. Du kan tenke på det som **motoren som driver funksjonene for naturlig språk** på et nettsted.

- **NLWeb-protokoll**: Dette er et **grunnleggende sett med regler for samhandling på naturlig språk** med et nettsted. Den sender tilbake svar i JSON-format (ofte ved bruk av Schema.org). Formålet er å danne et enkelt grunnlag for «AI-nettet», på samme måte som HTML gjorde det mulig å dele dokumenter på nettet.

- **MCP-server (endepunkt for Model Context Protocol)**: Hvert NLWeb-oppsett fungerer også som en **MCP-server**. Det betyr at den kan **dele verktøy (som en «spør»-metode) og data** med andre AI-systemer. I praksis gjør dette nettstedets innhold og funksjoner tilgjengelige for AI-agenter, slik at nettstedet kan bli en del av det større «agentøkosystemet».

- **Innebyggingsmodeller**: Disse modellene brukes til å **konvertere nettstedsinnhold til numeriske representasjoner kalt vektorer** (innebygginger). Disse vektorene fanger opp mening på en måte som datamaskiner kan sammenligne og søke i. De lagres i en spesialdatabase, og brukerne kan velge hvilken innebyggingsmodell de vil bruke.

- **Vektordatabase (Hentemekanisme)**: Denne databasen **lagrer innebyggingene av nettstedsinnholdet**. Når noen stiller et spørsmål, søker NLWeb raskt gjennom vektordatabasen for å finne den mest relevante informasjonen. Den viser en rask liste over mulige svar, rangert etter likhet. NLWeb fungerer med ulike vektorlagringssystemer som Qdrant, Snowflake, Milvus, Azure AI Search og Elasticsearch.

### NLWeb i praksis

![NLWeb](../../../translated_images/no/nlweb-diagram.c1e2390b310e5fe4.webp)

Tenk igjen på nettstedet vårt for reisebestilling, men denne gangen drives det av NLWeb.

1. **Innhenting av data**: Reisenettstedets eksisterende produktkataloger (f.eks. flyoversikter, hotellbeskrivelser, turpakker) formateres ved hjelp av Schema.org eller lastes inn via RSS-feeder. NLWeb-verktøyene henter inn disse strukturerte dataene, oppretter innebygginger og lagrer dem i en lokal eller ekstern vektordatabase.

2. **Naturlig språkforespørsel (Menneske)**: En bruker besøker nettstedet og skriver følgende i et chatgrensesnitt i stedet for å navigere i menyer: «Finn et familievennlig hotell i Honolulu med basseng for neste uke».

3. **Behandling i NLWeb**: NLWeb-applikasjonen mottar denne forespørselen. Den sender den til en LLM for tolkning, samtidig som den søker i vektordatabasen etter relevante hotelloppføringer.

4. **Presise resultater**: LLM-en bidrar til å tolke søkeresultatene fra databasen, finne de beste treffene ut fra kriteriene «familievennlig», «basseng» og «Honolulu», og deretter formulere et svar på naturlig språk. Det viktige er at svaret viser til faktiske hoteller fra nettstedets katalog, slik at oppdiktet informasjon unngås.

5. **Samhandling med AI-agent**: Ettersom NLWeb fungerer som en MCP-server, kan en ekstern AI-reiseagent også koble seg til NLWeb-instansen på dette nettstedet. AI-agenten kan deretter bruke `ask` MCP-metoden til å spørre nettstedet direkte: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb-instansen behandler forespørselen ved hjelp av databasen med restaurantinformasjon (hvis den er lastet inn), og returnerer et strukturert JSON-svar.

### Har du flere spørsmål om MCP/A2A/NLWeb?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Ressurser

- [MCP for nybegynnere](https://aka.ms/mcp-for-beginners)  
- [Agent Framework MCP-verktøy](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrer til MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-repoet](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Forrige leksjon

[AI-agenter i produksjon](../10-ai-agents-production/README.md)

## Neste leksjon

[Konteksteknikk for AI-agenter](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->