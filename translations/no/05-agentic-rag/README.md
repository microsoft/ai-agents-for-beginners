[![Agentic RAG](../../../translated_images/no/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klikk på bildet ovenfor for å se videoen av denne leksjonen)_

# Agentic RAG

Denne leksjonen gir en omfattende oversikt over Agentic Retrieval-Augmented Generation (Agentic RAG), et fremvoksende AI-paradigme der store språkmodeller (LLM-er) planlegger de neste stegene sine autonomt samtidig som de henter informasjon fra eksterne kilder. I motsetning til statiske mønstre med først henting og deretter lesing innebærer Agentic RAG iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata. Systemet evaluerer resultatene, forbedrer spørsmålene, tar i bruk flere verktøy ved behov og fortsetter denne syklusen til en tilfredsstillende løsning er oppnådd.

## Introduksjon

For [Python-notatboken](./code_samples/05-python-agent-framework.ipynb) fullfører du [oppsettet av Foundry-notatboken](../00-course-setup/README.md#verify-your-setup). Kunnskapsbasen ligger i minnet: ingen Azure AI Search-tjeneste, indeks eller nøkkel er nødvendig.

Denne leksjonen dekker

- **Forstå Agentic RAG:**  Lær om det fremvoksende AI-paradigmet der store språkmodeller (LLM-er) planlegger de neste stegene sine autonomt samtidig som de henter informasjon fra eksterne datakilder.
- **Forstå den iterative maker-checker-stilen:** Forstå løkken med iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata, som er utformet for å forbedre korrektheten og håndtere feilformulerte spørsmål.
- **Utforske praktiske bruksområder:** Identifiser scenarioer der Agentic RAG utmerker seg, for eksempel miljøer der korrekthet kommer først, komplekse databaseinteraksjoner og utvidede arbeidsflyter.

## Læringsmål

Etter at du har fullført denne leksjonen, vil du vite hvordan/forstå:

- **Forstå Agentic RAG:** Lær om det fremvoksende AI-paradigmet der store språkmodeller (LLM-er) planlegger de neste stegene sine autonomt samtidig som de henter informasjon fra eksterne datakilder.
- **Iterativ maker-checker-stil:** Forstå konseptet med en løkke av iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata, som er utformet for å forbedre korrektheten og håndtere feilformulerte spørsmål.
- **Ta eierskap over resonneringsprosessen:** Forstå systemets evne til å ta eierskap over resonneringsprosessen og ta beslutninger om hvordan problemer skal angripes uten å være avhengig av forhåndsdefinerte løp.
- **Arbeidsflyt:** Forstå hvordan en agentisk modell selvstendig bestemmer seg for å hente rapporter om markedstrender, identifisere konkurrentdata, korrelere interne salgstall, sammenfatte funn og evaluere strategien.
- **Iterative løkker, verktøyintegrering og minne:** Lær om systemets avhengighet av et interaksjonsmønster i løkkeform, der tilstand og minne opprettholdes på tvers av trinn for å unngå gjentakende løkker og ta informerte beslutninger.
- **Håndtere feilmoduser og selvkorrigering:** Utforsk systemets robuste selvkorrigeringsmekanismer, inkludert iterering og nye søk, bruk av diagnostiske verktøy og å overlate kontrollen til mennesker ved behov.
- **Grenser for autonomi:** Forstå begrensningene ved Agentic RAG, med fokus på domenespesifikk autonomi, avhengighet av infrastruktur og overholdelse av sikkerhetsregler.
- **Praktiske bruksområder og nytte:** Identifiser scenarioer der Agentic RAG utmerker seg, for eksempel miljøer der korrekthet kommer først, komplekse databaseinteraksjoner og utvidede arbeidsflyter.
- **Styring, åpenhet og tillit:** Lær om betydningen av styring og åpenhet, inkludert forklarbar resonnering, kontroll av skjevheter og menneskelig tilsyn.

## Hva er Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) er et fremvoksende AI-paradigme der store språkmodeller (LLM-er) planlegger de neste stegene sine autonomt samtidig som de henter informasjon fra eksterne kilder. I motsetning til statiske mønstre med først henting og deretter lesing innebærer Agentic RAG iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata. Systemet evaluerer resultatene, forbedrer spørsmålene, tar i bruk flere verktøy ved behov og fortsetter denne syklusen til en tilfredsstillende løsning er oppnådd. Denne iterative «maker-checker»-stilen forbedrer korrektheten, håndterer feilformulerte spørsmål og sikrer resultater av høy kvalitet.

Systemet tar aktivt eierskap over resonneringsprosessen sin, skriver om spørsmål som ikke fungerer, velger andre metoder for informasjonsinnhenting og integrerer flere verktøy – for eksempel vektorsøk i Azure AI Search, SQL-databaser eller egendefinerte API-er – før det ferdigstiller svaret. Den særpregede egenskapen ved et agentisk system er evnen til å ta eierskap over resonneringsprosessen sin. Tradisjonelle RAG-implementeringer er avhengige av forhåndsdefinerte løp, men et agentisk system bestemmer autonomt rekkefølgen på trinnene basert på kvaliteten på informasjonen det finner.

## Definere Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) er et fremvoksende paradigme innen AI-utvikling der LLM-er ikke bare henter informasjon fra eksterne datakilder, men også planlegger de neste stegene sine autonomt. I motsetning til statiske mønstre med først henting og deretter lesing eller nøye skriptede ledetekstsekvenser innebærer Agentic RAG en løkke med iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata. I hver runde evaluerer systemet resultatene det har fått, avgjør om spørsmålene bør forbedres, tar i bruk flere verktøy ved behov og fortsetter denne syklusen til det oppnår en tilfredsstillende løsning.

Denne iterative «maker-checker»-arbeidsmåten er utformet for å forbedre korrektheten, håndtere feilformulerte spørsmål til strukturerte databaser (f.eks. NL2SQL) og sikre balanserte resultater av høy kvalitet. I stedet for å basere seg utelukkende på nøye utformede ledetekstkjeder tar systemet aktivt eierskap over resonneringsprosessen sin. Det kan skrive om spørsmål som ikke fungerer, velge andre metoder for informasjonsinnhenting og integrere flere verktøy – for eksempel vektorsøk i Azure AI Search, SQL-databaser eller egendefinerte API-er – før det ferdigstiller svaret. Dermed blir det ikke behov for altfor komplekse orkestreringsrammeverk. I stedet kan en relativt enkel løkke med «LLM-kall → verktøybruk → LLM-kall → …» gi sofistikerte og godt forankrede utdata.

![Kjerneløkken i Agentic RAG](../../../translated_images/no/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Ta eierskap over resonneringsprosessen

Den særpregede egenskapen som gjør et system «agentisk», er evnen til å ta eierskap over resonneringsprosessen sin. Tradisjonelle RAG-implementeringer er ofte avhengige av at mennesker definerer et løp for modellen på forhånd: en tankerekke som beskriver hva som skal hentes, og når.
Men når et system er virkelig agentisk, avgjør det selv hvordan problemet skal angripes. Det utfører ikke bare et skript; det bestemmer autonomt rekkefølgen på trinnene basert på kvaliteten på informasjonen det finner.
Hvis systemet for eksempel blir bedt om å lage en strategi for produktlansering, baserer det seg ikke bare på en ledetekst som beskriver hele arbeidsflyten for research og beslutningstaking. I stedet bestemmer den agentiske modellen selv at den skal:

1. Hente aktuelle rapporter om markedstrender ved hjelp av Bing Web Grounding
2. Identifisere relevante konkurrentdata ved hjelp av Azure AI Search.
3.	Korrelere historiske interne salgstall ved hjelp av Azure SQL Database.
4. Sammenfatte funnene til en helhetlig strategi orkestrert via Azure OpenAI Service.
5.	Evaluere strategien for mangler eller inkonsekvenser og starte en ny runde med informasjonsinnhenting ved behov.
Alle disse stegene – å forbedre spørsmål, velge kilder og iterere til modellen er «fornøyd» med svaret – bestemmes av modellen, og er ikke forhåndsprogrammert av et menneske.

## Iterative løkker, verktøyintegrering og minne

![Arkitektur for verktøyintegrering](../../../translated_images/no/tool-integration.0f569710b5c17c10.webp)

Et agentisk system bygger på et interaksjonsmønster i løkkeform:

- **Første kall:** Brukerens mål (dvs. brukerens ledetekst) presenteres for LLM-en.
- **Verktøykall:** Hvis modellen oppdager manglende informasjon eller tvetydige instruksjoner, velger den et verktøy eller en metode for informasjonsinnhenting – for eksempel et søk i en vektordatabase (f.eks. Azure AI Search Hybrid search over private data) eller et strukturert SQL-kall – for å hente inn mer kontekst.
- **Vurdering og forbedring:** Etter å ha gjennomgått de returnerte dataene avgjør modellen om informasjonen er tilstrekkelig. Hvis ikke, forbedrer den spørsmålet, prøver et annet verktøy eller justerer fremgangsmåten.
- **Gjenta til resultatet er tilfredsstillende:** Denne syklusen fortsetter til modellen fastslår at den har nok klarhet og dokumentasjon til å levere et endelig, velbegrunnet svar.
- **Minne og tilstand:** Fordi systemet opprettholder tilstand og minne på tvers av trinn, kan det huske tidligere forsøk og resultatene av dem. Dermed unngår det gjentakende løkker og kan ta mer informerte beslutninger etter hvert som det arbeider videre.

Over tid skaper dette en opplevelse av stadig dypere forståelse, slik at modellen kan håndtere komplekse oppgaver med flere trinn uten at et menneske stadig må gripe inn eller omforme ledeteksten.

## Håndtere feilmoduser og selvkorrigering

Agentic RAGs autonomi omfatter også robuste selvkorrigeringsmekanismer. Når systemet havner i en blindvei – for eksempel ved å hente irrelevante dokumenter eller støte på feilformulerte spørsmål – kan det:

- **Iterere og søke på nytt:** I stedet for å returnere svar med liten verdi prøver modellen nye søkestrategier, skriver om databasespørringer eller undersøker alternative datasett.
- **Bruke diagnostiske verktøy:** Systemet kan kalle flere funksjoner som er laget for å hjelpe det med å feilsøke resonneringstrinnene eller bekrefte at de hentede dataene er korrekte. Verktøy som Azure AI Tracing blir viktige for å muliggjøre robust observerbarhet og overvåking.
- **Overlate kontrollen til mennesker:** I situasjoner med høy risiko eller gjentatte feil kan modellen varsle om usikkerhet og be om veiledning fra et menneske. Når mennesket gir korrigerende tilbakemelding, kan modellen ta lærdom av den og bruke den videre.

Denne iterative og dynamiske tilnærmingen gjør at modellen kan forbedres kontinuerlig, slik at den ikke bare er et system som gir ett enkelt svar, men et system som lærer av feilene sine i løpet av en gitt økt.

![Selvkorrigeringsmekanisme](../../../translated_images/no/self-correction.da87f3783b7f174b.webp)

## Grenser for autonomi

Selv om Agentic RAG er autonom innenfor en oppgave, er det ikke det samme som kunstig generell intelligens. De «agentiske» evnene er begrenset til verktøyene, datakildene og retningslinjene som menneskelige utviklere har gitt systemet. Det kan ikke finne opp egne verktøy eller gå utenfor domenets fastsatte grenser. I stedet er det særlig godt til å orkestrere de tilgjengelige ressursene på en dynamisk måte.
Viktige forskjeller fra mer avanserte AI-former er blant annet:

1. **Domenespesifikk autonomi:** Agentic RAG-systemer fokuserer på å oppnå brukertdefinerte mål innenfor et kjent domene, og bruker strategier som omskriving av spørsmål eller valg av verktøy for å forbedre resultatene.
2. **Avhengighet av infrastruktur:** Systemets evner avhenger av verktøyene og dataene utviklerne har integrert. Det kan ikke overskride disse grensene uten menneskelig inngripen.
3. **Overholdelse av sikkerhetsregler:** Etiske retningslinjer, samsvarsregler og forretningsprinsipper er fortsatt svært viktige. Agentens frihet begrenses alltid av sikkerhetstiltak og mekanismer for tilsyn (forhåpentligvis?)

## Praktiske bruksområder og nytte

Agentic RAG utmerker seg i scenarioer som krever iterativ forbedring og presisjon:

1. **Miljøer der korrekthet kommer først:** I samsvarskontroller, regulatoriske analyser eller juridisk research kan den agentiske modellen gjentatte ganger verifisere fakta, konsultere flere kilder og skrive om spørsmål til den produserer et grundig kvalitetssikret svar.
2. **Komplekse databaseinteraksjoner:** Når systemet arbeider med strukturerte data der spørringer ofte kan mislykkes eller må justeres, kan det forbedre spørringene autonomt ved hjelp av Azure SQL eller Microsoft Fabric OneLake og sikre at den endelige informasjonsinnhentingen samsvarer med brukerens hensikt.
3. **Utvidede arbeidsflyter:** Økter som varer lenge, kan utvikle seg etter hvert som ny informasjon dukker opp. Agentic RAG kan kontinuerlig innlemme nye data og endre strategier etter hvert som det lærer mer om problemområdet.

## Styring, åpenhet og tillit

Etter hvert som disse systemene blir mer autonome i resonneringen, blir styring og åpenhet avgjørende:

- **Forklarbar resonnering:** Modellen kan gi et revisjonsspor over spørsmålene den stilte, kildene den konsulterte og resonneringstrinnene den brukte for å komme fram til konklusjonen. Verktøy som Azure AI Content Safety og Azure AI Tracing / GenAIOps kan bidra til å opprettholde åpenhet og redusere risiko.
- **Kontroll av skjevheter og balansert informasjonsinnhenting:** Utviklere kan finjustere strategier for informasjonsinnhenting for å sikre at balanserte og representative datakilder vurderes, og regelmessig kontrollere utdata for å oppdage skjevheter eller mønstre som heller i én retning ved hjelp av egendefinerte modeller for avanserte datavitenskapsorganisasjoner som bruker Azure Machine Learning.
- **Menneskelig tilsyn og samsvar:** Menneskelig gjennomgang er fortsatt avgjørende for sensitive oppgaver. Agentic RAG erstatter ikke menneskelig dømmekraft i beslutninger med høy risiko – det styrker den ved å levere alternativer som er grundigere kvalitetssikret.

Det er viktig å ha verktøy som gir en tydelig oversikt over handlingene som er utført. Uten dem kan det være svært vanskelig å feilsøke en prosess med flere trinn. Se følgende eksempel på en agentkjøring fra Literal AI (selskapet bak Chainlit):

![Eksempel på agentkjøring](../../../translated_images/no/AgentRunExample.471a94bc40cbdc0c.webp)

## Konklusjon

Agentic RAG representerer en naturlig utvikling i måten AI-systemer håndterer komplekse, datakrevende oppgaver på. Ved å ta i bruk et interaksjonsmønster i løkkeform, velge verktøy autonomt og forbedre spørsmål til et resultat av høy kvalitet er oppnådd, beveger systemet seg forbi statisk instruksjonsfølging og blir en mer tilpasningsdyktig og kontekstbevisst beslutningstaker. Selv om det fortsatt er begrenset av menneskedefinert infrastruktur og etiske retningslinjer, gjør disse agentiske evnene AI-interaksjoner rikere, mer dynamiske og til syvende og sist mer nyttige for både virksomheter og sluttbrukere.

### Har du flere spørsmål om Agentic RAG?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Flere ressurser

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementer Retrieval Augmented Generation (RAG) med Azure OpenAI Service: Lær hvordan du bruker dine egne data med Azure OpenAI Service. Denne Microsoft Learn-modulen gir en omfattende veiledning i implementering av RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluering og observerbarhet i Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Hva er Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: En komplett veiledning til agentbasert Retrieval Augmented Generation – Nyheter fra generasjon RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentisk RAG: gi RAG-en din et løft med omformulering av spørringer og selvspørring! Hugging Face Open-Source AI Cookbook</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Legge til agentiske lag i RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Fremtiden for kunnskapsassistenter: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Slik bygger du agentiske RAG-systemer</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Bruke Microsoft Foundry Agent Service til å skalere AI-agentene dine</a>

### Akademiske artikler

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterativ forbedring med egen tilbakemelding</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Språkagenter med verbal forsterkningslæring</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Store språkmodeller kan korrigere seg selv med verktøyinteraktiv kritikk</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentisk utvidet generering med informasjonsinnhenting: En oversikt over agentisk RAG</a>

## Røyktesting av denne agenten (valgfritt)

Etter at du har lært å distribuere agenter i [Leksjon 16](../16-deploying-scalable-agents/README.md), kan du røykteste `TravelRAGAgent` i denne leksjonen — og kontrollere at svarene fortsatt er forankret i kunnskapsbasen — med [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for å finne ut hvordan du kjører den.

## Forrige leksjon

[Designmønster for verktøybruk](../04-tool-use/README.md)

## Neste leksjon

[Bygge pålitelige AI-agenter](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->