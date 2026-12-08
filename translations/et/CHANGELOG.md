# Muudatuste ajalugu

Kõik **AI Agents for Beginners** kursuse märkimisväärsed muudatused on dokumenteeritud selles failis.

## [Välja antud] — 2026-12-07

### Lisatud

- **Isikliku konto Azure’i sisselogimise juhised** jaotises [Kursuse seadistamine](./00-course-setup/README.md), sealhulgas rentniku valimine, rentniku valikuline fikseerimine, Foundry projektile juurdepääs, seadistuse kontrollimine ja autentimise tõrkeotsing.
- **Käivitatavad Foundry prompt-agendi ja Copiloti harness’i näited** 02. õppetükis koos juhistega, mis võrdlevad prompt-, hostitud ja muid Microsofti agenditüüpe.
- **Valikulised kaugühenduse A2A-sõltuvused** [11. õppetükis](./11-agentic-protocols/README.md), eraldatud kursuse vaikimisi paigaldusest, kuna selle töövoo märkmik demonstreerib protsessisisest koostööd.
- **Parandati 08. õppetüki paralleelset reisinäidet**, nii et planeerija töötab iseseisvalt, igal voogedastusega vastusel on selle täitja ID ning juhend vastab märkmiku hargnevale graafile ja selgitab, millal kasutada järjestikust sõltuvust.

### Muudetud

- **Värskendati kursuse ülevaadet ja õppimisjuhiseid** peamises README-failis ja [õppejuhendis](./STUDY_GUIDE.md), selgitades Foundry, otse Azure OpenAI ja kohaliku teenusepakkuja kasutamise võimalusi ning lisades lingid õppetükkide eeltingimustele.
- **Ühtlustati Foundry-põhiste Python Agent Frameworki märkmike autentimine**, kasutades Azure CLI mandaate koos valikulise rentniku sihtimise ja rakendatavate eelkontrollidega. Reaalajas Azure’i sätteid ega mandaate pole lisatud.
- **Uuendati SDK vaikimisi sõltuvusversioonide fikseeringuid** ja dokumenteeriti valikuline A2A-adapter ning SDK eraldi failis `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migreeriti 11. õppetüki MCP-server MCP SDK 2.x `MCPServer` API-le**, värskendati selle otseühendusega klienti versiooni `streamable_http_client` jaoks ning eraldati Chainliti demo MCP 1.x sõltuvuste kogum. Protokolli näide demonstreerib edenemist ja päringuid, kasutamata aegunud serveri algatatud näidiste ega logimise teavitusi.
- **Parandati suitsutestide autoriseerimise juhiseid**, et kasutada töökoormuse identiteedi jaoks Foundry Agent Consumeri, mitte arendaja Foundry Useri rolli.

### Valideerimine ja piirangud

- Praegused juurkausta ja eraldatud Chainliti sõltuvuste kogumid lahendati edukalt tööriistaga `pip install --dry-run`; avaldatud paketiregistrid kinnitasid, et fikseeritud Agent Frameworki, Azure’i ja MCP versioonid on ajakohased.
- Kuus MCP sündmuste salvesti testi läbisid. MCP SDK 2.3.0 loopback-integratsioonikäivitus loetles tööriistad, võttis päringu vastu, käivitas serveri kõik kolm tööriista ja sai edenemise tagasihelistused; paralleelne reisigraaf läbis testi ka Agent Framework Core 1.26.0 abil, kasutades kohalikke testagente.
- Varasem reaalajas valideerimine hõlmas kümmet peamist Python Agent Frameworki märkmikku ning 02. õppetüki prompt-agendi ja harness’i näiteid; viis sihitud autentimistesti läbisid. See valideerimine eelnes praegusele sõltuvuste värskendusele ega tõenda, et kõik märkmikud töötavad praeguste fikseeritud versioonidega.
- Valikuline A2A-pakettide paar läbis sõltuvuste kontrolli ja kohaliku kliendi loomise. A2A kaugkoostalitlusvõimet ei testitud.
- Isikliku kontoga sisselogimist, hostitud Foundry käivitamist, Azure’i-põhiseid märkmikukäivitusi, 08. õppetüki Bingi ühenduse töövoogu ja hostitud agendi juurutamist reaalajas ei testitud; 08. õppetüki töövoogu katsetati kohalike testagentidega.
- Reaalajas projekti sätteid ega mandaate ei lisatud ning tõlkefaile ei muudetud.

## [Välja antud] — 2026-12-02

### Lisatud

- **Microsofti agenditüüpide ülevaade** [02. õppetükis](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copiloti deklaratiivsete ja kohandatud mootoriga agentide ning Microsoft Foundry prompt-, häälepõhiste prompt- ja hostitud agentide võrdlustabelid; Microsoft Copiloti harness’i (eelvaade) käitusaja juhised; valikujuhend ja kolm teadmiste kontrolli küsimust.
- **Ristlingid** [01. õppetükist](./01-intro-to-ai-agents/README.md), [14. õppetükist](./14-microsoft-agent-framework/README.md) ja [16. õppetükist](./16-deploying-scalable-agents/README.md), lisaks lingid konteksti kujundamisele ja mälule 12. ja 13. õppetükis.

### Muudetud

- **02. õppetüki teenusejuhised** kasutavad nüüd Microsoft Foundry Agent Service’i (endine Azure AI Agent Service), eemaldavad üldise avaliku eelvaate väite, eristavad kursuse V2 pinu pärandthread’i/run’i SDK näidetest ning lingivad praegusele dokumentatsioonile.
- **16. õppetüki hostimisjuhised** eristavad nüüd hostitud agendis orkestreerimise omamist Foundry hallatavast orkestreerimisest prompt-agendis. Microsoft Copiloti harness’i eelvaadet ei soovitata tootmiskoormuste jaoks.
- **Praeguste allikate põhjal tehtud parandused** hõlmavad Work IQ Dev Toolsi soovitamist toetatud Microsoft 365 deklaratiivse agendi stsenaariumide pro-koodi lahendusena ning Copilot Studio võimalust luua standardse harness’iga agendist harness’i kasutav agent.

### Märkused ja teadaolevad piirangud

- Foundry deklaratiivsed töövood (eelvaade) lõpetati **1. detsembril 2026**; ülevaade suunab Microsoft Agent Frameworki koodipõhise orkestreerimise ja migreerimisjuhiste juurde.
- Allikad kontrolliti **2. detsembril 2026**. Koodinäiteid, märkmikke, sõltuvusi ega CI-d ei muudetud. Tõlkimise ja tõlgitud piltidega tegeleb pärast ühendamist Co-op Translator.

## [Välja antud] — 2026-07-14

See väljalase viib kursuse eemale kahest äsja aegunuks tunnistatud mudelist, migreerib ülejäänud õppetükkide märkmikud stabiilsele Microsoft Agent Frameworki API-le ja valideerib Pythoni märkmikud reaalajas Microsoft Foundry juurutuse suhtes.

### Muudetud

- **Loobuti aegunud mudelitest (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Mõlemad `gpt-4.1` ja `gpt-4.1-mini` on nüüd aegunud (avaldatud kasutuselt kõrvaldamise kuupäev **14. oktoober 2026**). Kõik kursuse viited (dokumentatsioon, `.env.example`, Pythoni/.NET-i märkmikud ja näited) asendati mitte-aegunud mudeliga `gpt-5-mini`. 16. õppetüki mudeli suunamise näide säilitab väikese/suure mudeli kontrasti, kasutades `gpt-5-nano` (väike) ja `gpt-5-mini` (suur). Kolmandate osapoolte kaasatud failid ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ajalooline GitHub Modelsi tekst ja `azure-openai-to-responses` oskuse võimaluste märkmed jäeti tahtlikult muutmata.
- **14. õppetüki üleandmise märkmik migreeriti stabiilsele API-le.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) kasutab nüüd `agent_framework.orchestrations.HandoffBuilder` koos sümbolitega `.with_start_agent(...)` ja `HandoffAgentUserRequest.create_response(...)`, `event.type`-põhist voogedastust ning `FoundryChatClient` (asendades eemaldatud pre-1.0 sümbolid `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent`).
- **14. õppetüki inimese kaasamisega märkmik migreeriti stabiilsele API-le.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) peatub nüüd sümbolite `ctx.request_info(...)` + `@response_handler` kaudu (asendades eemaldatud sümbolid `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), koostab `WorkflowBuilder(start_executor=..., output_executors=[...])` abil, suunab struktureeritud väljundi läbi `default_options={"response_format": ...}` ning kasutab skriptitud vastust, et märkmik töötaks järelevalveta (ilma blokeeriva sümbolita `input()`).
- **Keskkonna seadistamine** ([.env.example](../../.env.example)): mudeli juurutusnimed vahetati väärtuseks `gpt-5-mini`; lisati `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (16. õppetüki suunamine) ja varem puudunud `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (15. õppetüki brauseri kasutamine).
- **Sõltuvused** ([requirements.txt](../../requirements.txt)): versioonid `agent-framework`, `agent-framework-foundry` ja `agent-framework-openai` fikseeriti versioonile `~=1.10.0`, et tagada omavahel kooskõlaline ja valideeritud kogum (versioon 1.11.0 sisaldab eksperimentaalseid tagurpidiühilduvust lõhkuvaid muudatusi nendele liidestele, mida need õppetükid kasutavad).

### Märkused ja teadaolevad piirangud

- **Valideeritud reaalajas Microsoft Foundry suhtes.** Pythoni märkmikud käivitati kasutajaliideseta, kasutades `nbconvert`, Microsoft Foundry projekti suhtes, mis kasutas `gpt-5-mini` (ja `gpt-5-nano` 16. õppetüki suunamiseks). Juurutage samaväärsed mitte-aegunud mudelid oma projekti; märkmikud loevad juurutuse nime failist `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Mõned õppetükid vajavad endiselt lisaressursse.** 05. õppetükk vajab Azure AI Searchi; 08. õppetüki Bingi maandamise töövoog (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) vajab Bingi ühendust ja Microsoft Foundry Agent Service’i hostitud tööriistu; 13. õppetükk (Cognee) ja 17. õppetükk (Foundry Local) vajavad oma käituskeskkondi.

## [Välja antud] — 2026-07-13

See väljalase lisab kaks uut õppetükki, mis viivad juurutamise teekonna lõpule — agentide skaleerimisega üles Microsoft Foundrysse ja alla ühe tööjaamani — ning lisaks suitsutestide torujuhtme, värskendatud kursuse navigeerimise, uued õppijaoskused ja uuendatud brändingu.

### Lisatud

- **16. õppetükk — skaleeritavate agentide juurutamine Microsoft Foundryga.** Uus õppetükk [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ja käivitatav märkmik [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb), mis ehitavad tootmiskõlbuliku klienditoe agendi (tööriistad, RAG, mälu, mudeli suunamine, vastuste vahemällu salvestamine, inimese heakskiit, hindamisvärav ja OpenTelemetry jälgimine), koos arendus-, juurutus- ja käitusaja Mermaid-diagrammide, teadmiste kontrolli, ülesande ja väljakutsega.
- **17. õppetükk — kohalike tehisintellekti agentide loomine Foundry Locali ja Qweniga.** Uus õppetükk [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ja märkmik [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb), mis ehitavad täielikult seadmes töötava inseneriabilise (Qweni funktsioonikutsed Foundry Locali kaudu, liivakastis failitööriistad, kohalik RAG Chroma abil, valikuline kohalik MCP), koos ainult kohaliku töö, kohaliku RAG-i ja tööriistakutsete diagrammide, teadmiste kontrolli, ülesande ja väljakutsega.
- **Suitsutestide torujuhe.** Uus [AI suitsutesti](https://github.com/marketplace/actions/ai-smoke-test) töövoog [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ning õppetükkide kaupa kataloogid asukohas [tests/](./tests/README.md) 01., 04., 05. ja 16. õppetüki juurutatavate agentide jaoks, koos registri README-failiga, mis seob iga kataloogi vastava õppetüki ja hostitud agendi nimega. 16. õppetükki lisati jaotis „Juurutatud agendi valideerimine suitsutestidega”; õppetükkidesse 01/04/05 lisati valikuline viide suitsutestidele.
- **Õppijaoskused.** Uued Agent Skills asukohas `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (16. ja 17. õppetüki juhiste komplekteerimine) ning [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (kuidas valideerida märkmikunäiteid reaalajas Microsoft Foundry / Azure OpenAI seadistuse suhtes).
- **Märkmike valideerimise käivitaja.** Uus [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), mis käivitab kasutajaliideseta kõik Pythoni märkmikud, kasutades `nbconvert`, ja väljastab LÄBITUD/LÄBIKUKKUNUD maatriksi (lisaks `results.json`). Tuvastab automaatselt hoidla juurkausta ja Pythoni, jätab vaikimisi välja kursusevälised märkmikud (`.venv`, `site-packages`, `translations`, oskuste mallide varad) ja `.NET` märkmikud ning toetab valikuid `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` ja `-Python`.
- **Kursuse navigeerimine.** Õppetükkidele 11–15 lisati lingid eelmise/järgmise õppetüki juurde (varem puudusid), nii et kogu kursus liigub mõlemas suunas järjestuses 00 → 18.
- **Uued pisipildid.** Pisipildid 16. ja 17. õppetükile ning värskendatud hoidla sotsiaalmeediapilt [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (nüüd reklaamib kaht uut õppetükki ja `aka.ms/ai-agents-beginners` URL-i).
- **Sõltuvused** ([requirements.txt](../../requirements.txt)): 17. õppetüki jaoks lisati `foundry-local-sdk` ja `chromadb`.

### Muudetud

- **Peamise [README.md](./README.md)** õppetükkide tabel: õppetükid 16 ja 17 lingivad nüüd oma sisule (varem „Tulekul”); hoidla pilt uuendati versioonile `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: õppetükid 16 ja 17 lisati õppetükkide kaupa juhendisse ja õpiteedesse ning lisati jaotis „Juurutatud agentide valideerimine suitsutestidega”.
- **[AGENTS.md](./AGENTS.md)**: uuendati õppetükkide arvu/kirjeldust (00–18), lisati suitsutestimise valideerimise jaotis ning näited 16. ja 17. õppetüki näidiste nimetamise kohta.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: „Eelmine õppetükk” viitab nüüd 17. õppetükile (varem 15. õppetükile), lõpetades ahela.
- **Mudelite viited ühtlustati, kasutades aegumata mudeleid.** Kõik `gpt-4o` / `gpt-4o-mini` viited kogu kursuse materjalides (dokumentatsioon, `.env.example`, Pythoni/.NET-i märkmikud ja näited) asendati mudeliga `gpt-4.1-mini` — `gpt-4o` (kõik versioonid) kasutuselt kõrvaldamine toimub 2026. aastal. Õppetunni 16 mudelisuunamise näites on säilitatud väikese/suure mudeli võrdlus, kasutades `gpt-4.1-mini` (väike) ja `gpt-4.1` (suur). Pythoni märkmikud valivad nüüd mudeli keskkonnamuutujate (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) järgi, selle asemel et mudeli nimi oleks koodi sisse kirjutatud.

### Märkused ja teadaolevad piirangud

- **Suitsutesti autoriseerimine.** Seadistage Azure OIDC saladused (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ja määrake töökoormuse identiteedile roll **Foundry Agent Consumer** iga sihtagendi jaoks või projekti tasemel, kui testite mitut agenti. Töövoo identiteet ei vaja arendaja **Foundry User** rolli. Vt [tests/README.md](./tests/README.md).
- **Õppetund 17 töötab ainult kohalikult.** Sellel puudub Foundry Responses'i lõpp-punkt, seega suitsutesti toiming sellele ei rakendu; kontrollimiseks käivitage märkmik oma tööjaamas.

## [Released] — 2026-07-06

See väljalase viib kursuse üle API-le **Azure OpenAI Responses API**, ühtlustab tootenimed, kasutades nimesid **Microsoft Foundry** ja **Microsoft Agent Framework (MAF)**, kõrvaldab kasutuselt GitHub Models, uuendab SDK versioone ning lisab uut sisu kohalike mudelite ja teiste raamistike Foundrys majutamise kohta.

### Lisatud

- **Migreerimisoskus** — Installiti [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) agendioskus (allikast [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) asukohta `.agents/skills/`, sealhulgas selle viitematerjalid ja skannimisskript.
- **Foundry Local (mudelite käitamine seadmes)** — Uus jaotis „Alternatiivne pakkuja: Foundry Local“ failis [00-course-setup/README.md](./00-course-setup/README.md) käsitleb installimist (`winget` / `brew`), `foundry model run`, komponenti `foundry-local-sdk`ja komponendi `FoundryLocalManager` ühendamist Microsoft Agent Frameworkiga liidese `OpenAIChatClient`.
- **LangChaini / LangGraphi agentide majutamine Microsoft Foundrys** — Uus jaotis failis [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ning käitatav näide [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) mis kasutab `langchain-azure-ai[hosting]` ja `ResponsesHostServer` (protokolli `/responses` protokolli), tuginedes allikale [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Uus jaotis „Näide päriselust: Microsoft Project Opal“ failis [15-browser-use/README.md](./15-browser-use/README.md) käsitleb Opalit ettevõtetele mõeldud arvutikasutusagendina ja seostab selle kursuse mõistetega (inimene otsustusprotsessis, usaldus/turvalisus, planeerimine, oskused).
- **Õppetunni 02 teine Pythoni näide** — Lisati [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (vt „Muudetud“ — üle toodud endisest Semantic Kerneli märkmikust) ja lisati selle link õppetunni README-faili.
- **Mudelid ja pakkujad** jaotis lisati faili [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Muudetud

- **Chat Completions → Responses API (Python).** Näited, mis kutsusid mudelit otse, viidi Chat Completionsilt üle Responses API-le (`client.responses.create(input=..., store=False)`, `resp.output_text`), kasutades `OpenAI` klienti stabiilse Azure OpenAI `/openai/v1/` lõpp-punktiga (ilma `api_version`). Mõjutatud näidete hulka kuuluvad:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — täielik funktsioonide väljakutsumise juhend (tööriista skeem on teisendatud Responses'i tasasesse vormingusse, tööriista tulemused tagastatakse kujul `function_call_output`, `max_output_tokens`, jne.).
- **GitHub Models → Azure OpenAI.** GitHub Models on aegunud (kasutuselt kõrvaldamine **juulis 2026**) ja ei toeta Responses API-t. Kõik GitHub Modelsi kasutavad koodiosad viidi Pythoni ja .NET-i näidetes üle Azure OpenAI-le / Microsoft Foundryle:
  - Python: õppetunni 08 töövoomärkmikud (`01`–`03`), õppetund 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + kaasnevad `.md` dokumendid ja õppetunni 08 dotNET-i töövoomärkmikud/`.md` (`01`–`03`) kasutavad nüüd `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` koos `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Endine `02-semantic-kernel.ipynb` kirjutati ümber, et kasutada Microsoft Agent Frameworki koos Azure OpenAI-ga (Responses API) ja nimetati ümber nimeks `02-python-agent-framework-azure-openai.ipynb`.
- **Ühtlustatud kasutusele `FoundryChatClient` + `as_agent`.** README-failide ja märkmike kood, mis viitas `AzureAIProjectAgentProvider` ühtlustati õppetunnis 01 ja raamistiku enda näidetes kasutatava kanoonilise mustriga: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` koos `provider.as_agent(...)`. Uuendatud õppetundide 02–14 README-failides ja märkmikes (nt õppetunni 13 mälu, kõik õppetunni 14 märkmikud, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Tootenimed.** Ingliskeelses sisus nimetati läbivalt ümber:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Muutmata: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ ja keskkonnamuutujate nimed.)
- **Sõltuvused** ([requirements.txt](../../requirements.txt)):
  - Fikseeriti `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fikseeriti `openai>=1.108.1` (Responses API miinimumversioon).
  - Eemaldati `azure-ai-inference` (kasutati ainult üle viidud GitHub Modelsi näidetes).
- **Keskkonna konfiguratsioon** ([.env.example](../../.env.example)): eemaldati GitHub Modelsi muutujad (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); lisati `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`ja valikuline `AZURE_OPENAI_API_KEY`; nimi uuendati kujule Microsoft Foundry.
- **Dokumentatsioon** — Uuendati faile [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)ja [STUDY_GUIDE.md](./STUDY_GUIDE.md) ülaltoodud muudatuste kajastamiseks (seadistuse keskkonnamuutujad, kontrollimise koodilõik, pakkujate juhised, nimed).

### Eemaldatud

- GitHub Modelsi kasutuselevõtu juhised ja keskkonnamuutujad seadistusjuhenditest (asendatud Azure OpenAI / Microsoft Foundryga).

### Turvalisus / Privaatsus (avalikuks jagamiseks puhastamine)

- Eemaldati Jupyteri märkmike käivitamise väljundid, mis paljastasid tegeliku **Azure'i tellimuse ID**, ressursirühma / ressursside nimed ja Bingi ühenduse ID ning arendaja **kohalikud failiteed ja kasutajanimed**, järgmistes failides:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Kontrolliti, et versioonihalduses olevasse ingliskeelsesse sisusse ei jääks API-võtmeid, tokeneid, tellimuste ID-sid ega isiklikke failiteid (allesjäänud `GITHUB_TOKEN` viited on GitHub Actionsi token töövoogudes ja GitHub MCP serveri PAT õppetunni 11 seadistuses — mõlemad on õiguspärased ega ole seotud GitHub Modelsiga).

### Märkused ja teadaolevad piirangud

- **Käivitamata/kompileerimata.** Need on API/nimede korrektsuse tagamiseks uuendatud õppenäited; neid ei käivitatud tegelike Azure'i ressurssidega ja .NET-i näiteid ei kompileeritud selles keskkonnas. Kontrollige neid oma Microsoft Foundry / Azure OpenAI juurutusega.
- **Mudeli juurutus peab toetama Responses API-t.** Kasutage näiteks juurutust `gpt-4.1-mini`, `gpt-4.1`või `gpt-5.x` mudelit. Vanemad mudelid toetavad Responses'i põhifunktsioone, kuid mitte kõiki võimalusi.
- **Agendiraamistiku versioon.** Näited on mõeldud uusima MAF-i jaoks (`>=1.10.0`). Kanooniline agendi loomise väljakutse on `client.as_agent(...)`; API-sid kontrolliti raamistiku avaldatud dokumentatsiooni ja installitud järgu põhjal. Kui fikseerite mõne muu versiooni, kontrollige meetodite saadavust (`as_agent` võrreldes meetodiga `create_agent`).
- **Õppetunni 08 töövoomärkmik 04** säilitab teadlikult `AzureAIAgentClient` (allikast `agent-framework-azure-ai`) sest kasutab Microsoft Foundry Agent Service'i majutatud tööriistu (Bingi abil maandamine, kooditõlgendaja); see põhineb juba Responses'il.
- **.NET-i vaikejuurutus.** Kahes õppetunni 08 dotNET-i töövoonäites oli varem konkreetne mudel koodi sisse kirjutatud; nüüd kasutatakse vaikimisi `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Kui näide sõltub multimodaalsest/nägemissisendist, määrake `AZURE_OPENAI_DEPLOYMENT` sobivale mudelile.
- **Foundry Local** pakub OpenAI-ga ühilduvat **Chat Completionsi** lõpp-punkti ja on mõeldud kohalikuks arenduseks; Responses API kõigi võimaluste kasutamiseks valige Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->