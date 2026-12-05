---
name: local-ai-agents
license: MIT
---
# Skapa Lokala AI-Agenter med Foundry Local och Qwen

> Kompeterande färdighet till [Lektion 17 – Skapa Lokala AI-Agenter](../../../17-creating-local-ai-agents/README.md).
> Använd den för att hjälpa en lärande bygga en agent som resonerar, anropar verktyg och söker i
> dokumentation helt på deras egen maskin — ingen molninferens. Grunda varje
> rekommendation i lektionsinnehållet och den körbara notebooken.

## Triggers

Aktivera denna färdighet när en lärande vill:
- Köra en agent **helt på enheten** för integritet, kostnad eller offline-skäl.
- Servera en modell lokalt med **Foundry Local** och ansluta via den OpenAI-kompatibla endpointen.
- Använda en **Qwen-funktionsanropande** modell för att driva tillförlitliga lokala verktygsanrop.
- Lägga till **lokal RAG** (Chroma) eller en **lokal MCP-server**.
- Designa en **hybrid** lokal/molnroutningsstrategi.

## Kärnmental modell

En SLM byter bredd mot integritet, kostnad och offline-funktion. Den vinnande
strategin: **låt SLM orkestrera och låt verktyg göra det tunga lyftet.** Modellen
behöver inte *känna till* kodbasen — den behöver veta när den ska anropa
`read_file` och `search_docs`. Det spelar på en SLM:s styrka (avgränsade beslut
som verktygsval) och bort från dess svaghet (brett kunnande, lång multi-hop
resonemang).

## Varför just dessa delar

- **Foundry Local** exponerar en **OpenAI-kompatibel HTTP endpoint**, så molnagentkod överförs genom att bara ändra `base_url` (och använda en lokal platshållar-API-nyckel). Den väljer också automatiskt bästa byggnad (CPU/GPU/NPU) för maskinen.
- **Qwen**-modeller är tränade för funktionsanrop och genererar konsekvent välformade verktygsanrop — det är vad som förvandlar en lokal *chat* modell till en lokal *agent*.
- **Chroma** körs i processen och lagrar vektorer på disk, så hela RAG-pipelinen (embed → lagra → hämta → resonera) förblir lokal.
- **MCP** är ett transportlager, inte en molntjänst: en MCP-server kan köras lokalt över `stdio`.

## Viktiga installationskrav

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

~8 GB RAM är en realistisk minimum; en GPU/NPU hjälper men är inte nödvändig.

## Nyckelmönster att reproducera

Peka den lärande mot notebooken
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Sandboxade verktyg**: varje filverktyg löser sökvägar och avvisar allt utanför en enda projektrot — även lokalt körs ett verktyg med användarens rättigheter.
- **Verktygsanrop-loop**: registrera verktyg med OpenAI-verktygsschema, kör begärda verktyg lokalt, mata tillbaka resultat, repetera tills slutgiltigt svar.
- **Lokal RAG**: uppdatera dokument i en Chroma-samling; `search_docs` returnerar top-k bitar.
- **Lokal MCP**: anslut till en lokal server över `stdio`; begränsa den till en projektkatalog och validera dess utdata.

## Hybridrouting (lokal som en av modellerna)

| Situation | Var det körs |
|-----------|---------------|
| Känsliga data / offline | Lokal SLM |
| Enkel, avgränsad uppgift | Lokal SLM (billig, snabb) |
| Svårt multi-hop resonemang på icke-känsliga data | Molnmodell |
| Molnavbrott | Lokal SLM (graciös degradering) |

Detta speglar idén om modellroutning från Lektion 16, där arbetsstationen är en
av rutterna. Föredra design som faller tillbaka till lokal så att agenten degraderas i
kvalitet snarare än att helt misslyckas.

## Skyddsåtgärder för assistenten

- Håll varje fil-/verktygsoperation begränsad till en sandboxad projektkatalog.
- Skicka inte kod eller data till molnet när den lärandes angivna mål är integritet/offline — håll hela pipelinen lokal.
- Sätt realistiska förväntningar på SLM-kvalitet; luta dig mot verktyg och RAG snarare än modellens memorerade kunskap.
- Observera att Lektion 17 inte har någon Foundry Responses-endpoint, så molnets rökprovningsåtgärd gäller inte — validera genom att köra notebooken lokalt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->