# Implementarea agenților scalabili cu Microsoft Foundry

![Implementarea agenților scalabili](../../../translated_images/ro/lesson-16-thumbnail.d78cace536bc5d50.webp)

Până în acest punct al cursului, ai construit agenți care rulează pe laptopul tău, într-un notebook, controlați de `az login` și de câteva variabile de mediu. Exact așa trebuie să înveți. Dar nu așa trebuie să ruleze un agent de care depind mii de clienți la 3 dimineața.

Această lecție este despre diferența dintre „funcționează pe calculatorul meu” și „funcționează fiabil și la un cost rezonabil în producție”. Reducem această diferență folosind **Microsoft Foundry** și **Microsoft Foundry Agent Service**, construind un agent real de asistență pentru clienți, cu instrumente, recuperare de informații, memorie, evaluare și monitorizare.

## Introducere

Această lecție va aborda:

- Diferența dintre un **agent prototip** și un **agent implementat** și de ce tranziția ține în principal de tot ceea ce se află *în jurul* modelului.
- **Modele de implementare** pentru agenți: găzduiți de client, găzduiți de serviciu (agenți găzduiți) și orchestrați prin fluxuri de lucru.
- **Ciclul de viață al agentului** în Microsoft Foundry — creare, versionare, implementare, evaluare, observare, retragere.
- **Strategii de scalare**: rutarea modelelor, memorarea în cache, concurență și proiectare fără stare.
- **Observabilitate** cu OpenTelemetry și trasarea în Foundry.
- **Optimizarea costurilor** prin selectarea modelelor, rutare și praguri de evaluare.
- **Considerații pentru întreprinderi**: guvernanță, aprobare umană și rularea în siguranță a serverelor MCP în producție.

## Obiective de învățare

După parcurgerea acestei lecții, vei ști cum să:

- Alegi modelul de implementare potrivit pentru o anumită sarcină a agentului.
- Implementezi un agent în Microsoft Foundry Agent Service, astfel încât să fie versionat, guvernat și observabil.
- Instrumentezi un agent pentru trasare și configurezi un flux de evaluare care rulează înaintea fiecărei lansări.
- Aplici rutarea modelelor și memorarea în cache pentru a menține latența și costurile sub control la scară largă.
- Adaugi un prag de aprobare umană pentru acțiunile cu risc ridicat și integrezi un server MCP într-un mod sigur pentru producție.

## Cerințe preliminare

Această lecție presupune că ai parcurs lecțiile anterioare și că te descurci cu:

- Crearea agenților cu [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lecția 14).
- [Utilizarea instrumentelor](../04-tool-use/README.md) (Lecția 4) și [RAG agentic](../05-agentic-rag/README.md) (Lecția 5).
- [Memoria agentului](../13-agent-memory/README.md) (Lecția 13) și [Protocoale pentru agenți / MCP](../11-agentic-protocols/README.md) (Lecția 11).
- [Observabilitatea și evaluarea](../10-ai-agents-production/README.md) (Lecția 10) — această lecție se bazează direct pe ea.

De asemenea, vei avea nevoie de:

- Un **abonament Azure** și un **proiect Microsoft Foundry** cu cel puțin un model de chat implementat.
- **Azure CLI** conectat la directorul proiectului, cu rolul **Foundry User** în proiect. Urmează [instrucțiunile de configurare a cursului și verificările de conectare](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ și pachetele din depozitul [`requirements.txt`](../../../requirements.txt).

O singură implementare și datele de politică din memorie sunt suficiente pentru întregul notebook. Pentru a încerca două niveluri de rutare, setează `AZURE_AI_SMALL_MODEL` și `AZURE_AI_LARGE_MODEL` la numele unor implementări reale din același proiect. Pentru Azure AI Search opțional, furnizează atât `AZURE_SEARCH_SERVICE_ENDPOINT`, cât și o cheie de interogare cu acces doar pentru citire în `AZURE_SEARCH_API_KEY`. Indexul existent (`contoso-policies` sau `AZURE_SEARCH_INDEX_NAME`) trebuie să conțină text de politică ce poate fi căutat și să îl returneze într-un câmp `content` care poate fi recuperat. Notebookul interoghează indexul; nu îl creează și nu îl completează.

## De la prototip la producție: ce se schimbă de fapt

Un agent prototip și un agent de producție au aceeași buclă de bază — raționare, apelarea instrumentelor, răspuns. Se schimbă tot ceea ce înconjoară bucla. Modelul reprezintă poate 20% dintr-un agent de producție; celelalte 80% sunt scheletul operațional.

| Aspect | Prototip | Producție |
| --- | --- | --- |
| **Găzduire** | Rulează în notebookul tău | Rulează ca serviciu găzduit, versionat și lansat |
| **Identitate** | Tokenul tău `az login` | Identitate gestionată cu RBAC cu domeniu de aplicare restrâns |
| **Stare** | În memorie, pierdută la repornire | Externalizată (magazin de fire de conversație, serviciu de memorie) |
| **Eșec** | Vezi traceback-ul | Reîncercări, mecanisme de rezervă, coadă de mesaje nereușite, alerte |
| **Cost** | „Costă câțiva cenți” | Urmărit per solicitare, rutat, memorat în cache, bugetat |
| **Calitate** | Verifici vizual rezultatul | Evaluată automat înaintea fiecărei lansări |
| **Încredere** | Aprobi fiecare acțiune | Politică + intervenție umană pentru acțiunile riscante |

Ține minte acest tabel. Fiecare secțiune de mai jos corespunde unuia dintre aceste rânduri.

## Modele de implementare a agenților

Există trei modele pe care le vei folosi, adesea în combinație.

Înainte să alegi un mediu de execuție pentru producție, consultă [prezentarea generală a tipurilor de agenți Microsoft din Lecția 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Alege un agent de solicitare Foundry când sunt suficiente modelul, instrucțiunile și instrumentele sau un agent găzduit când ai nevoie de propriul cadru de lucru, stare, middleware sau orchestrare cu mai mulți agenți. Un agent de solicitare cu mecanismul Microsoft Copilot (previzualizare) adaugă gestionarea mai multor pași pentru fișiere, instrumente și competențe, dar Microsoft nu recomandă această previzualizare pentru sarcinile de producție. Mecanismul este o alegere de mediu de execuție pentru un agent de solicitare, nu un tip separat de agent.

### 1. Agenți găzduiți de client

Obiectul agentului se află în procesul aplicației *tale*. Codul tău apelează direct furnizorul modelului; bucla de raționare rulează în serviciul tău. Așa au funcționat toate lecțiile anterioare.

- **Folosește-l când** ai nevoie de control deplin asupra buclei, de middleware personalizat sau când integrezi agentul într-un backend existent.
- **Compromis**: gestionezi singur scalarea, starea și reziliența.

### 2. Agenți găzduiți (Foundry Agent Service)

Împachetează propriul cod de agent și cadrul de lucru într-un container. Codul tău gestionează bucla de raționare și orchestrarea; Foundry rulează containerul și furnizează punctul final, identitatea, scalarea și observabilitatea. Acest model diferă de un agent de solicitare, în care Foundry gestionează și orchestrarea.

- **Folosește-l când** ai nevoie de propriul cadru de lucru, stare, middleware sau de orchestrare cu mai mulți agenți, cu găzduire gestionată de Foundry.
- **Compromis**: continui să întreții logica și dependențele agentului, chiar dacă Foundry gestionează găzduirea.

### 3. Fluxuri de lucru pentru agenți

Mai mulți agenți (și instrumente) sunt compuși într-un graf cu flux de control explicit — pași secvențiali, ramificare, noduri de aprobare umană și puncte de control persistente care pot suspenda și relua execuția. Aceasta este capacitatea **Workflows** din Microsoft Agent Framework, aplicată la scară de implementare.

- **Folosește-l când** o singură sarcină implică mai mulți agenți specializați sau necesită un pas de aprobare intermediar.
- **Compromis**: mai multe componente; necesită observabilitate la nivel de orchestrare.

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

Implementarea unui agent nu este o acțiune unică `push`. Este un ciclu și seamănă mult cu un ciclu de lansare software, pentru că exact asta este.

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

Ideea-cheie, preluată din [Lecția 10](../10-ai-agents-production/README.md): **evaluarea offline este un prag de trecere, nu un detaliu de care să te ocupi după aceea.** O versiune nouă a agentului nu este lansată decât dacă trece pragurile de evaluare. Observabilitatea online transmite apoi eșecurile din lumea reală înapoi în setul de teste offline. Acesta este întregul ciclu.

## Strategii de scalare

Scalarea unui agent diferă de scalarea unui API web fără stare, deoarece fiecare solicitare poate declanșa mai multe apeluri costisitoare către modele și instrumente. Patru tehnici fac cea mai mare parte a muncii.

**Gestionarea fără stare a solicitărilor.** Nu păstra starea utilizatorilor în memoria procesului. Persistă firele de conversație în magazinul de fire de conversație Foundry sau într-un serviciu de memorie, astfel încât orice instanță să poată gestiona orice solicitare. Așa poți scala pe orizontală — adaugi instanțe fără sesiuni persistente pe anumite instanțe.

**Rutarea modelelor.** Nu toate solicitările au nevoie de cel mai capabil (și cel mai scump) model. Rutează solicitările simple — clasificarea intenției, răspunsurile factuale scurte — către un model mic și rapid și rezervă modelul mare pentru raționamentul real. **Model Router** din Foundry poate face acest lucru în locul tău sau poți implementa singur un clasificator simplu. Vei construi versiunea DIY în laborator.

**Memorarea răspunsurilor în cache.** Multe întrebări adresate serviciului de asistență sunt aproape identice („cum îmi resetez parola?”). Memorează în cache răspunsurile la întrebările frecvente și oferă-le fără să apelezi deloc modelul. Chiar și o rată moderată de accesări din cache reduce semnificativ costul și latența.

**Concurență și controlul presiunii.** Furnizorii de modele au limite de rată. Limitează concurența, folosește reîncercări cu întârziere exponențială și gestionează elegant eșecurile (un răspuns „ne ocupăm de asta” pus în coadă e mai bun decât un 500).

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

Nu poți opera ceea ce nu poți vedea. După cum s-a explicat în Lecția 10, Microsoft Agent Framework emite în mod nativ trasări **OpenTelemetry** — fiecare apel de model, invocare de instrument și pas de orchestrare devine un span. În producție, exporți aceste spanuri în Microsoft Foundry (sau în orice backend compatibil cu OTel), pentru a putea:

- Urmări de la un capăt la altul o reclamație individuală a unui client, prin fiecare apel de model și instrument.
- Monitoriza în timp latența p50/p95 și costul per solicitare.
- Primi alerte privind creșterile ratei de eroare și anomaliile de cost înainte ca utilizatorii (sau echipa financiară) să le observe.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribute precum `customer.tier` și `routed.model` transformă un perete de trasări în întrebări la care se poate răspunde („clienții din segmentul enterprise sunt direcționați prea des către modelul mic?”).

## Optimizarea costurilor

Costurile agenților în producție sunt determinate în principal de tokenuri. Trei pârghii, în ordinea impactului:

1. **Alege un model de dimensiunea potrivită.** Un model mic care trece pragul de evaluare este aproape întotdeauna mai ieftin decât unul mare care trece și el. Folosește evaluarea pentru a *dovedi* că modelul mic este suficient de bun, în loc să alegi implicit cel mai mare model din precauție.
2. **Rutează în funcție de complexitate.** După cum s-a menționat mai sus — plătește tarifele modelului mare doar pentru solicitările care necesită raționamentul acestuia.
3. **Folosește cache-ul cât mai mult.** Cel mai ieftin apel de model este cel pe care nu îl faci niciodată.

Pragurile de evaluare și controlul costurilor reprezintă aceeași disciplină privită din două unghiuri: evaluarea îți indică *pragul minim de calitate*, iar rutarea și memorarea în cache mențin costul cât mai aproape de *costul* acelui prag.

## Considerații pentru implementarea în întreprinderi

**Guvernanță.** Agenții găzduiți moștenesc RBAC-ul, siguranța conținutului și înregistrarea de audit din Foundry. Acordă fiecărui agent o identitate gestionată cu privilegiile minime necesare — acces doar pentru citire la baza de cunoștințe, acces cu domeniu de aplicare restrâns la API-ul de gestionare a tichetelor și nimic în plus.

**Intervenție umană.** Unele acțiuni au consecințe prea importante pentru a fi automatizate complet — emiterea unei rambursări, ștergerea unui cont, escaladarea către o echipă juridică. Microsoft Agent Framework acceptă instrumente care **necesită aprobare**: agentul propune acțiunea, execuția se suspendă, o persoană o aprobă sau o respinge, iar fluxul de lucru se reia. Ai văzut mecanismul de bază în [Lecția 6](../06-building-trustworthy-agents/README.md); aici îl implementezi.

**MCP în producție.** [MCP](../11-agentic-protocols/README.md) permite agentului să utilizeze instrumente externe printr-o interfață standard. În producție, tratează fiecare server MCP ca pe o limită de încredere: fixează versiunea serverului, rulează-l cu o identitate cu domeniu de aplicare restrâns, validează rezultatele și nu îi expune niciodată secrete. Un server MCP este o dependență, iar dependențele trebuie actualizate cu patch-uri, auditate și limitate ca rată.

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

Cele trei diagrame — dezvoltare, implementare, execuție — prezintă același agent în trei etape ale vieții sale. Laboratorul următor te ghidează prin construirea lui.

## Laborator practic: un agent de asistență pentru clienți pregătit pentru producție

Deschide [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) și parcurge-l de la un capăt la altul. Vei asambla un **agent de asistență pentru clienți Contoso** cu toate aspectele de producție configurate:

1. **Apelarea instrumentelor** — consultarea stării comenzilor și deschiderea tichetelor de asistență.
2. **RAG** — răspunsul la întrebări despre politici folosind o bază de cunoștințe (Azure AI Search, cu o soluție de rezervă în memorie, astfel încât notebookul să ruleze și fără o resursă Search).
3. **Memorie** — păstrarea informațiilor despre client pe parcursul mai multor ture ale conversației.
4. **Rutarea modelelor** — un clasificator de complexitate direcționează fiecare solicitare către un model mic sau mare.
5. **Memorarea răspunsurilor în cache** — întrebările repetate primesc răspunsuri din cache.
6. **Aprobare umană** — rambursările peste un prag sunt suspendate până la aprobarea unei persoane.
7. **Flux de evaluare** — un set mic de teste offline evaluează agentul și servește drept prag pentru lansare.
8. **Observabilitate** — trasare OpenTelemetry pentru fiecare solicitare.

### Ghid pas cu pas

Notebookul este organizat astfel încât fiecare aspect de producție să fie o secțiune autonomă, care poate fi rulată. Elementul central este gestionarea solicitărilor prin rutare și memorare în cache:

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

Pragul de evaluare care protejează o lansare arată astfel:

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

Citește fiecare linie — notebookul menține intenționat primitivele simple, astfel încât nimic să nu fie ascuns în spatele unui apel de cadru de lucru.

## Validarea unui agent implementat cu teste de verificare rapidă

Pragul de evaluare de mai sus rulează *offline* pentru obiectul agentului tău. După ce agentul este implementat ca agent găzduit, mai ai nevoie de o verificare, și mai ieftină: **răspunde efectiv punctul final implementat?**

O implementare „reușită” dovedește doar că planul de control a acceptat definiția — nu și că agentul răspunde. O dependență lipsă, o rutare defectuoasă a modelului sau o conexiune expirată pot lăsa o implementare marcată cu verde, care nu returnează nimic. Un **test de fum** detectează problema în câteva secunde, la fiecare implementare, fără costul unei evaluări complete.

Acest depozit include un flux gata de utilizare pentru testarea de fum, construit cu [acțiunea GitHub AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) conține solicitări și aserțiuni pentru agentul de asistență Contoso (răspunsuri la întrebări despre politici bazate pe surse, căutarea unei comenzi, menținerea relevanței și continuitatea conversației pe mai multe schimburi). Cataloagele pentru agenții din celelalte lecții se găsesc alături de acesta — consultă [`tests/README.md`](../tests/README.md).
- **Flux de lucru** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se autentifică prin Azure OIDC și trimite prin POST fiecare solicitare la punctul final Responses al agentului, eșuând dacă oricare aserțiune nu este îndeplinită.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Rulează-l din fila **Actions** după ce agentul tău este implementat, furnizând punctul final al proiectului Foundry și numele agentului. Identitatea federată apelează punctul final fără să modifice agentul: acordă-i rolul **Foundry Agent Consumer** pentru agent sau pentru proiect, dacă vrei să testezi mai mulți agenți. Gândește-te la aceste niveluri ca la o piramidă: testele de fum (este accesibil și răspunde?) se execută la fiecare implementare, evaluarea offline (este suficient de bun pentru lansare?) se execută înainte de promovare, iar evaluarea online (cum se descurcă în practică?) se execută continuu.

## Verificarea cunoștințelor

Verifică-ți înțelegerea înainte de a trece la temă.

**1. Aproximativ ce proporție dintr-un agent de producție reprezintă „modelul” și ce reprezintă restul?**

<details>
<summary>Răspuns</summary>

Modelul reprezintă o parte minoritară a sistemului — se estimează adesea că este în jur de 20%. Restul este scheletul operațional: găzduire și versionare, identitate și RBAC, stare externalizată, gestionarea erorilor, urmărirea costurilor, evaluare și controale cu implicarea unui om. Trecerea în producție ține în principal de construirea tuturor componentelor *din jurul* buclei de raționare.
</details>

**2. Când ai alege un agent găzduit în locul unui agent găzduit de client?**

<details>
<summary>Răspuns</summary>

Alege un agent găzduit atunci când vrei să-ți păstrezi propriul cadru de lucru și propria buclă de raționare, iar Foundry să gestioneze găzduirea containerului, punctul final, scalarea, identitatea și observabilitatea. Tu continui să-ți întreții codul și dependențele. Alege găzduirea de către client atunci când codul trebuie să rămână în propriul proces al aplicației; alege un agent bazat pe prompturi atunci când vrei ca Foundry să gestioneze și orchestrarea.
</details>

**3. De ce trebuie ca un agent scalabil să nu păstreze stare în memoria propriului proces?**

<details>
<summary>Răspuns</summary>

Astfel, orice instanță poate gestiona orice solicitare, ceea ce permite scalarea orizontală fără sesiuni persistente. Starea conversației fiecărui utilizator este externalizată într-un depozit de fire de conversație sau într-un serviciu de memorie. Dacă starea ar fi păstrată în memoria procesului, ai pierde-o la repornire și nu ai putea distribui liber sarcina.
</details>

**4. Ce problemă rezolvă rutarea modelelor și cum se leagă de evaluare?**

<details>
<summary>Răspuns</summary>

Rutarea trimite solicitările simple către un model mic, ieftin și rapid și păstrează modelul mare pentru raționamente complexe, controlând atât latența, cât și costul. Se leagă de evaluare deoarece evaluarea este cea care *dovedește* că modelul mic este suficient de bun pentru o anumită categorie de solicitări — rutarea fără evaluare înseamnă să ghicești.
</details>

**5. Ce este o „poartă de evaluare” și unde se situează în ciclul de viață?**

<details>
<summary>Răspuns</summary>

O poartă de evaluare rulează un set de teste offline pentru o nouă versiune a agentului și blochează implementarea dacă rata de promovare nu depășește un prag. Se situează între „versionare” și „implementare” în ciclul de viață, făcând din calitate o condiție prealabilă lansării, în loc să fie ceva ce verifici după lansare.
</details>

**6. De ce ar trebui tratat un server MCP ca o limită de încredere în producție?**

<details>
<summary>Răspuns</summary>

Pentru că este o dependență externă pe care agentul tău o apelează. Ar trebui să-i fixezi versiunea, să-l rulezi cu o identitate cu permisiuni limitate, să-i validezi rezultatele, să-i limitezi rata de solicitări și să nu-i expui niciodată secrete — aceeași disciplină pe care o aplici oricărei dependențe terțe. Rezultatele sale intră în raționamentul agentului tău, așa că încrederea neverificată reprezintă un risc de securitate.
</details>

**7. Ce modificare are de obicei cel mai mare impact asupra costului unui agent de producție și de ce?**

<details>
<summary>Răspuns</summary>

Alegerea unui model de dimensiunea potrivită — folosirea celui mai mic model care trece totuși de poarta de evaluare. Costul este determinat în principal de tokenuri, iar un model mai mic care îndeplinește standardul de calitate este aproape întotdeauna mai ieftin decât unul mai mare. Memorarea în cache și rutarea reduc apoi costul și mai mult, însă alegerea modelului de bază potrivit are cel mai mare efect de ordinul întâi.
</details>

**8. Ce rol au atributele span-urilor precum `customer.tier` și `routed.model` în observabilitate?**

<details>
<summary>Răspuns</summary>

Ele transformă urmele brute în întrebări de business la care se poate răspunde. Fără atribute, ai un perete de span-uri; cu ele, poți întreba „clienții enterprise sunt direcționați prea des către modelul mic?” sau „ce model gestionează solicitările noastre cele mai lente?”. Atributele îți permit să filtrezi telemetria după dimensiunile importante pentru operațiunile tale.
</details>

## Temă

Ia agentul de asistență pentru clienți din laborator și adaptează-l pentru un scenariu specific: **un agent de asistență pentru facturarea abonamentelor unei companii SaaS.**

Lucrarea ta trebuie să:

1. **Înlocuiască instrumentele** cu unele relevante pentru facturare: `get_subscription_status`, `get_invoice` și `issue_credit` (creditele de peste 50 $ necesită aprobarea unei persoane).
2. **Adauge trei documente RAG** care să acopere politica de rambursare a companiei, ciclul de facturare și politica de anulare.
3. **Extindă setul de evaluare** la cel puțin opt cazuri, incluzând cel puțin două care *ar trebui* să declanșeze fluxul de aprobare umană, și să confirme că poarta de evaluare reușește sau eșuează corect.
4. **Adauge un raport de costuri**: după rularea a zece solicitări mixte prin agent, să afișeze câte au fost direcționate către modelul mic, câte către modelul mare și câte au fost servite din cache.

Scrie un scurt paragraf (într-o celulă markdown) în care să explici ce regulă de rutare a modelelor ai ales și cum ai valida-o folosind trafic real. Nu există un singur răspuns corect — evaluarea urmărește să vadă dacă preocupările legate de producție sunt integrate coerent.

## Rezumat

În această lecție ai dus un agent de la stadiul de prototip la cel de producție cu Microsoft Foundry:

- Saltul către producție ține în principal de **scheletul operațional** din jurul modelului — găzduire, identitate, stare, gestionarea erorilor, costuri, calitate și încredere.
- Ai învățat cele trei **modele de implementare** — găzduire de către client, Hosted Agents și Agent Workflows — și când se potrivește fiecare.
- Ai parcurs **ciclul de viață al agentului**, în care **evaluarea offline funcționează ca poartă de lansare**, iar observabilitatea online introduce din nou erorile în setul de teste.
- Ai aplicat **strategii de scalare** — proiectare fără stare, rutarea modelelor, memorarea în cache și concurență limitată — și le-ai asociat cu **optimizarea costurilor**.
- Ai integrat **controale pentru mediul enterprise**: RBAC, aprobare cu implicarea unui om și integrare MCP sigură pentru producție.
- Ai creat un **agent de asistență pentru clienți gata de producție**, care reunește toate aceste aspecte în cod executabil.

Lecția următoare parcurge drumul în direcția opusă: în loc să scalezi agenții în cloud, îi vei aduce *în jos*, pe o singură mașină de dezvoltare, și îi vei rula în întregime local.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentația Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Prezentare generală a serviciului Microsoft Foundry Agent</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router în Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Acțiunea GitHub AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Lecția anterioară

[Crearea agenților pentru utilizarea computerului (CUA)](../15-browser-use/README.md)

## Lecția următoare

[Crearea agenților AI locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->