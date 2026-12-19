---
name: local-ai-agents
license: MIT
---
# Skapa lokala AI-agenter med Foundry Local och Qwen

> Kompetensstöd för [Lektion 17 – Skapa lokala AI-agenter](../../../17-creating-local-ai-agents/README.md).
> Använd det för att hjälpa en elev att bygga en agent som resonerar, använder verktyg och söker i
> dokumentation helt på sin egen dator – utan inferens i molnet. Förankra alla
> rekommendationer i lektionsinnehållet och den körbara anteckningsboken.

## Utlösare

Aktivera den här kompetensen när en elev vill:
- Köra en agent **helt på enheten** av integritets-, kostnads- eller offline-skäl.
- Köra en modell lokalt med **Foundry Local** och ansluta via den OpenAI-kompatibla slutpunkten.
- Använda en **Qwen-modell med funktionsanrop** för tillförlitliga lokala verktygsanrop.
- Lägga till **lokal RAG** (Chroma) eller en **lokal MCP-server**.
- Utforma en **hybrid** lokal/molnbaserad/routningsstrategi.

## Grundläggande mental modell

En SLM byter bredd mot integritet, låg kostnad och offline-drift. Den bästa
strategin är att **låta SLM:en orkestrera och låta verktygen göra grovjobbet.** Modellen
behöver inte *känna till* kodbasen – den behöver veta när den ska anropa
`read_file` och `search_docs`. Det passar SLM:ens styrka (avgränsade beslut
som verktygsval) och undviker dess svaghet (bred kunskap, långa resonemang med flera steg
resonemang).

## Varför just de här delarna

- **Foundry Local** tillhandahåller en **OpenAI-kompatibel HTTP-slutpunkt**, så att kod för molnagenter kan återanvändas genom att endast ändra `base_url` (och använda en lokal platshållar-API-nyckel). Den väljer också automatiskt den bästa byggkonfigurationen (CPU/GPU/NPU) för datorn.
- **Qwen** modeller tränas för funktionsanrop och genererar konsekvent välformade verktygsanrop – det är detta som förvandlar en lokal *chatt* modell till en lokal *agent*.
- **Chroma** körs i processen och lagrar vektorer på disk, så hela RAG-pipelinekedjan (bädda in → lagra → hämta → resonera) förblir lokal.
- **MCP** är en transport, inte en molntjänst: en MCP-server kan köras lokalt via `stdio`.

## Grundläggande installation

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

~8 GB RAM är ett realistiskt minimum; en GPU eller/NPU hjälper, men krävs inte.

## Viktiga mönster att återskapa

Hänvisa eleven till anteckningsboken
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Verktyg i sandlåda**: varje filverktyg löser sökvägar och avvisar allt utanför en enda projektrot – även lokalt körs ett verktyg med användarens behörigheter.
- **Loop för verktygsanrop**: registrera verktyg med OpenAI:s verktygsschema, kör begärda verktyg lokalt, skicka tillbaka resultaten och upprepa tills ett slutligt svar har skapats.
- **Lokal RAG**: lägg till eller uppdatera dokument i en Chroma-samling; `search_docs` returnerar de k bästa textsegmenten.
- **Lokal MCP**: anslut till en lokal server via `stdio`; begränsa den till en projektkatalog och validera dess utdata.

## Hybrid routning (lokal som en av modellerna)

| Situation | Var den körs |
|-----------|---------------|
| Känsliga data / offline | Lokal SLM |
| Enkel, avgränsad uppgift | Lokal SLM (billig, snabb) |
| Svårt resonemang i flera steg med icke-känsliga data | Molnmodell |
| Avbrott i molnet | Lokal SLM (graceful degradation) |

Det här speglar idén om modellroutning från lektion 16, där arbetsstationen är en
av rutterna. Föredra lösningar som växlar över till lokalt läge, så att agentens
kvalitet försämras i stället för att den slutar fungera helt.

## Skyddsräcken för assistenten

- Begränsa varje fil/verktygsåtgärd till en projektkatalog i sandlåda.
- Skicka inte kod eller data till molnet när elevens uttalade mål är integritet eller/offline-drift – håll hela pipelinekedjan lokal.
- Sätt realistiska förväntningar på SLM-kvaliteten; förlita dig på verktyg och RAG i stället för modellens inlärda kunskap.
- Observera att lektion 17 har **ingen** Foundry Responses-slutpunkt, så åtgärden för röktest i molnet är inte tillämplig – validera genom att köra anteckningsboken lokalt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->