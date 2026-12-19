[![Agentic RAG](../../../translated_images/no/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klikk på bildet ovenfor for å se videoen til denne leksjonen)_

# Agentic RAG

Denne leksjonen gir en omfattende oversikt over Agentic Retrieval-Augmented Generation (Agentic RAG), et fremvoksende KI-paradigme der store språkmodeller (LLM-er) planlegger de neste stegene sine autonomt samtidig som de henter informasjon fra eksterne kilder. I motsetning til statiske mønstre der informasjon først hentes og deretter leses, innebærer Agentic RAG iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata. Systemet evaluerer resultatene, forbedrer spørringene, bruker flere verktøy ved behov og fortsetter denne syklusen til det oppnår en tilfredsstillende løsning.

## Innledning

For [Python-notatblokken](./code_samples/05-python-agent-framework.ipynb), fullfør [oppsettet av Foundry-notatblokken](../00-course-setup/README.md#verify-your-setup). Kunnskapsbasen ligger i minnet: Du trenger ingen Azure AI Search-tjeneste, indeks eller nøkkel.

Denne leksjonen dekker

- **Forstå Agentic RAG:**  Lær om det fremvoksende KI-paradigmet der store språkmodeller (LLM-er) planlegger de neste stegene sine autonomt samtidig som de henter informasjon fra eksterne datakilder.
- **Forstå den iterative maker-checker-tilnærmingen:** Forstå løkken med iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata, som er utformet for å forbedre korrektheten og håndtere feilformede spørringer.
- **Utforsk praktiske bruksområder:** Identifiser situasjoner der Agentic RAG utmerker seg, for eksempel miljøer der korrekthet er prioritert, komplekse databaseinteraksjoner og omfattende arbeidsflyter.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan/forstå:

- **Forstå Agentic RAG:** Lær om det fremvoksende KI-paradigmet der store språkmodeller (LLM-er) planlegger de neste stegene sine autonomt samtidig som de henter informasjon fra eksterne datakilder.
- **Iterativ maker-checker-tilnærming:** Forstå konseptet med en løkke av iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata, utformet for å forbedre korrektheten og håndtere feilformede spørringer.
- **Ta eierskap til resonneringsprosessen:** Forstå systemets evne til å ta eierskap til resonneringsprosessen sin og ta beslutninger om hvordan problemer skal angripes, uten å være avhengig av forhåndsdefinerte baner.
- **Arbeidsflyt:** Forstå hvordan en agentisk modell på egen hånd bestemmer seg for å hente rapporter om markedstrender, finne konkurrentdata, sammenholde interne salgstall, sammenfatte funn og evaluere strategien.
- **Iterative løkker, verktøyintegrasjon og minne:** Lær om systemets avhengighet av et mønster med gjentatte interaksjoner, der tilstand og minne opprettholdes mellom stegene for å unngå gjentakende løkker og ta velinformerte beslutninger.
- **Håndtering av feil og selvkorrigering:** Utforsk systemets robuste mekanismer for selvkorrigering, blant annet gjentakelse og nye spørringer, bruk av diagnostiske verktøy og overgang til menneskelig tilsyn.
- **Grensene for autonomi:** Forstå begrensningene ved Agentic RAG, med vekt på domenespesifikk autonomi, avhengighet av infrastruktur og overholdelse av sikkerhetsbegrensninger.
- **Praktiske bruksområder og nytteverdi:** Identifiser situasjoner der Agentic RAG utmerker seg, for eksempel miljøer der korrekthet er prioritert, komplekse databaseinteraksjoner og omfattende arbeidsflyter.
- **Styring, åpenhet og tillit:** Lær om betydningen av styring og åpenhet, blant annet forklarbar resonnering, kontroll av skjevheter og menneskelig tilsyn.

## Hva er Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) er et fremvoksende KI-paradigme der store språkmodeller (LLM-er) planlegger de neste stegene sine autonomt samtidig som de henter informasjon fra eksterne kilder. I motsetning til statiske mønstre der informasjon først hentes og deretter leses, innebærer Agentic RAG iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata. Systemet evaluerer resultatene, forbedrer spørringene, bruker flere verktøy ved behov og fortsetter denne syklusen til det oppnår en tilfredsstillende løsning. Denne iterative «maker-checker»-tilnærmingen forbedrer korrektheten, håndterer feilformede spørringer og sikrer resultater av høy kvalitet.

Systemet tar aktivt eierskap til resonneringsprosessen sin ved å skrive om mislykkede spørringer, velge andre metoder for informasjonsinnhenting og integrere flere verktøy – for eksempel vektorsøk i Azure AI Search, SQL-databaser eller egendefinerte API-er – før det ferdigstiller svaret. Det som kjennetegner et agentisk system, er evnen til å ta eierskap til resonneringsprosessen sin. Tradisjonelle RAG-implementeringer følger forhåndsdefinerte baner, mens et agentisk system autonomt fastsetter rekkefølgen på stegene basert på kvaliteten på informasjonen det finner.

## Definisjon av Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) er et fremvoksende paradigme innen KI-utvikling der LLM-er ikke bare henter informasjon fra eksterne datakilder, men også planlegger de neste stegene sine autonomt. I motsetning til statiske mønstre der informasjon først hentes og deretter leses, eller nøye skriptede instruksjonssekvenser, innebærer Agentic RAG en løkke med iterative kall til LLM-en, avbrutt av verktøy- eller funksjonskall og strukturerte utdata. Ved hver omgang evaluerer systemet resultatene det har fått, avgjør om det skal forbedre spørringene, bruker flere verktøy ved behov og fortsetter denne syklusen til det oppnår en tilfredsstillende løsning.

Denne iterative «maker-checker»-arbeidsmåten er utformet for å forbedre korrektheten og håndtere feilformede spørringer til strukturerte databaser (f.eks. NL2SQL), samt sikre balanserte resultater av høy kvalitet. I stedet for å basere seg utelukkende på nøye utformede instruksjonskjeder tar systemet aktivt eierskap til resonneringsprosessen sin. Det kan skrive om spørringer som mislykkes, velge andre metoder for informasjonsinnhenting og integrere flere verktøy – for eksempel vektorsøk i Azure AI Search, SQL-databaser eller egendefinerte API-er – før det ferdigstiller svaret. Dermed blir det unødvendig med altfor komplekse orkestreringsrammeverk. I stedet kan en forholdsvis enkel løkke med «LLM-kall → verktøybruk → LLM-kall → …» gi sofistikerte resultater med godt kildegrunnlag.

![Kjerneløkken i Agentic RAG](../../../translated_images/no/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Ta eierskap til resonneringsprosessen

Det som kjennetegner et «agentisk» system, er evnen til å ta eierskap til resonneringsprosessen sin. Tradisjonelle RAG-implementeringer er ofte avhengige av at mennesker definerer en bane for modellen på forhånd: en tankerekke som beskriver hva som skal hentes, og når.
Men når et system virkelig er agentisk, avgjør det selv hvordan problemet skal angripes. Det utfører ikke bare et skript, men fastsetter autonomt rekkefølgen på stegene ut fra kvaliteten på informasjonen det finner.
Hvis det for eksempel blir bedt om å lage en strategi for en produktlansering, baserer det seg ikke bare på en instruksjon som beskriver hele arbeidsflyten for undersøkelser og beslutninger. I stedet bestemmer den agentiske modellen selv at den skal:

1. Hente oppdaterte rapporter om markedstrender ved hjelp av Bing Web Grounding
2. Finne relevante konkurrentdata ved hjelp av Azure AI Search.
3.	Sammenholde historiske interne salgstall ved hjelp av Azure SQL Database.
4. Sammenfatte funnene til en helhetlig strategi, orkestrert via Azure OpenAI Service.
5.	Evaluere strategien for mangler eller uoverensstemmelser og starte en ny runde med informasjonsinnhenting ved behov.
Modellen avgjør selv alle disse stegene – å forbedre spørringer, velge kilder og fortsette til den er «fornøyd» med svaret – i stedet for at de skriptes på forhånd av et menneske.

## Iterative løkker, verktøyintegrasjon og minne

![Arkitektur for verktøyintegrasjon](../../../translated_images/no/tool-integration.0f569710b5c17c10.webp)

Et agentisk system baserer seg på et mønster med gjentatte interaksjoner:

- **Første kall:** Brukerens mål (også kalt brukerens instruksjon) presenteres for LLM-en.
- **Kalle et verktøy:** Hvis modellen oppdager manglende informasjon eller tvetydige instruksjoner, velger den et verktøy eller en metode for informasjonsinnhenting – for eksempel et søk i en vektordatabase (f.eks. Azure AI Search Hybrid Search i private data) eller et strukturert SQL-kall – for å hente mer kontekst.
- **Vurdering og forbedring:** Etter å ha gjennomgått dataene den mottok, avgjør modellen om informasjonen er tilstrekkelig. Hvis ikke forbedrer den spørringen, prøver et annet verktøy eller justerer fremgangsmåten.
- **Gjenta til svaret er tilfredsstillende:** Denne syklusen fortsetter til modellen avgjør at den har nok klarhet og dokumentasjon til å gi et endelig svar med en velbegrunnet konklusjon.
- **Minne og tilstand:** Fordi systemet opprettholder tilstand og minne mellom stegene, kan det huske tidligere forsøk og resultatene av dem, unngå gjentakende løkker og ta bedre informerte beslutninger underveis.

Over tid skaper dette en følelse av at forståelsen utvikler seg, slik at modellen kan håndtere komplekse oppgaver med flere steg uten at et menneske stadig må gripe inn eller omformulere instruksjonen.

## Håndtering av feil og selvkorrigering

Autonomien i Agentic RAG omfatter også robuste mekanismer for selvkorrigering. Når systemet møter en blindvei – for eksempel ved å hente irrelevante dokumenter eller støte på feilformede spørringer – kan det:

- **Gjenta og søke på nytt:** I stedet for å gi svar med liten verdi prøver modellen nye søkestrategier, skriver om databasespørringer eller ser på alternative datasett.
- **Bruke diagnostiske verktøy:** Systemet kan kalle flere funksjoner som skal hjelpe det med å feilsøke resonneringsstegene eller bekrefte at dataene det hentet, er korrekte. Verktøy som Azure AI Tracing blir viktige for å muliggjøre robust observerbarhet og overvåking.
- **Hente inn menneskelig tilsyn:** I situasjoner med høy risiko eller gjentatte feil kan modellen varsle om usikkerhet og be om veiledning fra et menneske. Når mennesket gir korrigerende tilbakemelding, kan modellen ta lærdom av den videre.

Denne iterative og dynamiske tilnærmingen gjør at modellen kan forbedres kontinuerlig. Dermed blir den ikke bare et system som gjør ett enkelt forsøk, men et system som lærer av feilene sine i løpet av en økt.

![Mekanisme for selvkorrigering](../../../translated_images/no/self-correction.da87f3783b7f174b.webp)

## Grensene for autonomi

Til tross for autonomien innenfor en oppgave kan ikke Agentic RAG sammenlignes med kunstig generell intelligens. De «agentiske» egenskapene er begrenset til verktøyene, datakildene og retningslinjene som utviklerne har gitt systemet. Det kan ikke finne opp egne verktøy eller gå utenfor de fastsatte domenene. I stedet utmerker det seg ved å orkestrere ressursene det har til rådighet på en dynamisk måte.
Viktige forskjeller fra mer avanserte KI-former omfatter:

1. **Domenespesifikk autonomi:** Agentic RAG-systemer fokuserer på å oppnå brukermål innenfor et kjent domene og bruker strategier som å skrive om spørringer eller velge verktøy for å forbedre resultatene.
2. **Avhengig av infrastrukturen:** Systemets egenskaper avhenger av verktøyene og dataene utviklerne har integrert. Det kan ikke overskride disse grensene uten menneskelig inngripen.
3. **Overholdelse av sikkerhetsbegrensninger:** Etiske retningslinjer, krav til etterlevelse og virksomhetens retningslinjer er fortsatt svært viktige. Agentens frihet er alltid begrenset av sikkerhetstiltak og tilsynsmekanismer (forhåpentligvis?)

## Praktiske bruksområder og nytteverdi

Agentic RAG utmerker seg i situasjoner som krever iterativ forbedring og presisjon:

1. **Situasjoner der korrekthet er prioritert:** Ved etterlevelseskontroller, regulatoriske analyser eller juridisk research kan den agentiske modellen gjentatte ganger kontrollere fakta, konsultere flere kilder og skrive om spørringer til den gir et grundig kvalitetssikret svar.
2. **Komplekse databaseinteraksjoner:** Ved arbeid med strukturerte data, der spørringer ofte kan mislykkes eller må justeres, kan systemet autonomt forbedre spørringene ved hjelp av Azure SQL eller Microsoft Fabric OneLake. Dermed sikres det at den endelige informasjonsinnhentingen samsvarer med brukerens hensikt.
3. **Omfattende arbeidsflyter:** Arbeidsøkter som varer lenge, kan utvikle seg etter hvert som ny informasjon kommer til. Agentic RAG kan kontinuerlig innlemme nye data og endre strategier etter hvert som det lærer mer om problemområdet.

## Styring, åpenhet og tillit

Etter hvert som disse systemene blir mer autonome i resonneringen, blir styring og åpenhet avgjørende:

- **Forklarbar resonnering:** Modellen kan gi et revisjonsspor over spørringene den utførte, kildene den konsulterte og resonneringsstegene den tok for å komme fram til konklusjonen. Verktøy som Azure AI Content Safety og Azure AI Tracing / GenAIOps kan bidra til å ivareta åpenheten og redusere risiko.
- **Kontroll av skjevheter og balansert informasjonsinnhenting:** Utviklere kan justere strategier for informasjonsinnhenting for å sikre at balanserte og representative datakilder tas i betraktning. De kan også jevnlig kontrollere utdata for å oppdage skjevheter eller mønstre som favoriserer bestemte utfall, ved hjelp av egendefinerte modeller for avanserte datavitenskapelige organisasjoner som bruker Azure Machine Learning.
- **Menneskelig tilsyn og etterlevelse:** Ved sensitive oppgaver er menneskelig gjennomgang fortsatt avgjørende. Agentic RAG erstatter ikke menneskelig skjønn i beslutninger med høy risiko – det støtter skjønnet ved å levere alternativer som er grundigere kvalitetssikret.

Det er viktig å ha verktøy som gir en tydelig oversikt over handlingene som er utført. Uten slike verktøy kan det være svært vanskelig å feilsøke en prosess med flere steg. Se følgende eksempel på en agentkjøring fra Literal AI (selskapet bak Chainlit) for en agentkjøring:

![Eksempel på AgentRun](../../../translated_images/no/AgentRunExample.471a94bc40cbdc0c.webp)

## Konklusjon

Agentic RAG er en naturlig videreutvikling av hvordan KI-systemer håndterer komplekse, datakrevende oppgaver. Ved å bruke et mønster med gjentatte interaksjoner, velge verktøy autonomt og forbedre spørringer til resultatet holder høy kvalitet, går systemet fra å følge statiske instruksjoner til å bli en mer tilpasningsdyktig og kontekstbevisst beslutningstaker. Selv om egenskapene fortsatt begrenses av menneskedefinert infrastruktur og etiske retningslinjer, åpner de agentiske funksjonene for rikere, mer dynamiske og til syvende og sist mer nyttige KI-interaksjoner for både virksomheter og sluttbrukere.

### Flere spørsmål om Agentic RAG?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om KI-agenter.

## Flere ressurser

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementer Retrieval Augmented Generation (RAG) med Azure OpenAI Service: Lær hvordan du bruker dine egne data med Azure OpenAI Service. Denne Microsoft Learn-modulen gir en omfattende veiledning i implementering av RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluering og observerbarhet i Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Hva er Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: En komplett veiledning til agentbasert Retrieval Augmented Generation – Nyheter fra Generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentisk RAG: få mer ut av RAG med omformulering av spørsmål og selvspørring! Hugging Faces kokebok for KI med åpen kildekode</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Legge til agentiske lag i RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Kunnskapsassistentenes fremtid: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Slik bygger du agentiske RAG-systemer</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Bruke Microsoft Foundry Agent Service til å skalere KI-agentene dine</a>

### Akademiske artikler

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterativ forbedring med tilbakemeldinger fra modellen selv</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Språkagenter med verbal forsterkningslæring</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Store språkmodeller kan korrigere seg selv med verktøybasert kritikk</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentisk gjenfinningstilleggsgenerering: En oversikt over agentisk RAG</a>

## Røyktesting av denne agenten (Valgfritt)

Når du har lært å distribuere agenter i [Leksjon 16](../16-deploying-scalable-agents/README.md), kan du røykteste denne leksjonens `TravelRAGAgent` – og kontrollere at svarene fortsatt er forankret i kunnskapsbasen – med [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for å finne ut hvordan du kjører den.

## Forrige leksjon

[Designmønster for verktøybruk](../04-tool-use/README.md)

## Neste leksjon

[Bygge pålitelige KI-agenter](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->