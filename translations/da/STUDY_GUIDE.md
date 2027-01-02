# AI-agenter for begyndere - studievejledning

Brug denne vejledning som en praktisk ledsager, mens du arbejder dig gennem kurset. Den er
ikke tænkt som en erstatning for lektionerne. Den hjælper dig med at beslutte, hvor du skal starte, hvad du skal
se efter i hver lektion, og hvordan du kan samle idéerne i en lille fungerende agentdemo
.

Hvis det er første gang, du er her, så start enkelt:

1. Læs [Kursusopsætning](./00-course-setup/README.md).
2. Gennemfør lektion 01-06 i rækkefølge.
3. Hav én lille demoidé i tankerne, mens du lærer.
4. Spørg efter hver lektion: "Hvad kan min agent nu, som den ikke kunne
   før?"

## En enkel demo at have i tankerne

En god måde at lære om agenter på er at følge én demoidé gennem kurset.

Eksempel på en demo: **en kursushjælperagent**.

Brugeren spørger:

> "Jeg vil gerne lære, hvordan agenter bruger værktøjer. Find de relevante lektioner, opsummér, hvad
> jeg bør læse først, og giv mig en kort øveopgave."

En almindelig chatbot kan svare ud fra det, den allerede ved. En agent kan mere:

1. **Læse eller søge i kursusfiler** for at finde de relevante lektioner.
2. **Bruge værktøjer** til at hente lektionslinks, eksempler eller supplerende materiale.
3. **Planlægge** et kort læringsforløb i stedet for at give ét langt svar.
4. **Bruge kontekst** fra den aktuelle samtale til at holde fokus på kursistens
   mål.
5. **Huske nyttige præferencer** hvis applikationen understøtter hukommelse.
6. **Vise spor, kildehenvisninger eller logfiler** så brugeren kan forstå, hvad der skete.
7. **Anvende sikkerhedsforanstaltninger** før den udfører risikable handlinger eller bruger følsomme data.

Vend tilbage til denne demo, mens du arbejder med hver lektion, og spørg: Hvilken ny funktion
ville denne lektion tilføje?

## Det, du arbejder hen imod

Ved kursets afslutning bør du kunne forklare og bygge agentsystemer,
der kombinerer disse dele:

| Del | Forklaring i almindeligt sprog | I demoen |
|------|------------------------|-------------|
| Model | Den ræsonneringsmotor, der fortolker brugerens anmodning | Forstår, at kursisten ønsker lektioner om brug af værktøjer |
| Værktøjer | Funktioner, API'er, filer, browsere eller tjenester, som agenten kan bruge | Søger i repositoriet eller henter lektionsindhold |
| Viden | Dokumenter eller data, der bruges som grundlag for svaret | Kursets README-filer og lektionsmateriale |
| Kontekst | Oplysninger, der indgår i det næste modelkald | Brugerens mål og resultaterne fra værktøjerne |
| Hukommelse | Oplysninger, der gemmes til senere brug | Kursisten foretrækker praktiske Python-eksempler |
| Planlægning | Opdeling af et større mål i mindre trin | Find lektioner, opsummér dem, og foreslå øvelser |
| Orkestrering | Fordeling af arbejde mellem værktøjer, trin eller agenter | En planlægger kalder et søgeværktøj og derefter en opsummeringsagent |
| Tillid | Sikkerhed, evaluering og observerbarhed | Logger værktøjskald og spørger før handlinger med stor konsekvens |

## Modeller, udbydere og login

De fleste Python-eksempler i skyen bruger **Microsoft Agent Framework (MAF)** med
`FoundryChatClient` og en modeldeployment i et **Microsoft Foundry** -projekt.
Agentkoden og værktøjerne kører i din applikation eller notebook-kerne; et kald til
`as_agent()` opretter ikke en gemt Foundry-agent. Nogle få lektioner kalder Azure
OpenAI direkte gennem Responses API, mens lektion 17 kører lokalt med
Foundry Local. Følg forudsætningerne i hver lektion og [Kursusopsætning](./00-course-setup/README.md).

For Foundry skal du logge ind med `az login` i samme miljø som din Jupyter-
kerne. En personlig Microsoft-konto med et Azure-abonnement understøttes;
du behøver ikke en arbejds- eller skolekonto eller en ny tenant. Foundry-projektet
skal være i den valgte tenant og det valgte abonnement, og den bruger, der er logget ind, skal have
rollen **Foundry User** på projektet (tidligere **Azure AI User**) eller tilsvarende
tilladelser på dataplanet. Kursusopsætning forklarer valg af tenant, valgfri
`AZURE_TENANT_ID`, rolletildeling og verificering af opsætningen.

Kurset fastlåser sine centrale SDK-afhængigheder i [`requirements.txt`](../../requirements.txt).
Nogle lektioner har særskilte forudsætninger. For eksempel demonstrerer arbejdsgangen i lektion 11
samarbejde inden for samme proces og kræver ikke A2A SDK; installér
de separat fastlåste [valgfrie A2A-afhængigheder](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
kun ved forbindelse til en ekstern A2A-agent.

Vælg en udbyder ud fra lektionen og dit miljø:

- **Microsoft Foundry** — den primære skyløsning til agent-framework-notebooks.
- **Azure OpenAI** — bruges direkte af bestemte eksempler; indstillingerne for endpoint og deployment
  er adskilt fra indstillingerne for Foundry-projektet.
- **Foundry Local** — kører modeller på enheden gennem et OpenAI-kompatibelt API,
  uden et skyprojekt. Se [Kursusopsætning](./00-course-setup/README.md).
- **MiniMax** — en valgfri OpenAI-kompatibel udbyder til udvalgte eksempler.

Kursets eksempler bruger ikke længere GitHub Models, som blev udfaset i juli 2026 og
ikke understøtter Responses API. Tidligere udgivelsesnoter kan stadig nævne
migreringen.

For at sammenligne **Foundry-promptagenter**, **hostede agenter**, og den valgfrie
**Microsoft Copilot harness** -runtime, start med [oversigten over agenttyper
i lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness er et runtime-valg for en promptagent, ikke en separat agenttype;
det er stadig en prøveversion og anbefales ikke til produktionsarbejdsbelastninger.

## Vælg dit læringsforløb

Du kan tage hele kurset i rækkefølge eller vælge et forløb ud fra, hvad du vil
bygge.

| Hvis dit mål er at... | Start med | Studér derefter |
|-----------------------|------------|------------|
| Forstå, hvad agenter er | 01, 02, 03 | 04, 05, 06 |
| Bygge en agent, der bruger værktøjer | 04 | 05, 07, 14 |
| Bygge en RAG-baseret agent | 05 | 04, 06, 12 |
| Designe arbejdsgange med flere trin | 07 | 08, 09, 14 |
| Forstå multiagentsystemer | 08 | 07, 09, 11 |
| Klargøre agenter til produktion | 06, 10 | 12, 13, 16, 18 |
| Deployere og skalere agenter på Foundry | 10, 16 | 06, 13, 18 |
| Bygge lokale / offline-first-agenter | 17 | 04, 05, 11 |
| Udforske protokoller og browserautomatisering | 11, 15 | 10, 18 |

Tip: Hvis du er ny inden for agenter, så spring ikke lektion 01-06 over. De giver dig det
ordforråd, du får brug for resten af kurset.

## Gennemgang af lektionerne

| Lektion | Det lærer du | Prøv dette efter lektionen |
|--------|----------------|---------------------------|
| [01 - Introduktion til AI-agenter](./01-intro-to-ai-agents/README.md) | Hvad der adskiller en agent fra en almindelig chatbot. | Forklar din demoidé som en agent, ikke blot en chatapp. |
| [02 - Agentiske frameworks](./02-explore-agentic-frameworks/README.md) | Hvordan frameworks hjælper med modeller, værktøjer, tilstand og arbejdsgange, samt forskellene mellem Microsofts agenttyper. | Vælg, om din demo har brug for en agent i samme proces, en gemt promptagent, harness-runtime i prøveversion eller en hostet agent. |
| [03 - Agentiske designmønstre](./03-agentic-design-patterns/README.md) | Almindelige mønstre til design af agenters adfærd. | Skitser brugerrejsen, før du skriver kode. |
| [04 - Brug af værktøjer](./04-tool-use/README.md) | Hvordan agenter kalder værktøjer for at hente data eller udføre handlinger. | Definér et værktøj, som din demoagent ville have brug for. |
| [05 - Agentisk RAG](./05-agentic-rag/README.md) | Hvordan retrieval forankrer agentens svar i dokumenter eller data. | Beslut, hvilken videnskilde din demo skal søge i. |
| [06 - Pålidelige agenter](./06-building-trustworthy-agents/README.md) | Hvordan man tilføjer sikkerhedsforanstaltninger, tilsyn og sikrere adfærd. | Tilføj én regel for, hvornår agenten først skal spørge brugeren. |
| [07 - Design af planlægning](./07-planning-design/README.md) | Hvordan agenter opdeler større mål i mindre trin. | Skriv en plan i tre trin for din demoanmodning. |
| [08 - Multiagentdesign](./08-multi-agent/README.md) | Hvordan sekventielle afhængigheder og samtidige fan-out/fan-in-arbejdsgange koordinerer specialiserede agenter. | Beslut, om agenterne kan arbejde uafhængigt, eller om én skal modtage en andens output. |
| [09 - Metakognition](./09-metacognition/README.md) | Hvordan agenter kan gennemgå og forbedre deres eget output. | Tilføj et afsluttende selvtjek, før agenten svarer. |
| [10 - AI-agenter i produktion](./10-ai-agents-production/README.md) | Hvad der ændrer sig, når en agent går fra demo til produktion. | Angiv, hvad du ville overvåge: kvalitet, omkostninger, latenstid og fejl. |
| [11 - Agentiske protokoller](./11-agentic-protocols/README.md) | Hvordan MCP, A2A og NLWeb forbinder agenter med værktøjer, data og andre agenter. MCP-eksemplerne bruger det aktuelle 2.x Python SDK; notebookens arbejdsgang foregår i samme proces, og eksterne A2A-afhængigheder er valgfrie. | Find ud af, hvor en standardprotokol kan forenkle integrationen, og skeln mellem lokalt samarbejde og ekstern A2A-kommunikation. |
| [12 - Kontekstdesign](./12-context-engineering/README.md) | Hvordan man udvælger, reducerer, isolerer og håndterer kontekst. | Beslut, hvad der hører til i prompten, og hvad der skal udelades. |
| [13 - Agenthukommelse](./13-agent-memory/README.md) | Hvordan agenter kan gemme nyttige oplysninger på tværs af interaktioner. | Vælg én ufølsom præference, som din demo kan huske. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Frameworkspecifikke byggesten til agenter og arbejdsgange samt hosting af LangChain/LangGraph-agenter på Microsoft Foundry. | Knyt trinnene i din demo til frameworkets begreber. |
| [15 - Agenter, der bruger computere](./15-browser-use/README.md) | Hvordan agenter kan interagere med browsere eller brugergrænseflader, herunder eksempler fra virkeligheden som Microsoft Project Opal. | Vælg en browseropgave, der fortsat bør kræve brugerens bekræftelse. |
| [16 - Deployment af skalerbare agenter](./16-deploying-scalable-agents/README.md) | Hvordan man tager en agent fra prototype til en skalerbar, observerbar produktionsdeployment på Microsoft Foundry (hostede agenter, modelrouting, caching, evalueringskrav, røgtests). | Angiv, hvilke produktionshensyn din demo stadig skal tage: hosting, routing, omkostninger og evaluering. |
| [17 - Oprettelse af lokale AI-agenter](./17-creating-local-ai-agents/README.md) | Hvordan man bygger local-first-agenter, der kører udelukkende på din egen maskine med Foundry Local og Qwen (lokale værktøjer, lokal RAG, lokal MCP). | Beslut, hvilke dele af din demo der skal forblive private og køre lokalt. |
| [18 - Sikring af AI-agenter](./18-securing-ai-agents/README.md) | Hvordan man gør agenters handlinger lettere at revidere og tegn på manipulation lettere at opdage. | Beslut, hvilke handlinger i din demo der skal logges eller udstedes kvitteringer for. |

## Validering af deployerede agenter med røgtests

Når du deployerer en agent (lektion 16), er en **røgtest** den billigste første
kontrol af, om deploymenten faktisk svarer. Dette repositorium indeholder kørselsklare
kataloger under [tests/](./tests/README.md) til de deployerbare agenter i lektion
01, 04, 05 og 16, koblet til
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Kør dem fra fanen **Actions** efter deployment af lektionens agent.
Røgtests er en første kontrol — offline- og onlineevaluering (lektion 10 og 16)
fortæller dig, hvor *god* agenten er.

## Centrale begreber forklaret for begyndere

### Værktøjer

Et værktøj er noget, agenten kan kalde for at udføre arbejde uden for modellen. Et godt værktøj
har et tydeligt navn, en afgrænset opgave, typede input, forudsigeligt output og en sikker måde
at håndtere fejl på.

I demoen med kursushjælperen kunne et værktøj være:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG og viden

RAG hjælper agenten med at svare ud fra kildemateriale i stedet for at gætte. I dette
kursus kan kildematerialet være lektionernes README-filer, kodeeksempler eller eksterne
ressourcer, der linkes til fra lektionerne.

Brug RAG, når svaret skal være forankret i dokumenter, data eller aktuelle
projektfiler.

### Planlægning

Planlægning er nyttig, når en anmodning har mere end ét trin. Hold planer korte og
tilstrækkeligt synlige til, at en udvikler eller bruger kan gennemgå dem.

For demoen kunne en plan være:

1. Find lektioner om brug af værktøjer.
2. Opsummér de mest relevante lektioner.
3. Anbefal en øveopgave.

### Kontekst

Kontekst er det, modellen ser lige nu. For lidt kontekst kan få agenten til at
overse vigtige detaljer. For meget kontekst kan gøre agenten langsommere, dyrere
eller lettere at forvirre.

Godt kontekstdesign betyder, at man vælger de rigtige oplysninger til det næste model-
kald.

### Hukommelse

Hukommelse er oplysninger, der gemmes til senere. Gem ikke alt. Gem kun oplysninger,
når de er nyttige, sikre og lette at opdatere eller slette.

Det kan for eksempel være nyttigt at huske, at "kursisten foretrækker Python-eksempler".
Det er som regel ikke nødvendigt at huske følsomme personoplysninger.

### Evaluering og observerbarhed

Evaluering spørger: Gjorde agenten det rigtige?

Observerbarhed spørger: Kan vi se, hvordan det skete?

For agenter i produktion skal du holde styr på modelkald, værktøjskald, hentet kontekst,
latenstid, omkostninger, fejl og brugerfeedback.

### Tillid og sikkerhed

Pålidelige agenter kræver mere end en hjælpsom prompt. Brug værktøjer med færrest mulige rettigheder,
kræv menneskelig godkendelse af handlinger med stor indvirkning, redigér data efter behov, og før logfiler eller
kvitteringer for handlinger, der skal kunne revideres.

## En 15-minutters gennemgangsrutine

Brug denne rutine efter hver lektion:

1. **Opsummér lektionen i én sætning.**
2. **Navngiv den nye agentfunktion.** For eksempel: brug af værktøjer, informationssøgning,
   planlægning, hukommelse, observerbarhed eller sikkerhed.
3. **Føj den til demonstrationen af kursushjælperen.** Hvad ændrer sig nu i demonstrationen?
4. **Find risikoen.** Hvad kan gå galt, hvis denne funktion misbruges?
5. **Skriv ét testspørgsmål.** Hvordan ville du kontrollere, at agenten opfører sig godt?

## Hurtig selvtest

Prøv at besvare disse spørgsmål, før du går videre:

1. Hvad kan en agent gøre på egen hånd, som en almindelig chatbot ikke kan?
2. Hvilket værktøj har din agent først brug for, og hvorfor?
3. Hvilken videnskilde bør danne grundlag for agentens svar?
4. Hvilken kontekst bør medtages i det næste modelkald?
5. Hvad bør agenten huske, og hvad bør den undgå at gemme?
6. Hvornår bør agenten bede om menneskelig godkendelse?
7. Hvilke logfiler, spor eller kvitteringer vil senere hjælpe dig med at fejlfinde eller revidere agenten?

## Forslag til afsluttende projektøvelse

Ved kursets afslutning skal du bygge en lille agent, der hjælper en kursist med at navigere i dette
repository.

Minimumsversion:

- Modtag et emne fra brugeren.
- Find de mest relevante lektioner.
- Opsummér, hvad man bør læse først.
- Foreslå én praktisk øvelse.
- Vis, hvilke lektionsfiler eller links der blev brugt.

Udvidet version:

- Husk kursistens foretrukne programmeringssprog.
- Lav en enkel plan, før du svarer.
- Tilføj et selvkontroltrin, før det endelige svar gives.
- Log værktøjskald og hentede kilder.
- Bed om bekræftelse, før browser- eller UI-automatiseringsopgaver udføres.

Det giver dig en lille, men realistisk måde at øve værktøjer, RAG, planlægning,
kontekst, hukommelse, observerbarhed og tillid på i ét projekt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->