# IA pentru începători - Ghid de studiu

Folosiți acest ghid ca însoțitor practic pe parcursul cursului. Nu este
menit să înlocuiască lecțiile. Vă ajută să decideți de unde să începeți, ce să
urmăriți în fiecare lecție și cum să conectați ideile într-o mică demonstrație funcțională de agent
.

Dacă sunteți aici pentru prima dată, începeți simplu:

1. Citiți [Configurarea cursului](./00-course-setup/README.md).
2. Parcurgeți lecțiile 01-06 în ordine.
3. Pe măsură ce învățați, păstrați în minte o idee simplă pentru demonstrație.
4. După fiecare lecție, întrebați-vă: „Ce poate face acum agentul meu, ce nu putea face
   înainte?”

## O demonstrație simplă pe care să o aveți în minte

O modalitate bună de a învăța despre agenți este să urmăriți o singură idee de demonstrație pe parcursul cursului.

Exemplu de demonstrație: **un agent asistent pentru curs**.

Utilizatorul întreabă:

> „Vreau să aflu cum folosesc agenții instrumentele. Găsește lecțiile potrivite, rezumă ce
> ar trebui să citesc mai întâi și oferă-mi o scurtă sarcină de exersare.”

Un chatbot obișnuit poate răspunde pe baza a ceea ce știe deja. Un agent poate face mai mult:

1. **Să citească sau să caute în fișierele cursului** pentru a găsi lecțiile potrivite.
2. **Să folosească instrumente** pentru a prelua linkuri către lecții, exemple sau materiale ajutătoare.
3. **Să planifice** un parcurs scurt de învățare, în loc să ofere un singur răspuns lung.
4. **Să folosească contextul** din conversația curentă pentru a rămâne concentrat asupra
   obiectivului cursantului.
5. **Să rețină preferințe utile** dacă aplicația acceptă memoria.
6. **Să afișeze urme de execuție, citări sau jurnale** astfel încât utilizatorul să poată înțelege ce s-a întâmplat.
7. **Să aplice măsuri de protecție** înainte de a întreprinde acțiuni riscante sau de a folosi date sensibile.

Pe măsură ce studiați fiecare lecție, reveniți la această demonstrație și întrebați-vă: ce capacitate nouă
ar adăuga această lecție?

## Ce veți construi

La finalul cursului, ar trebui să puteți explica și construi sisteme de agenți
care combină aceste componente:

| Componentă | Semnificație în limbaj obișnuit | În demonstrație |
|------|------------------------|-------------|
| Model | Motorul de raționament care interpretează solicitarea utilizatorului | Înțelege că cursantul dorește lecții despre folosirea instrumentelor |
| Instrumente | Funcții, API-uri, fișiere, browsere sau servicii pe care le poate folosi agentul | Caută în depozit sau preia conținutul lecțiilor |
| Cunoștințe | Documente sau date folosite pentru a fundamenta răspunsul | Fișierele README ale cursului și materialele lecțiilor |
| Context | Informații incluse în următorul apel al modelului | Obiectivul utilizatorului și rezultatele instrumentelor |
| Memorie | Informații salvate pentru utilizare ulterioară | Cursantul preferă exemple practice în Python |
| Planificare | Descompunerea unui obiectiv mai amplu în pași mai mici | Găsește lecții, rezumă-le, sugerează exerciții |
| Orchestrare | Direcționarea activităților între instrumente, pași sau agenți | Un planificator apelează un instrument de căutare, apoi un rezumător |
| Încredere | Siguranță, securitate, evaluare și observabilitate | Înregistrează apelurile instrumentelor și cere confirmarea înaintea acțiunilor cu impact major |

## Modele, furnizori și autentificare

Majoritatea exemplelor Python în cloud folosesc **Microsoft Agent Framework (MAF)** împreună cu
`FoundryChatClient` și o implementare a modelului într-un proiect **Microsoft Foundry** .
Codul agentului și instrumentele rulează în aplicația dvs. sau în nucleul notebookului; apelarea
`as_agent()` nu creează un agent Foundry salvat. Câteva lecții apelează direct Azure
OpenAI prin Responses API, în timp ce Lecția 17 rulează local cu
Foundry Local. Urmați cerințele preliminare ale fiecărei lecții și [Configurarea cursului](./00-course-setup/README.md).

Pentru Foundry, autentificați-vă cu `az login` în același mediu ca nucleul
Jupyter. Este acceptat un cont Microsoft personal cu un abonament Azure;
nu aveți nevoie de un cont de serviciu sau de școală și nici de un locatar nou. Proiectul Foundry
trebuie să fie în locatarul și abonamentul selectate, iar utilizatorul autentificat trebuie să aibă rolul
de **utilizator Foundry** rol (denumit anterior **Azure AI User**) sau permisiuni echivalente pentru planul de date
asupra proiectului. Configurarea cursului explică selectarea locatarului, atribuirea opțională a rolului
`AZURE_TENANT_ID`, precum și verificarea configurării.

Cursul fixează dependențele SDK de bază în [`requirements.txt`](../../requirements.txt).
Unele lecții au cerințe preliminare separate. De exemplu, fluxul de lucru din Lecția 11
demonstrează colaborarea în același proces și nu necesită SDK-ul A2A; instalați
cerințele opționale A2A, fixate separat, [cerințele opționale pentru A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
numai când vă conectați la un agent A2A la distanță.

Alegeți un furnizor în funcție de lecție și de mediul dvs.:

- **Microsoft Foundry** — calea principală în cloud pentru notebookurile agent-framework.
- **Azure OpenAI** — folosit direct de anumite exemple; setările pentru endpoint și implementare
  sunt separate de setările proiectului Foundry.
- **Foundry Local** — rulează modele pe dispozitiv printr-un API compatibil cu OpenAI,
  fără un proiect cloud. Consultați [Configurarea cursului](./00-course-setup/README.md).
- **MiniMax** — un furnizor opțional compatibil cu OpenAI pentru anumite exemple.

Exemplele cursului nu mai folosesc GitHub Models, care a fost retras în iulie 2026 și
nu acceptă Responses API. Notele istorice despre versiuni pot menționa în continuare
migrarea.

Pentru a compara **agenții prompt din Foundry**, **agenții găzduiți**, și mediul opțional de execuție
**Microsoft Copilot harness** , începeți cu [prezentarea tipurilor de agenți din Lecția 02
prezentare generală](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness-ul este o opțiune de mediu de execuție pentru un agent prompt, nu un tip de agent separat;
este încă în previzualizare și nu este recomandat pentru sarcini de producție.

## Alegeți-vă parcursul de învățare

Puteți urma întregul curs în ordine sau puteți trece la un parcurs în funcție de ceea ce doriți
să construiți.

| Dacă obiectivul dvs. este să... | Începeți cu | Apoi studiați |
|-----------------------|------------|------------|
| Înțelegeți ce sunt agenții | 01, 02, 03 | 04, 05, 06 |
| Construiți un agent care folosește instrumente | 04 | 05, 07, 14 |
| Construiți un agent bazat pe RAG | 05 | 04, 06, 12 |
| Proiectați fluxuri de lucru în mai mulți pași | 07 | 08, 09, 14 |
| Înțelegeți sistemele cu mai mulți agenți | 08 | 07, 09, 11 |
| Pregătiți agenții pentru producție | 06, 10 | 12, 13, 16, 18 |
| Implementați și scalați agenți în Foundry | 10, 16 | 06, 13, 18 |
| Construiți agenți locali / care funcționează offline cu prioritate | 17 | 04, 05, 11 |
| Explorați protocoalele și automatizarea browserului | 11, 15 | 10, 18 |

Sfat: dacă sunteți la început cu agenții, nu săriți peste lecțiile 01-06. Ele vă oferă
vocabularul de care veți avea nevoie în restul cursului.

## Ghid lecție cu lecție

| Lecție | Ce veți învăța | Încercați acest lucru după lecție |
|--------|----------------|---------------------------|
| [01 - Introducere în agenții IA](./01-intro-to-ai-agents/README.md) | Ce diferențiază un agent de un chatbot de bază. | Descrieți ideea demonstrației dvs. ca agent, nu doar ca aplicație de chat. |
| [02 - Cadre agentice](./02-explore-agentic-frameworks/README.md) | Cum ajută cadrele de lucru cu modelele, instrumentele, starea și fluxurile de lucru, precum și diferențele dintre tipurile de agenți Microsoft. | Alegeți dacă demonstrația dvs. are nevoie de un agent în același proces, de un agent prompt salvat, de mediul de execuție harness în previzualizare sau de un agent găzduit. |
| [03 - Modele de proiectare agentică](./03-agentic-design-patterns/README.md) | Modele uzuale pentru proiectarea comportamentului agenților. | Schițați parcursul utilizatorului înainte de a scrie cod. |
| [04 - Utilizarea instrumentelor](./04-tool-use/README.md) | Cum apelează agenții instrumente pentru a obține date sau a întreprinde acțiuni. | Definiți un instrument de care ar avea nevoie agentul din demonstrația dvs. |
| [05 - RAG agentic](./05-agentic-rag/README.md) | Cum fundamentează regăsirea răspunsurile agenților în documente sau date. | Decideți ce sursă de cunoștințe ar trebui să caute demonstrația dvs. |
| [06 - Agenți de încredere](./06-building-trustworthy-agents/README.md) | Cum să adăugați măsuri de protecție, supraveghere și comportamente mai sigure. | Adăugați o regulă care stabilește când agentul ar trebui să întrebe mai întâi utilizatorul. |
| [07 - Proiectarea planificării](./07-planning-design/README.md) | Cum descompun agenții obiectivele mai ample în pași mai mici. | Scrieți un plan în trei pași pentru solicitarea din demonstrația dvs. |
| [08 - Proiectarea sistemelor cu mai mulți agenți](./08-multi-agent/README.md) | Cum coordonează dependențele secvențiale și fluxurile de ramificare simultană/și reunire agenții specializați. | Decideți dacă agenții pot lucra independent sau dacă unul trebuie să primească rezultatul altuia. |
| [09 - Metacogniție](./09-metacognition/README.md) | Cum își pot revizui și îmbunătăți agenții propriile rezultate. | Adăugați o verificare finală înainte ca agentul să răspundă. |
| [10 - Agenți IA în producție](./10-ai-agents-production/README.md) | Ce se schimbă când un agent trece de la demonstrație la producție. | Enumerați ce ați monitoriza: calitate, cost, latență, erori. |
| [11 - Protocoale agentice](./11-agentic-protocols/README.md) | Cum conectează MCP, A2A și NLWeb agenții la instrumente, date și alți agenți. Exemplele MCP folosesc SDK-ul Python 2.x actual; fluxul de lucru din notebook este în același proces, iar dependențele A2A la distanță sunt opționale. | Identificați unde ar putea un protocol standard să simplifice integrarea și deosebiți colaborarea locală de comunicarea A2A la distanță. |
| [12 - Ingineria contextului](./12-context-engineering/README.md) | Cum să selectați, să scurtați, să izolați și să gestionați contextul. | Decideți ce aparține promptului și ce ar trebui lăsat în afara lui. |
| [13 - Memoria agenților](./13-agent-memory/README.md) | Cum pot agenții să salveze informații utile între interacțiuni. | Alegeți o preferință sigură pe care demonstrația dvs. ar putea să o rețină. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Componente specifice cadrului de lucru pentru agenți și fluxuri de lucru, plus găzduirea agenților LangChain/și LangGraph în Microsoft Foundry. | Asociați pașii demonstrației dvs. cu conceptele cadrului de lucru. |
| [15 - Agenți care folosesc computerul](./15-browser-use/README.md) | Cum pot agenții să interacționeze cu interfețe de browser sau UI, inclusiv cu exemple din lumea reală precum Microsoft Project Opal. | Alegeți o sarcină în browser pentru care ar trebui să fie necesară în continuare confirmarea utilizatorului. |
| [16 - Implementarea agenților scalabili](./16-deploying-scalable-agents/README.md) | Cum să duceți un agent de la prototip la o implementare scalabilă și observabilă în producție pe Microsoft Foundry (agenți găzduiți, rutarea modelelor, stocarea în cache, etape de evaluare, teste smoke). | Enumerați aspectele de producție de care demonstrația dvs. încă are nevoie: găzduire, rutare, costuri, evaluare. |
| [17 - Crearea agenților IA locali](./17-creating-local-ai-agents/README.md) | Cum să construiți agenți cu prioritate locală care rulează în întregime pe computerul dvs. folosind Foundry Local și Qwen (instrumente locale, RAG local, MCP local). | Decideți ce părți ale demonstrației dvs. ar trebui să rămână private și să ruleze local. |
| [18 - Securizarea agenților IA](./18-securing-ai-agents/README.md) | Cum să faceți acțiunile agenților mai ușor de auditat și mai rezistente la manipulare. | Decideți ce acțiuni din demonstrația dvs. ar trebui înregistrate sau confirmate prin chitanțe. |

## Validarea agenților implementați cu teste smoke

Când implementați un agent (Lecția 16), un **test smoke** este cea mai ieftină verificare inițială
pentru a vă asigura că implementarea răspunde efectiv. Acest depozit include cataloage gata de rulat
în [teste/](./tests/README.md) pentru agenții implementabili din lecțiile
01, 04, 05 și 16, conectate la
[acțiunea GitHub](https://github.com/marketplace/actions/ai-smoke-test) AI Smoke Test
. Rulați-le din fila **Acțiuni** după ce implementați agentul lecției.
Testele smoke sunt un prim prag — evaluarea offline și online din (Lecțiile 10 și 16)
vă arată cât de *bun* este agentul.

## Idei-cheie explicate pe înțelesul începătorilor

### Instrumente

Un instrument este ceva ce agentul poate apela pentru a face o muncă în afara modelului. Un instrument bun
are un nume clar, o funcție restrânsă, intrări tipizate, rezultate previzibile și o modalitate sigură
de a gestiona erorile.

Pentru demonstrația cu asistentul de curs, un instrument ar putea fi:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG și cunoștințe

RAG îl ajută pe agent să răspundă pe baza materialelor-sursă, în loc să ghicească. În acest
curs, materialele-sursă ar putea fi fișierele README ale lecțiilor, exemple de cod sau resurse externe
indicate în lecții.

Folosiți RAG când răspunsul trebuie fundamentat în documente, date sau fișierele
actuale ale proiectului.

### Planificare

Planificarea este utilă când solicitarea are mai mult de un pas. Păstrați planurile scurte și
suficient de clare pentru a putea fi inspectate de un dezvoltator sau de un utilizator.

Pentru demonstrație, un plan ar putea fi:

1. Găsiți lecții despre utilizarea instrumentelor.
2. Rezumați cele mai relevante lecții.
3. Recomandați o sarcină de exersare.

### Context

Contextul este ceea ce vede modelul în acel moment. Un context prea restrâns poate face agentul să
rateze detalii importante. Un context prea amplu poate face agentul mai lent, mai costisitor
sau mai ușor de derutat.

O bună inginerie a contextului înseamnă să alegeți informațiile potrivite pentru următorul apel
al modelului.

### Memorie

Memoria reprezintă informații salvate pentru mai târziu. Nu salvați totul. Salvați informații
numai dacă sunt utile, sigure și ușor de actualizat sau șters.

De exemplu, poate fi util să rețineți „cursantul preferă exemple în Python”.
De obicei, nu este cazul să reții date personale sensibile.

### Evaluare și observabilitate

Evaluarea întreabă: a făcut agentul ceea ce trebuia?

Observabilitatea întreabă: putem vedea cum s-a întâmplat?

Pentru agenții aflați în producție, ține evidența apelurilor către model, a apelurilor către instrumente, a contextului recuperat,
a latenței, a costurilor, a erorilor și a feedbackului utilizatorilor.

### Încredere și securitate

Agenții de încredere au nevoie de mai mult decât un prompt util. Folosește instrumente cu privilegii minime,
aprobarea unei persoane pentru acțiunile cu impact ridicat, redactarea datelor acolo unde este necesar și jurnale sau
dovezi ale acțiunilor care trebuie auditate.

## O rutină de evaluare de 15 minute

Folosește această rutină după fiecare lecție:

1. **Rezumă lecția într-o singură propoziție.**
2. **Numește noua capacitate a agentului.** De exemplu: utilizarea instrumentelor, recuperarea informațiilor,
   planificarea, memoria, observabilitatea sau securitatea.
3. **Adaug-o la demonstrația asistentului de curs.** Ce se schimbă acum în demonstrație?
4. **Identifică riscul.** Ce ar putea merge prost dacă această capacitate este folosită în mod abuziv?
5. **Scrie o întrebare de test.** Cum ai verifica dacă agentul se comportă bine?

## Autoevaluare rapidă

Înainte de a continua, încearcă să răspunzi la aceste întrebări:

1. Ce poate face un agent pe cont propriu, dar un chatbot obișnuit nu poate?
2. De ce instrument ar avea nevoie agentul tău mai întâi și de ce?
3. Ce sursă de cunoștințe ar trebui să fundamenteze răspunsul agentului?
4. Ce context ar trebui inclus în următorul apel către model?
5. Ce ar trebui să rețină agentul și ce ar trebui să evite să stocheze?
6. Când ar trebui agentul să ceară aprobarea unei persoane?
7. Ce jurnale, urme sau dovezi te-ar ajuta să depanezi sau să auditezi agentul mai târziu?

## Exercițiu final sugerat

La sfârșitul cursului, construiește un agent simplu care să ajute un cursant să navigheze prin acest
depozit.

Versiunea minimă:

- Primește o temă de la utilizator.
- Găsește cele mai relevante lecții.
- Rezumă ce ar trebui citit mai întâi.
- Sugerează o sarcină practică.
- Arată ce fișiere de lecție sau linkuri au fost folosite.

Versiunea extinsă:

- Reține limbajul de programare preferat al cursantului.
- Folosește un plan simplu înainte de a răspunde.
- Adaugă o etapă de autoevaluare înainte de răspunsul final.
- Înregistrează apelurile către instrumente și sursele recuperate.
- Cere confirmarea înainte de a deschide sarcini de automatizare a browserului sau a interfeței utilizator.

Astfel, ai o modalitate simplă, dar realistă, de a exersa utilizarea instrumentelor, RAG, planificarea,
contextul, memoria, observabilitatea și încrederea într-un singur proiect.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->