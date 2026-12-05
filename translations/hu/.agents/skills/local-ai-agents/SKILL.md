---
name: local-ai-agents
license: MIT
---
# Helyi AI ügynökök létrehozása Foundry Local és Qwen segítségével

> Kísérő készség a [17. lecke – Helyi AI ügynökök létrehozása](../../../17-creating-local-ai-agents/README.md) számára.
> Használd arra, hogy segíts egy tanulónak olyan ügynököt építeni, amely önállóan gondolkodik, eszközöket hív meg, és dokumentációt keres
> kizárólag a saját gépén — felhő alapú következtetés nélkül. Minden javaslat legyen megalapozott a lecke tartalmában és a futtatható jegyzetfüzetben.




- Egy ügynököt **teljes egészében helyben futtatni** adatvédelem, költségek vagy offline működés miatt.
- Egy modellt helyben szolgáltatni **Foundry Local**-lal és az OpenAI-kompatibilis végponton keresztül csatlakozni.
- Egy **Qwen funkcióhívó** modellt használni a megbízható helyi eszközmeghívások érdekében.
- **Helyi RAG**-ot (Chroma) vagy **helyi MCP szervert** hozzáadni.
- Egy **hibrid** helyi/felhő alapú irányítási stratégiát tervezni.




Egy SLM a szélességet cseréli adatvédelemre, költségre és offline működésre.  
stratégia: **hagyjuk, hogy az SLM koordináljon, és hagyjuk, hogy az eszközök végezzék a nehéz munkát.** A
modellnek nem kell *ismernie* a kódbázist — tudnia kell, mikor hívja meg a
`read_file` és `search_docs`-et. Ez az SLM erősségére játszik rá (korlátos döntések,
mint az eszközválasztás) és távol tartja a gyengeségétől (széleskörű tudás, hosszú többlépéses
következtetés).

## Miért pont ezek az elemek

- A **Foundry Local** egy **OpenAI-kompatibilis HTTP végpontot** tesz elérhetővé, így a felhőügynök kód csak `base_url` megváltoztatásával vihető át (és helyi helyettesítő API kulcs használatával). Az is automatikusan kiválasztja a géphez legmegfelelőbb buildet (CPU/GPU/NPU).
- A **Qwen** modellek funkcióhívásra vannak kiképezve és következetesen jól formázott eszközhívásokat generálnak — ez az, ami egy helyi *chat* modellt helyi *ügynökké* alakít.
- A **Chroma** folyamatban fut és vektorokat tárol lemezen, így a teljes RAG folyamat (beágyazás → tárolás → visszakeresés → következtetés) helyi marad.
- Az **MCP** egy szállítási eszköz, nem felhőszolgáltatás: egy MCP szerver `stdio` fölött helyben futhat.

## Beállítás alapjai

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

kb. 8 GB RAM reális minimum; egy GPU/NPU segít, de nem kötelező.

## Fontos minták, amiket reprodukálni kell

A tanulót irányítsd a jegyzetfüzethez
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Homokozó eszközök**: minden fájleszköz feloldja az útvonalakat és elutasít bármit, ami egyetlen projektgyökéren kívül esik — még helyben is, az eszköz a felhasználó jogosultságaival fut.
- **Eszközhívó ciklus**: regisztráld az eszközöket az OpenAI eszköz sémával, futtasd a kért eszközöket helyben, add vissza az eredményeket, ismételd, amíg végleges választ nem kapsz.
- **Helyi RAG**: dokumentumokat írj be egy Chroma gyűjteménybe; `search_docs` visszaadja a legjobb k darabot.
- **Helyi MCP**: kapcsolódj egy helyi szerverhez `stdio` fölött; korlátozd egy projektdirektóriumra és ellenőrizd a kimeneteit.

## Hibrid útválasztás (helyi mint az egyik modell)

| Helyzet | Hol fut |
|-----------|---------------|
| Szenzitív adatok / offline | Helyi SLM |
| Egyszerű, korlátos feladat | Helyi SLM (olcsó, gyors) |
| Nehéz több lépéses következtetés nem szenzitív adatokon | Felhő modell |
| Felhőkimaradás | Helyi SLM (zökkenőmentes leépülés) |

Ez tükrözi a tanulság 16-ból az útválasztás modelljét, ahol a munkaállomás az egyik
útvonal. Előnyben részesítsünk olyan terveket, amelyek helyi visszaeséshez vezetnek, hogy az ügynök minősége romoljon,
ahelyett, hogy teljesen meghibásodna.

## Biztonsági korlátok az asszisztens számára

- Minden fájl/eszköz műveletet korlátozz egy homokozó projektkönyvtárra.
- Ne küldj kódot vagy adatot a felhőbe, ha a tanuló kifejezett célja a privát szféra/offline működés — tartsd a teljes folyamatot helyi szinten.
- Állíts be reális elvárásokat az SLM minőségére; támaszkodj inkább az eszközökre és a RAG-re, semmint a modell memorizált tudására.
- Ne feledd, hogy a 17. lecke **nem** tartalmaz Foundry Válaszok végpontot, így a felhőfüstteszt akció nem alkalmazható — ellenőrizd helyben a jegyzetfüzetfuttatással.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->