---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions မှ Responses API သို့ Python အက်ပ်များကို ပြောင်းရွှေ့ခြင်း

> **တရားဝင်လမ်းညွှန်ချက် — အတိအကျလိုက်နာပါ**
>
> ဤ skill သည် Azure OpenAI Chat Completions ကို အသုံးပြုနေသော Python codebase များကို
> တစ်စုတစ်စည်းတည်းဖြစ်သော Responses API သို့ ပြောင်းရွှေ့ပေးသည်။ ဤညွှန်ကြားချက်များကို အတိအကျလိုက်နာပါ။
> parameter များကို ကိုယ့်သဘောဖြင့် မချိတ်ဆက်ပါနှင့်၊ API ပုံစံများကိုလည်း မတီထွင်ပါနှင့်။

---

## အသုံးပြုရန်အခြေအနေများ

အသုံးပြုသူက အောက်ပါတို့ကို လုပ်ဆောင်လိုသည့်အခါ ဤ skill ကို အသုံးပြုပါ-
- Azure OpenAI Chat Completions မှ Responses API သို့ Python အက်ပ်တစ်ခုကို ပြောင်းရွှေ့ရန်
- Azure OpenAI နှင့်အသုံးပြုသော Python OpenAI SDK ကို နောက်ဆုံး API ပုံစံသို့ အဆင့်မြှင့်ရန်
- Azure တွင် Responses လိုအပ်သော GPT-5 သို့မဟုတ် ပိုသစ်သော model များအတွက် Python code ကို ပြင်ဆင်ရန်
- မှ ပြောင်းရန် `AzureOpenAI`/`AsyncAzureOpenAI` စံ `OpenAI`/`AsyncOpenAI` v1 endpoint ပါသော client သို့
- နှင့်သက်ဆိုင်သော deprecation သတိပေးချက်များကို ဖြေရှင်းရန် `AzureOpenAI` constructor များ သို့မဟုတ် `api_version`

---

## ⚠️ Model ကိုက်ညီမှု — ဦးစွာစစ်ဆေးပါ

> **ပြောင်းရွှေ့ခြင်းမပြုမီ သင်၏ Azure OpenAI deployment သည် Responses API ကို ပံ့ပိုးကြောင်း အတည်ပြုပါ.**

### ၁။ Deployment ကို စမ်းသပ်စစ်ဆေးပါ (အမြန်ဆုံးနည်း)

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

> **သတိပြုရန်**: `max_output_tokens` တွင် **အနည်းဆုံး 16 လိုအပ်သည်** Azure OpenAI တွင် 16 ထက်နည်းသောတန်ဖိုးများသည် 400 error ပြန်ပေးသည်။ စမ်းသပ်စစ်ဆေးမှုအတွက် 50+ ကို အသုံးပြုပါ။

ဤအရာက 404 ပြန်ပေးပါက deployment ၏ model သည် Responses ကို မပံ့ပိုးသေးပါ — အောက်ပါကိုးကားချက်ကို စစ်ဆေးပါ သို့မဟုတ် ပံ့ပိုးသော model ဖြင့် ပြန်လည် deploy လုပ်ပါ။

### ၂။ သင့်ဒေသတွင် ရရှိနိုင်သော model များကို စစ်ဆေးပါ (အကြံပြုထားသည်)

သင့်ဒေသတွင် Responses API ပံ့ပိုးမှုပါရှိသည့် model များကို ကြည့်ရန် built-in model compatibility tool ကို လုပ်ဆောင်ပါ-

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

ဤအရာသည် Azure ARM ကို တိုက်ရိုက်မေးမြန်းပြီး compatibility matrix ကို ပြသသည် — မည်သည့် model များက Responses၊ structured output၊ tools စသည်တို့ကို ပံ့ပိုးကြောင်း။ ရလဒ်များကို စစ်ထုတ်ရန် `--filter gpt-5.1,gpt-5.2` ကို အသုံးပြုပါ၊ သို့မဟုတ် `--json` script များတွင် အသုံးပြုရန်။

### ၃။ Model ပံ့ပိုးမှုဆိုင်ရာ ကိုးကားချက်အပြည့်အစုံ

- **တိုက်ရိုက်မေးမြန်းမှု**: `python migrate.py models` (အထက်တွင်ကြည့်ပါ — ဒေသအလိုက် သတ်မှတ်ထားပြီး အမြဲနောက်ဆုံးအခြေအနေဖြစ်သည်)
- **ရရှိနိုင်မှုကို ကြည့်ရန်**: [Model အကျဉ်းချုပ်ဇယားနှင့် ဒေသအလိုက် ရရှိနိုင်မှု](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **အမြန်စတင်ခြင်းနှင့် လမ်းညွှန်ချက်**: **https://aka.ms/openai/start**

### ⚠️ Model အဟောင်းများ၏ ကန့်သတ်ချက်များ

> **သတိပေးချက်**: Model အဟောင်းများ (အောက်ပါတို့ထက် အရင်ထွက်ရှိခဲ့သော `gpt-4.1`) သည် Responses API အင်္ဂါရပ်အားလုံးကို အပြည့်အဝ မပံ့ပိုးနိုင်ပါ။
>
> Model အဟောင်းများတွင် သိထားရသော ကန့်သတ်ချက်များ-
> - **`reasoning` parameter**: reasoning မလုပ်သော model အများအပြားတွင် မပံ့ပိုးပါ။ မူရင်း code တွင် ရှိပြီးသားဖြစ်မှသာ `reasoning` ကို ပြောင်းရွှေ့ပါ။
> - **`seed` parameter**: Responses API တွင် လုံးဝမပံ့ပိုးပါ — request အားလုံးမှ ဖယ်ရှားပါ။
> - **မှတစ်ဆင့် Structured output `text.format`**: Model အဟောင်းများသည် `strict: true` JSON schema များကို ယုံကြည်စိတ်ချစွာ လိုက်နာနိုင်မည်မဟုတ်ပါ။
> - **Tool စီမံဆောင်ရွက်မှု**: GPT-5+ သည် tool ခေါ်ဆိုမှုများကို ၎င်း၏ အတွင်းပိုင်း reasoning ၏ တစ်စိတ်တစ်ပိုင်းအဖြစ် စီမံဆောင်ရွက်သည်။ Responses ကို အသုံးပြုသော model အဟောင်းများလည်း အလုပ်လုပ်သော်လည်း ဤနက်ရှိုင်းသော ပေါင်းစည်းမှု မရှိပါ။
> - **Temperature ကန့်သတ်ချက်များ**: သို့ ပြောင်းရွှေ့သည့်အခါ `gpt-5`, temperature ကို ချန်လှပ်ထားရမည် သို့မဟုတ် `1`ဟု သတ်မှတ်ရမည်။ Model အဟောင်းများတွင် ထိုသို့သော ကန့်သတ်ချက် မရှိပါ။

### O-series reasoning model များ (o1၊ o3-mini၊ o3၊ o4-mini)

O-series model များတွင် သီးခြား parameter ကန့်သတ်ချက်များ ရှိသည်။ O-series model များကို ရည်ရွယ်ထားသော အက်ပ်များကို ပြောင်းရွှေ့သည့်အခါ-

- **`temperature`**: ဖြစ်ရမည် `1` (သို့မဟုတ် ချန်လှပ်ထားရမည်). O-series model များသည် အခြားတန်ဖိုးများကို လက်မခံပါ။
- **`max_completion_tokens` → `max_output_tokens`**: Azure သီးသန့် `max_completion_tokens` အသုံးပြုသော အက်ပ်များသည် `max_output_tokens`သို့ ပြောင်းရမည်။ တန်ဖိုးမြင့်များကို သတ်မှတ်ပါ (4096+) အကြောင်းမှာ reasoning token များကို ကန့်သတ်ချက်ထဲတွင် ထည့်တွက်သောကြောင့်ဖြစ်သည်။
- **`reasoning_effort`**: အက်ပ်က `reasoning_effort` (low/medium/high)ကို အသုံးပြုပါက ဆက်လက်ထားပါ — Responses API သည် O-series model များအတွက် ဤ parameter ကို ပံ့ပိုးသည်။
- **Streaming လုပ်ဆောင်ပုံ**: O-series model များသည် text delta event များကို ထုတ်ပေးမီ reasoning ပြီးဆုံးသည်အထိ output ကို သိမ်းဆည်းထားနိုင်သည်။ Streaming သည် အလုပ်လုပ်ဆဲဖြစ်သော်လည်း ပထမဆုံး `response.output_text.delta` သည် GPT model များထက် ပိုကြာသောနှောင့်နှေးမှုဖြင့် ရောက်လာနိုင်သည်။
- **`top_p`**: O-series တွင် မပံ့ပိုးပါ — ရှိပါက ဖယ်ရှားပါ။
- **Tool အသုံးပြုမှု**: O-series model များသည် GPT model များကဲ့သို့ Responses API မှတစ်ဆင့် tool များကို ပံ့ပိုးသော်လည်း tool ခေါ်ဆိုမှု စီမံဆောင်ရွက်မှု အရည်အသွေးသည် model အလိုက် ကွဲပြားသည်။

**လုပ်ဆောင်ရန် — model အကြောင်း ကြိုတင်အကြံပေးပါ**: စစ်ဆေးသည့်အဆင့်အတွင်း အက်ပ်က မည်သည့် model ကို ရည်ရွယ်ထားသည်ကို စစ်ဆေးပါ (deployment အမည်များ၊ env var များ၊ config). Model သည် `gpt-4.1` (gpt-4.1+ မဟုတ်ပါက), အသုံးပြုသူကို ကြိုတင်အသိပေးပါ-
- လက်ရှိ model တွင် အခြေခံစာသား၊ chat၊ streaming နှင့် tool များအတွက် ပြောင်းရွှေ့မှုသည် အလုပ်လုပ်မည်ဖြစ်သည်။
- ပိုသစ်သော model များ (`gpt-5.1`, `gpt-5.2`) သည် ပိုကောင်းသော tool စီမံဆောင်ရွက်မှု၊ structured output ကို တိကျစွာလိုက်နာမှု၊ reasoning နှင့် ဒေသဖြတ်ကျော်ရရှိနိုင်မှုတို့ကို ပေးသည်။
- အဆင်သင့်ဖြစ်သည့်အခါ deployment ကို အဆင့်မြှင့်ရန် စဉ်းစားသင့်သည် — ၎င်းသည် ပြောင်းရွှေ့မှုကို တားဆီးမည်မဟုတ်ပါ။

Model ဗားရှင်းကို အကြောင်းပြု၍ ပြောင်းရွှေ့ခြင်းကို မတားဆီးပါနှင့်၊ ငြင်းဆိုခြင်းလည်း မပြုပါနှင့်။ အကြံပြုချက်သည် အချက်အလက်ပေးရန်သာ ဖြစ်သည်။

### GitHub Models သည် Responses API ကို မပံ့ပိုးပါ

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) သည် Responses API ကို မပံ့ပိုးပါ.**

Codebase တွင် GitHub Models အတွက် code လမ်းကြောင်းရှိပါက (ကို ရှာပါ `base_url` ကို ညွှန်ပြနေသော `models.github.ai` သို့မဟုတ် `models.inference.ai.azure.com`), **၎င်းကို အပြီးတိုင်ဖယ်ရှားပါ** ပြောင်းရွှေ့စဉ်။ Responses API အတွက် Azure OpenAI၊ OpenAI သို့မဟုတ် လိုက်ဖက်သော local endpoint လိုအပ်သည် (ဥပမာ၊ Responses ပံ့ပိုးမှုပါသော Ollama).

စစ်ဆေးနေစဉ် လုပ်ဆောင်ရန်-
- ဖယ်ရှားရန် GitHub Models code လမ်းကြောင်းများကို အမှတ်အသားပြုပါ။

---

## Framework ပြောင်းရွှေ့ခြင်း

အက်ပ်များစွာသည် OpenAI ၏အပေါ်တွင် တည်ဆောက်ထားသော အဆင့်မြင့် framework များကို အသုံးပြုသည်။ ၎င်းတို့ကို ပြောင်းရွှေ့သည့်အခါ အောက်ခံ OpenAI ခေါ်ဆိုမှုများသာမက framework ကိုယ်တိုင်၏ API ပြောင်းလဲမှုများကိုပါ လုပ်ဆောင်ရမည်။

### Microsoft Agent Framework (MAF)

**ဦးစွာ MAF ဗားရှင်းကို စစ်ဆေးပါ** — သင် MAF 1.0.0+ ကို အသုံးပြုနေသလား၊ 1.0.0 မတိုင်မီ beta/rc ကို အသုံးပြုနေသလားဆိုသည့်အပေါ် မူတည်၍ ပြောင်းရွှေ့မှု ကွဲပြားသည်။

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **သည် Responses API ကို အသုံးပြုပြီးဖြစ်သည်** — ပြောင်းရွှေ့ရန် မလိုပါ။ Codebase က legacy `OpenAIChatCompletionClient` (ကို အသုံးပြုပါက၊ ၎င်းသည် `chat.completions.create`)ကို အသုံးပြုသောကြောင့် ၎င်းနှင့် အစားထိုးပါ `OpenAIChatClient`.

| မပြောင်းမီ | ပြောင်းပြီးနောက် |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

သင့်ဗားရှင်းကို စစ်ဆေးရန်- `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 မတိုင်မီ (beta/rc ထုတ်ဝေမှုများ)

1.0.0 မတိုင်မီ MAF တွင် `OpenAIChatClient` သည် Chat Completions ကို အသုံးပြုခဲ့သည်။ အဆင့်မြှင့်ပါ `agent-framework-openai>=1.0.0` သို့၊ ထိုနေရာတွင် `OpenAIChatClient` သည် Responses API ကို မူလအတိုင်း အသုံးပြုသည်။

အခြားပြောင်းလဲမှု မလိုပါ — `Agent` နှင့် tool API များသည် မူလအတိုင်းပင် ဖြစ်သည်။

### LangChain (`langchain-openai`)

ထည့်ပါ `use_responses_api=True` သို့ `ChatOpenAI()`. ထို့အပြင် response ရယူပုံကို `.content` သို့ ပြောင်းလဲပါ။ `.text`.

| မပြောင်းမီ | ပြောင်းပြီးနောက် |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

မပြောင်းမီနှင့်/ပြောင်းပြီးနောက် code ဥပမာအပြည့်အစုံအတွက် [cheat-sheet.md ကို ကြည့်ပါ](./references/cheat-sheet.md).

---

## Frontend ပြောင်းရွှေ့မှု လမ်းညွှန်ချက်

> **Responses API သည် server-side ဆိုင်ရာကိစ္စဖြစ်သည်.** သင်၏ Python backend ကို ပြောင်းရွှေ့ပါ။ Backend သည် တိုက်ရိုက်ဖြတ်သန်းပို့ပေးရုံသာ မဟုတ်ပါက frontend ၏ HTTP သဘောတူညီချက်ကို မပြောင်းလဲသင့်ပါ — တိုက်ရိုက်ဖြတ်သန်းပို့ပေးရုံသာဖြစ်ပါက ဘာသာပြန်အလွှာတစ်ခုကို ဖယ်ရှားရန် Responses request ပုံစံကို အသုံးပြုရန် စဉ်းစားပါ။ Frontend က client-side key ဖြင့် OpenAI ကို တိုက်ရိုက်ခေါ်ဆိုပါက ထိုခေါ်ဆိုမှုများကို backend သို့ ဦးစွာ ရွှေ့ပါ။

### `@microsoft/ai-chat-protocol` deprecation

သည် `@microsoft/ai-chat-protocol` npm package သည် deprecated ဖြစ်နေပြီး ၎င်းအစား [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)ကို အသုံးပြုသင့်သည်။ Frontend တွင် ၎င်းကို တွေ့ရှိပါက-

1. CDN script tag ကို အစားထိုးပါ-
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. ဖယ်ရှားပါ `AIChatProtocolClient` စတင်အသုံးပြုခြင်း (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. ကို အစားထိုးပါ `client.getStreamedCompletion(messages)` ဖြင့် backend streaming endpoint သို့ တိုက်ရိုက် `fetch()` ခေါ်ဆိုမှုတစ်ခု ပြုလုပ်ပါ။
4. ကို အစားထိုးပါ `for await (const response of result)` ဖြင့် `for await (const chunk of readNDJSONStream(response.body))`.
5. property ရယူမှုကို အပ်ဒိတ်လုပ်ပါ `response.delta.content` / `response.error` သို့ `chunk.delta.content` / `chunk.error`.

---

## ရည်မှန်းချက်များ

- Azure OpenAI တွင် Chat Completions သို့မဟုတ် legacy Completions ကို အသုံးပြုထားသော Python ခေါ်ဆိုရာနေရာအားလုံးကို စာရင်းပြုစုပါ။
- Python codebase အတွက် ပြောင်းရွှေ့မှုအစီအစဉ်နှင့် အဆင့်လိုက်လုပ်ဆောင်မှုကို အဆိုပြုပါ။
- Responses API သို့ ပြောင်းရန် ဘေးကင်းပြီး အနည်းဆုံးလိုအပ်သော ပြင်ဆင်မှုများကို လုပ်ဆောင်ပါ။
- Responses output schema ကို လက်ခံအသုံးပြုရန် caller များကို အပ်ဒိတ်လုပ်ပါ။ နောက်ပြန်လိုက်ဖက်မှု wrapper များ မထည့်ပါနှင့်။
- စမ်းသပ်မှုများနှင့်/linter များကို လုပ်ဆောင်ပါ။ ပြောင်းရွှေ့မှုကြောင့် ဖြစ်ပေါ်သော အသေးအဖွဲပြဿနာများကို ပြင်ဆင်ပါ။
- ပြန်လည်သုံးသပ်ရလွယ်သော ပြောင်းလဲမှုအစုငယ်များကို ပြင်ဆင်ပြီး diff များပါသော နောက်ဆုံးအနှစ်ချုပ်ကို ပေးပါ (commit မလုပ်ပါနှင့်).

---

## လိုက်နာရမည့် ကန့်သတ်ချက်များ

- git workspace အတွင်းရှိ ဖိုင်များကိုသာ ပြင်ဆင်ပါ။ အပြင်ဘက်တွင် မည်သည့်အရာကိုမျှ မရေးပါနှင့်။
- နောက်ပြန်လိုက်ဖက်မှု shim များကို မထိန်းသိမ်းပါနှင့်။ Code ကို API ပုံစံအသစ်သို့ ပြောင်းရွှေ့ပါ။
- ဖယ်ရှားထားပြီးဖြစ်သော/ပြောင်းလဲမှုဆိုင်ရာ comment များ သို့မဟုတ် backup ဖိုင်များကို မထားခဲ့ပါနှင့်။
- ယခင်က streaming အသုံးပြုခဲ့ပါက ၎င်း၏လုပ်ဆောင်ပုံကို ထိန်းသိမ်းပါ။ မဟုတ်ပါက streaming မဟုတ်သောပုံစံကို အသုံးပြုပါ။
- ခွင့်ပြုချက်လိုအပ်သည့် mode တွင် command များ သို့မဟုတ် network ခေါ်ဆိုမှုများ မလုပ်ဆောင်မီ ခွင့်ပြုချက်တောင်းပါ။
- မလုပ်ဆောင်ပါနှင့် `git add`/`git commit`/`git push`; working tree ထဲတွင်သာ ပြင်ဆင်မှုများ ပြုလုပ်ပါ။

---

## အဆင့် 0: Azure OpenAI Client ပြောင်းရွှေ့ခြင်း (ကြိုတင်လိုအပ်ချက်)

Codebase က `AzureOpenAI` သို့မဟုတ် `AsyncAzureOpenAI` constructor များကို အသုံးပြုပါက စံ `OpenAI` / `AsyncOpenAI` constructor များသို့ ဦးစွာ ပြောင်းရွှေ့ပါ။ Azure သီးသန့် constructor များသည် deprecated ဖြစ်နေသည် `openai>=1.108.1`.

### v1 API လမ်းကြောင်းကို အဘယ်ကြောင့် အသုံးပြုသနည်း။

အသစ်ဖြစ်သော `/openai/v1` endpoint သည် စံ `OpenAI()` client ကို အသုံးပြုပြီး `AzureOpenAI()`အစားထိုးကာ၊ `api_version` parameter မလိုအပ်ဘဲ OpenAI နှင့် Azure OpenAI နှစ်မျိုးလုံးတွင် တူညီစွာ အလုပ်လုပ်သည်။ Client code တစ်ခုတည်းသည် အနာဂတ်အတွက် အသင့်ဖြစ်ပြီး ဗားရှင်းစီမံခန့်ခွဲရန် မလိုပါ။

### အဓိကပြောင်းလဲမှုများ

| မပြောင်းမီ | ပြောင်းပြီးနောက် |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | လုံးဝဖယ်ရှားပါ |

### ရှင်းလင်းရေး စစ်ဆေးစာရင်း

- ဖယ်ရှားပါ `api_version` client တည်ဆောက်ရာမှ argument ကို။
- ဖယ်ရှားပါ `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` မှ environment variable များကို `.env`, app settings နှင့် Bicep/infra ဖိုင်များ။
- အမည်ပြောင်းပါ `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` တွင် `.env`, app settings၊ Bicep/infra နှင့် test fixture များတွင် (စံ Azure Identity SDK သဘောတူညီချက်).
- သေချာစစ်ဆေးပါ `openai>=1.108.1` တွင် `requirements.txt` သို့မဟုတ် `pyproject.toml`.

### Environment variable ပြောင်းရွှေ့ခြင်း

| Env var အဟောင်း | လုပ်ဆောင်ချက် | မှတ်ချက်များ |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **ဖယ်ရှားပါ** | မလိုအပ်ပါ `api_version` v1 endpoint နှင့် အသုံးပြုရာတွင် |
| `AZURE_OPENAI_API_VERSION` | **ဖယ်ရှားပါ** | အထက်ပါအတိုင်း |
| `AZURE_OPENAI_CLIENT_ID` | **အမည်ပြောင်းပါ** → `AZURE_CLIENT_ID` | အတွက် စံ Azure Identity SDK သဘောတူညီချက် `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **ထားရှိပါ** | တည်ဆောက်ရန်အတွက် လိုအပ်နေဆဲဖြစ်သည် `base_url` တည်ဆောက်မှု |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **ထားရှိပါ** | အဖြစ် အသုံးပြုသည် `model` param အဖြစ် `responses.create` |
| `AZURE_OPENAI_API_KEY` | **ထားရှိပါ** | အဖြစ် အသုံးပြုသည် `api_key` key ဖြင့် authentication အတွက် |

Client setup code ဥပမာများအတွက် (sync၊ async၊ EntraID၊ API key၊ multi-tenant), ကို ကြည့်ပါ [cheat-sheet.md](./references/cheat-sheet.md).

---

## အဆင့် 1: Legacy ခေါ်ဆိုရာနေရာများကို ရှာဖွေပါ

အောက်ပါ [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) script ကို လုပ်ဆောင်၍ ပြောင်းရွှေ့ရန်လိုသော ခေါ်ဆိုရာနေရာအားလုံးကို ရှာပါ-

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

သို့မဟုတ် ဤရှာဖွေမှုများကို ကိုယ်တိုင်လုပ်ဆောင်ပါ — ကိုက်ညီမှုတိုင်းသည် ပြောင်းရွှေ့ရမည့် ပစ်မှတ်ဖြစ်သည်-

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

### ခန့်မှန်းသတ်မှတ်ချက်များ (ရှာဖွေပြီး ပြန်လည်ရေးသားခြင်း)

- **Chat Completions client**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure client constructor များ**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Tools**: function-calling tool သတ်မှတ်ချက်များကို nested ပုံစံမှ (`{"type": "function", "function": {"name": ...}}`) Responses ၏ flat ပုံစံသို့ ပြောင်းပါ (`{"type": "function", "name": ...}`); အသုံးပြုပါ `tool_choice`; tool ရလဒ်များကို `{"type": "function_call_output", "call_id": ..., "output": ...}` item များအဖြစ် ပြန်ပေးပါ (မဟုတ်ပါ `{"role": "tool", ...}`).
- **ကိရိယာခေါ်ဆိုမှု အသွားအပြန်များ**: မော်ဒယ်က function ခေါ်ဆိုမှုများကို ပြန်ပေးသည့်အခါ `response.output` items များကို စကားဝိုင်းထဲသို့ ထည့်ပါ (ကိုယ်တိုင်ရေးထားသော `{"role": "assistant", "tool_calls": [...]}` dict)ကို ထည့်ပြီးနောက် `function_call_output` ရလဒ်တစ်ခုစီအတွက် items များကို ထည့်ပါ။
- **Few-shot ကိရိယာနမူနာများ**: စကားဝိုင်းတွင် ကြိုတင်သတ်မှတ်ထားသော ကိရိယာခေါ်ဆိုမှု နမူနာများပါရှိပါက ၎င်းတို့ကို `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` items များအဖြစ် ပြောင်းပါ။ ID များသည် `fc_`.
- **`pydantic_function_tool()`**: ဤ helper သည် ယခင် nested format ကိုပင် ထုတ်ပေးနေဆဲဖြစ်ပြီး **ကိုက်ညီမှုမရှိပါ** နှင့် `responses.create()`။ ကိုယ်တိုင်သတ်မှတ်ထားသော ကိရိယာများဖြင့် အစားထိုးပါ သို့မဟုတ် flattening wrapper ကို အသုံးပြုပါ။
- **အလှည့်များစွာပါသော စကားဝိုင်း**: အက်ပ်တွင် စကားဝိုင်းမှတ်တမ်းကို ထိန်းသိမ်းထားပါ။ ယခင်အလှည့်များကို `input` items များမှတစ်ဆင့် ပေးပို့ပါ။
- **ဖော်မတ်ချခြင်း**: Chat ၏ အပေါ်ဆုံးအဆင့်ရှိ `response_format` ကို `text.format` ဖြင့် Responses တွင် အစားထိုးပါ။ စံပုံစံမှာ- `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **အကြောင်းအရာ items များ**: Chat ၏ `content[].type: "text"` ကို Responses ၏ `content[].type: "input_text"` ဖြင့် အသုံးပြုသူ/နှင့် system အလှည့်များအတွက် အစားထိုးပါ။
- **ပုံအကြောင်းအရာ items များ**: Chat ၏ `content[].type: "image_url"` ကို Responses ၏ `content[].type: "input_image"`ဖြင့် အစားထိုးပါ။ `image_url` field သည် nested object မှ `{"url": "..."}` ရိုးရိုး string အဖြစ် ပြောင်းလဲသွားသည်။ ယခင်ပုံစံနှင့်/နောက်ပုံစံ ဥပမာများကို cheat sheet တွင် ကြည့်ပါ။
- **Reasoning effort**: **မူရင်းကုဒ်တွင် ရှိပြီးသားဖြစ်မှသာ `reasoning` ပြောင်းရွှေ့ပါ**.
- **အကြောင်းအရာ စစ်ထုတ်မှု အမှားကို ကိုင်တွယ်ခြင်း**: အမှား body ၏ ဖွဲ့စည်းပုံ ပြောင်းလဲသွားသည်။ Chat Completions တွင် `error.body["innererror"]["content_filter_result"]` (အနည်းကိန်း)ကို အသုံးပြုခဲ့ပြီး၊ Responses API တွင် `error.body["content_filters"][0]["content_filter_results"]` (array အတွင်း အများကိန်း)ကို အသုံးပြုသည်။ `innererror` ကို ရယူသည့်ကုဒ်သည် `KeyError`အမှားဖြစ်စေမည်။ လမ်းကြောင်းအသစ်ကို အသုံးပြုရန် ပြန်ရေးပါ။
- **Raw HTTP ခေါ်ဆိုမှုများ**: အက်ပ်က Azure OpenAI REST API ကို တိုက်ရိုက်ခေါ်ဆိုပါက (မှတစ်ဆင့် `requests`, `httpx`စသည်တို့ကို) အသုံးပြု၍ `/openai/deployments/{name}/chat/completions?api-version=...`သို့ ပြန်ရေးပါ။ `/openai/v1/responses`တောင်းဆိုမှု body ပြောင်းလဲမှုများမှာ- `messages` → `input`ကို ထည့်ပါ `max_output_tokens` နှင့် `store: false`ကို ဖယ်ရှားပါ `api-version` query param ဖြစ်သည်။ တုံ့ပြန်မှု body ပြောင်းလဲမှုများမှာ- `choices[0].message.content` → `output[0].content[0].text` (သတိပြုရန်- `output_text` သည် raw REST JSON တွင် မပါဝင်သော SDK ၏ အဆင်ပြေစေရန် ထည့်ပေးထားသည့် property ဖြစ်သည်).

---

## အဆင့် ၂- ပြောင်းရွှေ့မှုကို ဆောင်ရွက်ပါ

### ပြောင်းရွှေ့မှုဆိုင်ရာ မှတ်စုများ (Chat Completions → Responses)

- **အဘယ်ကြောင့် ပြောင်းရွှေ့ရသနည်း**: Responses သည် စာသား၊ ကိရိယာများနှင့် streaming အတွက် ပေါင်းစည်းထားသော API ဖြစ်ပြီး Chat Completions သည် ယခင် API ဖြစ်သည်။ GPT-5 ဖြင့် အကောင်းဆုံးစွမ်းဆောင်ရည်ရရှိရန် Responses ကို အသုံးပြုရန် လိုအပ်သည်။
- **HTTP**: Azure endpoint ကို `/openai/deployments/{name}/chat/completions` မှ `/openai/v1/responses`.
- **သို့ ပြောင်းပါ**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` အတိုင်း ဆက်လက်ရှိနေသည်။
- **ဖော်မတ်ချခြင်း**: `response_format` → `text.format` သင့်လျော်သော object ဖြင့်
- **အကြောင်းအရာ items များ**: Chat ၏ `content[].type: "text"` ကို Responses ၏ `content[].type: "input_text"` ဖြင့် system/နှင့် user အလှည့်များအတွက် အစားထိုးပါ။
- **ပုံအကြောင်းအရာ items များ**: Chat ၏ `content[].type: "image_url"` ကို Responses ၏ `content[].type: "input_image"`ဖြင့် အစားထိုးပါ။ `image_url` field ကို `{"image_url": {"url": "..."}}` မှ `{"image_url": "..."}` (HTTPS URL သို့မဟုတ် `data:image/...;base64,...` data URI အဖြစ် ရိုးရိုး string တစ်ခုသို့ ပြားအောင်ပြောင်းပါ).

### ပါရာမီတာများ ချိတ်ဆက်ပုံကို ကိုးကားရန်

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (items များပါဝင်သော array) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (object) |
| `temperature` | `temperature` (မပြောင်းလဲပါ) |
| `stop` | `stop` (မပြောင်းလဲပါ) |
| `frequency_penalty` | `frequency_penalty` (မပြောင်းလဲပါ) |
| `presence_penalty` | `presence_penalty` (မပြောင်းလဲပါ) |
| `tools` / function ခေါ်ဆိုမှု | `tools` (မပြောင်းလဲပါ) |
| `seed` | **ဖယ်ရှားပါ** (မပံ့ပိုးပါ) |
| `store` | `store` (သတ်မှတ်ပါ `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (ပြားသော string) |

ယခင်နှင့်/နောက်ပိုင်းကုဒ် နမူနာအပြည့်အစုံကို ကြည့်ရန် [cheat-sheet.md](./references/cheat-sheet.md).

စမ်းသပ်မှု အခြေခံအဆောက်အအုံကို ပြောင်းရွှေ့ရန် (mocks၊ snapshots၊ assertions)အတွက် [test-migration.md](./references/test-migration.md).

အမှားများနှင့် သတိပြုရန်အချက်များကို ဖြေရှင်းရန် [troubleshooting.md](./references/troubleshooting.md).

---

## ဒေတာထိန်းသိမ်းမှုနှင့် အခြေအနေ

- သတ်မှတ်ပါ `store: false` Responses တောင်းဆိုမှုအားလုံးတွင်။
- ယခင် message ID များ သို့မဟုတ် ဆာဗာတွင် သိမ်းဆည်းထားသော context ကို အားမကိုးပါနှင့်။ အခြေအနေကို client ဘက်တွင် ထိန်းသိမ်းပြီး metadata ကို အနည်းဆုံးထားပါ။

---

## လက်ခံမှု စံသတ်မှတ်ချက်များ

### ကုဒ်အဆင့် စစ်ဆေးချက်များ (အားလုံး အောင်မြင်ရမည်)

- [ ] ကိုက်ညီမှု တစ်ခုမျှ မရှိရပါ- `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` ပြောင်းရွှေ့ထားသော ဖိုင်များတွင်။
- [ ] ကိုက်ညီမှု တစ်ခုမျှ မရှိရပါ- `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — constructor အားလုံးတွင် `OpenAI`/`AsyncOpenAI` ကို v1 endpoint ဖြင့် အသုံးပြုရမည်။
- [ ] ကိုက်ညီမှု တစ်ခုမျှ မရှိရပါ- `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models ကုဒ်လမ်းကြောင်းများကို ဖယ်ရှားထားရမည်။
- [ ] ကိုက်ညီမှု တစ်ခုမျှ မရှိရပါ- `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ ကုဒ်တွင် `OpenAIChatClient` (Responses API ကို အသုံးပြုသည့်)ကို သုံးရမည်။ 1.0.0 မတိုင်မီ ဗားရှင်းဖြစ်ပါက `agent-framework-openai>=1.0.0`.
- [ ] အားလုံးသော `ChatOpenAI(...)` ခေါ်ဆိုမှုများတွင် ပါဝင်ရမည် `use_responses_api=True`.
- [ ] ကိုက်ညီမှု တစ်ခုမျှ မရှိရပါ- `rg "choices\[0\]"` — တုံ့ပြန်မှုရယူမှုအားလုံးတွင် `resp.output_text` သို့မဟုတ် Responses output schema ကို အသုံးပြုရမည်။
- [ ] မရှိရပါ `response_format` အပေါ်ဆုံးအဆင့်တွင်။ ဖွဲ့စည်းထားသော output အားလုံးတွင် `text={"format": {...}}`.
- [ ] `openai>=1.108.1` နှင့် `azure-identity` ကို `requirements.txt` သို့မဟုတ် `pyproject.toml`တွင် အသုံးပြုရမည်။ မှီခိုမှုများကို ပြန်လည်ထည့်သွင်းရမည်။
- [ ] `store=False` ကို ခေါ်ဆိုမှုတိုင်းတွင် သတ်မှတ်ရမည် `responses.create` ။
- [ ] မရှိရပါ `api_version` client တည်ဆောက်ရာတွင်။ `AZURE_OPENAI_API_VERSION` ကို env ဖိုင်များနှင့် infra မှ ဖယ်ရှားထားရမည်။

### စမ်းသပ်မှု အခြေခံအဆောက်အအုံ စစ်ဆေးချက်များ (အားလုံး အောင်မြင်ရမည်)

- [ ] ကိုက်ညီမှု တစ်ခုမျှ မရှိရပါ- `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] ကိုက်ညီမှု တစ်ခုမျှ မရှိရပါ- `rg "_azure_ad_token_provider" tests/` — assertion များကို `isinstance(client, AsyncOpenAI)` သို့မဟုတ် `base_url`.
- [ ] ကိုက်ညီမှု တစ်ခုမျှ မရှိရပါ- `rg "prompt_filter_results|content_filter_results" tests/` — Azure သီးသန့် filter mock များကို ဖယ်ရှားထားရမည်။
- [ ] Mock fixture များတွင် `kwargs.get("input")` ကို အသုံးပြုရမည်၊ မဟုတ်ပါ `kwargs.get("messages")`.
- [ ] Snapshot / golden ဖိုင်များကို Responses streaming ပုံစံသို့ အပ်ဒိတ်လုပ်ထားရမည် (မပါဝင်ရ `choices[0]`, `function_call`, `logprobs`စသည်တို့။).
- [ ] `pytest` စမ်းသပ်မှု အပ်ဒိတ်များအားလုံးပြီးနောက် မအောင်မြင်မှု သုညဖြင့် အောင်မြင်ရမည်။

### အပြုအမူဆိုင်ရာ စစ်ဆေးချက်များ (ကိုယ်တိုင် သို့မဟုတ် test harness ဖြင့် စစ်ဆေးပါ)

- [ ] **အခြေခံ completion**: streaming မဟုတ်သော `responses.create` သည် ဗလာမဟုတ်သော `output_text`.
- [ ] **Stream တူညီမှု**: မူရင်းကုဒ်တွင် streaming ကို အသုံးပြုခဲ့ပါက ပြောင်းရွှေ့ထားသောကုဒ်သည် stream လုပ်ပြီး `response.output_text.delta` delta များပါဝင်သော event များကို ထုတ်ပေးရမည်။
- [ ] **ဖွဲ့စည်းထားသော output**: အသုံးပြုပါက `text.format` နှင့်အတူ `json_schema`, `json.loads(resp.output_text)` အောင်မြင်ပြီး schema နှင့် ကိုက်ညီရမည်။
- [ ] **ကိရိယာခေါ်ဆိုမှု loop**: ကိရိယာများကို အသုံးပြုပါက မော်ဒယ်သည် ကိရိယာခေါ်ဆိုမှုများကို ထုတ်ပေးရမည်၊ အက်ပ်က ၎င်းတို့ကို လုပ်ဆောင်ရမည်၊ ထို့နောက် တောင်းဆိုမှုက နောက်ဆုံး `output_text` (အဖြေကို ပြန်ပေးရမည်။ အဆုံးမရှိ loop မဖြစ်ရ).
- [ ] **Async တူညီမှု**: ကို `AsyncAzureOpenAI` အသုံးပြုခဲ့ပါက `AsyncOpenAI` နှင့်အတူ အလားတူလုပ်ဆောင်နိုင်ရမည် `await`.
- [ ] **အမှားနှုန်း**: 400/401/ပြောင်းရွှေ့မှုမတိုင်မီ အခြေခံနှုန်းနှင့် နှိုင်းယှဉ်လျှင် 404 အမှားအသစ်များ မရှိရ

### ပေးအပ်ရမည့်အရာများ

- အကျဉ်းချုပ်တွင် ပြင်ဆင်ထားသောဖိုင်များ၊ ယခင်နှင့်/နောက်ပိုင်း ရှေးဟောင်းခေါ်ဆိုမှုနေရာ အရေအတွက်များနှင့် နောက်ထပ်လုပ်ဆောင်ရမည့်အဆင့်များ ပါဝင်ရမည်။
- ပြောင်းလဲမှုများသည် working tree အတွင်း တည်းဖြတ်မှုများသာ ဖြစ်ရမည် (commit များ မပါရ).

---

## SDK ဗားရှင်း လိုအပ်ချက်များ

| ပက်ကေ့ဂျ် | အနည်းဆုံးဗားရှင်း |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | နောက်ဆုံးဗားရှင်း (EntraID အထောက်အထားစိစစ်မှုအတွက်) |

---

## ကိုးကားချက်များ

- [Cheat Sheet — ကုဒ်အတိုအထွာအားလုံး](./references/cheat-sheet.md)
- [စမ်းသပ်မှု ပြောင်းရွှေ့ခြင်း — mocks၊ snapshots၊ assertions](./references/test-migration.md)
- [ပြဿနာဖြေရှင်းခြင်း — အမှားများ၊ အန္တရာယ်ဇယား၊ သတိပြုရန်အချက်များ](./references/troubleshooting.md)
- [detect_legacy.py — အလိုအလျောက်စစ်ဆေးသည့်ကိရိယာ](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API စာရွက်စာတမ်းများ](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API ဗားရှင်း၏ သက်တမ်းစက်ဝန်း](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API ကိုးကားချက်](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->