---
name: azure-openai-to-responses
license: MIT
---
# Ilipat ang mga Python App mula sa Azure OpenAI Chat Completions papunta sa Responses API

> **OPISYAL NA GABAY — SUNDIN NANG TUMPAK**
>
> Inililipat ng skill na ito ang mga codebase sa Python na gumagamit ng Azure OpenAI Chat Completions
> papunta sa pinag-isang Responses API. Sundin nang eksakto ang mga tagubiling ito.
> Huwag mag-imbento ng mga pagtutumbas ng parameter o anyo ng API.

---

## Mga Trigger

I-activate ang skill na ito kapag nais ng user na:
- Ilipat ang isang Python app mula sa Azure OpenAI Chat Completions papunta sa Responses API
- I-upgrade ang paggamit ng Python OpenAI SDK sa pinakabagong anyo ng API para sa Azure OpenAI
- Ihanda ang Python code para sa mga modelong GPT-5 o mas bago na nangangailangan ng Responses sa Azure
- Lumipat mula sa `AzureOpenAI`/`AsyncAzureOpenAI` papunta sa karaniwang `OpenAI`/`AsyncOpenAI` client gamit ang v1 endpoint
- Ayusin ang mga babala tungkol sa paghinto sa paggamit na may kaugnayan sa mga `AzureOpenAI` constructor o `api_version`

---

## ⚠️ Pagkakatugma ng Modelo — SURIIN MUNA

> **Bago mag-migrate, tiyaking sinusuportahan ng deployment mo sa Azure OpenAI ang Responses API.**

### 1. Subukan ang deployment (pinakamabilis)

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

> **Tandaan**: `max_output_tokens` may **minimum na 16** sa Azure OpenAI. Nagbabalik ng 400 error ang mga halagang mas mababa sa 16. Gumamit ng 50+ para sa mga smoke test.

Kung 404 ang ibabalik nito, hindi pa sinusuportahan ng modelo ng deployment ang Responses — tingnan ang sanggunian sa ibaba o muling mag-deploy gamit ang sinusuportahang modelo.

### 2. Tingnan ang mga modelong available sa rehiyon mo (inirerekomenda)

Patakbuhin ang built-in na tool para sa pagiging tugma ng modelo upang makita kung ano ang available na sumusuporta sa Responses API sa partikular mong rehiyon:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Direktang kinukuha nito ang datos mula sa Azure ARM at nagpapakita ng matrix ng pagiging tugma — kung aling mga modelo ang sumusuporta sa Responses, structured output, tools, atbp. Gamitin ang `--filter gpt-5.1,gpt-5.2` upang paliitin ang mga resulta o `--json` para sa scripting.

### 3. Sanggunian sa buong suporta ng modelo

- **Live na query**: `python migrate.py models` (tingnan sa itaas — partikular sa rehiyon at laging napapanahon)
- **Tingnan ang availability**: [Talahanayan ng buod ng mga modelo at availability sa rehiyon](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Gabay sa mabilisang pagsisimula**: **https://aka.ms/openai/start**

### ⚠️ Mga limitasyon ng mas lumang modelo

> **BABALA**: Maaaring hindi lubusang suportahan ng mas lumang mga modelo (yaong mga nauna sa `gpt-4.1`) ang lahat ng feature ng Responses API.
>
> Mga kilalang limitasyon ng mas lumang mga modelo:
> - **`reasoning` parameter**: Hindi ito sinusuportahan ng maraming modelong hindi pang-reasoning. I-migrate lang ang `reasoning` kung kasama na ito sa orihinal na code.
> - **`seed` parameter**: Hindi ito sinusuportahan ng Responses API — alisin ito sa lahat ng request.
> - **Structured output gamit ang `text.format`**: Maaaring hindi mapagkakatiwalaang ipatupad ng mas lumang mga modelo ang `strict: true` mga JSON schema.
> - **Pag-oorganisa ng mga tool**: Inaayos ng GPT-5+ ang mga tawag sa tool bilang bahagi ng panloob na pangangatwiran nito. Gumagana pa rin ang mas lumang mga modelong gumagamit ng Responses, ngunit wala ang malalim na integrasyong ito.
> - **Mga limitasyon sa temperature**: Kapag nagmi-migrate sa `gpt-5`, dapat alisin ang temperature o itakda ito sa `1`. Walang ganitong limitasyon ang mas lumang mga modelo.

### Mga reasoning model na O-series (o1, o3-mini, o3, o4-mini)

May mga natatanging limitasyon sa parameter ang mga O-series model. Kapag nagmi-migrate ng mga app na gumagamit ng mga O-series model:

- **`temperature`**: Dapat itong `1` (o alisin). Hindi tumatanggap ng ibang value ang mga O-series model.
- **`max_completion_tokens` → `max_output_tokens`**: Dapat lumipat ang mga app na gumagamit ng Azure-specific na `max_completion_tokens` sa `max_output_tokens`. Magtakda ng matataas na halaga (4096+) dahil ibinibilang sa limitasyon ang mga reasoning token.
- **`reasoning_effort`**: Kung ginagamit ng app ang `reasoning_effort` (mababa/katamtaman/mataas), panatilihin ito — sinusuportahan ng Responses API ang parameter na ito para sa mga O-series model.
- **Gawi ng streaming**: Maaaring mag-ipon muna ng output ang mga O-series model hanggang matapos ang pangangatwiran bago maglabas ng mga text delta event. Gumagana pa rin ang streaming, ngunit maaaring mas matagal bago dumating ang unang `response.output_text.delta` kaysa sa mga GPT model.
- **`top_p`**: Hindi ito sinusuportahan sa mga O-series — alisin kung mayroon.
- **Paggamit ng tool**: Sinusuportahan ng mga O-series model ang mga tool sa pamamagitan ng Responses API gaya rin ng mga GPT model, ngunit nag-iiba-iba ayon sa modelo ang kalidad ng pag-oorganisa ng mga tawag sa tool.

**Aksyon — maagap na abiso tungkol sa modelo**: Sa yugto ng pag-scan, alamin kung aling modelo ang ginagamit ng app (mga pangalan ng deployment, env var, config). Kung mas nauna ang modelo sa `gpt-4.1` (hindi gpt-4.1+), maagap na ipaalam sa user:
- Gagana ang migration para sa pangunahing text, chat, streaming, at mga tool sa kasalukuyan nilang modelo.
- Nag-aalok ang mas bagong mga modelo (`gpt-5.1`, `gpt-5.2`) ng mas mahusay na pag-oorganisa ng tool, pagpapatupad ng structured output, pangangatwiran, at availability sa iba't ibang rehiyon.
- Dapat nilang pag-isipang i-upgrade ang deployment kapag handa na sila — hindi ito hadlang sa migration.

Huwag pigilan o tanggihan ang migration batay sa bersyon ng modelo. Nagbibigay-impormasyon lamang ang abiso.

### HINDI sinusuportahan ng GitHub Models ang Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) ay hindi sumusuporta sa Responses API.**

Kung may code path para sa GitHub Models ang codebase (hanapin ang `base_url` na tumuturo sa `models.github.ai` o `models.inference.ai.azure.com`), **alisin ito nang buo** habang nagmi-migrate. Nangangailangan ang Responses API ng Azure OpenAI, OpenAI, o isang katugmang lokal na endpoint (hal., Ollama na may suporta sa Responses).

Aksyon habang nagsa-scan:
- Markahan para alisin ang anumang code path para sa GitHub Models.

---

## Paglipat ng Framework

Maraming app ang gumagamit ng mas mataas na antas na framework sa ibabaw ng OpenAI. Kapag inililipat ang mga ito, nagbabago ang sariling API ng framework — hindi lang ang mga pinagbabatayang tawag sa OpenAI.

### Microsoft Agent Framework (MAF)

**Suriin muna ang bersyon ng MAF mo** — nakadepende ang migration kung MAF 1.0.0+ o beta na mas nauna sa 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ay gumagamit na ng Responses API** — hindi na kailangan ng migration. Kung ginagamit ng codebase ang legacy na `OpenAIChatCompletionClient` (na gumagamit ng `chat.completions.create`), palitan ito ng `OpenAIChatClient`.

| Bago | Pagkatapos |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Para tingnan ang bersyon mo: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF na mas nauna sa 1.0.0 (beta/mga rc release)

Sa MAF na mas nauna sa 1.0.0, `OpenAIChatClient` gumamit ng Chat Completions. Mag-upgrade sa `agent-framework-openai>=1.0.0` kung saan `OpenAIChatClient` ginagamit ang Responses API bilang default.

Wala nang ibang pagbabagong kailangan — nananatiling pareho ang `Agent` at mga API ng tool.

### LangChain (`langchain-openai`)

Idagdag ang `use_responses_api=True` sa `ChatOpenAI()`. I-update rin ang pag-access sa response mula sa `.content` papunta sa `.text`.

| Bago | Pagkatapos |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Para sa kumpletong mga halimbawa ng code na bago/at pagkatapos, tingnan ang [cheat-sheet.md](./references/cheat-sheet.md).

---

## Gabay sa Paglipat ng Frontend

> **Usaping server-side ang Responses API.** I-migrate ang Python backend mo; dapat manatiling hindi nagbabago ang HTTP contract ng frontend maliban kung manipis na pass-through lang ang backend mo — kung ganoon, pag-isipang gamitin ang anyo ng Responses request upang maalis ang layer ng pagsasalin. Kung direktang tumatawag ang frontend sa OpenAI gamit ang client-side key, ilipat muna ang mga tawag na iyon sa backend.

### `@microsoft/ai-chat-protocol` pagtigil sa paggamit

Hindi na ginagamit ang `@microsoft/ai-chat-protocol` npm package at dapat itong palitan ng [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Kung makita mo ito sa frontend:

1. Palitan ang CDN script tag:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Alisin ang `AIChatProtocolClient` pagsisimula ng instance (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Palitan ang `client.getStreamedCompletion(messages)` ng direktang `fetch()` tawag sa streaming endpoint ng backend.
4. Palitan ang `for await (const response of result)` ng `for await (const chunk of readNDJSONStream(response.body))`.
5. I-update ang pag-access sa property mula sa `response.delta.content` / `response.error` papunta sa `chunk.delta.content` / `chunk.error`.

---

## Mga Layunin

- Ilista ang lahat ng Python call site na gumagamit ng Chat Completions o legacy Completions sa Azure OpenAI.
- Magmungkahi ng plano at pagkakasunod-sunod ng migration para sa Python codebase.
- Gumawa ng ligtas at pinakamababang kinakailangang pagbabago upang lumipat sa Responses API.
- I-update ang mga caller upang gamitin ang output schema ng Responses; huwag gumamit ng backcompat wrapper.
- Patakbuhin ang mga test/at lint; ayusin ang maliliit na problemang dulot ng migration.
- Maghanda ng maliliit at madaling masuri na hanay ng pagbabago at magbigay ng panghuling buod kasama ang mga diff (huwag mag-commit).

---

## Mga Pananggalang

- Baguhin lamang ang mga file sa loob ng git workspace. Huwag kailanman magsulat sa labas nito.
- Huwag panatilihin ang mga shim para sa backward compatibility; ilipat ang code sa bagong anyo ng API.
- Huwag mag-iwan ng mga komento ng/transisyon o mga backup file.
- Panatilihin ang gawi ng streaming kung ginagamit na ito noon; kung hindi, gumamit ng non-streaming.
- Humingi ng pag-apruba bago magpatakbo ng mga command o network call kung nasa approval mode.
- Huwag patakbuhin ang `git add`/`git commit`/`git push`; gumawa lamang ng mga pagbabago sa working tree.

---

## Hakbang 0: Paglipat ng Azure OpenAI Client (Paunang kailangan)

Kung gumagamit ang codebase ng `AzureOpenAI` o `AsyncAzureOpenAI` constructor, ilipat muna ito sa karaniwang `OpenAI` / `AsyncOpenAI` constructor. Hindi na ginagamit ang Azure-specific na mga constructor sa `openai>=1.108.1`.

### Bakit ang v1 API path?

Gumagamit ang bagong `/openai/v1` endpoint ng karaniwang `OpenAI()` client sa halip na `AzureOpenAI()`, hindi nangangailangan ng parameter na `api_version` , at gumagana nang magkapareho sa OpenAI at Azure OpenAI. Handa na rin sa hinaharap ang parehong client code — hindi na kailangan ng pamamahala ng bersyon.

### Mahahalagang pagbabago

| Bago | Pagkatapos |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Alisin nang buo |

### Checklist sa paglilinis

- Alisin ang `api_version` argument mula sa pagbuo ng client.
- Alisin ang mga `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` environment variable mula sa `.env`, mga setting ng app, at mga Bicep/infra file.
- Palitan ang pangalan ng `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` sa `.env`, mga setting ng app, Bicep/infra, at mga test fixture (karaniwang kombensiyon ng Azure Identity SDK).
- Tiyaking `openai>=1.108.1` sa `requirements.txt` o `pyproject.toml`.

### Paglipat ng mga environment variable

| Lumang env var | Aksyon | Mga Tala |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Alisin ang** | Hindi `api_version` kailangan sa v1 endpoint |
| `AZURE_OPENAI_API_VERSION` | **Alisin ang** | Gaya sa itaas |
| `AZURE_OPENAI_CLIENT_ID` | **Palitan ang pangalan ng** → `AZURE_CLIENT_ID` | Karaniwang kombensiyon ng Azure Identity SDK para sa `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Panatilihin** | Kailangan pa rin para sa pagbuo ng `base_url` client |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Panatilihin** | Ginagamit bilang `model` param sa `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Panatilihin** | Ginagamit bilang `api_key` para sa pagpapatotoo gamit ang key |

Para sa mga halimbawa ng setup code ng client (sync, async, EntraID, API key, multi-tenant), tingnan ang [cheat-sheet.md](./references/cheat-sheet.md).

---

## Hakbang 1: Tukuyin ang mga Legacy Call Site

Patakbuhin ang script na [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) upang hanapin ang lahat ng call site na kailangang i-migrate:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

O manu-manong patakbuhin ang mga paghahanap na ito — target ng migration ang bawat tugma:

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

### Mga Heuristics (pagtukoy at muling pagsulat)

- **Client ng Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Mga Azure client constructor**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Mga Tool**: i-convert ang mga depinisyon ng tool para sa function-calling mula sa nested na format (`{"type": "function", "function": {"name": ...}}`) sa flat na format ng Responses (`{"type": "function", "name": ...}`); gamitin ang `tool_choice`; ibalik ang mga resulta ng tool bilang `{"type": "function_call_output", "call_id": ..., "output": ...}` item (hindi `{"role": "tool", ...}`).
- **Mga round-trip ng tool**: kapag nagbalik ang modelo ng mga function call, idagdag ang `response.output` mga item sa pag-uusap (hindi isang manu-manong `{"role": "assistant", "tool_calls": [...]}` dict), pagkatapos ay idagdag ang `function_call_output` mga item para sa bawat resulta.
- **Mga halimbawa ng tool na few-shot**: kung may mga naka-hardcode na halimbawa ng tool call sa pag-uusap, i-convert ang mga ito bilang `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` mga item. Dapat magsimula sa `fc_`.
- **`pydantic_function_tool()`**: bumubuo pa rin ang helper na ito ng lumang nested na format at **hindi tugma** sa `responses.create()`. Palitan ito ng mga manu-manong depinisyon ng tool o wrapper na nagpa-flat ng format.
- **Maramihang turn**: panatilihin ang history ng pag-uusap sa app; ipasa ang mga naunang turn sa pamamagitan ng `input` mga item.
- **Pag-format**: palitan ang top-level na `response_format` ng Chat `text.format` sa Responses. Ang canonical na hugis: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Mga item ng nilalaman**: palitan ang `content[].type: "text"` ng Chat ng Responses `content[].type: "input_text"` para sa mga turn ng user/at system.
- **Mga item ng nilalamang larawan**: palitan ang `content[].type: "image_url"` ng Chat ng Responses `content[].type: "input_image"`. Nagbabago ang `image_url` field mula sa isang nested na object `{"url": "..."}` bilang flat na string. Tingnan ang cheat sheet para sa mga halimbawa ng bago/at lumang format.
- **Pagsisikap sa pangangatwiran**: **ilipat lamang `reasoning` kung mayroon na ito sa orihinal na code**.
- **Pangangasiwa sa error ng filter ng nilalaman**: nagbago ang istruktura ng body ng error. Gumamit ang Chat Completions ng `error.body["innererror"]["content_filter_result"]` (isahan); gumagamit ang Responses API ng `error.body["content_filters"][0]["content_filter_results"]` (maramihan, sa loob ng array). Ang code na uma-access sa `innererror` ay magdudulot ng `KeyError`. Isulat itong muli para gamitin ang bagong path.
- **Mga raw na HTTP call**: kung direktang tinatawag ng app ang Azure OpenAI REST API (sa pamamagitan ng `requests`, `httpx`, atbp.) gamit ang `/openai/deployments/{name}/chat/completions?api-version=...`, isulat itong muli para maging `/openai/v1/responses`. Nagbabago ang request body: `messages` → `input`idagdag ang `max_output_tokens` at `store: false`, alisin ang `api-version` query parameter. Nagbabago ang response body: `choices[0].message.content` → `output[0].content[0].text` (tandaan: `output_text` ay isang convenience property ng SDK na wala sa raw na REST JSON).

---

## Hakbang 2: Ilapat ang Migration

### Mga tala sa migration (Chat Completions → Responses)

- **Bakit mag-migrate**: Ang Responses ang pinag-isang API para sa text, mga tool, at streaming; legacy na ang Chat Completions. Sa GPT-5, kinakailangan ang Responses para sa pinakamahusay na performance.
- **HTTP**: Nagbabago ang Azure endpoint mula sa `/openai/deployments/{name}/chat/completions` patungo sa `/openai/v1/responses`.
- **Mga field**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` ay nananatili.
- **Pag-format**: `response_format` → `text.format` gamit ang wastong object.
- **Mga item ng nilalaman**: Palitan ang Chat `content[].type: "text"` ng Responses `content[].type: "input_text"` para sa mga turn ng system/at user.
- **Mga item ng nilalamang larawan**: Palitan ang Chat `content[].type: "image_url"` ng Responses `content[].type: "input_image"`. I-flat ang `image_url` field mula sa `{"image_url": {"url": "..."}}` bilang `{"image_url": "..."}` (payak na string — HTTPS URL man ito o `data:image/...;base64,...` data URI).

### Sanggunian sa pagtutumbas ng parameter

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (array ng mga item) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (object) |
| `temperature` | `temperature` (hindi nagbabago) |
| `stop` | `stop` (hindi nagbabago) |
| `frequency_penalty` | `frequency_penalty` (hindi nagbabago) |
| `presence_penalty` | `presence_penalty` (hindi nagbabago) |
| `tools` / pagtawag ng function | `tools` (hindi nagbabago) |
| `seed` | **Alisin** (hindi suportado) |
| `store` | `store` (itakda sa `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (flat na string) |

Para sa kumpletong mga halimbawa ng code na bago/at pagkatapos, tingnan ang [cheat-sheet.md](./references/cheat-sheet.md).

Para sa migration ng imprastraktura ng pagsubok (mga mock, snapshot, assertion), tingnan ang [test-migration.md](./references/test-migration.md).

Para sa pag-troubleshoot ng mga error at hindi inaasahang isyu, tingnan ang [troubleshooting.md](./references/troubleshooting.md).

---

## Pagpapanatili ng Data at State

- Itakda ang `store: false` sa lahat ng request sa Responses.
- Huwag umasa sa mga ID ng naunang mensahe o sa kontekstong nakaimbak sa server; panatilihin ang state na pinamamahalaan ng client at bawasan ang metadata.

---

## Pamantayan sa Pagtanggap

### Mga pamantayan sa antas ng code (dapat pumasa ang lahat)

- [ ] Walang tumutugma sa `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` sa mga na-migrate na file.
- [ ] Walang tumutugma sa `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — ginagamit ng lahat ng constructor ang `OpenAI`/`AsyncOpenAI` na may v1 endpoint.
- [ ] Walang tumutugma sa `rg "models\.github\.ai|models\.inference\.ai\.azure"` — inalis ang mga code path ng GitHub Models.
- [ ] Walang tumutugma sa `rg "OpenAIChatCompletionClient"` — ginagamit ng MAF 1.0.0+ code ang `OpenAIChatClient` (na gumagamit ng Responses API). Para sa mga bersyong mas luma sa 1.0.0, mag-upgrade sa `agent-framework-openai>=1.0.0`.
- [ ] Lahat ng `ChatOpenAI(...)` call ay may kasamang `use_responses_api=True`.
- [ ] Walang tumutugma sa `rg "choices\[0\]"` — ginagamit ng lahat ng response access ang `resp.output_text` o ang output schema ng Responses.
- [ ] Walang `response_format` sa top level; ginagamit ng lahat ng structured output ang `text={"format": {...}}`.
- [ ] `openai>=1.108.1` at `azure-identity` sa `requirements.txt` o `pyproject.toml`; muling na-install ang mga dependency.
- [ ] `store=False` itakda sa bawat `responses.create` call.
- [ ] Walang `api_version` sa pagbuo ng client; inalis ang `AZURE_OPENAI_API_VERSION` sa mga env file at imprastraktura.

### Mga pamantayan sa imprastraktura ng pagsubok (dapat pumasa ang lahat)

- [ ] Walang tumutugma sa `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Walang tumutugma sa `rg "_azure_ad_token_provider" tests/` — na-update ang mga assertion para suriin ang `isinstance(client, AsyncOpenAI)` o `base_url`.
- [ ] Walang tumutugma sa `rg "prompt_filter_results|content_filter_results" tests/` — inalis ang mga Azure-specific na mock ng filter.
- [ ] Gumagamit ang mga mock fixture ng `kwargs.get("input")` hindi `kwargs.get("messages")`.
- [ ] Mga snapshot / na-update ang mga golden file sa hugis ng streaming ng Responses (walang `choices[0]`, `function_call`, `logprobs`, atbp.).
- [ ] `pytest` pumapasa nang walang anumang pagkabigo matapos ang lahat ng update sa pagsubok.

### Mga pamantayan sa pag-uugali (manu-manong beripikahin o gumamit ng test harness)

- [ ] **Pangunahing completion**: hindi streaming `responses.create` nagbabalik ng hindi blangkong `output_text`.
- [ ] **Pagkakapantay ng streaming**: kung gumamit ng streaming ang orihinal na code, nag-i-stream ang na-migrate na code at naglalabas ng `response.output_text.delta` mga event na may hindi blangkong delta.
- [ ] **Structured na output**: kung gumagamit ng `text.format` kasama ng `json_schema`, `json.loads(resp.output_text)` nagtagumpay ito at tumutugma sa schema.
- [ ] **Loop ng tool call**: kung gumagamit ng mga tool, naglalabas ang modelo ng mga tool call, isinasagawa ng app ang mga ito, at nagbabalik ng panghuling resulta ang kasunod na request `output_text` (walang walang-hanggang loop).
- [ ] **Pagkakapantay ng async**: kung ginamit ang `AsyncAzureOpenAI` , gumagana rin ang katumbas nito sa `AsyncOpenAI` katumbas na gumagana sa `await`.
- [ ] **Rate ng error**: walang bagong 400 o/401/404 error kumpara sa baseline bago ang migration.

### Mga maihahatid

- Kasama sa buod ang mga na-edit na file, bilang ng mga legacy na call site bago/at pagkatapos, at mga susunod na hakbang.
- Mga pagbabago sa working tree lamang (walang commit).

---

## Mga Kinakailangan sa Bersyon ng SDK

| Package | Pinakamababang Bersyon |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Pinakabago (para sa pagpapatotoo ng EntraID) |

---

## Mga sanggunian

- [Cheat Sheet — lahat ng snippet ng code](./references/cheat-sheet.md)
- [Migration ng Pagsubok — mga mock, snapshot, assertion](./references/test-migration.md)
- [Pag-troubleshoot — mga error, talahanayan ng panganib, mga hindi inaasahang isyu](./references/troubleshooting.md)
- [detect_legacy.py — awtomatikong scanner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Dokumentasyon ng Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Lifecycle ng bersyon ng Azure OpenAI API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Sanggunian ng OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->