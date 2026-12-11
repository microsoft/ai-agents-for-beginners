# AI-agenter i produktion: Observerbarhed og evaluering

[![AI-agenter i produktion](../../../translated_images/da/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Efterhånden som AI-agenter bevæger sig fra eksperimentelle prototyper til anvendelser i den virkelige verden, bliver det vigtigt at kunne forstå deres adfærd, overvåge deres ydeevne og evaluere deres resultater systematisk.

## Læringsmål

Når du har gennemført denne lektion, vil du vide, hvordan du/forstår:
- Grundlæggende begreber inden for agentobserverbarhed og evaluering
- Teknikker til at forbedre agenters ydeevne, omkostninger og effektivitet
- Hvad og hvordan du evaluerer dine AI-agenter systematisk
- Hvordan du styrer omkostningerne, når du sætter AI-agenter i produktion
- Hvordan du instrumenterer agenter, der er bygget med Microsoft Agent Framework

Målet er at give dig den viden, du skal bruge til at omdanne dine agenter fra "sorte bokse" til gennemsigtige, håndterbare og pålidelige systemer.

_**Bemærk:** Det er vigtigt at sætte AI-agenter, der er sikre og pålidelige, i produktion. Se også lektionen [Opbygning af pålidelige AI-agenter](../06-building-trustworthy-agents/README.md) for mere information._

## Traces og spans

Observerbarhedsværktøjer som [Langfuse](https://langfuse.com/) eller [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) repræsenterer som regel agentkørsler som traces og spans.

- **Trace** repræsenterer en komplet agentopgave fra start til slut (såsom håndtering af en brugerforespørgsel).
- **Spans** er individuelle trin i en trace (såsom kald til en sprogmodel eller hentning af data).

![Træstruktur for traces i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Uden observerbarhed kan en AI-agent virke som en "sort boks" – dens interne tilstand og ræsonnement er uigennemsigtige, hvilket gør det svært at diagnosticere problemer eller optimere ydeevnen. Med observerbarhed bliver agenter til "glaskasser", der giver den gennemsigtighed, som er afgørende for at opbygge tillid og sikre, at de fungerer efter hensigten. 

## Hvorfor observerbarhed er vigtig i produktionsmiljøer

Overgangen til produktionsmiljøer med AI-agenter medfører en ny række udfordringer og krav. Observerbarhed er ikke længere blot "rart at have", men en kritisk funktion:

*   **Fejlfinding og analyse af grundårsager**: Når en agent fejler eller genererer et uventet resultat, giver observerbarhedsværktøjer de traces, der skal til for at finde frem til fejlens kilde. Det er især vigtigt i komplekse agenter, der kan involvere flere LLM-kald, værktøjsinteraktioner og betinget logik.
*   **Håndtering af latenstid og omkostninger**: AI-agenter er ofte afhængige af LLM'er og andre eksterne API'er, der faktureres pr. token eller pr. kald. Observerbarhed gør det muligt at spore disse kald præcist og hjælper med at identificere operationer, der er særligt langsomme eller dyre. Det gør det muligt for teams at optimere prompts, vælge mere effektive modeller eller redesigne arbejdsgange for at styre driftsomkostningerne og sikre en god brugeroplevelse.
*   **Tillid, sikkerhed og overholdelse af regler**: I mange anvendelser er det vigtigt at sikre, at agenter opfører sig sikkert og etisk. Observerbarhed giver et revisionsspor over agentens handlinger og beslutninger. Det kan bruges til at opdage og afhjælpe problemer som prompt injection, generering af skadeligt indhold eller forkert håndtering af personhenførbare oplysninger (PII). Du kan for eksempel gennemgå traces for at forstå, hvorfor en agent gav et bestemt svar eller brugte et bestemt værktøj.
*   **Løbende forbedringscyklusser**: Observerbarhedsdata er grundlaget for en iterativ udviklingsproces. Ved at overvåge, hvordan agenter klarer sig i den virkelige verden, kan teams identificere områder, der kan forbedres, indsamle data til finjustering af modeller og validere effekten af ændringer. Det skaber en feedbackcyklus, hvor indsigter fra onlineevaluering i produktion informerer offlineeksperimenter og forbedringer, så agentens ydeevne gradvist bliver bedre.

## Vigtige målinger at følge

For at overvåge og forstå agenters adfærd bør en række målinger og signaler følges. De specifikke målinger kan variere afhængigt af agentens formål, men nogle er universelt vigtige.

Her er nogle af de mest almindelige målinger, som observerbarhedsværktøjer overvåger:

**Latenstid:** Hvor hurtigt svarer agenten? Lange ventetider påvirker brugeroplevelsen negativt. Du bør måle latenstiden for opgaver og individuelle trin ved at spore agentkørsler. En agent, der for eksempel bruger 20 sekunder på alle modelkald, kan gøres hurtigere ved at bruge en hurtigere model eller køre modelkald parallelt.

**Omkostninger:** Hvad koster hver agentkørsel? AI-agenter er afhængige af LLM-kald, der faktureres pr. token, eller eksterne API'er. Hyppig brug af værktøjer eller flere prompts kan hurtigt øge omkostningerne. Hvis en agent for eksempel kalder en LLM fem gange for en marginal kvalitetsforbedring, skal du vurdere, om omkostningen kan retfærdiggøres, eller om du kan reducere antallet af kald eller bruge en billigere model. Overvågning i realtid kan også hjælpe med at identificere uventede stigninger (f.eks. fejl, der forårsager for mange API-kald i en løkke).

**Fejl i forespørgsler:** Hvor mange forespørgsler har agenten ikke kunnet håndtere? Det kan omfatte API-fejl eller mislykkede værktøjskald. For at gøre agenten mere robust over for disse fejl i produktion kan du konfigurere reservefunktioner eller gentagne forsøg. Hvis f.eks. LLM-udbyder A er nede, skifter du til LLM-udbyder B som reserve.

**Brugerfeedback:** Direkte brugerevalueringer giver værdifuld indsigt. Det kan omfatte eksplicitte vurderinger (👍tommel op/👎tommel ned, ⭐1-5 stjerner) eller kommentarer i tekstform. Konsekvent negativ feedback bør være et advarselstegn, da det tyder på, at agenten ikke fungerer som forventet. 

**Implicit brugerfeedback:** Brugeradfærd giver indirekte feedback, selv uden eksplicitte vurderinger. Det kan omfatte, at brugeren omformulerer et spørgsmål med det samme, gentager forespørgsler eller klikker på en knap til nyt forsøg. Hvis brugerne f.eks. gentagne gange stiller det samme spørgsmål, er det et tegn på, at agenten ikke fungerer som forventet.

**Nøjagtighed:** Hvor ofte genererer agenten korrekte eller ønskværdige resultater? Definitionen af nøjagtighed varierer (f.eks. korrekt problemløsning, nøjagtighed i informationssøgning, brugertilfredshed). Det første skridt er at definere, hvordan succes ser ud for din agent. Du kan følge nøjagtigheden via automatiserede kontroller, evalueringsresultater eller etiketter for opgavefuldførelse. Du kan for eksempel markere traces som "gennemført" eller "mislykket". 

**Automatiserede evalueringsmålinger:** Du kan også konfigurere automatiserede evalueringer. Du kan for eksempel bruge en LLM til at bedømme agentens resultat, f.eks. om det er hjælpsomt og nøjagtigt. Der findes også flere open source-biblioteker, som hjælper dig med at bedømme forskellige aspekter af agenten. F.eks. [RAGAS](https://docs.ragas.io/) til RAG-agenter eller [LLM Guard](https://github.com/protectai/llm-guard) til at opdage skadeligt sprog eller prompt injection. 

I praksis giver en kombination af disse målinger det bedste overblik over en AI-agents tilstand. I dette kapitels [eksempelnotebook](./code_samples/10-expense_claim-demo.ipynb), viser vi, hvordan disse målinger ser ud i konkrete eksempler, men først lærer vi, hvordan en typisk evalueringsarbejdsgang ser ud.

## Instrumentér din agent

Hvis du vil indsamle sporingsdata, skal du instrumentere din kode. Målet er at instrumentere agentens kode, så den udsender traces og målinger, der kan indsamles, behandles og visualiseres af en observerbarhedsplatform.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) er blevet en branchestandard for LLM-observerbarhed. Den tilbyder et sæt API'er, SDK'er og værktøjer til at generere, indsamle og eksportere telemetridata. 

Der findes mange instrumenteringsbiblioteker, som omslutter eksisterende agentframeworks og gør det nemt at eksportere OpenTelemetry-spans til et observerbarhedsværktøj. Microsoft Agent Framework har indbygget integration med OpenTelemetry. Nedenfor vises et eksempel på instrumentering af en MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Den [eksempelnotebook](./code_samples/10-expense_claim-demo.ipynb) i dette kapitel viser, hvordan du instrumenterer din MAF-agent.

**Manuel oprettelse af spans:** Instrumenteringsbiblioteker giver et godt udgangspunkt, men der er ofte situationer, hvor man har brug for mere detaljerede eller tilpassede oplysninger. Du kan oprette spans manuelt for at tilføje brugerdefineret programlogik. Endnu vigtigere er det, at du kan berige spans, der er oprettet automatisk eller manuelt, med brugerdefinerede attributter (også kaldet tags eller metadata). Disse attributter kan omfatte forretningsspecifikke data, mellemberegninger eller enhver anden kontekst, der kan være nyttig ved fejlfinding eller analyse, såsom `user_id`, `session_id`, eller `model_version`.

Eksempel på manuel oprettelse af traces og spans med [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluering af agenter

Observerbarhed giver os målinger, men evaluering er processen med at analysere disse data (og udføre tests) for at afgøre, hvor godt en AI-agent klarer sig, og hvordan den kan forbedres. Med andre ord: Når du har disse traces og målinger, hvordan bruger du dem så til at vurdere agenten og træffe beslutninger? 

Regelmæssig evaluering er vigtig, fordi AI-agenter ofte er ikke-deterministiske og kan ændre sig (som følge af opdateringer eller ændret modeladfærd) – uden evaluering ved du ikke, om din "smarte agent" faktisk gør sit arbejde godt, eller om dens ydeevne er blevet forringet.

Der er to kategorier af evaluering af AI-agenter: **onlineevaluering** og **offlineevaluering**. Begge dele er værdifulde og supplerer hinanden. Vi begynder som regel med offlineevaluering, da det er det mindste nødvendige skridt, før en agent sættes i produktion.

### Offlineevaluering

![Datasætelementer i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Her evalueres agenten i et kontrolleret miljø, typisk ved hjælp af testdatasæt og ikke forespørgsler fra rigtige brugere. Du bruger kuraterede datasæt, hvor du kender det forventede resultat eller den korrekte adfærd, og kører derefter agenten på dem. 

Hvis du for eksempel har bygget en agent til matematiske tekstopgaver, kan du have et [testdatasæt](https://huggingface.co/datasets/openai/gsm8k) med 100 opgaver med kendte svar. Offlineevaluering foretages ofte under udviklingen (og kan indgå i CI-/CD-pipelines) for at kontrollere forbedringer eller forhindre tilbagegang. Fordelen er, at evalueringen er **gentagelig, og at du kan få tydelige nøjagtighedsmålinger, fordi du har facit**. Du kan også simulere brugerforespørgsler og måle agentens svar i forhold til ideelle svar eller bruge automatiserede målinger som beskrevet ovenfor. 

Den største udfordring ved offlineevaluering er at sikre, at testdatasættet er omfattende og fortsat relevant – agenten klarer sig måske godt på et fast testdatasæt, men møder meget anderledes forespørgsler i produktion. Derfor bør du opdatere testdatasættene med nye randtilfælde og eksempler, der afspejler situationer fra den virkelige verden​. Det er nyttigt at kombinere små "smoke tests" med større evalueringssæt: små sæt til hurtige kontroller og større sæt til bredere målinger af ydeevnen​.

### Onlineevaluering 

![Oversigt over observerbarhedsmålinger](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Dette henviser til evaluering af agenten i et aktivt miljø fra den virkelige verden, dvs. under faktisk brug i produktion. Onlineevaluering indebærer løbende overvågning af agentens ydeevne i reelle brugerinteraktioner og analyse af resultaterne. 

Du kan for eksempel følge succesrater, brugertilfredshed eller andre målinger på aktiv trafik. Fordelen ved onlineevaluering er, at den **opfanger forhold, som du måske ikke havde forudset i et laboratoriemiljø** – du kan observere modeldrift over tid (hvis agentens effektivitet falder, efterhånden som inputmønstrene ændrer sig) og opdage uventede forespørgsler eller situationer, som ikke indgik i testdataene​. Det giver et retvisende billede af, hvordan agenten opfører sig i virkeligheden. 

Onlineevaluering indebærer ofte indsamling af implicit og eksplicit brugerfeedback, som nævnt tidligere, og eventuelt også skyggetests eller A/B-tests (hvor en ny version af agenten kører parallelt for at blive sammenlignet med den gamle). Udfordringen er, at det kan være svært at få pålidelige etiketter eller bedømmelser af liveinteraktioner – du kan være nødt til at basere dig på brugerfeedback eller efterfølgende målinger (som f.eks. om brugeren klikkede på resultatet). 

### Kombination af de to

Online- og offlineevaluering udelukker ikke hinanden; de supplerer hinanden i høj grad. Indsigter fra onlineovervågning (f.eks. nye typer brugerforespørgsler, som agenten håndterer dårligt) kan bruges til at udvide og forbedre offline-testdatasæt. Omvendt kan agenter, der klarer sig godt i offlinetests, sættes mere trygt i produktion og overvåges online. 

Faktisk benytter mange teams en cyklus: 

_evaluér offline –> sæt i produktion –> overvåg online –> indsaml nye fejlsituationer –> føj dem til offline-datasættet –> forbedr agenten –> gentag_.

## Almindelige problemer

Når du sætter AI-agenter i produktion, kan du støde på forskellige udfordringer. Her er nogle almindelige problemer og mulige løsninger:

| **Problem**    | **Mulig løsning**   |
| ------------- | ------------------ |
| AI-agenten udfører ikke opgaverne konsekvent | - Gør prompten til AI-agenten mere præcis, og vær tydelig om målene.<br>- Undersøg, om det kan hjælpe at opdele opgaverne i delopgaver og lade flere agenter håndtere dem. |
| AI-agenten ender i gentagne løkker  | - Sørg for at have tydelige afslutningskriterier og -betingelser, så agenten ved, hvornår processen skal stoppes.<br>- Til komplekse opgaver, der kræver ræsonnement og planlægning, skal du bruge en større model, der er specialiseret i ræsonnementsopgaver. |
| AI-agentens værktøjskald fungerer ikke godt   | - Test og validér værktøjets output uden for agentsystemet.<br>- Forfin de definerede parametre, prompts og navngivningen af værktøjerne.  |
| Multi-agent-systemet fungerer ikke konsekvent | - Forfin prompts til hver agent, så de er specifikke og tydeligt forskellige fra hinanden.<br>- Opbyg et hierarkisk system med en "routing"- eller controller-agent, der afgør, hvilken agent der er den rette. |

Mange af disse problemer kan lettere identificeres, når observerbarhed er på plads. De traces og målinger, vi tidligere har gennemgået, hjælper med at finde præcis, hvor i agentens arbejdsgang problemerne opstår, så fejlfinding og optimering bliver langt mere effektiv.

## Håndtering af omkostninger

Her er nogle strategier til at styre omkostningerne ved at sætte AI-agenter i produktion:

**Brug af mindre modeller:** Små sprogmodeller (SLM'er) kan klare sig godt i visse agentiske anvendelser og reducere omkostningerne betydeligt. Som nævnt tidligere er det bedst at opbygge et evalueringssystem til at fastslå og sammenligne ydeevnen med større modeller for at forstå, hvor godt en SLM vil fungere til din anvendelse. Overvej at bruge SLM'er til enklere opgaver som klassificering af hensigter eller udtræk af parametre, mens du gemmer større modeller til kompleks ræsonnering.

**Brug af en routermodel:** En lignende strategi er at bruge en række forskellige modeller i forskellige størrelser. Du kan bruge en LLM/SLM eller en serverløs funktion til at dirigere forespørgsler til de bedst egnede modeller ud fra kompleksiteten. Det hjælper også med at reducere omkostningerne og samtidig sikre ydeevnen til de rette opgaver. Du kan for eksempel sende enkle forespørgsler til mindre og hurtigere modeller og kun bruge dyre, store modeller til komplekse ræsonneringsopgaver.

**Caching af svar:** En god måde at reducere mængden af lignende forespørgsler på er at identificere almindelige forespørgsler og opgaver og give svarene, inden de passerer gennem dit agentiske system. Du kan endda implementere et flow, der bruger mere grundlæggende AI-modeller til at identificere, hvor meget en forespørgsel ligner dine cachede forespørgsler. Denne strategi kan reducere omkostningerne betydeligt for ofte stillede spørgsmål eller almindelige arbejdsgange.

## Lad os se, hvordan det fungerer i praksis

For at køre [Foundry-evalueringsnotebooken](./code_samples/10-python-agent-framework.ipynb), skal du gennemføre [kursusopsætningen](../00-course-setup/README.md#verify-your-setup). Evaluatoren bruger den samme modelimplementering og kræver ikke en ekstern telemetritjeneste.

I [eksempelnotebooken i dette afsnit](./code_samples/10-expense_claim-demo.ipynb)ser vi eksempler på, hvordan vi kan bruge observerbarhedsværktøjer til at overvåge og evaluere vores agent.


### Har du flere spørgsmål om AI-agenter i produktion?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Klar til at sætte det i drift?

Nu ved du, hvordan du observerer en agent med traces, spans og målinger, og hvordan du evaluerer den offline og online. Disse idéer bygger videre på hinanden i senere lektioner, herunder lektion 16 om implementering i stor skala. Hvis du ønsker et separat, end-to-end-kursus, der samler produktionspraksis omkring én agent, kan du se:

**[Byg AI-agenter fra bunden til produktion](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** er tilrettelagt, så det gennemføres i rækkefølge med ét eksempel: en **agent til udviklerintroduktion**. Den fører agenten gennem hele livscyklussen:

- **Design**, derefter **byg** med Microsoft Agent Framework.
- **Evaluer** i Microsoft Foundry ved at anvende lektionens idéer om offline- og onlineevaluering.
- **Implementer** som en hostet agent, og gør den klar til produktion: styring, hukommelse, en værktøjskasse via MCP og A2A.

Dette kursus introducerer produktionsbegreber på tværs af flere lektioner, mens Zero To Production samler dem i et end-to-end-forløb med én agent.

## Forrige lektion

[Designmønster for metakognition](../09-metacognition/README.md)

## Næste lektion

[Agentiske protokoller](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->