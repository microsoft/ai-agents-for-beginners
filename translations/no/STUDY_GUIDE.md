# AI-agenter for nybegynnere – studieguide

Bruk denne veiledningen som et praktisk supplement mens du går gjennom kurset. Den er
ikke ment å erstatte leksjonene. Den hjelper deg med å bestemme hvor du skal begynne, hva du bør
se etter i hver leksjon, og hvordan du kan koble ideene sammen til en liten fungerende agent
demo.

Hvis dette er første gang du er her, kan du begynne enkelt:

1. Les [Klargjøring av kurset](./00-course-setup/README.md).
2. Gå gjennom leksjon 01–06 i rekkefølge.
3. Ha én liten demoidé i tankene mens du lærer.
4. Spør etter hver leksjon: «Hva kan agenten min gjøre nå som den ikke kunne gjøre
   før?»

## En enkel demo å ha i tankene

En god måte å lære om agenter på er å følge én demoidé gjennom kurset.

Eksempel på demo: **en kursassistentagent**.

Brukeren spør:

> «Jeg vil lære hvordan agenter bruker verktøy. Finn de relevante leksjonene, oppsummer hva
> jeg bør lese først, og gi meg en kort øvingsoppgave.»

En vanlig chatbot kan svare ut fra det den allerede vet. En agent kan gjøre mer:

1. **Lese eller søke i kursfiler** for å finne de relevante leksjonene.
2. **Bruke verktøy** for å hente leksjonslenker, eksempler eller støttemateriale.
3. **Planlegge** en kort læringssti i stedet for å gi ett langt svar.
4. **Bruke kontekst** fra den pågående samtalen for å holde fokus på elevens
   mål.
5. **Huske nyttige preferanser** hvis programmet støtter minne.
6. **Vise spor, kildehenvisninger eller logger** slik at brukeren kan forstå hva som skjedde.
7. **Bruke sikkerhetstiltak** før risikable handlinger utføres eller sensitive data brukes.

Når du studerer hver leksjon, kan du gå tilbake til denne demoen og spørre: Hvilken ny funksjon
vil denne leksjonen gi?

## Dette jobber du mot

Når kurset er fullført, bør du kunne forklare og bygge agentsystemer
som kombinerer disse delene:

| Del | Betydning i vanlig språk | I demoen |
|------|------------------------|-------------|
| Modell | Resonneringsmotoren som tolker brukerens forespørsel | Forstår at eleven ønsker leksjoner om bruk av verktøy |
| Verktøy | Funksjoner, API-er, filer, nettlesere eller tjenester agenten kan bruke | Søker i repoet eller henter leksjonsinnhold |
| Kunnskap | Dokumenter eller data som brukes for å forankre svaret | README-filer for kurset og leksjonsmateriell |
| Kontekst | Informasjon som inngår i neste modellkall | Brukerens mål og resultatene fra verktøyene |
| Minne | Informasjon som lagres for senere bruk | Eleven foretrekker praktiske Python-eksempler |
| Planlegging | Å dele et større mål opp i mindre trinn | Finne leksjoner, oppsummere dem og foreslå øving |
| Orkestrering | Å fordele arbeid på tvers av verktøy, trinn eller agenter | En planlegger kaller et søkeverktøy og deretter en oppsummerer |
| Pålitelighet | Sikkerhet, evaluering og observerbarhet | Logger verktøykall og spør før handlinger med stor påvirkning |

## Modeller, leverandører og pålogging

De fleste skybaserte Python-eksemplene bruker **Microsoft Agent Framework (MAF)** med
`FoundryChatClient` og en modelldistribusjon i et **Microsoft Foundry** prosjekt.
Agentkoden og verktøyene kjører i programmet eller Jupyter-kjernen din. Å kalle
`as_agent()` oppretter ikke en lagret Foundry-agent. Noen få leksjoner kaller Azure
OpenAI direkte via Responses API, mens leksjon 17 kjører lokalt med
Foundry Local. Følg forutsetningene for hver leksjon og [Klargjøring av kurset](./00-course-setup/README.md).

For Foundry logger du på med `az login` i samme miljø som Jupyter
kjernen din. En personlig Microsoft-konto med et Azure-abonnement støttes;
du trenger ikke en jobb- eller skolekonto eller en ny tenant. Foundry-prosjektet
må være i den valgte tenanten og det valgte abonnementet, og den påloggede brukeren trenger
rollen **Foundry User** rollen (tidligere kalt **Azure AI User**) eller tilsvarende tillatelser for dataplanelaget
på prosjektet. Klargjøring av kurset forklarer valg av tenant, valgfri
`AZURE_TENANT_ID`rolletilordning og verifisering av oppsettet.

Kurset låser versjonene for SDK-avhengighetene det bruker, i [`requirements.txt`](../../requirements.txt).
Noen leksjoner har egne forutsetninger. For eksempel demonstrerer arbeidsflyten i leksjon 11
samarbeid i samme prosess og krever ikke A2A SDK. Installer
de separat versjonslåste, [valgfrie A2A-avhengighetene](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
bare når du kobler til en ekstern A2A-agent.

Velg en leverandør basert på leksjonen og miljøet ditt:

- **Microsoft Foundry** — den primære skybaserte løsningen for agent-framework-notatbøker.
- **Azure OpenAI** — brukes direkte av bestemte eksempler; endepunktet og innstillingene for distribusjon
  er separate fra innstillingene for Foundry-prosjektet.
- **Foundry Local** — kjører modeller lokalt på enheten via et OpenAI-kompatibelt API,
  uten et skyprosjekt. Se [Klargjøring av kurset](./00-course-setup/README.md).
- **MiniMax** — en valgfri OpenAI-kompatibel leverandør for utvalgte eksempler.

Kursprogrammene bruker ikke lenger GitHub Models, som ble avviklet i juli 2026 og
ikke støtter Responses API. Eldre versjonsmerknader kan fortsatt omtale
overgangen.

Hvis du vil sammenligne **Foundry-spørringsagenter**, **vertsbaserte agenter**, og den valgfrie
**Microsoft Copilot-harnessens** kjøretid, kan du begynne med [oversikten over agenttyper i leksjon 02
oversikt](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harnessen er et valg av kjøretid for en spørringsagent, ikke en separat agenttype. Den
er fortsatt en forhåndsversjon og anbefales ikke for produksjonsarbeidsbelastninger.

## Velg læringsløpet ditt

Du kan ta hele kurset i rekkefølge eller hoppe til et læringsløp basert på hva du vil
bygge.

| Hvis målet ditt er å … | Begynn med | Studer deretter |
|-----------------------|------------|------------|
| Forstå hva agenter er | 01, 02, 03 | 04, 05, 06 |
| Bygge en agent som bruker verktøy | 04 | 05, 07, 14 |
| Bygge en RAG-basert agent | 05 | 04, 06, 12 |
| Utforme arbeidsflyter med flere trinn | 07 | 08, 09, 14 |
| Forstå systemer med flere agenter | 08 | 07, 09, 11 |
| Klargjøre agenter for produksjon | 06, 10 | 12, 13, 16, 18 |
| Distribuere og skalere agenter på Foundry | 10, 16 | 06, 13, 18 |
| Bygge lokale / agenter som fungerer uten nett | 17 | 04, 05, 11 |
| Utforske protokoller og nettleserautomatisering | 11, 15 | 10, 18 |

Tips: Hvis du er ny med agenter, bør du ikke hoppe over leksjon 01–06. De gir deg
ordforrådet du trenger for resten av kurset.

## Veiledning leksjon for leksjon

| Leksjon | Dette lærer du | Prøv dette etter leksjonen |
|--------|----------------|---------------------------|
| [01 – Introduksjon til AI-agenter](./01-intro-to-ai-agents/README.md) | Hva som skiller en agent fra en enkel chatbot. | Forklar demoideen din som en agent, ikke bare som en chatteapp. |
| [02 – Agentiske rammeverk](./02-explore-agentic-frameworks/README.md) | Hvordan rammeverk hjelper med modeller, verktøy, tilstand og arbeidsflyter, og forskjellene mellom Microsoft-agenttypene. | Velg om demoen din trenger en agent i samme prosess, en lagret spørringsagent, kjøretiden for forhåndsversjonsharnessen eller en vertsbasert agent. |
| [03 – Mønstre for agentisk utforming](./03-agentic-design-patterns/README.md) | Vanlige mønstre for utforming av agentatferd. | Skisser brukerreisen før du skriver kode. |
| [04 – Bruk av verktøy](./04-tool-use/README.md) | Hvordan agenter kaller verktøy for å hente data eller utføre handlinger. | Definer ett verktøy som demoagenten din trenger. |
| [05 – Agentisk RAG](./05-agentic-rag/README.md) | Hvordan gjenfinning forankrer agentsvar i dokumenter eller data. | Bestem hvilken kunnskapskilde demoen din bør søke i. |
| [06 – Pålitelig AI](./06-building-trustworthy-agents/README.md) | Hvordan legge til sikkerhetstiltak, tilsyn og tryggere atferd. | Legg til én regel for når agenten først bør spørre brukeren. |
| [07 – Utforming av planlegging](./07-planning-design/README.md) | Hvordan agenter deler større mål opp i mindre trinn. | Skriv en plan i tre trinn for forespørselen i demoen din. |
| [08 – Utforming av systemer med flere agenter](./08-multi-agent/README.md) | Hvordan sekvensielle avhengigheter og parallelle utgående forgreninger/og innkommende sammenføring i arbeidsflyter koordinerer spesialiserte agenter. | Vurder om agentene kan arbeide uavhengig, eller om én må motta resultatet fra en annen. |
| [09 – Metakognisjon](./09-metacognition/README.md) | Hvordan agenter kan gjennomgå og forbedre sine egne resultater. | Legg til en siste egenkontroll før agenten svarer. |
| [10 – AI-agenter i produksjon](./10-ai-agents-production/README.md) | Hva som endrer seg når en agent går fra demo til produksjon. | Lag en liste over hva du vil overvåke: kvalitet, kostnader, ventetid og feil. |
| [11 – Agentiske protokoller](./11-agentic-protocols/README.md) | Hvordan MCP, A2A og NLWeb kobler agenter til verktøy, data og andre agenter. MCP-eksemplene bruker den gjeldende Python SDK-versjonen 2.x. Arbeidsflyten i notatboken kjører i samme prosess, og eksterne A2A-avhengigheter er valgfrie. | Finn ut hvor en standardprotokoll kan forenkle integrasjonen, og skill mellom samarbeid lokalt og ekstern A2A-kommunikasjon. |
| [12 – Kontekstutforming](./12-context-engineering/README.md) | Hvordan velge, forkorte, isolere og håndtere kontekst. | Bestem hva som hører hjemme i spørringen, og hva som bør utelates. |
| [13 – Agentminne](./13-agent-memory/README.md) | Hvordan agenter kan lagre nyttig informasjon mellom samhandlinger. | Velg én trygg preferanse demoen din kan huske. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Rammeverksspesifikke byggeklosser for agenter og arbeidsflyter, samt bruk av LangChain-agenter/og LangGraph-agenter på Microsoft Foundry. | Knytt trinnene i demoen din til rammeverksbegreper. |
| [15 – Agenter for datamaskinbruk](./15-browser-use/README.md) | Hvordan agenter kan samhandle med nettlesere eller brukergrensesnitt, inkludert eksempler fra virkeligheten som Microsoft Project Opal. | Velg én nettleseroppgave som fortsatt bør kreve bekreftelse fra brukeren. |
| [16 – Distribuere skalerbare agenter](./16-deploying-scalable-agents/README.md) | Hvordan ta en agent fra prototype til en skalerbar og observerbar produksjonsdistribusjon på Microsoft Foundry (vertsbaserte agenter, ruting av modeller, bufring, evalueringsporter, røykprøver). | Lag en liste over produksjonshensyn demoen din fortsatt må håndtere: vertstjeneste, ruting, kostnader og evaluering. |
| [17 – Opprette lokale AI-agenter](./17-creating-local-ai-agents/README.md) | Hvordan bygge agenter som prioriterer lokal kjøring og kjører helt på maskinen din med Foundry Local og Qwen (lokale verktøy, lokal RAG, lokal MCP). | Bestem hvilke deler av demoen din som bør forbli private og kjøres lokalt. |
| [18 – Sikring av AI-agenter](./18-securing-ai-agents/README.md) | Hvordan gjøre agenthandlinger enklere å revidere og tydeligere å beskytte mot manipulering. | Bestem hvilke handlinger i demoen din som bør loggføres eller kvitteres for. |

## Validering av distribuerte agenter med røykprøver

Når du distribuerer en agent (leksjon 16), er en **røykprøve** den billigste første
kontrollen for å bekrefte at distribusjonen faktisk svarer. Dette repoet inneholder kataloger som er klare til kjøring,
under [tests/](./tests/README.md) for agentene som kan distribueres i leksjon 01, 04, 05 og 16, og de er koblet til
GitHub
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Handling. Kjør dem fra **fanen Actions** etter at du har distribuert agenten fra leksjonen.
Røykprøver er en første kontroll – evaluering uten nett og på nett (leksjon 10 og 16)
forteller deg hvor *god* agenten er.

## Viktige ideer forklart på en nybegynnervennlig måte

### Verktøy

Et verktøy er noe agenten kan kalle for å utføre arbeid utenfor modellen. Et godt verktøy
har et tydelig navn, en avgrenset oppgave, typede inndata, forutsigbare utdata og en trygg måte
å håndtere feil på.

For demoen med kursassistenten kan et verktøy for eksempel være:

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
synlige nok til at en utvikler eller bruker kan gjennomgå dem.

For demoen kan en plan for eksempel være:

1. Finn leksjoner som handler om bruk av verktøy.
2. Oppsummer de mest relevante leksjonene.
3. Anbefal én øvingsoppgave.

### Kontekst

Kontekst er det modellen ser akkurat nå. For lite kontekst kan føre til at agenten
overser viktige detaljer. For mye kontekst kan gjøre agenten tregere og dyrere,
eller gjøre den lettere å forvirre.

God kontekstutforming innebærer å velge riktig informasjon til neste modell
kall.

### Minne

Minne er informasjon som lagres til senere. Ikke lagre alt. Lagre informasjon
bare når den er nyttig, trygg og enkel å oppdatere eller slette.

Det kan for eksempel være nyttig å huske at «eleven foretrekker Python-eksempler».
Det er vanligvis ikke det å huske sensitive personopplysninger.

### Evaluering og observerbarhet

Evaluering spør: gjorde agenten det riktige?

Observerbarhet spør: kan vi se hvordan det skjedde?

For agenter i produksjon bør du følge med på modellkall, verktøykall, hentet kontekst,
forsinkelse, kostnader, feil og tilbakemeldinger fra brukerne.

### Tillit og sikkerhet

Pålitelige agenter trenger mer enn en hjelpsom prompt. Bruk verktøy med færrest mulige privilegier,
menneskelig godkjenning for handlinger med stor innvirkning, sladding av data ved behov og logger eller
kvitteringer for handlinger som må kunne revideres.

## En gjennomgangsrutine på 15 minutter

Bruk denne rutinen etter hver leksjon:

1. **Oppsummer leksjonen i én setning.**
2. **Nevn den nye agentfunksjonen.** For eksempel: verktøybruk, informasjonsinnhenting,
   planlegging, minne, observerbarhet eller sikkerhet.
3. **Legg den til i demoen av kursassistenten.** Hva endres i demoen nå?
4. **Finn risikoen.** Hva kan gå galt hvis denne funksjonen misbrukes?
5. **Skriv ett testspørsmål.** Hvordan ville du sjekket at agenten oppfører seg godt?

## Rask selvtest

Prøv å svare på disse spørsmålene før du går videre:

1. Hva kan en agent gjøre på egen hånd som en vanlig chatbot ikke kan?
2. Hvilket verktøy trenger agenten din først, og hvorfor?
3. Hvilken kunnskapskilde bør ligge til grunn for agentens svar?
4. Hvilken kontekst bør inkluderes i neste modellkall?
5. Hva bør agenten huske, og hva bør den unngå å lagre?
6. Når bør agenten be om menneskelig godkjenning?
7. Hvilke logger, spor eller kvitteringer ville hjulpet deg med å feilsøke eller revidere agenten senere?

## Forslag til avsluttende øvelse

På slutten av kurset kan du bygge en liten agent som hjelper en elev med å finne fram i dette
repositoriet.

Minsteversjon:

- Ta imot et emne fra brukeren.
- Finn de mest relevante leksjonene.
- Oppsummer hva brukeren bør lese først.
- Foreslå én praktisk øvelse.
- Vis hvilke leksjonsfiler eller lenker som ble brukt.

Utvidet versjon:

- Husk elevens foretrukne programmeringsspråk.
- Bruk en enkel plan før du svarer.
- Legg til et selvkontrolltrinn før det endelige svaret.
- Loggfør verktøykall og hentede kilder.
- Be om bekreftelse før du starter oppgaver som innebærer nettleser- eller UI-automatisering.

Dette gir deg en liten, men realistisk måte å øve på verktøy, RAG, planlegging,
kontekst, minne, observerbarhet og tillit i ett prosjekt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->