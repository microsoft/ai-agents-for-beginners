---
name: azure-openai-to-responses
license: MIT
---
# Python-alkalmazások migrálása az Azure OpenAI Chat Completions API-ról a Responses API-ra

> **MÉRVADÓ ÚTMUTATÁS — PONTOSAN KÖVESD**
>
> Ez a képesség az Azure OpenAI Chat Completions API-t használó Python-kódbázisokat migrálja
> az egységes Responses API-ra. Pontosan kövesd ezeket az utasításokat.
> Ne rögtönözz paramétermegfeleltetéseket, és ne találj ki API-struktúrákat.

---

## Aktiválási feltételek

Aktiváld ezt a képességet, ha a felhasználó a következőt szeretné:
- Egy Python-alkalmazás migrálása az Azure OpenAI Chat Completions API-ról a Responses API-ra
- A Python OpenAI SDK használatának frissítése a legújabb API-struktúrára az Azure OpenAI szolgáltatással
- Python-kód előkészítése olyan GPT-5 vagy újabb modellekhez, amelyekhez Azure-on a Responses API szükséges
- Átváltás erről: `AzureOpenAI`/`AsyncAzureOpenAI` a szabványos `OpenAI`/`AsyncOpenAI` kliensre a v1 végponttal
- A következőkkel kapcsolatos elavulási figyelmeztetések javítása: `AzureOpenAI` konstruktorok vagy `api_version`

---

## ⚠️ Modellkompatibilitás — ELŐSZÖR ELLENŐRIZD

> **Migrálás előtt ellenőrizd, hogy az Azure OpenAI-telepítésed támogatja-e a Responses API-t.**

### 1. Gyors ellenőrzés a telepítésen (leggyorsabb)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Megjegyzés**: `max_output_tokens` értéke **legalább 16** az Azure OpenAI szolgáltatásban. A 16-nál kisebb értékek 400-as hibát okoznak. A gyors ellenőrzésekhez használj legalább 50-et.

Ha ez 404-es hibát ad vissza, a telepített modell még nem támogatja a Responses API-t — nézd meg az alábbi hivatkozást, vagy telepíts újra egy támogatott modellel.

### 2. Az elérhető modellek ellenőrzése a régiódban (ajánlott)

Futtasd a beépített modellkompatibilitási eszközt, hogy megtudd, mely modellek támogatják a Responses API-t az adott régióban:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Ez élő lekérdezést végez az Azure ARM szolgáltatásban, és megjelenít egy kompatibilitási mátrixot — hogy mely modellek támogatják a Responses API-t, a strukturált kimenetet, az eszközöket stb. Használd ezt: `--filter gpt-5.1,gpt-5.2` az eredmények szűkítéséhez, vagy ezt: `--json` szkripteléshez.

### 3. Teljes modellkompatibilitási referencia

- **Élő lekérdezés**: `python migrate.py models` (lásd fent — régióspecifikus, mindig naprakész)
- **Elérhetőség böngészése**: [Modell-összefoglaló táblázat és régiónkénti elérhetőség](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Gyorsútmutató és útmutatás**: **https://aka.ms/openai/start**

### ⚠️ Régebbi modellek korlátozásai

> **FIGYELMEZTETÉS**: Régebbi modellek (amelyek korábbiak ennél: `gpt-4.1`) előfordulhat, hogy nem támogatják teljes mértékben a Responses API összes funkcióját.
>
> A régebbi modellek ismert korlátozásai:
> - **`reasoning` paraméter**: Sok, nem következtető modell nem támogatja. Csak akkor migráld, ha `reasoning` már szerepelt az eredeti kódban.
> - **`seed` paraméter**: A Responses API egyáltalán nem támogatja — távolítsd el minden kérésből.
> - **Strukturált kimenet a következővel: `text.format`**: A régebbi modellek nem feltétlenül tartják be megbízhatóan a `strict: true` JSON-sémákat.
> - **Eszközök vezérlése**: A GPT-5+ a belső következtetés részeként vezérli az eszközhívásokat. A régebbi, Responses API-t használó modellek is működnek, de nem rendelkeznek ezzel a szoros integrációval.
> - **Hőmérsékleti korlátozások**: A következőre való migráláskor: `gpt-5`a hőmérsékletet el kell hagyni, vagy az értékét erre kell állítani: `1`. A régebbi modellekre nem vonatkozik ilyen korlátozás.

### O-sorozatú következtető modellek (o1, o3-mini, o3, o4-mini)

Az O-sorozatú modellek paraméterkorlátozásai egyediek. Az O-sorozatú modelleket célzó alkalmazások migrálásakor:

- **`temperature`**: Kötelező értéke `1` (vagy el kell hagyni). Az O-sorozatú modellek más értékeket nem fogadnak el.
- **`max_completion_tokens` → `max_output_tokens`**: Az Azure-specifikus `max_completion_tokens` alkalmazásoknak át kell állniuk erre: `max_output_tokens`. Állíts be magas értékeket, (4096+) mert a következtetési tokenek beleszámítanak a korlátba.
- **`reasoning_effort`**: Ha az alkalmazás ezt használja: `reasoning_effort` (low/medium/high), hagyd meg — a Responses API támogatja ezt a paramétert az O-sorozatú modelleknél.
- **A streamelés viselkedése**: Az O-sorozatú modellek a következtetés befejezéséig pufferelhetik a kimenetet, mielőtt szöveges deltaeseményeket bocsátanának ki. A streamelés továbbra is működik, de az első `response.output_text.delta` a GPT-modellekhez képest hosszabb késéssel érkezhet meg.
- **`top_p`**: Az O-sorozatú modellek nem támogatják — távolítsd el, ha szerepel.
- **Eszközhasználat**: Az O-sorozatú modellek a Responses API-n keresztül ugyanúgy támogatják az eszközöket, mint a GPT-modellek, de az eszközhívások vezérlésének minősége modellenként eltér.

**Teendő — proaktív tájékoztatás a modellről**: A vizsgálati szakaszban ellenőrizd, melyik modellt célozza az alkalmazás (telepítésnevek, környezeti változók, konfiguráció). Ha a modell korábbi ennél: `gpt-4.1` (nem gpt-4.1+), tájékoztasd proaktívan a felhasználót:
- A migráció az aktuális modellen is működni fog az alapvető szöveg-, csevegési, streamelési és eszközfunkciókhoz.
- Az újabb modellek (`gpt-5.1`, `gpt-5.2`) jobb eszközvezérlést, strukturált kimenet-érvényesítést, következtetést és több régióban való elérhetőséget kínálnak.
- Érdemes lehet később frissíteniük a telepített modellt — ez nem akadályozza a migrációt.

Ne akadályozd meg és ne utasítsd el a migrálást a modellverzió miatt. A tájékoztatás csak információs célú.

### A GitHub Models NEM támogatja a Responses API-t

> **A GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) nem támogatja a Responses API-t.**

Ha a kódbázisban van GitHub Models-kódútvonal, (keresd a következőt: `base_url` amely erre mutat: `models.github.ai` vagy erre: `models.inference.ai.azure.com`), **távolítsd el teljes egészében** a migrálás során. A Responses API-hoz Azure OpenAI, OpenAI vagy kompatibilis helyi végpont szükséges (például egy Responses-támogatású Ollama).

Teendő a vizsgálat során:
- Jelöld meg eltávolításra a GitHub Models összes kódútvonalát.

---

## Keretrendszer-migráció

Sok alkalmazás magasabb szintű keretrendszereket használ az OpenAI-ra építve. Ezek migrálásakor a keretrendszer saját API-ja változik — nem csupán az alapul szolgáló OpenAI-hívások.

### Microsoft Agent Framework (MAF)

**Először ellenőrizd a MAF-verziódat** — a migráció attól függ, hogy MAF 1.0.0+ vagy 1.0.0 előtti béta/RC-verziót használsz-e.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **már a Responses API-t használja** — nincs szükség migrációra. Ha a kódbázis a régi változatot használja: `OpenAIChatCompletionClient` (amely ezt használja: `chat.completions.create`), cseréld le erre: `OpenAIChatClient`.

| Előtte | Utána |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

A verzió ellenőrzése: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 előtt (béta-/RC-kiadások)

A MAF 1.0.0 előtti verzióiban a `OpenAIChatClient` a Chat Completions API-t használta. Frissíts erre: `agent-framework-openai>=1.0.0` ahol a `OpenAIChatClient` alapértelmezés szerint a Responses API-t használja.

Nincs szükség más módosításra — a `Agent` és az eszköz-API-k változatlanok maradnak.

### LangChain (`langchain-openai`)

Add hozzá a következőt: `use_responses_api=True` ehhez: `ChatOpenAI()`. Frissítsd a válasz elérését is erről: `.content` erre: `.text`.

| Előtte | Utána |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

A teljes előtte/és utána példakódért lásd a következőt: [cheat-sheet.md](./references/cheat-sheet.md).

---

## Útmutató a frontend migrálásához

> **A Responses API szerveroldali szolgáltatás.** Migráld a Python-háttérrendszert; a frontend HTTP-szerződése maradjon változatlan, kivéve, ha a háttér csak vékony átjáróréteg — ilyen esetben fontold meg a Responses-kérésformátum átvételét egy köztes átalakítási réteg kiiktatásához. Ha a frontend közvetlenül, kliensoldali kulccsal hívja az OpenAI-t, először helyezd át ezeket a hívásokat egy háttérrendszerbe.

### `@microsoft/ai-chat-protocol` elavulási

A `@microsoft/ai-chat-protocol` npm-csomag elavult, és le kell cserélni erre: [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Ha a frontendben találkozol vele:

1. Cseréld le a CDN-szkriptcímkét:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Távolítsd el a `AIChatProtocolClient` példányosítását (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Cseréld le ezt: `client.getStreamedCompletion(messages)` közvetlen `fetch()` hívásra a háttér streamelési végpontjához.
4. Cseréld le ezt: `for await (const response of result)` erre: `for await (const chunk of readNDJSONStream(response.body))`.
5. Frissítsd a tulajdonság elérését erről: `response.delta.content` / `response.error` erre: `chunk.delta.content` / `chunk.error`.

---

## Célok

- Sorold fel az Azure OpenAI Chat Completions vagy régi Completions API-ját használó összes Python-hívási helyet.
- Javasolj migrációs tervet és sorrendet a Python-kódbázishoz.
- Végezz biztonságos, minimális módosításokat a Responses API-ra való átálláshoz.
- Frissítsd a hívókat, hogy a Responses kimeneti sémáját használják; ne alkalmazz visszafelé kompatibilitási burkolókat.
- Futtasd a teszteket/és a lintellenőrzéseket; javítsd a migráció által okozott egyszerű hibákat.
- Készíts kis, könnyen áttekinthető módosításcsomagokat, és adj végső összefoglalót a változtatásokról (ne commitolj).

---

## Védőkorlátok

- Csak a git-munkaterületen belüli fájlokat módosítsd. Soha ne írj azon kívülre.
- Ne őrizz meg visszafelé kompatibilitást biztosító kerülőmegoldásokat; migráld a kódot az új API-struktúrára.
- Ne hagyj hátra elavult/átállásra utaló megjegyzéseket vagy biztonsági mentési fájlokat.
- Ha korábban használtak streamelést, őrizd meg annak szemantikáját; egyébként használj nem streamelt működést.
- Jóváhagyási módban kérj engedélyt parancsok vagy hálózati hívások futtatása előtt.
- Ne futtass `git add`/`git commit`/`git push`; csak a munkafán végzett módosításokat készítsd el.

---

## 0. lépés: Azure OpenAI-kliens migrálása (Előfeltétel)

Ha a kódbázis a következőt használja: `AzureOpenAI` vagy `AsyncAzureOpenAI` konstruktorokat, először migráld őket a szabványos `OpenAI` / `AsyncOpenAI` konstruktorokra. Az Azure-specifikus konstruktorok elavultak a következőben: `openai>=1.108.1`.

### Miért a v1 API-útvonal?

Az új `/openai/v1` végpont a szabványos `OpenAI()` klienst használja a `AzureOpenAI()`helyett, nem igényel `api_version` paramétert, és az OpenAI, illetve az Azure OpenAI szolgáltatással is azonos módon működik. Ugyanaz a klienskód időtálló — nincs szükség verziókezelésre.

### Főbb változások

| Előtte | Utána |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Teljesen eltávolítandó |

### Tisztítási ellenőrzőlista

- Távolítsd el a következőt: `api_version` argumentumot a kliens létrehozásából.
- Távolítsd el a következőket: `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` környezeti változókat a `.env`alkalmazásbeállításokból és a Bicep/infrastruktúrafájlokból.
- Nevezd át a következőt: `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` ebben: `.env`, az alkalmazásbeállításokban, a Bicep/infrastruktúrában és a tesztsegédfájlokban (a szabványos Azure Identity SDK-konvenció szerint).
- Győződj meg arról, hogy a következő: `openai>=1.108.1` a következőben: `requirements.txt` vagy `pyproject.toml`.

### Környezeti változók migrálása

| Régi környezeti változó | Teendő | Megjegyzések |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Távolítsd el** | Nem `api_version` szükséges a v1 végponttal |
| `AZURE_OPENAI_API_VERSION` | **Távolítsd el** | Ugyanaz, mint fent |
| `AZURE_OPENAI_CLIENT_ID` | **Nevezd át** → `AZURE_CLIENT_ID` | A szabványos Azure Identity SDK-konvenció szerint a következőhöz: `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Tartsd meg** | Továbbra is szükséges a következőhöz: `base_url` létrehozása |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Tartsd meg** | A következőként használatos: `model` paraméter ebben: `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Tartsd meg** | A következőként használatos: `api_key` kulcsalapú hitelesítéshez |

A kliens beállítására vonatkozó kódpéldákat (szinkron, aszinkron, EntraID, API-kulcs, több-bérlős)esetén lásd itt: [cheat-sheet.md](./references/cheat-sheet.md).

---

## 1. lépés: Régi hívási helyek felderítése

Futtasd a következőt: [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) szkriptet az összes migrálandó hívási hely megtalálásához:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Vagy futtasd le manuálisan ezeket a kereséseket — minden találat migrálási célpont:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Heurisztikák (felderítés és átírás)

- **Chat Completions-kliens**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure-konstruktorok**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Eszközök**: a függvényhívó eszközdefiníciók beágyazott formátumának átalakítása (`{"type": "function", "function": {"name": ...}}`) a Responses lapos formátumára (`{"type": "function", "name": ...}`); használd ezt: `tool_choice`; az eszközök eredményét a következőként add vissza: `{"type": "function_call_output", "call_id": ..., "output": ...}` elemek (nemként `{"role": "tool", ...}`).
- **Eszközhívások oda-vissza**: amikor a modell függvényhívásokat ad vissza, fűzd hozzá a `response.output` elemeket a beszélgetéshez (ne manuális `{"role": "assistant", "tool_calls": [...]}` dict), majd fűzd hozzá `function_call_output` elemeket minden eredményhez.
- **Few-shot eszközpéldák**: ha a beszélgetés rögzített eszközhívási példákat tartalmaz, alakítsd át őket `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` elemekké. Az azonosítóknak ezzel kell kezdődniük: `fc_`.
- **`pydantic_function_tool()`**: ez a segédfüggvény továbbra is a régi, beágyazott formátumot állítja elő, és **nem kompatibilis** a `responses.create()`formátummal. Cseréld le manuális eszközdefiníciókra vagy egy kilapító burkolóra.
- **Többfordulós**: tartsd fenn a beszélgetési előzményeket az alkalmazásban; add át a korábbi fordulókat az `input` elemekkel.
- **Formázás**: cseréld le a Chat legfelső szintű `response_format` mezőjét erre: `text.format` a Responses API-ban. Kanonikus alak: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Tartalomelemek**: cseréld le a Chat `content[].type: "text"` mezőjét a Responses API-ban használatosra `content[].type: "input_text"` a felhasználói/és rendszerüzenetekhez.
- **Képeket tartalmazó elemek**: cseréld le a Chat `content[].type: "image_url"` mezőjét a Responses API-ban használatosra `content[].type: "input_image"`. A `image_url` mező egy beágyazott objektum helyett `{"url": "..."}` egyszerű szöveggé válik. A súgólapon példák láthatók az előtte/és utána állapotra.
- **Reasoning effort**: **csak akkor migráld, `reasoning` ha már szerepel az eredeti kódban**.
- **Tartalomszűrési hibák kezelése**: megváltozott a hibatörzs szerkezete. A Chat Completions az alábbi alakot használta: `error.body["innererror"]["content_filter_result"]` (egyes számú); a Responses API ehelyett `error.body["content_filters"][0]["content_filter_results"]` (többes számú alakot használ, egy tömbön belül). Az ezt elérő kód `innererror` hibát fog dobni `KeyError`. Írd át az új elérési út használatára.
- **Közvetlen HTTP-hívások**: ha az alkalmazás közvetlenül hívja meg az Azure OpenAI REST API-t (például `requests`, `httpx`stb.) használatával `/openai/deployments/{name}/chat/completions?api-version=...`, írd át erre: `/openai/v1/responses`. A kérés törzse megváltozik: `messages` → `input`, add hozzá `max_output_tokens` és `store: false`, távolítsd el a `api-version` lekérdezési paramétert. A válasz törzse megváltozik: `choices[0].message.content` → `output[0].content[0].text` (megjegyzés: `output_text` SDK-kényelmi tulajdonság, amely a nyers REST JSON-ban nem szerepel).

---

## 2. lépés: A migráció végrehajtása

### Migrációs megjegyzések (Chat Completions → Responses)

- **Miért érdemes migrálni?**: A Responses az egységes API a szövegekhez, eszközökhöz és adatfolyamokhoz; a Chat Completions elavult. A GPT-5 esetében a legjobb teljesítményhez a Responses használata szükséges.
- **HTTP**: Az Azure-végpont erről változik: `/openai/deployments/{name}/chat/completions` erre: `/openai/v1/responses`.
- **Mezők**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` változatlan marad.
- **Formázás**: `response_format` → `text.format` megfelelő objektummal.
- **Tartalomelemek**: Cseréld le a Chat `content[].type: "text"` mezőjét a Responses API-ban használatosra `content[].type: "input_text"` a rendszer-/és felhasználói fordulókhoz.
- **Képeket tartalmazó elemek**: Cseréld le a Chat `content[].type: "image_url"` mezőjét a Responses API-ban használatosra `content[].type: "input_image"`. A `image_url` mezőt alakítsd át erről: `{"image_url": {"url": "..."}}` erre: `{"image_url": "..."}` (egyszerű szöveges értékre — HTTPS URL-re vagy `data:image/...;base64,...` adat-URI-ra).

### Paraméterek megfeleltetési táblázata

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (elemek tömbje) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objektum) |
| `temperature` | `temperature` (változatlan) |
| `stop` | `stop` (változatlan) |
| `frequency_penalty` | `frequency_penalty` (változatlan) |
| `presence_penalty` | `presence_penalty` (változatlan) |
| `tools` / függvényhívás | `tools` (változatlan) |
| `seed` | **Távolítsd el** (nem támogatott) |
| `store` | `store` (beállítva erre: `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (egyszerű szöveg) |

Az előtte/és utána állapotra vonatkozó teljes kódpéldákért lásd: [cheat-sheet.md](./references/cheat-sheet.md).

A tesztinfrastruktúra migrációjával kapcsolatos (mockokért, pillanatképekért és ellenőrzésekért), lásd: [test-migration.md](./references/test-migration.md).

A hibák és buktatók elhárításával kapcsolatban lásd: [troubleshooting.md](./references/troubleshooting.md).

---

## Adatmegőrzés és állapot

- Állítsd be a `store: false` értéket minden Responses-kérésnél.
- Ne hagyatkozz korábbi üzenetazonosítókra vagy a kiszolgálón tárolt kontextusra; az állapotot az ügyfél kezelje, a metaadatok mennyiségét pedig tartsd minimálisra.

---

## Elfogadási feltételek

### Kódszintű ellenőrzési feltételek (mindegyiknek teljesülnie kell)

- [ ] Egyetlen találat sincs erre: `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` a migrált fájlokban.
- [ ] Egyetlen találat sincs erre: `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — minden konstruktor a `OpenAI`/`AsyncOpenAI` v1-es végponttal használja.
- [ ] Egyetlen találat sincs erre: `rg "models\.github\.ai|models\.inference\.ai\.azure"` — a GitHub Models kódútvonalai eltávolítva.
- [ ] Egyetlen találat sincs erre: `rg "OpenAIChatCompletionClient"` — a MAF 1.0.0+ kód a következőt használja: `OpenAIChatClient` (amely a Responses API-t használja). 1.0.0 előtti verzió esetén frissíts erre: `agent-framework-openai>=1.0.0`.
- [ ] Minden `ChatOpenAI(...)` hívás tartalmazza ezt: `use_responses_api=True`.
- [ ] Egyetlen találat sincs erre: `rg "choices\[0\]"` — minden válasz elérése a következőt használja: `resp.output_text` vagy a Responses kimeneti sémáját.
- [ ] Nincs `response_format` legfelső szinten; minden strukturált kimenet a következőt használja: `text={"format": {...}}`.
- [ ] `openai>=1.108.1` és `azure-identity` a következőben: `requirements.txt` vagy `pyproject.toml`; a függőségek újratelepítve.
- [ ] `store=False` beállítva minden `responses.create` hívásnál.
- [ ] Nincs `api_version` az ügyfél létrehozásakor; `AZURE_OPENAI_API_VERSION` eltávolítva a környezeti fájlokból és az infrastruktúrából.

### Tesztinfrastruktúra ellenőrzési feltételei (mindegyiknek teljesülnie kell)

- [ ] Egyetlen találat sincs erre: `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Egyetlen találat sincs erre: `rg "_azure_ad_token_provider" tests/` — az ellenőrzések frissítve, hogy a következőt vizsgálják: `isinstance(client, AsyncOpenAI)` vagy `base_url`.
- [ ] Egyetlen találat sincs erre: `rg "prompt_filter_results|content_filter_results" tests/` — az Azure-specifikus szűrő-mockok eltávolítva.
- [ ] A mock-fixture-ök a következőt használják: `kwargs.get("input")` nem ezt: `kwargs.get("messages")`.
- [ ] A pillanatképek / az aranyfájlok frissítve a Responses adatfolyamának formátumára (nincs `choices[0]`, `function_call`, `logprobs`, stb.).
- [ ] `pytest` minden tesztfrissítés után, hiba nélkül lefut.

### Viselkedési ellenőrzési feltételek (kézzel vagy tesztkörnyezettel ellenőrizd)

- [ ] **Alapvető kiegészítés**: nem adatfolyamos `responses.create` nem üres értéket ad vissza `output_text`.
- [ ] **Adatfolyam-egyezés**: ha az eredeti kód adatfolyamot használt, a migrált kód is adatfolyamot kezel, és `response.output_text.delta` nem üres deltaértékeket tartalmazó eseményeket ad vissza.
- [ ] **Strukturált kimenet**: ha a következőt használja: `text.format` a következővel: `json_schema`, `json.loads(resp.output_text)` sikeresen lefut, és megfelel a sémának.
- [ ] **Eszközhívási ciklus**: ha vannak eszközök, a modell eszközhívásokat kezdeményez, az alkalmazás végrehajtja őket, az ezt követő kérés pedig végleges `output_text` (nincs végtelen ciklus).
- [ ] **Aszinkron működés egyezése**: ha a következőt `AsyncAzureOpenAI` használták, `AsyncOpenAI` az egyenértékű működik a következővel: `await`.
- [ ] **Hibaarány**: nincs új 400-as vagy/401/404-es hiba a migráció előtti alapállapothoz képest.

### Eredmények

- Az összefoglaló felsorolja a módosított fájlokat, a régi hívási helyek migráció előtti/és utáni számát, valamint a következő lépéseket.
- A módosítások csak a munkapéldányt érintik (nincs commit).

---

## SDK-verziókövetelmények

| Csomag | Minimális verzió |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Legújabb (EntraID-hitelesítéshez) |

---

## Hivatkozások

- [Súgólap — az összes kódrészlet](./references/cheat-sheet.md)
- [Tesztmigráció — mockok, pillanatképek, ellenőrzések](./references/test-migration.md)
- [Hibaelhárítás — hibák, kockázati táblázat, buktatók](./references/troubleshooting.md)
- [detect_legacy.py — automatikus kereső](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API dokumentáció](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API-verziók életciklusa](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API-referencia](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->