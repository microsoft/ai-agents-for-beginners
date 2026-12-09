# Talaan ng mga Pagbabago

Nakadokumento sa file na ito ang lahat ng kapansin-pansing pagbabago sa kursong **AI Agents for Beginners**.

## [Inilabas] — 2026-12-07

### Idinagdag

- **Gabay sa pag-sign in sa Azure gamit ang personal na account** sa [Pag-setup ng Kurso](./00-course-setup/README.md), kasama ang pagpili ng tenant, opsyonal na pag-pin ng tenant, pag-access sa proyekto ng Foundry, pag-verify ng setup, at pag-troubleshoot ng authentication.
- **Mga runnable na halimbawa ng Foundry prompt-agent at Copilot harness** sa Lesson 02, kasama ang gabay na naghahambing sa mga prompt, hosted, at iba pang uri ng Microsoft agent.
- **Opsyonal na remote na dependency ng A2A** sa [Lesson 11](./11-agentic-protocols/README.md), na inihiwalay sa default na pag-install ng kurso dahil ipinapakita ng workflow notebook nito ang pakikipagtulungan sa loob ng proseso.
- **Itinama ang sabayang halimbawa ng paglalakbay sa Lesson 08** upang gumana nang hiwalay ang planner, malagyan ng executor ID ang bawat sagot na na-stream, at tumugma ang gabay sa fan-out graph ng notebook at maipaliwanag kung kailan gagamit ng sunod-sunod na dependency.

### Binago

- **In-update ang pangkalahatang-ideya ng kurso at gabay sa pag-aaral** sa pangunahing README at [Gabay sa Pag-aaral](./STUDY_GUIDE.md), nilinaw ang mga landas para sa Foundry, direktang Azure OpenAI, at mga lokal na provider, at nagdagdag ng mga link sa mga paunang kailangan ng mga aralin.
- **Ginawang pare-pareho ang authentication para sa mga notebook ng Python Agent Framework na gumagamit ng Foundry** sa paggamit ng mga kredensyal ng Azure CLI na may opsyonal na pagtukoy ng tenant at mga paunang pagsusuring nagbibigay ng kapaki-pakinabang na aksyon. Walang kasamang live na setting o kredensyal ng Azure.
- **In-update ang mga default na bersyon ng dependency ng SDK** at hiwalay na idinokumento sa `11-agentic-protocols/code_samples/requirements-a2a.txt` ang opsyonal na A2A adapter at SDK.
- **Inilipat ang MCP server ng Lesson 11 sa MCP SDK 2.x `MCPServer` API**, in-update ang direktang client nito para sa `streamable_http_client`, at ibinukod ang hanay ng dependency ng MCP 1.x para sa Chainlit demo. Ipinapakita ng sample ng protocol ang progress at elicitation nang hindi gumagamit ng mga hindi na ginagamit na notification para sa sampling o pag-log na sinisimulan ng server.
- **Itinama ang gabay sa pahintulot ng smoke test** upang gamitin ang Foundry Agent Consumer para sa workload identity sa halip na ang papel na Foundry User ng developer.

### Pagpapatunay at mga limitasyon

- Matagumpay na nalutas ang kasalukuyang mga dependency set ng root at nakahiwalay na Chainlit gamit ang `pip install --dry-run`; kinumpirma ng mga inilathalang package index na napapanahon ang mga naka-pin na bersyon ng Agent Framework, Azure, at MCP.
- Pumasa ang anim na pagsubok sa MCP event-store. Sa isang loopback integration run gamit ang MCP SDK 2.3.0, nailista ang mga tool, natanggap ang elicitation, naipatakbo ang lahat ng tatlong server tool, at natanggap ang mga progress callback; pumasa rin ang concurrent travel graph sa Agent Framework Core 1.26.0 gamit ang mga lokal na test agent.
- Saklaw ng naunang live validation ang sampung pangunahing Python Agent Framework notebook at ang mga halimbawa ng prompt-agent at harness sa Lesson 02, at pumasa ang limang nakatuong pagsubok sa authentication. Nauna ito sa kasalukuyang pag-update ng dependency at hindi nito pinatutunayang pumapasa ang bawat notebook sa kasalukuyang mga naka-pin na bersyon.
- Pumasa sa mga pagsusuri ng dependency at lokal na pagbuo ng client ang opsyonal na pares ng A2A package. Hindi nasubukan ang interoperability ng remote A2A.
- Hindi sinubukan nang live ang pag-sign in gamit ang personal na account, pagpapatakbo ng hosted Foundry, mga pagpapatakbo ng notebook na suportado ng Azure, workflow ng Bing connection sa Lesson 08, at deployment ng hosted-agent; sinubukan ang workflow ng Lesson 08 gamit ang mga lokal na test agent.
- Walang idinagdag na live na setting o kredensyal ng proyekto, at walang binagong translation file.

## [Inilabas] — 2026-12-02

### Idinagdag

- **Pangkalahatang-ideya ng mga uri ng Microsoft agent** sa [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): mga talahanayan ng paghahambing para sa mga Microsoft 365 Copilot declarative/custom engine agent at Microsoft Foundry prompt, voice-based prompt, at hosted agent; gabay sa runtime ng Microsoft Copilot harness (preview); gabay sa pagpili at tatlong tanong para sa pagsubok ng kaalaman.
- **Mga cross-link** mula sa [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), at [Lesson 16](./16-deploying-scalable-agents/README.md), pati mga link sa context engineering at memory sa Lessons 12 at 13.

### Binago

- **Gabay sa serbisyo sa Lesson 02** na gumagamit na ngayon ng Microsoft Foundry Agent Service (dating Azure AI Agent Service), nag-aalis sa pangkalahatang pahayag na pampublikong preview ito, nagtatangi sa V2 stack ng kurso mula sa mga legacy na halimbawa ng thread/run SDK, at nagli-link sa kasalukuyang dokumentasyon.
- **Gabay sa pagho-host sa Lesson 16** na nagtatangi na ngayon sa pagmamay-ari ng orchestration sa isang hosted agent at sa orchestration na pinamamahalaan ng Foundry sa isang prompt agent. Hindi inirerekomenda ang preview ng Microsoft Copilot harness para sa mga production workload.
- **Mga pagwawasto batay sa kasalukuyang mga source** na kinabibilangan ng Work IQ Dev Tools bilang inirerekomendang pro-code na landas para sa mga suportadong senaryo ng Microsoft 365 declarative-agent at ng opsyon sa Copilot Studio na lumikha ng agent na pinapagana ng harness mula sa agent na may standard harness.

### Mga tala at alam na limitasyon

- Itinigil ang mga declarative workflow ng Foundry (preview) noong **1 December 2026**; itinuturo ng pangkalahatang-ideya ang orchestration na batay sa code ng Microsoft Agent Framework at gabay sa paglipat.
- Sinuri ang mga source noong **2 December 2026**. Hindi binago ang mga sample ng code, notebook, dependency, at CI. Ipinauubaya sa Co-op Translator ang mga pagsasalin at isinaling larawan pagkatapos ng merge.

## [Inilabas] — 2026-07-14

Inililipat ng release na ito ang kurso palayo sa dalawang modelong bagong idineklara nang hindi na ginagamit, inililipat ang mga natitirang notebook ng Lesson sa stable na Microsoft Agent Framework API, at pinapatunayan ang mga Python notebook gamit ang live na deployment ng Microsoft Foundry.

### Binago

- **Inilipat palayo sa mga hindi na ginagamit na modelo (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Hindi na ginagamit ang `gpt-4.1` at `gpt-4.1-mini` (ang inilathalang petsa ng pagreretiro ay **14 October 2026**). Pinalitan ang bawat pagbanggit sa mga ito sa kurso (docs, `.env.example`, mga Python/.NET notebook at sample) ng `gpt-5-mini` na hindi pa idinedeklarang hindi na ginagamit. Pinananatili ng halimbawa ng model-routing sa Lesson 16 ang pagkakaiba ng maliit at malaki sa pamamagitan ng `gpt-5-nano` (maliit) at `gpt-5-mini` (malaki). Sadyang hindi binago ang mga file ng third-party na kasama rito ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), makasaysayang teksto ng GitHub Models, at mga tala tungkol sa kakayahan ng `azure-openai-to-responses` skill.
- **Inilipat sa stable na API ang handoff notebook ng Lesson 14.** Gumagamit na ngayon ang [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ng `agent_framework.orchestrations.HandoffBuilder` kasama ang `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, streaming na batay sa `event.type`, at `FoundryChatClient` (na pumapalit sa inalis na mga simbolo bago ang 1.0 na `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent`).
- **Inilipat sa stable na API ang human-in-the-loop notebook ng Lesson 14.** Pumipigil na ngayon ang [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) sa pamamagitan ng `ctx.request_info(...)` + `@response_handler` (na pumapalit sa inalis na `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bumubuo gamit ang `WorkflowBuilder(start_executor=..., output_executors=[...])`, pinapagana ang structured output sa pamamagitan ng `default_options={"response_format": ...}`, at gumagamit ng nakaiskrip na sagot upang tumakbo ang notebook nang walang bantay (walang naghihintay na `input()`).
- **Pag-configure ng environment** ([.env.example](../../.env.example)): pinalitan ang mga pangalan ng deployment ng modelo ng `gpt-5-mini`; idinagdag ang `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (routing ng Lesson 16) at ang dating nawawalang `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use ng Lesson 15).
- **Mga dependency** ([requirements.txt](../../requirements.txt)): itinakda ang bersyon ng `agent-framework`, `agent-framework-foundry`, at `agent-framework-openai` sa `~=1.10.0` upang magkaroon ng magkakatugma at napatunayang hanay (may mga eksperimental na pagbabagong hindi tugma sa 1.11.0 sa mga interface na ginagamit ng mga araling ito).

### Mga tala at alam na limitasyon

- **Napatunayan gamit ang live na Microsoft Foundry.** Pinatakbo ang mga Python notebook nang walang interface gamit ang `nbconvert` laban sa isang proyekto ng Microsoft Foundry na gumagamit ng `gpt-5-mini` (at `gpt-5-nano` para sa routing ng Lesson 16). Mag-deploy ng katumbas na mga modelong hindi idineklarang hindi na ginagamit sa sarili mong proyekto; kinukuha ng mga notebook ang pangalan ng deployment mula sa `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Nangangailangan pa rin ng dagdag na resource ang ilang aralin.** Kailangan ng Lesson 05 ang Azure AI Search; kailangan ng workflow ng Bing-grounding sa Lesson 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) ang Bing connection at mga hosted tool ng Microsoft Foundry Agent Service; kailangan ng Lesson 13 (Cognee) at Lesson 17 (Foundry Local) ang kani-kanilang runtime.

## [Inilabas] — 2026-07-13

Nagdaragdag ang release na ito ng dalawang bagong aralin na kumukumpleto sa saklaw ng deployment — pagpapalawak ng mga agent hanggang sa Microsoft Foundry at pagpapaliit sa iisang workstation — pati ng pipeline para sa smoke test, in-update na nabigasyon ng kurso, mga bagong kasanayan para sa mag-aaral, at na-update na branding.

### Idinagdag

- **Lesson 16 — Pag-deploy ng mga Nasusukat na Agent gamit ang Microsoft Foundry.** Bagong aralin [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) at runnable na notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) para bumuo ng production na agent para sa suporta sa customer (mga tool, RAG, memory, model routing, pag-cache ng tugon, pag-apruba ng tao, gate ng pagsusuri, at pagsubaybay sa OpenTelemetry), kasama ang mga Mermaid diagram ng development/deployment/runtime, pagsubok ng kaalaman, takdang-aralin, at hamon.
- **Lesson 17 — Paglikha ng mga Lokal na AI Agent gamit ang Foundry Local at Qwen.** Bagong aralin [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) at notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) para bumuo ng ganap na assistant sa engineering na tumatakbo sa device (function calling ng Qwen sa pamamagitan ng Foundry Local, mga tool sa file na naka-sandbox, lokal na RAG gamit ang Chroma, opsyonal na lokal na MCP), kasama ang mga diagram na local-only / local-RAG / tool-calling, pagsubok ng kaalaman, takdang-aralin, at hamon.
- **Pipeline para sa smoke test.** Bagong workflow na [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) kasama ang mga katalogo para sa bawat aralin sa ilalim ng [tests/](./tests/README.md) para sa mga nade-deploy na agent sa Lessons 01, 04, 05, at 16, at README index na nagmamapa sa bawat katalogo sa aralin at pangalan ng hosted-agent nito. Nagdagdag ang Lesson 16 ng seksyong "Pagpapatunay sa Na-deploy na Agent gamit ang mga Smoke Test"; nagdagdag naman ang Lessons 01/04/05 ng opsyonal na pagtukoy sa smoke test.
- **Mga kasanayan para sa mag-aaral.** Mga bagong Agent Skills sa ilalim ng `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (naglalaman ng gabay ng Lessons 16 at 17), at [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (kung paano patunayan ang mga sample ng notebook gamit ang live na setup ng Microsoft Foundry / Azure OpenAI).
- **Runner para sa pagpapatunay ng notebook.** Bagong [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) na nagpapatakbo ng bawat Python notebook nang walang interface gamit ang `nbconvert` at nagpapakita ng PASS/FAIL matrix (pati ang `results.json`). Awtomatiko nitong natutukoy ang root ng repo at Python, hindi isinasama bilang default ang mga notebook na hindi para sa kurso (`.venv`, `site-packages`, `translations`, mga asset ng template ng skill) at mga notebook na `.NET`, at sinusuportahan nito ang `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, at `-Python`.
- **Nabigasyon ng kurso.** Idinagdag ang mga link sa nakaraan/susunod na aralin para sa Lessons 11–15 (na dating nawawala) upang magkakaugnay ang buong kurso mula 00 → 18 sa magkabilang direksyon.
- **Mga bagong thumbnail.** Mga thumbnail ng aralin para sa Lessons 16 at 17, pati na ang in-update na social image ng repository [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (na nag-aanunsyo na ngayon sa dalawang bagong aralin at sa URL na `aka.ms/ai-agents-beginners`).
- **Mga dependency** ([requirements.txt](../../requirements.txt)): idinagdag ang `foundry-local-sdk` at `chromadb` para sa Lesson 17.

### Binago

- **Talahanayan ng aralin sa pangunahing [README.md](./README.md)**: naka-link na ngayon ang Lessons 16 at 17 sa nilalaman ng mga ito (dating "Malapit Na"); in-update ang larawan ng repository sa `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: idinagdag ang Lessons 16 at 17 sa gabay ng bawat aralin at mga landas sa pag-aaral, pati ang seksyong "Pagpapatunay sa mga Na-deploy na Agent gamit ang mga Smoke Test".
- **[AGENTS.md](./AGENTS.md)**: in-update ang bilang/paglalarawan ng mga aralin (00–18), nagdagdag ng seksyon sa pagpapatunay gamit ang smoke test, at nagdagdag ng mga halimbawa ng pagpapangalan ng sample para sa Lessons 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: nakaturo na ngayon ang "Nakaraang Aralin" sa Lesson 17 (dating Lesson 15), kaya nakumpleto ang pagkakaugnay-ugnay.
- **Istandardisa ang mga model reference sa mga modelong hindi pa deprecated.** Pinalitan ang lahat ng `gpt-4o` / `gpt-4o-mini` reference sa buong kurso (docs, `.env.example`, Python/.NET notebook at sample) ng `gpt-4.1-mini` — `gpt-4o` (lahat ng bersyon) ay ihihinto sa 2026. Ang halimbawa ng model routing sa Lesson 16 ay nagpapanatili ng paghahambing ng maliit at/malaki gamit ang `gpt-4.1-mini` (maliit) at `gpt-4.1` (malaki). Pinipili na ngayon ng mga Python notebook ang modelo mula sa mga environment variable (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) sa halip na direktang itakda ang pangalan ng modelo.

### Mga tala at kilalang limitasyon

- **Awtorisasyon para sa smoke test.** I-configure ang mga Azure OIDC secret (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) at italaga sa workload identity ang **Foundry Agent Consumer** sa bawat target na agent, o sa saklaw ng proyekto kapag maraming agent ang sinusubukan. Hindi kailangan ng workflow identity ang role na **Foundry User** ng developer. Tingnan ang [tests/README.md](./tests/README.md).
- **Lokal lamang ang Lesson 17.** Wala itong Foundry Responses endpoint, kaya hindi naaangkop ang smoke-test action; i-validate ito sa pamamagitan ng pagpapatakbo ng notebook sa iyong workstation.

## [Released] — 2026-07-06

Inililipat ng release na ito ang kurso sa **Azure OpenAI Responses API**, iniistandardisa ang pagpapangalan ng produkto sa **Microsoft Foundry** at sa **Microsoft Agent Framework (MAF)**, inihihinto ang GitHub Models, ina-update ang mga bersyon ng SDK, at nagdaragdag ng bagong nilalaman tungkol sa mga lokal na modelo at pagho-host ng iba pang framework sa Foundry.

### Idinagdag

- **Migration skill** — In-install ang [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (mula sa [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) sa ilalim ng `.agents/skills/`, kasama ang mga reference at scanner script nito.
- **Foundry Local (magpatakbo ng mga modelo sa device)** — Bagong seksyong "Alternative Provider: Foundry Local" sa [00-course-setup/README.md](./00-course-setup/README.md) na sumasaklaw sa pag-install ng (`winget` / `brew`), `foundry model run`, ang `foundry-local-sdk`, at pagkonekta ng `FoundryLocalManager` sa Microsoft Agent Framework sa pamamagitan ng `OpenAIChatClient`.
- **Pagho-host ng mga LangChain / LangGraph agent sa Microsoft Foundry** — Bagong seksyon sa [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) kasama ang isang sample na maaaring patakbuhin na [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) na gumagamit ng `langchain-azure-ai[hosting]` at `ResponsesHostServer` (ang `/responses` protocol), batay sa [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Bagong seksyong "Real-World Example: Microsoft Project Opal" sa [15-browser-use/README.md](./15-browser-use/README.md) na inilalarawan ang Opal bilang isang enterprise computer-use agent at iniuugnay ito sa mga konsepto ng kurso (human-in-the-loop, tiwala/seguridad, pagpaplano, Skills).
- **Ikalawang Python sample ng Lesson 02** — Idinagdag ang [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (tingnan ang "Binago" — inilipat mula sa dating Semantic Kernel notebook) at nilagyan ito ng link sa README ng lesson.
- **Mga Modelo at Provider** na seksyon ay idinagdag sa [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Binago

- **Chat Completions → Responses API (Python).** Ang mga sample na direktang tumatawag sa modelo ay inilipat mula sa Chat Completions patungo sa Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), gamit ang `OpenAI` client laban sa stable na Azure OpenAI `/openai/v1/` endpoint (walang `api_version`). Kabilang sa mga apektadong sample ang:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — ang buong walkthrough ng function-calling (ginawang flat ang tool schema ayon sa Responses format, ibinabalik ang mga resulta ng tool bilang `function_call_output`, `max_output_tokens`, atbp.).
- **GitHub Models → Azure OpenAI.** Deprecated na ang GitHub Models (ihihinto sa **Hulyo 2026**) at hindi nito sinusuportahan ang Responses API. Ang lahat ng code path ng GitHub Models ay na-convert sa Azure OpenAI / Microsoft Foundry sa mga Python at .NET sample:
  - Python: mga workflow notebook ng Lesson 08 (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + kasamang `.md` docs, at ang mga dotNET workflow notebook ng Lesson 08/`.md` (`01`–`03`) ay gumagamit na ngayon ng `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` kasama ang `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Ang dating `02-semantic-kernel.ipynb` ay muling isinulat upang gamitin ang Microsoft Agent Framework kasama ang Azure OpenAI (Responses API) at pinalitan ang pangalan ng `02-python-agent-framework-azure-openai.ipynb`.
- **Istandardisa sa `FoundryChatClient` + `as_agent`.** Ang README at notebook code na tumutukoy sa `AzureAIProjectAgentProvider` ay inistandardisa sa canonical na pattern na ginagamit ng Lesson 01 at ng sariling mga sample ng framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` kasama ang `provider.as_agent(...)`. Na-update sa mga README at notebook ng Lesson 02–14 (hal., memory ng Lesson 13, lahat ng notebook ng Lesson 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Pagpapangalan ng produkto.** Pinalitan ang mga pangalan sa buong nilalamang Ingles:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Hindi binago: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", at mga pangalan ng environment variable.)
- **Mga dependency** ([requirements.txt](../../requirements.txt)):
  - Itinakda sa partikular na bersyon ang `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Itinakda sa partikular na bersyon ang `openai>=1.108.1` (minimum para sa Responses API).
  - Inalis ang `azure-ai-inference` (ginamit lamang sa mga inilipat na sample ng GitHub Models).
- **Configuration ng environment** ([.env.example](../../.env.example)): inalis ang mga variable ng GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); idinagdag ang `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, at opsyonal na `AZURE_OPENAI_API_KEY`; binago ang pagpapangalan sa Microsoft Foundry.
- **Mga dokumento** — Na-update ang [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), at [STUDY_GUIDE.md](./STUDY_GUIDE.md) para sa mga nasa itaas (mga env var sa setup, snippet para sa pag-verify, gabay sa provider, pagpapangalan).

### Inalis

- Ang mga hakbang sa onboarding at environment variable ng GitHub Models mula sa mga setup doc (pinalitan ng Azure OpenAI / Microsoft Foundry).

### Seguridad / Privacy (paglilinis para sa pampublikong pagbabahagi)

- Nilinis ang mga execution output ng Jupyter notebook na naglantad ng totoong **Azure subscription ID**, resource group / mga pangalan ng resource, at Bing connection ID, pati ang mga **lokal na file path at username**, ng developer sa:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Na-verify na wala nang API key, token, subscription ID, o personal na path sa sinusubaybayang nilalamang Ingles (ang mga `GITHUB_TOKEN` reference na natitira ay ang GitHub Actions token sa mga workflow at ang GitHub MCP server PAT sa setup ng Lesson 11 — parehong lehitimo at walang kaugnayan sa GitHub Models).

### Mga tala at kilalang limitasyon

- **Hindi pinatakbo/hindi kinompile.** Mga sample na pang-edukasyon ang mga ito na na-update para sa kawastuhan ng API/pagpapangalan; hindi sila pinatakbo laban sa mga live na Azure resource, at hindi kinompile ang mga .NET sample sa environment na ito. I-validate laban sa sarili mong Microsoft Foundry / Azure OpenAI deployment.
- **Dapat suportahan ng model deployment ang Responses API.** Gumamit ng deployment gaya ng `gpt-4.1-mini`, `gpt-4.1`, o ng modelong `gpt-5.x` . Sinusuportahan ng mga mas lumang modelo ang pangunahing functionality ng Responses ngunit hindi ang lahat ng feature.
- **Bersyon ng agent framework.** Ang mga sample ay nakatuon sa pinakabagong MAF (`>=1.10.0`). Ang canonical na tawag sa paggawa ng agent ay `client.as_agent(...)`; na-validate ang mga API laban sa inilathalang docs ng framework at sa isang naka-install na build. Kung magtatakda ka ng ibang bersyon, tiyakin na available ang mga method (`as_agent` kumpara sa `create_agent`).
- **Lesson 08 workflow notebook 04** sinasadyang panatilihin ang `AzureAIAgentClient` (mula sa `agent-framework-azure-ai`) dahil gumagamit ito ng mga hosted tool ng Microsoft Foundry Agent Service (Bing grounding, code interpreter); nakabatay na ito sa Responses.
- **.NET default deployment.** Dalawang dotNET workflow sample ng Lesson 08 ang dating direktang nagtakda ng partikular na modelo; ginagamit na nila ngayon bilang default ang `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Kung umaasa ang isang sample sa multimodal/vision input, itakda ang `AZURE_OPENAI_DEPLOYMENT` sa isang angkop na modelo.
- **Foundry Local** ay nagbibigay ng OpenAI-compatible na **Chat Completions** endpoint at nilayon para sa lokal na development; gamitin ang Azure OpenAI / Microsoft Foundry para sa buong hanay ng mga feature ng Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->