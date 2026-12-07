# Lage lokale AI-agenter med Microsoft Foundry Local og Qwen

![Lage lokale AI-agenter](../../../translated_images/no/lesson-17-thumbnail.f86434c595a408fc.webp)

Den forrige leksjonen skalerte agenter *opp* til skyen. Denne tar dem *ned* på en enkelt maskin. Til slutt vil du ha en fungerende ingeniørassistent som resonerer, kaller verktøy, leser filene dine og søker i dokumentasjonen din — **uten en eneste skybasert inferensforespørsel.**

Hvorfor vil du ha det? Tre grunner som stadig dukker opp i ekte ingeniørarbeid:

- **Personvern.** Koden og dokumentene forlater aldri maskinen. Ingen prompt, ingen utdrag, ingen kundedata krysser nettverksgrensen.
- **Kostnad.** Lokale inferenser har ingen kostnad per token. Du kan iterere hele dagen for prisen av elektrisitet.
- **Frakoblet.** På et fly, i en sikker installasjon eller under strømbrudd fungerer agenten fortsatt.

Ulempen er at du bytter en toppmoderne sky-modell mot en **Small Language Model (SLM)** som kjører på CPU, GPU eller NPU. Denne leksjonen handler om å bygge agenter som er *gode* innenfor denne begrensningen fremfor å late som den ikke eksisterer.

## Introduksjon

Denne leksjonen vil dekke:

- **Small Language Models (SLMs)** — hva de er, hvor de fungerer best, og hvor de ikke gjør det.
- **Microsoft Foundry Local** — en runtime som laster ned og server modeller på enheten via en **OpenAI-kompatibel API**.
- **Qwen function-calling modeller** — SLM-er som pålitelig produserer verktøysanrop, som gjør lokale *agenter* (ikke bare lokal chat) mulig.
- **Lokale verktøy, lokal RAG og lokal MCP** — gir agenten kapasitet uten skyen.
- **Hybride mønstre** — når ting bør holdes lokalt og når man skal bruke skyen.

## Læringsmål

Etter å ha fullført denne leksjonen vil du kunne:

- Forklare kompromissene ved SLM-er og velge passende bruksområder for lokale agenter.
- Servere en Qwen-modell lokalt med Foundry Local og koble til den via den OpenAI-kompatible endepunktet.
- Bygge en verktøy-kallende agent som kjører helt på din arbeidsstasjon.
- Legge til lokal RAG over egne dokumenter ved hjelp av en lokal vektordatabase (Chroma).
- Koble agenten til en lokal MCP-server og resonnere om hybride lokal-/sky-design.

## Forutsetninger

Denne leksjonen antar at du har fullført tidligere leksjoner og er komfortabel med:

- [Bruk av verktøy](../04-tool-use/README.md) (Leksjon 4) og [Agentic RAG](../05-agentic-rag/README.md) (Leksjon 5).
- [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Leksjon 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Leksjon 14).

Du trenger også:

- En utviklerarbeidsstasjon. **8 GB RAM er en realistisk minimum**; 16 GB+ er behagelig. En GPU eller NPU hjelper, men er ikke påkrevd.
- **Microsoft Foundry Local** installert (se oppsettseksjonen nedenfor).
- Python 3.12+ og pakkene i depotet [`requirements.txt`](../../../requirements.txt), samt `foundry-local-sdk` (2.x), `openai`, og `chromadb` for denne leksjonen.

## Small Language Models: Det rette verktøyet for lokalt arbeid

En toppmoderne sky-modell har hundrevis av milliarder parametere og er støttet av et datasenter. En SLM har noen få milliarder parametere og må passe i laptopens RAM. Den forskjellen setter klare forventninger.

**SLMer er gode på:**

- Strukturerte, avgrensede oppgaver — klassifisering, ekstraksjon, oppsummering av et kjent dokument.
- **Verktøysanrop** — beslutningen om hvilken funksjon som skal kalles og med hvilke argumenter.
- Rask, billig, privat iterasjon på dine egne data.

**SLMer er svakere på:**

- Åpent, flertrinns resonnering over stor kontekst.
- Bred verdenskunnskap (de har sett mindre, og glemmer mer).

Vinnende strategi for lokale agenter er derfor: **la SLM orkestrere, og la verktøyene gjøre det tunge arbeidet.** Modellen trenger ikke *kjenne* kodebasen din — den trenger å vite når den skal kalle `read_file` og `search_docs`. Det spiller direkte på styrkene til en SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** er en lettvekts runtime som laster ned, håndterer og server modeller helt på din maskin. Den viktigste funksjonen for oss er at den eksponerer en **OpenAI-kompatibel HTTP-endepunkt** — som betyr at OpenAI SDK og Microsoft Agent Frameworks OpenAI-klient fungerer mot den med bare en endring av `base_url`. Alt du lærte om å bygge agenter overføres direkte; bare endepunktet flytter seg fra skyen til `localhost`.

Foundry Local velger også automatisk den beste byggevarianten av en modell for din maskinvare — CPU, CUDA/GPU, eller NPU — så du slipper å optimalisere per maskin.

### Oppsett

Installer Foundry Local (se [dokumentasjonen](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) for ditt OS), og bekreft at det fungerer:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Når tjenesten kjører har du et lokalt, OpenAI-kompatibelt endepunkt (typisk `http://localhost:PORT/v1`). Notatblokken bruker `foundry-local-sdk` for å laste ned og laste modellen, og starte endepunktet selv, og henter URL-en fra SDK-en slik at du slipper å hardkode porten.

## Qwen Function Calling: Hvorfor det er viktig

En agent er bare en agent hvis den kan kalle verktøy. Mange SLM-er kan chatte men produserer upålitelige, feilformaterte verktøysanrop. **Qwen**-modeller er trent for funksjonsanrop og produserer godt formede verktøysanrop konsekvent — noe som gjør nettopp lokale chatmodeller til lokale *agenter*.

Flyten er det standard verktøysanrop-loopen du allerede kjenner, bare at den kjører på enheten:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## Lokal RAG

Dokumentasjonssøk er der lokale agenter virkelig spiller på lag. I stedet for å håpe at SLM-en har memorert rammeverkets dokumentasjon, innebygger du de dokumentene i en **lokal vektordatabase** og lar agenten hente relevante biter på forespørsel.

Vi bruker **Chroma**, en innebygd vektorbutikk som kjører i-prosess uten server å styre. Pipenlinjen er helt lokal: lokal innebyggingsmodell → lokale vektorer → lokal gjenfinning → lokal SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dette er samme Agentic RAG-mønster som i Leksjon 5 — eneste forskjell er at alle komponenter kjører på din maskin.

## Lokale MCP-servere

[MCP](../11-agentic-protocols/README.md) er et transportlag, ikke en skytjeneste. En MCP-server kan kjøre som en lokal prosess på `stdio`, og eksponere verktøy til agenten din via standardprotokollen. Dette lar deg gjenbruke det økende økosystemet av MCP-servere — filsystemtilgang, git-operasjoner, database-spørringer — helt frakoblet.

Sikkerhetsbildet er annerledes enn i skyen, men ikke fraværende: en lokal MCP-server kjører fortsatt med brukerens tillatelser, så begrens hva den kan nå (en prosjektmappe, ikke hjemmemappen) og behandle utdata som inndata som må valideres.

## Hybride sky- og lokal-mønstre

Lokal-først betyr ikke bare lokal. Modne systemer ruter basert på sensitivitet og vanskelighetsgrad:

| Situasjon | Hvor den kjører |
| --- | --- |
| Sensitiv kode / data, eller frakoblet | **Lokal SLM** |
| Enkel, avgrenset oppgave | **Lokal SLM** (billig, rask) |
| Vanskelig flertrinns resonnering på ikke-sensitiv data | **Sky-modell** |
| Alt, under strømbrudd | **Lokal SLM** (gradvis degradert) |

Dette gjenspeiler **modellruting**-ideen fra Leksjon 16 — bortsett fra at en av "modellene" nå er din egen maskin. En robust design faller tilbake til lokal når skyen er utilgjengelig, så agenten degraderes i kvalitet i stedet for å feile helt.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Praktisk lab: En lokal ingeniørassistent

Åpne [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) og følg med. Du skal bygge en **lokal ingeniørassistent** som kjører helt på din arbeidsstasjon og kan:

1. **Kalle verktøy** — via Qwen funksjonsanrop gjennom Foundry Local.
2. **Utføre lokale filoperasjoner** — liste opp og lese filer i en prosjektmappe.
3. **Analysere kode** — rapportere grunnleggende målinger på en kildefil.
4. **Søke dokumentasjon** — lokal RAG over en dokumentasjonsmappe med Chroma.
5. **Bruke MCP** — koble til en lokal MCP-server (med en grasiøs hopp over om ingen er konfigurert).

Ingen skybasert inferens brukes på noe tidspunkt.

### Gjennomgang

Assistenten kobler til Foundry Local gjennom det OpenAI-kompatible endepunktet, så agentkoden ser nesten identisk ut med sky-leksjonene — bare klienten endres:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Verktøyene er vanlige Python-funksjoner avgrenset til en prosjektmappe:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Merk sandkasse-sjekken — selv lokalt er et verktøy som leser tilfeldige stier en risiko. Notatblokken holder hvert verktøy avgrenset til en enkelt prosjektsrot.

## Kunnskapssjekk

Test forståelsen din før du går videre til oppgaven.

**1. Nevn to konkrete grunner til å kjøre en agent lokalt i stedet for i skyen.**

<details>
<summary>Svar</summary>

To av følgende: **personvern** (kode og data forlater aldri maskinen), **kostnad** (ingen kostnad per token til inferens), og **frakoblet evne** (fungerer uten nett — på fly, i sikker installasjon eller under strømbrudd). Regulatoriske eller samsvarsrestriksjoner som forbyr sending av data utenfor enheten er en vanlig årsak til personverngrunnen.
</details>

**2. Hva er den anbefalte arbeidsdelingen mellom en SLM og dens verktøy i en lokal agent, og hvorfor?**

<details>
<summary>Svar</summary>

La SLM-en **orkestrere** (bestemme hvilket verktøy som kalles og med hvilke argumenter) og la **verktøyene gjøre det tunge arbeidet** (å lese filer, hente dokumentasjon, beregne resultater). SLM-er er sterke på avgrensede beslutninger som valg av verktøy, men svakere på bred kunnskap og lang flertrinns resonnering, så å stole på verktøyene spiller på deres styrker.
</details>

**3. Hva gjør det mulig å gjenbruke sky-agentkode med Foundry Local?**

<details>
<summary>Svar</summary>

Foundry Local eksponerer et **OpenAI-kompatibelt HTTP-endepunkt**. OpenAI SDK og Agent Frameworks OpenAI-klient fungerer mot det ved bare å endre `base_url` (og bruke en lokal plassholder API-nøkkel). Alt annet i agentkoden forblir det samme.
</details>

**4. Hvorfor bruker vi spesielt en Qwen funksjonskallmodell fremfor hvilken som helst SLM?**

<details>
<summary>Svar</summary>

Fordi en agent må produsere pålitelige, velformede **verktøysanrop**. Mange SLM-er kan chatte, men produserer feilformede eller inkonsistente verktøysanropsstrukturer. Qwen-modeller er trent for funksjonsanrop og produserer konsekvente verktøysanrop, noe som gjør en lokal chatmodell til en fungerende lokal agent.
</details>

**5. Hvilke komponenter i lokal RAG-pipeline kjører på maskinen?**

<details>
<summary>Svar</summary>

Alle: innebyggingsmodellen, vektordatabasen (Chroma, på disk), hentetrinnet og SLM-en. Dokumenter innebygges lokalt, lagres lokalt, hentes lokalt, og resonnement skjer på en lokal modell — ingen komponent berører skyen.
</details>

**6. En lokal MCP-server kjører på maskinen din. Gjør det den automatisk trygg? Hvilket forholdsregel bør du fortsatt ta?**

<details>
<summary>Svar</summary>

Nei. En lokal MCP-server kjører med brukerens tillatelser, så den kan nå alt du kan. Begrens den til hva den trenger (for eksempel en enkelt prosjektmappe i stedet for hele hjemmemappen) og behandle dens utdata som inndata som må valideres før handling.
</details>

**7. Beskriv en fornuftig hybrid ruteregler som inkluderer en lokal modell.**

<details>
<summary>Svar</summary>

Ruter sensitive eller frakoblede forespørsler til lokal SLM; rut simple, avgrensede oppgaver til lokal SLM for hastighet og kostnad; rut hard flertrinns resonnering på ikke-sensitiv data til en skymodell; og fall tilbake til lokal SLM hvis skyen er utilgjengelig, slik at agenten degraderes grasiøst i stedet for å feile. Dette er modellruting (Leksjon 16) med lokal maskin som en av modellene.
</details>

**8. Hva er en realistisk minimum RAM for å kjøre lokal agent i denne leksjonen, og hva gir mer RAM deg?**

<details>
<summary>Svar</summary>

Rundt **8 GB** er realistisk minimum; 16 GB+ er behagelig. Mer RAM lar deg kjøre større, mer kapable modeller og beholde mer kontekst i minnet. GPU eller NPU akselererer inferens men er ikke påkrevd — Foundry Local velger CPU-versjon når ingen akselerator er tilgjengelig.
</details>

## Oppgave

Utvid den lokale ingeniørassistenten til en **lokal dokumentasjonsgjennomgår** for et lite prosjekt du velger (bruk en av leksjonsmappene i dette depotet om ønskelig).

Innleveringen bør:

1. **Indeksere en ekte dokumentasjons-/kodemappe** i Chroma (minst fem filer).
2. **Legg til et `find_todos` verktøy** som skanner prosjektet for `TODO`/`FIXME` kommentarer og returnerer dem med fil- og linjenummer — med samme sandbox-sjekk som `read_file`.
3. **Still agenten tre spørsmål** som tvinger den til å kombinere verktøy: ett rent RAG-spørsmål, ett som krever å lese en spesifikk fil, og ett som krever å finne TODOer.
4. **Mål det**: tidsfest hvert av de tre svarene og noter dem i en markdown-celle. Kommenter på om ventetiden er akseptabel for din tiltenkte arbeidsflyt.

Skriv deretter et kort avsnitt om **hva du ville flyttet til skyen og hva du ville beholdt lokalt** for denne gjennomgangen, og hvorfor. Du blir vurdert på om de lokale komponentene er riktig koblet sammen og om ditt hybride resonnement er solid — ikke på modellkvalitet.

## Sammendrag

I denne leksjonen bygget du en agent som kjører helt på din egen maskin:

- **SLMer** bytter omfang mot personvern, kostnad og offline drift — og skinner når de **orkestrerer verktøy** i stedet for å ha all kunnskap selv.
- **Foundry Local** server modeller på enheten bak en **OpenAI-kompatibel endepunkt**, slik at koden til skyagenten din kan overføres med en enkel linjeendring.
- **Qwen funksjonskallmodeller** gjør pålitelig lokal verktøykalling — og dermed lokale *agenter* — mulig.
- **Lokal RAG** (Chroma) og **lokal MCP** gir agenten evne uten å forlate maskinen.
- **Hybridmønstre** lar deg rute etter sensitivitet og vanskelighetsgrad, med lokalt som en smidig reserve.

Dette fullfører distribusjonsbuen: Leksjon 16 skalerte agenter opp i Microsoft Foundry, og denne leksjonen skalerte dem ned til en enkelt arbeidsstasjon. Neste leksjon handler om å holde distribuerte agenter sikre.

## Ekstra ressurser

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local dokumentasjon</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentasjon</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen funksjonskall dokumentasjon</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektordatabse</a>

## Forrige leksjon

[Distribuere skalerbare agenter](../16-deploying-scalable-agents/README.md)

## Neste leksjon

[Sikre AI-agenter](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->