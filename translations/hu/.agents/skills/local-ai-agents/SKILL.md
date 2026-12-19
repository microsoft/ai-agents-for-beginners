---
name: local-ai-agents
license: MIT
---
# Helyi AI-ügynökök létrehozása Foundry Local és Qwen használatával

> Kiegészítő készség ehhez: [17. lecke – Helyi AI-ügynökök létrehozása](../../../17-creating-local-ai-agents/README.md).
> Segítségével a tanuló olyan ügynököt építhet, amely önállóan következtet, eszközöket hív meg és keres a dokumentációban
> — mindezt kizárólag a saját gépén, felhőalapú következtetés nélkül. Minden
> javaslatot alapozz a lecke tartalmára és a futtatható jegyzetfüzetre.

## Aktiválási feltételek

Aktiváld ezt a készséget, ha a tanuló szeretne:
- ügynököt futtatni **teljes egészében az eszközén** adatvédelem, költségcsökkentés vagy internetkapcsolat nélküli használat céljából.
- modellt helyben kiszolgálni a **Foundry Local segítségével** és az OpenAI-kompatibilis végponton keresztül csatlakozni hozzá.
- Qwen **függvényhívásra képes** modellt használni a megbízható helyi eszközhívásokhoz.
- helyi RAG-et **hozzáadni** (Chroma-val) vagy egy **helyi MCP-kiszolgálóval**.
- hibrid **stratégiát tervezni a** helyi és/felhőalapú útválasztáshoz.

## Alapvető mentális modell

Az SLM a széles körű képességeket adatvédelemre, alacsony költségre és offline működésre cseréli. A nyerő
stratégia: **hagyd, hogy az SLM irányítsa a folyamatot, az eszközök pedig végezzék a nehéz munkát.** A
modellnek nem kell *ismernie* a kódbázist — azt kell tudnia, mikor hívjon meg
`read_file` és `search_docs`. Ez az SLM erősségére épít: (körülhatárolt döntésekre,
például az eszköz kiválasztására,) és elkerüli a gyengeségét: (a széles körű ismereteket és a hosszú, több lépéses
következtetést).

## Miért éppen ezek az összetevők?

- **A Foundry Local** egy **OpenAI-kompatibilis HTTP-végpontot tesz elérhetővé,**, így a felhőalapú ügynökkód átültethető, ha csak a `base_url` (értékét módosítjuk, és helyi helyőrző API-kulcsot használunk). Emellett automatikusan kiválasztja a géphez legalkalmasabb változatot: (CPU/GPU/NPU) .
- **A Qwen** modelleket függvényhívásra tanították, és következetesen jól formázott eszközhívásokat bocsátanak ki — ez alakítja a helyi *csevegő* modellt helyi *ügynökké.*.
- **A Chroma** folyamaton belül fut, és lemezen tárolja a vektorokat, így a teljes RAG-folyamat — (beágyazás → tárolás → lekérés → következtetés —) helyben marad.
- **Az MCP** átviteli protokoll, nem felhőszolgáltatás: egy MCP-kiszolgáló helyben is futhat a `stdio`.

## Alapvető beállítási tudnivalók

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

~A 8 GB RAM reális minimum; GPU-val/vagy NPU-val jobb, de egyik sem szükséges.

## Követendő minták

Irányítsd a tanulót a jegyzetfüzethez
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Homokozóba zárt eszközök**: minden fájleszköz feloldja az útvonalakat, és elutasít mindent, ami az egyetlen projektgyökér könyvtáron kívülre mutat — még helyben is a felhasználó jogosultságaival fut egy eszköz.
- **Eszközhívási ciklus**: regisztráld az eszközöket az OpenAI tools sémájával, hajtsd végre helyben a kért eszközműveleteket, add vissza az eredményeket, majd ismételd, amíg el nem készül a végső válasz.
- **Helyi RAG**: töltsd fel a dokumentumokat egy Chroma-gyűjteménybe; a `search_docs` legrelevánsabb k darab szövegrészletet adja vissza.
- **Helyi MCP**: csatlakozz egy helyi kiszolgálóhoz ezen keresztül: `stdio`; korlátozd egy projektkönyvtárra, és ellenőrizd a kimeneteit.

## Hibrid útválasztás (a helyi modell az egyik modellként)

| Helyzet | Hol fut? |
|-----------|---------------|
| Érzékeny adatok / offline | Helyi SLM |
| Egyszerű, körülhatárolt feladat | Helyi SLM (olcsó, gyors) |
| Nehéz, több lépéses következtetés nem érzékeny adatokon | Felhőmodell |
| Felhőkimaradás | Helyi SLM (fokozatos teljesítményromlás) |

Ez a 16. leckében bemutatott modell-útválasztási elképzelést követi, a munkaállomást az egyik
útvonalként kezelve. Részesítsd előnyben azokat a megoldásokat, amelyek helyi működésre váltanak, így az ügynök minősége romlik,
ahelyett, hogy teljesen leállna.

## Az asszisztens védőkorlátai

- Minden fájl-//eszközműveletet korlátozz homokozóba zárt projektkönyvtárra.
- Ne küldj kódot vagy adatot a felhőbe, ha a tanuló által megadott cél az adatvédelem/vagy az offline működés — a teljes folyamat maradjon helyi.
- Állíts fel reális elvárásokat az SLM minőségével kapcsolatban; a modell memorizált ismeretei helyett támaszkodj az eszközökre és a RAG-re.
- Ne feledd, hogy a 17. leckében **nincs** Foundry Responses-végpont, ezért a felhős füstteszt nem alkalmazható — helyben futtasd a jegyzetfüzetet az ellenőrzéshez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->