[![Introduksjon til AI-agenter](../../../translated_images/no/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klikk på bildet ovenfor for å se videoen til denne leksjonen)_

# Introduksjon til AI-agenter og bruksområder for agenter

Velkommen til kurset **AI-agenter for nybegynnere**! Dette kurset gir deg grunnleggende kunnskap — og fungerende kode — slik at du kan begynne å bygge AI-agenter fra bunnen av.

Kom og si hei i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord-fellesskapet</a> — det er fullt av studenter og AI-utviklere som gjerne svarer på spørsmål.

Før vi setter i gang med byggingen, la oss forsikre oss om at vi faktisk forstår hva en AI-agent *er*, og når det er fornuftig å bruke en.

---

## Introduksjon

Denne leksjonen dekker:

- Hva AI-agenter er, og hvilke ulike typer som finnes
- Hvilke typer oppgaver AI-agenter egner seg best til
- De grunnleggende byggesteinene du bruker når du utformer en agentbasert løsning

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Forklare hva en AI-agent er, og hvordan den skiller seg fra en vanlig AI-løsning
- Vite når du bør bruke en AI-agent (og når du ikke bør det)
- Skissere et grunnleggende design for en agentbasert løsning på et problem fra den virkelige verden

---

## Definere AI-agenter og typer AI-agenter

### Hva er AI-agenter?

Her er en enkel måte å forstå det på:

> **AI-agenter er systemer som lar store språkmodeller (LLM-er) faktisk *gjøre ting* — ved å gi dem verktøy og kunnskap til å handle i verden, ikke bare svare på instruksjoner.**

La oss se nærmere på dette:

- **System** — En AI-agent er ikke bare én ting. Den er en samling deler som jobber sammen. I kjernen har hver agent tre deler:
  - **Miljø** — Området agenten arbeider i. For en reisebestillingsagent vil dette være selve bestillingsplattformen.
  - **Sensorer** — Hvordan agenten leser den gjeldende tilstanden til miljøet sitt. Reiseagenten vår kan for eksempel sjekke hotelltilgjengelighet eller flypriser.
  - **Aktuatorer** — Hvordan agenten utfører handlinger. Reiseagenten kan bestille et rom, sende en bekreftelse eller avbestille en reservasjon.

![Hva er AI-agenter?](../../../translated_images/no/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Store språkmodeller** — Agenter fantes før LLM-er, men det er LLM-er som gjør moderne agenter så kraftige. De kan forstå naturlig språk, resonnere ut fra kontekst og gjøre en vag brukerforespørsel om til en konkret handlingsplan.

- **Utføre handlinger** — Uten et agentsystem genererer en LLM bare tekst. I et agentsystem kan LLM-en faktisk *utføre* trinn — søke i en database, kalle et API, sende en melding.

- **Tilgang til verktøy** — Hvilke verktøy agenten kan bruke, avhenger av (1) miljøet den kjører i og (2) hva utvikleren har valgt å gi den tilgang til. En reiseagent kan kanskje søke etter flyreiser, men ikke redigere kundeoppføringer — alt avhenger av hva du kobler til.

- **Minne + kunnskap** — Agenter kan ha korttidsminne (den nåværende samtalen) og langtidsminne (en kundedatabase, tidligere interaksjoner). Reiseagenten kan «huske» at du foretrekker vindusplass.

---

### De ulike typene AI-agenter

Ikke alle agenter er bygget på samme måte. Her er en oversikt over hovedtypene, med en reisebestillingsagent som gjennomgående eksempel:

| **Agenttype** | **Hva den gjør** | **Eksempel på reiseagent** |
|---|---|---|
| **Enkle refleksagenter** | Følger hardkodede regler — ingen hukommelse, ingen planlegging. | Ser en e-post med en klage → videresender den til kundeservice. Det er alt. |
| **Modellbaserte refleksagenter** | Opprettholder en intern modell av verden og oppdaterer den etter hvert som ting endrer seg. | Sporer historiske flypriser og varsler om ruter som plutselig blir dyre. |
| **Målbaserte agenter** | Har et mål i tankene og finner ut hvordan det kan nås trinn for trinn. | Bestiller en hel reise (fly, bil, hotell) fra der du befinner deg, slik at du kommer fram til reisemålet. |
| **Nyttebaserte agenter** | Finner ikke bare *en* løsning — de finner den *beste* ved å veie avveininger opp mot hverandre. | Veier kostnad mot bekvemmelighet for å finne reisen som passer best med preferansene dine. |
| **Lærende agenter** | Blir bedre over tid ved å lære av tilbakemeldinger. | Tilpasser framtidige bestillingsanbefalinger basert på resultater fra undersøkelser etter reisen. |
| **Hierarkiske agenter** | En agent på høyt nivå deler arbeidet opp i deloppgaver og delegerer dem til agenter på lavere nivå. | En forespørsel om å «avbestille reisen» deles opp i: avbestille fly, avbestille hotell, avbestille leiebil — hver del håndteres av en underagent. |
| **Multiagentsystemer (MAS)** | Flere uavhengige agenter som samarbeider (eller konkurrerer). | Samarbeid: separate agenter håndterer hoteller, flyreiser og underholdning. Konkurranse: flere agenter konkurrerer om å fylle hotellrom til den beste prisen. |

Microsoft-plattformer klassifiserer også agenter etter hvem som kjører orkestreringen — logikken som avgjør hvilket trinn som skjer neste gang. Disse plattformvalgene er separate fra de atferdsbaserte typene ovenfor: reiseassistenten din kan bruke Microsofts orkestrering eller din egen kode. Sammenlign alternativene i [Microsofts agenttyper på et øyeblikk i leksjon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Når du bør bruke AI-agenter

Bare fordi du *kan* bruke en AI-agent, betyr ikke det at du alltid *bør* gjøre det. Her er situasjonene der agenter virkelig kommer til sin rett:

![Når bør du bruke AI-agenter?](../../../translated_images/no/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Åpne problemer** — Når trinnene for å løse et problem ikke kan forhåndsprogrammeres. Du trenger at LLM-en finner veien dynamisk.
- **Prosesser med flere trinn** — Oppgaver som krever bruk av verktøy over flere runder, ikke bare ett enkelt oppslag eller én generering.
- **Forbedring over tid** — Når du vil at systemet skal bli smartere basert på tilbakemeldinger fra brukere eller signaler fra miljøet.

Vi går grundigere inn på når (og når *ikke*) du bør bruke AI-agenter i leksjonen **Bygging av pålitelige AI-agenter** senere i kurset.

---

## Grunnleggende om agentbaserte løsninger

### Agentutvikling

Det første du gjør når du bygger en agent, er å definere *hva den kan gjøre* — verktøyene, handlingene og atferden dens.

I dette kurset bruker vi **Microsoft Foundry Agent Service** som hovedplattform. Den støtter:

- Modeller fra leverandører som OpenAI, Mistral og Meta (Llama)
- Lisensierte data fra leverandører som Tripadvisor
- Standardiserte OpenAPI 3.0-verktøydefinisjoner

### Agentbaserte mønstre

Du kommuniserer med LLM-er gjennom instruksjoner. Med agenter kan du ikke alltid utforme hver instruksjon manuelt — agenten må kunne utføre handlinger over mange trinn. Det er her **agentbaserte mønstre** kommer inn. De er gjenbrukbare strategier for å instruere og orkestrere LLM-er på en mer skalerbar og pålitelig måte.

Dette kurset er strukturert rundt de vanligste og mest nyttige agentbaserte mønstrene.

### Agentbaserte rammeverk

Agentbaserte rammeverk gir utviklere ferdige maler, verktøy og infrastruktur for å bygge agenter. De gjør det enklere å:

- Koble til verktøy og funksjoner
- Observere hva agenten gjør (og feilsøke når noe går galt)
- Samarbeide på tvers av flere agenter

I dette kurset fokuserer vi på **Microsoft Agent Framework (MAF)** for å bygge agenter som er klare for produksjonsmiljøer.

---

## Kodeeksempler

Før du kjører Python-notatboken, fullfører du [kursoppsettet og påloggingskontrollene](../00-course-setup/README.md#verify-your-setup). En personlig Microsoft-konto med tilgang til Foundry-prosjektet er tilstrekkelig.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Har du spørsmål?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å komme i kontakt med andre studenter, delta på spørretimer og få svar på spørsmålene dine om AI-agenter fra fellesskapet.


---

## Røyktesting av denne agenten (valgfritt)

Når du har lært å distribuere agenter i [leksjon 16](../16-deploying-scalable-agents/README.md), kan du legge til en rask helsesjekk etter distribusjonen for `TravelAgent` i denne leksjonen, ved hjelp av den ferdige katalogen [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) for informasjon om hvordan du kjører den.

---

## Forrige leksjon

[Kursoppsett](../00-course-setup/README.md)

## Neste leksjon

[Utforsking av agentbaserte rammeverk](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->