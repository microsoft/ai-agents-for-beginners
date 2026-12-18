[![Introduksjon til AI-agenter](../../../translated_images/no/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klikk på bildet ovenfor for å se videoen til denne leksjonen)_

# Introduksjon til AI-agenter og bruksområder for agenter

Velkommen til **AI Agents for Beginners** kurset! Dette kurset gir deg grunnleggende kunnskap – og fungerende kode – slik at du kan begynne å bygge AI-agenter fra bunnen av.

Kom og si hei i <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord-fellesskapet</a> – her finner du mange som lærer om AI og bygger AI-løsninger, og som gjerne svarer på spørsmål.

Før vi setter i gang med å bygge, skal vi sørge for at vi faktisk forstår hva en AI-agent *er* og når det gir mening å bruke en.

---

## Introduksjon

Denne leksjonen tar for seg:

- Hva AI-agenter er, og hvilke ulike typer som finnes
- Hvilke typer oppgaver AI-agenter egner seg best til
- De viktigste byggesteinene du bruker når du utformer en agentbasert løsning

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Forklare hva en AI-agent er, og hvordan den skiller seg fra en vanlig AI-løsning
- Vite når du bør bruke en AI-agent (og når du ikke bør det)
- Skissere et grunnleggende design for en agentbasert løsning på et problem fra virkeligheten

---

## Definere AI-agenter og ulike typer AI-agenter

### Hva er AI-agenter?

Her er en enkel måte å tenke på det på:

> **AI-agenter er systemer som lar store språkmodeller (LLM-er) faktisk *gjøre ting* – ved å gi dem verktøy og kunnskap slik at de kan handle i verden, i stedet for bare å svare på spørsmål.**

La oss se nærmere på dette:

- **System** – En AI-agent er ikke bare én ting. Den består av flere deler som samarbeider. Kjernen i hver agent består av tre deler:
  - **Miljø** – Området agenten arbeider i. For en reisebestillingsagent vil dette være selve bestillingsplattformen.
  - **Sensorer** – Slik agenten leser av den gjeldende tilstanden i miljøet sitt. Reiseagenten vår kan for eksempel sjekke hotelltilgjengelighet eller flypriser.
  - **Aktuatorer** – Slik agenten utfører handlinger. Reiseagenten kan for eksempel bestille et rom, sende en bekreftelse eller avbestille en reservasjon.

![Hva er AI-agenter?](../../../translated_images/no/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Store språkmodeller** – Agenter fantes før LLM-er, men det er LLM-ene som gjør moderne agenter så kraftige. De kan forstå naturlig språk, resonnere rundt kontekst og gjøre en vag forespørsel fra brukeren om til en konkret handlingsplan.

- **Utføre handlinger** – Uten et agentsystem genererer en LLM bare tekst. I et agentsystem kan LLM-en faktisk *utføre* trinn – søke i en database, kalle et API eller sende en melding.

- **Tilgang til verktøy** – Hvilke verktøy agenten kan bruke, avhenger av (1) miljøet den kjører i, og (2) hva utvikleren har valgt å gi den tilgang til. En reiseagent kan kanskje søke etter flyreiser, men ikke redigere kundeopplysninger – det kommer helt an på hva du kobler til.

- **Minne og kunnskap** – Agenter kan ha korttidsminne (den gjeldende samtalen) og langtidsminne (en kundedatabase, tidligere samhandlinger). Reiseagenten kan for eksempel «huske» at du foretrekker vindusplasser.

---

### Ulike typer AI-agenter

Ikke alle agenter er bygget på samme måte. Her er en oversikt over de viktigste typene, med en reisebestillingsagent som gjennomgående eksempel:

| **Agenttype** | **Hva den gjør** | **Eksempel på reiseagent** |
|---|---|---|
| **Enkle refleksagenter** | Følger fast kodede regler – ingen hukommelse eller planlegging. | Ser en klage-e-post → videresender den til kundeservice. Ikke noe mer. |
| **Modellbaserte refleksagenter** | Opprettholder en intern modell av verden og oppdaterer den når ting endrer seg. | Følger med på historiske flypriser og varsler om ruter som plutselig blir dyre. |
| **Målbaserte agenter** | Har et mål i sikte og finner ut hvordan det kan nås, trinn for trinn. | Bestiller en hel reise (fly, bil, hotell) fra stedet du befinner deg, til reisemålet ditt. |
| **Nyttebaserte agenter** | Finner ikke bare *en* løsning – de finner den *beste* ved å veie ulike avveininger mot hverandre. | Veier kostnad mot bekvemmelighet for å finne reisen som passer best til preferansene dine. |
| **Lærende agenter** | Blir bedre over tid ved å lære av tilbakemeldinger. | Tilpasser framtidige bestillingsanbefalinger basert på spørreundersøkelser etter reisen. |
| **Hierarkiske agenter** | En overordnet agent deler opp arbeidet i deloppgaver og delegerer dem til agenter på lavere nivå. | En forespørsel om å «avbestille reisen» deles opp i å avbestille flyreisen, hotellet og leiebilen – hver del håndteres av en underagent. |
| **Multiagentsystemer (MAS)** | Flere uavhengige agenter som samarbeider (eller konkurrerer). | Samarbeid: separate agenter håndterer hotell, flyreiser og underholdning. Konkurranse: flere agenter konkurrerer om å fylle hotellrom til best mulig pris. |

Microsoft-plattformer klassifiserer også agenter etter hvem som styrer orkestreringen – logikken som bestemmer hvilket trinn som skal utføres neste gang. Disse plattformvalgene er uavhengige av de atferdsbaserte typene ovenfor: Reiseassistenten din kan bruke Microsofts orkestrering eller din egen kode. Sammenlign alternativene i [Oversikt over Microsofts agenttyper i leksjon 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Når bør du bruke AI-agenter?

Bare fordi du *kan* bruke en AI-agent, betyr ikke det at du alltid *bør*. Her er situasjonene der agenter virkelig kommer til sin rett:

![Når bør du bruke AI-agenter?](../../../translated_images/no/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Åpne problemer** – Når trinnene for å løse et problem ikke kan programmeres på forhånd. Du trenger at LLM-en finner ut av framgangsmåten underveis.
- **Prosesser med flere trinn** – Oppgaver som krever bruk av verktøy gjennom flere runder, ikke bare et enkelt oppslag eller en enkelt generering.
- **Forbedring over tid** – Når du vil at systemet skal bli smartere basert på tilbakemeldinger fra brukere eller signaler fra omgivelsene.

Vi går nærmere inn på når (og når *ikke*) du bør bruke AI-agenter i leksjonen **Bygge pålitelige AI-agenter** senere i kurset.

---

## Grunnleggende om agentbaserte løsninger

### Agentutvikling

Det første du gjør når du bygger en agent, er å definere *hva den kan gjøre* – verktøyene, handlingene og atferden dens.

I dette kurset bruker vi **Microsoft Foundry Agent Service** som hovedplattform. Den støtter:

- Modeller fra leverandører som OpenAI, Mistral og Meta (Llama)
- Lisensierte data fra leverandører som Tripadvisor
- Standardiserte OpenAPI 3.0-verktøydefinisjoner

### Agentbaserte mønstre

Du kommuniserer med LLM-er gjennom ledetekster. Med agenter kan du ikke alltid lage hver ledetekst manuelt – agenten må kunne handle gjennom mange trinn. Det er her **agentbaserte mønstre** kommer inn. Dette er strategier som kan brukes om igjen for å be LLM-er om å utføre oppgaver og orkestrere dem på en mer skalerbar og pålitelig måte.

Dette kurset er lagt opp rundt de vanligste og mest nyttige agentbaserte mønstrene.

### Agentrammeverk

Agentrammeverk gir utviklere ferdige maler, verktøy og infrastruktur for å bygge agenter. De gjør det enklere å:

- Koble til verktøy og funksjoner
- Observere hva agenten gjør (og feilsøke når noe går galt)
- Samarbeide på tvers av flere agenter

I dette kurset fokuserer vi på **Microsoft Agent Framework (MAF)** for å bygge agenter som er klare for produksjon.

---

## Kodeeksempler

Før du kjører Python-notatblokken, må du fullføre [kursoppsettet og påloggingskontrollene](../00-course-setup/README.md#verify-your-setup). En personlig Microsoft-konto med tilgang til Foundry-prosjektet er tilstrekkelig.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Har du spørsmål?

Bli med i [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) for å komme i kontakt med andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter fra fellesskapet.


---

## Røyktesting av denne agenten (Valgfritt)

Når du har lært å distribuere agenter i [leksjon 16](../16-deploying-scalable-agents/README.md), kan du legge til en rask helsesjekk etter distribusjonen for denne leksjonens `TravelAgent` med den ferdiglagde katalogen [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Se [`tests/README.md`](../tests/README.md) hvordan du kjører den.

---

## Forrige leksjon

[Kursoppsett](../00-course-setup/README.md)

## Neste leksjon

[Utforske agentrammeverk](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->