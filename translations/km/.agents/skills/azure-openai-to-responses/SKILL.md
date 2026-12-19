---
name: azure-openai-to-responses
license: MIT
---
# ផ្ទេរកម្មវិធី Python ពី Azure OpenAI Chat Completions ទៅ Responses API

> **សេចក្តីណែនាំដែលមានសុពលភាព — អនុវត្តតាមយ៉ាងតឹងរ៉ឹង**
>
> ជំនាញនេះផ្ទេរមូលដ្ឋានកូដ Python ដែលប្រើ Azure OpenAI Chat Completions
> ទៅកាន់ Responses API បង្រួបបង្រួម។ អនុវត្តតាមការណែនាំទាំងនេះឱ្យបានត្រឹមត្រូវ។
> កុំបង្កើតការផ្គូផ្គងប៉ារ៉ាម៉ែត្រដោយខ្លួនឯង ឬប្រឌិតទម្រង់ API។

---

## លក្ខខណ្ឌធ្វើឱ្យដំណើរការ

ធ្វើឱ្យជំនាញនេះដំណើរការ នៅពេលអ្នកប្រើចង់៖
- ផ្ទេរកម្មវិធី Python ពី Chat Completions ទៅ Responses API
- ដំឡើងកំណែការប្រើប្រាស់ Python OpenAI SDK ឱ្យតាមទម្រង់ API ចុងក្រោយបំផុតលើ Azure OpenAI
- រៀបចំកូដ Python សម្រាប់ម៉ូដែល GPT-5 ឬថ្មីជាងនេះ ដែលត្រូវការ Responses នៅលើ Azure
- ប្តូរពី `AzureOpenAI`/`AsyncAzureOpenAI` ទៅកាន់ `OpenAI`/`AsyncOpenAI` client ស្តង់ដារដែលប្រើ endpoint v1
- កែសម្រួលការព្រមានអំពីការលែងប្រើ ដែលទាក់ទងនឹង `AzureOpenAI` constructors ឬ `api_version`

---

## ⚠️ ភាពឆបគ្នារបស់ម៉ូដែល — ពិនិត្យជាមុនសិន

> **មុនពេលផ្ទេរ សូមផ្ទៀងផ្ទាត់ថា deployment Azure OpenAI របស់អ្នកគាំទ្រ Responses API.**

### 1. សាកល្បង deployment ដោយសង្ខេប (លឿនបំផុត)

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

> **ចំណាំ**: `max_output_tokens` មាន **អប្បបរមា 16** នៅលើ Azure OpenAI។ តម្លៃក្រោម 16 នឹងត្រឡប់កំហុស 400។ ប្រើ 50+ សម្រាប់ការសាកល្បង។

ប្រសិនបើវាត្រឡប់ 404 នោះម៉ូដែលរបស់ deployment មិនទាន់គាំទ្រ Responses ទេ — សូមពិនិត្យឯកសារយោងខាងក្រោម ឬដាក់ពង្រាយឡើងវិញដោយប្រើម៉ូដែលដែលគាំទ្រ។

### 2. ពិនិត្យម៉ូដែលដែលមាននៅក្នុងតំបន់របស់អ្នក (ណែនាំ)

ដំណើរការឧបករណ៍ពិនិត្យភាពឆបគ្នារបស់ម៉ូដែលដែលមានស្រាប់ ដើម្បីមើលថាម៉ូដែលណាខ្លះមានការគាំទ្រ Responses API នៅក្នុងតំបន់ជាក់លាក់របស់អ្នក៖

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

វាសាកសួរ Azure ARM ផ្ទាល់ និងបង្ហាញតារាងភាពឆបគ្នា — ម៉ូដែលណាខ្លះគាំទ្រ Responses, structured output, tools ជាដើម។ ប្រើ `--filter gpt-5.1,gpt-5.2` ដើម្បីត្រងលទ្ធផល ឬ `--json` សម្រាប់ការសរសេរស្គ្រីប។

### 3. ឯកសារយោងពេញលេញស្តីពីការគាំទ្រម៉ូដែល

- **សំណួរផ្ទាល់**: `python migrate.py models` (សូមមើលខាងលើ — ជាក់លាក់តាមតំបន់ និងទាន់សម័យជានិច្ច)
- **មើលភាពមាន**: [តារាងសង្ខេបម៉ូដែល និងភាពមាននៅតាមតំបន់](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **ការណែនាំចាប់ផ្តើមរហ័ស និងការណែនាំ**: **https://aka.ms/openai/start**

### ⚠️ ដែនកំណត់របស់ម៉ូដែលចាស់ៗ

> **ការព្រមាន**: ម៉ូដែលចាស់ៗ (ម៉ូដែលដែលចេញមុន `gpt-4.1`) អាចមិនគាំទ្រមុខងារ Responses API ទាំងអស់បានពេញលេញទេ។
>
> ដែនកំណត់ដែលគេស្គាល់របស់ម៉ូដែលចាស់ៗ៖
> - **`reasoning` ប៉ារ៉ាម៉ែត្រ**: មិនគាំទ្រលើម៉ូដែលជាច្រើនដែលមិនមែនជាម៉ូដែល reasoning ទេ។ ផ្ទេរ `reasoning` តែប៉ុណ្ណោះ ប្រសិនបើវាមានរួចហើយនៅក្នុងកូដដើម។
> - **`seed` ប៉ារ៉ាម៉ែត្រ**: មិនគាំទ្រនៅក្នុង Responses API ទាល់តែសោះ — ដកចេញពីសំណើទាំងអស់។
> - **Structured output តាមរយៈ `text.format`**: ម៉ូដែលចាស់ៗអាចមិនអនុវត្ត `strict: true` JSON schemas ឱ្យបានជឿទុកចិត្តទេ។
> - **ការសម្របសម្រួលឧបករណ៍**: GPT-5+ សម្របសម្រួលការហៅឧបករណ៍ជាផ្នែកមួយនៃការវែកញែកផ្ទៃក្នុង។ ម៉ូដែលចាស់ៗនៅលើ Responses នៅតែដំណើរការ ប៉ុន្តែខ្វះការរួមបញ្ចូលយ៉ាងស៊ីជម្រៅនេះ។
> - **លក្ខខណ្ឌកំណត់ Temperature**: នៅពេលផ្ទេរទៅកាន់ `gpt-5`ត្រូវលុប temperature ចេញ ឬកំណត់ជា `1`។ ម៉ូដែលចាស់ៗមិនមានលក្ខខណ្ឌកំណត់បែបនេះទេ។

### ម៉ូដែល reasoning ស៊េរី O (o1, o3-mini, o3, o4-mini)

ម៉ូដែលស៊េរី O មានលក្ខខណ្ឌកំណត់ប៉ារ៉ាម៉ែត្រពិសេស។ នៅពេលផ្ទេរកម្មវិធីដែលកំណត់គោលដៅលើម៉ូដែលស៊េរី O៖

- **`temperature`**: ត្រូវតែជា `1` (ឬលុបចេញ)។ ម៉ូដែលស៊េរី O មិនទទួលយកតម្លៃផ្សេងទៀតទេ។
- **`max_completion_tokens` → `max_output_tokens`**: កម្មវិធីដែលប្រើ `max_completion_tokens` ជាក់លាក់របស់ Azure ត្រូវប្តូរទៅជា `max_output_tokens`។ កំណត់តម្លៃខ្ពស់ (4096+) ពីព្រោះ tokens សម្រាប់ reasoning ត្រូវបានរាប់បញ្ចូលក្នុងដែនកំណត់។
- **`reasoning_effort`**: ប្រសិនបើកម្មវិធីប្រើ `reasoning_effort` (ទាប/មធ្យម/ខ្ពស់)សូមរក្សាទុកវា — Responses API គាំទ្រប៉ារ៉ាម៉ែត្រនេះសម្រាប់ម៉ូដែលស៊េរី O។
- **ឥរិយាបថនៃការផ្សាយទិន្នន័យ**: ម៉ូដែលស៊េរី O អាចផ្ទុកលទ្ធផលជាបណ្ដោះអាសន្ន រហូតដល់ការវែកញែកបញ្ចប់ មុននឹងបញ្ចេញព្រឹត្តិការណ៍ text delta។ ការផ្សាយទិន្នន័យនៅតែដំណើរការ ប៉ុន្តែ `response.output_text.delta` ដំបូងអាចមកដល់យឺតជាងម៉ូដែល GPT។
- **`top_p`**: មិនគាំទ្រលើម៉ូដែលស៊េរី O ទេ — ដកចេញប្រសិនបើមាន។
- **ការប្រើឧបករណ៍**: ម៉ូដែលស៊េរី O គាំទ្រឧបករណ៍តាមរយៈ Responses API ដូចម៉ូដែល GPT ដែរ ប៉ុន្តែគុណភាពនៃការសម្របសម្រួលការហៅឧបករណ៍ប្រែប្រួលទៅតាមម៉ូដែល។

**សកម្មភាព — ផ្តល់ដំបូន្មានអំពីម៉ូដែលជាមុន**: ក្នុងដំណាក់កាលស្កេន សូមពិនិត្យថាកម្មវិធីកំណត់គោលដៅលើម៉ូដែលណា (ឈ្មោះ deployment, env vars, config)។ ប្រសិនបើម៉ូដែលនោះចាស់ជាង `gpt-4.1` (មិនមែន gpt-4.1+)សូមប្រាប់អ្នកប្រើជាមុនថា៖
- ការផ្ទេរនឹងដំណើរការសម្រាប់អត្ថបទធម្មតា ការជជែក ការផ្សាយទិន្នន័យ និងឧបករណ៍នៅលើម៉ូដែលបច្ចុប្បន្នរបស់ពួកគេ។
- ម៉ូដែលថ្មីៗ (`gpt-5.1`, `gpt-5.2`) ផ្តល់ការសម្របសម្រួលឧបករណ៍កាន់តែប្រសើរ ការអនុវត្ត structured output ការវែកញែក និងភាពមាននៅទូទាំងតំបន់។
- ពួកគេគួរពិចារណាដំឡើងកំណែ deployment នៅពេលរួចរាល់ — វាមិនមែនជាឧបសគ្គចំពោះការផ្ទេរទេ។

កុំរារាំង ឬបដិសេធការផ្ទេរដោយផ្អែកលើកំណែម៉ូដែល។ ដំបូន្មាននេះគ្រាន់តែផ្តល់ព័ត៌មានប៉ុណ្ណោះ។

### GitHub Models មិនគាំទ្រ Responses API ទេ

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) មិនគាំទ្រ Responses API ទេ.**

ប្រសិនបើមូលដ្ឋានកូដមានផ្លូវកូដ GitHub Models (ស្វែងរក `base_url` ដែលចង្អុលទៅ `models.github.ai` ឬ `models.inference.ai.azure.com`), **ដកវាចេញទាំងស្រុង** ក្នុងអំឡុងពេលផ្ទេរ។ Responses API ត្រូវការ Azure OpenAI, OpenAI ឬ endpoint មូលដ្ឋានដែលឆបគ្នា (ឧ. Ollama ដែលគាំទ្រ Responses).

សកម្មភាពក្នុងអំឡុងពេលស្កេន៖
- សម្គាល់ផ្លូវកូដ GitHub Models ណាមួយ ដើម្បីដកចេញ។

---

## ការផ្ទេរក្របខណ្ឌ

កម្មវិធីជាច្រើនប្រើក្របខណ្ឌកម្រិតខ្ពស់ដែលបង្កើតលើ OpenAI។ នៅពេលផ្ទេរកម្មវិធីទាំងនេះ API របស់ក្របខណ្ឌផ្ទាល់ក៏ផ្លាស់ប្តូរដែរ — មិនមែនតែការហៅ OpenAI ដែលស្ថិតនៅពីក្រោមនោះទេ។

### Microsoft Agent Framework (MAF)

**ពិនិត្យកំណែ MAF របស់អ្នកជាមុន** — ការផ្ទេរអាស្រ័យលើថាតើអ្នកប្រើ MAF 1.0.0+ ឬកំណែបែតាមុន 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ប្រើ Responses API រួចហើយ** — មិនចាំបាច់ផ្ទេរទេ។ ប្រសិនបើមូលដ្ឋានកូដប្រើ `OpenAIChatCompletionClient` (ចាស់ ដែលប្រើ `chat.completions.create`)សូមជំនួសវាដោយ `OpenAIChatClient`.

| មុន | ក្រោយ |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

ដើម្បីពិនិត្យកំណែរបស់អ្នក៖ `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF មុន 1.0.0 (កំណែបែតា/កំណែ rc)

នៅក្នុង MAF មុន 1.0.0, `OpenAIChatClient` ប្រើ Chat Completions។ ដំឡើងកំណែទៅ `agent-framework-openai>=1.0.0` ដែល `OpenAIChatClient` ប្រើ Responses API ជាលំនាំដើម។

មិនចាំបាច់ផ្លាស់ប្តូរអ្វីផ្សេងទៀតទេ — `Agent` និង API ឧបករណ៍នៅតែដដែល។

### LangChain (`langchain-openai`)

បន្ថែម `use_responses_api=True` ទៅក្នុង `ChatOpenAI()`។ ក៏ត្រូវធ្វើបច្ចុប្បន្នភាពការចូលប្រើ response ពី `.content` ទៅជា `.text`.

| មុន | ក្រោយ |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

សម្រាប់ឧទាហរណ៍កូដមុន/ក្រោយពេញលេញ សូមមើល [cheat-sheet.md](./references/cheat-sheet.md).

---

## ការណែនាំអំពីការផ្ទេរផ្នែក Frontend

> **Responses API គឺជាការងារផ្នែក server.** ផ្ទេរ backend Python របស់អ្នក; កិច្ចសន្យា HTTP របស់ frontend គួរតែនៅដដែល លើកលែងតែ backend របស់អ្នកគ្រាន់តែបញ្ជូនបន្តប៉ុណ្ណោះ — ក្នុងករណីនោះ សូមពិចារណាប្រើទម្រង់សំណើ Responses ដើម្បីលុបស្រទាប់បកប្រែចេញ។ ប្រសិនបើ frontend ហៅ OpenAI ដោយផ្ទាល់ដោយប្រើ client-side key សូមផ្លាស់ទីការហៅទាំងនោះទៅ backend ជាមុន។

### `@microsoft/ai-chat-protocol` ការលែងប្រើ

កញ្ចប់ `@microsoft/ai-chat-protocol` npm ត្រូវបានលែងប្រើ ហើយគួរជំនួសដោយ [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)។ ប្រសិនបើអ្នកជួបវានៅក្នុង frontend៖

1. ជំនួសស្លាកស្គ្រីប CDN៖
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. ដក `AIChatProtocolClient` ការបង្កើត instance (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. ជំនួស `client.getStreamedCompletion(messages)` ដោយ `fetch()` ការហៅទៅកាន់ endpoint ផ្សាយទិន្នន័យរបស់ backend ដោយផ្ទាល់។
4. ជំនួស `for await (const response of result)` ដោយ `for await (const chunk of readNDJSONStream(response.body))`.
5. ធ្វើបច្ចុប្បន្នភាពការចូលប្រើ property ពី `response.delta.content` / `response.error` ទៅជា `chunk.delta.content` / `chunk.error`.

---

## គោលដៅ

- រាយបញ្ជីទីតាំងហៅទាំងអស់នៅក្នុង Python ដែលប្រើ Chat Completions ឬ Completions ចាស់ៗជាមួយ Azure OpenAI។
- ស្នើផែនការផ្ទេរ និងលំដាប់អនុវត្តសម្រាប់មូលដ្ឋានកូដ Python។
- អនុវត្តការកែប្រែតិចតួច និងមានសុវត្ថិភាព ដើម្បីប្តូរទៅ Responses API។
- ធ្វើបច្ចុប្បន្នភាពអ្នកហៅឱ្យប្រើ schema លទ្ធផល Responses; កុំប្រើ wrapper សម្រាប់ភាពឆបគ្នាថយក្រោយ។
- ដំណើរការតេស្ត/និង lints; កែបញ្ហាតូចតាចដែលបង្កឡើងដោយការផ្ទេរ។
- រៀបចំសំណុំការផ្លាស់ប្តូរតូចៗដែលងាយពិនិត្យ និងផ្តល់សេចក្តីសង្ខេបចុងក្រោយជាមួយ diffs (កុំ commit).

---

## វិធានការការពារ

- កែប្រែតែឯកសារនៅក្នុង git workspace ប៉ុណ្ណោះ។ កុំសរសេរនៅខាងក្រៅវា។
- កុំរក្សា shims សម្រាប់ភាពឆបគ្នាថយក្រោយ; ផ្ទេរកូដទៅតាមទម្រង់ API ថ្មី។
- កុំទុក/មតិយោបល់បណ្តោះអាសន្នសម្រាប់ការផ្លាស់ប្តូរ ឬឯកសារបម្រុងទុក។
- រក្សាឥរិយាបថនៃការផ្សាយទិន្នន័យ ប្រសិនបើធ្លាប់ប្រើ; បើមិនដូច្នោះទេ ប្រើការមិនផ្សាយទិន្នន័យ។
- ស្នើសុំការអនុម័តមុនពេលដំណើរការពាក្យបញ្ជា ឬហៅបណ្តាញ ប្រសិនបើស្ថិតក្នុងរបៀបត្រូវការការអនុម័ត។
- កុំដំណើរការ `git add`/`git commit`/`git push`; ធ្វើតែការកែប្រែក្នុង working tree ប៉ុណ្ណោះ។

---

## ជំហានទី 0៖ ការផ្ទេរ Azure OpenAI Client (តម្រូវការជាមុន)

ប្រសិនបើមូលដ្ឋានកូដប្រើ `AzureOpenAI` ឬ `AsyncAzureOpenAI` constructors សូមផ្ទេរទៅ constructors ស្តង់ដារ `OpenAI` / `AsyncOpenAI` ជាមុនសិន។ constructors ជាក់លាក់របស់ Azure ត្រូវបានលែងប្រើនៅក្នុង `openai>=1.108.1`.

### ហេតុអ្វីប្រើផ្លូវ API v1?

endpoint ថ្មី `/openai/v1` ប្រើ `OpenAI()` client ស្តង់ដារជំនួស `AzureOpenAI()`ហើយមិនត្រូវការ `api_version` ប៉ារ៉ាម៉ែត្រទេ ព្រមទាំងដំណើរការដូចគ្នាបេះបិទរវាង OpenAI និង Azure OpenAI។ កូដ client ដូចគ្នានេះអាចប្រើបានយូរអង្វែង — មិនចាំបាច់គ្រប់គ្រងកំណែទេ។

### ការផ្លាស់ប្តូរសំខាន់ៗ

| មុន | ក្រោយ |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | ដកចេញទាំងស្រុង |

### បញ្ជីត្រួតពិនិត្យសម្អាត

- ដក `api_version` argument ចេញពីការបង្កើត client។
- ដក `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` environment variables ចេញពី `.env`, app settings និង Bicep/ឯកសារ infra។
- ប្តូរឈ្មោះ `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` នៅក្នុង `.env`, app settings, Bicep/infra និង test fixtures (តាមអនុសញ្ញាស្តង់ដាររបស់ Azure Identity SDK).
- ត្រូវប្រាកដថា `openai>=1.108.1` នៅក្នុង `requirements.txt` ឬ `pyproject.toml`.

### ការផ្លាស់ប្តូរ environment variables

| env var ចាស់ | សកម្មភាព | កំណត់ចំណាំ |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **ដកចេញ** | មិន `api_version` ចាំបាច់ទេជាមួយ endpoint v1 |
| `AZURE_OPENAI_API_VERSION` | **ដកចេញ** | ដូចខាងលើ |
| `AZURE_OPENAI_CLIENT_ID` | **ប្តូរឈ្មោះ** → `AZURE_CLIENT_ID` | តាមអនុសញ្ញាស្តង់ដាររបស់ Azure Identity SDK សម្រាប់ `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **រក្សាទុក** | នៅតែចាំបាច់សម្រាប់ការបង្កើត `base_url` construction |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **រក្សាទុក** | ប្រើជា `model` param នៅក្នុង `responses.create` |
| `AZURE_OPENAI_API_KEY` | **រក្សាទុក** | ប្រើជា `api_key` សម្រាប់ការផ្ទៀងផ្ទាត់ដោយប្រើ key |

សម្រាប់ឧទាហរណ៍កូដរៀបចំ client (sync, async, EntraID, API key, multi-tenant)សូមមើល [cheat-sheet.md](./references/cheat-sheet.md).

---

## ជំហានទី 1៖ រកឃើញទីតាំងហៅចាស់ៗ

ដំណើរការ [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) ស្គ្រីប ដើម្បីស្វែងរកទីតាំងហៅទាំងអស់ដែលត្រូវផ្ទេរ៖

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

ឬដំណើរការការស្វែងរកទាំងនេះដោយដៃ — លទ្ធផលដែលត្រូវគ្នាទាំងអស់គឺជាគោលដៅសម្រាប់ការផ្ទេរ៖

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

### វិធីសម្គាល់ (រកឃើញ និងសរសេរឡើងវិញ)

- **Chat Completions client**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure client constructors**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **ឧបករណ៍**: បម្លែងនិយមន័យឧបករណ៍ function-calling ពីទម្រង់ nested (`{"type": "function", "function": {"name": ...}}`) ទៅជាទម្រង់ Responses រាបស្មើ (`{"type": "function", "name": ...}`); ប្រើ `tool_choice`; ត្រឡប់លទ្ធផលឧបករណ៍ជា `{"type": "function_call_output", "call_id": ..., "output": ...}` items (មិនមែនជា `{"role": "tool", ...}`).
- **ការហៅឧបករណ៍ទៅមក**: នៅពេលម៉ូដែលត្រឡប់ការហៅមុខងារ សូមបន្ថែម `response.output` ធាតុទៅក្នុងការសន្ទនា (មិនមែនជា `{"role": "assistant", "tool_calls": [...]}` dict)បន្ទាប់មកបន្ថែម `function_call_output` ធាតុសម្រាប់លទ្ធផលនីមួយៗ។
- **ឧទាហរណ៍ឧបករណ៍បែប few-shot**: ប្រសិនបើការសន្ទនាមានឧទាហរណ៍ការហៅឧបករណ៍ដែលបានកំណត់ជាមុន សូមបម្លែងវាទៅជា `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` ធាតុ។ ID ត្រូវចាប់ផ្តើមដោយ `fc_`.
- **`pydantic_function_tool()`**: helper នេះនៅតែបង្កើតទម្រង់ nested ចាស់ ហើយវា **មិនឆបគ្នា** ជាមួយ `responses.create()`។ សូមជំនួសដោយនិយមន័យឧបករណ៍ដោយដៃ ឬ wrapper សម្រាប់បំប្លែងទៅជាទម្រង់រាបស្មើ។
- **ច្រើនវេន**: រក្សាប្រវត្តិការសន្ទនានៅក្នុងកម្មវិធី; បញ្ជូនវេនមុនៗតាមរយៈ `input` ធាតុ។
- **ការធ្វើទ្រង់ទ្រាយ**: ជំនួស `response_format` នៅកម្រិតកំពូលរបស់ Chat ដោយ `text.format` នៅក្នុង Responses។ ទម្រង់ស្តង់ដារ៖ `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **ធាតុខ្លឹមសារ**: ជំនួស Chat `content[].type: "text"` ដោយ Responses `content[].type: "input_text"` សម្រាប់វេន/របស់អ្នកប្រើប្រាស់ និងប្រព័ន្ធ។
- **ធាតុខ្លឹមសាររូបភាព**: ជំនួស Chat `content[].type: "image_url"` ដោយ Responses `content[].type: "input_image"`។ `image_url` វាល `{"url": "..."}` ពីវត្ថុ nested/ទៅជាខ្សែអក្សររាបស្មើ។ សូមមើលសន្លឹកជំនួយសម្រាប់ឧទាហរណ៍មុន និង
- **ក្រោយ។**: **កម្រិតការគិត `reasoning` សូមបម្លែងតែប្រសិនបើវាមានរួចហើយនៅក្នុងកូដដើម**.
- **ការដោះស្រាយកំហុសតម្រងមាតិកា**: រចនាសម្ព័ន្ធតួខ្លឹមសារកំហុសបានផ្លាស់ប្តូរ។ Chat Completions ប្រើ `error.body["innererror"]["content_filter_result"]` (ឯកវចនៈ); Responses API ប្រើ `error.body["content_filters"][0]["content_filter_results"]` (ពហុវចនៈ នៅក្នុងអារេមួយ)។ កូដដែលចូលប្រើ `innererror` នឹងបង្កកំហុស `KeyError`។ កែសម្រួលឱ្យប្រើផ្លូវថ្មី។
- **ការហៅ HTTP ដោយផ្ទាល់**: ប្រសិនបើកម្មវិធីហៅ Azure OpenAI REST API ដោយផ្ទាល់ (តាមរយៈ `requests`, `httpx`ជាដើម។) ដោយប្រើ `/openai/deployments/{name}/chat/completions?api-version=...`សូមកែសម្រួលទៅជា `/openai/v1/responses`។ តួខ្លឹមសារសំណើផ្លាស់ប្តូរ៖ `messages` → `input`បន្ថែម `max_output_tokens` និង `store: false`ដកចេញ `api-version` ប៉ារ៉ាម៉ែត្រ query។ តួខ្លឹមសារឆ្លើយតបផ្លាស់ប្តូរ៖ `choices[0].message.content` → `output[0].content[0].text` (ចំណាំ៖ `output_text` ជា property ជំនួយរបស់ SDK ដែលមិនមាននៅក្នុង JSON របស់ REST ឆៅទេ).

---

## ជំហានទី ២៖ អនុវត្តការផ្លាស់ប្តូរ

### កំណត់ចំណាំអំពីការផ្លាស់ប្តូរ (Chat Completions → Responses)

- **ហេតុអ្វីត្រូវផ្លាស់ប្តូរ**: Responses ជា API បង្រួបបង្រួមសម្រាប់អត្ថបទ ឧបករណ៍ និងការបញ្ជូនជាបន្តបន្ទាប់; Chat Completions ជាប្រព័ន្ធចាស់។ ជាមួយ GPT-5 តម្រូវឱ្យប្រើ Responses ដើម្បីទទួលបានប្រសិទ្ធភាពល្អបំផុត។
- **HTTP**: endpoint របស់ Azure ប្តូរពី `/openai/deployments/{name}/chat/completions` ទៅជា `/openai/v1/responses`.
- **វាល**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` នៅតែដដែល។
- **ការធ្វើទ្រង់ទ្រាយ**: `response_format` → `text.format` ជាមួយវត្ថុដែលមានទម្រង់ត្រឹមត្រូវ។
- **ធាតុខ្លឹមសារ**: ជំនួស Chat `content[].type: "text"` ដោយ Responses `content[].type: "input_text"` សម្រាប់វេន/ប្រព័ន្ធ និងអ្នកប្រើប្រាស់។
- **ធាតុខ្លឹមសាររូបភាព**: ជំនួស Chat `content[].type: "image_url"` ដោយ Responses `content[].type: "input_image"`។ បម្លែងវាល `image_url` ពី `{"image_url": {"url": "..."}}` ទៅជា `{"image_url": "..."}` (ខ្សែអក្សរធម្មតា — ជា URL HTTPS ឬជា `data:image/...;base64,...` URI ទិន្នន័យ).

### ឯកសារយោងផ្គូផ្គងប៉ារ៉ាម៉ែត្រ

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (អារេនៃធាតុ) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (វត្ថុ) |
| `temperature` | `temperature` (មិនផ្លាស់ប្តូរ) |
| `stop` | `stop` (មិនផ្លាស់ប្តូរ) |
| `frequency_penalty` | `frequency_penalty` (មិនផ្លាស់ប្តូរ) |
| `presence_penalty` | `presence_penalty` (មិនផ្លាស់ប្តូរ) |
| `tools` / ការហៅមុខងារ | `tools` (មិនផ្លាស់ប្តូរ) |
| `seed` | **ដកចេញ** (មិនគាំទ្រ) |
| `store` | `store` (កំណត់ទៅជា `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (ខ្សែអក្សររាបស្មើ) |

សម្រាប់ឧទាហរណ៍កូដមុន និង/ក្រោយទាំងស្រុង សូមមើល [cheat-sheet.md](./references/cheat-sheet.md).

សម្រាប់ការផ្លាស់ប្តូរហេដ្ឋារចនាសម្ព័ន្ធតេស្ត (mocks, snapshots និង assertions)សូមមើល [test-migration.md](./references/test-migration.md).

សម្រាប់ដោះស្រាយបញ្ហាកំហុស និងចំណុចគួរប្រុងប្រយ័ត្ន សូមមើល [troubleshooting.md](./references/troubleshooting.md).

---

## ការរក្សាទុកទិន្នន័យ និងស្ថានភាព

- កំណត់ `store: false` លើសំណើ Responses ទាំងអស់។
- កុំពឹងផ្អែកលើ ID សារមុនៗ ឬបរិបទដែលរក្សាទុកនៅលើម៉ាស៊ីនមេ; រក្សាការគ្រប់គ្រងស្ថានភាពនៅផ្នែក client និងកាត់បន្ថយ metadata ឱ្យតិចបំផុត។

---

## លក្ខខណ្ឌទទួលយក

### លក្ខខណ្ឌត្រួតពិនិត្យកម្រិតកូដ (ទាំងអស់ត្រូវឆ្លងកាត់)

- [ ] គ្មានការផ្គូផ្គងសម្រាប់ `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` នៅក្នុងឯកសារដែលបានបម្លែង។
- [ ] គ្មានការផ្គូផ្គងសម្រាប់ `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — constructor ទាំងអស់ប្រើ `OpenAI`/`AsyncOpenAI` ជាមួយ endpoint v1។
- [ ] គ្មានការផ្គូផ្គងសម្រាប់ `rg "models\.github\.ai|models\.inference\.ai\.azure"` — បានដកផ្លូវកូដ GitHub Models ចេញ។
- [ ] គ្មានការផ្គូផ្គងសម្រាប់ `rg "OpenAIChatCompletionClient"` — កូដ MAF 1.0.0+ ប្រើ `OpenAIChatClient` (ដែលប្រើ Responses API)។ សម្រាប់កំណែមុន 1.0.0 សូមដំឡើងកំណែទៅ `agent-framework-openai>=1.0.0`.
- [ ] ការហៅទាំងអស់ `ChatOpenAI(...)` មាន `use_responses_api=True`.
- [ ] គ្មានការផ្គូផ្គងសម្រាប់ `rg "choices\[0\]"` — ការចូលប្រើការឆ្លើយតបទាំងអស់ប្រើ `resp.output_text` ឬ schema លទ្ធផលរបស់ Responses។
- [ ] មិនមាន `response_format` នៅកម្រិតកំពូលទេ; លទ្ធផលមានរចនាសម្ព័ន្ធទាំងអស់ប្រើ `text={"format": {...}}`.
- [ ] `openai>=1.108.1` និង `azure-identity` នៅក្នុង `requirements.txt` ឬ `pyproject.toml`; បានដំឡើង dependencies ឡើងវិញ។
- [ ] `store=False` កំណត់លើរាល់ការហៅ `responses.create` ។
- [ ] មិនមាន `api_version` នៅក្នុងការបង្កើត client ទេ; `AZURE_OPENAI_API_VERSION` បានដកចេញពីឯកសារបរិស្ថាន និងហេដ្ឋារចនាសម្ព័ន្ធ។

### លក្ខខណ្ឌត្រួតពិនិត្យហេដ្ឋារចនាសម្ព័ន្ធតេស្ត (ទាំងអស់ត្រូវឆ្លងកាត់)

- [ ] គ្មានការផ្គូផ្គងសម្រាប់ `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] គ្មានការផ្គូផ្គងសម្រាប់ `rg "_azure_ad_token_provider" tests/` — បានធ្វើបច្ចុប្បន្នភាព assertions ដើម្បីពិនិត្យ `isinstance(client, AsyncOpenAI)` ឬ `base_url`.
- [ ] គ្មានការផ្គូផ្គងសម្រាប់ `rg "prompt_filter_results|content_filter_results" tests/` — បានដក mocks តម្រងជាក់លាក់របស់ Azure ចេញ។
- [ ] ឯកសារ mock ប្រើ `kwargs.get("input")` មិនប្រើ `kwargs.get("messages")`.
- [ ] Snapshot / បានធ្វើបច្ចុប្បន្នភាព golden files ទៅជាទម្រង់ streaming របស់ Responses (គ្មាន `choices[0]`, `function_call`, `logprobs`ជាដើម។).
- [ ] `pytest` ឆ្លងកាត់ដោយគ្មានបរាជ័យ បន្ទាប់ពីធ្វើបច្ចុប្បន្នភាពតេស្តទាំងអស់។

### លក្ខខណ្ឌផ្ទៀងផ្ទាត់ឥរិយាបថ (ផ្ទៀងផ្ទាត់ដោយដៃ ឬតាមរយៈ test harness)

- [ ] **ការបំពេញមូលដ្ឋាន**: មិនមែនជាបន្តបន្ទាប់ `responses.create` ត្រឡប់លទ្ធផលមិនទទេ `output_text`.
- [ ] **ភាពស្របគ្នានៃការបញ្ជូនជាបន្តបន្ទាប់**: ប្រសិនបើកូដដើមប្រើការបញ្ជូនជាបន្តបន្ទាប់ កូដដែលបានបម្លែងក៏បញ្ជូនជាបន្តបន្ទាប់ និងបង្កើត `response.output_text.delta` events ដែលមាន deltas មិនទទេ។
- [ ] **លទ្ធផលមានរចនាសម្ព័ន្ធ**: ប្រសិនបើប្រើ `text.format` ជាមួយ `json_schema`, `json.loads(resp.output_text)` ដំណើរការជោគជ័យ និងត្រូវគ្នានឹង schema។
- [ ] **រង្វិលជុំការហៅឧបករណ៍**: ប្រសិនបើប្រើឧបករណ៍ ម៉ូដែលចេញការហៅឧបករណ៍ កម្មវិធីប្រតិបត្តិវា ហើយសំណើបន្តត្រឡប់ `output_text` (គ្មានរង្វិលជុំគ្មានទីបញ្ចប់).
- [ ] **ភាពស្របគ្នានៃ Async**: ប្រសិនបើ `AsyncAzureOpenAI` ត្រូវបានប្រើ `AsyncOpenAI` ដំណើរការសមមូលជាមួយ `await`.
- [ ] **អត្រាកំហុស**: គ្មានកំហុស 400 ថ្មី ឬ/401/កំហុស 404 បើប្រៀបធៀបនឹងកម្រិតគោលមុនការផ្លាស់ប្តូរ។

### លទ្ធផលប្រគល់ជូន

- សេចក្តីសង្ខេបមានឯកសារដែលបានកែសម្រួល ចំនួនទីតាំងហៅប្រព័ន្ធចាស់មុន និង/ក្រោយ ព្រមទាំងជំហានបន្ទាប់។
- ការផ្លាស់ប្តូរមានតែការកែសម្រួលនៅក្នុង working tree ប៉ុណ្ណោះ (មិនមាន commit ទេ).

---

## តម្រូវការកំណែ SDK

| កញ្ចប់ | កំណែអប្បបរមា |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | ចុងក្រោយបំផុត (សម្រាប់ការផ្ទៀងផ្ទាត់ EntraID) |

---

## ឯកសារយោង

- [សន្លឹកជំនួយ — snippet កូដទាំងអស់](./references/cheat-sheet.md)
- [ការផ្លាស់ប្តូរតេស្ត — mocks, snapshots និង assertions](./references/test-migration.md)
- [ការដោះស្រាយបញ្ហា — កំហុស តារាងហានិភ័យ និងចំណុចគួរប្រុងប្រយ័ត្ន](./references/troubleshooting.md)
- [detect_legacy.py — កម្មវិធីស្កេនស្វ័យប្រវត្តិ](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [ឯកសារ Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [វដ្តជីវិតកំណែ Azure OpenAI API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [ឯកសារយោង OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->