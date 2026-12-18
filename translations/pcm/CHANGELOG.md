# Changelog

Dem dey document all important changes wey happen to di **AI Agents for Beginners** course for dis file.

## [Released] — 2026-12-07

### Wetin dem add

- **Guidance for how personal account fit sign in to Azure** inside [Course Setup](./00-course-setup/README.md), wey include how to choose tenant, optional tenant pinning, access to Foundry project, setup verification, and how to solve authentication wahala.
- **Runnable examples for Foundry prompt-agent and Copilot harness** inside Lesson 02, together with guidance wey compare prompt, hosted, and other Microsoft agent types.
- **Optional remote A2A dependencies** inside [Lesson 11](./11-agentic-protocols/README.md), separate from di default course installation because di workflow notebook show collaboration wey happen inside one process.
- **Corrected di concurrent travel example for Lesson 08** so planner fit work on im own, each streamed answer get label with im executor ID, and di guide match di notebook fan-out graph and explain when to use sequential dependency.

### Wetin change

- **Refreshed course overview and learning guidance** inside di main README and [Study Guide](./STUDY_GUIDE.md), to make di Foundry, direct Azure OpenAI, and local-provider paths clearer, and link to lesson prerequisites.
- **Standardized authentication for Foundry-backed Python Agent Framework notebooks** to use Azure CLI credentials with optional tenant targeting and useful preflight checks. No live Azure settings or credentials dey inside.
- **Updated di default SDK dependency pins** and documented di optional A2A adapter and SDK separately inside `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrated di Lesson 11 MCP server go MCP SDK 2.x `MCPServer` API**, refreshed im direct client for `streamable_http_client`, and kept di Chainlit demo MCP 1.x dependency set separate. Di protocol sample show progress and elicitation without deprecated server-initiated sampling or logging notifications.
- **Corrected guidance about authorization for smoke tests** to use Foundry Agent Consumer for di workload identity instead of di developer Foundry User role.

### Validation and limitations

- Current root and isolated Chainlit dependency sets don resolve successfully with `pip install --dry-run`; published package indexes confirm say di pinned Agent Framework, Azure, and MCP versions dey current.
- Six MCP event-store tests pass. Loopback integration run for MCP SDK 2.3.0 list di tools, accept elicitation, run all three server tools, and receive progress callbacks; di concurrent travel graph pass too for Agent Framework Core 1.26.0 wey use local test agents.
- Earlier live validation cover ten core Python Agent Framework notebooks and di Lesson 02 prompt-agent and harness examples, and five focused authentication tests pass. E happen before di current dependency refresh, and e no prove say every notebook pass with di current pins.
- Di optional A2A package pair pass dependency checks and local client construction. Dem no test remote A2A interoperability.
- Dem no test personal-account sign-in, hosted Foundry execution, Azure-backed notebook runs, di Lesson 08 Bing connection workflow, or hosted-agent deployment live; dem run Lesson 08 workflow with local test agents.
- Dem no add live project settings or credentials, and dem no change translation files.

## [Released] — 2026-12-02

### Wetin dem add

- **Overview of Microsoft agent types** inside [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): comparison tables for Microsoft 365 Copilot declarative/custom engine agents and Microsoft Foundry prompt, voice-based prompt, and hosted agents; Microsoft Copilot harness (preview) runtime guidance; one choice guide and three knowledge-check questions.
- **Cross-links** from [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), and [Lesson 16](./16-deploying-scalable-agents/README.md), plus links to context engineering and memory for Lessons 12 and 13.

### Wetin change

- **Guidance about Lesson 02 services** now use Microsoft Foundry Agent Service (wey dem bin call Azure AI Agent Service before), remove di general statement say na public preview, distinguish di course V2 stack from legacy thread/run SDK examples, and link to current documentation.
- **Guidance for Lesson 16 hosting** now explain di difference between owning orchestration inside hosted agent and Foundry-managed orchestration inside prompt agent. Dem no recommend Microsoft Copilot harness preview for production workloads.
- **Corrections from current sources** include Work IQ Dev Tools as di recommended pro-code path for supported Microsoft 365 declarative-agent scenarios and Copilot Studio option to create harness-powered agent from standard-harness agent.

### Notes and known limitations

- Foundry declarative workflows (preview) stop work on **1 December 2026**; di overview direct people to Microsoft Agent Framework code-based orchestration and migration guidance.
- Sources we check on **2 December 2026**. Code samples, notebooks, dependencies, and CI no change. We leave translations and translated images for Co-op Translator after merge.

## [Released] — 2026-07-14

Dis release move di course away from two models wey dem just mark for deprecation, migrate di remaining Lesson notebooks go stable Microsoft Agent Framework API, and validate di Python notebooks against live Microsoft Foundry deployment.

### Wetin change

- **Move away from deprecated models (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Both `gpt-4.1` and `gpt-4.1-mini` don become deprecated now (published retirement date na **14 October 2026**). We replace every reference to them for di course (docs, `.env.example`, Python/.NET notebooks and samples) with di model wey no dey deprecated `gpt-5-mini`. Di model-routing example for Lesson 16 keep small/and large contrast wey use `gpt-5-nano` (small) and `gpt-5-mini` (large). We leave third-party files wey dem vendor ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), old GitHub Models text, and di `azure-openai-to-responses` skill capability notes as dem be.
- **Migrate Lesson 14 handoff notebook go stable API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) now dey use `agent_framework.orchestrations.HandoffBuilder` with `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-based streaming, and `FoundryChatClient` (replace di pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbols wey dem remove).
- **Migrate Lesson 14 human-in-the-loop notebook go stable API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) now dey pause through `ctx.request_info(...)` + `@response_handler` (to replace di removed `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), build with `WorkflowBuilder(start_executor=..., output_executors=[...])`, send structured output through `default_options={"response_format": ...}`, and use scripted answer so di notebook fit run without person watching (and no blocking `input()`).
- **Environment configuration** ([.env.example](../../.env.example)): change di model deployment names to `gpt-5-mini`; add `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (for Lesson 16 routing) and di one wey dey miss before for `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use).
- **Dependencies** ([requirements.txt](../../requirements.txt)): pin `agent-framework`, `agent-framework-foundry`, and `agent-framework-openai` to `~=1.10.0` make one consistent set wey dem don validate (1.11.0 get experimental breaking changes for di surfaces wey these lessons use).

### Notes and known limitations

- **Validated against live Microsoft Foundry.** Dem run di Python notebooks headlessly with `nbconvert` against Microsoft Foundry project wey use `gpt-5-mini` (and `gpt-5-nano` for Lesson 16 routing). Deploy equivalent models wey no dey deprecated for your own project; di notebooks read di deployment name from `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Some lessons still need extra resources.** Lesson 05 need Azure AI Search; di Lesson 08 Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) need Bing connection and Microsoft Foundry Agent Service hosted tools; Lesson 13 (Cognee) and Lesson 17 (Foundry Local) need their own runtimes.

## [Released] — 2026-07-13

Dis release add two new lessons wey complete di deployment journey — scale agents up to Microsoft Foundry and down to one workstation — plus smoke-test pipeline, refreshed course navigation, new learner skills, and updated branding.

### Wetin dem add

- **Lesson 16 — Deploying Scalable Agents with Microsoft Foundry.** New lesson [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) and notebook wey fit run [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) wey build production customer-support agent (tools, RAG, memory, model routing, response caching, human approval, evaluation gate, and OpenTelemetry tracing), with development/deployment/runtime Mermaid diagrams, knowledge check, assignment, and challenge.
- **Lesson 17 — Creating Local AI Agents with Foundry Local and Qwen.** New lesson [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) and notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) wey build engineering assistant wey run fully on-device (Qwen function calling through Foundry Local, sandboxed file tools, local RAG with Chroma, optional local MCP), with local-only / local-RAG / tool-calling diagrams, knowledge check, assignment, and challenge.
- **Smoke-test pipeline.** New [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) plus catalogs for each lesson under [tests/](./tests/README.md) for deployable agents inside Lessons 01, 04, 05, and 16, with index README wey show which lesson and hosted-agent name each catalog belong to. Lesson 16 get section wey dem call "Validating a Deployed Agent with Smoke Tests"; Lessons 01/04/05 get optional smoke-test link.
- **Learner skills.** New Agent Skills under `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (to package guidance for Lessons 16 and 17), and [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (how to validate notebook samples against live Microsoft Foundry / Azure OpenAI setup).
- **Notebook validation runner.** New [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) wey run every Python notebook headlessly with `nbconvert` and print PASS/FAIL matrix (plus `results.json`). E dey detect repo root and Python by itself, exclude notebooks wey no belong to di course (`.venv`, `site-packages`, `translations`, skill template assets) and `.NET` notebooks by default, and support `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, and `-Python`.
- **Course navigation.** Add Previous/and Next lesson links for Lessons 11–15 (wey dey miss before) so di whole course connect from 00 → 18 both ways.
- **New thumbnails.** Thumbnails for Lessons 16 and 17, plus refreshed repository social image [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (wey now promote di two new lessons and di `aka.ms/ai-agents-beginners` URL).
- **Dependencies** ([requirements.txt](../../requirements.txt)): add `foundry-local-sdk` and `chromadb` for Lesson 17.

### Wetin change

- **Main [README.md](./README.md)** lesson table: Lessons 16 and 17 now link to their content (wey dem bin label "Coming Soon" before); repository image don change to `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: add Lessons 16 and 17 to di lesson-by-lesson guide and learning paths, plus section wey dem call "Validating Deployed Agents with Smoke Tests".
- **[AGENTS.md](./AGENTS.md)**: update di number of lessons/description (00–18), add smoke-testing validation section, and add examples for Lesson 16/17 sample naming.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: ""Previous Lesson" now point to Lesson 17 (na Lesson 15 before), to complete di chain.
- **Dem don standardize model references to use models wey dem never deprecate.** Dem don replace all `gpt-4o` / `gpt-4o-mini` references for di whole course (docs, `.env.example`, Python/.NET notebooks and samples) wit `gpt-4.1-mini` — `gpt-4o` (all versions) go retire for 2026. Di model-routing example for Lesson 16 still show small/and large contrast wey use `gpt-4.1-mini` (small) and `gpt-4.1` (large). Python notebooks don dey choose model from environment variables (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) instead of hard-coding model name.

### Notes and limitations wey dem know about

- **Test authorization quickly.** Set up di Azure OIDC secrets (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) and give di workload identity **Foundry Agent Consumer** role for each target agent, or for project scope wen you dey test plenty agents. Di workflow identity no need developer **Foundry User** role. Check [tests/README.md](./tests/README.md).
- **Lesson 17 na only for local use.** E no get Foundry Responses endpoint, so di smoke-test action no apply; validate am by running di notebook for your workstation.

## [Released] — 2026-07-06

Dis release don move di course go **Azure OpenAI Responses API**, don make product names consistent with **Microsoft Foundry** and di **Microsoft Agent Framework (MAF)**, don retire GitHub Models, update SDK versions, and add new content about local models and hosting other frameworks on Foundry.

### Wetin dem add

- **Migration skill** — Dem install di [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (from [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) inside `.agents/skills/`, together with its references and scanner script.
- **Foundry Local (run models for your device)** — New "Alternative Provider: Foundry Local" section for [00-course-setup/README.md](./00-course-setup/README.md) wey cover installation (`winget` / `brew`), `foundry model run`, di `foundry-local-sdk`, and how to connect `FoundryLocalManager` am to Microsoft Agent Framework through `OpenAIChatClient`.
- **Hosting LangChain / and LangGraph agents on Microsoft Foundry** — New section for [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) plus one sample wey you fit run [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) wey dey use `langchain-azure-ai[hosting]` and `ResponsesHostServer` (di `/responses` protocol), based on [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — New "Real-World Example: Microsoft Project Opal" section for [15-browser-use/README.md](./15-browser-use/README.md) wey show Opal as an enterprise computer-use agent and link am to course concepts (human-in-the-loop, trust/security, planning, Skills).
- **Second Python sample for Lesson 02** — Dem add [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (check "Changed" — dem migrate am from di old Semantic Kernel notebook) and link am inside di lesson README.
- **Models and Providers** section don enter [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Wetin dem change

- **Chat Completions → Responses API (Python).** Dem don migrate samples wey call di model directly from Chat Completions go Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), dem use di `OpenAI` client with di stable Azure OpenAI `/openai/v1/` endpoint (no `api_version`). Samples wey dem affect include:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — di full function-calling walkthrough (tool schema don flatten to Responses format, and tool results now return as `function_call_output`, `max_output_tokens`, and so on.).
- **GitHub Models → Azure OpenAI.** GitHub Models don become deprecated (e go retire **July 2026**) and e no support Responses API. Dem don convert all GitHub Models code paths to Azure OpenAI / and Microsoft Foundry for Python and .NET samples:
  - Python: workflow notebooks for Lesson 08 (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + companion `.md` docs, and di dotNET workflow notebooks for Lesson 08/`.md` (`01`–`03`) now dey use `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` wit `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Di old `02-semantic-kernel.ipynb` don change make e use Microsoft Agent Framework with Azure OpenAI (Responses API) and dem don rename am to `02-python-agent-framework-azure-openai.ipynb`.
- **Dem don standardize on `FoundryChatClient` + `as_agent`.** README and notebook code wey refer to `AzureAIProjectAgentProvider` don become consistent with di standard pattern wey Lesson 01 and di framework own samples dey use: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` wit `provider.as_agent(...)`. Dem don update am across Lesson 02–14 READMEs and notebooks (for example, Lesson 13 memory, all Lesson 14 notebooks, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Product names.** Dem don rename these across all English content:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Dem no change: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", and environment-variable names.)
- **Dependencies** ([requirements.txt](../../requirements.txt)):
  - Dem don pin `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Dem don pin `openai>=1.108.1` (di minimum version wey Responses API need).
  - Dem don remove `azure-ai-inference` (na only di migrated GitHub Models samples dey use am).
- **Environment setup** ([.env.example](../../.env.example)): dem remove di GitHub Models variables (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); dem add `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, and optional `AZURE_OPENAI_API_KEY`; dem update di names to Microsoft Foundry.
- **Docs** — Dem update [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), and [STUDY_GUIDE.md](./STUDY_GUIDE.md) for di things wey dem list above (setup environment variables, verification snippet, provider guidance, and naming).

### Wetin dem remove

- GitHub Models onboarding steps and environment variables don comot from di setup docs (wey Azure OpenAI don replace / Microsoft Foundry).

### Security / Privacy (cleanup of public sharing)

- Dem clear Jupyter notebook execution outputs wey expose real **Azure subscription ID**, resource-group / resource names and Bing connection ID, plus developer **local file paths and usernames**, inside:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Dem confirm say no API keys, tokens, subscription IDs, or personal paths remain for di tracked English content (di `GITHUB_TOKEN` references wey remain na di GitHub Actions token for workflows and di GitHub MCP server PAT for Lesson 11 setup — both dey legitimate and no concern GitHub Models).

### Notes and limitations wey dem know about

- **Dem no run am/or compile am.** Na educational samples wey dem update for API/and correct naming; dem no run am against live Azure resources, and dem no compile di .NET samples for dis environment. Check dem with your own Microsoft Foundry / Azure OpenAI deployment.
- **Model deployment must support Responses API.** Use deployment like `gpt-4.1-mini`, `gpt-4.1`, or one `gpt-5.x` model. Older models support di main Responses features, but no be every feature.
- **Agent-framework version.** Di samples target di latest MAF (`>=1.10.0`). Di standard call to create agent na `client.as_agent(...)`; dem check say APIs match di framework published docs and an installed build. If you pin another version, confirm say di methods dey available (`as_agent` compared with `create_agent`).
- **Workflow notebook 04 for Lesson 08** intentionally still dey use `AzureAIAgentClient` (from `agent-framework-azure-ai`) because e dey use hosted tools from Microsoft Foundry Agent Service (Bing grounding and code interpreter); e already dey use Responses.
- **..NET default deployment.** Two .NET workflow samples for Lesson 08 wey previously hard-coded one specific model now default to `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). If one sample depend on multimodal/vision input, set `AZURE_OPENAI_DEPLOYMENT` to one suitable model.
- **Foundry Local** get OpenAI-compatible **Chat Completions** endpoint and na for local development; use Azure OpenAI / and Microsoft Foundry to get all Responses API features.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->