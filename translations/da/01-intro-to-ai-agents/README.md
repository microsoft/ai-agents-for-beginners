[![Introduktion til AI-agenter](../../../translated_images/da/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

# Introduktion til AI-agenter og anvendelsesområder for agenter

Velkommen til **AI Agents for Beginners** kurset! Dette kursus giver dig den grundlæggende viden — og fungerende kode i praksis — til at komme i gang med at bygge AI-agenter fra bunden.

Kom og sig hej i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — her er masser af kursister og AI-udviklere, som gerne besvarer spørgsmål.

Før vi går i gang med at bygge, så lad os sikre os, at vi faktisk forstår, hvad en AI-agent *er* og hvornår det giver mening at bruge en.

---

## Introduktion

Denne lektion gennemgår:

- Hvad AI-agenter er, og hvilke forskellige typer der findes
- Hvilke slags opgaver AI-agenter er bedst egnede til
- De grundlæggende byggesten, du skal bruge, når du designer en agentbaseret løsning

## Læringsmål

Når du er færdig med denne lektion, bør du kunne:

- Forklare, hvad en AI-agent er, og hvordan den adskiller sig fra en almindelig AI-løsning
- Vide, hvornår du skal vælge en AI-agent (og hvornår du ikke skal)
- Skitsere et grundlæggende design af en agentbaseret løsning på et problem fra den virkelige verden

---

## Definition af AI-agenter og typer af AI-agenter

### Hvad er AI-agenter?

Her er en enkel måde at anskue det på:

> **AI-agenter er systemer, der lader store sprogmodeller (LLM'er) faktisk *gøre ting* — ved at give dem værktøjer og viden, så de kan handle i verden i stedet for blot at svare på prompts.**

Lad os udfolde det lidt:

- **System** — En AI-agent er ikke bare én ting. Den består af en samling dele, der arbejder sammen. Grundlæggende har alle agenter tre dele:
  - **Miljø** — Det område, agenten arbejder i. For en rejsebestillingsagent ville det være selve bookingplatformen.
  - **Sensorer** — Sådan aflæser agenten miljøets aktuelle tilstand. Vores rejseagent kan for eksempel tjekke hoteltilgængelighed eller flypriser.
  - **Aktuatorer** — Sådan handler agenten. Rejseagenten kan for eksempel booke et værelse, sende en bekræftelse eller annullere en reservation.

![Hvad er AI-agenter?](../../../translated_images/da/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Store sprogmodeller** — Agenter fandtes før LLM'er, men det er LLM'er, der gør moderne agenter så kraftfulde. De kan forstå naturligt sprog, ræsonnere ud fra konteksten og omsætte en vag brugerforespørgsel til en konkret handlingsplan.

- **Udføre handlinger** — Uden et agentsystem genererer en LLM bare tekst. I et agentsystem kan LLM'en faktisk *udføre* trin — søge i en database, kalde et API eller sende en besked.

- **Adgang til værktøjer** — Hvilke værktøjer agenten kan bruge, afhænger af (1) det miljø, den kører i, og af (2) hvad udvikleren har valgt at give den. En rejseagent kan måske søge efter fly, men ikke redigere kundeoplysninger — det hele afhænger af, hvad du kobler til.

- **Hukommelse + viden** — Agenter kan have korttidshukommelse (den aktuelle samtale) og langtidshukommelse (en kundedatabase, tidligere interaktioner). Rejseagenten husker måske, at du foretrækker vinduespladser.

---

### De forskellige typer AI-agenter

Ikke alle agenter er bygget ens. Her er en gennemgang af de vigtigste typer med en rejsebestillingsagent som gennemgående eksempel:

| **Agenttype** | **Hvad den gør** | **Eksempel på rejseagent** |
|---|---|---|
| **Simple refleksagenter** | Følger hardkodede regler — ingen hukommelse eller planlægning. | Ser en klagemail → videresender den til kundeservice. Mere gør den ikke. |
| **Modelbaserede refleksagenter** | Vedligeholder en intern model af verden og opdaterer den, når tingene ændrer sig. | Holder øje med historiske flypriser og markerer ruter, der pludselig er blevet dyre. |
| **Målbaserede agenter** | Har et mål for øje og finder ud af, hvordan det nås trin for trin. | Bestiller en hel rejse (fly, bil, hotel) med udgangspunkt i din aktuelle placering, så du kommer frem til din destination. |
| **Nyttemaksimerende agenter** | Finder ikke bare *en* løsning — den finder den *bedste* ved at afveje kompromiser. | Afvejer pris i forhold til bekvemmelighed for at finde den rejse, der passer bedst til dine præferencer. |
| **Lærende agenter** | Bliver bedre med tiden ved at lære af feedback. | Tilpasser fremtidige bookinganbefalinger ud fra resultaterne af spørgeskemaer efter rejsen. |
| **Hierarkiske agenter** | En agent på højt niveau opdeler arbejdet i delopgaver og uddelegerer dem til agenter på lavere niveau. | En anmodning om at "annullere rejsen" opdeles i: annullering af fly, hotel og billeje — hver del håndteres af en underagent. |
| **Multiagentsystemer (MAS)** | Flere uafhængige agenter, der arbejder sammen (eller konkurrerer). | Samarbejde: Separate agenter håndterer hoteller, fly og underholdning. Konkurrence: Flere agenter konkurrerer om at fylde hotelværelser til den bedste pris. |

Microsoft-platforme klassificerer også agenter efter, hvem der styrer orkestreringen — logikken, der afgør, hvilket trin der sker som det næste. Disse platformvalg er adskilte fra de adfærdsbaserede typer ovenfor: Din rejseassistent kan bruge Microsofts orkestrering eller din egen kode. Sammenlign mulighederne i [Et hurtigt overblik over Microsofts agenttyper i lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Hvornår skal man bruge AI-agenter?

Bare fordi du *kan* bruge en AI-agent, betyder det ikke, at du altid *bør*. Her er de situationer, hvor agenter virkelig gør en forskel:

![Hvornår skal man bruge AI-agenter?](../../../translated_images/da/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemer uden faste løsninger** — Når trinnene til at løse et problem ikke kan programmeres på forhånd. Du har brug for, at LLM'en finder vejen frem dynamisk.
- **Processer med flere trin** — Opgaver, der kræver brug af værktøjer over flere omgange, ikke kun et enkelt opslag eller en enkelt generering.
- **Forbedring over tid** — Når du ønsker, at systemet bliver mere intelligent på baggrund af brugerfeedback eller signaler fra omgivelserne.

Vi går mere i dybden med, hvornår (og hvornår *ikke*) man skal bruge AI-agenter i lektionen **Opbygning af pålidelige AI-agenter** senere i kurset.

---

## Grundlæggende om agentbaserede løsninger

### Agentudvikling

Det første, du gør, når du bygger en agent, er at definere *hvad den kan gøre* — dens værktøjer, handlinger og adfærd.

I dette kursus bruger vi **Microsoft Foundry Agent Service** som vores primære platform. Den understøtter:

- Modeller fra udbydere som OpenAI, Mistral og Meta (Llama)
- Licenserede data fra udbydere som Tripadvisor
- Standardiserede OpenAPI 3.0-værktøjsdefinitioner

### Agentmønstre

Du kommunikerer med LLM'er via prompts. Med agenter kan du ikke altid skrive hver prompt manuelt — agenten skal kunne handle gennem mange trin. Det er her, **agentmønstre** kommer ind i billedet. De er genanvendelige strategier til at prompte og orkestrere LLM'er på en mere skalerbar og pålidelig måde.

Dette kursus er bygget op omkring de mest almindelige og nyttige agentmønstre.

### Agentframeworks

Agentframeworks giver udviklere færdige skabeloner, værktøjer og infrastruktur til at bygge agenter. De gør det nemmere at:

- Koble værktøjer og funktioner til
- Følge med i, hvad agenten foretager sig (og fejlfinde, når noget går galt)
- Samarbejde på tværs af flere agenter

I dette kursus fokuserer vi på **Microsoft Agent Framework (MAF)** til at bygge agenter, der er klar til produktion.

---

## Kodeeksempler

Før du kører Python-notebooken, skal du gennemføre [kursets opsætning og kontroller af login](../00-course-setup/README.md#verify-your-setup). En personlig Microsoft-konto med adgang til Foundry-projektet er tilstrækkelig.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Har du spørgsmål?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at komme i kontakt med andre kursister, deltage i åbne spørgetimer og få svar på dine spørgsmål om AI-agenter fra fællesskabet.


---

## Smoke-test af denne agent (Valgfrit)

Når du har lært at udrulle agenter i [lektion 16](../16-deploying-scalable-agents/README.md), kan du tilføje et hurtigt sundhedstjek efter udrulningen til denne lektions `TravelAgent` med det færdiglavede katalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for at få at vide, hvordan du kører det.

---

## Forrige lektion

[Kursusopsætning](../00-course-setup/README.md)

## Næste lektion

[Udforskning af agentframeworks](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->