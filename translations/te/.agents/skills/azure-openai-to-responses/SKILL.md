---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions నుండి Responses APIకి Python యాప్‌లను మైగ్రేట్ చేయండి

> **అధికారిక మార్గదర్శకం — ఖచ్చితంగా అనుసరించండి**
>
> Azure OpenAI Chat Completions ఉపయోగించే Python కోడ్‌బేస్‌లను
> ఏకీకృత Responses APIకి ఈ స్కిల్ మైగ్రేట్ చేస్తుంది. ఈ సూచనలను ఖచ్చితంగా అనుసరించండి.
> పారామీటర్ మ్యాపింగ్‌లను ఊహించవద్దు లేదా API రూపాలను కల్పించవద్దు.

---

## ఎప్పుడు ఉపయోగించాలి

వినియోగదారు ఈ పనులు చేయాలనుకున్నప్పుడు ఈ స్కిల్‌ను సక్రియం చేయండి:
- Azure OpenAI Chat Completions నుండి Responses APIకి Python యాప్‌ను మైగ్రేట్ చేయడం
- Azure OpenAIతో తాజా API రూపాన్ని ఉపయోగించేలా Python OpenAI SDKని అప్‌గ్రేడ్ చేయడం
- Azureలో Responses అవసరమయ్యే GPT-5 లేదా తదుపరి మోడళ్ల కోసం Python కోడ్‌ను సిద్ధం చేయడం
- వీటి నుంచి మారండి `AzureOpenAI`/`AsyncAzureOpenAI` ప్రామాణిక `OpenAI`/`AsyncOpenAI` v1 ఎండ్‌పాయింట్‌తో ఉన్న క్లయింట్‌కు
- వీటికి సంబంధించిన నిలిపివేత హెచ్చరికలను సరిచేయడం `AzureOpenAI` కన్‌స్ట్రక్టర్లు లేదా `api_version`

---

## ⚠️ మోడల్ అనుకూలత — ముందుగా తనిఖీ చేయండి

> **మైగ్రేట్ చేయడానికి ముందు, మీ Azure OpenAI డిప్లాయ్‌మెంట్ Responses APIకి మద్దతిస్తుందో లేదో నిర్ధారించండి.**

### 1. మీ డిప్లాయ్‌మెంట్‌ను త్వరితంగా పరీక్షించండి (అత్యంత వేగవంతమైనది)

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

> **గమనిక**: `max_output_tokens` కనీసం **16 ఉండాలి** Azure OpenAIలో. 16 కంటే తక్కువ విలువలు 400 లోపాన్ని ఇస్తాయి. త్వరిత పరీక్షల కోసం 50+ ఉపయోగించండి.

ఇది 404 ఇస్తే, డిప్లాయ్‌మెంట్ మోడల్ ఇంకా Responsesకు మద్దతు ఇవ్వడం లేదు — దిగువ సూచనను చూడండి లేదా మద్దతున్న మోడల్‌తో మళ్లీ డిప్లాయ్ చేయండి.

### 2. మీ ప్రాంతంలో అందుబాటులో ఉన్న మోడళ్లను తనిఖీ చేయండి (సిఫార్సు చేయబడింది)

మీ నిర్దిష్ట ప్రాంతంలో Responses APIకి మద్దతు ఉన్న మోడళ్లను తెలుసుకోవడానికి అంతర్నిర్మిత మోడల్ అనుకూలత సాధనాన్ని అమలు చేయండి:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

ఇది Azure ARMను ప్రత్యక్షంగా ప్రశ్నించి అనుకూలత పట్టికను చూపుతుంది — ఏ మోడళ్లు Responses, నిర్మిత అవుట్‌పుట్, టూల్స్ మొదలైన వాటికి మద్దతిస్తాయో. ఫలితాలను కుదించడానికి `--filter gpt-5.1,gpt-5.2` ఉపయోగించండి లేదా స్క్రిప్టింగ్ కోసం `--json` ఉపయోగించండి.

### 3. మోడళ్ల మద్దతుకు సంబంధించిన పూర్తి సూచన

- **ప్రత్యక్ష ప్రశ్న**: `python migrate.py models` (పైన చూడండి — ప్రాంతానికనుగుణంగా, ఎల్లప్పుడూ తాజాగా ఉంటుంది)
- **లభ్యతను చూడండి**: [మోడళ్ల సారాంశ పట్టిక మరియు ప్రాంతాలవారీ లభ్యత](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **త్వరిత ప్రారంభం మరియు మార్గదర్శకం**: **https://aka.ms/openai/start**

### ⚠️ పాత మోడళ్ల పరిమితులు

> **హెచ్చరిక**: పాత మోడళ్లు (ఇవి `gpt-4.1`) కు ముందువి; Responses API ఫీచర్లన్నింటికీ పూర్తిగా మద్దతివ్వకపోవచ్చు.
>
> పాత మోడళ్లలో తెలిసిన పరిమితులు:
> - **`reasoning` పారామీటర్**: రీజనింగ్ కాని అనేక మోడళ్లలో మద్దతు లేదు. అసలు కోడ్‌లో ఇప్పటికే ఉన్నప్పుడే `reasoning` దాన్ని మైగ్రేట్ చేయండి.
> - **`seed` పారామీటర్**: Responses APIలో అసలు మద్దతు లేదు — అన్ని అభ్యర్థనల నుంచీ తీసివేయండి.
> - **ద్వారా నిర్మిత అవుట్‌పుట్ `text.format`**: పాత మోడళ్లు `strict: true` JSON స్కీమాలను విశ్వసనీయంగా అమలు చేయకపోవచ్చు.
> - **టూల్ ఆర్కెస్ట్రేషన్**: GPT-5+ అంతర్గత రీజనింగ్‌లో భాగంగా టూల్ కాల్‌లను సమన్వయపరుస్తుంది. Responses ఉపయోగించే പഴയ మోడళ్లు పనిచేస్తాయి, కానీ ఈ లోతైన సమీకరణ ఉండదు.
> - **టెంపరేచర్ పరిమితులు**: కు మైగ్రేట్ చేసేటప్పుడు `gpt-5`, temperature తప్పనిసరిగా వదిలేయాలి లేదా `1`గా సెట్ చేయాలి. పాత మోడళ్లకు అలాంటి పరిమితి లేదు.

### O-సిరీస్ రీజనింగ్ మోడళ్లు (o1, o3-mini, o3, o4-mini)

O-సిరీస్ మోడళ్లకు ప్రత్యేక పారామీటర్ పరిమితులు ఉంటాయి. O-సిరీస్ మోడళ్లను లక్ష్యంగా చేసుకున్న యాప్‌లను మైగ్రేట్ చేసేటప్పుడు:

- **`temperature`**: తప్పనిసరిగా `1` (గా ఉండాలి లేదా వదిలేయాలి). O-సిరీస్ మోడళ్లు ఇతర విలువలను అంగీకరించవు.
- **`max_completion_tokens` → `max_output_tokens`**: Azure-ప్రత్యేకమైన `max_completion_tokens` ను ఉపయోగించే యాప్‌లు తప్పనిసరిగా `max_output_tokens`కి మారాలి. అధిక విలువలను సెట్ చేయండి (4096+) ఎందుకంటే రీజనింగ్ టోకెన్‌లు పరిమితిలో లెక్కించబడతాయి.
- **`reasoning_effort`**: యాప్ ఉపయోగిస్తే `reasoning_effort` (తక్కువ/మధ్యస్థ/అధిక), అలాగే ఉంచండి — Responses API O-సిరీస్ మోడళ్లకు ఈ పారామీటర్‌కు మద్దతిస్తుంది.
- **స్ట్రీమింగ్ ప్రవర్తన**: టెキ్స్ట్ డెల్టా ఈవెంట్‌లను పంపే ముందు రీజనింగ్ పూర్తయ్యే వరకు O-సిరీస్ మోడళ్లు అవుట్‌పుట్‌ను బఫర్ చేయవచ్చు. స్ట్రీమింగ్ పనిచేస్తుంది, కానీ మొదటి `response.output_text.delta` GPT మోడళ్లతో పోలిస్తే ఎక్కువ ఆలస్యంతో రావచ్చు.
- **`top_p`**: O-సిరీస్‌లో మద్దతు లేదు — ఉంటే తీసివేయండి.
- **టూల్ వినియోగం**: Responses API ద్వారా O-సిరీస్ మోడళ్లు GPT మోడళ్ల మాదిరిగానే టూల్స్‌కు మద్దతిస్తాయి, అయితే టూల్ కాల్‌ల సమన్వయ నాణ్యత మోడల్‌ను బట్టి మారుతుంది.

**చర్య — మోడల్ గురించి ముందస్తు సూచన**: స్కాన్ దశలో, యాప్ లక్ష్యంగా చేసుకున్న మోడల్‌ను తనిఖీ చేయండి (డిప్లాయ్‌మెంట్ పేర్లు, env vars, కాన్ఫిగరేషన్). మోడల్ `gpt-4.1` (కంటే పాతదైతే), వినియోగదారుకు ముందుగానే తెలియజేయండి:
- వారి ప్రస్తుత మోడల్‌లో ప్రాథమిక టెక్స్ట్, చాట్, స్ట్రీమింగ్, టూల్స్ కోసం మైగ్రేషన్ పనిచేస్తుంది.
- కొత్త మోడళ్లు (`gpt-5.1`, `gpt-5.2`) మెరుగైన టూల్ ఆర్కెస్ట్రేషన్, నిర్మిత అవుట్‌పుట్ అమలు, రీజనింగ్, మరియు ప్రాంతాల మధ్య లభ్యతను అందిస్తాయి.
- సిద్ధమైనప్పుడు తమ డిప్లాయ్‌మెంట్‌ను అప్‌గ్రేడ్ చేయడాన్ని వారు పరిగణించాలి — ఇది మైగ్రేషన్‌ను అడ్డుకోదు.

మోడల్ వెర్షన్ ఆధారంగా మైగ్రేషన్‌ను ఆపవద్దు లేదా తిరస్కరించవద్దు. ఈ సూచన కేవలం సమాచారానికే.

### GitHub Modelsకు Responses APIకి మద్దతు లేదు

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) కు Responses APIకి మద్దతు లేదు.**

కోడ్‌బేస్‌లో GitHub Models కోడ్ మార్గం ఉంటే (దీన్ని వెతకండి `base_url` ఇది సూచించేది `models.github.ai` లేదా `models.inference.ai.azure.com`), **దాన్ని పూర్తిగా తీసివేయండి** మైగ్రేషన్ సమయంలో. Responses APIకి Azure OpenAI, OpenAI లేదా అనుకూలమైన స్థానిక ఎండ్‌పాయింట్ అవసరం (ఉదా., Responses మద్దతుతో Ollama).

స్కాన్ సమయంలో చేయాల్సిన చర్య:
- తీసివేయాల్సిన GitHub Models కోడ్ మార్గాలను గుర్తించండి.

---

## ఫ్రేమ్‌వర్క్ మైగ్రేషన్

చాలా యాప్‌లు OpenAI పైన ఉన్నత-స్థాయి ఫ్రేమ్‌వర్క్‌లను ఉపయోగిస్తాయి. వీటిని మైగ్రేట్ చేసేటప్పుడు, కేవలం అంతర్లీన OpenAI కాల్‌లే కాకుండా ఫ్రేమ్‌వర్క్‌కు సంబంధించిన API మార్పులను కూడా పరిగణించాలి.

### Microsoft Agent Framework (MAF)

**ముందుగా మీ MAF వెర్షన్‌ను తనిఖీ చేయండి** — మీరు MAF 1.0.0+లో ఉన్నారా లేదా 1.0.0కు ముందు బీటా/rcలో ఉన్నారా అనే దానిపై మైగ్రేషన్ ఆధారపడి ఉంటుంది.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ఇప్పటికే Responses APIని ఉపయోగిస్తుంది** — మైగ్రేషన్ అవసరం లేదు. కోడ్‌బేస్ పాతదాన్ని ఉపయోగిస్తే `OpenAIChatCompletionClient` (ఇది ఉపయోగించేది `chat.completions.create`), దాని స్థానంలో దీన్ని పెట్టండి `OpenAIChatClient`.

| ముందు | తర్వాత |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

మీ వెర్షన్‌ను తనిఖీ చేయడానికి: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0కు ముందు (బీటా/rc విడుదలలు)

1.0.0కు ముందు MAFలో, `OpenAIChatClient` Chat Completionsను ఉపయోగించేది. దీనికి అప్‌గ్రేడ్ చేయండి `agent-framework-openai>=1.0.0` ఇక్కడ `OpenAIChatClient` డిఫాల్ట్‌గా Responses APIని ఉపయోగిస్తుంది.

ఇతర మార్పులు అవసరం లేదు — `Agent` మరియు టూల్ APIలు అలాగే ఉంటాయి.

### LangChain (`langchain-openai`)

జోడించండి `use_responses_api=True` కు `ChatOpenAI()`. అలాగే స్పందనను పొందే విధానాన్ని దీని నుంచి మార్చండి `.content` కు `.text`.

| ముందు | తర్వాత |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

పూర్తి ముందు/తర్వాతి కోడ్ ఉదాహరణల కోసం చూడండి [cheat-sheet.md](./references/cheat-sheet.md).

---

## ఫ్రంట్‌ఎండ్ మైగ్రేషన్ మార్గదర్శకం

> **Responses API అనేది సర్వర్-సైడ్ అంశం.** మీ Python బ్యాకెండ్‌ను మైగ్రేట్ చేయండి; మీ బ్యాకెండ్ కేవలం అభ్యర్థనలను నేరుగా పంపే పలుచని పొర అయితే తప్ప, ఫ్రంట్‌ఎండ్ HTTP ఒప్పందాన్ని యథాతథంగా ఉంచాలి — అటువంటప్పుడు, అనువాద పొరను తొలగించేందుకు Responses అభ్యర్థన రూపాన్ని స్వీకరించడాన్ని పరిగణించండి. ఫ్రంట్‌ఎండ్ క్లయింట్-సైడ్ కీతో నేరుగా OpenAIని పిలిస్తే, ఆ కాల్‌లను ముందుగా బ్యాకెండ్‌కు తరలించండి.

### `@microsoft/ai-chat-protocol` నిలిపివేత

ఈ `@microsoft/ai-chat-protocol` npm ప్యాకేజీ నిలిపివేయబడింది; దాని స్థానంలో దీన్ని ఉపయోగించాలి [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). ఫ్రంట్‌ఎండ్‌లో ఇది కనిపిస్తే:

1. CDN స్క్రిప్ట్ ట్యాగ్‌ను భర్తీ చేయండి:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. దీన్ని తీసివేయండి `AIChatProtocolClient` ఇన్‌స్టాన్షియేషన్ (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. దీన్ని భర్తీ చేయండి `client.getStreamedCompletion(messages)` బ్యాకెండ్ స్ట్రీమింగ్ ఎండ్‌పాయింట్‌కు నేరుగా చేసే `fetch()` కాల్‌తో
4. దీన్ని భర్తీ చేయండి `for await (const response of result)` దీనితో `for await (const chunk of readNDJSONStream(response.body))`.
5. ప్రాపర్టీని పొందే విధానాన్ని దీని నుంచి మార్చండి `response.delta.content` / `response.error` కు `chunk.delta.content` / `chunk.error`.

---

## లక్ష్యాలు

- Azure OpenAIతో Chat Completions లేదా పాత Completions ఉపయోగించే Python కాల్ స్థలాలన్నింటినీ గుర్తించండి.
- Python కోడ్‌బేస్ కోసం మైగ్రేషన్ ప్రణాళిక మరియు క్రమాన్ని ప్రతిపాదించండి.
- Responses APIకి మారేందుకు సురక్షితమైన, కనిష్ఠ మార్పులు చేయండి.
- Responses అవుట్‌పుట్ స్కీమాను వినియోగించేలా కాలర్‌లను నవీకరించండి; పాత వెర్షన్‌లతో వెనుకబడిన అనుకూలత కోసం ర్యాపర్‌లను జోడించవద్దు.
- పరీక్షలు మరియు/లింట్‌లను అమలు చేయండి; మైగ్రేషన్ వల్ల వచ్చిన చిన్న సమస్యలను సరిచేయండి.
- చిన్నగా, సమీక్షించదగిన మార్పుల సమూహాలను సిద్ధం చేసి, diffలతో తుది సారాంశాన్ని ఇవ్వండి (కమిట్ చేయవద్దు).

---

## నియమ పరిమితులు

- Git వర్క్‌స్పేస్‌లోని ఫైళ్లను మాత్రమే మార్చండి. దాని వెలుపల ఎప్పుడూ రాయవద్దు.
- వెనుకబడిన అనుకూలత కోసం తాత్కాలిక షిమ్‌లను ఉంచవద్దు; కోడ్‌ను కొత్త API రూపానికి మైగ్రేట్ చేయండి.
- తొలగించిన కోడ్‌కు సంబంధించిన అవశేష/మార్పిడి వ్యాఖ్యలు లేదా బ్యాకప్ ఫైళ్లను ఉంచవద్దు.
- గతంలో స్ట్రీమింగ్ ఉపయోగించినట్లయితే దాని ప్రవర్తనను అలాగే ఉంచండి; లేకపోతే నాన్-స్ట్రీమింగ్ ఉపయోగించండి.
- ఆమోద మోడ్‌లో ఉంటే, ఆదేశాలు లేదా నెట్‌వర్క్ కాల్‌లను అమలు చేయడానికి ముందు అనుమతి అడగండి.
- అమలు చేయవద్దు `git add`/`git commit`/`git push`; వర్కింగ్ ట్రీలో మాత్రమే మార్పులు చేయండి.

---

## దశ 0: Azure OpenAI క్లయింట్ మైగ్రేషన్ (ముందస్తు అవసరం)

కోడ్‌బేస్ ఉపయోగిస్తే `AzureOpenAI` లేదా `AsyncAzureOpenAI` కన్‌స్ట్రక్టర్లు, ముందుగా ప్రామాణిక `OpenAI` / `AsyncOpenAI` కన్‌స్ట్రక్టర్లకు మైగ్రేట్ చేయండి. Azure-ప్రత్యేక కన్‌స్ట్రక్టర్లు నిలిపివేయబడ్డాయి `openai>=1.108.1`.

### v1 API మార్గం ఎందుకు?

కొత్త `/openai/v1` ఎండ్‌పాయింట్ ప్రామాణిక `OpenAI()` క్లయింట్‌ను ఉపయోగిస్తుంది; `AzureOpenAI()`కు బదులుగా, ఎలాంటి `api_version` పారామీటర్ అవసరం లేదు, OpenAI మరియు Azure OpenAI రెండింటిలోనూ ఒకేలా పనిచేస్తుంది. అదే క్లయింట్ కోడ్ భవిష్యత్తுக்கும் ஏற்றது — వెర్షன் நிர்வாகம் தேவையில்லை.

### ముఖ్యమైన మార్పులు

| ముందు | తర్వాత |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | పూర్తిగా తీసివేయండి |

### శుభ్రపరిచే తనిఖీ జాబితా

- తీసివేయండి `api_version` క్లయింట్ నిర్మాణం నుంచి ఆర్గ్యుమెంట్‌ను.
- తీసివేయండి `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` పర్యావరణ వేరియబుళ్లను `.env`, యాప్ సెట్టింగ్‌లు, మరియు Bicep/ఇన్‌ఫ్రా ఫైళ్ల నుంచి.
- పేరు మార్చండి `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` ను `.env`లో, యాప్ సెట్టింగ్‌లు, Bicep/ఇన్‌ఫ్రా, మరియు టెస్ట్ ఫిక్చర్‌లలో (ప్రామాణిక Azure Identity SDK నియమావళి).
- నిర్ధారించండి `openai>=1.108.1` లో `requirements.txt` లేదా `pyproject.toml`.

### పర్యావరణ వేరియబుల్ మైగ్రేషన్

| పాత env var | చర్య | గమనికలు |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **తీసివేయండి** | v1 ఎండ్‌పాయింట్‌తో `api_version` అవసరం లేదు |
| `AZURE_OPENAI_API_VERSION` | **తీసివేయండి** | పైన పేర్కొన్నదే |
| `AZURE_OPENAI_CLIENT_ID` | **పేరు మార్చండి** → `AZURE_CLIENT_ID` | ప్రామాణిక Azure Identity SDK నియమావళి `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **ఉంచండి** | నిర్మాణానికి ఇంకా అవసరం `base_url` కన్‌స్ట్రక్షన్ |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **ఉంచండి** | గా ఉపయోగించబడుతుంది `model` పారామీటర్‌గా `responses.create` |
| `AZURE_OPENAI_API_KEY` | **ఉంచండి** | గా ఉపయోగించబడుతుంది `api_key` కీ ఆధారిత ప్రామాణీకరణ కోసం |

క్లయింట్ సెటప్ కోడ్ ఉదాహరణల కోసం (సింక్, అసింక్, EntraID, API కీ, బహుళ-టెనెంట్), చూడండి [cheat-sheet.md](./references/cheat-sheet.md).

---

## దశ 1: పాత కాల్ స్థలాలను గుర్తించండి

అమలు చేయండి [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) మైగ్రేట్ చేయాల్సిన అన్ని కాల్ స్థలాలను కనుగొనే స్క్రిప్ట్:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

లేదా ఈ శోధనలను చేతితో అమలు చేయండి — ప్రతి సరిపోలికను మైగ్రేట్ చేయాలి:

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

### సూచికలు (గుర్తించడం మరియు తిరగరాయడం)

- **Chat Completions క్లయింట్**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure క్లయింట్ కన్‌స్ట్రక్టర్లు**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **టూల్స్**: ఫంక్షన్-కాలింగ్ టూల్ నిర్వచనాలను లోపల-లోపల అమరిక ఉన్న రూపం నుంచి (`{"type": "function", "function": {"name": ...}}`) సరళమైన Responses రూపానికి మార్చండి (`{"type": "function", "name": ...}`); `tool_choice`టూల్ ఫలితాలను ఈ విధంగా తిరిగి ఇవ్వండి `{"type": "function_call_output", "call_id": ..., "output": ...}` ఐటమ్‌లుగా (కాదు `{"role": "tool", ...}`).
- **టూల్ రౌండ్-ట్రిప్‌లు**: మోడల్ ఫంక్షన్ కాల్‌లను తిరిగి ఇచ్చినప్పుడు, జోడించండి `response.output` సంభాషణకు అంశాలను (మాన్యువల్ `{"role": "assistant", "tool_calls": [...]}` డిక్ట్)తర్వాత, జోడించండి `function_call_output` ప్రతి ఫలితానికి సంబంధించిన అంశాలను.
- **ఫ్యూ-షాట్ టూల్ ఉదాహరణలు**: సంభాషణలో హార్డ్‌కోడ్ చేసిన టూల్ కాల్ ఉదాహరణలు ఉంటే, వాటిని ఇలా మార్చండి `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` అంశాలతో ప్రారంభం కావాలి `fc_`.
- **`pydantic_function_tool()`**: ఈ హెల్పర్ ఇప్పటికీ పాత నెస్టెడ్ ఫార్మాట్‌ను రూపొందిస్తుంది; ఇది **అనుకూలం కాదు** దీనితో `responses.create()`. మాన్యువల్ టూల్ నిర్వచనాలు లేదా ఫ్లాటెనింగ్ ర్యాపర్‌తో భర్తీ చేయండి.
- **బహుళ-టర్న్**: యాప్‌లో సంభాషణ చరిత్రను నిర్వహించండి; మునుపటి టర్న్‌లను దీని ద్వారా పంపండి `input` అంశాలు.
- **ఫార్మాటింగ్**: Chatలోని టాప్-లెవల్ `response_format` ని `text.format` తో Responsesలో భర్తీ చేయండి. ప్రామాణిక ఆకృతి: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **కంటెంట్ అంశాలు**: Chat `content[].type: "text"` ని Responsesతో భర్తీ చేయండి `content[].type: "input_text"` యూజర్/సిస్టమ్ టర్న్‌ల కోసం.
- **ఇమేజ్ కంటెంట్ అంశాలు**: Chat `content[].type: "image_url"` ని Responsesతో భర్తీ చేయండి `content[].type: "input_image"`. `image_url` ఫీల్డ్ నెస్టెడ్ ఆబ్జెక్ట్ నుంచి `{"url": "..."}` ఫ్లాట్ స్ట్రింగ్‌గా మారుతుంది. ముందు/తర్వాతి ఉదాహరణల కోసం చీట్ షీట్ చూడండి.
- **రీజనింగ్ ప్రయత్న స్థాయి**: **దాన్ని `reasoning` అసలు కోడ్‌లో ఇప్పటికే ఉన్నప్పుడే మైగ్రేట్ చేయండి**.
- **కంటెంట్ ఫిల్టర్ ఎర్రర్‌ల నిర్వహణ**: ఎర్రర్ బాడీ నిర్మాణం మారింది. Chat Completionsలో `error.body["innererror"]["content_filter_result"]` (ఏకవచన రూపం)ఉండేది; Responses APIలో `error.body["content_filters"][0]["content_filter_results"]` (అర్రే లోపల బహువచన రూపం)ను యాక్సెస్ చేసే కోడ్ `innererror` ఎర్రర్‌ను ఇస్తుంది `KeyError`. కొత్త పాత్‌ను ఉపయోగించేలా మార్చండి.
- **రా HTTP కాల్‌లు**: యాప్ నేరుగా Azure OpenAI REST APIని పిలిస్తే (ద్వారా `requests`, `httpx`, మొదలైనవి.) ని ఉపయోగిస్తూ `/openai/deployments/{name}/chat/completions?api-version=...`, దీన్ని ఇలా మార్చండి `/openai/v1/responses`. అభ్యర్థన బాడీ మారుతుంది: `messages` → `input`, జోడించండి `max_output_tokens` మరియు `store: false`, తీసివేయండి `api-version` క్వెరీ పారామీటర్‌ను. ప్రతిస్పందన బాడీ మారుతుంది: `choices[0].message.content` → `output[0].content[0].text` (గమనిక: `output_text` అనేది SDK సౌలభ్య ప్రాపర్టీ; రా REST JSONలో ఉండదు).

---

## దశ 2: మైగ్రేషన్‌ను వర్తింపజేయండి

### మైగ్రేషన్ గమనికలు (Chat Completions → Responses)

- **ఎందుకు మైగ్రేట్ చేయాలి**: టెక్స్ట్, టూల్స్, స్ట్రీమింగ్ కోసం Responses ఏకీకృత API; Chat Completions పాతది. GPT-5తో ఉత్తమ పనితీరు కోసం Responses తప్పనిసరి.
- **HTTP**: Azure ఎండ్‌పాయింట్ ఇలా మారుతుంది `/openai/deployments/{name}/chat/completions` నుంచి `/openai/v1/responses`.
- **ఫీల్డ్‌లు**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` అలాగే ఉంటుంది.
- **ఫార్మాటింగ్**: `response_format` → `text.format` సరైన ఆబ్జెక్ట్‌తో
- **కంటెంట్ అంశాలు**: Chat `content[].type: "text"` ని Responsesతో భర్తీ చేయండి `content[].type: "input_text"` సిస్టమ్/యూజర్ టర్న్‌ల కోసం.
- **ఇమేజ్ కంటెంట్ అంశాలు**: Chat `content[].type: "image_url"` ని Responsesతో భర్తీ చేయండి `content[].type: "input_image"`. `image_url` ఫీల్డ్‌ను `{"image_url": {"url": "..."}}` నుంచి `{"image_url": "..."}` (HTTPS URL లేదా `data:image/...;base64,...` డేటా URI అయిన సాధారణ స్ట్రింగ్‌గా).

### పారామీటర్ మ్యాపింగ్ సూచిక

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (అంశాల అర్రే) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (ఆబ్జెక్ట్) |
| `temperature` | `temperature` (మార్పు లేదు) |
| `stop` | `stop` (మార్పు లేదు) |
| `frequency_penalty` | `frequency_penalty` (మార్పు లేదు) |
| `presence_penalty` | `presence_penalty` (మార్పు లేదు) |
| `tools` / ఫంక్షన్-కాలింగ్ | `tools` (మార్పు లేదు) |
| `seed` | **తీసివేయండి** (మద్దతు లేదు) |
| `store` | `store` (దీనికి సెట్ చేయబడింది `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (ఫ్లాట్ స్ట్రింగ్) |

పూర్తి ముందు/తర్వాతి కోడ్ ఉదాహరణల కోసం, చూడండి [cheat-sheet.md](./references/cheat-sheet.md).

టెస్ట్ ఇన్‌ఫ్రాస్ట్రక్చర్ మైగ్రేషన్ కోసం (మాక్స్, స్నాప్‌షాట్‌లు, అసర్షన్‌లు)చూడండి [test-migration.md](./references/test-migration.md).

సమస్య పరిష్కారం, సాధారణ తప్పుల కోసం చూడండి [troubleshooting.md](./references/troubleshooting.md).

---

## డేటా నిల్వ మరియు స్థితి

- సెట్ చేయండి `store: false` అన్ని Responses అభ్యర్థనలపై.
- మునుపటి మెసేజ్ IDలు లేదా సర్వర్‌లో నిల్వ చేసిన సందర్భంపై ఆధారపడకండి; స్థితిని క్లయింట్‌లో నిర్వహించి, మెటాడేటాను కనిష్ఠంగా ఉంచండి.

---

## ఆమోద ప్రమాణాలు

### కోడ్-స్థాయి గేట్లు (అన్నీ తప్పనిసరిగా ఉత్తీర్ణం కావాలి)

- [ ] వలస చేసిన ఫైళ్లలో దీనికి సరిపోలికలు సున్నా `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` .
- [ ] దీనికి సరిపోలికలు సున్నా `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — అన్ని కన్స్ట్రక్టర్‌లు ఉపయోగించాలి `OpenAI`/`AsyncOpenAI` v1 ఎండ్‌పాయింట్‌తో.
- [ ] దీనికి సరిపోలికలు సున్నా `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models కోడ్ పాత్‌లు తొలగించబడ్డాయి.
- [ ] దీనికి సరిపోలికలు సున్నా `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ కోడ్ ఉపయోగించాలి `OpenAIChatClient` (ఇది Responses APIని ఉపయోగిస్తుంది). 1.0.0కు ముందు వెర్షన్‌లో ఉంటే, దీనికి అప్‌గ్రేడ్ చేయండి `agent-framework-openai>=1.0.0`.
- [ ] అన్ని `ChatOpenAI(...)` కాల్స్‌లో ఇది ఉండాలి `use_responses_api=True`.
- [ ] దీనికి సరిపోలికలు సున్నా `rg "choices\[0\]"` — అన్ని ప్రతిస్పందన యాక్సెస్‌లు ఉపయోగించాలి `resp.output_text` లేదా Responses అవుట్‌పుట్ స్కీమాను.
- [ ] టాప్ లెవల్‌లో `response_format` ఉండకూడదు; అన్ని నిర్మిత అవుట్‌పుట్‌లు ఉపయోగించాలి `text={"format": {...}}`.
- [ ] `openai>=1.108.1` మరియు `azure-identity` లో `requirements.txt` లేదా `pyproject.toml`; డిపెండెన్సీలను మళ్లీ ఇన్‌స్టాల్ చేయాలి.
- [ ] `store=False` ప్రతి `responses.create` కాల్పై సెట్ చేయండి.
- [ ] క్లయింట్ నిర్మాణంలో `api_version` ఉండకూడదు; `AZURE_OPENAI_API_VERSION` ని ఎన్వ్ ఫైళ్లు, ఇన్‌ఫ్రా నుంచి తీసివేయాలి.

### టెస్ట్ ఇన్‌ఫ్రాస్ట్రక్చర్ గేట్లు (అన్నీ తప్పనిసరిగా ఉత్తీర్ణం కావాలి)

- [ ] దీనికి సరిపోలికలు సున్నా `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] దీనికి సరిపోలికలు సున్నా `rg "_azure_ad_token_provider" tests/` — అసర్షన్‌లు తనిఖీ చేసేలా నవీకరించాలి `isinstance(client, AsyncOpenAI)` లేదా `base_url`.
- [ ] దీనికి సరిపోలికలు సున్నా `rg "prompt_filter_results|content_filter_results" tests/` — Azure-నిర్దిష్ట ఫిల్టర్ మాక్‌లు తీసివేయబడ్డాయి.
- [ ] మాక్ ఫిక్చర్‌లు ఉపయోగించాలి `kwargs.get("input")` కాదు `kwargs.get("messages")`.
- [ ] స్నాప్‌షాట్ / గోల్డెన్ ఫైళ్లను Responses స్ట్రీమింగ్ ఆకృతికి అనుగుణంగా నవీకరించాలి (లేదు `choices[0]`, `function_call`, `logprobs`, మొదలైనవి.).
- [ ] `pytest` అన్ని టెస్ట్ నవీకరణల తర్వాత ఎలాంటి వైఫల్యాలు లేకుండా ఉత్తీర్ణం అవుతుంది.

### ప్రవర్తనా గేట్లు (మాన్యువల్‌గా లేదా టెస్ట్ హార్నెస్ ద్వారా ధృవీకరించండి)

- [ ] **ప్రాథమిక పూర్తి**: స్ట్రీమింగ్ కాని `responses.create` ఖాళీ కాని ఫలితాన్ని ఇస్తుంది `output_text`.
- [ ] **స్ట్రీమ్ సమానత్వం**: అసలు కోడ్ స్ట్రీమింగ్‌ను ఉపయోగించినట్లయితే, మైగ్రేట్ చేసిన కోడ్ స్ట్రీమ్ చేసి, ఈవెంట్‌లను ఇస్తుంది `response.output_text.delta` ఖాళీ కాని డెల్టాలతో.
- [ ] **నిర్మిత అవుట్‌పుట్**: ఉపయోగిస్తే `text.format` తో `json_schema`, `json.loads(resp.output_text)` విజయవంతమై, స్కీమాకు సరిపోతుంది.
- [ ] **టూల్-కాల్స్ లూప్**: టూల్స్ ఉపయోగిస్తే, మోడల్ టూల్ కాల్‌లను జారీ చేస్తుంది, యాప్ వాటిని అమలు చేస్తుంది, తదుపరి అభ్యర్థన తుది ఫలితాన్ని ఇస్తుంది `output_text` (అనంతమైన లూప్ ఉండకూడదు).
- [ ] **అసింక్ సమానత్వం**: ఉపయోగించినట్లయితే `AsyncAzureOpenAI` ఉపయోగించబడింది `AsyncOpenAI` దీనితో సమానమైనది పనిచేస్తుంది `await`.
- [ ] **ఎర్రర్ రేటు**: కొత్త 400/401/మైగ్రేషన్‌కు ముందు ఉన్న బేస్‌లైన్‌తో పోలిస్తే 404 ఎర్రర్‌లు ఉండకూడదు.

### డెలివరబుల్స్

- సారాంశంలో సవరించిన ఫైళ్లు, పాత కాల్ సైట్‌ల ముందు/తర్వాతి సంఖ్యలు, తదుపరి చర్యలు ఉంటాయి.
- మార్పులు వర్కింగ్ ట్రీ సవరణలు మాత్రమే (కమిట్‌లు ఉండవు).

---

## SDK వెర్షన్ అవసరాలు

| ప్యాకేజీ | కనీస వెర్షన్ |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | తాజా (EntraID ఆథ్ కోసం) |

---

## సూచనలు

- [చీట్ షీట్ — అన్ని కోడ్ స్నిప్పెట్‌లు](./references/cheat-sheet.md)
- [టెస్ట్ మైగ్రేషన్ — మాక్‌లు, స్నాప్‌షాట్‌లు, అసర్షన్‌లు](./references/test-migration.md)
- [సమస్య పరిష్కారం — ఎర్రర్‌లు, ప్రమాదాల పట్టిక, సాధారణ తప్పులు](./references/troubleshooting.md)
- [detect_legacy.py — ఆటోమేటెడ్ స్కానర్](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API డాక్యుమెంటేషన్](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API వెర్షన్ జీవితచక్రం](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API రిఫరెన్స్](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->