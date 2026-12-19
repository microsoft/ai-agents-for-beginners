# AI-agenter i produktion: observerbarhed og evaluering

[![AI-agenter i produktion](../../../translated_images/da/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Efterhånden som AI-agenter går fra eksperimentelle prototyper til virkelige anvendelser, bliver det vigtigt at kunne forstå deres adfærd, overvåge deres ydeevne og systematisk evaluere deres resultater.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du/forstår:
- Grundlæggende begreber inden for observerbarhed og evaluering af agenter
- Teknikker til at forbedre agenters ydeevne, omkostninger og effektivitet
- Hvad og hvordan du systematisk evaluerer dine AI-agenter
- Hvordan du styrer omkostningerne, når du sætter AI-agenter i produktion
- Hvordan du instrumenterer agenter, der er bygget med Microsoft Agent Framework

Målet er at give dig den viden, du skal bruge til at forvandle dine agenter fra "sorte bokse" til gennemsigtige, håndterbare og pålidelige systemer.

_**Bemærk:** Det er vigtigt at sætte AI-agenter, der er sikre og pålidelige, i produktion. Se også lektionen [Opbygning af pålidelige AI-agenter](../06-building-trustworthy-agents/README.md) .._

## Traces og spans

Værktøjer til observerbarhed som [Langfuse](https://langfuse.com/) eller [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) repræsenterer typisk agentkørsler som traces og spans.

- **Trace** repræsenterer en komplet agentopgave fra start til slut (såsom håndtering af en brugerforespørgsel).
- **Spans** er individuelle trin i tracen (såsom et kald til en sprogmodel eller hentning af data).

![Træstruktur for en trace i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Uden observerbarhed kan en AI-agent føles som en "sort boks" – dens interne tilstand og ræsonnement er uigennemsigtige, hvilket gør det vanskeligt at diagnosticere problemer eller optimere ydeevnen. Med observerbarhed bliver agenter til "glaskasser", der giver den gennemsigtighed, som er afgørende for at opbygge tillid og sikre, at de fungerer efter hensigten. 

## Hvorfor observerbarhed er vigtig i produktionsmiljøer

Overgangen til produktionsmiljøer med AI-agenter medfører et nyt sæt udfordringer og krav. Observerbarhed er ikke længere "rart at have", men en kritisk funktion:

*   **Fejlfinding og analyse af grundårsager**: Når en agent fejler eller producerer et uventet resultat, giver værktøjer til observerbarhed de traces, der skal til for at finde frem til fejlens kilde. Det er især vigtigt for komplekse agenter, der kan involvere flere LLM-kald, værktøjsinteraktioner og betinget logik.
*   **Håndtering af latenstid og omkostninger**: AI-agenter er ofte afhængige af LLM'er og andre eksterne API'er, der faktureres pr. token eller pr. kald. Observerbarhed gør det muligt at spore disse kald præcist og hjælper med at identificere handlinger, der er usædvanligt langsomme eller dyre. Det gør det muligt for teams at optimere prompts, vælge mere effektive modeller eller redesigne arbejdsgange for at styre driftsomkostningerne og sikre en god brugeroplevelse.
*   **Tillid, sikkerhed og overholdelse af regler**: I mange anvendelser er det vigtigt at sikre, at agenter opfører sig sikkert og etisk. Observerbarhed giver et revisionsspor over agentens handlinger og beslutninger. Det kan bruges til at opdage og afbøde problemer som prompt injection, generering af skadeligt indhold eller forkert håndtering af personhenførbare oplysninger (PII). Du kan for eksempel gennemgå traces for at forstå, hvorfor en agent gav et bestemt svar eller brugte et bestemt værktøj.
*   **Løbende forbedringscyklusser**: Data om observerbarhed er grundlaget for en iterativ udviklingsproces. Ved at overvåge, hvordan agenter klarer sig i den virkelige verden, kan teams identificere områder, der kan forbedres, indsamle data til finjustering af modeller og validere effekten af ændringer. Det skaber en feedbacksløjfe, hvor indsigter fra produktionen baseret på onlineevaluering informerer offlineeksperimenter og forbedringer, hvilket gradvist giver bedre agentydelse.

## Vigtige målinger at følge

For at overvåge og forstå agenters adfærd bør man følge en række målinger og signaler. De specifikke målinger kan variere afhængigt af agentens formål, men nogle er universelt vigtige.

Her er nogle af de mest almindelige målinger, som værktøjer til observerbarhed overvåger:

**Latenstid:** Hvor hurtigt svarer agenten? Lange ventetider påvirker brugeroplevelsen negativt. Du bør måle latenstiden for opgaver og individuelle trin ved at spore agentkørsler. En agent, der for eksempel bruger 20 sekunder på alle modelkald, kan gøres hurtigere ved at bruge en hurtigere model eller køre modelkald parallelt.

**Omkostninger:** Hvad koster hver agentkørsel? AI-agenter er afhængige af LLM-kald, der faktureres pr. token, eller eksterne API'er. Hyppig brug af værktøjer eller flere prompts kan hurtigt øge omkostningerne. Hvis en agent for eksempel kalder en LLM fem gange for en marginal kvalitetsforbedring, skal du vurdere, om omkostningen er berettiget, eller om du kan reducere antallet af kald eller bruge en billigere model. Overvågning i realtid kan også hjælpe med at identificere uventede stigninger (f.eks. fejl, der medfører for mange API-kald).

**Fejl i forespørgsler:** Hvor mange forespørgsler fejlede agenten? Det kan omfatte API-fejl eller mislykkede værktøjskald. For at gøre din agent mere robust over for disse fejl i produktion kan du opsætte reservefunktioner eller nye forsøg. Hvis LLM-udbyder A f.eks. er nede, skifter du til LLM-udbyder B som reserve.

**Brugerfeedback:** Direkte evalueringer fra brugerne giver værdifuld indsigt. Det kan omfatte eksplicitte vurderinger (👍 tommel op/👎 tommel ned, ⭐ 1-5 stjerner) eller skriftlige kommentarer. Vedvarende negativ feedback bør få dig til at reagere, da det er et tegn på, at agenten ikke fungerer som forventet. 

**Implicit brugerfeedback:** Brugernes adfærd giver indirekte feedback, selv uden eksplicitte vurderinger. Det kan omfatte, at brugeren omformulerer et spørgsmål med det samme, gentager forespørgsler eller klikker på en knap for at prøve igen. Hvis du f.eks. ser, at brugere gentagne gange stiller det samme spørgsmål, er det et tegn på, at agenten ikke fungerer som forventet.

**Nøjagtighed:** Hvor ofte producerer agenten korrekte eller ønskværdige resultater? Definitionerne af nøjagtighed varierer (f.eks. korrekt problemløsning, nøjagtighed ved informationssøgning, brugertilfredshed). Første skridt er at definere, hvordan succes ser ud for din agent. Du kan følge nøjagtigheden via automatiserede kontroller, evalueringsresultater eller etiketter for opgaveafslutning. Du kan for eksempel markere traces som "lykkedes" eller "mislykkedes". 

**Automatiserede evalueringsmålinger:** Du kan også opsætte automatiserede evalueringer. Du kan for eksempel bruge en LLM til at bedømme agentens resultat, f.eks. om det er nyttigt og præcist. Der findes også flere open source-biblioteker, der hjælper med at bedømme forskellige aspekter af agenten. F.eks. [RAGAS](https://docs.ragas.io/) til RAG-agenter eller [LLM Guard](https://github.com/protectai/llm-guard) til at registrere skadeligt sprog eller prompt injection. 

I praksis giver en kombination af disse målinger det bedste overblik over en AI-agents tilstand. I dette kapitels [eksempel på en notesbog](./code_samples/10-expense_claim-demo.ipynb)viser vi, hvordan disse målinger ser ud i virkelige eksempler, men først lærer vi, hvordan en typisk evalueringsarbejdsgang ser ud.

## Instrumentér din agent

For at indsamle tracingdata skal du instrumentere din kode. Målet er at instrumentere agentkoden, så den udsender traces og målinger, der kan indsamles, behandles og visualiseres af en platform til observerbarhed.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) er blevet en branchestandard for observerbarhed af LLM'er. Den leverer et sæt API'er, SDK'er og værktøjer til at generere, indsamle og eksportere telemetridata. 

Der findes mange instrumenteringsbiblioteker, som omslutter eksisterende agentframeworks og gør det nemt at eksportere OpenTelemetry-spans til et værktøj til observerbarhed. Microsoft Agent Framework har indbygget integration med OpenTelemetry. Nedenfor er et eksempel på instrumentering af en MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Den [eksempelnotesbog](./code_samples/10-expense_claim-demo.ipynb) i dette kapitel viser, hvordan du instrumenterer din MAF-agent.

**Manuel oprettelse af spans:** Instrumenteringsbiblioteker giver et godt udgangspunkt, men der er ofte tilfælde, hvor der er brug for mere detaljerede eller brugerdefinerede oplysninger. Du kan oprette spans manuelt for at tilføje brugerdefineret programlogik. Endnu vigtigere er det, at de kan berige automatisk eller manuelt oprettede spans med brugerdefinerede attributter (også kendt som tags eller metadata). Disse attributter kan omfatte forretningsspecifikke data, mellemliggende beregninger eller enhver kontekst, der kan være nyttig til fejlfinding eller analyse, såsom `user_id`, `session_id`, eller `model_version`.

Eksempel på manuel oprettelse af traces og spans med [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluering af agenter

Observerbarhed giver os målinger, men evaluering er processen med at analysere disse data (og udføre tests) for at afgøre, hvor godt en AI-agent klarer sig, og hvordan den kan forbedres. Med andre ord: Når du har disse traces og målinger, hvordan bruger du dem så til at bedømme agenten og træffe beslutninger? 

Regelmæssig evaluering er vigtig, fordi AI-agenter ofte er ikke-deterministiske og kan ændre sig (gennem opdateringer eller ændret modeladfærd) – uden evaluering ved du ikke, om din "smarte agent" faktisk gør sit arbejde godt, eller om den er blevet dårligere.

Der er to kategorier af evaluering af AI-agenter: **onlineevaluering** og **offlineevaluering**. Begge er værdifulde og supplerer hinanden. Vi begynder som regel med offlineevaluering, da det er det mindste nødvendige trin, før en agent sættes i produktion.

### Offlineevaluering

![Datasætelementer i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Her evalueres agenten i et kontrolleret miljø, typisk ved hjælp af testdatasæt og ikke forespørgsler fra livebrugere. Du bruger kuraterede datasæt, hvor du kender det forventede resultat eller den korrekte adfærd, og kører derefter agenten på dem. 

Hvis du for eksempel har bygget en agent til matematiske tekstopgaver, kan du have et [testdatasæt](https://huggingface.co/datasets/openai/gsm8k) med 100 opgaver med kendte svar. Offlineevaluering udføres ofte under udviklingen (og kan indgå i CI- og/CD-pipelines) for at kontrollere forbedringer eller forebygge regressioner. Fordelen er, at evalueringen er **gentagelig, og at du kan få tydelige nøjagtighedsmålinger, eftersom du har facit**. Du kan også simulere brugerforespørgsler og måle agentens svar i forhold til ideelle svar eller bruge automatiserede målinger som beskrevet ovenfor. 

Den største udfordring ved offlineevaluering er at sikre, at testdatasættet er omfattende og fortsat relevant – agenten klarer sig måske godt på et fast testdatasæt, men møder helt andre forespørgsler i produktion. Derfor bør du holde testsæt opdaterede med nye kanttilfælde og eksempler, der afspejler virkelige scenarier. Det er nyttigt at kombinere små "smoketesttilfælde" med større evalueringssæt: små sæt til hurtige kontroller og større sæt til bredere målinger af ydeevnen.

### Onlineevaluering 

![Oversigt over målinger for observerbarhed](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Dette henviser til evaluering af agenten i et live-miljø fra den virkelige verden, dvs. under faktisk brug i produktion. Onlineevaluering indebærer løbende overvågning af agentens ydeevne i reelle brugerinteraktioner og analyse af resultaterne. 

Du kan for eksempel følge succesrater, brugertilfredshed eller andre målinger på live-trafik. Fordelen ved onlineevaluering er, at den **indfanger forhold, du måske ikke havde forudset i et laboratoriemiljø** – du kan observere modeldrift over tid (hvis agentens effektivitet forringes, efterhånden som inputmønstrene ændrer sig) og opdage uventede forespørgsler eller situationer, der ikke var med i dine testdata. Det giver et retvisende billede af, hvordan agenten opfører sig i praksis. 

Onlineevaluering indebærer ofte indsamling af implicit og eksplicit brugerfeedback, som omtalt, og eventuelt kørsel af skyggetests eller A/B-tests (hvor en ny version af agenten kører parallelt, så den kan sammenlignes med den gamle). Udfordringen er, at det kan være svært at få pålidelige etiketter eller bedømmelser af liveinteraktioner – du kan være nødt til at basere dig på brugerfeedback eller efterfølgende målinger (som f.eks. om brugeren klikkede på resultatet). 

### Kombination af de to

Online- og offlineevalueringer udelukker ikke hinanden; de supplerer i høj grad hinanden. Indsigter fra onlineovervågning (f.eks. nye typer brugerforespørgsler, som agenten klarer dårligt) kan bruges til at udvide og forbedre offline-testdatasæt. Omvendt kan agenter, der klarer sig godt i offline-tests, sættes mere sikkert i produktion og overvåges online. 

Faktisk indfører mange teams en cyklus: 

_evaluér offline –> sæt i produktion –> overvåg online –> indsaml nye fejlsager –> føj dem til offline-datasættet –> forbedr agenten –> gentag_.

## Almindelige problemer

Når du sætter AI-agenter i produktion, kan du støde på forskellige udfordringer. Her er nogle almindelige problemer og mulige løsninger:

| **Problem**    | **Mulig løsning**   |
| ------------- | ------------------ |
| AI-agenten udfører ikke opgaver konsekvent | - Forfin prompten til AI-agenten; vær tydelig om målene.<br>- Find ud af, hvor det kan hjælpe at opdele opgaverne i delopgaver og lade flere agenter håndtere dem. |
| AI-agenten havner i endeløse løkker  | - Sørg for at have tydelige afslutningsvilkår og -betingelser, så agenten ved, hvornår processen skal stoppes.<br>- Brug en større model, der er specialiseret i ræsonneringsopgaver, til komplekse opgaver, der kræver ræsonnement og planlægning. |
| AI-agentens værktøjskald fungerer dårligt   | - Test og validér værktøjets output uden for agentsystemet.<br>- Forfin de definerede parametre, prompts og værktøjsnavne.  |
| Multi-agent-systemet fungerer ikke konsekvent | - Forfin prompts til hver agent for at sikre, at de er specifikke og adskiller sig tydeligt fra hinanden.<br>- Opbyg et hierarkisk system med en "routing-" eller controller-agent, der afgør, hvilken agent der er den rette. |

Mange af disse problemer er lettere at identificere, når observerbarhed er på plads. De traces og målinger, vi har omtalt tidligere, hjælper med at fastslå præcist, hvor i agentens arbejdsgang problemerne opstår, så fejlfinding og optimering bliver langt mere effektiv.

## Styring af omkostninger

Her er nogle strategier til at styre omkostningerne ved at sætte AI-agenter i produktion:

**Brug af mindre modeller:** Små sprogmodeller (SLMs) kan fungere godt til visse agentbaserede anvendelser og reducere omkostningerne betydeligt. Som nævnt tidligere er det bedst at opbygge et evalueringssystem til at fastslå og sammenligne ydeevnen med større modeller for at forstå, hvor godt en SLM vil fungere til dit anvendelsesområde. Overvej at bruge SLM'er til enklere opgaver som hensigtsklassificering eller parameterudtræk, mens større modeller forbeholdes kompleks ræsonnering.

**Brug af en routemodel:** En lignende strategi er at bruge en mangfoldighed af modeller i forskellige størrelser. Du kan bruge en LLM/SLM eller en serverløs funktion til at dirigere anmodninger efter kompleksitet til de bedst egnede modeller. Det hjælper også med at reducere omkostningerne og samtidig sikre ydeevnen til de rette opgaver. Du kan f.eks. sende enkle forespørgsler til mindre, hurtigere modeller og kun bruge dyre, store modeller til komplekse ræsonneringsopgaver.

**Caching af svar:** Det er en god måde at reducere mængden af lignende anmodninger på at identificere almindelige anmodninger og opgaver og give svarene, før de sendes gennem dit agentbaserede system. Du kan endda implementere et forløb, der bruger mere grundlæggende AI-modeller til at identificere, hvor lig en anmodning er de anmodninger, du har gemt i cachen. Denne strategi kan reducere omkostningerne betydeligt for ofte stillede spørgsmål eller almindelige arbejdsgange.

## Lad os se, hvordan det fungerer i praksis

For at køre [Foundry-evalueringsnotesbogen](./code_samples/10-python-agent-framework.ipynb)skal du gennemføre [kursusopsætningen](../00-course-setup/README.md#verify-your-setup). Dens evaluator bruger den samme modelimplementering og kræver ikke en ekstern telemetritjeneste.

I [eksempelnotesbogen i dette afsnit](./code_samples/10-expense_claim-demo.ipynb), ser vi eksempler på, hvordan vi kan bruge observerbarhedsværktøjer til at overvåge og evaluere vores agent.


### Har du flere spørgsmål om AI-agenter i produktion?

Slut dig til [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre deltagere, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Klar til at sende i produktion?

Nu ved du, hvordan du observerer en agent med traces, spans og målepunkter, og hvordan du evaluerer den offline og online. Disse idéer bygger videre på hinanden i senere lektioner, herunder lektion 16 om implementering i stor skala. Hvis du vil følge et separat, end-to-end-kursus, der samler produktionspraksis omkring én agent, kan du udforske:

**[Byg AI-agenter fra bunden til produktion](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** er designet til at blive fulgt i rækkefølge med ét eksempel: en **agent til udvikleronboarding**. Den fører agenten gennem hele livscyklussen:

- **Design**, derefter **byg** med Microsoft Agent Framework.
- **Evaluer** i Microsoft Foundry, hvor evalueringsidéerne fra denne lektion anvendes offline og online.
- **Implementer** som en hostet agent, og gør den klar til produktion: styring, hukommelse, en værktøjskasse via MCP og A2A.

Selvom dette kursus introducerer produktionskoncepter på tværs af flere lektioner, samler Zero To Production dem i et end-to-end-forløb med én agent.

## Forrige lektion

[Metakognitionsdesignmønster](../09-metacognition/README.md)

## Næste lektion

[Agentprotokoller](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->