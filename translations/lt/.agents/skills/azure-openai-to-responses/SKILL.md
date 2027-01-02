---
name: azure-openai-to-responses
license: MIT
---
# „Python“ programų perkėlimas iš „Azure OpenAI Chat Completions“ į „Responses API“

> **OFICIALIOS INSTRUKCIJOS — TIKSLIAI JŲ LAIKYKITĖS**
>
> Šis įgūdis skirtas „Python“ kodų bazėms, kuriose naudojamas „Azure OpenAI Chat Completions“, perkelti
> į vieningą „Responses API“. Tiksliai laikykitės šių instrukcijų.
> Neimprovizuokite parametrų atitikmenų ir neišgalvokite API struktūrų.

---

## Aktyvinimo sąlygos

Aktyvinkite šį įgūdį, kai naudotojas nori:
- Perkelti „Python“ programą iš „Azure OpenAI Chat Completions“ į „Responses API“
- Atnaujinti „Python“ „OpenAI“ SDK naudojimą, kad su „Azure OpenAI“ būtų naudojama naujausia API struktūra
- Parengti „Python“ kodą GPT-5 ar naujesniems modeliams, kuriems „Azure“ būtina „Responses“ API
- Pereiti nuo `AzureOpenAI`/`AsyncAzureOpenAI` prie standartinio `OpenAI`/`AsyncOpenAI` kliento su v1 galiniu punktu
- Ištaisyti pasenimo įspėjimus, susijusius su `AzureOpenAI` konstruktoriais arba `api_version`

---

## ⚠️ Modelių suderinamumas — PIRMIAUSIA PATIKRINKITE

> **Prieš perkeldami patikrinkite, ar jūsų „Azure OpenAI“ diegimas palaiko „Responses API“.**

### 1. Išbandykite diegimą (greičiausias būdas)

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

> **Pastaba**: `max_output_tokens` turi mažiausią **16 reikšmę** naudojant „Azure OpenAI“. Mažesnės nei 16 reikšmės pateikia 400 klaidą. Greitiesiems bandymams naudokite 50 ar didesnę reikšmę.

Jei pateikiama 404 klaida, diegimo modelis dar nepalaiko „Responses“ — žr. toliau pateiktą nuorodą arba įdiekite palaikomą modelį.

### 2. Patikrinkite regione pasiekiamus modelius (rekomenduojama)

Paleiskite integruotą modelių suderinamumo įrankį ir sužinokite, kas pasiekiama jūsų konkrečiame regione su „Responses API“ palaikymu:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Šis įrankis tiesiogiai užklausia „Azure ARM“ ir pateikia suderinamumo matricą — kurie modeliai palaiko „Responses“, struktūrinę išvestį, įrankius ir kt. Naudokite `--filter gpt-5.1,gpt-5.2` rezultatams susiaurinti arba `--json` scenarijams kurti.

### 3. Išsami modelių palaikymo nuoroda

- **Tiesioginė užklausa**: `python migrate.py models` (žr. aukščiau — konkreti regiono informacija, visada atnaujinta)
- **Peržiūrėti pasiekiamumą**: [Modelių suvestinė lentelė ir pasiekiamumas regionuose](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Darbo pradžios vadovas ir rekomendacijos**: **https://aka.ms/openai/start**

### ⚠️ Senesnių modelių apribojimai

> **ĮSPĖJIMAS**: Senesni modeliai (senesni nei `gpt-4.1`) gali nepalaikyti visų „Responses API“ funkcijų.
>
> Žinomi senesnių modelių apribojimai:
> - **`reasoning` parametras**: Daugelis samprotavimo nenaudojančių modelių jo nepalaiko. Perkelkite tik `reasoning` jei jis jau buvo pradiniame kode.
> - **`seed` parametras**: „Responses API“ jo visiškai nepalaiko — pašalinkite iš visų užklausų.
> - **Struktūrinė išvestis naudojant `text.format`**: Senesni modeliai gali nepatikimai taikyti `strict: true` JSON schemas.
> - **Įrankių orkestravimas**: GPT-5+ orkestruoja įrankių iškvietimus kaip vidinio samprotavimo dalį. Senesni modeliai su „Responses“ taip pat veikia, tačiau neturi šios gilios integracijos.
> - **Temperatūros apribojimai**: Pereinant prie `gpt-5`temperatūros parametrą reikia praleisti arba nustatyti į `1`. Senesniems modeliams tokio apribojimo nėra.

### O serijos samprotavimo modeliai (o1, o3-mini, o3, o4-mini)

O serijos modeliams taikomi unikalūs parametrų apribojimai. Perkeldami programas, skirtas O serijos modeliams:

- **`temperature`**: Turi būti `1` (arba praleistas). O serijos modeliai kitų reikšmių nepriima.
- **`max_completion_tokens` → `max_output_tokens`**: Programos, naudojančios „Azure“ specifinį `max_completion_tokens` turi pereiti prie `max_output_tokens`. Nustatykite dideles reikšmes (4096+) , nes samprotavimo žetonai įskaičiuojami į limitą.
- **`reasoning_effort`**: Jei programa naudoja `reasoning_effort` (low/medium/high), palikite šį parametrą — „Responses API“ jį palaiko O serijos modeliuose.
- **Srautinio perdavimo veikimas**: O serijos modeliai gali buferizuoti išvestį, kol baigsis samprotavimas, ir tik tada siųsti teksto delta įvykius. Srautinis perdavimas veikia, tačiau pirmasis `response.output_text.delta` gali būti pateiktas vėliau nei naudojant GPT modelius.
- **`top_p`**: O serijos modeliuose nepalaikomas — jei yra, pašalinkite.
- **Įrankių naudojimas**: O serijos modeliai įrankius per „Responses API“ palaiko taip pat kaip GPT modeliai, tačiau įrankių iškvietimų orkestravimo kokybė skiriasi pagal modelį.

**Veiksmas — iš anksto informuokite apie modelį**: Nuskaitymo etape patikrinkite, kurį modelį naudoja programa (diegimų pavadinimai, aplinkos kintamieji, konfigūracija). Jei modelis senesnis nei `gpt-4.1` (ne gpt-4.1+), iš anksto informuokite naudotoją:
- Perkėlimas veiks su dabartiniu modeliu, kai naudojamas pagrindinis tekstas, pokalbiai, srautinis perdavimas ir įrankiai.
- Naujesni modeliai (`gpt-5.1`, `gpt-5.2`) geriau orkestruoja įrankius, užtikrina struktūrinę išvestį, samprotauja ir yra pasiekiami daugiau regionų.
- Kai bus pasiruošę, jie turėtų apsvarstyti galimybę atnaujinti diegimą — tai netrukdo atlikti perkėlimo.

Neužblokuokite ir neatsisakykite atlikti perkėlimo dėl modelio versijos. Ši informacija yra tik informacinė.

### „GitHub Models“ NEPALAIKO „Responses API“

> **„GitHub Models“ (`models.github.ai`, `models.inference.ai.azure.com`) nepalaiko „Responses API“.**

Jei kodų bazėje yra „GitHub Models“ kodo kelias (ieškokite `base_url` nurodančio į `models.github.ai` arba `models.inference.ai.azure.com`), **visiškai pašalinkite jį** perkėlimo metu. „Responses API“ reikia „Azure OpenAI“, „OpenAI“ arba suderinamo vietinio galinio punkto (pvz., „Ollama“ su „Responses“ palaikymu).

Veiksmas nuskaitymo metu:
- Pažymėkite visus „GitHub Models“ kodo kelius, kuriuos reikia pašalinti.

---

## Sistemų perkėlimas

Daugelyje programų „OpenAI“ naudojamas per aukštesnio lygio sistemas. Jas perkeliant keičiasi pačios sistemos API, o ne vien pagrindiniai „OpenAI“ iškvietimai.

### „Microsoft Agent Framework“ (MAF)

**Pirmiausia patikrinkite MAF versiją** — perkėlimo veiksmai priklauso nuo to, ar naudojate MAF 1.0.0+ versiją, ar beta versiją, senesnę nei 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **jau naudoja „Responses API“** — perkelti nereikia. Jei kodų bazėje naudojama senoji `OpenAIChatCompletionClient` (kuri naudoja `chat.completions.create`), pakeiskite ją į `OpenAIChatClient`.

| Prieš | Po |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Kaip patikrinti versiją: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF versija iki 1.0.0 (beta/rc leidimai)

MAF versijose iki 1.0.0 `OpenAIChatClient` naudojo „Chat Completions“. Atnaujinkite į `agent-framework-openai>=1.0.0` kur `OpenAIChatClient` „Responses API“ naudojama pagal numatytuosius nustatymus.

Daugiau pakeitimų nereikia — `Agent` ir įrankių API išlieka tokios pačios.

### „LangChain“ (`langchain-openai`)

Pridėkite `use_responses_api=True` prie `ChatOpenAI()`. Taip pat atnaujinkite atsakymo duomenų gavimą iš `.content` į `.text`.

| Prieš | Po |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Visus kodo pavyzdžius prieš/ir po pakeitimų rasite faile [cheat-sheet.md](./references/cheat-sheet.md).

---

## Sąsajos perkėlimo gairės

> **„Responses API“ naudojama serverio pusėje.** Perkelkite „Python“ vidinę sistemą; sąsajos HTTP sutartis turėtų likti nepakitusi, nebent jūsų vidinė sistema tik perduoda užklausas — tokiu atveju apsvarstykite galimybę taikyti „Responses“ užklausos struktūrą, kad nereikėtų vertimo sluoksnio. Jei sąsaja tiesiogiai kreipiasi į „OpenAI“ naudodama kliento raktą, pirmiausia perkelkite šiuos iškvietimus į vidinę sistemą.

### `@microsoft/ai-chat-protocol` pasenimo

Paketas `@microsoft/ai-chat-protocol` npm yra pasenęs ir turėtų būti pakeistas į [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Jei jį aptiksite sąsajoje:

1. Pakeiskite CDN scenarijaus žymą:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Pašalinkite `AIChatProtocolClient` sukūrimą (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Pakeiskite `client.getStreamedCompletion(messages)` tiesioginiu `fetch()` iškvietimu į vidinės sistemos srautinio perdavimo galinį punktą.
4. Pakeiskite `for await (const response of result)` į `for await (const chunk of readNDJSONStream(response.body))`.
5. Atnaujinkite ypatybių prieigą iš `response.delta.content` / `response.error` į `chunk.delta.content` / `chunk.error`.

---

## Tikslai

- Suskaičiuokite visas „Python“ kodo vietas, kuriose su „Azure OpenAI“ naudojamas „Chat Completions“ arba senasis „Completions“.
- Pasiūlykite „Python“ kodų bazės perkėlimo planą ir veiksmų eiliškumą.
- Atlikite saugius, minimalius pakeitimus, kad būtų pereita prie „Responses API“.
- Atnaujinkite iškvietėjus, kad jie naudotų „Responses“ išvesties schemą; nesukurkite atgalinio suderinamumo apvalkalų.
- Paleiskite testus/ir linterius; ištaisykite perkėlimo sukeltus paprastus gedimus.
- Parenkite nedidelius, lengvai peržiūrimus pakeitimų rinkinius ir pateikite galutinę suvestinę su skirtumais (neatlikite commit).

---

## Apribojimai

- Keiskite tik failus, esančius „git“ darbo srityje. Niekada nerašykite už jos ribų.
- Nepalikite atgalinio suderinamumo tarpinių sluoksnių; perkelkite kodą į naują API struktūrą.
- Nepalikite pasenusių/pereinamojo laikotarpio komentarų ar atsarginių failų.
- Jei anksčiau buvo naudojamas srautinis perdavimas, išsaugokite jo semantiką; kitu atveju naudokite nesrautinį perdavimą.
- Jei veikia patvirtinimo režimas, prieš vykdydami komandas ar tinklo užklausas paprašykite leidimo.
- Nevykdykite `git add`/`git commit`/`git push`; atlikite tik darbo medžio pakeitimus.

---

## 0 žingsnis: „Azure OpenAI“ kliento perkėlimas (Būtina sąlyga)

Jei kodų bazėje naudojami `AzureOpenAI` arba `AsyncAzureOpenAI` konstruktoriai, pirmiausia pereikite prie standartinių `OpenAI` / `AsyncOpenAI` konstruktorių. „Azure“ specifiniai konstruktoriai nebenaudojami nuo `openai>=1.108.1`.

### Kodėl naudojamas v1 API kelias?

Naujasis `/openai/v1` galinis punktas naudoja standartinį `OpenAI()` klientą, o ne `AzureOpenAI()`, jam nereikia `api_version` parametro ir jis vienodai veikia su „OpenAI“ bei „Azure OpenAI“. Tas pats kliento kodas yra tinkamas naudoti ir ateityje — versijų valdyti nereikia.

### Pagrindiniai pakeitimai

| Prieš | Po |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Visiškai pašalinti |

### Valymo kontrolinis sąrašas

- Pašalinkite `api_version` argumentą iš kliento kūrimo.
- Pašalinkite `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` aplinkos kintamuosius iš `.env`, programos parametrų ir „Bicep“/infrastruktūros failų.
- Pervadinkite `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` į `.env`, programos parametruose, „Bicep“/infrastruktūroje ir testų pavyzdžiuose (— tai standartinė „Azure Identity SDK“ konvencija).
- Įsitikinkite, kad `openai>=1.108.1` naudojamas `requirements.txt` arba `pyproject.toml`.

### Aplinkos kintamųjų perkėlimas

| Senas aplinkos kintamasis | Veiksmas | Pastabos |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Pašalinti** | Nr. `api_version` nereikia naudojant v1 galinį punktą |
| `AZURE_OPENAI_API_VERSION` | **Pašalinti** | Kaip nurodyta aukščiau |
| `AZURE_OPENAI_CLIENT_ID` | **Pervadinti** → `AZURE_CLIENT_ID` | — standartinė „Azure Identity SDK“ konvencija, skirta `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Palikti** | Vis dar reikalingas kuriant `base_url` konstrukciją |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Palikti** | Naudojamas kaip `model` parametras, perduodamas į `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Palikti** | Naudojamas kaip `api_key` raktas autentifikuojant |

Kliento konfigūravimo kodo pavyzdžių (sinchroninio ir asinchroninio veikimo, „EntraID“, API rakto, kelių nuomininkų)ieškokite faile [cheat-sheet.md](./references/cheat-sheet.md).

---

## 1 žingsnis: aptikite senąsias kodo vietas

Paleiskite scenarijų [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) ir raskite visas kodo vietas, kurias reikia perkelti:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Arba atlikite šias paieškas rankiniu būdu — kiekvienas atitikmuo yra perkėlimo tikslas:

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

### Gairės (aptikti ir perrašyti)

- **„Chat Completions“ klientas**: `client.chat.completions.create` → `client.responses.create(...)`.
- **„Azure“ kliento konstruktoriai**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Įrankiai**: konvertuokite funkcijų iškvietimo įrankių aprašus iš įdėtinio formato (`{"type": "function", "function": {"name": ...}}`) į plokščią „Responses“ formatą (`{"type": "function", "name": ...}`); naudokite `tool_choice`; grąžinkite įrankių rezultatus kaip `{"type": "function_call_output", "call_id": ..., "output": ...}` elementus (ne `{"role": "tool", ...}`).
- **Įrankių ciklai**: kai modelis grąžina funkcijų iškvietimus, pridėkite `response.output` elementus prie pokalbio (o ne rankinį `{"role": "assistant", "tool_calls": [...]}` dict), tada pridėkite `function_call_output` elementus kiekvienam rezultatui.
- **Few-shot įrankių pavyzdžiai**: jei pokalbyje yra iš anksto įrašytų įrankių iškvietimų pavyzdžių, konvertuokite juos į `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` elementus. ID turi prasidėti nuo `fc_`.
- **`pydantic_function_tool()`**: ši pagalbinė priemonė vis dar generuoja seną įdėtinį formatą ir yra **nesuderinama** su `responses.create()`. Pakeiskite ją rankiniu būdu aprašytomis įrankių apibrėžtimis arba išlyginimo apvalkalu.
- **Kelių ėjimų**: pokalbių istoriją programoje tvarkykite patys; ankstesnius ėjimus perduokite per `input` elementus.
- **Formatavimas**: pakeiskite Chat aukščiausio lygmens `response_format` į `text.format` Responses. Kanoninė forma: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Turinio elementai**: pakeiskite Chat `content[].type: "text"` į Responses `content[].type: "input_text"` naudotojo/sistemos ėjimams.
- **Vaizdo turinio elementai**: pakeiskite Chat `content[].type: "image_url"` į Responses `content[].type: "input_image"`. `image_url` laukas keičiamas iš įdėtinio objekto `{"url": "..."}` į paprastą eilutę. Pavyzdžių prieš/ir po pakeitimo rasite atmintinėje.
- **Samprotavimo pastangos**: **migruokite tik `reasoning` jei jos jau yra pradiniame kode**.
- **Turinio filtro klaidų apdorojimas**: pasikeitė klaidos turinio struktūra. Chat Completions naudojo `error.body["innererror"]["content_filter_result"]` (vienaskaitą); Responses API naudoja `error.body["content_filters"][0]["content_filter_results"]` (daugiskaitą, masyvo viduje). Kodas, kuris pasiekia `innererror` sukels `KeyError`. Perrašykite jį taip, kad būtų naudojamas naujas kelias.
- **Tiesioginiai HTTP iškvietimai**: jei programa tiesiogiai kviečia Azure OpenAI REST API (per `requests`, `httpx`ir kt.) naudodami `/openai/deployments/{name}/chat/completions?api-version=...`, perrašykite, kad būtų naudojama `/openai/v1/responses`. Užklausos turinys keičiasi: `messages` → `input`pridėkite `max_output_tokens` ir `store: false`, pašalinkite `api-version` užklausos parametrą. Atsakymo turinys keičiasi: `choices[0].message.content` → `output[0].content[0].text` (pastaba: `output_text` yra SDK patogumo savybė, kurios nėra neapdorotame REST JSON).

---

## 2 veiksmas: pritaikykite migraciją

### Migracijos pastabos (Chat Completions → Responses)

- **Kodėl verta migruoti**: Responses yra vieninga teksto, įrankių ir srautinių duomenų API; Chat Completions yra pasenusi. Naudojant GPT-5, siekiant geriausio našumo, būtina naudoti Responses.
- **HTTP**: Azure galinis punktas keičiamas iš `/openai/deployments/{name}/chat/completions` į `/openai/v1/responses`.
- **Laukai**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` lieka.
- **Formatavimas**: `response_format` → `text.format` su tinkamu objektu.
- **Turinio elementai**: Pakeiskite Chat `content[].type: "text"` į Responses `content[].type: "input_text"` sistemos/naudotojo ėjimams.
- **Vaizdo turinio elementai**: Pakeiskite Chat `content[].type: "image_url"` į Responses `content[].type: "input_image"`. Išlyginkite `image_url` lauką iš `{"image_url": {"url": "..."}}` į `{"image_url": "..."}` (paprastą eilutę — HTTPS URL arba `data:image/...;base64,...` duomenų URI).

### Parametrų atitikmenų nuoroda

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (elementų masyvas) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objektas) |
| `temperature` | `temperature` (nepakitęs) |
| `stop` | `stop` (nepakitęs) |
| `frequency_penalty` | `frequency_penalty` (nepakitęs) |
| `presence_penalty` | `presence_penalty` (nepakitęs) |
| `tools` / funkcijų iškvietimas | `tools` (nepakitęs) |
| `seed` | **Pašalinti** (nepalaikoma) |
| `store` | `store` (nustatyta į `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (plokščia eilutė) |

Visus kodo pavyzdžius prieš/ir po pakeitimo rasite [cheat-sheet.md](./references/cheat-sheet.md).

Testų infrastruktūros migraciją (imitacijas, momentines kopijas, patvirtinimus)rasite [test-migration.md](./references/test-migration.md).

Klaidų ir nesklandumų šalinimo informacijos ieškokite [troubleshooting.md](./references/troubleshooting.md).

---

## Duomenų saugojimas ir būsena

- Nustatykite `store: false` visoms Responses užklausoms.
- Nepasikliaukite ankstesnių pranešimų ID ar serveryje saugomu kontekstu; būseną tvarkykite kliento pusėje ir mažinkite metaduomenų kiekį.

---

## Priėmimo kriterijai

### Kodo lygmens patikros (visos turi būti sėkmingos)

- [ ] Nėra nė vieno atitikmens `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` migruotuose failuose.
- [ ] Nėra nė vieno atitikmens `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — visi konstruktoriai naudoja `OpenAI`/`AsyncOpenAI` su v1 galiniu punktu.
- [ ] Nėra nė vieno atitikmens `rg "models\.github\.ai|models\.inference\.ai\.azure"` — pašalinti GitHub Models kodo keliai.
- [ ] Nėra nė vieno atitikmens `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ kode naudojama `OpenAIChatClient` (kuri naudoja Responses API). Jei versija ankstesnė nei 1.0.0, atnaujinkite į `agent-framework-openai>=1.0.0`.
- [ ] Visuose `ChatOpenAI(...)` iškvietimuose yra `use_responses_api=True`.
- [ ] Nėra nė vieno atitikmens `rg "choices\[0\]"` — visur prieiga prie atsakymo vykdoma naudojant `resp.output_text` arba Responses išvesties schemą.
- [ ] Nėra `response_format` aukščiausiame lygmenyje; visai struktūrizuotai išvesčiai naudojama `text={"format": {...}}`.
- [ ] `openai>=1.108.1` ir `azure-identity` skiltyje `requirements.txt` arba `pyproject.toml`; priklausomybės įdiegtos iš naujo.
- [ ] `store=False` nustatyta kiekvienam `responses.create` iškvietimui.
- [ ] Nėra `api_version` kuriant klientą; `AZURE_OPENAI_API_VERSION` pašalinta iš aplinkos failų ir infrastruktūros.

### Testų infrastruktūros patikros (visos turi būti sėkmingos)

- [ ] Nėra nė vieno atitikmens `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Nėra nė vieno atitikmens `rg "_azure_ad_token_provider" tests/` — patvirtinimai atnaujinti ir tikrina `isinstance(client, AsyncOpenAI)` arba `base_url`.
- [ ] Nėra nė vieno atitikmens `rg "prompt_filter_results|content_filter_results" tests/` — pašalintos Azure specifinės filtro imitacijos.
- [ ] Imitacijų duomenų rinkiniuose naudojama `kwargs.get("input")` o ne `kwargs.get("messages")`.
- [ ] Momentinės kopijos / etaloniniai failai atnaujinti pagal Responses srautinio perdavimo formą (nėra `choices[0]`, `function_call`, `logprobs`ir kt.).
- [ ] `pytest` sėkmingai vykdomas, po visų testų atnaujinimų nėra nesėkmių.

### Elgsenos patikros (patikrinkite rankiniu būdu arba naudodami testavimo sistemą)

- [ ] **Paprastas užbaigimas**: nesrautinis `responses.create` grąžina netuščią `output_text`.
- [ ] **Srautinio perdavimo lygiavertiškumas**: jei pradiniame kode buvo naudojamas srautinis perdavimas, migruotas kodas perduoda srautą ir pateikia `response.output_text.delta` įvykius su netuščiomis delta reikšmėmis.
- [ ] **Struktūrizuota išvestis**: jei naudojama `text.format` su `json_schema`, `json.loads(resp.output_text)` veikia sėkmingai ir atitinka schemą.
- [ ] **Įrankių iškvietimų ciklas**: jei naudojami įrankiai, modelis iškviečia įrankius, programa juos vykdo, o tolesnė užklausa grąžina galutinį `output_text` (nėra begalinio ciklo).
- [ ] **Asinchroninio vykdymo lygiavertiškumas**: jei buvo naudojama `AsyncAzureOpenAI` , `AsyncOpenAI` veikia taip pat su `await`.
- [ ] **Klaidų dažnis**: nepadaugėjo 400/401/arba 404 klaidų, palyginti su būsena prieš migraciją.

### Rezultatai

- Santraukoje išvardyti redaguoti failai, prieš/ir po migracijos likusių senųjų iškvietimo vietų skaičiai bei tolesni veiksmai.
- Pakeitimai yra tik darbinio medžio redagavimai (be pakeitimų įrašymo į saugyklą).

---

## SDK versijų reikalavimai

| Paketas | Minimali versija |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Naujausia (skirta EntraID autentifikavimui) |

---

## Nuorodos

- [Atmintinė — visi kodo fragmentai](./references/cheat-sheet.md)
- [Testų migracija — imitacijos, momentinės kopijos, patvirtinimai](./references/test-migration.md)
- [Trikčių šalinimas — klaidos, rizikų lentelė, nesklandumai](./references/troubleshooting.md)
- [detect_legacy.py — automatinis skaitytuvas](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI pradinis rinkinys](https://aka.ms/openai/start)
- [Azure OpenAI Responses API dokumentacija](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API versijų gyvavimo ciklas](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API nuoroda](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->