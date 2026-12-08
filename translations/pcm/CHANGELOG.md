# Wetin Don Change

Dem don document all di important changes for **AI Agents for Beginners** course inside dis file.

## [Don Release] — 2026-12-07

### Wetin Dem Add

- **Guide for personal-account Azure sign-in** for [Course Setup](./00-course-setup/README.md), wey include how to choose tenant, optional tenant pinning, access Foundry project, check say setup correct, and solve authentication wahala.
- **Runnable examples for Foundry prompt-agent and Copilot harness** for Lesson 02, together with guide wey compare prompt, hosted, and other Microsoft agent types.
- **Optional remote A2A dependencies** for [Lesson 11](./11-agentic-protocols/README.md), wey dem separate from di default course installation because di workflow notebook dey show how to collaborate inside di same process.
- **Dem correct di concurrent travel example for Lesson 08** so say di planner fit work by itself, each answer wey stream dey show im executor ID, and di guide match di notebook's fan-out graph and explain when to use sequential dependency.

### Wetin Change

- **Dem refresh di course overview and learning guide** for di main README and [Study Guide](./STUDY_GUIDE.md), clarify di Foundry, direct Azure OpenAI, and local-provider paths, and add links to lesson prerequisites.
- **Dem make authentication standard for Foundry-backed Python Agent Framework notebooks** with Azure CLI credentials, optional tenant targeting, and useful preflight checks. No live Azure settings or credentials dey inside.
- **Dem update di default SDK dependency pins** and explain di optional A2A adapter and SDK separately for `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Dem move di Lesson 11 MCP server go MCP SDK 2.x `MCPServer` API**, update im direct client for `streamable_http_client`, and separate di Chainlit demo MCP 1.x dependency set. Di protocol example dey show progress and elicitation without deprecated server-initiated sampling or logging notifications.
- **Dem correct smoke-test authorization guide** make e use Foundry Agent Consumer for di workload identity instead of di developer Foundry User role.

### Validation and limitations

- Current root and separate Chainlit dependency sets resolve well with `pip install --dry-run`; published package indexes confirm say di pinned Agent Framework, Azure, and MCP versions dey current.
- Six MCP event-store tests pass. One loopback integration run for MCP SDK 2.3.0 list di tools, accept elicitation, run all three server tools, and receive progress callbacks; di concurrent travel graph too pass for Agent Framework Core 1.26.0 using local test agents.
- Earlier live validation cover ten core Python Agent Framework notebooks and di Lesson 02 prompt-agent and harness examples, and five focused authentication tests pass. E happen before di current dependency refresh, so e no prove say every notebook pass with di current pins.
- Di optional A2A package pair pass dependency checks and local client construction. Dem no test remote A2A interoperability.
- Dem no live-test personal-account sign-in, hosted Foundry execution, Azure-backed notebook runs, di Lesson 08 Bing connection workflow, or hosted-agent deployment; dem test Lesson 08 workflow with local test agents.
- Dem no add any live project settings or credentials, and dem no change translation files.

## [Don Release] — 2026-12-02

### Wetin Dem Add

- **Overview of Microsoft agent types** for [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): comparison tables for Microsoft 365 Copilot declarative/custom engine agents and Microsoft Foundry prompt, voice-based prompt, and hosted agents; Microsoft Copilot harness (preview) runtime guide; guide to help choose, plus three knowledge-check questions.
- **Cross-links** from [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), and [Lesson 16](./16-deploying-scalable-agents/README.md), plus links to context engineering and memory for Lessons 12 and 13.

### Wetin Change

- **Lesson 02 service guide** now use Microsoft Foundry Agent Service (wey dem bin dey call Azure AI Agent Service before), remove di general statement say na public preview, show di difference between di course V2 stack and old thread/run SDK examples, and link to current documentation.
- **Lesson 16 hosting guide** now explain di difference between managing orchestration inside hosted agent and Foundry-managed orchestration inside prompt agent. Dem no recommend Microsoft Copilot harness preview for production workloads.
- **Corrections from current sources** include Work IQ Dev Tools as di recommended pro-code path for supported Microsoft 365 declarative-agent situations and Copilot Studio option to create harness-powered agent from standard-harness agent.

### Notes and known limitations

- Foundry declarative workflows (preview) stop on **1 December 2026**; di overview point to Microsoft Agent Framework code-based orchestration and migration guide.
- Dem check sources on **2 December 2026**. Dem no change code samples, notebooks, dependencies, or CI. Dem leave translations and translated images for Co-op Translator after merge.

## [Don Release] — 2026-07-14

Dis release move di course comot from two models wey dem just deprecate, move di remaining Lesson notebooks go stable Microsoft Agent Framework API, and check di Python notebooks against live Microsoft Foundry deployment.

### Wetin Change

- **Dem stop to use deprecated models (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Dem don deprecate both `gpt-4.1` and `gpt-4.1-mini` (dem publish retirement date as **14 October 2026**). Dem replace every course mention (docs, `.env.example`, Python/.NET notebooks and samples) with `gpt-5-mini` wey dem never deprecate. Lesson 16 model-routing example still show small/large difference with `gpt-5-nano` (small) and `gpt-5-mini` (large). Dem leave third-party files wey dem include ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), old GitHub Models text, and `azure-openai-to-responses` skill capability notes as dem be.
- **Dem move Lesson 14 handoff notebook go stable API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) now use `agent_framework.orchestrations.HandoffBuilder` with `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, streaming wey dey use `event.type`, and `FoundryChatClient` (to replace `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbols wey dem remove before version 1.0).
- **Dem move Lesson 14 human-in-the-loop notebook go stable API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) now pause with `ctx.request_info(...)` + `@response_handler` (to replace `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` wey dem remove), build with `WorkflowBuilder(start_executor=..., output_executors=[...])`, control structured output through `default_options={"response_format": ...}`, and use scripted answer so di notebook fit run by itself (no `input()` wey go block am).
- **Environment configuration** ([.env.example](../../.env.example)): dem change model deployment names to `gpt-5-mini`; add `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 routing) and di `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` wey bin dey miss before (Lesson 15 browser-use).
- **Dependencies** ([requirements.txt](../../requirements.txt)): dem pin `agent-framework`, `agent-framework-foundry`, and `agent-framework-openai` to `~=1.10.0` so dem go work well together and don validate dem (version 1.11.0 get experimental breaking changes for di interfaces wey these lessons use).

### Notes and known limitations

- **Dem validate am against live Microsoft Foundry.** Dem run di Python notebooks without user interaction with `nbconvert` against Microsoft Foundry project wey use `gpt-5-mini` (and `gpt-5-nano` for Lesson 16 routing). Deploy similar models wey dem never deprecate for your own project; di notebooks read deployment name from `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Some lessons still need extra resources.** Lesson 05 need Azure AI Search; di Lesson 08 Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) need Bing connection and Microsoft Foundry Agent Service hosted tools; Lesson 13 (Cognee) and Lesson 17 (Foundry Local) need their own runtimes.

## [Don Release] — 2026-07-13

Dis release add two new lessons wey complete di deployment journey — how to scale agents up to Microsoft Foundry and down to one workstation — plus smoke-test pipeline, refreshed course navigation, new learner skills, and updated branding.

### Wetin Dem Add

- **Lesson 16 — How to Deploy Scalable Agents with Microsoft Foundry.** New lesson [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) and runnable notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) wey build production customer-support agent (tools, RAG, memory, model routing, response caching, human approval, evaluation gate, and OpenTelemetry tracing), with Mermaid diagrams for development/deployment/runtime, knowledge check, assignment, and challenge.
- **Lesson 17 — How to Create Local AI Agents with Foundry Local and Qwen.** New lesson [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) and notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) wey build engineering assistant wey run completely on device (Qwen function calling through Foundry Local, sandboxed file tools, local RAG with Chroma, optional local MCP), with diagrams for local-only / local-RAG / tool-calling, knowledge check, assignment, and challenge.
- **Smoke-test pipeline.** New [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) and per-lesson catalogs under [tests/](./tests/README.md) for agents wey fit deploy in Lessons 01, 04, 05, and 16, with index README wey show which lesson and hosted-agent name each catalog belong to. Lesson 16 get "How to Validate Deployed Agent with Smoke Tests" section; Lessons 01/04/05 get optional smoke-test link.
- **Learner skills.** New Agent Skills under `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (wey package Lesson 16 and 17 guide), and [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (how to check notebook samples against live Microsoft Foundry / Azure OpenAI setup).
- **Notebook validation runner.** New [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) wey run every Python notebook without user interaction with `nbconvert` and show PASS/FAIL matrix (plus `results.json`). E dey detect repo root and Python by itself, exclude notebooks wey no belong to course (`.venv`, `site-packages`, `translations`, skill template assets) and `.NET` notebooks by default, and support `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, and `-Python`.
- **Course navigation.** Dem add Previous/Next lesson links to Lessons 11–15 (wey no dey before) so di whole course connect from 00 → 18 for both directions.
- **New thumbnails.** Lesson thumbnails for Lessons 16 and 17, plus refreshed repository social image [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (wey now advertise di two new lessons and di `aka.ms/ai-agents-beginners` URL).
- **Dependencies** ([requirements.txt](../../requirements.txt)): dem add `foundry-local-sdk` and `chromadb` for Lesson 17.

### Wetin Change

- **Lesson table for main [README.md](./README.md)**: Lessons 16 and 17 now link to their content (before, dem mark dem "Coming Soon"); repository image change go `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: dem add Lessons 16 and 17 to di lesson-by-lesson guide and learning paths, plus "How to Validate Deployed Agents with Smoke Tests" section.
- **[AGENTS.md](./AGENTS.md)**: dem update di lesson number/description (00–18), add smoke-testing validation section, and add examples of how to name Lesson 16/17 samples.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Previous Lesson" now point to Lesson 17 (e bin point to Lesson 15), to complete di chain.
- **Standardized model references on non-deprecated models.** We don replace all `gpt-4o` / `gpt-4o-mini` references for the whole course (docs, `.env.example`, Python/.NET notebooks and samples) with `gpt-4.1-mini` — `gpt-4o` (all versions) go retire for 2026. The model-routing example for Lesson 16 still get small/large contrast with `gpt-4.1-mini` (small) and `gpt-4.1` (large). Python notebooks don dey choose model from environment variables (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) instead of hard-coding model name.

### Notes and known limitations

- **Smoke-test authorization.** Set up the Azure OIDC secrets (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) and assign the workload identity **Foundry Agent Consumer** for each target agent, or for project scope when you dey test plenty agents. The workflow identity no need the developer **Foundry User** role. See [tests/README.md](./tests/README.md).
- **Lesson 17 na local-only.** E no get Foundry Responses endpoint, so the smoke-test action no apply; validate am by running the notebook for your workstation.

## [Released] — 2026-07-06

This release move the course go **Azure OpenAI Responses API**, standardize product names on **Microsoft Foundry** and the **Microsoft Agent Framework (MAF)**, retire GitHub Models, update SDK versions, and add new content about local models and hosting other frameworks on Foundry.

### Added

- **Migration skill** — Install the [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (from [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) under `.agents/skills/`, including the references and scanner script wey e get.
- **Foundry Local (run models on-device)** — New "Alternative Provider: Foundry Local" section for [00-course-setup/README.md](./00-course-setup/README.md) wey cover installation (`winget` / `brew`), `foundry model run`, the `foundry-local-sdk`, and how to connect `FoundryLocalManager` to the Microsoft Agent Framework through `OpenAIChatClient`.
- **Hosting LangChain / LangGraph agents on Microsoft Foundry** — New section for [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) plus runnable sample [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) wey dey use `langchain-azure-ai[hosting]` and `ResponsesHostServer` (the `/responses` protocol), based on [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — New "Real-World Example: Microsoft Project Opal" section for [15-browser-use/README.md](./15-browser-use/README.md) wey present Opal as enterprise computer-use agent and connect am to course concepts (human-in-the-loop, trust/security, planning, Skills).
- **Second Lesson 02 Python sample** — Add [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (see "Changed" — migrate am from the former Semantic Kernel notebook) and link am for the lesson README.
- **Models and Providers** section don add to [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Changed

- **Chat Completions → Responses API (Python).** We migrate samples wey call the model directly from Chat Completions go Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), using the `OpenAI` client against the stable Azure OpenAI `/openai/v1/` endpoint (no `api_version`). These samples dey affected:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — the full function-calling walkthrough (tool schema flattened to the Responses format, tool results returned as `function_call_output`, `max_output_tokens`, etc.).
- **GitHub Models → Azure OpenAI.** GitHub Models don depreciate am (e go retire **July 2026**) and e no support Responses API. We convert all GitHub Models code paths to Azure OpenAI / Microsoft Foundry for Python and .NET samples:
  - Python: Lesson 08 workflow notebooks (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + companion `.md` docs, and the Lesson 08 dotNET workflow notebooks/`.md` (`01`–`03`) now dey use `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` with `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** We rewrite the former `02-semantic-kernel.ipynb` to use the Microsoft Agent Framework with Azure OpenAI (Responses API) and rename am to `02-python-agent-framework-azure-openai.ipynb`.
- **Standardized on `FoundryChatClient` + `as_agent`.** We standardize README and notebook code wey refer to `AzureAIProjectAgentProvider` on the canonical pattern wey Lesson 01 and the framework own samples dey use: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` with `provider.as_agent(...)`. We update am for Lesson 02–14 READMEs and notebooks (for example, Lesson 13 memory, all Lesson 14 notebooks, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Product naming.** We rename am throughout the English content:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (No change: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", and environment-variable names.)
- **Dependencies** ([requirements.txt](../../requirements.txt)):
  - Pin `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Pin `openai>=1.108.1` (minimum version for the Responses API).
  - Remove `azure-ai-inference` (na only the GitHub Models samples we migrate dey use am).
- **Environment configuration** ([.env.example](../../.env.example)): remove GitHub Models variables (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); add `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, and optional `AZURE_OPENAI_API_KEY`; update naming to Microsoft Foundry.
- **Docs** — Update [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), and [STUDY_GUIDE.md](./STUDY_GUIDE.md) for the changes wey dey above (setup env vars, verification snippet, provider guidance, naming).

### Removed

- GitHub Models onboarding steps and environment variables from the setup docs (Azure OpenAI / Microsoft Foundry don replace dem).

### Security / Privacy (public-sharing cleanup)

- Clear Jupyter notebook execution outputs wey expose real **Azure subscription ID**, resource-group / resource names, and Bing connection ID, plus developer **local file paths and usernames**, for:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Confirm say no API keys, tokens, subscription IDs, or personal paths remain for the tracked English content (the `GITHUB_TOKEN` references wey remain na the GitHub Actions token for workflows and the GitHub MCP server PAT for Lesson 11 setup — both legit and no concern GitHub Models).

### Notes and known limitations

- **We never run/compile am.** These na educational samples wey we update for API/naming correctness; we never run dem against live Azure resources, and we never compile the .NET samples for this environment. Validate am with your own Microsoft Foundry / Azure OpenAI deployment.
- **Model deployment must support Responses API.** Use deployment like `gpt-4.1-mini`, `gpt-4.1`, or `gpt-5.x` model. Older models support the main Responses features but no be every feature dem support.
- **Agent-framework version.** The samples target the latest MAF (`>=1.10.0`). The canonical agent-creation call na `client.as_agent(...)`; we validate the APIs against the framework published docs and an installed build. If you pin another version, confirm say the method dey available (`as_agent` vs `create_agent`).
- **Lesson 08 workflow notebook 04** dey keep `AzureAIAgentClient` on purpose (from `agent-framework-azure-ai`) because e dey use Microsoft Foundry Agent Service hosted tools (Bing grounding, code interpreter); e don already dey use Responses.
- **.NET default deployment.** Two Lesson 08 dotNET workflow samples bin hard-code one particular model; now dem dey default to `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). If one sample dey use multimodal/vision input, set `AZURE_OPENAI_DEPLOYMENT` to model wey fit work.
- **Foundry Local** get OpenAI-compatible **Chat Completions** endpoint and na for local development; use Azure OpenAI / Microsoft Foundry to get all the Responses API features.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->