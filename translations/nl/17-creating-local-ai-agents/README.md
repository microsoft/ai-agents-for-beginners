# Lokale AI-agenten maken met Microsoft Foundry Local en Qwen

![Lokale AI-agenten maken](../../../translated_images/nl/lesson-17-thumbnail.f86434c595a408fc.webp)

De vorige les bracht agenten *omhoog* naar de cloud. Deze brengt ze *omlaag* naar één machine. Aan het einde heb je een werkende engineering-assistent die redeneert, tools aanroept, je bestanden leest en je documentatie doorzoekt — **zonder een enkele cloud-inferentie-aanroep.**

Waarom zou je dat willen? Drie redenen die constant naar voren komen in echt engineeringwerk:

- **Privacy.** De code en documenten verlaten de machine nooit. Geen prompt, geen snippet, geen klantgegevens die de netwerkgrens overschrijden.
- **Kosten.** Lokale inferentie brengt geen per-token rekening in rekening. Je kunt de hele dag itereren voor de prijs van elektriciteit.
- **Offline.** In een vliegtuig, in een beveiligde faciliteit of tijdens een storing werkt de agent nog steeds.

Het nadeel is dat je een geavanceerd cloudmodel inruilt voor een **Small Language Model (SLM)** dat draait op je CPU, GPU of NPU. Deze les gaat over het bouwen van agenten die *goed* zijn binnen die beperking in plaats van doen alsof die beperking er niet is.

## Introductie

Deze les behandelt:

- **Small Language Models (SLM's)** — wat ze zijn, waar ze uitblinken en waar niet.
- **Microsoft Foundry Local** — een runtime die modellen downloadt en op het apparaat serveert via een **OpenAI-compatibele API**.
- **Qwen-function-calling modellen** — SLM's die betrouwbaar toolaanroepen produceren, wat lokale *agenten* (niet alleen chat) mogelijk maakt.
- **Lokale tools, lokale RAG en lokale MCP** — waardoor de agent kan functioneren zonder cloud.
- **Hybride patronen** — wanneer je lokaal blijft en wanneer je de cloud gebruikt.

## Leerdoelen

Na het voltooien van deze les weet je hoe je:

- De afwegingen van SLM's uitlegt en geschikte use-cases voor lokale agenten kiest.
- Een Qwen-model lokaal serveert met Foundry Local en ermee verbindt via de OpenAI-compatibele endpoint.
- Een tool-aanroepende agent bouwt die volledig op je werkstation draait.
- Lokale RAG toevoegt over je eigen documenten met een lokale vectordatabase (Chroma).
- De agent verbindt met een lokale MCP-server en nadenkt over hybride lokale/cloudontwerpen.

## Vereisten

Deze les gaat ervan uit dat je de eerdere lessen hebt voltooid en vertrouwd bent met:

- [Toolgebruik](../04-tool-use/README.md) (Les 4) en [Agentic RAG](../05-agentic-rag/README.md) (Les 5).
- [Agentic Protocols / MCP](../11-agentic-protocols/README.md) (Les 11).
- Het [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Les 14).

Je hebt ook nodig:

- Een ontwikkelaarswerkstation. **8 GB RAM is een realistisch minimum**; 16 GB+ is comfortabel. Een GPU of NPU helpt, maar is niet vereist.
- **Microsoft Foundry Local** geïnstalleerd (zie de setupsectie hieronder).
- Python 3.12+ en de pakketten in de repository [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai`, en `chromadb` voor deze les.

## Small Language Models: Het juiste gereedschap voor lokaal werk

Een geavanceerd cloudmodel heeft honderden miljarden parameters en een datacenter erachter. Een SLM heeft een paar miljard parameters en moet in het RAM van je laptop passen. Dat verschil stelt duidelijke verwachtingen.

**SLM's zijn goed in:**

- Gestructureerde, begrensde taken — classificatie, extractie, samenvatting van een bekend document.
- **Tool-aanroepen** — beslissen welke functie aan te roepen en met welke argumenten.
- Snelle, goedkope, private iteratie op je eigen data.

**SLM's zijn minder sterk in:**

- Open-eind, meervoudige redenering over grote context.
- Brede wereldkennis (ze hebben minder gezien en vergeten meer).

De winnende strategie voor lokale agenten is dus: **laat de SLM regisseren, en laat tools het zware werk doen.** Het model hoeft je codebasis niet *te kennen* — het moet weten wanneer het `read_file` en `search_docs` aanroept. Dat speelt direct in op de sterke punten van een SLM.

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

**Microsoft Foundry Local** is een lichte runtime die modellen helemaal op je machine downloadt, beheert en serveert. De belangrijkste eigenschap voor ons is dat het een **OpenAI-compatibele HTTP-endpoint** aanbiedt — wat betekent dat de OpenAI SDK en de OpenAI-client van het Microsoft Agent Framework ertegen werken met alleen een verandering van `base_url`. Alles wat je geleerd hebt over het bouwen van agenten gaat direct mee; alleen de endpoint verhuist van de cloud naar `localhost`.

Foundry Local kiest ook automatisch de beste build van een model voor je hardware — een CPU-build, een CUDA/GPU-build of een NPU-build — zodat je niet per machine handmatig hoeft te optimaliseren.

### Setup

Installeer Foundry Local (zie de [documentatie](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) voor jouw besturingssysteem) en controleer vervolgens of het werkt:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Zodra de service draait heb je een lokale, OpenAI-compatibele endpoint (typisch `http://localhost:PORT/v1`). Het notebook gebruikt `foundry-local-sdk` om het model te downloaden en te laden en om de endpoint zelf te starten, waarna het vanaf de SDK de URL leest zodat je de poort niet hard hoeft te coderen.

## Qwen Function Calling: Waarom het belangrijk is

Een agent is pas een agent als hij tools kan aanroepen. Veel SLM's kunnen chatten maar produceren onbetrouwbare, malformed tool-aanroepen. **Qwen**-modellen zijn getraind voor function-calling en leveren consequent goed gevormde tool-aanroepstructuren — precies wat een lokaal chatmodel in een lokale *agent* verandert.

De flow is de standaard tool-aanroeplus die je al kent, alleen dan on-device:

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

Documentatie zoeken is waar lokale agenten hun waarde bewijzen. In plaats van te hopen dat de SLM je framework-docs heeft onthouden, embed je die docs in een **lokale vectordatabase** en laat je de agent relevante stukken ophalen op aanvraag.

We gebruiken **Chroma**, een embedded vectorstore die in-process draait zonder serverbeheer. De pijplijn is volledig lokaal: lokaal embed-model → lokale vectoren → lokale ophalen → lokale SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dit is hetzelfde Agentic RAG-patroon als in Les 5 — het enige verschil is dat elke component op je machine draait.

## Lokale MCP-servers

[MCP](../11-agentic-protocols/README.md) is een transport, geen cloudservice. Een MCP-server kan als lokaal proces draaien op `stdio`, en tools aan je agent blootstellen via het standaardprotocol. Zo kun je de groeiende ecosysteem van MCP-servers hergebruiken — bestandsysteemtoegang, git-operaties, database-query's — volledig offline.

De beveiligingshouding is anders dan in de cloud, maar niet afwezig: een lokale MCP-server draait nog steeds met de permissies van jouw gebruiker, dus beperk wat hij mag aanraken (bijvoorbeeld een projectmap, niet je hele thuismap) en behandel de output als input om te valideren.

## Hybride cloud-en-lokale patronen

Lokaal eerst betekent niet alleen lokaal. Volwassen systemen routeren op gevoeligheid en moeilijkheid:

| Situatie | Waar het draait |
| --- | --- |
| Gevoelige code/data, of offline | **Lokale SLM** |
| Eenvoudige, begrensde taak | **Lokale SLM** (goedkoop, snel) |
| Moeilijke multi-hop redenering op niet-gevoelige data | **Cloud-model** |
| Alles, tijdens een storing | **Lokale SLM** (gracieuze degradatie) |

Dit weerspiegelt het idee van **modelrouting** uit Les 16 — behalve dat een van de "modellen" nu je eigen machine is. Een robuust ontwerp kiest lokaal bij afwezigheid van de cloud, zodat de agent in kwaliteit degrandeert in plaats van compleet faalt.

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

## Praktijklab: Een lokale engineering-assistent

Open [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) en werk erdoorheen. Je bouwt een **lokale engineering-assistent** die volledig op je werkstation draait en kan:

1. **Tools aanroepen** — via Qwen-function calling met Foundry Local.
2. **Lokale bestandsbewerkingen uitvoeren** — bestanden in een projectmap opsommen en lezen.
3. **Code analyseren** — basisstatistieken over een bronbestand rapporteren.
4. **Documentatie doorzoeken** — lokale RAG over een docs-map met Chroma.
5. **MCP gebruiken** — verbinden met een lokale MCP-server (met een nette skip als er geen is geconfigureerd).

Op geen enkel moment wordt cloud-inferentie gebruikt.

### Doorloop

De assistent verbindt met Foundry Local via de OpenAI-compatibele endpoint, dus de agent-code lijkt bijna identiek aan die van de cloudlessen — alleen verandert de client:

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

De tools zijn gewone Python-functies, beperkt tot een projectmap:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Let op de sandbox-check — zelfs lokaal is een tool die willekeurige paden leest een risico. De notebook houdt elke tool beperkt tot één projectroot.

## Kennischeck

Test je begrip voordat je doorgaat naar de opdracht.

**1. Noem twee concrete redenen om een agent lokaal te draaien in plaats van in de cloud.**

<details>
<summary>Antwoord</summary>

Twee van de volgende: **privacy** (code en data verlaten de machine nooit), **kosten** (geen per-token inferentiekosten), en **offline mogelijkheden** (werkt zonder netwerk — in een vliegtuig, in een beveiligde faciliteit of tijdens een storing). Regelgevende/mededwingingsbeperkingen die het verbieden data buiten het apparaat te sturen zijn een veelvoorkomende oorzaak van de privacyreden.
</details>

**2. Wat is de aanbevolen taakverdeling tussen een SLM en zijn tools in een lokale agent, en waarom?**

<details>
<summary>Antwoord</summary>

Laat de SLM **regisseren** (beslissen welke tool aan te roepen is en met welke argumenten) en laat **tools het zware werk doen** (bestanden lezen, docs ophalen, resultaten berekenen). SLM's zijn sterk in begrensde beslissingen zoals toolselectie maar minder in brede kennis en lange multi-hop redenering, dus vertrouwen op tools speelt in op hun sterke punten.
</details>

**3. Wat maakt het mogelijk om cloud-agentcode met Foundry Local opnieuw te gebruiken?**

<details>
<summary>Antwoord</summary>

Foundry Local biedt een **OpenAI-compatibele HTTP-endpoint**. De OpenAI SDK en de OpenAI-client van het Agent Framework werken ertegen met alleen een wijziging van de `base_url` (en het gebruik van een lokale placeholder API-sleutel). De rest van de agentcode blijft hetzelfde.
</details>

**4. Waarom gebruiken we specifiek een Qwen-function-calling model en niet zomaar een SLM?**

<details>
<summary>Antwoord</summary>

Omdat een agent betrouwbare, goed gevormde **tool-aanroepen** moet produceren. Veel SLM's kunnen chatten maar geven malformed of inconsistente tool-aanroepstructuren. Qwen-modellen zijn getraind voor function calling en produceren consistente tool-aanroepen, wat een lokaal chatmodel in een werkende lokale agent verandert.
</details>

**5. Welke componenten draaien er in de lokale RAG-pijplijn op de machine?**

<details>
<summary>Antwoord</summary>

Alle componenten: het embedding-model, de vectordatabase (Chroma, op schijf), de retrieval-stap, en de SLM. Documenten worden lokaal embedded, lokaal opgeslagen, lokaal opgehaald en lokaal door een model geanalyseerd — geen onderdeel raakt de cloud.
</details>

**6. Een lokale MCP-server draait op je machine. Maakt dat het automatisch veilig? Welke voorzorgsmaatregel moet je nog nemen?**

<details>
<summary>Antwoord</summary>

Nee. Een lokale MCP-server draait met de permissies van jouw gebruiker, dus hij kan alles aanraken wat jij kunt. Beperk het tot wat nodig is (bijvoorbeeld één projectmap, geen volledige thuismap) en behandel de outputs als input om te valideren voordat je erop handelt.
</details>

**7. Beschrijf een zinvolle hybride routeringsregel die een lokaal model omvat.**

<details>
<summary>Antwoord</summary>

Router gevoelige of offline verzoeken naar de lokale SLM; router eenvoudige begrensde taken naar de lokale SLM voor snelheid en kostenbesparing; router moeilijke multi-hop redenering op niet-gevoelige data naar een cloudmodel; en val terug op de lokale SLM als de cloud niet beschikbaar is, zodat de agent gracieus degradeert in plaats van faalt. Dit is modelrouting (Les 16) met de lokale machine als een van de modellen.
</details>

**8. Wat is een realistisch minimum voor het RAM-geheugen om de lokale agent in deze les te draaien, en wat levert meer RAM je op?**

<details>
<summary>Antwoord</summary>

Rond **8 GB** is een realistisch minimum; 16 GB+ is comfortabel. Meer RAM laat je grotere, capabelere modellen draaien en houdt meer context in het geheugen. Een GPU of NPU versnelt inferentie maar is niet vereist — Foundry Local kiest een CPU-build als er geen accelerator beschikbaar is.
</details>

## Opdracht

Breid de lokale engineering-assistent uit tot een **lokale documentatiereviewer** voor een klein project naar keuze (gebruik eventueel een lesmap uit deze repo).

Je inzending moet:

1. **Een echte docs/code-map indexeren** in Chroma (minimaal vijf bestanden).
2. **Voeg een `find_todos` tool toe** die het project scant op `TODO`/`FIXME` opmerkingen en deze teruggeeft met bestandsnaam en regelnummer — met dezelfde sandbox-controle als `read_file`.
3. **Stel de agent drie vragen** die het dwingen tools te combineren: één pure RAG-vraag, één die het lezen van een specifiek bestand vereist, en één die het vinden van TODOs vereist.
4. **Meet het**: tijd elke van de drie reacties en noteer deze in een markdown-cel. Geef commentaar of de latentie acceptabel is voor jouw beoogde workflow.

Schrijf dan een korte alinea over **wat je naar de cloud zou verplaatsen en wat je lokaal zou houden** voor deze reviewer, en waarom. Je wordt beoordeeld op of de lokale componenten correct aan elkaar gekoppeld zijn en of je hybride redenering logisch is — niet op de modelkwaliteit.

## Samenvatting

In deze les bouwde je een agent die volledig op je eigen machine draait:

- **SLM's** ruilen breedte in voor privacy, kosten en offline werking — en blinken uit wanneer ze **tools orkestreren** in plaats van alle kennis zelf te dragen.
- **Foundry Local** levert modellen op het apparaat achter een **OpenAI-compatibele endpoint**, zodat je cloud agentcode met een regelwijziging overgedragen kan worden.
- **Qwen functie-aanroepmodellen** maken betrouwbare lokale tool-aanroepen — en daarmee lokale *agents* — mogelijk.
- **Lokale RAG** (Chroma) en **lokale MCP** geven de agent mogelijkheden zonder het apparaat te verlaten.
- **Hybride patronen** laten je routeren op gevoeligheid en moeilijkheid, met lokaal als een elegante fallback.

Dit voltooit de deploymentscyclus: Les 16 schaalde agents op naar Microsoft Foundry, en deze les schaalde ze af naar een enkele werkplek. De volgende les richt zich op het veilig houden van gedeployde agents.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Microsoft Foundry Local documentatie</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Microsoft Foundry documentatie</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Qwen functie-aanroep documentatie</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma vectordatabase</a>

## Vorige les

[Scalabele agents deployen](../16-deploying-scalable-agents/README.md)

## Volgende les

[AI Agents beveiligen](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->