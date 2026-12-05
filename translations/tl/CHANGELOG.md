# Changelog

Ang lahat ng mahahalagang pagbabago sa **AI Agents for Beginners** na kurso ay naitala sa file na ito.

## [Nailabas] — 2026-12-02

### Idinagdag

- **Pangkalahatang-ideya ng mga uri ng ahente ng Microsoft** sa [Lesson 02](./02-explore-agentic-frameworks/README.md#mga-uri-ng-microsoft-agent-sa-isang-tingin): mga talahanayan ng paghahambing para sa Microsoft 365 Copilot declarative/custom engine agents at Microsoft Foundry prompt, voice-based prompt, at hosted agents; patnubay sa runtime ng Microsoft Copilot harness (preview); isang gabay sa pagpili at tatlong tanong para sa kaalaman.
- **Cross-links** mula sa [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), at [Lesson 16](./16-deploying-scalable-agents/README.md), pati na rin mga link sa context engineering at memorya sa Lessons 12 at 13.

### Binago

- **Patnubay sa serbisyo ng Lesson 02** ngayon ay gumagamit ng Microsoft Foundry Agent Service (dating Azure AI Agent Service), tinanggal ang pangkalahatang pahayag ng public-preview, pinag-iba ang V2 stack ng kurso mula sa legacy thread/run SDK examples, at nilink ang kasalukuyang dokumentasyon.
- **Patnubay sa pagho-host ng Lesson 16** ngayon ay pinag-iba ang pagmamay-ari ng orchestration sa isang hosted agent mula sa Foundry-managed orchestration sa isang prompt agent. Hindi inirerekomenda para sa production workloads ang Microsoft Copilot harness preview.
- **Mga tamang correction mula sa kasalukuyang pinagmulan** ay kinabibilangan ng Work IQ Dev Tools bilang inirerekomendang pro-code na landas para sa mga suportadong Microsoft 365 declarative-agent scenarios at ang opsyon ng Copilot Studio na lumikha ng harness-powered agent mula sa isang standard-harness agent.

### Mga Tala at kilalang limitasyon

- Ang Foundry declarative workflows (preview) ay tinanggal noong **1 Disyembre 2026**; ang pangkalahatang-ideya ay nagtuturo sa Microsoft Agent Framework code-based orchestration at migration guidance.
- Sinuri ang mga pinagkukunan noong **2 Disyembre 2026**. Ang mga halimbawa ng code, notebooks, dependencies, at CI ay hindi nagbago. Ang mga pagsasalin at mga isinaling mga larawan ay ipapasa na sa Co-op Translator pagkatapos ng merge.

## [Nailabas] — 2026-07-14

Inililipat ng release na ito ang kurso mula sa dalawang bagong diniskonting modelo, inilipat ang natitirang Lesson notebooks sa stable na Microsoft Agent Framework API, at sinuri ang mga Python notebooks laban sa live Microsoft Foundry deployment.

### Binago

- **Inilipat mula sa mga deprecated na modelo (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Parehong `gpt-4.1` at `gpt-4.1-mini` ay ngayon deprecated na (publikadong petsa ng pagretiro **14 Oktubre 2026**). Pinalitan ang bawat sanggunian sa kurso (docs, `.env.example`, Python/.NET notebooks at mga halimbawa) ng hindi deprecated na `gpt-5-mini`. Pinananatili sa halimbawa ng pag-route ng modelo sa Lesson 16 ang maliit/malaki na contrast gamit ang `gpt-5-nano` (maliit) at `gpt-5-mini` (malaki). Ang mga vendored na third-party na file ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), mga makasaysayang teksto ng GitHub Models, at mga tala ng kakayahan ng `azure-openai-to-responses` skill ay sadyang hindi binago.
- **Ang Lesson 14 handoff notebook ay inilipat sa stable API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ay ngayon gumagamit ng `agent_framework.orchestrations.HandoffBuilder` na may `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, batay sa streaming na `event.type`, at `FoundryChatClient` (pinapalitan ang tinanggal na pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbols).
- **Ang Lesson 14 human-in-the-loop notebook ay inilipat sa stable API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ay ngayon humihinto gamit ang `ctx.request_info(...)` + `@response_handler` (pinapalitan ang tinanggal na `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bumubuo gamit ang `WorkflowBuilder(start_executor=..., output_executors=[...])`, nagtutulak ng istrukturadong output sa pamamagitan ng `default_options={"response_format": ...}`, at gumagamit ng scripted na sagot para tumakbo nang walang bantay ang notebook (walang blocking `input()`).
- **Environment configuration** ([.env.example](../../.env.example)): pinalitan ang mga pangalan ng model deployment sa `gpt-5-mini`; idinagdag ang `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 routing) at ang dati nang nawawalang `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use).
- **Dependencies** ([requirements.txt](../../requirements.txt)): pinatibay ang `agent-framework`, `agent-framework-foundry`, at `agent-framework-openai` sa `~=1.10.0` para sa isang self-consistent, na-validate na set (nagpapadala ang 1.11.0 ng experimental breaking changes sa mga surface na gamit ng mga araling ito).

### Mga Tala at kilalang mga limitasyon

- **Na-validate laban sa live na Microsoft Foundry.** Ang mga Python notebook ay pinatakbo nang headlessly gamit ang `nbconvert` laban sa isang Microsoft Foundry project gamit ang `gpt-5-mini` (at `gpt-5-nano` para sa Lesson 16 routing). Mag-deploy ng katumbas na hindi deprecated na mga modelo sa sarili mong proyekto; binabasa ng mga notebook ang pangalan ng deployment mula sa `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Kailangan pa rin ng karagdagang mga resources para sa ilang mga aralin.** Kailangan ng Lesson 05 ang Azure AI Search; ang Lesson 08 Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) ay nangangailangan ng Bing connection at Microsoft Foundry Agent Service hosted tools; ang Lesson 13 (Cognee) at Lesson 17 (Foundry Local) ay nangangailangan ng sarili nilang mga runtime.

## [Released] — 2026-07-13

Idinaragdag sa release na ito ang dalawang bagong mga aralin na kumukumpleto sa deployment arc — mula sa pag-scale ng mga ahente papuntang Microsoft Foundry at pababa sa isang workstation — pati na rin ang isang smoke-test pipeline, na-refresh na course navigation, mga bagong kasanayan para sa mga nag-aaral, at na-update na branding.

### Idinagdag

- **Lesson 16 — Pag-deploy ng mga Scalable Agents gamit ang Microsoft Foundry.** Bagong aralin [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) at nakatakbong notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) na bumubuo ng production customer-support agent (mga tools, RAG, memory, model routing, response caching, human approval, isang evaluation gate, at OpenTelemetry tracing), kasama ang development/deployment/runtime Mermaid diagrams, isang knowledge check, isang assignment, at isang challenge.
- **Lesson 17 — Paglikha ng Local AI Agents gamit ang Foundry Local at Qwen.** Bagong aralin [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) at notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) na bumubuo ng fully on-device engineering assistant (Qwen function calling via Foundry Local, sandboxed file tools, lokal na RAG gamit ang Chroma, opsyonal na lokal na MCP), kasama ang local-only / local-RAG / tool-calling diagrams, isang knowledge check, isang assignment, at isang challenge.
- **Smoke-test pipeline.** Bagong [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) kasama ang per-lesson catalogs sa ilalim ng [tests/](./tests/README.md) para sa deployable agents sa Lessons 01, 04, 05, at 16, na may index README na nagmamapa sa bawat katalogo sa lesson nito at pangalan ng hosted-agent. Nagdagdag ang Lesson 16 ng seksyon na "Validating a Deployed Agent with Smoke Tests"; ang Lessons 01/04/05 ay may opsyonal na smoke-test pointer.
- **Mga kasanayan ng nag-aaral.** Mga bagong Agent Skills sa ilalim ng `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (pinapaloob ang gabay ng Lesson 16 at 17), at [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (paano i-validate ang mga sample ng notebook laban sa live na Microsoft Foundry / Azure OpenAI setup).
- **Notebook validation runner.** Bagong [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) na nagpapatakbo ng bawat Python notebook nang headlessly gamit ang `nbconvert` at nagpi-print ng PASS/FAIL matrix (kasama ang `results.json`). Auto-detect nito ang root ng repo at Python, hindi isinama ang mga non-course notebook (`.venv`, `site-packages`, `translations`, mga skill template assets) at mga `.NET` notebook bilang default, at sumusuporta sa `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, at `-Python`.
- **Course navigation.** Idinagdag ang mga Previous/Next lesson links sa Lessons 11–15 (na dati ay nawawala) para ang buong kurso ay magkadugtong mula 00 → 18 sa parehong direksyon.
- **Mga bagong thumbnail.** Mga thumbnail ng aralin para sa Lessons 16 at 17, pati na rin ang isang na-refresh na repository social image [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (na ngayon ay nag-aanunsyo ng dalawang bagong aralin at ang `aka.ms/ai-agents-beginners` URL).
- **Dependencies** ([requirements.txt](../../requirements.txt)): idinagdag ang `foundry-local-sdk` at `chromadb` para sa Lesson 17.

### Binago

- **Pangunahing [README.md](./README.md)** lesson table: ang Lessons 16 at 17 ay ngayon may link sa kanilang mga nilalaman (na dati ay "Coming Soon"); ang larawan sa repository ay pinataas sa `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: idinagdag ang Lessons 16 at 17 sa lesson-by-lesson guide at learning paths, at isang seksyon na "Validating Deployed Agents with Smoke Tests".
- **[AGENTS.md](./AGENTS.md)**: in-update ang bilang/deskripsyon ng aralin (00–18), idinagdag ang seksyon ng smoke-testing validation, at mga halimbawa ng pagpangalan ng sample para sa Lesson 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: ang "Previous Lesson" ay ngayon nagtuturo sa Lesson 17 (dati ay Lesson 15), na nagtatapos ng chain.
- **Pinagtibay ang mga reference ng modelo sa mga non-deprecated na modelo.** Pinalitan ang lahat ng `gpt-4o` / `gpt-4o-mini` references sa buong kurso (docs, `.env.example`, Python/.NET notebooks at samples) ng `gpt-4.1-mini` — magreretiro ang `gpt-4o` (lahat ng bersyon) sa 2026. Pinapanatili ng halimbawa ng model-routing ng Lesson 16 ang maliit/malaki na contrast gamit ang `gpt-4.1-mini` (maliit) at `gpt-4.1` (malaki). Ngayon, pinipili ng Python notebooks ang modelo mula sa environment variables (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) sa halip na hard-coded na pangalan ng modelo.

### Mga Tala at kilalang mga limitasyon

- **Hindi pinatakbo laban sa live na Azure.** Ang mga bagong aralin na notebooks ay mga sample pang-edukasyon; patakbuhin at i-validate sila laban sa sarili mong Microsoft Foundry / Foundry Local setup. Ang smoke-test workflow ay nangangailangan na ideploy ang ahente ng aralin at i-configure ang Azure OIDC secrets (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) na may **Azure AI User** role sa Foundry project scope.
- **Ang Lesson 17 ay local-only.** Wala itong Foundry Responses endpoint, kaya ang smoke-test na aksyon ay hindi naaangkop; i-validate ito sa pamamagitan ng pagpapatakbo ng notebook sa iyong workstation.

## [Released] — 2026-07-06

Nililipat ng release na ito ang kurso sa **Azure OpenAI Responses API**, pinatatag ang pangalan ng produkto sa **Microsoft Foundry** at ang **Microsoft Agent Framework (MAF)**, niretiro ang GitHub Models, ina-update ang mga bersyon ng SDK, at nagdaragdag ng bagong nilalaman tungkol sa mga lokal na modelo at pagho-host ng iba pang mga framework sa Foundry.

### Idinagdag

- **Migration skill** — In-install ang [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (mula sa [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) sa ilalim ng `.agents/skills/`, kasama ang mga reference nito at scanner script.
- **Foundry Local (patakbuhin ang mga modelo nang on-device)** — Bagong seksyon na "Alternative Provider: Foundry Local" sa [00-course-setup/README.md](./00-course-setup/README.md) na sumasaklaw sa install (`winget` / `brew`), `foundry model run`, ang `foundry-local-sdk`, at pag-wire ng `FoundryLocalManager` sa Microsoft Agent Framework gamit ang `OpenAIChatClient`.
- **Pagho-host ng LangChain / LangGraph agents sa Microsoft Foundry** — Bagong seksyon sa [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) pati na rin ang isang nakatakbong sample [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) gamit ang `langchain-azure-ai[hosting]` at `ResponsesHostServer` (ang `/responses` protocol), batay sa [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Bagong seksyon na "Real-World Example: Microsoft Project Opal" sa [15-browser-use/README.md](./15-browser-use/README.md) na inilalarawan si Opal bilang isang enterprise computer-use agent at inaayos ito sa mga konsepto ng kurso (human-in-the-loop, trust/security, planning, Skills).
- **Ikalawang Aralin 02 Python sample** — Idinagdag ang [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (tingnan ang "Changed" — inilipat mula sa dating Semantic Kernel notebook) at inilink ito sa lesson README.
- Idinagdag ang seksyon na **Models and Providers** sa [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Binago

- **Chat Completions → Responses API (Python).** Ang mga sample na tumawag nang direkta sa modelo ay inilipat mula Chat Completions papuntang Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), gamit ang `OpenAI` na client laban sa stable Azure OpenAI `/openai/v1/` endpoint (walang `api_version`). Kasama sa mga naapektuhang sample:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — ang buong walkthrough ng function-calling (tool schema na pina-flat sa format ng Responses, mga resulta ng tool na ibinalik bilang `function_call_output`, `max_output_tokens`, atbp.).
- **GitHub Models → Azure OpenAI.** Ang GitHub Models ay deprecated (magre-retire sa **Hulyo 2026**) at hindi sumusuporta sa Responses API. Lahat ng GitHub Models na code paths ay kinonvert sa Azure OpenAI / Microsoft Foundry sa Python at .NET na mga sample:
  - Python: Lesson 08 workflow notebooks (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + kasama ang companion na `.md` docs, at ang Lesson 08 dotNET workflow notebooks/`.md` (`01`–`03`) ay gumagamit na ngayon ng `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` gamit ang `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Ang dating `02-semantic-kernel.ipynb` ay muling sinulat upang gamitin ang Microsoft Agent Framework na may Azure OpenAI (Responses API) at pinalitan ang pangalan sa `02-python-agent-framework-azure-openai.ipynb`.
- **Standardized sa `FoundryChatClient` + `as_agent`.** Ang README at notebook code na tumutukoy sa `AzureAIProjectAgentProvider` ay standard na sa canonical pattern na ginamit ng Lesson 01 at mga sariling sample ng framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` gamit ang `provider.as_agent(...)`. Na-update sa mga Lesson 02–14 na README at notebooks (halimbawa, Lesson 13 memory, lahat ng Lesson 14 notebooks, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Pangalan ng produkto.** Pinalitan sa buong nilalaman sa Ingles:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Hindi binago: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", at mga pangalan ng environment-variable.)
- **Dependencies** ([requirements.txt](../../requirements.txt)):
  - Nakapirmi ang `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Nakapirmi ang `openai>=1.108.1` (minimum para sa Responses API).
  - Tinanggal ang `azure-ai-inference` (ginamit lamang ng mga na-migrate na GitHub Models na sample).
- **Environment configuration** ([.env.example](../../.env.example)): tinanggal ang mga GitHub Models variables (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); idinagdag ang `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, at opsyonal na `AZURE_OPENAI_API_KEY`; na-update ang pangalan patungo sa Microsoft Foundry.
- **Docs** — In-update ang [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), at [STUDY_GUIDE.md](./STUDY_GUIDE.md) para sa mga nabanggit (setup ng env vars, snippet para sa beripikasyon, patnubay sa provider, pangalan).

### Tinanggal

- Mga hakbang sa onboarding ng GitHub Models at mga environment variables mula sa setup docs (pinalitan ng Azure OpenAI / Microsoft Foundry).

### Seguridad / Privacy (pagsasaayos sa publiko)

- Nilinis ang mga output ng Jupyter notebook execution na naglalantad ng tunay na **Azure subscription ID**, mga pangalan ng resource-group / resource, at Bing connection ID, pati na rin ang mga developer na **local file paths at mga username**, sa:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Nakumpirma na walang mga API keys, mga token, subscription IDs, o personal na mga path ang natira sa na-tracked na nilalaman sa Ingles (ang mga `GITHUB_TOKEN` na reperensiya na natitira ay ang GitHub Actions token sa workflows at ang GitHub MCP server PAT sa Lesson 11 setup — parehong lehitimo at hindi konektado sa GitHub Models).

### Mga Tala at Kilalang Limitasyon

- **Hindi na-execute/compile.** Ito ay mga sample pang-edukasyon na na-update para sa tamang API/pangalan; hindi ito pinatakbo laban sa mga live na Azure resources, at ang mga .NET sample ay hindi na-compile sa environment na ito. Siguraduhing i-validate laban sa sarili mong Microsoft Foundry / Azure OpenAI deployment.
- **Ang deployment ng modelo ay dapat sumuporta sa Responses API.** Gumamit ng deployment tulad ng `gpt-4.1-mini`, `gpt-4.1`, o isang `gpt-5.x` na modelo. Ang mga lumang modelo ay sumusuporta sa pangunahing functionality ng Responses ngunit hindi sa bawat tampok.
- **Bersyon ng agent-framework.** Ang mga sample ay naka-target sa pinakabagong MAF (`>=1.10.0`). Ang canonical na tawag sa paglikha ng agent ay `client.as_agent(...)`; ang mga API ay na-validate laban sa mga inilathalang docs ng framework at isang naka-install na build. Kung magpipin ka ng ibang bersyon, tiyaking kumpirmahin ang availability ng method (`as_agent` vs `create_agent`).
- **Lesson 08 workflow notebook 04** ay sadyang pinananatili ang `AzureAIAgentClient` (mula sa `agent-framework-azure-ai`) dahil gumagamit ito ng mga hosted tool ng Microsoft Foundry Agent Service (Bing grounding, code interpreter); ito ay nasa batayan na ng Responses.
- **.NET default deployment.** Dalawang Lesson 08 dotNET workflow na sample ay dating hard-coded ang isang partikular na modelo; ngayon sila ay nagde-default sa `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Kung ang sample ay umaasa sa multimodal/vision input, itakda ang `AZURE_OPENAI_DEPLOYMENT` sa angkop na modelo.
- **Foundry Local** ay nag-aalok ng OpenAI-compatible na **Chat Completions** endpoint at nilalayong gamitin para sa lokal na development; gamitin ang Azure OpenAI / Microsoft Foundry para sa buong set ng features ng Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->