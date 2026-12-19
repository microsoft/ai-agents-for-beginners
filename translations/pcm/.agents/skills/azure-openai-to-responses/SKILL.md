---
name: azure-openai-to-responses
license: MIT
description: 'Migrate Python apps from Azure OpenAI Chat Completions go Responses
  API. E cover AzureOpenAI/AsyncAzureOpenAI client migration go di v1 endpoint, streaming,
  tools, structured output, multi-turn, EntraID auth, and model compatibility checks.
  E focus na Python, na Azure OpenAI specifically. USE FOR: migrate go responses API,
  switch comot chat completions, openai responses, upgrade openai SDK, responses API
  migration, move from completions go responses, gpt-5 migration, azure openai python
  migration, chat completions go responses, AzureOpenAI go OpenAI client, python azure
  openai upgrade. DO NOT USE FOR: build new apps from scratch (start directly wit
  responses), Node/TypeScript/C#/Java/Go migrations (dis skill na Python only), Azure
  infrastructure setup (use azure-prepare), deploy models (use microsoft-foundry).'
---
# Migrate Python Apps from Azure OpenAI Chat Completions to Responses API

> **GUIDANCE WEY YOU MUST FOLLOW — FOLLOW AM WELL**
>
> Dis skill dey migrate Python codebase wey dey use Azure OpenAI Chat Completions
> go unified Responses API. Follow these instructions well-well.
> No dey guess parameter mapping or make up API shape.

---

## When to use am

Use dis skill when user wan:
- Migrate Python app from Azure OpenAI Chat Completions to Responses API
- Upgrade Python OpenAI SDK usage make e use the latest API shape for Azure OpenAI
- Prepare Python code for GPT-5 or newer models wey need Responses for Azure
- Switch from `AzureOpenAI`/`AsyncAzureOpenAI` go standard `OpenAI`/`AsyncOpenAI` client with the v1 endpoint
- Fix deprecation warning wey concern `AzureOpenAI` constructors or `api_version`

---

## ⚠️ Model Compatibility — CHECK AM FIRST

> **Before you migrate, confirm say your Azure OpenAI deployment dey support Responses API.**

### 1. Smoke-test your deployment (fastest)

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

> **Note**: `max_output_tokens` get **minimum of 16** for Azure OpenAI. Values wey dey below 16 go return 400 error. Use 50+ for smoke tests.

If dis one return 404, the deployment model never support Responses — check the reference below or redeploy with supported model.

### 2. Check models wey dey available for your region (recommended)

Run the model compatibility tool wey dey built-in to see wetin dey available with Responses API support for your specific region:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Dis one go query Azure ARM live and show compatibility matrix — which models dey support Responses, structured output, tools, and so on. Use `--filter gpt-5.1,gpt-5.2` to narrow the results or `--json` for scripting.

### 3. Full reference for model support

- **Live query**: `python migrate.py models` (see above — e dey specific to region and always up to date)
- **Check availability**: [Model summary table and region availability](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Quickstart and guidance**: **https://aka.ms/openai/start**

### ⚠️ Limitations for older models

> **WARNING**: Older models (wey come before `gpt-4.1`) fit no fully support all Responses API features.
>
> Known limitations for older models:
> - **`reasoning` parameter**: No many non-reasoning models dey support am. Migrate `reasoning` only if e don dey the original code before.
> - **`seed` parameter**: Responses API no support am at all — remove am from all requests.
> - **Structured output with `text.format`**: Older models fit no reliably enforce `strict: true` JSON schemas.
> - **Tool orchestration**: GPT-5+ dey orchestrate tool calls as part of internal reasoning. Older models wey dey use Responses still dey work, but dem no get this deep integration.
> - **Temperature limits**: When you migrate to `gpt-5`, you must leave temperature out or set am to `1`. Older models no get this limit.

### O-series reasoning models (o1, o3-mini, o3, o4-mini)

O-series models get their own parameter limits. When you dey migrate apps wey dey target O-series models:

- **`temperature`**: E must be `1` (or leave am out). O-series models no accept any other values.
- **`max_completion_tokens` → `max_output_tokens`**: Apps wey dey use the Azure-specific `max_completion_tokens` must switch to `max_output_tokens`. Set high values (4096+) because reasoning tokens dey count against the limit.
- **`reasoning_effort`**: If the app dey use `reasoning_effort` (low/medium/high), leave am as e be — Responses API dey support this parameter for O-series models.
- **Streaming behavior**: O-series models fit hold output until reasoning don finish before dem emit text delta events. Streaming still dey work, but the first `response.output_text.delta` fit take longer to show up than e dey take with GPT models.
- **`top_p`**: O-series no support am — remove am if e dey there.
- **Tool usage**: O-series models dey support tools through Responses API just like GPT models, but the quality of tool call orchestration dey change depending on model.

**Action — give model advice early**: During the scan stage, check the model wey the app dey target (deployment names, env vars, config). If the model come before `gpt-4.1` (not gpt-4.1+), tell the user early:
- The migration go work for basic text, chat, streaming, and tools on the model wey dem dey use now.
- Newer models (`gpt-5.1`, `gpt-5.2`) get better tool orchestration, structured output enforcement, reasoning, and availability across regions.
- Dem fit consider upgrading their deployment when dem ready — e no dey block the migration.

No block or refuse to migrate because of model version. The advice na just information.

### GitHub Models NO dey support Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) no dey support Responses API.**

If the codebase get GitHub Models code path (look for `base_url` wey dey point to `models.github.ai` or `models.inference.ai.azure.com`), **remove am completely** during migration. Responses API need Azure OpenAI, OpenAI, or compatible local endpoint (for example, Ollama wey support Responses).

Action during scan:
- Flag any GitHub Models code paths make dem remove am.

---

## Framework Migration

Plenty apps dey use higher-level frameworks on top OpenAI. When you dey migrate these ones, the framework get its own API changes — no be only the OpenAI calls underneath.

### Microsoft Agent Framework (MAF)

**Check your MAF version first** — the migration depend on whether you dey use MAF 1.0.0+ or beta before 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **don already dey use Responses API** — no migration needed. If the codebase dey use the old `OpenAIChatCompletionClient` (wey dey use `chat.completions.create`), replace am with `OpenAIChatClient`.

| Before | After |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

To check your version: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF before 1.0.0 (beta/rc releases)

For MAF before 1.0.0, `OpenAIChatClient` dey use Chat Completions. Upgrade go `agent-framework-openai>=1.0.0` where `OpenAIChatClient` dey use Responses API by default.

No need for any other changes — the `Agent` and tool APIs still dey the same.

### LangChain (`langchain-openai`)

Add `use_responses_api=True` to `ChatOpenAI()`. Also update response access from `.content` to `.text`.

| Before | After |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

For complete before/and after code examples, see [cheat-sheet.md](./references/cheat-sheet.md).

---

## Guidance for Frontend Migration

> **Responses API na matter for server side.** Migrate your Python backend; the frontend HTTP contract suppose remain as e be unless your backend na just thin pass-through — for that case, consider using the Responses request shape to remove one translation layer. If the frontend dey call OpenAI directly with client-side key, first move those calls go backend.

### `@microsoft/ai-chat-protocol` deprecation

The `@microsoft/ai-chat-protocol` npm package don deprecated and you suppose replace am with [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). If you see am for frontend:

1. Replace the CDN script tag:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Remove the `AIChatProtocolClient` instantiation (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Replace `client.getStreamedCompletion(messages)` with direct `fetch()` call to the backend streaming endpoint.
4. Replace `for await (const response of result)` with `for await (const chunk of readNDJSONStream(response.body))`.
5. Update property access from `response.delta.content` / `response.error` to `chunk.delta.content` / `chunk.error`.

---

## Goals

- Find all Python call sites wey dey use Chat Completions or legacy Completions with Azure OpenAI.
- Suggest migration plan and order for the Python codebase.
- Make safe, small edits to switch go Responses API.
- Update callers make dem use the Responses output schema; no backcompat wrappers.
- Run tests/and lints; fix small breakages wey the migration cause.
- Prepare small changes wey easy to review and give final summary with diffs (no commit).

---

## Guardrails

- Only change files inside the git workspace. Never write outside am.
- No keep backward-compatibility shims; migrate code go the new API shape.
- No leave old/transition comments or backup files.
- Keep streaming behavior if dem dey use am before; otherwise use non-streaming.
- Ask for approval before you run commands or network calls if approval mode dey on.
- No run `git add`/`git commit`/`git push`; only make edits for the working tree.

---

## Step 0: Azure OpenAI Client Migration (Prerequisite)

If the codebase dey use `AzureOpenAI` or `AsyncAzureOpenAI` constructors, migrate go standard `OpenAI` / `AsyncOpenAI` constructors first. The Azure-specific constructors don deprecated for `openai>=1.108.1`.

### Why use the v1 API path?

The new `/openai/v1` endpoint dey use standard `OpenAI()` client instead of `AzureOpenAI()`, e no need `api_version` parameter, and e dey work the same way for OpenAI and Azure OpenAI. The same client code go still work for future — no version management needed.

### Main changes

| Before | After |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Remove am completely |

### Cleanup checklist

- Remove `api_version` argument from client construction.
- Remove `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` environment variables from `.env`, app settings, and Bicep/infra files.
- Rename `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` inside `.env`, app settings, Bicep/infra, and test fixtures (standard Azure Identity SDK convention).
- Make sure `openai>=1.108.1` inside `requirements.txt` or `pyproject.toml`.

### Environment variable migration

| Old env var | Action | Notes |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Remove** | No `api_version` needed with v1 endpoint |
| `AZURE_OPENAI_API_VERSION` | **Remove** | Same as above |
| `AZURE_OPENAI_CLIENT_ID` | **Rename** → `AZURE_CLIENT_ID` | Standard Azure Identity SDK convention for `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Keep** | Still needed for `base_url` construction |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Keep** | Used as `model` param for `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Keep** | Used as `api_key` for key-based auth |

For client setup code examples (sync, async, EntraID, API key, multi-tenant), see [cheat-sheet.md](./references/cheat-sheet.md).

---

## Step 1: Find Legacy Call Sites

Run the [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) script to find all call sites wey need migration:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Or run these searches by hand — every match na migration target:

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

### How to identify dem (find and rewrite)

- **Chat Completions client**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure client constructors**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Tools**: change function-calling tool definitions from nested format (`{"type": "function", "function": {"name": ...}}`) go flat Responses format (`{"type": "function", "name": ...}`); use `tool_choice`; return tool results as `{"type": "function_call_output", "call_id": ..., "output": ...}` items (no `{"role": "tool", ...}`).
- **Tool round-trips**: wen di model return function calls, add `response.output` items to di conversation (no be manual `{"role": "assistant", "tool_calls": [...]}` dict), den add `function_call_output` items for each result.
- **Few-shot tool examples**: if di conversation get hardcoded tool call examples, change dem to `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` items. IDs gats start wit `fc_`.
- **`pydantic_function_tool()`**: dis helper still dey generate di old nested format and e **no compatible** wit `responses.create()`. Replace am wit manual tool definitions or flattening wrapper.
- **Multi-turn**: keep conversation history for di app; pass previous turns through `input` items.
- **Formatting**: change Chat top-level `response_format` to `text.format` for Responses. Di standard shape na: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Content items**: change Chat `content[].type: "text"` to Responses `content[].type: "input_text"` for user/and system turns.
- **Image content items**: change Chat `content[].type: "image_url"` to Responses `content[].type: "input_image"`. Di `image_url` field dey change from nested object `{"url": "..."}` go flat string. Check di cheat sheet for before/and after examples.
- **Reasoning effort**: **migrate am only `reasoning` if e dey inside di original code already**.
- **Content filter error handling**: di error body structure don change. Chat Completions use `error.body["innererror"]["content_filter_result"]` (singular); Responses API use `error.body["content_filters"][0]["content_filter_results"]` (plural, inside array). Code wey access `innererror` go cause `KeyError`. Rewrite am to use di new path.
- **Raw HTTP calls**: if di app dey call Azure OpenAI REST API directly (through `requests`, `httpx`, and so on.) using `/openai/deployments/{name}/chat/completions?api-version=...`, rewrite am to use `/openai/v1/responses`. Di request body dey change: `messages` → `input`, add `max_output_tokens` and `store: false`, remove `api-version` query param. Di response body dey change: `choices[0].message.content` → `output[0].content[0].text` (note: `output_text` na SDK convenience property wey no dey inside raw REST JSON).

---

## Step 2: Apply Migration

### Migration notes (Chat Completions → Responses)

- **Why migrate**: Responses na di one API for text, tools, and streaming; Chat Completions na old one. Wit GPT-5, you gats use Responses to get di best performance.
- **HTTP**: Azure endpoint dey change from `/openai/deployments/{name}/chat/completions` to `/openai/v1/responses`.
- **Fields**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` still dey.
- **Formatting**: `response_format` → `text.format` wit correct object.
- **Content items**: Change Chat `content[].type: "text"` to Responses `content[].type: "input_text"` for system/and user turns.
- **Image content items**: Change Chat `content[].type: "image_url"` to Responses `content[].type: "input_image"`. Flatten di `image_url` field from `{"image_url": {"url": "..."}}` to `{"image_url": "..."}` (plain string — e fit be HTTPS URL or `data:image/...;base64,...` data URI).

### Parameter mapping reference

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (array of items) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (object) |
| `temperature` | `temperature` (no change) |
| `stop` | `stop` (no change) |
| `frequency_penalty` | `frequency_penalty` (no change) |
| `presence_penalty` | `presence_penalty` (no change) |
| `tools` / function-calling | `tools` (no change) |
| `seed` | **Remove** (no support) |
| `store` | `store` (set am to `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (flat string) |

For complete before/and after code examples, check [cheat-sheet.md](./references/cheat-sheet.md).

For test infrastructure migration (mocks, snapshots, assertions), check [test-migration.md](./references/test-migration.md).

For troubleshooting errors and gotchas, check [troubleshooting.md](./references/troubleshooting.md).

---

## Data Retention & State

- Set `store: false` for all Responses requests.
- No rely on previous message IDs or context wey server store; make client manage state and reduce metadata as much as possible.

---

## Acceptance Criteria

### Code-level gates (all of dem gats pass)

- [ ] Zero matches for `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` for migrated files.
- [ ] Zero matches for `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — all constructors dey use `OpenAI`/`AsyncOpenAI` wit di v1 endpoint.
- [ ] Zero matches for `rg "models\.github\.ai|models\.inference\.ai\.azure"` — remove all GitHub Models code paths.
- [ ] Zero matches for `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ code dey use `OpenAIChatClient` (wey dey use Responses API). For version wey dey before 1.0.0, upgrade to `agent-framework-openai>=1.0.0`.
- [ ] All `ChatOpenAI(...)` calls gats include `use_responses_api=True`.
- [ ] Zero matches for `rg "choices\[0\]"` — all response access dey use `resp.output_text` or di Responses output schema.
- [ ] No `response_format` for top level; all structured output dey use `text={"format": {...}}`.
- [ ] `openai>=1.108.1` and `azure-identity` inside `requirements.txt` or `pyproject.toml`; install dependencies again.
- [ ] `store=False` set for every `responses.create` call.
- [ ] No `api_version` for client construction; remove am from env files and infra. `AZURE_OPENAI_API_VERSION` remove am from env files and infra.

### Test infrastructure gates (all of dem gats pass)

- [ ] Zero matches for `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Zero matches for `rg "_azure_ad_token_provider" tests/` — update assertions to check `isinstance(client, AsyncOpenAI)` or `base_url`.
- [ ] Zero matches for `rg "prompt_filter_results|content_filter_results" tests/` — remove Azure-specific filter mocks.
- [ ] Mock fixtures dey use `kwargs.get("input")` no `kwargs.get("messages")`.
- [ ] Snapshot / golden files updated to Responses streaming shape (no `choices[0]`, `function_call`, `logprobs`, and so on.).
- [ ] `pytest` pass wit zero failures after all test updates.

### Behavioral gates (check am by hand or through test harness)

- [ ] **Basic completion**: non-streaming `responses.create` dey return non-empty `output_text`.
- [ ] **Stream parity**: if di original code use streaming, di migrated code dey stream and produce `response.output_text.delta` events wey get non-empty deltas.
- [ ] **Structured output**: if you dey use `text.format` wit `json_schema`, `json.loads(resp.output_text)` succeed and match di schema.
- [ ] **Tool-call loop**: if dem dey use tools, di model dey make tool calls, di app dey run dem, and di follow-up request dey return final `output_text` (no infinite loop).
- [ ] **Async parity**: if dem `AsyncAzureOpenAI` use am, `AsyncOpenAI` equivalent one dey work wit `await`.
- [ ] **Error rate**: no new 400/401/or 404 errors compared wit di baseline before migration.

### Deliverables

- Summary include files wey you edit, before/and after counts of old call sites, plus next steps.
- Changes na working-tree edits only (no commits).

---

## SDK Version Requirements

| Package | Minimum Version |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Latest (for EntraID auth) |

---

## References

- [Cheat Sheet — all code snippets](./references/cheat-sheet.md)
- [Test Migration — mocks, snapshots, assertions](./references/test-migration.md)
- [Troubleshooting — errors, risk table, gotchas](./references/troubleshooting.md)
- [detect_legacy.py — automated scanner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API docs](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API version lifecycle](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API reference](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->