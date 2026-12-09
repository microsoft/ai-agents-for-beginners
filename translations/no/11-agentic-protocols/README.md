# Bruk av agentprotokoller (MCP, A2A og NLWeb)

[![Agentprotokoller](../../../translated_images/no/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_

Etter hvert som bruken av AI-agenter øker, øker også behovet for protokoller som sikrer standardisering og sikkerhet, og støtter åpen innovasjon. I denne leksjonen skal vi gå gjennom tre protokoller som tar sikte på å møte dette behovet – Model Context Protocol (MCP), Agent to Agent (A2A) og Natural Language Web (NLWeb).

## Introduksjon

I denne leksjonen skal vi gå gjennom:

• Hvordan **MCP** gir AI-agenter tilgang til eksterne verktøy og data for å fullføre brukeroppgaver.

•  Hvordan **A2A** muliggjør kommunikasjon og samarbeid mellom ulike AI-agenter.

• Hvordan **NLWeb** gir naturlige språkgrensesnitt til alle nettsteder, slik at AI-agenter kan oppdage og samhandle med innholdet.

## Læringsmål

• **Identifisere** kjerneformålet med og fordelene ved MCP, A2A og NLWeb i sammenheng med AI-agenter.

• **Forklare** hvordan hver protokoll legger til rette for kommunikasjon og samhandling mellom LLM-er, verktøy og andre agenter.

• **Forstå** de ulike rollene hver protokoll spiller når man bygger komplekse agentsystemer.

## Model Context Protocol

**Model Context Protocol (MCP)** er en åpen standard som gir applikasjoner en standardisert måte å tilby kontekst og verktøy til LLM-er på. Dette gir en «universell adapter» til ulike datakilder og verktøy som AI-agenter kan koble seg til på en konsistent måte.

La oss se på komponentene i MCP, fordelene sammenlignet med direkte bruk av API-er og et eksempel på hvordan AI-agenter kan bruke en MCP-server.

### Kjernekomponenter i MCP

MCP bruker en **klient-server-arkitektur**, og kjernekomponentene er:

• **Verter** er LLM-applikasjoner (for eksempel et koderedigeringsprogram som VSCode) som oppretter forbindelsene til en MCP-server.

• **Klienter** er komponenter i vertsprogrammet som opprettholder én-til-én-forbindelser med servere.

• **Servere** er lette programmer som tilbyr bestemte funksjoner.

Protokollen omfatter tre grunnleggende primitiver, som er funksjonene til en MCP-server:

• **Verktøy**: Dette er avgrensede handlinger eller funksjoner som en AI-agent kan kalle for å utføre en handling. En værtjeneste kan for eksempel tilby et verktøy for å «hente været», eller en e-handelstjeneste kan tilby et verktøy for å «kjøpe produkt». MCP-servere annonserer navn, beskrivelse og inn-/utdataskjema for hvert verktøy i oversikten over funksjonene sine.

• **Ressurser**: Dette er skrivebeskyttede dataelementer eller dokumenter som en MCP-server kan tilby, og som klienter kan hente ved behov. Eksempler omfatter filinnhold, databaseoppføringer eller loggfiler. Ressurser kan være tekst (som kode eller JSON) eller binære data (som bilder eller PDF-filer).

• **Ledetekster**: Dette er forhåndsdefinerte maler som gir forslag til ledetekster og legger til rette for mer komplekse arbeidsflyter.

### Fordeler med MCP

MCP gir betydelige fordeler for AI-agenter:

• **Dynamisk oppdagelse av verktøy**: Agenter kan dynamisk motta en liste over tilgjengelige verktøy fra en server, sammen med beskrivelser av hva de gjør. Dette skiller seg fra tradisjonelle API-er, som ofte krever statisk koding for integrasjoner. Det betyr at enhver endring i et API gjør det nødvendig å oppdatere koden. MCP tilbyr en «integrer én gang»-tilnærming, noe som gir større tilpasningsevne.

• **Samvirke på tvers av LLM-er**: MCP fungerer med ulike LLM-er og gjør det mulig å bytte kjernemodeller for å finne ut hvilke som gir bedre ytelse.

• **Standardisert sikkerhet**: MCP har en standardisert autentiseringsmetode, noe som gjør det enklere å skalere når man legger til tilgang til flere MCP-servere. Dette er enklere enn å administrere ulike nøkler og autentiseringstyper for forskjellige tradisjonelle API-er.

### Eksempel på MCP

![MCP-diagram](../../../translated_images/no/mcp-diagram.e4ca1cbd551444a1.webp)

Se for deg at en bruker vil bestille en flyreise ved hjelp av en AI-assistent som drives av MCP.

1. **Tilkobling**: AI-assistenten (MCP-klienten) kobler seg til en MCP-server som tilbys av et flyselskap.

2. **Oppdagelse av verktøy**: Klienten spør flyselskapets MCP-server: «Hvilke verktøy har dere tilgjengelige?» Serveren svarer med verktøy som «søk etter flyreiser» og «bestill flyreiser».

3. **Kall av verktøy**: Deretter ber du AI-assistenten: «Søk etter en flyreise fra Portland til Honolulu.» AI-assistenten bruker LLM-en sin til å finne ut at den må kalle verktøyet «søk etter flyreiser», og sender de relevante parameterne (avreisested, reisemål) til MCP-serveren.

4. **Utførelse og svar**: MCP-serveren fungerer som et omslag og foretar det faktiske kallet til flyselskapets interne bestillings-API. Deretter mottar den flyinformasjonen (for eksempel JSON-data) og sender den tilbake til AI-assistenten.

5. **Videre samhandling**: AI-assistenten presenterer flyalternativene. Når du har valgt en flyreise, kan assistenten kalle verktøyet «bestill flyreise» på den samme MCP-serveren og fullføre bestillingen.

## Agent-to-Agent-protokollen (A2A)

MCP fokuserer på å koble LLM-er til verktøy, mens **Agent-to-Agent-protokollen (A2A)** tar det et steg videre ved å muliggjøre kommunikasjon og samarbeid mellom ulike AI-agenter. A2A kobler AI-agenter på tvers av ulike organisasjoner, miljøer og teknologistakker for å utføre en felles oppgave.

Vi skal se på komponentene og fordelene ved A2A, samt et eksempel på hvordan protokollen kan brukes i reiseapplikasjonen vår.

[Reiseagent-notatboken](./code_samples/11-a2a-agent-framework.ipynb) sender meldinger mellom agenter i én Python-prosess. Den bruker [standardoppsettet for kurset](../00-course-setup/README.md), ikke en A2A-klient eller -server.

Hvis du i stedet vil koble til en ekstern A2A-agent, installerer du [valgfrie A2A-avhengigheter](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) i det samme miljøet. Kjør `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt` fra roten av repositoriet. Dette installerer Microsofts `agent-framework-a2a`-adapter i forhåndsversjon og det kompatible `a2a-sdk`-protokollbiblioteket. Se [Koble til en A2A-agent](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) for et klienteksempel.

### Kjernekomponenter i A2A

A2A fokuserer på å muliggjøre kommunikasjon mellom agenter og samarbeid mellom dem for å fullføre en deloppgave for brukeren. Hver komponent i protokollen bidrar til dette:

#### Agentkort

På samme måte som en MCP-server deler en liste over verktøy, inneholder et agentkort:
- Agentens navn.
- En **beskrivelse av de generelle oppgavene** den utfører.
- En **liste over bestemte ferdigheter** med beskrivelser som hjelper andre agenter (eller til og med menneskelige brukere) med å forstå når og hvorfor de bør kalle denne agenten.
- Agentens **gjeldende endepunkt-URL**
- Agentens **versjon** og **funksjoner**, for eksempel strømming av svar og push-varsler.

#### Agentkjører

Agentkjøreren har ansvar for å **videreformidle konteksten fra brukerens chat til den eksterne agenten**. Den eksterne agenten trenger denne informasjonen for å forstå oppgaven som skal fullføres. På en A2A-server bruker en agent sin egen store språkmodell (LLM) til å tolke innkommende forespørsler og utføre oppgaver ved hjelp av sine egne interne verktøy.

#### Artefakt

Når en ekstern agent har fullført den forespurte oppgaven, opprettes arbeidet dens som et artefakt. Et artefakt **inneholder resultatet av agentens arbeid**, en **beskrivelse av det som ble fullført** og **tekstkonteksten** som sendes gjennom protokollen. Når artefaktet er sendt, lukkes forbindelsen til den eksterne agenten til det blir behov for den igjen.

#### Hendelseskø

Denne komponenten brukes til å **håndtere oppdateringer og videreformidle meldinger**. Den er særlig viktig i produksjon for agentsystemer, slik at forbindelsen mellom agenter ikke lukkes før en oppgave er fullført. Dette er spesielt viktig når det kan ta lang tid å fullføre oppgaver.

### Fordeler med A2A

• **Bedre samarbeid**: Protokollen gjør det mulig for agenter fra ulike leverandører og plattformer å samhandle, dele kontekst og samarbeide, slik at automatisering på tvers av systemer som tradisjonelt ikke har vært koblet sammen, blir enklere.

• **Fleksibelt modellvalg**: Hver A2A-agent kan selv velge hvilken LLM den bruker til å håndtere forespørslene sine. Dette gjør det mulig å optimalisere eller finjustere modeller for hver enkelt agent, i motsetning til én enkelt LLM-tilkobling i noen MCP-scenarioer.

• **Innebygd autentisering**: Autentisering er direkte integrert i A2A-protokollen, noe som gir et robust sikkerhetsrammeverk for samhandling mellom agenter.

### Eksempel på A2A

![A2A-diagram](../../../translated_images/no/A2A-Diagram.8666928d648acc26.webp)

La oss utvide eksempelet med reis bestilling, men denne gangen bruke A2A.

1. **Brukerforespørsel til flere agenter**: En bruker samhandler med en A2A-klient/-agent for «reiseagent», for eksempel ved å si: «Bestill en hel reise til Honolulu for neste uke, inkludert flyreiser, hotell og leiebil».

2. **Koordinering av reiseagenten**: Reiseagenten mottar denne komplekse forespørselen. Den bruker LLM-en sin til å tenke gjennom oppgaven og avgjøre at den må samhandle med andre spesialiserte agenter.

3. **Kommunikasjon mellom agenter**: Reiseagenten bruker deretter A2A-protokollen til å koble seg til underordnede agenter, for eksempel en «flyselskapsagent», en «hotellagent» og en «bilutleieagent» som er opprettet av ulike selskaper.

4. **Delegering av oppgaver**: Reiseagenten sender bestemte oppgaver til disse spesialiserte agentene (for eksempel «Finn flyreiser til Honolulu», «Bestill et hotell» og «Lei en bil»). Hver av disse spesialiserte agentene kjører sine egne LLM-er og bruker sine egne verktøy (som selv kan være MCP-servere) til å utføre sin del av bestillingen.

5. **Samlet svar**: Når alle de underordnede agentene har fullført oppgavene sine, samler reiseagenten resultatene (flydetaljer, hotellbekreftelse og bilutleiebestilling) og sender et utfyllende svar i chatformat tilbake til brukeren.

## Natural Language Web (NLWeb)

Nettsteder har lenge vært den viktigste måten brukere får tilgang til informasjon og data på internett.

La oss se på de ulike komponentene i NLWeb, fordelene med NLWeb og et eksempel på hvordan NLWeb fungerer, ved å ta utgangspunkt i reiseapplikasjonen vår.

### Komponenter i NLWeb

- **NLWeb-applikasjon (kjerneprogramkode)**: Systemet som behandler spørsmål på naturlig språk. Det kobler sammen de ulike delene av plattformen for å lage svar. Du kan tenke på det som **motoren som driver nettstedets funksjoner for naturlig språk**.

- **NLWeb-protokoll**: Dette er et **grunnleggende sett med regler for samhandling med et nettsted på naturlig språk**. Den sender svar i JSON-format (ofte ved hjelp av Schema.org). Formålet er å skape et enkelt grunnlag for «AI-nettet», på samme måte som HTML gjorde det mulig å dele dokumenter på nettet.

- **MCP-server (endepunkt for Model Context Protocol)**: Hvert NLWeb-oppsett fungerer også som en **MCP-server**. Dette betyr at det kan **dele verktøy (som en «spør»-metode) og data** med andre AI-systemer. I praksis gjør dette nettstedets innhold og funksjoner tilgjengelige for AI-agenter, slik at nettstedet kan bli en del av det større «agentøkosystemet».

- **Innebyggingsmodeller**: Disse modellene brukes til å **konvertere nettstedinnhold til numeriske representasjoner som kalles vektorer** (innbygginger). Vektorene fanger opp betydning på en måte som gjør at datamaskiner kan sammenligne og søke i dem. De lagres i en egen database, og brukerne kan velge hvilken innebyggingsmodell de vil bruke.

- **Vektordatabase (hentemekanisme)**: Denne databasen **lagrer innbyggingene av nettstedets innhold**. Når noen stiller et spørsmål, søker NLWeb i vektordatabasen for raskt å finne den mest relevante informasjonen. Den gir en rask liste over mulige svar, rangert etter likhet. NLWeb fungerer med ulike systemer for vektorlagring, som Qdrant, Snowflake, Milvus, Azure AI Search og Elasticsearch.

### NLWeb-eksempel

![NLWeb](../../../translated_images/no/nlweb-diagram.c1e2390b310e5fe4.webp)

Se for deg at vi igjen bruker nettstedet vårt for reisbestilling, men denne gangen er det drevet av NLWeb.

1. **Datainnhenting**: Reisnettstedets eksisterende produktkataloger (for eksempel flylister, hotellbeskrivelser og turpakker) formateres ved hjelp av Schema.org eller lastes inn via RSS-feeder. NLWeb-verktøyene henter inn disse strukturerte dataene, oppretter innbygginger og lagrer dem i en lokal eller ekstern vektordatabase.

2. **Spørsmål på naturlig språk (menneske)**: En bruker besøker nettstedet og skriver i et chatgrensesnitt i stedet for å navigere i menyer: «Finn et familievennlig hotell i Honolulu med basseng for neste uke».

3. **NLWeb-behandling**: NLWeb-applikasjonen mottar dette spørsmålet. Den sender spørsmålet til en LLM for å forstå det, samtidig som den søker i vektordatabasen etter relevante hotelloppføringer.

4. **Nøyaktige resultater**: LLM-en bidrar til å tolke søkeresultatene fra databasen, identifisere de beste treffene basert på kriteriene «familievennlig», «basseng» og «Honolulu», og deretter formulere et svar på naturlig språk. Det viktigste er at svaret viser til faktiske hoteller fra nettstedets katalog, slik at oppdiktet informasjon unngås.

5. **Samhandling med AI-agent**: Fordi NLWeb fungerer som en MCP-server, kan også en ekstern AI-reiseagent koble seg til dette nettstedets NLWeb-instans. AI-agenten kan deretter bruke MCP-metoden `ask` til å spørre nettstedet direkte: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. NLWeb-instansen behandler dette ved å bruke databasen sin med restaurantinformasjon (hvis den er lastet inn), og returnerer et strukturert JSON-svar.

### Har du flere spørsmål om MCP/A2A/NLWeb?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Ressurser

- [MCP for nybegynnere](https://aka.ms/mcp-for-beginners)  
- [MCP-verktøy for Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrer til MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [NLWeb-repo](https://github.com/nlweb-ai/NLWeb)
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