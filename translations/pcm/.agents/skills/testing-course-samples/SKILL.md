---
name: testing-course-samples
description: Use am when dem ask to validate, test, smoke-test, or run the course
  notebook and code samples against live Microsoft Foundry / Azure OpenAI configuration.
  E cover environment setup (.env, az login, packages), the scripts/validate-notebooks.ps1
  runner, how to understand PASS/FAIL results, and which lessons need extra resources
  (Azure AI Search, GitHub MCP, Foundry Local, Playwright).
---
# Testim the Course Samples

Check say di lesson notebooks and code samples dey run against one live
Microsoft Foundry / Azure OpenAI setup. Di repo get one runner for
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) wey
dey run every Python notebook without interface and print one PASS/FAIL matrix.

## When to use am
- "Check all di notebooks / samples against my Azure subscription."
- "Smoke-test di course after you upgrade packages or change models."
- "Which lessons still dey pass / fail live?"

No **use** dis for di AI Smoke Test GitHub Action (wey dey validate *deployed*
hosted agents — see [`tests/README.md`](../../../tests/README.md)). Dis skill
dey run di notebooks for your computer.

## Prerequisites (check first)
Before you start Python or install dependencies, check di runner and di
contents of every notebook wey you plan to run. Use `-List` to preview wetin you select
without starting Python. No run PR branches wey person never review or clones wey dem don tamper with
for environment wey get credentials.

1. **Python 3.12+** wey get course deps: `python -m pip install -r requirements.txt`
   plus di executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` for repo root** (copy am from [`.env.example`](../../../../../.env.example)) wey get at least:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry project endpoint
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — one deployment wey dem never deprecate (for example, `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) and `AZURE_OPENAI_DEPLOYMENT`
     for lessons wey dey call Azure OpenAI directly (Lesson 06, 02-azure-openai, 14 handoff/human-loop).
3. **`az login`** wey don complete — samples dey authenticate with `AzureCliCredential` (Entra ID, without key).
4. Check say di model deployment dey exist:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Running di validation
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
Di execution go stop if e no get `-TrustSelectedNotebooks` and one selection
(`-Filter`, `-Only`, or `-All`). `-All` no fit combine with selection filters.
Filters na just selectors wey make things easy, dem no be security boundaries; broad wildcards fit
include new notebooks wey dem add. Check wetin dem select, no be just filenames.

Di trust acknowledgment **no be sandbox,**, signature check, or guarantee say
notebook safe. Notebook code dey run with your user permissions and fit access
files wey you fit read (including `.env`), environment variables wey e inherit, network
resources, and Azure credentials wey dey available. Notebook wey dey tracked or clean Git tree
no prove say e safe. Runner wey person don modify maliciously fit remove its own gate.
Use runner wey you trust and separate isolation wey dem enforce, without credentials or
sensitive mounts, if you need inspect or run code wey you no truly trust.

Di script dey write copies wey e don run, logs for each notebook, and `results.json` to
`$env:TEMP\aiab-nbval` then e dey exit with di number of failures.

Temporary failures (HTTP 429 rate limits for shared subscriptions, one occasional
`AzureCliCredential` token hiccup, or timeout) dem dey retry automatically
(`-Retries`, default na 2, with `-RetryDelaySeconds` backoff, default na 20). If one
model deployment dey get 429 errors often, check di subscription GlobalStandard
TPM quota (`az cognitiveservices usage list -l <region>`) — to increase capacity for one
deployment no go help if di *subscription* quota don finish.

## How to understand results
- `PASS` — di notebook run from start to finish without cell error.
- `FAIL` — di first `*Error` / `*Exception` line dey show; open di matching
  `log_*.txt` for di output dir to see di full traceback.
- One notebook failure no fit pass `-Timeout` (per cell), so if one cell hang
  human-in-the-loop cell go show as `StdinNotImplementedError` instead of making everything hang.

## Lessons wey need extra resources (dem expect say dem go fail if those resources no dey)
| Lesson | Extra requirement |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, key) — e get in-memory fallback path |
| 11 MCP / GitHub | GitHub MCP server + PAT |
| 13 memory (cognee) | `cognee` wey dem configure with one model provider |
| 15 browser-use | Playwright browsers wey dem install (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 local agent | Foundry Local runtime + one Qwen model wey dem don download (on-device, no cloud) |
| `*-dotnet-*` notebooks | .NET Interactive kernel (dem dey exclude am by default; use `-IncludeDotnet`) |

## Report back
Summarise am as one PASS/FAIL table wey dem group by lesson. Separate real regressions
(code/config bugs wey dem need fix) from environment gaps (Search missing/Foundry Local/PAT),
and cite di one wey fail `log_*.txt` for every real failure.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->