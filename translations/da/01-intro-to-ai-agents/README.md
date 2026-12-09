[![Introduktion til AI-agenter](../../../translated_images/da/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

# Introduktion til AI-agenter og anvendelsesområder for agenter

Velkommen til kurset **AI-agenter for begyndere**! Dette kursus giver dig den grundlæggende viden — og fungerende kode fra den virkelige verden — så du kan begynde at bygge AI-agenter fra bunden.

Kom og sig hej i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — der er masser af kursister og AI-udviklere, som gerne svarer på spørgsmål.

Før vi går i gang med at bygge, skal vi sikre os, at vi faktisk forstår, hvad en AI-agent *er*, og hvornår det giver mening at bruge en.

---

## Introduktion

Denne lektion dækker:

- Hvad AI-agenter er, og hvilke forskellige typer der findes
- Hvilke typer opgaver AI-agenter er bedst egnede til
- De grundlæggende byggesten, du bruger, når du designer en agentbaseret løsning

## Læringsmål

Når du er færdig med denne lektion, bør du kunne:

- Forklare, hvad en AI-agent er, og hvordan den adskiller sig fra en almindelig AI-løsning
- Vide, hvornår du skal vælge en AI-agent (og hvornår du ikke skal)
- Skitsere et grundlæggende design af en agentbaseret løsning på et problem fra den virkelige verden

---

## Definition af AI-agenter og typer af AI-agenter

### Hvad er AI-agenter?

Her er en enkel måde at tænke på det:

> **AI-agenter er systemer, der gør det muligt for store sprogmodeller (LLM'er) faktisk at *gøre ting* — ved at give dem værktøjer og viden, så de kan handle i verden i stedet for blot at svare på prompts.**

Lad os udfolde det lidt:

- **System** — En AI-agent er ikke bare én ting. Den består af flere dele, der arbejder sammen. Grundlæggende har enhver agent tre komponenter:
  - **Miljø** — Det rum, agenten arbejder i. For en agent til rejsebestilling er det selve bookingplatformen.
  - **Sensorer** — Sådan aflæser agenten miljøets aktuelle tilstand. Vores rejseagent kan tjekke hoteltilgængelighed eller flypriser.
  - **Aktuatorer** — Sådan handler agenten. Rejseagenten kan booke et værelse, sende en bekræftelse eller annullere en reservation.

![Hvad er AI-agenter?](../../../translated_images/da/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Store sprogmodeller** — Agenter fandtes før LLM'er, men LLM'er er det, der gør moderne agenter så kraftfulde. De kan forstå naturligt sprog, ræsonnere om konteksten og omdanne en vag brugerforespørgsel til en konkret handlingsplan.

- **Udføre handlinger** — Uden et agentsystem genererer en LLM blot tekst. I et agentsystem kan LLM'en faktisk *udføre* trin — søge i en database, kalde en API, sende en besked.

- **Adgang til værktøjer** — Hvilke værktøjer agenten kan bruge, afhænger af (1) det miljø, den kører i, og (2) hvad udvikleren har valgt at give den. En rejseagent kan måske søge efter flyrejser, men ikke redigere kundeoplysninger — det hele afhænger af, hvad du kobler sammen.

- **Hukommelse + viden** — Agenter kan have korttidshukommelse (den aktuelle samtale) og langtidshukommelse (en kundedatabase, tidligere interaktioner). Rejseagenten kan måske "huske", at du foretrækker vinduespladser.

---

### De forskellige typer AI-agenter

Agenter er ikke alle bygget ens. Her er en oversigt over hovedtyperne med en rejsebestillingsagent som gennemgående eksempel:

| **Agenttype** | **Hvad den gør** | **Eksempel på rejseagent** |
|---|---|---|
| **Simple refleksagenter** | Følger hårdkodede regler — ingen hukommelse, ingen planlægning. | Modtager en klagemail → videresender den til kundeservice. Ikke andet. |
| **Modelbaserede refleksagenter** | Holder en intern model af verden og opdaterer den, når tingene ændrer sig. | Følger historiske flypriser og markerer ruter, der pludselig er dyre. |
| **Målbaserede agenter** | Har et mål for øje og finder ud af, hvordan det nås trin for trin. | Bestiller en hel rejse (fly, bil, hotel) fra din nuværende placering, så du kommer frem til din destination. |
| **Nyttebaserede agenter** | Finder ikke bare *en* løsning — men den *bedste* ved at afveje kompromiser. | Afvejer pris og bekvemmelighed for at finde den rejse, der scorer højest ud fra dine præferencer. |
| **Lærende agenter** | Bliver bedre med tiden ved at lære af feedback. | Tilpasser fremtidige bookinganbefalinger ud fra resultaterne af spørgeskemaer efter rejsen. |
| **Hierarkiske agenter** | En agent på højt niveau opdeler arbejdet i delopgaver og uddelegerer dem til agenter på lavere niveau. | En anmodning om at "annullere rejse" opdeles i: annullér fly, annullér hotel, annullér billeje — hver opgave håndteres af en underagent. |
| **Multiagentsystemer (MAS)** | Flere uafhængige agenter arbejder sammen (eller konkurrerer). | Samarbejde: separate agenter håndterer hoteller, fly og underholdning. Konkurrence: flere agenter konkurrerer om at fylde hotelværelser til den bedste pris. |

Microsoft-platforme klassificerer også agenter efter, hvem der styrer orkestreringen — logikken, der afgør, hvilket trin der sker som det næste. Disse platformvalg er adskilt fra de adfærdsbaserede typer ovenfor: din rejseassistent kan bruge Microsofts orkestrering eller din egen kode. Sammenlign mulighederne i [Microsofts agenttyper kort fortalt i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Hvornår skal man bruge AI-agenter?

Bare fordi du *kan* bruge en AI-agent, betyder det ikke, at du altid *bør*. Her er de situationer, hvor agenter virkelig gør en forskel:

![Hvornår skal man bruge AI-agenter?](../../../translated_images/da/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Åbne problemer** — Når trinnene til at løse et problem ikke kan forudprogrammeres. Du har brug for, at LLM'en finder vejen dynamisk.
- **Processer med flere trin** — Opgaver, der kræver brug af værktøjer over flere trin, ikke kun et enkelt opslag eller en enkelt generering.
- **Forbedring over tid** — Når du ønsker, at systemet bliver mere intelligent på baggrund af brugerfeedback eller signaler fra miljøet.

Vi går mere i dybden med, hvornår man skal (og *ikke* skal) bruge AI-agenter i lektionen **Opbygning af pålidelige AI-agenter** senere i kurset.

---

## Grundlæggende om agentbaserede løsninger

### Udvikling af agenter

Det første, du gør, når du bygger en agent, er at definere *hvad den kan gøre* — dens værktøjer, handlinger og adfærd.

I dette kursus bruger vi **Microsoft Foundry Agent Service** som vores primære platform. Den understøtter:

- Modeller fra udbydere som OpenAI, Mistral og Meta (Llama)
- Licenserede data fra udbydere som Tripadvisor
- Standardiserede OpenAPI 3.0-værktøjsdefinitioner

### Agentbaserede mønstre

Du kommunikerer med LLM'er gennem prompts. Med agenter kan du ikke altid udforme hver prompt manuelt — agenten skal kunne handle over mange trin. Det er her, **agentbaserede mønstre** kommer ind i billedet. De er genanvendelige strategier til at prompte og orkestrere LLM'er på en mere skalerbar og pålidelig måde.

Dette kursus er bygget op omkring de mest almindelige og nyttige agentbaserede mønstre.

### Agentbaserede frameworks

Agentbaserede frameworks giver udviklere færdige skabeloner, værktøjer og infrastruktur til at bygge agenter. De gør det nemmere at:

- Koble værktøjer og funktioner sammen
- Observere, hvad agenten foretager sig (og fejlfinde, når noget går galt)
- Samarbejde på tværs af flere agenter

I dette kursus fokuserer vi på **Microsoft Agent Framework (MAF)** til at bygge agenter, der er klar til produktion.

---

## Kodeeksempler

Før du kører Python-notebooken, skal du gennemføre [kursusopsætningen og loginkontrollerne](../00-course-setup/README.md#verify-your-setup). En personlig Microsoft-konto med adgang til Foundry-projektet er tilstrækkelig.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Har du spørgsmål?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at komme i kontakt med andre kursister, deltage i spørgetimer og få svar på dine spørgsmål om AI-agenter fra fællesskabet.


---

## Røgs test af denne agent (valgfrit)

Når du har lært at udrulle agenter i [lektion 16](../16-deploying-scalable-agents/README.md), kan du tilføje et hurtigt sundhedstjek efter udrulningen af denne lektions `TravelAgent` med det færdige katalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for at få oplysninger om, hvordan du kører det.

---

## Forrige lektion

[Kursusopsætning](../00-course-setup/README.md)

## Næste lektion

[Udforskning af agentbaserede frameworks](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->