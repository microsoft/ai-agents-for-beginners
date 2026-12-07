---
name: local-ai-agents
license: MIT
---
# Oprettelse af lokale AI-agenter med Foundry Local og Qwen

> Følgesvendfærdighed for [Lektion 17 – Oprettelse af lokale AI-agenter](../../../17-creating-local-ai-agents/README.md).
> Brug det til at hjælpe en lærende med at bygge en agent, der resonerer, kalder værktøjer og søger
> efter dokumentation helt på deres egen maskine — ingen cloud-inferens. Forankr hver eneste
> anbefaling i lektionsindholdet og den eksekverbare notesbog.

## Udløsere

Aktivér denne færdighed, når en lærende ønsker at:
- Køre en agent **fuldt ud på enheden** for privatlivets fred, omkostnings- eller offline-grunde.
- Servere en model lokalt med **Foundry Local** og forbinde via den OpenAI-kompatible endpoint.
- Bruge en **Qwen-funktionskald** model til at styre pålidelige lokale værktøjskald.
- Tilføje **lokal RAG** (Chroma) eller en **lokal MCP-server**.
- Designe en **hybrid** lokal/cloud-routeringsstrategi.

## Kerne mental model

En SLM bytter bredde for privatliv, omkostninger og offline-drift. Den vindende
strategi: **lad SLM orkestrere og lad værktøjerne udføre det tunge arbejde.** Modellen
behøver ikke at *kende* kodebasen — den skal vide, hvornår den skal kalde
`read_file` og `search_docs`. Det spiller på en SLMs styrke (afgrænsede beslutninger
som værktøjsvalg) og væk fra dens svaghed (bred viden, lang flerstopsresonering).


## Hvorfor disse specifikke elementer

- **Foundry Local** eksponerer en **OpenAI-kompatibel HTTP-endpoint**, så cloud-agentkode overføres ved kun at ændre `base_url` (og bruge en lokal pladsholder API-nøgle). Den vælger også automatisk den bedste build (CPU/GPU/NPU) til maskinen.
- **Qwen**-modeller er trænet til funktionskald og udsender konsekvent velformede værktøjskald — det er det, der forvandler en lokal *chat* model til en lokal *agent*.
- **Chroma** kører i processen og gemmer vektorer på disk, så hele RAG-pipelinen (embed → store → retrieve → reason) holdes lokal.
- **MCP** er et transportlag, ikke en cloud-tjeneste: en MCP-server kan køre lokalt over `stdio`.

## Opsætningsessentials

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

Cirka 8 GB RAM er et realistisk minimum; en GPU/NPU hjælper, men er ikke påkrævet.

## Vigtige mønstre at reproducere

Peg den lærende hen på notesbogen
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Indespærrede værktøjer**: hvert filværktøj løser stier og afviser alt uden for et enkelt projektrod — selv lokalt kører et værktøj med brugerens tilladelser.
- **Værktøjskaldsløkke**: registrer værktøjer med OpenAI-værktøjsschema, udfør de anmodede værktøjer lokalt, returner resultater, gentag indtil endeligt svar.
- **Lokal RAG**: indsæt dokumenter i en Chroma-samling; `search_docs` returnerer top-k bidder.
- **Lokal MCP**: forbind til en lokal server over `stdio`; afgræns den til en projektmappe og valider dens output.

## Hybrid routing (lokal som en af modellerne)

| Situation | Hvor det kører |
|-----------|---------------|
| Følsomme data / offline | Lokal SLM |
| Simpelt, afgrænset opgave | Lokal SLM (billig, hurtig) |
| Svær flerstopsresonering på ikke-følsomme data | Cloud-model |
| Cloud-nedbrud | Lokal SLM (graciøs degradering) |

Dette spejler model-routing-idéen fra Lektion 16, med arbejdsstationen som en af ruterne. Foretræk
designs, der falder tilbage til lokal, så agenten degraderer i
kvalitet frem for at fejle helt.

## Vejledende regler for assistenten

- Hold enhver fil-/værktøjsoperation afgrænset til en indespærret projektmappe.
- Send ikke kode eller data til skyen, når den lærendes angivne mål er privatliv/offline — hold hele pipelinen lokal.
- Sæt realistiske forventninger til SLM-kvalitet; støt dig til værktøjer og RAG frem for modellens memoriserede viden.
- Bemærk, at Lektion 17 **ikke har** et Foundry Responses-endpoint, så cloud-røgsparkstest handlingen gælder ikke — valider ved at køre notesbogen lokalt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->