[![Intro til AI-agenter](../../../translated_images/no/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klikk på bildet ovenfor for å se videoen til denne leksjonen)_

# Introduksjon til AI-agenter og bruksområder for agenter

Velkommen til kurset **AI-agenter for nybegynnere**! Dette kurset gir deg grunnleggende kunnskap — og ekte fungerende kode — for å begynne å bygge AI-agenter fra bunnen av.

Kom og si hei i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — det er fullt av lærere og AI-byggere som gjerne svarer på spørsmål.

Før vi hopper i byggingen, la oss sørge for at vi faktisk forstår hva en AI-agent *er* og når det gir mening å bruke en.

---

## Introduksjon

Denne leksjonen dekker:

- Hva AI-agenter er, og de ulike typene som finnes
- Hvilke typer oppgaver AI-agenter er best egnet for
- De grunnleggende byggesteinene du bruker når du designer en agentisk løsning

## Læringsmål

Innen slutten av denne leksjonen bør du kunne:

- Forklare hva en AI-agent er og hvordan den skiller seg fra en vanlig AI-løsning
- Vite når man skal bruke en AI-agent (og når man ikke skal)
- Skissere et grunnleggende design for en agentisk løsning for et virkelig problem

---

## Definere AI-agenter og typer AI-agenter

### Hva er AI-agenter?

Her er en enkel måte å tenke på det:

> **AI-agenter er systemer som lar store språkmodeller (LLMs) faktisk *gjøre ting* — ved å gi dem verktøy og kunnskap til å handle i verden, ikke bare svare på forespørsler.**

La oss pakke det ut litt:

- **System** — En AI-agent er ikke bare én ting. Det er en samling deler som jobber sammen. I kjernen har hver agent tre deler:
  - **Miljø** — Rommet agenten opererer i. For en reisebestillingsagent vil dette være bestillingsplattformen selv.
  - **Sensorer** — Hvordan agenten leser den nåværende tilstanden i miljøet. Vår reiseagent kan sjekke hotelltilgjengelighet eller flypriser.
  - **Aktuatorer** — Hvordan agenten tar grep. Reiseagenten kan bestille et rom, sende en bekreftelse eller kansellere en reservasjon.

![Hva er AI-agenter?](../../../translated_images/no/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Store språkmodeller** — Agenter eksisterte før LLM-er, men LLM-er er det som gjør moderne agenter så kraftige. De kan forstå naturlig språk, resonnere omkring kontekst, og forvandle en vag brukerforespørsel til en konkret handlingsplan.

- **Utføre handlinger** — Uten et agentsystem genererer en LLM bare tekst. Inne i et agentsystem kan LLM faktisk *utføre* steg — søke i en database, kalle et API, sende en melding.

- **Tilgang til verktøy** — Hvilke verktøy agenten kan bruke avhenger av (1) miljøet den kjører i og (2) hva utvikleren har gitt den. En reiseagent kan søke etter fly, men ikke redigere kundedata — det handler om hva du kobler opp.

- **Minne + kunnskap** — Agenter kan ha korttidsminne (den nåværende samtalen) og langtidsminne (en kundedatabase, tidligere interaksjoner). Reiseagenten kan "huske" at du foretrekker vindusseter.

---

### De forskjellige typene AI-agenter

Ikke alle agenter er bygget på samme måte. Her er en oversikt over hovedtypene, med en reisebestillingsagent som eksempel:

| **Agenttype** | **Hva den gjør** | **Eksempel: Reiseagent** |
|---|---|---|
| **Enkle refleksagenter** | Følger forhåndsdefinerte regler — uten minne, uten planlegging. | Ser en klagemail → sender den til kundeservice. Det er alt. |
| **Modellbaserte refleksagenter** | Holder en intern modell av verden og oppdaterer den etter hvert som ting endres. | Holder oversikt over historiske flypriser og varsler om ruter som plutselig blir dyre. |
| **Målbaserte agenter** | Har et mål i tankene og finner ut hvordan nå det steg for steg. | Bestiller en komplett tur (fly, bil, hotell) fra ditt nåværende sted for å få deg til målet ditt. |
| **Nyttebaserte agenter** | Finner ikke bare *en* løsning — finner den *beste* ved å veie fordeler og ulemper. | Balansen kostnad vs. bekvemmelighet for å finne turen som scorer høyest for dine preferanser. |
| **Lærende agenter** | Blir bedre over tid ved å lære av tilbakemeldinger. | Justerer fremtidige bookinganbefalinger basert på undersøkelsessvar etter reisen. |
| **Hierarkiske agenter** | En overordnet agent bryter opp arbeidet i deloppgaver og delegerer til lavere agenter. | En "kanseller tur"-forespørsel deles opp i: kansellere fly, kansellere hotell, kansellere leiebil — hver håndtert av en underagent. |
| **Multi-agent systemer (MAS)** | Flere uavhengige agenter som jobber sammen (eller konkurrerer). | Samarbeid: separate agenter håndterer hotell, fly og underholdning. Konkurranse: flere agenter konkurrerer om å fylle hotellrom til best pris. |

Microsoft-plattformer klassifiserer også agenter etter hvem som styrer orkestreringen — logikken som bestemmer hvilket steg som skjer neste. Disse plattformvalgene er separate fra de atferdsbaserte typene ovenfor: din reiseassistent kan bruke Microsofts orkestrering eller din egen kode. Sammenlign valgmulighetene i [Microsoft agenttyper i oversikt i Leksjon 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Når du bør bruke AI-agenter

Bare fordi du *kan* bruke en AI-agent betyr ikke at du alltid *skal*. Her er situasjonene der agenter virkelig skinner:

![Når bør man bruke AI-agenter?](../../../translated_images/no/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Åpne problemer** — Når trinnene for å løse et problem ikke kan forhåndsprogrammeres. Du trenger at LLM-en finner veien dynamisk.
- **Flertrinnsprosesser** — Oppgaver som krever bruk av verktøy over flere runder, ikke bare et enkelt oppslag eller generering.
- **Forbedring over tid** — Når du vil at systemet skal bli smartere basert på brukertilbakemeldinger eller signals fra miljøet.

Vi går nærmere inn på når (og når *ikke*) man skal bruke AI-agenter i leksjonen **Bygge pålitelige AI-agenter** senere i kurset.

---

## Grunnleggende om agentiske løsninger

### Agentutvikling

Det første du gjør når du bygger en agent er å definere *hva den kan gjøre* — dens verktøy, handlinger og atferd.

I dette kurset bruker vi **Microsoft Foundry Agent Service** som vår hovedplattform. Den støtter:

- Modeller fra leverandører som OpenAI, Mistral og Meta (Llama)
- Lisensierte data fra leverandører som Tripadvisor
- Standardiserte OpenAPI 3.0 verktøydefinisjoner

### Agentiske mønstre

Du kommuniserer med LLM-er gjennom prompt. Med agenter kan du ikke alltid lage hver prompt manuelt — agenten må kunne handle over mange steg. Der kommer **Agentiske mønstre** inn. De er gjenbrukbare strategier for å prompt-styre og orkestrere LLM-er på en mer skalerbar, pålitelig måte.

Dette kurset er strukturert rundt de mest vanlige og nyttige agentiske mønstrene.

### Agentiske rammeverk

Agentiske rammeverk gir utviklere ferdige maler, verktøy og infrastruktur for å bygge agenter. De gjør det enklere å:

- Koble opp verktøy og funksjonaliteter
- Observere hva agenten gjør (og feilsøke når noe går galt)
- Samarbeide på tvers av flere agenter

I dette kurset fokuserer vi på **Microsoft Agent Framework (MAF)** for å bygge produksjonsklare agenter.

---

## Kodeeksempler

Klar til å se det i aksjon? Her er kodeeksemplene for denne leksjonen:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Har du spørsmål?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å knytte kontakt med andre lærende, delta på kontortid, og få spørsmål om AI-agenter besvart av fellesskapet.


---

## Rask testing av denne agenten (valgfritt)

Når du har lært å distribuere agenter i [Leksjon 16](../16-deploying-scalable-agents/README.md), kan du legge til en rask helsesjekk etter distribusjon for denne leksjonens `TravelAgent` med den ferdige katalogen [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for hvordan kjøre den.

---

## Forrige leksjon

[Kursoppsett](../00-course-setup/README.md)

## Neste leksjon

[Utforske agentiske rammeverk](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->