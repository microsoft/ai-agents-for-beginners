# AI Agents para sa mga Baguhan - Gabay sa Pag-aaral

Gamitin ang gabay na ito bilang praktikal na kasama habang tinatahak mo ang kurso. Hindi ito
kapalit ng mga aralin. Tinutulungan ka nitong magpasya kung saan magsisimula, kung ano ang
hahanapin sa bawat aralin, at kung paano pag-uugnayin ang mga ideya upang makabuo ng maliit na gumaganang
demo ng agent.

Kung ngayon ka pa lang nagsisimula, gawing simple muna:

1. Basahin ang [Setup ng Kurso](./00-course-setup/README.md).
2. Kumpletuhin ang Mga Aralin 01-06 nang sunod-sunod.
3. Mag-isip ng isang maliit na ideya para sa demo habang nag-aaral ka.
4. Pagkatapos ng bawat aralin, itanong: "Ano na ang kayang gawin ng agent ko na hindi nito kayang gawin
   noon?"

## Isang Simpleng Demo na Isaisip

Isang magandang paraan para matuto tungkol sa mga agent ang sundan ang isang ideya para sa demo sa buong kurso.

Halimbawang demo: **isang agent na tumutulong sa kurso**.

Itinanong ng user:

> "Gusto kong matutunan kung paano gumagamit ng mga tool ang mga agent. Hanapin ang mga angkop na aralin, ibuod kung ano
> ang dapat kong basahin muna, at bigyan ako ng isang maikling gawain para makapagsanay."

Makakasagot ang isang karaniwang chatbot batay sa alam na nito. Mas marami pang magagawa ang isang agent:

1. **Magbasa o maghanap sa mga file ng kurso** upang mahanap ang mga angkop na aralin.
2. **Gumamit ng mga tool** upang kunin ang mga link sa aralin, halimbawa, o karagdagang materyal.
3. **Magplano** ng maikling landas sa pag-aaral sa halip na magbigay ng isang mahabang sagot.
4. **Gumamit ng konteksto** mula sa kasalukuyang pag-uusap upang manatiling nakatuon sa
   layunin ng nag-aaral.
5. **Tandaan ang mga kapaki-pakinabang na kagustuhan** kung sinusuportahan ng application ang memory.
6. **Magpakita ng mga trace, citation, o log** upang maunawaan ng user ang nangyari.
7. **Maglapat ng mga guardrail** bago gumawa ng mga mapanganib na aksyon o gumamit ng sensitibong data.

Habang pinag-aaralan mo ang bawat aralin, balikan ang demo na ito at itanong: anong bagong kakayahan
ang maidaragdag ng araling ito?

## Ang Layunin Mong Buuin

Sa pagtatapos ng kurso, dapat ay kaya mo nang ipaliwanag at bumuo ng mga agent system
na pinagsasama ang mga bahaging ito:

| Bahagi | Kahulugan sa payak na pananalita | Sa demo |
|------|------------------------|-------------|
| Model | Ang reasoning engine na nagbibigay-kahulugan sa kahilingan ng user | Nauunawaang gusto ng nag-aaral ng mga aralin tungkol sa paggamit ng tool |
| Mga tool | Mga function, API, file, browser, o serbisyong magagamit ng agent | Naghahanap sa repo o kumukuha ng nilalaman ng aralin |
| Kaalaman | Mga dokumento o data na pinagbabatayan ng sagot | Mga README file ng kurso at materyal ng aralin |
| Konteksto | Impormasyong kasama sa susunod na model call | Ang layunin ng user at ang mga resulta ng tool |
| Memory | Impormasyong naka-save para magamit sa ibang pagkakataon | Mas gusto ng nag-aaral ang mga praktikal na halimbawa sa Python |
| Pagpaplano | Paghahati ng mas malaking layunin sa mas maliliit na hakbang | Maghanap ng mga aralin, ibuod ang mga ito, magmungkahi ng pagsasanay |
| Orchestration | Pagpapadaloy ng trabaho sa mga tool, hakbang, o agent | Tumatawag ang isang planner sa search tool, pagkatapos ay sa summarizer |
| Tiwala | Kaligtasan, seguridad, pagsusuri, at observability | Itinatala ang mga tool call at nagtatanong bago ang mga aksyong malaki ang epekto |

## Mga Model, Provider, at Pag-sign in

Karamihan sa mga halimbawa ng Python sa cloud ay gumagamit ng **Microsoft Agent Framework (MAF)** kasama ang
`FoundryChatClient` at isang model deployment sa isang **Microsoft Foundry** project.
Tumatakbo ang code at mga tool ng agent sa iyong application o notebook kernel; ang pagtawag sa
`as_agent()` ay hindi lumilikha ng naka-save na Foundry agent. Direktang tumatawag ang ilang aralin sa Azure
OpenAI sa pamamagitan ng Responses API, habang lokal na tumatakbo ang Aralin 17 gamit ang
Foundry Local. Sundin ang mga kinakailangan ng bawat aralin at ang [Setup ng Kurso](./00-course-setup/README.md).

Para sa Foundry, mag-sign in gamit ang `az login` sa parehong environment ng iyong Jupyter
kernel. Sinusuportahan ang personal na Microsoft account na may Azure subscription;
hindi mo kailangan ng work o school account o ng bagong tenant. Ang Foundry project
ay dapat nasa napiling tenant at subscription, at kailangan ng naka-sign in na user
ng role na **Foundry User** sa project (dating **Azure AI User**) o katumbas na mga pahintulot sa data plane
nito. Ipinapaliwanag sa Setup ng Kurso ang pagpili ng tenant, opsyonal na
`AZURE_TENANT_ID`, pagtatalaga ng role, at pag-verify ng setup.

Naka-pin ang mga pangunahing SDK dependency ng kurso sa [`requirements.txt`](../../requirements.txt).
May magkakahiwalay na kinakailangan ang ilang aralin. Halimbawa, ang workflow ng Aralin 11
ay nagpapakita ng in-process na pakikipagtulungan at hindi nangangailangan ng A2A SDK; i-install
ang hiwalay na naka-pin na [opsyonal na mga kinakailangan para sa A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
kapag kumokonekta lamang sa isang remote na A2A agent.

Pumili ng provider batay sa aralin at sa iyong environment:

- **Microsoft Foundry** — ang pangunahing cloud path para sa mga agent-framework notebook.
- **Azure OpenAI** — direktang ginagamit ng mga partikular na sample; ang mga setting ng endpoint at deployment nito
  ay hiwalay sa mga setting ng Foundry project.
- **Foundry Local** — nagpapatakbo ng mga model sa device sa pamamagitan ng OpenAI-compatible na API,
  nang walang cloud project. Tingnan ang [Setup ng Kurso](./00-course-setup/README.md).
- **MiniMax** — isang opsyonal na OpenAI-compatible na provider para sa mga piling sample.

Hindi na gumagamit ang mga sample ng kurso ng GitHub Models, na itinigil noong Hulyo 2026 at
hindi sumusuporta sa Responses API. Maaaring binabanggit pa rin sa mga lumang release note
ang paglipat.

Upang ihambing ang **Foundry prompt agents**, **hosted agents**, at ang opsyonal na
**Microsoft Copilot harness** runtime, magsimula sa [pangkalahatang-ideya ng mga uri ng agent
sa Aralin 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Ang harness ay isang opsyon sa runtime para sa prompt agent, hindi isang hiwalay na uri ng agent;
nananatili itong preview at hindi inirerekomenda para sa mga production workload.

## Piliin ang Iyong Landas sa Pag-aaral

Maaari mong kunin ang buong kurso nang sunod-sunod, o pumili ng landas batay sa gusto mong
buuin.

| Kung ang layunin mo ay... | Magsimula sa | Pagkatapos ay pag-aralan ang |
|-----------------------|------------|------------|
| Maunawaan kung ano ang mga agent | 01, 02, 03 | 04, 05, 06 |
| Bumuo ng agent na gumagamit ng mga tool | 04 | 05, 07, 14 |
| Bumuo ng agent na nakabatay sa RAG | 05 | 04, 06, 12 |
| Magdisenyo ng mga workflow na may maraming hakbang | 07 | 08, 09, 14 |
| Maunawaan ang mga multi-agent system | 08 | 07, 09, 11 |
| Ihanda ang mga agent para sa production | 06, 10 | 12, 13, 16, 18 |
| Mag-deploy at mag-scale ng mga agent sa Foundry | 10, 16 | 06, 13, 18 |
| Bumuo ng mga lokal na agent / agent na idinisenyo munang gumana offline | 17 | 04, 05, 11 |
| Tuklasin ang mga protocol at browser automation | 11, 15 | 10, 18 |

Tip: kung bago ka sa mga agent, huwag laktawan ang Mga Aralin 01-06. Ibinibigay ng mga ito ang
mga terminong kakailanganin mo sa natitirang bahagi ng kurso.

## Gabay sa Bawat Aralin

| Aralin | Matututuhan mo | Subukan ito pagkatapos ng aralin |
|--------|----------------|---------------------------|
| [01 - Panimula sa AI Agents](./01-intro-to-ai-agents/README.md) | Kung ano ang pinagkaiba ng agent sa isang simpleng chatbot. | Ipaliwanag ang ideya mo para sa demo bilang isang agent, hindi lang isang chat app. |
| [02 - Mga Agentic Framework](./02-explore-agentic-frameworks/README.md) | Kung paano nakakatulong ang mga framework sa mga model, tool, state, at workflow, at ang mga pagkakaiba ng mga uri ng Microsoft agent. | Piliin kung kailangan ng demo mo ng in-process agent, naka-save na prompt agent, preview harness runtime, o hosted agent. |
| [03 - Mga Agentic Design Pattern](./03-agentic-design-patterns/README.md) | Mga karaniwang pattern para sa pagdidisenyo ng asal ng agent. | Ibalangkas ang paglalakbay ng user bago magsulat ng code. |
| [04 - Paggamit ng Tool](./04-tool-use/README.md) | Kung paano tumatawag ang mga agent sa mga tool upang kumuha ng data o magsagawa ng aksyon. | Tukuyin ang isang tool na kakailanganin ng agent sa demo mo. |
| [05 - Agentic RAG](./05-agentic-rag/README.md) | Kung paano ibinabatay ng retrieval ang mga sagot ng agent sa mga dokumento o data. | Pagpasyahan kung anong mapagkukunan ng kaalaman ang dapat hanapin sa demo mo. |
| [06 - Mga Mapagkakatiwalaang Agent](./06-building-trustworthy-agents/README.md) | Kung paano magdagdag ng mga guardrail, pangangasiwa, at mas ligtas na pag-uugali. | Magdagdag ng isang tuntunin kung kailan dapat munang magtanong ang agent sa user. |
| [07 - Disenyo ng Pagpaplano](./07-planning-design/README.md) | Kung paano hinahati ng mga agent ang mas malalaking layunin sa mas maliliit na hakbang. | Sumulat ng tatlong hakbang na plano para sa kahilingan sa demo mo. |
| [08 - Multi-Agent na Disenyo](./08-multi-agent/README.md) | Kung paano pinag-uugnay ng mga sequential dependency at concurrent fan-out/fan-in workflow ang mga espesyal na agent. | Pagpasyahan kung makakapagtrabaho nang magkakahiwalay ang mga agent o kung kailangang matanggap ng isa ang output ng iba. |
| [09 - Metacognition](./09-metacognition/README.md) | Kung paano masusuri at mapapabuti ng mga agent ang sarili nilang output. | Magdagdag ng huling sariling pagsusuri bago sumagot ang agent. |
| [10 - AI Agents sa Production](./10-ai-agents-production/README.md) | Ano ang nagbabago kapag lumipat ang isang agent mula sa demo patungong production. | Ilista ang mga susubaybayan mo: kalidad, gastos, latency, at mga pagkabigo. |
| [11 - Mga Agentic Protocol](./11-agentic-protocols/README.md) | Kung paano ikinokonekta ng MCP, A2A, at NLWeb ang mga agent sa mga tool, data, at iba pang agent. Ginagamit ng mga halimbawa ng MCP ang kasalukuyang 2.x Python SDK; in-process ang workflow ng notebook, at opsyonal ang mga dependency para sa remote A2A. | Tukuyin kung saan maaaring pasimplehin ng isang karaniwang protocol ang integrasyon, at ibukod ang lokal na pakikipagtulungan sa remote na komunikasyon sa A2A. |
| [12 - Context Engineering](./12-context-engineering/README.md) | Kung paano pumili, magbawas, maghiwalay, at mamahala ng konteksto. | Pagpasyahan kung ano ang dapat isama sa prompt at kung ano ang dapat iwanan. |
| [13 - Memory ng Agent](./13-agent-memory/README.md) | Kung paano makakapag-save ang mga agent ng kapaki-pakinabang na impormasyon sa iba't ibang interaksyon. | Pumili ng isang ligtas na kagustuhang maaaring tandaan ng demo mo. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Mga building block na partikular sa framework para sa mga agent at workflow, pati na ang pag-host ng mga LangChain/LangGraph agent sa Microsoft Foundry. | Iugnay ang mga hakbang ng demo mo sa mga konsepto ng framework. |
| [15 - Mga Agent na Gumagamit ng Computer](./15-browser-use/README.md) | Kung paano nakikipag-ugnayan ang mga agent sa mga browser o UI, kasama ang mga halimbawa sa aktuwal na paggamit tulad ng Microsoft Project Opal. | Pumili ng isang browser task na dapat pa ring mangailangan ng kumpirmasyon ng user. |
| [16 - Pag-deploy ng mga Scalable na Agent](./16-deploying-scalable-agents/README.md) | Kung paano dalhin ang isang agent mula sa prototype tungo sa isang scalable at observable na production deployment sa Microsoft Foundry (hosted agents, model routing, caching, evaluation gates, smoke tests). | Ilista ang mga aspeto ng production na kailangan pa ng demo mo: hosting, routing, gastos, at pagsusuri. |
| [17 - Paglikha ng mga Lokal na AI Agent](./17-creating-local-ai-agents/README.md) | Kung paano bumuo ng mga local-first agent na ganap na tumatakbo sa iyong makina gamit ang Foundry Local at Qwen (mga lokal na tool, lokal na RAG, lokal na MCP). | Pagpasyahan kung aling mga bahagi ng demo mo ang dapat manatiling pribado at tumakbo nang lokal. |
| [18 - Pag-secure ng mga AI Agent](./18-securing-ai-agents/README.md) | Kung paano gawing mas madaling i-audit ang mga aksyon ng agent at mas madaling matukoy ang anumang pakikialam sa mga ito. | Pagpasyahan kung aling mga aksyon sa demo mo ang dapat itala o bigyan ng resibo. |

## Pagpapatunay sa mga Na-deploy na Agent gamit ang Smoke Tests

Kapag nag-deploy ka ng agent (Aralin 16), ang isang **smoke test** ang pinakamurang unang
pagsusuri kung talagang sumasagot ang deployment. May kasamang mga katalogong handa nang patakbuhin ang repo na ito
sa ilalim ng [tests/](./tests/README.md) para sa mga agent na maaaring i-deploy sa Mga Aralin
01, 04, 05, at 16, na nakakonekta sa
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Patakbuhin ang mga ito mula sa tab na **Actions** pagkatapos i-deploy ang agent ng aralin.
Unang yugto ng pagsusuri ang mga smoke test — ang offline at online na pagsusuri (Mga Aralin 10 at 16)
ang nagsasabi kung gaano *kahusay* ang agent.

## Mga Pangunahing Ideya sa mga Salitang Madaling Maunawaan ng Baguhan

### Mga Tool

Ang tool ay isang bagay na maaaring tawagin ng agent upang gumawa ng trabaho sa labas ng model. Ang isang mahusay na tool
ay may malinaw na pangalan, tiyak na gawain, mga input na may tinukoy na uri, inaasahang output, at ligtas na paraan
ng paghawak sa pagkabigo.

Para sa demo ng agent na tumutulong sa kurso, maaaring ganito ang isang tool:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG at Kaalaman

Tinutulungan ng RAG ang agent na sumagot batay sa pinagmulang materyal sa halip na manghula. Sa
kursong ito, ang materyal na iyon ay maaaring mga README ng aralin, code sample, o panlabas na
resource na naka-link mula sa mga aralin.

Gumamit ng RAG kapag ang sagot ay dapat nakabatay sa mga dokumento, data, o kasalukuyang
mga file ng project.

### Pagpaplano

Kapaki-pakinabang ang pagpaplano kapag may higit sa isang hakbang ang kahilingan. Panatilihing maikli ang mga plano at
sapat na nakikita upang masuri ng developer o user.

Para sa demo, maaaring ganito ang isang plano:

1. Maghanap ng mga araling may kaugnayan sa paggamit ng tool.
2. Ibuod ang mga pinakaangkop na aralin.
3. Magrekomenda ng isang gawain para sa pagsasanay.

### Konteksto

Ang konteksto ay ang nakikita ng model sa kasalukuyan. Kapag masyadong kaunti ang konteksto, maaaring
hindi mapansin ng agent ang mahahalagang detalye. Kapag masyadong marami naman, maaaring bumagal ang agent, tumaas ang gastos,
o mas madali itong malito.

Ang mahusay na context engineering ay nangangahulugang pagpili ng tamang impormasyon para sa susunod na model
call.

### Memory

Ang memory ay impormasyong naka-save para sa ibang pagkakataon. Huwag i-save ang lahat. Mag-save lamang ng impormasyon
kapag ito ay kapaki-pakinabang, ligtas, at madaling i-update o burahin.

Halimbawa, maaaring kapaki-pakinabang na tandaan na "mas gusto ng nag-aaral ang mga halimbawa sa Python".
Karaniwang hindi dapat itinatanda ang sensitibong personal na datos.

### Pagsusuri at Pagmamasid

Itinatanong ng pagsusuri: ginawa ba ng ahente ang nararapat?

Itinatanong ng pagmamasid: nakikita ba natin kung paano ito nangyari?

Para sa mga ahenteng ginagamit sa produksyon, subaybayan ang mga tawag sa modelo, tawag sa mga tool, nakuhang konteksto,
latency, gastos, mga pagkabigo, at puna ng mga user.

### Tiwala at Seguridad

Higit pa sa kapaki-pakinabang na prompt ang kailangan para maging mapagkakatiwalaan ang mga ahente. Gumamit ng mga tool na may pinakamababang kinakailangang pahintulot,
pag-apruba ng tao para sa mga aksiyong may malaking epekto, pagtatago ng datos kung kinakailangan, at mga log o
resibo para sa mga aksiyong kailangang ma-audit.

## Isang 15-Minutong Rutina ng Pagrerepaso

Gamitin ang rutinang ito pagkatapos ng bawat aralin:

1. **Ibuod ang aralin sa isang pangungusap.**
2. **Pangalanan ang bagong kakayahan ng ahente.** Halimbawa: paggamit ng tool, pagkuha ng impormasyon,
   pagpaplano, memorya, pagmamasid, o seguridad.
3. **Idagdag ito sa demo ng katulong sa kurso.** Ano ang nagbabago ngayon sa demo?
4. **Tukuyin ang panganib.** Ano ang maaaring magkamali kung gagamitin sa maling paraan ang kakayahang ito?
5. **Sumulat ng isang tanong para sa pagsusulit.** Paano mo susuriin kung mahusay kumilos ang ahente?

## Mabilisang Pagsusuri sa Sarili

Bago magpatuloy, subukang sagutin ang mga tanong na ito:

1. Ano ang kayang gawin ng isang ahente na hindi kayang gawin nang mag-isa ng karaniwang chatbot?
2. Anong tool ang unang kakailanganin ng iyong ahente, at bakit?
3. Anong pinagmumulan ng kaalaman ang dapat gawing batayan ng sagot ng ahente?
4. Anong konteksto ang dapat isama sa susunod na tawag sa modelo?
5. Ano ang dapat tandaan ng ahente, at ano ang dapat nitong iwasang itago?
6. Kailan dapat humingi ng pag-apruba ng tao ang ahente?
7. Anong mga log, trace, o resibo ang makatutulong sa iyo na mag-debug o mag-audit sa ahente sa hinaharap?

## Iminungkahing Panghuling Ehersisyo

Sa pagtatapos ng kurso, bumuo ng isang maliit na ahenteng tutulong sa mag-aaral na mag-navigate sa
repository na ito.

Pinakamababang bersiyon:

- Tanggapin ang isang paksa mula sa user.
- Hanapin ang mga araling pinakanauugnay.
- Ibuod kung ano ang dapat basahin muna.
- Magmungkahi ng isang praktikal na gawaing susubukan.
- Ipakita kung aling mga file ng aralin o link ang ginamit.

Mas pinalawak na bersiyon:

- Tandaan ang gustong programming language ng mag-aaral.
- Gumamit ng simpleng plano bago sumagot.
- Magdagdag ng hakbang ng pagsusuri sa sarili bago ang huling tugon.
- Itala ang mga tawag sa tool at mga nakuhang pinagmulan.
- Humingi ng kumpirmasyon bago magsagawa ng mga gawaing gumagamit ng browser o UI automation.

Nagbibigay ito sa iyo ng maliit ngunit makatotohanang paraan para magsanay sa paggamit ng mga tool, RAG, pagpaplano,
konteksto, memorya, pagmamasid, at pagtitiwala sa iisang proyekto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->