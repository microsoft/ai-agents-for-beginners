# Implementarea agenților scalabili cu Microsoft Foundry

![Implementarea agenților scalabili](../../../translated_images/ro/lesson-16-thumbnail.d78cace536bc5d50.webp)

Până în acest punct al cursului, ai construit agenți care rulează pe laptopul tău, într-un notebook, folosind `az login` și câteva variabile de mediu. Exact așa e bine să înveți. Dar nu așa ar trebui să ruleze un agent de care depind mii de clienți la ora 3 dimineața.

Această lecție se referă la diferența dintre „funcționează pe calculatorul meu” și „funcționează fiabil și la un cost accesibil în producție”. Eliminăm această diferență folosind **Microsoft Foundry** și **Microsoft Foundry Agent Service**, și construim un agent real de asistență pentru clienți, cu instrumente, recuperare de informații, memorie, evaluare și monitorizare.

## Introducere

În această lecție vei învăța despre:

- Diferența dintre un **agent prototip** și un **agent implementat**, și de ce tranziția ține în principal de tot ce se află *în jurul* modelului.
- **Modele de implementare** pentru agenți: găzduiți de client, găzduiți de un serviciu (Agenți găzduiți), și orchestrați prin fluxuri de lucru.
- Ciclul de viață al **agentului** în Microsoft Foundry — creare, versionare, implementare, evaluare, observare, retragere.
- **Strategii de scalare**: rutarea modelelor, memorarea în cache, concurența și proiectarea fără stare.
- **Observabilitate** cu OpenTelemetry și urmărirea în Foundry.
- **Optimizarea costurilor** prin selectarea modelelor, rutare și porți de evaluare.
- **Considerente pentru întreprinderi**: guvernanță, aprobare umană și rularea în siguranță a serverelor MCP în producție.

## Obiective de învățare

După parcurgerea acestei lecții, vei ști cum să:

- Alegi modelul de implementare potrivit pentru un anumit volum de lucru al agentului.
- Implementezi un agent în Microsoft Foundry Agent Service, astfel încât să fie versionat, guvernat și observabil.
- Instrumentezi un agent pentru urmărire și configurezi o conductă de evaluare care rulează înaintea fiecărei lansări.
- Aplici rutarea modelelor și memorarea în cache pentru a menține sub control latența și costurile la scară.
- Adaugi o poartă de aprobare umană pentru acțiunile cu risc ridicat și integrezi un server MCP într-un mod sigur pentru producție.

## Cerințe preliminare

Această lecție presupune că ai parcurs lecțiile anterioare și că ești familiarizat cu:

- Construirea agenților cu [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lecția 14).
- [Utilizarea instrumentelor](../04-tool-use/README.md) (Lecția 4) și [RAG agentic](../05-agentic-rag/README.md) (Lecția 5).
- [Memoria agenților](../13-agent-memory/README.md) (Lecția 13) și [Protocoale agentice / MCP](../11-agentic-protocols/README.md) (Lecția 11).
- [Observabilitate și evaluare](../10-ai-agents-production/README.md) (Lecția 10) — această lecție se bazează direct pe ea.

De asemenea, vei avea nevoie de:

- Un abonament **Azure** și un proiect **Microsoft Foundry** cu cel puțin un model de chat implementat.
- Azure **CLI** conectat la directorul proiectului, cu rolul **Foundry User** în proiect. Urmează [pașii de configurare a cursului și verificările de conectare](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ și pachetele din depozit [`requirements.txt`](../../../requirements.txt).

Pentru întregul notebook sunt suficiente o singură implementare și datele de politici din memorie. Pentru a încerca două niveluri de rutare, setează `AZURE_AI_SMALL_MODEL` și `AZURE_AI_LARGE_MODEL` la numele unor implementări reale din același proiect, de exemplu `gpt-6-luna` pentru nivelul mic și `gpt-5-mini` pentru nivelul mare. Verifică [calendarul de retragere a modelelor Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) înainte de a alege. Pentru Azure AI Search opțional, furnizează atât `AZURE_SEARCH_SERVICE_ENDPOINT` cât și o cheie de interogare doar pentru citire în `AZURE_SEARCH_API_KEY`. Indexul existent (`contoso-policies`sau `AZURE_SEARCH_INDEX_NAME`) trebuie să conțină text de politici care poate fi căutat și să îl returneze într-un câmp `content` recuperabil. Notebookul interoghează indexul; nu îl creează și nu îl populează.

## De la prototip la producție: ce se schimbă, de fapt

Un agent prototip și unul de producție au aceeași buclă de bază — raționează, apelează instrumente, răspunde. Se schimbă tot ce înconjoară această buclă. Modelul reprezintă poate 20% dintr-un agent de producție; celelalte 80% sunt scheletul operațional.

| Aspect | Prototip | Producție |
| --- | --- | --- |
| **Găzduire** | Rulează în notebookul tău | Rulează ca serviciu găzduit, versionat și lansat treptat |
| **Identitate** | Tokenul tău `az login` token | Identitate gestionată cu RBAC cu domeniu de aplicare limitat |
| **Stare** | În memorie, se pierde la repornire | Externalizată (stocare a firelor de conversație, serviciu de memorie) |
| **Defecțiune** | Vezi trasarea stivei | Reîncercări, soluții de rezervă, coadă de mesaje neprelucrate, alerte |
| **Cost** | „Costă câțiva cenți” | Urmărit pentru fiecare solicitare, rutat, memorat în cache, bugetat |
| **Calitate** | Verifici rezultatul cu ochii tăi | Evaluat automat înaintea fiecărei lansări |
| **Încredere** | Aprobi fiecare acțiune | Politici + intervenție umană pentru acțiunile riscante |

Ține minte acest tabel. Fiecare secțiune de mai jos corespunde unuia dintre aceste rânduri.

## Modele de implementare a agenților

Există trei modele pe care le vei folosi, adesea în combinație.

Înainte de a alege un mediu de execuție pentru producție, compară [tipurile de agenți Microsoft pe scurt în Lecția 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Alege un agent prompt Foundry când sunt suficiente modelul, instrucțiunile și instrumentele, sau un agent găzduit când ai nevoie de propriul cadru de lucru, de stare, de middleware ori de orchestrare multiagent. Un agent prompt cu mecanismul Microsoft Copilot (în previzualizare) adaugă gestionarea administrată a fișierelor, instrumentelor și competențelor în mai mulți pași, însă Microsoft nu recomandă această previzualizare pentru sarcini de producție. Mecanismul este o opțiune de mediu de execuție pentru un agent prompt, nu un tip separat de agent.

### 1. Agenți găzduiți de client

Obiectul agentului se află în interiorul procesului aplicației *tale* . Codul tău apelează direct furnizorul modelului; bucla de raționare rulează în serviciul tău. Așa au funcționat toate lecțiile anterioare.

- **Folosește-l când** ai nevoie de control deplin asupra buclei, de middleware personalizat sau când încorporezi agentul într-un backend existent.
- **Compromis**: tu te ocupi de scalare, stare și reziliență.

### 2. Agenți găzduiți (Foundry Agent Service)

Împachetează propriul cod și propriul cadru de lucru al agentului într-un container. Codul tău gestionează bucla de raționare și orchestrarea; Foundry rulează containerul și furnizează punctul final, identitatea, scalarea și observabilitatea. Acest lucru diferă de un agent prompt, unde Foundry gestionează și orchestrarea.

- **Folosește-l când** ai nevoie de propriul cadru de lucru, de stare, de middleware ori de orchestrare multiagent cu găzduire gestionată de Foundry.
- **Compromis**: tu întreții în continuare logica și dependențele agentului, chiar dacă Foundry gestionează găzduirea.

### 3. Fluxuri de lucru pentru agenți

Mai mulți agenți (și instrumente) sunt compuși într-un graf cu flux de control explicit — pași secvențiali, ramificare, noduri de aprobare umană și puncte de control persistente, care pot întrerupe și relua execuția. Aceasta este capabilitatea **Workflows** din Microsoft Agent Framework, aplicată la scara implementării.

- **Folosește-le când** o singură sarcină implică mai mulți agenți specializați sau necesită un pas de aprobare intermediar.
- **Compromis**: mai multe componente; necesită observabilitate la nivelul orchestrării.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Ciclul de viață al agentului în Microsoft Foundry

Implementarea unui agent nu este un proces unic `push`. Este o buclă și seamănă mult cu un ciclu de lansare software, pentru că exact asta este.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Ideea esențială, preluată din [Lecția 10](../10-ai-agents-production/README.md): **evaluarea offline este o poartă, nu un detaliu ulterior.** O nouă versiune a agentului nu este lansată dacă nu trece pragurile tale de evaluare. Observabilitatea online transmite apoi eșecurile din lumea reală înapoi în setul de teste offline. Aceasta este întreaga buclă.

## Strategii de scalare

Scalarea unui agent diferă de scalarea unui API web fără stare, deoarece fiecare solicitare poate declanșa mai multe apeluri costisitoare către modele și instrumente. Patru tehnici fac cea mai mare parte a muncii.

**Gestionarea fără stare a solicitărilor.** Nu păstra nicio stare per utilizator în memoria procesului. Persistă firele de conversație în magazinul de fire Foundry sau într-un serviciu de memorie, astfel încât orice instanță să poată gestiona orice solicitare. Astfel poți scala orizontal — adaugi instanțe, fără sesiuni persistente pe aceeași instanță.

**Rutarea modelelor.** Nu orice solicitare necesită cel mai performant (și cel mai costisitor) model. Rutează solicitările simple — clasificarea intenției, răspunsurile factuale scurte — către un model mic și rapid și rezervă modelul mare pentru raționamentul propriu-zis. Funcția Foundry **Model Router** poate face acest lucru în locul tău sau poți implementa singur un clasificator simplu. Vei construi versiunea DIY în laborator.

**Memorarea în cache a răspunsurilor.** Multe întrebări de asistență sunt aproape identice („cum îmi resetez parola?”). Memorează în cache răspunsurile la întrebările frecvente și oferă-le fără să apelezi deloc modelul. Chiar și o rată modestă de accesări din cache reduce semnificativ costurile și latența.

**Concurență și controlul fluxului.** Furnizorii de modele impun limite de frecvență. Limitează concurența, folosește reîncercări cu interval de așteptare exponențial și gestionează elegant eșecurile (un răspuns „am preluat solicitarea” pus în coadă e mai bun decât o eroare 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Observabilitatea în producție

Nu poți opera ceea ce nu poți vedea. După cum s-a explicat în Lecția 10, Microsoft Agent Framework emite nativ trasări **OpenTelemetry** — fiecare apel de model, invocare de instrument și pas de orchestrare devine un segment. În producție, exporți aceste segmente în Microsoft Foundry (sau în orice backend compatibil cu OTel) ca să poți:

- Urmări cap-coadă o reclamație a unui client, prin fiecare apel de model și instrument.
- Monitoriza latența p50/și p95, precum și costul per solicitare, în timp.
- Primi alerte privind creșterile bruște ale ratei de erori și anomaliile de cost înainte ca utilizatorii tăi (sau echipa financiară) să le observe.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atribute precum `customer.tier` și `routed.model` transformă un șir lung de trasări în întrebări la care se poate răspunde („sunt clienții întreprinderi rutați prea des către modelul mic?”).

## Optimizarea costurilor

Costurile agenților în producție sunt determinate în principal de tokenuri. Trei pârghii, în ordinea impactului:

1. **Alege un model de dimensiunea potrivită.** Un model mic care trece pragul de evaluare este aproape întotdeauna mai ieftin decât unul mare care îl trece și el. Folosește evaluarea pentru a *dovedi* că modelul mic este suficient de bun, în loc să alegi implicit cel mai mare model din precauție.
2. **Rutează în funcție de complexitate.** Ca mai sus — plătește tarifele modelului mare doar pentru solicitările care au nevoie de raționamentul unui model mare.
3. **Memorează agresiv în cache.** Cel mai ieftin apel de model este cel pe care nu îl faci niciodată.

Porțile de evaluare și controlul costurilor reprezintă aceeași disciplină privită din două unghiuri: evaluarea îți indică *nivelul minim de calitate*, iar rutarea și memorarea în cache te mențin cât mai aproape de acel nivel, cu un *cost* cât mai mic.

## Considerente privind implementarea în întreprinderi

**Guvernanță.** Agenții găzduiți moștenesc RBAC, siguranța conținutului și jurnalizarea auditurilor din Foundry. Atribuie fiecărui agent o identitate gestionată, cu privilegiile minime necesare — acces doar pentru citire la baza de cunoștințe, acces limitat la API-ul de gestionare a tichetelor, nimic în plus.

**Intervenția umană.** Unele acțiuni au consecințe prea importante pentru a fi automatizate complet — emiterea unei rambursări, ștergerea unui cont, escaladarea către echipa juridică. Microsoft Agent Framework acceptă instrumente **care necesită aprobare** : agentul propune acțiunea, execuția se întrerupe, o persoană aprobă sau respinge, iar fluxul de lucru se reia. Ai văzut mecanismul de bază în [Lecția 6](../06-building-trustworthy-agents/README.md); aici îl implementezi.

**MCP în producție.** [MCP](../11-agentic-protocols/README.md) îi permite agentului să folosească instrumente externe printr-o interfață standard. În producție, tratează fiecare server MCP ca pe o limită de încredere: fixează versiunea serverului, rulează-l cu o identitate cu domeniu de aplicare limitat, validează rezultatele și nu-i expune niciodată secrete. Un server MCP este o dependență, iar dependențele trebuie actualizate, auditate și limitate în privința frecvenței de utilizare.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Cele trei diagrame — dezvoltare, implementare, execuție — prezintă același agent în trei etape ale vieții sale. Laboratorul care urmează te va ghida în construirea acestuia.

## Laborator practic: un agent de asistență pentru clienți pregătit pentru producție

Deschide [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) și parcurge-l de la un capăt la altul. Vei asambla un **agent de asistență pentru clienți Contoso** cu toate aspectele de producție configurate:

1. **Apelarea instrumentelor** — verifică starea comenzilor și deschide tichete de asistență.
2. **RAG** — răspunde la întrebări despre politici folosind o bază de cunoștințe (Azure AI Search, cu o soluție de rezervă în memorie, astfel încât notebookul să ruleze fără o resursă Search).
3. **Memorie** — reține clientul pe parcursul conversației.
4. **Rutarea modelelor** — un clasificator de complexitate direcționează fiecare solicitare către un model mic sau mare.
5. **Memorarea răspunsurilor în cache** — întrebările repetate primesc răspunsuri din cache.
6. **Aprobare umană** — fiecare rambursare este suspendată până la luarea unei decizii, iar rambursările care depășesc un prag sunt trimise unei persoane spre aprobare.
7. **Conductă de evaluare** — un set mic de teste offline evaluează agentul și funcționează ca poartă de lansare.
8. **Observabilitate** — urmărire OpenTelemetry în jurul fiecărei solicitări.

### Ghid pas cu pas

Notebookul este organizat astfel încât fiecare aspect de producție să fie o secțiune autonomă, care poate fi rulată. Esența sa este gestionarea solicitărilor prin rutare și memorare în cache:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Poarta de evaluare care protejează o lansare arată astfel:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Citește fiecare linie — notebookul păstrează intenționat elementele de bază simple, astfel încât nimic să nu fie ascuns în spatele unui apel de cadru de lucru.

## Validarea unui agent implementat cu teste smoke

Poarta de evaluare de mai sus rulează *offline* pentru obiectul agentului dvs. Odată ce agentul este implementat ca Hosted Agent, mai aveți nevoie de încă o verificare, și mai ieftină: **dacă endpointul implementat chiar răspunde?**

O implementare „reușită” dovedește doar că planul de control a acceptat definiția — nu dovedește că agentul răspunde. O dependență lipsă, o rutare greșită a modelului sau o conexiune expirată pot lăsa în urmă o implementare marcată cu verde, care nu returnează nimic. Un **test smoke** detectează problema în câteva secunde, la fiecare implementare, fără costul unei evaluări complete.

Acest depozit include o conductă de testare smoke gata de utilizare, construită pe baza acțiunii GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) :

- **Catalogul** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) conține prompturi și aserțiuni pentru agentul de asistență Contoso (răspunsuri despre politici bazate pe documente, căutarea unei comenzi, menținerea subiectului și continuitatea conversației pe mai multe schimburi). Cataloagele pentru agenții din alte lecții se găsesc alături de acesta — consultați [`tests/README.md`](../tests/README.md).
- **Fluxul de lucru** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se autentifică folosind Azure OIDC și trimite prin POST fiecare prompt către endpointul Responses al agentului, eșuând dacă nu este îndeplinită vreo aserțiune.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Fila **Acțiuni** pentru a o rula după implementarea agentului, furnizând endpointul proiectului Foundry și numele agentului. Identitatea federată apelează endpointul fără să modifice agentul: acordați-i rolul **Foundry Agent Consumer** agentului sau proiectului, pentru a testa mai mulți agenți. Gândiți-vă la niveluri ca la o piramidă: testele smoke verifică dacă agenții sunt (accesibili și răspund?) se execută la fiecare implementare, evaluarea offline verifică dacă agentul este (suficient de bun pentru lansare?) se execută înainte de promovare, iar evaluarea online verifică (cum se descurcă în condiții reale?) și rulează continuu.

## Verificarea cunoștințelor

Verificați-vă înțelegerea înainte de a trece la temă.

**1. Aproximativ ce proporție dintr-un agent de producție reprezintă „modelul” și ce reprezintă restul?**

<details>
<summary>Răspuns</summary>

Modelul este o parte minoritară a sistemului — se estimează adesea că reprezintă aproximativ 20%. Restul este scheletul operațional: găzduire și versiuni, identitate și RBAC, stare externalizată, gestionarea erorilor, monitorizarea costurilor, evaluare și controale cu intervenție umană. Trecerea în producție înseamnă în principal să construiți totul *în jurul* buclei de raționament.
</details>

**2. Când ați alege un Hosted Agent în locul unui agent găzduit de client?**

<details>
<summary>Răspuns</summary>

Alegeți un agent găzduit când doriți să păstrați propriul cadru și propria buclă de raționament, lăsând Foundry să gestioneze găzduirea containerului, endpointul, scalarea, identitatea și observabilitatea. Codul și dependențele rămân în responsabilitatea dvs. Alegeți găzduirea de către client când codul trebuie să rămână în procesul propriei aplicații; alegeți un agent bazat pe prompt când doriți ca Foundry să gestioneze și orchestrarea.
</details>

**3. De ce trebuie ca un agent scalabil să nu păstreze stare în memoria propriului proces?**

<details>
<summary>Răspuns</summary>

Astfel, orice instanță poate gestiona orice solicitare, ceea ce permite scalarea orizontală fără sesiuni persistente. Starea conversației fiecărui utilizator este externalizată într-un depozit de fire de conversație sau într-un serviciu de memorie. Dacă starea ar fi păstrată în memoria procesului, s-ar pierde la repornire și nu ați putea distribui liber sarcina.
</details>

**4. Ce problemă rezolvă rutarea modelelor și cum se raportează la evaluare?**

<details>
<summary>Răspuns</summary>

Rutarea trimite solicitările simple către un model mic, ieftin și rapid, iar modelul mare este rezervat raționamentului propriu-zis, controlând atât latența, cât și costurile. Are legătură cu evaluarea deoarece evaluarea este cea care *dovedește* că modelul mic este suficient de bun pentru o categorie de solicitări — rutarea fără evaluare înseamnă să ghiciți.
</details>

**5. Ce este o „poartă de evaluare” și unde se încadrează în ciclul de viață?**

<details>
<summary>Răspuns</summary>

O poartă de evaluare rulează un set de teste offline pe o versiune nouă a agentului și blochează implementarea dacă rata de promovare nu depășește un prag. Se află între „versionare” și „implementare” în ciclul de viață, făcând din calitate o condiție prealabilă pentru lansare, nu ceva ce verificați după lansare.
</details>

**6. De ce ar trebui să considerați un server MCP o limită de încredere nesigură în producție?**

<details>
<summary>Răspuns</summary>

Pentru că este o dependență externă pe care o apelează agentul. Ar trebui să fixați versiunea, să îl rulați cu o identitate cu privilegii limitate, să-i validați rezultatele, să-i limitați rata de solicitări și să nu-i expuneți niciodată secrete — aceeași disciplină pe care o aplicați oricărei dependențe terțe. Rezultatele sale intră în raționamentul agentului, așa că încrederea fără validare reprezintă un risc de securitate.
</details>

**7. Ce modificare are de obicei cel mai mare impact asupra costului unui agent de producție și de ce?**

<details>
<summary>Răspuns</summary>

Alegerea unui model de dimensiunea potrivită — folosirea celui mai mic model care trece totuși de poarta de evaluare. Costul este determinat în principal de tokenuri, iar un model mai mic care atinge nivelul de calitate cerut este aproape întotdeauna mai ieftin decât unul mai mare. Memorarea în cache și rutarea reduc apoi costurile și mai mult, dar alegerea modelului de bază potrivit are cel mai mare efect direct.
</details>

**8. Ce rol au atributele span, precum `customer.tier` și `routed.model` în observabilitate?**

<details>
<summary>Răspuns</summary>

Acestea transformă urmele brute în întrebări de afaceri la care se poate răspunde. Fără atribute, aveți un perete de segmente; cu ele, puteți întreba „clienții enterprise sunt direcționați prea des către modelul mic?” sau „ce model gestionează cele mai lente solicitări?”. Atributele vă permit să segmentați telemetria după dimensiunile relevante pentru operațiunile dvs.
</details>

## Temă

Luați agentul de asistență pentru clienți din laborator și adaptați-l pentru un scenariu specific: **un agent de asistență pentru facturarea abonamentelor unei companii SaaS.**

Tema trimisă trebuie să includă:

1. **Înlocuiți instrumentele** cu unele relevante pentru facturare: `get_subscription_status`, `get_invoice`, și `issue_credit` (creditele de peste $50 necesită aprobarea unei persoane).
2. **Adăugați trei documente RAG** care să prezinte politica de rambursare, ciclul de facturare și politica de anulare ale companiei.
3. **Extindeți setul de evaluare** la cel puțin opt cazuri, incluzând cel puțin două care *ar trebui să* declanșeze fluxul de aprobare umană, și confirmați că poarta de evaluare le aprobă sau le respinge corect.
4. **Adăugați un raport de costuri**: după rularea a zece interogări variate prin agent; afișați câte au fost direcționate către modelul mic, câte către modelul mare și câte au fost deservite din cache.

Scrieți un scurt paragraf (într-o celulă Markdown) în care să explicați ce regulă de rutare a modelelor ați ales și cum ați valida-o cu trafic real. Nu există un singur răspuns corect — evaluarea vizează coerența cu care ați integrat preocupările legate de producție.

## Rezumat

În această lecție, ați trecut un agent de la prototip la producție cu Microsoft Foundry:

- Trecerea la producție ține în principal de **scheletul operațional** din jurul modelului — găzduire, identitate, stare, gestionarea erorilor, costuri, calitate și încredere.
- Ați învățat cele trei **modele de implementare** — găzduire de către client, Hosted Agents și Agent Workflows — și când se potrivește fiecare.
- Ați parcurs **ciclul de viață al agentului**, în care evaluarea offline **acționează ca o poartă de lansare** iar observabilitatea online transmite erorile înapoi către setul de teste.
- Ați aplicat **strategii de scalare** — proiectare fără stare, rutarea modelelor, memorarea în cache și concurență limitată — și le-ați corelat cu **optimizarea costurilor**.
- Ați integrat **controale pentru mediul enterprise**: RBAC, aprobarea cu intervenție umană și integrarea MCP sigură pentru producție.
- Ați construit un **agent de asistență pentru clienți pregătit pentru producție** care reunește toate aceste preocupări într-un cod executabil.

Următoarea lecție urmează traseul opus: în loc să scalați agenții în cloud, îi veți aduce *înapoi* pe un singur calculator de dezvoltare și îi veți rula integral local.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentația Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Prezentare generală a Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router în Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Acțiunea GitHub AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Gata de lansare?

Ați văzut scheletul operațional al unui agent de producție: modele de implementare, porți de evaluare, observabilitate, controale ale costurilor și măsuri de protecție pentru mediul enterprise. Lecțiile 17 și 18 continuă cursul cu agenți locali și securitatea agenților. Pentru un parcurs separat, de la un capăt la altul, care reunește aceste practici într-un singur agent, consultați:

**[Crearea agenților AI de la zero până la producție](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** este conceput pentru a fi parcurs în ordine, folosind un singur exemplu: un agent de **integrare a dezvoltatorilor**. Acesta parcurge întregul ciclu de viață al agentului:

- **Proiectați**, apoi **construiți** cu Microsoft Agent Framework.
- **Evaluați** în Microsoft Foundry, folosind aceeași idee de poartă de lansare ca în această lecție.
- **Implementați-l** ca agent găzduit și pregătiți-l pentru producție: guvernanță, memorie, un set de instrumente prin MCP și A2A.

Cursul reunește preocupările de producție abordate aici de-a lungul întregului ciclu de viață al unui agent.

## Lecția precedentă

[Crearea agenților cu controlul computerului (CUA)](../15-browser-use/README.md)

## Lecția următoare

[Crearea agenților AI locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->