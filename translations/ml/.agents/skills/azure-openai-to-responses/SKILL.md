---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions-ൽ നിന്ന് Responses API-യിലേക്ക് Python ആപ്പുകൾ മൈഗ്രേറ്റ് ചെയ്യുക

> **ആധികാരിക മാർഗ്ഗനിർദ്ദേശം — കൃത്യമായി പാലിക്കുക**
>
> Azure OpenAI Chat Completions ഉപയോഗിക്കുന്ന Python കോഡ്ബേസുകളെ
> ഏകീകൃത Responses API-യിലേക്ക് ഈ സ്കിൽ മൈഗ്രേറ്റ് ചെയ്യുന്നു. ഈ നിർദ്ദേശങ്ങൾ കൃത്യമായി പാലിക്കുക.
> പാരാമീറ്റർ മാപ്പിംഗുകൾ സ്വമേധയാ ഊഹിക്കുകയോ API രൂപങ്ങൾ കെട്ടിച്ചമയ്ക്കുകയോ ചെയ്യരുത്.

---

## സജീവമാകുന്ന സാഹചര്യങ്ങൾ

ഉപയോക്താവ് താഴെപ്പറയുന്നവ ആഗ്രഹിക്കുമ്പോൾ ഈ സ്കിൽ സജീവമാക്കുക:
- Azure OpenAI-യിലെ Chat Completions-ൽ നിന്ന് Responses API-യിലേക്ക് Python ആപ്പ് മൈഗ്രേറ്റ് ചെയ്യുക
- Azure OpenAI-നെതിരെ ഏറ്റവും പുതിയ API രൂപം ഉപയോഗിക്കുന്നവിധം Python OpenAI SDK ഉപയോഗം നവീകരിക്കുക
- Azure-ൽ Responses ആവശ്യമായ GPT-5-ഓ അതിനുശേഷമുള്ള മോഡലുകൾക്കായി Python കോഡ് തയ്യാറാക്കുക
- ഇതിൽ നിന്ന് മാറുക `AzureOpenAI`/`AsyncAzureOpenAI` സ്റ്റാൻഡേർഡ് ഉപയോഗിക്കുക `OpenAI`/`AsyncOpenAI` v1 എൻഡ്‌പോയിന്റുള്ള ക്ലയന്റ്
- ഇതുമായി ബന്ധപ്പെട്ട ഒഴിവാക്കൽ മുന്നറിയിപ്പുകൾ പരിഹരിക്കുക `AzureOpenAI` കൺസ്ട്രക്ടറുകൾ അല്ലെങ്കിൽ `api_version`

---

## ⚠️ മോഡൽ അനുയോജ്യത — ആദ്യം പരിശോധിക്കുക

> **മൈഗ്രേറ്റ് ചെയ്യുന്നതിനു മുമ്പ്, നിങ്ങളുടെ Azure OpenAI ഡിപ്ലോയ്‌മെന്റ് Responses API പിന്തുണയ്ക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക.**

### 1. നിങ്ങളുടെ ഡിപ്ലോയ്‌മെന്റിന്റെ അടിസ്ഥാന പരിശോധന നടത്തുക (ഏറ്റവും വേഗമുള്ളത്)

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

> **ശ്രദ്ധിക്കുക**: `max_output_tokens` ഇതിന് കുറഞ്ഞത് **16 ആവശ്യമാണ്** Azure OpenAI-യിൽ. 16-ൽ താഴെയുള്ള മൂല്യങ്ങൾ 400 പിശക് നൽകും. അടിസ്ഥാന പരിശോധനകൾക്ക് 50+ ഉപയോഗിക്കുക.

ഇത് 404 നൽകുകയാണെങ്കിൽ, ഡിപ്ലോയ്‌മെന്റിലെ മോഡൽ ഇതുവരെ Responses പിന്തുണയ്ക്കുന്നില്ല — താഴെയുള്ള റഫറൻസ് പരിശോധിക്കുകയോ പിന്തുണയുള്ള മോഡൽ ഉപയോഗിച്ച് വീണ്ടും ഡിപ്ലോയ് ചെയ്യുകയോ ചെയ്യുക.

### 2. നിങ്ങളുടെ മേഖലയിലെ ലഭ്യമായ മോഡലുകൾ പരിശോധിക്കുക (ശുപാർശ ചെയ്യുന്നത്)

നിങ്ങളുടെ നിർദിഷ്ട മേഖലയിൽ Responses API പിന്തുണയുള്ളവ ഏതൊക്കെയെന്ന് കാണാൻ ബിൽറ്റ്-ഇൻ മോഡൽ അനുയോജ്യതാ ഉപകരണം പ്രവർത്തിപ്പിക്കുക:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

ഇത് Azure ARM-ൽ നിന്ന് തത്സമയം വിവരങ്ങൾ ശേഖരിച്ച് അനുയോജ്യതാ പട്ടിക കാണിക്കുന്നു — ഏതൊക്കെ മോഡലുകൾ Responses, ഘടനാബദ്ധ ഔട്ട്‌പുട്ട്, ടൂളുകൾ തുടങ്ങിയവ പിന്തുണയ്ക്കുന്നു. ഫലങ്ങൾ ചുരുക്കാൻ `--filter gpt-5.1,gpt-5.2` ഉപയോഗിക്കുക, അല്ലെങ്കിൽ `--json` സ്ക്രിപ്റ്റിംഗിനായി ഉപയോഗിക്കുക.

### 3. മോഡൽ പിന്തുണയുടെ പൂർണ്ണ റഫറൻസ്

- **തത്സമയ അന്വേഷണം**: `python migrate.py models` (മുകളിൽ കാണുക — മേഖലാനുസൃതം, എപ്പോഴും പുതുക്കിയിരിക്കുന്നത്)
- **ലഭ്യത പരിശോധിക്കുക**: [മോഡലുകളുടെ സംഗ്രഹ പട്ടികയും മേഖലാനുസൃത ലഭ്യതയും](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **ദ്രുതാരംഭവും മാർഗ്ഗനിർദ്ദേശവും**: **https://aka.ms/openai/start**

### ⚠️ പഴയ മോഡലുകളുടെ പരിമിതികൾ

> **മുന്നറിയിപ്പ്**: പഴയ മോഡലുകൾ (ഇവയ്ക്ക് മുമ്പുള്ളവ `gpt-4.1`) എല്ലാ Responses API സവിശേഷതകളും പൂർണ്ണമായി പിന്തുണയ്ക്കണമെന്നില്ല.
>
> പഴയ മോഡലുകളിൽ അറിയപ്പെടുന്ന പരിമിതികൾ:
> - **`reasoning` പാരാമീറ്റർ**: ചിന്തനശേഷിയില്ലാത്ത നിരവധി മോഡലുകളിൽ പിന്തുണയ്ക്കുന്നില്ല. യഥാർത്ഥ കോഡിൽ നേരത്തേ ഉണ്ടായിരുന്നെങ്കിൽ മാത്രം മൈഗ്രേറ്റ് ചെയ്യുക `reasoning` .
> - **`seed` പാരാമീറ്റർ**: Responses API-യിൽ ഒട്ടും പിന്തുണയ്ക്കുന്നില്ല — എല്ലാ അഭ്യർത്ഥനകളിൽ നിന്നും നീക്കം ചെയ്യുക.
> - **ഇതുവഴിയുള്ള ഘടനാബദ്ധ ഔട്ട്‌പുട്ട് `text.format`**: പഴയ മോഡലുകൾ `strict: true` JSON സ്കീമകൾ വിശ്വസനീയമായി പാലിക്കണമെന്നില്ല.
> - **ടൂൾ ഓർക്കസ്‌ട്രേഷൻ**: GPT-5+ ആന്തരിക ചിന്തനത്തിന്റെ ഭാഗമായി ടൂൾ കോൾ ക്രമീകരിക്കുന്നു. Responses ഉപയോഗിക്കുന്ന പഴയ മോഡലുകളും പ്രവർത്തിക്കും, എന്നാൽ ഈ ആഴത്തിലുള്ള ഏകീകരണം അവയ്ക്കില്ല.
> - **താപനില നിയന്ത്രണങ്ങൾ**: ഇതിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യുമ്പോൾ `gpt-5`, താപനില ഒഴിവാക്കുകയോ `1`ആയി സജ്ജമാക്കുകയോ വേണം. പഴയ മോഡലുകൾക്ക് ഇത്തരമൊരു നിയന്ത്രണമില്ല.

### O-സീരീസ് ചിന്തന മോഡലുകൾ (o1, o3-mini, o3, o4-mini)

O-സീരീസ് മോഡലുകൾക്ക് സവിശേഷമായ പാരാമീറ്റർ നിയന്ത്രണങ്ങളുണ്ട്. O-സീരീസ് മോഡലുകളെ ലക്ഷ്യമിടുന്ന ആപ്പുകൾ മൈഗ്രേറ്റ് ചെയ്യുമ്പോൾ:

- **`temperature`**: ഇത് ആയിരിക്കണം `1` (അല്ലെങ്കിൽ ഒഴിവാക്കണം). O-സീരീസ് മോഡലുകൾ മറ്റ് മൂല്യങ്ങൾ സ്വീകരിക്കില്ല.
- **`max_completion_tokens` → `max_output_tokens`**: Azure-നുള്ള പ്രത്യേക `max_completion_tokens` ഉപയോഗിക്കുന്ന ആപ്പുകൾ ഇതിലേക്ക് മാറണം `max_output_tokens`. ഉയർന്ന മൂല്യങ്ങൾ സജ്ജമാക്കുക (4096+) കാരണം ചിന്തന ടോക്കണുകളും പരിധിയിൽ ഉൾപ്പെടുന്നു.
- **`reasoning_effort`**: ആപ്പ് ഉപയോഗിക്കുന്നുവെങ്കിൽ `reasoning_effort` (കുറഞ്ഞത്/ഇടത്തരം/ഉയർന്നത്), അത് നിലനിർത്തുക — O-സീരീസ് മോഡലുകൾക്കായി Responses API ഈ പാരാമീറ്റർ പിന്തുണയ്ക്കുന്നു.
- **സ്ട്രീമിംഗ് പെരുമാറ്റം**: ടെക്സ്റ്റ് ഡെൽറ്റ ഇവന്റുകൾ പുറപ്പെടുവിക്കുന്നതിന് മുമ്പ് ചിന്തനം പൂർത്തിയാകുന്നതുവരെ O-സീരീസ് മോഡലുകൾ ഔട്ട്‌പുട്ട് ബഫർ ചെയ്തേക്കാം. സ്ട്രീമിംഗ് പ്രവർത്തിക്കും, എന്നാൽ ആദ്യ `response.output_text.delta` GPT മോഡലുകളെക്കാൾ കൂടുതൽ വൈകി വന്നേക്കാം.
- **`top_p`**: O-സീരീസിൽ പിന്തുണയ്ക്കുന്നില്ല — ഉണ്ടെങ്കിൽ നീക്കം ചെയ്യുക.
- **ടൂൾ ഉപയോഗം**: O-സീരീസ് മോഡലുകൾ GPT മോഡലുകളെപ്പോലെ Responses API വഴി ടൂളുകൾ പിന്തുണയ്ക്കുന്നു, എന്നാൽ ടൂൾ കോൾ ക്രമീകരണത്തിന്റെ ഗുണനിലവാരം മോഡലിനനുസരിച്ച് വ്യത്യാസപ്പെടും.

**നടപടി — മോഡലിനെക്കുറിച്ച് മുൻകൂട്ടി ഉപദേശം നൽകുക**: സ്കാൻ ഘട്ടത്തിൽ, ആപ്പ് ലക്ഷ്യമിടുന്ന മോഡൽ പരിശോധിക്കുക (ഡിപ്ലോയ്‌മെന്റ് പേരുകൾ, എൻവി വേരിയബിളുകൾ, കോൺഫിഗറേഷൻ). മോഡൽ `gpt-4.1` (gpt-4.1+ അല്ലാത്തത്)ആണെങ്കിൽ, ഉപയോക്താവിനോട് മുൻകൂട്ടി പറയുക:
- നിലവിലെ മോഡലിൽ അടിസ്ഥാന ടെക്സ്റ്റ്, ചാറ്റ്, സ്ട്രീമിംഗ്, ടൂളുകൾ എന്നിവയ്ക്കായി മൈഗ്രേഷൻ പ്രവർത്തിക്കും.
- പുതിയ മോഡലുകൾ (`gpt-5.1`, `gpt-5.2`) മികച്ച ടൂൾ ഓർക്കസ്‌ട്രേഷൻ, ഘടനാബദ്ധ ഔട്ട്‌പുട്ട് നടപ്പാക്കൽ, ചിന്തനശേഷി, മേഖലകൾക്കിടയിലെ ലഭ്യത എന്നിവ നൽകുന്നു.
- തയ്യാറാകുമ്പോൾ അവരുടെ ഡിപ്ലോയ്‌മെന്റ് നവീകരിക്കുന്നത് പരിഗണിക്കണം — എന്നാൽ മൈഗ്രേഷനു അത് തടസ്സമല്ല.

മോഡലിന്റെ പതിപ്പ് ചൂണ്ടിക്കാട്ടി മൈഗ്രേഷൻ തടയുകയോ നിരസിക്കുകയോ ചെയ്യരുത്. ഈ ഉപദേശം വിവരാവശ്യത്തിനുള്ളതാണ്.

### GitHub Models Responses API പിന്തുണയ്ക്കുന്നില്ല

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) Responses API പിന്തുണയ്ക്കുന്നില്ല.**

കോഡ്ബേസിൽ GitHub Models കോഡ് പാതയുണ്ടെങ്കിൽ (ഇവയ്ക്കായി തിരയുക `base_url` ഇതിലേക്ക് ചൂണ്ടിക്കാണിക്കുന്നത് `models.github.ai` അല്ലെങ്കിൽ `models.inference.ai.azure.com`), **അത് പൂർണ്ണമായി നീക്കം ചെയ്യുക** മൈഗ്രേഷൻ സമയത്ത്. Responses API-യ്ക്ക് Azure OpenAI, OpenAI, അല്ലെങ്കിൽ അനുയോജ്യമായ ലോക്കൽ എൻഡ്‌പോയിന്റ് ആവശ്യമാണ് (ഉദാ., Responses പിന്തുണയുള്ള Ollama).

സ്കാൻ സമയത്തെ നടപടി:
- നീക്കം ചെയ്യേണ്ട GitHub Models കോഡ് പാതകൾ അടയാളപ്പെടുത്തുക.

---

## ഫ്രെയിംവർക്ക് മൈഗ്രേഷൻ

പല ആപ്പുകളും OpenAI-യുടെ മുകളിൽ ഉയർന്ന തലത്തിലുള്ള ഫ്രെയിംവർക്കുകൾ ഉപയോഗിക്കുന്നു. ഇവ മൈഗ്രേറ്റ് ചെയ്യുമ്പോൾ, അടിസ്ഥാന OpenAI കോൾ മാത്രം മാറ്റുന്നതല്ല, ഫ്രെയിംവർക്കിന്റെ സ്വന്തം API-യും മാറുന്നു.

### Microsoft Agent Framework (MAF)

**ആദ്യം നിങ്ങളുടെ MAF പതിപ്പ് പരിശോധിക്കുക** — നിങ്ങൾ MAF 1.0.0+ ആണോ, 1.0.0-ന് മുമ്പുള്ള ബീറ്റയിലാണോ എന്നതിനെ ആശ്രയിച്ചാണ് മൈഗ്രേഷൻ/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ഇതിനകം Responses API ഉപയോഗിക്കുന്നു** — മൈഗ്രേഷൻ ആവശ്യമില്ല. കോഡ്ബേസ് ലെഗസി `OpenAIChatCompletionClient` (ഉപയോഗിക്കുന്നുവെങ്കിൽ, അത് `chat.completions.create`)ഉപയോഗിക്കുന്നു; പകരം ഇത് ഉപയോഗിക്കുക `OpenAIChatClient`.

| മുമ്പ് | ശേഷം |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

നിങ്ങളുടെ പതിപ്പ് പരിശോധിക്കാൻ: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0-ന് മുമ്പുള്ളത് (ബീറ്റ/rc പതിപ്പുകൾ)

MAF 1.0.0-ന് മുമ്പുള്ള പതിപ്പുകളിൽ, `OpenAIChatClient` Chat Completions ഉപയോഗിച്ചിരുന്നു. ഇതിലേക്ക് നവീകരിക്കുക `agent-framework-openai>=1.0.0` അവിടെ `OpenAIChatClient` സ്ഥിരമായി Responses API ഉപയോഗിക്കുന്നു.

മറ്റ് മാറ്റങ്ങളൊന്നും ആവശ്യമില്ല — `Agent` യും ടൂൾ API-കളും അതേപടി തുടരുന്നു.

### LangChain (`langchain-openai`)

ചേർക്കുക `use_responses_api=True` ഇതിലേക്ക് `ChatOpenAI()`. കൂടാതെ, പ്രതികരണത്തിൽ നിന്ന് ലഭ്യമാക്കുന്നത് മാറ്റുക `.content` ഇതിലേക്ക് `.text`.

| മുമ്പ് | ശേഷം |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

പൂർണ്ണമായ മുമ്പും/ശേഷവുമുള്ള കോഡ് ഉദാഹരണങ്ങൾക്ക് കാണുക [cheat-sheet.md](./references/cheat-sheet.md).

---

## ഫ്രണ്ട്‌എൻഡ് മൈഗ്രേഷൻ മാർഗ്ഗനിർദ്ദേശം

> **Responses API സെർവർ-വശത്തുള്ള കാര്യമാണ്.** നിങ്ങളുടെ Python ബാക്ക്‌എൻഡ് മൈഗ്രേറ്റ് ചെയ്യുക; ബാക്ക്‌എൻഡ് നേർത്ത പാസ്-ത്രൂ മാത്രമല്ലെങ്കിൽ ഫ്രണ്ട്‌എൻഡിന്റെ HTTP കരാർ മാറ്റമില്ലാതെ നിലനിർത്തണം — അങ്ങനെയാണെങ്കിൽ, വിവർത്തന പാളി ഒഴിവാക്കാൻ Responses അഭ്യർത്ഥനാ രൂപം സ്വീകരിക്കുന്നത് പരിഗണിക്കുക. ഫ്രണ്ട്‌എൻഡ് ക്ലയന്റ്-സൈഡ് കീ ഉപയോഗിച്ച് OpenAI-യെ നേരിട്ട് വിളിക്കുന്നുണ്ടെങ്കിൽ, ആദ്യം ആ കോളുകൾ ബാക്ക്‌എൻഡിലേക്ക് മാറ്റുക.

### `@microsoft/ai-chat-protocol` ഒഴിവാക്കൽ

ഈ `@microsoft/ai-chat-protocol` npm പാക്കേജ് ഒഴിവാക്കിയതാണ്; പകരം [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)ഉപയോഗിക്കണം. ഫ്രണ്ട്‌എൻഡിൽ ഇത് കണ്ടാൽ:

1. CDN സ്ക്രിപ്റ്റ് ടാഗ് മാറ്റുക:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. നീക്കം ചെയ്യുക `AIChatProtocolClient` ഇൻസ്റ്റൻഷിയേഷൻ (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. ഇത് മാറ്റുക `client.getStreamedCompletion(messages)` നേരിട്ടുള്ള `fetch()` ബാക്ക്‌എൻഡ് സ്ട്രീമിംഗ് എൻഡ്‌പോയിന്റിലേക്കുള്ള കോൾ ഉപയോഗിച്ച്.
4. ഇത് മാറ്റുക `for await (const response of result)` ഇതുപയോഗിച്ച് `for await (const chunk of readNDJSONStream(response.body))`.
5. പ്രോപ്പർട്ടി ആക്സസ് ഇതിൽ നിന്ന് മാറ്റുക `response.delta.content` / `response.error` ഇതിലേക്ക് `chunk.delta.content` / `chunk.error`.

---

## ലക്ഷ്യങ്ങൾ

- Azure OpenAI-നെതിരെ Chat Completions അല്ലെങ്കിൽ ലെഗസി Completions ഉപയോഗിക്കുന്ന എല്ലാ Python കോൾ സൈറ്റുകളും കണ്ടെത്തുക.
- Python കോഡ്ബേസിനായുള്ള മൈഗ്രേഷൻ പദ്ധതിയും ക്രമവും നിർദ്ദേശിക്കുക.
- Responses API-യിലേക്ക് മാറാൻ സുരക്ഷിതവും കുറഞ്ഞതുമായ തിരുത്തലുകൾ പ്രയോഗിക്കുക.
- Responses ഔട്ട്‌പുട്ട് സ്കീമ ഉപയോഗിക്കുന്നവിധം കോളർമാരെ പുതുക്കുക; പിന്നോട്ടുള്ള അനുയോജ്യതാ റാപ്പറുകൾ വേണ്ട.
- ടെസ്റ്റുകളും/ലിന്റുകളും പ്രവർത്തിപ്പിക്കുക; മൈഗ്രേഷൻ മൂലം ഉണ്ടായ ലഘു തകരാറുകൾ പരിഹരിക്കുക.
- ചെറുതും അവലോകനം ചെയ്യാൻ എളുപ്പവുമായ മാറ്റസമുച്ചയങ്ങൾ തയ്യാറാക്കി, ഡിഫുകളോടുകൂടിയ അന്തിമ സംഗ്രഹം നൽകുക (കമ്മിറ്റ് ചെയ്യരുത്).

---

## പരിധികൾ

- Git വർക്ക്‌സ്‌പെയ്‌സിനുള്ളിലെ ഫയലുകൾ മാത്രം മാറ്റുക. പുറത്തൊന്നും എഴുതരുത്.
- പിന്നോട്ടുള്ള അനുയോജ്യതയ്ക്കുള്ള ഷിമുകൾ നിലനിർത്തരുത്; കോഡ് പുതിയ API രൂപത്തിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യുക.
- കാലഹരണപ്പെട്ടതിന്റെ അവശിഷ്ടങ്ങൾ/കുറിപ്പുകളോ ബാക്കപ്പ് ഫയലുകളോ ശേഷിപ്പിക്കരുത്.
- മുമ്പ് സ്ട്രീമിംഗ് ഉപയോഗിച്ചിരുന്നെങ്കിൽ അതിന്റെ പെരുമാറ്റം നിലനിർത്തുക; അല്ലെങ്കിൽ നോൺ-സ്ട്രീമിംഗ് ഉപയോഗിക്കുക.
- അംഗീകാര മോഡിലാണെങ്കിൽ കമാൻഡുകളോ നെറ്റ്‌വർക്ക് കോളുകളോ പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് അനുമതി ചോദിക്കുക.
- പ്രവർത്തിപ്പിക്കരുത് `git add`/`git commit`/`git push`; വർക്ക്‌ട്രീയിലെ തിരുത്തലുകൾ മാത്രം സൃഷ്ടിക്കുക.

---

## ഘട്ടം 0: Azure OpenAI ക്ലയന്റ് മൈഗ്രേഷൻ (മുൻവ്യവസ്ഥ)

കോഡ്ബേസ് ഉപയോഗിക്കുന്നുവെങ്കിൽ `AzureOpenAI` അല്ലെങ്കിൽ `AsyncAzureOpenAI` കൺസ്ട്രക്ടറുകൾ, ആദ്യം സ്റ്റാൻഡേർഡ് `OpenAI` / `AsyncOpenAI` കൺസ്ട്രക്ടറുകളിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യുക. Azure-നുള്ള പ്രത്യേക കൺസ്ട്രക്ടറുകൾ ഒഴിവാക്കിയതാണ് `openai>=1.108.1`.

### v1 API പാത ഉപയോഗിക്കുന്നതെന്തിന്?

പുതിയ `/openai/v1` എൻഡ്‌പോയിന്റ് സ്റ്റാൻഡേർഡ് `OpenAI()` ഉപയോഗിക്കുന്നു; പകരം `AzureOpenAI()`ആവശ്യമില്ല `api_version` പാരാമീറ്റർ; OpenAI-യിലും Azure OpenAI-യിലും ഒരേ രീതിയിൽ പ്രവർത്തിക്കുന്നു. ഇതേ ക്ലയന്റ് കോഡ് ഭാവിയിലും ഉപയോഗിക്കാം — പതിപ്പ് മാനേജ്‌മെന്റ് ആവശ്യമില്ല.

### പ്രധാന മാറ്റങ്ങൾ

| മുമ്പ് | ശേഷം |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | പൂർണ്ണമായി നീക്കം ചെയ്യുക |

### വൃത്തിയാക്കൽ പരിശോധനപ്പട്ടിക

- നീക്കം ചെയ്യുക `api_version` ക്ലയന്റ് നിർമ്മാണത്തിൽ നിന്നുള്ള ആർഗ്യുമെന്റ്.
- നീക്കം ചെയ്യുക `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` പരിസ്ഥിതി വേരിയബിളുകൾ `.env`, ആപ്പ് ക്രമീകരണങ്ങൾ, Bicep/ഇൻഫ്രാ ഫയലുകൾ എന്നിവയിൽ നിന്ന്.
- പേര് മാറ്റുക `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` ഇതിൽ `.env`, ആപ്പ് ക്രമീകരണങ്ങൾ, Bicep/ഇൻഫ്രാ, ടെസ്റ്റ് ഫിക്‌ചറുകൾ എന്നിവയിൽ (സ്റ്റാൻഡേർഡ് Azure Identity SDK കൺവെൻഷൻ).
- ഉറപ്പാക്കുക `openai>=1.108.1` ഇതിൽ `requirements.txt` അല്ലെങ്കിൽ `pyproject.toml`.

### പരിസ്ഥിതി വേരിയബിൾ മൈഗ്രേഷൻ

| പഴയ എൻവി വേരിയബിൾ | നടപടി | കുറിപ്പുകൾ |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **നീക്കം ചെയ്യുക** | ആവശ്യമില്ല `api_version` v1 എൻഡ്‌പോയിന്റിനൊപ്പം |
| `AZURE_OPENAI_API_VERSION` | **നീക്കം ചെയ്യുക** | മുകളിലുള്ളതുപോലെ |
| `AZURE_OPENAI_CLIENT_ID` | **പേര് മാറ്റുക** → `AZURE_CLIENT_ID` | ഇതിനായുള്ള സ്റ്റാൻഡേർഡ് Azure Identity SDK കൺവെൻഷൻ `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **നിലനിർത്തുക** | ഇത് ഇപ്പോഴും ആവശ്യമാണ് `base_url` നിർമ്മാണത്തിന് |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **നിലനിർത്തുക** | ഇതായി ഉപയോഗിക്കുന്നു `model` പാരാമീറ്റർ `responses.create` |
| `AZURE_OPENAI_API_KEY` | **നിലനിർത്തുക** | ഇതായി ഉപയോഗിക്കുന്നു `api_key` കീ അടിസ്ഥാനമാക്കിയുള്ള ഓതന്റിക്കേഷനായി |

ക്ലയന്റ് സജ്ജീകരണ കോഡ് ഉദാഹരണങ്ങൾക്ക് (സിങ്ക്, അസിങ്ക്, EntraID, API കീ, മൾട്ടി-ടെനന്റ്), കാണുക [cheat-sheet.md](./references/cheat-sheet.md).

---

## ഘട്ടം 1: ലെഗസി കോൾ സൈറ്റുകൾ കണ്ടെത്തുക

പ്രവർത്തിപ്പിക്കുക [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) മൈഗ്രേറ്റ് ചെയ്യേണ്ട എല്ലാ കോൾ സൈറ്റുകളും കണ്ടെത്താനുള്ള സ്ക്രിപ്റ്റ്:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

അല്ലെങ്കിൽ ഈ തിരച്ചിലുകൾ സ്വയം നടത്തുക — ഓരോ പൊരുത്തവും മൈഗ്രേഷൻ ലക്ഷ്യമാണ്:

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

### അനുമാനനിയമങ്ങൾ (കണ്ടെത്തി പുനരാലേഖനം ചെയ്യുക)

- **Chat Completions ക്ലയന്റ്**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure ക്ലയന്റ് കൺസ്ട്രക്ടറുകൾ**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **ടൂളുകൾ**: നെസ്റ്റഡ് രൂപത്തിലുള്ള ഫങ്ഷൻ-കോളിംഗ് ടൂൾ നിർവചനങ്ങളെ പരിവർത്തനം ചെയ്യുക (`{"type": "function", "function": {"name": ...}}`) ഫ്ലാറ്റ് Responses രൂപത്തിലേക്ക് (`{"type": "function", "name": ...}`); ഉപയോഗിക്കുക `tool_choice`; ടൂൾ ഫലങ്ങൾ ഇങ്ങനെയുള്ളവയായി മടക്കിനൽകുക `{"type": "function_call_output", "call_id": ..., "output": ...}` ഇനങ്ങൾ (അല്ല `{"role": "tool", ...}`).
- **ടൂൾ റൗണ്ട്-ട്രിപ്പുകൾ**: മോഡൽ ഫംഗ്ഷൻ കോളുകൾ തിരികെ നൽകുമ്പോൾ, ചേർക്കുക `response.output` സംഭാഷണത്തിലേക്ക് ഇനങ്ങൾ (മാനുവൽ `{"role": "assistant", "tool_calls": [...]}` dict അല്ല), തുടർന്ന് ചേർക്കുക `function_call_output` ഓരോ ഫലത്തിനുമുള്ള ഇനങ്ങൾ.
- **ഫ്യൂ-ഷോട്ട് ടൂൾ ഉദാഹരണങ്ങൾ**: സംഭാഷണത്തിൽ ഹാർഡ്‌കോഡ് ചെയ്ത ടൂൾ കോൾ ഉദാഹരണങ്ങൾ ഉൾപ്പെട്ടിട്ടുണ്ടെങ്കിൽ, അവയെ ഇതാക്കി മാറ്റുക `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` ഇനങ്ങൾ. ID-കൾ തുടങ്ങേണ്ടത് `fc_`.
- **`pydantic_function_tool()`**: ഈ ഹെൽപ്പർ ഇപ്പോഴും പഴയ നെസ്റ്റഡ് ഫോർമാറ്റാണ് സൃഷ്ടിക്കുന്നത്; ഇത് **അനുയോജ്യമല്ല** ഇതിനൊപ്പം `responses.create()`. മാനുവൽ ടൂൾ നിർവചനങ്ങളോ ഫ്ലാറ്റനിംഗ് റാപ്പറോ ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക.
- **മൾട്ടി-ടേൺ**: ആപ്പിൽ സംഭാഷണ ചരിത്രം നിലനിർത്തുക; മുൻ ടേണുകൾ ഇതിലൂടെ കൈമാറുക `input` ഇനങ്ങൾ.
- **ഫോർമാറ്റിംഗ്**: Chat-ന്റെ ടോപ്-ലെവൽ `response_format` ഇതാക്കി മാറ്റുക `text.format` Responses-ൽ. കാനോണിക്കൽ രൂപം: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **ഉള്ളടക്ക ഇനങ്ങൾ**: Chat `content[].type: "text"` Responses ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക `content[].type: "input_text"` ഉപയോക്തൃ/സിസ്റ്റം ടേണുകൾക്കായി.
- **ചിത്ര ഉള്ളടക്ക ഇനങ്ങൾ**: Chat `content[].type: "image_url"` Responses ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക `content[].type: "input_image"`. `image_url` ഫീൽഡ് നെസ്റ്റഡ് ഒബ്ജക്റ്റിൽ നിന്ന് `{"url": "..."}` ഒരു ഫ്ലാറ്റ് സ്ട്രിങ്ങിലേക്ക് മാറുന്നു. മുമ്പും ശേഷവും ഉള്ള ഉദാഹരണങ്ങൾക്ക് ചീറ്റ് ഷീറ്റ് കാണുക/ഉദാഹരണങ്ങൾ.
- **റീസണിംഗ് എഫർട്ട്**: **മൈഗ്രേറ്റ് ചെയ്യുക `reasoning` അത് യഥാർത്ഥ കോഡിൽ ഇതിനകം ഉണ്ടെങ്കിൽ മാത്രം**.
- **ഉള്ളടക്ക ഫിൽട്ടർ പിശക് കൈകാര്യം ചെയ്യൽ**: പിശക് ബോഡിയുടെ ഘടന മാറി. Chat Completions ഉപയോഗിച്ചിരുന്നത് `error.body["innererror"]["content_filter_result"]` (ഏകവചനം); Responses API ഉപയോഗിക്കുന്നത് `error.body["content_filters"][0]["content_filter_results"]` (ഒരു അറേയ്ക്കുള്ളിലെ ബഹുവചനം). ഇത് ആക്സസ് ചെയ്യുന്ന കോഡ് `innererror` എന്ന പിശക് നൽകും `KeyError`. പുതിയ പാത്ത് ഉപയോഗിക്കുന്നതിന് ഇത് പുനഃരചിക്കുക.
- **റോ HTTP കോളുകൾ**: ആപ്പ് Azure OpenAI REST API നേരിട്ട് വിളിക്കുന്നുവെങ്കിൽ (ഇതിലൂടെ `requests`, `httpx`, മുതലായവ.) ഉപയോഗിച്ച് `/openai/deployments/{name}/chat/completions?api-version=...`, ഇത് ഇതിലേക്ക് പുനഃരചിക്കുക `/openai/v1/responses`. അഭ്യർത്ഥനയുടെ ബോഡി മാറുന്നു: `messages` → `input`, ചേർക്കുക `max_output_tokens` യും `store: false`, നീക്കം ചെയ്യുക `api-version` ക്വറി പാരാമീറ്റർ. പ്രതികരണ ബോഡി മാറുന്നു: `choices[0].message.content` → `output[0].content[0].text` (ശ്രദ്ധിക്കുക: `output_text` റോ REST JSON-ൽ ഇല്ലാത്ത SDK സൗകര്യ പ്രോപ്പർട്ടിയാണ്).

---

## ഘട്ടം 2: മൈഗ്രേഷൻ പ്രയോഗിക്കുക

### മൈഗ്രേഷൻ കുറിപ്പുകൾ (Chat Completions → Responses)

- **എന്തുകൊണ്ട് മൈഗ്രേറ്റ് ചെയ്യണം**: ടെക്സ്റ്റ്, ടൂളുകൾ, സ്ട്രീമിംഗ് എന്നിവയ്ക്കുള്ള ഏകീകൃത API ആണ് Responses; Chat Completions ലെഗസിയാണ്. GPT-5 ഉപയോഗിച്ച് മികച്ച പ്രകടനം ലഭിക്കാൻ Responses നിർബന്ധമാണ്.
- **HTTP**: Azure എൻഡ്‌പോയിന്റ് ഇതിൽ നിന്ന് മാറുന്നു `/openai/deployments/{name}/chat/completions` ഇതിലേക്ക് `/openai/v1/responses`.
- **ഫീൽഡുകൾ**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` നിലനിൽക്കും.
- **ഫോർമാറ്റിംഗ്**: `response_format` → `text.format` ശരിയായ ഒബ്ജക്റ്റോടെ.
- **ഉള്ളടക്ക ഇനങ്ങൾ**: Chat `content[].type: "text"` Responses ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക `content[].type: "input_text"` സിസ്റ്റം/ഉപയോക്തൃ ടേണുകൾക്കായി.
- **ചിത്ര ഉള്ളടക്ക ഇനങ്ങൾ**: Chat `content[].type: "image_url"` Responses ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക `content[].type: "input_image"`. `image_url` ഫീൽഡ് ഇതിൽ നിന്ന് `{"image_url": {"url": "..."}}` ഇതിലേക്ക് `{"image_url": "..."}` (ഫ്ലാറ്റ് സ്ട്രിങ്ങാക്കി മാറ്റുക — HTTPS URL അല്ലെങ്കിൽ `data:image/...;base64,...` data URI).

### പാരാമീറ്റർ മാപ്പിംഗ് റഫറൻസ്

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (ഇനങ്ങളുടെ അറേ) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (ഒബ്ജക്റ്റ്) |
| `temperature` | `temperature` (മാറ്റമില്ല) |
| `stop` | `stop` (മാറ്റമില്ല) |
| `frequency_penalty` | `frequency_penalty` (മാറ്റമില്ല) |
| `presence_penalty` | `presence_penalty` (മാറ്റമില്ല) |
| `tools` / ഫംഗ്ഷൻ കോളിംഗ് | `tools` (മാറ്റമില്ല) |
| `seed` | **നീക്കം ചെയ്യുക** (പിന്തുണയില്ല) |
| `store` | `store` (ഇതായി സജ്ജമാക്കുക `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (ഫ്ലാറ്റ് സ്ട്രിങ്) |

പൂർണ്ണമായ മുമ്പും/ശേഷവും ഉള്ള കോഡ് ഉദാഹരണങ്ങൾക്ക്, കാണുക [cheat-sheet.md](./references/cheat-sheet.md).

ടെസ്റ്റ് ഇൻഫ്രാസ്ട്രക്ചർ മൈഗ്രേഷനായി (മോക്കുകൾ, സ്നാപ്ഷോട്ടുകൾ, അസർഷനുകൾ), കാണുക [test-migration.md](./references/test-migration.md).

പ്രശ്നപരിഹാരത്തിനും ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾക്കും, കാണുക [troubleshooting.md](./references/troubleshooting.md).

---

## ഡാറ്റ നിലനിർത്തലും സ്റ്റേറ്റും

- എല്ലാ Responses അഭ്യർത്ഥനകളിലും സജ്ജമാക്കുക `store: false` എല്ലാ Responses അഭ്യർത്ഥനകളിലും.
- മുൻ സന്ദേശ ID-കളെയോ സെർവറിൽ സൂക്ഷിച്ചിരിക്കുന്ന കോൺടെക്സ്റ്റിനെയോ ആശ്രയിക്കരുത്; സ്റ്റേറ്റ് ക്ലയന്റ് നിയന്ത്രിതമായി നിലനിർത്തുകയും മെറ്റാഡാറ്റ പരമാവധി കുറയ്ക്കുകയും ചെയ്യുക.

---

## സ്വീകാര്യതാ മാനദണ്ഡങ്ങൾ

### കോഡ്-തലത്തിലുള്ള ഗേറ്റുകൾ (എല്ലാം വിജയിക്കണം)

- [ ] ഇതിനായി പൊരുത്തങ്ങൾ പൂജ്യം `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` മൈഗ്രേറ്റ് ചെയ്ത ഫയലുകളിൽ.
- [ ] ഇതിനായി പൊരുത്തങ്ങൾ പൂജ്യം `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — എല്ലാ കൺസ്ട്രക്ടറുകളും ഉപയോഗിക്കുന്നത് `OpenAI`/`AsyncOpenAI` v1 എൻഡ്‌പോയിന്റുള്ളത്.
- [ ] ഇതിനായി പൊരുത്തങ്ങൾ പൂജ്യം `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models കോഡ് പാതകൾ നീക്കം ചെയ്തു.
- [ ] ഇതിനായി പൊരുത്തങ്ങൾ പൂജ്യം `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ കോഡ് ഉപയോഗിക്കുന്നത് `OpenAIChatClient` (Responses API ഉപയോഗിക്കുന്നത്). 1.0.0-ന് മുമ്പുള്ള പതിപ്പിലാണെങ്കിൽ, അപ്‌ഗ്രേഡ് ചെയ്യുക `agent-framework-openai>=1.0.0`.
- [ ] എല്ലാ `ChatOpenAI(...)` കോളുകളിലും ഇത് ഉൾപ്പെടുന്നു `use_responses_api=True`.
- [ ] ഇതിനായി പൊരുത്തങ്ങൾ പൂജ്യം `rg "choices\[0\]"` — എല്ലാ പ്രതികരണ ആക്‌സസും ഉപയോഗിക്കുന്നത് `resp.output_text` അല്ലെങ്കിൽ Responses ഔട്ട്പുട്ട് സ്കീമയാണ്.
- [ ] ടോപ് ലെവലിൽ `response_format` ഇല്ല; എല്ലാ ഘടനാപരമായ ഔട്ട്പുട്ടുകളും ഉപയോഗിക്കുന്നത് `text={"format": {...}}`.
- [ ] `openai>=1.108.1` യും `azure-identity` ൽ `requirements.txt` അല്ലെങ്കിൽ `pyproject.toml`; ഡിപെൻഡൻസികൾ വീണ്ടും ഇൻസ്റ്റാൾ ചെയ്തു.
- [ ] `store=False` ഓരോന്നിലും സജ്ജമാക്കുക `responses.create` കോളിൽ.
- [ ] ഇല്ല `api_version` ക്ലയന്റ് നിർമ്മാണത്തിൽ; `AZURE_OPENAI_API_VERSION` പരിസ്ഥിതി ഫയലുകളിൽ നിന്നും ഇൻഫ്രയിൽ നിന്നും നീക്കം ചെയ്തു.

### ടെസ്റ്റ് ഇൻഫ്രാസ്ട്രക്ചർ ഗേറ്റുകൾ (എല്ലാം വിജയിക്കണം)

- [ ] ഇതിനായി പൊരുത്തങ്ങൾ പൂജ്യം `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] ഇതിനായി പൊരുത്തങ്ങൾ പൂജ്യം `rg "_azure_ad_token_provider" tests/` — പരിശോധിക്കലുകൾ പുതുക്കി, പരിശോധിക്കുന്നത് `isinstance(client, AsyncOpenAI)` അല്ലെങ്കിൽ `base_url`.
- [ ] ഇതിനായി പൊരുത്തങ്ങൾ പൂജ്യം `rg "prompt_filter_results|content_filter_results" tests/` — Azure-നു മാത്രമുള്ള ഫിൽട്ടർ മോക്കുകൾ നീക്കം ചെയ്തു.
- [ ] മോക്ക് ഫിക്‌ചറുകൾ ഉപയോഗിക്കുന്നത് `kwargs.get("input")` അല്ല `kwargs.get("messages")`.
- [ ] സ്നാപ്ഷോട്ട് / ഗോൾഡൻ ഫയലുകൾ Responses സ്ട്രീമിംഗ് രൂപത്തിലേക്ക് പുതുക്കി (ഇല്ല `choices[0]`, `function_call`, `logprobs`, മുതലായവ.).
- [ ] `pytest` എല്ലാ ടെസ്റ്റ് പുതുക്കലുകൾക്കും ശേഷം പൂജ്യം പരാജയങ്ങളോടെ വിജയിക്കുന്നു.

### പ്രവർത്തനപരമായ ഗേറ്റുകൾ (സ്വമേധയാ അല്ലെങ്കിൽ ടെസ്റ്റ് ഹാർനെസ് വഴി പരിശോധിക്കുക)

- [ ] **അടിസ്ഥാന പൂർത്തീകരണം**: നോൺ-സ്ട്രീമിംഗ് `responses.create` ശൂന്യമല്ലാത്തത് തിരികെ നൽകുന്നു `output_text`.
- [ ] **സ്ട്രീം സമാനത**: യഥാർത്ഥ കോഡ് സ്ട്രീമിംഗ് ഉപയോഗിച്ചിരുന്നെങ്കിൽ, മൈഗ്രേറ്റ് ചെയ്ത കോഡ് സ്ട്രീം ചെയ്യുകയും നൽകുകയും ചെയ്യുന്നു `response.output_text.delta` ശൂന്യമല്ലാത്ത ഡെൽറ്റകളുള്ള ഇവന്റുകൾ.
- [ ] **ഘടനാപരമായ ഔട്ട്പുട്ട്**: ഉപയോഗിക്കുന്നുവെങ്കിൽ `text.format` ഇതിനൊപ്പം `json_schema`, `json.loads(resp.output_text)` വിജയിക്കുകയും സ്കീമയുമായി പൊരുത്തപ്പെടുകയും ചെയ്യുന്നു.
- [ ] **ടൂൾ-കോൾ ലൂപ്പ്**: ടൂളുകൾ ഉപയോഗിക്കുന്നുവെങ്കിൽ, മോഡൽ ടൂൾ കോളുകൾ നൽകുകയും ആപ്പ് അവ നിർവഹിക്കുകയും തുടർന്ന് വരുന്ന അഭ്യർത്ഥന അന്തിമ ഫലം നൽകുകയും ചെയ്യുന്നു `output_text` (അനന്തമായ ലൂപ്പില്ല).
- [ ] **അസിൻക് സമാനത**: ഉപയോഗിച്ചിരുന്നെങ്കിൽ `AsyncAzureOpenAI` ഉപയോഗിച്ചു `AsyncOpenAI` ഇതിനൊപ്പം തത്തുല്യമായത് പ്രവർത്തിക്കുന്നു `await`.
- [ ] **പിശക് നിരക്ക്**: പുതിയ 400 പിശകുകളില്ല/401/മൈഗ്രേഷനു മുമ്പുള്ള അടിസ്ഥാന നിലയുമായി താരതമ്യപ്പെടുത്തുമ്പോൾ 404 പിശകുകളില്ല.

### ഡെലിവറബിളുകൾ

- സംഗ്രഹത്തിൽ എഡിറ്റ് ചെയ്ത ഫയലുകളും ലെഗസി കോൾ സൈറ്റുകളുടെ മുമ്പും/ശേഷവുമുള്ള എണ്ണങ്ങളും അടുത്ത ഘട്ടങ്ങളും ഉൾപ്പെടുന്നു.
- മാറ്റങ്ങൾ വർക്കിങ് ട്രീ എഡിറ്റുകൾ മാത്രമാണ് (കമ്മിറ്റുകളില്ല).

---

## SDK പതിപ്പ് ആവശ്യകതകൾ

| പാക്കേജ് | ഏറ്റവും കുറഞ്ഞ പതിപ്പ് |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | ഏറ്റവും പുതിയത് (EntraID ഓതന്റിക്കേഷനായി) |

---

## റഫറൻസുകൾ

- [ചീറ്റ് ഷീറ്റ് — എല്ലാ കോഡ് സ്നിപ്പെറ്റുകളും](./references/cheat-sheet.md)
- [ടെസ്റ്റ് മൈഗ്രേഷൻ — മോക്കുകൾ, സ്നാപ്ഷോട്ടുകൾ, അസർഷനുകൾ](./references/test-migration.md)
- [പ്രശ്നപരിഹാരം — പിശകുകൾ, റിസ്ക് പട്ടിക, ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ](./references/troubleshooting.md)
- [detect_legacy.py — ഓട്ടോമേറ്റഡ് സ്കാനർ](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI സ്റ്റാർട്ടർ കിറ്റ്](https://aka.ms/openai/start)
- [Azure OpenAI Responses API ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API പതിപ്പ് ലൈഫ്‌സൈക്കിൾ](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API റഫറൻസ്](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->