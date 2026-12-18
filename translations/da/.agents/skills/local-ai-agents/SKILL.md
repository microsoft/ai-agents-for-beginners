---
name: local-ai-agents
license: MIT
---
# Opret lokale AI-agenter med Foundry Local og Qwen

> Supplerende færdighed til [Lektion 17 – Oprettelse af lokale AI-agenter](../../../17-creating-local-ai-agents/README.md).
> Brug den til at hjælpe en kursist med at bygge en agent, der ræsonnerer, kalder værktøjer og søger i
> dokumentation udelukkende på sin egen maskine – uden inferens i skyen. Forankr alle
> anbefalinger i lektionens indhold og den kørbare notebook.

## Udløsere

Aktivér denne færdighed, når en kursist vil:
- Køre en agent **helt på enheden** af hensyn til privatliv, omkostninger eller offlinebrug.
- Køre en model lokalt med **Foundry Local** og oprette forbindelse via det OpenAI-kompatible endpoint.
- Bruge en **Qwen-model med funktionskald** til at udføre pålidelige værktøjskald lokalt.
- Tilføje **lokal RAG** (Chroma) eller en **lokal MCP-server**.
- Udforme en **hybrid** lokal/strategi for dirigering til skyen.

## Grundlæggende mental model

En SLM bytter bredde ud med privatliv, lave omkostninger og offlinefunktion. Den vindende
strategi: **lad SLM'en orkestrere, og lad værktøjerne klare det tunge arbejde.** Modellen
behøver ikke at *kende* kodebasen – den skal vide, hvornår den skal kalde
`read_file` og `search_docs`. Det udnytter SLM'ens styrke (afgrænsede beslutninger
som valg af værktøj) og undgår dens svaghed (bred viden og lange ræsonnementer med flere led
ræsonnement).

## Hvorfor netop disse komponenter

- **Foundry Local** stiller et **OpenAI-kompatibelt HTTP-endpoint**, til rådighed, så kode til cloud-agenter kan overføres ved kun at ændre `base_url` (og bruge en lokal API-nøgle som pladsholder). Det vælger også automatisk det bedste build (CPU/GPU/NPU) til maskinen.
- **Qwen** modeller er trænet til funktionskald og udsender konsekvent velformede værktøjskald – det er det, der gør en lokal *chat* model til en lokal *agent*.
- **Chroma** kører i processen og gemmer vektorer på disken, så hele RAG-pipelinen (indlejring → lagring → hentning → ræsonnement) forbliver lokal.
- **MCP** er en transportmekanisme, ikke en cloudtjeneste: En MCP-server kan køre lokalt via `stdio`.

## Vigtige trin i opsætningen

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

~8 GB RAM er et realistisk minimum; en GPU eller/NPU hjælper, men er ikke påkrævet.

## Vigtige mønstre, der skal genskabes

Henvis kursisten til notebooken
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Værktøjer i sandkasse**: alle filværktøjer opløser stier og afviser alt uden for en enkelt projektrod – selv lokalt kører et værktøj med brugerens tilladelser.
- **Værktøjskaldsløkke**: registrér værktøjer med OpenAI-værktøjernes skema, udfør de ønskede værktøjer lokalt, send resultaterne tilbage, og gentag, indtil der foreligger et endeligt svar.
- **Lokal RAG**: indsæt dokumenter i en Chroma-samling; `search_docs` returnerer de øverste k tekststykker.
- **Lokal MCP**: opret forbindelse til en lokal server via `stdio`; begræns den til en projektmappe, og validér dens output.

## Hybrid dirigering (lokal som en af modellerne)

| Situation | Hvor den kører |
|-----------|---------------|
| Følsomme data / offline | Lokal SLM |
| Enkel, afgrænset opgave | Lokal SLM (billig, hurtig) |
| Svært ræsonnement med flere led om ikke-følsomme data | Cloudmodel |
| Nedbrud i skyen | Lokal SLM (graceful degradering) |

Dette afspejler idéen om modeldirigering fra lektion 16, hvor arbejdsstationen er en
af ruterne. Foretræk løsninger, der falder tilbage til lokalt, så agentens
kvalitet forringes i stedet for, at den svigter helt.

## Sikkerhedsforanstaltninger for assistenten

- Begræns alle fil-/værktøjshandlinger til en projektmappe i en sandkasse.
- Send ikke kode eller data til skyen, når kursistens erklærede mål er privatliv og/offlinebrug – hold hele pipelinen lokal.
- Afstem forventningerne til SLM-kvalitet; brug værktøjer og RAG frem for modellens indlærte viden.
- Bemærk, at lektion 17 ikke har noget **Foundry Responses-endpoint,** så handlingen til cloud-smoketesten er ikke relevant – validér ved at køre notebooken lokalt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->