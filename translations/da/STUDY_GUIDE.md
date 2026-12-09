# AI-agenter for begyndere - studieguide

Brug denne guide som en praktisk ledsager, mens du gennemfører kurset. Den er
ikke tænkt som en erstatning for lektionerne. Den hjælper dig med at vælge, hvor du skal starte, hvad du skal
se efter i hver lektion, og hvordan du kan samle idéerne i en lille fungerende agent
demo.

Hvis det er første gang, du er her, så start enkelt:

1. Læs [kursusopsætningen](./00-course-setup/README.md).
2. Gennemfør lektion 01-06 i rækkefølge.
3. Hav en lille demoidé i tankerne, mens du lærer.
4. Spørg efter hver lektion: "Hvad kan min agent nu, som den ikke kunne
   før?"

## En enkel demo at have i tankerne

En god måde at lære om agenter på er at følge én demoidé gennem kurset.

Eksempel på en demo: **en kursushjælpeagent**.

Brugeren spørger:

> "Jeg vil gerne lære, hvordan agenter bruger værktøjer. Find de rigtige lektioner, opsummer, hvad
> jeg bør læse først, og giv mig en kort øvelsesopgave."

En almindelig chatbot kan svare ud fra det, den allerede ved. En agent kan mere:

1. **Læse eller søge i kursusfiler** for at finde de rigtige lektioner.
2. **Bruge værktøjer** til at hente links til lektioner, eksempler eller supplerende materiale.
3. **Planlægge** et kort læringsforløb i stedet for at give ét langt svar.
4. **Bruge kontekst** fra den aktuelle samtale til at holde fokus på den lærendes
   mål.
5. **Huske nyttige præferencer** hvis applikationen understøtter hukommelse.
6. **Vise spor, kildehenvisninger eller logfiler** så brugeren kan forstå, hvad der skete.
7. **Anvende sikkerhedsforanstaltninger** før den udfører risikable handlinger eller bruger følsomme data.

Vend tilbage til denne demo, mens du gennemgår hver lektion, og spørg: Hvilken ny funktion
ville denne lektion tilføje?

## Det, du arbejder hen imod

Ved kursets afslutning bør du kunne forklare og bygge agentsystemer,
der kombinerer disse dele:

| Del | Forklaret enkelt | I demoen |
|------|------------------------|-------------|
| Model | Den ræsonnementsmotor, der fortolker brugerens anmodning | Forstår, at den lærende ønsker lektioner om brug af værktøjer |
| Værktøjer | Funktioner, API'er, filer, browsere eller tjenester, som agenten kan bruge | Søger i repoet eller henter indhold fra lektioner |
| Viden | Dokumenter eller data, der bruges som grundlag for svaret | Kursets README-filer og lektionsmateriale |
| Kontekst | Information, der medtages i det næste modelkald | Brugerens mål og resultaterne fra værktøjerne |
| Hukommelse | Information gemt til senere brug | Den lærende foretrækker praktiske Python-eksempler |
| Planlægning | Opdeling af et større mål i mindre trin | Find lektioner, opsummer dem, foreslå øvelser |
| Orkestrering | Fordeling af arbejde mellem værktøjer, trin eller agenter | En planlægger kalder et søgeværktøj og derefter et opsummeringsværktøj |
| Tillid | Sikkerhed, evaluering og observerbarhed | Logger værktøjskald og spørger før handlinger med store konsekvenser |

## Modeller, udbydere og login

De fleste Python-eksempler til skyen bruger **Microsoft Agent Framework (MAF)** med
`FoundryChatClient` og en modeldeployment i et **Microsoft Foundry** -projekt.
Agentkoden og værktøjerne kører i din applikation eller notebook-kerne; et kald til
`as_agent()` opretter ikke en gemt Foundry-agent. Nogle få lektioner kalder Azure
OpenAI direkte via Responses API, mens lektion 17 kører lokalt med
Foundry Local. Følg forudsætningerne i hver lektion og [kursusopsætningen](./00-course-setup/README.md).

For Foundry skal du logge ind med `az login` i samme miljø som din Jupyter
kerne. En personlig Microsoft-konto med et Azure-abonnement understøttes;
du behøver ikke en arbejds- eller skolekonto eller en ny lejer. Foundry-projektet
skal være i den valgte lejer og det valgte abonnement, og den bruger, der er logget ind, skal have
rollen **Foundry User** på projektet (tidligere **Azure AI User**) eller tilsvarende rettigheder på
dataplanet. Kursusopsætningen forklarer valg af lejer, valgfri
`AZURE_TENANT_ID`, rolletildeling og kontrol af opsætningen.

Kurset fastlåser sine centrale SDK-afhængigheder i [`requirements.txt`](../../requirements.txt).
Nogle lektioner har særskilte forudsætninger. Arbejdsforløbet i lektion 11
demonstrerer for eksempel samarbejde i samme proces og kræver ikke A2A SDK; installer
de særskilt fastlåste [valgfrie A2A-krav](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
kun ved forbindelse til en ekstern A2A-agent.

Vælg en udbyder ud fra lektionen og dit miljø:

- **Microsoft Foundry** — den primære skyløsning til agent-framework-notebooks.
- **Azure OpenAI** — bruges direkte af visse eksempler; indstillingerne for endpoint og deployment
  er adskilt fra Foundry-projektets indstillinger.
- **Foundry Local** — kører modeller på enheden via en OpenAI-kompatibel API
  uden et skyprojekt. Se [kursusopsætningen](./00-course-setup/README.md).
- **MiniMax** — en valgfri OpenAI-kompatibel udbyder til udvalgte eksempler.

Kursets eksempler bruger ikke længere GitHub Models, som blev udfaset i juli 2026 og
ikke understøtter Responses API. Ældre versionsnoter kan stadig omtale
migreringen.

For at sammenligne **Foundry-promptagenter**, **hostede agenter**, og det valgfrie
**Microsoft Copilot harness** runtime-miljø skal du starte med [oversigten over agenttyper
i lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness er et valg af runtime-miljø for en promptagent, ikke en separat agenttype;
det er fortsat en forhåndsversion og anbefales ikke til produktionsarbejdsbelastninger.

## Vælg din læringsvej

Du kan tage hele kurset i rækkefølge eller springe til en læringsvej baseret på det, du vil
bygge.

| Hvis dit mål er at... | Start med | Studér derefter |
|-----------------------|------------|------------|
| Forstå, hvad agenter er | 01, 02, 03 | 04, 05, 06 |
| Bygge en agent, der bruger værktøjer | 04 | 05, 07, 14 |
| Bygge en RAG-baseret agent | 05 | 04, 06, 12 |
| Designe arbejdsforløb med flere trin | 07 | 08, 09, 14 |
| Forstå multiagentsystemer | 08 | 07, 09, 11 |
| Forberede agenter til produktion | 06, 10 | 12, 13, 16, 18 |
| Udrulle og skalere agenter på Foundry | 10, 16 | 06, 13, 18 |
| Bygge lokale / offline-first-agenter | 17 | 04, 05, 11 |
| Udforske protokoller og browserautomatisering | 11, 15 | 10, 18 |

Tip: Hvis agenter er nye for dig, så spring ikke lektion 01-06 over. De giver dig det
ordforråd, du får brug for i resten af kurset.

## Guide til hver lektion

| Lektion | Det lærer du | Prøv dette efter lektionen |
|--------|----------------|---------------------------|
| [01 - Introduktion til AI-agenter](./01-intro-to-ai-agents/README.md) | Hvad der adskiller en agent fra en simpel chatbot. | Forklar din demoidé som en agent, ikke blot en chatapp. |
| [02 - Agentiske frameworks](./02-explore-agentic-frameworks/README.md) | Hvordan frameworks hjælper med modeller, værktøjer, tilstand og arbejdsforløb, samt forskellene mellem Microsoft-agenttyper. | Vælg, om din demo har brug for en agent i samme proces, en gemt promptagent, forhåndsversionen af harness-runtime-miljøet eller en hostet agent. |
| [03 - Agentiske designmønstre](./03-agentic-design-patterns/README.md) | Almindelige mønstre til design af agentadfærd. | Skitser brugerrejsen, før du skriver kode. |
| [04 - Brug af værktøjer](./04-tool-use/README.md) | Hvordan agenter kalder værktøjer for at hente data eller udføre handlinger. | Definer ét værktøj, som din demoagent ville have brug for. |
| [05 - Agentisk RAG](./05-agentic-rag/README.md) | Hvordan informationssøgning forankrer agentens svar i dokumenter eller data. | Beslut, hvilken videnskilde din demo skal søge i. |
| [06 - Troværdige agenter](./06-building-trustworthy-agents/README.md) | Hvordan man tilføjer sikkerhedsforanstaltninger, tilsyn og mere sikker adfærd. | Tilføj én regel for, hvornår agenten først skal spørge brugeren. |
| [07 - Design af planlægning](./07-planning-design/README.md) | Hvordan agenter opdeler større mål i mindre trin. | Skriv en plan med tre trin til din demoanmodning. |
| [08 - Multiagentdesign](./08-multi-agent/README.md) | Hvordan sekventielle afhængigheder og samtidige fan-out-/fan-in-arbejdsforløb koordinerer specialiserede agenter. | Beslut, om agenterne kan arbejde uafhængigt, eller om én skal modtage en andens output. |
| [09 - Metakognition](./09-metacognition/README.md) | Hvordan agenter kan gennemgå og forbedre deres eget output. | Tilføj en afsluttende selvkontrol, før agenten svarer. |
| [10 - AI-agenter i produktion](./10-ai-agents-production/README.md) | Hvad der ændrer sig, når en agent går fra demo til produktion. | Angiv, hvad du ville overvåge: kvalitet, omkostninger, svartid og fejl. |
| [11 - Agentiske protokoller](./11-agentic-protocols/README.md) | Hvordan MCP, A2A og NLWeb forbinder agenter med værktøjer, data og andre agenter. MCP-eksemplerne bruger den aktuelle 2.x Python SDK; notebookens arbejdsforløb foregår i samme proces, og eksterne A2A-afhængigheder er valgfrie. | Identificer, hvor en standardprotokol kan forenkle integrationen, og skeln mellem lokalt samarbejde og ekstern A2A-kommunikation. |
| [12 - Kontekstteknik](./12-context-engineering/README.md) | Hvordan man udvælger, beskærer, isolerer og håndterer kontekst. | Beslut, hvad der hører til i prompten, og hvad der skal udelades. |
| [13 - Agenthukommelse](./13-agent-memory/README.md) | Hvordan agenter kan gemme nyttig information på tværs af interaktioner. | Vælg én ufølsom præference, som din demo kan huske. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Frameworkspecifikke byggesten til agenter og arbejdsforløb samt hosting af LangChain/LangGraph-agenter på Microsoft Foundry. | Knyt trinene i din demo til frameworkets begreber. |
| [15 - Agenter til computerbrug](./15-browser-use/README.md) | Hvordan agenter kan interagere med browsere eller brugergrænseflader, herunder eksempler fra virkeligheden som Microsoft Project Opal. | Vælg én browseropgave, der stadig bør kræve brugerens bekræftelse. |
| [16 - Udrulning af skalerbare agenter](./16-deploying-scalable-agents/README.md) | Hvordan man tager en agent fra prototype til en skalerbar, observerbar produktionsudrulning på Microsoft Foundry (hostede agenter, modelrouting, caching, evalueringskrav, røgtests). | Angiv de produktionshensyn, din demo stadig skal tage højde for: hosting, routing, omkostninger og evaluering. |
| [17 - Oprettelse af lokale AI-agenter](./17-creating-local-ai-agents/README.md) | Hvordan man bygger lokale agenter, der kører udelukkende på din egen maskine med Foundry Local og Qwen (lokale værktøjer, lokal RAG, lokal MCP). | Beslut, hvilke dele af din demo der skal forblive private og køre lokalt. |
| [18 - Sikring af AI-agenter](./18-securing-ai-agents/README.md) | Hvordan man gør agenthandlinger lettere at revidere og manipulering lettere at opdage. | Beslut, hvilke handlinger i din demo der skal logges eller udstedes kvitteringer for. |

## Validering af udrullede agenter med røgtests

Når du udruller en agent (lektion 16), er en **røgtest** den billigste første
kontrol af, at den udrullede agent faktisk svarer. Dette repo indeholder klar-til-brug-
kataloger under [tests/](./tests/README.md) til de agenter, der kan udrulles i lektion
01, 04, 05 og 16, koblet til GitHub
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) Action
. Kør dem fra fanen **Actions** efter at have udrullet lektionens agent.
Røgtests er en første kontrol — offline- og onlineevaluering (lektion 10 og 16)
fortæller dig, hvor *god* agenten er.

## Centrale idéer forklaret for begyndere

### Værktøjer

Et værktøj er noget, agenten kan kalde for at udføre arbejde uden for modellen. Et godt værktøj
har et tydeligt navn, en afgrænset opgave, typede input, forudsigeligt output og en sikker måde
at håndtere fejl på.

I demoen med kursushjælpeagenten kunne et værktøj være:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG og viden

RAG hjælper agenten med at svare ud fra kildemateriale i stedet for at gætte. I dette
kursus kunne kildematerialet være lektionernes README-filer, kodeeksempler eller eksterne
ressourcer, der linkes til fra lektionerne.

Brug RAG, når svaret skal være forankret i dokumenter, data eller aktuelle
projektfiler.

### Planlægning

Planlægning er nyttig, når anmodningen omfatter mere end ét trin. Hold planer korte og
tilstrækkeligt synlige til, at en udvikler eller bruger kan gennemgå dem.

For demoen kunne en plan være:

1. Find lektioner om brug af værktøjer.
2. Opsummer de mest relevante lektioner.
3. Anbefal én øvelsesopgave.

### Kontekst

Kontekst er det, modellen ser lige nu. For lidt kontekst kan få agenten til at
overse vigtige detaljer. For meget kontekst kan gøre agenten langsommere, dyrere
eller lettere at forvirre.

God kontekstteknik betyder at vælge den rigtige information til det næste
modelkald.

### Hukommelse

Hukommelse er information, der er gemt til senere. Gem ikke alt. Gem kun information,
når den er nyttig, sikker og nem at opdatere eller slette.

Det kan for eksempel være nyttigt at huske, at "den lærende foretrækker Python-eksempler".
At huske følsomme personoplysninger er som regel ikke.

### Evaluering og observerbarhed

Evaluering spørger: gjorde agenten det rigtige?

Observerbarhed spørger: kan vi se, hvordan det skete?

For agenter i produktion skal du holde styr på modelkald, værktøjskald, hentet kontekst,
latenstid, omkostninger, fejl og brugerfeedback.

### Tillid og sikkerhed

Pålidelige agenter har brug for mere end en hjælpsom prompt. Brug værktøjer med mindst mulige privilegier,
menneskelig godkendelse af handlinger med stor indvirkning, redigering af data efter behov samt logfiler eller
kvitteringer for handlinger, der skal kunne revideres.

## En 15-minutters gennemgangsrutine

Brug denne rutine efter hver lektion:

1. **Opsummér lektionen i én sætning.**
2. **Navngiv den nye agentfunktion.** For eksempel: værktøjsbrug, informationssøgning,
   planlægning, hukommelse, observerbarhed eller sikkerhed.
3. **Føj den til kursushjælperens demo.** Hvad ændrer sig nu i demoen?
4. **Find risikoen.** Hvad kan gå galt, hvis denne funktion misbruges?
5. **Skriv ét testspørgsmål.** Hvordan ville du kontrollere, at agenten opfører sig hensigtsmæssigt?

## Hurtig selvevaluering

Prøv at besvare disse spørgsmål, inden du går videre:

1. Hvad kan en agent gøre, som en almindelig chatbot ikke selv kan?
2. Hvilket værktøj har din agent brug for først, og hvorfor?
3. Hvilken videnskilde bør danne grundlag for agentens svar?
4. Hvilken kontekst bør medtages i det næste modelkald?
5. Hvad bør agenten huske, og hvad bør den undgå at gemme?
6. Hvornår bør agenten bede om menneskelig godkendelse?
7. Hvilke logfiler, spor eller kvitteringer ville hjælpe dig med senere at fejlfinde eller revidere agenten?

## Forslag til afsluttende øvelse

Når kurset er slut, skal du bygge en lille agent, der hjælper en kursist med at navigere i dette
repository.

Minimumsversion:

- Modtag et emne fra brugeren.
- Find de mest relevante lektioner.
- Opsummér, hvad man bør læse først.
- Foreslå én praktisk øvelse.
- Vis, hvilke lektionsfiler eller links der blev brugt.

Udvidet version:

- Husk kursistens foretrukne programmeringssprog.
- Brug en enkel plan, inden du svarer.
- Tilføj et selvtjek før det endelige svar.
- Log værktøjskald og hentede kilder.
- Bed om bekræftelse, før du åbner browseren eller udfører UI-automatiseringsopgaver.

Dette giver dig en lille, men realistisk måde at øve værktøjer, RAG, planlægning,
kontekst, hukommelse, observerbarhed og tillid på i ét projekt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->