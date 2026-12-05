[![Introduktion til AI-agenter](../../../translated_images/da/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik på billedet ovenfor for at se videoen til denne lektion)_

# Introduktion til AI-agenter og agentbrugsscenarier

Velkommen til **AI Agents for Beginners** kurset! Dette kursus giver dig grundlæggende viden — og ægte fungerende kode — til at begynde at bygge AI-agenter fra bunden.

Kom og sig hej i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — det er fyldt med lærende og AI-byggeri, som gerne svarer på spørgsmål.

Før vi går i gang med at bygge, skal vi sikre os, at vi faktisk forstår, hvad en AI-agent *er*, og hvornår det giver mening at bruge en.

---

## Introduktion

Denne lektion dækker:

- Hvad AI-agenter er, og de forskellige typer, der findes
- Hvilke slags opgaver AI-agenter egner sig bedst til
- De grundlæggende byggeblokke, du vil bruge, når du designer en agent-løsning

## Læringsmål

Når du er færdig med denne lektion, skal du kunne:

- Forklare hvad en AI-agent er, og hvordan den adskiller sig fra en almindelig AI-løsning
- Vide, hvornår du skal bruge en AI-agent (og hvornår du ikke skal)
- Skitsere et grundlæggende agent-design til et virkeligt problem

---

## Definition af AI-agenter og typer af AI-agenter

### Hvad er AI-agenter?

Her er en enkel måde at tænke på det:

> **AI-agenter er systemer, som lader store sprogmodeller (LLMs) rent faktisk *gøre ting* — ved at give dem værktøjer og viden til at handle i verden, ikke bare svare på forespørgsler.**

Lad os bryde det lidt ned:

- **System** — En AI-agent er ikke bare én ting. Det er en samling af dele, der arbejder sammen. I sin kerne har hver agent tre dele:
  - **Miljø** — Det rum agenten arbejder i. For en rejsebureau-agent vil det være bookingsystemet selv.
  - **Sensorer** — Hvordan agenten læser den nuværende tilstand i sit miljø. Vores rejseagent kunne tjekke hoteltilgængelighed eller flypriser.
  - **Aktuatorer** — Hvordan agenten udfører handlinger. Rejseagenten kunne booke et værelse, sende en bekræftelse eller aflyse en reservation.

![Hvad er AI-agenter?](../../../translated_images/da/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Store sprogmodeller** — Agenter fandtes før LLM’er, men det er LLM’erne, der gør moderne agenter så kraftfulde. De kan forstå naturligt sprog, ræsonnere om kontekst og omsætte en vag brugerforespørgsel til en konkret handlingsplan.

- **Udføre Handlinger** — Uden et agentsystem genererer en LLM bare tekst. Inde i et agentsystem kan LLM'en rent faktisk *udføre* trin — søge i en database, kalde en API, sende en besked.

- **Adgang til værktøjer** — Hvilke værktøjer agenten kan bruge, afhænger af (1) det miljø, den kører i, og (2) hvad udvikleren har valgt at give den. En rejseagent kunne søge efter fly, men ikke redigere kundedata — det handler om, hvad du forbinder.

- **Hukommelse + Viden** — Agenter kan have korttidshukommelse (den aktuelle samtale) og langtidshukommelse (en kundedatabase, tidligere interaktioner). Rejseagenten kunne "huske", at du foretrækker vinduessæder.

---

### De forskellige typer AI-agenter

Ikke alle agenter er bygget på samme måde. Her er en oversigt over hovedtyperne med en rejsebureau-agent som gennemgående eksempel:

| **Agenttype** | **Hvad den gør** | **Eksempel med rejsebureau-agent** |
|---|---|---|
| **Enkle refleksagenter** | Følger hårdkodede regler — ingen hukommelse, ingen planlægning. | Ser en klage-e-mail → videresender den til kundeservice. Det er det. |
| **Modelbaserede refleksagenter** | Har en intern model af verden og opdaterer den, når ting ændrer sig. | Holder styr på historiske flypriser og advarer om ruter, der pludselig er dyre. |
| **Målorienterede agenter** | Har et mål og finder ud af, hvordan det nås trin for trin. | Booker en komplet rejse (fly, bil, hotel) ud fra din aktuelle placering for at bringe dig til destinationen. |
| **Nytteorienterede agenter** | Finder ikke bare *en* løsning — finder den *bedste* ved at veje fordele og ulemper. | Afvejer pris mod bekvemmelighed for at finde den rejse, der scorer højest på dine præferencer. |
| **Lærende agenter** | Bliver bedre over tid ved at lære af feedback. | Justerer fremtidige bookingforslag baseret på spørgeskemaer efter turen. |
| **Hierarkiske agenter** | En overordnet agent opdeler arbejdet i underopgaver og uddelegerer til lavere niveau-agenter. | En "aflys rejse"-anmodning deles op i: aflys fly, aflys hotel, aflys billeje — hver håndteret af en under-agent. |
| **Multi-agent systemer (MAS)** | Flere uafhængige agenter, der arbejder sammen (eller konkurrerer). | Kooperativt: separate agenter håndterer hoteller, fly og underholdning. Konkurrerende: flere agenter konkurrerer om at få fyldt hotelværelser til den bedste pris. |

Microsoft-platforme klassificerer også agenter ud fra, hvem der styrer orkestreringen — logikken, der beslutter, hvilket trin der sker næste. Disse platformvalg er adskilt fra de ovenstående adfærdsbaserede typer: din rejseassistent kan bruge Microsofts orkestrering eller din egen kode. Sammenlign mulighederne i [Microsoft agenttyper i et overblik i Lektion 02](../02-explore-agentic-frameworks/README.md#microsoft-agenttyper-på-et-øjeblik).

---

## Hvornår man skal bruge AI-agenter

Bare fordi du *kan* bruge en AI-agent, betyder det ikke, at du altid *skal*. Her er situationerne, hvor agenter virkelig skinner:

![Hvornår skal man bruge AI-agenter?](../../../translated_images/da/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Åbne problemer** — Når trinnene til at løse et problem ikke kan forprogrammeres. Du har brug for, at LLM’en finder vejen dynamisk.
- **Flertrinsprocesser** — Opgaver, der kræver brug af værktøjer over flere trin, ikke bare en enkelt opslag eller generering.
- **Forbedring over tid** — Når du vil have systemet til at blive klogere baseret på brugerfeedback eller miljøsignaler.

Vi går dybere ind i, hvornår (og hvornår *ikke*) man skal bruge AI-agenter i lektionen **Bygge pålidelige AI-agenter** senere i kurset.

---

## Grundlæggende agent-løsninger

### Agentudvikling

Det første, du gør, når du bygger en agent, er at definere *hvad den kan gøre* — dens værktøjer, handlinger og adfærd.

I dette kursus bruger vi **Microsoft Foundry Agent Service** som vores hovedplatform. Den understøtter:

- Modeller fra leverandører som OpenAI, Mistral og Meta (Llama)
- Licenserede data fra leverandører som Tripadvisor
- Standardiserede OpenAPI 3.0 værktøjsdefinitioner

### Agentiske mønstre

Du kommunikerer med LLM’er gennem prompts. Med agenter kan du ikke altid håndskrive hver prompt manuelt — agenten skal handle over mange trin. Her kommer **Agentiske mønstre** ind i billedet. Det er genanvendelige strategier til at lave prompts og orkestrere LLM’er på en mere skalerbar, pålidelig måde.

Dette kursus er struktureret omkring de mest almindelige og nyttige agentiske mønstre.

### Agentiske frameworks

Agentiske frameworks giver udviklere færdiglavede skabeloner, værktøjer og infrastruktur til at bygge agenter. De gør det lettere at:

- Forbinde værktøjer og kapaciteter
- Observere hvad agenten gør (og debugge, når noget går galt)
- Samarbejde på tværs af flere agenter

I dette kursus fokuserer vi på **Microsoft Agent Framework (MAF)** til at bygge produktionsklare agenter.

---

## Kodnings-eksempler

Klar til at se det i aktion? Her er kodeeksemplerne til denne lektion:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Har du spørgsmål?

Deltag i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for at forbinde med andre lærende, deltage i åbne timer og få svar på dine AI-agent-spørgsmål fra fællesskabet.


---

## Røgtest af denne agent (valgfrit)

Når du lærer at implementere agenter i [Lektion 16](../16-deploying-scalable-agents/README.md), kan du tilføje en hurtig sundhedstjek efter implementering for denne lektions `TravelAgent` med den færdiglavede katalog [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for hvordan du kører den.

---

## Forrige lektion

[Opsætning af kursus](../00-course-setup/README.md)

## Næste lektion

[Udforskning af agentiske frameworks](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->