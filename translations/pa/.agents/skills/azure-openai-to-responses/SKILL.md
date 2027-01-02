---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions ਤੋਂ Responses API ਵਿੱਚ Python ਐਪਾਂ ਮਾਈਗ੍ਰੇਟ ਕਰੋ

> **ਅਧਿਕਾਰਤ ਮਾਰਗਦਰਸ਼ਨ — ਬਿਲਕੁਲ ਇਸੇ ਤਰ੍ਹਾਂ ਪਾਲਣਾ ਕਰੋ**
>
> ਇਹ ਸਕਿੱਲ Azure OpenAI Chat Completions ਵਰਤਣ ਵਾਲੇ Python ਕੋਡਬੇਸਾਂ ਨੂੰ
> ਇਕਸਾਰ Responses API ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰਦੀ ਹੈ। ਇਨ੍ਹਾਂ ਹਦਾਇਤਾਂ ਦੀ ਬਿਲਕੁਲ ਪਾਲਣਾ ਕਰੋ।
> ਪੈਰਾਮੀਟਰ ਮੈਪਿੰਗ ਦਾ ਅੰਦਾਜ਼ਾ ਨਾ ਲਗਾਓ ਅਤੇ API ਦੀ ਬਣਤਰ ਨਾ ਘੜੋ।

---

## ਸਰਗਰਮ ਕਰਨ ਦੇ ਕਾਰਨ

ਜਦੋਂ ਵਰਤੋਂਕਾਰ ਇਹ ਕਰਨਾ ਚਾਹੇ ਤਾਂ ਇਹ ਸਕਿੱਲ ਸਰਗਰਮ ਕਰੋ:
- Python ਐਪ ਨੂੰ Azure OpenAI Chat Completions ਤੋਂ Responses API ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰਨਾ
- Azure OpenAI ਲਈ Python OpenAI SDK ਦੀ ਵਰਤੋਂ ਨੂੰ ਨਵੀਨਤਮ API ਰੂਪ ਵਿੱਚ ਅੱਪਗ੍ਰੇਡ ਕਰਨਾ
- Azure ਉੱਤੇ Responses ਲਾਜ਼ਮੀ ਕਰਨ ਵਾਲੇ GPT-5 ਜਾਂ ਇਸ ਤੋਂ ਨਵੇਂ ਮਾਡਲਾਂ ਲਈ Python ਕੋਡ ਤਿਆਰ ਕਰਨਾ
- ਇਸ ਤੋਂ ਬਦਲਣਾ `AzureOpenAI`/`AsyncAzureOpenAI` ਮਿਆਰੀ ਵਿੱਚ `OpenAI`/`AsyncOpenAI` v1 ਐਂਡਪੌਇੰਟ ਵਾਲੇ ਕਲਾਇੰਟ ਵੱਲ
- ਇਸ ਨਾਲ ਸੰਬੰਧਿਤ ਅਣਮਨਜ਼ੂਰ ਹੋਣ ਦੀਆਂ ਚੇਤਾਵਨੀਆਂ ਠੀਕ ਕਰਨਾ `AzureOpenAI` ਕਨਸਟਰਕਟਰਾਂ ਜਾਂ `api_version`

---

## ⚠️ ਮਾਡਲ ਅਨੁਕੂਲਤਾ — ਪਹਿਲਾਂ ਜਾਂਚੋ

> **ਮਾਈਗ੍ਰੇਸ਼ਨ ਤੋਂ ਪਹਿਲਾਂ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਤੁਹਾਡੀ Azure OpenAI ਡਿਪਲੌਇਮੈਂਟ Responses API ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ.**

### 1. ਆਪਣੀ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਤੁਰੰਤ ਜਾਂਚ ਕਰੋ (ਸਭ ਤੋਂ ਤੇਜ਼)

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

> **ਧਿਆਨ ਦਿਓ**: `max_output_tokens` ਦਾ **ਘੱਟੋ-ਘੱਟ ਮੁੱਲ 16** Azure OpenAI ਉੱਤੇ। 16 ਤੋਂ ਘੱਟ ਮੁੱਲ 400 ਗਲਤੀ ਦਿੰਦੇ ਹਨ। ਤੁਰੰਤ ਜਾਂਚ ਲਈ 50+ ਵਰਤੋ।

ਜੇ ਇਸ ਨਾਲ 404 ਮਿਲਦਾ ਹੈ, ਤਾਂ ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਮਾਡਲ ਹਾਲੇ Responses ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ — ਹੇਠਾਂ ਦਿੱਤਾ ਹਵਾਲਾ ਵੇਖੋ ਜਾਂ ਸਮਰਥਿਤ ਮਾਡਲ ਨਾਲ ਮੁੜ ਡਿਪਲੌਏ ਕਰੋ।

### 2. ਆਪਣੇ ਖੇਤਰ ਵਿੱਚ ਉਪਲਬਧ ਮਾਡਲ ਜਾਂਚੋ (ਸਿਫ਼ਾਰਸ਼ੀ)

ਆਪਣੇ ਖ਼ਾਸ ਖੇਤਰ ਵਿੱਚ Responses API ਸਮਰਥਨ ਵਾਲੇ ਉਪਲਬਧ ਮਾਡਲ ਵੇਖਣ ਲਈ ਬਿਲਟ-ਇਨ ਮਾਡਲ ਅਨੁਕੂਲਤਾ ਟੂਲ ਚਲਾਓ:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

ਇਹ Azure ARM ਨੂੰ ਲਾਈਵ ਪੁੱਛਗਿੱਛ ਕਰਦਾ ਹੈ ਅਤੇ ਅਨੁਕੂਲਤਾ ਮੈਟ੍ਰਿਕਸ ਦਿਖਾਉਂਦਾ ਹੈ — ਕਿਹੜੇ ਮਾਡਲ Responses, ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ, ਟੂਲ ਆਦਿ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ। ਨਤੀਜੇ ਘਟਾਉਣ ਲਈ `--filter gpt-5.1,gpt-5.2` ਵਰਤੋ ਜਾਂ ਸਕ੍ਰਿਪਟਿੰਗ ਲਈ `--json` ਵਰਤੋ।

### 3. ਮਾਡਲ ਸਮਰਥਨ ਦਾ ਪੂਰਾ ਹਵਾਲਾ

- **ਲਾਈਵ ਪੁੱਛਗਿੱਛ**: `python migrate.py models` (ਉੱਪਰ ਵੇਖੋ — ਖੇਤਰ-ਵਿਸ਼ੇਸ਼, ਹਮੇਸ਼ਾ ਨਵੀਨਤਮ)
- **ਉਪਲਬਧਤਾ ਵੇਖੋ**: [ਮਾਡਲਾਂ ਦੀ ਸੰਖੇਪ ਸਾਰਣੀ ਅਤੇ ਖੇਤਰੀ ਉਪਲਬਧਤਾ](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਅਤੇ ਮਾਰਗਦਰਸ਼ਨ**: **https://aka.ms/openai/start**

### ⚠️ ਪੁਰਾਣੇ ਮਾਡਲਾਂ ਦੀਆਂ ਸੀਮਾਵਾਂ

> **ਚੇਤਾਵਨੀ**: ਪੁਰਾਣੇ ਮਾਡਲ (ਇਨ੍ਹਾਂ ਤੋਂ ਪਹਿਲਾਂ ਵਾਲੇ `gpt-4.1`) Responses API ਦੀਆਂ ਸਾਰੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦਾ ਪੂਰਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰ ਸਕਦੇ।
>
> ਪੁਰਾਣੇ ਮਾਡਲਾਂ ਦੀਆਂ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਸੀਮਾਵਾਂ:
> - **`reasoning` ਪੈਰਾਮੀਟਰ**: ਕਈ ਗੈਰ-ਰੀਜ਼ਨਿੰਗ ਮਾਡਲਾਂ ਵਿੱਚ ਸਮਰਥਿਤ ਨਹੀਂ। ਸਿਰਫ਼ ਤਾਂ ਹੀ ਮਾਈਗ੍ਰੇਟ ਕਰੋ `reasoning` ਜੇ ਇਹ ਮੂਲ ਕੋਡ ਵਿੱਚ ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ ਸੀ।
> - **`seed` ਪੈਰਾਮੀਟਰ**: Responses API ਵਿੱਚ ਬਿਲਕੁਲ ਸਮਰਥਿਤ ਨਹੀਂ — ਸਾਰੀਆਂ ਬੇਨਤੀਆਂ ਵਿੱਚੋਂ ਹਟਾਓ।
> - **ਇਸ ਰਾਹੀਂ ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ `text.format`**: ਪੁਰਾਣੇ ਮਾਡਲਾਂ ਵੱਲੋਂ `strict: true` JSON ਸਕੀਮਾਂ ਦੀ ਭਰੋਸੇਯੋਗ ਪਾਲਣਾ ਨਹੀਂ ਹੋ ਸਕਦੀ।
> - **ਟੂਲ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ**: GPT-5+ ਟੂਲ ਕਾਲਾਂ ਨੂੰ ਅੰਦਰੂਨੀ ਤਰਕ-ਵਿਚਾਰ ਦੇ ਹਿੱਸੇ ਵਜੋਂ ਆਰਕੇਸਟ੍ਰੇਟ ਕਰਦਾ ਹੈ। Responses ਵਰਤਣ ਵਾਲੇ ਪੁਰਾਣੇ ਮਾਡਲ ਵੀ ਕੰਮ ਕਰਦੇ ਹਨ, ਪਰ ਉਨ੍ਹਾਂ ਵਿੱਚ ਇਹ ਡੂੰਘਾ ਏਕੀਕਰਨ ਨਹੀਂ ਹੁੰਦਾ।
> - **ਤਾਪਮਾਨ ਦੀਆਂ ਪਾਬੰਦੀਆਂ**: ਵੱਲ ਮਾਈਗ੍ਰੇਟ ਕਰਦੇ ਸਮੇਂ `gpt-5`, ਤਾਪਮਾਨ ਛੱਡਣਾ ਜਾਂ `1`ਰੱਖਣਾ ਲਾਜ਼ਮੀ ਹੈ। ਪੁਰਾਣੇ ਮਾਡਲਾਂ ਉੱਤੇ ਅਜਿਹੀ ਕੋਈ ਪਾਬੰਦੀ ਨਹੀਂ।

### O-ਸੀਰੀਜ਼ ਰੀਜ਼ਨਿੰਗ ਮਾਡਲ (o1, o3-mini, o3, o4-mini)

O-ਸੀਰੀਜ਼ ਮਾਡਲਾਂ ਲਈ ਪੈਰਾਮੀਟਰਾਂ ਦੀਆਂ ਵਿਲੱਖਣ ਪਾਬੰਦੀਆਂ ਹਨ। O-ਸੀਰੀਜ਼ ਮਾਡਲਾਂ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਣ ਵਾਲੀਆਂ ਐਪਾਂ ਮਾਈਗ੍ਰੇਟ ਕਰਦੇ ਸਮੇਂ:

- **`temperature`**: ਇਹ ਲਾਜ਼ਮੀ `1` (ਹੋਣਾ ਜਾਂ ਛੱਡਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ). O-ਸੀਰੀਜ਼ ਮਾਡਲ ਹੋਰ ਮੁੱਲ ਸਵੀਕਾਰ ਨਹੀਂ ਕਰਦੇ।
- **`max_completion_tokens` → `max_output_tokens`**: Azure-ਵਿਸ਼ੇਸ਼ `max_completion_tokens` ਵਰਤਣ ਵਾਲੀਆਂ ਐਪਾਂ ਨੂੰ ਬਦਲ ਕੇ `max_output_tokens`ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ। ਉੱਚੇ ਮੁੱਲ ਸੈੱਟ ਕਰੋ (4096+) ਕਿਉਂਕਿ ਰੀਜ਼ਨਿੰਗ ਟੋਕਨ ਸੀਮਾ ਵਿੱਚ ਗਿਣੇ ਜਾਂਦੇ ਹਨ।
- **`reasoning_effort`**: ਜੇ ਐਪ ਵਰਤਦੀ ਹੈ `reasoning_effort` (ਘੱਟ/ਦਰਮਿਆਨਾ/ਉੱਚਾ), ਤਾਂ ਇਸਨੂੰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖੋ — Responses API O-ਸੀਰੀਜ਼ ਮਾਡਲਾਂ ਲਈ ਇਸ ਪੈਰਾਮੀਟਰ ਦਾ ਸਮਰਥਨ ਕਰਦੀ ਹੈ।
- **ਸਟ੍ਰੀਮਿੰਗ ਦਾ ਵਿਹਾਰ**: O-ਸੀਰੀਜ਼ ਮਾਡਲ ਟੈਕਸਟ ਡੈਲਟਾ ਇਵੈਂਟ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਰੀਜ਼ਨਿੰਗ ਪੂਰੀ ਹੋਣ ਤੱਕ ਆਉਟਪੁੱਟ ਰੋਕ ਸਕਦੇ ਹਨ। ਸਟ੍ਰੀਮਿੰਗ ਫਿਰ ਵੀ ਕੰਮ ਕਰਦੀ ਹੈ, ਪਰ ਪਹਿਲਾ `response.output_text.delta` GPT ਮਾਡਲਾਂ ਨਾਲੋਂ ਦੇਰ ਨਾਲ ਆ ਸਕਦਾ ਹੈ।
- **`top_p`**: O-ਸੀਰੀਜ਼ ਉੱਤੇ ਸਮਰਥਿਤ ਨਹੀਂ — ਜੇ ਮੌਜੂਦ ਹੋਵੇ ਤਾਂ ਹਟਾਓ।
- **ਟੂਲਾਂ ਦੀ ਵਰਤੋਂ**: O-ਸੀਰੀਜ਼ ਮਾਡਲ Responses API ਰਾਹੀਂ GPT ਮਾਡਲਾਂ ਵਾਂਗ ਹੀ ਟੂਲਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ, ਪਰ ਟੂਲ ਕਾਲ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦੀ ਗੁਣਵੱਤਾ ਮਾਡਲ ਅਨੁਸਾਰ ਵੱਖਰੀ ਹੁੰਦੀ ਹੈ।

**ਕਾਰਵਾਈ — ਮਾਡਲ ਬਾਰੇ ਪਹਿਲਾਂ ਤੋਂ ਸਲਾਹ**: ਸਕੈਨ ਪੜਾਅ ਦੌਰਾਨ ਜਾਂਚੋ ਕਿ ਐਪ ਕਿਹੜੇ ਮਾਡਲ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦੀ ਹੈ (ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ, env vars, ਕਨਫ਼ਿਗ). ਜੇ ਮਾਡਲ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਹੈ `gpt-4.1` (gpt-4.1+ ਨਹੀਂ), ਤਾਂ ਵਰਤੋਂਕਾਰ ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਦੱਸੋ:
- ਮੌਜੂਦਾ ਮਾਡਲ ਉੱਤੇ ਮੂਲਭੂਤ ਟੈਕਸਟ, ਚੈਟ, ਸਟ੍ਰੀਮਿੰਗ ਅਤੇ ਟੂਲਾਂ ਲਈ ਮਾਈਗ੍ਰੇਸ਼ਨ ਕੰਮ ਕਰੇਗੀ।
- ਨਵੇਂ ਮਾਡਲ (`gpt-5.1`, `gpt-5.2`) ਵਧੀਆ ਟੂਲ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ, ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ ਦੀ ਪਾਲਣਾ, ਰੀਜ਼ਨਿੰਗ ਅਤੇ ਵੱਖ-ਵੱਖ ਖੇਤਰਾਂ ਵਿੱਚ ਉਪਲਬਧਤਾ ਦਿੰਦੇ ਹਨ।
- ਤਿਆਰ ਹੋਣ ਉੱਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਆਪਣੀ ਡਿਪਲੌਇਮੈਂਟ ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਬਾਰੇ ਸੋਚਣਾ ਚਾਹੀਦਾ ਹੈ — ਇਸ ਨਾਲ ਮਾਈਗ੍ਰੇਸ਼ਨ ਰੁਕਦੀ ਨਹੀਂ।

ਮਾਡਲ ਦੇ ਵਰਜਨ ਦੇ ਆਧਾਰ ਉੱਤੇ ਮਾਈਗ੍ਰੇਸ਼ਨ ਨਾ ਰੋਕੋ ਅਤੇ ਨਾ ਹੀ ਇਨਕਾਰ ਕਰੋ। ਇਹ ਸਲਾਹ ਸਿਰਫ਼ ਜਾਣਕਾਰੀ ਲਈ ਹੈ।

### GitHub Models Responses API ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) Responses API ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ.**

ਜੇ ਕੋਡਬੇਸ ਵਿੱਚ GitHub Models ਲਈ ਕੋਡ ਪਾਥ ਹੈ (ਲੱਭੋ `base_url` ਜੋ ਇਸ਼ਾਰਾ ਕਰਦਾ ਹੋਵੇ `models.github.ai` ਜਾਂ `models.inference.ai.azure.com`), **ਇਸਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾਓ** ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੌਰਾਨ। Responses API ਲਈ Azure OpenAI, OpenAI ਜਾਂ ਅਨੁਕੂਲ ਸਥਾਨਕ ਐਂਡਪੌਇੰਟ ਲੋੜੀਂਦਾ ਹੈ (ਜਿਵੇਂ Responses ਸਮਰਥਨ ਵਾਲਾ Ollama).

ਸਕੈਨ ਦੌਰਾਨ ਕਾਰਵਾਈ:
- ਹਟਾਉਣ ਲਈ GitHub Models ਦੇ ਕਿਸੇ ਵੀ ਕੋਡ ਪਾਥ ਨੂੰ ਨਿਸ਼ਾਨਬੱਧ ਕਰੋ।

---

## ਫ੍ਰੇਮਵਰਕ ਮਾਈਗ੍ਰੇਸ਼ਨ

ਕਈ ਐਪਾਂ OpenAI ਦੇ ਉੱਪਰ ਉੱਚ-ਪੱਧਰੀ ਫ੍ਰੇਮਵਰਕ ਵਰਤਦੀਆਂ ਹਨ। ਇਨ੍ਹਾਂ ਨੂੰ ਮਾਈਗ੍ਰੇਟ ਕਰਦੇ ਸਮੇਂ ਸਿਰਫ਼ ਅੰਦਰੂਨੀ OpenAI ਕਾਲਾਂ ਹੀ ਨਹੀਂ, ਫ੍ਰੇਮਵਰਕ ਦਾ ਆਪਣਾ API ਵੀ ਬਦਲਦਾ ਹੈ।

### Microsoft Agent Framework (MAF)

**ਪਹਿਲਾਂ ਆਪਣਾ MAF ਵਰਜਨ ਜਾਂਚੋ** — ਮਾਈਗ੍ਰੇਸ਼ਨ ਇਸ ਗੱਲ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ ਕਿ ਤੁਸੀਂ MAF 1.0.0+ ਵਰਤ ਰਹੇ ਹੋ ਜਾਂ 1.0.0 ਤੋਂ ਪਹਿਲਾਂ ਵਾਲਾ ਬੀਟਾ/rc।

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ਪਹਿਲਾਂ ਤੋਂ Responses API ਵਰਤਦਾ ਹੈ** — ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੀ ਲੋੜ ਨਹੀਂ। ਜੇ ਕੋਡਬੇਸ ਪੁਰਾਣਾ `OpenAIChatCompletionClient` (ਵਰਤਦਾ ਹੈ, ਜੋ `chat.completions.create`)ਵਰਤਦਾ ਹੈ, ਤਾਂ ਇਸਨੂੰ ਇਸ ਨਾਲ ਬਦਲੋ `OpenAIChatClient`.

| ਪਹਿਲਾਂ | ਬਾਅਦ |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

ਆਪਣਾ ਵਰਜਨ ਜਾਂਚਣ ਲਈ: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 ਤੋਂ ਪਹਿਲਾਂ (ਬੀਟਾ/rc ਰਿਲੀਜ਼ਾਂ)

1.0.0 ਤੋਂ ਪਹਿਲਾਂ ਵਾਲੇ MAF ਵਿੱਚ, `OpenAIChatClient` Chat Completions ਵਰਤਦਾ ਸੀ। ਇਸਨੂੰ ਅੱਪਗ੍ਰੇਡ ਕਰਕੇ `agent-framework-openai>=1.0.0` ਵਰਤੋ, ਜਿੱਥੇ `OpenAIChatClient` ਮੂਲ ਰੂਪ ਵਿੱਚ Responses API ਵਰਤਦਾ ਹੈ।

ਹੋਰ ਕਿਸੇ ਬਦਲਾਅ ਦੀ ਲੋੜ ਨਹੀਂ — `Agent` ਅਤੇ ਟੂਲ API ਪਹਿਲਾਂ ਵਾਂਗ ਹੀ ਰਹਿੰਦੇ ਹਨ।

### LangChain (`langchain-openai`)

ਸ਼ਾਮਲ ਕਰੋ `use_responses_api=True` ਨੂੰ `ChatOpenAI()`ਨੂੰ ਵੀ ਅੱਪਡੇਟ ਕਰੋ। ਜਵਾਬ ਤੱਕ ਪਹੁੰਚ ਨੂੰ ਇਸ ਤੋਂ ਬਦਲੋ `.content` ਵੱਲ `.text`.

| ਪਹਿਲਾਂ | ਬਾਅਦ |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

ਪਹਿਲਾਂ ਅਤੇ ਬਾਅਦ ਦੇ ਪੂਰੇ/ਕੋਡ ਉਦਾਹਰਨਾਂ ਲਈ ਵੇਖੋ [cheat-sheet.md](./references/cheat-sheet.md).

---

## ਫਰੰਟਐਂਡ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ ਮਾਰਗਦਰਸ਼ਨ

> **Responses API ਸਰਵਰ-ਪਾਸੇ ਦੀ ਚਿੰਤਾ ਹੈ.** ਆਪਣਾ Python ਬੈਕਐਂਡ ਮਾਈਗ੍ਰੇਟ ਕਰੋ; ਫਰੰਟਐਂਡ ਦਾ HTTP ਇਕਰਾਰਨਾਮਾ ਬਦਲਿਆ ਨਹੀਂ ਰਹਿਣਾ ਚਾਹੀਦਾ, ਜਦ ਤੱਕ ਤੁਹਾਡਾ ਬੈਕਐਂਡ ਸਿਰਫ਼ ਬੇਨਤੀਆਂ ਅੱਗੇ ਭੇਜਣ ਵਾਲਾ ਪਤਲਾ ਪੜਾਅ ਨਾ ਹੋਵੇ — ਅਜਿਹੀ ਸਥਿਤੀ ਵਿੱਚ ਅਨੁਵਾਦ ਦੀ ਪਰਤ ਹਟਾਉਣ ਲਈ Responses ਬੇਨਤੀ-ਰੂਪ ਅਪਣਾਉਣ ਬਾਰੇ ਸੋਚੋ। ਜੇ ਫਰੰਟਐਂਡ ਕਲਾਇੰਟ-ਪਾਸੇ ਦੀ ਕੁੰਜੀ ਨਾਲ OpenAI ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਦਾ ਹੈ, ਤਾਂ ਪਹਿਲਾਂ ਉਹ ਕਾਲਾਂ ਬੈਕਐਂਡ ਵੱਲ ਭੇਜੋ।

### `@microsoft/ai-chat-protocol` ਅਣਮਨਜ਼ੂਰ

npm ਪੈਕੇਜ `@microsoft/ai-chat-protocol` ਅਣਮਨਜ਼ੂਰ ਹੈ ਅਤੇ ਇਸਦੀ ਥਾਂ ਇਹ ਵਰਤਣਾ ਚਾਹੀਦਾ ਹੈ [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). ਜੇ ਇਹ ਫਰੰਟਐਂਡ ਵਿੱਚ ਮਿਲੇ:

1. CDN ਸਕ੍ਰਿਪਟ ਟੈਗ ਬਦਲੋ:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. ਹਟਾਓ `AIChatProtocolClient` ਦੀ ਸ਼ੁਰੂਆਤ (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. ਨੂੰ ਇਸ ਨਾਲ ਬਦਲੋ `client.getStreamedCompletion(messages)` ਇੱਕ ਸਿੱਧੀ `fetch()` ਬੈਕਐਂਡ ਸਟ੍ਰੀਮਿੰਗ ਐਂਡਪੌਇੰਟ ਲਈ ਕਾਲ।
4. ਨੂੰ ਬਦਲੋ `for await (const response of result)` ਇਸ ਨਾਲ `for await (const chunk of readNDJSONStream(response.body))`.
5. ਪ੍ਰਾਪਰਟੀ ਤੱਕ ਪਹੁੰਚ ਨੂੰ ਇਸ ਤੋਂ ਅੱਪਡੇਟ ਕਰੋ `response.delta.content` / `response.error` ਵੱਲ `chunk.delta.content` / `chunk.error`.

---

## ਟੀਚੇ

- Azure OpenAI ਲਈ Chat Completions ਜਾਂ ਪੁਰਾਣੇ Completions ਵਰਤਣ ਵਾਲੀਆਂ ਸਾਰੀਆਂ Python ਕਾਲ ਥਾਵਾਂ ਦੀ ਸੂਚੀ ਬਣਾਓ।
- Python ਕੋਡਬੇਸ ਲਈ ਮਾਈਗ੍ਰੇਸ਼ਨ ਯੋਜਨਾ ਅਤੇ ਕ੍ਰਮ ਸੁਝਾਓ।
- Responses API ਉੱਤੇ ਜਾਣ ਲਈ ਸੁਰੱਖਿਅਤ, ਘੱਟੋ-ਘੱਟ ਸੋਧਾਂ ਲਾਗੂ ਕਰੋ।
- ਕਾਲ ਕਰਨ ਵਾਲੇ ਕੋਡ ਨੂੰ Responses ਆਉਟਪੁੱਟ ਸਕੀਮਾ ਵਰਤਣ ਲਈ ਅੱਪਡੇਟ ਕਰੋ; ਪਿੱਛੇ ਵੱਲ ਅਨੁਕੂਲਤਾ ਵਾਲੇ ਰੈਪਰ ਨਾ ਬਣਾਓ।
- ਟੈਸਟ/ਅਤੇ ਲਿੰਟ ਚਲਾਓ; ਮਾਈਗ੍ਰੇਸ਼ਨ ਨਾਲ ਆਈਆਂ ਆਸਾਨੀ ਨਾਲ ਠੀਕ ਹੋਣ ਵਾਲੀਆਂ ਖਾਮੀਆਂ ਸੁਧਾਰੋ।
- ਛੋਟੇ, ਸਮੀਖਿਆਯੋਗ ਬਦਲਾਅ-ਸੈੱਟ ਤਿਆਰ ਕਰੋ ਅਤੇ ਡਿਫ਼ਾਂ ਸਮੇਤ ਅੰਤਿਮ ਸਾਰ ਦਿਓ (ਕਮਿਟ ਨਾ ਕਰੋ).

---

## ਸੁਰੱਖਿਆ ਦੀਆਂ ਹੱਦਾਂ

- ਸਿਰਫ਼ git ਵਰਕਸਪੇਸ ਦੇ ਅੰਦਰਲੀਆਂ ਫ਼ਾਈਲਾਂ ਸੋਧੋ। ਇਸ ਤੋਂ ਬਾਹਰ ਕਦੇ ਨਾ ਲਿਖੋ।
- ਪਿੱਛੇ ਵੱਲ ਅਨੁਕੂਲਤਾ ਵਾਲੇ ਸ਼ਿਮ ਨਾ ਰੱਖੋ; ਕੋਡ ਨੂੰ ਨਵੇਂ API ਰੂਪ ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰੋ।
- ਮਰੇ ਹੋਏ/ਤਬਦੀਲੀ-ਸਬੰਧੀ ਟਿੱਪਣੀਆਂ ਜਾਂ ਬੈਕਅੱਪ ਫ਼ਾਈਲਾਂ ਨਾ ਛੱਡੋ।
- ਜੇ ਪਹਿਲਾਂ ਸਟ੍ਰੀਮਿੰਗ ਵਰਤੀ ਜਾਂਦੀ ਸੀ ਤਾਂ ਉਸਦਾ ਵਿਹਾਰ ਜਿਉਂ ਦਾ ਤਿਉਂ ਰੱਖੋ; ਨਹੀਂ ਤਾਂ ਗੈਰ-ਸਟ੍ਰੀਮਿੰਗ ਵਰਤੋ।
- ਜੇ ਮਨਜ਼ੂਰੀ ਮੋਡ ਚਾਲੂ ਹੈ ਤਾਂ ਕਮਾਂਡਾਂ ਜਾਂ ਨੈੱਟਵਰਕ ਕਾਲਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਮਨਜ਼ੂਰੀ ਮੰਗੋ।
- ਨਾ ਚਲਾਓ `git add`/`git commit`/`git push`; ਸਿਰਫ਼ ਵਰਕਿੰਗ-ਟ੍ਰੀ ਵਿੱਚ ਸੋਧਾਂ ਕਰੋ।

---

## ਕਦਮ 0: Azure OpenAI ਕਲਾਇੰਟ ਮਾਈਗ੍ਰੇਸ਼ਨ (ਪੂਰਵ-ਸ਼ਰਤ)

ਜੇ ਕੋਡਬੇਸ ਵਰਤਦਾ ਹੈ `AzureOpenAI` ਜਾਂ `AsyncAzureOpenAI` ਕਨਸਟਰਕਟਰ, ਤਾਂ ਪਹਿਲਾਂ ਮਿਆਰੀ `OpenAI` / `AsyncOpenAI` ਕਨਸਟਰਕਟਰਾਂ ਵੱਲ ਮਾਈਗ੍ਰੇਟ ਕਰੋ। Azure-ਵਿਸ਼ੇਸ਼ ਕਨਸਟਰਕਟਰ ਅਣਮਨਜ਼ੂਰ ਹਨ `openai>=1.108.1`.

### v1 API ਪਾਥ ਕਿਉਂ?

ਨਵਾਂ `/openai/v1` ਐਂਡਪੌਇੰਟ ਮਿਆਰੀ `OpenAI()` ਕਲਾਇੰਟ ਵਰਤਦਾ ਹੈ, ਨਾ ਕਿ `AzureOpenAI()`, ਇਸਨੂੰ `api_version` ਪੈਰਾਮੀਟਰ ਦੀ ਲੋੜ ਨਹੀਂ ਅਤੇ ਇਹ OpenAI ਤੇ Azure OpenAI ਦੋਵਾਂ ਵਿੱਚ ਇੱਕੋ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦਾ ਹੈ। ਇੱਕੋ ਕਲਾਇੰਟ ਕੋਡ ਭਵਿੱਖ ਲਈ ਵੀ ਤਿਆਰ ਹੈ — ਵਰਜਨ ਪ੍ਰਬੰਧਨ ਦੀ ਲੋੜ ਨਹੀਂ।

### ਮੁੱਖ ਬਦਲਾਅ

| ਪਹਿਲਾਂ | ਬਾਅਦ |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾਓ |

### ਸਫ਼ਾਈ ਜਾਂਚ-ਸੂਚੀ

- ਹਟਾਓ `api_version` ਕਲਾਇੰਟ ਬਣਾਉਣ ਵੇਲੇ ਦਿੱਤਾ ਆਰਗੂਮੈਂਟ।
- ਹਟਾਓ `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` ਇਸ ਦੀਆਂ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲਾਂ ਨੂੰ `.env`, ਐਪ ਸੈਟਿੰਗਾਂ ਅਤੇ Bicep/ਇੰਫਰਾ ਫ਼ਾਈਲਾਂ ਵਿੱਚੋਂ ਹਟਾਓ।
- ਦਾ ਨਾਮ ਬਦਲੋ `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` ਵਿੱਚ `.env`, ਐਪ ਸੈਟਿੰਗਾਂ, Bicep/ਇੰਫਰਾ ਅਤੇ ਟੈਸਟ ਫਿਕਸਚਰਾਂ ਵਿੱਚ (ਮਿਆਰੀ Azure Identity SDK ਰਵਾਇਤ).
- ਯਕੀਨੀ ਬਣਾਓ `openai>=1.108.1` ਵਿੱਚ `requirements.txt` ਜਾਂ `pyproject.toml`.

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਮਾਈਗ੍ਰੇਸ਼ਨ

| ਪੁਰਾਣਾ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ | ਕਾਰਵਾਈ | ਨੋਟਸ |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **ਹਟਾਓ** | v1 ਐਂਡਪੌਇੰਟ ਨਾਲ `api_version` ਦੀ ਲੋੜ ਨਹੀਂ |
| `AZURE_OPENAI_API_VERSION` | **ਹਟਾਓ** | ਉੱਪਰ ਵਾਂਗ ਹੀ |
| `AZURE_OPENAI_CLIENT_ID` | **ਨਾਮ ਬਦਲੋ** → `AZURE_CLIENT_ID` | ਇਸ ਲਈ ਮਿਆਰੀ Azure Identity SDK ਰਵਾਇਤ `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **ਰੱਖੋ** | ਹਾਲੇ ਵੀ ਲੋੜੀਂਦਾ ਹੈ `base_url` ਬਣਾਉਣ ਲਈ |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **ਰੱਖੋ** | ਇਸ ਤਰ੍ਹਾਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ `model` ਵਿੱਚ ਪੈਰਾਮੀਟਰ `responses.create` |
| `AZURE_OPENAI_API_KEY` | **ਰੱਖੋ** | ਇਸ ਤਰ੍ਹਾਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ `api_key` ਕੁੰਜੀ-ਆਧਾਰਿਤ ਪ੍ਰਮਾਣਿਕਤਾ ਲਈ |

ਕਲਾਇੰਟ ਸੈੱਟਅੱਪ ਦੇ ਕੋਡ ਉਦਾਹਰਨਾਂ ਲਈ (ਸਿੰਕ, ਐਸਿੰਕ, EntraID, API ਕੁੰਜੀ, ਬਹੁ-ਕਿਰਾਏਦਾਰ), ਵੇਖੋ [cheat-sheet.md](./references/cheat-sheet.md).

---

## ਕਦਮ 1: ਪੁਰਾਣੀਆਂ ਕਾਲ ਥਾਵਾਂ ਲੱਭੋ

ਚਲਾਓ [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੀ ਲੋੜ ਵਾਲੀਆਂ ਸਾਰੀਆਂ ਕਾਲ ਥਾਵਾਂ ਲੱਭਣ ਲਈ ਸਕ੍ਰਿਪਟ:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

ਜਾਂ ਇਹ ਖੋਜਾਂ ਹੱਥੀਂ ਚਲਾਓ — ਹਰ ਮੇਲ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦਾ ਨਿਸ਼ਾਨਾ ਹੈ:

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

### ਅਨੁਮਾਨੀ ਨਿਯਮ (ਲੱਭਣ ਅਤੇ ਮੁੜ ਲਿਖਣ ਲਈ)

- **Chat Completions ਕਲਾਇੰਟ**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure ਕਲਾਇੰਟ ਕਨਸਟਰਕਟਰ**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **ਟੂਲ**: ਨੇਸਟ ਕੀਤੇ ਫਾਰਮੈਟ ਵਾਲੀਆਂ ਫੰਕਸ਼ਨ-ਕਾਲ ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਨੂੰ (`{"type": "function", "function": {"name": ...}}`) Responses ਦੇ ਫਲੈਟ ਫਾਰਮੈਟ ਵਿੱਚ ਬਦਲੋ (`{"type": "function", "name": ...}`); ਵਰਤੋ `tool_choice`; ਟੂਲ ਨਤੀਜੇ ਇਸ ਰੂਪ ਵਿੱਚ ਵਾਪਸ ਕਰੋ `{"type": "function_call_output", "call_id": ..., "output": ...}` ਆਈਟਮਾਂ (ਦੀ ਥਾਂ ਨਹੀਂ `{"role": "tool", ...}`).
- **ਟੂਲ ਰਾਊਂਡ-ਟ੍ਰਿਪਸ**: ਜਦੋਂ ਮਾਡਲ ਫੰਕਸ਼ਨ ਕਾਲਾਂ ਵਾਪਸ ਕਰੇ, ਤਾਂ ਜੋੜੋ `response.output` ਗੱਲਬਾਤ ਵਿੱਚ ਆਈਟਮਾਂ (ਹੱਥੀਂ ਬਣਾਈ `{"role": "assistant", "tool_calls": [...]}` ਡਿਕਸ਼ਨਰੀ), ਫਿਰ ਹਰ ਨਤੀਜੇ ਲਈ ਜੋੜੋ `function_call_output` ਆਈਟਮਾਂ।
- **ਕੁਝ-ਉਦਾਹਰਨਾਂ ਵਾਲੇ ਟੂਲ ਉਦਾਹਰਨ**: ਜੇ ਗੱਲਬਾਤ ਵਿੱਚ ਹਾਰਡਕੋਡ ਕੀਤੀਆਂ ਟੂਲ ਕਾਲਾਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਹਨ, ਤਾਂ ਉਨ੍ਹਾਂ ਨੂੰ ਬਦਲੋ `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` ਆਈਟਮਾਂ। ID ਦੀ ਸ਼ੁਰੂਆਤ ਇਸ ਨਾਲ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ `fc_`.
- **`pydantic_function_tool()`**: ਇਹ ਹੈਲਪਰ ਹਾਲੇ ਵੀ ਪੁਰਾਣਾ ਨੇਸਟਡ ਫਾਰਮੈਟ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ **ਅਨੁਕੂਲ ਨਹੀਂ** ਦੇ ਨਾਲ `responses.create()`। ਇਸ ਦੀ ਥਾਂ ਹੱਥੀਂ ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਜਾਂ ਫਲੈਟਨਿੰਗ ਰੈਪਰ ਵਰਤੋ।
- **ਕਈ ਵਾਰੀ**: ਐਪ ਵਿੱਚ ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਸੰਭਾਲੋ; ਪਿਛਲੀਆਂ ਵਾਰੀਆਂ ਇਸ ਰਾਹੀਂ ਭੇਜੋ `input` ਆਈਟਮਾਂ।
- **ਫਾਰਮੈਟਿੰਗ**: Chat ਦੇ ਸਿਖਰਲੇ `response_format` ਨੂੰ `text.format` Responses ਵਿੱਚ ਬਦਲੋ। ਮਿਆਰੀ ਰੂਪ: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **ਸਮੱਗਰੀ ਆਈਟਮਾਂ**: Chat `content[].type: "text"` ਨੂੰ Responses ਨਾਲ ਬਦਲੋ `content[].type: "input_text"` ਯੂਜ਼ਰ/ਸਿਸਟਮ ਵਾਰੀਆਂ ਲਈ।
- **ਚਿੱਤਰ ਸਮੱਗਰੀ ਆਈਟਮਾਂ**: Chat `content[].type: "image_url"` ਨੂੰ Responses ਨਾਲ ਬਦਲੋ `content[].type: "input_image"`। `image_url` ਫੀਲਡ ਨੇਸਟਡ ਆਬਜੈਕਟ ਤੋਂ ਬਦਲ ਕੇ `{"url": "..."}` ਇੱਕ ਸਧਾਰਨ ਸਤਰ ਬਣ ਜਾਂਦਾ ਹੈ। ਪਹਿਲਾਂ ਅਤੇ ਬਾਅਦ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਲਈ ਚੀਟ ਸ਼ੀਟ ਵੇਖੋ/।
- **ਰੀਜ਼ਨਿੰਗ ਦੀ ਕੋਸ਼ਿਸ਼**: **ਸਿਰਫ਼ ਤਦੋਂ ਮਾਈਗ੍ਰੇਟ ਕਰੋ `reasoning` ਜੇ ਇਹ ਪਹਿਲਾਂ ਤੋਂ ਮੂਲ ਕੋਡ ਵਿੱਚ ਮੌਜੂਦ ਹੋਵੇ**.
- **ਸਮੱਗਰੀ ਫਿਲਟਰ ਦੀਆਂ ਗਲਤੀਆਂ ਸੰਭਾਲਣਾ**: ਗਲਤੀ ਦੇ ਬਾਡੀ ਦਾ ਢਾਂਚਾ ਬਦਲ ਗਿਆ ਹੈ। Chat Completions ਵਿੱਚ `error.body["innererror"]["content_filter_result"]` (ਇਕਵਚਨ)ਵਰਤਿਆ ਜਾਂਦਾ ਸੀ; Responses API ਵਿੱਚ `error.body["content_filters"][0]["content_filter_results"]` (ਐਰੇ ਦੇ ਅੰਦਰ ਬਹੁਵਚਨ)ਹੁੰਦਾ ਹੈ। ਉਹ ਕੋਡ ਜੋ `innererror` ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ, ਉਸ ਨਾਲ `KeyError`ਗਲਤੀ ਆਵੇਗੀ। ਨਵੇਂ ਪਾਥ ਦੀ ਵਰਤੋਂ ਲਈ ਕੋਡ ਮੁੜ ਲਿਖੋ।
- **ਕੱਚੀਆਂ HTTP ਕਾਲਾਂ**: ਜੇ ਐਪ ਸਿੱਧੇ Azure OpenAI REST API ਨੂੰ ਕਾਲ ਕਰਦੀ ਹੈ (ਰਾਹੀਂ `requests`, `httpx`ਆਦਿ) ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ `/openai/deployments/{name}/chat/completions?api-version=...`ਨੂੰ ਮੁੜ ਲਿਖੋ। ਬੇਨਤੀ ਦਾ ਬਾਡੀ ਬਦਲਦਾ ਹੈ: `/openai/v1/responses`ਬਦਲਦਾ ਹੈ: `messages` → `input`ਜੋੜੋ `max_output_tokens` ਅਤੇ `store: false`ਹਟਾਓ `api-version` ਕੁਐਰੀ ਪੈਰਾਮੀਟਰ। ਜਵਾਬ ਦਾ ਬਾਡੀ ਬਦਲਦਾ ਹੈ: `choices[0].message.content` → `output[0].content[0].text` (ਨੋਟ: `output_text` SDK ਦੀ ਸਹੂਲਤ ਲਈ ਦਿੱਤੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ, ਜੋ ਕੱਚੇ REST JSON ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ ਹੁੰਦੀ).

---

## ਕਦਮ 2: ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਾਗੂ ਕਰੋ

### ਮਾਈਗ੍ਰੇਸ਼ਨ ਨੋਟਸ (Chat Completions → Responses)

- **ਮਾਈਗ੍ਰੇਟ ਕਿਉਂ ਕਰੀਏ**: Responses ਟੈਕਸਟ, ਟੂਲਾਂ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ ਲਈ ਇਕਜੁੱਟ API ਹੈ; Chat Completions ਪੁਰਾਣਾ ਹੈ। GPT-5 ਨਾਲ ਵਧੀਆ ਕਾਰਗੁਜ਼ਾਰੀ ਲਈ Responses ਲਾਜ਼ਮੀ ਹੈ।
- **HTTP**: Azure ਐਂਡਪੌਇੰਟ ਇੱਥੋਂ ਬਦਲਦਾ ਹੈ `/openai/deployments/{name}/chat/completions` ਤੋਂ `/openai/v1/responses`.
- **ਫੀਲਡ**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` ਜਿਉਂ ਦਾ ਤਿਉਂ ਰਹਿੰਦਾ ਹੈ।
- **ਫਾਰਮੈਟਿੰਗ**: `response_format` → `text.format` ਸਹੀ ਆਬਜੈਕਟ ਨਾਲ
- **ਸਮੱਗਰੀ ਆਈਟਮਾਂ**: Chat ਨੂੰ `content[].type: "text"` Responses ਨਾਲ ਬਦਲੋ `content[].type: "input_text"` ਸਿਸਟਮ/ਯੂਜ਼ਰ ਵਾਰੀਆਂ ਲਈ।
- **ਚਿੱਤਰ ਸਮੱਗਰੀ ਆਈਟਮਾਂ**: Chat ਨੂੰ `content[].type: "image_url"` Responses ਨਾਲ ਬਦਲੋ `content[].type: "input_image"`। `image_url` ਫੀਲਡ ਨੂੰ `{"image_url": {"url": "..."}}` ਤੋਂ `{"image_url": "..."}` (ਸਧਾਰਨ ਸਤਰ ਵਿੱਚ ਬਦਲੋ — HTTPS URL ਜਾਂ `data:image/...;base64,...` ਡਾਟਾ URI).

### ਪੈਰਾਮੀਟਰ ਮੈਪਿੰਗ ਹਵਾਲਾ

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (ਆਈਟਮਾਂ ਦੀ ਐਰੇ) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (ਆਬਜੈਕਟ) |
| `temperature` | `temperature` (ਬਦਲਾਅ ਨਹੀਂ) |
| `stop` | `stop` (ਬਦਲਾਅ ਨਹੀਂ) |
| `frequency_penalty` | `frequency_penalty` (ਬਦਲਾਅ ਨਹੀਂ) |
| `presence_penalty` | `presence_penalty` (ਬਦਲਾਅ ਨਹੀਂ) |
| `tools` / ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ | `tools` (ਬਦਲਾਅ ਨਹੀਂ) |
| `seed` | **ਹਟਾਓ** (ਸਮਰਥਿਤ ਨਹੀਂ) |
| `store` | `store` (ਇਸ 'ਤੇ ਸੈੱਟ ਕਰੋ `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (ਫਲੈਟ ਸਤਰ) |

ਪਹਿਲਾਂ ਅਤੇ/ਬਾਅਦ ਵਾਲੇ ਕੋਡ ਦੀਆਂ ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ ਲਈ ਵੇਖੋ [cheat-sheet.md](./references/cheat-sheet.md).

ਟੈਸਟ ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ (ਮੌਕਸ, ਸਨੈਪਸ਼ਾਟ, ਅਸਰਸ਼ਨ)ਵੇਖੋ [test-migration.md](./references/test-migration.md).

ਗਲਤੀਆਂ ਅਤੇ ਹੋਰ ਪੇਚੀਦਗੀਆਂ ਦੇ ਨਿਪਟਾਰੇ ਲਈ ਵੇਖੋ [troubleshooting.md](./references/troubleshooting.md).

---

## ਡਾਟਾ ਰਿਟੇਨਸ਼ਨ ਅਤੇ ਸਟੇਟ

- ਸੈੱਟ ਕਰੋ `store: false` Responses ਦੀਆਂ ਸਾਰੀਆਂ ਬੇਨਤੀਆਂ 'ਤੇ।
- ਪਿਛਲੇ ਸੁਨੇਹਾ ID ਜਾਂ ਸਰਵਰ 'ਤੇ ਸੰਭਾਲੇ ਸੰਦਰਭ 'ਤੇ ਨਿਰਭਰ ਨਾ ਕਰੋ; ਸਟੇਟ ਕਲਾਇੰਟ ਵੱਲੋਂ ਸੰਭਾਲੋ ਅਤੇ ਮੈਟਾਡੇਟਾ ਘੱਟ ਤੋਂ ਘੱਟ ਰੱਖੋ।

---

## ਸਵੀਕ੍ਰਿਤੀ ਮਾਪਦੰਡ

### ਕੋਡ-ਪੱਧਰੀ ਸ਼ਰਤਾਂ (ਸਭ ਪਾਸ ਹੋਣੀਆਂ ਲਾਜ਼ਮੀ ਹਨ)

- [ ] ਇਸ ਲਈ ਕੋਈ ਮੇਲ ਨਹੀਂ `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` ਮਾਈਗ੍ਰੇਟ ਕੀਤੀਆਂ ਫਾਈਲਾਂ ਵਿੱਚ।
- [ ] ਇਸ ਲਈ ਕੋਈ ਮੇਲ ਨਹੀਂ `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — ਸਾਰੇ ਕੰਸਟਰਕਟਰ ਵਰਤਦੇ ਹਨ `OpenAI`/`AsyncOpenAI` v1 ਐਂਡਪੌਇੰਟ ਨਾਲ।
- [ ] ਇਸ ਲਈ ਕੋਈ ਮੇਲ ਨਹੀਂ `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models ਦੇ ਕੋਡ ਪਾਥ ਹਟਾਏ ਗਏ।
- [ ] ਇਸ ਲਈ ਕੋਈ ਮੇਲ ਨਹੀਂ `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ ਕੋਡ ਵਰਤਦਾ ਹੈ `OpenAIChatClient` (ਜੋ Responses API ਵਰਤਦਾ ਹੈ)। 1.0.0 ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਵਰਜਨ ਵਿੱਚ, ਅੱਪਗ੍ਰੇਡ ਕਰੋ `agent-framework-openai>=1.0.0`.
- [ ] ਸਾਰੀਆਂ `ChatOpenAI(...)` ਕਾਲਾਂ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ `use_responses_api=True`.
- [ ] ਇਸ ਲਈ ਕੋਈ ਮੇਲ ਨਹੀਂ `rg "choices\[0\]"` — ਜਵਾਬ ਤੱਕ ਪਹੁੰਚਣ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ `resp.output_text` ਜਾਂ Responses ਦਾ ਆਉਟਪੁੱਟ ਸਕੀਮਾ।
- [ ] ਕੋਈ `response_format` ਸਿਖਰਲੇ ਪੱਧਰ 'ਤੇ ਨਹੀਂ; ਸਾਰਾ ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ ਵਰਤਦਾ ਹੈ `text={"format": {...}}`.
- [ ] `openai>=1.108.1` ਅਤੇ `azure-identity` ਵਿੱਚ `requirements.txt` ਜਾਂ `pyproject.toml`; ਨਿਰਭਰਤਾਵਾਂ ਮੁੜ ਇੰਸਟਾਲ ਕੀਤੀਆਂ ਗਈਆਂ।
- [ ] `store=False` ਹਰ `responses.create` ਕਾਲ 'ਤੇ ਸੈੱਟ ਕੀਤਾ ਗਿਆ।
- [ ] ਕੋਈ `api_version` ਕਲਾਇੰਟ ਬਣਾਉਣ ਸਮੇਂ ਨਹੀਂ; `AZURE_OPENAI_API_VERSION` ਵਾਤਾਵਰਣ ਫਾਈਲਾਂ ਅਤੇ ਇਨਫ੍ਰਾ ਤੋਂ ਹਟਾਇਆ ਗਿਆ।

### ਟੈਸਟ ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਦੀਆਂ ਸ਼ਰਤਾਂ (ਸਭ ਪਾਸ ਹੋਣੀਆਂ ਲਾਜ਼ਮੀ ਹਨ)

- [ ] ਇਸ ਲਈ ਕੋਈ ਮੇਲ ਨਹੀਂ `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] ਇਸ ਲਈ ਕੋਈ ਮੇਲ ਨਹੀਂ `rg "_azure_ad_token_provider" tests/` — ਅਸਰਸ਼ਨ ਅੱਪਡੇਟ ਕੀਤੇ ਗਏ ਹਨ ਤਾਂ ਜੋ ਜਾਂਚਣ `isinstance(client, AsyncOpenAI)` ਜਾਂ `base_url`.
- [ ] ਇਸ ਲਈ ਕੋਈ ਮੇਲ ਨਹੀਂ `rg "prompt_filter_results|content_filter_results" tests/` — Azure-ਵਿਸ਼ੇਸ਼ ਫਿਲਟਰ ਮੌਕ ਹਟਾਏ ਗਏ।
- [ ] ਮੌਕ ਫਿਕਸਚਰ ਵਰਤਦੇ ਹਨ `kwargs.get("input")` ਨਹੀਂ `kwargs.get("messages")`.
- [ ] ਸਨੈਪਸ਼ਾਟ / ਗੋਲਡਨ ਫਾਈਲਾਂ Responses ਸਟ੍ਰੀਮਿੰਗ ਦੇ ਰੂਪ ਅਨੁਸਾਰ ਅੱਪਡੇਟ ਕੀਤੀਆਂ ਗਈਆਂ (ਕੋਈ ਨਹੀਂ `choices[0]`, `function_call`, `logprobs`ਆਦਿ।).
- [ ] `pytest` ਸਾਰੇ ਟੈਸਟ ਅੱਪਡੇਟਾਂ ਤੋਂ ਬਾਅਦ ਬਿਨਾਂ ਕਿਸੇ ਅਸਫਲਤਾ ਦੇ ਪਾਸ ਹੁੰਦਾ ਹੈ।

### ਵਿਹਾਰਕ ਸ਼ਰਤਾਂ (ਹੱਥੀਂ ਜਾਂ ਟੈਸਟ ਹਾਰਨੈੱਸ ਰਾਹੀਂ ਤਸਦੀਕ ਕਰੋ)

- [ ] **ਬੁਨਿਆਦੀ ਪੂਰਾ ਹੋਣਾ**: ਨਾਨ-ਸਟ੍ਰੀਮਿੰਗ `responses.create` ਗੈਰ-ਖਾਲੀ ਨਤੀਜਾ ਦਿੰਦਾ ਹੈ `output_text`.
- [ ] **ਸਟ੍ਰੀਮ ਸਮਾਨਤਾ**: ਜੇ ਮੂਲ ਕੋਡ ਸਟ੍ਰੀਮਿੰਗ ਵਰਤਦਾ ਸੀ, ਤਾਂ ਮਾਈਗ੍ਰੇਟ ਕੀਤਾ ਕੋਡ ਸਟ੍ਰੀਮ ਕਰਦਾ ਹੈ ਅਤੇ ਦਿੰਦਾ ਹੈ `response.output_text.delta` ਗੈਰ-ਖਾਲੀ ਡੈਲਟਾਵਾਂ ਵਾਲੇ ਇਵੈਂਟ।
- [ ] **ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ**: ਜੇ ਵਰਤ ਰਹੇ ਹੋ `text.format` ਦੇ ਨਾਲ `json_schema`, `json.loads(resp.output_text)` ਸਫਲ ਹੁੰਦਾ ਹੈ ਅਤੇ ਸਕੀਮਾ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ।
- [ ] **ਟੂਲ-ਕਾਲ ਲੂਪ**: ਜੇ ਟੂਲ ਵਰਤੇ ਜਾਂਦੇ ਹਨ, ਤਾਂ ਮਾਡਲ ਟੂਲ ਕਾਲਾਂ ਕਰਦਾ ਹੈ, ਐਪ ਉਨ੍ਹਾਂ ਨੂੰ ਚਲਾਉਂਦੀ ਹੈ ਅਤੇ ਅਗਲੀ ਬੇਨਤੀ ਅੰਤਿਮ ਜਵਾਬ ਦਿੰਦੀ ਹੈ `output_text` (ਕੋਈ ਅਨੰਤ ਲੂਪ ਨਹੀਂ).
- [ ] **ਐਸਿੰਕ ਸਮਾਨਤਾ**: ਜੇ `AsyncAzureOpenAI` ਵਰਤਿਆ ਗਿਆ ਸੀ, ਤਾਂ `AsyncOpenAI` ਇਸ ਨਾਲ ਬਰਾਬਰ ਕੰਮ ਕਰਦਾ ਹੈ `await`.
- [ ] **ਗਲਤੀ ਦਰ**: ਕੋਈ ਨਵੀਂ 400/401/ਮਾਈਗ੍ਰੇਸ਼ਨ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਬੇਸਲਾਈਨ ਨਾਲ ਤੁਲਨਾ ਕਰਨ 'ਤੇ 404 ਗਲਤੀਆਂ ਨਹੀਂ।

### ਸੌਂਪਣ ਵਾਲੀਆਂ ਚੀਜ਼ਾਂ

- ਸਾਰ ਵਿੱਚ ਸੋਧੀਆਂ ਫਾਈਲਾਂ, ਪੁਰਾਣੀਆਂ ਕਾਲ ਸਾਈਟਾਂ ਦੀਆਂ ਪਹਿਲਾਂ ਅਤੇ/ਬਾਅਦ ਦੀਆਂ ਗਿਣਤੀਆਂ ਅਤੇ ਅਗਲੇ ਕਦਮ ਸ਼ਾਮਲ ਹਨ।
- ਤਬਦੀਲੀਆਂ ਸਿਰਫ਼ ਵਰਕਿੰਗ ਟ੍ਰੀ ਵਿੱਚ ਕੀਤੀਆਂ ਸੋਧਾਂ ਹਨ (ਕੋਈ ਕਮਿਟ ਨਹੀਂ).

---

## SDK ਵਰਜਨ ਦੀਆਂ ਲੋੜਾਂ

| ਪੈਕੇਜ | ਘੱਟੋ-ਘੱਟ ਵਰਜਨ |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | ਨਵੀਨਤਮ (EntraID ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ) |

---

## ਹਵਾਲੇ

- [ਚੀਟ ਸ਼ੀਟ — ਕੋਡ ਦੇ ਸਾਰੇ ਸਨਿੱਪਟ](./references/cheat-sheet.md)
- [ਟੈਸਟ ਮਾਈਗ੍ਰੇਸ਼ਨ — ਮੌਕਸ, ਸਨੈਪਸ਼ਾਟ, ਅਸਰਸ਼ਨ](./references/test-migration.md)
- [ਸਮੱਸਿਆ-ਨਿਪਟਾਰਾ — ਗਲਤੀਆਂ, ਜੋਖਮ ਸਾਰਣੀ, ਪੇਚੀਦਗੀਆਂ](./references/troubleshooting.md)
- [detect_legacy.py — ਸਵੈਚਾਲਿਤ ਸਕੈਨਰ](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI ਸਟਾਰਟਰ ਕਿੱਟ](https://aka.ms/openai/start)
- [Azure OpenAI Responses API ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API ਵਰਜਨ ਜੀਵਨ-ਚੱਕਰ](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API ਹਵਾਲਾ](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->