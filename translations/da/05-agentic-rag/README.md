[![Agentisk RAG](../../../translated_images/da/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

# Agentisk RAG

Denne lektion giver et omfattende overblik over agentisk Retrieval-Augmented Generation (Agentic RAG), et fremvoksende AI-paradigme, hvor store sprogmodeller (LLMs) autonomt planlægger deres næste skridt, mens de henter information fra eksterne kilder. I modsætning til statiske mønstre, hvor man først henter information og derefter læser den, indebærer Agentic RAG iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output. Systemet evaluerer resultaterne, forbedrer forespørgslerne, anvender flere værktøjer efter behov og fortsætter denne cyklus, indtil det opnår en tilfredsstillende løsning.

## Introduktion

Til [Python-notebooken](./code_samples/05-python-agent-framework.ipynb)skal du fuldføre [opsætningen af Foundry-notebooken](../00-course-setup/README.md#verify-your-setup). Dens vidensbase ligger i hukommelsen: Der er ikke brug for en Azure AI Search-tjeneste, et indeks eller en nøgle.

Denne lektion gennemgår

- **Forstå Agentic RAG:**  Lær om det fremvoksende AI-paradigme, hvor store sprogmodeller (LLMs) autonomt planlægger deres næste skridt, mens de henter information fra eksterne datakilder.
- **Forstå den iterative maker-checker-tilgang:** Forstå løkken med iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output, som er designet til at forbedre korrektheden og håndtere fejlformede forespørgsler.
- **Udforsk praktiske anvendelser:** Identificér situationer, hvor Agentic RAG er særligt nyttig, f.eks. miljøer, hvor korrekthed har højeste prioritet, komplekse databaseinteraktioner og længerevarende arbejdsgange.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du kan/forstå:

- **Forstå Agentic RAG:** Lær om det fremvoksende AI-paradigme, hvor store sprogmodeller (LLMs) autonomt planlægger deres næste skridt, mens de henter information fra eksterne datakilder.
- **Iterativ maker-checker-tilgang:** Forstå konceptet med en løkke af iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output, som er designet til at forbedre korrektheden og håndtere fejlformede forespørgsler.
- **Eje ræsonneringsprocessen:** Forstå systemets evne til selv at styre ræsonneringsprocessen og træffe beslutninger om, hvordan problemer skal gribes an, uden at være afhængigt af foruddefinerede forløb.
- **Arbejdsgang:** Forstå, hvordan en agentisk model selvstændigt beslutter sig for at hente rapporter om markedstendenser, identificere konkurrentdata, sammenholde interne salgstal, syntetisere resultaterne og evaluere strategien.
- **Iterative løkker, værktøjsintegration og hukommelse:** Lær om systemets afhængighed af et interaktionsmønster i løkker, hvor tilstand og hukommelse bevares på tværs af trin for at undgå gentagne løkker og træffe velinformerede beslutninger.
- **Håndtering af fejltilstande og selvkorrektion:** Udforsk systemets robuste selvkorrektionsmekanismer, herunder gentagelse og nye forespørgsler, brug af diagnosticeringsværktøjer og inddragelse af menneskelig overvågning som reserve.
- **Grænser for autonomi:** Forstå begrænsningerne ved Agentic RAG med fokus på domænespecifik autonomi, afhængighed af infrastruktur og overholdelse af sikkerhedsforanstaltninger.
- **Praktiske anvendelser og værdi:** Identificér situationer, hvor Agentic RAG er særligt nyttig, f.eks. miljøer, hvor korrekthed har højeste prioritet, komplekse databaseinteraktioner og længerevarende arbejdsgange.
- **Governance, gennemsigtighed og tillid:** Lær om betydningen af governance og gennemsigtighed, herunder forklarlig ræsonnering, kontrol med bias og menneskelig overvågning.

## Hvad er Agentic RAG?

Agentisk Retrieval-Augmented Generation (Agentic RAG) er et fremvoksende AI-paradigme, hvor store sprogmodeller (LLMs) autonomt planlægger deres næste skridt, mens de henter information fra eksterne kilder. I modsætning til statiske mønstre, hvor man først henter information og derefter læser den, indebærer Agentic RAG iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output. Systemet evaluerer resultaterne, forbedrer forespørgslerne, anvender flere værktøjer efter behov og fortsætter denne cyklus, indtil det opnår en tilfredsstillende løsning. Denne iterative maker-checker-tilgang forbedrer korrektheden, håndterer fejlformede forespørgsler og sikrer resultater af høj kvalitet.

Systemet styrer aktivt sin egen ræsonneringsproces, omskriver mislykkede forespørgsler, vælger andre metoder til informationssøgning og integrerer flere værktøjer – f.eks. vektorsøgning i Azure AI Search, SQL-databaser eller brugerdefinerede API'er – inden det færdiggør sit svar. Det særlige kendetegn ved et agentisk system er dets evne til selv at styre sin ræsonneringsproces. Traditionelle RAG-implementeringer følger foruddefinerede forløb, men et agentisk system fastlægger selv rækkefølgen af trin ud fra kvaliteten af de oplysninger, det finder.

## Definition af agentisk Retrieval-Augmented Generation (Agentic RAG)

Agentisk Retrieval-Augmented Generation (Agentic RAG) er et fremvoksende paradigme inden for AI-udvikling, hvor LLM'er ikke blot henter information fra eksterne datakilder, men også selvstændigt planlægger deres næste skridt. I modsætning til statiske mønstre, hvor man først henter information og derefter læser den, eller nøje skrevne promptsekvenser, indebærer Agentic RAG en løkke af iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output. Ved hvert trin evaluerer systemet de opnåede resultater, beslutter, om forespørgslerne skal forbedres, anvender flere værktøjer efter behov og fortsætter denne cyklus, indtil det opnår en tilfredsstillende løsning.

Denne iterative maker-checker-tilgang er designet til at forbedre korrektheden, håndtere fejlformede forespørgsler til strukturerede databaser (f.eks. NL2SQL)og sikre afbalancerede resultater af høj kvalitet. I stedet for udelukkende at være afhængigt af nøje udformede promptkæder styrer systemet aktivt sin egen ræsonneringsproces. Det kan omskrive forespørgsler, der mislykkes, vælge andre metoder til informationssøgning og integrere flere værktøjer – f.eks. vektorsøgning i Azure AI Search, SQL-databaser eller brugerdefinerede API'er – inden det færdiggør sit svar. Dermed fjernes behovet for alt for komplekse orkestreringsstrukturer. I stedet kan en forholdsvis enkel løkke med LLM-kald → værktøjsbrug → LLM-kald → … give avancerede og velunderbyggede output.

![Agentic RAG's grundlæggende løkke](../../../translated_images/da/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Eje ræsonneringsprocessen

Det særlige kendetegn, der gør et system agentisk, er dets evne til selv at styre sin ræsonneringsproces. Traditionelle RAG-implementeringer er ofte afhængige af, at mennesker på forhånd definerer et forløb for modellen: en ræsonneringskæde, der beskriver, hvad der skal hentes, og hvornår.
Men når et system virkelig er agentisk, beslutter det selv, hvordan problemet skal gribes an. Det udfører ikke blot et script; det fastlægger selv rækkefølgen af trin ud fra kvaliteten af de oplysninger, det finder.
Hvis systemet f.eks. bliver bedt om at udarbejde en strategi for en produktlancering, er det ikke udelukkende afhængigt af en prompt, der beskriver hele arbejdsgangen for research og beslutningstagning. I stedet beslutter den agentiske model selv at:

1. Hente aktuelle rapporter om markedstendenser ved hjælp af Bing Web Grounding
2. Identificere relevante konkurrentdata ved hjælp af Azure AI Search.
3.	Sammenholde historiske interne salgstal ved hjælp af Azure SQL Database.
4. Sammenfatte resultaterne til en sammenhængende strategi, orkestreret via Azure OpenAI Service.
5.	Evaluere strategien for mangler eller uoverensstemmelser og om nødvendigt starte en ny runde med informationssøgning.
Alle disse trin – at forbedre forespørgsler, vælge kilder og fortsætte, indtil modellen er tilfreds med svaret – bestemmes af modellen og er ikke forhåndsprogrammeret af et menneske.

## Iterative løkker, værktøjsintegration og hukommelse

![Arkitektur for værktøjsintegration](../../../translated_images/da/tool-integration.0f569710b5c17c10.webp)

Et agentisk system er afhængigt af et interaktionsmønster i løkker:

- **Indledende kald:** Brugerens mål (dvs. brugerens prompt) præsenteres for LLM'en.
- **Værktøjskald:** Hvis modellen identificerer manglende information eller tvetydige instruktioner, vælger den et værktøj eller en metode til informationssøgning – f.eks. en forespørgsel til en vektordatabase (f.eks. Azure AI Search Hybrid search på private data) eller et struktureret SQL-kald – for at indsamle mere kontekst.
- **Vurdering og forbedring:** Efter at have gennemgået de returnerede data beslutter modellen, om oplysningerne er tilstrækkelige. Hvis ikke, forbedrer den forespørgslen, prøver et andet værktøj eller justerer sin fremgangsmåde.
- **Gentag, indtil målet er nået:** Denne cyklus fortsætter, indtil modellen vurderer, at den har tilstrækkelig klarhed og dokumentation til at levere et velbegrundet endeligt svar.
- **Hukommelse og tilstand:** Da systemet bevarer tilstand og hukommelse på tværs af trin, kan det huske tidligere forsøg og deres resultater, undgå gentagne løkker og træffe mere velinformerede beslutninger undervejs.

Med tiden skaber dette en fornemmelse af voksende forståelse, der gør modellen i stand til at håndtere komplekse opgaver i flere trin uden behov for konstant menneskelig indgriben eller justering af prompten.

## Håndtering af fejltilstande og selvkorrektion

Agentic RAG's autonomi omfatter også robuste selvkorrektionsmekanismer. Når systemet støder på blindgyder – f.eks. ved at hente irrelevante dokumenter eller møde fejlformede forespørgsler – kan det:

- **Gentage og sende en ny forespørgsel:** I stedet for at returnere svar af ringe værdi forsøger modellen nye søgestrategier, omskriver databaseforespørgsler eller undersøger alternative datasæt.
- **Bruge diagnosticeringsværktøjer:** Systemet kan anvende yderligere funktioner, der er designet til at hjælpe med at fejlfinde dets ræsonneringstrin eller bekræfte, at de hentede data er korrekte. Værktøjer som Azure AI Tracing bliver vigtige for at sikre robust observerbarhed og overvågning.
- **Inddrage menneskelig overvågning som reserve:** I situationer med høj risiko eller gentagne fejl kan modellen markere usikkerhed og bede om vejledning fra et menneske. Når mennesket giver korrigerende feedback, kan modellen bruge denne læring fremover.

Denne iterative og dynamiske tilgang gør det muligt for modellen løbende at blive bedre, så den ikke blot er et system, der kun prøver én gang, men et system, der lærer af sine fejl under den aktuelle session.

![Selvkorrektionsmekanisme](../../../translated_images/da/self-correction.da87f3783b7f174b.webp)

## Grænser for autonomi

Trods sin autonomi inden for en opgave kan Agentic RAG ikke sidestilles med kunstig generel intelligens. Dets agentiske funktioner er begrænset til de værktøjer, datakilder og politikker, som menneskelige udviklere stiller til rådighed. Det kan ikke opfinde sine egne værktøjer eller overskride de fastsatte domænegrænser. Til gengæld er det særligt godt til dynamisk at orkestrere de ressourcer, der er til rådighed.
Vigtige forskelle i forhold til mere avancerede AI-former omfatter:

1. **Domænespecifik autonomi:** Agentic RAG-systemer fokuserer på at opfylde brugerdefinerede mål inden for et kendt domæne og anvender strategier som omskrivning af forespørgsler eller valg af værktøjer for at forbedre resultaterne.
2. **Afhængighed af infrastruktur:** Systemets funktioner afhænger af de værktøjer og data, som udviklerne har integreret. Det kan ikke overskride disse grænser uden menneskelig indgriben.
3. **Overholdelse af sikkerhedsforanstaltninger:** Etiske retningslinjer, regler for overholdelse af krav og virksomhedspolitikker er fortsat meget vigtige. Agentens frihed er altid begrænset af sikkerhedsforanstaltninger og overvågningsmekanismer (forhåbentlig?)

## Praktiske anvendelser og værdi

Agentic RAG er særligt nyttig i situationer, der kræver gentagen forbedring og præcision:

1. **Miljøer, hvor korrekthed har højeste prioritet:** Ved overholdelseskontroller, regulatoriske analyser eller juridisk research kan den agentiske model gentagne gange verificere fakta, konsultere flere kilder og omskrive forespørgsler, indtil den giver et grundigt efterprøvet svar.
2. **Komplekse databaseinteraktioner:** Når der arbejdes med strukturerede data, hvor forespørgsler ofte kan mislykkes eller skal justeres, kan systemet selv forbedre sine forespørgsler ved hjælp af Azure SQL eller Microsoft Fabric OneLake og sikre, at den endelige informationssøgning stemmer overens med brugerens hensigt.
3. **Længerevarende arbejdsgange:** Længerevarende sessioner kan udvikle sig, efterhånden som nye oplysninger kommer frem. Agentic RAG kan løbende indarbejde nye data og ændre strategier, efterhånden som systemet lærer mere om problemområdet.

## Governance, gennemsigtighed og tillid

Efterhånden som disse systemer bliver mere autonome i deres ræsonnering, er governance og gennemsigtighed afgørende:

- **Forklarlig ræsonnering:** Modellen kan levere et revisionsspor over de forespørgsler, den har sendt, de kilder, den har konsulteret, og de ræsonneringstrin, den har fulgt for at nå frem til sin konklusion. Værktøjer som Azure AI Content Safety og Azure AI Tracing / GenAIOps kan bidrage til at bevare gennemsigtigheden og mindske risici.
- **Kontrol med bias og afbalanceret informationssøgning:** Udviklere kan justere strategierne for informationssøgning, så der tages højde for afbalancerede og repræsentative datakilder, og regelmæssigt kontrollere output for at opdage bias eller skæve mønstre ved hjælp af brugerdefinerede modeller til avancerede datavidenskabelige organisationer, der bruger Azure Machine Learning.
- **Menneskelig overvågning og overholdelse af krav:** Ved følsomme opgaver er menneskelig gennemgang fortsat afgørende. Agentic RAG erstatter ikke menneskelig dømmekraft ved beslutninger med store konsekvenser – det supplerer den ved at levere mere grundigt efterprøvede muligheder.

Det er vigtigt at have værktøjer, der giver en tydelig oversigt over handlinger. Uden dem kan det være meget vanskeligt at fejlfinde en proces med flere trin. Se følgende eksempel på en agentkørsel fra Literal AI (virksomheden bag Chainlit) :

![AgentRunExample](../../../translated_images/da/AgentRunExample.471a94bc40cbdc0c.webp)

## Konklusion

Agentic RAG er en naturlig videreudvikling af den måde, AI-systemer håndterer komplekse, datatunge opgaver på. Ved at anvende et interaktionsmønster i løkker, vælge værktøjer selvstændigt og forbedre forespørgsler, indtil resultatet er af høj kvalitet, bevæger systemet sig væk fra statisk promptfølgning og bliver en mere tilpasningsdygtig beslutningstager, der tager højde for konteksten. Selvom funktionerne stadig er begrænset af menneskedefineret infrastruktur og etiske retningslinjer, muliggør disse agentiske egenskaber rigere, mere dynamiske og i sidste ende mere nyttige AI-interaktioner for både virksomheder og slutbrugere.

### Har du flere spørgsmål om Agentic RAG?

Bliv medlem af [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at møde andre, der lærer om emnet, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementér Retrieval Augmented Generation (RAG) med Azure OpenAI Service: Lær, hvordan du bruger dine egne data med Azure OpenAI Service. Dette Microsoft Learn-modul indeholder en omfattende vejledning i implementering af RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluering og observerbarhed i Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Hvad er Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: En komplet vejledning i agentbaseret Retrieval Augmented Generation – nyheder fra generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentisk RAG: Giv din RAG turbo med omformulering af forespørgsler og selvforespørgsel! Hugging Face-opskriftsbog om open source-AI</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Tilføjelse af agentiske lag til RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Fremtidens vidensassistenter: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Sådan bygger du agentiske RAG-systemer</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Brug af Microsoft Foundry Agent Service til at skalere dine AI-agenter</a>

### Akademiske artikler

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterativ forfinelse med selvfeedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Sprogagenter med verbal forstærkningslæring</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Store sprogmodeller kan selvkorrigere med værktøjsinteraktiv kritik</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentisk retrieval-augmented generation: En oversigt over agentisk RAG</a>

## Røgtest af denne agent (Valgfrit)

Når du har lært at udrulle agenter i [Lektion 16](../16-deploying-scalable-agents/README.md), kan du røgteste denne lektions `TravelRAGAgent` — og kontrollere, at svarene forbliver forankret i vidensbasen — med [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for at få at vide, hvordan du kører den.

## Forrige lektion

[Designmønster for værktøjsbrug](../04-tool-use/README.md)

## Næste lektion

[Opbygning af troværdige AI-agenter](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->