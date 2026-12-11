# AI-agenter i produksjon: observerbarhet og evaluering

[![AI-agenter i produksjon](../../../translated_images/no/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Når AI-agenter går fra eksperimentelle prototyper til applikasjoner i den virkelige verden, blir det viktig å kunne forstå atferden deres, overvåke ytelsen deres og evaluere resultatene systematisk.

## Læringsmål

Når du har fullført denne leksjonen, vil du vite hvordan du kan/forstå:
- Grunnleggende konsepter innen observerbarhet og evaluering av agenter
- Teknikker for å forbedre agentenes ytelse, kostnader og effektivitet
- Hva og hvordan du evaluerer AI-agentene dine systematisk
- Hvordan du kontrollerer kostnadene når du setter AI-agenter i produksjon
- Hvordan du instrumenterer agenter som er bygget med Microsoft Agent Framework

Målet er å gi deg kunnskapen du trenger for å forvandle agentene dine fra «svarte bokser» til transparente, håndterbare og pålitelige systemer.

_**Merk:** Det er viktig å sette trygge og pålitelige AI-agenter i produksjon. Ta også en titt på leksjonen [Bygging av pålitelige AI-agenter](../06-building-trustworthy-agents/README.md) i tillegg._

## Spor og spenn

Verktøy for observerbarhet, som [Langfuse](https://langfuse.com/) eller [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) representerer vanligvis agentkjøringer som spor og spenn.

- **Spor** representerer en fullstendig agentoppgave fra start til slutt (for eksempel behandling av et brukerforespørsel).
- **Spenn** er individuelle trinn i sporet (for eksempel kall til en språkmodell eller henting av data).

![Sporstruktur i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Uten observerbarhet kan en AI-agent virke som en «svart boks» – den interne tilstanden og resonneringen er ugjennomsiktig, noe som gjør det vanskelig å diagnostisere problemer eller optimalisere ytelsen. Med observerbarhet blir agentene «glassbokser» som gir den innsynsmuligheten som er avgjørende for å bygge tillit og sikre at de fungerer som tiltenkt. 

## Hvorfor observerbarhet er viktig i produksjonsmiljøer

Overgangen til produksjonsmiljøer fører med seg nye utfordringer og krav for AI-agenter. Observerbarhet er ikke lenger bare «kjekt å ha», men en kritisk funksjon:

*   **Feilsøking og rotårsaksanalyse**: Når en agent feiler eller gir et uventet resultat, gir verktøy for observerbarhet deg sporene du trenger for å finne kilden til feilen. Dette er spesielt viktig for komplekse agenter som kan involvere flere LLM-kall, verktøyinteraksjoner og betinget logikk.
*   **Håndtering av ventetid og kostnader**: AI-agenter er ofte avhengige av LLM-er og andre eksterne API-er som faktureres per token eller kall. Observerbarhet gjør det mulig å spore disse kallene nøyaktig, slik at du kan identifisere operasjoner som er svært langsomme eller kostbare. Dermed kan team optimalisere prompter, velge mer effektive modeller eller utforme arbeidsflyter på nytt for å håndtere driftskostnader og sikre en god brukeropplevelse.
*   **Tillit, sikkerhet og etterlevelse**: I mange applikasjoner er det viktig å sikre at agenter oppfører seg trygt og etisk. Observerbarhet gir et revisjonsspor over agentenes handlinger og beslutninger. Dette kan brukes til å oppdage og redusere problemer som prompt-injeksjon, generering av skadelig innhold eller feil håndtering av personidentifiserende informasjon (PII). Du kan for eksempel gjennomgå spor for å forstå hvorfor en agent ga et bestemt svar eller brukte et bestemt verktøy.
*   **Kontinuerlige forbedringssløyfer**: Data om observerbarhet er grunnlaget for en iterativ utviklingsprosess. Ved å overvåke hvordan agenter fungerer i den virkelige verden, kan team identifisere områder som kan forbedres, samle inn data for finjustering av modeller og validere effekten av endringer. Dette skaper en tilbakemeldingssløyfe der innsikt fra produksjon og evaluering på nett brukes til eksperimentering og videreutvikling utenfor produksjon, noe som gradvis gir bedre agentytelse.

## Viktige måleparametere å følge med på

For å overvåke og forstå agentatferd bør en rekke måleparametere og signaler spores. Hvilke måleparametere som er aktuelle, kan variere etter agentens formål, men noen er viktige uansett.

Her er noen av de vanligste måleparameterne som verktøy for observerbarhet overvåker:

**Ventetid:** Hvor raskt svarer agenten? Lang ventetid påvirker brukeropplevelsen negativt. Du bør måle ventetid for oppgaver og enkelttrinn ved å spore agentkjøringer. En agent som for eksempel bruker 20 sekunder på alle modellkall, kan bli raskere ved å bruke en raskere modell eller kjøre modellkallene parallelt.

**Kostnader:** Hva koster hver agentkjøring? AI-agenter er avhengige av LLM-kall som faktureres per token, eller eksterne API-er. Hyppig bruk av verktøy eller flere prompter kan raskt øke kostnadene. Hvis en agent for eksempel kaller en LLM fem ganger for en marginal kvalitetsforbedring, må du vurdere om kostnaden er berettiget, eller om du kan redusere antall kall eller bruke en rimeligere modell. Overvåking i sanntid kan også bidra til å oppdage uventede økninger (f.eks. feil som fører til for mange API-sløyfer).

**Forespørselsfeil:** Hvor mange forespørsler mislyktes agenten med? Dette kan omfatte API-feil eller mislykkede verktøykall. For å gjøre agenten mer robust mot slike feil i produksjon kan du konfigurere reservealternativer eller nye forsøk. Hvis for eksempel LLM-leverandør A er nede, bytter du til LLM-leverandør B som reserve.

**Tilbakemeldinger fra brukere:** Direkte evalueringer fra brukere gir verdifull innsikt. Dette kan omfatte eksplisitte vurderinger (👍tommel opp/👎tommel ned, ⭐1–5 stjerner) eller tekstkommentarer. Vedvarende negative tilbakemeldinger bør varsle deg, siden dette er et tegn på at agenten ikke fungerer som forventet. 

**Indirekte tilbakemeldinger fra brukere:** Brukeratferd gir indirekte tilbakemeldinger selv uten eksplisitte vurderinger. Dette kan omfatte at brukeren omformulerer spørsmålet umiddelbart, stiller gjentatte spørsmål eller klikker på en knapp for å prøve på nytt. Hvis du for eksempel ser at brukere gjentatte ganger stiller det samme spørsmålet, er det et tegn på at agenten ikke fungerer som forventet.

**Nøyaktighet:** Hvor ofte gir agenten riktige eller ønskelige resultater? Definisjoner av nøyaktighet varierer (f.eks. korrekt problemløsning, nøyaktighet ved informasjonsinnhenting, brukertilfredshet). Det første trinnet er å definere hva som regnes som vellykket for agenten din. Du kan spore nøyaktighet gjennom automatiserte kontroller, evalueringspoeng eller etiketter for oppgavefullføring. Du kan for eksempel merke spor som «vellykket» eller «mislykket». 

**Automatiserte evalueringsmålinger:** Du kan også konfigurere automatiserte evalueringer. Du kan for eksempel bruke en LLM til å vurdere agentens resultat, for eksempel om det er nyttig, nøyaktig eller ikke. Det finnes også flere åpen kildekode-biblioteker som hjelper deg med å vurdere ulike aspekter ved agenten. F.eks. [RAGAS](https://docs.ragas.io/) for RAG-agenter eller [LLM Guard](https://github.com/protectai/llm-guard) for å oppdage skadelig språk eller prompt-injeksjon. 

I praksis gir en kombinasjon av disse måleparameterne den beste oversikten over tilstanden til en AI-agent. I dette kapittelets [eksempelnotatbok](./code_samples/10-expense_claim-demo.ipynb)viser vi hvordan disse måleparameterne ser ut i konkrete eksempler, men først lærer vi hvordan en typisk evalueringsarbeidsflyt ser ut.

## Instrumenter agenten din

For å samle inn sporingsdata må du instrumentere koden din. Målet er å instrumentere agentkoden slik at den genererer spor og måleparametere som kan fanges opp, behandles og visualiseres av en plattform for observerbarhet.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) har blitt en bransjestandard for observerbarhet for LLM-er. Den tilbyr et sett med API-er, SDK-er og verktøy for å generere, samle inn og eksportere telemetridata. 

Det finnes mange instrumenteringsbiblioteker som omslutter eksisterende agentrammeverk og gjør det enkelt å eksportere OpenTelemetry-spenn til et verktøy for observerbarhet. Microsoft Agent Framework har innebygd støtte for OpenTelemetry. Nedenfor ser du et eksempel på hvordan du instrumenterer en MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Denne [eksempelnotatboken](./code_samples/10-expense_claim-demo.ipynb) i dette kapittelet viser hvordan du instrumenterer MAF-agenten din.

**Manuell oppretting av spenn:** Selv om instrumenteringsbiblioteker gir et godt utgangspunkt, trenger man ofte mer detaljert eller tilpasset informasjon. Du kan opprette spenn manuelt for å legge til egendefinert programlogikk. Enda viktigere er det at du kan berike spenn som er opprettet automatisk eller manuelt, med egendefinerte attributter (også kjent som tagger eller metadata). Disse attributtene kan omfatte forretningsspesifikke data, mellomliggende beregninger eller annen kontekst som kan være nyttig for feilsøking eller analyse, for eksempel `user_id`, `session_id`, eller `model_version`.

Eksempel på manuell oppretting av spor og spenn med [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluering av agenter

Observerbarhet gir oss måleparametere, men evaluering er prosessen med å analysere disse dataene (og gjennomføre tester) for å finne ut hvor godt en AI-agent fungerer og hvordan den kan forbedres. Med andre ord: Når du har disse sporene og måleparameterne, hvordan bruker du dem til å vurdere agenten og ta beslutninger? 

Regelmessig evaluering er viktig fordi AI-agenter ofte er ikke-deterministiske og kan endre seg (gjennom oppdateringer eller endret modellatferd over tid) – uten evaluering vet du ikke om den «smarte agenten» faktisk gjør jobben sin godt, eller om ytelsen har blitt dårligere.

Det finnes to kategorier evaluering av AI-agenter: **evaluering på nett** og **evaluering utenfor nett**. Begge er nyttige og utfyller hverandre. Vi begynner vanligvis med evaluering utenfor nett, siden dette er minimumskravet før en agent settes i produksjon.

### Evaluering utenfor nett

![Datasettelementer i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Dette innebærer å evaluere agenten i et kontrollert miljø, vanligvis ved hjelp av testdatasett og ikke aktive brukerforespørsler. Du bruker kuraterte datasett der du kjenner det forventede resultatet eller den riktige atferden, og kjører deretter agenten på disse. 

Hvis du for eksempel har bygget en agent for matematikkoppgaver formulert som tekst, kan du ha et [testdatasett](https://huggingface.co/datasets/openai/gsm8k) med 100 oppgaver med kjente svar. Evaluering utenfor nett utføres ofte under utvikling (og kan inngå i CI-/CD-pipelines) for å kontrollere forbedringer eller forhindre tilbakegang. Fordelen er at evalueringen kan **gjentas, og at du får tydelige nøyaktighetsmålinger siden du har fasit**. Du kan også simulere brukerforespørsler og måle agentens svar opp mot ideelle svar, eller bruke automatiserte måleparametere som beskrevet ovenfor. 

Den største utfordringen med evaluering utenfor nett er å sørge for at testdatasettet er omfattende og fortsatt relevant – agenten kan fungere godt på et fast testsett, men møte helt andre forespørsler i produksjon. Derfor bør du oppdatere testsettene med nye grensetilfeller og eksempler som gjenspeiler virkelige situasjoner​. Det er nyttig å kombinere små «røyktest»-tilfeller med større evalueringssett: små sett for raske kontroller og større sett for bredere ytelsesmålinger​.

### Evaluering på nett 

![Oversikt over måleparametere for observerbarhet](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Dette viser til evaluering av agenten i et levende miljø i den virkelige verden, altså under faktisk bruk i produksjon. Evaluering på nett innebærer kontinuerlig overvåking av agentens ytelse i reelle brukerinteraksjoner og analyse av resultatene. 

Du kan for eksempel spore suksessrater, brukertilfredshet eller andre måleparametere for aktiv trafikk. Fordelen med evaluering på nett er at den **fanger opp ting du kanskje ikke forutser i et laboratoriemiljø** – du kan observere modellforskyvning over tid (hvis agentens effektivitet synker etter hvert som inndatamønstrene endres) og oppdage uventede forespørsler eller situasjoner som ikke fantes i testdataene​. Det gir et realistisk bilde av hvordan agenten oppfører seg i praksis. 

Evaluering på nett innebærer ofte å samle inn indirekte og direkte tilbakemeldinger fra brukere, som nevnt, og eventuelt å kjøre skyggetester eller A/B-tester (der en ny versjon av agenten kjører parallelt for å sammenlignes med den gamle). Utfordringen er at det kan være vanskelig å få pålitelige etiketter eller poeng for aktive interaksjoner – du kan måtte støtte deg på tilbakemeldinger fra brukere eller nedstrømsmålinger (som om brukeren klikket på resultatet). 

### Kombiner de to

Evaluering på nett og utenfor nett utelukker ikke hverandre; de utfyller hverandre i stor grad. Innsikt fra overvåking på nett (f.eks. nye typer brukerforespørsler som agenten håndterer dårlig) kan brukes til å utvide og forbedre testdatasett for evaluering utenfor nett. Omvendt kan agenter som fungerer godt i tester utenfor nett, settes i produksjon med større trygghet og overvåkes på nett. 

Mange team bruker faktisk en sløyfe: 

_evaluer utenfor nett –> sett i produksjon –> overvåk på nett –> samle inn nye feiltilfeller –> legg til i datasettet for evaluering utenfor nett –> forbedre agenten –> gjenta_.

## Vanlige problemer

Når du setter AI-agenter i produksjon, kan du støte på ulike utfordringer. Her er noen vanlige problemer og mulige løsninger:

| **Problem**    | **Mulig løsning**   |
| ------------- | ------------------ |
| AI-agenten utfører ikke oppgaver konsekvent | - Forbedre prompten som gis til AI-agenten; vær tydelig på målene.<br>- Finn ut hvor det kan være nyttig å dele oppgavene inn i deloppgaver og la flere agenter håndtere dem. |
| AI-agenten havner i kontinuerlige sløyfer  | - Sørg for tydelige vilkår og betingelser for avslutning, slik at agenten vet når den skal stoppe prosessen.<br>- Bruk en større modell som er spesialisert på resonneringsoppgaver for komplekse oppgaver som krever resonnering og planlegging. |
| AI-agentens verktøykall fungerer dårlig   | - Test og valider resultatet fra verktøyet utenfor agentsystemet.<br>- Forbedre de definerte parameterne, promptene og navnene på verktøyene.  |
| Multiagentsystemet fungerer ikke konsekvent | - Forbedre promptene som gis til hver agent, slik at de er spesifikke og tydelig forskjellige fra hverandre.<br>- Bygg et hierarkisk system med en «rute»- eller kontrollagent som avgjør hvilken agent som passer best. |

Mange av disse problemene er enklere å identifisere når observerbarhet er på plass. Sporene og måleparameterne vi diskuterte tidligere, hjelper deg med å finne nøyaktig hvor i agentens arbeidsflyt problemene oppstår, slik at feilsøking og optimalisering blir langt mer effektivt.

## Håndtering av kostnader

Her er noen strategier for å håndtere kostnadene ved å sette AI-agenter i produksjon:

**Bruk av mindre modeller:** Små språkmodeller (SLM-er) kan fungere godt for enkelte agentbaserte bruksområder og redusere kostnadene betydelig. Som nevnt tidligere er det best å bygge et evalueringssystem for å fastslå og sammenligne ytelsen med større modeller, slik at du kan forstå hvor godt en SLM vil fungere for ditt bruksområde. Vurder å bruke SLM-er til enklere oppgaver som intensjonsklassifisering eller parameteruttrekking, og reserver større modeller for kompleks resonnering.

**Bruk av en rutermodell:** En lignende strategi er å bruke et mangfold av modeller og størrelser. Du kan bruke en LLM/SLM eller en serverløs funksjon til å rute forespørsler basert på kompleksitet til modellene som passer best. Dette vil også bidra til å redusere kostnadene og samtidig sikre god ytelse på de riktige oppgavene. Du kan for eksempel rute enkle spørsmål til mindre og raskere modeller, og bare bruke dyre, store modeller til oppgaver som krever kompleks resonnering.

**Bufring av svar:** Å identifisere vanlige forespørsler og oppgaver og levere svarene før de går gjennom agentbaserte systemet ditt, er en god måte å redusere mengden lignende forespørsler på. Du kan til og med implementere en flyt for å identifisere hvor lik en forespørsel er de bufrede forespørslene dine ved hjelp av enklere AI-modeller. Denne strategien kan redusere kostnadene betydelig for vanlige spørsmål eller arbeidsflyter.

## La oss se hvordan dette fungerer i praksis

For å kjøre [Foundry-evalueringsnotatblokken](./code_samples/10-python-agent-framework.ipynb), fullfør [kursoppsettet](../00-course-setup/README.md#verify-your-setup). Evaluatoren bruker den samme modelldistribusjonen og krever ingen ekstern telemetritjeneste.

I [eksempelnotatblokken i denne delen](./code_samples/10-expense_claim-demo.ipynb)skal vi se eksempler på hvordan vi kan bruke observerbarhetsverktøy til å overvåke og evaluere agenten vår.


### Flere spørsmål om AI-agenter i produksjon?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på spørretimer og få svar på spørsmålene dine om AI-agenter.

## Klar til å sette i produksjon?

Nå vet du hvordan du kan observere en agent ved hjelp av spor, spenn og måledata, og hvordan du kan evaluere den offline og online. Disse ideene bygger på hverandre i senere leksjoner, blant annet leksjon 16 om distribusjon i stor skala. Hvis du vil ta et eget, helhetlig kurs som samler praksis for produksjonsmiljøer rundt én agent, kan du utforske:

**[Bygging av AI-agenter fra grunnen av til produksjon](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** er laget for å følges i rekkefølge, med ett eksempel: en **agent for onboarding av utviklere**. Den tar denne agenten gjennom hele livssyklusen:

- **Utforming**, deretter **bygging** med Microsoft Agent Framework.
- **Evaluering** i Microsoft Foundry, der du bruker ideene fra denne leksjonen om evaluering offline og online.
- **Distribusjon** som en driftet agent, og klargjøring for produksjon: styring, minne, en verktøykasse via MCP og A2A.

Dette kurset introduserer produksjonskonsepter i flere leksjoner, mens Zero To Production samler dem i en helhetlig reise med én agent.

## Forrige leksjon

[Metakognitivt designmønster](../09-metacognition/README.md)

## Neste leksjon

[Agentprotokoller](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->