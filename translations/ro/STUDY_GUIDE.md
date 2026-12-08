# Agenți AI pentru începători - Ghid de studiu

Folosește acest ghid ca însoțitor practic pe parcursul cursului. El
nu este menit să înlocuiască lecțiile. Te ajută să decizi de unde să începi, ce să
urmărești în fiecare lecție și cum să îmbini ideile într-o mică demonstrație
funcțională a unui agent.

Dacă ești aici pentru prima dată, începe simplu:

1. Citește [Configurarea cursului](./00-course-setup/README.md).
2. Parcurge lecțiile 01-06 în ordine.
3. Păstrează în minte o idee simplă de demonstrație în timp ce înveți.
4. După fiecare lecție, întreabă-te: „Ce poate face agentul meu acum, dar nu putea
   face înainte?”

## O demonstrație simplă de păstrat în minte

O modalitate bună de a învăța despre agenți este să urmărești o idee de demonstrație pe tot parcursul cursului.

Exemplu de demonstrație: **un agent asistent pentru curs**.

Utilizatorul întreabă:

> „Vreau să învăț cum folosesc agenții instrumentele. Găsește lecțiile potrivite, rezumă ce
> ar trebui să citesc mai întâi și dă-mi un scurt exercițiu practic.”

Un chatbot obișnuit poate răspunde pe baza a ceea ce știe deja. Un agent poate face mai mult:

1. **Să citească sau să caute în fișierele cursului** pentru a găsi lecțiile potrivite.
2. **Să folosească instrumente** pentru a obține linkuri către lecții, exemple sau materiale suplimentare.
3. **Să planifice** un scurt parcurs de învățare în loc să ofere un singur răspuns lung.
4. **Să folosească contextul** conversației curente pentru a rămâne concentrat asupra obiectivului
   cursantului.
5. **Să rețină preferințe utile** dacă aplicația acceptă memoria.
6. **Să afișeze urme de execuție, citări sau jurnale** pentru ca utilizatorul să poată înțelege ce s-a întâmplat.
7. **Să aplice măsuri de protecție** înainte de a întreprinde acțiuni riscante sau de a folosi date sensibile.

Pe măsură ce studiezi fiecare lecție, revino la această demonstrație și întreabă-te: ce capacitate nouă
ar adăuga această lecție?

## Ce vei putea construi

La finalul cursului, ar trebui să poți explica și construi sisteme de agenți
care combină aceste componente:

| Componentă | Semnificație pe înțelesul tuturor | În demonstrație |
|------|------------------------|-------------|
| Model | Motorul de raționament care interpretează cererea utilizatorului | Înțelege că persoana care învață dorește lecții despre utilizarea instrumentelor |
| Instrumente | Funcții, API-uri, fișiere, browsere sau servicii pe care agentul le poate folosi | Caută în repository sau obține conținutul lecțiilor |
| Cunoștințe | Documente sau date folosite pentru fundamentarea răspunsului | Fișierele README ale cursului și materialele lecțiilor |
| Context | Informații incluse în următorul apel al modelului | Obiectivul utilizatorului și rezultatele instrumentelor |
| Memorie | Informații salvate pentru utilizare ulterioară | Cursantul preferă exemple practice în Python |
| Planificare | Împărțirea unui obiectiv mai amplu în pași mai mici | Găsește lecții, le rezumă, sugerează exerciții |
| Orchestrare | Dirijarea activității între instrumente, pași sau agenți | Un planificator apelează un instrument de căutare, apoi unul de rezumare |
| Încredere | Siguranță, securitate, evaluare și observabilitate | Înregistrează apelurile instrumentelor și cere permisiunea înaintea acțiunilor cu impact major |

## Modele, furnizori și autentificare

Majoritatea exemplelor Python în cloud folosesc **Microsoft Agent Framework (MAF)** cu
`FoundryChatClient` și o implementare a unui model într-un proiect **Microsoft Foundry** .
Codul agentului și instrumentele rulează în aplicația ta sau în nucleul notebookului; apelarea
`as_agent()` nu creează un agent Foundry salvat. Câteva lecții apelează Azure
OpenAI direct prin Responses API, în timp ce lecția 17 rulează local cu
Foundry Local. Urmează cerințele preliminare ale fiecărei lecții și consultă [Configurarea cursului](./00-course-setup/README.md).

Pentru Foundry, autentifică-te cu `az login` în același mediu ca nucleul
Jupyter. Este acceptat un cont Microsoft personal cu un abonament Azure;
nu ai nevoie de un cont de serviciu sau de școală ori de un tenant nou. Proiectul Foundry
trebuie să se afle în tenantul și abonamentul selectate, iar utilizatorul autentificat are nevoie
de rolul **Foundry User** în proiect (anterior **Azure AI User**) sau de permisiuni echivalente
pentru planul de date. Configurarea cursului explică selectarea tenantului, opțiunea
`AZURE_TENANT_ID`, atribuirea rolurilor și verificarea configurării.

Cursul fixează versiunile dependențelor SDK principale în [`requirements.txt`](../../requirements.txt).
Unele lecții au cerințe preliminare separate. De exemplu, fluxul de lucru din lecția 11
demonstrează colaborarea în același proces și nu necesită A2A SDK; instalează
dependențele fixate separat din [cerințele opționale A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
numai când te conectezi la un agent A2A la distanță.

Alege un furnizor în funcție de lecție și de mediul tău:

- **Microsoft Foundry** — opțiunea principală în cloud pentru notebookurile agent-framework.
- **Azure OpenAI** — folosit direct de anumite exemple; setările sale pentru endpoint și implementare
  sunt separate de setările proiectului Foundry.
- **Foundry Local** — rulează modele pe dispozitiv printr-un API compatibil cu OpenAI,
  fără un proiect în cloud. Consultă [Configurarea cursului](./00-course-setup/README.md).
- **MiniMax** — un furnizor opțional compatibil cu OpenAI pentru anumite exemple.

Exemplele cursului nu mai folosesc GitHub Models, care a fost retras în iulie 2026 și
nu acceptă Responses API. Notele istorice de lansare pot menționa în continuare
migrarea.

Pentru a compara **agenții Foundry bazați pe prompturi**, **agenții găzduiți**, și mediul de execuție opțional
**Microsoft Copilot harness** , începe cu [prezentarea tipurilor de agenți
din lecția 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness este o opțiune de execuție pentru un agent bazat pe prompturi, nu un tip separat de agent;
rămâne în versiune preliminară și nu este recomandat pentru sarcini de producție.

## Alege-ți parcursul de învățare

Poți parcurge întregul curs în ordine sau poți alege un traseu în funcție de ceea ce vrei
să construiești.

| Dacă obiectivul tău este să... | Începe cu | Apoi studiază |
|-----------------------|------------|------------|
| Înțelegi ce sunt agenții | 01, 02, 03 | 04, 05, 06 |
| Construiești un agent care folosește instrumente | 04 | 05, 07, 14 |
| Construiești un agent bazat pe RAG | 05 | 04, 06, 12 |
| Proiectezi fluxuri de lucru cu mai mulți pași | 07 | 08, 09, 14 |
| Înțelegi sistemele multiagent | 08 | 07, 09, 11 |
| Pregătești agenți pentru producție | 06, 10 | 12, 13, 16, 18 |
| Implementezi și scalezi agenți pe Foundry | 10, 16 | 06, 13, 18 |
| Construiești agenți locali / concepuți în primul rând pentru utilizare offline | 17 | 04, 05, 11 |
| Explorezi protocoale și automatizarea browserului | 11, 15 | 10, 18 |

Sfat: dacă ești la început în domeniul agenților, nu sări peste lecțiile 01-06. Ele îți oferă
vocabularul de care vei avea nevoie pentru restul cursului.

## Ghidul lecțiilor

| Lecție | Ce înveți | Încearcă după lecție |
|--------|----------------|---------------------------|
| [01 - Introducere în agenții AI](./01-intro-to-ai-agents/README.md) | Ce diferențiază un agent de un chatbot de bază. | Explică ideea demonstrației tale ca agent, nu doar ca aplicație de chat. |
| [02 - Frameworkuri agentice](./02-explore-agentic-frameworks/README.md) | Cum ajută frameworkurile la gestionarea modelelor, instrumentelor, stării și fluxurilor de lucru și care sunt diferențele dintre tipurile de agenți Microsoft. | Alege dacă demonstrația ta are nevoie de un agent în același proces, de un agent bazat pe prompturi salvat, de mediul de execuție harness în versiune preliminară sau de un agent găzduit. |
| [03 - Tipare de proiectare agentice](./03-agentic-design-patterns/README.md) | Tipare uzuale pentru proiectarea comportamentului agenților. | Schițează parcursul utilizatorului înainte de a scrie cod. |
| [04 - Utilizarea instrumentelor](./04-tool-use/README.md) | Cum apelează agenții instrumente pentru a obține date sau a întreprinde acțiuni. | Definește un instrument de care agentul demonstrației tale ar avea nevoie. |
| [05 - RAG agentic](./05-agentic-rag/README.md) | Cum fundamentează recuperarea informațiilor răspunsurile agenților pe documente sau date. | Decide ce sursă de cunoștințe ar trebui să caute demonstrația ta. |
| [06 - Agenți de încredere](./06-building-trustworthy-agents/README.md) | Cum adaugi măsuri de protecție, supraveghere și un comportament mai sigur. | Adaugă o regulă pentru situațiile în care agentul ar trebui să întrebe mai întâi utilizatorul. |
| [07 - Proiectarea planificării](./07-planning-design/README.md) | Cum împart agenții obiectivele mai ample în pași mai mici. | Scrie un plan în trei pași pentru cererea din demonstrația ta. |
| [08 - Proiectare multiagent](./08-multi-agent/README.md) | Cum coordonează agenții specializați dependențele secvențiale și fluxurile de lucru concurente de tip fan-out/fan-in. | Decide dacă agenții pot lucra independent sau dacă unul trebuie să primească rezultatul altuia. |
| [09 - Metacogniție](./09-metacognition/README.md) | Cum își pot verifica și îmbunătăți agenții propriile rezultate. | Adaugă o verificare finală proprie înainte ca agentul să răspundă. |
| [10 - Agenți AI în producție](./10-ai-agents-production/README.md) | Ce se schimbă când un agent trece de la demonstrație la producție. | Enumeră ce ai monitoriza: calitate, costuri, latență, eșecuri. |
| [11 - Protocoale agentice](./11-agentic-protocols/README.md) | Cum conectează MCP, A2A și NLWeb agenții la instrumente, date și alți agenți. Exemplele MCP folosesc Python SDK actual din seria 2.x; fluxul de lucru al notebookului rulează în același proces, iar dependențele pentru A2A la distanță sunt opționale. | Identifică unde ar putea simplifica integrarea un protocol standard și distinge colaborarea locală de comunicarea A2A la distanță. |
| [12 - Ingineria contextului](./12-context-engineering/README.md) | Cum selectezi, reduci, izolezi și gestionezi contextul. | Decide ce aparține promptului și ce ar trebui lăsat în afara lui. |
| [13 - Memoria agenților](./13-agent-memory/README.md) | Cum pot salva agenții informații utile între interacțiuni. | Alege o preferință care poate fi stocată în siguranță și pe care demonstrația ta ar putea-o reține. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componente specifice frameworkului pentru agenți și fluxuri de lucru, precum și găzduirea agenților LangChain/LangGraph pe Microsoft Foundry. | Asociază pașii demonstrației tale cu conceptele frameworkului. |
| [15 - Agenți pentru utilizarea computerului](./15-browser-use/README.md) | Cum pot interacționa agenții cu browsere sau interfețe de utilizator, inclusiv exemple reale precum Microsoft Project Opal. | Alege o sarcină în browser care ar trebui să necesite în continuare confirmarea utilizatorului. |
| [16 - Implementarea agenților scalabili](./16-deploying-scalable-agents/README.md) | Cum treci cu un agent de la prototip la o implementare de producție scalabilă și observabilă pe Microsoft Foundry (agenți găzduiți, rutarea modelelor, stocare în cache, verificări de evaluare, teste de verificare rapidă). | Enumeră aspectele de producție de care mai are nevoie demonstrația ta: găzduire, rutare, costuri, evaluare. |
| [17 - Crearea agenților AI locali](./17-creating-local-ai-agents/README.md) | Cum construiești agenți concepuți pentru rulare locală, care funcționează integral pe calculatorul tău cu Foundry Local și Qwen (instrumente locale, RAG local, MCP local). | Decide ce părți ale demonstrației tale ar trebui să rămână private și să ruleze local. |
| [18 - Securizarea agenților AI](./18-securing-ai-agents/README.md) | Cum faci acțiunile agenților mai ușor de auditat și modificările neautorizate mai ușor de detectat. | Decide ce acțiuni din demonstrația ta ar trebui înregistrate în jurnal sau însoțite de dovezi. |

## Validarea agenților implementați prin teste de verificare rapidă

Când implementezi un agent (lecția 16), un **test de verificare rapidă** este cea mai puțin costisitoare verificare inițială
a faptului că implementarea răspunde efectiv. Acest repository include cataloage gata de rulare
în [tests/](./tests/README.md) pentru agenții implementabili din lecțiile
01, 04, 05 și 16, conectate la acțiunea GitHub
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) .
Rulează-le din fila **Actions** după implementarea agentului lecției.
Testele de verificare rapidă sunt un prim filtru — evaluările offline și online (lecțiile 10 și 16)
îți arată cât de *bun* este agentul.

## Idei-cheie explicate pentru începători

### Instrumente

Un instrument este ceva ce agentul poate apela pentru a lucra în afara modelului. Un instrument bun
are un nume clar, o sarcină bine delimitată, intrări cu tipuri definite, un rezultat previzibil și o modalitate sigură
de a trata eșecurile.

Pentru demonstrația cu agentul asistent pentru curs, un instrument ar putea fi:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG și cunoștințe

RAG ajută agentul să răspundă pe baza materialelor sursă în loc să ghicească. În acest
curs, materialele sursă pot fi fișierele README ale lecțiilor, exemplele de cod sau resursele externe
la care trimit lecțiile.

Folosește RAG atunci când răspunsul trebuie să fie fundamentat pe documente, date sau fișierele actuale
ale proiectului.

### Planificare

Planificarea este utilă când cererea are mai mulți pași. Păstrează planurile scurte și
suficient de vizibile pentru a putea fi verificate de un dezvoltator sau de un utilizator.

Pentru demonstrație, un plan ar putea fi:

1. Găsește lecții legate de utilizarea instrumentelor.
2. Rezumă cele mai relevante lecții.
3. Recomandă un exercițiu practic.

### Context

Contextul reprezintă ceea ce vede modelul în acest moment. Prea puțin context poate face agentul
să rateze detalii importante. Prea mult context poate face agentul mai lent, mai costisitor
sau mai ușor de derutat.

O bună inginerie a contextului înseamnă alegerea informațiilor potrivite pentru următorul apel
al modelului.

### Memorie

Memoria reprezintă informații salvate pentru mai târziu. Nu salva totul. Salvează informații
doar când sunt utile, sigure și ușor de actualizat sau șters.

De exemplu, poate fi util să reții că „persoana care învață preferă exemplele în Python”.
În general, nu este recomandat să reții date personale sensibile.

### Evaluare și observabilitate

Evaluarea întreabă: a făcut agentul ceea ce trebuia?

Observabilitatea întreabă: putem vedea cum s-a întâmplat?

Pentru agenții de producție, ține evidența apelurilor către model, a apelurilor către instrumente, a contextului recuperat,
a latenței, a costurilor, a erorilor și a feedbackului utilizatorilor.

### Încredere și securitate

Agenții demni de încredere au nevoie de mai mult decât un prompt util. Folosește instrumente cu privilegii minime,
aprobarea unei persoane pentru acțiuni cu impact major, redactarea datelor atunci când este necesar și jurnale sau
chitanțe pentru acțiunile care trebuie auditate.

## O rutină de recapitulare de 15 minute

Folosește această rutină după fiecare lecție:

1. **Rezumă lecția într-o singură propoziție.**
2. **Numește noua capacitate a agentului.** De exemplu: utilizarea instrumentelor, regăsirea,
   planificarea, memoria, observabilitatea sau securitatea.
3. **Adaug-o la demonstrația asistentului de curs.** Ce se schimbă acum în demonstrație?
4. **Identifică riscul.** Ce ar putea merge prost dacă această capacitate este folosită greșit?
5. **Scrie o întrebare de testare.** Cum ai verifica dacă agentul se comportă bine?

## Autoevaluare rapidă

Înainte de a continua, încearcă să răspunzi la aceste întrebări:

1. Ce poate face un agent, dar un chatbot obișnuit nu poate face singur?
2. De ce instrument ar avea nevoie mai întâi agentul tău și de ce?
3. Ce sursă de cunoștințe ar trebui să fundamenteze răspunsul agentului?
4. Ce context ar trebui inclus în următorul apel către model?
5. Ce ar trebui să-și amintească agentul și ce ar trebui să evite să stocheze?
6. Când ar trebui agentul să ceară aprobarea unei persoane?
7. Ce jurnale, trase sau chitanțe te-ar ajuta să depanezi sau să auditezi agentul ulterior?

## Exercițiu final sugerat

La sfârșitul cursului, construiește un agent simplu care să ajute un cursant să navigheze prin acest
depozit.

Versiunea minimă:

- Acceptă un subiect de la utilizator.
- Găsește cele mai relevante lecții.
- Rezumă ce ar trebui citit mai întâi.
- Sugerează o sarcină practică.
- Arată ce fișiere de lecție sau linkuri au fost folosite.

Versiunea extinsă:

- Reține limbajul de programare preferat de cursant.
- Folosește un plan simplu înainte de a răspunde.
- Adaugă un pas de autoevaluare înainte de răspunsul final.
- Înregistrează apelurile către instrumente și sursele recuperate.
- Cere confirmarea înainte de a deschide browserul sau de a începe sarcini de automatizare a interfeței.

Astfel, ai o modalitate simplă, dar realistă, de a exersa utilizarea instrumentelor, RAG, planificarea,
contextul, memoria, observabilitatea și încrederea într-un singur proiect.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->