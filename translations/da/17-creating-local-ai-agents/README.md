# Oprettelse af lokale AI-agenter med Microsoft Foundry Local og Qwen

![Oprettelse af lokale AI-agenter](../../../translated_images/da/lesson-17-thumbnail.f86434c595a408fc.webp)

Den foregående lektion skalerede agenter *op* i skyen. Denne lektion bringer dem *ned* på én enkelt maskine. Når du er færdig, har du en fungerende teknisk assistent, der ræsonnerer, kalder værktøjer, læser dine filer og søger i din dokumentation — **uden et eneste inferenskald til skyen.**

Hvorfor skulle du have brug for det? Her er tre grunde, der ofte dukker op i det virkelige ingeniørarbejde:

- **Privatliv.** Koden og dokumenterne forlader aldrig maskinen. Ingen prompt, kodestump eller kundedata krydser netværksgrænsen.
- **Omkostninger.** Lokal inferens koster ikke noget pr. token. Du kan arbejde løs hele dagen for prisen på strømmen.
- **Offline.** I et fly, i et sikkert anlæg eller under et nedbrud fungerer agenten stadig.

Ulempen er, at du bytter en avanceret cloudmodel ud med en **lille sprogmodel (SLM)** der kører på din CPU, GPU eller NPU. Denne lektion handler om at bygge agenter, der er *gode* inden for den begrænsning i stedet for at lade, som om begrænsningen ikke findes.

## Introduktion

Denne lektion gennemgår:

- **Små sprogmodeller (SLM'er)** — hvad de er, hvor de udmærker sig, og hvor de ikke gør.
- **Microsoft Foundry Local** — et runtime-miljø, der downloader og betjener modeller på enheden via et **OpenAI-kompatibelt API**.
- **Qwen-modeller med funktionskald** — SLM'er, der pålideligt genererer værktøjskald, hvilket gør lokale *agenter* (og ikke blot lokal chat) mulige.
- **Lokale værktøjer, lokal RAG og lokal MCP** — så agenten får funktioner uden brug af skyen.
- **Hybride mønstre** — hvornår du skal holde tingene lokale, og hvornår du skal bruge skyen.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du kan:

- Forklare afvejningerne ved SLM'er og vælge passende anvendelser for lokale agenter.
- Betjene en Qwen-model lokalt med Foundry Local og oprette forbindelse til den via det OpenAI-kompatible slutpunkt.
- Bygge en agent, der kalder værktøjer og kører udelukkende på din arbejdsstation.
- Tilføje lokal RAG over dine egne dokumenter ved hjælp af en lokal vektordatabase (Chroma).
- Forbinde agenten til en lokal MCP-server og overveje hybride lokale/skyløsninger.

## Forudsætninger

Denne lektion forudsætter, at du har gennemført de tidligere lektioner og er fortrolig med:

- [Brug af værktøjer](../04-tool-use/README.md) (Lektion 4) og [Agentisk RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agentiske protokoller / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).

Du skal også bruge:

- En udviklerarbejdsstation. **8 GB RAM er et realistisk minimum**; 16 GB eller mere er behageligt. En GPU eller NPU er en hjælp, men ikke et krav.
- **Microsoft Foundry Local** installeret (se opsætningsafsnittet nedenfor).
- Python 3.12+ og pakkerne i repositoriet [`requirements.txt`](../../../requirements.txt), samt `foundry-local-sdk` (2.x), `openai`, og `chromadb` til denne lektion.

## Små sprogmodeller: Det rette værktøj til lokalt arbejde

En avanceret cloudmodel har hundredvis af milliarder parametre og et datacenter bag sig. En SLM har nogle få milliarder parametre og skal kunne være i din bærbare computers RAM. Den forskel skaber klare forventninger.

**SLM'er er gode til:**

- Strukturerede, afgrænsede opgaver — klassificering, udtræk og opsummering af et kendt dokument.
- **Værktøjskald** — at vælge, hvilken funktion der skal kaldes, og med hvilke argumenter.
- Hurtig, billig og privat iteration med dine egne data.

**SLM'er er svagere til:**

- Åbent ræsonnement med flere trin på tværs af en stor kontekst.
- Bred almenviden (de har set mindre og glemmer mere).

Den bedste strategi for lokale agenter er derfor: **lad SLM'en orkestrere, og lad værktøjerne klare det tunge arbejde.** Modellen behøver ikke at *kende* din kodebase — den skal vide, hvornår den skal kalde `read_file` og `search_docs`. Det udnytter SLM'ens styrker direkte.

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

**Microsoft Foundry Local** er et letvægts-runtime-miljø, der downloader, administrerer og betjener modeller udelukkende på din maskine. Den vigtigste funktion for os er, at det stiller et **OpenAI-kompatibelt HTTP-slutpunkt** til rådighed — det betyder, at OpenAI SDK'et og Microsoft Agent Frameworks OpenAI-klient kan bruges sammen med det ved blot at ændre `base_url`. Alt, hvad du har lært om at bygge agenter, kan overføres direkte; det eneste, der flyttes, er slutpunktet fra skyen til `localhost`.

Foundry Local vælger også automatisk den bedste modelversion til din hardware — en CPU-version, en CUDA-/GPU-version eller en NPU-version — så du behøver ikke finjustere manuelt for hver maskine.

### Opsætning

Installer Foundry Local (se [dokumentationen](https://learn.microsoft.com/azure/foundry-local/get-started) til dit operativsystem), og kontrollér derefter, at det fungerer:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Når tjenesten kører, har du et lokalt, OpenAI-kompatibelt slutpunkt (typisk `http://localhost:PORT/v1`). Notesbogen bruger `foundry-local-sdk` til at downloade og indlæse modellen og starte selve slutpunktet. Derefter læser den URL'en fra SDK'et, så du ikke behøver at hardkode porten.

## Funktionskald med Qwen: Derfor er det vigtigt

En agent er kun en agent, hvis den kan kalde værktøjer. Mange SLM'er kan chatte, men genererer upålidelige eller forkert formaterede værktøjskald. **Qwen** modeller er trænet til funktionskald og genererer konsekvent velformede strukturer til værktøjskald — præcis det, der gør en lokal chatmodel til en lokal *agent*.

Forløbet følger den velkendte løkke for værktøjskald, men kører på enheden:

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

Dokumentationssøgning er dér, hvor lokale agenter virkelig gør nytte. I stedet for at håbe, at SLM'en har husket dokumentationen til dit framework, indlejrer du dokumentationen i en **lokal vektordatabase** og lader agenten hente de relevante tekstafsnit efter behov.

Vi bruger **Chroma**, et indlejret vektorlager, der kører i processen uden en server, der skal administreres. Hele pipelinen er lokal: lokal indlejringsmodel → lokale vektorer → lokal hentning → lokal SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dette er det samme mønster for agentisk RAG som i lektion 5 — den eneste forskel er, at alle komponenter kører på din maskine.

## Lokale MCP-servere

[MCP](../11-agentic-protocols/README.md) er en transportprotokol, ikke en skytjeneste. En MCP-server kan køre som en lokal proces på `stdio`, hvor den stiller værktøjer til rådighed for din agent via standardprotokollen. Det giver dig mulighed for at genbruge det voksende økosystem af MCP-servere — adgang til filsystemet, Git-handlinger og databaseforespørgsler — helt offline.

Sikkerhedsforholdene er anderledes end i skyen, men sikkerheden er ikke fraværende: En lokal MCP-server kører stadig med din brugers tilladelser, så begræns, hvad den kan tilgå (en projektmappe, ikke hele din hjemmemappe) og behandl dens output som input, der skal valideres.

## Hybride mønstre mellem skyen og lokalt

Lokalt først betyder ikke kun lokalt. Modne systemer vælger, hvor de kører, ud fra følsomhed og sværhedsgrad:

| Situation | Hvor det kører |
| --- | --- |
| Følsom kode / data eller offline | **Lokal SLM** |
| Enkel, afgrænset opgave | **Lokal SLM** (billigt, hurtigt) |
| Svært ræsonnement i flere trin om ikke-følsomme data | **Cloudmodel** |
| Alt under et nedbrud | **Lokal SLM** (graceful forringelse) |

Dette afspejler idéen om **modelrouting** fra lektion 16 — bortset fra, at en af »modellerne« nu er din egen maskine. Et robust design skifter til lokalt, når skyen ikke er tilgængelig, så agentens kvalitet forringes i stedet for, at den helt holder op med at fungere.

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

## Praktisk øvelse: En lokal teknisk assistent

Åbn [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) og arbejd dig igennem den. Du bygger en **lokal teknisk assistent** der udelukkende kører på din arbejdsstation og kan:

1. **Kalder værktøjer** — via Qwen-funktionskald gennem Foundry Local.
2. **Udfører lokale filhandlinger** — viser og læser filer i en projektmappe.
3. **Analyserer kode** — rapporterer grundlæggende målinger for en kildefil.
4. **Søger i dokumentation** — lokal RAG over en dokumentationsmappe med Chroma.
5. **Bruger MCP** — opretter forbindelse til en lokal MCP-server (med mulighed for at springe trin over, hvis ingen er konfigureret).

Der bruges ikke inferens i skyen på noget tidspunkt.

### Gennemgang

Assistenten opretter forbindelse til Foundry Local via det OpenAI-kompatible slutpunkt, så agentkoden ser næsten identisk ud med koden fra skylektionerne — det er kun klienten, der ændres:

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

Værktøjerne er almindelige Python-funktioner, der er begrænset til en projektmappe:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Bemærk sandkassekontrollen — selv lokalt er et værktøj, der læser vilkårlige stier, en risiko. Notesbogen begrænser hvert værktøj til én enkelt projektrod.

## Test din viden

Test din forståelse, før du går videre til opgaven.

**1. Angiv to konkrete grunde til at køre en agent lokalt i stedet for i skyen.**

<details>
<summary>Svar</summary>

To af følgende: **privatliv** (kode og data forlader aldrig maskinen), **omkostninger** (ingen inferensregning pr. token), og **offlinefunktion** (fungerer uden netværk — i et fly, i et sikkert anlæg eller under et nedbrud). Lovmæssige/krav, der forbyder at sende data væk fra enheden, er en almindelig årsag til at prioritere privatliv.
</details>

**2. Hvad er den anbefalede arbejdsdeling mellem en SLM og dens værktøjer i en lokal agent, og hvorfor?**

<details>
<summary>Svar</summary>

Lad SLM'en **orkestrere** (vælge, hvilket værktøj der skal kaldes, og med hvilke argumenter) og lad **værktøjerne klare det tunge arbejde** (læse filer, hente dokumentation og beregne resultater). SLM'er er gode til afgrænsede beslutninger som valg af værktøj, men svagere til bred viden og ræsonnement med mange trin. Derfor udnytter det deres styrker at lade værktøjerne tage sig af arbejdet.
</details>

**3. Hvad gør det muligt at genbruge agentkode fra skyen med Foundry Local?**

<details>
<summary>Svar</summary>

Foundry Local stiller et **OpenAI-kompatibelt HTTP-slutpunkt**. til rådighed. OpenAI SDK'et og Agent Frameworks OpenAI-klient fungerer sammen med det, hvis du kun ændrer `base_url` (og bruger en lokal pladsholder som API-nøgle). Alt andet ved agentkoden forbliver det samme.
</details>

**4. Hvorfor bruger vi specifikt en Qwen-model med funktionskald i stedet for en hvilken som helst SLM?**

<details>
<summary>Svar</summary>

Fordi en agent skal generere pålidelige og velformede **værktøjskald**. Mange SLM'er kan chatte, men genererer forkert formaterede eller inkonsekvente strukturer til værktøjskald. Qwen-modeller er trænet til funktionskald og genererer konsekvente værktøjskald, hvilket gør en lokal chatmodel til en fungerende lokal agent.
</details>

**5. Hvilke komponenter i den lokale RAG-pipeline kører på maskinen?**

<details>
<summary>Svar</summary>

Dem alle: indlejringsmodellen, vektordatabasen (Chroma, på disken), hentningstrinnet og SLM'en. Dokumenter indlejres, gemmes og hentes lokalt og behandles af en lokal model — ingen komponent har forbindelse til skyen.
</details>

**6. En lokal MCP-server kører på din maskine. Gør det den automatisk sikker? Hvilken forholdsregel bør du stadig tage?**

<details>
<summary>Svar</summary>

Nej. En lokal MCP-server kører med din brugers tilladelser, så den kan tilgå alt, hvad du kan. Begræns den til det, den har brug for (for eksempel en enkelt projektmappe i stedet for hele din hjemmemappe) og behandl dens output som input, der skal valideres, før du handler på det.
</details>

**7. Beskriv en fornuftig hybrid routingsregel, der omfatter en lokal model.**

<details>
<summary>Svar</summary>

Send følsomme forespørgsler eller forespørgsler uden internetforbindelse til den lokale SLM; send enkle, afgrænsede opgaver til den lokale SLM for at opnå hastighed og lave omkostninger; send vanskeligt ræsonnement i flere trin om ikke-følsomme data til en cloudmodel; og skift til den lokale SLM, hvis skyen ikke er tilgængelig, så agentens kvalitet forringes gradvist i stedet for, at den holder op med at fungere. Dette er modelrouting (Lektion 16) med den lokale maskine som en af modellerne.
</details>

**8. Hvad er et realistisk minimum for RAM, når man kører den lokale agent i denne lektion, og hvad får man ud af mere RAM?**

<details>
<summary>Svar</summary>

Omkring **8 GB** er et realistisk minimum; 16 GB eller mere er behageligt. Med mere RAM kan du køre større og mere avancerede modeller og holde mere kontekst i hukommelsen. En GPU eller NPU gør inferensen hurtigere, men er ikke nødvendig — Foundry Local vælger en CPU-version, hvis ingen accelerator er tilgængelig.
</details>

## Opgave

Udvid den lokale tekniske assistent, så den bliver en **lokal dokumentationsgennemgår** for et lille projekt, du selv vælger (du kan bruge en af dette repos lektionmapper, hvis du vil).

Din aflevering skal:

1. **Indeksere en reel mappe med/dokumentationskode** i Chroma (med mindst fem filer).
2. **Tilføj et `find_todos` tool** der gennemgår projektet for `TODO`/`FIXME` kommentarer og returnerer dem med fil- og linjenummer — med samme sandkassetjek som `read_file`.
3. **Stil agenten tre spørgsmål** der tvinger den til at kombinere værktøjer: ét rent RAG-spørgsmål, ét der kræver, at den læser en bestemt fil, og ét der kræver, at den finder TODO'er.
4. **Mål det**: mål tiden for hvert af de tre svar, og notér dem i en Markdown-celle. Kommentér på, om svartiden er acceptabel for din tilsigtede arbejdsgang.

Skriv derefter et kort afsnit om **hvad du ville flytte til skyen, og hvad du ville beholde lokalt** for denne reviewer, og hvorfor. Du vurderes på, om de lokale komponenter er koblet korrekt sammen, og om din hybride ræsonnering er velbegrundet — ikke på modellens kvalitet.

## Opsummering

I denne lektion byggede du en agent, der kører udelukkende på din egen maskine:

- **SLM'er** bytter bredde ud med privatliv, lave omkostninger og offline-drift — og er bedst, når de **orkestrerer værktøjer** i stedet for selv at rumme al viden.
- **Foundry Local** leverer modeller på enheden via et **OpenAI-kompatibelt endpoint**, så din cloud-agentkode kan overføres med en ændring på én linje.
- **Qwen-modeller med funktionskald** muliggør pålidelige lokale værktøjskald — og dermed lokale *agenter* —
- **Lokal RAG** (Chroma) og **lokal MCP** giver agenten funktioner uden at forlade maskinen.
- **Hybridmønstre** lader dig dirigere efter følsomhed og sværhedsgrad, med lokal kørsel som en smidig reserve.

Dermed afsluttes forløbet om udrulning: I lektion 16 skalerede du agenter op med Microsoft Foundry, og i denne lektion skalerede du dem ned til en enkelt arbejdsstation. I næste lektion handler det om at holde udrullede agenter sikre.

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentation om Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation om Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentation om Qwen-funktionskald</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma-vektordatabase</a>

## Forrige lektion

[Udrulning af skalerbare agenter](../16-deploying-scalable-agents/README.md)

## Næste lektion

[Sikring af AI-agenter](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->