---
name: testing-course-samples
---
# ਕੋਰਸ ਦੇ ਨਮੂਨਿਆਂ ਦੀ ਜਾਂਚ

ਜਾਂਚੋ ਕਿ ਪਾਠ ਦੇ ਨੋਟਬੁੱਕ ਅਤੇ ਕੋਡ ਨਮੂਨੇ ਲਾਈਵ
Microsoft Foundry / Azure OpenAI ਸੈੱਟਅੱਪ ਦੇ ਖ਼ਿਲਾਫ਼ ਚੱਲਦੇ ਹਨ। ਰਿਪੋ ਵਿੱਚ ਇੱਕ ਰਨਰ ਦਿੱਤਾ ਗਿਆ ਹੈ
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) ਜੋ
ਹਰ Python ਨੋਟਬੁੱਕ ਨੂੰ ਹੈੱਡਲੈੱਸ ਢੰਗ ਨਾਲ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ PASS/FAIL ਮੈਟ੍ਰਿਕਸ ਛਾਪਦਾ ਹੈ।

## ਕਦੋਂ ਵਰਤਣਾ ਹੈ
- “ਮੇਰੀਆਂ ਸਾਰੀਆਂ ਨੋਟਬੁੱਕਾਂ ਦੀ ਜਾਂਚ ਕਰੋ / ਅਤੇ ਨਮੂਨਿਆਂ ਨੂੰ ਮੇਰੀ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੇ ਖ਼ਿਲਾਫ਼ ਚਲਾਓ।”
- “ਪੈਕੇਜ ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਜਾਂ ਮਾਡਲ ਬਦਲਣ ਤੋਂ ਬਾਅਦ ਕੋਰਸ ਦੀ ਸਮੋਕ-ਟੈਸਟਿੰਗ ਕਰੋ।”
- “ਕਿਹੜੇ ਪਾਠ ਲਾਈਵ ਜਾਂਚ ਵਿੱਚ / ਪਾਸ ਜਾਂ ਫੇਲ੍ਹ ਹੁੰਦੇ ਹਨ?”

ਇਸਨੂੰ **ਨਾ** AI Smoke Test GitHub Action ਲਈ ਵਰਤੋ (ਜੋ ਜਾਂਚਦਾ ਹੈ *ਤੈਨਾਤ ਕੀਤੇ*
ਹੋਸਟ ਕੀਤੇ ਏਜੰਟਾਂ ਦੀ — ਵੇਖੋ [`tests/README.md`](../../../tests/README.md)). ਇਹ ਸਕਿੱਲ
ਨੋਟਬੁੱਕਾਂ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਂਦਾ ਹੈ।

## ਪੂਰਵ-ਲੋੜਾਂ (ਪਹਿਲਾਂ ਜਾਂਚੋ)
Python ਸ਼ੁਰੂ ਕਰਨ ਜਾਂ dependencies ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਰਨਰ ਅਤੇ
ਹਰ ਉਸ ਨੋਟਬੁੱਕ ਦੀ ਸਮੱਗਰੀ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਜਿਸਨੂੰ ਤੁਸੀਂ ਚਲਾਉਣ ਦੀ ਯੋਜਨਾ ਬਣਾ ਰਹੇ ਹੋ। ਵਰਤੋ `-List` ਚੋਣ ਦੀ ਪੂਰਵ-ਝਲਕ ਵੇਖਣ ਲਈ
Python ਸ਼ੁਰੂ ਕੀਤੇ ਬਿਨਾਂ। ਅਣਜਾਂਚੀਆਂ PR ਸ਼ਾਖਾਵਾਂ ਜਾਂ ਛੇੜਛਾੜ ਕੀਤੀਆਂ ਕਲੋਨਾਂ ਨੂੰ
ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਵਾਲੇ ਵਾਤਾਵਰਣ ਵਿੱਚ ਨਾ ਚਲਾਓ।

1. **Python 3.12+** ਕੋਰਸ ਦੀਆਂ deps ਨਾਲ: `python -m pip install -r requirements.txt`
   ਨਾਲ ਹੀ executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` ਰਿਪੋ ਦੇ root ਵਿੱਚ** (ਇਸ ਤੋਂ ਕਾਪੀ ਕਰੋ [`.env.example`](../../../../../.env.example)) ਘੱਟੋ-ਘੱਟ ਇਹਨਾਂ ਨਾਲ:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry ਪ੍ਰੋਜੈਕਟ endpoint
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — ਕੋਈ ਗੈਰ-ਪੁਰਾਣਾ deployment (ਜਿਵੇਂ `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) ਅਤੇ `AZURE_OPENAI_DEPLOYMENT`
     ਉਹਨਾਂ ਪਾਠਾਂ ਲਈ ਜੋ Azure OpenAI ਨੂੰ ਸਿੱਧਾ ਕਾਲ ਕਰਦੇ ਹਨ (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** ਪੂਰੇ ਹੋਏ — ਨਮੂਨੇ ਇਸ ਰਾਹੀਂ ਪ੍ਰਮਾਣਿਤ ਹੁੰਦੇ ਹਨ `AzureCliCredential` (Entra ID, ਬਿਨਾਂ ਕੁੰਜੀ ਦੇ).
4. ਜਾਂਚੋ ਕਿ ਮਾਡਲ deployment ਮੌਜੂਦ ਹੈ:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## ਜਾਂਚ ਚਲਾਉਣਾ
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
ਬਿਨਾਂ `-TrustSelectedNotebooks` ਅਤੇ ਚੋਣ ਦੇ, ਚਲਾਉਣਾ ਅਸਫਲ ਹੋ ਜਾਂਦਾ ਹੈ
(`-Filter`, `-Only`, ਜਾਂ `-All`). `-All` ਚੋਣ ਫਿਲਟਰਾਂ ਨਾਲ ਜੋੜਿਆ ਨਹੀਂ ਜਾ ਸਕਦਾ।
ਫਿਲਟਰ ਸਹੂਲਤ ਲਈ ਚੋਣਕਾਰ ਹਨ, ਸੁਰੱਖਿਆ ਦੀਆਂ ਹੱਦਾਂ ਨਹੀਂ; ਵਿਆਪਕ ਵਾਈਲਡਕਾਰਡ
ਨਵੇਂ ਜੋੜੇ ਨੋਟਬੁੱਕ ਵੀ ਸ਼ਾਮਲ ਕਰ ਸਕਦੇ ਹਨ। ਚੁਣੀ ਗਈ ਸਮੱਗਰੀ ਦੀ ਸਮੀਖਿਆ ਕਰੋ, ਸਿਰਫ਼ ਫ਼ਾਈਲ-ਨਾਂਵਾਂ ਦੀ ਨਹੀਂ।

ਭਰੋਸੇ ਦੀ ਪੁਸ਼ਟੀ **ਸੈਂਡਬਾਕਸ ਨਹੀਂ ਹੈ,**, ਦਸਤਖ਼ਤ ਦੀ ਜਾਂਚ ਨਹੀਂ ਹੈ, ਨਾ ਹੀ ਇਹ ਗਾਰੰਟੀ ਹੈ ਕਿ
ਕੋਈ ਨੋਟਬੁੱਕ ਸੁਰੱਖਿਅਤ ਹੈ। ਨੋਟਬੁੱਕ ਦਾ ਕੋਡ ਤੁਹਾਡੇ ਯੂਜ਼ਰ ਅਧਿਕਾਰਾਂ ਨਾਲ ਚੱਲਦਾ ਹੈ ਅਤੇ ਪਹੁੰਚ ਕਰ ਸਕਦਾ ਹੈ
ਪੜ੍ਹੀਆਂ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਫ਼ਾਈਲਾਂ ਤੱਕ (ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ `.env`), ਵਿਰਾਸਤ ਵਿੱਚ ਮਿਲੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ, ਨੈੱਟਵਰਕ
ਸਰੋਤ ਅਤੇ ਉਪਲਬਧ Azure ਪ੍ਰਮਾਣ-ਪੱਤਰ। ਟ੍ਰੈਕ ਕੀਤੀ ਨੋਟਬੁੱਕ ਜਾਂ ਸਾਫ਼ Git ਟ੍ਰੀ
ਭਰੋਸਾ ਸਥਾਪਤ ਨਹੀਂ ਕਰਦੇ। ਖ਼ਰਾਬੀ ਨਾਲ ਸੋਧਿਆ ਰਨਰ ਆਪਣੀ ਹੀ ਰੋਕ ਹਟਾ ਸਕਦਾ ਹੈ।
ਭਰੋਸੇਯੋਗ ਰਨਰ ਵਰਤੋ ਅਤੇ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਲਾਗੂ ਕੀਤੀ ਆਈਸੋਲੇਸ਼ਨ ਵਰਤੋ, ਜਿਸ ਵਿੱਚ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਜਾਂ
ਸੰਵੇਦਨਸ਼ੀਲ ਮਾਊਂਟ ਨਾ ਹੋਣ, ਜੇ ਤੁਹਾਨੂੰ ਸੱਚਮੁੱਚ ਅਣਭਰੋਸੇਯੋਗ ਕੋਡ ਦੀ ਜਾਂਚ ਜਾਂ ਉਸਨੂੰ ਚਲਾਉਣ ਦੀ ਲੋੜ ਹੋਵੇ।

ਸਕ੍ਰਿਪਟ ਚਲਾਈਆਂ ਕਾਪੀਆਂ, ਹਰ ਨੋਟਬੁੱਕ ਲਈ ਲੌਗ ਅਤੇ `results.json` ਇੱਥੇ
`$env:TEMP\aiab-nbval` ਲਿਖਦੀ ਹੈ ਅਤੇ ਅਸਫਲਤਾਵਾਂ ਦੀ ਗਿਣਤੀ ਨਾਲ ਬਾਹਰ ਨਿਕਲਦੀ ਹੈ।

ਅਸਥਾਈ ਅਸਫਲਤਾਵਾਂ (ਸਾਂਝੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀਆਂ HTTP 429 ਦਰ-ਸੀਮਾਵਾਂ, ਕਦੇ-ਕਦਾਈਂ
`AzureCliCredential` ਟੋਕਨ ਦੀ ਰੁਕਾਵਟ ਜਾਂ ਸਮਾਂ-ਸੀਮਾ ਪਾਰ ਹੋਣਾ) ਆਪਣੇ ਆਪ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ
(`-Retries`, ਮੂਲ ਰੂਪ ਵਿੱਚ 2 ਵਾਰ, `-RetryDelaySeconds` ਬੈਕਆਫ਼ ਨਾਲ, ਮੂਲ ਰੂਪ ਵਿੱਚ 20). ਜੇ ਕੋਈ
ਮਾਡਲ deployment ਅਕਸਰ 429 ਗਲਤੀ ਦੇ ਰਿਹਾ ਹੈ, ਤਾਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦਾ GlobalStandard
TPM ਕੋਟਾ ਜਾਂਚੋ (`az cognitiveservices usage list -l <region>`) — ਇੱਕ deployment ਦੀ
ਸਮਰੱਥਾ ਵਧਾਉਣ ਨਾਲ ਕੋਈ ਲਾਭ ਨਹੀਂ ਹੁੰਦਾ, ਜਦੋਂ *ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦਾ* ਕੋਟਾ ਖ਼ਤਮ ਹੋ ਚੁੱਕਾ ਹੋਵੇ।

## ਨਤੀਜਿਆਂ ਦੀ ਵਿਆਖਿਆ
- `PASS` — ਨੋਟਬੁੱਕ ਅੰਤ ਤੱਕ ਬਿਨਾਂ ਕਿਸੇ cell ਗਲਤੀ ਦੇ ਚੱਲੀ।
- `FAIL` — ਪਹਿਲੀ `*Error` / `*Exception` ਲਾਈਨ ਦਿਖਾਈ ਜਾਂਦੀ ਹੈ; ਪੂਰਾ traceback ਵੇਖਣ ਲਈ output dir ਵਿੱਚ ਮੇਲ ਖਾਂਦੀ ਫ਼ਾਈਲ
  `log_*.txt` ਖੋਲ੍ਹੋ।
- ਇੱਕ ਨੋਟਬੁੱਕ ਦੀ ਅਸਫਲਤਾ ਦੀ ਹੱਦ `-Timeout` (ਹਰ cell ਲਈ)ਤੈਅ ਹੈ, ਇਸ ਲਈ ਜੇ ਕੋਈ ਅਟਕਿਆ ਹੋਇਆ
  human-in-the-loop cell ਹੋਵੇ ਤਾਂ ਉਹ `StdinNotImplementedError` ਵਜੋਂ ਸਾਹਮਣੇ ਆਉਂਦਾ ਹੈ, ਅਟਕਦਾ ਨਹੀਂ।

## ਵਾਧੂ ਸਰੋਤਾਂ ਦੀ ਲੋੜ ਵਾਲੇ ਪਾਠ (ਉਹਨਾਂ ਤੋਂ ਬਿਨਾਂ ਅਸਫਲ ਹੋਣ ਦੀ ਉਮੀਦ ਹੈ)
| ਪਾਠ | ਵਾਧੂ ਲੋੜ |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, ਕੁੰਜੀ) — ਮੈਮੋਰੀ ਵਿੱਚ fallback path ਉਪਲਬਧ ਹੈ |
| 11 MCP / GitHub | GitHub MCP server + PAT |
| 13 memory (cognee) | `cognee` ਮਾਡਲ ਪ੍ਰਦਾਤਾ ਨਾਲ ਕੌਂਫ਼ਿਗਰ ਕੀਤਾ ਹੋਇਆ |
| 15 browser-use | Playwright ਬ੍ਰਾਊਜ਼ਰ ਇੰਸਟਾਲ ਹੋਣੇ ਚਾਹੀਦੇ ਹਨ (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local runtime + ਡਾਊਨਲੋਡ ਕੀਤਾ Qwen ਮਾਡਲ (ਡਿਵਾਈਸ ਉੱਤੇ, ਕਲਾਉਡ ਤੋਂ ਬਿਨਾਂ) |
| `*-dotnet-*` ਨੋਟਬੁੱਕਾਂ | .NET Interactive kernel (ਮੂਲ ਰੂਪ ਵਿੱਚ ਸ਼ਾਮਲ ਨਹੀਂ; ਵਰਤੋ `-IncludeDotnet`) |

## ਵਾਪਸ ਰਿਪੋਰਟ ਕਰਨਾ
ਪਾਠ ਅਨੁਸਾਰ ਸਮੂਹਬੱਧ PASS/FAIL ਟੇਬਲ ਵਜੋਂ ਸੰਖੇਪ ਦਿਓ। ਅਸਲ ਰਿਗ੍ਰੈਸ਼ਨਾਂ ਨੂੰ ਵੱਖ ਰੱਖੋ
(ਕੋਡ/ਠੀਕ ਕਰਨ ਲਈ config ਦੀਆਂ ਗੜਬੜਾਂ) ਵਾਤਾਵਰਣ ਦੀਆਂ ਕਮੀਆਂ ਤੋਂ (ਗੁੰਮ Search/Foundry Local/PAT),
ਅਤੇ ਹਰ ਅਸਲ ਅਸਫਲਤਾ ਲਈ ਅਸਫਲ ਹੋਣ ਵਾਲੀ `log_*.txt` ਚੀਜ਼ ਦਾ ਹਵਾਲਾ ਦਿਓ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->