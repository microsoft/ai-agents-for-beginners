# Oprettelse af lokale AI-agenter med Microsoft Foundry Local og Qwen

![Oprettelse af lokale AI-agenter](../../../translated_images/da/lesson-17-thumbnail.f86434c595a408fc.webp)

Den forrige lektion skalerede agenter *op* i skyen. Denne bringer dem *ned* på en enkelt maskine. Når du er færdig, har du en fungerende ingeniørassistent, der ræsonnerer, kalder værktøjer, læser dine filer og søger i din dokumentation — **uden et eneste inferenskald til skyen.**

Hvorfor skulle du ønske det? Her er tre grunde, der ofte dukker op i praktisk ingeniørarbejde:

- **Privatliv.** Koden og dokumenterne forlader aldrig maskinen. Ingen prompt, ingen kodestump, ingen kundedata krydser netværksgrænsen.
- **Omkostninger.** Lokal inferens har ingen regning pr. token. Du kan iterere hele dagen for prisen på elektricitet.
- **Offline.** På et fly, i en sikker facilitet eller under et nedbrud fungerer agenten stadig.

Ulempen er, at du bytter en avanceret cloudmodel ud med en **Small Language Model (SLM)**, der kører på din CPU, GPU eller NPU. Denne lektion handler om at bygge agenter, der er *gode* inden for den begrænsning, i stedet for at lade, som om begrænsningen ikke findes.

## Introduktion

Denne lektion gennemgår:

- **Small Language Models (SLM'er)** — hvad de er, hvor de udmærker sig, og hvor de ikke gør.
- **Microsoft Foundry Local** — et runtime-miljø, der downloader og serverer modeller på enheden via et **OpenAI-kompatibelt API**.
- **Qwen-modeller med funktionskald** — SLM'er, der pålideligt producerer værktøjskald, hvilket gør lokale *agenter* (ikke kun lokal chat) mulige.
- **Lokale værktøjer, lokal RAG og lokal MCP** — at give agenten funktionalitet uden skyen.
- **Hybride mønstre** — hvornår du skal holde tingene lokale, og hvornår du skal bruge skyen.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du:

- Forklarer afvejningerne ved SLM'er og vælger passende anvendelser til lokale agenter.
- Serverer en Qwen-model lokalt med Foundry Local og forbinder til den via det OpenAI-kompatible slutpunkt.
- Bygger en agent med værktøjskald, der kører udelukkende på din arbejdsstation.
- Tilføjer lokal RAG over dine egne dokumenter ved hjælp af en lokal vektordatabase (Chroma).
- Forbinder agenten til en lokal MCP-server og ræsonnerer over hybride lokale/cloud-baserede løsninger.

## Forudsætninger

Denne lektion forudsætter, at du har gennemført de tidligere lektioner og er fortrolig med:

- [Værktøjsbrug](../04-tool-use/README.md) (lektion 4) og [Agentic RAG](../05-agentic-rag/README.md) (lektion 5).
- [Agentiske protokoller / MCP](../11-agentic-protocols/README.md) (lektion 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lektion 14).

Du skal også bruge:

- En udviklerarbejdsstation. **8 GB RAM er et realistisk minimum**; 16 GB+ er komfortabelt. En GPU eller NPU hjælper, men er ikke påkrævet.
- **Microsoft Foundry Local** installeret (se afsnittet om opsætning nedenfor).
- Python 3.12+ og pakkerne i repositoriets [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` og `chromadb` til denne lektion.

## Small Language Models: Det rette værktøj til lokalt arbejde

En avanceret cloudmodel har hundredvis af milliarder parametre og et datacenter bag sig. En SLM har nogle få milliarder parametre og skal kunne være i din bærbare computers RAM. Den forskel sætter klare forventninger.

**SLM'er er gode til:**

- Strukturerede, afgrænsede opgaver — klassificering, udtræk og opsummering af et kendt dokument.
- **Værktøjskald** — at beslutte, hvilken funktion der skal kaldes, og med hvilke argumenter.
- Hurtig, billig og privat iteration på dine egne data.

**SLM'er er svagere til:**

- Åbne ræsonnementer med flere trin på tværs af en stor kontekst.
- Bred almenviden (de har set mindre og glemmer mere).

Den bedste strategi for lokale agenter er derfor: **Lad SLM'en orkestrere, og lad værktøjerne tage det tunge læs.** Modellen behøver ikke at *kende* din kodebase — den skal vide, hvornår den skal kalde `read_file` og `search_docs`. Det udnytter SLM'ens styrker direkte.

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

**Microsoft Foundry Local** er et letvægts-runtime-miljø, der downloader, administrerer og serverer modeller udelukkende på din maskine. Den vigtigste funktion for os er, at det eksponerer et **OpenAI-kompatibelt HTTP-slutpunkt** — hvilket betyder, at OpenAI SDK'et og Microsoft Agent Frameworks OpenAI-klient fungerer med det, hvis du blot ændrer `base_url`. Alt, hvad du har lært om at bygge agenter, kan overføres direkte; kun slutpunktet flyttes fra skyen til `localhost`.

Foundry Local vælger også automatisk den bedste version af en model til din hardware — en CPU-version, en CUDA/GPU-version eller en NPU-version — så du ikke skal optimere manuelt for hver maskine.

### Opsætning

Installer Foundry Local (se [dokumentationen](https://learn.microsoft.com/azure/foundry-local/get-started) til dit operativsystem), og bekræft derefter, at det fungerer:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Når tjenesten kører, har du et lokalt, OpenAI-kompatibelt slutpunkt (typisk `http://localhost:PORT/v1`). Notesbogen bruger `foundry-local-sdk` til at downloade og indlæse modellen og til selv at starte slutpunktet, og læser derefter URL'en fra SDK'et, så du ikke behøver at hardcode porten.

## Funktionskald i Qwen: Hvorfor det er vigtigt

En agent er kun en agent, hvis den kan kalde værktøjer. Mange SLM'er kan chatte, men producerer upålidelige, fejlformaterede værktøjskald. **Qwen**-modeller er trænet til funktionskald og udsender konsekvent velformede strukturer for værktøjskald — og det er netop det, der forvandler en lokal chatmodel til en lokal *agent*.

Forløbet er den velkendte standardløkke for værktøjskald, blot kørende på enheden:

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

Dokumentsøgning er dér, hvor lokale agenter viser deres værd. I stedet for at håbe på, at SLM'en har husket dokumentationen til dit framework, indlejrer du dokumentationen i en **lokal vektordatabase** og lader agenten hente de relevante tekststykker efter behov.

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

Dette er det samme Agentic RAG-mønster som i lektion 5 — den eneste ændring er, at alle komponenter kører på din maskine.

## Lokale MCP-servere

[MCP](../11-agentic-protocols/README.md) er en transportmekanisme, ikke en cloudtjeneste. En MCP-server kan køre som en lokal proces på `stdio` og eksponere værktøjer for din agent via standardprotokollen. Det giver dig mulighed for at genbruge det voksende økosystem af MCP-servere — filsystemadgang, git-operationer, databaseforespørgsler — helt offline.

Sikkerhedsforholdene er anderledes end i skyen, men sikkerhed er stadig relevant: En lokal MCP-server kører stadig med din brugers tilladelser, så afgræns, hvad den kan tilgå (en projektmappe, ikke hele din hjemmemappe), og behandl dens output som input, der skal valideres.

## Hybride cloud- og lokale mønstre

Lokal først betyder ikke kun lokalt. Modne systemer dirigerer efter følsomhed og sværhedsgrad:

| Situation | Hvor det kører |
| --- | --- |
| Følsom kode / data eller offline | **Lokal SLM** |
| Enkel, afgrænset opgave | **Lokal SLM** (billig, hurtig) |
| Svært ræsonnement med flere trin på ikke-følsomme data | **Cloudmodel** |
| Alt under et nedbrud | **Lokal SLM** (graceful degradation) |

Dette afspejler idéen om **modelruting** fra lektion 16 — bortset fra at en af "modellerne" nu er din egen maskine. Et robust design falder tilbage på lokalt, når skyen ikke er tilgængelig, så agentens kvalitet forringes i stedet for, at den svigter helt.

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

Åbn [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb), og arbejd dig igennem den. Du bygger en **lokal ingeniørassistent**, der kører udelukkende på din arbejdsstation og kan:

1. **Kalder værktøjer** — via Qwen-funktionskald gennem Foundry Local.
2. **Udfører lokale filhandlinger** — viser og læser filer i en projektmappe.
3. **Analyserer kode** — rapporterer grundlæggende målinger for en kildefil.
4. **Søger i dokumentation** — lokal RAG over en dokumentationsmappe med Chroma.
5. **Bruger MCP** — forbinder til en lokal MCP-server (med mulighed for at springe over, hvis ingen er konfigureret).

Der bruges ikke inferens i skyen på noget tidspunkt.

### Gennemgang

Assistenten opretter forbindelse til Foundry Local via det OpenAI-kompatible slutpunkt, så agentkoden ser næsten identisk ud med koden fra cloudlektionerne — kun klienten ændres:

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

Værktøjerne er almindelige Python-funktioner, der er afgrænset til en projektmappe:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Bemærk sandkassekontrollen — selv lokalt udgør et værktøj, der læser vilkårlige stier, en risiko. Notesbogen afgrænser hvert værktøj til én projektrod.

## Vidensquiz

Test din forståelse, før du går videre til opgaven.

**1. Angiv to konkrete grunde til at køre en agent lokalt i stedet for i skyen.**

<details>
<summary>Svar</summary>

To af følgende: **privatliv** (kode og data forlader aldrig maskinen), **omkostninger** (ingen inferensregning pr. token) og **offlinefunktion** (fungerer uden netværk — på et fly, i en sikker facilitet eller under et nedbrud). Lovgivningsmæssige krav eller krav om overholdelse, der forbyder at sende data væk fra enheden, er en almindelig årsag til at prioritere privatliv.
</details>

**2. Hvad er den anbefalede arbejdsdeling mellem en SLM og dens værktøjer i en lokal agent, og hvorfor?**

<details>
<summary>Svar</summary>

Lad SLM'en **orkestrere** (beslutte, hvilket værktøj der skal kaldes, og med hvilke argumenter), og lad **værktøjerne tage det tunge læs** (læse filer, hente dokumenter og beregne resultater). SLM'er er gode til afgrænsede beslutninger som valg af værktøj, men svagere til bred viden og langvarigt ræsonnement med flere trin, så det er en god udnyttelse af deres styrker at lade værktøjerne gøre arbejdet.
</details>

**3. Hvad gør det muligt at genbruge agentkode fra skyen med Foundry Local?**

<details>
<summary>Svar</summary>

Foundry Local eksponerer et **OpenAI-kompatibelt HTTP-slutpunkt**. OpenAI SDK'et og Agent Frameworks OpenAI-klient fungerer med det ved kun at ændre `base_url` (og bruge en lokal pladsholder-API-nøgle). Alt andet ved agentkoden forbliver det samme.
</details>

**4. Hvorfor bruger vi specifikt en Qwen-model med funktionskald frem for en hvilken som helst SLM?**

<details>
<summary>Svar</summary>

Fordi en agent skal kunne producere pålidelige, velformede **værktøjskald**. Mange SLM'er kan chatte, men udsender fejlformaterede eller inkonsistente strukturer for værktøjskald. Qwen-modeller er trænet til funktionskald og producerer konsistente værktøjskald, hvilket forvandler en lokal chatmodel til en fungerende lokal agent.
</details>

**5. Hvilke komponenter i den lokale RAG-pipeline kører på maskinen?**

<details>
<summary>Svar</summary>

Alle sammen: indlejringsmodellen, vektordatabasen (Chroma, på disken), hentningstrinnet og SLM'en. Dokumenter indlejres lokalt, gemmes lokalt, hentes lokalt og behandles af en lokal model — ingen komponent har kontakt med skyen.
</details>

**6. En lokal MCP-server kører på din maskine. Betyder det, at den automatisk er sikker? Hvilken forholdsregel bør du stadig tage?**

<details>
<summary>Svar</summary>

Nej. En lokal MCP-server kører med din brugers tilladelser, så den kan tilgå alt, hvad du kan. Afgræns den til det, den har brug for (for eksempel én projektmappe i stedet for hele din hjemmemappe), og behandl dens output som input, der skal valideres, før du handler på det.
</details>

**7. Beskriv en fornuftig hybrid routingsregel, der omfatter en lokal model.**

<details>
<summary>Svar</summary>

Send følsomme anmodninger eller anmodninger, der skal behandles offline, til den lokale SLM; send enkle, afgrænsede opgaver til den lokale SLM for at opnå hastighed og lave omkostninger; send vanskeligt ræsonnement med flere trin på ikke-følsomme data til en cloudmodel; og gå tilbage til den lokale SLM, hvis skyen ikke er tilgængelig, så agentens kvalitet forringes gradvist i stedet for, at den svigter. Dette er modelruting (lektion 16), hvor den lokale maskine er en af modellerne.
</details>

**8. Hvad er et realistisk minimum for RAM til at køre den lokale agent i denne lektion, og hvad får du ud af mere RAM?**

<details>
<summary>Svar</summary>

Omkring **8 GB** er et realistisk minimum; 16 GB+ er komfortabelt. Med mere RAM kan du køre større og mere kapable modeller og holde mere kontekst i hukommelsen. En GPU eller NPU øger inferenshastigheden, men er ikke påkrævet — Foundry Local vælger en CPU-version, når der ikke er en accelerator tilgængelig.
</details>

## Opgave

Udvid den lokale ingeniørassistent til en **lokal dokumentationsgennemlæser** for et lille projekt efter eget valg (brug gerne en af dette repos lektionmapper).

Din aflevering skal:

1. **Indeksere en rigtig dokumentations-/kodemappe** i Chroma (mindst fem filer).
2. **Tilføj et `find_todos`-værktøj**, der scanner projektet efter kommentarer med `TODO`/`FIXME` og returnerer dem med fil- og linjenummer — med samme sandkassetjek som `read_file`.
3. **Stil agenten tre spørgsmål**, der tvinger den til at kombinere værktøjer: ét rent RAG-spørgsmål, ét, der kræver læsning af en bestemt fil, og ét, der kræver, at den finder TODO'er.
4. **Mål det**: Tag tid på hvert af de tre svar, og notér dem i en markdown-celle. Kommentér på, om svartiden er acceptabel for din tiltænkte arbejdsgang.

Skriv derefter et kort afsnit om, **hvad du ville flytte til skyen, og hvad du ville beholde lokalt** for denne reviewer, og hvorfor. Du bliver bedømt på, om de lokale komponenter er koblet korrekt sammen, og om din hybride ræsonnering er velbegrundet — ikke på modellens kvalitet.

## Opsummering

I denne lektion byggede du en agent, der kører udelukkende på din egen maskine:

- **SLM'er** bytter bredde ud med privatliv, omkostninger og offline-drift — og er bedst, når de **orkestrerer værktøjer** frem for selv at rumme al viden.
- **Foundry Local** stiller modeller til rådighed på enheden via et **OpenAI-kompatibelt endpoint**, så din cloud-agentkode kan overføres med én enkelt linjeændring.
- **Qwen-modeller med funktionskald** gør pålidelige lokale værktøjskald — og dermed lokale *agenter* — mulige.
- **Lokal RAG** (Chroma) og **lokal MCP** giver agenten funktionalitet uden at forlade maskinen.
- **Hybride mønstre** lader dig dirigere efter følsomhed og sværhedsgrad, med en lokal løsning som et problemfrit alternativ.

Dette fuldender udrulningsforløbet: Lektion 16 skalerede agenter op til Microsoft Foundry, og denne lektion skalerede dem ned til en enkelt arbejdsstation. Den næste lektion handler om at holde udrullede agenter sikre.

## Yderligere ressourcer

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentation til Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation til Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentation til Qwen-funktionskald</a>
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