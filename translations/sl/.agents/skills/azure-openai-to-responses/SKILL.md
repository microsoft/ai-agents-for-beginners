---
name: azure-openai-to-responses
license: MIT
---
# Selitev aplikacij Python z Azure OpenAI Chat Completions na Responses API

> **AVTORITATIVNA NAVODILA — NATANČNO JIH UPOŠTEVAJTE**
>
> Ta veščina seli kodne zbirke Python, ki uporabljajo Azure OpenAI Chat Completions,
> na poenoteni Responses API. Natančno upoštevajte ta navodila.
> Ne improvizirajte pri preslikavah parametrov in si ne izmišljajte oblik API-ja.

---

## Sprožilci

To veščino aktivirajte, kadar želi uporabnik:
- Seliti aplikacijo Python z Azure OpenAI Chat Completions na Responses API
- Nadgraditi uporabo OpenAI SDK v Pythonu na najnovejšo obliko API-ja za Azure OpenAI
- Pripraviti kodo Python za modele GPT-5 ali novejše, ki v Azure zahtevajo Responses
- Preklopiti z `AzureOpenAI`/`AsyncAzureOpenAI` na standardni `OpenAI`/`AsyncOpenAI` odjemalec s končno točko v1
- Odpraviti opozorila o zastarelosti, povezana z `AzureOpenAI` konstruktorji ali `api_version`

---

## ⚠️ Združljivost modelov — NAJPREJ PREVERITE

> **Pred selitvijo preverite, ali vaša uvedba Azure OpenAI podpira Responses API.**

### 1. Preizkusite uvedbo (najhitrejša možnost)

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

> **Opomba**: `max_output_tokens` ima najmanjšo vrednost **16** v Azure OpenAI. Vrednosti, manjše od 16, vrnejo napako 400. Za hitre preizkuse uporabite 50 ali več.

Če to vrne napako 404, model v uvedbi še ne podpira Responses — preverite spodnjo referenco ali znova uvedite podprti model.

### 2. Preverite modele, ki so na voljo v vaši regiji (priporočeno)

Zaženite vgrajeno orodje za združljivost modelov in preverite, kateri modeli v vaši regiji podpirajo Responses API:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Orodje sproti poizveduje Azure ARM in prikaže matriko združljivosti — kateri modeli podpirajo Responses, strukturirani izhod, orodja itd. Uporabite `--filter gpt-5.1,gpt-5.2` za zoženje rezultatov ali `--json` za skriptno uporabo.

### 3. Popolna referenca za podporo modelov

- **Poizvedba v živo**: `python migrate.py models` (glejte zgoraj — odvisno od regije in vedno posodobljeno)
- **Pregled razpoložljivosti**: [Zbirna tabela modelov in razpoložljivost po regijah](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Hitri začetek in navodila**: **https://aka.ms/openai/start**

### ⚠️ Omejitve starejših modelov

> **OPOZORILO**: Starejši modeli (tisti, ki so starejši od `gpt-4.1`) morda ne podpirajo v celoti vseh funkcij Responses API.
>
> Znane omejitve starejših modelov:
> - **`reasoning` parameter**: Pri številnih modelih brez zmožnosti sklepanja ni podprt. Selite ga samo, `reasoning` če je bil že prisoten v izvirni kodi.
> - **`seed` parameter**: V Responses API sploh ni podprt — odstranite ga iz vseh zahtev.
> - **Strukturirani izhod prek `text.format`**: Starejši modeli morda ne bodo zanesljivo upoštevali `strict: true` shem JSON.
> - **Orkestracija orodij**: GPT-5+ orkestrira klice orodij kot del notranjega sklepanja. Starejši modeli še vedno delujejo z Responses, vendar nimajo te poglobljene integracije.
> - **Omejitve temperature**: Pri selitvi na `gpt-5`mora biti parameter temperature izpuščen ali nastavljen na `1`. Za starejše modele ta omejitev ne velja.

### Modeli za sklepanje serije O (o1, o3-mini, o3, o4-mini)

Modeli serije O imajo posebne omejitve parametrov. Pri selitvi aplikacij, ki uporabljajo modele serije O:

- **`temperature`**: Mora biti `1` (ali izpuščen). Modeli serije O ne sprejemajo drugih vrednosti.
- **`max_completion_tokens` → `max_output_tokens`**: Aplikacije, ki uporabljajo Azure-specifični parameter `max_completion_tokens` morajo preklopiti na `max_output_tokens`. Nastavite visoke vrednosti, (4096+) ker se žetoni za sklepanje vštevajo v omejitev.
- **`reasoning_effort`**: Če aplikacija uporablja `reasoning_effort` (nizko/srednje/visoko), vrednost ohranite — Responses API podpira ta parameter za modele serije O.
- **Obnašanje pretakanja**: Modeli serije O lahko med sklepanjem zadržijo izhod in ga oddajo šele po njegovem zaključku. Pretakanje še vedno deluje, vendar lahko prvi dogodek `response.output_text.delta` prispe z večjo zakasnitvijo kot pri modelih GPT.
- **`top_p`**: Pri modelih serije O ni podprto — odstranite, če je prisotno.
- **Uporaba orodij**: Modeli serije O podpirajo orodja prek Responses API enako kot modeli GPT, vendar se kakovost orkestracije klicev orodij razlikuje glede na model.

**Ukrep — proaktivno obvestilo o modelu**: Med fazo pregleda preverite, kateri model uporablja aplikacija (imena uvedb, spremenljivke okolja, konfiguracija). Če je model starejši od `gpt-4.1` (ne gpt-4.1+), uporabnika proaktivno obvestite:
- Selitev bo na trenutnem modelu delovala za osnovno besedilo, klepet, pretakanje in orodja.
- Novejši modeli (`gpt-5.1`, `gpt-5.2`) omogočajo boljšo orkestracijo orodij, uveljavljanje strukturiranega izhoda, sklepanje in razpoložljivost v več regijah.
- Ko bodo pripravljeni, naj razmislijo o nadgradnji uvedbe — to ne ovira selitve.

Selitve ne blokirajte ali zavrnite zaradi različice modela. Obvestilo je zgolj informativno.

### GitHub Models NE podpira Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) ne podpira Responses API.**

Če ima kodna zbirka vejo za GitHub Models, (poiščite `base_url` ki kaže na `models.github.ai` ali `models.inference.ai.azure.com`), **jo med selitvijo v celoti odstranite** . Responses API zahteva Azure OpenAI, OpenAI ali združljivo lokalno končno točko, (npr. Ollama s podporo za Responses).

Ukrep med pregledom:
- Označite vse veje za GitHub Models, ki jih je treba odstraniti.

---

## Selitev ogrodij

Številne aplikacije uporabljajo ogrodja višje ravni, zgrajena nad OpenAI. Pri njihovi selitvi se spremeni tudi API ogrodja — ne le osnovni klici OpenAI.

### Microsoft Agent Framework (MAF)

**Najprej preverite različico MAF** — selitev je odvisna od tega, ali uporabljate MAF 1.0.0+ ali različico beta pred 1.0.0/ali rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **že uporablja Responses API** — selitev ni potrebna. Če kodna zbirka uporablja zastareli `OpenAIChatCompletionClient` (ki uporablja `chat.completions.create`), ga zamenjajte z `OpenAIChatClient`.

| Pred | Po |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Preverjanje različice: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF pred 1.0.0 (različice beta/različice rc)

V MAF pred 1.0.0 je `OpenAIChatClient` uporabljal Chat Completions. Nadgradite na `agent-framework-openai>=1.0.0` kjer `OpenAIChatClient` privzeto uporablja Responses API.

Druge spremembe niso potrebne — `Agent` in API-ja orodij ostaneta enaka.

### LangChain (`langchain-openai`)

Dodajte `use_responses_api=True` v `ChatOpenAI()`. Posodobite tudi dostop do odgovora iz `.content` v `.text`.

| Pred | Po |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Za celotne primere kode pred/in po spremembi glejte [cheat-sheet.md](./references/cheat-sheet.md).

---

## Navodila za selitev čelnega dela

> **Responses API zadeva strežniški del.** Selite zaledni del v Pythonu; pogodba HTTP čelnega dela naj ostane nespremenjena, razen če je vaš zaledni del zgolj posrednik — v tem primeru razmislite o uporabi oblike zahtev Responses, da odstranite prevajalno plast. Če čelni del neposredno kliče OpenAI s ključem na strani odjemalca, te klice najprej prestavite v zaledni del.

### `@microsoft/ai-chat-protocol` zastarelosti

Paket `@microsoft/ai-chat-protocol` npm je zastarel in ga je treba zamenjati z [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Če ga najdete v čelnem delu:

1. Zamenjajte oznako skripta CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Odstranite `AIChatProtocolClient` instanciranje (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Zamenjajte `client.getStreamedCompletion(messages)` z neposrednim klicem `fetch()` končne točke za pretakanje v zalednem delu.
4. Zamenjajte `for await (const response of result)` z `for await (const chunk of readNDJSONStream(response.body))`.
5. Posodobite dostop do lastnosti iz `response.delta.content` / `response.error` v `chunk.delta.content` / `chunk.error`.

---

## Cilji

- Naštejte vsa mesta v kodi Python, ki za Azure OpenAI uporabljajo Chat Completions ali zastareli Completions.
- Predlagajte načrt selitve in zaporedje korakov za kodno zbirko Python.
- Izvedite varne, minimalne spremembe za prehod na Responses API.
- Posodobite klicatelje, da uporabljajo shemo izhoda Responses; brez ovojnic za združljivost s starejšo različico.
- Zaženite teste/in linterje; odpravite manjše napake, nastale zaradi selitve.
- Pripravite majhne spremembe, ki jih je mogoče pregledati, in na koncu povzemite spremembe z razlikami (ne naredite objave).

---

## Omejitve

- Spreminjajte samo datoteke znotraj delovnega prostora Git. Nikoli ne zapisujte zunaj njega.
- Ne ohranjajte prilagoditev za povratno združljivost; kodo preselite na novo obliko API-ja.
- Ne puščajte zastarelih/komentarjev o prehodu ali varnostnih kopij datotek.
- Ohranite semantiko pretakanja, če je bila prej uporabljena; sicer uporabite način brez pretakanja.
- Če je vklopljen način odobritve, pred zagonom ukazov ali omrežnih klicev zaprosite za odobritev.
- Ne izvajajte `git add`/`git commit`/`git push`; spreminjajte samo datoteke v delovnem drevesu.

---

## Korak 0: Selitev odjemalca Azure OpenAI (Predpogoj)

Če kodna zbirka uporablja `AzureOpenAI` ali `AsyncAzureOpenAI` konstruktorje, najprej preklopite na standardne `OpenAI` / `AsyncOpenAI` konstruktorje. Konstruktorji, specifični za Azure, so zastareli v `openai>=1.108.1`.

### Zakaj pot API-ja v1?

Nova `/openai/v1` končna točka uporablja standardni `OpenAI()` odjemalec namesto `AzureOpenAI()`, ne zahteva parametra `api_version` in deluje enako v OpenAI in Azure OpenAI. Ista koda odjemalca je pripravljena tudi za prihodnost — upravljanje različic ni potrebno.

### Ključne spremembe

| Pred | Po |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | V celoti odstranite |

### Kontrolni seznam čiščenja

- Odstranite `api_version` argument pri ustvarjanju odjemalca.
- Odstranite `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` spremenljivke okolja iz `.env`, nastavitev aplikacije in datotek Bicep/za infrastrukturo.
- Preimenujte `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` v `.env`, nastavitvah aplikacije, infrastrukturi Bicep/in testnih pripomočkih (v skladu s standardno konvencijo Azure Identity SDK).
- Preverite, ali je `openai>=1.108.1` v `requirements.txt` ali `pyproject.toml`.

### Selitev spremenljivk okolja

| Stara spremenljivka okolja | Dejanje | Opombe |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Odstranite** | Ni `api_version` potrebno s končno točko v1 |
| `AZURE_OPENAI_API_VERSION` | **Odstranite** | Enako kot zgoraj |
| `AZURE_OPENAI_CLIENT_ID` | **Preimenujte** → `AZURE_CLIENT_ID` | Standardna konvencija Azure Identity SDK za `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Ohranite** | Še vedno potrebno za `base_url` ustvarjanje |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Ohranite** | Uporablja se kot parameter `model` v `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Ohranite** | Uporablja se kot `api_key` za preverjanje pristnosti s ključem |

Za primere kode za nastavitev odjemalca (sinhroni, asinhroni, EntraID, ključ API, več najemnikov)glejte [cheat-sheet.md](./references/cheat-sheet.md).

---

## Korak 1: Iskanje mest uporabe zastarelih klicev

Zaženite skript [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) in poiščite vsa mesta uporabe, ki jih je treba preseliti:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Lahko pa ročno izvedete ta iskanja — vsak zadetek je treba preseliti:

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

### Hevristike (za zaznavanje in prepis)

- **Odjemalec Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Konstruktorji odjemalca Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Orodja**: pretvorite definicije orodij za klicanje funkcij iz ugnezdene oblike (`{"type": "function", "function": {"name": ...}}`) v plosko obliko Responses (`{"type": "function", "name": ...}`); uporabite `tool_choice`; rezultate orodij vrnite kot `{"type": "function_call_output", "call_id": ..., "output": ...}` elemente (ne kot `{"role": "tool", ...}`).
- **Povratni klici orodij**: ko model vrne klice funkcij, dodajte `response.output` elemente v pogovor (ne ročnega `{"role": "assistant", "tool_calls": [...]}` slovarja), nato dodajte `function_call_output` elemente za vsak rezultat.
- **Primeri uporabe orodij z nekaj primeri**: če pogovor vključuje vnaprej določene primere klicev orodij, jih pretvorite v `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` elemente. ID-ji se morajo začeti z `fc_`.
- **`pydantic_function_tool()`**: ta pomočnik še vedno ustvari staro ugnezdeno obliko in **ni združljiv** z `responses.create()`. Zamenjajte ga z ročnimi definicijami orodij ali ovojnim programom za sploščitev.
- **Večkratni pogovori**: zgodovino pogovora vzdržujte v aplikaciji; prejšnje izmenjave posredujte prek `input` elementov.
- **Oblikovanje**: vrhnji `response_format` zamenjajte z `text.format` v Responses. Kanonična oblika: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Elementi vsebine**: Chat zamenjajte `content[].type: "text"` z Responses `content[].type: "input_text"` za uporabniške/in sistemske izmenjave.
- **Elementi vsebine s slikami**: Chat zamenjajte `content[].type: "image_url"` z Responses `content[].type: "input_image"`. Polje `image_url` se spremeni iz ugnezdenega objekta `{"url": "..."}` v ploski niz. Za primere prej/in potem glejte preglednico.
- **Napornost sklepanja**: **selite samo `reasoning` če že obstaja v izvirni kodi**.
- **Obravnava napak filtra vsebine**: struktura telesa napake se je spremenila. Chat Completions je uporabljal `error.body["innererror"]["content_filter_result"]` (ednino); API Responses uporablja `error.body["content_filters"][0]["content_filter_results"]` (množino znotraj polja). Koda, ki dostopa do `innererror` bo sprožila napako `KeyError`. Preoblikujte jo tako, da uporablja novo pot.
- **Neposredni klici HTTP**: če aplikacija neposredno kliče API Azure OpenAI REST (prek `requests`, `httpx`, itd.) z uporabo `/openai/deployments/{name}/chat/completions?api-version=...`, preoblikujte v `/openai/v1/responses`. Telo zahteve se spremeni: `messages` → `input`, dodajte `max_output_tokens` in `store: false`, odstranite `api-version` parameter poizvedbe. Telo odgovora se spremeni: `choices[0].message.content` → `output[0].content[0].text` (opomba: `output_text` je priročna lastnost SDK-ja, ki je v neobdelanem JSON-u REST ni).

---

## 2. korak: izvedite migracijo

### Opombe o migraciji (Chat Completions → Responses)

- **Zakaj izvesti migracijo**: Responses je poenoten API za besedilo, orodja in pretakanje; Chat Completions je zastarel. Za najboljšo zmogljivost je pri GPT-5 uporaba Responses obvezna.
- **HTTP**: Končna točka Azure se spremeni iz `/openai/deployments/{name}/chat/completions` v `/openai/v1/responses`.
- **Polja**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` ostane nespremenjeno.
- **Oblikovanje**: `response_format` → `text.format` z ustreznim objektom.
- **Elementi vsebine**: Chat zamenjajte `content[].type: "text"` z Responses `content[].type: "input_text"` za sistemske/in uporabniške izmenjave.
- **Elementi vsebine s slikami**: Chat zamenjajte `content[].type: "image_url"` z Responses `content[].type: "input_image"`. Sploščite polje `image_url` iz `{"image_url": {"url": "..."}}` v `{"image_url": "..."}` (navaden niz — bodisi URL HTTPS bodisi `data:image/...;base64,...` podatkovni URI).

### Referenčna tabela preslikave parametrov

| Chat Completions | API Responses |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (polje elementov) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objekt) |
| `temperature` | `temperature` (nespremenjeno) |
| `stop` | `stop` (nespremenjeno) |
| `frequency_penalty` | `frequency_penalty` (nespremenjeno) |
| `presence_penalty` | `presence_penalty` (nespremenjeno) |
| `tools` / klicanje funkcij | `tools` (nespremenjeno) |
| `seed` | **Odstranite** (ni podprto) |
| `store` | `store` (nastavljeno na `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (ploski niz) |

Za celotne primere kode prej/in potem glejte [cheat-sheet.md](./references/cheat-sheet.md).

Za migracijo testne infrastrukture (ponaredki, posnetki stanja, trditve)glejte [test-migration.md](./references/test-migration.md).

Za odpravljanje napak in znane pasti glejte [troubleshooting.md](./references/troubleshooting.md).

---

## Hramba podatkov in stanje

- Nastavite `store: false` v vseh zahtevah Responses.
- Ne zanašajte se na ID-je prejšnjih sporočil ali kontekst, shranjen na strežniku; stanje upravljajte na strani odjemalca in zmanjšajte količino metapodatkov.

---

## Merila sprejemljivosti

### Pogoji za kodo (vsi morajo biti izpolnjeni)

- [ ] Nič zadetkov za `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` v migriranih datotekah.
- [ ] Nič zadetkov za `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — vsi konstruktorji uporabljajo `OpenAI`/`AsyncOpenAI` s končno točko v1.
- [ ] Nič zadetkov za `rg "models\.github\.ai|models\.inference\.ai\.azure"` — odstranjene so kodne poti za GitHub Models.
- [ ] Nič zadetkov za `rg "OpenAIChatCompletionClient"` — koda MAF 1.0.0+ uporablja `OpenAIChatClient` (ki uporablja API Responses). Pri različicah pred 1.0.0 nadgradite na `agent-framework-openai>=1.0.0`.
- [ ] Vsi `ChatOpenAI(...)` klici vključujejo `use_responses_api=True`.
- [ ] Nič zadetkov za `rg "choices\[0\]"` — ves dostop do odgovorov uporablja `resp.output_text` ali izhodno shemo Responses.
- [ ] Brez `response_format` na vrhnji ravni; vsi strukturirani izhodi uporabljajo `text={"format": {...}}`.
- [ ] `openai>=1.108.1` in `azure-identity` v `requirements.txt` ali `pyproject.toml`; odvisnosti so znova nameščene.
- [ ] `store=False` nastavljeno pri vsakem `responses.create` klicu.
- [ ] Brez `api_version` pri ustvarjanju odjemalca; `AZURE_OPENAI_API_VERSION` odstranjeno iz datotek okolja in infrastrukture.

### Pogoji za testno infrastrukturo (vsi morajo biti izpolnjeni)

- [ ] Nič zadetkov za `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Nič zadetkov za `rg "_azure_ad_token_provider" tests/` — trditve so posodobljene tako, da preverjajo `isinstance(client, AsyncOpenAI)` ali `base_url`.
- [ ] Nič zadetkov za `rg "prompt_filter_results|content_filter_results" tests/` — odstranjeni so ponaredki filtrov, specifični za Azure.
- [ ] Ponarejeni podatki uporabljajo `kwargs.get("input")` ne `kwargs.get("messages")`.
- [ ] Posnetki stanja / zlati vzorčni podatki so posodobljeni na obliko pretakanja Responses (brez `choices[0]`, `function_call`, `logprobs`, itd.).
- [ ] `pytest` uspešno prestane teste brez napak po vseh posodobitvah testov.

### Pogoji delovanja (preverite ročno ali s testnim okoljem)

- [ ] **Osnovni zaključek**: nepretakanje `responses.create` vrne neprazen `output_text`.
- [ ] **Enakovredno pretakanje**: če je izvirna koda uporabljala pretakanje, ga uporablja tudi preseljena koda in ustvari `response.output_text.delta` dogodke z nepraznimi delnimi rezultati.
- [ ] **Strukturirani izhod**: če uporabljate `text.format` z `json_schema`, `json.loads(resp.output_text)` uspešno deluje in ustreza shemi.
- [ ] **Zanka klicev orodij**: če uporabljate orodja, model izda klice orodij, aplikacija jih izvede, naslednja zahteva pa vrne končni `output_text` (brez neskončne zanke).
- [ ] **Enakovredno asinhrono delovanje**: če je bilo uporabljeno `AsyncAzureOpenAI` , enakovredno deluje z `AsyncOpenAI` Enaka stopnja napak `await`.
- [ ] **Brez novih napak 400**: in/401/404 v primerjavi z izhodiščnim stanjem pred migracijo.

### Rezultati

- Povzetek vključuje urejene datoteke, število starih mest klicev pred/in po migraciji ter naslednje korake.
- Spremembe so samo popravki v delovnem drevesu (brez objavitev).

---

## Zahtevane različice SDK-ja

| Paket | Najnižja različica |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Najnovejša (za preverjanje pristnosti EntraID) |

---

## Reference

- [Preglednica — vsi izseki kode](./references/cheat-sheet.md)
- [Migracija testov — ponaredki, posnetki stanja, trditve](./references/test-migration.md)
- [Odpravljanje težav — napake, tabela tveganj, znane pasti](./references/troubleshooting.md)
- [detect_legacy.py — samodejni pregledovalnik](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Začetni komplet Azure OpenAI](https://aka.ms/openai/start)
- [Dokumentacija API-ja Azure OpenAI Responses](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Življenjski cikel različic API-ja Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referenca API-ja OpenAI Responses](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->