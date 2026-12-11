# Implementarea agenților scalabili cu Microsoft Foundry

![Implementarea agenților scalabili](../../../translated_images/ro/lesson-16-thumbnail.d78cace536bc5d50.webp)

Până acum, în curs, ați construit agenți care rulează pe laptopul dvs., într-un notebook, fiind controlați de `az login` și de câteva variabile de mediu. Aceasta este exact abordarea potrivită pentru învățare. Nu este însă abordarea potrivită pentru a rula un agent de care depind mii de clienți la ora 3 dimineața.

Această lecție se referă la diferența dintre „funcționează pe calculatorul meu” și „funcționează fiabil și la un cost accesibil în producție”. Eliminăm această diferență folosind **Microsoft Foundry** și **Microsoft Foundry Agent Service**, și construim un agent real de asistență pentru clienți, cu instrumente, regăsire, memorie, evaluare și monitorizare.

## Introducere

În această lecție vom aborda:

- Diferența dintre un **agent prototip** și un **agent implementat**, și de ce tranziția ține în principal de tot ceea ce se află *în jurul* modelului.
- **Modele de implementare** pentru agenți: găzduiți de client, găzduiți de serviciu (Agenți găzduiți), și orchestrați prin fluxuri de lucru.
- Ciclul de viață al **agentului** în Microsoft Foundry — creare, versionare, implementare, evaluare, observare, retragere.
- **Strategii de scalare**: rutarea modelelor, memorarea în cache, concurența și proiectarea fără stare.
- **Observabilitate** cu OpenTelemetry și urmărirea din Foundry.
- **Optimizarea costurilor** prin selectarea modelelor, rutare și criterii de evaluare.
- **Aspecte de luat în considerare în mediul enterprise**: guvernanță, aprobare umană și rularea în siguranță a serverelor MCP în producție.

## Obiective de învățare

După parcurgerea acestei lecții, veți ști cum să:

- Alegeți modelul de implementare potrivit pentru o anumită sarcină a agentului.
- Implementați un agent în Microsoft Foundry Agent Service, astfel încât să fie versionat, guvernat și observabil.
- Instrumentați un agent pentru urmărire și configurați un flux de evaluare care rulează înaintea fiecărei versiuni.
- Aplicați rutarea modelelor și memorarea în cache pentru a controla latența și costurile la scară.
- Adăugați o etapă de aprobare umană pentru acțiunile cu risc ridicat și integrați un server MCP în siguranță pentru producție.

## Cerințe preliminare

Această lecție presupune că ați parcurs lecțiile anterioare și că vă simțiți confortabil cu:

- Construirea agenților cu [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lecția 14).
- [Utilizarea instrumentelor](../04-tool-use/README.md) (Lecția 4) și [RAG agentic](../05-agentic-rag/README.md) (Lecția 5).
- [Memoria agentului](../13-agent-memory/README.md) (Lecția 13) și [Protocoale agentice / MCP](../11-agentic-protocols/README.md) (Lecția 11).
- [Observabilitate și evaluare](../10-ai-agents-production/README.md) (Lecția 10) — această lecție se bazează direct pe ea.

De asemenea, veți avea nevoie de:

- Un **abonament Azure** și un **proiect Microsoft Foundry** cu cel puțin un model de chat implementat.
- Azure **CLI** conectat la directorul proiectului, cu rolul **Foundry User** în proiect. Urmați [instrucțiunile de configurare a cursului și verificările de conectare](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ și pachetele din depozit [`requirements.txt`](../../../requirements.txt).

O singură implementare și datele de politică din memorie sunt suficiente pentru întregul notebook. Pentru a încerca două niveluri de rutare, setați `AZURE_AI_SMALL_MODEL` și `AZURE_AI_LARGE_MODEL` la numele reale ale implementărilor din același proiect. Pentru Azure AI Search, care este opțional, furnizați ambele `AZURE_SEARCH_SERVICE_ENDPOINT` și o cheie de interogare doar pentru citire în `AZURE_SEARCH_API_KEY`. Indexul existent (`contoso-policies`, sau `AZURE_SEARCH_INDEX_NAME`) trebuie să conțină text de politică în care se poate efectua căutarea și să îl returneze într-un câmp `content` . Notebookul interoghează indexul; nu îl creează și nu îl populează.

## De la prototip la producție: ce se schimbă, de fapt

Un agent prototip și unul de producție au aceeași buclă de bază — raționare, apelarea instrumentelor, răspuns. Se schimbă tot ceea ce înconjoară acea buclă. Modelul reprezintă poate 20% dintr-un agent de producție; celelalte 80% sunt scheletul operațional.

| Aspect | Prototip | Producție |
| --- | --- | --- |
| **Găzduire** | Rulează în notebookul dvs. | Rulează ca serviciu găzduit, versionat și lansat treptat |
| **Identitate** | Tokenul `az login` dvs. | Identitate gestionată cu RBAC cu domeniu de aplicare limitat |
| **Stare** | În memorie, se pierde la repornire | Stocată extern (stoc de fire de conversație, serviciu de memorie) |
| **Defecțiune** | Vedeți traceback-ul | Reîncercări, soluții de rezervă, coadă de mesaje nereușite, alerte |
| **Cost** | „Costă doar câțiva cenți” | Urmărit pentru fiecare solicitare, rutat, memorat în cache, bugetat |
| **Calitate** | Verificați rezultatul cu ochiul liber | Evaluat automat înaintea fiecărei versiuni |
| **Încredere** | Aprobați fiecare acțiune | Politici + implicarea unui om pentru acțiunile riscante |

Țineți minte acest tabel. Fiecare secțiune de mai jos corespunde unuia dintre aceste rânduri.

## Modele de implementare a agenților

Veți folosi trei modele, adesea în combinație.

Înainte de a alege un mediu de execuție pentru producție, comparați [Tipurile de agenți Microsoft, pe scurt, în Lecția 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Alegeți un agent prompt Foundry când sunt suficiente modelul, instrucțiunile și instrumentele sau un agent găzduit când aveți nevoie de propriul cadru de lucru, de stare, de middleware sau de orchestrare multi-agent. Un agent prompt cu mecanismul Microsoft Copilot (versiune preliminară) adaugă gestionarea automată a fișierelor, instrumentelor și competențelor în mai mulți pași, însă Microsoft nu recomandă această versiune preliminară pentru sarcini de producție. Mecanismul este o alegere de mediu de execuție pentru un agent prompt, nu un tip separat de agent.

### 1. Agenți găzduiți de client

Obiectul agentului se află în interiorul *procesului* aplicației dvs. Codul apelează direct furnizorul modelului; bucla de raționare rulează în serviciul dvs. Așa au funcționat toate lecțiile anterioare.

- **Folosiți-l când** aveți nevoie de control complet asupra buclei, de middleware personalizat sau când încorporați agentul într-un backend existent.
- **Compromis**: vă ocupați singuri de scalare, stare și reziliență.

### 2. Agenți găzduiți (Foundry Agent Service)

Împachetați propriul cod și propriul cadru de lucru pentru agent într-un container. Codul dvs. gestionează bucla de raționare și orchestrarea; Foundry rulează containerul și oferă punctul final, identitatea, scalarea și observabilitatea. Acest lucru diferă de un agent prompt, pentru care Foundry gestionează și orchestrarea.

- **Folosiți-l când** aveți nevoie de propriul cadru de lucru, de stare, de middleware sau de orchestrare multi-agent cu găzduire gestionată de Foundry.
- **Compromis**: continuați să întrețineți logica și dependențele agentului, chiar dacă Foundry gestionează găzduirea.

### 3. Fluxuri de lucru pentru agenți

Mai mulți agenți (și instrumente) sunt compuse într-un graf cu un flux de control explicit — pași secvențiali, ramificare, noduri de aprobare umană și puncte de control persistente care pot întrerupe și relua execuția. Aceasta este capabilitatea Microsoft Agent Framework **Workflows** aplicată la scara implementării.

- **Folosiți-l când** o singură sarcină implică mai mulți agenți specializați sau necesită o etapă de aprobare intermediară.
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

Implementarea unui agent nu este o acțiune unică `push`. Este un ciclu și seamănă foarte mult cu ciclul de lansare a unui software, pentru că exact asta este.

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

Ideea esențială, preluată din [Lecția 10](../10-ai-agents-production/README.md): **evaluarea offline este o etapă de validare, nu un gând de pe urmă.** O versiune nouă a agentului nu este lansată decât dacă trece pragurile de evaluare. Apoi, observabilitatea online transmite eșecurile din lumea reală înapoi în setul de teste offline. Acesta este întregul ciclu.

## Strategii de scalare

Scalarea unui agent diferă de scalarea unui API web fără stare, deoarece fiecare solicitare poate declanșa mai multe apeluri costisitoare către modele și instrumente. Patru tehnici acoperă cea mai mare parte a nevoilor.

**Gestionarea solicitărilor fără stare.** Nu păstrați starea utilizatorilor în memoria procesului. Salvați firele de conversație în stocul de fire Foundry sau într-un serviciu de memorie, astfel încât orice instanță să poată gestiona orice solicitare. Astfel puteți scala orizontal — adăugați instanțe fără sesiuni persistente pe aceeași instanță.

**Rutarea modelelor.** Nu toate solicitările necesită cel mai performant (și cel mai costisitor) model. Rutați solicitările simple — clasificarea intenției, răspunsurile factuale scurte — către un model mic și rapid și rezervați modelul mare pentru raționamentul propriu-zis. Funcția Foundry **Model Router** poate face acest lucru în locul dvs. sau puteți implementa singuri un clasificator simplu. Veți construi versiunea proprie în laborator.

**Memorarea răspunsurilor în cache.** Multe solicitări de asistență sunt aproape identice („cum îmi resetez parola?”). Memorați în cache răspunsurile la întrebările frecvente și furnizați-le fără a apela deloc modelul. Chiar și o rată modestă de accesări din cache reduce semnificativ costurile și latența.

**Concurență și controlul presiunii.** Furnizorii de modele au limite de tarifare. Limitați concurența, folosiți reîncercări cu perioade de așteptare exponențiale și gestionați elegant eșecurile (un răspuns „am preluat solicitarea” pus în coadă e mai bun decât o eroare 500).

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

Nu puteți gestiona ceea ce nu puteți vedea. Așa cum s-a explicat în Lecția 10, Microsoft Agent Framework emite **OpenTelemetry** nativ, ca trasee — fiecare apel de model, invocare de instrument și pas de orchestrare devine un segment. În producție, exportați aceste segmente în Microsoft Foundry (sau în orice backend compatibil cu OTel) pentru a putea:

- Urmări cap-coadă o reclamație a unui client, pentru fiecare apel către un model sau instrument.
- Monitoriza latența p50/și p95, precum și costul per solicitare, în timp.
- Primi alerte pentru creșteri bruște ale ratei de erori și anomalii de cost înainte ca utilizatorii (sau echipa financiară) să le observe.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribute precum `customer.tier` și `routed.model` transformă o mulțime de trasee în întrebări la care se poate răspunde („clienții enterprise sunt rutați prea des către modelul mic?”).

## Optimizarea costurilor

Costurile agenților în producție sunt determinate în principal de tokenuri. Trei pârghii, în ordinea impactului:

1. **Alegeți un model de dimensiunea potrivită.** Un model mic care trece pragul de evaluare este aproape întotdeauna mai ieftin decât unul mare care trece și el. Folosiți evaluarea pentru a *demonstra* că modelul mic este suficient de bun, în loc să alegeți automat cel mai mare model din prudență.
2. **Rutați în funcție de complexitate.** Ca mai sus — plătiți prețul unui model mare doar pentru solicitările care necesită raționamentul acestuia.
3. **Folosiți intens memoria cache.** Cel mai ieftin apel de model este cel pe care nu îl efectuați niciodată.

Etapele de evaluare și controlul costurilor sunt aceeași disciplină privită din două unghiuri: evaluarea vă indică pragul minim de *calitate*, iar rutarea și memorarea în cache vă ajută să mențineți costurile cât mai aproape de pragul *respectiv* posibil.

## Aspecte de luat în considerare pentru implementarea în mediul enterprise

**Guvernanță.** Agenții găzduiți moștenesc RBAC-ul, siguranța conținutului și jurnalizarea de audit din Foundry. Atribuiți fiecărui agent o identitate gestionată cu privilegiile minime necesare — acces doar pentru citire la baza de cunoștințe, acces limitat la API-ul sistemului de tichete și nimic mai mult.

**Implicarea unei persoane.** Unele acțiuni au consecințe prea importante pentru a fi automatizate complet — emiterea unei rambursări, ștergerea unui cont, escaladarea către echipa juridică. Microsoft Agent Framework acceptă instrumente care necesită **aprobare** : agentul propune acțiunea, execuția se suspendă, o persoană aprobă sau respinge, iar fluxul de lucru se reia. Ați văzut componenta de bază în [Lecția 6](../06-building-trustworthy-agents/README.md); aici o implementați.

**MCP în producție.** [MCP](../11-agentic-protocols/README.md) permite agentului să utilizeze instrumente externe printr-o interfață standard. În producție, tratați fiecare server MCP ca pe o limită de încredere: fixați versiunea serverului, rulați-l cu o identitate cu domeniu de aplicare limitat, validați rezultatele și nu îi expuneți niciodată secrete. Un server MCP este o dependență, iar dependențele trebuie actualizate, auditate și limitate în funcție de rata de utilizare.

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

Cele trei diagrame — dezvoltare, implementare, execuție — reprezintă același agent în trei etape ale vieții sale. Laboratorul următor vă ghidează în construirea lui.

## Laborator practic: un agent de asistență pentru clienți pregătit pentru producție

Deschideți [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) și parcurgeți-l de la un capăt la altul. Veți asambla un **agent de asistență pentru clienți Contoso** care include toate aspectele de producție:

1. **Apelarea instrumentelor** — verificarea stării comenzilor și deschiderea tichetelor de asistență.
2. **RAG** — răspunsuri la întrebări despre politici, pe baza unei baze de cunoștințe (Azure AI Search, cu o alternativă de rezervă în memorie, astfel încât notebookul să ruleze fără o resursă Search).
3. **Memorie** — reținerea clientului pe parcursul schimburilor din conversație.
4. **Rutarea modelelor** — un clasificator de complexitate rutează fiecare solicitare către un model mic sau mare.
5. **Memorarea răspunsurilor în cache** — întrebările repetate primesc răspunsuri din cache.
6. **Aprobare umană** — rambursările care depășesc un prag sunt suspendate până la aprobarea unei persoane.
7. **Flux de evaluare** — un set mic de teste offline evaluează agentul și funcționează ca etapă de validare înaintea lansării.
8. **Observabilitate** — urmărire OpenTelemetry pentru fiecare solicitare.

### Ghid de parcurgere

Notebookul este organizat astfel încât fiecare aspect de producție să fie o secțiune autonomă și executabilă. Elementul central este gestionarul de solicitări care combină rutarea și memorarea în cache:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Etapa de evaluare care protejează o lansare arată astfel:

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

Citiți fiecare linie — notebookul păstrează componentele de bază intenționat simple, astfel încât nimic să nu fie ascuns în spatele unui apel de cadru de lucru.

## Validarea unui agent implementat cu teste de verificare rapidă

Etapa de evaluare de mai sus rulează *offline* împotriva obiectului agentului. După ce agentul este implementat ca Hosted Agent, mai aveți nevoie de o verificare, și mai ieftină: **răspunde efectiv punctul final implementat?**?**

Implementarea cu succes dovedește doar că planul de control a acceptat definiția — nu și că agentul răspunde. O dependență lipsă, o rutare incorectă a modelului sau o conexiune expirată pot lăsa o implementare verde care nu returnează nimic. Un **test de verificare rapidă** detectează problema în câteva secunde, la fiecare implementare, fără costul unei evaluări complete.

Acest depozit include o conductă de testare rapidă, gata de utilizare, construită pe baza [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalogul** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) conține prompturi și aserțiuni pentru agentul de asistență Contoso (răspunsuri despre politici bazate pe surse, o căutare a comenzilor, menținerea subiectului și continuitatea conversațiilor pe mai multe rânduri). Cataloagele pentru agenții altor lecții sunt disponibile alături de acesta — consultați [`tests/README.md`](../tests/README.md).
- **Fluxul de lucru** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se autentifică folosind Azure OIDC și trimite fiecare prompt prin POST la punctul final Responses al agentului, eșuând lucrarea dacă vreo aserțiune nu este îndeplinită.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Rulați-l din fila **Actions** după ce agentul este implementat, furnizând punctul final al proiectului Foundry și numele agentului. Identitatea federată apelează punctul final fără să modifice agentul: acordați-i rolul **Foundry Agent Consumer** pentru agent sau pentru proiect, dacă doriți să testați mai mulți agenți. Gândiți-vă la straturi ca la o piramidă: testele rapide verifică dacă agentul (este accesibil și răspunde?) se execută la fiecare implementare, evaluarea offline verifică dacă agentul este (suficient de bun pentru lansare?) se execută înainte de promovare, iar evaluarea online verifică (cum se comportă în utilizarea reală?) în mod continuu.

## Verificarea cunoștințelor

Verificați-vă înțelegerea înainte de a trece la temă.

**1. Aproximativ cât reprezintă „modelul” dintr-un agent de producție și ce reprezintă restul?**

<details>
<summary>Răspuns</summary>

Modelul reprezintă o parte minoritară a sistemului — adesea se menționează aproximativ 20%. Restul este structura operațională: găzduire și gestionarea versiunilor, identitate și RBAC, stare externalizată, gestionarea erorilor, urmărirea costurilor, evaluare și mecanisme de control cu intervenție umană. Trecerea la producție ține în principal de construirea tuturor elementelor *din jurul* buclei de raționament.
</details>

**2. Când ați alege un Hosted Agent în locul unui agent găzduit de client?**

<details>
<summary>Răspuns</summary>

Alegeți un agent găzduit atunci când doriți să vă păstrați propriul cadru de lucru și propria buclă de raționament, în timp ce Foundry gestionează găzduirea containerului, punctul final, scalarea, identitatea și observabilitatea. Sunteți în continuare responsabil de codul și dependențele proprii. Alegeți găzduirea de către client atunci când codul trebuie să rămână în procesul propriei aplicații; alegeți un agent bazat pe prompturi atunci când doriți ca Foundry să gestioneze și orchestrarea.
</details>

**3. De ce trebuie ca un agent scalabil să nu păstreze starea în memoria propriului proces?**

<details>
<summary>Răspuns</summary>

Astfel, orice instanță poate gestiona orice solicitare, ceea ce permite scalarea orizontală fără sesiuni persistente. Starea conversației fiecărui utilizator este externalizată într-un depozit de fire de conversație sau într-un serviciu de memorie. Dacă starea ar fi păstrată în memoria procesului, ați pierde-o la repornire și nu ați putea distribui liber sarcina.
</details>

**4. Ce problemă rezolvă rutarea modelelor și cum se raportează aceasta la evaluare?**

<details>
<summary>Răspuns</summary>

Rutarea trimite solicitările simple către un model mic, ieftin și rapid și rezervă modelul mare pentru raționamentele complexe, controlând atât latența, cât și costurile. Se raportează la evaluare deoarece evaluarea este cea care *dovedește* că modelul mic este suficient de bun pentru o anumită categorie de solicitări — rutarea fără evaluare înseamnă să ghiciți.
</details>

**5. Ce este un „punct de control al evaluării” și unde se încadrează în ciclul de viață?**

<details>
<summary>Răspuns</summary>

Un punct de control al evaluării rulează un set de teste offline pe o versiune nouă a agentului și blochează implementarea dacă rata de promovare nu depășește un prag. Se află între „versiune” și „implementare” în ciclul de viață, făcând din calitate o condiție prealabilă lansării, în loc să fie verificată după lansare.
</details>

**6. De ce ar trebui considerat un server MCP o limită de încredere nesigură în producție?**

<details>
<summary>Răspuns</summary>

Pentru că este o dependență externă pe care o apelează agentul. Ar trebui să îi fixați versiunea, să îl rulați cu o identitate cu drepturi limitate, să îi validați rezultatele, să îi limitați rata solicitărilor și să nu îi expuneți niciodată secrete — aceeași disciplină pe care o aplicați oricărei dependențe terțe. Rezultatele sale sunt folosite de raționamentul agentului, așa că încrederea fără validare reprezintă un risc de securitate.
</details>

**7. Care este, de obicei, singura schimbare cu cel mai mare impact asupra costurilor agentului în producție și de ce?**

<details>
<summary>Răspuns</summary>

Alegerea modelului de dimensiunea potrivită — utilizarea celui mai mic model care trece totuși de punctul de control al evaluării. Costurile sunt determinate în principal de tokenuri, iar un model mai mic care îndeplinește criteriile de calitate este aproape întotdeauna mai ieftin decât unul mai mare. Memorarea în cache și rutarea reduc apoi costurile suplimentar, dar alegerea modelului de bază potrivit are cel mai mare efect inițial.
</details>

**8. Ce rol au atributele de span precum `customer.tier` și `routed.model` în observabilitate?**

<details>
<summary>Răspuns</summary>

Acestea transformă urmele brute în întrebări de business la care se poate răspunde. Fără atribute, aveți un perete de spanuri; cu ele, puteți întreba „clienții enterprise sunt direcționați prea des către modelul mic?” sau „ce model gestionează solicitările noastre cele mai lente?”. Atributele vă permit să segmentați telemetria după dimensiunile relevante pentru operațiunile dvs.
</details>

## Temă

Luați agentul de asistență pentru clienți din laborator și pregătiți-l pentru un scenariu specific: **un agent de asistență pentru facturarea abonamentelor unei companii SaaS.**

Livrabilul dvs. trebuie să:

1. **Înlocuiți instrumentele** cu unele relevante pentru facturare: `get_subscription_status`, `get_invoice`, și `issue_credit` (creditele de peste $50 necesită aprobarea unei persoane).
2. **Adăugați trei documente RAG** care să acopere politica de rambursare, ciclul de facturare și politica de anulare ale companiei.
3. **Extindeți setul de evaluare** la cel puțin opt cazuri, inclusiv cel puțin două care *ar trebui* să declanșeze fluxul de aprobare umană și confirmați că punctul de control al evaluării trece sau eșuează corect.
4. **Adăugați un raport de costuri**: după ce rulați zece interogări mixte prin agent, afișați câte au fost direcționate către modelul mic, câte către modelul mare și câte au fost furnizate din cache.

Scrieți un scurt paragraf (într-o celulă Markdown) în care să explicați ce regulă de rutare a modelelor ați ales și cum ați valida-o cu trafic real. Nu există un singur răspuns corect — evaluarea urmărește dacă preocupările legate de producție sunt integrate coerent.

## Rezumat

În această lecție, ați trecut un agent de la prototip la producție cu Microsoft Foundry:

- Trecerea la producție ține în principal de **structura operațională** din jurul modelului — găzduire, identitate, stare, gestionarea erorilor, costuri, calitate și încredere.
- Ați învățat cele trei **modele de implementare** — găzduire de către client, Hosted Agents și Agent Workflows — și când se potrivește fiecare.
- Ați parcurs **ciclul de viață al agentului**, în care evaluarea offline **acționează ca punct de control pentru lansare** iar observabilitatea online introduce erorile înapoi în setul de teste.
- Ați aplicat **strategii de scalare** — proiectare fără stare, rutarea modelelor, memorarea în cache și concurență limitată — și le-ați corelat cu **optimizarea costurilor**.
- Ați integrat **controale enterprise**: RBAC, aprobarea cu intervenție umană și integrarea MCP sigură pentru producție.
- Ați construit un **agent de asistență pentru clienți pregătit pentru producție** care reunește toate aceste preocupări într-un cod executabil.

Următoarea lecție parcurge drumul invers: în loc să scalați agenții în cloud, îi veți aduce *înapoi* pe o singură mașină de dezvoltare și îi veți rula integral local.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentația Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Prezentare generală a serviciului Microsoft Foundry Agent</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router în Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Gata de lansare?

Ați văzut structura operațională din jurul unui agent de producție: modele de implementare, puncte de control ale evaluării, observabilitate, controale ale costurilor și măsuri de protecție enterprise. Lecțiile 17 și 18 continuă acest curs cu agenți locali și securitatea agenților. Pentru un parcurs de producție separat, de la un capăt la altul, care reunește aceste practici într-un singur agent, explorați:

**[Crearea agenților AI de la zero până la producție](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** este conceput să fie parcurs în ordine, folosind un singur exemplu: un agent pentru **integrarea dezvoltatorilor**. Acesta parcurge întregul ciclu de viață al agentului:

- **Proiectați**, apoi **construiți** cu Microsoft Agent Framework.
- **Evaluați-l** în Microsoft Foundry, folosind aceeași idee de punct de control pentru lansare pe care ați folosit-o în această lecție.
- **Implementați-l** ca agent găzduit și pregătiți-l pentru producție: guvernanță, memorie, o suită de instrumente prin MCP și A2A.

Cursul reunește preocupările legate de producție abordate aici în ciclul de viață complet al unui singur agent.

## Lecția anterioară

[Crearea agenților cu utilizare a computerului (CUA)](../15-browser-use/README.md)

## Lecția următoare

[Crearea agenților AI locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->