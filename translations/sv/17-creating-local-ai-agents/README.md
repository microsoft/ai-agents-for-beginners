# Skapa lokala AI-agenter med Microsoft Foundry Local och Qwen

![Skapa lokala AI-agenter](../../../translated_images/sv/lesson-17-thumbnail.f86434c595a408fc.webp)

I föregående lektion skalade vi *upp* agenter till molnet. Den här lektionen tar dem *ned* till en enda dator. När du är klar har du en fungerande ingenjörsassistent som resonerar, anropar verktyg, läser dina filer och söker i dokumentationen – **utan ett enda inferensanrop till molnet.**

Varför skulle du vilja göra det? Tre anledningar som ofta dyker upp i verkligt ingenjörsarbete:

- **Sekretess.** Koden och dokumenten lämnar aldrig datorn. Ingen prompt, inget kodutdrag och inga kunddata passerar nätverksgränsen.
- **Kostnad.** Lokal inferens har ingen kostnad per token. Du kan iterera hela dagen till priset av elen.
- **Offline.** På ett flygplan, i en säker anläggning eller under ett avbrott fortsätter agenten att fungera.

Haken är att du byter ut en molnmodell i framkant mot en **liten språkmodell (SLM)** som körs på din CPU, GPU eller NPU. Den här lektionen handlar om att bygga agenter som är *bra* inom den begränsningen i stället för att låtsas som om den inte finns.

## Introduktion

Den här lektionen tar upp:

- **Små språkmodeller (SLM:er)** – vad de är, vad de passar bra för och vad de inte passar för.
- **Microsoft Foundry Local** – en körmiljö som laddar ned och kör modeller på enheten via ett **OpenAI-kompatibelt API**.
- **Qwen-modeller för funktionsanrop** – SLM:er som tillförlitligt skapar verktygsanrop, vilket gör *agenter* (mer än bara lokal chatt) möjliga.
- **Lokala verktyg, lokal RAG och lokal MCP** – ge agenten funktioner utan molnet.
- **Hybridmönster** – när du bör hålla saker lokala och när du bör använda molnet.

## Lärandemål

När du har slutfört den här lektionen vet du hur du ska:

- Förklara avvägningarna med SLM:er och välja lämpliga användningsfall för lokala agenter.
- Köra en Qwen-modell lokalt med Foundry Local och ansluta till den via den OpenAI-kompatibla slutpunkten.
- Bygga en verktygsanropande agent som körs helt på din arbetsstation.
- Lägga till lokal RAG över dina egna dokument med en lokal vektordatabas (Chroma).
- Ansluta agenten till en lokal MCP-server och resonera kring hybridlösningar med lokal/molnkörning.

## Förkunskaper

Den här lektionen förutsätter att du har slutfört de tidigare lektionerna och känner dig bekväm med:

- [Verktygsanvändning](../04-tool-use/README.md) (lektion 4) och [agentbaserad RAG](../05-agentic-rag/README.md) (lektion 5).
- [Agentprotokoll / MCP](../11-agentic-protocols/README.md) (lektion 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (lektion 14).

Du behöver också:

- En utvecklingsarbetsstation. **8 GB RAM är ett realistiskt minimum**; 16 GB eller mer är lagom. En GPU eller NPU hjälper, men krävs inte.
- **Microsoft Foundry Local** installerat (se installationsavsnittet nedan).
- Python 3.12+ och paketen i lagringsplatsen [`requirements.txt`](../../../requirements.txt), samt `foundry-local-sdk` (2.x), `openai`, och `chromadb` för den här lektionen.

## Små språkmodeller: rätt verktyg för lokalt arbete

En molnmodell i framkant har hundratals miljarder parametrar och ett datacenter bakom sig. En SLM har några miljarder parametrar och måste få plats i din bärbara dators RAM. Den skillnaden sätter tydliga förväntningar.

**SLM:er är bra på:**

- Strukturerade, avgränsade uppgifter – klassificering, extrahering och sammanfattning av ett känt dokument.
- **Verktygsanrop** – att avgöra vilken funktion som ska anropas och med vilka argument.
- Snabb, billig och privat iteration med dina egna data.

**SLM:er är svagare på:**

- Öppen resonering i flera steg över stora kontexter.
- Bred allmänkunskap (de har sett mindre och glömmer mer).

Den vinnande strategin för lokala agenter är därför: **låt SLM:en samordna och låt verktygen göra grovjobbet.** Modellen behöver inte *känna till* din kodbas – den behöver veta när den ska anropa `read_file` och `search_docs`. Det passar SLM:ens styrkor perfekt.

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

**Microsoft Foundry Local** är en lättviktig körmiljö som laddar ned, hanterar och kör modeller helt på din dator. Den viktigaste funktionen för oss är att den tillhandahåller en **OpenAI-kompatibel HTTP-slutpunkt** – vilket innebär att OpenAI SDK och OpenAI-klienten i Microsoft Agent Framework fungerar med den genom att du bara ändrar `base_url`. Allt du lärt dig om att bygga agenter kan användas direkt; det är bara slutpunkten som flyttas från molnet till `localhost`.

Foundry Local väljer också automatiskt den bästa modellversionen för din maskinvara – en CPU-version, en CUDA-/GPU-version eller en NPU-version – så du behöver inte optimera manuellt för varje dator.

### Konfiguration

Installera Foundry Local (se [dokumentationen](https://learn.microsoft.com/azure/foundry-local/get-started) för ditt operativsystem), och bekräfta sedan att det fungerar:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

När tjänsten körs har du en lokal, OpenAI-kompatibel slutpunkt (vanligtvis `http://localhost:PORT/v1`). Anteckningsboken använder `foundry-local-sdk` för att ladda ned och läsa in modellen samt starta själva slutpunkten. Sedan hämtar den URL:en från SDK:t, så du behöver inte hårdkoda porten.

## Qwen-funktionsanrop: varför det är viktigt

En agent är bara en agent om den kan anropa verktyg. Många SLM:er kan chatta men skapar opålitliga och felaktigt formaterade verktygsanrop. **Qwen** -modeller tränas för funktionsanrop och producerar konsekvent välformade strukturer för verktygsanrop – vilket är precis det som gör en lokal chattmodell till en lokal *agent*.

Flödet är den vanliga verktygsanropsloopen som du redan känner till, men den körs på enheten:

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

Dokumentsökning är ett område där lokala agenter verkligen kommer till sin rätt. I stället för att hoppas att SLM:en har memorerat dokumentationen för ditt ramverk bäddar du in dokumentationen i en **lokal vektordatabas** och låter agenten hämta relevanta textavsnitt vid behov.

Vi använder **Chroma**, ett inbäddat vektorlager som körs i samma process och inte kräver någon server att hantera. Hela processen är lokal: lokal inbäddningsmodell → lokala vektorer → lokal hämtning → lokal SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Det här är samma agentbaserade RAG-mönster som i lektion 5 – den enda skillnaden är att varje komponent körs på din dator.

## Lokala MCP-servrar

[MCP](../11-agentic-protocols/README.md) är ett transportprotokoll, inte en molntjänst. En MCP-server kan köras som en lokal process på `stdio`, och tillhandahålla verktyg för agenten via standardprotokollet. Då kan du återanvända det växande ekosystemet av MCP-servrar – filsystemsåtkomst, git-åtgärder och databasfrågor – helt offline.

Säkerhetsläget skiljer sig från molnet, men säkerhet saknas inte: en lokal MCP-server körs fortfarande med din användares behörigheter, så begränsa vad den kan komma åt (en projektkatalog, inte hela din hemmapp) och behandla dess utdata som indata som måste valideras.

## Hybridmönster med moln och lokalt

Lokalt i första hand betyder inte enbart lokalt. Mogna system väljer körplats utifrån känslighet och svårighetsgrad:

| Situation | Var det körs |
| --- | --- |
| Känslig kod / data eller offline | **Lokal SLM** |
| Enkel, avgränsad uppgift | **Lokal SLM** (billigt, snabbt) |
| Svår resonering i flera steg med icke-känsliga data | **Molnmodell** |
| Allt under ett avbrott | **Lokal SLM** (graceful degradation) |

Det här speglar idén om **modellroutning** från lektion 16 – förutom att en av ”modellerna” nu är din egen dator. En robust lösning växlar till lokalt när molnet inte är tillgängligt, så agentens kvalitet försämras i stället för att den slutar fungera helt.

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

## Praktisk övning: en lokal ingenjörsassistent

Öppna [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) och arbeta igenom den. Du ska bygga en **lokal ingenjörsassistent** som körs helt på din arbetsstation och kan:

1. **Anropa verktyg** – via Qwen-funktionsanrop genom Foundry Local.
2. **Utföra lokala filåtgärder** – lista och läsa filer i en projektkatalog.
3. **Analysera kod** – rapportera grundläggande mätvärden för en källkodsfil.
4. **Söka i dokumentation** – lokal RAG över en dokumentationsmapp med Chroma.
5. **Använda MCP** – ansluta till en lokal MCP-server (med möjlighet att hoppa över steget om ingen server är konfigurerad).

Ingen inferens i molnet används över huvud taget.

### Genomgång

Assistenten ansluter till Foundry Local via den OpenAI-kompatibla slutpunkten, så agentkoden ser nästan identisk ut med koden från molnlektionerna – det är bara klienten som ändras:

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

Verktygen är vanliga Python-funktioner som är begränsade till en projektkatalog:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Lägg märke till sandlådekontrollen – även lokalt innebär ett verktyg som läser godtyckliga sökvägar en säkerhetsrisk. Anteckningsboken begränsar varje verktyg till en enda projektrot.

## Kunskapskontroll

Testa dina kunskaper innan du går vidare till uppgiften.

**1. Ge två konkreta anledningar till att köra en agent lokalt i stället för i molnet.**

<details>
<summary>Svar</summary>

Två valfria av följande: **sekretess** (kod och data lämnar aldrig datorn), **kostnad** (ingen kostnad för inferens per token)och **offlinefunktion** (fungerar utan nätverk – på ett flygplan, i en säker anläggning eller under ett avbrott). Regelverkskrav/som förbjuder att data skickas från enheten är en vanlig anledning till att prioritera sekretess.
</details>

**2. Hur bör arbetsuppgifterna fördelas mellan en SLM och dess verktyg i en lokal agent, och varför?**

<details>
<summary>Svar</summary>

Låt SLM:en **samordna** (avgöra vilket verktyg som ska anropas och med vilka argument) och låt **verktygen göra grovjobbet** (läsa filer, hämta dokument och beräkna resultat). SLM:er är bra på avgränsade beslut, som att välja verktyg, men svagare på bred kunskap och lång resonering i flera steg. Att förlita sig på verktyg passar därför deras styrkor.
</details>

**3. Vad gör det möjligt att återanvända agentkod för molnet med Foundry Local?**

<details>
<summary>Svar</summary>

Foundry Local tillhandahåller en **OpenAI-kompatibel HTTP-slutpunkt**. OpenAI SDK och OpenAI-klienten i Agent Framework fungerar med den om du bara ändrar `base_url` (och använder en lokal platshållar-API-nyckel). Allt annat i agentkoden förblir likadant.
</details>

**4. Varför använder vi specifikt en Qwen-modell för funktionsanrop i stället för vilken SLM som helst?**

<details>
<summary>Svar</summary>

Eftersom en agent måste skapa tillförlitliga och välformade **verktygsanrop**. Många SLM:er kan chatta men producerar felaktigt formaterade eller inkonsekventa strukturer för verktygsanrop. Qwen-modeller tränas för funktionsanrop och producerar konsekventa verktygsanrop, vilket gör en lokal chattmodell till en fungerande lokal agent.
</details>

**5. Vilka komponenter i den lokala RAG-processen körs på datorn?**

<details>
<summary>Svar</summary>

Alla: inbäddningsmodellen, vektordatabasen (Chroma, på disk), hämtningssteget och SLM:en. Dokument bäddas in lokalt, lagras lokalt och hämtas lokalt, och en lokal modell resonerar kring dem – ingen komponent använder molnet.
</details>

**6. En lokal MCP-server körs på din dator. Gör det den automatiskt säker? Vilken försiktighetsåtgärd bör du ändå vidta?**

<details>
<summary>Svar</summary>

Nej. En lokal MCP-server körs med din användares behörigheter, så den kan komma åt allt du själv kan. Begränsa den till det den behöver (till exempel en enda projektkatalog i stället för hela din hemmapp) och behandla dess utdata som indata som ska valideras innan du agerar utifrån dem.
</details>

**7. Beskriv en förnuftig routningsregel för en hybridlösning som använder en lokal modell.**

<details>
<summary>Svar</summary>

Routa känsliga förfrågningar eller förfrågningar som görs offline till den lokala SLM:en; routa enkla, avgränsade uppgifter till den lokala SLM:en för snabbhet och lägre kostnad; routa svår resonering i flera steg med icke-känsliga data till en molnmodell; och växla tillbaka till den lokala SLM:en om molnet inte är tillgängligt, så att agentens kvalitet försämras på ett kontrollerat sätt i stället för att den slutar fungera. Det här är modellroutning (lektion 16) där den lokala datorn är en av modellerna.
</details>

**8. Hur mycket RAM är ett realistiskt minimum för att köra den lokala agenten i den här lektionen, och vad får du med mer RAM?**

<details>
<summary>Svar</summary>

Cirka **8 GB** är ett realistiskt minimum; 16 GB eller mer är lagom. Med mer RAM kan du köra större och mer kapabla modeller och behålla mer kontext i minnet. En GPU eller NPU snabbar upp inferensen men krävs inte – Foundry Local väljer en CPU-version när ingen accelerator finns tillgänglig.
</details>

## Uppgift

Utöka den lokala ingenjörsassistenten till en **lokal dokumentationsgranskare** för ett litet projekt som du själv väljer (använd gärna en av lektionernas mappar i den här lagringsplatsen).

Din inlämning ska:

1. **Indexera en riktig dokumentations-/kodmapp** i Chroma (med minst fem filer).
2. **Lägg till ett `find_todos` verktyg** som genomsöker projektet efter `TODO`/`FIXME` kommentarer och returnerar dem med fil- och radnummer – med samma sandlådekontroll som `read_file`.
3. **Ställ tre frågor till agenten** som tvingar den att kombinera verktyg: en ren RAG-fråga, en som kräver att den läser en specifik fil och en som kräver att den hittar TODO-punkter.
4. **Mät det**: ta tiden på vart och ett av de tre svaren och anteckna dem i en Markdown-cell. Kommentera om svarstiden är acceptabel för det arbetsflöde du tänkt dig.

Skriv sedan ett kort stycke om **vad du skulle flytta till molnet och vad du skulle behålla lokalt** för den här granskaren, och varför. Bedömningen baseras på om de lokala komponenterna är korrekt sammankopplade och om ditt hybridresonemang håller – inte på modellens kvalitet.

## Sammanfattning

I den här lektionen byggde du en agent som körs helt på din egen dator:

- **SLM:er** byter bredd mot integritet, kostnad och offlineanvändning – och är som bäst när de **samordnar verktyg** i stället för att själva bära på all kunskap.
- **Foundry Local** tillhandahåller modeller på enheten via en **OpenAI-kompatibel slutpunkt**, så att din molnagentkod kan överföras med en ändring på en rad.
- **Qwen-modeller med funktionsanrop** möjliggör tillförlitliga lokala verktygsanrop – och därmed lokala *agenter* –.
- **Lokal RAG** (Chroma) och **lokal MCP** ger agenten funktionalitet utan att lämna datorn.
- **Hybridmönster** låter dig dirigera efter känslighet och svårighetsgrad, med lokal körning som en smidig reservlösning.

Därmed avslutas distributionsresan: i lektion 16 skalade du upp agenter till Microsoft Foundry, och i den här lektionen skalade du ned dem till en enda arbetsstation. Nästa lektion handlar om att hålla distribuerade agenter säkra.

## Ytterligare resurser

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentation för Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentation för Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentation om funktionsanrop i Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma-vektordatabasen</a>

## Föregående lektion

[Distribuera skalbara agenter](../16-deploying-scalable-agents/README.md)

## Nästa lektion

[Skydda AI-agenter](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->