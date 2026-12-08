# Agenți AI în producție: observabilitate și evaluare

[![Agenți AI în producție](../../../translated_images/ro/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Pe măsură ce agenții AI trec de la prototipuri experimentale la aplicații din lumea reală, devine important să le înțelegem comportamentul, să le monitorizăm performanța și să le evaluăm sistematic rezultatele.

## Obiective de învățare

După parcurgerea acestei lecții, vei ști cum să/vei înțelege:
- Conceptele de bază ale observabilității și evaluării agenților
- Tehnici de îmbunătățire a performanței, a costurilor și a eficienței agenților
- Ce și cum să evaluezi sistematic la agenții tăi AI
- Cum să controlezi costurile atunci când implementezi agenți AI în producție
- Cum să instrumentezi agenții creați cu Microsoft Agent Framework

Scopul este să-ți oferim cunoștințele necesare pentru a-ți transforma agenții „cutie neagră” în sisteme transparente, gestionabile și fiabile.

_**Notă:** Este important să implementezi agenți AI siguri și de încredere. Consultă și lecția [Crearea unor agenți AI de încredere](../06-building-trustworthy-agents/README.md)._

## Urmăriri și intervale

Instrumentele de observabilitate precum [Langfuse](https://langfuse.com/) sau [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) reprezintă de obicei execuțiile agenților sub formă de urmăriri și intervale.

- **Urmărirea** reprezintă o sarcină completă a unui agent, de la început până la sfârșit (cum ar fi gestionarea unei interogări a utilizatorului).
- **Intervalele** sunt pași individuali din cadrul urmăririi (cum ar fi apelarea unui model lingvistic sau preluarea datelor).

![Arborele de urmărire în Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Fără observabilitate, un agent AI poate părea o „cutie neagră” – starea sa internă și raționamentul sunt opace, ceea ce face dificilă diagnosticarea problemelor sau optimizarea performanței. Cu observabilitate, agenții devin „cutii de sticlă”, oferind transparența esențială pentru a construi încredere și a ne asigura că funcționează conform intenției. 

## De ce contează observabilitatea în mediile de producție

Trecerea agenților AI în mediile de producție introduce un nou set de provocări și cerințe. Observabilitatea nu mai este un „plus plăcut de avut”, ci o capabilitate esențială:

*   **Depanare și analiză a cauzelor principale**: Atunci când un agent eșuează sau generează un rezultat neașteptat, instrumentele de observabilitate oferă urmăririle necesare pentru a identifica sursa erorii. Acest lucru este deosebit de important pentru agenții complecși, care pot implica mai multe apeluri LLM, interacțiuni cu instrumente și logică condițională.
*   **Gestionarea latenței și a costurilor**: Agenții AI se bazează adesea pe LLM-uri și alte API-uri externe, facturate per token sau per apel. Observabilitatea permite urmărirea precisă a acestor apeluri, ajutând la identificarea operațiunilor excesiv de lente sau costisitoare. Astfel, echipele pot optimiza prompturile, pot selecta modele mai eficiente sau pot reproiecta fluxurile de lucru pentru a gestiona costurile operaționale și a asigura o experiență bună pentru utilizatori.
*   **Încredere, siguranță și conformitate**: În multe aplicații, este important să ne asigurăm că agenții se comportă în siguranță și în mod etic. Observabilitatea oferă un jurnal de audit al acțiunilor și deciziilor agenților. Acesta poate fi folosit pentru a detecta și a reduce probleme precum injectarea de prompturi, generarea de conținut dăunător sau gestionarea necorespunzătoare a informațiilor de identificare personală (PII). De exemplu, poți examina urmăririle pentru a înțelege de ce un agent a oferit un anumit răspuns sau a folosit un anumit instrument.
*   **Cicluri de îmbunătățire continuă**: Datele de observabilitate stau la baza unui proces de dezvoltare iterativ. Monitorizând performanța agenților în lumea reală, echipele pot identifica domeniile care necesită îmbunătățiri, pot colecta date pentru ajustarea fină a modelelor și pot valida impactul modificărilor. Astfel se creează o buclă de feedback în care informațiile din producție obținute prin evaluarea online orientează experimentarea și rafinarea offline, ducând la îmbunătățirea progresivă a performanței agenților.

## Indicatori cheie de urmărit

Pentru a monitoriza și a înțelege comportamentul agenților, trebuie urmărite o serie de indicatori și semnale. Deși indicatorii specifici pot varia în funcție de scopul agentului, unii sunt importanți în toate cazurile.

Iată câțiva dintre cei mai frecvenți indicatori monitorizați de instrumentele de observabilitate:

**Latență:** Cât de repede răspunde agentul? Timpii mari de așteptare afectează negativ experiența utilizatorului. Ar trebui să măsori latența sarcinilor și a pașilor individuali, urmărind execuțiile agentului. De exemplu, un agent care are nevoie de 20 de secunde pentru toate apelurile către modele ar putea fi accelerat prin utilizarea unui model mai rapid sau prin executarea în paralel a apelurilor.

**Costuri:** Care este costul unei execuții a agentului? Agenții AI se bazează pe apeluri LLM facturate per token sau pe API-uri externe. Utilizarea frecventă a instrumentelor sau numeroasele prompturi pot crește rapid costurile. De exemplu, dacă un agent apelează un LLM de cinci ori pentru o îmbunătățire marginală a calității, trebuie să evaluezi dacă acest cost este justificat sau dacă ai putea reduce numărul de apeluri ori folosi un model mai ieftin. Monitorizarea în timp real poate ajuta și la identificarea creșterilor neașteptate (de exemplu, erori care duc la bucle excesive de apeluri API).

**Erori de solicitare:** Câte solicitări nu a reușit să gestioneze agentul? Acestea pot include erori API sau apeluri nereușite ale instrumentelor. Pentru a face agentul mai robust în producție, poți configura apoi soluții alternative sau reîncercări. De exemplu, dacă furnizorul LLM A nu funcționează, treci la furnizorul LLM B ca soluție de rezervă.

**Feedbackul utilizatorilor:** Colectarea evaluărilor directe ale utilizatorilor oferă informații valoroase. Acestea pot include evaluări explicite (👍 de apreciere/👎 de dezaprobare, ⭐ de la 1 la 5) sau comentarii textuale. Feedbackul negativ constant ar trebui să te alerteze, deoarece indică faptul că agentul nu funcționează conform așteptărilor. 

**Feedbackul implicit al utilizatorilor:** Comportamentul utilizatorilor oferă feedback indirect chiar și în absența evaluărilor explicite. Acesta poate include reformularea imediată a întrebărilor, interogări repetate sau apăsarea butonului de reîncercare. De exemplu, dacă observi că utilizatorii pun în mod repetat aceeași întrebare, înseamnă că agentul nu funcționează conform așteptărilor.

**Acuratețe:** Cât de des produce agentul rezultate corecte sau dezirabile? Definițiile acurateței variază (de exemplu, corectitudinea rezolvării problemelor, acuratețea regăsirii informațiilor, satisfacția utilizatorilor). Primul pas este să definești cum arată succesul pentru agentul tău. Poți urmări acuratețea prin verificări automate, scoruri de evaluare sau etichete de finalizare a sarcinilor. De exemplu, poți marca urmăririle ca „reușite” sau „eșuate”. 

**Indicatori de evaluare automată:** Poți configura și evaluări automate. De exemplu, poți folosi un LLM pentru a evalua rezultatul agentului, de pildă dacă este util, exact sau nu. Există și mai multe biblioteci open source care te ajută să evaluezi diferite aspecte ale agentului. De exemplu, [RAGAS](https://docs.ragas.io/) pentru agenții RAG sau [LLM Guard](https://github.com/protectai/llm-guard) pentru detectarea limbajului dăunător sau a injectării de prompturi. 

În practică, o combinație a acestor indicatori oferă cea mai bună imagine asupra stării unui agent AI. În acest capitol, în [notebookul exemplificativ](./code_samples/10-expense_claim-demo.ipynb), îți vom arăta cum arată acești indicatori în exemple reale, dar mai întâi vom afla cum arată un flux de lucru obișnuit de evaluare.

## Instrumentează-ți agentul

Pentru a colecta date de urmărire, va trebui să-ți instrumentezi codul. Scopul este să instrumentezi codul agentului astfel încât să genereze urmăriri și indicatori care pot fi capturați, procesați și vizualizați de o platformă de observabilitate.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) a devenit un standard industrial pentru observabilitatea LLM-urilor. Oferă un set de API-uri, SDK-uri și instrumente pentru generarea, colectarea și exportarea datelor de telemetrie. 

Există multe biblioteci de instrumentare care învelesc cadrele existente pentru agenți și facilitează exportul intervalelor OpenTelemetry către un instrument de observabilitate. Microsoft Agent Framework se integrează nativ cu OpenTelemetry. Mai jos este un exemplu de instrumentare a unui agent MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Notebookul exemplificativ](./code_samples/10-expense_claim-demo.ipynb) din acest capitol va demonstra cum să-ți instrumentezi agentul MAF.

**Crearea manuală a intervalelor:** Deși bibliotecile de instrumentare oferă o bază bună, adesea sunt necesare informații mai detaliate sau personalizate. Poți crea manual intervale pentru a adăuga logică personalizată a aplicației. Mai important, acestea pot îmbogăți intervalele create automat sau manual cu atribute personalizate (cunoscute și ca etichete sau metadate). Aceste atribute pot include date specifice domeniului de activitate, calcule intermediare sau orice context care ar putea fi util pentru depanare sau analiză, precum `user_id`, `session_id` sau `model_version`.

Exemplu de creare manuală a urmăririlor și intervalelor cu [SDK-ul Python Langfuse](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluarea agenților

Observabilitatea ne oferă indicatori, însă evaluarea este procesul de analizare a acestor date (și de efectuare a testelor) pentru a determina cât de bine funcționează un agent AI și cum poate fi îmbunătățit. Cu alte cuvinte, odată ce ai aceste urmăriri și măsurători, cum le folosești pentru a evalua agentul și a lua decizii? 

Evaluarea regulată este importantă deoarece agenții AI sunt adesea nedeterminiști și pot evolua (prin actualizări sau modificări ale comportamentului modelului) – fără evaluare, nu ai ști dacă „agentul inteligent” își face bine treaba sau dacă performanța sa a regresat.

Există două categorii de evaluări pentru agenții AI: **evaluare online** și **evaluare offline**. Ambele sunt valoroase și se completează reciproc. De obicei, începem cu evaluarea offline, deoarece aceasta este etapa minimă necesară înainte de implementarea oricărui agent.

### Evaluare offline

![Elemente ale setului de date în Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Aceasta presupune evaluarea agentului într-un mediu controlat, de obicei folosind seturi de date de testare, nu interogări reale ale utilizatorilor. Folosești seturi de date atent selectate, pentru care cunoști rezultatul așteptat sau comportamentul corect, apoi rulezi agentul folosindu-le. 

De exemplu, dacă ai creat un agent pentru probleme matematice formulate în text, ai putea avea un [set de date de testare](https://huggingface.co/datasets/openai/gsm8k) cu 100 de probleme ale căror răspunsuri sunt cunoscute. Evaluarea offline se face adesea în timpul dezvoltării (și poate face parte din fluxurile CI/CD) pentru a verifica îmbunătățirile sau a preveni regresiile. Avantajul este că **poate fi repetată și oferă indicatori de acuratețe clari, deoarece ai valorile de referință corecte**. Ai putea, de asemenea, să simulezi interogări ale utilizatorilor și să compari răspunsurile agentului cu răspunsurile ideale sau să folosești indicatori automați, după cum s-a descris mai sus. 

Principala provocare a evaluării offline este să te asiguri că setul de date de testare este cuprinzător și rămâne relevant – agentul ar putea avea rezultate bune pe un set de testare fix, dar s-ar putea confrunta cu interogări foarte diferite în producție. Prin urmare, ar trebui să actualizezi seturile de testare cu noi cazuri-limită și exemple care reflectă situații din lumea reală​. Este util să combini un set mic de teste rapide („smoke test”) cu seturi de evaluare mai mari: seturile mici pentru verificări rapide, iar cele mai mari pentru indicatori de performanță mai cuprinzători​.

### Evaluare online 

![Prezentare generală a indicatorilor de observabilitate](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Aceasta se referă la evaluarea agentului într-un mediu activ, din lumea reală, adică în timpul utilizării efective în producție. Evaluarea online presupune monitorizarea continuă a performanței agentului în interacțiunile reale cu utilizatorii și analizarea rezultatelor. 

De exemplu, ai putea urmări ratele de succes, scorurile de satisfacție ale utilizatorilor sau alți indicatori privind traficul activ. Avantajul evaluării online este că **surprinde aspecte pe care s-ar putea să nu le anticipezi într-un mediu de laborator** – poți observa deriva modelului în timp (dacă eficiența agentului scade pe măsură ce tiparele de intrare se modifică) și poți detecta interogări sau situații neașteptate, care nu erau prezente în datele de testare​. Astfel, obții o imagine fidelă a comportamentului agentului în condiții reale. 

Evaluarea online presupune adesea colectarea feedbackului implicit și explicit al utilizatorilor, după cum s-a discutat, și, eventual, rularea unor teste în umbră sau a unor teste A/B (în care o versiune nouă a agentului rulează în paralel pentru a fi comparată cu cea veche). Provocarea este că poate fi dificil să obții etichete sau scoruri fiabile pentru interacțiunile reale – s-ar putea să te bazezi pe feedbackul utilizatorilor sau pe indicatori din etapele ulterioare (de exemplu, dacă utilizatorul a dat clic pe rezultat). 

### Combinarea celor două

Evaluările online și offline nu se exclud reciproc; dimpotrivă, se completează foarte bine. Informațiile obținute prin monitorizarea online (de exemplu, noi tipuri de interogări ale utilizatorilor la care agentul are rezultate slabe) pot fi folosite pentru a completa și îmbunătăți seturile de date de testare offline. În schimb, agenții care au rezultate bune la testele offline pot fi apoi implementați și monitorizați online cu mai multă încredere. 

De fapt, multe echipe adoptă un ciclu: 

_evaluează offline -> implementează -> monitorizează online -> colectează cazuri noi de eșec -> le adaugă la setul de date offline -> rafinează agentul -> repetă_.

## Probleme frecvente

Pe măsură ce implementezi agenți AI în producție, este posibil să întâmpini diverse provocări. Iată câteva probleme frecvente și posibilele lor soluții:

| **Problemă**    | **Soluție posibilă**   |
| ------------- | ------------------ |
| Agentul AI nu îndeplinește sarcinile în mod consecvent | - Rafinează promptul dat agentului AI; clarifică obiectivele.<br>- Identifică situațiile în care împărțirea sarcinilor în subt sarcini și gestionarea lor de către mai mulți agenți poate fi utilă. |
| Agentul AI intră în bucle continue  | - Asigură-te că ai condiții clare de încheiere, astfel încât agentul să știe când să oprească procesul.<br>- Pentru sarcini complexe care necesită raționament și planificare, folosește un model mai mare, specializat în sarcini de raționament. |
| Apelurile agentului AI către instrumente nu funcționează bine   | - Testează și validează rezultatul instrumentului în afara sistemului agentului.<br>- Rafinează parametrii definiți, prompturile și denumirile instrumentelor.  |
| Sistemul cu mai mulți agenți nu funcționează în mod consecvent | - Rafinează prompturile date fiecărui agent, pentru a te asigura că sunt specifice și diferite unele de altele.<br>- Construiește un sistem ierarhic folosind un agent de „rutare” sau de control pentru a determina care agent este potrivit. |

Multe dintre aceste probleme pot fi identificate mai eficient dacă ai implementat observabilitatea. Urmăririle și indicatorii despre care am discutat mai devreme ajută la identificarea exactă a locului în care apar problemele în fluxul de lucru al agentului, eficientizând considerabil depanarea și optimizarea.

## Gestionarea costurilor

Iată câteva strategii pentru gestionarea costurilor asociate implementării agenților AI în producție:

**Utilizarea modelelor mai mici:** Modelele lingvistice mici (SLM-uri) pot avea performanțe bune în anumite cazuri de utilizare agentică și vor reduce semnificativ costurile. După cum am menționat anterior, construirea unui sistem de evaluare pentru a determina și compara performanța cu cea a modelelor mai mari este cea mai bună modalitate de a înțelege cât de bine va funcționa un SLM pentru cazul tău de utilizare. Ia în considerare utilizarea SLM-urilor pentru sarcini mai simple, precum clasificarea intenției sau extragerea parametrilor, rezervând modelele mai mari pentru raționamente complexe.

**Utilizarea unui model router:** O strategie similară este să folosești o varietate de modele de diferite dimensiuni. Poți folosi un LLM/SLM sau o funcție fără server pentru a direcționa solicitările, în funcție de complexitate, către modelele cele mai potrivite. Acest lucru va contribui și la reducerea costurilor, asigurând totodată performanța potrivită pentru sarcinile respective. De exemplu, direcționează interogările simple către modele mai mici și mai rapide și folosește modelele mari și costisitoare doar pentru sarcini de raționament complex.

**Memorarea în cache a răspunsurilor:** Identificarea solicitărilor și sarcinilor frecvente și furnizarea răspunsurilor înainte ca acestea să treacă prin sistemul tău agentic este o modalitate bună de a reduce volumul solicitărilor similare. Poți chiar să implementezi un flux care să identifice cât de asemănătoare este o solicitare cu cele din cache, folosind modele AI mai simple. Această strategie poate reduce semnificativ costurile pentru întrebările frecvente sau fluxurile de lucru comune.

## Să vedem cum funcționează în practică

Pentru a rula [notebookul de evaluare Foundry](./code_samples/10-python-agent-framework.ipynb), finalizează [configurarea cursului](../00-course-setup/README.md#verify-your-setup). Evaluatorul său folosește aceeași implementare a modelului și nu necesită un serviciu extern de telemetrie.

În [notebookul cu exemple din această secțiune](./code_samples/10-expense_claim-demo.ipynb), vom vedea exemple despre cum putem folosi instrumente de observabilitate pentru a monitoriza și evalua agentul nostru.


### Mai ai întrebări despre agenții AI în producție?

Alătură-te [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările tale despre agenții AI.

## Lecția anterioară

[Modelul de proiectare al metacogniției](../09-metacognition/README.md)

## Lecția următoare

[Protocoale agentice](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->