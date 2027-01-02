---
name: azure-openai-to-responses
license: MIT
description: 'Migrujte aplikácie v Pythone z Azure OpenAI Chat Completions na Responses
  API. Zahŕňa migráciu klientov AzureOpenAI/AsyncAzureOpenAI na koncový bod v1, streamovanie,
  nástroje, štruktúrovaný výstup, viacnásobné ťahy, autentifikáciu EntraID a kontroly
  kompatibility modelov. Zamerané na Python a špecifické pre Azure OpenAI. POUŽITE
  PRE: migráciu na Responses API, prechod z chat completions, openai responses, aktualizáciu
  openai SDK, migráciu na Responses API, prechod z completions na responses, migráciu
  gpt-5, migráciu azure openai v Pythone, prechod z chat completions na responses,
  prechod z klienta AzureOpenAI na OpenAI, aktualizáciu azure openai v Pythone. NEPOUŽÍVAJTE
  PRE: tvorbu nových aplikácií od začiatku (použite priamo Responses), migrácie v
  Node/TypeScript/C#/Java/Go (táto zručnosť je určená iba pre Python), nastavenie
  infraštruktúry Azure (použite azure-prepare), nasadzovanie modelov (použite microsoft-foundry).'
---
# Migrácia aplikácií Python z Azure OpenAI Chat Completions na Responses API

> **ZÁVÄZNÉ POKYNY — DODRŽIAVAJTE PRESNE**
>
> Táto zručnosť migruje kódové základne Python, ktoré používajú Azure OpenAI Chat Completions,
> na zjednotené Responses API. Tieto pokyny dodržiavajte presne.
> Nevymýšľajte mapovania parametrov ani tvary API.

---

## Spúšťače

Aktivujte túto zručnosť, keď používateľ chce:
- Migrovať aplikáciu Python z Chat Completions na Responses API
- Aktualizovať používanie OpenAI SDK v Pythone na najnovší tvar API pre Azure OpenAI
- Pripraviť kód Pythonu pre modely GPT-5 alebo novšie, ktoré v Azure vyžadujú Responses
- Prejsť z `AzureOpenAI`/`AsyncAzureOpenAI` na štandardného klienta `OpenAI`/`AsyncOpenAI` s koncovým bodom v1
- Opraviť upozornenia na zastaranie súvisiace s `AzureOpenAI` konštruktormi alebo `api_version`

---

## ⚠️ Kompatibilita modelov — NAJPRV OVERTE

> **Pred migráciou overte, či vaše nasadenie Azure OpenAI podporuje Responses API.**

### 1. Otestujte nasadenie (najrýchlejšie)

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

> **Poznámka**: `max_output_tokens` má v Azure OpenAI **minimum 16** Hodnoty nižšie ako 16 vracajú chybu 400. Na dymové testy použite aspoň 50.

Ak sa vráti chyba 404, model nasadenia zatiaľ nepodporuje Responses — pozrite si nižšie uvedený odkaz alebo ho znova nasaďte s podporovaným modelom.

### 2. Skontrolujte dostupné modely vo svojom regióne (odporúčané)

Spustite vstavaný nástroj na kontrolu kompatibility modelov a zistite, ktoré modely s podporou Responses API sú dostupné vo vašom konkrétnom regióne:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Tento nástroj naživo zisťuje údaje z Azure ARM a zobrazuje maticu kompatibility — ktoré modely podporujú Responses, štruktúrovaný výstup, nástroje a podobne. Použite `--filter gpt-5.1,gpt-5.2` na zúženie výsledkov alebo `--json` na skriptovanie.

### 3. Úplný prehľad podpory modelov

- **Živý dotaz**: `python migrate.py models` (pozri vyššie — špecifické pre región, vždy aktuálne)
- **Prehľad dostupnosti**: [Súhrnná tabuľka modelov a dostupnosť v regiónoch](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Sprievodca rýchlym spustením a pokyny**: **https://aka.ms/openai/start**

### ⚠️ Obmedzenia starších modelov

> **UPOZORNENIE**: Staršie modely (tie, ktoré predchádzajú verzii `gpt-4.1`) nemusia plne podporovať všetky funkcie Responses API.
>
> Známe obmedzenia starších modelov:
> - **`reasoning` parameter**: Nie je podporovaný v mnohých modeloch bez uvažovania. Migrujte ho iba `reasoning` ak už bol prítomný v pôvodnom kóde.
> - **`seed` parameter**: V Responses API sa vôbec nepodporuje — odstráňte ho zo všetkých požiadaviek.
> - **Štruktúrovaný výstup cez `text.format`**: Staršie modely nemusia spoľahlivo dodržiavať `strict: true` schémy JSON.
> - **Orchestrácia nástrojov**: Modely GPT-5+ orchestrujú volania nástrojov v rámci interného uvažovania. Staršie modely v Responses stále fungujú, ale nemajú túto hlbokú integráciu.
> - **Obmedzenia teploty**: Pri migrácii na `gpt-5`treba parameter temperature vynechať alebo nastaviť na `1`. Staršie modely takéto obmedzenie nemajú.

### Modely radu O na uvažovanie (o1, o3-mini, o3, o4-mini)

Modely radu O majú jedinečné obmedzenia parametrov. Pri migrácii aplikácií, ktoré používajú modely radu O:

- **`temperature`**: Musí byť `1` (alebo sa musí vynechať). Modely radu O neprijímajú iné hodnoty.
- **`max_completion_tokens` → `max_output_tokens`**: Aplikácie používajúce špecifický Azure parameter `max_completion_tokens` musia prejsť na `max_output_tokens`. Nastavte vysoké hodnoty (4096+) pretože tokeny uvažovania sa započítavajú do limitu.
- **`reasoning_effort`**: Ak aplikácia používa `reasoning_effort` (nízku/strednú/vysokú), ponechajte ju — Responses API podporuje tento parameter pre modely radu O.
- **Správanie streamovania**: Modely radu O môžu ukladať výstup do vyrovnávacej pamäte, kým sa nedokončí uvažovanie, a až potom emitovať udalosti textového delta. Streamovanie stále funguje, ale prvý `response.output_text.delta` môže prísť s väčším oneskorením než pri modeloch GPT.
- **`top_p`**: V modeloch radu O sa nepodporuje — odstráňte ho, ak je prítomný.
- **Používanie nástrojov**: Modely radu O podporujú nástroje cez Responses API rovnako ako modely GPT, ale kvalita orchestrácie volaní nástrojov sa líši podľa modelu.

**Postup — proaktívne upozornenie na model**: Počas fázy skenovania zistite, ktorý model aplikácia používa (názvy nasadení, premenné prostredia, konfigurácia). Ak je model starší než `gpt-4.1` (nie je gpt-4.1+), proaktívne informujte používateľa:
- Migrácia bude fungovať pre základný text, chat, streamovanie a nástroje v súčasnom modeli.
- Novšie modely (`gpt-5.1`, `gpt-5.2`) ponúkajú lepšiu orchestráciu nástrojov, vynucovanie štruktúrovaného výstupu, uvažovanie a dostupnosť naprieč regiónmi.
- Keď budú pripravení, mali by zvážiť aktualizáciu nasadenia — migráciu to neblokuje.

Neblokujte migráciu ani ju neodmietajte na základe verzie modelu. Upozornenie má iba informatívny charakter.

### GitHub Models NEPODPORUJE Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) nepodporuje Responses API.**

Ak kódová základňa obsahuje cestu pre GitHub Models (vyhľadajte `base_url` odkazujúce na `models.github.ai` alebo `models.inference.ai.azure.com`), **úplne ju odstráňte** počas migrácie. Responses API vyžaduje Azure OpenAI, OpenAI alebo kompatibilný lokálny koncový bod (napríklad Ollama s podporou Responses).

Postup počas skenovania:
- Označte všetky cesty pre GitHub Models na odstránenie.

---

## Migrácia frameworkov

Mnohé aplikácie používajú nadstavbové frameworky nad OpenAI. Pri ich migrácii sa mení vlastné API frameworku — nielen základné volania OpenAI.

### Microsoft Agent Framework (MAF)

**Najprv skontrolujte verziu MAF** — migrácia závisí od toho, či používate MAF 1.0.0+ alebo predbežnú verziu pred 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **už používa Responses API** — migrácia nie je potrebná. Ak kódová základňa používa zastaraný `OpenAIChatCompletionClient` (ktorý používa `chat.completions.create`), nahraďte ho týmto: `OpenAIChatClient`.

| Predtým | Potom |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Verziu skontrolujete takto: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF pred verziou 1.0.0 (beta/vydania rc)

V MAF pred verziou 1.0.0 sa `OpenAIChatClient` používal Chat Completions. Aktualizujte na `agent-framework-openai>=1.0.0` kde `OpenAIChatClient` štandardne používa Responses API.

Ďalšie zmeny nie sú potrebné — `Agent` a API nástrojov zostávajú rovnaké.

### LangChain (`langchain-openai`)

Pridajte `use_responses_api=True` do `ChatOpenAI()`. Aktualizujte aj prístup k odpovedi z `.content` na `.text`.

| Predtým | Potom |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Úplné príklady kódu pred zmenou/a po nej nájdete v súbore [cheat-sheet.md](./references/cheat-sheet.md).

---

## Pokyny na migráciu frontendu

> **Responses API sa týka serverovej strany.** Migrujte svoj backend v Pythone; kontrakt HTTP frontendu by mal zostať nezmenený, pokiaľ váš backend nie je iba tenkou vrstvou preposielania — v takom prípade zvážte použitie tvaru požiadavky Responses, aby ste odstránili vrstvu prekladu. Ak frontend volá OpenAI priamo pomocou kľúča na strane klienta, najprv presuňte tieto volania do backendu.

### `@microsoft/ai-chat-protocol` zastaranie

Balík `@microsoft/ai-chat-protocol` npm je zastaraný a mal by sa nahradiť balíkom [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Ak naň narazíte vo frontende:

1. Nahraďte značku skriptu CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Odstráňte vytváranie inštancie `AIChatProtocolClient` klienta (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Nahraďte `client.getStreamedCompletion(messages)` priamym `fetch()` volaním streamovacieho koncového bodu backendu.
4. Nahraďte `for await (const response of result)` za `for await (const chunk of readNDJSONStream(response.body))`.
5. Aktualizujte prístup k vlastnosti z `response.delta.content` / `response.error` na `chunk.delta.content` / `chunk.error`.

---

## Ciele

- Zistite všetky miesta volania v Pythone, ktoré používajú Chat Completions alebo zastarané Completions v Azure OpenAI.
- Navrhnite plán migrácie a postupnosť krokov pre kódovú základňu Pythonu.
- Vykonajte bezpečné a minimálne úpravy na prechod na Responses API.
- Aktualizujte volajúcich, aby používali schému výstupu Responses; nevytvárajte obalové vrstvy na spätnú kompatibilitu.
- Spustite testy/a kontroly lint; opravte drobné problémy spôsobené migráciou.
- Pripravte malé, ľahko kontrolovateľné súbory zmien a záverečné zhrnutie s rozdielmi (nepotvrdzujte zmeny).

---

## Bezpečnostné pravidlá

- Upravujte iba súbory v pracovnom priestore git. Nikdy nezapisujte mimo neho.
- Neponechávajte obchádzky na zachovanie spätnej kompatibility; migrujte kód na nový tvar API.
- Neponechávajte neaktívne/komentáre o prechode ani záložné súbory.
- Ak sa predtým používalo streamovanie, zachovajte jeho správanie; inak použite nestreamovanú komunikáciu.
- Ak je zapnutý režim schvaľovania, pred spustením príkazov alebo sieťových volaní požiadajte o schválenie.
- Nespúšťajte `git add`/`git commit`/`git push`; upravujte iba pracovný strom.

---

## Krok 0: Migrácia klienta Azure OpenAI (Predpoklad)

Ak kódová základňa používa `AzureOpenAI` alebo `AsyncAzureOpenAI` konštruktory, najprv prejdite na štandardné `OpenAI` / `AsyncOpenAI` konštruktory. Špecifické konštruktory Azure sú zastarané v `openai>=1.108.1`.

### Prečo cesta API v1?

Nový koncový bod `/openai/v1` používa štandardného klienta `OpenAI()` namiesto `AzureOpenAI()`, nevyžaduje parameter `api_version` a funguje rovnako v OpenAI aj Azure OpenAI. Rovnaký klientsky kód je pripravený aj na budúcnosť — netreba spravovať verzie.

### Kľúčové zmeny

| Predtým | Potom |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Úplne odstrániť |

### Kontrolný zoznam čistenia

- Odstráňte `api_version` argument z vytvárania klienta.
- Odstráňte premenné prostredia `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` z `.env`, nastavení aplikácie a infraštruktúrnych súborov Bicep./súbory infraštruktúry.
- Premenujte `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` v `.env`, nastaveniach aplikácie, infraštruktúre Bicep/a testovacích fixtúrach (štandardnou konvenciou Azure Identity SDK).
- Skontrolujte, či `openai>=1.108.1` v `requirements.txt` alebo `pyproject.toml`.

### Migrácia premenných prostredia

| Stará premenná prostredia | Akcia | Poznámky |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Odstrániť** | Nie je `api_version` potrebné pri koncovom bode v1 |
| `AZURE_OPENAI_API_VERSION` | **Odstrániť** | Rovnako ako vyššie |
| `AZURE_OPENAI_CLIENT_ID` | **Premenovať** → `AZURE_CLIENT_ID` | Štandardná konvencia Azure Identity SDK pre `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Ponechať** | Stále potrebné na vytvorenie `base_url` klienta |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Ponechať** | Používa sa ako parameter `model` v `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Ponechať** | Používa sa ako parameter `api_key` na autentifikáciu pomocou kľúča |

Príklady nastavenia klienta (sync, async, EntraID, kľúč API, viac nájomníkov), pozrite si [cheat-sheet.md](./references/cheat-sheet.md).

---

## Krok 1: Zistenie miest volania zastaraného API

Spustite skript [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) na vyhľadanie všetkých miest volania, ktoré treba migrovať:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Alebo vyhľadajte tieto výrazy manuálne — každý výskyt je cieľom migrácie:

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

### Heuristiky (zistenie a prepísanie)

- **Klient Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Konštruktory klienta Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Nástroje**: preveďte definície nástrojov volania funkcií z vnoreného formátu (`{"type": "function", "function": {"name": ...}}`) na plochý formát Responses (`{"type": "function", "name": ...}`); použite `tool_choice`; výsledky nástrojov vracajte ako položky `{"type": "function_call_output", "call_id": ..., "output": ...}` položky (nie `{"role": "tool", ...}`).
- **Obojsmerné volania nástrojov**: keď model vráti volania funkcií, pripojte `response.output` položky ku konverzácii (nie manuálny `{"role": "assistant", "tool_calls": [...]}` slovník), potom pripojte `function_call_output` položky pre každý výsledok.
- **Príklady volaní nástrojov few-shot**: ak konverzácia obsahuje natvrdo zakódované príklady volaní nástrojov, preveďte ich na `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` položky `fc_`.
- **`pydantic_function_tool()`**: tento pomocník stále generuje starý vnorený formát a nie je **kompatibilný** s `responses.create()`. Nahraďte ho manuálnymi definíciami nástrojov alebo obalovou funkciou na sploštenie.
- **Viacťahové konverzácie**: uchovávajte históriu konverzácie v aplikácii; predchádzajúce ťahy odovzdávajte cez `input` položky.
- **Formátovanie**: nahraďte najvyššiu úroveň Chat `response_format` za `text.format` v Responses. Kanonický tvar: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Položky obsahu**: nahraďte Chat `content[].type: "text"` za Responses `content[].type: "input_text"` pre ťahy používateľa/a systému.
- **Položky obrazového obsahu**: nahraďte Chat `content[].type: "image_url"` za Responses `content[].type: "input_image"`. Pole `image_url` sa mení z vnoreného objektu `{"url": "..."}` na plochý reťazec. V ťaháku nájdete príklady pred/a po zmene.
- **Úsilie pri uvažovaní**: **migrujte iba `reasoning` ak sa už nachádza v pôvodnom kóde**.
- **Spracovanie chýb filtra obsahu**: zmenila sa štruktúra tela chyby. Chat Completions používalo `error.body["innererror"]["content_filter_result"]` (jednotné číslo); Responses API používa `error.body["content_filters"][0]["content_filter_results"]` (množné číslo, vnútri poľa). Kód, ktorý pristupuje k `innererror` vyvolá chybu `KeyError`. Upravte ho tak, aby používal novú cestu.
- **Priame volania HTTP**: ak aplikácia priamo volá REST API Azure OpenAI (cez `requests`, `httpx`a podobne,) pomocou `/openai/deployments/{name}/chat/completions?api-version=...`, upravte ho na `/openai/v1/responses`. Telo požiadavky sa zmení: `messages` → `input`, pridajte `max_output_tokens` a `store: false`, odstráňte `api-version` parameter dotazu. Zmení sa aj telo odpovede: `choices[0].message.content` → `output[0].content[0].text` (poznámka: `output_text` je pomocná vlastnosť SDK, ktorá sa nenachádza v surovom JSON-e REST).

---

## Krok 2: Použite migráciu

### Poznámky k migrácii (Chat Completions → Responses)

- **Prečo migrovať**: Responses je zjednotené API pre text, nástroje a streamovanie; Chat Completions je zastarané. Pri GPT-5 je Responses nevyhnutné na dosiahnutie najlepšieho výkonu.
- **HTTP**: Koncový bod Azure sa mení z `/openai/deployments/{name}/chat/completions` na `/openai/v1/responses`.
- **Polia**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` zostáva nezmenené.
- **Formátovanie**: `response_format` → `text.format` so správnym objektom.
- **Položky obsahu**: Nahraďte Chat `content[].type: "text"` za Responses `content[].type: "input_text"` pre ťahy systému/a používateľa.
- **Položky obrazového obsahu**: Nahraďte Chat `content[].type: "image_url"` za Responses `content[].type: "input_image"`. Sploštite pole `image_url` z `{"image_url": {"url": "..."}}` na `{"image_url": "..."}` (obyčajný reťazec — buď URL HTTPS, alebo `data:image/...;base64,...` URI údajov).

### Referenčná tabuľka mapovania parametrov

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (pole položiek) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objekt) |
| `temperature` | `temperature` (nezmenené) |
| `stop` | `stop` (nezmenené) |
| `frequency_penalty` | `frequency_penalty` (nezmenené) |
| `presence_penalty` | `presence_penalty` (nezmenené) |
| `tools` / volanie funkcií | `tools` (nezmenené) |
| `seed` | **Odstrániť** (nepodporované) |
| `store` | `store` (nastavené na `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (plochý reťazec) |

Úplné príklady kódu pred/a po zmene nájdete v súbore [cheat-sheet.md](./references/cheat-sheet.md).

Informácie o migrácii testovacej infraštruktúry (mockov, snímok a kontrolných výrazov)nájdete v súbore [test-migration.md](./references/test-migration.md).

Informácie o riešení problémov, chybách a úskaliach nájdete v súbore [troubleshooting.md](./references/troubleshooting.md).

---

## Uchovávanie údajov a stav

- Nastavte `store: false` vo všetkých požiadavkách Responses.
- Nespoliehajte sa na predchádzajúce ID správ ani kontext uložený na serveri; stav spravujte na strane klienta a minimalizujte metadáta.

---

## Kritériá prijatia

### Kontrolné podmienky na úrovni kódu (všetky musia byť splnené)

- [ ] Žiadny výskyt `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` v migrovaných súboroch.
- [ ] Žiadny výskyt `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — všetky konštruktory používajú `OpenAI`/`AsyncOpenAI` s koncovým bodom v1.
- [ ] Žiadny výskyt `rg "models\.github\.ai|models\.inference\.ai\.azure"` — cesty kódu GitHub Models boli odstránené.
- [ ] Žiadny výskyt `rg "OpenAIChatCompletionClient"` — kód MAF 1.0.0+ používa `OpenAIChatClient` (ktoré používa Responses API). Pri verzii pred 1.0.0 aktualizujte na `agent-framework-openai>=1.0.0`.
- [ ] Všetky volania `ChatOpenAI(...)` obsahujú `use_responses_api=True`.
- [ ] Žiadny výskyt `rg "choices\[0\]"` — pri každej odpovedi sa používa `resp.output_text` alebo schéma výstupu Responses.
- [ ] Žiadne `response_format` na najvyššej úrovni; všetok štruktúrovaný výstup používa `text={"format": {...}}`.
- [ ] `openai>=1.108.1` a `azure-identity` v `requirements.txt` alebo `pyproject.toml`; závislosti boli preinštalované.
- [ ] `store=False` nastavené pri každom `responses.create` volaní.
- [ ] Žiadne `api_version` pri vytváraní klienta; odstránené zo súborov env a infraštruktúry. `AZURE_OPENAI_API_VERSION` odstránené zo súborov env a infraštruktúry.

### Kontrolné podmienky testovacej infraštruktúry (všetky musia byť splnené)

- [ ] Žiadny výskyt `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Žiadny výskyt `rg "_azure_ad_token_provider" tests/` — kontrolné výrazy boli aktualizované tak, aby overovali `isinstance(client, AsyncOpenAI)` alebo `base_url`.
- [ ] Žiadny výskyt `rg "prompt_filter_results|content_filter_results" tests/` — mocky filtrov špecifické pre Azure boli odstránené.
- [ ] Mocky používajú `kwargs.get("input")` nie `kwargs.get("messages")`.
- [ ] Snímky / zlaté súbory boli aktualizované na formát streamovania Responses (žiadne `choices[0]`, `function_call`, `logprobs`a podobne.).
- [ ] `pytest` úspešne prejde bez zlyhaní po aktualizácii všetkých testov.

### Kontrolné podmienky správania (overte manuálne alebo pomocou testovacieho nástroja)

- [ ] **Základné dokončenie**: nestreamované `responses.create` vráti neprázdny výsledok `output_text`.
- [ ] **Rovnocennosť streamovania**: ak pôvodný kód používal streamovanie, migrovaný kód streamuje a poskytuje `response.output_text.delta` udalosti s neprázdnymi rozdielovými časťami.
- [ ] **Štruktúrovaný výstup**: ak sa používa `text.format` s `json_schema`, `json.loads(resp.output_text)` úspešne prebehne a zodpovedá schéme.
- [ ] **Cyklus volania nástrojov**: ak sa používajú nástroje, model vyvolá ich volania, aplikácia ich vykoná a následná požiadavka vráti konečný výsledok `output_text` (bez nekonečnej slučky).
- [ ] **Rovnocennosť asynchrónneho spracovania**: ak sa používalo `AsyncAzureOpenAI` , ekvivalent funguje s `AsyncOpenAI` funguje ekvivalentne s `await`.
- [ ] **Miera chýb**: žiadne nové chyby 400 ani/401/404 v porovnaní so základnou mierou pred migráciou.

### Výstupy

- Súhrn obsahuje upravené súbory, počty starých miest volaní pred/a po migrácii a ďalšie kroky.
- Zmeny sa týkajú iba úprav v pracovnom strome (bez commitov).

---

## Požiadavky na verziu SDK

| Balík | Minimálna verzia |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Najnovšia verzia (na overovanie EntraID) |

---

## Referencie

- [Ťahák — všetky úryvky kódu](./references/cheat-sheet.md)
- [Migrácia testov — mocky, snímky, kontrolné výrazy](./references/test-migration.md)
- [Riešenie problémov — chyby, tabuľka rizík, úskalia](./references/troubleshooting.md)
- [detect_legacy.py — automatický skener](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Dokumentácia Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Životný cyklus verzií rozhrania Azure OpenAI API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referenčná dokumentácia OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->