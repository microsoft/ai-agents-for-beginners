---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions-இலிருந்து Responses API-க்கு Python செயலிகளை இடம்பெயர்த்தல்

> **அதிகாரப்பூர்வ வழிகாட்டுதல் — துல்லியமாகப் பின்பற்றவும்**
>
> Azure OpenAI Chat Completions-ஐப் பயன்படுத்தும் Python கோட்பேஸ்களை
> ஒருங்கிணைந்த Responses API-க்கு இந்தத் திறன் இடம்பெயர்க்கிறது. இந்த வழிமுறைகளைத் துல்லியமாகப் பின்பற்றவும்.
> அளவுரு வரைபடங்களைத் தன்னிச்சையாக உருவாக்கவோ, API வடிவங்களைப் புனையவோ வேண்டாம்.

---

## தொடக்கத் தூண்டுதல்கள்

பயனர் பின்வருவனவற்றை விரும்பும்போது இந்தத் திறனைச் செயல்படுத்தவும்:
- Azure OpenAI-இல் Python செயலியை Chat Completions-இலிருந்து Responses API-க்கு இடம்பெயர்த்தல்
- Azure OpenAI-க்கு எதிரான Python OpenAI SDK பயன்பாட்டைச் சமீபத்திய API வடிவத்துக்கு மேம்படுத்தல்
- Azure-இல் Responses தேவைப்படும் GPT-5 அல்லது அதற்குப் பிந்தைய மாடல்களுக்கான Python குறியீட்டைத் தயாரித்தல்
- இதிலிருந்து மாறுதல் `AzureOpenAI`/`AsyncAzureOpenAI` நிலையான `OpenAI`/`AsyncOpenAI` v1 endpoint கொண்ட client-க்கு
- இதனுடன் தொடர்புடைய நீக்க அறிவிப்புகளைச் சரிசெய்தல் `AzureOpenAI` constructors அல்லது `api_version`

---

## ⚠️ மாடல் இணக்கத்தன்மை — முதலில் சரிபார்க்கவும்

> **இடம்பெயர்ப்பதற்கு முன், உங்கள் Azure OpenAI deployment Responses API-ஐ ஆதரிக்கிறதா என்பதைச் சரிபார்க்கவும்.**

### 1. உங்கள் deployment-ஐ விரைவாகச் சோதிக்கவும் (மிக விரைவானது)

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

> **குறிப்பு**: `max_output_tokens` இதற்கு **குறைந்தபட்சம் 16** என்ற மதிப்பு தேவைப்படுகிறது. Azure OpenAI-இல் 16-க்குக் குறைவான மதிப்புகள் 400 பிழையைத் தரும். விரைவுச் சோதனைகளுக்கு 50+ பயன்படுத்தவும்.

இது 404 பிழையைத் திருப்பினால், deployment-இன் மாடல் இன்னும் Responses-ஐ ஆதரிக்கவில்லை — கீழே உள்ள குறிப்பைப் பார்க்கவும் அல்லது ஆதரிக்கப்படும் மாடலுடன் மீண்டும் deploy செய்யவும்.

### 2. உங்கள் பிராந்தியத்தில் கிடைக்கும் மாடல்களைச் சரிபார்க்கவும் (பரிந்துரைக்கப்படுகிறது)

உங்கள் குறிப்பிட்ட பிராந்தியத்தில் Responses API ஆதரவுடன் கிடைப்பவற்றைக் காண, உள்ளமைந்த மாடல் இணக்கத்தன்மைக் கருவியை இயக்கவும்:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

இது Azure ARM-ஐ நேரடியாக வினவி, இணக்கத்தன்மை அட்டவணையைக் காட்டுகிறது — எந்த மாடல்கள் Responses, கட்டமைக்கப்பட்ட வெளியீடு, கருவிகள் போன்றவற்றை ஆதரிக்கின்றன என்பதை. முடிவுகளைக் குறுக்க `--filter gpt-5.1,gpt-5.2` பயன்படுத்தவும் அல்லது `--json` ஸ்கிரிப்டிங் செய்யவும்.

### 3. முழுமையான மாடல் ஆதரவுக் குறிப்பு

- **நேரடி வினவு**: `python migrate.py models` (மேலே பார்க்கவும் — பிராந்தியத்துக்கேற்ப மாறும், எப்போதும் புதுப்பித்த நிலையில் இருக்கும்)
- **கிடைப்பதை உலாவவும்**: [மாடல் சுருக்க அட்டவணை மற்றும் பிராந்தியக் கிடைப்புத்தன்மை](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **விரைவு தொடக்கம் மற்றும் வழிகாட்டுதல்**: **https://aka.ms/openai/start**

### ⚠️ பழைய மாடல்களின் வரம்புகள்

> **எச்சரிக்கை**: பழைய மாடல்கள் (இதற்கு முந்தையவை `gpt-4.1`) Responses API அம்சங்கள் அனைத்தையும் முழுமையாக ஆதரிக்காமல் இருக்கலாம்.
>
> பழைய மாடல்களில் அறியப்பட்ட வரம்புகள்:
> - **`reasoning` அளவுரு**: பல reasoning அல்லாத மாடல்களில் ஆதரிக்கப்படாது. இது ஏற்கெனவே அசல் குறியீட்டில் இருந்தால் மட்டுமே `reasoning` இடம்பெயர்க்கவும்.
> - **`seed` அளவுரு**: Responses API-இல் ஆதரிக்கப்படாது — எல்லா கோரிக்கைகளிலிருந்தும் நீக்கவும்.
> - **இதன் வழியாக கட்டமைக்கப்பட்ட வெளியீடு `text.format`**: பழைய மாடல்கள் `strict: true` JSON schema-களை நம்பகமாகச் செயல்படுத்தாமல் இருக்கலாம்.
> - **கருவி ஒருங்கிணைப்பு**: GPT-5+ கருவி அழைப்புகளை உள்ளக reasoning-இன் ஒரு பகுதியாக ஒருங்கிணைக்கிறது. Responses-இல் உள்ள பழைய மாடல்களும் செயல்படும்; ஆனால் இந்த ஆழமான ஒருங்கிணைப்பு அவற்றில் இல்லை.
> - **வெப்பநிலை வரம்புகள்**: இதற்கு இடம்பெயர்க்கும்போது `gpt-5`, temperature விடப்பட வேண்டும் அல்லது `1`ஆக அமைக்கப்பட வேண்டும். பழைய மாடல்களுக்கு இத்தகைய வரம்பு இல்லை.

### O-series reasoning மாடல்கள் (o1, o3-mini, o3, o4-mini)

O-series மாடல்களுக்கு தனித்துவமான அளவுரு வரம்புகள் உள்ளன. O-series மாடல்களை இலக்காகக் கொண்ட செயலிகளை இடம்பெயர்க்கும்போது:

- **`temperature`**: இது `1` (ஆக இருக்க வேண்டும் அல்லது விடப்பட வேண்டும்). O-series மாடல்கள் வேறு மதிப்புகளை ஏற்காது.
- **`max_completion_tokens` → `max_output_tokens`**: Azure-க்கே உரிய `max_completion_tokens` இதற்கு மாற வேண்டும் `max_output_tokens`. அதிக மதிப்புகளை அமைக்கவும் (4096+) ஏனெனில் reasoning token-களும் வரம்பில் கணக்கிடப்படுகின்றன.
- **`reasoning_effort`**: செயலி இதைப் பயன்படுத்தினால் `reasoning_effort` (குறைவு/நடுத்தரம்/அதிகம்), அதை அப்படியே வைத்திருக்கவும் — Responses API, O-series மாடல்களுக்கு இந்த அளவுருவை ஆதரிக்கிறது.
- **ஸ்ட்ரீமிங் நடத்தை**: O-series மாடல்கள், உரை delta நிகழ்வுகளை வெளியிடுவதற்கு முன் reasoning முடியும் வரை வெளியீட்டைத் தேக்கி வைக்கலாம். ஸ்ட்ரீமிங் தொடர்ந்து செயல்படும்; ஆனால் முதல் `response.output_text.delta` GPT மாடல்களுடன் ஒப்பிடுகையில் அதிக தாமதத்துடன் வரக்கூடும்.
- **`top_p`**: O-series-இல் ஆதரிக்கப்படாது — இருந்தால் நீக்கவும்.
- **கருவிப் பயன்பாடு**: O-series மாடல்கள் Responses API வழியாக GPT மாடல்களைப் போலவே கருவிகளை ஆதரிக்கின்றன; ஆனால் கருவி அழைப்பு ஒருங்கிணைப்பின் தரம் மாடலுக்கு மாடல் மாறுபடும்.

**செயல் — முன்கூட்டிய மாடல் ஆலோசனை**: ஸ்கேன் கட்டத்தில், செயலி எந்த மாடலை இலக்காகக் கொண்டுள்ளது என்பதைச் சரிபார்க்கவும் (deployment பெயர்கள், env vars, உள்ளமைவு). அந்த மாடல் `gpt-4.1` (gpt-4.1+ அல்ல)என்பதற்கு முந்தையதாக இருந்தால், பயனரிடம் முன்கூட்டியே தெரிவிக்கவும்:
- அவர்களின் தற்போதைய மாடலில் அடிப்படை உரை, அரட்டை, ஸ்ட்ரீமிங் மற்றும் கருவிகளுக்கு இடம்பெயர்வு செயல்படும்.
- புதிய மாடல்கள் (`gpt-5.1`, `gpt-5.2`) மேம்பட்ட கருவி ஒருங்கிணைப்பு, கட்டமைக்கப்பட்ட வெளியீட்டைச் செயல்படுத்துதல், reasoning மற்றும் பல பிராந்தியக் கிடைப்புத்தன்மை ஆகியவற்றை வழங்குகின்றன.
- தயாரானதும் deployment-ஐ மேம்படுத்துவது குறித்து அவர்கள் பரிசீலிக்கலாம் — இது இடம்பெயர்வைத் தடுக்காது.

மாடல் பதிப்பின் அடிப்படையில் இடம்பெயர்வைத் தடுக்கவோ மறுக்கவோ வேண்டாம். இந்த ஆலோசனை தகவலுக்காக மட்டுமே.

### GitHub Models, Responses API-ஐ ஆதரிக்காது

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) Responses API-ஐ ஆதரிக்காது.**

கோட்பேஸில் GitHub Models-க்கான குறியீட்டுப் பாதை இருந்தால் (சுட்டிக்காட்டும் `base_url` எனத் தேடவும் `models.github.ai` அல்லது `models.inference.ai.azure.com`), **முழுமையாக நீக்கவும்** இடம்பெயர்வின்போது. Responses API-க்கு Azure OpenAI, OpenAI அல்லது இணக்கமான உள்ளூர் endpoint தேவை (எ.கா., Responses ஆதரவுள்ள Ollama).

ஸ்கேனின்போது செய்ய வேண்டிய செயல்:
- நீக்க வேண்டிய GitHub Models குறியீட்டுப் பாதைகள் ஏதேனும் இருந்தால் அவற்றைக் குறிக்கவும்.

---

## கட்டமைப்புச் சட்டக இடம்பெயர்வு

பல செயலிகள் OpenAI-க்கு மேலாக உயர்நிலை கட்டமைப்புச் சட்டகங்களைப் பயன்படுத்துகின்றன. அவற்றை இடம்பெயர்க்கும்போது, அடிப்படை OpenAI அழைப்புகள் மட்டுமல்ல, கட்டமைப்புச் சட்டகத்தின் சொந்த API-யும் மாறும்.

### Microsoft Agent Framework (MAF)

**முதலில் உங்கள் MAF பதிப்பைச் சரிபார்க்கவும்** — நீங்கள் MAF 1.0.0+ பதிப்பிலா அல்லது 1.0.0-க்கு முந்தைய beta/rc பதிப்பிலா என்பதைப் பொறுத்தே இடம்பெயர்வு அமையும்.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ஏற்கெனவே Responses API-ஐப் பயன்படுத்துகிறது** — இடம்பெயர்வு தேவையில்லை. கோட்பேஸ் மரபுவழி `OpenAIChatCompletionClient` (ஐப் பயன்படுத்தினால், அது `chat.completions.create`)ஐப் பயன்படுத்துவதால், அதை மாற்றவும் `OpenAIChatClient`.

| முன்பு | பிறகு |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

உங்கள் பதிப்பைச் சரிபார்க்க: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0-க்கு முந்தையது (beta/rc வெளியீடுகள்)

MAF 1.0.0-க்கு முந்தைய பதிப்புகளில், `OpenAIChatClient` Chat Completions-ஐப் பயன்படுத்தியது. இதற்கு மேம்படுத்தவும் `agent-framework-openai>=1.0.0` இங்கு `OpenAIChatClient` இயல்பாகவே Responses API-ஐப் பயன்படுத்துகிறது.

வேறு மாற்றங்கள் தேவையில்லை — `Agent` மற்றும் கருவி API-கள் மாறாமல் இருக்கும்.

### LangChain (`langchain-openai`)

சேர்க்கவும் `use_responses_api=True` இதற்கு `ChatOpenAI()`. பதில் அணுகலையும் இதிலிருந்து மாற்றவும் `.content` இதற்கு `.text`.

| முன்பு | பிறகு |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

முழுமையான முன்/பின் குறியீட்டு எடுத்துக்காட்டுகளுக்கு, பார்க்கவும் [cheat-sheet.md](./references/cheat-sheet.md).

---

## முன்பக்க இடம்பெயர்வு வழிகாட்டுதல்

> **Responses API என்பது சேவையகப் பக்கப் பொறுப்பு.** உங்கள் Python பின்புறச் சேவையை இடம்பெயர்க்கவும்; உங்கள் பின்புறச் சேவை மெல்லிய இடைநிலை மட்டுமே என்றால் தவிர, முன்பக்கத்தின் HTTP ஒப்பந்தம் மாறாமல் இருக்க வேண்டும் — அப்படியானால், மொழிபெயர்ப்பு அடுக்கை நீக்க Responses கோரிக்கை வடிவத்தைப் பின்பற்றுவது குறித்து பரிசீலிக்கவும். முன்பக்கம் client-side key மூலம் OpenAI-ஐ நேரடியாக அழைத்தால், முதலில் அந்த அழைப்புகளைப் பின்புறச் சேவைக்கு மாற்றவும்.

### `@microsoft/ai-chat-protocol` நீக்க அறிவிப்பு

இந்த `@microsoft/ai-chat-protocol` npm தொகுப்பு நீக்கப்பட்டுள்ளது; இதற்குப் பதிலாக [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)ஐப் பயன்படுத்த வேண்டும். முன்பக்கத்தில் இதைச் சந்தித்தால்:

1. CDN script tag-ஐ மாற்றவும்:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. இதை நீக்கவும் `AIChatProtocolClient` உருவாக்கத்தை (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. இதற்குப் பதிலாக `client.getStreamedCompletion(messages)` நேரடி `fetch()` பின்புறச் சேவையின் ஸ்ட்ரீமிங் endpoint-க்கான அழைப்பைப் பயன்படுத்தவும்.
4. இதற்குப் பதிலாக `for await (const response of result)` ஐப் பயன்படுத்தவும் `for await (const chunk of readNDJSONStream(response.body))`.
5. பண்பு அணுகலை இதிலிருந்து மாற்றவும் `response.delta.content` / `response.error` இதற்கு `chunk.delta.content` / `chunk.error`.

---

## இலக்குகள்

- Azure OpenAI-க்கு எதிராக Chat Completions அல்லது மரபுவழி Completions-ஐப் பயன்படுத்தும் அனைத்து Python அழைப்பிடங்களையும் பட்டியலிடவும்.
- Python கோட்பேஸுக்கான இடம்பெயர்வுத் திட்டத்தையும் செயல்முறை வரிசையையும் முன்மொழியவும்.
- Responses API-க்கு மாற பாதுகாப்பான, குறைந்தபட்சத் திருத்தங்களைச் செய்யவும்.
- Responses வெளியீட்டுத் திட்டவடிவத்தைப் பயன்படுத்துமாறு அழைப்பாளர்களைப் புதுப்பிக்கவும்; பின்னோக்கிப் பொருந்தும் wrapper-கள் வேண்டாம்.
- சோதனைகளை இயக்கவும்/lint-களை இயக்கவும்; இடம்பெயர்வால் ஏற்பட்ட எளிய முறிவுகளைச் சரிசெய்யவும்.
- சிறிய, மதிப்பாய்வு செய்ய எளிதான மாற்றத் தொகுப்புகளைத் தயாரித்து, வேறுபாடுகளுடன் இறுதிச் சுருக்கத்தை வழங்கவும் (commit செய்ய வேண்டாம்).

---

## பாதுகாப்பு வரம்புகள்

- git பணியிடத்திற்குள் உள்ள கோப்புகளை மட்டுமே மாற்றவும். அதற்கு வெளியே ஒருபோதும் எழுத வேண்டாம்.
- பின்னோக்கிப் பொருந்தக்கூடிய இடைநிலைத் தீர்வுகளைப் பாதுகாக்க வேண்டாம்; குறியீட்டை புதிய API வடிவத்துக்கு இடம்பெயர்க்கவும்.
- நீக்கப்பட்டவற்றின் நினைவுச் சின்னமாக/மாற்றக் கருத்துகளையோ காப்புக் கோப்புகளையோ விட்டுவிட வேண்டாம்.
- முன்பு ஸ்ட்ரீமிங் பயன்படுத்தப்பட்டிருந்தால் அதன் செயல்முறையைப் பாதுகாக்கவும்; இல்லையெனில் ஸ்ட்ரீமிங் அல்லாத முறையைப் பயன்படுத்தவும்.
- ஒப்புதல் முறை இயக்கப்பட்டிருந்தால், கட்டளைகள் அல்லது பிணைய அழைப்புகளை இயக்குவதற்கு முன் அனுமதி கேட்கவும்.
- இயக்க வேண்டாம் `git add`/`git commit`/`git push`; பணியிடத்தில் மட்டும் திருத்தங்களைச் செய்யவும்.

---

## படி 0: Azure OpenAI Client இடம்பெயர்வு (முன்தேவை)

கோட்பேஸ் இதைப் பயன்படுத்தினால் `AzureOpenAI` அல்லது `AsyncAzureOpenAI` constructors, முதலில் நிலையான `OpenAI` / `AsyncOpenAI` constructors-க்கு மாற்றவும். Azure-க்கே உரிய constructors நீக்கப்படுகின்றன `openai>=1.108.1`.

### ஏன் v1 API பாதை?

புதிய `/openai/v1` endpoint, இதற்குப் பதிலாக நிலையான `OpenAI()` client-ஐப் பயன்படுத்துகிறது `AzureOpenAI()`, இதற்கு `api_version` அளவுரு தேவையில்லை; OpenAI மற்றும் Azure OpenAI இரண்டிலும் ஒரேபோல் செயல்படுகிறது. ஒரே client குறியீடு எதிர்காலத்துக்கும் உகந்தது — பதிப்பு நிர்வாகம் தேவையில்லை.

### முக்கிய மாற்றங்கள்

| முன்பு | பிறகு |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | முழுமையாக நீக்கவும் |

### துப்புரவுப் பட்டியல்

- நீக்கவும் `api_version` client உருவாக்கத்திலிருந்து argument-ஐ.
- நீக்கவும் `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` சூழல் மாறிகளை `.env`, app settings மற்றும் Bicep/உள்கட்டமைப்புக் கோப்புகளிலிருந்து.
- மறுபெயரிடவும் `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` இல் `.env`, app settings, Bicep/உள்கட்டமைப்பு மற்றும் சோதனை fixture-களில் (நிலையான Azure Identity SDK மரபு).
- உறுதிசெய்யவும் `openai>=1.108.1` இல் `requirements.txt` அல்லது `pyproject.toml`.

### சூழல் மாறி இடம்பெயர்வு

| பழைய env var | செயல் | குறிப்புகள் |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **நீக்கவும்** | v1 endpoint-இல் `api_version` தேவையில்லை |
| `AZURE_OPENAI_API_VERSION` | **நீக்கவும்** | மேலே உள்ளதைப் போன்றதே |
| `AZURE_OPENAI_CLIENT_ID` | **மறுபெயரிடவும்** → `AZURE_CLIENT_ID` | இதற்கான நிலையான Azure Identity SDK மரபு `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **வைத்திருக்கவும்** | உருவாக்கத்துக்கு இன்னும் தேவை `base_url` கட்டமைப்பு |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **வைத்திருக்கவும்** | இவ்வாறு பயன்படுத்தப்படுகிறது `model` param ஆக `responses.create` |
| `AZURE_OPENAI_API_KEY` | **வைத்திருக்கவும்** | இவ்வாறு பயன்படுத்தப்படுகிறது `api_key` key அடிப்படையிலான அங்கீகாரத்துக்கு |

client அமைப்புக் குறியீட்டு எடுத்துக்காட்டுகளுக்கு (ஒத்திசைவு, ஒத்திசைவற்றது, EntraID, API key, பல-வாடிக்கையாளர்), பார்க்கவும் [cheat-sheet.md](./references/cheat-sheet.md).

---

## படி 1: மரபுவழி அழைப்பிடங்களைக் கண்டறிதல்

இயக்கவும் [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) இடம்பெயர்க்க வேண்டிய அனைத்து அழைப்பிடங்களையும் கண்டறிய script-ஐ:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

அல்லது இந்தத் தேடல்களை கைமுறையாக இயக்கவும் — ஒவ்வொரு பொருத்தமும் இடம்பெயர்வு இலக்காகும்:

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

### கண்டறிதல் விதிகள் (கண்டறிந்து மீண்டும் எழுதுதல்)

- **Chat Completions client**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure client constructors**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **கருவிகள்**: உள்ளமைக்கப்பட்ட வடிவிலுள்ள function-calling கருவி வரையறைகளை (`{"type": "function", "function": {"name": ...}}`) தட்டையான Responses வடிவத்துக்கு மாற்றவும் (`{"type": "function", "name": ...}`); பயன்படுத்தவும் `tool_choice`; கருவி முடிவுகளை `{"type": "function_call_output", "call_id": ..., "output": ...}` உருப்படிகளாகத் திருப்பவும் (அல்ல `{"role": "tool", ...}`).
- **கருவி அழைப்பு-திரும்புச் சுற்றுகள்**: மாதிரி செயல்பாட்டு அழைப்புகளைத் திருப்பி அளிக்கும்போது, சேர்க்கவும் `response.output` உரையாடலுக்கான உருப்படிகளை (கைமுறையான `{"role": "assistant", "tool_calls": [...]}` அகராதியை)பின்னர் ஒவ்வொரு முடிவுக்கும் உருப்படிகளைச் சேர்க்கவும். `function_call_output` உருப்படிகள்
- **சில எடுத்துக்காட்டு கருவிகள்**: உரையாடலில் முன்கூட்டியே எழுதப்பட்ட கருவி அழைப்பு எடுத்துக்காட்டுகள் இருந்தால், அவற்றை இவ்வாறு மாற்றவும் `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` உருப்படிகள். ID-கள் இதிலிருந்து தொடங்க வேண்டும் `fc_`.
- **`pydantic_function_tool()`**: இந்த உதவி நிரல் இன்னும் பழைய உள்ளமைக்கப்பட்ட வடிவத்தை உருவாக்குகிறது; இது **இணக்கமற்றது** உடன் `responses.create()`. கைமுறை கருவி வரையறைகள் அல்லது தட்டையாக்கும் wrapper-ஐப் பயன்படுத்தவும்.
- **பல-சுற்று**: பயன்பாட்டில் உரையாடல் வரலாற்றைப் பராமரிக்கவும்; முந்தைய சுற்றுகளை இதன் வழியாக அனுப்பவும் `input` உருப்படிகள்.
- **வடிவமைப்பு**: Chat-இன் உயர்நிலை `response_format` ஐ `text.format` ஆக Responses-இல் மாற்றவும். நிலையான வடிவம்: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **உள்ளடக்க உருப்படிகள்**: Chat-ஐ `content[].type: "text"` Responses-ஆக மாற்றவும் `content[].type: "input_text"` பயனர்/அமைப்பு சுற்றுகளுக்கு.
- **பட உள்ளடக்க உருப்படிகள்**: Chat-ஐ `content[].type: "image_url"` Responses-ஆக மாற்றவும் `content[].type: "input_image"`. `image_url` புலம் உள்ளமைக்கப்பட்ட பொருளிலிருந்து `{"url": "..."}` எளிய உரையாக மாறுகிறது. முன்/பின் எடுத்துக்காட்டுகளுக்கு ஏமாற்றுத் தாளைப் பார்க்கவும்.
- **காரணமறிதல் முயற்சி**: **ஏற்கெனவே இருந்தால் மட்டுமே இடமாற்றம் செய்யவும் `reasoning` அசல் குறியீட்டில்**.
- **உள்ளடக்க வடிகட்டி பிழைக் கையாளல்**: பிழை உடலின் கட்டமைப்பு மாறியுள்ளது. Chat Completions பயன்படுத்தியது `error.body["innererror"]["content_filter_result"]` (ஒருமை); Responses API பயன்படுத்துவது `error.body["content_filters"][0]["content_filter_results"]` (ஒரு வரிசைக்குள் பன்மை)அணுகும் குறியீடு `innererror` ஏற்படுத்தும் `KeyError`. புதிய பாதையைப் பயன்படுத்துமாறு மாற்றவும்.
- **நேரடி HTTP அழைப்புகள்**: பயன்பாடு Azure OpenAI REST API-ஐ நேரடியாக அழைத்தால் (இதன் வழியாக `requests`, `httpx`போன்றவை.) பயன்படுத்தி `/openai/deployments/{name}/chat/completions?api-version=...`ஆக மாற்றவும் `/openai/v1/responses`. கோரிக்கை உடல் மாறுகிறது: `messages` → `input`சேர்க்கவும் `max_output_tokens` மற்றும் `store: false`நீக்கவும் `api-version` வினவல் அளவுரு. பதில் உடல் மாறுகிறது: `choices[0].message.content` → `output[0].content[0].text` (குறிப்பு: `output_text` இது SDK வசதிக்கான பண்பு; நேரடி REST JSON-இல் இல்லை).

---

## படி 2: இடமாற்றத்தைச் செயல்படுத்தவும்

### இடமாற்றக் குறிப்புகள் (Chat Completions → Responses)

- **ஏன் இடமாற்றம் செய்ய வேண்டும்**: Responses என்பது உரை, கருவிகள், ஸ்ட்ரீமிங் ஆகியவற்றுக்கான ஒருங்கிணைந்த API; Chat Completions பழையது. GPT-5 உடன் சிறந்த செயல்திறனுக்கு Responses அவசியம்.
- **HTTP**: Azure endpoint இதிலிருந்து மாறுகிறது `/openai/deployments/{name}/chat/completions` ஆக `/openai/v1/responses`.
- **புலங்கள்**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` மாறாமல் இருக்கும்.
- **வடிவமைப்பு**: `response_format` → `text.format` சரியான பொருளுடன்.
- **உள்ளடக்க உருப்படிகள்**: Chat-ஐ `content[].type: "text"` Responses-ஆக மாற்றவும் `content[].type: "input_text"` அமைப்பு/பயனர் சுற்றுகளுக்கு.
- **பட உள்ளடக்க உருப்படிகள்**: Chat-ஐ `content[].type: "image_url"` Responses-ஆக மாற்றவும் `content[].type: "input_image"`. இதைத் தட்டையாக்கவும் `image_url` புலத்தை `{"image_url": {"url": "..."}}` ஆக `{"image_url": "..."}` (எளிய உரை — HTTPS URL அல்லது `data:image/...;base64,...` data URI).

### அளவுரு வரைபடக் குறிப்பு

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (உருப்படிகளின் வரிசை) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (பொருள்) |
| `temperature` | `temperature` (மாற்றமில்லை) |
| `stop` | `stop` (மாற்றமில்லை) |
| `frequency_penalty` | `frequency_penalty` (மாற்றமில்லை) |
| `presence_penalty` | `presence_penalty` (மாற்றமில்லை) |
| `tools` / செயல்பாட்டு அழைப்பு | `tools` (மாற்றமில்லை) |
| `seed` | **நீக்கவும்** (ஆதரிக்கப்படாது) |
| `store` | `store` (இதற்கு அமைக்கவும் `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (தட்டையான உரை) |

முழுமையான முன்/பின் குறியீட்டு எடுத்துக்காட்டுகளுக்கு, பார்க்கவும் [cheat-sheet.md](./references/cheat-sheet.md).

சோதனை உள்கட்டமைப்பு இடமாற்றத்திற்கு (mocks, snapshots, assertions)பார்க்கவும் [test-migration.md](./references/test-migration.md).

சிக்கல்களைத் தீர்க்கும் தகவல்கள் மற்றும் எதிர்பாராத நிலைகளுக்கு, பார்க்கவும் [troubleshooting.md](./references/troubleshooting.md).

---

## தரவு தக்கவைப்பு மற்றும் நிலை

- அமைக்கவும் `store: false` அனைத்து Responses கோரிக்கைகளிலும்.
- முந்தைய செய்தி ID-கள் அல்லது சேவையகத்தில் சேமிக்கப்பட்ட சூழலை நம்ப வேண்டாம்; நிலையை கிளையன்ட் நிர்வகிக்கட்டும், மேலும் metadata-ஐக் குறைக்கவும்.

---

## ஏற்பு அளவுகோல்கள்

### குறியீட்டு நிலை நுழைவாயில்கள் (அனைத்தும் தேர்ச்சி பெற வேண்டும்)

- [ ] இதற்கான பொருத்தங்கள் பூஜ்ஜியம் `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` இடமாற்றிய கோப்புகளில்.
- [ ] இதற்கான பொருத்தங்கள் பூஜ்ஜியம் `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — அனைத்து கட்டமைப்பாளர்களும் இதைப் பயன்படுத்த வேண்டும் `OpenAI`/`AsyncOpenAI` v1 endpoint உடன்.
- [ ] இதற்கான பொருத்தங்கள் பூஜ்ஜியம் `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models குறியீட்டுப் பாதைகள் அகற்றப்பட்டன.
- [ ] இதற்கான பொருத்தங்கள் பூஜ்ஜியம் `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ குறியீடு இதைப் பயன்படுத்துகிறது `OpenAIChatClient` (இது Responses API-ஐப் பயன்படுத்துகிறது). 1.0.0-க்கு முந்தைய பதிப்பில் இருந்தால், மேம்படுத்தவும் `agent-framework-openai>=1.0.0`.
- [ ] அனைத்து `ChatOpenAI(...)` அழைப்புகளிலும் இடம்பெற வேண்டும் `use_responses_api=True`.
- [ ] இதற்கான பொருத்தங்கள் பூஜ்ஜியம் `rg "choices\[0\]"` — அனைத்து பதில் அணுகலும் இதைப் பயன்படுத்துகிறது `resp.output_text` அல்லது Responses வெளியீட்டுத் திட்டத்தை.
- [ ] உயர்நிலையில் `response_format` இல்லை; அனைத்து கட்டமைக்கப்பட்ட வெளியீடும் இதைப் பயன்படுத்துகிறது `text={"format": {...}}`.
- [ ] `openai>=1.108.1` மற்றும் `azure-identity` இதில் `requirements.txt` அல்லது `pyproject.toml`; சார்புகள் மீண்டும் நிறுவப்பட்டன.
- [ ] `store=False` ஒவ்வொரு `responses.create` அழைப்பிலும் அமைக்கவும்.
- [ ] இல்லை `api_version` கிளையன்ட் உருவாக்கத்தில்; `AZURE_OPENAI_API_VERSION` சூழல் கோப்புகள் மற்றும் உள்கட்டமைப்பிலிருந்து அகற்றப்பட்டது.

### சோதனை உள்கட்டமைப்பு நுழைவாயில்கள் (அனைத்தும் தேர்ச்சி பெற வேண்டும்)

- [ ] இதற்கான பொருத்தங்கள் பூஜ்ஜியம் `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] இதற்கான பொருத்தங்கள் பூஜ்ஜியம் `rg "_azure_ad_token_provider" tests/` — உறுதிப்படுத்தல்கள் இதைச் சரிபார்க்குமாறு புதுப்பிக்கப்பட்டன `isinstance(client, AsyncOpenAI)` அல்லது `base_url`.
- [ ] இதற்கான பொருத்தங்கள் பூஜ்ஜியம் `rg "prompt_filter_results|content_filter_results" tests/` — Azure-க்கே உரிய filter mocks அகற்றப்பட்டன.
- [ ] Mock fixtures இதைப் பயன்படுத்துகின்றன `kwargs.get("input")` அல்ல `kwargs.get("messages")`.
- [ ] Snapshot / கோல்டன் கோப்புகள் Responses streaming வடிவத்துக்கு புதுப்பிக்கப்பட்டன (இல்லை `choices[0]`, `function_call`, `logprobs`போன்றவை.).
- [ ] `pytest` அனைத்து சோதனைப் புதுப்பிப்புகளுக்குப் பிறகு, பூஜ்ஜிய தோல்விகளுடன் தேர்ச்சி பெறுகிறது.

### நடத்தை நுழைவாயில்கள் (கைமுறையாகவோ சோதனை harness மூலமாகவோ சரிபார்க்கவும்)

- [ ] **அடிப்படை நிறைவு**: ஸ்ட்ரீமிங் அல்லாதது `responses.create` வெறுமையல்லாததைத் திருப்பி அளிக்கிறது `output_text`.
- [ ] **ஸ்ட்ரீம் ஒத்திசைவு**: அசல் குறியீடு ஸ்ட்ரீமிங்கைப் பயன்படுத்தியிருந்தால், இடமாற்றிய குறியீடும் ஸ்ட்ரீம் செய்து, `response.output_text.delta` வெறுமையல்லாத delta-களுடன் நிகழ்வுகளை வழங்கும்.
- [ ] **கட்டமைக்கப்பட்ட வெளியீடு**: பயன்படுத்தினால் `text.format` உடன் `json_schema`, `json.loads(resp.output_text)` வெற்றிகரமாக முடிந்து, திட்டத்துடன் பொருந்துகிறது.
- [ ] **கருவி அழைப்பு சுழற்சி**: கருவிகள் பயன்படுத்தப்பட்டால், மாதிரி கருவி அழைப்புகளை வழங்குகிறது, பயன்பாடு அவற்றைச் செயல்படுத்துகிறது, மேலும் தொடர்க் கோரிக்கை இறுதி பதிலைத் திருப்பி அளிக்கிறது `output_text` (முடிவற்ற சுழற்சி இல்லை).
- [ ] **ஒத்திசைவற்ற செயல்பாட்டு ஒத்திசைவு**: என்றால் `AsyncAzureOpenAI` பயன்படுத்தப்பட்டது, `AsyncOpenAI` இதனுடன் இணையானது செயல்படுகிறது `await`.
- [ ] **பிழை விகிதம்**: புதிய 400 பிழைகள் இல்லை/401/இடமாற்றத்திற்கு முந்தைய அடிப்படை அளவுடன் ஒப்பிடும்போது 404 பிழைகள் இல்லை.

### வழங்க வேண்டியவை

- சுருக்கத்தில் திருத்தப்பட்ட கோப்புகள், பழைய அழைப்பு இடங்களின் முன்/பின் எண்ணிக்கைகள், அடுத்த படிகள் ஆகியவை அடங்கும்.
- மாற்றங்கள் செயல்பாட்டு மரத்தில் செய்யப்பட்ட திருத்தங்கள் மட்டுமே (commit-கள் இல்லை).

---

## SDK பதிப்பு தேவைகள்

| தொகுப்பு | குறைந்தபட்ச பதிப்பு |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | சமீபத்தியது (EntraID அங்கீகாரத்திற்காக) |

---

## மேற்கோள்கள்

- [ஏமாற்றுத் தாள் — அனைத்து குறியீட்டு துணுக்குகளும்](./references/cheat-sheet.md)
- [சோதனை இடமாற்றம் — mocks, snapshots, assertions](./references/test-migration.md)
- [சிக்கல் தீர்த்தல் — பிழைகள், அபாய அட்டவணை, எதிர்பாராத நிலைகள்](./references/troubleshooting.md)
- [detect_legacy.py — தானியங்கி ஸ்கேனர்](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API ஆவணங்கள்](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API பதிப்பு வாழ்க்கைச்சுழற்சி](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API குறிப்பு](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->