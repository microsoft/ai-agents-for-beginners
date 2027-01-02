---
name: local-ai-agents
license: MIT
---
# Lokale AI-agenten maken met Foundry Local en Qwen

> Bijbehorende vaardigheid voor [Les 17 – Lokale AI-agenten maken](../../../17-creating-local-ai-agents/README.md).
> Gebruik dit om een cursist te helpen een agent te bouwen die redeneert, tools aanroept en documentatie doorzoekt
> volledig op de eigen machine — zonder inferentie in de cloud. Baseer elke
> aanbeveling op de lesinhoud en het uitvoerbare notebook.

## Activeringen

Activeer deze vaardigheid wanneer een cursist het volgende wil:
- Een agent uitvoeren **volledig op het apparaat** om redenen van privacy, kosten of offline gebruik.
- Een model lokaal aanbieden met **Foundry Local** en verbinden via het OpenAI-compatibele eindpunt.
- Een **Qwen-model voor functieaanroepen** gebruiken voor betrouwbare lokale toolaanroepen.
- Lokale RAG **toevoegen** (Chroma) of een **lokale MCP-server**.
- Een **hybride** lokale/cloudrouteringsstrategie ontwerpen.

## Kernmodel

Een SLM ruilt breedte in voor privacy, lagere kosten en offline gebruik. De winnende
strategie: **laat de SLM de orkestratie doen en laat tools het zware werk uitvoeren.** Het
model hoeft de *codebase niet te* kennen — het moet weten wanneer het moet aanroepen
`read_file` en `search_docs`. Dat benut de sterke kant van een SLM (afgebakende beslissingen
zoals het selecteren van tools) en vermijdt de zwakke kant (brede kennis en lange redeneringen met meerdere stappen
redeneren).

## Waarom juist deze onderdelen

- **Foundry Local** biedt een **OpenAI-compatibel HTTP-eindpunt**, zodat cloudagentcode kan worden overgezet door alleen `base_url` (te wijzigen en een lokale tijdelijke API-sleutel te gebruiken). Het selecteert ook automatisch de beste build (CPU/GPU/NPU) voor de machine.
- **Qwen** modellen zijn getraind voor functieaanroepen en produceren consequent goed gevormde toolaanroepen — hierdoor wordt een lokaal *chatmodel* omgezet in een lokale *agent*.
- **Chroma** draait in het proces zelf en slaat vectoren op schijf op, zodat de volledige RAG-pijplijn (insluiten → opslaan → ophalen → redeneren) lokaal blijft.
- **MCP** is een transportprotocol, geen clouddienst: een MCP-server kan lokaal draaien via `stdio`.

## Essentiële instellingen

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 GB RAM is een realistisch minimum; een GPU/of NPU helpt, maar is niet vereist.

## Belangrijke patronen om na te maken

Verwijs de cursist naar het notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Afgeschermde tools**: elke bestandstool lost paden op en weigert alles buiten één projecthoofdmap — zelfs lokaal werkt een tool met de rechten van de gebruiker.
- **Toolaanroeplus**: registreer tools met het OpenAI-schema voor tools, voer aangevraagde tools lokaal uit, geef de resultaten terug en herhaal dit tot er een definitief antwoord is.
- **Lokale RAG**: voeg documenten toe aan een Chroma-collectie; `search_docs` levert de top-k-fragmenten op.
- **Lokale MCP**: maak verbinding met een lokale server via `stdio`; beperk de toegang tot een projectmap en valideer de uitvoer.

## Hybride routering (lokaal als een van de modellen)

| Situatie | Waar het wordt uitgevoerd |
|-----------|---------------|
| Gevoelige gegevens / offline | Lokale SLM |
| Eenvoudige, afgebakende taak | Lokale SLM (goedkoop, snel) |
| Moeilijk redeneren in meerdere stappen met niet-gevoelige gegevens | Cloudmodel |
| Cloudstoring | Lokale SLM (soepele terugval) |

Dit weerspiegelt het modelrouteringsidee uit les 16, waarbij het werkstation een van
de routes is. Geef de voorkeur aan ontwerpen die terugvallen op lokaal gebruik, zodat de agent in
kwaliteit achteruitgaat in plaats van volledig uit te vallen.

## Waarborgen voor de assistent

- Beperk elke bestands/toolbewerking tot een afgeschermde projectmap.
- Stuur geen code of gegevens naar de cloud wanneer het uitgesproken doel van de cursist privacy is/of offline gebruik — houd de volledige pijplijn lokaal.
- Stel realistische verwachtingen voor de kwaliteit van SLM's; vertrouw op tools en RAG in plaats van op de kennis die het model heeft onthouden.
- Houd er rekening mee dat les 17 geen **Foundry** Responses-eindpunt heeft, dus de cloudactie voor een rooktest is niet van toepassing — valideer door het notebook lokaal uit te voeren.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->