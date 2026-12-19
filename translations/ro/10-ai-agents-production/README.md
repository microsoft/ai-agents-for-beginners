# Agenți AI în producție: observabilitate și evaluare

[![Agenți AI în producție](../../../translated_images/ro/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Pe măsură ce agenții AI trec de la prototipuri experimentale la aplicații din lumea reală, devine important să le înțelegem comportamentul, să le monitorizăm performanța și să le evaluăm sistematic rezultatele.

## Obiective de învățare

După parcurgerea acestei lecții, vei ști să/înțelegi:
- Conceptele de bază ale observabilității și evaluării agenților
- Tehnici de îmbunătățire a performanței, costurilor și eficienței agenților
- Ce să evaluezi și cum să-ți evaluezi sistematic agenții AI
- Cum să controlezi costurile la implementarea agenților AI în producție
- Cum să instrumentezi agenții creați cu Microsoft Agent Framework

Scopul este să-ți oferim cunoștințele necesare pentru a-ți transforma agenții „cutie neagră” în sisteme transparente, gestionabile și fiabile.

_**Notă:** Este important să implementezi agenți AI siguri și de încredere. Consultă și lecția [Crearea de agenți AI de încredere](../06-building-trustworthy-agents/README.md) de asemenea._

## Urme și segmente

Instrumentele de observabilitate, precum [Langfuse](https://langfuse.com/) sau [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) reprezintă de obicei execuțiile agenților ca urme și segmente.

- **O urmă** reprezintă o sarcină completă a agentului, de la început până la sfârșit (cum ar fi gestionarea unei solicitări a utilizatorului).
- **Segmentele** sunt pași individuali din cadrul urmei (cum ar fi apelarea unui model lingvistic sau recuperarea datelor).

![Arborele de urme în Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Fără observabilitate, un agent AI poate părea o „cutie neagră” – starea sa internă și raționamentul sunt opace, ceea ce face dificilă diagnosticarea problemelor sau optimizarea performanței. Cu observabilitate, agenții devin „cutii de sticlă”, oferind transparența esențială pentru consolidarea încrederii și asigurarea funcționării conform așteptărilor. 

## De ce contează observabilitatea în mediile de producție

Trecerea agenților AI în mediile de producție introduce un nou set de provocări și cerințe. Observabilitatea nu mai este un „lux”, ci o capabilitate esențială:

*   **Depanare și analiză a cauzei principale**: Când un agent eșuează sau produce un rezultat neașteptat, instrumentele de observabilitate oferă urmele necesare pentru a identifica sursa erorii. Acest lucru este deosebit de important pentru agenții complecși, care pot implica mai multe apeluri LLM, interacțiuni cu instrumente și logică condițională.
*   **Gestionarea latenței și a costurilor**: Agenții AI se bazează adesea pe LLM-uri și alte API-uri externe, facturate per token sau per apel. Observabilitatea permite urmărirea precisă a acestor apeluri și ajută la identificarea operațiunilor excesiv de lente sau costisitoare. Astfel, echipele pot optimiza prompturile, pot alege modele mai eficiente sau pot reproiecta fluxurile de lucru pentru a gestiona costurile operaționale și a asigura o experiență bună pentru utilizatori.
*   **Încredere, siguranță și conformitate**: În multe aplicații, este important să ne asigurăm că agenții se comportă în siguranță și în mod etic. Observabilitatea oferă o pistă de audit a acțiunilor și deciziilor agentului. Aceasta poate fi folosită pentru a detecta și a atenua probleme precum injectarea de prompturi, generarea de conținut dăunător sau gestionarea necorespunzătoare a informațiilor cu caracter personal identificabil (PII). De exemplu, poți examina urmele pentru a înțelege de ce agentul a oferit un anumit răspuns sau a folosit un anumit instrument.
*   **Bucle de îmbunătățire continuă**: Datele de observabilitate stau la baza unui proces de dezvoltare iterativ. Monitorizând performanța agenților în lumea reală, echipele pot identifica aspectele care necesită îmbunătățiri, pot colecta date pentru ajustarea fină a modelelor și pot valida impactul schimbărilor. Astfel se creează o buclă de feedback în care informațiile obținute din evaluarea online în producție ghidează experimentarea și rafinarea offline, ducând la o performanță tot mai bună a agentului.

## Indicatori esențiali de urmărit

Pentru a monitoriza și înțelege comportamentul agenților, trebuie urmărite o serie de indicatori și semnale. Indicatorii specifici pot varia în funcție de scopul agentului, însă unii sunt importanți în toate cazurile.

Iată câțiva dintre cei mai frecvenți indicatori monitorizați de instrumentele de observabilitate:

**Latență:** Cât de repede răspunde agentul? Timpii mari de așteptare afectează negativ experiența utilizatorului. Ar trebui să măsori latența sarcinilor și a pașilor individuali, urmărind execuțiile agentului. De exemplu, un agent care petrece 20 de secunde cu toate apelurile către modele ar putea fi accelerat prin folosirea unui model mai rapid sau prin executarea în paralel a apelurilor către modele.

**Costuri:** Care este costul per execuție a agentului? Agenții AI se bazează pe apeluri LLM facturate per token sau pe API-uri externe. Utilizarea frecventă a instrumentelor sau prompturile multiple pot crește rapid costurile. De exemplu, dacă un agent apelează un LLM de cinci ori pentru o îmbunătățire marginală a calității, trebuie să evaluezi dacă acest cost se justifică sau dacă poți reduce numărul de apeluri ori folosi un model mai ieftin. Monitorizarea în timp real poate ajuta și la identificarea creșterilor neașteptate (de exemplu, erori care provoacă bucle excesive de apeluri API).

**Erori ale solicitărilor:** Câte solicitări nu a reușit agentul să gestioneze? Acestea pot include erori API sau apeluri eșuate către instrumente. Pentru a spori reziliența agentului la astfel de probleme în producție, poți configura mecanisme de rezervă sau reîncercări. De exemplu, dacă furnizorul LLM A nu funcționează, poți trece la furnizorul LLM B ca soluție de rezervă.

**Feedbackul utilizatorilor:** Evaluările directe din partea utilizatorilor oferă informații valoroase. Acestea pot include evaluări explicite (👍aprecieri pozitive/👎aprecieri negative, ⭐1–5 stele) sau comentarii textuale. Feedbackul negativ constant ar trebui să te alerteze, deoarece este un semn că agentul nu funcționează conform așteptărilor. 

**Feedback implicit din partea utilizatorilor:** Comportamentul utilizatorilor oferă feedback indirect, chiar și fără evaluări explicite. Acesta poate include reformularea imediată a întrebării, solicitări repetate sau apăsarea unui buton de reîncercare. De exemplu, dacă observi că utilizatorii pun în mod repetat aceeași întrebare, este un semn că agentul nu funcționează conform așteptărilor.

**Acuratețe:** Cât de des produce agentul rezultate corecte sau dezirabile? Definițiile acurateței variază (de exemplu, corectitudinea rezolvării problemelor, acuratețea recuperării informațiilor, satisfacția utilizatorilor). Primul pas este să definești cum arată succesul pentru agentul tău. Poți urmări acuratețea prin verificări automate, scoruri de evaluare sau etichete de finalizare a sarcinilor. De exemplu, poți marca urmele ca „reușite” sau „eșuate”. 

**Indicatori de evaluare automată:** Poți configura și evaluări automate. De exemplu, poți folosi un LLM pentru a evalua rezultatul agentului, verificând dacă este util, corect sau nu. Există și mai multe biblioteci open source care te ajută să evaluezi diferite aspecte ale agentului. De exemplu, [RAGAS](https://docs.ragas.io/) pentru agenții RAG sau [LLM Guard](https://github.com/protectai/llm-guard) pentru a detecta limbajul dăunător sau injectarea de prompturi. 

În practică, o combinație a acestor indicatori oferă cea mai bună imagine asupra stării unui agent AI. În acest capitol, [exemplul de notebook](./code_samples/10-expense_claim-demo.ipynb)îți vom arăta cum arată acești indicatori în exemple reale, dar mai întâi vom învăța cum arată un flux de lucru tipic pentru evaluare.

## Instrumentarea agentului

Pentru a colecta date de urmărire, va trebui să-ți instrumentezi codul. Scopul este ca instrumentarea codului agentului să genereze urme și indicatori care pot fi capturați, procesați și vizualizați de o platformă de observabilitate.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) a devenit un standard industrial pentru observabilitatea LLM-urilor. Oferă un set de API-uri, SDK-uri și instrumente pentru generarea, colectarea și exportul datelor de telemetrie. 

Există numeroase biblioteci de instrumentare care învelesc cadrele de lucru existente pentru agenți și facilitează exportul segmentelor OpenTelemetry către un instrument de observabilitate. Microsoft Agent Framework se integrează nativ cu OpenTelemetry. Mai jos este un exemplu de instrumentare a unui agent MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Blocul de cod [din notebook-ul exemplu](./code_samples/10-expense_claim-demo.ipynb) din acest capitol va demonstra cum să-ți instrumentezi agentul MAF.

**Crearea manuală a segmentelor:** Deși bibliotecile de instrumentare oferă o bază bună, există adesea situații în care sunt necesare informații mai detaliate sau personalizate. Poți crea manual segmente pentru a adăuga logică personalizată aplicației. Mai important, poți îmbogăți segmentele create automat sau manual cu atribute personalizate (cunoscute și ca etichete sau metadate). Aceste atribute pot include date specifice domeniului de activitate, calcule intermediare sau orice context util pentru depanare sau analiză, cum ar fi `user_id`, `session_id`, sau `model_version`.

Exemplu de creare manuală a urmelor și segmentelor cu [SDK-ul Python Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluarea agenților

Observabilitatea ne oferă indicatori, însă evaluarea este procesul de analizare a acestor date (și de efectuare a testelor) pentru a determina cât de bine funcționează un agent AI și cum poate fi îmbunătățit. Cu alte cuvinte, după ce ai aceste urme și valori, cum le folosești pentru a evalua agentul și a lua decizii? 

Evaluarea regulată este importantă, deoarece agenții AI sunt adesea nedeterminiști și se pot schimba (în urma actualizărilor sau a modificării comportamentului modelului) – fără evaluare, nu ai ști dacă „agentul tău inteligent” își face bine treaba sau dacă performanța sa a regresat.

Există două categorii de evaluări pentru agenții AI: **evaluarea online** și **evaluarea offline**. Ambele sunt valoroase și se completează reciproc. De obicei, începem cu evaluarea offline, deoarece aceasta este etapa minimă necesară înainte de implementarea oricărui agent.

### Evaluarea offline

![Elemente din setul de date în Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Aceasta presupune evaluarea agentului într-un mediu controlat, de obicei folosind seturi de date de testare, nu solicitări reale ale utilizatorilor. Folosești seturi de date atent selectate, în care cunoști rezultatul așteptat sau comportamentul corect, apoi rulezi agentul pe acestea. 

De exemplu, dacă ai creat un agent pentru probleme matematice formulate în limbaj natural, ai putea avea un [set de date de testare](https://huggingface.co/datasets/openai/gsm8k) cu 100 de probleme ale căror răspunsuri sunt cunoscute. Evaluarea offline se face adesea în timpul dezvoltării (și poate face parte din fluxurile CI/CD) pentru a verifica îmbunătățirile sau a preveni regresiile. Avantajul este că evaluarea este **repetabilă și poți obține indicatori clari de acuratețe, deoarece ai valorile de referință**. De asemenea, poți simula solicitările utilizatorilor și măsura răspunsurile agentului în raport cu răspunsurile ideale sau poți folosi indicatorii automatizați descriși mai sus. 

Principala provocare a evaluării offline este să te asiguri că setul de date de testare este cuprinzător și rămâne relevant – agentul poate avea rezultate bune pe un set de testare fix, dar poate întâlni solicitări foarte diferite în producție. Prin urmare, ar trebui să actualizezi seturile de testare cu noi cazuri-limită și exemple care reflectă situații din lumea reală. Este utilă o combinație de cazuri restrânse de „testare rapidă” și seturi de evaluare mai mari: seturi mici pentru verificări rapide și seturi mai mari pentru indicatori de performanță mai cuprinzători.

### Evaluarea online 

![Prezentare generală a indicatorilor de observabilitate](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Aceasta se referă la evaluarea agentului într-un mediu real, în timpul utilizării efective în producție. Evaluarea online presupune monitorizarea performanței agentului în interacțiunile reale cu utilizatorii și analizarea continuă a rezultatelor. 

De exemplu, ai putea urmări ratele de succes, scorurile de satisfacție a utilizatorilor sau alți indicatori pentru traficul real. Avantajul evaluării online este că **surprinde aspecte pe care s-ar putea să nu le anticipezi într-un mediu de laborator** – poți observa deriva modelului în timp (dacă eficiența agentului scade pe măsură ce tiparele de intrare se modifică) și poți detecta solicitări sau situații neașteptate care nu se aflau în datele de testare. Astfel, obții o imagine reală asupra comportamentului agentului în lumea reală. 

Evaluarea online presupune adesea colectarea feedbackului implicit și explicit al utilizatorilor, așa cum am discutat, și eventual efectuarea unor teste în umbră sau a unor teste/A/B (în care o versiune nouă a agentului rulează în paralel cu cea veche, pentru a le compara). Provocarea este că poate fi dificil să obții etichete sau scoruri fiabile pentru interacțiunile live – s-ar putea să te bazezi pe feedbackul utilizatorilor sau pe indicatori din etapele ulterioare (cum ar fi dacă utilizatorul a dat clic pe rezultat). 

### Combinarea celor două

Evaluările online și offline nu se exclud reciproc; ele se completează foarte bine. Informațiile obținute prin monitorizarea online (de exemplu, noi tipuri de solicitări ale utilizatorilor pentru care agentul are rezultate slabe) pot fi folosite pentru a completa și îmbunătăți seturile de date de testare offline. În schimb, agenții care au rezultate bune la testele offline pot fi implementați și monitorizați online cu mai multă încredere. 

De fapt, multe echipe adoptă un ciclu: 

_evaluare offline –> implementare –> monitorizare online –> colectarea cazurilor noi de eșec –> adăugarea lor în setul de date offline –> rafinarea agentului –> repetare_.

## Probleme frecvente

La implementarea agenților AI în producție, este posibil să întâmpini diverse provocări. Iată câteva probleme frecvente și soluțiile lor posibile:

| **Problemă**    | **Soluție posibilă**   |
| ------------- | ------------------ |
| Agentul AI nu îndeplinește sarcinile în mod consecvent | - Rafinează promptul oferit agentului AI; formulează clar obiectivele.<br>- Identifică situațiile în care împărțirea sarcinilor în subsarcini și gestionarea lor de către mai mulți agenți poate fi de ajutor. |
| Agentul AI intră în bucle continue  | - Asigură-te că ai definit clar condițiile de terminare, astfel încât agentul să știe când să oprească procesul.<br>- Pentru sarcinile complexe care necesită raționament și planificare, folosește un model mai mare, specializat în sarcini de raționament. |
| Apelurile agentului AI către instrumente nu funcționează bine   | - Testează și validează rezultatul instrumentului în afara sistemului agentului.<br>- Rafinează parametrii definiți, prompturile și denumirile instrumentelor.  |
| Sistemul multiagent nu funcționează în mod consecvent | - Rafinează prompturile oferite fiecărui agent, pentru a te asigura că sunt specifice și distincte unele de altele.<br>- Creează un sistem ierarhic folosind un agent de „rutare” sau de control, care să determine agentul potrivit. |

Multe dintre aceste probleme pot fi identificate mai eficient dacă există observabilitate. Urmele și indicatorii discutați mai sus ajută la localizarea exactă a problemelor din fluxul de lucru al agentului, făcând depanarea și optimizarea mult mai eficiente.

## Gestionarea costurilor

Iată câteva strategii pentru gestionarea costurilor de implementare a agenților AI în producție:

**Utilizarea modelelor mai mici:** Modele lingvistice mici (SLM-uri) pot funcționa bine în anumite cazuri de utilizare cu agenți și pot reduce semnificativ costurile. După cum am menționat mai devreme, construirea unui sistem de evaluare pentru a determina și compara performanța cu cea a modelelor mai mari este cea mai bună modalitate de a înțelege cât de bine va funcționa un SLM pentru cazul dvs. de utilizare. Luați în considerare utilizarea SLM-urilor pentru sarcini mai simple, precum clasificarea intențiilor sau extragerea parametrilor, rezervând modelele mai mari pentru raționamente complexe.

**Utilizarea unui model de rutare:** O strategie similară este utilizarea unei varietăți de modele și dimensiuni. Puteți folosi un LLM,/un SLM sau o funcție serverless pentru a direcționa solicitările, în funcție de complexitate, către modelele cele mai potrivite. Acest lucru va contribui și la reducerea costurilor, asigurând totodată performanța pentru sarcinile potrivite. De exemplu, direcționați interogările simple către modele mai mici și mai rapide și folosiți modelele mari și costisitoare doar pentru sarcini de raționament complex.

**Memorarea în cache a răspunsurilor:** Identificarea solicitărilor și sarcinilor frecvente și furnizarea răspunsurilor înainte ca acestea să treacă prin sistemul dvs. cu agenți este o modalitate bună de a reduce volumul solicitărilor similare. Puteți chiar implementa un flux pentru a identifica cât de asemănătoare este o solicitare cu cele memorate în cache, folosind modele AI mai simple. Această strategie poate reduce semnificativ costurile pentru întrebările frecvente sau fluxurile de lucru uzuale.

## Să vedem cum funcționează în practică

Pentru a rula [notebookul de evaluare Foundry](./code_samples/10-python-agent-framework.ipynb), finalizați configurarea [cursului](../00-course-setup/README.md#verify-your-setup). Evaluatorul său folosește aceeași implementare a modelului și nu necesită un serviciu extern de telemetrie.

În [notebookul-exemplu din această secțiune](./code_samples/10-expense_claim-demo.ipynb), vom vedea exemple despre cum putem folosi instrumente de observabilitate pentru a monitoriza și evalua agentul nostru.


### Mai aveți întrebări despre agenții AI în producție?

Alăturați-vă [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările despre agenții AI.

## Gata de lansare?

Acum știți cum să observați un agent cu ajutorul traselor, segmentelor și valorilor metrice și cum să-l evaluați offline și online. Aceste idei se dezvoltă în lecțiile următoare, inclusiv în lecția 16 despre implementarea la scară. Pentru un curs separat, de la un capăt la altul, care reunește practicile de producție într-un singur agent, consultați:

**[Crearea agenților AI de la zero până în producție](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** este conceput pentru a fi parcurs în ordine, folosind un singur exemplu: un agent de **integrare a dezvoltatorilor**. Acesta parcurge întregul ciclu de viață:

- **Proiectați**, apoi **construiți** cu Microsoft Agent Framework.
- **Evaluați** în Microsoft Foundry, aplicând ideile de evaluare offline și online din această lecție.
- **Implementați** ca agent găzduit și pregătiți-l pentru producție: guvernanță, memorie, o trusă de instrumente prin MCP și A2A.

Deși acest curs prezintă concepte de producție în mai multe lecții, Zero To Production le reunește într-un parcurs complet, de la un capăt la altul, cu un singur agent.

## Lecția precedentă

[Tiparul de proiectare a metacogniției](../09-metacognition/README.md)

## Lecția următoare

[Protocoale agentice](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->