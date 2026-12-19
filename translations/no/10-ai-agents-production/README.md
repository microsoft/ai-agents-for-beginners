# AI-agenter i produksjon: observerbarhet og evaluering

[![AI-agenter i produksjon](../../../translated_images/no/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Når AI-agenter går fra eksperimentelle prototyper til virkelige applikasjoner, blir det viktig å kunne forstå atferden deres, overvåke ytelsen og evaluere resultatene systematisk.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du/forstår:
- Grunnleggende konsepter innen observerbarhet og evaluering av agenter
- Teknikker for å forbedre agentenes ytelse, kostnader og effektivitet
- Hva og hvordan du evaluerer AI-agentene dine systematisk
- Hvordan du kontrollerer kostnadene når du setter AI-agenter i produksjon
- Hvordan du instrumenterer agenter som er bygget med Microsoft Agent Framework

Målet er å gi deg kunnskapen du trenger for å gjøre «svart boks»-agentene dine om til transparente, håndterbare og pålitelige systemer.

_**Merk:** Det er viktig å sette trygge og pålitelige AI-agenter i produksjon. Ta også en titt på leksjonen [Bygge pålitelige AI-agenter](../06-building-trustworthy-agents/README.md) også._

## Spor og spenn

Verktøy for observerbarhet, som [Langfuse](https://langfuse.com/) eller [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) viser vanligvis agentkjøringer som spor og spenn.

- **Spor** representerer en fullstendig agentoppgave fra start til slutt (for eksempel å håndtere et brukerforespørsel).
- **Spenn** er individuelle trinn i sporet (for eksempel å kalle en språkmodell eller hente data).

![Sporingstre i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Uten observerbarhet kan en AI-agent føles som en «svart boks» – den interne tilstanden og resonneringen er ugjennomsiktig, noe som gjør det vanskelig å diagnostisere problemer eller optimalisere ytelsen. Med observerbarhet blir agenter «glassbokser» som gir innsyn. Dette er avgjørende for å bygge tillit og sikre at de fungerer som tiltenkt. 

## Hvorfor observerbarhet er viktig i produksjonsmiljøer

Når AI-agenter tas i bruk i produksjonsmiljøer, oppstår et nytt sett med utfordringer og krav. Observerbarhet er ikke lenger «kjekt å ha», men en kritisk funksjon:

*   **Feilsøking og rotårsaksanalyse**: Når en agent feiler eller gir et uventet resultat, gir verktøy for observerbarhet deg sporene du trenger for å finne kilden til feilen. Dette er spesielt viktig for komplekse agenter som kan involvere flere LLM-kall, verktøyinteraksjoner og betinget logikk.
*   **Håndtering av ventetid og kostnader**: AI-agenter er ofte avhengige av LLM-er og andre eksterne API-er som faktureres per token eller kall. Observerbarhet gjør det mulig å spore disse kallene nøyaktig, slik at du kan identifisere operasjoner som er uforholdsmessig trege eller dyre. Dette gjør det mulig for team å optimalisere prompter, velge mer effektive modeller eller redesigne arbeidsflyter for å håndtere driftskostnader og sikre en god brukeropplevelse.
*   **Tillit, sikkerhet og samsvar**: I mange applikasjoner er det viktig å sikre at agenter oppfører seg trygt og etisk. Observerbarhet gir et revisjonsspor over agenthandlinger og beslutninger. Dette kan brukes til å oppdage og begrense problemer som prompt-injeksjon, generering av skadelig innhold eller feil håndtering av personidentifiserende informasjon (PII). Du kan for eksempel gjennomgå spor for å forstå hvorfor en agent ga et bestemt svar eller brukte et bestemt verktøy.
*   **Kontinuerlige forbedringssløyfer**: Observerbarhetsdata danner grunnlaget for en iterativ utviklingsprosess. Ved å overvåke hvordan agenter presterer i den virkelige verden, kan team identifisere områder som kan forbedres, samle data for finjustering av modeller og validere effekten av endringer. Dette skaper en tilbakemeldingssløyfe der innsikt fra produksjon, hentet gjennom evaluering på nett, informerer eksperimentering og forbedring utenfor produksjon. Resultatet er gradvis bedre agentytelse.

## Viktige måleverdier å følge med på

For å overvåke og forstå agentatferd bør en rekke måleverdier og signaler følges med på. De konkrete måleverdiene kan variere etter agentens formål, men noen er viktige i alle tilfeller.

Her er noen av de vanligste måleverdiene som verktøy for observerbarhet overvåker:

**Ventetid:** Hvor raskt svarer agenten? Lang ventetid påvirker brukeropplevelsen negativt. Du bør måle ventetiden for oppgaver og individuelle trinn ved å spore agentkjøringer. En agent som bruker 20 sekunder på alle modellkallene, kan for eksempel gjøres raskere ved å bruke en raskere modell eller kjøre modellkall parallelt.

**Kostnader:** Hva koster en agentkjøring? AI-agenter er avhengige av LLM-kall som faktureres per token, eller eksterne API-er. Hyppig bruk av verktøy eller flere prompter kan raskt øke kostnadene. Hvis en agent for eksempel kaller en LLM fem ganger for en marginal kvalitetsforbedring, må du vurdere om kostnaden er berettiget, eller om du kan redusere antall kall eller bruke en rimeligere modell. Overvåking i sanntid kan også bidra til å oppdage uventede økninger (for eksempel feil som fører til for mange API-løkker).

**Forespørselsfeil:** Hvor mange forespørsler mislyktes for agenten? Dette kan omfatte API-feil eller mislykkede verktøykall. For å gjøre agenten mer robust mot slike feil i produksjon kan du sette opp reservealternativer eller nye forsøk. Hvis for eksempel LLM-leverandør A er nede, kan du bytte til LLM-leverandør B som reserve.

**Tilbakemeldinger fra brukere:** Direkte evalueringer fra brukere gir verdifull innsikt. Dette kan omfatte eksplisitte vurderinger (👍tommel opp/👎tommel ned, ⭐1–5 stjerner) eller kommentarer i tekstform. Vedvarende negative tilbakemeldinger bør varsle deg, siden det kan tyde på at agenten ikke fungerer som forventet. 

**Indirekte tilbakemeldinger fra brukere:** Brukeratferd gir indirekte tilbakemeldinger, selv uten eksplisitte vurderinger. Dette kan omfatte at brukeren omformulerer spørsmålet umiddelbart, stiller gjentatte spørsmål eller klikker på en prøv på nytt-knapp. Hvis du for eksempel ser at brukere gjentatte ganger stiller det samme spørsmålet, tyder det på at agenten ikke fungerer som forventet.

**Nøyaktighet:** Hvor ofte gir agenten korrekte eller ønskelige resultater? Definisjoner av nøyaktighet varierer (for eksempel korrekt problemløsning, nøyaktighet i informasjonsinnhenting eller brukertilfredshet). Det første trinnet er å definere hva som regnes som vellykket for agenten din. Du kan følge med på nøyaktigheten ved hjelp av automatiserte kontroller, evalueringspoeng eller etiketter for fullførte oppgaver. Du kan for eksempel merke spor som «vellykket» eller «mislykket». 

**Automatiserte evalueringsmålinger:** Du kan også sette opp automatiserte evalueringer. Du kan for eksempel bruke en LLM til å gi agentens resultat en poengsum, for eksempel for hvor nyttig eller nøyaktig det er. Det finnes også flere åpen kildekode-biblioteker som hjelper deg med å vurdere ulike sider ved agenten. For eksempel [RAGAS](https://docs.ragas.io/) for RAG-agenter eller [LLM Guard](https://github.com/protectai/llm-guard) for å oppdage skadelig språk eller prompt-injeksjon. 

I praksis gir en kombinasjon av disse måleverdiene best oversikt over tilstanden til en AI-agent. I dette kapittelets [eksempelnotatbok](./code_samples/10-expense_claim-demo.ipynb)viser vi hvordan disse måleverdiene ser ut i konkrete eksempler, men først ser vi på hvordan en typisk evalueringsarbeidsflyt ser ut.

## Instrumenter agenten din

For å samle inn sporingsdata må du instrumentere koden. Målet er å instrumentere agentkoden slik at den sender ut spor og måleverdier som kan registreres, behandles og visualiseres av en plattform for observerbarhet.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) har blitt en bransjestandard for LLM-observerbarhet. Den tilbyr et sett med API-er, SDK-er og verktøy for å generere, samle inn og eksportere telemetridata. 

Det finnes mange instrumenteringsbiblioteker som omslutter eksisterende agentrammeverk og gjør det enkelt å eksportere OpenTelemetry-spenn til et verktøy for observerbarhet. Microsoft Agent Framework har innebygd støtte for OpenTelemetry. Nedenfor finner du et eksempel på instrumentering av en MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Den [eksempelnotatboken](./code_samples/10-expense_claim-demo.ipynb) i dette kapittelet viser hvordan du instrumenterer MAF-agenten din.

**Manuell oppretting av spenn:** Selv om instrumenteringsbiblioteker gir et godt utgangspunkt, finnes det ofte tilfeller der du trenger mer detaljert eller tilpasset informasjon. Du kan opprette spenn manuelt for å legge til tilpasset applikasjonslogikk. Enda viktigere er det at du kan berike automatisk eller manuelt opprettede spenn med tilpassede attributter (også kjent som tagger eller metadata). Disse attributtene kan omfatte virksomhetsspesifikke data, mellomliggende beregninger eller annen kontekst som kan være nyttig ved feilsøking eller analyse, for eksempel `user_id`, `session_id`, eller `model_version`.

Eksempel på manuell oppretting av spor og spenn med [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agent-evaluering

Observerbarhet gir oss måleverdier, mens evaluering er prosessen med å analysere disse dataene (og gjennomføre tester) for å avgjøre hvor godt en AI-agent presterer, og hvordan den kan forbedres. Med andre ord: Når du har disse sporene og måleverdiene, hvordan bruker du dem til å vurdere agenten og ta beslutninger? 

Regelmessig evaluering er viktig fordi AI-agenter ofte er ikke-deterministiske og kan utvikle seg (gjennom oppdateringer eller endret modellatferd) – uten evaluering vet du ikke om den «smarte agenten» faktisk gjør jobben sin godt, eller om ytelsen har blitt dårligere.

Det finnes to kategorier evaluering av AI-agenter: **evaluering på nett** og **evaluering utenfor nett**. Begge er verdifulle og utfyller hverandre. Vi begynner vanligvis med evaluering utenfor nett, siden dette er et nødvendig minimum før en agent settes i produksjon.

### Evaluering utenfor nett

![Datasettelementer i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Dette innebærer å evaluere agenten i kontrollerte omgivelser, vanligvis ved hjelp av testdatasett og ikke faktiske brukerforespørsler. Du bruker kuraterte datasett der du kjenner det forventede resultatet eller den korrekte atferden, og kjører deretter agenten på disse. 

Hvis du for eksempel har bygget en agent som løser tekstoppgaver i matematikk, kan du ha et [testdatasett](https://huggingface.co/datasets/openai/gsm8k) med 100 oppgaver med kjente svar. Evaluering utenfor nett gjennomføres ofte under utvikling (og kan inngå i CI-/CD-pipelines) for å kontrollere forbedringer eller beskytte mot tilbakegang i ytelsen. Fordelen er at evalueringen er **repeterbar, og at du får tydelige nøyaktighetsmålinger siden du har fasitsvar**. Du kan også simulere brukerforespørsler og måle agentens svar opp mot ideelle svar, eller bruke automatiserte måleverdier som beskrevet ovenfor. 

Den største utfordringen med evaluering utenfor nett er å sikre at testdatasettet er omfattende og fortsatt relevant. Agenten kan prestere godt på et fast testsett, men møte helt andre forespørsler i produksjon. Derfor bør du oppdatere testsettene med nye grensetilfeller og eksempler som gjenspeiler virkelige scenarioer. Det er nyttig å kombinere små «røykprøver» med større evalueringssett: små sett for raske kontroller og større sett for bredere ytelsesmålinger.

### Evaluering på nett 

![Oversikt over måleverdier for observerbarhet](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Dette viser til evaluering av agenten i et levende, virkelighetsnært miljø, altså under faktisk bruk i produksjon. Evaluering på nett innebærer kontinuerlig overvåking av agentens ytelse i reelle brukerinteraksjoner og analyse av resultatene. 

Du kan for eksempel følge med på suksessrater, brukertilfredshet eller andre måleverdier for faktisk trafikk. Fordelen med evaluering på nett er at den **fanger opp ting du kanskje ikke hadde forutsett i et laboratoriemiljø** – du kan observere modellendringer over tid (hvis agentens effektivitet svekkes når inndatamønstrene endres) og oppdage uventede forespørsler eller situasjoner som ikke fantes i testdataene dine. Dette gir et realistisk bilde av hvordan agenten oppfører seg i praksis. 

Evaluering på nett innebærer ofte innsamling av indirekte og direkte tilbakemeldinger fra brukere, som nevnt, og eventuelt kjøring av skyggetester eller A//B-tester (der en ny versjon av agenten kjører parallelt, slik at den kan sammenlignes med den gamle). Utfordringen er at det kan være vanskelig å få pålitelige etiketter eller poengsummer for reelle interaksjoner – du må kanskje basere deg på tilbakemeldinger fra brukere eller nedstrømsmålinger (for eksempel om brukeren klikket på resultatet). 

### Kombiner de to

Evaluering på nett og utenfor nett utelukker ikke hverandre; de utfyller hverandre i stor grad. Innsikt fra overvåking på nett (for eksempel nye typer brukerforespørsler som agenten håndterer dårlig) kan brukes til å utvide og forbedre testdatasett for evaluering utenfor nett. Omvendt kan agenter som presterer godt i tester utenfor nett, settes ut i produksjon med større trygghet og overvåkes på nett. 

Mange team bruker faktisk en sløyfe: 

_evaluer utenfor nett –> sett i produksjon –> overvåk på nett –> samle inn nye feiltilfeller –> legg til i datasettet for evaluering utenfor nett –> forbedre agenten –> gjenta_.

## Vanlige problemer

Når du setter AI-agenter i produksjon, kan du støte på ulike utfordringer. Her er noen vanlige problemer og mulige løsninger:

| **Problem**    | **Mulig løsning**   |
| ------------- | ------------------ |
| AI-agenten utfører ikke oppgaver på en konsekvent måte | - Forbedre prompten som gis til AI-agenten; vær tydelig på målene.<br>- Finn ut om det kan være nyttig å dele oppgavene inn i deloppgaver og la flere agenter håndtere dem. |
| AI-agenten havner i gjentatte løkker  | - Sørg for å ha tydelige vilkår og betingelser for avslutning, slik at agenten vet når prosessen skal stoppes.<br>- For komplekse oppgaver som krever resonnering og planlegging bør du bruke en større modell som er spesialisert på resonneringsoppgaver. |
| AI-agentens verktøykall fungerer dårlig   | - Test og valider verktøyets resultat utenfor agentsystemet.<br>- Forbedre de definerte parameterne, promptene og navnene på verktøyene.  |
| Multiagentsystemet presterer ikke på en konsekvent måte | - Forbedre promptene som gis til hver agent, slik at de er spesifikke og tydelig forskjellige fra hverandre.<br>- Bygg et hierarkisk system med en «ruter»- eller kontrollagent som avgjør hvilken agent som passer best. |

Mange av disse problemene er enklere å identifisere når observerbarhet er på plass. Sporene og måleverdiene vi har omtalt tidligere, hjelper deg med å finne nøyaktig hvor i agentens arbeidsflyt problemene oppstår, slik at feilsøking og optimalisering blir langt mer effektivt.

## Håndtering av kostnader

Her er noen strategier for å håndtere kostnadene ved å sette AI-agenter i produksjon:

**Bruk mindre modeller:** Små språkmodeller (SLM-er) kan fungere godt for enkelte agentbaserte bruksområder og redusere kostnadene betydelig. Som nevnt tidligere er det beste for å forstå hvor godt en SLM vil fungere for ditt bruksområde, å bygge et evalueringssystem som måler og sammenligner ytelsen med større modeller. Vurder å bruke SLM-er til enklere oppgaver, som intensjonsklassifisering eller parameteruttrekk, og reserver større modeller for kompleks resonnering.

**Bruk en rutermodell:** En lignende strategi er å bruke et utvalg av modeller i ulike størrelser. Du kan bruke en LLM/SLM eller en serverløs funksjon til å rute forespørsler til de best egnede modellene ut fra kompleksiteten. Dette vil også bidra til å redusere kostnadene og samtidig sikre god ytelse for de riktige oppgavene. Du kan for eksempel rute enkle spørsmål til mindre og raskere modeller og bare bruke kostbare, store modeller til komplekse resonneringsoppgaver.

**Bufring av svar:** Å identifisere vanlige forespørsler og oppgaver og gi svarene før de går gjennom det agentbaserte systemet ditt, er en god måte å redusere mengden lignende forespørsler på. Du kan også implementere en flyt som bruker enklere AI-modeller til å finne ut hvor lik en forespørsel er forespørsler du allerede har bufret. Denne strategien kan redusere kostnadene betydelig for ofte stilte spørsmål eller vanlige arbeidsflyter.

## La oss se hvordan dette fungerer i praksis

For å kjøre [evalueringsnotatboken i Foundry](./code_samples/10-python-agent-framework.ipynb), må du fullføre [kursoppsettet](../00-course-setup/README.md#verify-your-setup). Evaluatoren bruker den samme modelldistribusjonen og krever ingen ekstern telemetritjeneste.

I [eksempelnotatboken i denne delen](./code_samples/10-expense_claim-demo.ipynb)skal vi se eksempler på hvordan vi kan bruke observerbarhetsverktøy til å overvåke og evaluere agenten vår.


### Har du flere spørsmål om AI-agenter i produksjon?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på spørretimer og få svar på spørsmålene dine om AI-agenter.

## Klar til å lansere?

Nå vet du hvordan du observerer en agent med spor, spenn og måledata, og hvordan du evaluerer den offline og online. Disse ideene bygger på hverandre i senere leksjoner, blant annet leksjon 16 om distribusjon i stor skala. Hvis du vil ta et eget, helhetlig kurs som samler produksjonspraksis rundt én agent, kan du utforske:

**[Bygg AI-agenter fra grunnen av til produksjon](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** er laget for å gjennomgås i rekkefølge, med ett eksempel: en **agent for introduksjon av utviklere**. Kurset følger denne agenten gjennom hele livssyklusen:

- **Utforming**, deretter **bygging** med Microsoft Agent Framework.
- **Evaluering** i Microsoft Foundry, der evalueringsideene fra denne leksjonen brukes både offline og online.
- **Distribusjon** som en driftet agent, og klargjøring for produksjon: styring, minne, en verktøykasse via MCP og A2A.

Dette kurset introduserer produksjonskonsepter i flere leksjoner, mens Zero To Production samler dem i en helhetlig reise med én agent.

## Forrige leksjon

[Metakognitivt designmønster](../09-metacognition/README.md)

## Neste leksjon

[Agentiske protokoller](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->