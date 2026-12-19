# Mga AI Agent para sa mga Nagsisimula - Gabay sa Pag-aaral

Gamitin ang gabay na ito bilang praktikal na katuwang habang pinag-aaralan mo ang kurso. Hindi ito
nilalayong ipalit sa mga aralin. Tutulungan ka nitong magpasya kung saan magsisimula, ano ang
hahanapin sa bawat aralin, at kung paano pag-uugnayin ang mga ideya para makabuo ng isang maliit na gumaganang demo ng agent
demo.

Kung ito ang unang pagpunta mo rito, magsimula sa simple:

1. Basahin ang [Course Setup](./00-course-setup/README.md).
2. Kumpletuhin ang Mga Aralin 01-06 ayon sa pagkakasunod-sunod.
3. Isaisip ang isang maliit na ideya para sa demo habang nag-aaral ka.
4. Pagkatapos ng bawat aralin, itanong: “Ano na ang kayang gawin ng agent ko ngayon na hindi nito nagagawa
   noon?”

## Isang Simpleng Demo na Dapat Isaisip

Magandang paraan ng pag-aaral tungkol sa mga agent ang sundan ang isang ideya para sa demo sa buong kurso.

Halimbawa ng demo: **isang agent na katuwang sa kurso**.

Itinanong ng user:

> “Gusto kong matutunan kung paano gumagamit ng mga tool ang mga agent. Hanapin ang mga angkop na aralin, ibuod kung ano ang
> dapat kong basahin muna, at bigyan ako ng maikling gawaing pagsasanay.”

Makakasagot ang karaniwang chatbot batay sa dati na nitong nalalaman. Mas marami pang magagawa ang isang agent:

1. **Magbasa o maghanap sa mga file ng kurso** para mahanap ang mga angkop na aralin.
2. **Gumamit ng mga tool** para kumuha ng mga link sa aralin, halimbawa, o karagdagang materyal.
3. **Magplano** ng maikling landas sa pag-aaral sa halip na magbigay ng iisang mahabang sagot.
4. **Gumamit ng konteksto** mula sa kasalukuyang pag-uusap para manatiling nakatuon sa
   layunin ng mag-aaral.
5. **Tandaan ang mga kapaki-pakinabang na kagustuhan** kung sinusuportahan ng application ang memorya.
6. **Ipakita ang mga trace, citation, o log** para maunawaan ng user kung ano ang nangyari.
7. **Maglapat ng mga guardrail** bago magsagawa ng mga mapanganib na pagkilos o gumamit ng sensitibong data.

Habang pinag-aaralan mo ang bawat aralin, balikan ang demo na ito at itanong: anong bagong kakayahan
ang maidudagdag ng araling ito?

## Ang Binubuo Mo

Sa pagtatapos ng kurso, dapat kaya mong ipaliwanag at buuin ang mga agent system
na pinagsasama ang mga bahaging ito:

| Bahagi | Kahulugan sa payak na pananalita | Sa demo |
|------|------------------------|-------------|
| Modelo | Ang makinang nangangatuwiran na nagbibigay-kahulugan sa kahilingan ng user | Nauunawaan na gusto ng mag-aaral ng mga aralin tungkol sa paggamit ng tool |
| Mga tool | Mga function, API, file, browser, o serbisyo na magagamit ng agent | Naghahanap sa repo o kumukuha ng nilalaman ng aralin |
| Kaalaman | Mga dokumento o data na ginagamit bilang saligan ng sagot | Mga README file ng kurso at materyal ng aralin |
| Konteksto | Impormasyong isinasama sa susunod na tawag sa modelo | Layunin ng user at mga resulta ng tool |
| Memorya | Impormasyong sine-save para magamit sa hinaharap | Mas gusto ng mag-aaral ang mga praktikal na halimbawa sa Python |
| Pagpaplano | Paghahati ng mas malaking layunin sa mas maliliit na hakbang | Hanapin ang mga aralin, ibuod ang mga ito, magmungkahi ng pagsasanay |
| Orkestrasyon | Pagdidirekta ng gawain sa iba’t ibang tool, hakbang, o agent | Tumatawag ang isang planner sa search tool, saka sa summarizer |
| Pagtitiwala | Kaligtasan, seguridad, pagsusuri, at pagiging naoobserbahan | Itinatala ang mga tawag sa tool at nagtatanong bago magsagawa ng mga pagkilos na may malaking epekto |

## Mga Modelo, Provider, at Pag-sign In

Karamihan sa mga halimbawa sa cloud gamit ang Python ay gumagamit ng **Microsoft Agent Framework (MAF)** kasama ng
`FoundryChatClient` at isang deployment ng modelo sa isang proyektong **Microsoft Foundry** .
Tumatakbo ang code at mga tool ng agent sa application mo o sa kernel ng notebook; ang pagtawag sa
`as_agent()` ay hindi gumagawa ng naka-save na Foundry agent. Direktang tumatawag ang ilang aralin sa Azure
OpenAI sa pamamagitan ng Responses API, samantalang lokal na tumatakbo ang Aralin 17 gamit ang
Foundry Local. Sundin ang mga paunang kinakailangan ng bawat aralin at ang [Course Setup](./00-course-setup/README.md).

Para sa Foundry, mag-sign in gamit ang `az login` sa kaparehong environment ng Jupyter
kernel mo. Sinusuportahan ang personal na Microsoft account na may Azure subscription;
hindi mo kailangan ng account sa trabaho o paaralan o ng bagong tenant. Dapat nasa napiling tenant at subscription ang proyektong Foundry,
at kailangan ng naka-sign in na user ang
tungkuling **Foundry User** sa proyekto (na dating tinatawag na **Azure AI User**) o katumbas na mga pahintulot sa data plane
sa proyekto. Ipinapaliwanag ng Course Setup ang pagpili ng tenant, opsyonal na
`AZURE_TENANT_ID`pagtatalaga ng tungkulin, at pagtiyak sa setup.

Itinatakda ng kurso ang mga pangunahing dependency ng SDK sa [`requirements.txt`](../../requirements.txt).
May magkakahiwalay na paunang kinakailangan ang ilang aralin. Halimbawa, ipinapakita ng workflow ng Aralin 11
ang pagtutulungan sa loob ng proseso at hindi nito kailangan ang A2A SDK; i-install
ang hiwalay na itinakdang [opsyonal na mga requirement ng A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
kapag kumokonekta lamang sa remote na A2A agent.

Pumili ng provider batay sa aralin at sa environment mo:

- **Microsoft Foundry** — ang pangunahing landas sa cloud para sa mga notebook ng agent-framework.
- **Azure OpenAI** — direktang ginagamit sa mga partikular na sample; hiwalay ang mga setting ng endpoint at deployment nito
  sa mga setting ng proyektong Foundry.
- **Foundry Local** — nagpapatakbo ng mga modelo sa device sa pamamagitan ng API na tugma sa OpenAI,
  nang walang proyektong cloud. Tingnan ang [Course Setup](./00-course-setup/README.md).
- **MiniMax** — opsyonal na provider na tugma sa OpenAI para sa mga piling sample.

Hindi na gumagamit ang mga sample ng kurso ng GitHub Models, na itinigil noong Hulyo 2026 at
hindi sumusuporta sa Responses API. Maaari pa ring banggitin ng mga tala ng dating release
ang paglipat.

Para paghambingin ang **mga prompt agent ng Foundry**, **at mga naka-host na agent**, kasama ang opsyonal na
**Microsoft Copilot harness** runtime, magsimula sa [pangkalahatang-ideya ng mga uri ng agent sa Aralin 02
na ito](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Ang harness ay isang pagpipilian ng runtime para sa prompt agent, hindi hiwalay na uri ng agent;
nasa preview pa ito at hindi inirerekomenda para sa mga production workload.

## Piliin ang Landas ng Pag-aaral Mo

Maaari mong kunin ang buong kurso ayon sa pagkakasunod-sunod, o lumaktaw sa isang landas batay sa gusto mong
buoin.

| Kung layunin mong... | Magsimula sa | Pagkatapos ay pag-aralan ang |
|-----------------------|------------|------------|
| Maunawaan kung ano ang mga agent | 01, 02, 03 | 04, 05, 06 |
| Bumuo ng agent na gumagamit ng mga tool | 04 | 05, 07, 14 |
| Bumuo ng agent na nakabatay sa RAG | 05 | 04, 06, 12 |
| Magdisenyo ng mga workflow na maraming hakbang | 07 | 08, 09, 14 |
| Maunawaan ang mga multi-agent system | 08 | 07, 09, 11 |
| Ihanda ang mga agent para sa production | 06, 10 | 12, 13, 16, 18 |
| Mag-deploy at magpalawak ng mga agent sa Foundry | 10, 16 | 06, 13, 18 |
| Bumuo ng mga lokal at / gumagana kahit walang koneksyon na agent | 17 | 04, 05, 11 |
| Siyasatin ang mga protocol at automation ng browser | 11, 15 | 10, 18 |

Tip: kung bago ka sa mga agent, huwag laktawan ang Mga Aralin 01-06. Ibibigay ng mga ito ang
bokabularyong kakailanganin mo sa natitirang bahagi ng kurso.

## Gabay sa Bawat Aralin

| Aralin | Matututuhan mo | Subukan ito pagkatapos ng aralin |
|--------|----------------|---------------------------|
| [01 - Panimula sa mga AI Agent](./01-intro-to-ai-agents/README.md) | Ano ang pagkakaiba ng agent sa payak na chatbot. | Ipaliwanag ang ideya mo sa demo bilang isang agent, hindi lang chat app. |
| [02 - Mga Agentic Framework](./02-explore-agentic-frameworks/README.md) | Paano nakatutulong ang mga framework sa mga modelo, tool, state, at workflow, pati na sa mga pagkakaiba ng mga uri ng Microsoft agent. | Piliin kung kailangan ng demo mo ang agent na tumatakbo sa loob ng proseso, naka-save na prompt agent, preview harness runtime, o naka-host na agent. |
| [03 - Mga Pattern ng Disenyong Agentic](./03-agentic-design-patterns/README.md) | Mga karaniwang pattern sa pagdidisenyo ng gawi ng agent. | Iguhit ang daloy ng user bago magsulat ng code. |
| [04 - Paggamit ng Tool](./04-tool-use/README.md) | Paano tumatawag ng mga tool ang mga agent para kumuha ng data o magsagawa ng pagkilos. | Tukuyin ang isang tool na kakailanganin ng demo agent mo. |
| [05 - Agentic RAG](./05-agentic-rag/README.md) | Paano nagsisilbing batayan ng mga sagot ng agent ang mga dokumento o data na nakukuha sa retrieval. | Magpasya kung anong pinagmumulan ng kaalaman ang dapat hanapin ng demo mo. |
| [06 - Mga Mapagkakatiwalaang Agent](./06-building-trustworthy-agents/README.md) | Paano magdagdag ng mga guardrail, pangangasiwa, at mas ligtas na gawi. | Magdagdag ng isang tuntunin kung kailan dapat munang magtanong sa user ang agent. |
| [07 - Disenyo ng Pagpaplano](./07-planning-design/README.md) | Paano hinahati ng mga agent ang mas malalaking layunin sa mas maliliit na hakbang. | Sumulat ng planong may tatlong hakbang para sa kahilingan sa demo mo. |
| [08 - Disenyo ng Multi-Agent](./08-multi-agent/README.md) | Paano pinag-uugnay ng mga workflow na sunod-sunod ang dependency at sabay-sabay na fan-out/at fan-in ang mga espesyalisadong agent. | Magpasya kung kaya ng mga agent na magtrabaho nang magkakahiwalay o kung kailangang matanggap ng isa ang output ng iba. |
| [09 - Metacognition](./09-metacognition/README.md) | Paano masusuri at mapagbubuti ng mga agent ang sarili nilang output. | Magdagdag ng panghuling pagsusuri sa sarili bago sumagot ang agent. |
| [10 - Mga AI Agent sa Production](./10-ai-agents-production/README.md) | Ano ang nagbabago kapag inililipat ang isang agent mula demo tungo sa production. | Ilista ang susubaybayan mo: kalidad, gastos, latency, mga pagkabigo. |
| [11 - Mga Agentic Protocol](./11-agentic-protocols/README.md) | Paano pinag-uugnay ng MCP, A2A, at NLWeb ang mga agent sa mga tool, data, at iba pang agent. Ginagamit ng mga halimbawa sa MCP ang kasalukuyang 2.x Python SDK; nasa loob ng proseso ang workflow ng notebook, at opsyonal ang mga remote na dependency ng A2A. | Tukuyin kung saan mapapasimple ng karaniwang protocol ang integrasyon, at ihiwalay ang lokal na pagtutulungan sa remote na komunikasyon ng A2A. |
| [12 - Pagdisenyo ng Konteksto](./12-context-engineering/README.md) | Paano pumili, magbawas, magbukod, at mamahala ng konteksto. | Magpasya kung ano ang dapat mapabilang sa prompt at kung ano ang dapat iwan dito. |
| [13 - Memorya ng Agent](./13-agent-memory/README.md) | Paano makakapag-save ng kapaki-pakinabang na impormasyon ang mga agent sa iba’t ibang interaksiyon. | Pumili ng isang ligtas na kagustuhang maaaring tandaan ng demo mo. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Mga bahaging partikular sa framework para sa mga agent at workflow, pati pagho-host ng mga LangChain/at LangGraph agent sa Microsoft Foundry. | Iugnay ang mga hakbang ng demo mo sa mga konsepto ng framework. |
| [15 - Mga Agent na Gumagamit ng Computer](./15-browser-use/README.md) | Paano nakikipag-ugnayan ang mga agent sa browser o UI, kabilang ang mga halimbawa sa totoong mundo gaya ng Microsoft Project Opal. | Pumili ng isang gawain sa browser na dapat pa ring mangailangan ng kumpirmasyon ng user. |
| [16 - Pag-deploy ng mga Agent na Nasusukat](./16-deploying-scalable-agents/README.md) | Paano ilipat ang agent mula prototype tungo sa nasusukat at naoobserbahang production deployment sa Microsoft Foundry (mga naka-host na agent, pagruruta ng modelo, caching, mga gate ng pagsusuri, mga smoke test). | Ilista ang mga usaping pang-production na kailangan pang tugunan ng demo mo: pagho-host, pagruruta, gastos, pagsusuri. |
| [17 - Paglikha ng mga Lokal na AI Agent](./17-creating-local-ai-agents/README.md) | Paano bumuo ng mga agent na inuuna ang lokal na pagpapatakbo at ganap na tumatakbo sa sarili mong makina gamit ang Foundry Local at Qwen (mga lokal na tool, lokal na RAG, lokal na MCP). | Magpasya kung aling mga bahagi ng demo mo ang dapat manatiling pribado at tumakbo nang lokal. |
| [18 - Pag-secure sa mga AI Agent](./18-securing-ai-agents/README.md) | Paano gawing mas nasusuri at mas madaling matukoy ang pakikialam sa mga pagkilos ng agent. | Magpasya kung aling mga pagkilos sa demo mo ang dapat i-log o bigyan ng resibo. |

## Pagpapatunay sa mga Na-deploy na Agent Gamit ang mga Smoke Test

Kapag nag-deploy ka ng agent (Aralin 16), ang **smoke test** ang pinakamurang unang
pagsusuri kung talagang sumasagot ang deployment. May handa nang patakbuhin ang repo na
mga catalog sa ilalim ng [tests/](./tests/README.md) para sa mga agent na maaaring i-deploy sa Mga Aralin
01, 04, 05, at 16, na nakakabit sa
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Patakbuhin ang mga ito mula sa tab na **Actions** pagkatapos i-deploy ang agent ng aralin.
Unang salaan ang mga smoke test — ipinapakita ng offline at online na pagsusuri (sa Mga Aralin 10 at 16)
kung gaano *kahusay* ang agent.

## Mahahalagang Ideya sa Payak na Pananalita

### Mga Tool

Ang tool ay isang bagay na maaaring tawagin ng agent para gumawa ng gawaing nasa labas ng modelo. Ang mahusay na tool ay
may malinaw na pangalan, tiyak na saklaw ng gawain, mga input na may uri, nahuhulaang output, at ligtas na paraan
para mabigo.

Para sa demo ng katuwang sa kurso, maaaring ganito ang isang tool:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG at Kaalaman

Tinutulungan ng RAG ang agent na sumagot batay sa pinagmulang materyal sa halip na manghula. Sa
kursong ito, maaaring kabilang sa pinagmulang materyal ang mga README ng aralin, sample ng code, o mga panlabas na
sanggunian na naka-link mula sa mga aralin.

Gumamit ng RAG kapag kailangang ibatay ang sagot sa mga dokumento, data, o kasalukuyang
file ng proyekto.

### Pagpaplano

Kapaki-pakinabang ang pagpaplano kapag higit sa isang hakbang ang kahilingan. Panatilihing maikli at
sapat na nakikita ang mga plano para masuri ng developer o user.

Para sa demo, maaaring ganito ang plano:

1. Maghanap ng mga araling may kaugnayan sa paggamit ng tool.
2. Ibuod ang mga pinakanauugnay na aralin.
3. Magrekomenda ng isang gawaing pagsasanay.

### Konteksto

Ang konteksto ang nakikita ng modelo sa kasalukuyan. Kapag kulang ang konteksto, maaaring hindi mapansin ng agent ang mahahalagang detalye.
Kapag sobra naman ito, maaaring bumagal ang agent, tumaas ang gastos,
o mas madaling malito.

Ang mahusay na pagdisenyo ng konteksto ay nangangahulugan ng pagpili ng tamang impormasyon para sa susunod na
tawag sa modelo.

### Memorya

Ang memorya ay impormasyong sine-save para magamit sa hinaharap. Huwag i-save ang lahat. Mag-save lamang ng impormasyon
kapag kapaki-pakinabang, ligtas, at madaling baguhin o burahin.

Halimbawa, maaaring kapaki-pakinabang na tandaan na “mas gusto ng mag-aaral ang mga halimbawa sa Python.”
Karaniwang hindi kapaki-pakinabang ang pag-alala sa sensitibong personal na datos.

### Pagsusuri at Observability

Itinatanong ng pagsusuri: ginawa ba ng ahente ang tamang bagay?

Itinatanong ng observability: nakikita ba natin kung paano ito nangyari?

Para sa mga ahenteng ginagamit sa produksyon, subaybayan ang mga tawag sa modelo, mga tawag sa tool, nakuhang konteksto,
tagal ng pagtugon, gastos, mga pagkabigo, at feedback ng user.

### Pagtitiwala at Seguridad

Higit pa sa kapaki-pakinabang na prompt ang kailangan para maging mapagkakatiwalaan ang mga ahente. Gumamit ng mga tool na may pinakamababang kinakailangang pribilehiyo,
pag-apruba ng tao para sa mga aksiyong may malaking epekto, pagtatakip ng datos kung kinakailangan, at mga log o
resibo para sa mga aksiyong kailangang ma-audit.

## Routine sa Pagsusuri sa Loob ng 15 Minuto

Gamitin ang routine na ito pagkatapos ng bawat aralin:

1. **Ibuod ang aralin sa isang pangungusap.**
2. **Tukuyin ang bagong kakayahan ng ahente.** Halimbawa: paggamit ng tool, retrieval,
   pagpaplano, memorya, observability, o seguridad.
3. **Idagdag ito sa demo ng course helper.** Ano ang nagbabago ngayon sa demo?
4. **Tukuyin ang panganib.** Ano ang maaaring magkamali kung maaabuso ang kakayahang ito?
5. **Sumulat ng isang tanong para sa pagsusuri.** Paano mo susuriin kung maayos ang pagkilos ng ahente?

## Mabilisang Pagsusuri sa Sarili

Bago magpatuloy, subukang sagutin ang mga tanong na ito:

1. Ano ang kayang gawin ng isang ahente na hindi kayang gawin nang mag-isa ng karaniwang chatbot?
2. Anong tool ang unang kakailanganin ng iyong ahente, at bakit?
3. Anong pinagmumulan ng kaalaman ang dapat pagbatayan ng sagot ng ahente?
4. Anong konteksto ang dapat isama sa susunod na tawag sa modelo?
5. Ano ang dapat tandaan ng ahente, at ano ang dapat nitong iwasang itago?
6. Kailan dapat humingi ng pag-apruba ng tao ang ahente?
7. Anong mga log, trace, o resibo ang makatutulong sa pag-debug o pag-audit sa ahente sa hinaharap?

## Iminungkahing Capstone Exercise

Sa pagtatapos ng kurso, bumuo ng isang maliit na ahenteng tutulong sa isang mag-aaral na maglibot sa
repository na ito.

Pinakamababang bersyon:

- Tumanggap ng paksa mula sa user.
- Hanapin ang mga araling pinakanauugnay dito.
- Ibuod kung ano ang dapat basahin muna.
- Magmungkahi ng isang gawaing praktikal.
- Ipakita kung aling mga file ng aralin o link ang ginamit.

Pinalawak na bersyon:

- Tandaan ang gustong programming language ng mag-aaral.
- Gumamit ng simpleng plano bago sumagot.
- Magdagdag ng hakbang ng pagsusuri sa sarili bago ang huling tugon.
- Itala ang mga tawag sa tool at mga nakuhang source.
- Humingi ng kumpirmasyon bago magbukas ng mga gawain sa browser o UI automation.

Nagbibigay ito sa iyo ng maliit ngunit makatotohanang paraan para magsanay sa paggamit ng mga tool, RAG, pagpaplano,
konteksto, memorya, observability, at pagtitiwala sa iisang proyekto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->