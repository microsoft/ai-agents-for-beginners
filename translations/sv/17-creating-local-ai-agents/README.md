# Skapa Lokala AI-agenter med Microsoft Foundry Local och Qwen

![Skapa Lokala AI-agenter](../../../translated_images/sv/lesson-17-thumbnail.f86434c595a408fc.webp)

Föregående lektion skalade agenter *upp* i molnet. Denna tar dem *ner* på en enda maskin. I slutet kommer du att ha en fungerande ingenjörsassistent som resonerar, anropar verktyg, läser dina filer och söker i din dokumentation — **utan ett enda molninferens-anrop.**

Varför skulle du vilja det? Tre skäl som ständigt dyker upp i verkligt ingenjörsarbete:

- **Sekretess.** Koden och dokumenten lämnar aldrig maskinen. Ingen prompt, inget utdrag, inga kunddata korsar nätverksgränsen.
- **Kostnad.** Lokal inferens har ingen avgift per token. Du kan iterera hela dagen för priset av elektricitet.
- **Offline.** På ett flygplan, i en säker anläggning eller vid ett strömavbrott fungerar agenten fortfarande.

Problemet är att du byter ut en frontlinjemolnmodell mot en **Small Language Model (SLM)** som körs på din CPU, GPU eller NPU. Den här lektionen handlar om att bygga agenter som är *bra* inom den begränsningen snarare än att låtsas att begränsningen inte finns.

## Introduktion

Denna lektion kommer att täcka:

- **Small Language Models (SLMs)** — vad de är, var de glänser och var de inte gör det.
- **Microsoft Foundry Local** — en runtime som laddar ner och serverar modeller på enheten genom ett **OpenAI-kompatibelt API**.
- **Qwen funktionsanropsmodeller** — SLM:er som pålitligt producerar verktygsanrop, vilket är vad som gör lokala *agenter* (inte bara lokal chatt) möjliga.
- **Lokala verktyg, lokal RAG och lokal MCP** — ger agenten kapacitet utan molnet.
- **Hybridmönster** — när man ska hålla saker lokala och när man ska använda molnet.

## Lärandemål

Efter att ha slutfört denna lektion kommer du att kunna:

- Förklara avvägningarna med SLM:er och välja lämpliga användningsfall för lokala agenter.
- Servera en Qwen-modell lokalt med Foundry Local och ansluta till den via det OpenAI-kompatibla slutpunkten.
- Bygga en verktygsanropande agent som körs helt på din arbetsstation.
- Lägga till lokal RAG över dina egna dokument med en lokal vektordatabas (Chroma).
- Ansluta agenten till en lokal MCP-server och resonera kring hybrida lokala/moln-design.

## Förkunskaper

Denna lektion förutsätter att du har slutfört tidigare lektioner och känner dig bekväm med:

- [Verktygsanvändning](../04-tool-use/README.md) (Lektion 4) och [Agentic RAG](../05-agentic-rag/README.md) (Lektion 5).
- [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Lektion 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lektion 14).

Du behöver också:

- En utvecklararbetsstation. **8 GB RAM är ett realistiskt minimum**; 16 GB+ är bekvämt. En GPU eller NPU hjälper men krävs inte.
- **Microsoft Foundry Local** installerat (se installationsavsnittet nedan).
- Python 3.12+ och paketen i repot [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` och `chromadb` för denna lektion.

## Small Language Models: Det Rätta Verktyget för Lokalt Arbete

En frontlinjemolnmodell har hundratals miljarder parametrar och ett datacenter bakom sig. En SLM har några miljarder parametrar och måste rymmas i din laptops RAM. Den skillnaden sätter tydliga förväntningar.

**SLM:er är bra på:**

- Strukturerade, begränsade uppgifter — klassificering, extraktion, sammanfattning av ett känt dokument.
- **Verktygsanrop** — att avgöra vilken funktion som ska anropas och med vilka argument.
- Snabb, billig, privat iteration på dina egna data.

**SLM:er är svagare på:**

- Öppna, flerstegsresonemang över stort sammanhang.
- Brett världskunskap (de har sett mindre och glömmer mer).

Den vinnande strategin för lokala agenter är därför: **låt SLM:en orkestrera och låt verktygen göra det tunga arbetet.** Modellen behöver inte *känna till* din kodbas — den behöver veta när den ska anropa `read_file` och `search_docs`. Det spelar direkt till en SLM:s styrkor.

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

**Microsoft Foundry Local** är en lättviktig runtime som laddar ner, hanterar och serverar modeller helt på din maskin. Dess viktigaste funktion för oss är att den exponerar en **OpenAI-kompatibel HTTP-slutpunkt** — vilket betyder att OpenAI SDK och Microsoft Agent Frameworks OpenAI-klient fungerar mot den med bara en ändring av `base_url`. Allt du lärt dig om att bygga agenter överförs direkt; bara slutpunkten flyttas från molnet till `localhost`.

Foundry Local väljer också automatiskt bästa byggversion av en modell för din hårdvara — en CPU-version, en CUDA/GPU-version eller en NPU-version — så du behöver inte optimera per maskin.

### Installation

Installera Foundry Local (se [dokumentationen](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) för ditt OS), och bekräfta att den fungerar:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

När tjänsten körs har du en lokal, OpenAI-kompatibel slutpunkt (vanligtvis `http://localhost:PORT/v1`). Notebooken använder `foundry-local-sdk` för att ladda ner och ladda modellen och för att starta slutpunkten själv, sedan läser den URL:en från SDK:t så att du slipper hårdkoda porten.

## Qwen Funktionsanrop: Varför det är Viktigt

En agent är bara en agent om den kan anropa verktyg. Många SLM:er kan chatta men producerar opålitliga, felaktigt formade verktygsanrop. **Qwen**-modeller är tränade för funktionsanrop och levererar konsekvent välformade verktygsanropsstrukturer — vilket är vad som förvandlar en lokal chattmodell till en lokal *agent*.

Flödet är den standardiserade verktygsanropsslingan du redan känner till, bara att den körs på enheten:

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

Dokumentationssökning är där lokala agenter verkligen visar sitt värde. Istället för att hoppas att SLM:en har memorerat ditt ramverks dokumentation bäddar du in dessa dokument i en **lokal vektordatabas** och låter agenten hämta relevanta delar vid behov.

Vi använder **Chroma**, en inbäddad vektorbutik som körs i samma process utan server att hantera. Pipelinjen är helt lokal: lokal inbäddningsmodell → lokala vektorer → lokal hämtning → lokal SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Detta är samma Agentic RAG-mönster från Lektion 5 — enda skillnaden är att varje komponent körs på din maskin.

## Lokala MCP-servrar

[MCP](../11-agentic-protocols/README.md) är en transport, inte en molntjänst. En MCP-server kan köras som en lokal process på `stdio` och exponerar verktyg till din agent över standardprotokollet. Detta låter dig återanvända det växande ekosystemet av MCP-servrar — filsystemstillgång, git-operationer, databasfrågor — helt offline.

Säkerhetsläget skiljer sig från molnet men är inte obefintligt: en lokal MCP-server körs fortfarande med dina användarbehörigheter, så begränsa vad den kan nå (en projektmapp, inte hela din hemmamapp) och behandla dess utdata som indata att validera.

## Hybrida Moln- och Lokalmönster

Lokalt som första prioritet betyder inte endast lokalt. Mogna system dirigerar efter känslighet och svårighet:

| Situation | Var det körs |
| --- | --- |
| Känslig kod / data, eller offline | **Lokal SLM** |
| Enkel, begränsad uppgift | **Lokal SLM** (billigt, snabbt) |
| Svårt flerstegsresonemang på icke-känslig data | **Molnmodell** |
| Allt under ett strömavbrott | **Lokal SLM** (graciös degradering) |

Detta speglar idén om **modellroutning** från Lektion 16 — förutom att en av "modellerna" nu är din egen maskin. En robust design faller tillbaka på lokal om molnet inte är tillgängligt, så agenten degraderas i kvalitet istället för att helt misslyckas.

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

## Praktisk Lab: En Lokal Ingenjörsassistent

Öppna [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) och arbeta dig igenom den. Du kommer att bygga en **lokal ingenjörsassistent** som körs helt på din arbetsstation och kan:

1. **Anropa verktyg** — via Qwen funktionsanrop genom Foundry Local.
2. **Utföra lokala filoperationer** — lista och läsa filer i en projektmapp.
3. **Analysera kod** — rapportera grundläggande mått på en källfil.
4. **Söka i dokumentation** — lokal RAG över en dokumentationsmapp med Chroma.
5. **Använda MCP** — ansluta till en lokal MCP-server (med graciös bortfallshantering om ingen är konfigurerad).

Ingen molninferens används alls.

### Genomgång

Assistenten ansluter till Foundry Local via den OpenAI-kompatibla slutpunkten, så agentkoden ser nästan identisk ut med molnlektionerna — bara klienten ändras:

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

Verktygen är vanliga Python-funktioner avgränsade till en projektmapp:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Observera sandbox-kontrollen — även lokalt är ett verktyg som läser godtyckliga sökvägar en risk. Notebooken håller varje verktyg avgränsat till en enskild projektrot.

## Kunskapskontroll

Testa din förståelse innan du går vidare till uppgiften.

**1. Ge två konkreta skäl till att köra en agent lokalt istället för i molnet.**

<details>
<summary>Svar</summary>

Några av: **sekretess** (kod och data lämnar aldrig maskinen), **kostnad** (ingen avgift per token inferens), och **offline-förmåga** (fungerar utan nätverk — på ett flygplan, i en säker anläggning eller vid strömavbrott). Regulatoriska/efterlevnadskrav som förbjuder att skicka data utanför enheten är en vanlig drivkraft för sekretess-skäl.
</details>

**2. Vad är den rekommenderade arbetsfördelningen mellan en SLM och dess verktyg i en lokal agent, och varför?**

<details>
<summary>Svar</summary>

Låt SLM:en **orkestrera** (bestämma vilket verktyg som ska anropas och med vilka argument) och låt **verktygen göra det tunga arbetet** (läsa filer, hämta dokumentation, beräkna resultat). SLM:er är starka på begränsade beslut som verktygsval men svagare på bred kunskap och långa flerstegsresonemang, så att lita på verktyg spelar till deras styrkor.
</details>

**3. Vad gör det möjligt att återanvända molnagentkod med Foundry Local?**

<details>
<summary>Svar</summary>

Foundry Local exponerar en **OpenAI-kompatibel HTTP-slutpunkt**. OpenAI SDK och Agent Frameworks OpenAI-klient fungerar mot den genom att bara ändra `base_url` (och använda en lokal platshållar-API-nyckel). Allt annat i agentkoden förblir samma.
</details>

**4. Varför använder vi specifikt en Qwen funktionsanropsmodell snarare än någon SLM?**

<details>
<summary>Svar</summary>

För att en agent måste producera pålitliga, välformade **verktygsanrop**. Många SLM:er kan chatta men avger felaktiga eller inkonsekventa verktygsanropsstrukturer. Qwen-modeller är tränade för funktionsanrop och producerar konsekventa verktygsanrop, vilket gör att en lokal chattmodell blir en fungerande lokal agent.
</details>

**5. Vilka komponenter körs på maskinen i den lokala RAG-pipelinen?**

<details>
<summary>Svar</summary>

Alla: inbäddningsmodellen, vektordatabasen (Chroma, på disk), hämtningsteget och SLM:en. Dokument bäddas in lokalt, lagras lokalt, hämtas lokalt och resonerar över av en lokal modell — ingen komponent rör vid molnet.
</details>

**6. En lokal MCP-server körs på din maskin. Gör det automatiskt den säker? Vilken försiktighet bör du fortfarande vidta?**

<details>
<summary>Svar</summary>

Nej. En lokal MCP-server körs med dina användarbehörigheter, så den kan nå allt som du kan. Begränsa den till vad den behöver (till exempel en enskild projektmapp istället för hela din hemmamapp) och behandla dess utdata som indata att validera innan du agerar på dem.
</details>

**7. Beskriv en rimlig hybrid routningsregel som inkluderar en lokal modell.**

<details>
<summary>Svar</summary>

Rutta känsliga eller offline-förfrågningar till den lokala SLM:en; rutta enkla begränsade uppgifter till den lokala SLM:en för hastighet och kostnad; rutta svåra flerstegsresonemang på icke-känslig data till en molnmodell; och falla tillbaka på den lokala SLM:en om molnet inte är tillgängligt så att agenten degraderas graciöst istället för att misslyckas. Detta är modellroutning (Lektion 16) med den lokala maskinen som en av modellerna.
</details>

**8. Vad är en realistisk minnesmängd (RAM) för att köra den lokala agenten i denna lektion, och vad får du med mer RAM?**

<details>
<summary>Svar</summary>

Cirka **8 GB** är ett realistiskt minimum; 16 GB+ är bekvämt. Mer RAM låter dig köra större, mer kapabla modeller och behålla mer kontext i minnet. En GPU eller NPU snabbar upp inferens men är inte nödvändigt — Foundry Local väljer en CPU-version när ingen accelerator finns tillgänglig.
</details>

## Uppgift

Utvidga den lokala ingenjörsassistenten till en **lokal dokumentationsgranskare** för ett litet projekt du själv väljer (använd gärna en av lektionens mappar i det här repot).

Din inlämning ska:

1. **Indexera en verklig dokumentations-/kodmapp** i Chroma (minst fem filer).
2. **Lägg till ett `find_todos`-verktyg** som skannar projektet efter `TODO`/`FIXME`-kommentarer och returnerar dem med fil och radnummer — med samma sandlådekontroll som `read_file`.
3. **Ställ tre frågor till agenten** som tvingar den att kombinera verktyg: en ren RAG-fråga, en som kräver att läsa en specifik fil, och en som kräver att hitta TODOs.
4. **Mät det**: tidtag varje av de tre svaren och notera dem i en markdowncell. Kommentera om latenstiden är acceptabel för din avsedda arbetsflöde.

Skriv sedan ett kort stycke om **vad du skulle flytta till molnet och vad du skulle behålla lokalt** för denna granskare, och varför. Du bedöms utifrån om de lokala komponenterna är korrekt kopplade och om din hybridresonemang är hållbart — inte på modellkvalitet.

## Sammanfattning

I denna lektion byggde du en agent som körs helt på din egen dator:

- **SLMs** byter ut bredd mot integritet, kostnad och offlinefunktion — och glänser när de **orkestrerar verktyg** snarare än att bära all kunskap själva.
- **Foundry Local** levererar modeller på enheten bakom en **OpenAI-kompatibel endpoint**, så din molnagentkod överförs med en rad ändring.
- **Qwen-funktionsanropande modeller** gör pålitliga lokala verktygsanrop — och därmed lokala *agenter* — möjliga.
- **Lokal RAG** (Chroma) och **lokal MCP** ger agenten kapacitet utan att lämna maskinen.
- **Hybridmönster** låter dig rutta efter känslighet och svårighet, med lokalt som en smidig reservlösning.

Detta slutför distributionsbågen: Lektion 16 skalerade upp agenter till Microsoft Foundry, och denna lektion skalade ner dem till en enda arbetsstation. Nästa lektion handlar om att hålla distribuerade agenter säkra.

## Ytterligare resurser

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local dokumentation</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry dokumentation</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen funktionsanropsdokumentation</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vektordatabas</a>

## Föregående lektion

[Distribuera skalbara agenter](../16-deploying-scalable-agents/README.md)

## Nästa lektion

[Säkra AI-agenter](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->