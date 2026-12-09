# AI-agenter i produktion: Observabilitet og evaluering

[![AI-agenter i produktion](../../../translated_images/da/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Efterhånden som AI-agenter går fra eksperimentelle prototyper til virkelige applikationer, bliver evnen til at forstå deres adfærd, overvåge deres ydeevne og systematisk evaluere deres output vigtig.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du/forstår:
- Grundlæggende begreber inden for agentobservabilitet og -evaluering
- Teknikker til at forbedre agenters ydeevne, omkostninger og effektivitet
- Hvad og hvordan du systematisk evaluerer dine AI-agenter
- Hvordan du styrer omkostningerne, når du sætter AI-agenter i produktion
- Hvordan du instrumenterer agenter, der er bygget med Microsoft Agent Framework

Målet er at give dig den viden, der skal til for at forvandle dine "black box"-agenter til gennemsigtige, håndterbare og pålidelige systemer.

_**Bemærk:** Det er vigtigt at implementere AI-agenter, der er sikre og pålidelige. Se også lektionen [Opbygning af pålidelige AI-agenter](../06-building-trustworthy-agents/README.md)._

## Traces og spans

Observabilitetsværktøjer som [Langfuse](https://langfuse.com/) eller [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) repræsenterer typisk agentkørsler som traces og spans.

- **Trace** repræsenterer en komplet agentopgave fra start til slut (f.eks. håndtering af en brugerforespørgsel).
- **Spans** er individuelle trin i tracen (f.eks. et kald til en sprogmodel eller hentning af data).

![Trace-træ i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Uden observabilitet kan en AI-agent føles som en "black box" – dens interne tilstand og ræsonnement er uigennemsigtige, hvilket gør det vanskeligt at diagnosticere problemer eller optimere ydeevnen. Med observabilitet bliver agenter til "glass boxes", der giver den gennemsigtighed, som er afgørende for at opbygge tillid og sikre, at de fungerer som tilsigtet.

## Hvorfor observabilitet er vigtig i produktionsmiljøer

Når AI-agenter flyttes til produktionsmiljøer, opstår der et nyt sæt udfordringer og krav. Observabilitet er ikke længere "rart at have", men en kritisk funktion:

*   **Fejlfinding og analyse af grundårsager**: Når en agent fejler eller producerer et uventet output, giver observabilitetsværktøjer de traces, der skal til for at finde fejlens kilde. Det er især vigtigt i komplekse agenter, der kan involvere flere LLM-kald, værktøjsinteraktioner og betinget logik.
*   **Håndtering af latenstid og omkostninger**: AI-agenter er ofte afhængige af LLM'er og andre eksterne API'er, der faktureres pr. token eller pr. kald. Observabilitet gør det muligt at spore disse kald præcist og hjælper med at identificere handlinger, der er unødigt langsomme eller dyre. Det gør det muligt for teams at optimere prompts, vælge mere effektive modeller eller redesigne arbejdsgange for at styre driftsomkostningerne og sikre en god brugeroplevelse.
*   **Tillid, sikkerhed og overholdelse af regler**: I mange applikationer er det vigtigt at sikre, at agenter opfører sig sikkert og etisk. Observabilitet giver et revisionsspor over agentens handlinger og beslutninger. Det kan bruges til at opdage og afhjælpe problemer som prompt injection, generering af skadeligt indhold eller forkert håndtering af personhenførbare oplysninger (PII). Du kan f.eks. gennemgå traces for at forstå, hvorfor en agent gav et bestemt svar eller brugte et bestemt værktøj.
*   **Løbende forbedringsforløb**: Observabilitetsdata er grundlaget for en iterativ udviklingsproces. Ved at overvåge, hvordan agenter klarer sig i den virkelige verden, kan teams identificere områder, der kan forbedres, indsamle data til finjustering af modeller og validere effekten af ændringer. Det skaber en feedbacksløjfe, hvor indsigter fra onlineevaluering i produktionen informerer offlineeksperimentering og videreudvikling, hvilket gradvist forbedrer agentens ydeevne.

## Vigtige målinger at følge

For at overvåge og forstå agenters adfærd bør en række målinger og signaler følges. De specifikke målinger kan variere afhængigt af agentens formål, men nogle er universelt vigtige.

Her er nogle af de mest almindelige målinger, som observabilitetsværktøjer overvåger:

**Latenstid:** Hvor hurtigt svarer agenten? Lange ventetider påvirker brugeroplevelsen negativt. Du bør måle latenstiden for opgaver og individuelle trin ved at spore agentkørsler. En agent, der f.eks. bruger 20 sekunder på alle modelkald, kan gøres hurtigere ved at bruge en hurtigere model eller køre modelkald parallelt.

**Omkostninger:** Hvad koster hver agentkørsel? AI-agenter er afhængige af LLM-kald, der faktureres pr. token, eller eksterne API'er. Hyppig brug af værktøjer eller flere prompts kan hurtigt øge omkostningerne. Hvis en agent f.eks. kalder en LLM fem gange for en marginal kvalitetsforbedring, skal du vurdere, om omkostningen er berettiget, eller om du kan reducere antallet af kald eller bruge en billigere model. Overvågning i realtid kan også hjælpe med at identificere uventede stigninger (f.eks. fejl, der forårsager for mange API-løkker).

**Anmodningsfejl:** Hvor mange anmodninger mislykkedes for agenten? Det kan omfatte API-fejl eller mislykkede værktøjskald. For at gøre din agent mere robust over for disse fejl i produktion kan du opsætte alternative løsninger eller genforsøg. Hvis f.eks. LLM-udbyder A er nede, skifter du til LLM-udbyder B som reserve.

**Brugerfeedback:** Direkte brugerevalueringer giver værdifuld indsigt. Det kan omfatte eksplicitte vurderinger (👍tommel op/👎tommel ned, ⭐1-5 stjerner) eller skriftlige kommentarer. Konsekvent negativ feedback bør gøre dig opmærksom, da det er et tegn på, at agenten ikke fungerer som forventet.

**Implicit brugerfeedback:** Brugeradfærd giver indirekte feedback, selv uden eksplicitte vurderinger. Det kan omfatte, at brugeren omformulerer et spørgsmål med det samme, gentager forespørgsler eller klikker på en genforsøgsknap. Hvis du f.eks. ser, at brugere gentagne gange stiller det samme spørgsmål, er det et tegn på, at agenten ikke fungerer som forventet.

**Nøjagtighed:** Hvor ofte producerer agenten korrekte eller ønskværdige output? Definitioner af nøjagtighed varierer (f.eks. korrekt problemløsning, nøjagtighed ved informationssøgning, brugertilfredshed). Det første skridt er at definere, hvordan succes ser ud for din agent. Du kan følge nøjagtigheden via automatiske kontroller, evalueringsresultater eller etiketter for opgavefuldførelse. Du kan f.eks. markere traces som "lykkedes" eller "mislykkedes".

**Automatiske evalueringsmålinger:** Du kan også opsætte automatiske evalueringer. Du kan f.eks. bruge en LLM til at vurdere agentens output, f.eks. om det er hjælpsomt og nøjagtigt. Der findes også flere open source-biblioteker, som hjælper dig med at vurdere forskellige aspekter af agenten. F.eks. [RAGAS](https://docs.ragas.io/) til RAG-agenter eller [LLM Guard](https://github.com/protectai/llm-guard) til at opdage skadeligt sprog eller prompt injection.

I praksis giver en kombination af disse målinger det bedste overblik over en AI-agents tilstand. I kapitlets [eksempelnotesbog](./code_samples/10-expense_claim-demo.ipynb) viser vi, hvordan disse målinger ser ud i konkrete eksempler, men først lærer vi, hvordan en typisk evalueringsarbejdsgang ser ud.

## Instrumentér din agent

For at indsamle sporingsdata skal du instrumentere din kode. Målet er at instrumentere agentkoden, så den udsender traces og målinger, der kan indsamles, behandles og visualiseres af en observabilitetsplatform.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) er blevet en branchestandard for LLM-observabilitet. Det leverer et sæt API'er, SDK'er og værktøjer til at generere, indsamle og eksportere telemetridata.

Der findes mange instrumenteringsbiblioteker, der omslutter eksisterende agentframeworks og gør det nemt at eksportere OpenTelemetry-spans til et observabilitetsværktøj. Microsoft Agent Framework integrerer OpenTelemetry indbygget. Nedenfor er et eksempel på, hvordan man instrumenterer en MAF-agent:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Eksempelnotesbogen](./code_samples/10-expense_claim-demo.ipynb) i dette kapitel viser, hvordan du instrumenterer din MAF-agent.

**Manuel oprettelse af spans:** Instrumenteringsbiblioteker giver et godt grundlag, men der er ofte brug for mere detaljerede eller brugerdefinerede oplysninger. Du kan oprette spans manuelt for at tilføje brugerdefineret applikationslogik. Vigtigere endnu kan de berige automatisk eller manuelt oprettede spans med brugerdefinerede attributter (også kendt som tags eller metadata). Disse attributter kan omfatte forretningsspecifikke data, mellemliggende beregninger eller enhver kontekst, der kan være nyttig til fejlfinding eller analyse, såsom `user_id`, `session_id` eller `model_version`.

Eksempel på manuel oprettelse af traces og spans med [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3):

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Agent-evaluering

Observabilitet giver os målinger, men evaluering er processen med at analysere disse data (og udføre tests) for at afgøre, hvor godt en AI-agent klarer sig, og hvordan den kan forbedres. Med andre ord: Når du har disse traces og målinger, hvordan bruger du dem så til at bedømme agenten og træffe beslutninger?

Regelmæssig evaluering er vigtig, fordi AI-agenter ofte er ikke-deterministiske og kan udvikle sig (gennem opdateringer eller ændret modeladfærd) – uden evaluering ville du ikke vide, om din "intelligente agent" rent faktisk udfører sit arbejde godt, eller om dens ydeevne er blevet forringet.

Der er to kategorier af evaluering af AI-agenter: **onlineevaluering** og **offlineevaluering**. Begge er værdifulde og supplerer hinanden. Vi begynder typisk med offlineevaluering, da det er det mindst nødvendige trin, før en agent implementeres.

### Offlineevaluering

![Datasætelementer i Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Det indebærer at evaluere agenten i et kontrolleret miljø, typisk ved hjælp af testdatasæt og ikke live brugerforespørgsler. Du bruger kuraterede datasæt, hvor du kender det forventede output eller den korrekte adfærd, og kører derefter agenten på dem.

Hvis du f.eks. har bygget en agent til matematiske tekstopgaver, kan du have et [testdatasæt](https://huggingface.co/datasets/openai/gsm8k) med 100 opgaver med kendte svar. Offlineevaluering udføres ofte under udviklingen (og kan være en del af CI/CD-pipelines) for at kontrollere forbedringer eller forhindre regressioner. Fordelen er, at evalueringen er **gentagelig, og at du kan få tydelige nøjagtighedsmålinger, fordi du har facitdata**. Du kan også simulere brugerforespørgsler og måle agentens svar op imod ideelle svar eller bruge automatiske målinger som beskrevet ovenfor.

Den største udfordring ved offlineevaluering er at sikre, at testdatasættet er dækkende og forbliver relevant – agenten klarer sig måske godt på et fast testsæt, men møder meget anderledes forespørgsler i produktion. Derfor bør du holde testsæt opdateret med nye randtilfælde og eksempler, der afspejler virkelige scenarier​. Det er nyttigt at kombinere små "smoke tests" med større evalueringssæt: små sæt til hurtige kontroller og større sæt til bredere ydeevnemålinger​.

### Onlineevaluering

![Oversigt over observabilitetsmålinger](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Det henviser til evaluering af agenten i et live miljø fra den virkelige verden, dvs. under faktisk brug i produktion. Onlineevaluering indebærer løbende overvågning af agentens ydeevne i reelle brugerinteraktioner og analyse af resultaterne.

Du kan f.eks. følge succesrater, brugertilfredshedsscorer eller andre målinger på live-trafik. Fordelen ved onlineevaluering er, at den **indfanger forhold, som du måske ikke kan forudse i et laboratoriemiljø** – du kan observere modeldrift over tid (hvis agentens effektivitet forringes, når inputmønstre ændrer sig) og opdage uventede forespørgsler eller situationer, der ikke var med i dine testdata​. Det giver et retvisende billede af, hvordan agenten opfører sig i den virkelige verden.

Onlineevaluering indebærer ofte indsamling af implicit og eksplicit brugerfeedback, som beskrevet, og eventuelt kørsel af shadow-tests eller A/B-tests (hvor en ny version af agenten kører parallelt for at blive sammenlignet med den gamle). Udfordringen er, at det kan være vanskeligt at få pålidelige etiketter eller scorer for live-interaktioner – du kan være nødt til at støtte dig til brugerfeedback eller efterfølgende målinger (f.eks. om brugeren klikkede på resultatet).

### Kombination af de to

Online- og offlineevaluering udelukker ikke hinanden; de supplerer hinanden i høj grad. Indsigter fra onlinemonitorering (f.eks. nye typer brugerforespørgsler, som agenten håndterer dårligt) kan bruges til at udvide og forbedre offline-testdatasæt. Omvendt kan agenter, der klarer sig godt i offlinetests, implementeres med større sikkerhed og derefter overvåges online.

Mange teams anvender faktisk en løkke:

_evaluér offline -> implementér -> overvåg online -> indsaml nye fejleksempler -> føj dem til offline-datasættet -> forbedr agenten -> gentag_.

## Almindelige problemer

Når du implementerer AI-agenter i produktion, kan du støde på forskellige udfordringer. Her er nogle almindelige problemer og mulige løsninger:

| **Problem**    | **Mulig løsning**   |
| ------------- | ------------------ |
| AI-agenten udfører ikke opgaver konsekvent | - Forfin prompten til AI-agenten; vær tydelig omkring målene.<br>- Undersøg, om det kan hjælpe at opdele opgaverne i underopgaver og lade flere agenter håndtere dem. |
| AI-agenten havner i uendelige løkker  | - Sørg for tydelige afslutningsvilkår og -betingelser, så agenten ved, hvornår processen skal stoppes.<br>- Brug en større model, der er specialiseret i ræsonneringsopgaver, til komplekse opgaver, der kræver ræsonnement og planlægning. |
| AI-agentens værktøjskald fungerer ikke godt   | - Test og validér værktøjets output uden for agentsystemet.<br>- Forfin de definerede parametre, prompts og navngivningen af værktøjer.  |
| Multiagentsystemet fungerer ikke konsekvent | - Forfin prompts til hver agent for at sikre, at de er specifikke og adskiller sig fra hinanden.<br>- Opbyg et hierarkisk system med en "routing"- eller controller-agent til at afgøre, hvilken agent der er den rette. |

Mange af disse problemer kan identificeres mere effektivt, når observabilitet er på plads. De traces og målinger, vi tidligere har omtalt, hjælper med at finde præcis, hvor i agentens arbejdsgang problemerne opstår, så fejlfinding og optimering bliver langt mere effektiv.

## Håndtering af omkostninger

Her er nogle strategier til at styre omkostningerne ved at sætte AI-agenter i produktion:

**Brug af mindre modeller:** Små sprogmodeller (SLM'er) kan klare sig godt til visse agentiske anvendelsestilfælde og reducere omkostningerne betydeligt. Som nævnt tidligere er det at opbygge et evalueringssystem til at fastslå og sammenligne ydeevnen med større modeller den bedste måde at forstå, hvor godt en SLM vil klare sig til dit anvendelsestilfælde. Overvej at bruge SLM'er til enklere opgaver som klassificering af hensigter eller udtræk af parametre, mens du reserverer større modeller til kompleks ræsonnering.

**Brug af en routermodel:** En lignende strategi er at bruge en række forskellige modeller i forskellige størrelser. Du kan bruge en LLM/SLM eller en serverløs funktion til at dirigere anmodninger efter kompleksitet til de bedst egnede modeller. Det vil også hjælpe med at reducere omkostningerne og samtidig sikre god ydeevne på de rette opgaver. Du kan f.eks. dirigere simple forespørgsler til mindre, hurtigere modeller og kun bruge dyre, store modeller til opgaver, der kræver kompleks ræsonnering.

**Caching af svar:** Det er en god måde at reducere mængden af lignende anmodninger på at identificere almindelige anmodninger og opgaver og levere svarene, før de sendes gennem dit agentiske system. Du kan endda implementere et flow til at identificere, hvor meget en anmodning ligner dine cachelagrede anmodninger, ved hjælp af mere grundlæggende AI-modeller. Denne strategi kan reducere omkostningerne betydeligt for ofte stillede spørgsmål eller almindelige arbejdsgange.

## Lad os se, hvordan det fungerer i praksis

For at køre [Foundry-evalueringsnotesbogen](./code_samples/10-python-agent-framework.ipynb) skal du gennemføre [kursusopsætningen](../00-course-setup/README.md#verify-your-setup). Evaluatoren bruger den samme modelinstallation og kræver ikke en ekstern telemetritjeneste.

I [eksempelnotesbogen i dette afsnit](./code_samples/10-expense_claim-demo.ipynb) ser vi eksempler på, hvordan vi kan bruge observerbarhedsværktøjer til at overvåge og evaluere vores agent.


### Har du flere spørgsmål om AI-agenter i produktion?

Bliv medlem af [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Forrige lektion

[Metakognitionsdesignmønster](../09-metacognition/README.md)

## Næste lektion

[Agentiske protokoller](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->