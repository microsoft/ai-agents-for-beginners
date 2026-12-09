[![Agentic RAG](../../../translated_images/da/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

# Agentic RAG

Denne lektion giver et omfattende overblik over Agentic Retrieval-Augmented Generation (Agentic RAG), et fremvoksende AI-paradigme, hvor store sprogmodeller (LLM'er) selvstændigt planlægger deres næste trin, mens de henter information fra eksterne kilder. I modsætning til statiske mønstre med først hentning og derefter læsning indebærer Agentic RAG iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output. Systemet evaluerer resultater, forfiner forespørgsler, kalder yderligere værktøjer efter behov og fortsætter denne cyklus, indtil en tilfredsstillende løsning er opnået.

## Introduktion

Til [Python-notesbogen](./code_samples/05-python-agent-framework.ipynb) skal du gennemføre [opsætningen af Foundry-notesbogen](../00-course-setup/README.md#verify-your-setup). Dens vidensbase er i hukommelsen: Der kræves ingen Azure AI Search-tjeneste, intet indeks eller nogen nøgle.

Denne lektion dækker

- **Forstå Agentic RAG:**  Lær om det fremvoksende AI-paradigme, hvor store sprogmodeller (LLM'er) selvstændigt planlægger deres næste trin, mens de henter information fra eksterne datakilder.
- **Forstå den iterative producent-kontrollør-tilgang:** Forstå løkken med iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output, der er designet til at forbedre korrektheden og håndtere fejlformede forespørgsler.
- **Udforsk praktiske anvendelser:** Identificer scenarier, hvor Agentic RAG udmærker sig, f.eks. miljøer, hvor korrekthed prioriteres, komplekse databaseinteraktioner og udvidede arbejdsgange.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du/forstår du:

- **Forståelse af Agentic RAG:** Lær om det fremvoksende AI-paradigme, hvor store sprogmodeller (LLM'er) selvstændigt planlægger deres næste trin, mens de henter information fra eksterne datakilder.
- **Iterativ producent-kontrollør-tilgang:** Forstå konceptet med en løkke af iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output, der er designet til at forbedre korrektheden og håndtere fejlformede forespørgsler.
- **At eje ræsonneringsprocessen:** Forstå systemets evne til at eje sin ræsonneringsproces og træffe beslutninger om, hvordan problemer skal gribes an, uden at være afhængigt af foruddefinerede veje.
- **Arbejdsgang:** Forstå, hvordan en agentisk model selvstændigt beslutter at hente rapporter om markedstendenser, identificere konkurrentdata, sammenholde interne salgsmålinger, sammenfatte resultater og evaluere strategien.
- **Iterative løkker, værktøjsintegration og hukommelse:** Lær om systemets afhængighed af et interaktionsmønster i løkker, der bevarer tilstand og hukommelse på tværs af trin for at undgå gentagne løkker og træffe velinformerede beslutninger.
- **Håndtering af fejltilstande og selvkorrektion:** Udforsk systemets robuste selvkorrektionsmekanismer, herunder iteration og nye forespørgsler, brug af diagnosticeringsværktøjer og brug af menneskeligt tilsyn som reserve.
- **Grænser for agentisk handlefrihed:** Forstå begrænsningerne ved Agentic RAG med fokus på domænespecifik autonomi, afhængighed af infrastruktur og overholdelse af sikkerhedsbegrænsninger.
- **Praktiske anvendelsesområder og værdi:** Identificer scenarier, hvor Agentic RAG udmærker sig, f.eks. miljøer, hvor korrekthed prioriteres, komplekse databaseinteraktioner og udvidede arbejdsgange.
- **Styring, gennemsigtighed og tillid:** Lær om betydningen af styring og gennemsigtighed, herunder forklarlig ræsonnering, bias-kontrol og menneskeligt tilsyn.

## Hvad er Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) er et fremvoksende AI-paradigme, hvor store sprogmodeller (LLM'er) selvstændigt planlægger deres næste trin, mens de henter information fra eksterne kilder. I modsætning til statiske mønstre med først hentning og derefter læsning indebærer Agentic RAG iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output. Systemet evaluerer resultater, forfiner forespørgsler, kalder yderligere værktøjer efter behov og fortsætter denne cyklus, indtil en tilfredsstillende løsning er opnået. Denne iterative „producent-kontrollør“-tilgang forbedrer korrektheden, håndterer fejlformede forespørgsler og sikrer resultater af høj kvalitet.

Systemet ejer aktivt sin ræsonneringsproces, omskriver mislykkede forespørgsler, vælger forskellige hentningsmetoder og integrerer flere værktøjer – såsom vektorsøgning i Azure AI Search, SQL-databaser eller brugerdefinerede API'er – inden det færdiggør sit svar. Det særlige kendetegn ved et agentisk system er dets evne til at eje sin ræsonneringsproces. Traditionelle RAG-implementeringer følger foruddefinerede veje, men et agentisk system fastlægger selvstændigt rækkefølgen af trin ud fra kvaliteten af den information, det finder.

## Definition af Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) er et fremvoksende paradigme inden for AI-udvikling, hvor LLM'er ikke kun henter information fra eksterne datakilder, men også selvstændigt planlægger deres næste trin. I modsætning til statiske mønstre med først hentning og derefter læsning eller omhyggeligt scriptede promptsekvenser indebærer Agentic RAG en løkke af iterative kald til LLM'en, afbrudt af værktøjs- eller funktionskald og strukturerede output. Ved hver omgang evaluerer systemet de resultater, det har fået, beslutter, om det skal forfine sine forespørgsler, kalder yderligere værktøjer efter behov og fortsætter denne cyklus, indtil det opnår en tilfredsstillende løsning.

Denne iterative „producent-kontrollør“-arbejdsgang er designet til at forbedre korrektheden, håndtere fejlformede forespørgsler til strukturerede databaser (f.eks. NL2SQL) og sikre afbalancerede resultater af høj kvalitet. I stedet for udelukkende at være afhængigt af omhyggeligt udformede promptkæder ejer systemet aktivt sin ræsonneringsproces. Det kan omskrive forespørgsler, der mislykkes, vælge forskellige hentningsmetoder og integrere flere værktøjer – såsom vektorsøgning i Azure AI Search, SQL-databaser eller brugerdefinerede API'er – inden det færdiggør sit svar. Dermed fjernes behovet for alt for komplekse orkestreringsrammer. I stedet kan en forholdsvis simpel løkke med „LLM-kald → værktøjsbrug → LLM-kald → …“ give avancerede og velunderbyggede output.

![Agentic RAG's grundlæggende løkke](../../../translated_images/da/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## At eje ræsonneringsprocessen

Det særlige kendetegn, der gør et system „agentisk“, er dets evne til at eje sin ræsonneringsproces. Traditionelle RAG-implementeringer er ofte afhængige af, at mennesker på forhånd definerer en vej for modellen: en tankekæde, der beskriver, hvad der skal hentes, og hvornår.
Men når et system virkelig er agentisk, beslutter det selv, hvordan problemet skal gribes an. Det udfører ikke blot et script; det fastlægger selvstændigt rækkefølgen af trin ud fra kvaliteten af den information, det finder.
Hvis systemet f.eks. bliver bedt om at udarbejde en produktlanceringsstrategi, er det ikke udelukkende afhængigt af en prompt, der beskriver hele arbejdsgangen for research og beslutningstagning. I stedet beslutter den agentiske model selv at:

1. Hente aktuelle rapporter om markedstendenser ved hjælp af Bing Web Grounding
2. Identificere relevante konkurrentdata ved hjælp af Azure AI Search.
3.	Sammenholde historiske interne salgsmålinger ved hjælp af Azure SQL Database.
4. Sammenfatte resultaterne til en sammenhængende strategi, der orkestreres via Azure OpenAI Service.
5.	Evaluere strategien for mangler eller uoverensstemmelser og om nødvendigt indlede endnu en runde med informationssøgning.
Alle disse trin – at forfine forespørgsler, vælge kilder og fortsætte iterationen, indtil svaret er „tilfredsstillende“ – besluttes af modellen og er ikke foruddefineret af et menneske.

## Iterative løkker, værktøjsintegration og hukommelse

![Arkitektur for værktøjsintegration](../../../translated_images/da/tool-integration.0f569710b5c17c10.webp)

Et agentisk system er afhængigt af et interaktionsmønster i løkker:

- **Indledende kald:** Brugerens mål (dvs. brugerens prompt) præsenteres for LLM'en.
- **Værktøjsaktivering:** Hvis modellen identificerer manglende information eller tvetydige instruktioner, vælger den et værktøj eller en hentningsmetode – f.eks. en forespørgsel til en vektordatabase (f.eks. Azure AI Search Hybrid-søgning i private data) eller et struktureret SQL-kald – for at indsamle mere kontekst.
- **Vurdering og forfining:** Efter at have gennemgået de returnerede data beslutter modellen, om informationen er tilstrækkelig. Hvis ikke, forfiner den forespørgslen, prøver et andet værktøj eller tilpasser sin tilgang.
- **Gentag, indtil tilfreds:** Denne cyklus fortsætter, indtil modellen vurderer, at den har tilstrækkelig klarhed og dokumentation til at levere et velbegrundet endeligt svar.
- **Hukommelse og tilstand:** Da systemet bevarer tilstand og hukommelse på tværs af trin, kan det genkalde tidligere forsøg og deres resultater, undgå gentagne løkker og træffe mere velinformerede beslutninger undervejs.

Med tiden skaber dette en følelse af gradvist voksende forståelse, som gør modellen i stand til at håndtere komplekse opgaver med flere trin, uden at et menneske hele tiden skal gribe ind eller ændre prompten.

## Håndtering af fejltilstande og selvkorrektion

Agentic RAG's autonomi omfatter også robuste selvkorrektionsmekanismer. Når systemet støder på blindgyder – f.eks. ved at hente irrelevante dokumenter eller møde fejlformede forespørgsler – kan det:

- **Iterere og foretage en ny forespørgsel:** I stedet for at give svar af lav værdi forsøger modellen nye søgestrategier, omskriver databaseforespørgsler eller undersøger alternative datasæt.
- **Bruge diagnosticeringsværktøjer:** Systemet kan aktivere yderligere funktioner, der er udviklet til at hjælpe det med at fejlfinde sine ræsonneringstrin eller bekræfte korrektheden af hentede data. Værktøjer som Azure AI Tracing bliver vigtige for at muliggøre robust observerbarhed og overvågning.
- **Gøre brug af menneskeligt tilsyn som reserve:** I situationer med store konsekvenser eller gentagne fejl kan modellen markere usikkerhed og anmode om menneskelig vejledning. Når mennesket har givet korrigerende feedback, kan modellen indarbejde den læring fremover.

Denne iterative og dynamiske tilgang gør det muligt for modellen løbende at forbedre sig og sikrer, at den ikke blot er et system, der kun gør ét forsøg, men et system, der lærer af sine fejltrin i løbet af en session.

![Selvkorrektionsmekanisme](../../../translated_images/da/self-correction.da87f3783b7f174b.webp)

## Grænser for agentisk handlefrihed

Trods sin autonomi inden for en opgave er Agentic RAG ikke det samme som kunstig generel intelligens. Dets „agentiske“ egenskaber er begrænset til de værktøjer, datakilder og politikker, som menneskelige udviklere stiller til rådighed. Det kan ikke opfinde sine egne værktøjer eller overskride de domænegrænser, der er fastlagt. I stedet er det særligt godt til dynamisk at orkestrere de ressourcer, der er til rådighed.
De vigtigste forskelle fra mere avancerede AI-former omfatter:

1. **Domænespecifik autonomi:** Agentic RAG-systemer fokuserer på at nå brugerdefinerede mål inden for et kendt domæne og anvender strategier som omskrivning af forespørgsler eller valg af værktøjer for at forbedre resultaterne.
2. **Afhængighed af infrastruktur:** Systemets funktioner afhænger af de værktøjer og data, som udviklerne har integreret. Det kan ikke overskride disse grænser uden menneskelig indgriben.
3. **Overholdelse af sikkerhedsbegrænsninger:** Etiske retningslinjer, regler for overholdelse og forretningspolitikker er fortsat meget vigtige. Agentens frihed er altid begrænset af sikkerhedsforanstaltninger og tilsynsmekanismer (forhåbentlig?)

## Praktiske anvendelsesområder og værdi

Agentic RAG udmærker sig i scenarier, der kræver iterativ forfining og præcision:

1. **Miljøer, hvor korrekthed prioriteres:** I forbindelse med overensstemmelseskontroller, regulatoriske analyser eller juridisk research kan den agentiske model gentagne gange verificere fakta, konsultere flere kilder og omskrive forespørgsler, indtil den giver et grundigt efterprøvet svar.
2. **Komplekse databaseinteraktioner:** Når systemet arbejder med strukturerede data, hvor forespørgsler ofte kan mislykkes eller skal justeres, kan det selv forfine sine forespørgsler ved hjælp af Azure SQL eller Microsoft Fabric OneLake og dermed sikre, at den endelige informationshentning stemmer overens med brugerens hensigt.
3. **Udvidede arbejdsgange:** Arbejdsgange, der strækker sig over længere tid, kan udvikle sig, efterhånden som der kommer nye oplysninger frem. Agentic RAG kan løbende indarbejde nye data og ændre strategier, efterhånden som det lærer mere om problemområdet.

## Styring, gennemsigtighed og tillid

Efterhånden som disse systemer bliver mere autonome i deres ræsonnering, er styring og gennemsigtighed afgørende:

- **Forklarlig ræsonnering:** Modellen kan levere et revisionsspor over de forespørgsler, den har foretaget, de kilder, den har konsulteret, og de ræsonneringstrin, den har taget for at nå frem til sin konklusion. Værktøjer som Azure AI Content Safety og Azure AI Tracing / GenAIOps kan hjælpe med at bevare gennemsigtigheden og mindske risici.
- **Bias-kontrol og afbalanceret informationshentning:** Udviklere kan justere hentningsstrategierne for at sikre, at der tages højde for afbalancerede og repræsentative datakilder, og regelmæssigt gennemgå output for at opdage bias eller skæve mønstre ved hjælp af brugerdefinerede modeller til avanceret datavidenskab i organisationer, der bruger Azure Machine Learning.
- **Menneskeligt tilsyn og overholdelse:** Ved følsomme opgaver er menneskelig gennemgang fortsat afgørende. Agentic RAG erstatter ikke menneskelig dømmekraft ved beslutninger med store konsekvenser – det styrker den ved at levere muligheder, der er grundigere efterprøvet.

Det er vigtigt at have værktøjer, der giver en tydelig oversigt over handlinger. Uden dem kan fejlfinding af en proces med flere trin være meget vanskelig. Se følgende eksempel på en agentkørsel fra Literal AI (virksomheden bag Chainlit):

![Eksempel på en agentkørsel](../../../translated_images/da/AgentRunExample.471a94bc40cbdc0c.webp)

## Konklusion

Agentic RAG er et naturligt næste skridt i udviklingen af, hvordan AI-systemer håndterer komplekse, datakrævende opgaver. Ved at anvende et interaktionsmønster i løkker, vælge værktøjer selvstændigt og forfine forespørgsler, indtil der opnås et resultat af høj kvalitet, bevæger systemet sig væk fra statisk promptfølgning og bliver en mere tilpasningsdygtig og kontekstbevidst beslutningstager. Selvom disse agentiske funktioner stadig er begrænset af infrastrukturer og etiske retningslinjer fastlagt af mennesker, muliggør de rigere, mere dynamiske og i sidste ende mere nyttige AI-interaktioner for både virksomheder og slutbrugere.

### Har du flere spørgsmål om Agentic RAG?

Bliv en del af [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), hvor du kan møde andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementér Retrieval Augmented Generation (RAG) med Azure OpenAI Service: Lær, hvordan du bruger dine egne data med Azure OpenAI Service. Dette Microsoft Learn-modul indeholder en omfattende vejledning i implementering af RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluering og observerbarhed i Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Hvad er Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: En komplet guide til agentbaseret Retrieval Augmented Generation – Nyheder fra generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentisk RAG: Giv din RAG et turbo-boost med omformulering af forespørgsler og selvforespørgsel! Hugging Face Open-Source AI Cookbook</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Tilføjelse af agentiske lag til RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Vidensassistenternes fremtid: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Sådan bygger du agentiske RAG-systemer</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Brug af Microsoft Foundry Agent Service til at skalere dine AI-agenter</a>

### Akademiske artikler

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterativ forfinelse med selvfeedback</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Sprogagenter med verbal forstærkningslæring</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Store sprogmodeller kan selvkorrigere med værktøjsinteraktiv kritik</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentisk retrieval-augmented generation: En oversigt over agentisk RAG</a>

## Røgs-test af denne agent (valgfrit)

Når du har lært at implementere agenter i [lektion 16](../16-deploying-scalable-agents/README.md), kan du røgs-teste denne lektions `TravelRAGAgent` — ved at kontrollere, at dens svar stadig er forankret i vidensbasen — med [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for at finde ud af, hvordan du kører den.

## Forrige lektion

[Designmønster for værktøjsbrug](../04-tool-use/README.md)

## Næste lektion

[Opbygning af pålidelige AI-agenter](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->