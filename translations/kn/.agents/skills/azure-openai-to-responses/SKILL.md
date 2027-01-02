---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions‌ನಿಂದ Responses APIಗೆ Python ಆ್ಯಪ್‌ಗಳನ್ನು ಸ್ಥಳಾಂತರಿಸಿ

> **ಅಧಿಕೃತ ಮಾರ್ಗದರ್ಶನ — ನಿಖರವಾಗಿ ಅನುಸರಿಸಿ**
>
> Azure OpenAI Chat Completions ಬಳಸುವ Python ಕೋಡ್‌ಬೇಸ್‌ಗಳನ್ನು
> ಏಕೀಕೃತ Responses APIಗೆ ಸ್ಥಳಾಂತರಿಸಲು ಈ ಕೌಶಲ್ಯ ನೆರವಾಗುತ್ತದೆ. ಈ ಸೂಚನೆಗಳನ್ನು ನಿಖರವಾಗಿ ಅನುಸರಿಸಿ.
> ಪ್ಯಾರಾಮೀಟರ್ ಮ್ಯಾಪಿಂಗ್‌ಗಳನ್ನು ಊಹಿಸಬೇಡಿ ಅಥವಾ API ರೂಪಗಳನ್ನು ಕಲ್ಪಿಸಬೇಡಿ.

---

## ಯಾವಾಗ ಸಕ್ರಿಯಗೊಳಿಸಬೇಕು

ಬಳಕೆದಾರರು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಬಯಸಿದಾಗ ಈ ಕೌಶಲ್ಯವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ:
- Azure OpenAI Chat Completions‌ನಿಂದ Responses APIಗೆ Python ಆ್ಯಪ್ ಸ್ಥಳಾಂತರಿಸುವುದು
- Azure OpenAI ವಿರುದ್ಧ ಇತ್ತೀಚಿನ API ರೂಪಕ್ಕೆ Python OpenAI SDK ಬಳಕೆಯನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವುದು
- Azureನಲ್ಲಿ Responses ಅಗತ್ಯವಿರುವ GPT-5 ಅಥವಾ ನಂತರದ ಮಾದರಿಗಳಿಗಾಗಿ Python ಕೋಡ್ ಸಿದ್ಧಪಡಿಸುವುದು
- ಇದರಿಂದ ಬದಲಾಯಿಸುವುದು `AzureOpenAI`/`AsyncAzureOpenAI` ಪ್ರಮಾಣಿತ `OpenAI`/`AsyncOpenAI` v1 ಎಂಡ್‌ಪಾಯಿಂಟ್ ಹೊಂದಿರುವ ಕ್ಲೈಂಟ್‌ಗೆ
- ಇವುಗಳಿಗೆ ಸಂಬಂಧಿಸಿದ ಅಪ್ರಚಲಿತಗೊಳಿಸುವಿಕೆ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಸರಿಪಡಿಸುವುದು `AzureOpenAI` ಕನ್‌ಸ್ಟ್ರಕ್ಟರ್‌ಗಳು ಅಥವಾ `api_version`

---

## ⚠️ ಮಾದರಿ ಹೊಂದಾಣಿಕೆ — ಮೊದಲು ಪರಿಶೀಲಿಸಿ

> **ಸ್ಥಳಾಂತರಿಸುವ ಮೊದಲು, ನಿಮ್ಮ Azure OpenAI ನಿಯೋಜನೆಯು Responses API ಅನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.**

### 1. ನಿಮ್ಮ ನಿಯೋಜನೆಯನ್ನು ತ್ವರಿತವಾಗಿ ಪರೀಕ್ಷಿಸಿ (ಅತ್ಯಂತ ವೇಗವಾದ)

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

> **ಸೂಚನೆ**: `max_output_tokens` ಇದಕ್ಕೆ ಕನಿಷ್ಠ **16 ಮೌಲ್ಯವಿದೆ** Azure OpenAIನಲ್ಲಿ. 16ಕ್ಕಿಂತ ಕಡಿಮೆ ಮೌಲ್ಯಗಳು 400 ದೋಷವನ್ನು ಉಂಟುಮಾಡುತ್ತವೆ. ತ್ವರಿತ ಪರೀಕ್ಷೆಗಳಿಗೆ 50+ ಬಳಸಿ.

ಇದು 404 ನೀಡಿದರೆ, ನಿಯೋಜನೆಯ ಮಾದರಿ ಇನ್ನೂ Responses ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ — ಕೆಳಗಿನ ಉಲ್ಲೇಖವನ್ನು ಪರಿಶೀಲಿಸಿ ಅಥವಾ ಬೆಂಬಲಿತ ಮಾದರಿಯೊಂದಿಗೆ ಮರುನಿಯೋಜಿಸಿ.

### 2. ನಿಮ್ಮ ಪ್ರದೇಶದಲ್ಲಿ ಲಭ್ಯವಿರುವ ಮಾದರಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)

ನಿಮ್ಮ ನಿರ್ದಿಷ್ಟ ಪ್ರದೇಶದಲ್ಲಿ Responses API ಬೆಂಬಲದೊಂದಿಗೆ ಯಾವ ಮಾದರಿಗಳು ಲಭ್ಯವಿವೆ ಎಂಬುದನ್ನು ನೋಡಲು ಅಂತರ್ನಿರ್ಮಿತ ಮಾದರಿ ಹೊಂದಾಣಿಕೆ ಸಾಧನವನ್ನು ರನ್ ಮಾಡಿ:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

ಇದು Azure ARM ಅನ್ನು ನೇರವಾಗಿ ಪ್ರಶ್ನಿಸಿ ಹೊಂದಾಣಿಕೆ ಮ್ಯಾಟ್ರಿಕ್ಸ್ ತೋರಿಸುತ್ತದೆ — ಯಾವ ಮಾದರಿಗಳು Responses, ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್, ಸಾಧನಗಳು ಇತ್ಯಾದಿಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತವೆ. ಫಲಿತಾಂಶಗಳನ್ನು ಸೀಮಿತಗೊಳಿಸಲು `--filter gpt-5.1,gpt-5.2` ಬಳಸಿ ಅಥವಾ `--json` ಸ್ಕ್ರಿಪ್ಟಿಂಗ್‌ಗಾಗಿ ಬಳಸಿ.

### 3. ಸಂಪೂರ್ಣ ಮಾದರಿ ಬೆಂಬಲ ಉಲ್ಲೇಖ

- **ನೇರ ಪ್ರಶ್ನೆ**: `python migrate.py models` (ಮೇಲೆ ನೋಡಿ — ಪ್ರದೇಶಕ್ಕೆ ನಿರ್ದಿಷ್ಟ, ಸದಾ ನವೀಕೃತ)
- **ಲಭ್ಯತೆಯನ್ನು ವೀಕ್ಷಿಸಿ**: [ಮಾದರಿ ಸಾರಾಂಶ ಕೋಷ್ಟಕ ಮತ್ತು ಪ್ರದೇಶವಾರು ಲಭ್ಯತೆ](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **ತ್ವರಿತ ಪ್ರಾರಂಭ ಮತ್ತು ಮಾರ್ಗದರ್ಶನ**: **https://aka.ms/openai/start**

### ⚠️ ಹಳೆಯ ಮಾದರಿಗಳ ಮಿತಿಗಳು

> **ಎಚ್ಚರಿಕೆ**: ಹಳೆಯ ಮಾದರಿಗಳು (ಇವುಗಳಿಗಿಂತ ಹಿಂದಿನವು `gpt-4.1`) Responses APIಯ ಎಲ್ಲಾ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಬೆಂಬಲಿಸದೇ ಇರಬಹುದು.
>
> ಹಳೆಯ ಮಾದರಿಗಳಲ್ಲಿ ತಿಳಿದಿರುವ ಮಿತಿಗಳು:
> - **`reasoning` ಪ್ಯಾರಾಮೀಟರ್**: ಅನೇಕ ತರ್ಕ-ಆಧಾರಿತವಲ್ಲದ ಮಾದರಿಗಳಲ್ಲಿ ಬೆಂಬಲಿತವಲ್ಲ. ಮೂಲ ಕೋಡ್‌ನಲ್ಲಿ ಈಗಾಗಲೇ ಇದ್ದರೆ ಮಾತ್ರ `reasoning` ಸ್ಥಳಾಂತರಿಸಿ.
> - **`seed` ಪ್ಯಾರಾಮೀಟರ್**: Responses APIಯಲ್ಲಿ ಯಾವುದೇ ರೀತಿಯಲ್ಲೂ ಬೆಂಬಲಿತವಲ್ಲ — ಎಲ್ಲ ವಿನಂತಿಗಳಿಂದ ತೆಗೆದುಹಾಕಿ.
> - **ಇದರ ಮೂಲಕ ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್ `text.format`**: ಹಳೆಯ ಮಾದರಿಗಳು `strict: true` JSON ಸ್ಕೀಮಾಗಳನ್ನು ವಿಶ್ವಾಸಾರ್ಹವಾಗಿ ಜಾರಿಗೊಳಿಸದೇ ಇರಬಹುದು.
> - **ಸಾಧನಗಳ ಸಂಯೋಜನೆ**: GPT-5+ ಆಂತರಿಕ ತಾರ್ಕಿಕ ಪ್ರಕ್ರಿಯೆಯ ಭಾಗವಾಗಿ ಸಾಧನ ಕರೆಗಳನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ. Responses ಬಳಸುವ ಹಳೆಯ ಮಾದರಿಗಳೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ, ಆದರೆ ಈ ಆಳವಾದ ಏಕೀಕರಣ ಅವುಗಳಲ್ಲಿ ಇರುವುದಿಲ್ಲ.
> - **Temperature ಮಿತಿಗಳು**: ಇದಕ್ಕೆ ಸ್ಥಳಾಂತರಿಸುವಾಗ `gpt-5`, temperature ಅನ್ನು ಬಿಡಬೇಕು ಅಥವಾ `1`ಗೆ ಹೊಂದಿಸಬೇಕು. ಹಳೆಯ ಮಾದರಿಗಳಿಗೆ ಇಂತಹ ಮಿತಿ ಇಲ್ಲ.

### O-ಸರಣಿಯ ತಾರ್ಕಿಕ ಮಾದರಿಗಳು (o1, o3-mini, o3, o4-mini)

O-ಸರಣಿಯ ಮಾದರಿಗಳಿಗೆ ವಿಶಿಷ್ಟ ಪ್ಯಾರಾಮೀಟರ್ ಮಿತಿಗಳಿವೆ. O-ಸರಣಿಯ ಮಾದರಿಗಳನ್ನು ಗುರಿಯಾಗಿಟ್ಟುಕೊಂಡಿರುವ ಆ್ಯಪ್‌ಗಳನ್ನು ಸ್ಥಳಾಂತರಿಸುವಾಗ:

- **`temperature`**: ಇದನ್ನು ಕಡ್ಡಾಯವಾಗಿ `1` (ಗೆ ಹೊಂದಿಸಿ ಅಥವಾ ಬಿಡಿ). O-ಸರಣಿಯ ಮಾದರಿಗಳು ಇತರ ಮೌಲ್ಯಗಳನ್ನು ಸ್ವೀಕರಿಸುವುದಿಲ್ಲ.
- **`max_completion_tokens` → `max_output_tokens`**: Azureಗೆ ನಿರ್ದಿಷ್ಟವಾದ `max_completion_tokens` ಬಳಸುವ ಆ್ಯಪ್‌ಗಳು ಇದಕ್ಕೆ ಬದಲಾಯಿಸಬೇಕು `max_output_tokens`. ಹೆಚ್ಚಿನ ಮೌಲ್ಯಗಳನ್ನು ಹೊಂದಿಸಿ (4096+) ಏಕೆಂದರೆ ತಾರ್ಕಿಕ ಟೋಕನ್‌ಗಳೂ ಮಿತಿಗೆ ಸೇರುತ್ತವೆ.
- **`reasoning_effort`**: ಆ್ಯಪ್ ಬಳಸುತ್ತಿದ್ದರೆ `reasoning_effort` (ಕಡಿಮೆ/ಮಧ್ಯಮ/ಹೆಚ್ಚಿನ), ಅದನ್ನೇ ಉಳಿಸಿಕೊಳ್ಳಿ — Responses API O-ಸರಣಿಯ ಮಾದರಿಗಳಿಗೆ ಈ ಪ್ಯಾರಾಮೀಟರ್ ಅನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.
- **ಸ್ಟ್ರೀಮಿಂಗ್ ನಡವಳಿಕೆ**: O-ಸರಣಿಯ ಮಾದರಿಗಳು ಪಠ್ಯ ಡೆಲ್ಟಾ ಈವೆಂಟ್‌ಗಳನ್ನು ಹೊರಹಾಕುವ ಮೊದಲು ತಾರ್ಕಿಕ ಪ್ರಕ್ರಿಯೆ ಮುಗಿಯುವವರೆಗೆ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಸಂಗ್ರಹಿಸಬಹುದು. ಸ್ಟ್ರೀಮಿಂಗ್ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ, ಆದರೆ ಮೊದಲ `response.output_text.delta` GPT ಮಾದರಿಗಳಿಗಿಂತ ಹೆಚ್ಚು ವಿಳಂಬವಾಗಿ ಬರಬಹುದು.
- **`top_p`**: O-ಸರಣಿಯಲ್ಲಿ ಬೆಂಬಲಿತವಲ್ಲ — ಇದ್ದರೆ ತೆಗೆದುಹಾಕಿ.
- **ಸಾಧನ ಬಳಕೆ**: O-ಸರಣಿಯ ಮಾದರಿಗಳು Responses API ಮೂಲಕ GPT ಮಾದರಿಗಳಂತೆಯೇ ಸಾಧನಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತವೆ, ಆದರೆ ಸಾಧನ ಕರೆಗಳ ಸಂಯೋಜನೆಯ ಗುಣಮಟ್ಟ ಮಾದರಿಯಿಂದ ಮಾದರಿಗೆ ಬದಲಾಗುತ್ತದೆ.

**ಕ್ರಮ — ಮಾದರಿಯ ಕುರಿತು ಮುಂಚಿತ ಸಲಹೆ**: ಸ್ಕ್ಯಾನ್ ಹಂತದಲ್ಲಿ, ಆ್ಯಪ್ ಯಾವ ಮಾದರಿಯನ್ನು ಗುರಿಯಾಗಿಸಿಕೊಂಡಿದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ (ನಿಯೋಜನೆಯ ಹೆಸರುಗಳು, env vars, ಸಂರಚನೆ). ಮಾದರಿಯು ಇದಕ್ಕಿಂತ ಹಳೆಯದಾಗಿದ್ದರೆ `gpt-4.1` (gpt-4.1+ ಅಲ್ಲದ), ಬಳಕೆದಾರರಿಗೆ ಮುಂಚಿತವಾಗಿ ತಿಳಿಸಿ:
- ಪ್ರಸ್ತುತ ಮಾದರಿಯಲ್ಲಿಯೇ ಮೂಲಭೂತ ಪಠ್ಯ, ಚಾಟ್, ಸ್ಟ್ರೀಮಿಂಗ್ ಮತ್ತು ಸಾಧನಗಳಿಗೆ ಸ್ಥಳಾಂತರವು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ.
- ಹೊಸ ಮಾದರಿಗಳು (`gpt-5.1`, `gpt-5.2`) ಉತ್ತಮ ಸಾಧನ ಸಂಯೋಜನೆ, ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್ ಜಾರಿಗೊಳಿಸುವಿಕೆ, ತಾರ್ಕಿಕ ಸಾಮರ್ಥ್ಯ ಮತ್ತು ಹಲವು ಪ್ರದೇಶಗಳಲ್ಲಿ ಲಭ್ಯತೆಯನ್ನು ಒದಗಿಸುತ್ತವೆ.
- ಸಿದ್ಧರಾದಾಗ ತಮ್ಮ ನಿಯೋಜನೆಯನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡುವುದನ್ನು ಪರಿಗಣಿಸಬೇಕು — ಇದು ಸ್ಥಳಾಂತರಕ್ಕೆ ಅಡ್ಡಿಯಾಗುವುದಿಲ್ಲ.

ಮಾದರಿ ಆವೃತ್ತಿಯ ಆಧಾರದಲ್ಲಿ ಸ್ಥಳಾಂತರವನ್ನು ತಡೆಯಬೇಡಿ ಅಥವಾ ನಿರಾಕರಿಸಬೇಡಿ. ಈ ಸಲಹೆ ಮಾಹಿತಿಗಾಗಿ ಮಾತ್ರ.

### GitHub Models Responses API ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) Responses API ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ.**

ಕೋಡ್‌ಬೇಸ್‌ನಲ್ಲಿ GitHub Models ಕೋಡ್ ಪಥವಿದ್ದರೆ (ಇದನ್ನು ಹುಡುಕಿ `base_url` ಇದಕ್ಕೆ ಸೂಚಿಸುವ `models.github.ai` ಅಥವಾ `models.inference.ai.azure.com`), **ಅದನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ತೆಗೆದುಹಾಕಿ** ಸ್ಥಳಾಂತರದ ಸಮಯದಲ್ಲಿ. Responses APIಗೆ Azure OpenAI, OpenAI ಅಥವಾ ಹೊಂದಾಣಿಕೆಯ ಸ್ಥಳೀಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಗತ್ಯವಿದೆ (ಉದಾ., Responses ಬೆಂಬಲವಿರುವ Ollama).

ಸ್ಕ್ಯಾನ್ ವೇಳೆ ಕ್ರಮ:
- ತೆಗೆದುಹಾಕಬೇಕಾದ GitHub Models ಕೋಡ್ ಪಥಗಳನ್ನು ಗುರುತಿಸಿ.

---

## ಫ್ರೇಮ್‌ವರ್ಕ್ ಸ್ಥಳಾಂತರ

ಅನೇಕ ಆ್ಯಪ್‌ಗಳು OpenAI ಮೇಲ್ಭಾಗದಲ್ಲಿ ಉನ್ನತ ಮಟ್ಟದ ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ. ಇವುಗಳನ್ನು ಸ್ಥಳಾಂತರಿಸುವಾಗ, ಕೇವಲ ಆಧಾರವಾಗಿರುವ OpenAI ಕರೆಗಳಲ್ಲ, ಫ್ರೇಮ್‌ವರ್ಕ್‌ನ ಸ್ವಂತ APIಯೂ ಬದಲಾಗುತ್ತದೆ.

### Microsoft Agent Framework (MAF)

**ಮೊದಲು ನಿಮ್ಮ MAF ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ** — ನೀವು MAF 1.0.0+ ಅಥವಾ 1.0.0ಕ್ಕಿಂತ ಹಿಂದಿನ ಬೀಟಾದಲ್ಲಿದ್ದೀರಾ ಎಂಬುದರ ಮೇಲೆ ಸ್ಥಳಾಂತರ ಅವಲಂಬಿತವಾಗಿದೆ/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **ಈಗಾಗಲೇ Responses API ಬಳಸುತ್ತದೆ** — ಸ್ಥಳಾಂತರಿಸುವ ಅಗತ್ಯವಿಲ್ಲ. ಕೋಡ್‌ಬೇಸ್ ಹಳೆಯದನ್ನು ಬಳಸುತ್ತಿದ್ದರೆ `OpenAIChatCompletionClient` (ಇದು ಬಳಸುವುದು `chat.completions.create`), ಅದನ್ನು ಇದರಿಂದ ಬದಲಾಯಿಸಿ `OpenAIChatClient`.

| ಮೊದಲು | ನಂತರ |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

ನಿಮ್ಮ ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಲು: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0ಕ್ಕಿಂತ ಹಿಂದಿನದು (ಬೀಟಾ/rc ಬಿಡುಗಡೆಗಳು)

MAF 1.0.0ಕ್ಕಿಂತ ಹಿಂದಿನ ಆವೃತ್ತಿಗಳಲ್ಲಿ, `OpenAIChatClient` Chat Completions ಬಳಸುತ್ತಿತ್ತು. ಇದಕ್ಕೆ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ `agent-framework-openai>=1.0.0` ಇಲ್ಲಿ `OpenAIChatClient` ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ Responses API ಬಳಸುತ್ತದೆ.

ಬೇರೆ ಬದಲಾವಣೆಗಳ ಅಗತ್ಯವಿಲ್ಲ — `Agent` ಮತ್ತು ಸಾಧನ APIಗಳು ಹಾಗೆಯೇ ಇರುತ್ತವೆ.

### LangChain (`langchain-openai`)

ಸೇರಿಸಿ `use_responses_api=True` ಗೆ `ChatOpenAI()`. ಇದರಿಂದ ಪ್ರತಿಕ್ರಿಯೆ ಪಡೆಯುವ ವಿಧಾನವನ್ನೂ ಬದಲಾಯಿಸಿ `.content` ಗೆ `.text`.

| ಮೊದಲು | ನಂತರ |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

ಸಂಪೂರ್ಣ ಮೊದಲು ಮತ್ತು ನಂತರದ/ಕೋಡ್ ಉದಾಹರಣೆಗಳಿಗಾಗಿ ನೋಡಿ [cheat-sheet.md](./references/cheat-sheet.md).

---

## ಫ್ರಂಟ್‌ಎಂಡ್ ಸ್ಥಳಾಂತರ ಮಾರ್ಗದರ್ಶನ

> **Responses API ಸರ್ವರ್-ಸೈಡ್‌ಗೆ ಸಂಬಂಧಿಸಿದೆ.** ನಿಮ್ಮ Python ಬ್ಯಾಕೆಂಡ್ ಅನ್ನು ಸ್ಥಳಾಂತರಿಸಿ; ಬ್ಯಾಕೆಂಡ್ ಕೇವಲ ಪಾಸ್-ಥ್ರೂ ಆಗಿರದ ಹೊರತು ಫ್ರಂಟ್‌ಎಂಡ್‌ನ HTTP ಒಪ್ಪಂದವನ್ನು ಬದಲಾಯಿಸಬಾರದು — ಅಂಥ ಸಂದರ್ಭದಲ್ಲಿ, ಅನುವಾದದ ಮಧ್ಯದ ಪದರವನ್ನು ತೆಗೆದುಹಾಕಲು Responses ವಿನಂತಿಯ ರೂಪವನ್ನು ಅಳವಡಿಸಿಕೊಳ್ಳುವುದನ್ನು ಪರಿಗಣಿಸಿ. ಫ್ರಂಟ್‌ಎಂಡ್ ಕ್ಲೈಂಟ್-ಸೈಡ್ ಕೀ ಬಳಸಿ ನೇರವಾಗಿ OpenAIಗೆ ಕರೆ ಮಾಡಿದರೆ, ಆ ಕರೆಗಳನ್ನು ಮೊದಲು ಬ್ಯಾಕೆಂಡ್‌ಗೆ ವರ್ಗಾಯಿಸಿ.

### `@microsoft/ai-chat-protocol` ಅಪ್ರಚಲಿತಗೊಳಿಸುವಿಕೆ

ಈ `@microsoft/ai-chat-protocol` npm ಪ್ಯಾಕೇಜ್ ಅಪ್ರಚಲಿತವಾಗಿದೆ; ಇದನ್ನು ಬದಲಾಯಿಸಬೇಕು [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). ಫ್ರಂಟ್‌ಎಂಡ್‌ನಲ್ಲಿ ಇದು ಕಂಡುಬಂದರೆ:

1. CDN ಸ್ಕ್ರಿಪ್ಟ್ ಟ್ಯಾಗ್ ಬದಲಾಯಿಸಿ:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. ಇದನ್ನು ತೆಗೆದುಹಾಕಿ `AIChatProtocolClient` ಇನ್‌ಸ್ಟ್ಯಾನ್ಷಿಯೇಶನ್ (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. ಇದನ್ನು ಬದಲಾಯಿಸಿ `client.getStreamedCompletion(messages)` ನೇರ `fetch()` ಬ್ಯಾಕೆಂಡ್ ಸ್ಟ್ರೀಮಿಂಗ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಕರೆಯೊಂದಿಗೆ.
4. ಇದನ್ನು ಬದಲಾಯಿಸಿ `for await (const response of result)` ಇದರಿಂದ `for await (const chunk of readNDJSONStream(response.body))`.
5. ಪ್ರಾಪರ್ಟಿ ಪ್ರವೇಶವನ್ನು ಇದರಿಂದ ಬದಲಾಯಿಸಿ `response.delta.content` / `response.error` ಗೆ `chunk.delta.content` / `chunk.error`.

---

## ಗುರಿಗಳು

- Azure OpenAI ವಿರುದ್ಧ Chat Completions ಅಥವಾ ಹಳೆಯ Completions ಬಳಸುವ ಎಲ್ಲಾ Python ಕರೆ ಸ್ಥಳಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ.
- Python ಕೋಡ್‌ಬೇಸ್‌ಗಾಗಿ ಸ್ಥಳಾಂತರ ಯೋಜನೆ ಮತ್ತು ಅನುಕ್ರಮವನ್ನು ಪ್ರಸ್ತಾಪಿಸಿ.
- Responses APIಗೆ ಬದಲಾಯಿಸಲು ಸುರಕ್ಷಿತ, ಕನಿಷ್ಠ ಸಂಪಾದನೆಗಳನ್ನು ಅನ್ವಯಿಸಿ.
- Responses ಔಟ್‌ಪುಟ್ ಸ್ಕೀಮಾವನ್ನು ಬಳಸುವಂತೆ ಕರೆ ಮಾಡುವವರನ್ನು ನವೀಕರಿಸಿ; ಹಳೆಯ ಆವೃತ್ತಿಗಳೊಂದಿಗೆ ಹೊಂದಾಣಿಕೆ ಮಾಡುವ wrapper‌ಗಳನ್ನು ಸೇರಿಸಬೇಡಿ.
- ಪರೀಕ್ಷೆಗಳನ್ನು ರನ್ ಮಾಡಿ/ಲಿಂಟ್‌ಗಳನ್ನು ರನ್ ಮಾಡಿ; ಸ್ಥಳಾಂತರದಿಂದ ಉಂಟಾದ ಸರಳ ಸಮಸ್ಯೆಗಳನ್ನು ಸರಿಪಡಿಸಿ.
- ಪರಿಶೀಲಿಸಲು ಸುಲಭವಾದ ಸಣ್ಣ ಬದಲಾವಣೆಗಳ ಗುಂಪುಗಳನ್ನು ಸಿದ್ಧಪಡಿಸಿ ಮತ್ತು diff‌ಗಳೊಂದಿಗೆ ಅಂತಿಮ ಸಾರಾಂಶ ನೀಡಿ (ಕಮಿಟ್ ಮಾಡಬೇಡಿ).

---

## ನಿಯಂತ್ರಣಗಳು

- Git ಕಾರ್ಯಸ್ಥಳದ ಒಳಗಿನ ಫೈಲ್‌ಗಳನ್ನು ಮಾತ್ರ ಮಾರ್ಪಡಿಸಿ. ಹೊರಗೆ ಎಂದಿಗೂ ಬರೆಯಬೇಡಿ.
- ಹಿಂದಿನ ಆವೃತ್ತಿಗಳೊಂದಿಗೆ ಹೊಂದಾಣಿಕೆ ಕಾಪಾಡುವ shim‌ಗಳನ್ನು ಉಳಿಸಬೇಡಿ; ಕೋಡ್ ಅನ್ನು ಹೊಸ API ರೂಪಕ್ಕೆ ಸ್ಥಳಾಂತರಿಸಿ.
- ತೆಗೆದುಹಾಕಲಾದ/ಸ್ಥಳಾಂತರದ ಕಾಮೆಂಟ್‌ಗಳು ಅಥವಾ ಬ್ಯಾಕಪ್ ಫೈಲ್‌ಗಳನ್ನು ಉಳಿಸಬೇಡಿ.
- ಹಿಂದೆ ಸ್ಟ್ರೀಮಿಂಗ್ ಬಳಸಿದ್ದರೆ ಅದರ ನಡವಳಿಕೆಯನ್ನು ಉಳಿಸಿ; ಇಲ್ಲದಿದ್ದರೆ ಸ್ಟ್ರೀಮಿಂಗ್ ಅಲ್ಲದ ವಿಧಾನ ಬಳಸಿ.
- ಅನುಮೋದನೆ ಮೋಡ್‌ನಲ್ಲಿದ್ದರೆ ಕಮಾಂಡ್‌ಗಳನ್ನು ಅಥವಾ ನೆಟ್‌ವರ್ಕ್ ಕರೆಗಳನ್ನು ರನ್ ಮಾಡುವ ಮೊದಲು ಅನುಮತಿ ಕೇಳಿ.
- ಇದನ್ನು ರನ್ ಮಾಡಬೇಡಿ `git add`/`git commit`/`git push`; ಕಾರ್ಯಸ್ಥಳದಲ್ಲಿನ ಸಂಪಾದನೆಗಳನ್ನು ಮಾತ್ರ ಮಾಡಿ.

---

## ಹಂತ 0: Azure OpenAI ಕ್ಲೈಂಟ್ ಸ್ಥಳಾಂತರ (ಪೂರ್ವಾಪೇಕ್ಷೆ)

ಕೋಡ್‌ಬೇಸ್ ಬಳಸುತ್ತಿದ್ದರೆ `AzureOpenAI` ಅಥವಾ `AsyncAzureOpenAI` ಕನ್‌ಸ್ಟ್ರಕ್ಟರ್‌ಗಳನ್ನು, ಮೊದಲು ಪ್ರಮಾಣಿತ `OpenAI` / `AsyncOpenAI` ಕನ್‌ಸ್ಟ್ರಕ್ಟರ್‌ಗಳಿಗೆ ಸ್ಥಳಾಂತರಿಸಿ. Azureಗೆ ನಿರ್ದಿಷ್ಟವಾದ ಕನ್‌ಸ್ಟ್ರಕ್ಟರ್‌ಗಳು ಅಪ್ರಚಲಿತಗೊಳಿಸಲ್ಪಟ್ಟಿವೆ `openai>=1.108.1`.

### v1 API ಮಾರ್ಗ ಯಾಕೆ?

ಹೊಸ `/openai/v1` ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪ್ರಮಾಣಿತ `OpenAI()` ಕ್ಲೈಂಟ್ ಅನ್ನು ಬಳಸುತ್ತದೆ; ಬದಲಿಗೆ `AzureOpenAI()`, ಯಾವುದೇ `api_version` ಪ್ಯಾರಾಮೀಟರ್ ಅಗತ್ಯವಿಲ್ಲ ಮತ್ತು OpenAI ಹಾಗೂ Azure OpenAI ಎರಡರಲ್ಲೂ ಒಂದೇ ರೀತಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. ಅದೇ ಕ್ಲೈಂಟ್ ಕೋಡ್ ಭವಿಷ್ಯಕ್ಕೂ ಸಿದ್ಧ — ಆವೃತ್ತಿ ನಿರ್ವಹಣೆಯ ಅಗತ್ಯವಿಲ್ಲ.

### ಪ್ರಮುಖ ಬದಲಾವಣೆಗಳು

| ಮೊದಲು | ನಂತರ |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | ಸಂಪೂರ್ಣವಾಗಿ ತೆಗೆದುಹಾಕಿ |

### ಸ್ವಚ್ಛಗೊಳಿಸುವ ಪರಿಶೀಲನಾಪಟ್ಟಿ

- ತೆಗೆದುಹಾಕಿ `api_version` ಕ್ಲೈಂಟ್ ನಿರ್ಮಾಣದಿಂದ ಆರ್ಗ್ಯುಮೆಂಟ್.
- ಇವುಗಳನ್ನು ತೆಗೆದುಹಾಕಿ `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` ಇಂದಿನ ಪರಿಸರ ಚರಗಳು `.env`, ಆ್ಯಪ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳು ಮತ್ತು Bicep/ಮೂಲಸೌಕರ್ಯ ಫೈಲ್‌ಗಳಿಂದ.
- ಹೆಸರನ್ನು ಬದಲಾಯಿಸಿ `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` ಇದರಲ್ಲಿ `.env`, ಆ್ಯಪ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳು, Bicep/ಮೂಲಸೌಕರ್ಯ ಮತ್ತು ಪರೀಕ್ಷಾ ಫಿಕ್ಚರ್‌ಗಳಲ್ಲಿ (ಪ್ರಮಾಣಿತ Azure Identity SDK ಸಂಪ್ರದಾಯ).
- ಇದನ್ನು ಖಚಿತಪಡಿಸಿ `openai>=1.108.1` ಇದರಲ್ಲಿ `requirements.txt` ಅಥವಾ `pyproject.toml`.

### ಪರಿಸರ ಚರಗಳ ಸ್ಥಳಾಂತರ

| ಹಳೆಯ env var | ಕ್ರಮ | ಟಿಪ್ಪಣಿಗಳು |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **ತೆಗೆದುಹಾಕಿ** | ಇಲ್ಲ `api_version` v1 ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ ಅಗತ್ಯವಿದೆ |
| `AZURE_OPENAI_API_VERSION` | **ತೆಗೆದುಹಾಕಿ** | ಮೇಲಿನಂತೆಯೇ |
| `AZURE_OPENAI_CLIENT_ID` | **ಹೆಸರನ್ನು ಬದಲಾಯಿಸಿ** → `AZURE_CLIENT_ID` | ಇದಕ್ಕಾಗಿ ಪ್ರಮಾಣಿತ Azure Identity SDK ಸಂಪ್ರದಾಯ `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **ಉಳಿಸಿ** | ಇದಕ್ಕೆ ಇನ್ನೂ ಅಗತ್ಯವಿದೆ `base_url` ನಿರ್ಮಾಣ |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **ಉಳಿಸಿ** | ಇದರಂತೆ ಬಳಸಲಾಗುತ್ತದೆ `model` ಇದರಲ್ಲಿ ಪ್ಯಾರಾಮೀಟರ್ `responses.create` |
| `AZURE_OPENAI_API_KEY` | **ಉಳಿಸಿ** | ಇದರಂತೆ ಬಳಸಲಾಗುತ್ತದೆ `api_key` ಕೀ ಆಧಾರಿತ ದೃಢೀಕರಣಕ್ಕಾಗಿ |

ಕ್ಲೈಂಟ್ ಸೆಟಪ್ ಕೋಡ್ ಉದಾಹರಣೆಗಳಿಗಾಗಿ (ಸಿಂಕ್, ಅಸಿಂಕ್, EntraID, API ಕೀ, ಬಹು-ಟೆನಂಟ್), ನೋಡಿ [cheat-sheet.md](./references/cheat-sheet.md).

---

## ಹಂತ 1: ಹಳೆಯ ಕರೆ ಸ್ಥಳಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ

ಇದನ್ನು ರನ್ ಮಾಡಿ [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) ಸ್ಥಳಾಂತರಿಸಬೇಕಾದ ಎಲ್ಲಾ ಕರೆ ಸ್ಥಳಗಳನ್ನು ಹುಡುಕಲು ಸ್ಕ್ರಿಪ್ಟ್:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

ಅಥವಾ ಈ ಹುಡುಕಾಟಗಳನ್ನು ಕೈಯಾರೆ ರನ್ ಮಾಡಿ — ಪ್ರತಿ ಹೊಂದಾಣಿಕೆಯೂ ಸ್ಥಳಾಂತರ ಗುರಿಯಾಗಿದೆ:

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

### ಗುರುತಿಸುವ ಸೂಚನೆಗಳು (ಪತ್ತೆಹಚ್ಚಿ ಮರುಬರೆಯಿರಿ)

- **Chat Completions ಕ್ಲೈಂಟ್**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure ಕ್ಲೈಂಟ್ ಕನ್‌ಸ್ಟ್ರಕ್ಟರ್‌ಗಳು**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **ಸಾಧನಗಳು**: ನೆಸ್ಟೆಡ್ ರೂಪದಲ್ಲಿರುವ function-calling ಸಾಧನ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಪರಿವರ್ತಿಸಿ (`{"type": "function", "function": {"name": ...}}`) Responses‌ನ ಫ್ಲಾಟ್ ರೂಪಕ್ಕೆ (`{"type": "function", "name": ...}`); ಬಳಸಿ `tool_choice`; ಸಾಧನ ಫಲಿತಾಂಶಗಳನ್ನು ಹೀಗೆ ಹಿಂತಿರುಗಿಸಿ `{"type": "function_call_output", "call_id": ..., "output": ...}` ಐಟಂಗಳು (ಬದಲಿಗೆ `{"role": "tool", ...}`).
- **ಸಾಧನದ ರೌಂಡ್-ಟ್ರಿಪ್‌ಗಳು**: ಮಾದರಿ ಫಂಕ್ಷನ್ ಕರೆಗಳನ್ನು ಹಿಂತಿರುಗಿಸಿದಾಗ, ಸೇರಿಸಿ `response.output` ಸಂಭಾಷಣೆಗೆ ಐಟಂಗಳನ್ನು (ಕೈಯಾರೆ ರಚಿಸಿದ `{"role": "assistant", "tool_calls": [...]}` dict), ನಂತರ ಸೇರಿಸಿ `function_call_output` ಪ್ರತಿ ಫಲಿತಾಂಶಕ್ಕೂ ಐಟಂಗಳನ್ನು.
- **ಫ್ಯೂ-ಶಾಟ್ ಸಾಧನ ಉದಾಹರಣೆಗಳು**: ಸಂಭಾಷಣೆಯಲ್ಲಿ ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಲಾದ ಸಾಧನ ಕರೆಗಳ ಉದಾಹರಣೆಗಳಿದ್ದರೆ, ಅವುಗಳನ್ನು `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` ಐಟಂಗಳಾಗಿ ಪರಿವರ್ತಿಸಿ. IDಗಳು ಇದರಿಂದ ಪ್ರಾರಂಭವಾಗಬೇಕು `fc_`.
- **`pydantic_function_tool()`**: ಈ ಸಹಾಯಕವು ಇನ್ನೂ ಹಳೆಯ ನೆಸ್ಟೆಡ್ ಸ್ವರೂಪವನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ ಮತ್ತು ಇದು **ಹೊಂದಾಣಿಕೆಯಾಗುವುದಿಲ್ಲ** ಇದರೊಂದಿಗೆ `responses.create()`. ಕೈಯಾರೆ ಸಾಧನ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಅಥವಾ ಫ್ಲ್ಯಾಟನಿಂಗ್ ರ್ಯಾಪರ್ ಅನ್ನು ಬಳಸಿ.
- **ಬಹು-ತಿರುವುಗಳು**: ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸವನ್ನು ನಿರ್ವಹಿಸಿ; ಹಿಂದಿನ ತಿರುವುಗಳನ್ನು ಇದರ ಮೂಲಕ ಕಳುಹಿಸಿ `input` ಐಟಂಗಳು.
- **ಫಾರ್ಮ್ಯಾಟಿಂಗ್**: Chat‌ನ ಉನ್ನತ-ಮಟ್ಟದ `response_format` ಇದರಿಂದ `text.format` Responses‌ನಲ್ಲಿ ಬದಲಾಯಿಸಿ. ಪ್ರಮಾಣಿತ ಆಕಾರ: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **ವಿಷಯದ ಐಟಂಗಳು**: Chat ಅನ್ನು `content[].type: "text"` Responses‌ನಿಂದ `content[].type: "input_text"` ಬಳಕೆದಾರರ/ಸಿಸ್ಟಂ ತಿರುವುಗಳಿಗಾಗಿ ಬದಲಾಯಿಸಿ.
- **ಚಿತ್ರದ ವಿಷಯದ ಐಟಂಗಳು**: Chat ಅನ್ನು `content[].type: "image_url"` Responses‌ನಿಂದ `content[].type: "input_image"`ಗೆ ಬದಲಾಯಿಸಿ. ಇದರ `image_url` ಫೀಲ್ಡ್ ನೆಸ್ಟೆಡ್ ಆಬ್ಜೆಕ್ಟ್‌ನಿಂದ `{"url": "..."}` ಸರಳ ಸ್ಟ್ರಿಂಗ್‌ಗೆ ಬದಲಾಗುತ್ತದೆ. ಇದಕ್ಕಿಂತ ಮೊದಲು ಮತ್ತು ನಂತರದ ಉದಾಹರಣೆಗಳಿಗಾಗಿ ಚೀಟ್ ಶೀಟ್ ನೋಡಿ/ಉದಾಹರಣೆಗಳು.
- **ರೀಸನಿಂಗ್ ಪ್ರಯತ್ನದ ಮಟ್ಟ**: **ಮೂಲ ಕೋಡ್‌ನಲ್ಲಿ ಈಗಾಗಲೇ ಇದ್ದರೆ ಮಾತ್ರ `reasoning` ಮೈಗ್ರೇಟ್ ಮಾಡಿ**.
- **ವಿಷಯ ಫಿಲ್ಟರ್ ದೋಷ ನಿರ್ವಹಣೆ**: ದೋಷದ ಬಾಡಿ ರಚನೆ ಬದಲಾಗಿದೆ. Chat Completions‌ನಲ್ಲಿ ಬಳಸಿದ್ದು `error.body["innererror"]["content_filter_result"]` (ಏಕವಚನ); Responses API ಬಳಸುವುದು `error.body["content_filters"][0]["content_filter_results"]` (ಬಹುವಚನ, ಅರೇ ಒಳಗೆ). ಇದನ್ನು ಪ್ರವೇಶಿಸುವ ಕೋಡ್ `innererror` ದೋಷವನ್ನು ಎಸೆಯುತ್ತದೆ `KeyError`. ಹೊಸ ಪಾತ್ ಬಳಸುವಂತೆ ಮರುಬರೆಯಿರಿ.
- **ಕಚ್ಚಾ HTTP ಕರೆಗಳು**: ಅಪ್ಲಿಕೇಶನ್ ನೇರವಾಗಿ Azure OpenAI REST APIಗೆ ಕರೆ ಮಾಡಿದರೆ (ಇದರ ಮೂಲಕ `requests`, `httpx`, ಇತ್ಯಾದಿ.) ಬಳಸಿ `/openai/deployments/{name}/chat/completions?api-version=...`, ಇದಕ್ಕೆ ಮರುಬರೆಯಿರಿ `/openai/v1/responses`. ವಿನಂತಿಯ ಬಾಡಿ ಬದಲಾಗುತ್ತದೆ: `messages` → `input`, ಸೇರಿಸಿ `max_output_tokens` ಮತ್ತು `store: false`, ತೆಗೆದುಹಾಕಿ `api-version` ಕ್ವೆರಿ ಪ್ಯಾರಾಮೀಟರ್. ಪ್ರತಿಕ್ರಿಯೆಯ ಬಾಡಿ ಬದಲಾಗುತ್ತದೆ: `choices[0].message.content` → `output[0].content[0].text` (ಗಮನಿಸಿ: `output_text` ಇದು ಕಚ್ಚಾ REST JSON‌ನಲ್ಲಿ ಇಲ್ಲದ SDK ಅನುಕೂಲಕರ ಪ್ರಾಪರ್ಟಿ).

---

## ಹಂತ 2: ಮೈಗ್ರೇಶನ್ ಅನ್ವಯಿಸಿ

### ಮೈಗ್ರೇಶನ್ ಟಿಪ್ಪಣಿಗಳು (Chat Completions → Responses)

- **ಏಕೆ ಮೈಗ್ರೇಟ್ ಮಾಡಬೇಕು**: Responses ಎನ್ನುವುದು ಪಠ್ಯ, ಸಾಧನಗಳು ಮತ್ತು ಸ್ಟ್ರೀಮಿಂಗ್‌ಗಾಗಿ ಏಕೀಕೃತ API; Chat Completions ಹಳೆಯದು. GPT-5 ಜೊತೆ ಉತ್ತಮ ಕಾರ್ಯಕ್ಷಮತೆಗಾಗಿ Responses ಕಡ್ಡಾಯವಾಗಿದೆ.
- **HTTP**: Azure ಎಂಡ್‌ಪಾಯಿಂಟ್ ಇದರಿಂದ ಬದಲಾಗುತ್ತದೆ `/openai/deployments/{name}/chat/completions` ಇದಕ್ಕೆ `/openai/v1/responses`.
- **ಫೀಲ್ಡ್‌ಗಳು**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` ಅದೇ ಆಗಿರುತ್ತದೆ.
- **ಫಾರ್ಮ್ಯಾಟಿಂಗ್**: `response_format` → `text.format` ಸರಿಯಾದ ಆಬ್ಜೆಕ್ಟ್‌ನೊಂದಿಗೆ.
- **ವಿಷಯದ ಐಟಂಗಳು**: Chat ಅನ್ನು `content[].type: "text"` Responses‌ನಿಂದ `content[].type: "input_text"` ಸಿಸ್ಟಂ/ಬಳಕೆದಾರರ ತಿರುವುಗಳಿಗಾಗಿ ಬದಲಾಯಿಸಿ.
- **ಚಿತ್ರದ ವಿಷಯದ ಐಟಂಗಳು**: Chat ಅನ್ನು `content[].type: "image_url"` Responses‌ನಿಂದ `content[].type: "input_image"`ಗೆ ಬದಲಾಯಿಸಿ. ಇದನ್ನು ಫ್ಲ್ಯಾಟ್ ಮಾಡಿ `image_url` ಫೀಲ್ಡ್ ಅನ್ನು `{"image_url": {"url": "..."}}` ಇದರಿಂದ `{"image_url": "..."}` (ಸರಳ ಸ್ಟ್ರಿಂಗ್‌ಗೆ — HTTPS URL ಅಥವಾ `data:image/...;base64,...` data URI).

### ಪ್ಯಾರಾಮೀಟರ್ ಮ್ಯಾಪಿಂಗ್ ಉಲ್ಲೇಖ

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (ಐಟಂಗಳ ಅರೇ) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (ಆಬ್ಜೆಕ್ಟ್) |
| `temperature` | `temperature` (ಬದಲಾಗಿಲ್ಲ) |
| `stop` | `stop` (ಬದಲಾಗಿಲ್ಲ) |
| `frequency_penalty` | `frequency_penalty` (ಬದಲಾಗಿಲ್ಲ) |
| `presence_penalty` | `presence_penalty` (ಬದಲಾಗಿಲ್ಲ) |
| `tools` / ಫಂಕ್ಷನ್-ಕಾಲಿಂಗ್ | `tools` (ಬದಲಾಗಿಲ್ಲ) |
| `seed` | **ತೆಗೆದುಹಾಕಿ** (ಬೆಂಬಲಿತವಲ್ಲ) |
| `store` | `store` (ಇದಕ್ಕೆ ಹೊಂದಿಸಿ `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (ಫ್ಲ್ಯಾಟ್ ಸ್ಟ್ರಿಂಗ್) |

ಸಂಪೂರ್ಣ ಮೊದಲು ಮತ್ತು ನಂತರದ/ಕೋಡ್ ಉದಾಹರಣೆಗಳಿಗಾಗಿ ನೋಡಿ [cheat-sheet.md](./references/cheat-sheet.md).

ಪರೀಕ್ಷಾ ಮೂಲಸೌಕರ್ಯ ಮೈಗ್ರೇಶನ್‌ಗಾಗಿ (ಮಾಕ್ಸ್, ಸ್ನ್ಯಾಪ್‌ಶಾಟ್‌ಗಳು, ಅಸರ್ಷನ್‌ಗಳು)ನೋಡಿ [test-migration.md](./references/test-migration.md).

ದೋಷಗಳು ಮತ್ತು ಗಮನಿಸಬೇಕಾದ ಅಂಶಗಳ ನಿವಾರಣೆಗಾಗಿ ನೋಡಿ [troubleshooting.md](./references/troubleshooting.md).

---

## ಡೇಟಾ ಧಾರಣೆ ಮತ್ತು ಸ್ಥಿತಿ

- ಹೊಂದಿಸಿ `store: false` ಎಲ್ಲಾ Responses ವಿನಂತಿಗಳಲ್ಲಿ.
- ಹಿಂದಿನ ಸಂದೇಶ IDಗಳು ಅಥವಾ ಸರ್ವರ್‌ನಲ್ಲಿ ಸಂಗ್ರಹಿಸಿದ ಸಂದರ್ಭವನ್ನು ಅವಲಂಬಿಸಬೇಡಿ; ಸ್ಥಿತಿಯನ್ನು ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ ನಿರ್ವಹಿಸಿ ಮತ್ತು ಮೆಟಾಡೇಟಾವನ್ನು ಕನಿಷ್ಠಗೊಳಿಸಿ.

---

## ಸ್ವೀಕೃತಿ ಮಾನದಂಡಗಳು

### ಕೋಡ್-ಮಟ್ಟದ ಗೇಟ್‌ಗಳು (ಎಲ್ಲವೂ ಯಶಸ್ವಿಯಾಗಬೇಕು)

- [ ] ಇದಕ್ಕೆ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳಿಲ್ಲ `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` ಮೈಗ್ರೇಟ್ ಮಾಡಿದ ಫೈಲ್‌ಗಳಲ್ಲಿ.
- [ ] ಇದಕ್ಕೆ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳಿಲ್ಲ `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — ಎಲ್ಲಾ ಕನ್‌ಸ್ಟ್ರಕ್ಟರ್‌ಗಳು ಇದನ್ನು ಬಳಸುತ್ತವೆ `OpenAI`/`AsyncOpenAI` v1 ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ.
- [ ] ಇದಕ್ಕೆ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳಿಲ್ಲ `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models ಕೋಡ್ ಪಾತ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ.
- [ ] ಇದಕ್ಕೆ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳಿಲ್ಲ `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ ಕೋಡ್ ಬಳಸುವುದು `OpenAIChatClient` (ಇದು Responses API ಬಳಸುತ್ತದೆ). 1.0.0ಕ್ಕಿಂತ ಹಿಂದಿನ ಆವೃತ್ತಿಗಳಲ್ಲಿ, ಇದಕ್ಕೆ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ `agent-framework-openai>=1.0.0`.
- [ ] ಎಲ್ಲಾ `ChatOpenAI(...)` ಕರೆಗಳಲ್ಲಿ ಇದನ್ನು ಸೇರಿಸಬೇಕು `use_responses_api=True`.
- [ ] ಇದಕ್ಕೆ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳಿಲ್ಲ `rg "choices\[0\]"` — ಎಲ್ಲಾ ಪ್ರತಿಕ್ರಿಯೆ ಪ್ರವೇಶಗಳು ಇದನ್ನು ಬಳಸುತ್ತವೆ `resp.output_text` ಅಥವಾ Responses ಔಟ್‌ಪುಟ್ ಸ್ಕೀಮಾವನ್ನು.
- [ ] ಯಾವುದೇ `response_format` ಉನ್ನತ ಮಟ್ಟದಲ್ಲಿ ಇಲ್ಲ; ಎಲ್ಲಾ ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್‌ಗಳು ಬಳಸುವುದು `text={"format": {...}}`.
- [ ] `openai>=1.108.1` ಮತ್ತು `azure-identity` ಇದರಲ್ಲಿ `requirements.txt` ಅಥವಾ `pyproject.toml`; ಅವಲಂಬನೆಗಳನ್ನು ಮರುಸ್ಥಾಪಿಸಲಾಗಿದೆ.
- [ ] `store=False` ಪ್ರತಿ `responses.create` ಕರೆಗೂ ಹೊಂದಿಸಿ.
- [ ] ಯಾವುದೇ `api_version` ಕ್ಲೈಂಟ್ ನಿರ್ಮಾಣದಲ್ಲಿ ಇಲ್ಲ; `AZURE_OPENAI_API_VERSION` ಪರಿಸರ ಫೈಲ್‌ಗಳು ಮತ್ತು ಮೂಲಸೌಕರ್ಯದಿಂದ ತೆಗೆದುಹಾಕಲಾಗಿದೆ.

### ಪರೀಕ್ಷಾ ಮೂಲಸೌಕರ್ಯ ಗೇಟ್‌ಗಳು (ಎಲ್ಲವೂ ಯಶಸ್ವಿಯಾಗಬೇಕು)

- [ ] ಇದಕ್ಕೆ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳಿಲ್ಲ `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] ಇದಕ್ಕೆ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳಿಲ್ಲ `rg "_azure_ad_token_provider" tests/` — ಅಸರ್ಷನ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುವಂತೆ ನವೀಕರಿಸಲಾಗಿದೆ `isinstance(client, AsyncOpenAI)` ಅಥವಾ `base_url`.
- [ ] ಇದಕ್ಕೆ ಯಾವುದೇ ಹೊಂದಾಣಿಕೆಗಳಿಲ್ಲ `rg "prompt_filter_results|content_filter_results" tests/` — Azure-ನಿರ್ದಿಷ್ಟ ಫಿಲ್ಟರ್ ಮಾಕ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ.
- [ ] ಮಾಕ್ ಫಿಕ್ಚರ್‌ಗಳು ಬಳಸುವುದು `kwargs.get("input")` ಇಲ್ಲ, ಬದಲಿಗೆ `kwargs.get("messages")`.
- [ ] ಸ್ನ್ಯಾಪ್‌ಶಾಟ್ / ಗೋಲ್ಡನ್ ಫೈಲ್‌ಗಳನ್ನು Responses ಸ್ಟ್ರೀಮಿಂಗ್ ಆಕಾರಕ್ಕೆ ನವೀಕರಿಸಲಾಗಿದೆ (ಇಲ್ಲ `choices[0]`, `function_call`, `logprobs`, ಇತ್ಯಾದಿ.).
- [ ] `pytest` ಎಲ್ಲಾ ಪರೀಕ್ಷಾ ನವೀಕರಣಗಳ ನಂತರ ಯಾವುದೇ ವೈಫಲ್ಯಗಳಿಲ್ಲದೆ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ.

### ವರ್ತನಾ ಗೇಟ್‌ಗಳು (ಕೈಯಾರೆ ಅಥವಾ ಪರೀಕ್ಷಾ ಹಾರ್ನೆಸ್ ಮೂಲಕ ಪರಿಶೀಲಿಸಿ)

- [ ] **ಮೂಲಭೂತ ಪೂರ್ಣಗೊಳಿಕೆ**: ಸ್ಟ್ರೀಮಿಂಗ್ ಅಲ್ಲದ `responses.create` ಖಾಲಿಯಲ್ಲದ ಫಲಿತಾಂಶವನ್ನು ನೀಡುತ್ತದೆ `output_text`.
- [ ] **ಸ್ಟ್ರೀಮ್ ಸಮಾನತೆ**: ಮೂಲ ಕೋಡ್ ಸ್ಟ್ರೀಮಿಂಗ್ ಬಳಸಿದ್ದರೆ, ಮೈಗ್ರೇಟ್ ಮಾಡಿದ ಕೋಡ್ ಸ್ಟ್ರೀಮ್ ಆಗಿ, ಇವುಗಳನ್ನು ನೀಡುತ್ತದೆ `response.output_text.delta` ಖಾಲಿಯಲ್ಲದ ಡೆಲ್ಟಾಗಳಿರುವ ಈವೆಂಟ್‌ಗಳು.
- [ ] **ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್**: ಬಳಸುತ್ತಿದ್ದರೆ `text.format` ಇದರೊಂದಿಗೆ `json_schema`, `json.loads(resp.output_text)` ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಂಡು ಸ್ಕೀಮಾಗೆ ಹೊಂದುತ್ತದೆ.
- [ ] **ಸಾಧನ-ಕರೆ ಲೂಪ್**: ಸಾಧನಗಳನ್ನು ಬಳಸುತ್ತಿದ್ದರೆ, ಮಾದರಿ ಸಾಧನ ಕರೆಗಳನ್ನು ನೀಡುತ್ತದೆ, ಅಪ್ಲಿಕೇಶನ್ ಅವುಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತದೆ ಮತ್ತು ಮುಂದಿನ ವಿನಂತಿಯು ಅಂತಿಮ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ನೀಡುತ್ತದೆ `output_text` (ಅನಂತ ಲೂಪ್ ಇರುವುದಿಲ್ಲ).
- [ ] **ಅಸಿಂಕ್ ಸಮಾನತೆ**: ಬಳಸಿದ್ದರೆ `AsyncAzureOpenAI` ಇದಕ್ಕೆ ಸಮಾನವಾದದ್ದು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ `AsyncOpenAI` ಇದರೊಂದಿಗೆ `await`.
- [ ] **ದೋಷ ಪ್ರಮಾಣ**: ಹೊಸ 400 ಅಥವಾ/401/ಮೈಗ್ರೇಶನ್‌ಗೂ ಮುಂಚಿನ ಬೇಸ್‌ಲೈನ್‌ಗೆ ಹೋಲಿಸಿದಾಗ 404 ದೋಷಗಳಿಲ್ಲ.

### ವಿತರಿಸಬೇಕಾದವುಗಳು

- ಸಾರಾಂಶದಲ್ಲಿ ಸಂಪಾದಿಸಿದ ಫೈಲ್‌ಗಳು, ಹಳೆಯ ಕರೆ ಸ್ಥಳಗಳ ಮೊದಲು ಮತ್ತು ನಂತರದ/ಎಣಿಕೆಗಳು ಹಾಗೂ ಮುಂದಿನ ಹಂತಗಳು ಸೇರಿವೆ.
- ಬದಲಾವಣೆಗಳು ವರ್ಕಿಂಗ್-ಟ್ರೀ ಎಡಿಟ್‌ಗಳು ಮಾತ್ರ (ಕಮಿಟ್‌ಗಳಿಲ್ಲ).

---

## SDK ಆವೃತ್ತಿಯ ಅವಶ್ಯಕತೆಗಳು

| ಪ್ಯಾಕೇಜ್ | ಕನಿಷ್ಠ ಆವೃತ್ತಿ |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | ಇತ್ತೀಚಿನದು (EntraID ದೃಢೀಕರಣಕ್ಕಾಗಿ) |

---

## ಉಲ್ಲೇಖಗಳು

- [ಚೀಟ್ ಶೀಟ್ — ಎಲ್ಲಾ ಕೋಡ್ ತುಣುಕುಗಳು](./references/cheat-sheet.md)
- [ಪರೀಕ್ಷಾ ಮೈಗ್ರೇಶನ್ — ಮಾಕ್‌ಗಳು, ಸ್ನ್ಯಾಪ್‌ಶಾಟ್‌ಗಳು, ಅಸರ್ಷನ್‌ಗಳು](./references/test-migration.md)
- [ದೋಷನಿವಾರಣೆ — ದೋಷಗಳು, ಅಪಾಯದ ಕೋಷ್ಟಕ, ಗಮನಿಸಬೇಕಾದ ಅಂಶಗಳು](./references/troubleshooting.md)
- [detect_legacy.py — ಸ್ವಯಂಚಾಲಿತ ಸ್ಕ್ಯಾನರ್](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API ದಸ್ತಾವೇಜುಗಳು](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API ಆವೃತ್ತಿಯ ಜೀವನಚಕ್ರ](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API ಉಲ್ಲೇಖ](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->