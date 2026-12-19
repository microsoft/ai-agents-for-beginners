# Minne for AI-agenter 
[![Agentminne](../../../translated_images/no/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Når vi snakker om de unike fordelene ved å lage AI-agenter, er det hovedsakelig to ting som trekkes frem: evnen til å bruke verktøy for å utføre oppgaver og evnen til å bli bedre over tid. Minne er grunnlaget for å lage selvforbedrende agenter som kan gi brukerne våre bedre opplevelser.

I denne leksjonen ser vi på hva minne betyr for AI-agenter, og hvordan vi kan håndtere det og bruke det til fordel for applikasjonene våre.

## Introduksjon

Denne leksjonen tar for seg:

• **Forstå minne for AI-agenter**: Hva minne er, og hvorfor det er viktig for agenter.

• **Implementere og lagre minne**: Praktiske metoder for å gi AI-agentene dine minnefunksjoner, med vekt på korttids- og langtidsminne.

• **Gjøre AI-agenter selvforbedrende**: Hvordan minne gjør det mulig for agenter å lære av tidligere samhandlinger og bli bedre over tid.

## Tilgjengelige implementeringer

Denne leksjonen inneholder to omfattende veiledninger i notebook-format:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementerer minne ved hjelp av Mem0 og Azure AI Search med Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementerer strukturert minne ved hjelp av Cognee, bygger automatisk en kunnskapsgraf basert på embedding-er, visualiserer grafen og utfører intelligent informasjonsinnhenting

## Læringsmål

Når du har fullført denne leksjonen, vil du kunne:

• **Skille mellom ulike typer minne for AI-agenter**, blant annet arbeidsminne, korttidsminne og langtidsminne, samt spesialiserte former som persona- og episodisk minne.

• **Implementere og håndtere korttids- og langtidsminne for AI-agenter** ved hjelp av Microsoft Agent Framework, med verktøy som Mem0, Cognee og Whiteboard-minne, samt integrasjon med Azure AI Search.

• **Forstå prinsippene bak selvforbedrende AI-agenter** og hvordan robuste minnehåndteringssystemer bidrar til kontinuerlig læring og tilpasning.

## Forstå minne for AI-agenter

I bunn og grunn **viser minne for AI-agenter til mekanismene som gjør det mulig for dem å beholde og hente frem informasjon**. Denne informasjonen kan være konkrete detaljer fra en samtale, brukerpreferanser, tidligere handlinger eller til og med innlærte mønstre.

Uten minne er AI-applikasjoner ofte tilstandsløse, noe som betyr at hver samhandling starter fra begynnelsen. Dette gir en gjentakende og frustrerende brukeropplevelse der agenten «glemmer» tidligere kontekst eller preferanser.

### Hvorfor er minne viktig?

En agents intelligens er nært knyttet til evnen til å hente frem og bruke tidligere informasjon. Minne gjør agenter:

• **Reflekterende**: De lærer av tidligere handlinger og resultater.

• **Interaktive**: De opprettholder konteksten gjennom en pågående samtale.

• **Proaktive og reaktive**: De forutser behov eller svarer hensiktsmessig basert på historiske data.

• **Autonome**: De arbeider mer selvstendig ved å støtte seg på lagret kunnskap.

Målet med å implementere minne er å gjøre agenter mer **pålitelige og kapable**.

### Typer minne

#### Arbeidsminne

Tenk på dette som et kladdeark en agent bruker under én pågående oppgave eller tankeprosess. Det inneholder den umiddelbare informasjonen som trengs for å beregne neste steg.

For AI-agenter fanger arbeidsminnet ofte opp den mest relevante informasjonen fra en samtale, selv om hele samtalehistorikken er lang eller avkortet. Det fokuserer på å hente ut viktige elementer som krav, forslag, beslutninger og handlinger.

**Eksempel på arbeidsminne**

I en reisebestillingsagent kan arbeidsminnet fange opp brukerens nåværende forespørsel, for eksempel «Jeg vil bestille en reise til Paris». Dette konkrete kravet beholdes i agentens umiddelbare kontekst for å styre den pågående samhandlingen.

#### Korttidsminne

Denne typen minne beholder informasjon så lenge én samtale eller økt varer. Det er konteksten for den aktuelle chatten, slik at agenten kan vise tilbake til tidligere turer i dialogen.

I [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) Python SDK-eksemplene tilsvarer `AgentSession`, opprettet med `agent.create_session()`. Økten er rammeverkets innebygde korttidsminne: Den holder samtalekonteksten tilgjengelig så lenge den samme økten brukes på nytt, men konteksten lagres ikke når økten avsluttes eller programmet startes på nytt. Bruk langtidsminne for fakta og preferanser som må bevares på tvers av økter, vanligvis via en database, en vektorindeks eller et annet vedvarende lager.

**Eksempel på korttidsminne**

Hvis en bruker spør «Hvor mye vil en flyreise til Paris koste?» og deretter følger opp med «Hva med overnatting der?», sørger korttidsminnet for at agenten forstår at «der» viser til «Paris» i den samme samtalen.

#### Langtidsminne

Dette er informasjon som bevares gjennom flere samtaler eller økter. Det gjør det mulig for agenter å huske brukerpreferanser, tidligere samhandlinger eller generell kunnskap over lengre tid. Dette er viktig for personalisering.

**Eksempel på langtidsminne**

Et langtidsminne kan lagre at «Ben liker ski og friluftsaktiviteter, liker kaffe med utsikt over fjellene og vil unngå avanserte skibakker på grunn av en tidligere skade». Denne informasjonen, som er lært gjennom tidligere samhandlinger, påvirker anbefalingene i fremtidige reiseplanleggingsøkter og gjør dem svært personlig tilpasset.

#### Personaminne

Denne spesialiserte minnetypen hjelper en agent med å utvikle en konsekvent «personlighet» eller «persona». Den gjør det mulig for agenten å huske detaljer om seg selv eller den tiltenkte rollen sin, slik at samhandlingene blir mer naturlige og målrettede.

**Eksempel på personaminne**
Hvis reiseagenten er utformet som en «ekspert på skiplanlegging», kan personaminne forsterke denne rollen og påvirke svarene slik at de samsvarer med en eksperts tone og kunnskap.

#### Arbeidsflyt/Episodisk minne

Dette minnet lagrer rekkefølgen på stegene en agent utfører under en kompleks oppgave, inkludert suksesser og feil. Det er som å huske bestemte «episoder» eller tidligere erfaringer for å lære av dem.

**Eksempel på episodisk minne**

Hvis agenten forsøkte å bestille en bestemt flyreise, men ikke lyktes fordi det ikke var ledige plasser, kan episodisk minne registrere denne feilen. Da kan agenten prøve andre flyreiser eller informere brukeren om problemet på en mer kunnskapsrik måte ved et senere forsøk.

#### Entitetsminne

Dette innebærer å hente ut og huske bestemte entiteter (som personer, steder eller ting) og hendelser fra samtaler. Det gjør det mulig for agenten å bygge opp en strukturert forståelse av viktige elementer som er omtalt.

**Eksempel på entitetsminne**

Fra en samtale om en tidligere reise kan agenten hente ut «Paris», «Eiffeltårnet» og «middag på restauranten Le Chat Noir» som entiteter. I en fremtidig samhandling kan agenten huske «Le Chat Noir» og tilby seg å bestille et nytt bord der.

#### Strukturert RAG (Retrieval Augmented Generation)

Selv om RAG er en bredere teknikk, fremheves «strukturert RAG» som en kraftig minneteknologi. Den henter ut omfattende, strukturert informasjon fra ulike kilder (samtaler, e-poster, bilder) og bruker den til å forbedre presisjon, gjenfinning og hastighet i svarene. I motsetning til klassisk RAG, som utelukkende bygger på semantisk likhet, arbeider strukturert RAG med informasjonens iboende struktur.

**Eksempel på strukturert RAG**

I stedet for bare å sammenligne nøkkelord kan strukturert RAG analysere flydetaljer (reisemål, dato, klokkeslett, flyselskap) fra en e-post og lagre dem på en strukturert måte. Dette gjør det mulig å stille presise spørsmål som «Hvilket fly bestilte jeg til Paris på tirsdag?»

## Implementere og lagre minne

Implementering av minne for AI-agenter innebærer en systematisk prosess for **minnehåndtering**, som omfatter generering, lagring, gjenfinning, integrering, oppdatering og til og med «glemming» (eller sletting av) informasjon. Gjenfinning er en særlig viktig del av prosessen.

### Spesialiserte minneverktøy

#### Mem0

En måte å lagre og håndtere agentminne på er å bruke spesialiserte verktøy som Mem0. Mem0 fungerer som et vedvarende minnelag som gjør det mulig for agenter å hente frem relevante samhandlinger, lagre brukerpreferanser og faktabasert kontekst, og lære av suksesser og feil over tid. Tanken er å gjøre tilstandsløse agenter til agenter med tilstand.

Det fungerer ved hjelp av en **minneprosess med to faser: uthenting og oppdatering**. Først sendes meldinger som legges til i agentens tråd, til Mem0-tjenesten. Der brukes en stor språkmodell (LLM) til å oppsummere samtalehistorikken og hente ut nye minner. Deretter avgjør en LLM-drevet oppdateringsfase om minnene skal legges til, endres eller slettes, og lagrer dem i et hybrid datalager som kan omfatte vektor-, graf- og nøkkelverdi-databaser. Systemet støtter også ulike minnetyper og kan bruke grafminne til å håndtere relasjoner mellom entiteter.

#### Cognee

En annen kraftig tilnærming er å bruke **Cognee**, et semantisk minne med åpen kildekode for AI-agenter, som omformer strukturerte og ustrukturerte data til spørrbare kunnskapsgrafer basert på embedding-er. Cognee har en **arkitektur med to lagre** som kombinerer vektorsøk etter likhet med grafrelasjoner, slik at agenter kan forstå ikke bare hvilken informasjon som ligner, men også hvordan begreper henger sammen.

Det er svært godt egnet til **hybrid gjenfinning** som kombinerer vektorsøklikhet, grafstruktur og LLM-resonnering – fra søk i rå datablokker til spørsmålsbesvarelse med grafkontekst. Systemet opprettholder **et levende minne** som utvikler seg og vokser, samtidig som det fortsatt kan spørres mot som én sammenhengende graf. Det støtter både kortsiktig øktkontekst og vedvarende langtidsminne.

Veiledningen i Cognee-notebooken ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) viser hvordan du bygger dette enhetlige minnelaget, med praktiske eksempler på innlesing av ulike datakilder, visualisering av kunnskapsgrafen og spørringer med forskjellige søkestrategier tilpasset agentens behov.

### Lagring av minne med RAG

I tillegg til spesialiserte minneverktøy som Mem0 kan du bruke robuste søketjenester som **Azure AI Search som backend for lagring og gjenfinning av minner**, særlig for strukturert RAG.

Dette gjør det mulig å forankre agentens svar i dine egne data og dermed sikre mer relevante og nøyaktige svar. Azure AI Search kan brukes til å lagre reiselogger som er spesifikke for brukere, produktkataloger eller annen domenespesifikk kunnskap.

Azure AI Search støtter funksjoner som **strukturert RAG**, som er svært godt egnet til å hente ut og finne igjen omfattende, strukturert informasjon fra store datasett, for eksempel samtalehistorikk, e-poster eller til og med bilder. Dette gir «overmenneskelig presisjon og gjenfinning» sammenlignet med tradisjonelle metoder for oppdeling av tekst i datablokker og embedding.

## Gjøre AI-agenter selvforbedrende

Et vanlig mønster for selvforbedrende agenter er å introdusere en **"kunnskapsagent"**. Denne separate agenten observerer hovedsamtalen mellom brukeren og primæragenten. Oppgaven er å:

1. **Identifisere verdifull informasjon**: Avgjøre om noe i samtalen er verdt å lagre som generell kunnskap eller som en bestemt brukerpreferanse.

2. **Hente ut og oppsummere**: Koke ned lærdommen eller preferansen fra samtalen til det viktigste.

3. **Lagre i en kunnskapsbase**: Lagre den uthentede informasjonen, ofte i en vektordatabase, slik at den kan hentes frem senere.

4. **Berike fremtidige spørringer**: Når brukeren starter en ny spørring, henter kunnskapsagenten frem relevant lagret informasjon og føyer den til brukerens ledetekst, slik at primæragenten får viktig kontekst (på samme måte som i RAG).

### Optimalisering av minne

• **Håndtering av ventetid**: For å unngå å gjøre samhandlingene tregere kan en rimeligere og raskere modell først brukes til å kontrollere om informasjon er verdt å lagre eller hente frem. Den mer komplekse prosessen for uthenting/og gjenfinning brukes bare når det er nødvendig.

• **Vedlikehold av kunnskapsbasen**: Etter hvert som kunnskapsbasen vokser, kan informasjon som brukes sjeldnere, flyttes til «kaldlagring» for å holde kostnadene nede.

## Har du flere spørsmål om agentminne?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.
## Forrige leksjon

[Kontekstarbeid for AI-agenter](../12-context-engineering/README.md)

## Neste leksjon

[Utforsk Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->