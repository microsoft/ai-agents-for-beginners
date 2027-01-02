---
name: azure-openai-to-responses
license: MIT
---
# Migrace aplikací Python z Azure OpenAI Chat Completions na Responses API

> **ZÁVAZNÉ POKYNY — DODRŽUJTE PŘESNĚ**
>
> Tato dovednost migruje kódové základny Python používající Azure OpenAI Chat Completions
> na jednotné Responses API. Tyto pokyny přesně dodržujte.
> Nevymýšlejte mapování parametrů ani podoby API.

---

## Spouštěče

Aktivujte tuto dovednost, když uživatel chce:
- Migrovat aplikaci Python z Chat Completions na Responses API
- Aktualizovat používání OpenAI SDK v Pythonu na nejnovější podobu API pro Azure OpenAI
- Připravit kód Python pro modely GPT-5 nebo novější, které na Azure vyžadují Responses
- Přepnout z `AzureOpenAI`/`AsyncAzureOpenAI` na standardního klienta `OpenAI`/`AsyncOpenAI` s koncovým bodem v1
- Opravit upozornění na zastaralost související s `AzureOpenAI` konstruktory nebo `api_version`

---

## ⚠️ Kompatibilita modelu — NEJPRVE OVĚŘTE

> **Před migrací ověřte, že vaše nasazení Azure OpenAI podporuje Responses API.**

### 1. Otestujte nasazení (nejrychlejší způsob)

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

> **Poznámka**: `max_output_tokens` má minimální hodnotu **16** v Azure OpenAI. Nižší hodnoty vracejí chybu 400. Pro testy použijte hodnotu 50 nebo vyšší.

Pokud toto vrátí chybu 404, model nasazení zatím nepodporuje Responses — zkontrolujte níže uvedenou referenci nebo znovu nasaďte podporovaný model.

### 2. Zkontrolujte dostupné modely ve své oblasti (doporučeno)

Spusťte vestavěný nástroj pro kompatibilitu modelů a zjistěte, které modely s podporou Responses API jsou dostupné ve vaší konkrétní oblasti:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Tento nástroj živě dotazuje Azure ARM a zobrazuje matici kompatibility — které modely podporují Responses, strukturovaný výstup, nástroje atd. Výsledky můžete zúžit pomocí `--filter gpt-5.1,gpt-5.2` nebo použít `--json` pro skriptování.

### 3. Úplná reference podpory modelů

- **Živý dotaz**: `python migrate.py models` (viz výše — konkrétní pro danou oblast, vždy aktuální)
- **Procházet dostupnost**: [Souhrnná tabulka modelů a dostupnost v jednotlivých oblastech](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Rychlý start a pokyny**: **https://aka.ms/openai/start**

### ⚠️ Omezení starších modelů

> **VAROVÁNÍ**: Starší modely (tedy modely vydané před `gpt-4.1`) nemusí plně podporovat všechny funkce Responses API.
>
> Známá omezení starších modelů:
> - **`reasoning` parametr**: Není podporován u mnoha modelů bez uvažování. Migrujte jej pouze `reasoning` pokud už byl v původním kódu.
> - **`seed` parametr**: V Responses API není vůbec podporován — odeberte jej ze všech požadavků.
> - **Strukturovaný výstup přes `text.format`**: Starší modely nemusí spolehlivě vynucovat `strict: true` schémata JSON.
> - **Orchestrace nástrojů**: Modely GPT-5+ orchestrují volání nástrojů jako součást interního uvažování. Starší modely ve službě Responses stále fungují, ale postrádají tuto hlubokou integraci.
> - **Omezení teploty**: Při migraci na `gpt-5`musí být parametr temperature vynechán nebo nastaven na `1`. Starší modely toto omezení nemají.

### Modely řady O pro uvažování (o1, o3-mini, o3, o4-mini)

Modely řady O mají jedinečná omezení parametrů. Při migraci aplikací využívajících modely řady O:

- **`temperature`**: Musí být `1` (nebo vynechán). Modely řady O nepřijímají jiné hodnoty.
- **`max_completion_tokens` → `max_output_tokens`**: Aplikace používající specifický parametr Azure `max_completion_tokens` musí přejít na `max_output_tokens`. Nastavte vysoké hodnoty (4096+) protože tokeny uvažování se započítávají do limitu.
- **`reasoning_effort`**: Pokud aplikace používá `reasoning_effort` (nízkou/střední/vysokou), ponechte ji — Responses API tento parametr pro modely řady O podporuje.
- **Chování při streamování**: Modely řady O mohou před odesláním událostí textových delt ukládat výstup do vyrovnávací paměti, dokud se nedokončí uvažování. Streamování stále funguje, ale první `response.output_text.delta` může dorazit s větším zpožděním než u modelů GPT.
- **`top_p`**: V modelech řady O není podporováno — pokud je parametr přítomen, odeberte jej.
- **Používání nástrojů**: Modely řady O podporují nástroje přes Responses API stejně jako modely GPT, kvalita orchestrace volání nástrojů se ale u jednotlivých modelů liší.

**Akce — proaktivní upozornění na model**: Během fáze skenování zjistěte, na jaký model aplikace cílí (názvy nasazení, proměnné prostředí, konfigurace). Pokud model předchází verzi `gpt-4.1` (není gpt-4.1 nebo novější), proaktivně uživatele informujte:
- Migrace bude u aktuálního modelu fungovat pro základní text, chat, streamování a nástroje.
- Novější modely (`gpt-5.1`, `gpt-5.2`) nabízejí lepší orchestraci nástrojů, vynucování strukturovaného výstupu, uvažování a dostupnost napříč oblastmi.
- Měli by zvážit upgrade nasazení, až to bude vhodné — migraci to neblokuje.

Migraci neblokujte ani neodmítejte na základě verze modelu. Upozornění má pouze informativní charakter.

### GitHub Models NEPODPORUJE Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) nepodporuje Responses API.**

Pokud kódová základna obsahuje cestu pro GitHub Models (hledejte `base_url` odkazující na `models.github.ai` nebo `models.inference.ai.azure.com`), **zcela ji odeberte** během migrace. Responses API vyžaduje Azure OpenAI, OpenAI nebo kompatibilní místní koncový bod (např. Ollama s podporou Responses).

Akce během skenování:
- Označte všechny cesty pro GitHub Models k odebrání.

---

## Migrace frameworků

Mnoho aplikací používá nad OpenAI frameworky vyšší úrovně. Při jejich migraci se mění vlastní API frameworku, nejen podkladová volání OpenAI.

### Microsoft Agent Framework (MAF)

**Nejprve zkontrolujte verzi MAF** — migrace závisí na tom, zda používáte MAF 1.0.0+ nebo beta verzi před 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **už používá Responses API** — migrace není potřeba. Pokud kódová základna používá zastaralý `OpenAIChatCompletionClient` (který používá `chat.completions.create`), nahraďte jej za `OpenAIChatClient`.

| Před | Po |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Kontrola verze: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF před verzí 1.0.0 (beta/vydání rc)

Ve verzích MAF před 1.0.0 se `OpenAIChatClient` používalo Chat Completions. Aktualizujte na `agent-framework-openai>=1.0.0` kde `OpenAIChatClient` se ve výchozím nastavení používá Responses API.

Žádné další změny nejsou potřeba — `Agent` a rozhraní API nástrojů zůstávají stejná.

### LangChain (`langchain-openai`)

Přidejte `use_responses_api=True` do `ChatOpenAI()`. Aktualizujte také přístup k odpovědi z `.content` na `.text`.

| Před | Po |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Úplné příklady kódu před migrací a po ní najdete v souboru/viz [cheat-sheet.md](./references/cheat-sheet.md).

---

## Pokyny k migraci frontendu

> **Responses API se týká serverové části.** Migrujte backend Python; smlouva HTTP frontendu by měla zůstat beze změny, pokud váš backend není pouze tenkou předávací vrstvou — v takovém případě zvažte použití tvaru požadavku Responses, abyste odstranili překladovou vrstvu. Pokud frontend volá OpenAI přímo pomocí klíče na straně klienta, nejprve tato volání přesuňte do backendu.

### `@microsoft/ai-chat-protocol` zastaralost

Balíček `@microsoft/ai-chat-protocol` npm je zastaralý a měl by být nahrazen balíčkem [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Pokud na něj narazíte ve frontendu:

1. Nahraďte značku skriptu CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Odeberte `AIChatProtocolClient` vytvoření instance (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Nahraďte `client.getStreamedCompletion(messages)` přímým `fetch()` voláním streamovacího koncového bodu backendu.
4. Nahraďte `for await (const response of result)` za `for await (const chunk of readNDJSONStream(response.body))`.
5. Změňte přístup k vlastnosti z `response.delta.content` / `response.error` na `chunk.delta.content` / `chunk.error`.

---

## Cíle

- Vyhledejte všechna místa volání v Pythonu používající Chat Completions nebo zastaralé Completions pro Azure OpenAI.
- Navrhněte plán migrace a pořadí kroků pro kódovou základnu Python.
- Proveďte bezpečné a minimální úpravy pro přechod na Responses API.
- Aktualizujte volající kód tak, aby zpracovával schéma výstupu Responses; nepřidávejte obalové vrstvy pro zpětnou kompatibilitu.
- Spusťte testy/a kontroly lintu; opravte drobné problémy způsobené migrací.
- Připravte malé, snadno kontrolovatelné sady změn a závěrečné shrnutí včetně rozdílů (neprovádějte commit).

---

## Ochranná pravidla

- Upravujte pouze soubory uvnitř pracovního prostoru git. Nikdy nezapisujte mimo něj.
- Neponechávejte pomocné vrstvy pro zpětnou kompatibilitu; migrujte kód na novou podobu API.
- Neponechávejte nefunkční/komentáře k přechodu ani záložní soubory.
- Pokud se dříve používalo streamování, zachovejte jeho sémantiku; jinak použijte nestreamovaný režim.
- Pokud je zapnut režim schvalování, před spouštěním příkazů nebo síťových volání požádejte o schválení.
- Nespouštějte `git add`/`git commit`/`git push`; provádějte pouze úpravy pracovního stromu.

---

## Krok 0: Migrace klienta Azure OpenAI (Předpoklad)

Pokud kódová základna používá `AzureOpenAI` nebo `AsyncAzureOpenAI` konstruktory, nejprve přejděte na standardní `OpenAI` / `AsyncOpenAI` konstruktory. Konstruktory specifické pro Azure jsou zastaralé v `openai>=1.108.1`.

### Proč cesta API v1?

Nový koncový bod `/openai/v1` používá standardního klienta `OpenAI()` namísto `AzureOpenAI()`, nevyžaduje parametr `api_version` a funguje stejně v OpenAI i Azure OpenAI. Stejný kód klienta je připravený na budoucnost — není potřeba spravovat verze.

### Klíčové změny

| Před | Po |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Zcela odebrat |

### Kontrolní seznam úklidu

- Odeberte `api_version` argument při vytváření klienta.
- Odeberte `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` proměnné prostředí z `.env`, nastavení aplikace a souborů infrastruktury Bicep./infrastrukturních souborů.
- Přejmenujte `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` v `.env`, nastavení aplikace, Bicep/infrastruktuře a testovacích přípravcích (standardní konvenci Azure Identity SDK).
- Zajistěte, aby `openai>=1.108.1` v `requirements.txt` nebo `pyproject.toml`.

### Migrace proměnných prostředí

| Stará proměnná prostředí | Akce | Poznámky |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Odebrat** | Není potřeba `api_version` u koncového bodu v1 |
| `AZURE_OPENAI_API_VERSION` | **Odebrat** | Stejné jako výše |
| `AZURE_OPENAI_CLIENT_ID` | **Přejmenovat** → `AZURE_CLIENT_ID` | Standardní konvence Azure Identity SDK pro `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Ponechat** | Stále potřeba pro vytváření `base_url` klienta |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Ponechat** | Používá se jako parametr `model` v `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Ponechat** | Používá se jako `api_key` pro ověřování pomocí klíče |

Příklady nastavení klienta (synchronní, asynchronní, EntraID, klíč API, víceklientské prostředí), viz [cheat-sheet.md](./references/cheat-sheet.md).

---

## Krok 1: Vyhledání míst se zastaralými voláními

Spusťte skript [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) a najděte všechna místa volání, která je třeba migrovat:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Nebo spusťte tato hledání ručně — každý nalezený výskyt je cílem migrace:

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

### Heuristiky (detekce a přepis)

- **Klient Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Konstruktory klienta Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Nástroje**: převeďte definice nástrojů pro volání funkcí z vnořeného formátu (`{"type": "function", "function": {"name": ...}}`) na plochý formát Responses (`{"type": "function", "name": ...}`); použijte `tool_choice`; výsledky nástrojů vracejte jako položky `{"type": "function_call_output", "call_id": ..., "output": ...}` items (nikoli `{"role": "tool", ...}`).
- **Cykly volání nástrojů**: když model vrátí volání funkcí, připojte `response.output` položky ke konverzaci (nikoli ruční `{"role": "assistant", "tool_calls": [...]}` dict), a poté připojte `function_call_output` položky pro každý výsledek.
- **Příklady volání nástrojů s několika ukázkami**: pokud konverzace obsahuje napevno zapsané příklady volání nástrojů, převeďte je na `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` položky. ID musí začínat na `fc_`.
- **`pydantic_function_tool()`**: tento pomocník stále generuje starý vnořený formát a není **kompatibilní** s `responses.create()`. Nahraďte jej ručními definicemi nástrojů nebo obalem, který formát zploští.
- **Více tahů**: udržujte historii konverzace v aplikaci; předchozí tahy předávejte prostřednictvím `input` položek.
- **Formátování**: nahraďte nejvyšší úrovni `response_format` za `text.format` v Responses. Kanonický tvar: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Položky obsahu**: nahraďte Chat `content[].type: "text"` za Responses `content[].type: "input_text"` u uživatelských/a systémových tahů.
- **Položky obrazového obsahu**: nahraďte Chat `content[].type: "image_url"` za Responses `content[].type: "input_image"`. Pole `image_url` se mění z vnořeného objektu `{"url": "..."}` na plochý řetězec. Příklady před/a po migraci najdete v taháku.
- **Úroveň úsilí při uvažování**: **migrujte pouze `reasoning` pokud už existuje v původním kódu**.
- **Zpracování chyb filtru obsahu**: struktura těla chyby se změnila. Chat Completions používalo `error.body["innererror"]["content_filter_result"]` (jednotné číslo)množné číslo, uvnitř pole `error.body["content_filters"][0]["content_filter_results"]` (. Kód, který přistupuje k)vyvolá `innererror` chybu. Upravte jej tak, aby používal novou cestu. `KeyError`Přepište jej tak, aby používal novou cestu.
- **Přímá volání HTTP**: pokud aplikace volá přímo Azure OpenAI REST API (prostřednictvím `requests`, `httpx`, atd.) pomocí `/openai/deployments/{name}/chat/completions?api-version=...`, přepište je na `/openai/v1/responses`. Tělo požadavku se mění: `messages` → `input`, přidejte `max_output_tokens` a `store: false`, odeberte `api-version` parametr dotazu. Tělo odpovědi se mění: `choices[0].message.content` → `output[0].content[0].text` (poznámka: `output_text` je pomocnou vlastností SDK, která v nezpracovaném JSON REST API není přítomna).

---

## Krok 2: Použití migrace

### Poznámky k migraci (Chat Completions → Responses)

- **Proč migrovat**: Responses je jednotné API pro text, nástroje a streamování; Chat Completions je zastaralé. S GPT-5 je Responses nezbytné pro nejlepší výkon.
- **HTTP**: Koncový bod Azure se mění z `/openai/deployments/{name}/chat/completions` na `/openai/v1/responses`.
- **Pole**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` zůstává.
- **Formátování**: `response_format` → `text.format` ve správném objektu.
- **Položky obsahu**: Nahraďte Chat `content[].type: "text"` za Responses `content[].type: "input_text"` u systémových/a uživatelských tahů.
- **Položky obrazového obsahu**: Nahraďte Chat `content[].type: "image_url"` za Responses `content[].type: "input_image"`. Zploštěte pole `image_url` z `{"image_url": {"url": "..."}}` na `{"image_url": "..."}` (prostý řetězec — buď adresu HTTPS, nebo `data:image/...;base64,...` datový identifikátor URI).

### Referenční tabulka mapování parametrů

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (pole položek) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objekt) |
| `temperature` | `temperature` (beze změny) |
| `stop` | `stop` (beze změny) |
| `frequency_penalty` | `frequency_penalty` (beze změny) |
| `presence_penalty` | `presence_penalty` (beze změny) |
| `tools` / volání funkcí | `tools` (beze změny) |
| `seed` | **Odebrat** (není podporováno) |
| `store` | `store` (nastavit na `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (plochý řetězec) |

Úplné příklady kódu před/a po migraci najdete v [cheat-sheet.md](./references/cheat-sheet.md).

Informace o migraci testovací infrastruktury ((mocky, snímky, aserce))najdete v [test-migration.md](./references/test-migration.md).

Řešení chyb a záludností najdete v [troubleshooting.md](./references/troubleshooting.md).

---

## Uchovávání dat a stav

- Nastavte `store: false` u všech požadavků Responses.
- Nespoléhejte na předchozí ID zpráv ani kontext uložený na serveru; spravujte stav na straně klienta a omezte metadata na minimum.

---

## Kritéria přijetí

### Kontroly na úrovni kódu (všechny musí projít)

- [ ] Žádné výskyty `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` v migrovaných souborech.
- [ ] Žádné výskyty `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — všechny konstrukce používají `OpenAI`/`AsyncOpenAI` s koncovým bodem v1.
- [ ] Žádné výskyty `rg "models\.github\.ai|models\.inference\.ai\.azure"` — cesty kódu GitHub Models byly odstraněny.
- [ ] Žádné výskyty `rg "OpenAIChatCompletionClient"` — kód MAF 1.0.0+ používá `OpenAIChatClient` (které využívá Responses API). Ve verzích před 1.0.0 proveďte upgrade na `agent-framework-openai>=1.0.0`.
- [ ] Všechna `ChatOpenAI(...)` volání obsahují `use_responses_api=True`.
- [ ] Žádné výskyty `rg "choices\[0\]"` — veškerý přístup k odpovědi používá `resp.output_text` nebo schéma výstupu Responses.
- [ ] Žádné `response_format` na nejvyšší úrovni; veškerý strukturovaný výstup používá `text={"format": {...}}`.
- [ ] `openai>=1.108.1` a `azure-identity` v `requirements.txt` nebo `pyproject.toml`; závislosti byly znovu nainstalovány.
- [ ] `store=False` nastaveno u každého `responses.create` volání.
- [ ] Žádné `api_version` při vytváření klienta; `AZURE_OPENAI_API_VERSION` odstraněno ze souborů prostředí a infrastruktury.

### Kontroly testovací infrastruktury (všechny musí projít)

- [ ] Žádné výskyty `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Žádné výskyty `rg "_azure_ad_token_provider" tests/` — aserce byly aktualizovány tak, aby kontrolovaly `isinstance(client, AsyncOpenAI)` nebo `base_url`.
- [ ] Žádné výskyty `rg "prompt_filter_results|content_filter_results" tests/` — mocky specifické pro Azure byly odstraněny.
- [ ] Mockovací přípravky používají `kwargs.get("input")` nikoli `kwargs.get("messages")`.
- [ ] Snímky / zlaté soubory byly aktualizovány podle formátu streamování Responses (žádné `choices[0]`, `function_call`, `logprobs`, atd.).
- [ ] `pytest` po všech aktualizacích testů projde bez chyb.

### Kontroly chování (ověřte ručně nebo pomocí testovacího běhu)

- [ ] **Základní dokončení**: bez streamování `responses.create` vrátí neprázdný `output_text`.
- [ ] **Stejné chování při streamování**: pokud původní kód používal streamování, migrovaný kód streamuje a vrací `response.output_text.delta` události s neprázdnými částmi.
- [ ] **Strukturovaný výstup**: při použití `text.format` s `json_schema`, `json.loads(resp.output_text)` proběhne úspěšně a odpovídá schématu.
- [ ] **Cyklus volání nástrojů**: pokud se používají nástroje, model je vyvolá, aplikace je spustí a následný požadavek vrátí konečnou `output_text` (bez nekonečné smyčky).
- [ ] **Rovnocennost asynchronního zpracování**: pokud se používalo `AsyncAzureOpenAI` , `AsyncOpenAI` ekvivalent funguje s `await`.
- [ ] **Míra chyb**: žádné nové chyby 400 ani/401/404 ve srovnání se stavem před migrací.

### Výstupy

- Shrnutí obsahuje upravené soubory, počty starých míst volání před/a po migraci a další kroky.
- Změny jsou pouze úpravami v pracovním stromu (bez commitů).

---

## Požadavky na verzi SDK

| Balíček | Minimální verze |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Nejnovější (pro ověřování EntraID) |

---

## Odkazy

- [Tahák — všechny úryvky kódu](./references/cheat-sheet.md)
- [Migrace testů — mocky, snímky, aserce](./references/test-migration.md)
- [Řešení problémů — chyby, tabulka rizik, záludnosti](./references/troubleshooting.md)
- [detect_legacy.py — automatický skener](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Dokumentace Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Životní cyklus verzí Azure OpenAI API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referenční dokumentace OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->