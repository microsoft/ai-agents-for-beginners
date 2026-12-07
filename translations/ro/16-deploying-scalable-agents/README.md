# Implementarea agenților scalabili cu Microsoft Foundry

![Implementarea agenților scalabili](../../../translated_images/ro/lesson-16-thumbnail.d78cace536bc5d50.webp)

Până în acest moment al cursului, ați creat agenți care rulează pe laptopul dvs., într-un notebook, conduși de `az login` și câteva variabile de mediu. Aceasta este exact modalitatea corectă de a învăța. Nu este însă modul corect de a rula un agent de care mii de clienți depind la ora 3 dimineața.

Această lecție tratează decalajul dintre „funcționează pe mașina mea” și „funcționează fiabil și accesibil în producție”. Acoperim acest decalaj folosind **Microsoft Foundry** și **Microsoft Foundry Agent Service**, construind un agent real de asistență pentru clienți care are instrumente, recuperare, memorie, evaluare și monitorizare.

## Introducere

Această lecție va acoperi:

- Diferența dintre un **agent prototip** și un **agent implementat**, și de ce tranziția ține în special de tot ceea ce este *în jurul* modelului.
- **Modele de implementare** pentru agenți: găzduire pe client, găzduire ca serviciu (Hosted Agents), și orchestrare prin fluxuri de lucru.
- **Ciclul de viață al agentului** pe Microsoft Foundry — creare, versionare, implementare, evaluare, observare, retragere.
- **Strategii de scalare**: rutare a modelului, caching, concurență și design fără stare.
- **Observabilitate** cu OpenTelemetry și trasarea în Foundry.
- **Optimizare a costurilor** prin selecția modelului, rutare și porți de evaluare.
- **Aspecte enterprise**: guvernanță, aprobare umană și rularea serverelor MCP în siguranță în producție.

## Obiective de învățare

După finalizarea acestei lecții, veți ști cum să:

- Alegeți modelul potrivit de implementare pentru un anumit volum de lucru al agentului.
- Implementați un agent pe Microsoft Foundry Agent Service astfel încât să fie versionat, guvernat și observabil.
- Instrumentați un agent pentru trasare și conectați un pipeline de evaluare care rulează înainte de fiecare lansare.
- Aplicați rutarea și cachingul modelului pentru a menține latența și costul sub control la scară.
- Adăugați o poartă de aprobare umană pentru acțiuni cu risc ridicat și integrați un server MCP într-un mod sigur pentru producție.

## Pregătiri necesare

Această lecție presupune că ați finalizat lecțiile anterioare și că vă simțiți confortabil cu:

- Construirea agenților cu [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Lecția 14).
- [Folosirea uneltelor](../04-tool-use/README.md) (Lecția 4) și [Agentic RAG](../05-agentic-rag/README.md) (Lecția 5).
- [Memoria agentului](../13-agent-memory/README.md) (Lecția 13) și [Protocoalele agentului / MCP](../11-agentic-protocols/README.md) (Lecția 11).
- [Observabilitate și evaluare](../10-ai-agents-production/README.md) (Lecția 10) — această lecție este construită direct pe ea.

Aveți nevoie, de asemenea, de:

- Un **abonament Azure** și un **proiect Microsoft Foundry** cu cel puțin un model de chat implementat.
- **Azure CLI** autentificat (`az login`).
- Python 3.12+ și pachetele din depozitul [`requirements.txt`](../../../requirements.txt).

## De la prototip la producție: ce se schimbă de fapt

Un agent prototip și un agent de producție împărtășesc același ciclu principal — raționamentul, apelarea uneltelor, răspunsul. Ceea ce se schimbă este tot ce este în jurul acestui ciclu. Modelul reprezintă poate 20% dintr-un agent de producție; restul de 80% este scheletul operațional.

| Aspect | Prototip | Producție |
| --- | --- | --- |
| **Găzduire** | Rulează în notebook-ul dvs. | Rulează ca serviciu găzduit, versionat și lansat progresiv |
| **Identitate** | Token `az login` al dvs. | Identitate gestionată cu RBAC restricționat |
| **Stare** | În memorie, pierdută la repornire | Externalizată (thread store, memory service) |
| **Eșec** | Veți vedea traceback-ul | Retrieri, fallback-uri, dead-letter, alerte |
| **Cost** | „Câteva cenți” | Urmărit pe fiecare cerere, rutat, memorat în cache, bugetat |
| **Calitate** | Evaluați vizual ieșirea | Evaluat automat înainte de fiecare lansare |
| **Încredere** | Aprobați fiecare acțiune | Politici + om în buclă pentru acțiuni riscante |

Țineți cont de acest tabel. Fiecare secțiune de mai jos corespunde unuia dintre aceste rânduri.

## Modele de implementare a agenților

Există trei modele pe care le veți folosi, adesea în combinație.

Înainte de a alege un runtime de producție, comparați [tipurile de agenți Microsoft într-o privire în Lecția 02](../02-explore-agentic-frameworks/README.md#tipuri-de-agenți-microsoft-pe-scurt). Alegeți un agent prompt Foundry când modelul, instrucțiunile și uneltele sunt suficiente, sau un agent găzduit când aveți nevoie de propriul framework, stare, middleware sau orchestrare multi-agent. Un agent prompt cu Microsoft Copilot harness (preview) adaugă gestionarea multi-pas a fișierelor, uneltelor și abilităților, dar Microsoft nu recomandă această versiune preview pentru sarcini de producție. Harness este o alegere de runtime pentru un agent prompt, nu un tip de agent separat.

### 1. Agenți găzduiți pe client

Obiectul agentului trăiește în procesul *aplicației dvs.* Codul dvs. apelează direct furnizorul modelului; ciclul de raționament rulează în serviciul dvs. Așa a făcut fiecare lecție anterioară.

- **Utilizați-l când** aveți nevoie de control complet asupra ciclului, middleware personalizat sau încorporați agentul într-un backend existent.
- **Compromis**: dvs. gestionați singur scalarea, starea și reziliența.

### 2. Agenți găzduiți (Foundry Agent Service)

Pachetați propriul cod de agent și framework într-un container. Codul dvs. deține ciclul de raționament și orchestrarea; Foundry rulează containerul și oferă endpoint-ul, identitatea, scalarea și observabilitatea. Este diferit de un agent prompt, la care Foundry în plus deține orchestrarea.

- **Utilizați-l când** aveți nevoie de propriul framework, stare, middleware sau orchestrare multi-agent cu găzduire gestionată de Foundry.
- **Compromis**: tot voi mențineți logica agentului și dependențele, deși Foundry gestionează găzduirea.

### 3. Fluxuri de lucru ale agenților

Mai mulți agenți (și instrumente) sunt compuși într-un graf cu flux de control explicit — pași secvențiali, ramificări, noduri de aprobare umană și puncte de control durabile care pot pune pauză și relua. Aceasta este capacitatea **Fluxuri de lucru** din Microsoft Agent Framework aplicată la scară de implementare.

- **Utilizați-l când** o singură sarcină cuprinde mai mulți agenți specializați sau necesită un pas de aprobare la mijloc.
- **Compromis**: mai multe piese în mișcare; necesită observabilitate la nivel de orchestrare.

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

## Ciclul de viață al agentului pe Microsoft Foundry

Implementarea unui agent nu este o operațiune unică `push`. Este un ciclu și seamănă mult cu un ciclu de lansare software, pentru că exact asta este.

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

Ideea principală, preluată din [Lecția 10](../10-ai-agents-production/README.md): **evaluarea offline este o poartă, nu o idee ulterioară.** O nouă versiune de agent nu este lansată dacă nu trece pragurile dvs. de evaluare. Observabilitatea online apoi întoarce eșecurile din lumea reală în setul dvs. de teste offline. Acesta este întregul ciclu.

## Strategii de scalare

Scalarea unui agent este diferită de scalarea unei API web fără stare, pentru că fiecare cerere poate declanșa multiple apeluri costisitoare de model și unealtă. Patru tehnici suportă cea mai mare parte a încărcării.

**Manipulare fără stare a cererilor.** Nu păstrați stare per utilizator în memoria procesului dvs. Persistă firele de conversație în depozitul de fire Foundry sau într-un serviciu de memorie astfel încât orice instanță să poată gestiona orice cerere. Acesta este ceea ce vă permite scalarea orizontală – adăugați instanțe, fără sesiuni lipicioase.

**Rutarea modelului.** Nu fiecare cerere necesită cel mai capabil (și cel mai scump) model. Rutați cererile simple — clasificare de intenție, răspunsuri scurte și factuale — către un model mic și rapid și păstrați modelul mare pentru raționament autentic. **Model Router** din Foundry poate face asta pentru dvs., sau puteți implementa un clasificator ușor chiar dvs. Veți construi versiunea DIY în laborator.

**Caching de răspuns.** Multe interogări de suport sunt aproape duplicate („cum îmi resetez parola?”). Cache-uiți răspunsurile la întrebările comune și livrați-le fără a apela modelul deloc. Chiar și o rată modestă de cache reduce semnificativ costul și latența.

**Concurența și presiunea inversă.** Furnizorii de modele au limite de rată. Limitați concurența, folosiți retrieri cu backoff exponențial și eșuați elegant (un răspuns în coadă „lucrăm la asta” este mai bun decât un 500).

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

## Observabilitate în producție

Nu puteți opera ceea ce nu puteți vedea. Așa cum s-a acoperit în Lecția 10, Microsoft Agent Framework emite trasări **OpenTelemetry** nativ — fiecare apel al modelului, invocare a unei unelte și pas de orchestrare devine o span-are. În producție exportați aceste span-uri către Microsoft Foundry (sau orice backend compatibil OTel) astfel încât să puteți:

- Urmări o singură reclamație a clientului de la început până la sfârșit prin fiecare apel de model și uneltă.
- Monitoriza p50/p95 latență și cost pe cerere în timp.
- Alertare la creșteri bruște ale ratei de eroare și anomalii de cost înainte ca utilizatorii dvs. (sau echipa financiară) să observe.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribute precum `customer.tier` și `routed.model` sunt cele care transformă un zid de trasări în întrebări ce pot fi răspunse („primește clienții enterprise rutare prea frecventă pe modelul mic?”).

## Optimizarea costurilor

Costul în agenții de producție este dominat de tokeni. Trei levieruri, în ordinea impactului:

1. **Dimensionați corect modelul.** Un model mic care trece poarta dvs. de evaluare este aproape întotdeauna mai ieftin decât unul mare care trece la fel. Folosiți evaluarea pentru a *dovedi* că modelul mic este suficient de bun în loc să folosiți ca implicit cel mai mare model de frică.
2. **Rutați după complexitate.** Ca mai sus — plătiți preț de model mare doar pentru cererile care necesită raționament de model mare.
3. **Cacheuiți agresiv.** Cel mai ieftin apel al modelului este cel pe care nu îl faceți niciodată.

Porțile de evaluare și controlul costurilor sunt aceeași disciplină văzută din două unghiuri: evaluarea vă spune *etajul calității*, rutarea și caching-ul vă păstrează aproape de *costul* acelui etaj.

## Considerații pentru implementări enterprise

**Guvernanță.** Agenții găzduiți moștenesc RBAC, siguranța conținutului și jurnalizarea auditului din Foundry. Dați fiecărui agent o identitate gestionată cu cele mai mici privilegii necesare — acces doar în citire la baza de cunoștințe, acces restricționat la API-ul de ticketing, nimic mai mult.

**Om în buclă.** Unele acțiuni sunt prea importante pentru a fi automatizate complet — emiterea unei rambursări, ștergerea unui cont, escaladarea către o echipă juridică. Microsoft Agent Framework suportă unelte care **necesită aprobare**: agentul propune acțiunea, execuția se pune în pauză, un om aprobă sau respinge, iar fluxul de lucru reia. Ați văzut primitivul în [Lecția 6](../06-building-trustworthy-agents/README.md); aici îl implementați.

**MCP în producție.** [MCP](../11-agentic-protocols/README.md) permite agentului să consume unelte externe printr-un interfață standard. În producție, tratați fiecare server MCP ca o frontieră neîncredere: fixați versiunea serverului, rulați-l cu o identitate restricționată, validați ieșirile acestuia și niciodată nu expuneți secrete către el. Un server MCP este o dependență, iar dependențele se parchează, auditează și limitează de rată.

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

Cele trei diagrame — dezvoltare, implementare, runtime — sunt același agent în trei stadii ale vieții sale. Laboratorul care urmează vă va ghida prin construirea lui.

## Laborator practic: un agent de suport pentru clienți gata pentru producție

Deschideți [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) și parcurgeți-l de la început până la sfârșit. Veți asambla un **agent de suport clienți Contoso** cu toate preocupările de producție integrate:

1. **Apelare de unelte** — verifică starea comenzii și deschide tichete de suport.
2. **RAG** — răspunde la întrebări despre politici dintr-o bază de cunoștințe (Azure AI Search, cu fallback în memorie pentru a putea rula notebook-ul fără resursă Search).
3. **Memorie** — își amintește clientul pe parcursul conversației.
4. **Rutarea modelului** — un clasificator de complexitate direcționează fiecare cerere către un model mic sau mare.
5. **Caching de răspuns** — întrebările repetitive sunt servite din cache.
6. **Aprobare umană** — rambursările peste un prag se pun în așteptare pentru semnătura umană.
7. **Pipeline de evaluare** — un mic set offline de teste evaluează agentul și funcționează ca poartă de lansare.
8. **Observabilitate** — trasare OpenTelemetry în jurul fiecărei cereri.

### Parcurgere

Notebook-ul este organizat astfel încât fiecare preocupare de producție este o secțiune autosuficientă, executabilă. Inima lui este handler-ul de cereri cu rutare-plus-caching:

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

Citiți fiecare linie — notebook-ul păstrează primitivele deliberat mici ca să nu ascundă nimic în spatele unui apel de framework.

## Validarea unui agent implementat cu teste smoke

Poarta de evaluare de mai sus rulează *offline* împotriva obiectului agentului dvs. Odată ce agentul este implementat ca Hosted Agent, aveți nevoie de încă o verificare, și mai ieftină: **endpoint-ul implementat răspunde efectiv?**

A implementa „cu succes” dovedește doar că planul de control a acceptat definiția — nu dovedește că agentul răspunde. O dependență lipsă, o rutare greșită a modelului sau o conexiune expirată pot lăsa o implementare verde care nu întoarce nimic. Un **test smoke** prinde asta în câteva secunde, la fiecare implementare, fără costul unei evaluări complete.

Acest depozit furnizează un pipeline gata de utilizat pentru test smoke bazat pe [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) conține prompturi și afirmații pentru agentul de suport Contoso (răspunsuri bazate pe politici, căutare comandă, menținerea subiectului și continuitate multi-turn). Cataloagele altor agenți pentru lecții trăiesc alături — vezi [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) se autentifică cu Azure OIDC și trimite POST fiecare prompt către endpoint-ul Responses al agentului, eșuând jobul la orice afirmație nereușită.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Rulează-l din fila **Actions** odată ce agentul tău este implementat, furnizând endpoint-ul proiectului Foundry și numele agentului. Identitatea federată are nevoie de rolul **Azure AI User** la nivelul proiectului Foundry. Gândește-te la straturi ca la o piramidă: teste smoke (este accesibil și răspunde?) rulează la fiecare implementare, evaluarea offline (este suficient de bun pentru lansare?) rulează înainte de promovare, iar evaluarea online (cum performează în mediul real?) rulează continuu.

## Verificare de cunoștințe

Testează-ți înțelegerea înainte de a trece la temă.

**1. Aproximativ cât de mult dintr-un agent de producție este „modelul” și ce reprezintă restul?**

<details>
<summary>Răspuns</summary>

Modelul este o minoritate a sistemului — de obicei citat ca fiind în jur de 20%. Restul reprezintă scheletul operațional: găzduire și versionare, identitate și RBAC, stare externalizată, gestionarea erorilor, monitorizarea costurilor, evaluare și controale cu intervenție umană. Trecerea în producție înseamnă în principal construirea a totul *în jurul* buclei de raționament.
</details>

**2. Când ai alege un Agent Găzduit în locul unui agent găzduit pe client?**

<details>
<summary>Răspuns</summary>

Alege un agent găzduit când dorești să-ți păstrezi propriul cadru și buclă de raționament, în timp ce Foundry gestionează găzduirea containerului, endpoint-ul, scalarea, identitatea și observabilitatea. Îți menții în continuare codul și dependențele. Alege agent găzduit pe client când codul trebuie să rămână în propriul proces al aplicației tale; alege un agent prompt când vrei ca Foundry să gestioneze și orchestrarea.
</details>

**3. De ce trebuie ca un agent scalabil să fie stateless în memoria procesului său?**

<details>
<summary>Răspuns</summary>

Astfel orice instanță poate prelua orice cerere, ceea ce permite scalarea orizontală fără sesiuni sticky. Starea conversației per utilizator este externalizată într-un magazin de thread-uri sau serviciu de memorie. Dacă starea ar fi ținută în memoria procesului, s-ar pierde la repornire și nu s-ar putea distribui sarcina liber.
</details>

**4. Ce problemă rezolvă rutarea modelului și care este legătura cu evaluarea?**

<details>
<summary>Răspuns</summary>

Rutarea trimite cererile simple către un model mic, ieftin și rapid și păstrează modelul mare pentru raționamentul autentic, controlând atât latența, cât și costul. Se leagă de evaluare deoarece evaluarea este ceea ce *demonstrează* că modelul mic este suficient de bun pentru o clasă de cereri — rutarea fără evaluare este o ghicire.
</details>

**5. Ce este un „poartă de evaluare” și unde se află în ciclul de viață?**

<details>
<summary>Răspuns</summary>

O poartă de evaluare rulează un set de teste offline pe o nouă versiune a agentului și blochează implementarea dacă rata de trecere nu atinge un prag. Ea este plasată între "versiune" și "implementare" în ciclul de viață, făcând calitatea o condiție prealabilă pentru lansare în loc să fie verificată după lansare.
</details>

**6. De ce serverul MCP trebuie tratat ca o graniță neîncredere în producție?**

<details>
<summary>Răspuns</summary>

Pentru că este o dependență externă la care agentul tău face apel. Trebuie să-i fixezi versiunea, să-l rulezi cu o identitate limitată, să validezi ieșirile, să îi limitezi rata de solicitări și să nu expui niciodată secrete către el — aceeași disciplină aplicată oricărei dependențe terțe. Ieșirile sale circulă în raționamentul agentului, deci încrederea nevalidată reprezintă un risc de securitate.
</details>

**7. Care modificare unică are de obicei cel mai mare impact asupra costului unui agent de producție și de ce?**

<details>
<summary>Răspuns</summary>

Dimensionarea corectă a modelului — folosirea celui mai mic model care trece poarta ta de evaluare. Costul este dominat de tokeni, iar un model mai mic care îndeplinește standardul de calitate este aproape întotdeauna mai ieftin decât unul mai mare. Caching-ul și rutarea reduc apoi costul și mai mult, dar alegerea modelului de bază corect are cel mai mare efect de ordin întâi.
</details>

**8. Ce rol au atributele span-ului precum `customer.tier` și `routed.model` în observabilitate?**

<details>
<summary>Răspuns</summary>

Ele transformă urmele brute în întrebări de business care pot primi răspuns. Fără atribute ai un zid de span-uri; cu ele poți întreba „sunt clienții enterprise direcționați prea des către modelul mic?” sau „care model prelucrează cele mai lente cereri ale noastre?” Atributele sunt modul în care segmentezi telemetria în funcție de dimensiunile relevante pentru operațiunea ta.
</details>

## Temă

Ia agentul de suport clienți din laborator și întărește-l pentru un scenariu specific: **un agent de suport pentru facturare prin abonament pentru o companie SaaS.**

Trimiterea ta trebuie să:

1. **Înlocuiască uneltele** cu cele relevante pentru facturare: `get_subscription_status`, `get_invoice` și `issue_credit` (creditele peste 50$ necesită aprobare umană).
2. **Adauge trei documente RAG** care acoperă politica companiei de rambursare, ciclul de facturare și politica de anulare.
3. **Extindă setul de evaluare** la cel puțin opt cazuri, incluzând cel puțin două care *ar trebui* să declanșeze calea cu aprobare umană, și confirmă că poarta de evaluare trece sau respinge corect.
4. **Adauge un raport de cost**: după ce rulezi zece interogări mixte prin agent, afișează câte au mers către modelul mic, câte către modelul mare și câte au fost servite din cache.

Scrie un paragraf scurt (într-o celulă markdown) care explică regula de rutare a modelului aleasă și cum ai valida-o cu trafic real. Nu există un singur răspuns corect — ești evaluat pe cât de coerente sunt înglobate preocupările de producție.

## Rezumat

În această lecție ai mutat un agent din prototip în producție cu Microsoft Foundry:

- Saltul către producție este în principal despre **scheletul operațional** din jurul modelului — găzduire, identitate, stare, gestionarea erorilor, cost, calitate și încredere.
- Ai învățat cele trei **modele de implementare** — client-hosted, Agenți găzduiți și Fluxuri de lucru pentru Agenți — și când se potrivesc fiecare.
- Ai parcurs **ciclul de viață al agentului**, unde evaluarea offline **acționează ca poartă de lansare** iar observabilitatea online alimentează erorile înapoi în setul de teste.
- Ai aplicat **strategii de scalare** — design stateless, rutarea modelului, caching și concurență limitată — și le-ai conectat la **optimizarea costurilor**.
- Ai integrat **controale pentru întreprindere**: RBAC, aprobare cu intervenție umană și integrare MCP sigură pentru producție.
- Ai construit un **agent de suport clienți pregătit pentru producție** care leagă toate aceste preocupări într-un cod rulabil.

Lecția următoare merge în direcția opusă: în loc să scalezi agenți în cloud, îi vei aduce *în jos* pe o singură mașină a dezvoltatorului și îi vei rula local complet.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentația Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Prezentare generală Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router în Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protocolul Contextului Modelului (MCP)</a>

## Lecția anterioară

[Construirea agenților de utilizare a calculatorului (CUA)](../15-browser-use/README.md)

## Lecția următoare

[Crearea agenților AI locali](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->