# Jurnal de modificări

Toate modificările importante aduse **AI Agents for Beginners** cursului sunt documentate în acest fișier.

## [Released] — 2026-12-07

### Adăugat

- **Instrucțiuni de conectare Azure cu un cont personal** în [Configurarea cursului](./00-course-setup/README.md), inclusiv selectarea și fixarea opțională a locatarului, accesul la proiectul Foundry, verificarea configurării și depanarea autentificării.
- **Exemple executabile de agenți prompt Foundry și de harness Copilot** în Lecția 02, împreună cu îndrumări care compară tipurile de agenți prompt, găzduiți și alte tipuri de agenți Microsoft.
- **Dependențe A2A la distanță opționale** în [Lecția 11](./11-agentic-protocols/README.md), separate de instalarea implicită a cursului, deoarece notebookul fluxului de lucru demonstrează colaborarea în proces.
- **A fost corectat exemplul de călătorie concurentă din Lecția 08** astfel încât planificatorul să funcționeze independent, fiecare răspuns transmis în flux să fie etichetat cu ID-ul executorului, iar ghidul să corespundă grafului de tip fan-out din notebook și să explice când trebuie folosită o dependență secvențială.

### Modificat

- **Prezentarea generală a cursului și îndrumările de învățare au fost actualizate** în fișierul README principal și în [Ghidul de studiu](./STUDY_GUIDE.md), clarificând opțiunile Foundry, Azure OpenAI direct și furnizor local și adăugând linkuri către cerințele preliminare ale lecțiilor.
- **Autentificare standardizată pentru notebookurile Python Agent Framework bazate pe Foundry** folosind acreditările Azure CLI, cu specificarea opțională a locatarului și verificări preliminare utile. Nu sunt incluse setări Azure active sau acreditări.
- **Versiunile implicite ale dependențelor SDK au fost actualizate** iar adaptorul A2A și SDK-ul opționale au fost documentate separat în `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Serverul MCP din Lecția 11 a fost migrat la MCP SDK 2.x `MCPServer` API**, și clientul direct aferent a fost actualizat pentru `streamable_http_client`, iar setul de dependențe MCP 1.x al demonstrației Chainlit a fost izolat. Exemplul de protocol demonstrează progresul și solicitarea de informații fără notificări depreciate de eșantionare sau de înregistrare inițiate de server.
- **Au fost corectate îndrumările privind autorizarea testului smoke** pentru a folosi rolul Foundry Agent Consumer pentru identitatea volumului de lucru, nu rolul Foundry User al dezvoltatorului.

### Validare și limitări

- Seturile actuale de dependențe principale și izolate Chainlit s-au rezolvat cu succes cu `pip install --dry-run`; indexurile de pachete publicate au confirmat că versiunile fixate de Agent Framework, Azure și MCP sunt actuale.
- Au trecut șase teste pentru depozitul de evenimente MCP. O rulare de integrare loopback cu MCP SDK 2.3.0 a enumerat instrumentele, a acceptat solicitarea de informații, a rulat toate cele trei instrumente de server și a primit apeluri inverse de progres; graful de călătorie concurentă a trecut, de asemenea, cu Agent Framework Core 1.26.0, folosind agenți de test locali.
- Validarea activă anterioară a acoperit zece notebookuri Python Agent Framework de bază și exemplele de agent prompt și harness din Lecția 02, trecând și cinci teste de autentificare specifice. Aceasta este anterioară actualizării actuale a dependențelor și nu confirmă că toate notebookurile trec cu versiunile fixate actuale.
- Perechea opțională de pachete A2A a trecut verificările dependențelor și construirea clientului local. Interoperabilitatea A2A la distanță nu a fost testată.
- Conectarea cu un cont personal, execuția Foundry găzduită, rulările notebookurilor bazate pe Azure, fluxul de lucru de conectare Bing din Lecția 08 și implementarea agenților găzduiți nu au fost testate activ; fluxul de lucru din Lecția 08 a fost rulat cu agenți de test locali.
- Nu au fost adăugate setări sau acreditări de proiect active, iar fișierele de traducere nu au fost modificate.

## [Released] — 2026-12-02

### Adăugat

- **Prezentare generală a tipurilor de agenți Microsoft** în [Lecția 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabele comparative pentru agenții declarativi Microsoft 365 Copilot/cu motor personalizat și agenții prompt, prompt vocal și găzduiți Microsoft Foundry; harnessul Microsoft Copilot (în previzualizare) îndrumări privind mediul de execuție; un ghid de selecție și trei întrebări de verificare a cunoștințelor.
- **Legături încrucișate** din [Lecția 01](./01-intro-to-ai-agents/README.md), [Lecția 14](./14-microsoft-agent-framework/README.md), și [Lecția 16](./16-deploying-scalable-agents/README.md), plus linkuri către ingineria contextului și memorie în Lecțiile 12 și 13.

### Modificat

- **Îndrumările privind serviciile din Lecția 02** folosesc acum Microsoft Foundry Agent Service (anterior Azure AI Agent Service), elimină afirmația generală că serviciul este în previzualizare publică și diferențiază stiva V2 a cursului de exemplele SDK legacy thread/run și oferă linkuri către documentația actuală.
- **Îndrumările privind găzduirea din Lecția 16** diferențiază acum gestionarea propriei orchestrații într-un agent găzduit de orchestrația gestionată de Foundry într-un agent prompt. Previzualizarea harnessului Microsoft Copilot nu este recomandată pentru sarcini de producție.
- **Corecțiile bazate pe sursele actuale** includ Work IQ Dev Tools ca opțiune recomandată pentru fluxuri pro-code în scenariile acceptate cu agenți declarativi Microsoft 365 și opțiunea Copilot Studio de a crea un agent bazat pe harness dintr-un agent cu harness standard.

### Note și limitări cunoscute

- Fluxurile de lucru declarative Foundry (în previzualizare) au fost retrase la **1 decembrie 2026**; prezentarea generală trimite la orchestrația bazată pe cod cu Microsoft Agent Framework și la îndrumările privind migrarea.
- Surse verificate la **2 decembrie 2026**. Exemplele de cod, notebookurile, dependențele și CI nu au fost modificate. Traducerile și imaginile traduse sunt lăsate pe seama Co-op Translator după îmbinare.

## [Released] — 2026-07-14

Această versiune trece cursul de la două modele recent depreciate, migrează notebookurile de lecție rămase la API-ul stabil Microsoft Agent Framework și validează notebookurile Python în raport cu o implementare Microsoft Foundry activă.

### Modificat

- **S-a renunțat la modelele depreciate (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Atât `gpt-4.1` cât și `gpt-4.1-mini` sunt acum depreciate (data publicată pentru retragere **14 octombrie 2026**). Au fost înlocuite toate referințele din curs (documentația, `.env.example`notebookurile Python/notebookurile și exemplele .NET) cu varianta nedepreciată `gpt-5-mini`. Exemplul de rutare a modelelor din Lecția 16 păstrează o comparație redusă/mare folosind `gpt-5-nano` (mic) și `gpt-5-mini` (mare). Fișierele terțe incluse ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), textul istoric GitHub Models și `azure-openai-to-responses` notele privind capabilitățile competenței au fost lăsate intenționat neschimbate.
- **Notebookul de transfer din Lecția 14 a fost migrat la API-ul stabil.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) folosește acum `agent_framework.orchestrations.HandoffBuilder` cu transmitere în flux bazată pe `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`și `FoundryChatClient` (înlocuind simbolurile eliminate din versiunile anterioare lui 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` simboluri).
- **Notebookul cu implicarea unui utilizator din Lecția 14 a fost migrat la API-ul stabil.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) se pune acum în pauză prin `ctx.request_info(...)` + `@response_handler` (înlocuind `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), se compilează cu `WorkflowBuilder(start_executor=..., output_executors=[...])`, direcționează ieșirea structurată prin `default_options={"response_format": ...}`și folosește un răspuns scriptat, astfel încât notebookul să ruleze fără supraveghere (fără blocare `input()`).
- **Configurarea mediului** ([.env.example](../../.env.example)): numele implementărilor modelului au fost schimbate în `gpt-5-mini`; s-a adăugat `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (rutarea din Lecția 16) și `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (utilizarea browserului în Lecția 15, care lipsea anterior).
- **Dependențe** ([requirements.txt](../../requirements.txt)): fixate la `agent-framework`, `agent-framework-foundry`și `agent-framework-openai` la `~=1.10.0` pentru un set coerent și validat (1.11.0 introduce modificări experimentale incompatibile pentru interfețele folosite de aceste lecții).

### Note și limitări cunoscute

- **Validat cu Microsoft Foundry activ.** Notebookurile Python au fost executate fără interfață grafică cu `nbconvert` într-un proiect Microsoft Foundry folosind `gpt-5-mini` (și `gpt-5-nano` pentru rutarea din Lecția 16). Implementați modele echivalente, nedepreciate, în propriul proiect; notebookurile citesc numele implementării din `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Unele lecții necesită în continuare resurse suplimentare.** Lecția 05 necesită Azure AI Search; fluxul de lucru de fundamentare Bing din Lecția 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) necesită o conexiune Bing și instrumente găzduite Microsoft Foundry Agent Service; Lecția 13 (Cognee) și Lecția 17 (Foundry Local) au nevoie de propriile medii de execuție.

## [Released] — 2026-07-13

Această versiune adaugă două lecții noi care completează parcursul de implementare — extinderea agenților cu Microsoft Foundry și reducerea lor la o singură stație de lucru — precum și o conductă de test smoke, navigare actualizată în curs, competențe noi pentru cursanți și branding actualizat.

### Adăugat

- **Lecția 16 — Implementarea agenților scalabili cu Microsoft Foundry.** Lecție nouă [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) și notebook executabil [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) pentru construirea unui agent de asistență pentru clienți pregătit pentru producție (instrumente, RAG, memorie, rutarea modelelor, memorarea în cache a răspunsurilor, aprobare umană, o etapă de evaluare și trasare OpenTelemetry), cu diagrame Mermaid pentru mediile de dezvoltare/implementare/și execuție, verificare a cunoștințelor, temă și provocare.
- **Lecția 17 — Crearea agenților AI locali cu Foundry Local și Qwen.** Lecție nouă [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) și notebookul [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) pentru construirea unui asistent de inginerie care rulează integral pe dispozitiv (apeluri de funcții Qwen prin Foundry Local, instrumente pentru fișiere în sandbox, RAG local cu Chroma, MCP local opțional), cu diagrame doar locale pentru / RAG local / și apeluri de instrumente, verificare a cunoștințelor, temă și provocare.
- **Conductă de test smoke.** Nou [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) flux de lucru [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) plus cataloage pentru fiecare lecție în [tests/](./tests/README.md) pentru agenții implementabili din Lecțiile 01, 04, 05 și 16, cu un fișier README index care asociază fiecare catalog cu lecția și numele agentului găzduit. Lecția 16 primește secțiunea „Validarea unui agent implementat cu teste smoke”; Lecțiile 01/04/și 05 primesc un link opțional către testul smoke.
- **Competențe pentru cursanți.** Competențe Agent noi în `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (pentru a grupa îndrumările din Lecțiile 16 și 17), și [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (despre validarea exemplelor din notebookuri în raport cu un Microsoft Foundry activ / configurarea Azure OpenAI).
- **Program de rulare pentru validarea notebookurilor.** Nou [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) care execută fără interfață grafică fiecare notebook Python cu `nbconvert` și afișează o matrice TRECUT/EȘUAT (plus `results.json`). Detectează automat rădăcina depozitului și Python și exclude notebookurile care nu țin de curs (`.venv`, `site-packages`, `translations`, precum și resursele șablonului de competențe) și `.NET` notebookurile în mod implicit și acceptă `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, precum și `-Python`.
- **Navigarea în curs.** Au fost adăugate linkuri Lecția anterioară/Lecția următoare pentru Lecțiile 11–15 (care lipseau anterior) astfel încât întregul curs să formeze un lanț 00 → 18 în ambele direcții.
- **Miniaturi noi.** Miniaturi pentru Lecțiile 16 și 17, plus o imagine socială actualizată a depozitului [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (care promovează acum cele două lecții noi și `aka.ms/ai-agents-beginners` URL).
- **Dependențe** ([requirements.txt](../../requirements.txt)): s-au adăugat `foundry-local-sdk` și `chromadb` pentru Lecția 17.

### Modificat

- **Principal [README.md](./README.md)** tabelul lecțiilor: Lecțiile 16 și 17 trimit acum la conținutul lor (anterior „În curând”); imaginea depozitului a fost actualizată la `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: s-au adăugat Lecțiile 16 și 17 în ghidul detaliat al lecțiilor și în traseele de învățare, precum și o secțiune „Validarea agenților implementați cu teste smoke”.
- **[AGENTS.md](./AGENTS.md)**: numărul de lecții a fost actualizat/descriere (00–18), s-a adăugat o secțiune de validare prin teste smoke și exemple de denumire a mostrelor pentru Lecțiile 16/și 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "„Lecția anterioară” trimite acum la Lecția 17 (era Lecția 15), completând lanțul.
- **Referințe standardizate la modele care nu sunt depreciate.** Am înlocuit toate `gpt-4o` / `gpt-4o-mini` referințele din curs (documentație, `.env.example`, caiete Python/și exemple .NET) cu `gpt-4.1-mini` — `gpt-4o` (toate versiunile) va fi retras în 2026. Exemplul de rutare a modelelor din Lecția 16 păstrează un/contrast mare folosind `gpt-4.1-mini` (modelul mic) și `gpt-4.1` (modelul mare). Caietele Python selectează acum modelul din variabilele de mediu (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) în loc să fixeze numele unui model în cod.

### Note și limitări cunoscute

- **Testarea rapidă a autorizării.** Configurați secretele OIDC Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) și atribuiți identitatea volumului de lucru **Foundry Agent Consumer** fiecărui agent vizat sau la nivel de proiect când testați mai mulți agenți. Identitatea fluxului de lucru nu are nevoie de rolul de **Foundry User** . Consultați [README-ul testelor/README.md](./tests/README.md).
- **Lecția 17 este doar locală.** Nu are un endpoint Foundry Responses, așadar acțiunea de testare rapidă nu se aplică; validați-o rulând caietul pe stația de lucru.

## [Released] — 2026-07-06

Această versiune migrează cursul la **Azure OpenAI Responses API**, standardizează denumirile produselor la **Microsoft Foundry** și la **Microsoft Agent Framework (MAF)**, retrage GitHub Models, actualizează versiunile SDK și adaugă conținut nou despre modele locale și găzduirea altor cadre de lucru pe Foundry.

### Adăugate

- **Competență de migrare** — S-a instalat [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (din [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) în `.agents/skills/`, inclusiv referințele și scriptul de scanare.
- **Foundry Local (rulează modele pe dispozitiv)** — Secțiune nouă „Furnizor alternativ: Foundry Local” în [00-course-setup/README.md](./00-course-setup/README.md) care acoperă instalarea (`winget` / `brew`), `foundry model run`, descărcarea `foundry-local-sdk`și conectarea `FoundryLocalManager` la Microsoft Agent Framework prin `OpenAIChatClient`.
- **Găzduirea agenților LangChain / și LangGraph pe Microsoft Foundry** — Secțiune nouă în [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) plus un exemplu executabil [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) care folosește `langchain-azure-ai[hosting]` și `ResponsesHostServer` (protocolul `/responses` protocolului), bazată pe [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Secțiune nouă „Exemplu din lumea reală: Microsoft Project Opal” în [15-browser-use/README.md](./15-browser-use/README.md) care prezintă Opal ca agent de utilizare a computerului pentru companii și îl corelează cu conceptele cursului (interacțiunea cu o persoană în buclă, încredere/securitate, planificare, Skills).
- **Al doilea exemplu Python pentru Lecția 02** — S-a adăugat [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (consultați „Modificate” — migrat din vechiul caiet Semantic Kernel) și adăugat un link către acesta în README-ul lecției.
- **Modele și furnizori** secțiune adăugată în [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Modificate

- **Chat Completions → Responses API (Python).** Exemplele care apelau direct modelul au fost migrate de la Chat Completions la Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), folosind clientul `OpenAI` pentru endpointul Azure OpenAI stabil `/openai/v1/` endpoint (nu `api_version`). Exemplele afectate includ:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — prezentarea completă a apelării funcțiilor (schema instrumentului a fost adaptată la formatul Responses, iar rezultatele instrumentelor sunt returnate ca `function_call_output`, `max_output_tokens`, etc.).
- **GitHub Models → Azure OpenAI.** GitHub Models este depreciat (și va fi retras în **iulie 2026**) și nu acceptă Responses API. Toate căile de cod GitHub Models au fost convertite la Azure OpenAI / Microsoft Foundry în exemplele Python și .NET:
  - Python: caietele fluxurilor de lucru din Lecția 08 (`01`–`03`), Lecția 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + documentație însoțitoare `.md` și caietele dotNET pentru fluxurile de lucru din Lecția 08/`.md` (`01`–`03`) folosesc acum `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` cu `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Fostul `02-semantic-kernel.ipynb` a fost rescris pentru a utiliza Microsoft Agent Framework cu Azure OpenAI (Responses API) și redenumit în `02-python-agent-framework-azure-openai.ipynb`.
- **Standardizare pe `FoundryChatClient` + `as_agent`.** Codul din README-uri și caiete care făcea referire la `AzureAIProjectAgentProvider` a fost standardizat conform modelului canonic folosit în Lecția 01 și în exemplele proprii ale cadrului de lucru: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` cu `provider.as_agent(...)`. Actualizat în README-urile și caietele Lecțiilor 02–14 (de exemplu, memoria din Lecția 13, toate caietele din Lecția 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Denumirea produselor.** Redenumite în tot conținutul în limba engleză:
  - „Azure AI Foundry” / „Azure AI Studio” → **Microsoft Foundry**
  - „Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Neschimbate: „Azure OpenAI”, „Azure AI Search”, „Azure AI Inference” și numele variabilelor de mediu.)
- **Dependențe** ([requirements.txt](../../requirements.txt)):
  - Fixată versiunea `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fixată versiunea `openai>=1.108.1` (minimă pentru Responses API).
  - Eliminat `azure-ai-inference` (era folosit numai de exemplele GitHub Models migrate).
- **Configurarea mediului** ([.env.example](../../.env.example)): s-au eliminat variabilele GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); s-au adăugat `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, precum și opțional `AZURE_OPENAI_API_KEY`; denumirile au fost actualizate la Microsoft Foundry.
- **Documentație** — Actualizate [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), și [STUDY_GUIDE.md](./STUDY_GUIDE.md) pentru cele de mai sus (variabilele de mediu pentru configurare, fragmentul de verificare, îndrumările despre furnizori și denumirile).

### Eliminate

- Pașii de integrare GitHub Models și variabilele de mediu din documentația de configurare (înlocuite de Azure OpenAI / Microsoft Foundry).

### Securitate / Confidențialitate (curățarea partajării publice)

- Au fost șterse rezultatele de execuție din caietele Jupyter, care divulgau un **ID real de abonament Azure**, grup de resurse / nume de resurse și ID-ul unei conexiuni Bing, precum și **căi locale de fișiere și nume de utilizator**, în:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- S-a verificat că în conținutul urmărit în limba engleză nu au rămas chei API, tokenuri, ID-uri de abonament sau căi personale (singurele `GITHUB_TOKEN` referințe rămase sunt tokenul GitHub Actions din fluxurile de lucru și PAT-ul serverului GitHub MCP din configurarea Lecției 11 — ambele legitime și fără legătură cu GitHub Models).

### Note și limitări cunoscute

- **Neexecutate/necompilate.** Acestea sunt exemple educaționale actualizate pentru corectitudinea denumirilor API;/nu au fost rulate cu resurse Azure active, iar exemplele .NET nu au fost compilate în acest mediu. Validați-le folosind propria implementare Microsoft Foundry / Azure OpenAI.
- **Implementarea modelului trebuie să accepte Responses API.** Folosiți o implementare precum `gpt-4.1-mini`, `gpt-4.1`, sau un `gpt-5.x` model. Modelele mai vechi acceptă funcționalitățile de bază Responses, dar nu toate funcționalitățile.
- **Versiunea cadrului de lucru pentru agenți.** Exemplele vizează cea mai recentă versiune MAF (`>=1.10.0`). Apelul canonic pentru crearea agentului este `client.as_agent(...)`; API-urile au fost validate conform documentației publicate a cadrului de lucru și unei versiuni instalate. Dacă fixați o altă versiune, verificați disponibilitatea metodelor (`as_agent` față de `create_agent`).
- **caietul 04 pentru fluxurile de lucru din Lecția 08** păstrează intenționat `AzureAIAgentClient` (din `agent-framework-azure-ai`) deoarece folosește instrumente găzduite de Microsoft Foundry Agent Service (fundamentarea Bing, interpretorul de cod); este deja bazat pe Responses.
- **.implementarea implicită .NET.** Două exemple dotNET pentru fluxurile de lucru din Lecția 08 fixau anterior un anumit model; acum folosesc implicit `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Dacă un exemplu se bazează pe intrări/vizuale, setați `AZURE_OPENAI_DEPLOYMENT` la un model adecvat.
- **Foundry Local** oferă un endpoint compatibil cu OpenAI **Chat Completions** și este destinat dezvoltării locale; utilizați Azure OpenAI / Microsoft Foundry pentru setul complet de funcționalități Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->