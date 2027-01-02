# Lokale AI-agenten maken met Microsoft Foundry Local en Qwen

![Lokale AI-agenten maken](../../../translated_images/nl/lesson-17-thumbnail.f86434c595a408fc.webp)

In de vorige les hebben we agenten opgeschaald *omhoog* naar de cloud. In deze les halen we ze *omlaag* naar één machine. Aan het einde heb je een werkende engineeringassistent die redeneert, tools aanroept, je bestanden leest en je documentatie doorzoekt — **zonder ook maar één inferentieaanroep naar de cloud.**

Waarom zou je dat willen? Drie redenen die voortdurend opduiken in het dagelijkse engineeringwerk:

- **Privacy.** De code en documenten verlaten de machine nooit. Er gaat geen prompt, codefragment of klantgegeven over de netwerkgrens.
- **Kosten.** Lokale inferentie kost niets per token. Je kunt de hele dag itereren voor de prijs van elektriciteit.
- **Offline.** In een vliegtuig, in een beveiligde omgeving of tijdens een storing blijft de agent werken.

De keerzijde is dat je een frontier-cloudmodel inruilt voor een **klein taalmodel (SLM)** dat op je CPU, GPU of NPU draait. Deze les gaat over het bouwen van agenten die binnen die beperking *goed werken* in plaats van te doen alsof die beperking niet bestaat.

## Inleiding

In deze les komen de volgende onderwerpen aan bod:

- **Kleine taalmodellen (SLM's)** — wat ze zijn, waar ze goed in zijn en waar niet.
- **Microsoft Foundry Local** — een runtime die modellen op het apparaat downloadt en beschikbaar stelt via een **OpenAI-compatibele API**.
- **Qwen-modellen voor functieaanroepen** — SLM's die betrouwbaar toolaanroepen genereren, waardoor lokale *agenten* (meer zijn dan alleen lokaal chatten) mogelijk worden.
- **Lokale tools, lokale RAG en lokale MCP** — de agent mogelijkheden geven zonder de cloud.
- **Hybride patronen** — wanneer je alles lokaal houdt en wanneer je de cloud inschakelt.

## Leerdoelen

Na het voltooien van deze les weet je hoe je:

- de afwegingen rond SLM's uitlegt en geschikte toepassingen voor lokale agenten kiest.
- een Qwen-model lokaal beschikbaar stelt met Foundry Local en er verbinding mee maakt via het OpenAI-compatibele eindpunt.
- een agent bouwt die tools aanroept en volledig op je werkstation draait.
- lokale RAG toevoegt voor je eigen documenten met een lokale vectordatabase (Chroma).
- de agent verbindt met een lokale MCP-server en nadenkt over hybride lokale/en cloudoplossingen.

## Vereisten

Deze les gaat ervan uit dat je de eerdere lessen hebt voltooid en vertrouwd bent met:

- [Toolgebruik](../04-tool-use/README.md) (Les 4) en [Agentische RAG](../05-agentic-rag/README.md) (Les 5).
- [Agentprotocollen / MCP](../11-agentic-protocols/README.md) (Les 11).
- het [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Les 14).

Je hebt ook het volgende nodig:

- Een ontwikkelwerkstation. **8 GB RAM is een realistisch minimum**; 16 GB of meer is comfortabel. Een GPU of NPU helpt, maar is niet vereist.
- **Microsoft Foundry Local** geïnstalleerd (zie het gedeelte over de installatie hieronder).
- Python 3.12+ en de pakketten in de repository [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai`en `chromadb` voor deze les.

## Kleine taalmodellen: de juiste tool voor lokaal werk

Een frontier-cloudmodel heeft honderden miljarden parameters en een datacenter tot zijn beschikking. Een SLM heeft enkele miljarden parameters en moet in het RAM-geheugen van je laptop passen. Dat verschil bepaalt wat je ervan kunt verwachten.

**SLM's zijn goed in:**

- Gestructureerde, afgebakende taken — classificatie, extractie en samenvatting van een bekend document.
- **Toolaanroepen** — bepalen welke functie moet worden aangeroepen en met welke argumenten.
- Snel, goedkoop en privé itereren op je eigen gegevens.

**SLM's zijn minder goed in:**

- Open, meerstaps redeneringen over een grote context.
- Brede wereldkennis (ze hebben minder gezien en vergeten meer).

De winnende strategie voor lokale agenten is daarom: **laat de SLM orkestreren en laat tools het zware werk doen.** Het model hoeft je codebasis niet te *kennen* — het moet weten wanneer het `read_file` en `search_docs`moet aanroepen. Dat sluit direct aan bij de sterke punten van een SLM.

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

**Microsoft Foundry Local** is een lichte runtime die modellen volledig op je machine downloadt, beheert en beschikbaar stelt. De belangrijkste functie voor ons is dat het een **OpenAI-compatibel HTTP-eindpunt** beschikbaar maakt — dat betekent dat de OpenAI SDK en de OpenAI-client van het Microsoft Agent Framework ermee werken als je alleen `base_url`wijzigt. Alles wat je hebt geleerd over het bouwen van agenten blijft rechtstreeks toepasbaar; alleen het eindpunt verhuist van de cloud naar je machine. `localhost`.

Foundry Local kiest bovendien automatisch de beste versie van een model voor je hardware — een CPU-versie, een CUDA/GPU-versie of een NPU-versie — zodat je niet per machine handmatig hoeft te optimaliseren.

### Installatie

Installeer Foundry Local (raadpleeg de [documentatie](https://learn.microsoft.com/azure/foundry-local/get-started) voor jouw besturingssysteem)en controleer vervolgens of het werkt:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Zodra de service actief is, heb je een lokaal, OpenAI-compatibel eindpunt (meestal `http://localhost:PORT/v1`). Het notebook gebruikt de `foundry-local-sdk` om het model te downloaden en te laden en het eindpunt te starten. Vervolgens leest het de URL uit de SDK, zodat je de poort niet hard hoeft te coderen.

## Qwen-functieaanroepen: waarom ze belangrijk zijn

Een agent is pas een agent als hij tools kan aanroepen. Veel SLM's kunnen chatten, maar genereren onbetrouwbare, onjuist opgemaakte toolaanroepen. **Qwen** -modellen zijn getraind voor functieaanroepen en genereren consequent correct opgemaakte structuren voor toolaanroepen — precies wat een lokaal chatmodel omzet in een lokale *agent*.

De werkwijze is de standaardcyclus voor toolaanroepen die je al kent, alleen draait die nu op het apparaat:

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

Documentatie doorzoeken is waar lokale agenten hun waarde bewijzen. In plaats van te hopen dat de SLM de documentatie van je framework uit het hoofd kent, zet je die documentatie om in vectoren in een **lokale vectordatabase** en laat je de agent de relevante tekstfragmenten ophalen wanneer dat nodig is.

We gebruiken **Chroma**, een ingebedde vectoropslag die binnen het proces draait en geen serverbeheer vereist. De hele pijplijn is lokaal: lokaal inbeddingsmodel → lokale vectoren → lokaal ophalen → lokale SLM.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Dit is hetzelfde agentische RAG-patroon uit les 5 — het enige verschil is dat elk onderdeel op je machine draait.

## Lokale MCP-servers

[MCP](../11-agentic-protocols/README.md) is een transportprotocol, geen clouddienst. Een MCP-server kan als lokaal proces draaien op `stdio`, en tools via het standaardprotocol beschikbaar stellen aan je agent. Zo kun je het groeiende ecosysteem van MCP-servers — toegang tot het bestandssysteem, git-bewerkingen en databasequery's — volledig offline hergebruiken.

De beveiligingssituatie verschilt van die in de cloud, maar beveiliging ontbreekt niet: een lokale MCP-server draait nog steeds met de machtigingen van je gebruiker. Beperk dus wat de server kan benaderen (bijvoorbeeld een projectmap, niet je volledige thuismap) en behandel de uitvoer als invoer die je moet valideren.

## Hybride patronen voor cloud en lokaal

Lokaal als uitgangspunt betekent niet uitsluitend lokaal. Volwassen systemen routeren op basis van gevoeligheid en moeilijkheidsgraad:

| Situatie | Waar het draait |
| --- | --- |
| Gevoelige code / gegevens of offline | **Lokale SLM** |
| Eenvoudige, afgebakende taak | **Lokale SLM** (goedkoop, snel) |
| Moeilijke meerstapsredenering over niet-gevoelige gegevens | **Cloudmodel** |
| Alles, tijdens een storing | **Lokale SLM** (geleidelijke terugval) |

Dit weerspiegelt het idee van **modelroutering** uit les 16 — alleen is een van de 'modellen' nu je eigen machine. Een robuust ontwerp schakelt over op lokaal wanneer de cloud niet beschikbaar is, zodat de kwaliteit van de agent afneemt in plaats van dat hij helemaal uitvalt.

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

Open [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) en doorloop het. Je bouwt een **lokale engineeringassistent** die volledig op je werkstation draait en het volgende kan:

1. **Tools aanroepen** — via Qwen-functieaanroepen met Foundry Local.
2. **Lokale bestandsbewerkingen uitvoeren** — bestanden in een projectmap weergeven en lezen.
3. **Code analyseren** — basisstatistieken over een bronbestand rapporteren.
4. **Documentatie doorzoeken** — lokale RAG op een documentatiemap met Chroma.
5. **MCP gebruiken** — verbinding maken met een lokale MCP-server (waarbij de bewerking netjes wordt overgeslagen als er geen server is geconfigureerd).

Er wordt op geen enkel moment inferentie in de cloud gebruikt.

### Stapsgewijze uitleg

De assistent maakt verbinding met Foundry Local via het OpenAI-compatibele eindpunt, dus de agentcode ziet er bijna hetzelfde uit als in de lessen over de cloud — alleen de client verandert:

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

Let op de sandboxcontrole — zelfs lokaal vormt een tool die willekeurige paden kan lezen een risico. In het notebook zijn alle tools beperkt tot één projectmap.

## Kennistest

Test je kennis voordat je aan de opdracht begint.

**1. Geef twee concrete redenen om een agent lokaal te draaien in plaats van in de cloud.**

<details>
<summary>Antwoord</summary>

Twee van de volgende redenen: **privacy** (code en gegevens verlaten de machine nooit), **kosten** (geen inferentiekosten per token)en **offline werken** (werkt zonder netwerk — in een vliegtuig, in een beveiligde omgeving of tijdens een storing). Wettelijke/nalevingsvereisten die verbieden gegevens van het apparaat te versturen, zijn een veelvoorkomende reden voor de privacykeuze.
</details>

**2. Hoe is de aanbevolen taakverdeling tussen een SLM en zijn tools in een lokale agent, en waarom?**

<details>
<summary>Antwoord</summary>

Laat de SLM **orkestreren** (bepalen welke tool wordt aangeroepen en met welke argumenten) en laat **de tools het zware werk doen** (bestanden lezen, documentatie ophalen en resultaten berekenen). SLM's zijn goed in afgebakende beslissingen, zoals toolselectie, maar minder goed in brede kennis en lange meerstapsredeneringen. Door tools in te zetten, benut je dus hun sterke punten.
</details>

**3. Waardoor kun je cloudagentcode hergebruiken met Foundry Local?**

<details>
<summary>Antwoord</summary>

Foundry Local biedt een **OpenAI-compatibel HTTP-eindpunt**. De OpenAI SDK en de OpenAI-client van het Agent Framework werken ermee als je alleen de `base_url` (wijzigt en een lokale tijdelijke API-sleutel gebruikt). Al het overige in de agentcode blijft hetzelfde.
</details>

**4. Waarom gebruiken we specifiek een Qwen-model voor functieaanroepen in plaats van zomaar een SLM?**

<details>
<summary>Antwoord</summary>

Omdat een agent betrouwbare, correct opgemaakte **toolaanroepen**. moet genereren. Veel SLM's kunnen chatten, maar genereren onjuist opgemaakte of inconsistente structuren voor toolaanroepen. Qwen-modellen zijn getraind voor functieaanroepen en genereren consistente toolaanroepen. Daardoor wordt een lokaal chatmodel een werkende lokale agent.
</details>

**5. Welke onderdelen van de lokale RAG-pijplijn draaien op de machine?**

<details>
<summary>Antwoord</summary>

Allemaal: het inbeddingsmodel, de vectordatabase (Chroma, op schijf), de ophaalstap en de SLM. Documenten worden lokaal omgezet in vectoren, lokaal opgeslagen, lokaal opgehaald en door een lokaal model verwerkt — geen enkel onderdeel maakt gebruik van de cloud.
</details>

**6. Een lokale MCP-server draait op je machine. Is die daardoor automatisch veilig? Welke voorzorgsmaatregel moet je nog nemen?**

<details>
<summary>Antwoord</summary>

Nee. Een lokale MCP-server draait met de machtigingen van je gebruiker en kan dus alles benaderen waartoe jij toegang hebt. Beperk de toegang tot wat de server nodig heeft (bijvoorbeeld één projectmap in plaats van je volledige thuismap) en behandel de uitvoer als invoer die je moet valideren voordat je ernaar handelt.
</details>

**7. Beschrijf een verstandige routeringsregel voor een hybride opzet met een lokaal model.**

<details>
<summary>Antwoord</summary>

Stuur gevoelige verzoeken of verzoeken waarvoor geen netwerk beschikbaar is naar de lokale SLM; stuur eenvoudige, afgebakende taken naar de lokale SLM voor snelheid en lage kosten; stuur moeilijke meerstapsredeneringen over niet-gevoelige gegevens naar een cloudmodel; en schakel over op de lokale SLM als de cloud niet beschikbaar is, zodat de agent geleidelijk minder goed presteert in plaats van uit te vallen. Dit is modelroutering (les 16) waarbij de lokale machine een van de modellen is.
</details>

**8. Wat is een realistische minimale hoeveelheid RAM om de lokale agent uit deze les te draaien, en wat levert meer RAM op?**

<details>
<summary>Antwoord</summary>

Ongeveer **8 GB** is een realistisch minimum; 16 GB of meer is comfortabel. Met meer RAM kun je grotere, capabelere modellen draaien en meer context in het geheugen houden. Een GPU of NPU versnelt inferentie, maar is niet vereist — Foundry Local kiest een CPU-versie als er geen accelerator beschikbaar is.
</details>

## Opdracht

Breid de lokale engineeringassistent uit tot een **lokale documentatierevisor** voor een klein project naar keuze (gebruik gerust een van de lesmappen in deze repository).

Je inzending moet het volgende bevatten:

1. **Een echte map met documentatie-/code** indexeren in Chroma (minstens vijf bestanden).
2. **Voeg een `find_todos` hulpmiddel toe** dat het project doorzoekt op `TODO`/`FIXME` opmerkingen en ze retourneert met bestands- en regelnummers — met behoud van dezelfde sandboxcontrole als `read_file`.
3. **Stel de agent drie vragen** die hem dwingen tools te combineren: één pure RAG-vraag, één vraag waarvoor een specifiek bestand moet worden gelezen en één vraag waarvoor TODO's moeten worden gevonden.
4. **Meet het**: meet de tijd van elk van de drie antwoorden en noteer die in een Markdown-cel. Geef aan of de latentie aanvaardbaar is voor de workflow die je voor ogen hebt.

Schrijf vervolgens een korte alinea over **wat je naar de cloud zou verplaatsen en wat je lokaal zou houden** voor deze beoordelaar, en waarom. Je wordt beoordeeld op de vraag of de lokale componenten correct met elkaar zijn verbonden en of je hybride redenering deugt — niet op de kwaliteit van het model.

## Samenvatting

In deze les heb je een agent gebouwd die volledig op je eigen machine draait:

- **SLM's** leveren in op breedte ten gunste van privacy, lagere kosten en offline gebruik — en blinken uit wanneer ze **tools orkestreren** in plaats van zelf alle kennis te bevatten.
- **Foundry Local** biedt modellen op het apparaat aan via een **OpenAI-compatibel eindpunt**, zodat je cloudagentcode met een wijziging van één regel kunt overzetten.
- **Qwen-modellen voor functieaanroepen** maken betrouwbaar lokaal toolgebruik — en daarmee lokale *agents* — mogelijk.
- **Lokale RAG** (Chroma) en **lokale MCP** geven de agent mogelijkheden zonder dat er iets van de machine af hoeft.
- **Hybride patronen** laten je routeren op basis van gevoeligheid en moeilijkheidsgraad, met lokaal als soepele terugvaloptie.

Hiermee is de implementatiereeks voltooid: in les 16 schaalde je agents op met Microsoft Foundry, en in deze les bracht je ze terug tot één werkstation. De volgende les gaat over het beveiligen van geïmplementeerde agents.

## Aanvullende bronnen

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentatie van Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentatie van Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentatie over Qwen-functieaanroepen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Chroma-vectorendatabase</a>

## Vorige les

[Schaalbare agents implementeren](../16-deploying-scalable-agents/README.md)

## Volgende les

[AI-agents beveiligen](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->