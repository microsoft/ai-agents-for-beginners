# Pakeitimų žurnalas

Visi svarbūs pakeitimai **AI Agents for Beginners** kurse dokumentuojami šiame faile.

## [Released] — 2026-12-07

### Pridėta

- **Prisijungimo prie Azure naudojant asmeninę paskyrą instrukcijos** skyriuje [Kurso sąranka](./00-course-setup/README.md), įskaitant nuomotojo pasirinkimą, pasirenkamą nuomotojo prisegimą, prieigą prie Foundry projekto, sąrankos patikrinimą ir autentifikavimo trikčių šalinimą.
- **Paleidžiami Foundry promptų agento ir Copilot aplinkos pavyzdžiai** 02 pamokoje, taip pat pateikiamos gairės, kuriose lyginami promptų, talpinami ir kitų tipų Microsoft agentai.
- **Pasirenkamos nuotolinės A2A priklausomybės** skyriuje [11 pamoka](./11-agentic-protocols/README.md), atskirtos nuo numatytojo kurso diegimo, nes darbo eigos bloknote demonstruojamas procesinis bendradarbiavimas.
- **Pataisytas 08 pamokos lygiagretaus kelionių planavimo pavyzdys** kad planavimo priemonė veiktų nepriklausomai, kiekvienas srautiniu būdu pateikiamas atsakymas būtų pažymėtas vykdytojo ID, o vadovas atitiktų bloknoto išskaidymo į šakas grafiką ir paaiškintų, kada naudoti nuoseklią priklausomybę.

### Pakeista

- **Atnaujinta kurso apžvalga ir mokymosi gairės** pagrindiniame README ir [Mokymosi vadove](./STUDY_GUIDE.md), paaiškinant Foundry, tiesioginio Azure OpenAI ir vietinio teikėjo naudojimo būdus bei pateikiant nuorodas į būtiną pasirengimą pamokoms.
- **Foundry naudojančių Python Agent Framework bloknotų autentifikavimas suvienodintas** naudojant Azure CLI kredencialus ir pasirenkamą nuomotojo nurodymą bei aiškius išankstinius patikrinimus. Tiesioginių Azure parametrų ar kredencialų nėra.
- **Atnaujintos numatytosios SDK priklausomybių versijos** o pasirenkamas A2A adapteris ir SDK atskirai aprašyti `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **11 pamokos MCP serveris perkeltas į MCP SDK 2.x `MCPServer` API**, atnaujintas tiesioginis klientas, skirtas `streamable_http_client`, o Chainlit demonstracinės versijos MCP 1.x priklausomybių rinkinys izoliuotas. Protokolo pavyzdyje demonstruojama eiga ir papildomos informacijos užklausa, nenaudojant pasenusių serverio inicijuojamų pavyzdžių ėmimo ar registravimo pranešimų.
- **Pataisytos dūmų testų autorizavimo gairės** kad darbo krūvio tapatybei būtų naudojamas Foundry Agent Consumer, o ne kūrėjo Foundry User vaidmuo.

### Patikra ir apribojimai

- Dabartiniai šakninės aplinkos ir izoliuoto Chainlit priklausomybių rinkiniai sėkmingai išspręsti naudojant `pip install --dry-run`; publikuotų paketų indeksai patvirtino, kad prisegtos Agent Framework, Azure ir MCP versijos yra naujausios.
- Sėkmingai atlikti šeši MCP įvykių saugyklos testai. Vykdant ciklinės sąsajos integravimo bandymą su MCP SDK 2.3.0 buvo išvardyti įrankiai, priimta papildomos informacijos užklausa, paleisti visi trys serverio įrankiai ir gauti eigos atgaliniai iškvietimai; lygiagretus kelionių grafas taip pat sėkmingai išbandytas su Agent Framework Core 1.26.0 naudojant vietinius testavimo agentus.
- Ankstesnė tiesioginė patikra apėmė dešimt pagrindinių Python Agent Framework bloknotų ir 02 pamokos promptų agento bei aplinkos pavyzdžius; taip pat sėkmingai atlikti penki tiksliniai autentifikavimo testai. Ji atlikta prieš dabartinį priklausomybių atnaujinimą ir nepatvirtina, kad visi bloknotai veikia su dabartinėmis prisegtomis versijomis.
- Pasirenkamų A2A paketų pora sėkmingai patikrinta dėl priklausomybių ir vietinio kliento kūrimo. Nuotolinis A2A suderinamumas nebuvo išbandytas.
- Prisijungimas naudojant asmeninę paskyrą, Foundry vykdymas talpinamoje aplinkoje, Azure naudojantys bloknotų paleidimai, 08 pamokos Bing ryšio darbo eiga ir talpinamo agento diegimas nebuvo išbandyti realioje aplinkoje; 08 pamokos darbo eiga išbandyta naudojant vietinius testavimo agentus.
- Tiesioginių projekto parametrų ar kredencialų nepridėta, vertimo failai nepakeisti.

## [Released] — 2026-12-02

### Pridėta

- **Microsoft agentų tipų apžvalga** skyriuje [02 pamoka](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot deklaratyviųjų/pasirinktinio variklio agentų ir Microsoft Foundry promptų, balsu valdomų promptų bei talpinamų agentų palyginimo lentelės; Microsoft Copilot aplinkos (peržiūros) vykdymo gairės; pasirinkimo vadovas ir trys žinių patikrinimo klausimai.
- **Kryžminės nuorodos** iš [01 pamokos](./01-intro-to-ai-agents/README.md), [14 pamokos](./14-microsoft-agent-framework/README.md)ir [16 pamokos](./16-deploying-scalable-agents/README.md)bei nuorodos į konteksto inžineriją ir atmintį 12 ir 13 pamokose.

### Pakeista

- **02 pamokos paslaugos gairėse** dabar naudojama Microsoft Foundry Agent Service (anksčiau vadinta Azure AI Agent Service), pašalintas bendras teiginys, kad paslauga yra viešosios peržiūros versija, atskirtas kurso V2 rinkinys nuo senųjų gijos/vykdymo SDK pavyzdžių ir pateiktos nuorodos į dabartinę dokumentaciją.
- **16 pamokos talpinimo gairėse** dabar atskiriamas talpinamas agentas, valdantis savo orkestravimą, nuo promptų agento, kurio orkestravimą valdo Foundry. Microsoft Copilot aplinkos peržiūros versijos nerekomenduojama naudoti gamybinėms apkrovoms.
- **Dabartinių šaltinių pataisymai** apima Work IQ Dev Tools kaip rekomenduojamą profesionalų programavimo būdą palaikomiems Microsoft 365 deklaratyviųjų agentų scenarijams ir Copilot Studio galimybę iš standartinės aplinkos agento sukurti aplinka pagrįstą agentą.

### Pastabos ir žinomi apribojimai

- Foundry deklaratyviosios darbo eigos (peržiūros versija) nebeteikiama nuo **2026 m. gruodžio 1 d.**; apžvalgoje nurodomos Microsoft Agent Framework kodu pagrįsto orkestravimo ir perkėlimo gairės.
- Šaltiniai patikrinti **2026 m. gruodžio 2 d.**. Kodo pavyzdžiai, bloknotai, priklausomybės ir CI nepakeisti. Vertimus ir išverstus vaizdus po sujungimo paliekame Co-op Translator.

## [Released] — 2026-07-14

Šiame leidime atsisakoma dviejų modelių, kurie neseniai paskelbti nebenaudojamais, likę pamokų bloknotai perkeliami į stabilią Microsoft Agent Framework API, o Python bloknotai patikrinami realiame Microsoft Foundry dieginyje.

### Pakeista

- **Atsisakyta nebenaudojamų modelių (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Abu modeliai `gpt-4.1` ir `gpt-4.1-mini` dabar nebenaudojami (paskelbta jų naudojimo nutraukimo data **2026 m. spalio 14 d.**). Pakeistos visos nuorodos kurse (dokumentacijoje, `.env.example`, Python/.NET bloknotuose ir pavyzdžiuose) į nebenaudojamą `gpt-5-mini`. 16 pamokos modelių maršrutizavimo pavyzdyje išlaikomas nedidelis/didelio palyginimas naudojant `gpt-5-nano` (mažąjį) ir `gpt-5-mini` (didįjį). Trečiųjų šalių failų kopijos ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), istorinis GitHub Models tekstas ir `azure-openai-to-responses` įgūdžio galimybių pastabos sąmoningai nepakeistos.
- **14 pamokos perdavimo bloknotas perkeltas į stabilią API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) dabar naudojamas `agent_framework.orchestrations.HandoffBuilder` su `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`pagrįstu srautiniu duomenų pateikimu ir `FoundryChatClient` (vietoj pašalintų iki 1.0 versijos `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` simbolių).
- **14 pamokos žmogaus įsitraukimo į ciklą bloknotas perkeltas į stabilią API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) dabar pristabdomas per `ctx.request_info(...)` + `@response_handler` (vietoj pašalinto `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), sukuriamas naudojant `WorkflowBuilder(start_executor=..., output_executors=[...])`, struktūrizuota išvestis valdoma per `default_options={"response_format": ...}`, o bloknotas paleidžiamas be priežiūros naudojant scenarijumi pateikiamą atsakymą (be blokavimo `input()`).
- **Aplinkos konfigūracija** ([.env.example](../../.env.example)): modelių dieginių pavadinimai pakeisti į `gpt-5-mini`; pridėta `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (16 pamokos maršrutizavimui) ir anksčiau trūkusiam `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (15 pamokos naršyklės naudojimui).
- **Priklausomybės** ([requirements.txt](../../requirements.txt)): prisegta `agent-framework`, `agent-framework-foundry`ir `agent-framework-openai` prie `~=1.10.0` siekiant gauti tarpusavyje suderintą, patikrintą rinkinį (1.11.0 versijoje pateikiami eksperimentiniai nesuderinami pakeitimai šių pamokų naudojamose sąsajose).

### Pastabos ir žinomi apribojimai

- **Patikrinta realiame Microsoft Foundry.** Python bloknotai buvo vykdomi be grafinės sąsajos naudojant `nbconvert` Microsoft Foundry projektą su `gpt-5-mini` (ir `gpt-5-nano` 16 pamokos maršrutizavimui). Savo projekte įdiekite atitinkamus nebenaudojamus modelius; bloknotai dieginio pavadinimą nuskaito iš `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Kai kurioms pamokoms vis dar reikia papildomų išteklių.** 05 pamokai reikia Azure AI Search; 08 pamokos Bing pagrindimo darbo eigai (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) reikia Bing ryšio ir Microsoft Foundry Agent Service talpinamų įrankių; 13 pamokai (Cognee) ir 17 pamokai (Foundry Local) reikia atskirų vykdymo aplinkų.

## [Released] — 2026-07-13

Šiame leidime pridėtos dvi naujos pamokos, užbaigiančios diegimo temą — nuo agentų mastelio didinimo naudojant Microsoft Foundry iki sumažinimo iki vienos darbo stoties. Taip pat pridėtas dūmų testų konvejeris, atnaujinta kurso navigacija, nauji besimokančiųjų įgūdžiai ir atnaujintas prekės ženklas.

### Pridėta

- **16 pamoka — keičiamo mastelio agentų diegimas naudojant Microsoft Foundry.** Nauja pamoka [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ir paleidžiamas bloknotas [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) gamybiniam klientų aptarnavimo agentui kurti (įrankiai, RAG, atmintis, modelių maršrutizavimas, atsakymų spartinančioji podėlė, žmogaus patvirtinimas, vertinimo etapas ir OpenTelemetry sekimas), su kūrimo/diegimo/vykdymo aplinkos Mermaid diagramomis, žinių patikrinimu, užduotimi ir iššūkiu.
- **17 pamoka — vietinių DI agentų kūrimas naudojant Foundry Local ir Qwen.** Nauja pamoka [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ir bloknotas [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) visiškai įrenginyje veikiančiam inžinieriaus asistentui kurti (Qwen funkcijų iškvietimas per Foundry Local, smėliadėžėje veikiančios failų priemonės, vietinis RAG su Chroma, pasirenkamas vietinis MCP), su tik vietinio naudojimo / vietinio RAG / įrankių iškvietimo diagramomis, žinių patikrinimu, užduotimi ir iššūkiu.
- **Dūmų testų konvejeris.** Naujas [DI dūmų testo](https://github.com/marketplace/actions/ai-smoke-test) darbo eigos [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ir atskiri pamokų katalogai, esantys [tests/](./tests/README.md) 01, 04, 05 ir 16 pamokų diegiamiems agentams, taip pat rodyklės README failas, susiejantis kiekvieną katalogą su pamoka ir talpinamo agento pavadinimu. 16 pamokoje pridėtas skyrius „Įdiegto agento tikrinimas dūmų testais“; 01 pamokos/04/ir 05 pamokos gavo pasirenkamą nuorodą į dūmų testus.
- **Besimokančiųjų įgūdžiai.** Nauji agentų įgūdžiai, esantys `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (apibendrinantys 16 ir 17 pamokų gaires)ir [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (kaip tikrinti bloknotų pavyzdžius realiame Microsoft Foundry / Azure OpenAI sąrankoje).
- **Bloknotų tikrinimo vykdyklė.** Naujas [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) vykdantis kiekvieną Python bloknotą be grafinės sąsajos, naudojant `nbconvert` ir pateikiantis PASS/FAIL matricą (bei `results.json`). Jis automatiškai aptinka saugyklos šakninį katalogą ir Python, pagal numatytuosius nustatymus neįtraukia ne kurso bloknotų (`.venv`, `site-packages`, `translations`, įgūdžių šablonų išteklių) ir `.NET` bloknotų, taip pat palaiko `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`ir `-Python`.
- **Kurso navigacija.** Pridėtos ankstesnės ir/kitos pamokos nuorodos 11–15 pamokose (kurių anksčiau trūko) kad visą kursą būtų galima pereiti pirmyn ir atgal nuo 00 iki 18 pamokos.
- **Naujos miniatiūros.** 16 ir 17 pamokų miniatiūros bei atnaujintas saugyklos socialinių tinklų vaizdas [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (dabar reklamuojantis dvi naujas pamokas ir `aka.ms/ai-agents-beginners` URL).
- **Priklausomybės** ([requirements.txt](../../requirements.txt)): pridėti `foundry-local-sdk` ir `chromadb` 17 pamokai.

### Pakeista

- **Pagrindinio [README.md](./README.md)** pamokų lentelė: 16 ir 17 pamokose dabar pateikiamos nuorodos į jų turinį (anksčiau buvo rodoma „Netrukus“); saugyklos vaizdas atnaujintas į `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: įtrauktos 16 ir 17 pamokos į pamokų vadovą ir mokymosi maršrutus, taip pat pridėtas skyrius „Įdiegtų agentų tikrinimas dūmų testais“.
- **[AGENTS.md](./AGENTS.md)**: atnaujintas pamokų skaičius/aprašymas (00–18), pridėtas dūmų testų tikrinimo skyrius ir 16 pamokos/17 pamokų pavyzdžiai, kaip pavadinti failus.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "ankstesnės pamokos nuoroda“ dabar veda į 17 pamoką (anksčiau vedė į 15 pamoką), taip užbaigiant grandinę.
- **Standartizuotos modelių nuorodos, naudojant nebenaudojamus modelius.** Pakeistos visos `gpt-4o` / `gpt-4o-mini` nuorodos visame kurse (dokumentacijoje, `.env.example`, Python/.NET bloknotuose ir pavyzdžiuose) į `gpt-4.1-mini` — `gpt-4o` (visas versijas) bus nutrauktas 2026 m. 16 pamokos modelių maršrutizavimo pavyzdyje išlaikomas nedidelis/didelis kontrastas, naudojant `gpt-4.1-mini` (mažąjį) ir `gpt-4.1` (didelį). Python bloknotuose modelis dabar parenkamas iš aplinkos kintamųjų (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) užuot įrašius modelio pavadinimą tiesiogiai.

### Pastabos ir žinomi apribojimai

- **Autorizacijos dūmų testas.** Sukonfigūruokite Azure OIDC paslaptis (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ir priskirkite darbo krūvio tapatybei vaidmenį **Foundry Agent Consumer** kiekviename tiksliniame agentе arba projekto lygmeniu, kai testuojami keli agentai. Darbo eigos tapatybei nereikia kūrėjo vaidmens **Foundry User** . Žr. [testų/README.md](./tests/README.md).
- **17 pamoka skirta tik vietiniam naudojimui.** Ji neturi Foundry Responses galinio punkto, todėl dūmų testo veiksmas netaikomas; patikrinkite ją paleisdami bloknotą savo darbo stotyje.

## [Released] — 2026-07-06

Šioje laidoje kursas perkeliamas į **Azure OpenAI Responses API**, produktų pavadinimai standartizuojami kaip **Microsoft Foundry** ir **Microsoft Agent Framework (MAF)**, atsisakoma GitHub Models, atnaujinamos SDK versijos ir pridedama naujo turinio apie vietinius modelius bei kitų karkasų prieglobą Foundry aplinkoje.

### Pridėta

- **Perkėlimo įgūdis** — įdiegtas [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (iš [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) kataloge `.agents/skills/`, įskaitant jo nuorodas ir skaitytuvo scenarijų.
- **Foundry Local (paleisti modelius įrenginyje)** — nauja skiltis „Alternatyvus teikėjas: Foundry Local“ faile [00-course-setup/README.md](./00-course-setup/README.md) apie diegimą (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`ir susiejimą `FoundryLocalManager` su Microsoft Agent Framework per `OpenAIChatClient`.
- **LangChain agentų priegloba / LangGraph agentų priegloba Microsoft Foundry aplinkoje** — nauja skiltis faile [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ir veikiantis pavyzdys [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) naudojant `langchain-azure-ai[hosting]` ir `ResponsesHostServer` (protokolą `/responses` protokolą), remiantis [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — nauja skiltis „Realaus pasaulio pavyzdys: Microsoft Project Opal“ faile [15-browser-use/README.md](./15-browser-use/README.md) pristatanti Opal kaip įmonėms skirtą kompiuterio valdymo agentą ir susiejanti jį su kurso koncepcijomis (žmogus cikle, pasitikėjimas/saugumas, planavimas, įgūdžiai).
- **Antrasis 02 pamokos Python pavyzdys** — pridėtas [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (žr. „Pakeista“ — perkeltas iš ankstesnio Semantic Kernel bloknoto) ir įtrauktas į pamokos README.
- **Modeliai ir teikėjai** skiltis pridėta prie [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Pakeista

- **Chat Completions → Responses API (Python).** Pavyzdžiai, kuriuose modelis buvo iškviečiamas tiesiogiai, perkelti iš Chat Completions į Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), naudojant `OpenAI` klientą su stabiliu Azure OpenAI `/openai/v1/` galiniu punktu (nėra `api_version`). Paveikti pavyzdžiai:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — visas funkcijų iškvietimo aprašymas (įrankio schema pritaikyta Responses formatui, įrankių rezultatai grąžinami kaip `function_call_output`, `max_output_tokens`ir kt.).
- **GitHub Models → Azure OpenAI.** GitHub Models nebenaudojamas (jo veikimas nutraukiamas **2026 m. liepą**) ir nepalaiko Responses API. Visi GitHub Models kodo keliai pakeisti į Azure OpenAI / Microsoft Foundry Python ir .NET pavyzdžiuose:
  - Python: 08 pamokos darbo eigos bloknotai (`01`–`03`), 14 pamoka (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + susijusi `.md` dokumentacija ir 08 pamokos dotNET darbo eigos bloknotai/`.md` (`01`–`03`) dabar naudoja `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` su `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Ankstesnė versija `02-semantic-kernel.ipynb` perrašyta naudoti Microsoft Agent Framework su Azure OpenAI (Responses API) ir pervadinta į `02-python-agent-framework-azure-openai.ipynb`.
- **Standartizuota pagal `FoundryChatClient` + `as_agent`.** README ir bloknotų kodas, kuriame buvo nurodyta `AzureAIProjectAgentProvider` suvienodintas pagal kanoninį šabloną, naudojamą 01 pamokoje ir paties karkaso pavyzdžiuose: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` su `provider.as_agent(...)`. Atnaujinta 02–14 pamokų README failuose ir bloknotuose (pvz., 13 pamokos atminties pavyzdyje ir visuose 14 pamokos bloknotuose, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktų pavadinimai.** Pervadinta visame angliškame turinyje:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Nekeičiama: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ ir aplinkos kintamųjų pavadinimai.)
- **Priklausomybės** ([requirements.txt](../../requirements.txt)):
  - Nurodyta tiksli versija `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Nurodyta tiksli versija `openai>=1.108.1` (mažiausia, reikalinga Responses API).
  - Pašalinta `azure-ai-inference` (buvo naudojama tik perkeltuose GitHub Models pavyzdžiuose).
- **Aplinkos konfigūracija** ([.env.example](../../.env.example)): pašalinti GitHub Models kintamieji (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); pridėti `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`ir pasirenkamas `AZURE_OPENAI_API_KEY`; pavadinimai atnaujinti į Microsoft Foundry.
- **Dokumentacija** — atnaujinti [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)ir [STUDY_GUIDE.md](./STUDY_GUIDE.md) dėl pirmiau nurodytų (sąrankos aplinkos kintamųjų, tikrinimo fragmento, teikėjų gairių ir pavadinimų).

### Pašalinta

- GitHub Models įtraukimo į naudojimą veiksmai ir aplinkos kintamieji iš sąrankos dokumentų (juos pakeitė Azure OpenAI / Microsoft Foundry).

### Saugumas / Privatumas (viešo bendrinimo išvalymas)

- Išvalytos Jupyter bloknotų vykdymo išvestys, kuriose buvo atskleistas tikras **Azure prenumeratos ID**, išteklių grupės / išteklių pavadinimai ir Bing ryšio ID, taip pat kūrėjo **vietinių failų keliai ir naudotojų vardai**, šiuose failuose:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Patikrinta, kad sekamame angliškame turinyje neliko API raktų, žetonų, prenumeratų ID ar asmeninių kelių (tarp `GITHUB_TOKEN` likusių nuorodų yra GitHub Actions žetonas darbo eigose ir GitHub MCP serverio PAT 11 pamokos sąrankoje — abu yra teisėti ir nesusiję su GitHub Models).

### Pastabos ir žinomi apribojimai

- **Nepaleista/nesukompiliuota.** Tai mokomieji pavyzdžiai, atnaujinti dėl API/pavadinimų tikslumo; jie nebuvo paleisti naudojant veikiančius Azure išteklius, o .NET pavyzdžiai šioje aplinkoje nebuvo sukompiliuoti. Patikrinkite naudodami savo Microsoft Foundry / Azure OpenAI diegimą.
- **Modelio diegimas turi palaikyti Responses API.** Naudokite tokį diegimą kaip `gpt-4.1-mini`, `gpt-4.1`arba `gpt-5.x` modelį. Senesni modeliai palaiko pagrindines Responses funkcijas, bet ne visas funkcijas.
- **Agentų karkaso versija.** Pavyzdžiai skirti naujausiai MAF versijai (`>=1.10.0`). Kanoninis agento kūrimo iškvietimas yra `client.as_agent(...)`; API patikrintos pagal paskelbtą karkaso dokumentaciją ir įdiegtą versiją. Jei naudojate kitą versiją, įsitikinkite, kad metodas joje prieinamas (`as_agent` palyginti su `create_agent`).
- **08 pamokos 04 darbo eigos bloknotas** sąmoningai išlaiko `AzureAIAgentClient` (iš `agent-framework-azure-ai`) nes jame naudojami Microsoft Foundry Agent Service priglobti įrankiai (Bing grounding, code interpreter); jis jau naudoja Responses API.
- **..NET numatytasis diegimas.** Dviejuose 08 pamokos dotNET darbo eigos pavyzdžiuose anksčiau buvo tiesiogiai nurodytas konkretus modelis; dabar pagal numatytuosius nustatymus naudojamas `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Jei pavyzdyje naudojama daugiarūšė/vaizdo įvestis, nustatykite `AZURE_OPENAI_DEPLOYMENT` į tinkamą modelį.
- **Foundry Local** pateikia su OpenAI suderinamą **Chat Completions** galinį punktą, skirtą vietiniam kūrimui; naudokite Azure OpenAI / Microsoft Foundry, jei reikia viso Responses API funkcijų rinkinio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->