# Talaan ng mga pagbabago

Nakadokumento sa file na ito ang lahat ng kapansin-pansing pagbabago sa **AI Agents for Beginners** na kurso.

## [Released] — 2026-12-07

### Idinagdag

- **Gabay sa pag-sign in sa Azure gamit ang personal na account** sa [Course Setup](./00-course-setup/README.md), kabilang ang pagpili ng tenant, opsyonal na pag-pin ng tenant, pag-access sa proyekto sa Foundry, pag-verify ng setup, at pag-troubleshoot ng authentication.
- **Mga halimbawang puwedeng patakbuhin para sa Foundry prompt agent at Copilot harness** sa Lesson 02, kasama ang gabay na naghahambing sa prompt, naka-host, at iba pang uri ng Microsoft agent.
- **Mga opsyonal na remote A2A dependency** sa [Lesson 11](./11-agentic-protocols/README.md), na inihiwalay sa default na pag-install ng kurso dahil ipinapakita ng workflow notebook nito ang pakikipagtulungan sa loob ng proseso.
- **Itinama ang kasabayang halimbawa ng paglalakbay sa Lesson 08** upang gumana nang hiwalay ang planner, malagyan ng label na executor ID ang bawat sagot na ini-stream, at umayon ang gabay sa fan-out graph ng notebook at ipaliwanag kung kailan gagamit ng sunod-sunod na dependency.

### Binago

- **In-update ang pangkalahatang-ideya ng kurso at gabay sa pag-aaral** sa pangunahing README at [Study Guide](./STUDY_GUIDE.md), nilinaw ang mga opsyon para sa Foundry, direktang Azure OpenAI, at lokal na provider at nagdagdag ng mga link sa mga prerequisite ng aralin.
- **Ginawang pare-pareho ang authentication para sa mga notebook ng Python Agent Framework na gumagamit ng Foundry** sa mga kredensyal ng Azure CLI, na may opsyonal na pagtukoy ng tenant at mga paunang pagsusuring nagbibigay ng kapaki-pakinabang na gabay. Walang kasamang aktibong setting o kredensyal ng Azure.
- **In-update ang mga default na pin ng dependency ng SDK** at hiwalay na idinokumento ang opsyonal na A2A adapter at SDK sa `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Inilipat sa MCP SDK 2.x ang MCP server ng Lesson 11 `MCPServer` API**, at in-update ang direktang client nito para sa `streamable_http_client`, at inihiwalay ang hanay ng dependency ng MCP 1.x ng Chainlit demo. Ipinakikita ng protocol sample ang progress at elicitation nang hindi gumagamit ng mga hindi na ginagamit na notification para sa sampling o pag-log na sinisimulan ng server.
- **Itinama ang gabay sa pahintulot ng smoke test** upang gamitin ang Foundry Agent Consumer para sa workload identity sa halip na ang papel na Foundry User ng developer.

### Pagpapatunay at mga limitasyon

- Matagumpay na naresolba ang mga kasalukuyang dependency set sa root at nakahiwalay na Chainlit gamit ang `pip install --dry-run`; kinumpirma ng mga index ng na-publish na package na napapanahon ang mga naka-pin na bersyon ng Agent Framework, Azure, at MCP.
- Pumasa ang anim na pagsubok sa MCP event store. Sa loopback integration run gamit ang MCP SDK 2.3.0, nailista ang mga tool, tinanggap ang elicitation, napagana ang lahat ng tatlong tool ng server, at natanggap ang mga callback ng progress; pumasa rin ang kasabayang graph ng paglalakbay sa Agent Framework Core 1.26.0 gamit ang mga lokal na test agent.
- Saklaw ng naunang live na pagpapatunay ang sampung pangunahing Python Agent Framework notebook at ang mga halimbawa ng prompt agent at harness sa Lesson 02, at pumasa ang limang nakatuong pagsubok sa authentication. Nauna ito sa kasalukuyang pag-update ng dependency at hindi nito pinatutunayang pumapasa ang lahat ng notebook gamit ang mga kasalukuyang pin.
- Pumasa sa mga pagsusuri ng dependency at lokal na pagbuo ng client ang pares ng opsyonal na A2A package. Hindi sinubukan ang interoperability ng remote A2A.
- Hindi sinubukan nang live ang pag-sign in gamit ang personal na account, pagpapatakbo ng naka-host na Foundry, pagpapatakbo ng notebook na gumagamit ng Azure, workflow ng koneksyon sa Bing sa Lesson 08, at pag-deploy ng naka-host na agent; sinubukan ang workflow ng Lesson 08 gamit ang mga lokal na test agent.
- Walang idinagdag na aktibong setting o kredensyal ng proyekto, at hindi binago ang mga translation file.

## [Released] — 2026-12-02

### Idinagdag

- **Pangkalahatang-ideya ng mga uri ng Microsoft agent** sa [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): mga talahanayan ng paghahambing para sa mga declarative agent ng Microsoft 365 Copilot,/mga custom engine agent, at mga prompt, voice-based prompt, at naka-host na agent ng Microsoft Foundry; ang runtime ng Microsoft Copilot harness (na nasa preview) na gabay; gabay sa pagpili at tatlong tanong para sa pagsusuri ng kaalaman.
- **Mga cross-link** mula [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), at [Lesson 16](./16-deploying-scalable-agents/README.md), kasama ang mga link sa context engineering at memory sa Lessons 12 at 13.

### Binago

- **ang gabay sa serbisyo ng Lesson 02** at ginagamit na nito ang Microsoft Foundry Agent Service (na dating Azure AI Agent Service), inaalis ang pangkalahatang pahayag na nasa public preview ito, pinag-iiba ang V2 stack ng kurso sa mga halimbawang legacy na thread/run SDK, at nagli-link sa kasalukuyang dokumentasyon.
- **Ang gabay sa pagho-host ng Lesson 16** ay pinag-iiba na ngayon ang orchestration na pinamamahalaan ng may-ari sa naka-host na agent at ang orchestration na pinamamahalaan ng Foundry sa prompt agent. Hindi inirerekomenda ang preview ng Microsoft Copilot harness para sa mga production workload.
- **Kabilang sa mga pagwawasto batay sa kasalukuyang source** ang Work IQ Dev Tools bilang inirerekomendang pro-code na opsyon para sa mga sinusuportahang sitwasyon ng declarative agent sa Microsoft 365 at ang opsyon ng Copilot Studio na gumawa ng agent na pinapagana ng harness mula sa agent na gumagamit ng karaniwang harness.

### Mga tala at kilalang limitasyon

- Ang mga declarative workflow ng Foundry (na nasa preview ay) itinigil noong **1 Disyembre 2026**; itinuturo ng pangkalahatang-ideya ang code-based orchestration ng Microsoft Agent Framework at ang gabay sa paglipat.
- Sinuri ang mga source noong **2 Disyembre 2026**. Hindi binago ang mga sample ng code, notebook, dependency, at CI. Ipinauubaya sa Co-op Translator ang mga pagsasalin at isinaling larawan pagkatapos ng merge.

## [Released] — 2026-07-14

Inililipat ng release na ito ang kurso palayo sa dalawang bagong hindi na inirerekomendang modelo, inililipat ang natitirang mga notebook ng aralin sa stable na Microsoft Agent Framework API, at pinatutunayan ang mga Python notebook laban sa live na deployment ng Microsoft Foundry.

### Binago

- **Inalis ang mga hindi na inirerekomendang modelo (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Parehong `gpt-4.1` at `gpt-4.1-mini` ay hindi na inirerekomenda ngayon (petsa ng nakatakdang pagretiro na inilathala **14 Oktubre 2026**). Pinalitan ang bawat pagbanggit sa kurso (docs, `.env.example`, Python/at mga .NET notebook at sample) ng hindi pa inaalis sa rekomendasyon na `gpt-5-mini`. Pinananatili ng halimbawa ng pagruruta ng modelo sa Lesson 16 ang maliit at/malaking paghahambing gamit ang `gpt-5-nano` (maliit) at `gpt-5-mini` (malaki). Sadyang hindi binago ang mga naka-vendor na third-party file ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), makasaysayang teksto ng GitHub Models, at `azure-openai-to-responses` mga tala ng kakayahan ng skill.
- **Inilipat sa stable na API ang handoff notebook ng Lesson 14.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) at gumagamit na ito ng `agent_framework.orchestrations.HandoffBuilder` para sa streaming na nakabatay sa `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`, at `FoundryChatClient` (na pumapalit sa inalis na mga `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` simbolo bago ang bersyon 1.0).
- **Inilipat sa stable na API ang human-in-the-loop notebook ng Lesson 14.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) at nagpa-pause na ito sa pamamagitan ng `ctx.request_info(...)` + `@response_handler` (na pumapalit sa inalis na `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bumubuo gamit ang `WorkflowBuilder(start_executor=..., output_executors=[...])`, pinapadaloy ang structured output sa pamamagitan ng `default_options={"response_format": ...}`, at gumagamit ng naka-script na sagot upang tumakbo ang notebook nang walang bantay (nang walang paghihintay `input()`).
- **Pag-configure ng kapaligiran** ([.env.example](../../.env.example)): pinalitan ang mga pangalan ng deployment ng modelo ng `gpt-5-mini`; idinagdag ang `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (pagruruta ng Lesson 16) at ang dating nawawalang `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use ng Lesson 15).
- **Mga dependency** ([requirements.txt](../../requirements.txt)): na-pin ang `agent-framework`, `agent-framework-foundry`, at `agent-framework-openai` sa `~=1.10.0` upang makabuo ng magkakatugma at napatunayang hanay (naglalaman ang 1.11.0 ng mga eksperimental at hindi tugmang pagbabago sa mga surface na ginagamit ng mga araling ito).

### Mga tala at kilalang limitasyon

- **Napatunayan gamit ang live na Microsoft Foundry.** Pinatakbo ang mga Python notebook nang walang UI gamit ang `nbconvert` laban sa isang proyekto sa Microsoft Foundry na gumagamit ng `gpt-5-mini` (at `gpt-5-nano` para sa pagruruta ng Lesson 16). Mag-deploy ng katumbas na mga modelong hindi na inalis sa rekomendasyon sa sarili mong proyekto; kinukuha ng mga notebook ang pangalan ng deployment mula sa `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **May ilang araling nangangailangan pa rin ng mga karagdagang resource.** Kailangan ng Lesson 05 ang Azure AI Search; ang workflow ng Bing grounding sa Lesson 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) ay nangangailangan ng koneksyon sa Bing at mga naka-host na tool ng Microsoft Foundry Agent Service; kailangan naman ng Lesson 13 ang (Cognee) at ng Lesson 17 ang (Foundry Local) at sarili nilang runtime.

## [Released] — 2026-07-13

Nagdaragdag ang release na ito ng dalawang bagong aralin na kumukumpleto sa saklaw ng deployment — palakihin ang mga agent gamit ang Microsoft Foundry at patakbuhin ang mga ito sa iisang workstation — kasama ang pipeline ng smoke test, inayos na nabigasyon ng kurso, mga bagong kasanayan ng mag-aaral, at na-update na branding.

### Idinagdag

- **Lesson 16 — Pag-deploy ng mga Nasusukat na Agent gamit ang Microsoft Foundry.** Bagong aralin [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) at notebook na puwedeng patakbuhin [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) na bumubuo ng production na agent para sa suporta sa customer (mga tool, RAG, memory, pagruruta ng modelo, pag-cache ng tugon, pag-apruba ng tao, gate ng pagsusuri, at pagsubaybay sa OpenTelemetry), kasama ang mga diagram ng Mermaid para sa development/deployment/at runtime, pagsusuri ng kaalaman, takdang-aralin, at hamon.
- **Lesson 17 — Paglikha ng mga Lokal na AI Agent gamit ang Foundry Local at Qwen.** Bagong aralin [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) at notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) na bumubuo ng engineering assistant na ganap na tumatakbo sa device (function calling ng Qwen sa pamamagitan ng Foundry Local, mga sandboxed na file tool, lokal na RAG gamit ang Chroma, at opsyonal na lokal na MCP), kasama ang mga diagram para sa lokal lang na / lokal na RAG / pagtawag ng tool, pagsusuri ng kaalaman, takdang-aralin, at hamon.
- **Pipeline ng smoke test.** Bago [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) kasama ang mga katalogo para sa bawat aralin sa ilalim ng [tests/](./tests/README.md) para sa mga nade-deploy na agent sa Lessons 01, 04, 05, at 16, at isang index README na nag-uugnay sa bawat katalogo sa aralin at pangalan ng naka-host na agent nito. Nagkaroon ang Lesson 16 ng seksyong "Pagpapatunay sa Na-deploy na Agent gamit ang mga Smoke Test"; nagkaroon naman ang Lessons 01/04/at 05 ng opsyonal na pagtukoy sa smoke test.
- **Mga kasanayan ng mag-aaral.** Mga bagong Agent Skill sa ilalim ng `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (na naglalaman ng gabay para sa Lessons 16 at 17), at [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (kung paano patunayan ang mga sample ng notebook laban sa live na Microsoft Foundry / at setup ng Azure OpenAI).
- **Runner ng pagpapatunay ng notebook.** Bago [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) na nagpapatakbo ng bawat Python notebook nang walang UI gamit ang `nbconvert` at nagpi-print ng talahanayan ng PASS/at FAIL (kasama ang `results.json`). Awtomatiko nitong nakikita ang root ng repo at Python, at hindi isinasama ang mga notebook na hindi para sa kurso (`.venv`, `site-packages`, `translations`, mga asset ng template ng skill) at `.NET` mga notebook bilang default, at sumusuporta sa `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, at `-Python`.
- **Nabigasyon ng kurso.** Idinagdag ang mga link na Nakaraan/at Susunod na aralin para sa Lessons 11–15 (na dating nawawala) upang magkakaugnay ang buong kurso mula 00 → 18 sa magkabilang direksiyon.
- **Mga bagong thumbnail.** Mga thumbnail ng aralin para sa Lessons 16 at 17, pati na ang na-update na panlipunang larawan ng repository [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (na nagtatampok ngayon sa dalawang bagong aralin at sa `aka.ms/ai-agents-beginners` URL).
- **Mga dependency** ([requirements.txt](../../requirements.txt)): idinagdag ang `foundry-local-sdk` at `chromadb` para sa Lesson 17.

### Binago

- **Pangunahing [README.md](./README.md)** talahanayan ng aralin: nagli-link na ngayon ang Lessons 16 at 17 sa nilalaman ng mga ito (na dating may markang "Malapit nang ilabas"); in-update ang larawan ng repository sa `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: idinagdag ang Lessons 16 at 17 sa gabay na naglalarawan sa bawat aralin at sa mga landas ng pag-aaral, pati ang seksyong "Pagpapatunay sa mga Na-deploy na Agent gamit ang mga Smoke Test".
- **[AGENTS.md](./AGENTS.md)**: in-update ang bilang ng mga aralin/paglalarawan (00–18), nagdagdag ng seksyon para sa pagpapatunay gamit ang smoke test, at nagdagdag ng mga halimbawa ng pagpapangalan ng sample para sa Lesson 16/at 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Itinuturo na ngayon ng "Nakaraang Aralin" ang Lesson 17 (dating Lesson 15), kaya nabuo ang magkakaugnay na hanay.
- **Isinapamantayan ang mga pagtukoy sa modelo para sa mga modelong hindi hindi na ginagamit.** Pinalitan ang lahat ng `gpt-4o` / `gpt-4o-mini` pagtukoy sa buong kurso (dokumento, `.env.example`, Python/mga notebook at sample ng .NET) ng `gpt-4.1-mini` — `gpt-4o` (lahat ng bersyon) ay ihihinto sa 2026. Pinananatili ng halimbawa ng pagruruta ng modelo sa Aralin 16 ang maliit na/malaking paghahambing gamit ang `gpt-4.1-mini` (maliit) at `gpt-4.1` (malaki). Pinipili na ngayon ng mga Python notebook ang modelo mula sa mga variable ng kapaligiran (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) sa halip na direktang ilagay sa code ang pangalan ng modelo.

### Mga tala at kilalang limitasyon

- **Pagsubok sa awtorisasyon.** I-configure ang mga lihim ng Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) at italaga ang workload identity **Foundry Agent Consumer** sa bawat target na agent, o sa saklaw ng proyekto kapag sumusubok ng maraming agent. Hindi kailangan ng identity ng workflow ang tungkuling **Foundry User** . Tingnan ang [README ng/mga pagsubok](./tests/README.md).
- **Aralin 17 ay para lang sa lokal na paggamit.** Wala itong Foundry Responses endpoint, kaya hindi naaangkop ang aksiyon sa pagsubok; patunayan ito sa pamamagitan ng pagpapatakbo ng notebook sa iyong workstation.

## [Released] — 2026-07-06

Iniaangkop ng release na ito ang kurso sa **Azure OpenAI Responses API**, isinapamantayan ang pagpapangalan sa produkto bilang **Microsoft Foundry** at sa **Microsoft Agent Framework (MAF)**, itinigil ang GitHub Models, ina-update ang mga bersiyon ng SDK, at nagdaragdag ng bagong nilalaman tungkol sa mga lokal na modelo at pagho-host ng iba pang framework sa Foundry.

### Idinagdag

- **Kasanayan sa paglilipat** — Na-install ang [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (mula sa [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) sa `.agents/skills/`, kasama ang mga reference at script nito para sa pag-scan.
- **Foundry Local (magpatakbo ng mga modelo sa device)** — Bagong seksyong "Alternatibong Provider: Foundry Local" sa [00-course-setup/README.md](./00-course-setup/README.md) na sumasaklaw sa pag-install (`winget` / `brew`), `foundry model run`, sa `foundry-local-sdk`, at sa pagkonekta `FoundryLocalManager` sa Microsoft Agent Framework sa pamamagitan ng `OpenAIChatClient`.
- **Pagho-host ng LangChain / mga ahenteng LangGraph sa Microsoft Foundry** — Bagong seksyon sa [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) kasama ang isang maisasagawang sample [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) na gumagamit ng `langchain-azure-ai[hosting]` at ng `ResponsesHostServer` (sa `/responses` protocol), batay sa [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Bagong seksyong "Halimbawa sa Tunay na Mundo: Microsoft Project Opal" sa [15-browser-use/README.md](./15-browser-use/README.md) na naglalarawan sa Opal bilang agent para sa paggamit ng computer sa enterprise at nag-uugnay rito sa mga konsepto ng kurso (tao-sa-loop, tiwala/seguridad, pagpaplano, Skills).
- **Ikalawang Python sample para sa Aralin 02** — Idinagdag ang [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (tingnan ang “Binago” — inilipat mula sa dating Semantic Kernel notebook) at iniugnay ito sa README ng aralin.
- **Mga Modelo at Provider** idinagdag ang seksyon sa [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Binago

- **Chat Completions → Responses API (Python).** Inilipat mula sa Chat Completions patungo sa Responses API ang mga sample na direktang tumawag sa modelo (`client.responses.create(input=..., store=False)`, `resp.output_text`), gamit ang `OpenAI` client laban sa stable na Azure OpenAI `/openai/v1/` endpoint (hindi `api_version`). Kabilang sa mga naapektuhang sample ang:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — ang kumpletong gabay sa pagtawag ng function (ginawang patag ang schema ng tool ayon sa format ng Responses, ibinalik ang mga resulta ng tool bilang `function_call_output`, `max_output_tokens`, at iba pa.).
- **GitHub Models → Azure OpenAI.** Hindi na ginagamit ang GitHub Models (na ihihinto sa **Hulyo 2026**) at hindi nito sinusuportahan ang Responses API. Ginawang Azure OpenAI ang lahat ng code path ng GitHub Models / Microsoft Foundry sa mga Python at .NET sample:
  - Python: mga workflow notebook sa Aralin 08 (`01`–`03`), Aralin 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + kasamang `.md` dokumentasyon, at mga dotNET workflow notebook sa Aralin 08/`.md` (`01`–`03`) ay gumagamit na ngayon ng `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` kasama ang `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Ang dating `02-semantic-kernel.ipynb` ay muling isinulat upang gamitin ang Microsoft Agent Framework kasama ang Azure OpenAI (Responses API) at pinalitan ang pangalan nito bilang `02-python-agent-framework-azure-openai.ipynb`.
- **Isinapamantayan ang paggamit ng `FoundryChatClient` + `as_agent`.** mga README at code ng notebook na tumukoy sa `AzureAIProjectAgentProvider` upang umayon sa kanonikong padron na ginamit sa Aralin 01 at sa mga sariling sample ng framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` kasama ang `provider.as_agent(...)`. In-update sa mga README at notebook ng Aralin 02–14 (hal., memorya sa Aralin 13, lahat ng notebook sa Aralin 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Pagpapangalan sa produkto.** Pinalitan ang mga pangalan sa buong nilalamang Ingles:
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Hindi binago: “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference”, at mga pangalan ng variable ng kapaligiran.)
- **Mga dependency** ([requirements.txt](../../requirements.txt)):
  - Itinakda ang eksaktong bersiyon ng `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Itinakda ang eksaktong bersiyon ng `openai>=1.108.1` (minimum na kinakailangan para sa Responses API).
  - Inalis ang `azure-ai-inference` (ginamit lamang ito ng mga inilipat na sample ng GitHub Models).
- **Pag-configure ng kapaligiran** ([.env.example](../../.env.example)): inalis ang mga variable ng GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); idinagdag ang `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, at opsyonal na `AZURE_OPENAI_API_KEY`; ini-update ang pagpapangalan bilang Microsoft Foundry.
- **Dokumentasyon** — In-update ang [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), at [STUDY_GUIDE.md](./STUDY_GUIDE.md) para sa mga nabanggit (variable ng kapaligiran para sa setup, snippet para sa pag-verify, gabay sa provider, pagpapangalan).

### Inalis

- ang mga hakbang sa pagsisimula sa GitHub Models at mga variable ng kapaligiran mula sa dokumentasyon ng setup (pinalitan ng Azure OpenAI / Microsoft Foundry).

### Seguridad / Pagkapribado (paglilinis sa pampublikong pagbabahagi)

- Inalis ang mga output ng pagpapatakbo sa mga Jupyter notebook na naglantad ng totoong **Azure subscription ID**, mga pangalan ng resource group / mga pangalan ng resource, at Bing connection ID, pati na ang mga **lokal na path ng file at username ng developer**, sa:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Tiniyak na wala nang API key, token, subscription ID, o personal na path sa sinusubaybayang nilalamang Ingles (ang `GITHUB_TOKEN` mga natitirang pagtukoy ay ang GitHub Actions token sa mga workflow at ang PAT ng GitHub MCP server sa setup ng Aralin 11 — kapwa lehitimo at walang kaugnayan sa GitHub Models).

### Mga tala at kilalang limitasyon

- **Hindi pinatakbo/o pinagsama-sama.** Mga halimbawang pang-edukasyon ang mga ito na in-update para sa kawastuhan ng API/at pagpapangalan; hindi sinubukan ang mga ito gamit ang aktibong Azure resource, at hindi pinagsama-sama ang mga .NET sample sa kapaligirang ito. Patunayan ang mga ito gamit ang sarili mong Microsoft Foundry / Azure OpenAI deployment.
- **Dapat suportahan ng deployment ng modelo ang Responses API.** Gumamit ng deployment gaya ng `gpt-4.1-mini`, `gpt-4.1`, o ng `gpt-5.x` modelo. Sinusuportahan ng mga mas lumang modelo ang mga pangunahing kakayahan ng Responses ngunit hindi ang lahat ng feature.
- **Bersiyon ng agent framework.** Nakatuon ang mga sample sa pinakabagong MAF (`>=1.10.0`). Ang kanonikong tawag sa paggawa ng agent ay `client.as_agent(...)`; pinatunayan ang mga API gamit ang inilathalang dokumentasyon ng framework at isang naka-install na build. Kung magtatakda ka ng ibang bersiyon, tiyaking available ang mga method (`as_agent` kumpara sa `create_agent`).
- **Workflow notebook 04 ng Aralin 08** sadyang pinananatili ang `AzureAIAgentClient` (mula sa `agent-framework-azure-ai`) dahil gumagamit ito ng mga naka-host na tool ng Microsoft Foundry Agent Service (Bing grounding, code interpreter); nakabatay na ito sa Responses.
- **.Default na deployment ng .NET.** Dati ay may partikular na modelong direktang inilagay sa code sa dalawang dotNET workflow sample ng Aralin 08; default na silang gumagamit ng `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Kung umaasa ang isang sample sa multimodal na/input ng vision, itakda ang `AZURE_OPENAI_DEPLOYMENT` sa angkop na modelo.
- **Foundry Local** nagbibigay ng endpoint na tugma sa OpenAI **Chat Completions** at nilayon ito para sa lokal na development; gamitin ang Azure OpenAI / Microsoft Foundry para sa buong hanay ng feature ng Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->