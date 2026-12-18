# Muudatuste logi

Kõik olulised muudatused **AI-agendid algajatele** kursusel on dokumenteeritud selles failis.

## [Released] — 2026-12-07

### Lisatud

- **Azure'isse sisselogimise juhised isikliku kontoga** jaotises [Kursuse seadistamine](./00-course-setup/README.md), sealhulgas rentniku valimine, rentniku valikuline kinnitamine, juurdepääs Foundry projektile, seadistuse kontrollimine ja autentimise tõrkeotsing.
- **Käivitatavad Foundry prompt-agendi ja Copiloti käituskeskkonna näited** õppetükis 02 koos juhistega prompt-, hostitud ja muude Microsofti agenditüüpide võrdlemiseks.
- **Valikulised A2A kaugühenduste sõltuvused** jaotises [Õppetükk 11](./11-agentic-protocols/README.md), eraldatud kursuse vaikimisi installist, sest selle töövihiku töövoog näitab protsessisisest koostööd.
- **Parandatud õppetüki 08 samaaegse reisimise näidet** nii et planeerija töötab iseseisvalt, iga voogedastatud vastus on märgistatud selle täitja ID-ga ning juhend vastab töövihiku fan-out-graafile ja selgitab, millal kasutada järjestikust sõltuvust.

### Muudetud

- **Kursuse ülevaadet ja õppimisjuhiseid on värskendatud** peamises README-failis ja [õpijuhendis](./STUDY_GUIDE.md), täpsustades Foundry, otse Azure OpenAI ja kohaliku teenusepakkuja kasutamise võimalusi ning lisades lingid õppetükkide eeldustele.
- **Foundry-põhiste Python Agent Frameworki töövihikute autentimine ühtlustati** Azure CLI mandaatide kasutamisele koos valikulise rentniku sihtimise ja konkreetsete eelkontrollidega. Reaalajas Azure'i seadeid ega mandaate pole lisatud.
- **Vaikimisi SDK sõltuvuste versioonipiiranguid värskendati** ning valikuline A2A adapter ja SDK dokumenteeriti eraldi jaotises `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Õppetüki 11 MCP-server viidi üle MCP SDK versioonile 2.x `MCPServer` API**, selle otseühendusega klienti värskendati `streamable_http_client`ning Chainliti demo MCP 1.x sõltuvused eraldati. Protokolli näidis demonstreerib edenemist ja täpsustamist ilma aegunud serveri algatatud valimi- või logimisteavitusteta.
- **Suitsutestide autoriseerimisjuhised parandati** nii et töökoormuse identiteedi jaoks kasutatakse Foundry Agent Consumeri, mitte arendaja Foundry Useri rolli.

### Valideerimine ja piirangud

- Praegused juurtaseme ja eraldatud Chainliti sõltuvuste komplektid lahendati edukalt kasutades `pip install --dry-run`; avaldatud paketiregistrid kinnitasid, et Agent Frameworki, Azure'i ja MCP versioonipiirangud on ajakohased.
- Kuus MCP sündmuste poe testi läbisid. MCP SDK 2.3.0 loopback-integratsioonitest loetles tööriistad, võttis vastu täpsustuse, käivitas kõik kolm serveritööriista ja sai edenemise tagasihelistusi; samaaegse reisimise graaf läbis testi ka Agent Framework Core 1.26.0-ga, kasutades kohalikke testagente.
- Varasem reaalajas valideerimine hõlmas kümmet põhilist Python Agent Frameworki töövihikut ning õppetüki 02 prompt-agendi ja käituskeskkonna näiteid; viis sihitud autentimistesti läbisid. See toimus enne praegust sõltuvuste värskendamist ega tõenda, et kõik töövihikud töötavad praeguste versioonipiirangutega.
- Valikuliste A2A pakettide paar läbis sõltuvuste kontrollid ja kohaliku kliendi loomise. A2A kaugkoostalitlusvõimet ei testitud.
- Isikliku kontoga sisselogimist, hostitud Foundry käivitamist, Azure'i-põhiseid töövihikute käivitusi, õppetüki 08 Bingi ühenduse töövoogu ega hostitud agendi juurutamist reaalajas ei testitud; õppetüki 08 töövoogu katsetati kohalike testagentidega.
- Reaalajas projekti seadeid ega mandaate ei lisatud ning tõlkefaile ei muudetud.

## [Released] — 2026-12-02

### Lisatud

- **Microsofti agenditüüpide ülevaade** jaotises [Õppetükk 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copiloti deklaratiivsete/kohandatud mootoriga agentide ning Microsoft Foundry prompt-, häälepõhiste prompt- ja hostitud agentide võrdlustabelid; Microsoft Copiloti käituskeskkond (eelversiooni) käitusaja juhised; valikujuhend ja kolm teadmiste kontrollküsimust.
- **Ristlingid** jaotistest [Õppetükk 01](./01-intro-to-ai-agents/README.md), [Õppetükk 14](./14-microsoft-agent-framework/README.md)ja [Õppetükk 16](./16-deploying-scalable-agents/README.md)juurde ning lingid konteksti kujundamise ja mälu kohta õppetükkides 12 ja 13.

### Muudetud

- **Õppetüki 02 teenusejuhised** kasutavad nüüd Microsoft Foundry Agent Service'i (endise nimega Azure AI Agent Service); üldine avaliku eelversiooni väide eemaldati ning kursuse V2 pinu eristati pärandlõime/käitusaja SDK näidetest, samuti lisati lingid praegusele dokumentatsioonile.
- **Õppetüki 16 hostimisjuhised** eristavad nüüd hostitud agendi enda orkestreerimist Foundry hallatavast orkestreerimisest prompt-agendis. Microsoft Copiloti käituskeskkonna eelversiooni ei soovitata tootmiskoormuste jaoks.
- **Praeguste allikate põhised parandused** hõlmavad Work IQ Dev Toolsi soovitamist professionaalset koodi eelistava lahendusena toetatud Microsoft 365 deklaratiivse agendi stsenaariumide jaoks ning Copilot Studio võimalust luua tavalisest käituskeskkonna agendist käituskeskkonnal põhinev agent.

### Märkused ja teadaolevad piirangud

- Foundry deklaratiivsed töövood (eelversioonis) lõpetati **1. detsembril 2026**; ülevaade viitab Microsoft Agent Frameworki koodipõhise orkestreerimise ja migreerimise juhistele.
- Allikaid kontrolliti **2. detsembril 2026**. Koodinäidiseid, töövihikuid, sõltuvusi ega CI-d ei muudetud. Tõlked ja tõlgitud pildid jäetakse pärast ühendamist Co-op Translatori hooleks.

## [Released] — 2026-07-14

Selles väljalaskes loobutakse kahest äsja aegunuks tunnistatud mudelist, viiakse ülejäänud õppetükkide töövihikud üle stabiilsele Microsoft Agent Frameworki API-le ning valideeritakse Pythoni töövihikud reaalajas Microsoft Foundry juurutusega.

### Muudetud

- **Loobuti aegunud mudelite kasutamisest (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Mõlemad mudelid `gpt-4.1` ja `gpt-4.1-mini` on nüüd aegunud (avaldatud kasutuselt kõrvaldamise kuupäev **14. oktoober 2026**). Kõik kursuse viited asendati (dokumentatsioonis, `.env.example`, Pythoni/.NET-i töövihikutes ja näidistes) mitte aegunud mudeliga `gpt-5-mini`. Õppetüki 16 mudeli suunamise näites säilib väike/ja suure mudeli võrdlus, kasutades `gpt-5-nano` (väikest) ja `gpt-5-mini` (suurt mudelit). Tarnijaga kaasas olevad kolmandate osapoolte failid ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ajalooline GitHub Modelsi tekst ja `azure-openai-to-responses` oskuse võimekuse märkmed jäeti teadlikult muutmata.
- **Õppetüki 14 üleandmise töövihik viidi üle stabiilsele API-le.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) kasutab nüüd `agent_framework.orchestrations.HandoffBuilder` koos `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`põhise voogedastusega ning `FoundryChatClient` (eemaldatud 1.0-eelsete sümbolite asemel `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` sümboleid).
- **Õppetüki 14 inimese kaasamise töövihik viidi üle stabiilsele API-le.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) peatub nüüd kasutades `ctx.request_info(...)` + `@response_handler` (eemaldatud `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)asemel, koostab `WorkflowBuilder(start_executor=..., output_executors=[...])`, juhib struktureeritud väljundit läbi `default_options={"response_format": ...}`ning kasutab skriptitud vastust, et töövihik töötaks järelevalveta (ilma blokeerimiseta `input()`).
- **Keskkonna seadistus** ([.env.example](../../.env.example)): mudeli juurutuste nimed muudeti väärtusteks `gpt-5-mini`; lisati `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (õppetüki 16 suunamine) ja varem puudunud `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (õppetüki 15 brauserikasutus).
- **Sõltuvused** ([requirements.txt](../../requirements.txt)): fikseeriti versioonid `agent-framework`, `agent-framework-foundry`ja `agent-framework-openai` versioonile `~=1.10.0` et tagada omavahel ühilduv valideeritud komplekt (1.11.0 sisaldab eksperimentaalseid tagasiühilduvust rikkuvaid muudatusi nende pindade jaoks, mida need õppetükid kasutavad).

### Märkused ja teadaolevad piirangud

- **Valideeritud reaalajas Microsoft Foundry vastu.** Pythoni töövihikud käivitati ilma kasutajaliideseta käsuga `nbconvert` Microsoft Foundry projekti vastu, kasutades `gpt-5-mini` (ja `gpt-5-nano` õppetüki 16 suunamiseks). Juurutage oma projekti samaväärsed mudelid, mis pole aegunud; töövihikud loevad juurutuse nime väärtusest `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Mõne õppetüki jaoks on endiselt vaja lisaressursse.** Õppetükk 05 vajab Azure AI Searchi; õppetüki 08 Bingi maandamise töövoog (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) vajab Bingi ühendust ja Microsoft Foundry Agent Service'i hostitud tööriistu; õppetükk 13 (Cognee) ja õppetükk 17 (Foundry Local) vajavad oma käituskeskkondi.

## [Released] — 2026-07-13

Selles väljalaskes lisatakse kaks uut õppetükki, mis viivad juurutamise teekonna lõpule — agentide skaleerimisega Microsoft Foundryni ja kahandamisega ühe tööjaamani —, samuti suitsutestide torujuhe, värskendatud kursuse navigeerimine, uued õppijaoskused ja uuendatud bränding.

### Lisatud

- **Õppetükk 16 — skaleeritavate agentide juurutamine Microsoft Foundryga.** Uus õppetükk [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ja käivitatav töövihik [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) tootmiskõlbliku klienditoeagendi loomise kohta (tööriistade, RAG-i, mälu, mudeli suunamise, vastuste vahemällu salvestamise, inimese heakskiidu, hindamisvärava ja OpenTelemetry jälitusega), koos arendus- ja/juurutuskeskkonna/käitusaja Mermaid-diagrammide, teadmiste kontrolli, ülesande ja väljakutsega.
- **Õppetükk 17 — kohalike tehisintellekti agentide loomine Foundry Locali ja Qweniga.** Uus õppetükk [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ja töövihik [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) täielikult seadmes töötava inseneriassistendi loomise kohta (Qweni funktsioonikutsed Foundry Locali kaudu, liivakastis töötavad failitööriistad, kohalik RAG Chroma abil, valikuline kohalik MCP), koos ainult kohaliku / RAG-i / tööriistakutsete diagrammide, teadmiste kontrolli, ülesande ja väljakutsega.
- **Suitsutestide torujuhe.** Uus [tehisintellekti suitsutestide](https://github.com/marketplace/actions/ai-smoke-test) töövoog [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ning õppetundidepõhised kataloogid failide all [tests/](./tests/README.md) õppetükkide 01, 04, 05 ja 16 juurutatavate agentide jaoks koos indeks-README-ga, mis seostab iga kataloogi selle õppetüki ja hostitud agendi nimega. Õppetüki 16 juurde lisati jaotis „Juurutatud agendi valideerimine suitsutestidega“; õppetükkidele 01/04/ja 05 lisati valikuline viide suitsutestidele.
- **Õppijaoskused.** Uued agendioskused jaotises `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (mis koondavad õppetükkide 16 ja 17 juhised)ning [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (kuidas valideerida töövihikute näidiseid reaalajas Microsoft Foundry vastu / Azure OpenAI seadistuse).
- **Töövihikute valideerimise käivitaja.** Uus [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) mis käivitab iga Pythoni töövihiku järelevalveta käsuga `nbconvert` ning prindib välja LÄBITUD/EBAÕNNESTUNUD maatriksi (ja `results.json`). See tuvastab automaatselt hoidla juurkausta ja Pythoni, jätab vaikimisi välja kursusevälised töövihikud (`.venv`, `site-packages`, `translations`ja oskuste mallivarad) ning `.NET` töövihikud, ning toetab `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`ja `-Python`.
- **Kursuse navigeerimine.** Lisati eelmise ja/järgmise õppetüki lingid õppetükkidele 11–15 (mis varem puudusid) nii et kogu kursus on mõlemas suunas aheldatud 00 → 18.
- **Uued pisipildid.** Õppetükkide 16 ja 17 pisipildid ning värskendatud hoidla sotsiaalmeediapilt [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (mis reklaamib nüüd kahte uut õppetükki ja `aka.ms/ai-agents-beginners` URL-i).
- **Sõltuvused** ([requirements.txt](../../requirements.txt)): lisati `foundry-local-sdk` ja `chromadb` õppetüki 17 jaoks.

### Muudetud

- **Peamine [README.md](./README.md)** õppetükkide tabel: õppetükkide 16 ja 17 lingid viivad nüüd nende sisuni (varem „Tulekul“); hoidla pildi versiooninumber tõsteti väärtusele `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: lisati õppetükid 16 ja 17 õppetükkide kaupa koostatud juhendisse ja õppeteedesse ning jaotis „Juurutatud agentide valideerimine suitsutestidega“.
- **[AGENTS.md](./AGENTS.md)**: õppetükkide arvu/kirjeldust (00–18)uuendati, lisati suitsutestimise valideerimise jaotis ning õppetüki 16/ja 17 näidete nimetamise näited.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "„Eelmine õppetükk“ viitab nüüd õppetükile 17 (varem õppetükile 15), lõpetades ahela.
- **Standardiseerisime mudeliviited mudelitele, mille tugi pole lõpetatud.** Asendasime kõik `gpt-4o` / `gpt-4o-mini` viited kogu kursuse ulatuses (dokumentides, `.env.example`Pythoni/.NETi märkmikes ja näidistes) järgmisega `gpt-4.1-mini` — `gpt-4o` (kõigi versioonide) tugi lõpeb 2026. aastal. 16. õppetunni mudeli marsruutimise näites on endiselt väike/suure võrdlus, kasutades `gpt-4.1-mini` (väikest) ja `gpt-4.1` (suurt). Pythoni märkmikud valivad nüüd mudeli keskkonnamuutujate põhjal (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) mudeli nime kõvakodeerimise asemel.

### Märkused ja teadaolevad piirangud

- **Autoriseerimise kiirtest.** Seadistage Azure OIDC saladused (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ja määrake töökoormuse identiteedile roll **Foundry Agent Consumer** iga sihtagendi jaoks või projekti tasemel, kui testite mitut agenti. Töövoo identiteet ei vaja arendaja **Foundry User** rolli. Vt [testide/README.md](./tests/README.md).
- **17. õppetund töötab ainult kohalikult.** Sellel pole Foundry Responsesi lõpp-punkti, seega kiirtesti toiming ei kehti; valideerige see, käivitades märkmiku oma tööjaamas.

## [Released] — 2026-07-06

See väljalase viib kursuse üle **Azure OpenAI Responses API-le**, ühtlustab tooteterminoloogia **Microsoft Foundry** ja **Microsoft Agent Frameworki ((MAF))**, ning lõpetab GitHub Modelsi toe, uuendab SDK versioone ja lisab uut sisu kohalike mudelite ning muude raamistike Foundrys majutamise kohta.

### Lisatud

- **Migreerimisoskus** — Paigaldati [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agendi oskus (aadressilt [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) asukohta `.agents/skills/`, sealhulgas selle viited ja skanneriskript.
- **Foundry Local (käitab mudeleid seadmes)** — Lisati uus jaotis „Alternatiivne pakkuja: Foundry Local“ faili [00-course-setup/README.md](./00-course-setup/README.md) mis käsitleb paigaldamist (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`ning ühendamist `FoundryLocalManager` Microsoft Agent Frameworkiga, kasutades `OpenAIChatClient`.
- **LangChaini / ja LangGraphi agentide majutamine Microsoft Foundrys** — Lisati uus jaotis faili [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ning käivitatav näidis [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) mis kasutab `langchain-azure-ai[hosting]` ja `ResponsesHostServer` (protokolli `/responses` protokolli), mis põhineb [Microsoft Learnil](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Lisati uus jaotis „Näide päriselust: Microsoft Project Opal“ faili [15-browser-use/README.md](./15-browser-use/README.md) mis kirjeldab Opalit ettevõtetele mõeldud arvuti kasutamise agendina ning seostab selle kursuse mõistetega (human-in-the-loop, usaldus/turve, planeerimine, oskused).
- **Teine 02. õppetunni Pythoni näidis** — Lisati [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (vt jaotist „Muudetud“ — migreeriti endisest Semantic Kernel Notebookist) ja lisati õppetunni README-faili link.
- **Mudelid ja pakkujad** jaotis lisati faili [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Muudetud

- **Chat Completions → Responses API (Python).** Näidised, mis kutsusid mudelit otse, migreeriti Chat Completionsilt Responses API-le (`client.responses.create(input=..., store=False)`, `resp.output_text`), kasutades `OpenAI` klienti stabiilse Azure OpenAI `/openai/v1/` lõpp-punktiga (ilma `api_version`). Mõjutatud näidised:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — kogu funktsioonikutsumise juhend (tööriista skeem viidi üle Responses-vormingusse, tööriista tulemused tagastatakse kujul `function_call_output`, `max_output_tokens`jne.).
- **GitHub Models → Azure OpenAI.** GitHub Modelsi tugi on lõpetamisel (lõpetatakse **juulis 2026**) ja see ei toeta Responses API-t. Kõik GitHub Modelsi kooditeed viidi üle Azure OpenAI-le / Microsoft Foundryle Pythoni ja .NETi näidistes:
  - Python: 08. õppetunni töövoo märkmikud (`01`–`03`), 14. õppetund (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` ja kaasnevad `.md` dokumendid ning 08. õppetunni dotNETi töövoo märkmikud/`.md` (`01`–`03`) kasutavad nüüd `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` koos `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Endine `02-semantic-kernel.ipynb` kirjutati ümber, et kasutada Microsoft Agent Frameworki koos Azure OpenAI-ga (Responses API-ga) ja nimetati ümber kujule `02-python-agent-framework-azure-openai.ipynb`.
- **Ühtlustati kasutama `FoundryChatClient` + `as_agent`.** README-failid ja märkmikukood, kus viidati `AzureAIProjectAgentProvider` ühtlustati kanoonilise mustriga, mida kasutatakse 01. õppetunnis ja raamistiku enda näidistes: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` koos `provider.as_agent(...)`. Uuendati 02.–14. õppetunni README-failides ja märkmikes (nt 13. õppetunni mälu, kõik 14. õppetunni märkmikud, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Tootenimetused.** Nimetused muudeti kogu ingliskeelses sisus järgmiselt:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Muutmata jäid: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ ja keskkonnamuutujate nimed.)
- **Sõltuvused** ([requirements.txt](../../requirements.txt)):
  - Fikseeriti versioon `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fikseeriti versioon `openai>=1.108.1` (Responses API minimaalne versioon).
  - Eemaldati `azure-ai-inference` (seda kasutati ainult migreeritud GitHub Modelsi näidistes).
- **Keskkonna seadistamine** ([.env.example](../../.env.example)): eemaldati GitHub Modelsi muutujad (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); lisati `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`ja valikuline `AZURE_OPENAI_API_KEY`; nimetused uuendati Microsoft Foundry järgi.
- **Dokumentatsioon** — Uuendati [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)ja [STUDY_GUIDE.md](./STUDY_GUIDE.md) eeltoodu jaoks (keskkonnamuutujad seadistamiseks, kontrollilõik, pakkuja juhised, nimetused).

### Eemaldatud

- GitHub Modelsi kasutuselevõtu juhised ja keskkonnamuutujad seadistusjuhenditest (asendati Azure OpenAI-ga / Microsoft Foundryga).

### Turve / Privaatsus (avalikuks jagamiseks ettevalmistamine)

- Tühjendati Jupyteri märkmike käivitustulemused, mis paljastasid päris **Azure'i tellimuse ID**, ressursirühma / ressursinimed ja Bingi ühenduse ID, samuti arendaja **kohalikud failiteed ja kasutajanimed**, järgmistes:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Kontrolliti, et jälgitavasse ingliskeelsesse sisusse ei jääks API võtmeid, tokeneid, tellimuste ID-sid ega isiklikke failiteid (ainult `GITHUB_TOKEN` allesjäänud viited on töövoogudes kasutatav GitHub Actionsi token ja 11. õppetunni seadistuses kasutatav GitHub MCP serveri PAT — mõlemad on õiguspärased ega ole seotud GitHub Modelsiga).

### Märkused ja teadaolevad piirangud

- **Ei käivitatud/ega kompileeritud.** Need on õppeotstarbelised näidised, mida uuendati API/nimetuste korrektsuse huvides; neid ei käitatud aktiivsete Azure'i ressursside vastu ja .NETi näidiseid ei kompileeritud selles keskkonnas. Valideerige need oma Microsoft Foundry / Azure OpenAI juurutuse abil.
- **Mudelijuutus peab toetama Responses API-t.** Kasutage näiteks juurutust `gpt-4.1-mini`, `gpt-4.1`või `gpt-5.x` mudelit. Vanemad mudelid toetavad Responsesi põhifunktsioone, kuid mitte kõiki funktsioone.
- **Agendiraamistiku versioon.** Näidised kasutavad uusimat MAF-i (`>=1.10.0`). Kanooniline agendi loomise kutse on `client.as_agent(...)`; API-sid kontrolliti raamistiku avaldatud dokumentatsiooni ja paigaldatud järgu põhjal. Kui kasutate muud versiooni, kontrollige meetodite saadavust (`as_agent` võrreldes `create_agent`).
- **08. õppetunni töövoo märkmik 04** kasutab sihilikult edasi `AzureAIAgentClient` (alates versioonist `agent-framework-azure-ai`) kuna see kasutab Microsoft Foundry Agent Service'i majutatud tööriistu (Bingi maandus ja kooditõlgendit); see kasutab juba Responses API-t.
- **..NETi vaikejuurutus.** Kaks 08. õppetunni dotNETi töövoo näidist kasutasid varem kindla mudeli nime kõvakodeeringuna; nüüd kasutavad need vaikeväärtusena `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Kui näidis kasutab multimodaalset/pildisisendit, määrake `AZURE_OPENAI_DEPLOYMENT` sobivale mudelile.
- **Foundry Local** pakub OpenAI-ga ühilduvat **Chat Completionsi** lõpp-punkti ja on mõeldud kohalikuks arenduseks; kasutage Azure OpenAI-t / Microsoft Foundryt, et saada täielik Responses API funktsioonivalik.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->