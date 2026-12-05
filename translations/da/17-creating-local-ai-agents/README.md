# Oprettelse af lokale AI-agenter ved hjælp af Microsoft Foundry Local og Qwen

![Oprettelse af lokale AI-agenter](../../../translated_images/da/lesson-17-thumbnail.f86434c595a408fc.webp)

Den foregående lektion opskalerede agenter *op* i skyen. Denne bringer dem *ned* på en enkelt maskine. Når du er færdig, vil du have en fungerende ingeniørassistent, der ræsonnerer, kalder værktøjer, læser dine filer og søger i din dokumentation — **uden et eneste skyinference-kald.**

Hvorfor skulle du ønske det? Tre grunde, der konstant dukker op i reelt ingeniørarbejde:

- **Privatliv.** Koden og dokumenterne forlader aldrig maskinen. Intet prompt, ingen snippet, ingen kundedata krydser netværksgrænsen.
- **Omkostninger.** Lokal inference har ingen regning per token. Du kan iterere hele dagen til prisen for elektricitet.
- **Offline.** På et fly, i en sikker facilitet eller under et strømsvigt fungerer agenten stadig.

Fangsten er, at du bytter en frontier sky-model ud med en **Small Language Model (SLM)**, der kører på din CPU, GPU eller NPU. Denne lektion handler om at bygge agenter, der er *gode* inden for denne begrænsning i stedet for at lade som om begrænsningen ikke findes.

## Introduktion

Denne lektion vil gennemgå:

- **Small Language Models (SLMs)** — hvad de er, hvor de skinner, og hvor de ikke gør.
- **Microsoft Foundry Local** — en runtime, der downloader og leverer modeller på enheden gennem en **OpenAI-kompatibel API**.
- **Qwen funktion-kaldsmodeller** — SLM'er, der pålideligt producerer værktøjskald, hvilket er det, der gør lokale *agenter* (ikke blot lokal chat) mulige.
- **Lokale værktøjer, lokal RAG og lokal MCP** — giver agentens kapabilitet uden skyen.
- **Hybridmønstre** — hvornår man skal holde ting lokalt, og hvornår man skal række ud til skyen.

## Læringsmål

Når du har gennemført denne lektion, vil du vide, hvordan du:

- Forklarer afvejningerne ved SLM'er og vælger passende brugstilfælde for lokale agenter.
- Servere en Qwen-model lokalt med Foundry Local og tilslutte dig den via den OpenAI-kompatible endpoint.
- Bygger en værktøjskaldende agent, der kører helt på din arbejdsstation.
- Tilføjer lokal RAG over dine egne dokumenter ved hjælp af en lokal vektordatabase (Chroma).
- Forbinder agenten til en lokal MCP-server og ræsonnerer om hybride lokale/sky-designs.

## Forudsætninger

Denne lektion forudsætter, at du har gennemført de tidligere lektioner og er fortrolig med:

- [Værktøjsbrug](../04-tool-use/README.md) (Lektion 4) og [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agentiske Protokoller / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).

Du får også brug for:

- En udviklerarbejdsstation. **8 GB RAM er et realistisk minimum**; 16 GB+ er komfortabelt. En GPU eller NPU hjælper, men er ikke påkrævet.
- **Microsoft Foundry Local** installeret (se opsætningsafsnittet nedenfor).
- Python 3.12+ og pakkerne i repository'et [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai`, og `chromadb` til denne lektion.

## Small Language Models: Det rigtige værktøj til lokalt arbejde

En frontier sky-model har hundreder af milliarder af parametre og et datacenter bag sig. En SLM har et par milliarder parametre og skal kunne være i din laptops RAM. Den forskel sætter klare forventninger.

**SLM'er er gode til:**

- Strukturerede, afgrænsede opgaver — klassifikation, udtræk, opsummering af et kendt dokument.
- **Værktøjskald** — at beslutte, hvilken funktion der skal kaldes, og med hvilke argumenter.
- Hurtig, billig, privat iteration på dine egne data.

**SLM'er er svagere til:**

- Åbne, flerhop-reasoning over stort kontekst.
- Bred verdensviden (de har set mindre, og glemmer mere).

Den vindende strategi for lokale agenter er derfor: **lad SLM'en orkestrere, og lad værktøjerne gøre det tunge løft.** Modellen behøver ikke at *kende* dit kodebase — den skal vide, hvornår den skal kalde `read_file` og `search_docs`. Det spiller direkte til en SLM's styrker.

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

**Microsoft Foundry Local** er en letvægts runtime, der downloader, styrer og server modeller helt på din maskine. Dens vigtigste funktion for os er, at den eksponerer en **OpenAI-kompatibel HTTP-endpoint** — hvilket betyder, at OpenAI SDK og Microsoft Agent Frameworks OpenAI-klient kan arbejde mod den med kun en ændring af `base_url`. Alt det, du lærte om at bygge agenter, overføres direkte; kun endpoint'et flytter sig fra skyen til `localhost`.

Foundry Local vælger også automatisk den bedste build af en model til dit hardware — en CPU-build, CUDA/GPU-build eller NPU-build — så du ikke selv skal optimere for hver maskine.

### Opsætning

Installer Foundry Local (se [dokumentationen](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) for dit OS), og bekræft at det virker:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Når servicen kører, har du et lokalt OpenAI-kompatibelt endpoint (typisk `http://localhost:PORT/v1`). Notebook'en bruger `foundry-local-sdk` til at downloade og indlæse modellen og til at starte endpoint'et selv, hvorefter den læser URL'en fra SDK, så du ikke behøver at hardkode porten.

## Qwen Funktionkald: Hvorfor det betyder noget

En agent er kun en agent, hvis den kan kalde værktøjer. Mange SLM'er kan chatte, men producerer upålidelige, malformed værktøjskald. **Qwen**-modeller er trænet til funktionkald og udsender velformede værktøjskaldsstrukturer konsekvent — hvilket er præcis det, der forvandler en lokal chatmodel til en lokal *agent*.

Flowet er den standard værktøjskaldsløkke, du allerede kender, bare kørende på enheden:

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

Dokumentationssøgning er, hvor lokale agenter viser deres værd. I stedet for at håbe, at SLM'en har memoriseret dit frameworks dokumenter, indlejrer du disse dokumenter i en **lokal vektordatabase** og lader agenten hente relevante stykker efter behov.

Vi bruger **Chroma**, en indlejret vektorbutik, der kører i processen uden server at styre. Pipeline er helt lokal: lokal indlejringsmodel → lokale vektorer → lokal hentning → lokal SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dette er det samme Agentic RAG-mønster som i Lektion 5 — den eneste ændring er, at alle komponenter kører på din maskine.

## Lokale MCP-servere

[MCP](../11-agentic-protocols/README.md) er en transport, ikke en cloud service. En MCP-server kan køre som en lokal proces på `stdio`, der eksponerer værktøjer til din agent over standardprotokollen. Det lader dig genbruge det voksende økosystem af MCP-servere — filsystemadgang, git-operationer, databaseforespørgsler — fuldstændigt offline.

Sikkerhedsholdningen er forskellig fra skyen, men ikke fraværende: en lokal MCP-server kører stadig med din brugers tilladelser, så afgræns hvad den kan få adgang til (et projektbibliotek, ikke hele din hjemme-mappe) og behandl dens output som input, der skal valideres.

## Hybride cloud- og lokalmønstre

Lokalt-først betyder ikke kun lokalt. Modne systemer ruter efter følsomhed og sværhedsgrad:

| Situation | Hvor det kører |
| --- | --- |
| Følsom kode / data, eller offline | **Lokal SLM** |
| Simpel, afgrænset opgave | **Lokal SLM** (billig, hurtig) |
| Svær flerhop-reasoning på ikke-følsomme data | **Skymodel** |
| Alt, under et strømsvigt | **Lokal SLM** (graciøs degradering) |

Dette spejler idéen om **modelrouting** fra Lektion 16 — bortset fra at en af "modellerne" nu er din egen maskine. Et robust design falder tilbage til lokalt, når skyen ikke er tilgængelig, så agenten degraderer i kvalitet i stedet for at fejle helt.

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

## Praktisk øvelse: En lokal ingeniørassistent

Åbn [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) og gennemgå den. Du vil bygge en **lokal ingeniørassistent**, der kører helt på din arbejdsstation og kan:

1. **Kalde værktøjer** — via Qwen funktionkald gennem Foundry Local.
2. **Udføre lokale filoperationer** — liste og læse filer i et projektbibliotek.
3. **Analysere kode** — rapportere grundlæggende metrikker på en kildefil.
4. **Søge dokumentation** — lokal RAG over en dokumentationsmappe med Chroma.
5. **Brug MCP** — forbind til en lokal MCP-server (med en blid spring-over, hvis ingen er konfigureret).

Der bruges ikke nogen cloud inference på noget tidspunkt.

### Gennemgang

Assistenten forbinder sig til Foundry Local gennem det OpenAI-kompatible endpoint, så agentkoden ser næsten identisk ud med sky-lektionerne — kun klienten ændres:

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

Værktøjerne er almindelige Python-funktioner afgrænset til et projektbibliotek:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Bemærk sandbox-check’et — selv lokalt er et værktøj, der læser arbitrære stier, en risiko. Notebook’en holder hvert værktøj afgrænset til en enkelt projektrod.

## Videnstest

Test din forståelse, før du går videre til opgaven.

**1. Giv to konkrete grunde til at køre en agent lokalt i stedet for i skyen.**

<details>
<summary>Svar</summary>

Enhver to af: **privatliv** (kode og data forlader aldrig maskinen), **omkostninger** (ingen regning per token inference), og **offline kapabilitet** (virker uden netværk — på et fly, i en sikker facilitet eller under strømsvigt). Regulatoriske/overensstemmelsesrestriktioner, der forbyder at sende data udenfor enheden, er en almindelig årsag til privatlivsgrunden.
</details>

**2. Hvad er den anbefalede arbejdsdeling mellem en SLM og dens værktøjer i en lokal agent, og hvorfor?**

<details>
<summary>Svar</summary>

Lad SLM'en **orkestrere** (beslutte hvilket værktøj, der skal kaldes, og med hvilke argumenter) og lad **værktøjerne gøre det tunge løft** (læse filer, hente dokumenter, beregne resultater). SLM'er er stærke til afgrænsede beslutninger som værktøjsvalg, men svagere til bred viden og lang flerhop-reasoning, så at læne sig op ad værktøjer spiller til deres styrker.
</details>

**3. Hvad gør det muligt at genbruge sky-agentkode med Foundry Local?**

<details>
<summary>Svar</summary>

Foundry Local eksponerer en **OpenAI-kompatibel HTTP-endpoint**. OpenAI SDK og Agent Framework's OpenAI-klient arbejder mod den ved kun at ændre `base_url` (og bruge en lokal pladsholder API-nøgle). Alt andet ved agentkoden forbliver det samme.
</details>

**4. Hvorfor bruger vi specifikt en Qwen funktionkaldsmodel fremfor enhver SLM?**

<details>
<summary>Svar</summary>

Fordi en agent skal producere pålidelige, velformede **værktøjskald**. Mange SLM'er kan chatte, men udsender malformed eller inkonsistente værktøjskaldstrukturer. Qwen-modeller er trænet til funktionkald og producerer konsistente værktøjskald, hvilket er det, der forvandler en lokal chatmodel til en fungerende lokal agent.
</details>

**5. I den lokale RAG-pipeline, hvilke komponenter kører på maskinen?**

<details>
<summary>Svar</summary>

Alle: indlejringsmodellen, vektordatabasen (Chroma, på disk), hentningstrinnet og SLM. Dokumenter indlejres lokalt, gemmes lokalt, hentes lokalt og ræsonneres over af en lokal model — ingen komponent har kontakt med skyen.
</details>

**6. En lokal MCP-server kører på din maskine. Gør det den automatisk sikker? Hvilke forholdsregler bør du stadig tage?**

<details>
<summary>Svar</summary>

Nej. En lokal MCP-server kører med din brugers tilladelser, så den kan få adgang til alt, du kan. Afgræns den til det, den behøver (for eksempel en enkelt projektmappe i stedet for hele din hjemme-mappe) og behandl dens output som input, der skal valideres, før du reagerer på dem.
</details>

**7. Beskriv en fornuftig hybrid routingregel, der inkluderer en lokal model.**

<details>
<summary>Svar</summary>

Ruter følsomme eller offline-forespørgsler til den lokale SLM; ruter simple afgrænsede opgaver til den lokale SLM for hastighed og omkostning; ruter svær flerhop-reasoning på ikke-følsomme data til en skymodel; og falder tilbage til den lokale SLM, hvis skyen ikke er tilgængelig, så agenten degraderer graciøst i stedet for at fejle. Dette er modelrouting (Lektion 16) med den lokale maskine som en af modellerne.
</details>

**8. Hvad er et realistisk minimum for RAM til at køre den lokale agent i denne lektion, og hvad giver mere RAM dig?**

<details>
<summary>Svar</summary>

Cirka **8 GB** er et realistisk minimum; 16 GB+ er komfortabelt. Mere RAM lader dig køre større, mere kapable modeller og holde mere kontekst i hukommelsen. En GPU eller NPU fremskynder inference, men er ikke påkrævet — Foundry Local vælger en CPU build, når ingen accelerator er tilgængelig.
</details>

## Opgave

Udvid den lokale ingeniørassistent til en **lokal dokumentationsanmelder** for et lille projekt efter eget valg (brug gerne en af dette repos lektionsmapper).

Din aflevering skal:

1. **Indeksere en reel docs-/kode-mappe** i Chroma (mindst fem filer).
2. **Tilføj et `find_todos` værktøj** der scanner projektet efter `TODO`/`FIXME` kommentarer og returnerer dem med fil og linjenummer – med samme sandbox-tjek som `read_file`.
3. **Spørg agenten tre spørgsmål** der tvinger den til at kombinere værktøjer: ét rent RAG-spørgsmål, ét der kræver læsning af en specifik fil, og ét der kræver at finde TODOs.
4. **Mål det**: tidsmål hvert af de tre svar og noter dem i en markdowncelle. Kommenter om latenstiden er acceptabel for din tiltænkte arbejdsgang.

Skriv derefter et kort afsnit om **hvad du ville flytte til skyen, og hvad du ville beholde lokalt** for denne vurdering, og hvorfor. Du bedømmes på, om de lokale komponenter er koblet korrekt sammen, og om din hybride ræsonnering er solid – ikke på modelkvaliteten.

## Resumé

I denne lektion byggede du en agent, der kører helt på din egen maskine:

- **SLMs** bytter bredde for privatliv, omkostninger og offline drift – og udmærker sig, når de **orkestrerer værktøjer** fremfor at bære al viden selv.
- **Foundry Local** server modeller på enheden bag en **OpenAI-kompatibel endpoint**, så din sky-agentkode overføres med en enkelt linje ændring.
- **Qwen funktionskaldsmodeller** muliggør pålidelige lokale værktøjskald – og dermed lokale *agenter*.
- **Lokal RAG** (Chroma) og **lokal MCP** giver agenten kapabilitet uden at forlade maskinen.
- **Hybride mønstre** lader dig rute efter følsomhed og vanskelighed, med lokal som en graciøs fallback.

Dette fuldender deployments-forløbet: Lektion 16 skalerede agenter op til Microsoft Foundry, og denne lektion skalerede dem ned på en enkelt arbejdsstation. Næste lektion handler om at holde deployerede agenter sikre.

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local dokumentation</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentation</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen funktionskald dokumentation</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektordatabase</a>

## Forrige lektion

[Deploying Scalable Agents](../16-deploying-scalable-agents/README.md)

## Næste lektion

[Securing AI Agents](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->