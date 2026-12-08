# Lokale AI-agenten maken met Microsoft Foundry Local en Qwen

![Lokale AI-agenten maken](../../../translated_images/nl/lesson-17-thumbnail.f86434c595a408fc.webp)

In de vorige les hebben we agenten *opgeschaald* naar de cloud. In deze les halen we ze *terug* naar één machine. Aan het einde heb je een werkende engineeringassistent die redeneert, tools aanroept, je bestanden leest en je documentatie doorzoekt — **zonder ook maar één inference-aanroep naar de cloud.**

Waarom zou je dat willen? Drie redenen die voortdurend voorkomen in echt engineeringwerk:

- **Privacy.** De code en documenten verlaten de machine nooit. Geen prompt, geen fragment en geen klantgegevens overschrijden de netwerkgrens.
- **Kosten.** Lokale inference heeft geen kosten per token. Je kunt de hele dag itereren voor de prijs van elektriciteit.
- **Offline.** In een vliegtuig, in een beveiligde faciliteit of tijdens een storing blijft de agent werken.

De keerzijde is dat je een geavanceerd cloudmodel inruilt voor een **klein taalmodel (SLM)** dat op je CPU, GPU of NPU draait. Deze les gaat over het bouwen van agenten die *goed* zijn binnen die beperking, in plaats van te doen alsof die beperking niet bestaat.

## Inleiding

In deze les komen de volgende onderwerpen aan bod:

- **Kleine taalmodellen (SLM's)** — wat ze zijn, waar ze in uitblinken en waar niet.
- **Microsoft Foundry Local** — een runtime die modellen op het apparaat downloadt en beschikbaar stelt via een **OpenAI-compatibele API**.
- **Qwen-modellen voor functieaanroepen** — SLM's die betrouwbaar toolaanroepen produceren, waardoor lokale *agenten* (en niet alleen lokale chat) mogelijk worden.
- **Lokale tools, lokale RAG en lokale MCP** — de agent mogelijkheden bieden zonder de cloud.
- **Hybride patronen** — wanneer je alles lokaal houdt en wanneer je de cloud inschakelt.

## Leerdoelen

Na het voltooien van deze les weet je hoe je:

- De afwegingen van SLM's uitlegt en geschikte gebruikssituaties voor lokale agenten kiest.
- Een Qwen-model lokaal beschikbaar stelt met Foundry Local en ermee verbinding maakt via het OpenAI-compatibele eindpunt.
- Een agent bouwt die tools aanroept en volledig op je werkstation draait.
- Lokale RAG toevoegt over je eigen documenten met behulp van een lokale vectordatabase (Chroma).
- De agent verbindt met een lokale MCP-server en nadenkt over hybride ontwerpen voor lokaal en cloud.

## Vereisten

Deze les gaat ervan uit dat je de eerdere lessen hebt voltooid en vertrouwd bent met:

- [Toolgebruik](../04-tool-use/README.md) (les 4) en [Agentic RAG](../05-agentic-rag/README.md) (les 5).
- [Agentprotocollen / MCP](../11-agentic-protocols/README.md) (les 11).
- Het [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (les 14).

Je hebt ook het volgende nodig:

- Een ontwikkelaarswerkstation. **8 GB RAM is een realistisch minimum**; 16 GB of meer is comfortabel. Een GPU of NPU helpt, maar is niet vereist.
- **Microsoft Foundry Local** geïnstalleerd (zie het installatiegedeelte hieronder).
- Python 3.12+ en de pakketten in de repository [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` en `chromadb` voor deze les.

## Kleine taalmodellen: het juiste gereedschap voor lokaal werk

Een geavanceerd cloudmodel heeft honderden miljarden parameters en een datacenter achter zich. Een SLM heeft een paar miljard parameters en moet in het RAM van je laptop passen. Dat verschil schept duidelijke verwachtingen.

**SLM's zijn goed in:**

- Gestructureerde, afgebakende taken — classificatie, extractie en samenvatting van een bekend document.
- **Toolaanroepen** — bepalen welke functie je aanroept en met welke argumenten.
- Snel, goedkoop en privé itereren op je eigen gegevens.

**SLM's zijn minder goed in:**

- Open, meerstaps redeneringen over een grote context.
- Brede wereldkennis (ze hebben minder gezien en vergeten meer).

De beste strategie voor lokale agenten is daarom: **laat het SLM de orkestratie doen en laat tools het zware werk verrichten.** Het model hoeft je codebase niet te *kennen* — het moet weten wanneer het `read_file` en `search_docs` moet aanroepen. Dat sluit direct aan op de sterke punten van een SLM.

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

**Microsoft Foundry Local** is een lichte runtime die modellen volledig op je machine downloadt, beheert en beschikbaar stelt. Voor ons is de belangrijkste functie dat er een **OpenAI-compatibel HTTP-eindpunt** beschikbaar wordt gemaakt — dat betekent dat de OpenAI SDK en de OpenAI-client van het Microsoft Agent Framework ermee werken door alleen `base_url` te wijzigen. Alles wat je hebt geleerd over het bouwen van agenten is direct toepasbaar; alleen het eindpunt verhuist van de cloud naar `localhost`.

Foundry Local kiest ook automatisch de beste versie van een model voor je hardware — een CPU-versie, CUDA/GPU-versie of NPU-versie — zodat je niet per machine handmatig hoeft te optimaliseren.

### Installatie

Installeer Foundry Local (raadpleeg de [documentatie](https://learn.microsoft.com/azure/foundry-local/get-started) voor je besturingssysteem) en controleer vervolgens of het werkt:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Zodra de service actief is, heb je een lokaal, OpenAI-compatibel eindpunt (meestal `http://localhost:PORT/v1`). Het notebook gebruikt de `foundry-local-sdk` om het model te downloaden en te laden en om het eindpunt zelf te starten. Vervolgens leest het de URL uit de SDK, zodat je de poort niet hard hoeft te coderen.

## Qwen-functieaanroepen: waarom ze belangrijk zijn

Een agent is pas een agent als deze tools kan aanroepen. Veel SLM's kunnen chatten, maar produceren onbetrouwbare, onjuist opgemaakte toolaanroepen. **Qwen**-modellen zijn getraind voor functieaanroepen en produceren consistent goed opgemaakte toolaanroepstructuren — en juist daardoor wordt een lokaal chatmodel een lokale *agent*.

De werkwijze is de standaardcyclus voor toolaanroepen die je al kent, maar dan op het apparaat:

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

## Lokale RAG

Documentatie doorzoeken is waar lokale agenten hun waarde bewijzen. In plaats van te hopen dat het SLM de documentatie van je framework heeft onthouden, neem je die documentatie op in een **lokale vectordatabase** en laat je de agent de relevante fragmenten op aanvraag ophalen.

We gebruiken **Chroma**, een ingebedde vectoropslag die binnen het proces draait en geen te beheren server nodig heeft. De hele pijplijn is lokaal: lokaal inbeddingsmodel → lokale vectoren → lokaal ophalen → lokaal SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dit is hetzelfde Agentic RAG-patroon uit les 5 — het enige verschil is dat elk onderdeel op je machine draait.

## Lokale MCP-servers

[MCP](../11-agentic-protocols/README.md) is een transportmiddel, geen clouddienst. Een MCP-server kan als lokaal proces op `stdio` draaien en via het standaardprotocol tools aan je agent aanbieden. Zo kun je het groeiende ecosysteem van MCP-servers — toegang tot het bestandssysteem, git-bewerkingen en databasequery's — volledig offline hergebruiken.

De beveiligingssituatie verschilt van die in de cloud, maar is niet afwezig: een lokale MCP-server draait nog steeds met de machtigingen van je gebruiker. Beperk daarom wat de server kan benaderen (een projectmap, niet je volledige thuismap) en behandel de uitvoer als invoer die je moet valideren.

## Hybride patronen voor cloud en lokaal

Lokaal als uitgangspunt betekent niet uitsluitend lokaal. Volwassen systemen routeren op basis van gevoeligheid en moeilijkheidsgraad:

| Situatie | Waar het draait |
| --- | --- |
| Gevoelige code/gegevens of offline gebruik | **Lokaal SLM** |
| Eenvoudige, afgebakende taak | **Lokaal SLM** (goedkoop, snel) |
| Moeilijke meerstaps redenering over niet-gevoelige gegevens | **Cloudmodel** |
| Alles tijdens een storing | **Lokaal SLM** (soepele terugval) |

Dit weerspiegelt het idee van **modelroutering** uit les 16 — behalve dat een van de 'modellen' nu je eigen machine is. Een robuust ontwerp schakelt over op lokaal wanneer de cloud niet beschikbaar is, zodat de kwaliteit van de agent afneemt in plaats van dat deze helemaal uitvalt.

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

## Praktijkopdracht: een lokale engineeringassistent

Open [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) en doorloop de stappen. Je bouwt een **lokale engineeringassistent** die volledig op je werkstation draait en het volgende kan:

1. **Tools aanroepen** — via Qwen-functieaanroepen met Foundry Local.
2. **Lokale bestandsbewerkingen uitvoeren** — bestanden in een projectmap weergeven en lezen.
3. **Code analyseren** — basisstatistieken over een bronbestand rapporteren.
4. **Documentatie doorzoeken** — lokale RAG over een documentatiemap met Chroma.
5. **MCP gebruiken** — verbinding maken met een lokale MCP-server (met een soepele overslag als er geen is geconfigureerd).

Er wordt op geen enkel moment inference in de cloud gebruikt.

### Stapsgewijze uitleg

De assistent maakt via het OpenAI-compatibele eindpunt verbinding met Foundry Local. Daardoor lijkt de agentcode bijna identiek aan die uit de cloudlessen — alleen de client verandert:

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

De tools zijn gewone Python-functies die beperkt zijn tot een projectmap:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Let op de sandboxcontrole — zelfs lokaal is een tool die willekeurige paden leest een risico. Het notebook beperkt elke tool tot één projecthoofdmap.

## Kenniscontrole

Test je begrip voordat je aan de opdracht begint.

**1. Noem twee concrete redenen om een agent lokaal te draaien in plaats van in de cloud.**

<details>
<summary>Antwoord</summary>

Twee van de volgende redenen: **privacy** (code en gegevens verlaten de machine nooit), **kosten** (geen inferentiekosten per token) en **offline mogelijkheden** (werkt zonder netwerk — in een vliegtuig, in een beveiligde faciliteit of tijdens een storing). Regelgeving of nalevingsvereisten die het verzenden van gegevens buiten het apparaat verbieden, zijn een veelvoorkomende reden voor het privacyargument.
</details>

**2. Wat is de aanbevolen taakverdeling tussen een SLM en zijn tools in een lokale agent, en waarom?**

<details>
<summary>Antwoord</summary>

Laat het SLM **de orkestratie doen** (beslissen welke tool met welke argumenten wordt aangeroepen) en laat de **tools het zware werk verrichten** (bestanden lezen, documentatie ophalen, resultaten berekenen). SLM's zijn sterk in afgebakende beslissingen zoals toolselectie, maar minder sterk in brede kennis en lange meerstaps redeneringen. Door op tools te leunen, benut je hun sterke punten.
</details>

**3. Wat maakt het mogelijk om cloudagentcode opnieuw te gebruiken met Foundry Local?**

<details>
<summary>Antwoord</summary>

Foundry Local stelt een **OpenAI-compatibel HTTP-eindpunt** beschikbaar. De OpenAI SDK en de OpenAI-client van het Agent Framework werken ermee door alleen `base_url` te wijzigen (en een lokale tijdelijke API-sleutel te gebruiken). De rest van de agentcode blijft hetzelfde.
</details>

**4. Waarom gebruiken we specifiek een Qwen-model voor functieaanroepen in plaats van zomaar een SLM?**

<details>
<summary>Antwoord</summary>

Omdat een agent betrouwbare, goed opgemaakte **toolaanroepen** moet produceren. Veel SLM's kunnen chatten, maar geven onjuist opgemaakte of inconsistente toolaanroepstructuren. Qwen-modellen zijn getraind voor functieaanroepen en produceren consistente toolaanroepen. Daardoor wordt een lokaal chatmodel een werkende lokale agent.
</details>

**5. Welke onderdelen draaien op de machine in de lokale RAG-pijplijn?**

<details>
<summary>Antwoord</summary>

Alle onderdelen: het inbeddingsmodel, de vectordatabase (Chroma, op schijf), de ophaalstap en het SLM. Documenten worden lokaal ingebed, lokaal opgeslagen en lokaal opgehaald; vervolgens redeneert een lokaal model erover — geen enkel onderdeel maakt verbinding met de cloud.
</details>

**6. Een lokale MCP-server draait op je machine. Betekent dat automatisch dat deze veilig is? Welke voorzorgsmaatregel moet je nog steeds nemen?**

<details>
<summary>Antwoord</summary>

Nee. Een lokale MCP-server draait met de machtigingen van je gebruiker en kan dus alles benaderen waar jij bij kunt. Beperk de toegang tot wat nodig is (bijvoorbeeld één projectmap in plaats van je volledige thuismap) en behandel de uitvoer als invoer die je moet valideren voordat je ernaar handelt.
</details>

**7. Beschrijf een verstandige routeringsregel voor een hybride systeem met een lokaal model.**

<details>
<summary>Antwoord</summary>

Stuur gevoelige verzoeken of offline verzoeken naar het lokale SLM; stuur eenvoudige, afgebakende taken naar het lokale SLM voor snelheid en lage kosten; stuur moeilijke meerstaps redeneringen over niet-gevoelige gegevens naar een cloudmodel; en schakel over op het lokale SLM als de cloud niet beschikbaar is, zodat de kwaliteit van de agent geleidelijk afneemt in plaats van dat deze uitvalt. Dit is modelroutering (les 16), waarbij de lokale machine een van de modellen is.
</details>

**8. Wat is een realistische minimale hoeveelheid RAM voor het draaien van de lokale agent in deze les, en wat levert meer RAM op?**

<details>
<summary>Antwoord</summary>

Ongeveer **8 GB** is een realistisch minimum; 16 GB of meer is comfortabel. Met meer RAM kun je grotere, capabelere modellen draaien en meer context in het geheugen houden. Een GPU of NPU versnelt inference, maar is niet vereist — Foundry Local kiest een CPU-versie als er geen accelerator beschikbaar is.
</details>

## Opdracht

Breid de lokale engineeringassistent uit tot een **lokale documentatiereviewer** voor een klein project naar keuze (gebruik gerust een van de lesmappen in deze repository).

Je inzending moet het volgende bevatten:

1. **Een echte map met documentatie/code indexeren** in Chroma (ten minste vijf bestanden).
2. **Voeg een `find_todos`-tool toe** die het project doorzoekt naar opmerkingen met `TODO`/`FIXME` en deze retourneert met bestands- en regelnummer — met behoud van dezelfde sandboxcontrole als `read_file`.
3. **Stel de agent drie vragen** die hem dwingen tools te combineren: één pure RAG-vraag, één waarvoor een specifiek bestand moet worden gelezen en één waarvoor TODO's moeten worden gevonden.
4. **Meet het**: meet de tijd van elk van de drie antwoorden en noteer die in een markdown-cel. Geef aan of de latentie acceptabel is voor de workflow die je voor ogen hebt.

Schrijf vervolgens een korte alinea over **wat je naar de cloud zou verplaatsen en wat je lokaal zou houden** voor deze beoordelaar, en waarom. Je wordt beoordeeld op de vraag of de lokale componenten correct met elkaar zijn verbonden en of je hybride redenering steekhoudend is — niet op de kwaliteit van het model.

## Samenvatting

In deze les heb je een agent gebouwd die volledig op je eigen computer draait:

- **SLM's** ruilen breedte in voor privacy, lagere kosten en offline werking — en blinken uit wanneer ze **tools orkestreren** in plaats van alle kennis zelf te bevatten.
- **Foundry Local** voert modellen op het apparaat uit achter een **OpenAI-compatibel eindpunt**, zodat je cloudagentcode met één regelwijziging kan worden overgezet.
- **Qwen-modellen voor functieaanroepen** maken betrouwbare lokale toolaanroepen — en daarmee lokale *agents* — mogelijk.
- **Lokale RAG** (Chroma) en **lokale MCP** geven de agent mogelijkheden zonder dat gegevens de computer verlaten.
- **Hybride patronen** laten je routeren op basis van gevoeligheid en moeilijkheidsgraad, met lokaal als soepele terugvaloptie.

Hiermee is de implementatiereeks afgerond: les 16 schaalde agents op naar Microsoft Foundry, en deze les schaalde ze terug naar één werkstation. De volgende les gaat over het beveiligen van geïmplementeerde agents.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentatie van Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentatie van Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentatie over functieaanroepen van Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma-vector database</a>

## Vorige les

[Schaalbare agents implementeren](../16-deploying-scalable-agents/README.md)

## Volgende les

[AI-agents beveiligen](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->