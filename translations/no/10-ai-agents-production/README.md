# AI-agenter i produksjon: observerbarhet og evaluering

[![AI-agenter i produksjon](../../../translated_images/no/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Etter hvert som AI-agenter går fra eksperimentelle prototyper til virkelige applikasjoner, blir evnen til å forstå atferden deres, overvåke ytelsen og systematisk evaluere resultatene viktig.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan/forstår du:
- Grunnleggende konsepter innen observerbarhet og evaluering av agenter
- Teknikker for å forbedre agentenes ytelse, kostnader og effektivitet
- Hva og hvordan du systematisk kan evaluere AI-agentene dine
- Hvordan du kontrollerer kostnadene når du distribuerer AI-agenter til produksjon
- Hvordan du instrumenterer agenter bygget med Microsoft Agent Framework

Målet er å gi deg kunnskapen du trenger for å gjøre «black box»-agentene dine om til transparente, håndterbare og pålitelige systemer.

_**Merk:** Det er viktig å distribuere AI-agenter som er trygge og pålitelige. Ta også en titt på leksjonen [Bygging av pålitelige AI-agenter](../06-building-trustworthy-agents/README.md)._

## Spor og spenn

Verktøy for observerbarhet, som [Langfuse](https://langfuse.com/) eller [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), representerer vanligvis agentkjøringer som spor og spenn.

- **Spor** representerer en fullstendig agentoppgave fra start til slutt (for eksempel behandling av en brukerforespørsel).
- **Spenn** er individuelle trinn i sporet (for eksempel et kall til en språkmodell eller henting av data).

![Sporstruktur i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Uten observerbarhet kan en AI-agent føles som en «black box» – den interne tilstanden og resonneringen er ugjennomsiktig, noe som gjør det vanskelig å diagnostisere problemer eller optimalisere ytelsen. Med observerbarhet blir agenter «glassbokser» som gir innsyn, noe som er avgjørende for å bygge tillit og sikre at de fungerer som tiltenkt.

## Hvorfor observerbarhet er viktig i produksjonsmiljøer

Overgangen til å bruke AI-agenter i produksjonsmiljøer introduserer nye utfordringer og krav. Observerbarhet er ikke lenger bare «kjekt å ha», men en kritisk funksjon:

*   **Feilsøking og rotårsaksanalyse**: Når en agent svikter eller produserer et uventet resultat, gir verktøy for observerbarhet sporene som trengs for å finne kilden til feilen. Dette er spesielt viktig for komplekse agenter som kan omfatte flere LLM-kall, samhandling med verktøy og betinget logikk.
*   **Håndtering av ventetid og kostnader**: AI-agenter er ofte avhengige av LLM-er og andre eksterne API-er som faktureres per token eller kall. Observerbarhet gjør det mulig å spore disse kallene nøyaktig, og hjelper med å identifisere operasjoner som er svært trege eller kostbare. Dermed kan team optimalisere ledetekster, velge mer effektive modeller eller utforme arbeidsflyter på nytt for å håndtere driftskostnader og sikre en god brukeropplevelse.
*   **Tillit, sikkerhet og samsvar**: I mange applikasjoner er det viktig å sikre at agenter oppfører seg trygt og etisk. Observerbarhet gir et revisjonsspor over agentens handlinger og beslutninger. Dette kan brukes til å oppdage og redusere problemer som ledetekstinjeksjon, generering av skadelig innhold eller feil håndtering av personidentifiserende informasjon (PII). Du kan for eksempel gjennomgå spor for å forstå hvorfor en agent ga et bestemt svar eller brukte et bestemt verktøy.
*   **Kontinuerlige forbedringssløyfer**: Data fra observerbarhet er grunnlaget for en iterativ utviklingsprosess. Ved å overvåke hvordan agenter presterer i den virkelige verden, kan team identifisere områder som kan forbedres, samle inn data for finjustering av modeller og validere virkningen av endringer. Dette skaper en tilbakemeldingssløyfe der innsikt fra evaluering på nett i produksjon gir grunnlag for eksperimentering og forbedring uten nett, noe som fører til stadig bedre agentytelse.

## Viktige måleverdier å følge med på

For å overvåke og forstå agentatferd bør en rekke måleverdier og signaler følges med på. De spesifikke måleverdiene kan variere avhengig av agentens formål, men noen er viktige i alle tilfeller.

Her er noen av de vanligste måleverdiene som verktøy for observerbarhet overvåker:

**Ventetid:** Hvor raskt svarer agenten? Lange ventetider påvirker brukeropplevelsen negativt. Du bør måle ventetiden for oppgaver og individuelle trinn ved å spore agentkjøringer. En agent som for eksempel bruker 20 sekunder på alle modellkallene, kan gjøres raskere ved å bruke en raskere modell eller kjøre modellkallene parallelt.

**Kostnader:** Hva koster hver agentkjøring? AI-agenter er avhengige av LLM-kall som faktureres per token, eller eksterne API-er. Hyppig bruk av verktøy eller flere ledetekster kan raskt øke kostnadene. Hvis en agent for eksempel kaller en LLM fem ganger for en marginal kvalitetsforbedring, må du vurdere om kostnaden er berettiget, eller om du kan redusere antall kall eller bruke en rimeligere modell. Sanntidsovervåking kan også bidra til å oppdage uventede økninger (f.eks. feil som fører til overdreven mange API-sløyfer).

**Forespørselsfeil:** Hvor mange forespørsler mislyktes agenten med? Dette kan omfatte API-feil eller mislykkede verktøykall. For å gjøre agenten mer robust mot slike feil i produksjon kan du konfigurere reservealternativer eller nye forsøk. Hvis for eksempel LLM-leverandør A er nede, bytter du til LLM-leverandør B som reserve.

**Tilbakemeldinger fra brukere:** Direkte brukervurderinger gir verdifull innsikt. Dette kan omfatte uttrykkelige vurderinger (👍tommel opp/👎tommel ned, ⭐1–5 stjerner) eller tekstkommentarer. Vedvarende negative tilbakemeldinger bør varsle deg, siden det er et tegn på at agenten ikke fungerer som forventet.

**Indirekte tilbakemeldinger fra brukere:** Brukeratferd gir indirekte tilbakemeldinger, selv uten uttrykkelige vurderinger. Dette kan omfatte at brukere umiddelbart omformulerer spørsmål, gjentar forespørsler eller klikker på en prøv på nytt-knapp. Hvis du for eksempel ser at brukere gjentatte ganger stiller det samme spørsmålet, er dette et tegn på at agenten ikke fungerer som forventet.

**Nøyaktighet:** Hvor ofte produserer agenten riktige eller ønskelige resultater? Definisjoner av nøyaktighet varierer (f.eks. hvor godt problemløsningen treffer, nøyaktighet ved informasjonsinnhenting eller brukertilfredshet). Første steg er å definere hvordan suksess ser ut for agenten din. Du kan følge med på nøyaktighet gjennom automatiserte kontroller, evalueringspoeng eller etiketter for fullføring av oppgaver. Du kan for eksempel merke spor som «vellykket» eller «mislykket».

**Automatiserte evalueringsmålinger:** Du kan også sette opp automatiserte evalueringer. Du kan for eksempel bruke en LLM til å vurdere agentens resultat, f.eks. om det er nyttig, nøyaktig eller ikke. Det finnes også flere biblioteker med åpen kildekode som hjelper deg med å vurdere ulike aspekter ved agenten. [RAGAS](https://docs.ragas.io/) kan for eksempel brukes for RAG-agenter, og [LLM Guard](https://github.com/protectai/llm-guard) til å oppdage skadelig språk eller ledetekstinjeksjon.

I praksis gir en kombinasjon av disse måleverdiene det beste bildet av helsetilstanden til en AI-agent. I [eksempelnotatboken](./code_samples/10-expense_claim-demo.ipynb) i dette kapittelet viser vi deg hvordan disse måleverdiene ser ut i virkelige eksempler, men først lærer vi hvordan en typisk evalueringsarbeidsflyt ser ut.

## Instrumenter agenten din

For å samle inn sporingsdata må du instrumentere koden. Målet er å instrumentere agentkoden slik at den sender ut spor og måleverdier som kan fanges opp, behandles og visualiseres av en plattform for observerbarhet.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) har blitt en bransjestandard for LLM-observerbarhet. Den tilbyr et sett med API-er, SDK-er og verktøy for å generere, samle inn og eksportere telemetridata.

Det finnes mange instrumenteringsbiblioteker som pakker inn eksisterende agentrammeverk og gjør det enkelt å eksportere OpenTelemetry-spenn til et verktøy for observerbarhet. Microsoft Agent Framework har innebygd integrasjon med OpenTelemetry. Nedenfor er et eksempel på instrumentering av en MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Eksempelnotatboken](./code_samples/10-expense_claim-demo.ipynb) i dette kapittelet viser hvordan du instrumenterer MAF-agenten din.

**Manuell oppretting av spenn:** Instrumenteringsbiblioteker gir et godt utgangspunkt, men det er ofte behov for mer detaljert eller tilpasset informasjon. Du kan opprette spenn manuelt for å legge til tilpasset programlogikk. Enda viktigere er det at de kan berike automatisk eller manuelt opprettede spenn med tilpassede attributter (også kjent som tagger eller metadata). Disse attributtene kan omfatte forretningsspesifikke data, mellomliggende beregninger eller kontekst som kan være nyttig for feilsøking eller analyse, for eksempel `user_id`, `session_id` eller `model_version`.

Eksempel på manuell oppretting av spor og spenn med [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3):

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agent-evaluering

Observerbarhet gir oss måleverdier, men evaluering er prosessen med å analysere disse dataene (og utføre tester) for å avgjøre hvor godt en AI-agent presterer, og hvordan den kan forbedres. Med andre ord: Når du har disse sporene og måleverdiene, hvordan bruker du dem til å vurdere agenten og ta beslutninger?

Regelmessig evaluering er viktig fordi AI-agenter ofte er ikke-deterministiske og kan utvikle seg (gjennom oppdateringer eller endret modellatferd). Uten evaluering vet du ikke om den «smarte agenten» faktisk gjør jobben sin godt, eller om ytelsen har blitt dårligere.

Det finnes to kategorier evaluering av AI-agenter: **evaluering på nett** og **evaluering uten nett**. Begge er nyttige og utfyller hverandre. Vi begynner vanligvis med evaluering uten nett, siden dette er det minste som kreves før en agent distribueres.

### Evaluering uten nett

![Datasettelementer i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Dette innebærer å evaluere agenten i et kontrollert miljø, vanligvis ved hjelp av testdatasett, ikke forespørsler fra faktiske brukere. Du bruker kuraterte datasett der du kjenner det forventede resultatet eller den riktige atferden, og kjører deretter agenten på disse.

Hvis du for eksempel har laget en agent for matematiske tekstoppgaver, kan du ha et [testdatasett](https://huggingface.co/datasets/openai/gsm8k) med 100 oppgaver med kjente svar. Evaluering uten nett gjøres ofte under utvikling (og kan inngå i CI/CD-pipelines) for å kontrollere forbedringer eller hindre tilbakegang. Fordelen er at evalueringen er **repeterbar, og at du får tydelige nøyaktighetsmålinger fordi du har fasiten**. Du kan også simulere brukerforespørsler og måle agentens svar opp mot ideelle svar, eller bruke automatiserte målinger som beskrevet ovenfor.

Den største utfordringen med evaluering uten nett er å sikre at testdatasettet er omfattende og fortsatt relevant – agenten kan prestere godt på et fast testsett, men møte helt andre forespørsler i produksjon. Derfor bør du holde testsettene oppdatert med nye kanttilfeller og eksempler som gjenspeiler virkelige situasjoner​. Det er nyttig å kombinere små «røykprøver» med større evalueringssett: små sett for raske kontroller og større sett for bredere ytelsesmålinger​.

### Evaluering på nett

![Oversikt over måleverdier for observerbarhet](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Dette viser til evaluering av agenten i et levende miljø fra den virkelige verden, det vil si under faktisk bruk i produksjon. Evaluering på nett innebærer å overvåke agentens ytelse i reelle samhandlinger med brukere og kontinuerlig analysere resultatene.

Du kan for eksempel følge med på suksessrater, brukertilfredshet eller andre måleverdier for faktisk trafikk. Fordelen med evaluering på nett er at den **fanger opp ting du kanskje ikke forutser i et laboratoriemiljø** – du kan observere modellavdrift over tid (hvis agentens effektivitet synker når inndatamønstrene endres) og oppdage uventede forespørsler eller situasjoner som ikke fantes i testdataene dine​. Dette gir et realistisk bilde av hvordan agenten oppfører seg i den virkelige verden.

Evaluering på nett innebærer ofte å samle inn indirekte og direkte tilbakemeldinger fra brukere, som omtalt tidligere, og eventuelt kjøre skyggetester eller A/B-tester (der en ny versjon av agenten kjøres parallelt for å sammenlignes med den gamle). Utfordringen er at det kan være vanskelig å få pålitelige etiketter eller poeng for faktiske samhandlinger – du kan måtte basere deg på tilbakemeldinger fra brukere eller nedstrøms måleverdier (for eksempel om brukeren klikket på resultatet).

### Kombinere de to

Evaluering på nett og uten nett utelukker ikke hverandre; de utfyller hverandre svært godt. Innsikt fra overvåking på nett (f.eks. nye typer brukerforespørsler som agenten håndterer dårlig) kan brukes til å utvide og forbedre testdatasett for evaluering uten nett. Omvendt kan agenter som presterer godt i tester uten nett, distribueres med større trygghet og overvåkes på nett.

Mange team følger faktisk en slik sløyfe:

_evaluer uten nett -> distribuer -> overvåk på nett -> samle inn nye feiltilfeller -> legg til i datasettet for evaluering uten nett -> forbedre agenten -> gjenta_.

## Vanlige problemer

Når du distribuerer AI-agenter til produksjon, kan du støte på ulike utfordringer. Her er noen vanlige problemer og mulige løsninger:

| **Problem**    | **Mulig løsning**   |
| ------------- | ------------------ |
| AI-agenten utfører ikke oppgaver konsekvent | - Forbedre ledeteksten til AI-agenten; vær tydelig på målene.<br>- Finn ut om det kan hjelpe å dele oppgavene inn i deloppgaver og håndtere dem med flere agenter. |
| AI-agenten havner i kontinuerlige sløyfer  | - Sørg for tydelige vilkår og betingelser for avslutning, slik at agenten vet når prosessen skal stoppe.<br>- For komplekse oppgaver som krever resonnering og planlegging, bør du bruke en større modell som er spesialisert på resonneringsoppgaver. |
| AI-agentens verktøykall fungerer dårlig   | - Test og valider resultatet fra verktøyet utenfor agentsystemet.<br>- Forbedre de definerte parameterne, ledetekstene og navnene på verktøyene.  |
| Multiagent-systemet fungerer ikke konsekvent | - Forbedre ledetekstene til hver agent for å sikre at de er spesifikke og ulike fra hverandre.<br>- Bygg et hierarkisk system med en «ruting»- eller kontrollagent som avgjør hvilken agent som er riktig. |

Mange av disse problemene kan identifiseres mer effektivt når observerbarhet er på plass. Sporene og måleverdiene vi diskuterte tidligere, hjelper deg med å finne nøyaktig hvor i agentens arbeidsflyt problemene oppstår, noe som gjør feilsøking og optimalisering mye mer effektivt.

## Håndtering av kostnader

Her er noen strategier for å håndtere kostnadene ved å distribuere AI-agenter til produksjon:

**Bruk av mindre modeller:** Små språkmodeller (SLM-er) kan prestere godt på enkelte agentbaserte bruksområder og redusere kostnadene betydelig. Som nevnt tidligere er det best å bygge et evalueringssystem for å fastslå og sammenligne ytelsen med større modeller, slik at du kan forstå hvor godt en SLM vil prestere for ditt bruksområde. Vurder å bruke SLM-er til enklere oppgaver som intensjonsklassifisering eller parameteruttrekk, mens du reserverer større modeller for kompleks resonnering.

**Bruk av en rutermodell:** En lignende strategi er å bruke en rekke modeller i ulike størrelser. Du kan bruke en LLM/SLM eller en serverløs funksjon til å rute forespørsler basert på kompleksitet til modellene som passer best. Dette bidrar også til å redusere kostnadene, samtidig som ytelsen sikres for de rette oppgavene. Du kan for eksempel rute enkle spørsmål til mindre og raskere modeller, og bare bruke dyre, store modeller til komplekse resonneringsoppgaver.

**Bufring av svar:** Å identifisere vanlige forespørsler og oppgaver og gi svarene før de går gjennom det agentbaserte systemet, er en god måte å redusere mengden lignende forespørsler på. Du kan til og med implementere en flyt for å identifisere hvor lik en forespørsel er de bufrede forespørslene dine, ved hjelp av enklere AI-modeller. Denne strategien kan redusere kostnadene betydelig for ofte stilte spørsmål eller vanlige arbeidsflyter.

## La oss se hvordan dette fungerer i praksis

For å kjøre [Foundry-evalueringsnotatblokken](./code_samples/10-python-agent-framework.ipynb), fullfører du [kursoppsettet](../00-course-setup/README.md#verify-your-setup). Evaluatoren bruker den samme modelldistribusjonen og krever ikke en ekstern telemetritjeneste.

I [eksempelnotatblokken for denne delen](./code_samples/10-expense_claim-demo.ipynb) skal vi se eksempler på hvordan vi kan bruke observerbarhetsverktøy til å overvåke og evaluere agenten vår.


### Har du flere spørsmål om AI-agenter i produksjon?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre deltakere, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Forrige leksjon

[Metakognisjonsdesignmønster](../09-metacognition/README.md)

## Neste leksjon

[Agentbaserte protokoller](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->