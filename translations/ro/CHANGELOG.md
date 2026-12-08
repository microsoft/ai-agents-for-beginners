# Jurnal de modificări

Toate modificările importante aduse cursului **AI Agents for Beginners** sunt documentate în acest fișier.

## [Lansat] — 2026-12-07

### Adăugat

- **Instrucțiuni de conectare Azure cu un cont personal** în [Configurarea cursului](./00-course-setup/README.md), inclusiv selectarea și fixarea opțională a entității găzduitoare, accesul la proiectul Foundry, verificarea configurării și depanarea autentificării.
- **Exemple executabile de agenți prompt Foundry și de harness Copilot** în Lecția 02, alături de instrucțiuni care compară agenții prompt, găzduiți și alte tipuri de agenți Microsoft.
- **Dependențe A2A la distanță opționale** în [Lecția 11](./11-agentic-protocols/README.md), separate de instalarea implicită a cursului, deoarece notebookul cu fluxul de lucru demonstrează colaborarea în cadrul aceluiași proces.
- **Corectarea exemplului de călătorie concurentă din Lecția 08**, astfel încât planificatorul să funcționeze independent, fiecare răspuns transmis în flux să fie etichetat cu ID-ul executorului, iar ghidul să corespundă grafului de tip fan-out din notebook și să explice când trebuie folosită o dependență secvențială.

### Modificat

- **Reîmprospătarea prezentării generale a cursului și a îndrumărilor de învățare** din README-ul principal și [Ghidul de studiu](./STUDY_GUIDE.md), clarificând opțiunile Foundry, Azure OpenAI direct și furnizor local și adăugând linkuri către cerințele preliminare ale lecțiilor.
- **Standardizarea autentificării pentru notebookurile Python Agent Framework bazate pe Foundry** cu acreditări Azure CLI, selectarea opțională a entității găzduitoare și verificări prealabile utile. Nu sunt incluse setări sau acreditări Azure active.
- **Actualizarea versiunilor fixate ale dependențelor SDK implicite** și documentarea separată a adaptorului și SDK-ului A2A opționale în `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrarea serverului MCP din Lecția 11 la API-ul `MCPServer` din MCP SDK 2.x**, reîmprospătarea clientului direct pentru `streamable_http_client` și izolarea setului de dependențe MCP 1.x al demonstrației Chainlit. Exemplul de protocol demonstrează progresul și solicitarea de informații fără notificările depreciate de eșantionare inițiată de server sau de înregistrare în jurnal.
- **Corectarea instrucțiunilor de autorizare pentru testele rapide**, astfel încât să folosească Foundry Agent Consumer pentru identitatea volumului de lucru, în locul rolului Foundry User al dezvoltatorului.

### Validare și limitări

- Seturile actuale de dependențe din directorul rădăcină și din Chainlit izolat s-au rezolvat cu succes folosind `pip install --dry-run`; indexurile de pachete publicate au confirmat că versiunile fixate de Agent Framework, Azure și MCP sunt actuale.
- Au trecut șase teste pentru magazinul de evenimente MCP. O rulare de integrare loopback cu MCP SDK 2.3.0 a enumerat instrumentele, a acceptat solicitarea de informații, a rulat toate cele trei instrumente ale serverului și a primit apeluri inverse de progres; graful de călătorie concurentă a trecut, de asemenea, cu Agent Framework Core 1.26.0 folosind agenți de testare locali.
- Validarea live anterioară a acoperit zece notebookuri Python Agent Framework de bază și exemplele de agent prompt și harness din Lecția 02, iar cinci teste de autentificare specifice au trecut. Aceasta precedă actualizarea actuală a dependențelor și nu confirmă că toate notebookurile trec cu versiunile fixate actuale.
- Perechea de pachete A2A opționale a trecut verificările de dependențe și construirea clientului local. Interoperabilitatea A2A la distanță nu a fost testată.
- Conectarea cu un cont personal, execuția Foundry găzduită, rulările de notebookuri bazate pe Azure, fluxul de lucru pentru conexiunea Bing din Lecția 08 și implementarea agentului găzduit nu au fost testate live; fluxul de lucru din Lecția 08 a fost verificat cu agenți de testare locali.
- Nu au fost adăugate setări de proiect active sau acreditări, iar fișierele de traducere nu au fost modificate.

## [Lansat] — 2026-12-02

### Adăugat

- **Prezentare generală a tipurilor de agenți Microsoft** în [Lecția 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabele comparative pentru agenții declarativi și cu motor personalizat Microsoft 365 Copilot, precum și pentru agenții prompt, prompt cu voce și găzduiți Microsoft Foundry; instrucțiuni despre mediul de execuție Microsoft Copilot harness (previzualizare); un ghid de selecție și trei întrebări de verificare a cunoștințelor.
- **Linkuri încrucișate** din [Lecția 01](./01-intro-to-ai-agents/README.md), [Lecția 14](./14-microsoft-agent-framework/README.md) și [Lecția 16](./16-deploying-scalable-agents/README.md), plus linkuri către ingineria contextului și memorie în Lecțiile 12 și 13.

### Modificat

- **Instrucțiunile despre servicii din Lecția 02** folosesc acum Microsoft Foundry Agent Service (fostul Azure AI Agent Service), elimină afirmația generalizată privind previzualizarea publică, diferențiază stiva V2 a cursului de exemplele SDK vechi bazate pe thread/run și includ linkuri către documentația actuală.
- **Instrucțiunile de găzduire din Lecția 16** diferențiază acum gestionarea orchestration-ului de către utilizator într-un agent găzduit de orchestration-ul gestionat de Foundry într-un agent prompt. Previzualizarea Microsoft Copilot harness nu este recomandată pentru sarcini de producție.
- **Corectările bazate pe surse actuale** includ Work IQ Dev Tools ca opțiune recomandată de dezvoltare profesională pentru scenariile acceptate cu agenți declarativi Microsoft 365 și opțiunea Copilot Studio de a crea un agent bazat pe harness pornind de la un agent cu harness standard.

### Note și limitări cunoscute

- Fluxurile de lucru declarative Foundry (previzualizare) au fost retrase la **1 decembrie 2026**; prezentarea generală indică orchestration-ul bazat pe cod cu Microsoft Agent Framework și instrucțiunile de migrare.
- Sursele au fost verificate la **2 decembrie 2026**. Exemplele de cod, notebookurile, dependențele și CI nu s-au modificat. Traducerile și imaginile traduse sunt lăsate în seama Co-op Translator după îmbinare.

## [Lansat] — 2026-07-14

Această versiune elimină utilizarea a două modele depreciate recent, migrează notebookurile rămase din lecții la API-ul stabil Microsoft Agent Framework și validează notebookurile Python printr-o implementare Microsoft Foundry activă.

### Modificat

- **Eliminarea modelelor depreciate (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Atât `gpt-4.1`, cât și `gpt-4.1-mini` sunt acum depreciate (data publicată pentru retragere este **14 octombrie 2026**). Toate referințele din curs (documentație, `.env.example`, notebookuri și exemple Python/.NET) au fost înlocuite cu `gpt-5-mini`, care nu este depreciat. Exemplul de rutare a modelelor din Lecția 16 păstrează contrastul dintre un model mic și unul mare folosind `gpt-5-nano` (mic) și `gpt-5-mini` (mare). Fișierele terțe incluse ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), textul istoric despre GitHub Models și notele despre capabilitățile abilității `azure-openai-to-responses` au fost lăsate intenționat neschimbate.
- **Notebookul de predare a controlului din Lecția 14 a fost migrat la API-ul stabil.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) folosește acum `agent_framework.orchestrations.HandoffBuilder` cu `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, transmisie în flux bazată pe `event.type` și `FoundryChatClient` (înlocuind simbolurile `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` eliminate înainte de versiunea 1.0).
- **Notebookul cu intervenția umană din Lecția 14 a fost migrat la API-ul stabil.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) face acum o pauză prin `ctx.request_info(...)` + `@response_handler` (înlocuind `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`, care au fost eliminate), construiește cu `WorkflowBuilder(start_executor=..., output_executors=[...])`, gestionează ieșirea structurată prin `default_options={"response_format": ...}` și folosește un răspuns scriptat, astfel încât notebookul să ruleze fără supraveghere (fără `input()` blocant).
- **Configurarea mediului** ([.env.example](../../.env.example)): numele implementărilor de modele au fost schimbate în `gpt-5-mini`; au fost adăugate `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (rutarea din Lecția 16) și `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, care lipsea anterior (browser-use din Lecția 15).
- **Dependențe** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` și `agent-framework-openai` au fost fixate la `~=1.10.0` pentru un set coerent și validat (versiunea 1.11.0 introduce modificări experimentale incompatibile în interfețele folosite de aceste lecții).

### Note și limitări cunoscute

- **Validat cu Microsoft Foundry activ.** Notebookurile Python au fost executate fără interfață grafică folosind `nbconvert` împotriva unui proiect Microsoft Foundry cu `gpt-5-mini` (și `gpt-5-nano` pentru rutarea din Lecția 16). Implementați modele echivalente, nedepreciate, în propriul proiect; notebookurile citesc numele implementării din `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Unele lecții necesită în continuare resurse suplimentare.** Lecția 05 necesită Azure AI Search; fluxul de lucru cu Bing grounding din Lecția 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) necesită o conexiune Bing și instrumente găzduite Microsoft Foundry Agent Service; Lecția 13 (Cognee) și Lecția 17 (Foundry Local) au nevoie de propriile medii de execuție.

## [Lansat] — 2026-07-13

Această versiune adaugă două lecții noi care completează parcursul de implementare — scalarea agenților până la Microsoft Foundry și reducerea lor la o singură stație de lucru — precum și o conductă de teste rapide, navigare reîmprospătată în curs, noi abilități pentru cursanți și branding actualizat.

### Adăugat

- **Lecția 16 — Implementarea agenților scalabili cu Microsoft Foundry.** Noua lecție [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) și notebookul executabil [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) construiesc un agent de asistență pentru clienți pregătit pentru producție (instrumente, RAG, memorie, rutarea modelelor, memorarea în cache a răspunsurilor, aprobare umană, poartă de evaluare și trasare OpenTelemetry), cu diagrame Mermaid pentru dezvoltare/implementare/mediu de execuție, o verificare a cunoștințelor, o temă și o provocare.
- **Lecția 17 — Crearea de agenți AI locali cu Foundry Local și Qwen.** Noua lecție [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) și notebookul [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) construiesc un asistent de inginerie complet local (apelarea funcțiilor Qwen prin Foundry Local, instrumente de fișiere izolate, RAG local cu Chroma și MCP local opțional), cu diagrame doar local/local-RAG/apelare de instrumente, o verificare a cunoștințelor, o temă și o provocare.
- **Conductă de teste rapide.** Noul flux de lucru [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml), împreună cu cataloagele fiecărei lecții din [tests/](./tests/README.md), acoperă agenții implementabili din Lecțiile 01, 04, 05 și 16; un README index asociază fiecare catalog cu lecția și numele agentului găzduit. Lecția 16 primește o secțiune „Validarea unui agent implementat cu teste rapide”; Lecțiile 01/04/05 primesc un link opțional către testele rapide.
- **Abilități pentru cursanți.** Abilități noi pentru agenți în `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (care reunește instrucțiunile din Lecțiile 16 și 17) și [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (cum să validezi exemplele din notebookuri folosind o configurare Microsoft Foundry / Azure OpenAI activă).
- **Script de validare a notebookurilor.** Noul [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) execută fiecare notebook Python fără interfață grafică folosind `nbconvert` și afișează o matrice PASS/FAIL (plus `results.json`). Detectează automat rădăcina depozitului și Python, exclude implicit notebookurile care nu fac parte din curs (`.venv`, `site-packages`, `translations`, elementele șablon ale abilităților) și notebookurile `.NET` și acceptă `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` și `-Python`.
- **Navigarea în curs.** Au fost adăugate linkuri către lecția anterioară/următoare pentru Lecțiile 11–15 (care lipseau anterior), astfel încât întregul curs să fie conectat în ambele direcții, de la 00 la 18.
- **Miniaturi noi.** Miniaturi pentru Lecțiile 16 și 17, precum și o imagine socială reîmprospătată a depozitului [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (care promovează acum cele două lecții noi și adresa URL `aka.ms/ai-agents-beginners`).
- **Dependențe** ([requirements.txt](../../requirements.txt)): au fost adăugate `foundry-local-sdk` și `chromadb` pentru Lecția 17.

### Modificat

- Tabelul lecțiilor din **[README.md](./README.md) principal**: Lecțiile 16 și 17 trimit acum la conținutul lor (anterior apărea „În curând”); imaginea depozitului a fost actualizată la `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: Lecțiile 16 și 17 au fost adăugate în ghidul detaliat al lecțiilor și în traseele de învățare, precum și o secțiune „Validarea agenților implementați cu teste rapide”.
- **[AGENTS.md](./AGENTS.md)**: numărul și descrierea lecțiilor au fost actualizate (00–18), a fost adăugată o secțiune de validare prin teste rapide și au fost adăugate exemple de denumire a mostrelor din Lecțiile 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: „Lecția anterioară” trimite acum la Lecția 17 (înainte trimitea la Lecția 15), închizând seria.
- **Referințe standardizate la modele care nu sunt depreciate.** Toate referințele `gpt-4o` / `gpt-4o-mini` din întregul curs (documentație, `.env.example`, notebookuri și exemple Python/.NET) au fost înlocuite cu `gpt-4.1-mini` — `gpt-4o` (toate versiunile) va fi retras în 2026. Exemplul de rutare a modelelor din Lecția 16 păstrează contrastul dintre un model mic și unul mare, folosind `gpt-4.1-mini` (mic) și `gpt-4.1` (mare). Notebookurile Python selectează acum modelul din variabilele de mediu (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`), în loc să aibă numele modelului hardcodat.

### Note și limitări cunoscute

- **Autorizarea testului smoke.** Configurați secretele Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) și atribuiți identității de încărcare **Foundry Agent Consumer** pentru fiecare agent țintă sau la nivel de proiect când testați mai mulți agenți. Identitatea fluxului de lucru nu are nevoie de rolul de **Foundry User** al dezvoltatorului. Consultați [tests/README.md](./tests/README.md).
- **Lecția 17 este doar locală.** Nu are un endpoint Foundry Responses, așadar acțiunea de test smoke nu se aplică; validați-o rulând notebookul pe stația de lucru.

## [Lansată] — 2026-07-06

Această versiune migrează cursul la **Azure OpenAI Responses API**, standardizează denumirile produselor la **Microsoft Foundry** și **Microsoft Agent Framework (MAF)**, retrage GitHub Models, actualizează versiunile SDK și adaugă conținut nou despre modele locale și găzduirea altor frameworkuri în Foundry.

### Adăugat

- **Competență de migrare** — A fost instalată competența Agent [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (din [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) în `.agents/skills/`, împreună cu referințele și scriptul de scanare.
- **Foundry Local (rularea modelelor pe dispozitiv)** — Secțiune nouă „Furnizor alternativ: Foundry Local” în [00-course-setup/README.md](./00-course-setup/README.md), care prezintă instalarea (`winget` / `brew`), `foundry model run`, `foundry-local-sdk` și conectarea `FoundryLocalManager` la Microsoft Agent Framework prin `OpenAIChatClient`.
- **Găzduirea agenților LangChain / LangGraph în Microsoft Foundry** — Secțiune nouă în [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md), precum și un exemplu executabil [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py), care folosește `langchain-azure-ai[hosting]` și `ResponsesHostServer` (protocolul `/responses`), pe baza [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Secțiune nouă „Exemplu din lumea reală: Microsoft Project Opal” în [15-browser-use/README.md](./15-browser-use/README.md), care prezintă Opal ca agent de utilizare a computerului pentru companii și îl corelează cu conceptele cursului (intervenția umană, încredere/securitate, planificare, Skills).
- **Al doilea exemplu Python pentru Lecția 02** — A fost adăugat [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (consultați „Modificat” — migrat din fostul notebook Semantic Kernel) și a fost inclus un link către acesta în README-ul lecției.
- A fost adăugată secțiunea **Modele și furnizori** în [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Modificat

- **Chat Completions → Responses API (Python).** Exemplele care apelau direct modelul au fost migrate de la Chat Completions la Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), folosind clientul `OpenAI` cu endpointul stabil Azure OpenAI `/openai/v1/` (fără `api_version`). Exemplele afectate includ:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — ghidul complet despre apelarea funcțiilor (schema instrumentului a fost simplificată la formatul Responses, rezultatele instrumentelor sunt returnate ca `function_call_output`, `max_output_tokens` etc.).
- **GitHub Models → Azure OpenAI.** GitHub Models este depreciat (va fi retras în **iulie 2026**) și nu acceptă Responses API. Toate căile de cod GitHub Models au fost convertite la Azure OpenAI / Microsoft Foundry în exemplele Python și .NET:
  - Python: notebookurile de flux de lucru din Lecția 08 (`01`–`03`), Lecția 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` și documentația aferentă `.md`; notebookurile/`.md` de flux de lucru dotNET din Lecția 08 (`01`–`03`) folosesc acum `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` cu `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Fostul `02-semantic-kernel.ipynb` a fost rescris pentru a folosi Microsoft Agent Framework cu Azure OpenAI (Responses API) și redenumit în `02-python-agent-framework-azure-openai.ipynb`.
- **Standardizare la `FoundryChatClient` + `as_agent`.** Codul din README-uri și notebookuri care făcea referire la `AzureAIProjectAgentProvider` a fost standardizat după modelul canonic folosit în Lecția 01 și în exemplele proprii ale frameworkului: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` cu `provider.as_agent(...)`. Actualizat în README-urile și notebookurile din Lecțiile 02–14 (de ex., memoria din Lecția 13, toate notebookurile din Lecția 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Denumirile produselor.** Au fost redenumite în întregul conținut în limba engleză:
  - „Azure AI Foundry” / „Azure AI Studio” → **Microsoft Foundry**
  - „Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Neschimbate: „Azure OpenAI”, „Azure AI Search”, „Azure AI Inference” și numele variabilelor de mediu.)
- **Dependențe** ([requirements.txt](../../requirements.txt)):
  - Au fost fixate versiunile pentru `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - A fost fixată versiunea pentru `openai>=1.108.1` (versiunea minimă necesară pentru Responses API).
  - A fost eliminat `azure-ai-inference` (era folosit doar de exemplele GitHub Models migrate).
- **Configurarea mediului** ([.env.example](../../.env.example)): au fost eliminate variabilele GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); au fost adăugate `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` și `AZURE_OPENAI_API_KEY` opțional; denumirile au fost actualizate la Microsoft Foundry.
- **Documentație** — Au fost actualizate [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) și [STUDY_GUIDE.md](./STUDY_GUIDE.md) în conformitate cu cele de mai sus (variabile de mediu pentru configurare, fragment de cod de verificare, îndrumări pentru furnizori, denumiri).

### Eliminat

- Pașii de integrare GitHub Models și variabilele de mediu din documentația de configurare (înlocuite de Azure OpenAI / Microsoft Foundry).

### Securitate / Confidențialitate (curățarea conținutului distribuit public)

- Au fost șterse rezultatele de execuție din notebookurile Jupyter care dezvăluiau un **ID real de abonament Azure**, nume de grupuri de resurse / resurse și ID-ul unei conexiuni Bing, precum și **căi locale de fișiere și nume de utilizator** ale dezvoltatorilor, din:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- S-a verificat că în conținutul în limba engleză urmărit nu au rămas chei API, tokenuri, ID-uri de abonament sau căi personale (referințele `GITHUB_TOKEN` care au rămas sunt tokenul GitHub Actions din fluxurile de lucru și PAT-ul serverului GitHub MCP din configurarea Lecției 11 — ambele sunt legitime și nu au legătură cu GitHub Models).

### Note și limitări cunoscute

- **Nu au fost executate/compilate.** Acestea sunt exemple educaționale actualizate pentru corectitudinea API-urilor/denumirilor; nu au fost rulate cu resurse Azure active, iar exemplele .NET nu au fost compilate în acest mediu. Validați-le cu propria implementare Microsoft Foundry / Azure OpenAI.
- **Implementarea modelului trebuie să accepte Responses API.** Folosiți o implementare precum `gpt-4.1-mini`, `gpt-4.1` sau un model `gpt-5.x`. Modelele mai vechi acceptă funcționalitatea de bază Responses, dar nu toate caracteristicile.
- **Versiunea agent-framework.** Exemplele vizează cea mai recentă versiune MAF (`>=1.10.0`). Apelul canonic pentru crearea agentului este `client.as_agent(...)`; API-urile au fost validate în raport cu documentația publicată a frameworkului și o versiune compilată instalată. Dacă fixați o versiune diferită, confirmați disponibilitatea metodelor (`as_agent` față de `create_agent`).
- **Notebookul 04 pentru fluxul de lucru din Lecția 08** păstrează intenționat `AzureAIAgentClient` (din `agent-framework-azure-ai`), deoarece folosește instrumentele găzduite de Microsoft Foundry Agent Service (fundamentarea Bing, interpretul de cod); acesta folosește deja Responses.
- **Implementarea implicită .NET.** Două exemple de fluxuri de lucru dotNET din Lecția 08 aveau anterior un model specific hardcodat; acum folosesc implicit `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Dacă un exemplu se bazează pe intrări multimodale/vizuale, setați `AZURE_OPENAI_DEPLOYMENT` la un model adecvat.
- **Foundry Local** oferă un endpoint **Chat Completions** compatibil cu OpenAI și este destinat dezvoltării locale; folosiți Azure OpenAI / Microsoft Foundry pentru setul complet de caracteristici Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->