# Changelog

All di tori wey change for **AI Agents for Beginners** course dey inside dis file.

## [Released] — 2026-12-02

### Added

- **Microsoft agent types overview** for [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): comparison tables for Microsoft 365 Copilot declarative/custom engine agents and Microsoft Foundry prompt, voice-based prompt, and hosted agents; Microsoft Copilot harness (preview) runtime guidance; choice guide and three knowledge-check questions dem.
- **Cross-links** from [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), and [Lesson 16](./16-deploying-scalable-agents/README.md), plus links to context engineering and memory for Lessons 12 and 13.

### Changed

- **Lesson 02 service guidance** don start to use Microsoft Foundry Agent Service (previously Azure AI Agent Service), remove di complete public-preview talk, show difference between course V2 stack and old thread/run SDK examples, and attach current documentation.
- **Lesson 16 hosting guidance** now sabi difference between owning orchestration for hosted agent and Foundry-managed orchestration for prompt agent. Microsoft Copilot harness preview no dey recommend for production work.
- **Current-source corrections** include Work IQ Dev Tools as di pro-code way for supported Microsoft 365 declarative-agent situations and Copilot Studio option to create harness-powered agent from standard-harness agent.

### Notes and known limitations

- Foundry declarative workflows (preview) don retire on **1 December 2026**; di overview direct to Microsoft Agent Framework code-based orchestration and migration guide.
- Sources check finish on **2 December 2026**. Code samples, notebooks, dependencies, and CI no change. Translations and translated images dey left for Co-op Translator after merge.

## [Released] — 2026-07-14

Dis release move di course comot two old models, migrate all Lesson notebooks to di steady Microsoft Agent Framework API, and validate di Python notebooks with live Microsoft Foundry deployment.

### Changed

- **Move out old models (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Both `gpt-4.1` and `gpt-4.1-mini` don old garri (retirement date **14 October 2026**). Every course talk (docs, `.env.example`, Python/.NET notebooks and samples) don change to the new non-old `gpt-5-mini`. Lesson 16 model-routing example still get small/large difference use `gpt-5-nano` (small) and `gpt-5-mini` (large). Third-party files ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), old GitHub Models text, and `azure-openai-to-responses` skill notes dey purposely no change.
- **Lesson 14 handoff notebook don migrate to steady API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) now use `agent_framework.orchestrations.HandoffBuilder` with `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-based streaming, and `FoundryChatClient` (to replace old pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbols).
- **Lesson 14 human-in-the-loop notebook don migrate to steady API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) now go pause with `ctx.request_info(...)` + `@response_handler` (instead of old `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), build wit `WorkflowBuilder(start_executor=..., output_executors=[...])`, run structured output with `default_options={"response_format": ...}`, and na scripted answer dey make di notebook run without person control (no blocking `input()`).
- **Environment configuration** ([.env.example](../../.env.example)): switch di model deployment name to `gpt-5-mini`; add `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 routing) and di one wey never dey before `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use).
- **Dependencies** ([requirements.txt](../../requirements.txt)): pin `agent-framework`, `agent-framework-foundry`, and `agent-framework-openai` to `~=1.10.0` make set beta stable and consistent (1.11.0 get experimental breaking changes for surfaces wey dis lessons dey use).

### Notes and known limitations

- **Validate with live Microsoft Foundry.** Python notebooks run headlessly with `nbconvert` for Microsoft Foundry project using `gpt-5-mini` (plus `gpt-5-nano` for Lesson 16 routing). You fit deploy di same non-deprecated models for your project; notebooks dey read deployment name from `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Some lesson still need extra resources.** Lesson 05 need Azure AI Search; Lesson 08 Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) need Bing connection and Microsoft Foundry Agent Service hosted tools; Lesson 13 (Cognee) and Lesson 17 (Foundry Local) need their own runtimes.

## [Released] — 2026-07-13

Dis release add two new lessons wey complete di deployment path — scale agents up to Microsoft Foundry and down to single workstation — plus smoke-test pipeline, fresh course navigation, new learner skills, and updated branding.

### Added

- **Lesson 16 — Deploying Scalable Agents with Microsoft Foundry.** New lesson [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) and runnable notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) wey build production customer-support agent (tools, RAG, memory, model routing, response caching, human approval, evaluation gate, and OpenTelemetry tracing), plus Mermaid diagrams for development/deployment/runtime, knowledge check, assignment, and challenge.
- **Lesson 17 — Creating Local AI Agents with Foundry Local and Qwen.** New lesson [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) and notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) wey build full on-device engineering assistant (Qwen function call via Foundry Local, sandboxed file tools, local RAG with Chroma, optional local MCP), with local-only / local-RAG / tool-calling diagrams, knowledge check, assignment, and challenge.
- **Smoke-test pipeline.** New [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) plus per-lesson catalog under [tests/](./tests/README.md) for deployable agents in Lessons 01, 04, 05, and 16, with README index map each catalog to lesson and hosted-agent name. Lesson 16 get "Validating a Deployed Agent with Smoke Tests" section; Lessons 01/04/05 get optional smoke-test pointer.
- **Learner skills.** New Agent Skills inside `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (package Lesson 16 and 17 guidance), and [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (how to validate notebook samples with live Microsoft Foundry / Azure OpenAI setup).
- **Notebook validation runner.** New [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) wey run every Python notebook headlessly with `nbconvert` and print PASS/FAIL matrix (plus `results.json`). E auto-detect repo root and Python, leave out non-course notebooks (`.venv`, `site-packages`, `translations`, skill template assets) and `.NET` notebooks as default, and support `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, and `-Python`.
- **Course navigation.** Added Previous/Next lesson links for Lessons 11–15 (wey before no dey) to make whole course link 00 → 18 both ways.
- **New thumbnails.** Lesson thumbnails for Lessons 16 and 17, plus fresh repository social image [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (now to advertise the two new lessons and the `aka.ms/ai-agents-beginners` URL).
- **Dependencies** ([requirements.txt](../../requirements.txt)): add `foundry-local-sdk` and `chromadb` for Lesson 17.

### Changed

- **Main [README.md](./README.md)** lesson table: Lessons 16 and 17 now get link to content (no be "Coming Soon" again); repository image change to `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: add Lessons 16 and 17 to lesson-by-lesson guide and learning paths, plus "Validating Deployed Agents with Smoke Tests" section.
- **[AGENTS.md](./AGENTS.md)**: update lesson count/description (00–18), add smoke-testing validation section, add Lesson 16/17 sample-naming example.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Previous Lesson" now point Lesson 17 (before na Lesson 15), close the chain.
- **Standardize model reference on non-deprecated models.** Replace all `gpt-4o` / `gpt-4o-mini` references across course (docs, `.env.example`, Python/.NET notebooks and samples) to `gpt-4.1-mini` — `gpt-4o` (all versions) dey retire in 2026. Lesson 16 model-routing example still get small/large contrast with `gpt-4.1-mini` (small) and `gpt-4.1` (large). Python notebooks now dey select model from environment variables (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`), no hard-code model name again.

### Notes and known limitations

- **No run with live Azure.** New lessons notebooks na educational sample; you fit run and validate dem with your own Microsoft Foundry / Foundry Local setup. Smoke-test workflow need make you deploy lesson agent and configure Azure OIDC secrets (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) with **Azure AI User** role on Foundry project level.
- **Lesson 17 na local-only.** E no get Foundry Responses endpoint, so smoke-test action no dey apply; validate by running notebook for your own workstation.

## [Released] — 2026-07-06

Dis release migrate course to **Azure OpenAI Responses API**, standardize product naming on **Microsoft Foundry** and **Microsoft Agent Framework (MAF)**, retire GitHub Models, update SDK versions, and add new content on local models and hosting other frameworks for Foundry.

### Added

- **Migration skill** — Install [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (from [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) inside `.agents/skills/`, plus all e references and scanner script.
- **Foundry Local (run models on-device)** — New "Alternative Provider: Foundry Local" section for [00-course-setup/README.md](./00-course-setup/README.md) wey cover install (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`, plus wire `FoundryLocalManager` to Microsoft Agent Framework with `OpenAIChatClient`.
- **Hosting LangChain / LangGraph agents on Microsoft Foundry** — New section for [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) plus runnable sample [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) using `langchain-azure-ai[hosting]` and `ResponsesHostServer` (the `/responses` protocol), based on [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — New "Real-World Example: Microsoft Project Opal" section for [15-browser-use/README.md](./15-browser-use/README.md) wey frame Opal as big enterprise computer-use agent and connect am with course ideas (human-in-the-loop, trust/security, planning, Skills).
- **Second Lesson 02 Python sample** — Add [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (see "Changed" — make dem migrate am from di old Semantic Kernel notebook) and put am for di lesson README.
- **Models and Providers** section don add for [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Changed

- **Chat Completions → Responses API (Python).** Samples wey dem dey call di model directly don migrate from Chat Completions to di Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), using di `OpenAI` client against di stable Azure OpenAI `/openai/v1/` endpoint (no `api_version`). Di samples wey e affect na:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — di full function-calling walkthrough (tool schema flatten reach Responses format, tool results come back as `function_call_output`, `max_output_tokens`, and others).
- **GitHub Models → Azure OpenAI.** GitHub Models don retire (retiring **July 2026**) and e no support Responses API again. All GitHub Models code path don convert go Azure OpenAI / Microsoft Foundry for Python and .NET samples:
  - Python: Lesson 08 workflow notebooks (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` plus companion `.md` docs, and Lesson 08 dotNET workflow notebooks/`.md` (`01`–`03`) now dey use `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` with `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Di old `02-semantic-kernel.ipynb` dem rewrite am to use Microsoft Agent Framework plus Azure OpenAI (Responses API) and rename am to `02-python-agent-framework-azure-openai.ipynb`.
- **Standardized on `FoundryChatClient` + `as_agent`.** README and notebook code wey dey mention `AzureAIProjectAgentProvider` dem don standardize on di right pattern wey Lesson 01 and di framework own samples dey use: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` with `provider.as_agent(...)`. Dem update am for all di Lesson 02–14 READMEs and notebooks (like Lesson 13 memory, all Lesson 14 notebooks, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Product naming.** Change di name for di English content:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (No change: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", and environment-variable names.)
- **Dependencies** ([requirements.txt](../../requirements.txt)):
  - Pin `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Pin `openai>=1.108.1` (minimum for Responses API).
  - Remove `azure-ai-inference` (e dey only use for di migrated GitHub Models samples).
- **Environment configuration** ([.env.example](../../.env.example)): remove GitHub Models variables (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); add `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, and optional `AZURE_OPENAI_API_KEY`; update name to Microsoft Foundry.
- **Docs** — Update [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), and [STUDY_GUIDE.md](./STUDY_GUIDE.md) for di changes (setup env vars, verification snippet, provider guidance, naming).

### Removed

- Remove GitHub Models onboarding steps and environment variables from setup docs (dem don replace am with Azure OpenAI / Microsoft Foundry).

### Security / Privacy (public-sharing cleanup)

- Clear Jupyter notebook execution outputs wey show real **Azure subscription ID**, resource-group / resource names, and Bing connection ID, plus developer **local file paths and usernames**, for:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Confirm say no API keys, tokens, subscription IDs, or personal paths dey inside di tracked English content (di `GITHUB_TOKEN` wey still dey na GitHub Actions token for workflows and GitHub MCP server PAT for Lesson 11 setup — both legit and no wahala with GitHub Models).

### Notes and known limitations

- **Not executed/compiled.** These samples na for learning, dem update dem for API and naming correct; dem no run am for live Azure resources, and di .NET samples no compile for dis environment. Make you check am with your own Microsoft Foundry / Azure OpenAI setup.
- **Model deployment must support the Responses API.** Use deployment like `gpt-4.1-mini`, `gpt-4.1`, or one `gpt-5.x` model. Old models support basic Responses functionality but no get all di features.
- **Agent-framework version.** Samples dey target di latest MAF (`>=1.10.0`). Di usual agent-creation call na `client.as_agent(...)`; APIs dem validate for di framework published docs and installed build. If you pin another version, make sure method dey (`as_agent` vs `create_agent`).
- **Lesson 08 workflow notebook 04** purposely keep `AzureAIAgentClient` (from `agent-framework-azure-ai`) because e dey use Microsoft Foundry Agent Service tools (Bing grounding, code interpreter); e don become Responses-based already.
- **.NET default deployment.** Two Lesson 08 dotNET workflow samples before dem hard-code one model; now dem dey default to `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). If sample need multimodal/vision input, set `AZURE_OPENAI_DEPLOYMENT` to one correct model.
- **Foundry Local** get one OpenAI-compatible **Chat Completions** endpoint and e dey meant for local development; use Azure OpenAI / Microsoft Foundry if you want full Responses API features.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->