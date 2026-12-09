# Pakeitimų žurnalas

Visi svarbūs **AI Agents for Beginners** kurso pakeitimai dokumentuojami šiame faile.

## [Released] — 2026-12-07

### Pridėta

- **Prisijungimo prie Azure asmenine paskyra gairės** skyriuje [Kurso sąranka](./00-course-setup/README.md), įskaitant nuomotojo pasirinkimą, pasirinktinį konkretaus nuomotojo nustatymą, prieigą prie Foundry projekto, sąrankos patikrą ir autentifikavimo trikčių šalinimą.
- **Vykdomi Foundry raginimais valdomo agento ir Copilot vykdymo aplinkos pavyzdžiai** 02 pamokoje, taip pat gairės, kuriose lyginami raginimais valdomi, nuomojami ir kitų tipų Microsoft agentai.
- **Pasirinktinės nuotolinės A2A priklausomybės** skyriuje [11 pamoka](./11-agentic-protocols/README.md), atskirtos nuo numatytojo kurso diegimo, nes jos darbo eigos bloknote demonstruojamas bendradarbiavimas tame pačiame procese.
- **Pataisytas 08 pamokos lygiagretaus kelionių planavimo pavyzdys** kad planavimo komponentas veiktų savarankiškai, kiekvienas srautu perduodamas atsakymas būtų pažymėtas vykdytojo ID, o vadovas atitiktų bloknoto išsišakojantį grafą ir paaiškintų, kada naudoti nuosekliąją priklausomybę.

### Pakeista

- **Atnaujinta kurso apžvalga ir mokymosi gairės** pagrindiniame README ir [Mokymosi vadove](./STUDY_GUIDE.md), paaiškinant Foundry, tiesioginio Azure OpenAI ir vietinio teikėjo naudojimo būdus bei pateikiant nuorodas į pamokų prielaidas.
- **Suvienodintas Foundry naudojančių Python Agent Framework bloknotų autentifikavimas** naudojant Azure CLI prisijungimo duomenis, pasirinktinai nurodant nuomotoją ir atliekant išankstines patikras, padedančias pašalinti problemas. Veikiančios Azure aplinkos nustatymai ar prisijungimo duomenys neįtraukti.
- **Atnaujintos numatytosios fiksuotos SDK priklausomybių versijos** ir atskirai dokumentuoti pasirinktiniai A2A adapteris bei SDK faile `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **11 pamokos MCP serveris perkeltas į MCP SDK 2.x `MCPServer` API**, atnaujintas jo tiesioginis klientas, kad naudotų `streamable_http_client`, ir atskirtas Chainlit demonstracinio pavyzdžio MCP 1.x priklausomybių rinkinys. Protokolo pavyzdyje demonstruojamas eigos stebėjimas ir informacijos prašymas, nenaudojant nebepalaikomų serverio inicijuojamų generavimo užklausų ar registravimo pranešimų.
- **Pataisytos bazinio patikrinimo autorizavimo gairės** kad darbo apkrovos tapatybei būtų naudojamas Foundry Agent Consumer, o ne kūrėjo Foundry User vaidmuo.

### Patikra ir apribojimai

- Dabartiniai šakninio ir atskiro Chainlit priklausomybių rinkiniai sėkmingai išspręsti naudojant `pip install --dry-run`; paskelbti paketų indeksai patvirtino, kad fiksuotos Agent Framework, Azure ir MCP versijos yra aktualios.
- Sėkmingai atlikti šeši MCP įvykių saugyklos testai. Vietinio ciklo integravimo testas su MCP SDK 2.3.0 išvardijo įrankius, priėmė informacijos prašymą, paleido visus tris serverio įrankius ir gavo eigos grįžtamuosius iškvietimus; lygiagretaus kelionių planavimo grafas taip pat sėkmingai patikrintas su Agent Framework Core 1.26.0 naudojant vietinius bandomuosius agentus.
- Ankstesnė patikra veikiančioje aplinkoje apėmė dešimt pagrindinių Python Agent Framework bloknotų ir 02 pamokos raginimais valdomo agento bei vykdymo aplinkos pavyzdžius; sėkmingai atlikti penki tiksliniai autentifikavimo testai. Ji atlikta prieš dabartinį priklausomybių atnaujinimą ir neįrodo, kad visi bloknotai veikia su dabartinėmis fiksuotomis versijomis.
- Pasirinktinė A2A paketų pora sėkmingai išlaikė priklausomybių patikras ir vietinio kliento sukūrimo testą. Nuotolinis A2A sąveikumas nebuvo išbandytas.
- Prisijungimas asmenine paskyra, vykdymas nuomojamoje Foundry aplinkoje, Azure naudojančių bloknotų vykdymas, 08 pamokos Bing ryšio darbo eiga ir nuomojamo agento diegimas nebuvo išbandyti veikiančioje aplinkoje; 08 pamokos darbo eiga išbandyta su vietiniais bandomaisiais agentais.
- Veikiančio projekto nustatymai ar prisijungimo duomenys nebuvo pridėti, o vertimo failai nebuvo pakeisti.

## [Released] — 2026-12-02

### Pridėta

- **Microsoft agentų tipų apžvalga** skyriuje [02 pamoka](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot deklaratyviųjų/pasirinktinio variklio agentų ir Microsoft Foundry raginimais valdomų, balsu valdomų bei nuomojamų agentų palyginimo lentelės; Microsoft Copilot vykdymo aplinkos (peržiūros versija) naudojimo gairės; pasirinkimo vadovas ir trys žinių patikrinimo klausimai.
- **Kryžminės nuorodos** iš [01 pamokos](./01-intro-to-ai-agents/README.md), [14 pamokos](./14-microsoft-agent-framework/README.md)ir [16 pamokos](./16-deploying-scalable-agents/README.md), taip pat nuorodos į konteksto inžineriją ir atmintį 12 bei 13 pamokose.

### Pakeista

- **02 pamokos tarnybos gairėse** dabar naudojama Microsoft Foundry Agent Service (anksčiau Azure AI Agent Service), pašalintas bendras teiginys apie viešąją peržiūros versiją, kurso V2 technologijų rinkinys atskirtas nuo senųjų gijų/vykdymo SDK pavyzdžių ir pateiktos nuorodos į dabartinę dokumentaciją.
- **16 pamokos prieglobos gairėse** dabar atskiriamas savarankiškas orkestravimas nuomojamame agente nuo Foundry valdomo orkestravimo raginimais valdomame agente. Microsoft Copilot vykdymo aplinkos peržiūros versija nerekomenduojama produkcinėms darbo apkrovoms.
- **Pataisymai pagal dabartinius šaltinius** apima Work IQ Dev Tools kaip rekomenduojamą profesionalaus programavimo būdą palaikomiems Microsoft 365 deklaratyviųjų agentų scenarijams ir Copilot Studio galimybę iš standartinės vykdymo aplinkos agento sukurti vykdymo aplinką naudojantį agentą.

### Pastabos ir žinomi apribojimai

- Foundry deklaratyviosios darbo eigos (peržiūros versija) buvo panaikintos **2026 m. gruodžio 1 d.**; apžvalgoje pateikiamos nuorodos į Microsoft Agent Framework kodu grindžiamo orkestravimo ir perkėlimo gaires.
- Šaltiniai patikrinti **2026 m. gruodžio 2 d.**. Kodo pavyzdžiai, bloknotai, priklausomybės ir CI nepakeisti. Vertimai ir išversti vaizdai po sujungimo palikti Co-op Translator.

## [Released] — 2026-07-14

Šioje laidoje atsisakoma dviejų neseniai nebepalaikomais paskelbtų modelių, likę pamokų bloknotai perkeliami į stabilią Microsoft Agent Framework API, o Python bloknotai patikrinami veikiančioje Microsoft Foundry aplinkoje.

### Pakeista

- **Atsisakyta nebepalaikomų modelių (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Ir `gpt-4.1` ir `gpt-4.1-mini` dabar nebepalaikomi (paskelbta panaikinimo data **2026 m. spalio 14 d.**). Visos nuorodos kurse (dokumentacijoje, `.env.example`, Python/.NET bloknotuose ir pavyzdžiuose) pakeistos į palaikomą `gpt-5-mini`. 16 pamokos modelių nukreipimo pavyzdyje išlaikytas mažo/didelio modelių palyginimas naudojant `gpt-5-nano` (mažą) ir `gpt-5-mini` (didelį). Įtraukti trečiųjų šalių failai ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), istorinis GitHub Models tekstas ir įgūdžio `azure-openai-to-responses` galimybių pastabos sąmoningai palikti nepakeisti.
- **14 pamokos perdavimo bloknotas perkeltas į stabilią API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) dabar naudoja `agent_framework.orchestrations.HandoffBuilder` su `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`grindžiamu srautiniu perdavimu ir `FoundryChatClient` (vietoj pašalintų iki 1.0 versijos naudotų `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` simbolių).
- **14 pamokos žmogaus įtraukimo į procesą bloknotas perkeltas į stabilią API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) dabar pristabdomas naudojant `ctx.request_info(...)` + `@response_handler` (vietoj pašalintų `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), kuriamas naudojant `WorkflowBuilder(start_executor=..., output_executors=[...])`, struktūruotą išvestį perduoda per `default_options={"response_format": ...}`ir naudoja iš anksto parengtą atsakymą, kad bloknotas veiktų be priežiūros (neblokuojant `input()`).
- **Aplinkos konfigūracija** ([.env.example](../../.env.example)): modelių diegimo pavadinimai pakeisti į `gpt-5-mini`; pridėti `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (16 pamokos nukreipimui) ir anksčiau trūkęs `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (15 pamokos naršyklės naudojimui).
- **Priklausomybės** ([requirements.txt](../../requirements.txt)): fiksuotos `agent-framework`, `agent-framework-foundry`ir `agent-framework-openai` versijos ties `~=1.10.0` kad rinkinys būtų suderintas ir patikrintas (1.11.0 versijoje yra eksperimentinių suderinamumą pažeidžiančių šių pamokų naudojamų sąsajų pakeitimų).

### Pastabos ir žinomi apribojimai

- **Patikrinta veikiančioje Microsoft Foundry aplinkoje.** Python bloknotai vykdyti be grafinės sąsajos naudojant `nbconvert` Microsoft Foundry projekte su `gpt-5-mini` (ir `gpt-5-nano` 16 pamokos nukreipimui). Savo projekte įdiekite lygiaverčius palaikomus modelius; bloknotai diegimo pavadinimą nuskaito iš `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Kai kurioms pamokoms vis dar reikia papildomų išteklių.** 05 pamokai reikia Azure AI Search; 08 pamokos Bing pagrindimo darbo eigai (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) reikia Bing ryšio ir Microsoft Foundry Agent Service nuomojamų įrankių; 13 pamokai (Cognee) ir 17 pamokai (Foundry Local) reikia atskirų vykdymo aplinkų.

## [Released] — 2026-07-13

Šioje laidoje pridedamos dvi naujos pamokos, užbaigiančios diegimo temą: agentų mastelio didinimas iki Microsoft Foundry ir mažinimas iki vienos darbo stoties. Taip pat pridedamas bazinio patikrinimo konvejeris, atnaujinta kurso navigacija, nauji besimokančiųjų įgūdžiai ir vizualinis identitetas.

### Pridėta

- **16 pamoka — Mastelį keičiančių agentų diegimas naudojant Microsoft Foundry.** Nauja pamoka [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) ir vykdomas bloknotas [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) kuriantys produkcinį klientų aptarnavimo agentą (įrankiai, RAG, atmintis, modelių nukreipimas, atsakymų kaupimas podėlyje, žmogaus patvirtinimas, vertinimo kontrolės etapas ir OpenTelemetry trasavimas), su kūrimo/diegimo/vykdymo Mermaid diagramomis, žinių patikrinimu, užduotimi ir iššūkiu.
- **17 pamoka — Vietinių DI agentų kūrimas naudojant Foundry Local ir Qwen.** Nauja pamoka [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) ir bloknotas [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) kuriantys visiškai įrenginyje veikiantį inžinerinį asistentą (Qwen funkcijų iškvietimas per Foundry Local, smėliadėžėje veikiantys failų įrankiai, vietinis RAG su Chroma, pasirinktinis vietinis MCP), su tik vietinio veikimo / vietinio RAG / įrankių iškvietimo diagramomis, žinių patikrinimu, užduotimi ir iššūkiu.
- **Bazinės patikros konvejeris.** Nauja [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) darbo eiga [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ir atskiri pamokų katalogai aplanke [tests/](./tests/README.md) skirti 01, 04, 05 ir 16 pamokų diegiamiems agentams; indeksiniame README kiekvienas katalogas susiejamas su jo pamoka ir nuomojamo agento pavadinimu. 16 pamokoje pridėtas skyrius „Įdiegto agento patikra baziniais testais“; 01/04/05 pamokose pridėta pasirinktinė nuoroda į bazinę patikrą.
- **Besimokančiųjų įgūdžiai.** Nauji Agent Skills aplanke `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (apimantys 16 ir 17 pamokų gaires)ir [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (kaip patikrinti bloknotų pavyzdžius veikiančioje Microsoft Foundry / Azure OpenAI aplinkoje).
- **Bloknotų patikros vykdyklė.** Naujas [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) kuris vykdo visus Python bloknotus be grafinės sąsajos naudodamas `nbconvert` ir išveda PASS/FAIL matricą (taip pat `results.json`). Jis automatiškai aptinka saugyklos šaknį ir Python, pagal numatytuosius nustatymus praleidžia su kursu nesusijusius bloknotus (`.venv`, `site-packages`, `translations`, įgūdžių šablonų išteklius) ir `.NET` bloknotus bei palaiko `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`ir `-Python`.
- **Kurso navigacija.** Pridėtos ankstesnės/kitos pamokos nuorodos į 11–15 pamokas (anksčiau trūko) kad visas kursas būtų susietas abiem kryptimis nuo 00 iki 18.
- **Naujos miniatiūros.** 16 ir 17 pamokų miniatiūros bei atnaujintas saugyklos socialinių tinklų vaizdas [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (dabar pristatantis dvi naujas pamokas ir `aka.ms/ai-agents-beginners` URL).
- **Priklausomybės** ([requirements.txt](../../requirements.txt)): pridėti `foundry-local-sdk` ir `chromadb` 17 pamokai.

### Pakeista

- **Pagrindinio [README.md](./README.md)** pamokų lentelė: 16 ir 17 pamokos dabar nukreipia į jų turinį (anksčiau „Netrukus“); saugyklos vaizdas atnaujintas į `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: į nuoseklų pamokų vadovą ir mokymosi kelius pridėtos 16 ir 17 pamokos bei skyrius „Įdiegtų agentų patikra baziniais testais“.
- **[AGENTS.md](./AGENTS.md)**: atnaujintas pamokų skaičius/aprašas (00–18), pridėtas bazinės patikros skyrius ir 16/17 pamokų pavyzdžių pavadinimų pavyzdžiai.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Ankstesnė pamoka“ dabar nukreipia į 17 pamoką (anksčiau į 15 pamoką)ir taip užbaigia grandinę.
- **Standartizuotos nuorodos į modelius, naudojant nenusidėvėjusius modelius.** Pakeistos visos `gpt-4o` / `gpt-4o-mini` nuorodos visame kurse (dokumentuose, `.env.example`, Python/.NET bloknotuose ir pavyzdžiuose) į `gpt-4.1-mini` — `gpt-4o` (visos versijos) bus pašalintas 2026 m. 16 pamokos modelių maršrutizavimo pavyzdyje išlaikomas mažo/didelio modelio palyginimas, naudojant `gpt-4.1-mini` (mažą) ir `gpt-4.1` (didelį). Python bloknotai dabar parenka modelį pagal aplinkos kintamuosius (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) užuot naudoję kode įrašytą modelio pavadinimą.

### Pastabos ir žinomi apribojimai

- **Pirminio patikrinimo autorizavimas.** Sukonfigūruokite Azure OIDC slaptuosius duomenis (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ir priskirkite darbo krūvio tapatybei **Foundry Agent Consumer** kiekviename tiksliniame agente arba projekto lygmeniu, kai tikrinate kelis agentus. Darbo eigos tapatybei nereikia kūrėjo **Foundry User** vaidmens. Žr. [tests/README.md](./tests/README.md).
- **17 pamoka skirta tik vietiniam vykdymui.** Ji neturi Foundry Responses galinio punkto, todėl pirminio patikrinimo veiksmas netaikomas; patikrinkite ją paleisdami bloknotą savo darbo stotyje.

## [Released] — 2026-07-06

Šiame leidime kursas perkeliamas į **Azure OpenAI Responses API**, produktų pavadinimai standartizuojami į **Microsoft Foundry** ir **Microsoft Agent Framework (MAF)**, atsisakoma GitHub Models, atnaujinamos SDK versijos ir pridedamas naujas turinys apie vietinius modelius bei kitų karkasų prieglobą Foundry aplinkoje.

### Pridėta

- **Migravimo įgūdis** — Įdiegtas [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) agento įgūdis (iš [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) į `.agents/skills/`, įskaitant jo nuorodų medžiagą ir skenavimo scenarijų.
- **Foundry Local (modelių vykdymas įrenginyje)** — Naujas skyrius „Alternatyvus teikėjas: Foundry Local“ faile [00-course-setup/README.md](./00-course-setup/README.md) apie diegimą (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`ir prijungimą `FoundryLocalManager` prie Microsoft Agent Framework per `OpenAIChatClient`.
- **LangChain priegloba / LangGraph agentai Microsoft Foundry aplinkoje** — Naujas skyrius faile [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ir vykdomas pavyzdys [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) naudojant `langchain-azure-ai[hosting]` ir `ResponsesHostServer` (protokolą `/responses` skirtą), remiantis [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Naujas skyrius „Realus pavyzdys: Microsoft Project Opal“ faile [15-browser-use/README.md](./15-browser-use/README.md) pristatantis Opal kaip įmonėms skirtą kompiuterio naudojimo agentą ir susiejantis jį su kurso sąvokomis (žmogaus dalyvavimu procese, pasitikėjimu/saugumu, planavimu, įgūdžiais).
- **Antrasis 02 pamokos Python pavyzdys** — Pridėtas [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (žr. „Pakeista“ — perkeltas iš ankstesnio Semantic Kernel bloknoto) ir į jį pridėta nuoroda pamokos README faile.
- **Modeliai ir teikėjai** skyrius pridėtas į [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Pakeista

- **Chat Completions → Responses API (Python).** Pavyzdžiai, kurie tiesiogiai kreipėsi į modelį, perkelti iš Chat Completions į Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), naudojant `OpenAI` klientą su stabilios Azure OpenAI `/openai/v1/` versijos galiniu punktu (be `api_version`). Pakeisti pavyzdžiai:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — visas funkcijų iškvietimo vadovas (įrankio schema supaprastinta pagal Responses formatą, įrankio rezultatai grąžinami kaip `function_call_output`, `max_output_tokens`ir t. t.).
- **GitHub Models → Azure OpenAI.** GitHub Models yra nebepalaikoma (bus pašalinta **2026 m. liepą**) ir nepalaiko Responses API. Visos GitHub Models kodo šakos Python ir .NET pavyzdžiuose pakeistos į Azure OpenAI / Microsoft Foundry:
  - Python: 08 pamokos darbo eigos bloknotai (`01`–`03`), 14 pamoka (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` ir susiję `.md` dokumentai bei 08 pamokos dotNET darbo eigos bloknotai/`.md` (`01`–`03`) dabar naudoja `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` su `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Ankstesnis `02-semantic-kernel.ipynb` perrašytas naudoti Microsoft Agent Framework su Azure OpenAI (Responses API) ir pervadintas į `02-python-agent-framework-azure-openai.ipynb`.
- **Standartizuota į `FoundryChatClient` + `as_agent`.** README ir bloknotų kodas, kuriame buvo nuorodų į `AzureAIProjectAgentProvider` standartizuotas pagal 01 pamokoje ir paties karkaso pavyzdžiuose naudojamą kanoninį šabloną: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` su `provider.as_agent(...)`. Atnaujinti 02–14 pamokų README failai ir bloknotai (pvz., 13 pamokos atmintis, visi 14 pamokos bloknotai, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktų pavadinimai.** Visame angliškame turinyje pervadinta:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Nepakeista: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ ir aplinkos kintamųjų pavadinimai.)
- **Priklausomybės** ([requirements.txt](../../requirements.txt)):
  - Užfiksuotos versijos: `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Užfiksuota versija: `openai>=1.108.1` (minimali Responses API reikalinga versija).
  - Pašalinta `azure-ai-inference` (buvo naudojama tik perkeltuose GitHub Models pavyzdžiuose).
- **Aplinkos konfigūracija** ([.env.example](../../.env.example)): pašalinti GitHub Models kintamieji (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); pridėti `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`ir pasirinktinis `AZURE_OPENAI_API_KEY`; pavadinimai atnaujinti į Microsoft Foundry.
- **Dokumentai** — Atnaujinti [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)ir [STUDY_GUIDE.md](./STUDY_GUIDE.md) atsižvelgiant į pirmiau nurodytus pakeitimus (sąrankos aplinkos kintamieji, tikrinimo kodo fragmentas, teikėjų gairės, pavadinimai).

### Pašalinta

- GitHub Models parengimo veiksmai ir aplinkos kintamieji iš sąrankos dokumentų (pakeista į Azure OpenAI / Microsoft Foundry).

### Saugumas / Privatumas (parengimas viešam bendrinimui)

- Išvalytos Jupyter bloknotų vykdymo išvestys, kuriose buvo atskleisti tikri **Azure prenumeratos ID**, išteklių grupės / išteklių pavadinimai, Bing ryšio ID ir kūrėjo **vietinių failų keliai bei naudotojų vardai**, šiuose failuose:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Patikrinta, kad versijų kontrolėje esančiame angliškame turinyje neliko API raktų, prieigos žetonų, prenumeratų ID ar asmeninių kelių (likusios `GITHUB_TOKEN` nuorodos yra GitHub Actions prieigos žetonas darbo eigose ir GitHub MCP serverio PAT 11 pamokos sąrankoje — abu teisėti ir nesusiję su GitHub Models).

### Pastabos ir žinomi apribojimai

- **Nevykdyta/nekompiliuota.** Tai mokomieji pavyzdžiai, atnaujinti dėl API/pavadinimų teisingumo; jie nebuvo vykdyti su veikiančiais Azure ištekliais, o .NET pavyzdžiai šioje aplinkoje nebuvo kompiliuoti. Patikrinkite naudodami savo Microsoft Foundry / Azure OpenAI dieginį.
- **Modelio dieginys turi palaikyti Responses API.** Naudokite dieginį, pvz., `gpt-4.1-mini`, `gpt-4.1`, arba `gpt-5.x` modelį. Senesni modeliai palaiko pagrindines Responses funkcijas, bet ne visas galimybes.
- **Agentų karkaso versija.** Pavyzdžiai skirti naujausiai MAF versijai (`>=1.10.0`). Kanoninis agento kūrimo iškvietimas yra `client.as_agent(...)`; API patikrintos pagal paskelbtus karkaso dokumentus ir įdiegtą komponavimo versiją. Jei užfiksuojate kitą versiją, patikrinkite, ar metodai prieinami (`as_agent` arba `create_agent`).
- **08 pamokos darbo eigos bloknotas 04** sąmoningai išlaiko `AzureAIAgentClient` (iš `agent-framework-azure-ai`) nes naudoja Microsoft Foundry Agent Service priglobtus įrankius (Bing grindimą, kodo interpretatorių); jis jau pagrįstas Responses.
- **.NET numatytasis dieginys.** Dviejuose 08 pamokos dotNET darbo eigos pavyzdžiuose anksčiau buvo tiesiogiai įrašytas konkretus modelis; dabar pagal numatytuosius nustatymus naudojamas `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Jei pavyzdyje naudojama multimodalinė/vaizdo įvestis, nustatykite `AZURE_OPENAI_DEPLOYMENT` į tinkamą modelį.
- **Foundry Local** pateikia su OpenAI suderinamą **Chat Completions** galinį punktą ir yra skirtas vietiniam kūrimui; norėdami naudotis visomis Responses API funkcijomis, naudokite Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->