# Agenți IA în producție: observabilitate și evaluare

[![Agenți IA în producție](../../../translated_images/ro/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Pe măsură ce agenții IA trec de la prototipuri experimentale la aplicații din lumea reală, devine important să le putem înțelege comportamentul, să le monitorizăm performanța și să le evaluăm sistematic rezultatele.

## Obiective de învățare

După parcurgerea acestei lecții, vei ști cum să/înțelegi:
- Conceptele de bază ale observabilității și evaluării agenților
- Tehnici de îmbunătățire a performanței, costurilor și eficienței agenților
- Ce să evaluezi și cum să-ți evaluezi sistematic agenții IA
- Cum să controlezi costurile atunci când implementezi agenți IA în producție
- Cum să instrumentezi agenții creați cu Microsoft Agent Framework

Scopul este să-ți oferim cunoștințele necesare pentru a-ți transforma agenții „cutie neagră” în sisteme transparente, ușor de gestionat și fiabile.

_**Notă:** Este important să implementezi agenți IA siguri și de încredere. Consultă și lecția [Crearea unor agenți IA de încredere](../06-building-trustworthy-agents/README.md) .._

## Urme și segmente

Instrumentele de observabilitate, precum [Langfuse](https://langfuse.com/) sau [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) reprezintă, de regulă, execuțiile agenților sub formă de urme și segmente.

- **Urmă** reprezintă o sarcină completă a agentului, de la început până la sfârșit (cum ar fi gestionarea unei solicitări a utilizatorului).
- **Segmentele** sunt pași individuali din cadrul urmei (cum ar fi apelarea unui model lingvistic sau recuperarea datelor).

![Arbore de urme în Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Fără observabilitate, un agent IA poate părea o „cutie neagră” – starea și raționamentul său intern sunt opace, ceea ce face dificilă diagnosticarea problemelor sau optimizarea performanței. Cu ajutorul observabilității, agenții devin „cutii de sticlă”, oferind transparența esențială pentru construirea încrederii și pentru a ne asigura că funcționează conform intenției. 

## De ce este importantă observabilitatea în mediile de producție

Trecerea agenților IA în mediile de producție aduce un nou set de provocări și cerințe. Observabilitatea nu mai este un „moft”, ci o capacitate esențială:

*   **Depanare și analiză a cauzei principale**: Când un agent eșuează sau produce un rezultat neașteptat, instrumentele de observabilitate oferă urmele necesare pentru a identifica sursa erorii. Acest lucru este deosebit de important pentru agenții complecși, care pot implica mai multe apeluri LLM, interacțiuni cu instrumente și logică condițională.
*   **Gestionarea latenței și a costurilor**: Agenții IA se bazează adesea pe LLM-uri și alte API-uri externe, facturate per token sau per apel. Observabilitatea permite urmărirea precisă a acestor apeluri, ajutând la identificarea operațiunilor excesiv de lente sau costisitoare. Astfel, echipele pot optimiza prompturile, selecta modele mai eficiente sau reproiecta fluxurile de lucru pentru a gestiona costurile operaționale și a asigura o experiență bună pentru utilizatori.
*   **Încredere, siguranță și conformitate**: În multe aplicații, este important să ne asigurăm că agenții se comportă în siguranță și în mod etic. Observabilitatea oferă o pistă de audit a acțiunilor și deciziilor agentului. Aceasta poate fi folosită pentru a detecta și a atenua probleme precum injectarea de prompturi, generarea de conținut dăunător sau gestionarea necorespunzătoare a informațiilor de identificare personală (PII). De exemplu, poți examina urmele pentru a înțelege de ce agentul a oferit un anumit răspuns sau a folosit un anumit instrument.
*   **Cicluri de îmbunătățire continuă**: Datele de observabilitate stau la baza unui proces iterativ de dezvoltare. Monitorizând performanța agenților în lumea reală, echipele pot identifica domeniile care necesită îmbunătățiri, pot colecta date pentru ajustarea fină a modelelor și pot valida impactul modificărilor. Astfel se creează un ciclu de feedback în care informațiile obținute din evaluarea online în producție ghidează experimentarea și rafinarea offline, ducând la o performanță tot mai bună a agentului.

## Valori-cheie de urmărit

Pentru a monitoriza și a înțelege comportamentul agentului, trebuie urmărite o serie de valori și semnale. Deși valorile specifice pot varia în funcție de scopul agentului, unele sunt importante în toate cazurile.

Iată câteva dintre cele mai frecvente valori monitorizate de instrumentele de observabilitate:

**Latență:** Cât de repede răspunde agentul? Timpii lungi de așteptare afectează negativ experiența utilizatorului. Ar trebui să măsori latența sarcinilor și a pașilor individuali prin urmărirea execuțiilor agentului. De exemplu, un agent care are nevoie de 20 de secunde pentru toate apelurile de model ar putea fi accelerat prin folosirea unui model mai rapid sau prin executarea în paralel a apelurilor de model.

**Costuri:** Care este costul per execuție a agentului? Agenții IA se bazează pe apeluri LLM facturate per token sau pe API-uri externe. Utilizarea frecventă a instrumentelor sau prompturile multiple pot crește rapid costurile. De exemplu, dacă un agent apelează un LLM de cinci ori pentru o îmbunătățire marginală a calității, trebuie să evaluezi dacă acest cost este justificat sau dacă ai putea reduce numărul de apeluri ori folosi un model mai ieftin. Monitorizarea în timp real poate ajuta și la identificarea creșterilor neașteptate (de exemplu, erori care provoacă bucle excesive de apeluri API).

**Erori de solicitare:** Câte solicitări nu a reușit să proceseze agentul? Acestea pot include erori API sau apeluri eșuate ale instrumentelor. Pentru a-ți face agentul mai robust în producție, poți configura mecanisme de rezervă sau reîncercări. De exemplu, dacă furnizorul LLM A nu funcționează, poți trece la furnizorul LLM B ca soluție de rezervă.

**Feedbackul utilizatorilor:** Colectarea evaluărilor directe de la utilizatori oferă informații valoroase. Acestea pot include evaluări explicite (👍de apreciere/👎de dezaprobare, ⭐1-5 stele) sau comentarii textuale. Feedbackul negativ consecvent ar trebui să te alerteze, deoarece indică faptul că agentul nu funcționează conform așteptărilor. 

**Feedback implicit al utilizatorilor:** Comportamentul utilizatorilor oferă feedback indirect chiar și în absența evaluărilor explicite. Acesta poate include reformularea imediată a întrebărilor, solicitări repetate sau apăsarea butonului de reîncercare. De exemplu, dacă observi că utilizatorii pun în mod repetat aceeași întrebare, este un semn că agentul nu funcționează conform așteptărilor.

**Acuratețe:** Cât de des produce agentul rezultate corecte sau dezirabile? Definițiile acurateței variază (de exemplu, corectitudinea rezolvării problemelor, acuratețea recuperării informațiilor, satisfacția utilizatorilor). Primul pas este să definești cum arată succesul pentru agentul tău. Poți urmări acuratețea prin verificări automate, scoruri de evaluare sau etichete de finalizare a sarcinilor. De exemplu, poți marca urmele ca „reușite” sau „eșuate”. 

**Valori de evaluare automată:** Poți configura și evaluări automate. De exemplu, poți folosi un LLM pentru a nota rezultatul agentului, de pildă pentru a stabili dacă este util, corect sau nu. Există și mai multe biblioteci open source care te ajută să evaluezi diferite aspecte ale agentului. De exemplu, [RAGAS](https://docs.ragas.io/) pentru agenții RAG sau [LLM Guard](https://github.com/protectai/llm-guard) pentru a detecta limbajul dăunător sau injectarea de prompturi. 

În practică, o combinație a acestor valori oferă cea mai bună imagine asupra stării unui agent IA. În acest capitol, [notebookul exemplificativ](./code_samples/10-expense_claim-demo.ipynb), îți vom arăta cum arată aceste valori în exemple reale, dar mai întâi vom învăța cum arată un flux de lucru tipic de evaluare.

## Instrumentează-ți agentul

Pentru a colecta date de urmărire, va trebui să-ți instrumentezi codul. Scopul este să instrumentezi codul agentului astfel încât să emită urme și valori care pot fi capturate, procesate și vizualizate de o platformă de observabilitate.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) a devenit un standard industrial pentru observabilitatea LLM-urilor. Oferă un set de API-uri, SDK-uri și instrumente pentru generarea, colectarea și exportarea datelor de telemetrie. 

Există multe biblioteci de instrumentare care învelesc cadrele existente pentru agenți și facilitează exportul segmentelor OpenTelemetry către un instrument de observabilitate. Microsoft Agent Framework integrează nativ OpenTelemetry. Mai jos este un exemplu de instrumentare a unui agent MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Caietul [cu exemplul](./code_samples/10-expense_claim-demo.ipynb) din acest capitol va demonstra cum să-ți instrumentezi agentul MAF.

**Crearea manuală a segmentelor:** Deși bibliotecile de instrumentare oferă o bază bună, există adesea situații în care sunt necesare informații mai detaliate sau personalizate. Poți crea manual segmente pentru a adăuga logică personalizată aplicației. Mai important, poți îmbogăți segmentele create automat sau manual cu atribute personalizate (cunoscute și sub numele de etichete sau metadate). Aceste atribute pot include date specifice domeniului de activitate, calcule intermediare sau orice context care ar putea fi util pentru depanare sau analiză, cum ar fi `user_id`, `session_id`, sau `model_version`.

Exemplu de creare manuală a urmelor și segmentelor cu [SDK-ul Langfuse pentru Python](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluarea agenților

Observabilitatea ne oferă valori, dar evaluarea este procesul de analizare a acestor date (și de efectuare a testelor) pentru a determina cât de bine funcționează un agent IA și cum poate fi îmbunătățit. Cu alte cuvinte, după ce ai aceste urme și valori, cum le folosești pentru a evalua agentul și a lua decizii? 

Evaluarea regulată este importantă deoarece agenții IA sunt adesea nedeterminiști și pot evolua (în urma actualizărilor sau a modificării comportamentului modelului) – fără evaluare, nu ai ști dacă „agentul inteligent” își face într-adevăr treaba bine sau dacă performanța sa a regresat.

Există două categorii de evaluări pentru agenții IA: **evaluarea online** și **evaluarea offline**. Ambele sunt valoroase și se completează reciproc. De obicei, începem cu evaluarea offline, deoarece aceasta este etapa minimă necesară înainte de implementarea oricărui agent.

### Evaluarea offline

![Elementele setului de date în Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Aceasta presupune evaluarea agentului într-un mediu controlat, de regulă folosind seturi de date de test, nu solicitări reale ale utilizatorilor. Folosești seturi de date selectate, pentru care cunoști rezultatul așteptat sau comportamentul corect, apoi rulezi agentul pe acestea. 

De exemplu, dacă ai creat un agent pentru probleme de matematică formulate în cuvinte, ai putea avea un [set de date de test](https://huggingface.co/datasets/openai/gsm8k) cu 100 de probleme ale căror răspunsuri sunt cunoscute. Evaluarea offline se face adesea în timpul dezvoltării (și poate face parte din fluxurile CI/CD) pentru a verifica îmbunătățirile sau a preveni regresiile. Avantajul este că evaluarea este **repetabilă și poți obține valori clare de acuratețe, deoarece ai răspunsurile corecte de referință**. De asemenea, ai putea simula solicitări ale utilizatorilor și compara răspunsurile agentului cu răspunsurile ideale sau folosi valorile automate descrise mai sus. 

Principala provocare a evaluării offline este să te asiguri că setul de date de testare este cuprinzător și rămâne relevant – agentul poate avea rezultate bune pe un set de testare fix, dar se poate confrunta în producție cu solicitări foarte diferite. Prin urmare, ar trebui să actualizezi seturile de testare cu noi cazuri-limită și exemple care reflectă situații din lumea reală. Este util să folosești atât un set mic de teste rapide („smoke test”), cât și seturi mai ample de evaluare: seturile mici pentru verificări rapide, iar cele mai mari pentru valori de performanță mai cuprinzătoare.

### Evaluarea online 

![Prezentare generală a valorilor de observabilitate](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Aceasta se referă la evaluarea agentului într-un mediu real, adică în timpul utilizării efective în producție. Evaluarea online presupune monitorizarea performanței agentului în interacțiunile reale cu utilizatorii și analiza continuă a rezultatelor. 

De exemplu, ai putea urmări ratele de succes, scorurile de satisfacție ale utilizatorilor sau alte valori pentru traficul real. Avantajul evaluării online este că **surprinde aspecte pe care s-ar putea să nu le anticipezi într-un mediu de testare** – poți observa în timp deriva modelului (dacă eficiența agentului scade pe măsură ce se schimbă tiparele intrărilor) și poți detecta solicitări sau situații neașteptate care nu se regăseau în datele de testare. Astfel obții o imagine reală a comportamentului agentului în condiții reale. 

Evaluarea online presupune adesea colectarea feedbackului implicit și explicit al utilizatorilor, după cum am discutat, și eventual efectuarea unor teste shadow sau a unor teste A/B (în care o versiune nouă a agentului rulează în paralel pentru a fi comparată cu cea veche). Provocarea este că poate fi dificil să obții etichete sau scoruri fiabile pentru interacțiunile în timp real – s-ar putea să te bazezi pe feedbackul utilizatorilor sau pe valori din etapele ulterioare (cum ar fi dacă utilizatorul a dat clic pe rezultat). 

### Combinarea celor două

Evaluările online și offline nu se exclud reciproc, ci se completează foarte bine. Informațiile obținute prin monitorizarea online (de exemplu, noi tipuri de solicitări ale utilizatorilor la care agentul se descurcă slab) pot fi folosite pentru a completa și îmbunătăți seturile de date de testare offline. În schimb, agenții care au rezultate bune la testele offline pot fi implementați și monitorizați online cu mai multă încredere. 

De fapt, multe echipe adoptă un ciclu: 

_evaluează offline -> implementează -> monitorizează online -> colectează cazuri noi de eșec -> adaugă-le la setul de date offline -> rafinează agentul -> repetă_.

## Probleme frecvente

Pe măsură ce implementezi agenți IA în producție, te poți confrunta cu diverse provocări. Iată câteva probleme frecvente și soluțiile lor posibile:

| **Problemă**    | **Soluție posibilă**   |
| ------------- | ------------------ |
| Agentul IA nu execută sarcinile în mod consecvent | - Rafinează promptul dat agentului IA; formulează clar obiectivele.<br>- Identifică situațiile în care împărțirea sarcinilor în subsarcini și gestionarea lor de către mai mulți agenți ar putea fi utilă. |
| Agentul IA intră în bucle continue  | - Asigură-te că ai condiții clare de terminare, astfel încât agentul să știe când să oprească procesul.<br>- Pentru sarcinile complexe care necesită raționament și planificare, folosește un model mai mare, specializat în sarcini de raționament. |
| Apelurile agentului IA către instrumente nu funcționează bine   | - Testează și validează rezultatul instrumentului în afara sistemului agentului.<br>- Rafinează parametrii definiți, prompturile și denumirile instrumentelor.  |
| Sistemul multi-agent nu funcționează în mod consecvent | - Rafinează prompturile date fiecărui agent pentru a te asigura că sunt specifice și diferite între ele.<br>- Creează un sistem ierarhic, folosind un agent de „rutare” sau un agent de control pentru a determina care agent este potrivit. |

Multe dintre aceste probleme pot fi identificate mai eficient dacă există observabilitate. Urmele și valorile discutate anterior ajută la identificarea exactă a locului din fluxul de lucru al agentului în care apar problemele, ceea ce face depanarea și optimizarea mult mai eficiente.

## Gestionarea costurilor

Iată câteva strategii pentru gestionarea costurilor de implementare a agenților IA în producție:

**Utilizarea modelelor mai mici:** Modele lingvistice mici (SLM-uri) pot funcționa bine pentru anumite cazuri de utilizare agentică și pot reduce semnificativ costurile. După cum am menționat mai devreme, construirea unui sistem de evaluare pentru a determina și compara performanța cu cea a modelelor mai mari este cea mai bună metodă de a înțelege cât de bine va funcționa un SLM pentru cazul dvs. de utilizare. Luați în considerare folosirea SLM-urilor pentru sarcini mai simple, precum clasificarea intenției sau extragerea parametrilor, rezervând modelele mai mari pentru raționamente complexe.

**Utilizarea unui model de rutare:** O strategie similară este să folosiți o varietate de modele și dimensiuni. Puteți folosi un LLM/un SLM sau o funcție fără server pentru a direcționa solicitările către modelele cele mai potrivite, în funcție de complexitate. Acest lucru va contribui și la reducerea costurilor, asigurând totodată performanța necesară pentru sarcinile potrivite. De exemplu, direcționați interogările simple către modele mai mici și mai rapide și folosiți modelele mari, costisitoare, doar pentru sarcini de raționament complex.

**Memorarea în cache a răspunsurilor:** Identificarea solicitărilor și sarcinilor frecvente și furnizarea răspunsurilor înainte ca acestea să treacă prin sistemul agentic este o modalitate bună de a reduce volumul solicitărilor similare. Puteți chiar implementa un flux care să identifice cât de similară este o solicitare cu cele memorate în cache, folosind modele AI mai simple. Această strategie poate reduce semnificativ costurile pentru întrebările frecvente sau fluxurile de lucru uzuale.

## Să vedem cum funcționează în practică

Pentru a rula [notebookul de evaluare Foundry](./code_samples/10-python-agent-framework.ipynb), finalizați [configurarea cursului](../00-course-setup/README.md#verify-your-setup). Evaluatorul său folosește aceeași implementare a modelului și nu necesită un serviciu extern de telemetrie.

În [notebookul exemplificativ din această secțiune](./code_samples/10-expense_claim-demo.ipynb), vom vedea exemple despre cum putem folosi instrumente de observabilitate pentru a monitoriza și evalua agentul nostru.


### Mai aveți întrebări despre agenții AI în producție?

Alăturați-vă [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a cunoaște alți cursanți, a participa la ore de consultații și a primi răspunsuri la întrebările dvs. despre agenții AI.

## Gata de lansare?

Acum știți cum să observați un agent cu ajutorul trace-urilor, span-urilor și metricilor și cum să îl evaluați offline și online. Aceste idei se dezvoltă în lecțiile următoare, inclusiv în Lecția 16, despre implementarea la scară largă. Pentru un curs separat, de la un capăt la altul, care reunește practicile de producție într-un singur agent, explorați:

**[Construirea agenților AI de la zero până în producție](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** este conceput pentru a fi parcurs în ordine, folosind un singur exemplu: un **agent de onboarding pentru dezvoltatori**. Acesta parcurge întregul ciclu de viață:

- **Proiectare**, apoi **construire** cu Microsoft Agent Framework.
- **Evaluare** în Microsoft Foundry, aplicând ideile de evaluare offline și online din această lecție.
- **Implementare** ca agent găzduit și pregătirea sa pentru producție: guvernanță, memorie, un set de instrumente prin MCP și A2A.

Deși acest curs prezintă concepte de producție în mai multe lecții, Zero To Production le reunește într-un parcurs complet, de la un capăt la altul, cu un singur agent.

## Lecția anterioară

[Modelul de proiectare al metacogniției](../09-metacognition/README.md)

## Lecția următoare

[Protocoale agentice](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->