---
name: local-ai-agents
license: MIT
---
# Lokale AI-agents maken met Foundry Local en Qwen

> Vervolgvaardigheid voor [Les 17 – Lokale AI-agents maken](../../../17-creating-local-ai-agents/README.md).
> Gebruik het om een leerling te helpen bij het bouwen van een agent die redeneert, tools aanroept en zoekt
> in documentatie volledig op hun eigen machine — zonder cloud inferentie. Baseer elke
> aanbeveling op de lesinhoud en het uitvoerbare notitieboek.

## Triggers

Activeer deze vaardigheid wanneer een leerling wil:
- Een agent **volledig op het apparaat** laten draaien vanwege privacy, kosten of offline redenen.
- Een model lokaal bedienen met **Foundry Local** en verbinden via de OpenAI-compatibele endpoint.
- Een **Qwen function-calling** model gebruiken om betrouwbare lokale tool-aanroepen te laten uitvoeren.
- **Lokale RAG** (Chroma) of een **lokale MCP-server** toevoegen.
- Een **hybride** lokale/cloud routeringsstrategie ontwerpen.

## Kernmodel

Een SLM ruilt breedte in voor privacy, kosten en offline werking. De winnende
strategie: **laat de SLM orkestreren en laat tools het zware werk doen.** Het
model hoeft de codebase niet *te kennen* — het moet weten wanneer het moet aanroepen
`read_file` en `search_docs`. Dat speelt in op de kracht van een SLM (begrensde beslissingen
zoals toolselectie) en weg van zijn zwakte (brede kennis, lange multi-hop
redenering).

## Waarom deze specifieke onderdelen

- **Foundry Local** biedt een **OpenAI-compatibele HTTP-endpoint**, zodat cloud agent-code overgaat door alleen `base_url` te veranderen (en een lokale tijdelijke API-sleutel te gebruiken). Het selecteert ook automatisch de beste build (CPU/GPU/NPU) voor de machine.
- **Qwen** modellen zijn getraind voor function calling en genereren consequent correct gevormde tool-aanroepen — dit is wat een lokaal *chat*-model verandert in een lokale *agent*.
- **Chroma** draait in-process en slaat vectoren op schijf op, zodat de hele RAG-pijplijn (embed → opslaan → ophalen → redeneren) lokaal blijft.
- **MCP** is een transport, geen cloudservice: een MCP-server kan lokaal draaien over `stdio`.

## Belangrijke setup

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

~8 GB RAM is een realistisch minimum; een GPU/NPU helpt, maar is niet vereist.

## Kernpatronen om te reproduceren

Verwijs de leerling naar de notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Gesandboxte tools**: elke bestandstool lost paden op en wijst alles buiten een enkele projectroot af — zelfs lokaal draait een tool met de gebruikersrechten.
- **Tool-calling loop**: registreer tools met het OpenAI-toolschema, voer aangevraagde tools lokaal uit, voer resultaten terug in, herhaal tot een definitief antwoord.
- **Lokale RAG**: voeg documenten toe aan een Chroma-collectie; `search_docs` retourneert top-k stukken.
- **Lokale MCP**: verbind met een lokale server over `stdio`; scopeer het naar een projectmap en valideer de uitvoer.

## Hybride routering (lokaal als één van de modellen)

| Situatie | Waar het draait |
|-----------|---------------|
| Gevoelige gegevens / offline | Lokale SLM |
| Simpele, begrensde taak | Lokale SLM (goedkoop, snel) |
| Moeilijke multi-hop redenering op niet-gevoelige data | Cloudmodel |
| Clouduitval | Lokale SLM (gracieuze degradatie) |

Dit weerspiegelt het model-routering-idee uit Les 16, met het werkstation als één
van de routes. Geef de voorkeur aan ontwerpen die terugvallen op lokaal zodat de agent degradeert in
kwaliteit in plaats van volledig te falen.

## Beveiligingen voor de assistent

- Hou elke bestand-/tooloperatie binnen een gesandboxte projectmap.
- Stuur geen code of data naar de cloud wanneer het opgegeven doel van de leerling privacy/offline is — houd de hele pipeline lokaal.
- Stel realistische verwachtingen voor SLM-kwaliteit; leun op tools en RAG in plaats van op de door het model gememoriseerde kennis.
- Let op dat Les 17 **geen** Foundry Responses-endpoint heeft, dus de cloud smoke-test actie is niet van toepassing — valideer door de notebook lokaal te draaien.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->