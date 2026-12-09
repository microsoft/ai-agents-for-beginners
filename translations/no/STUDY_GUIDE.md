# AI-agenter for nybegynnere – studieguide

Bruk denne guiden som en praktisk følgesvenn mens du går gjennom kurset. Den er
ikke ment å erstatte leksjonene. Den hjelper deg med å bestemme hvor du skal begynne, hva du skal
se etter i hver leksjon, og hvordan du kan koble ideene sammen til en liten fungerende agent-
demo.

Hvis dette er første gang du er her, bør du begynne enkelt:

1. Les [Kursoppsett](./00-course-setup/README.md).
2. Fullfør leksjonene 01-06 i rekkefølge.
3. Ha én liten demoidé i tankene mens du lærer.
4. Etter hver leksjon kan du spørre: «Hva kan agenten min gjøre nå som den ikke kunne gjøre
   før?»

## En enkel demo å ha i tankene

En god måte å lære om agenter på er å følge én demoidé gjennom kurset.

Eksempel på demo: **en kursassistentagent**.

Brukeren spør:

> «Jeg vil lære hvordan agenter bruker verktøy. Finn de riktige leksjonene, oppsummer hva
> jeg bør lese først, og gi meg en kort øvingsoppgave.»

En vanlig chatbot kan svare ut fra det den allerede vet. En agent kan gjøre mer:

1. **Lese eller søke i kursfiler** for å finne de riktige leksjonene.
2. **Bruke verktøy** for å hente leksjonslenker, eksempler eller støttemateriale.
3. **Planlegge** en kort læringssti i stedet for å gi ett langt svar.
4. **Bruke kontekst** fra den pågående samtalen for å holde fokus på elevens
   mål.
5. **Huske nyttige preferanser** hvis applikasjonen støtter minne.
6. **Vise spor, kildehenvisninger eller logger** slik at brukeren kan forstå hva som skjedde.
7. **Bruke sikkerhetstiltak** før den utfører risikable handlinger eller bruker sensitive data.

Når du studerer hver leksjon, kan du gå tilbake til denne demoen og spørre: Hvilken ny funksjon
ville denne leksjonen legge til?

## Hva du jobber mot å bygge

Når kurset er fullført, bør du kunne forklare og bygge agentsystemer
som kombinerer disse delene:

| Del | Forklaring i vanlig språk | I demoen |
|------|------------------------|-------------|
| Modell | Resonneringsmotoren som tolker brukerens forespørsel | Forstår at eleven ønsker leksjoner om bruk av verktøy |
| Verktøy | Funksjoner, API-er, filer, nettlesere eller tjenester agenten kan bruke | Søker i repoet eller henter leksjonsinnhold |
| Kunnskap | Dokumenter eller data som brukes som grunnlag for svaret | README-filer og leksjonsmateriale for kurset |
| Kontekst | Informasjon som inkluderes i det neste modellkallet | Brukerens mål og verktøyresultatene |
| Minne | Informasjon som lagres for senere bruk | Eleven foretrekker praktiske Python-eksempler |
| Planlegging | Å dele et større mål opp i mindre trinn | Finne leksjoner, oppsummere dem, foreslå øving |
| Orkestrering | Å fordele arbeid mellom verktøy, trinn eller agenter | En planlegger kaller et søkeverktøy og deretter en oppsummerer |
| Tillit | Sikkerhet, beskyttelse, evaluering og observerbarhet | Logger verktøykall og spør før handlinger med stor påvirkning |

## Modeller, leverandører og pålogging

De fleste skybaserte Python-eksemplene bruker **Microsoft Agent Framework (MAF)** med
`FoundryChatClient` og en modelldistribusjon i et **Microsoft Foundry**-prosjekt.
Agentkoden og verktøyene kjører i applikasjonen eller Jupyter-kjernen din; et kall til
`as_agent()` oppretter ikke en lagret Foundry-agent. Noen få leksjoner kaller Azure
OpenAI direkte via Responses API, mens leksjon 17 kjører lokalt med
Foundry Local. Følg forutsetningene for hver leksjon og [Kursoppsett](./00-course-setup/README.md).

For Foundry logger du på med `az login` i samme miljø som Jupyter-
kjernen din. En personlig Microsoft-konto med et Azure-abonnement støttes;
du trenger ikke en jobb- eller skolekonto eller en ny tenant. Foundry-prosjektet
må være i den valgte tenanten og det valgte abonnementet, og den påloggede brukeren trenger
rollen **Foundry User** (tidligere **Azure AI User**) eller tilsvarende dataplattform-
tillatelser på prosjektet. Kursoppsettet forklarer valg av tenant, valgfri bruk av
`AZURE_TENANT_ID`, rolletildeling og verifisering av oppsettet.

Kurset låser versjonene av SDK-avhengighetene sine i [`requirements.txt`](../../requirements.txt).
Noen leksjoner har egne forutsetninger. Arbeidsflyten i leksjon 11
viser for eksempel samarbeid i samme prosess og krever ikke A2A SDK; installer
de separat versjonslåste [valgfrie A2A-kravene](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
bare når du kobler til en ekstern A2A-agent.

Velg en leverandør ut fra leksjonen og miljøet ditt:

- **Microsoft Foundry** — den primære skybaserte løsningen for agent-framework-notatbøker.
- **Azure OpenAI** — brukes direkte av bestemte eksempler; endepunkt- og distribusjons-
  innstillingene er separate fra innstillingene for Foundry-prosjektet.
- **Foundry Local** — kjører modeller på enheten via et OpenAI-kompatibelt API,
  uten et skyprosjekt. Se [Kursoppsett](./00-course-setup/README.md).
- **MiniMax** — en valgfri OpenAI-kompatibel leverandør for utvalgte eksempler.

Kurseksemplene bruker ikke lenger GitHub Models, som ble avviklet i juli 2026 og
ikke støtter Responses API. Eldre versjonsnotater kan fortsatt omtale
overgangen.

Hvis du vil sammenligne **Foundry-promptagenter**, **hostede agenter** og den valgfrie
kjøretidsløsningen **Microsoft Copilot harness**, kan du begynne med [oversikten over agenttyper i
leksjon 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness er et kjøretidsvalg for en promptagent, ikke en egen agenttype;
den er fortsatt i forhåndsversjon og anbefales ikke for produksjonsbelastninger.

## Velg læringssti

Du kan ta hele kurset i rekkefølge eller hoppe til en sti basert på hva du ønsker
å bygge.

| Hvis målet ditt er å... | Begynn med | Studer deretter |
|-----------------------|------------|------------|
| Forstå hva agenter er | 01, 02, 03 | 04, 05, 06 |
| Bygge en agent som bruker verktøy | 04 | 05, 07, 14 |
| Bygge en RAG-basert agent | 05 | 04, 06, 12 |
| Utforme arbeidsflyter med flere trinn | 07 | 08, 09, 14 |
| Forstå multiagentsystemer | 08 | 07, 09, 11 |
| Klargjøre agenter for produksjon | 06, 10 | 12, 13, 16, 18 |
| Distribuere og skalere agenter på Foundry | 10, 16 | 06, 13, 18 |
| Bygge lokale / offline-første agenter | 17 | 04, 05, 11 |
| Utforske protokoller og nettleserautomatisering | 11, 15 | 10, 18 |

Tips: Hvis du er ny til agenter, bør du ikke hoppe over leksjonene 01-06. De gir deg
begrepene du trenger for resten av kurset.

## Veiledning leksjon for leksjon

| Leksjon | Dette lærer du | Prøv dette etter leksjonen |
|--------|----------------|---------------------------|
| [01 - Introduksjon til AI-agenter](./01-intro-to-ai-agents/README.md) | Hva som skiller en agent fra en enkel chatbot. | Forklar demoideen din som en agent, ikke bare en chatteapp. |
| [02 - Agentiske rammeverk](./02-explore-agentic-frameworks/README.md) | Hvordan rammeverk hjelper med modeller, verktøy, tilstand og arbeidsflyter, og forskjellene mellom Microsofts agenttyper. | Velg om demoen din trenger en agent i samme prosess, en lagret promptagent, kjøretidsmiljøet med forhåndsversjon av harness eller en hostet agent. |
| [03 - Designmønstre for agenter](./03-agentic-design-patterns/README.md) | Vanlige mønstre for utforming av agentatferd. | Skisser brukerreisen før du skriver kode. |
| [04 - Bruk av verktøy](./04-tool-use/README.md) | Hvordan agenter kaller verktøy for å hente data eller utføre handlinger. | Definer ett verktøy demoagenten din trenger. |
| [05 - Agentisk RAG](./05-agentic-rag/README.md) | Hvordan gjenfinning forankrer agentsvar i dokumenter eller data. | Bestem hvilken kunnskapskilde demoen din bør søke i. |
| [06 - Pålitelig AI](./06-building-trustworthy-agents/README.md) | Hvordan du legger til sikkerhetstiltak, tilsyn og tryggere atferd. | Legg til én regel for når agenten først bør spørre brukeren. |
| [07 - Design av planlegging](./07-planning-design/README.md) | Hvordan agenter deler større mål opp i mindre trinn. | Skriv en plan på tre trinn for demoforespørselen din. |
| [08 - Design av multiagentsystemer](./08-multi-agent/README.md) | Hvordan avhengigheter i rekkefølge og samtidige fan-out/fan-in-arbeidsflyter koordinerer spesialiserte agenter. | Bestem om agentene kan jobbe uavhengig, eller om én må motta resultatet fra en annen. |
| [09 - Metakognisjon](./09-metacognition/README.md) | Hvordan agenter kan gjennomgå og forbedre sine egne resultater. | Legg til en siste egenkontroll før agenten svarer. |
| [10 - AI-agenter i produksjon](./10-ai-agents-production/README.md) | Hva som endrer seg når en agent går fra demo til produksjon. | List opp hva du ville overvåket: kvalitet, kostnad, ventetid, feil. |
| [11 - Agentprotokoller](./11-agentic-protocols/README.md) | Hvordan MCP, A2A og NLWeb kobler agenter til verktøy, data og andre agenter. MCP-eksemplene bruker den gjeldende 2.x Python SDK-en; arbeidsflyten i notatboken kjører i samme prosess, og eksterne A2A-avhengigheter er valgfrie. | Finn ut hvor en standardprotokoll kan forenkle integreringen, og skill mellom lokalt samarbeid og ekstern A2A-kommunikasjon. |
| [12 - Kontekstteknikk](./12-context-engineering/README.md) | Hvordan du velger, forkorter, isolerer og håndterer kontekst. | Bestem hva som hører hjemme i ledeteksten, og hva som bør holdes utenfor. |
| [13 - Agentminne](./13-agent-memory/README.md) | Hvordan agenter kan lagre nyttig informasjon mellom interaksjoner. | Velg én trygg preferanse demoen din kan huske. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Rammeverksspesifikke byggeklosser for agenter og arbeidsflyter, samt hvordan LangChain-/LangGraph-agenter hostes på Microsoft Foundry. | Knytt trinnene i demoen din til rammeverksbegreper. |
| [15 - Agenter som bruker datamaskinen](./15-browser-use/README.md) | Hvordan agenter kan samhandle med nettlesere eller brukergrensesnitt, inkludert eksempler fra virkeligheten, som Microsoft Project Opal. | Velg én nettleseroppgave som fortsatt bør kreve bekreftelse fra brukeren. |
| [16 - Distribusjon av skalerbare agenter](./16-deploying-scalable-agents/README.md) | Hvordan du tar en agent fra prototype til en skalerbar, observerbar produksjonsdistribusjon på Microsoft Foundry (hostede agenter, modellruting, hurtigbufring, evalueringsporter, røykprøver). | List opp produksjonsbehovene demoen din fortsatt har: hosting, ruting, kostnad, evaluering. |
| [17 - Oppretting av lokale AI-agenter](./17-creating-local-ai-agents/README.md) | Hvordan du bygger lokale agenter som kjører helt på maskinen din med Foundry Local og Qwen (lokale verktøy, lokal RAG, lokal MCP). | Bestem hvilke deler av demoen din som bør forbli private og kjøre lokalt. |
| [18 - Sikring av AI-agenter](./18-securing-ai-agents/README.md) | Hvordan du gjør agenthandlinger mer etterprøvbare og manipulasjonssikre. | Bestem hvilke handlinger i demoen din som bør loggføres eller kvitteres for. |

## Validering av distribuerte agenter med røykprøver

Når du distribuerer en agent (leksjon 16), er en **røykprøve** den billigste første
kontrollen for å bekrefte at distribusjonen faktisk svarer. Dette repoet inneholder ferdige kataloger
under [tests/](./tests/README.md) for agentene som kan distribueres i leksjonene
01, 04, 05 og 16, koblet til
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub-
handlingen. Kjør dem fra fanen **Actions** etter at du har distribuert agenten fra leksjonen.
Røykprøver er en første port — evaluering uten nett og på nett (leksjon 10 og 16)
forteller deg hvor *god* agenten er.

## Viktige ideer forklart for nybegynnere

### Verktøy

Et verktøy er noe agenten kan kalle for å gjøre arbeid utenfor modellen. Et godt verktøy
har et tydelig navn, en avgrenset oppgave, typede inndata, forutsigbare utdata og en trygg måte
å feile på.

For kursassistentdemoen kan et verktøy være:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG og kunnskap

RAG hjelper agenten med å svare ut fra kildemateriale i stedet for å gjette. I dette
kurset kan kildematerialet være README-filer for leksjoner, kodeeksempler eller eksterne
ressurser som det lenkes til fra leksjonene.

Bruk RAG når svaret bør være forankret i dokumenter, data eller gjeldende
prosjektfiler.

### Planlegging

Planlegging er nyttig når forespørselen har mer enn ett trinn. Hold planene korte og
tydelige nok til at en utvikler eller bruker kan undersøke dem.

For demoen kan en plan se slik ut:

1. Finn leksjoner som handler om bruk av verktøy.
2. Oppsummer de mest relevante leksjonene.
3. Anbefal én øvingsoppgave.

### Kontekst

Kontekst er det modellen ser akkurat nå. For lite kontekst kan føre til at agenten
overser viktige detaljer. For mye kontekst kan gjøre agenten tregere, dyrere
eller lettere å forvirre.

God kontekstteknikk handler om å velge riktig informasjon for det neste modell-
kallet.

### Minne

Minne er informasjon som lagres for senere bruk. Ikke lagre alt. Lagre informasjon
bare når den er nyttig, trygg og enkel å oppdatere eller slette.

Det kan for eksempel være nyttig å huske at «eleven foretrekker Python-eksempler».
Å huske sensitive personopplysninger er som regel ikke det.

### Evaluering og observerbarhet

Evaluering spør: gjorde agenten det riktige?

Observerbarhet spør: kan vi se hvordan det skjedde?

For agenter i produksjon bør du holde oversikt over modellkall, verktøykall, hentet kontekst,
forsinkelse, kostnader, feil og tilbakemeldinger fra brukerne.

### Tillit og sikkerhet

Pålitelige agenter trenger mer enn en hjelpsom instruks. Bruk verktøy med minst mulige privilegier,
menneskelig godkjenning for handlinger med stor påvirkning, avidentifisering av data der det trengs, og logger eller
kvitteringer for handlinger som må kunne revideres.

## En 15-minutters gjennomgangsrutine

Bruk denne rutinen etter hver leksjon:

1. **Oppsummer leksjonen i én setning.**
2. **Nevn den nye agentfunksjonen.** For eksempel: bruk av verktøy, informasjonsinnhenting,
   planlegging, minne, observerbarhet eller sikkerhet.
3. **Legg den til i demonstrasjonen av kursassistenten.** Hva endres nå i demonstrasjonen?
4. **Finn risikoen.** Hva kan gå galt hvis denne funksjonen misbrukes?
5. **Skriv ett testspørsmål.** Hvordan ville du sjekket at agenten oppfører seg godt?

## Rask egenvurdering

Før du går videre, prøv å svare på disse spørsmålene:

1. Hva kan en agent gjøre på egen hånd som en vanlig chatbot ikke kan?
2. Hvilket verktøy trenger agenten din først, og hvorfor?
3. Hvilken kunnskapskilde bør ligge til grunn for agentens svar?
4. Hvilken kontekst bør inkluderes i neste modellkall?
5. Hva bør agenten huske, og hva bør den unngå å lagre?
6. Når bør agenten be om menneskelig godkjenning?
7. Hvilke logger, spor eller kvitteringer kan hjelpe deg med å feilsøke eller revidere agenten senere?

## Forslag til avsluttende prosjektøvelse

Bygg en liten agent som hjelper en elev med å finne fram i dette
repositoriet mot slutten av kurset.

Minimumsversjon:

- Ta imot et emne fra brukeren.
- Finn de mest relevante leksjonene.
- Oppsummer hva brukeren bør lese først.
- Foreslå én praktisk oppgave.
- Vis hvilke leksjonsfiler eller lenker som ble brukt.

Utvidet versjon:

- Husk elevens foretrukne programmeringsspråk.
- Bruk en enkel plan før du svarer.
- Legg til et trinn for egenkontroll før det endelige svaret.
- Loggfør verktøykall og hentede kilder.
- Be om bekreftelse før nettleser- eller UI-automatiseringsoppgaver startes.

Dette gir deg en liten, men realistisk måte å øve på verktøy, RAG, planlegging,
kontekst, minne, observerbarhet og tillit i ett prosjekt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->