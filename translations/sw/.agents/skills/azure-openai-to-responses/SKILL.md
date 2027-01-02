---
name: azure-openai-to-responses
license: MIT
---
# Hamisha Programu za Python kutoka Azure OpenAI Chat Completions kwenda Responses API

> **MWONGOZO RASMI — FUATA HASA**
>
> Ujuzi huu huhamisha misingi ya msimbo wa Python inayotumia Azure OpenAI Chat Completions
> kwenda kwenye Responses API iliyounganishwa. Fuata maagizo haya kwa usahihi.
> Usibuni ulinganifu wa vigezo au maumbo ya API.

---

## Vichochezi

Washa ujuzi huu mtumiaji anapotaka:
- Kuhamisha programu ya Python kutoka Azure OpenAI Chat Completions kwenda Responses API
- Kuboresha matumizi ya Python OpenAI SDK ili yatumie umbo la hivi karibuni la API kwenye Azure OpenAI
- Kutayarisha msimbo wa Python kwa modeli za GPT-5 au mpya zaidi zinazohitaji Responses kwenye Azure
- Kubadilisha kutoka `AzureOpenAI`/`AsyncAzureOpenAI` kwenda kwenye `OpenAI`/`AsyncOpenAI` ya kawaida yenye endpoint ya v1
- Kurekebisha maonyo ya kuacha kutumika yanayohusiana na `AzureOpenAI` konstrukta za `api_version`

---

## ⚠️ Uoanifu wa Modeli — KAGUA KWANZA

> **Kabla ya kuhamisha, hakikisha deployment yako ya Azure OpenAI inatumia Responses API.**

### 1. Jaribu deployment yako kwa jaribio la haraka (ya haraka zaidi)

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

> **Kumbuka**: `max_output_tokens` ina **kiwango cha chini cha 16** kwenye Azure OpenAI. Thamani zilizo chini ya 16 husababisha hitilafu ya 400. Tumia 50+ kwa majaribio ya haraka.

Ikiwa hili litarudisha 404, modeli ya deployment haitumii Responses bado — angalia marejeleo hapa chini au fanya deployment upya ukitumia modeli inayotumika.

### 2. Angalia modeli zinazopatikana katika eneo lako (inayopendekezwa)

Endesha zana iliyojengewa ndani ya uoanifu wa modeli ili kuona zinazopatikana zenye usaidizi wa Responses API katika eneo lako mahususi:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Hii huuliza Azure ARM moja kwa moja na kuonyesha jedwali la uoanifu — modeli zinazotumia Responses, matokeo yaliyopangwa, zana, n.k. Tumia `--filter gpt-5.1,gpt-5.2` kupunguza matokeo au `--json` kwa uandishi wa hati.

### 3. Marejeleo kamili ya usaidizi wa modeli

- **Hoji moja kwa moja**: `python migrate.py models` (tazama hapo juu — mahsusi kwa eneo, husasishwa kila wakati)
- **Vinjari upatikanaji**: [Jedwali la muhtasari wa modeli na upatikanaji katika maeneo](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Mwongozo wa kuanza haraka**: **https://aka.ms/openai/start**

### ⚠️ Vikwazo vya modeli za zamani

> **ONYO**: Modeli za zamani (zilizotangulia `gpt-4.1`) huenda zisiweze kutumia kikamilifu vipengele vyote vya Responses API.
>
> Vikwazo vinavyojulikana vya modeli za zamani:
> - **`reasoning` kigezo**: Hakitumiki kwenye modeli nyingi zisizo za reasoning. Hamisha tu `reasoning` ikiwa kilikuwepo tayari kwenye msimbo wa awali.
> - **`seed` kigezo**: Hakitumiki kabisa kwenye Responses API — kiondoe kwenye maombi yote.
> - **Matokeo yaliyopangwa kupitia `text.format`**: Modeli za zamani huenda zisitekeleze `strict: true` mifumo ya JSON kwa kutegemewa.
> - **Uratibu wa zana**: GPT-5+ huratibu miito ya zana kama sehemu ya reasoning ya ndani. Modeli za zamani kwenye Responses bado hufanya kazi lakini hazina muunganisho huu wa kina.
> - **Vikwazo vya halijoto**: Unapohamia kwenye `gpt-5`, halijoto lazima iondolewe au iwekwe kuwa `1`. Modeli za zamani hazina kizuizi kama hicho.

### Modeli za reasoning za mfululizo wa O (o1, o3-mini, o3, o4-mini)

Modeli za mfululizo wa O zina vikwazo vya kipekee vya vigezo. Unapohamisha programu zinazolenga modeli za mfululizo wa O:

- **`temperature`**: Lazima iwe `1` (au iondolewe). Modeli za mfululizo wa O hazikubali thamani nyingine.
- **`max_completion_tokens` → `max_output_tokens`**: Programu zinazotumia `max_completion_tokens` maalum ya Azure lazima zibadilishe na kutumia `max_output_tokens`. Weka thamani za juu (4096+) kwa sababu tokeni za reasoning huhesabiwa katika kikomo.
- **`reasoning_effort`**: Ikiwa programu inatumia `reasoning_effort` (chini/wastani/juu), iache kama ilivyo — Responses API hutumia kigezo hiki kwa modeli za mfululizo wa O.
- **Tabia ya utiririshaji**: Modeli za mfululizo wa O huenda zikahifadhi matokeo hadi reasoning ikamilike kabla ya kutoa matukio ya delta ya maandishi. Utiririshaji bado hufanya kazi, lakini ya kwanza `response.output_text.delta` huenda ikafika baada ya kuchelewa zaidi kuliko kwa modeli za GPT.
- **`top_p`**: Haitumiki kwenye modeli za mfululizo wa O — kiondoe kikiwa kipo.
- **Matumizi ya zana**: Modeli za mfululizo wa O hutumia zana kupitia Responses API kama modeli za GPT, lakini ubora wa uratibu wa miito ya zana hutofautiana kulingana na modeli.

**Hatua — ushauri wa modeli mapema**: Wakati wa hatua ya kuchanganua, angalia modeli ambayo programu inalenga (majina ya deployment, env vars, usanidi). Ikiwa modeli ilitangulia `gpt-4.1` (sio gpt-4.1+), mjulishe mtumiaji mapema:
- Uhamishaji utafanya kazi kwa maandishi ya msingi, gumzo, utiririshaji na zana kwenye modeli yake ya sasa.
- Modeli mpya zaidi (`gpt-5.1`, `gpt-5.2`) hutoa uratibu bora wa zana, utekelezaji wa matokeo yaliyopangwa, reasoning na upatikanaji katika maeneo mbalimbali.
- Anapaswa kufikiria kuboresha deployment yake akipokuwa tayari — hilo halizuii uhamishaji.

Usizuie wala kukataa kufanya uhamishaji kwa msingi wa toleo la modeli. Ushauri huu ni wa taarifa tu.

### GitHub Models HAITUMII Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) haitumii Responses API.**

Ikiwa msingi wa msimbo una njia ya GitHub Models (tafuta `base_url` inayoelekeza kwenye `models.github.ai` au `models.inference.ai.azure.com`), **iondoe kabisa** wakati wa uhamishaji. Responses API inahitaji Azure OpenAI, OpenAI au endpoint ya ndani inayooana (k.m., Ollama yenye usaidizi wa Responses).

Hatua wakati wa uchanganuzi:
- Weka alama kwenye njia zozote za GitHub Models ili ziondolewe.

---

## Uhamishaji wa Mfumo wa Uundaji

Programu nyingi hutumia mifumo ya kiwango cha juu juu ya OpenAI. Unapohamisha programu hizi, API ya mfumo wenyewe hubadilika — si miito ya OpenAI ya msingi pekee.

### Microsoft Agent Framework (MAF)

**Kagua toleo lako la MAF kwanza** — uhamishaji hutegemea ikiwa unatumia MAF 1.0.0+ au beta ya kabla ya 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **tayari hutumia Responses API** — hakuna uhamishaji unaohitajika. Ikiwa msingi wa msimbo unatumia ya zamani `OpenAIChatCompletionClient` (inayotumia `chat.completions.create`), ibadilishe na `OpenAIChatClient`.

| Kabla | Baada |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Kuangalia toleo lako: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF ya kabla ya 1.0.0 (beta/matoleo ya rc)

Katika MAF ya kabla ya 1.0.0, `OpenAIChatClient` ilitumia Chat Completions. Boresha hadi `agent-framework-openai>=1.0.0` ambapo `OpenAIChatClient` hutumia Responses API kwa chaguomsingi.

Hakuna mabadiliko mengine yanayohitajika — `Agent` na API za zana hubaki vilevile.

### LangChain (`langchain-openai`)

Ongeza `use_responses_api=True` kwenye `ChatOpenAI()`. Pia sasisha ufikiaji wa majibu kutoka `.content` kwenda `.text`.

| Kabla | Baada |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Kwa mifano kamili ya msimbo wa kabla na/baada ya mabadiliko, tazama [cheat-sheet.md](./references/cheat-sheet.md).

---

## Mwongozo wa Uhamishaji wa Sehemu ya Mbele

> **Responses API ni suala la upande wa seva.** Hamisha upande wa nyuma wa Python; mkataba wa HTTP wa sehemu ya mbele unapaswa kubaki bila mabadiliko isipokuwa upande wa nyuma ni upitishaji mwembamba tu — katika hali hiyo, fikiria kutumia umbo la ombi la Responses ili kuondoa safu ya tafsiri. Ikiwa sehemu ya mbele inaipigia OpenAI moja kwa moja kwa ufunguo wa upande wa mteja, hamishia miito hiyo kwenye upande wa nyuma kwanza.

### `@microsoft/ai-chat-protocol` kuacha kutumika

Kifurushi cha `@microsoft/ai-chat-protocol` npm kimeacha kutumika na kinapaswa kubadilishwa na [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Ukikikuta kwenye sehemu ya mbele:

1. Badilisha lebo ya hati ya CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Ondoa `AIChatProtocolClient` uanzishaji (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Badilisha `client.getStreamedCompletion(messages)` na `fetch()` mwito wa moja kwa moja kwenda kwenye endpoint ya utiririshaji ya upande wa nyuma.
4. Badilisha `for await (const response of result)` na `for await (const chunk of readNDJSONStream(response.body))`.
5. Sasisha ufikiaji wa sifa kutoka `response.delta.content` / `response.error` kwenda `chunk.delta.content` / `chunk.error`.

---

## Malengo

- Orodhesha sehemu zote za mwito wa Python zinazotumia Chat Completions au Completions ya zamani pamoja na Azure OpenAI.
- Pendekeza mpango wa uhamishaji na mpangilio wa kazi kwa msingi wa msimbo wa Python.
- Fanya mabadiliko salama na madogo ili kutumia Responses API.
- Sasisha programu zinazoita API ili zitumie mpangilio wa matokeo wa Responses; usitumie vifungashio vya uoanifu wa nyuma.
- Endesha majaribio/lint; rekebisha hitilafu ndogo zilizosababishwa na uhamishaji.
- Andaa seti ndogo za mabadiliko zilizo rahisi kukaguliwa na utoe muhtasari wa mwisho wenye tofauti za msimbo (usifanye commit).

---

## Vizuizi

- Rekebisha faili zilizo ndani ya eneo la kazi la git pekee. Usiandike nje yake kamwe.
- Usihifadhi viunzi vya uoanifu wa nyuma; hamisha msimbo kwenda kwenye umbo jipya la API.
- Usiache maoni ya/mpito au faili za nakala rudufu.
- Hifadhi semantiki za utiririshaji ikiwa zilitumika awali; vinginevyo tumia hali isiyo ya utiririshaji.
- Omba idhini kabla ya kuendesha amri au miito ya mtandao ikiwa hali ya idhini imewashwa.
- Usiendeshe `git add`/`git commit`/`git push`; fanya mabadiliko kwenye working tree pekee.

---

## Hatua ya 0: Uhamishaji wa Mteja wa Azure OpenAI (Sharti la awali)

Ikiwa msingi wa msimbo unatumia `AzureOpenAI` au `AsyncAzureOpenAI` konstrukta, hamia kwanza kwenye konstrukta za kawaida za `OpenAI` / `AsyncOpenAI` . Konstrukta maalum za Azure zimeacha kutumika katika `openai>=1.108.1`.

### Kwa nini njia ya API ya v1?

Endpoint mpya ya `/openai/v1` hutumia mteja wa kawaida wa `OpenAI()` badala ya `AzureOpenAI()`, haihitaji kigezo cha `api_version` na hufanya kazi vivyo hivyo kwenye OpenAI na Azure OpenAI. Msimbo huohuo wa mteja utabaki kufaa kwa siku zijazo — hakuna haja ya kusimamia matoleo.

### Mabadiliko muhimu

| Kabla | Baada |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Ondoa kabisa |

### Orodha ya ukaguzi wa usafishaji

- Ondoa `api_version` hoja kutoka kwa uundaji wa mteja.
- Ondoa vigezo vya mazingira vya `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` kutoka kwenye `.env`, mipangilio ya programu na faili za Bicep/za miundombinu.
- Badilisha jina la `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` katika `.env`, mipangilio ya programu, Bicep/za miundombinu na data za majaribio (kulingana na desturi ya kawaida ya Azure Identity SDK).
- Hakikisha `openai>=1.108.1` katika `requirements.txt` au `pyproject.toml`.

### Uhamishaji wa vigezo vya mazingira

| Kigezo cha zamani cha env | Hatua | Maelezo |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Ondoa** | Hakuna `api_version` kinachohitajika kwenye endpoint ya v1 |
| `AZURE_OPENAI_API_VERSION` | **Ondoa** | Sawa na hapo juu |
| `AZURE_OPENAI_CLIENT_ID` | **Badilisha jina** → `AZURE_CLIENT_ID` | Desturi ya kawaida ya Azure Identity SDK kwa `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Weka** | Bado inahitajika kwa uundaji wa `base_url` mteja |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Weka** | Hutumika kama kigezo cha `model` katika `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Weka** | Hutumika kama `api_key` kwa uthibitishaji wa ufunguo |

Kwa mifano ya msimbo wa usanidi wa mteja (ya sync, async, EntraID, ufunguo wa API na wapangaji wengi), tazama [cheat-sheet.md](./references/cheat-sheet.md).

---

## Hatua ya 1: Tambua Sehemu za Miito ya Zamani

Endesha hati ya [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) ili kupata sehemu zote za miito zinazohitaji kuhamishwa:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Au endesha utafutaji huu wewe mwenyewe — kila matokeo yanayolingana yanahitaji kuhamishwa:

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

### Vigezo vya kutambua (tambua na uandike upya)

- **Mteja wa Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Konstrukta za mteja wa Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Zana**: geuza fasili za zana za function-calling kutoka umbizo lililopachikwa (`{"type": "function", "function": {"name": ...}}`) kwenda kwenye umbizo bapa la Responses (`{"type": "function", "name": ...}`); tumia `tool_choice`; rudisha matokeo ya zana kama `{"type": "function_call_output", "call_id": ..., "output": ...}` vipengee (si `{"role": "tool", ...}`).
- **Mizunguko ya kwenda na kurudi ya zana**: wakati modeli inaporejesha miito ya kazi, ongeza `response.output` vipengee kwenye mazungumzo (si `{"role": "assistant", "tool_calls": [...]}` dict), kisha ongeza `function_call_output` vipengee kwa kila matokeo.
- **Mifano ya zana ya few-shot**: ikiwa mazungumzo yanajumuisha mifano ya miito ya zana iliyowekwa moja kwa moja, ibadilishe kuwa `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` items. Vitambulisho lazima vianze na `fc_`.
- **`pydantic_function_tool()`**: kisaidizi hiki bado huzalisha umbizo la zamani lililopachikwa na **haliendani** na `responses.create()`. Badilisha kwa ufafanuzi wa zana wa moja kwa moja au kifuniko cha kubapa muundo.
- **Zamu nyingi**: tunza historia ya mazungumzo kwenye programu; pitisha zamu zilizotangulia kupitia `input` items.
- **Uumbizaji**: badilisha sehemu ya kiwango cha juu ya Chat `response_format` kuwa `text.format` katika Responses. Umbo sanifu: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Vipengee vya maudhui**: badilisha Chat `content[].type: "text"` kuwa Responses `content[].type: "input_text"` kwa zamu za user/na system.
- **Vipengee vya maudhui ya picha**: badilisha Chat `content[].type: "image_url"` kuwa Responses `content[].type: "input_image"`. Sehemu ya `image_url` hubadilika kutoka kipengee kilichopachikwa `{"url": "..."}` hadi mfuatano tambarare. Tazama jedwali la muhtasari kwa mifano ya kabla/na baada.
- **Juhudi za urazini**: **hamisha tu `reasoning` ikiwa tayari zipo kwenye msimbo wa awali**.
- **Udhibiti wa hitilafu za kichujio cha maudhui**: muundo wa kiini cha hitilafu umebadilika. Chat Completions ilitumia `error.body["innererror"]["content_filter_result"]` (umoja); Responses API hutumia `error.body["content_filters"][0]["content_filter_results"]` (wingi, ndani ya safu). Msimbo unaofikia `innererror` utasababisha `KeyError`. Andika upya ili utumie njia mpya.
- **Miito ya HTTP ghafi**: ikiwa programu inaita Azure OpenAI REST API moja kwa moja (kupitia `requests`, `httpx`, n.k.) kwa kutumia `/openai/deployments/{name}/chat/completions?api-version=...`, andika upya ili utumie `/openai/v1/responses`. Kiini cha ombi hubadilika: `messages` → `input`, ongeza `max_output_tokens` na `store: false`, ondoa `api-version` kigezo cha query. Kiini cha jibu hubadilika: `choices[0].message.content` → `output[0].content[0].text` (kumbuka: `output_text` ni sifa ya urahisishaji ya SDK ambayo haipo kwenye JSON ghafi ya REST).

---

## Hatua ya 2: Tekeleza Uhamishaji

### Maelezo ya uhamishaji (Chat Completions → Responses)

- **Kwa nini uhamishe**: Responses ndiyo API iliyounganishwa ya maandishi, zana na utiririshaji; Chat Completions ni ya zamani. Kwa GPT-5, Responses inahitajika ili kupata utendaji bora.
- **HTTP**: mwisho wa Azure hubadilika kutoka `/openai/deployments/{name}/chat/completions` hadi `/openai/v1/responses`.
- **Sehemu**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` hubaki.
- **Uumbizaji**: `response_format` → `text.format` kwa kutumia kitu sahihi.
- **Vipengee vya maudhui**: Badilisha Chat `content[].type: "text"` kuwa Responses `content[].type: "input_text"` kwa zamu za system/na user.
- **Vipengee vya maudhui ya picha**: Badilisha Chat `content[].type: "image_url"` kuwa Responses `content[].type: "input_image"`. Bapa sehemu ya `image_url` kutoka `{"image_url": {"url": "..."}}` hadi `{"image_url": "..."}` (mfuatano wa kawaida — URL ya HTTPS au `data:image/...;base64,...` URI ya data).

### Marejeleo ya ulinganifu wa vigezo

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (safu ya vipengee) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (kitu) |
| `temperature` | `temperature` (haijabadilika) |
| `stop` | `stop` (haijabadilika) |
| `frequency_penalty` | `frequency_penalty` (haijabadilika) |
| `presence_penalty` | `presence_penalty` (haijabadilika) |
| `tools` / miito ya kazi | `tools` (haijabadilika) |
| `seed` | **Ondoa** (haitumiki) |
| `store` | `store` (imewekwa kuwa `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (mfuatano tambarare) |

Kwa mifano kamili ya msimbo wa kabla/na baada, tazama [cheat-sheet.md](./references/cheat-sheet.md).

Kwa uhamishaji wa miundombinu ya majaribio (mocks, snapshots na assertions), tazama [test-migration.md](./references/test-migration.md).

Kwa utatuzi wa hitilafu na mambo ya kuzingatia, tazama [troubleshooting.md](./references/troubleshooting.md).

---

## Uhifadhi wa Data na Hali

- Weka `store: false` kwenye maombi yote ya Responses.
- Usiegemee vitambulisho vya ujumbe wa awali au muktadha uliohifadhiwa kwenye seva; dhibiti hali upande wa mteja na punguza metadata.

---

## Vigezo vya Kukubaliwa

### Vigezo vya msimbo (lazima vyote vipite)

- [ ] Hakuna matokeo ya utafutaji ya `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` kwenye faili zilizohamishwa.
- [ ] Hakuna matokeo ya utafutaji ya `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — vijenzi vyote vinatumia `OpenAI`/`AsyncOpenAI` pamoja na endpoint ya v1.
- [ ] Hakuna matokeo ya utafutaji ya `rg "models\.github\.ai|models\.inference\.ai\.azure"` — njia za msimbo za GitHub Models zimeondolewa.
- [ ] Hakuna matokeo ya utafutaji ya `rg "OpenAIChatCompletionClient"` — msimbo wa MAF 1.0.0+ unatumia `OpenAIChatClient` (ambayo hutumia Responses API). Kwa matoleo ya kabla ya 1.0.0, sasisha hadi `agent-framework-openai>=1.0.0`.
- [ ] Miito yote ya `ChatOpenAI(...)` inajumuisha `use_responses_api=True`.
- [ ] Hakuna matokeo ya utafutaji ya `rg "choices\[0\]"` — ufikiaji wote wa majibu unatumia `resp.output_text` au taratibu ya matokeo ya Responses.
- [ ] Hakuna `response_format` katika kiwango cha juu; matokeo yote yaliyopangwa hutumia `text={"format": {...}}`.
- [ ] `openai>=1.108.1` na `azure-identity` katika `requirements.txt` au `pyproject.toml`; vitegemezi vimesakinishwa upya.
- [ ] `store=False` imewekwa kwenye kila `responses.create` mwito.
- [ ] Hakuna `api_version` katika uundaji wa mteja; `AZURE_OPENAI_API_VERSION` imeondolewa kwenye faili za env na miundombinu.

### Vigezo vya miundombinu ya majaribio (lazima vyote vipite)

- [ ] Hakuna matokeo ya utafutaji ya `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Hakuna matokeo ya utafutaji ya `rg "_azure_ad_token_provider" tests/` — assertions zimesasishwa ili kukagua `isinstance(client, AsyncOpenAI)` au `base_url`.
- [ ] Hakuna matokeo ya utafutaji ya `rg "prompt_filter_results|content_filter_results" tests/` — mocks za kichujio maalum cha Azure zimeondolewa.
- [ ] Fixtures za mock zinatumia `kwargs.get("input")` sio `kwargs.get("messages")`.
- [ ] Faili za snapshot / za marejeo zimesasishwa ziendane na umbo la utiririshaji la Responses (hakuna `choices[0]`, `function_call`, `logprobs`, n.k.).
- [ ] `pytest` hupita bila hitilafu baada ya masasisho yote ya majaribio.

### Vigezo vya tabia (thibitisha mwenyewe au kupitia mfumo wa majaribio)

- [ ] **Ukamilishaji wa msingi**: isiyotiririsha `responses.create` hurejesha `output_text`.
- [ ] **Usawa wa utiririshaji**: ikiwa msimbo wa awali ulitumia utiririshaji, msimbo uliohamishwa hutiririsha na kutoa `response.output_text.delta` matukio yenye delta zisizo tupu.
- [ ] **Matokeo yaliyopangwa**: ikiwa unatumia `text.format` pamoja na `json_schema`, `json.loads(resp.output_text)` hufanikiwa na kuendana na taratibu.
- [ ] **Mzunguko wa miito ya zana**: ikiwa zana zinatumika, modeli hutoa miito ya zana, programu huzitekeleza, na ombi la ufuatiliaji hurejesha `output_text` (hakuna mzunguko usioisha).
- [ ] **Usawa wa async**: ikiwa `AsyncAzureOpenAI` ilitumika, `AsyncOpenAI` sawa hufanya kazi pamoja na `await`.
- [ ] **Kiwango cha hitilafu**: hakuna hitilafu mpya za 400/401/au 404 ikilinganishwa na msingi wa kabla ya uhamishaji.

### Vinavyowasilishwa

- Muhtasari unajumuisha faili zilizohaririwa, hesabu za kabla/na baada za sehemu za zamani za mwito, na hatua zinazofuata.
- Mabadiliko ni marekebisho ya working tree pekee (hakuna commits).

---

## Mahitaji ya Toleo la SDK

| Kifurushi | Toleo la Chini Linalohitajika |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | La Hivi Karibuni (kwa uthibitishaji wa EntraID) |

---

## Marejeleo

- [Jedwali la Muhtasari — vijisehemu vyote vya msimbo](./references/cheat-sheet.md)
- [Uhamishaji wa Majaribio — mocks, snapshots na assertions](./references/test-migration.md)
- [Utatuzi wa Hitilafu — hitilafu, jedwali la hatari na mambo ya kuzingatia](./references/troubleshooting.md)
- [detect_legacy.py — kichanganuzi cha kiotomatiki](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Nyaraka za Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Mzunguko wa maisha wa matoleo ya Azure OpenAI API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Marejeleo ya OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->