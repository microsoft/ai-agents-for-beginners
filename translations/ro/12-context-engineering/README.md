# Ingineria contextului pentru agenții IA

[![Ingineria contextului](../../../translated_images/ro/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

Înțelegerea complexității aplicației pentru care construiți un agent IA este importantă pentru a crea unul fiabil. Trebuie să construim agenți IA care gestionează eficient informațiile pentru a răspunde unor nevoi complexe, dincolo de ingineria prompturilor.

În această lecție, vom vedea ce este ingineria contextului și ce rol are în construirea agenților IA.

## Introducere

În această lecție vom aborda:

• **Ce este ingineria contextului** și de ce diferă de ingineria prompturilor.

• **Strategii pentru o inginerie eficientă a contextului**, inclusiv cum să scriem, să selectăm, să comprimăm și să izolăm informațiile.

• **Erori frecvente de context** care pot compromite agentul IA și cum pot fi remediate.

## Obiective de învățare

După finalizarea acestei lecții, veți înțelege cum să:

• **Definiți ingineria contextului** și să o diferențiați de ingineria prompturilor.

• **Identificați componentele-cheie ale contextului** în aplicațiile cu modele lingvistice mari (LLM) .

• **Aplicați strategii de redactare, selectare, comprimare și izolare a contextului** pentru a îmbunătăți performanța agentului.

• **Recunoașteți erorile frecvente de context** precum otrăvirea, distragerea atenției, confuzia și conflictul și să implementați tehnici de atenuare.

## Ce este ingineria contextului?

În cazul agenților IA, contextul este cel care ghidează planificarea acțiunilor unui agent IA. Ingineria contextului este practica de a ne asigura că agentul IA dispune de informațiile potrivite pentru a finaliza următorul pas al sarcinii. Fereastra de context are o dimensiune limitată, așa că, în calitate de dezvoltatori de agenți, trebuie să construim sisteme și procese pentru a gestiona adăugarea, eliminarea și condensarea informațiilor din fereastra de context.

### Ingineria prompturilor versus ingineria contextului

Ingineria prompturilor se concentrează pe un singur set de instrucțiuni statice pentru a ghida eficient agenții IA printr-un set de reguli. Ingineria contextului presupune gestionarea unui set dinamic de informații, inclusiv a promptului inițial, pentru a ne asigura că agentul IA are tot ce îi trebuie în timp. Ideea principală a ingineriei contextului este să facă acest proces repetabil și fiabil.

### Tipuri de context

[![Tipuri de context](../../../translated_images/ro/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Este important să ne amintim că contextul nu este un singur lucru. Informațiile de care are nevoie agentul IA pot proveni dintr-o varietate de surse, iar noi trebuie să ne asigurăm că agentul are acces la acestea:

Tipurile de context pe care un agent IA ar putea trebui să le gestioneze includ:

• **Instrucțiuni:** Acestea sunt precum „regulile” agentului – prompturi, mesaje de sistem, exemple few-shot (care îi arată IA-ului cum să facă ceva)și descrieri ale instrumentelor pe care le poate utiliza. Aici se îmbină accentul pus de ingineria prompturilor cu cel al ingineriei contextului.

• **Cunoștințe:** Acestea includ fapte, informații preluate din baze de date sau amintiri pe termen lung acumulate de agent. Aici este inclusă integrarea unui sistem de generare augmentată prin recuperare (RAG) dacă agentul are nevoie de acces la diferite depozite de cunoștințe și baze de date.

• **Instrumente:** Acestea sunt definițiile funcțiilor externe, ale API-urilor și ale serverelor MCP pe care agentul le poate apela, împreună cu feedbackul (rezultatelor) obținute prin utilizarea lor.

• **Istoricul conversației:** Dialogul continuu cu un utilizator. Pe măsură ce trece timpul, aceste conversații devin mai lungi și mai complexe, ceea ce înseamnă că ocupă spațiu în fereastra de context.

• **Preferințele utilizatorului:** Informații aflate în timp despre preferințele sau antipatiile utilizatorului. Acestea pot fi stocate și consultate pentru a ajuta utilizatorul la luarea unor decizii importante.

## Strategii pentru o inginerie eficientă a contextului

### Strategii de planificare

[![Bune practici pentru ingineria contextului](../../../translated_images/ro/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

O bună inginerie a contextului începe cu o planificare bună. Iată o abordare care vă va ajuta să începeți să vă gândiți cum să aplicați conceptul de inginerie a contextului:

1. **Definiți rezultate clare** - Rezultatele sarcinilor atribuite agenților IA ar trebui să fie definite clar. Răspundeți la întrebarea: „Cum va arăta lumea după ce agentul IA își va încheia sarcina?” Cu alte cuvinte, ce schimbare, informație sau răspuns ar trebui să obțină utilizatorul după ce interacționează cu agentul IA.
2. **Cartografiați contextul** - După ce ați definit rezultatele agentului IA, trebuie să răspundeți la întrebarea: „De ce informații are nevoie agentul IA pentru a finaliza această sarcină?” Astfel, puteți începe să cartografiați locurile în care pot fi găsite aceste informații.
3. **Creați fluxuri de context** - Acum că știți unde se află informațiile, trebuie să răspundeți la întrebarea „Cum va obține agentul aceste informații?” Acest lucru se poate face în diverse moduri, inclusiv prin RAG, utilizarea serverelor MCP și alte instrumente.

### Strategii practice

Planificarea este importantă, dar odată ce informațiile încep să ajungă în fereastra de context a agentului nostru, avem nevoie de strategii practice pentru a le gestiona:

#### Gestionarea contextului

Deși unele informații vor fi adăugate automat în fereastra de context, ingineria contextului presupune să ne implicăm mai activ în gestionarea acestora, lucru care poate fi făcut prin câteva strategii:

 1. **Ciornă de lucru a agentului**
 Aceasta îi permite agentului IA să ia notițe despre informațiile relevante legate de sarcinile curente și interacțiunile cu utilizatorul pe parcursul unei singure sesiuni. Ar trebui să existe în afara ferestrei de context, într-un fișier sau într-un obiect de execuție pe care agentul îl poate recupera ulterior în timpul sesiunii, dacă este necesar.

 2. **Amintiri**
 Ciornele de lucru sunt utile pentru gestionarea informațiilor în afara ferestrei de context a unei singure sesiuni. Amintirile permit agenților să stocheze și să recupereze informații relevante de-a lungul mai multor sesiuni. Acestea pot include rezumate, preferințe ale utilizatorului și feedback pentru îmbunătățiri viitoare.

 3. **Comprimarea contextului**
  Odată ce fereastra de context se mărește și se apropie de limită, pot fi folosite tehnici precum rezumarea și scurtarea. Acestea presupun fie păstrarea doar a informațiilor celor mai relevante, fie eliminarea mesajelor mai vechi.
  
 4. **Sisteme cu mai mulți agenți**
  Dezvoltarea unui sistem cu mai mulți agenți este o formă de inginerie a contextului, deoarece fiecare agent are propria fereastră de context. Modul în care contextul este partajat și transmis agenților diferiți este un alt aspect care trebuie planificat la construirea acestor sisteme.
  
 5. **Medii izolate**
  Dacă un agent trebuie să execute cod sau să proceseze cantități mari de informații dintr-un document, procesarea rezultatelor poate necesita un număr mare de tokenuri. În loc să stocheze toate acestea în fereastra de context, agentul poate folosi un mediu izolat care să execute codul și să citească doar rezultatele și alte informații relevante.
  
 6. **Obiecte de stare la execuție**
   Acest lucru se realizează prin crearea unor containere de informații pentru gestionarea situațiilor în care agentul trebuie să acceseze anumite informații. Pentru o sarcină complexă, astfel agentul poate stoca rezultatele fiecărui pas al unei subt sarcini, păstrând contextul conectat doar la acea subt sarcină.

#### Inspectarea contextului

După aplicarea uneia dintre aceste strategii, merită să verificați ce a primit efectiv modelul la următorul apel. O întrebare utilă pentru depanare este:

> A încărcat agentul prea mult context, contextul greșit sau a omis contextul de care avea nevoie?

Nu este nevoie să înregistrați prompturi brute, rezultate ale instrumentelor sau conținutul amintirilor pentru a răspunde la această întrebare. În producție, preferați înregistrări succinte de inspecție a contextului, care să surprindă numărători, identificatori, hash-uri și etichete de politică:

- **Selectare:** Urmăriți câte fragmente, instrumente sau amintiri candidate au fost luate în considerare, câte au fost selectate și ce regulă sau scor a determinat filtrarea celorlalte.
- **Comprimare:** Înregistrați intervalul sursă sau ID-ul de urmărire, ID-ul rezumatului, numărul estimat de tokenuri înainte și după comprimare și dacă materialul brut a fost exclus din apelul următor.
- **Izolare:** Notați ce subt sarcină a fost executată într-un agent, într-o sesiune sau într-un mediu izolat separat, ce rezumat cu domeniu limitat a fost returnat și dacă rezultatele voluminoase ale instrumentelor au rămas în afara contextului agentului părinte.
- **Memorie și RAG:** Stocați ID-urile documentelor recuperate, ID-urile amintirilor, scorurile, ID-urile selectate și starea redactării, în locul textului recuperat integral.
- **Siguranță și confidențialitate:** Preferați hash-uri, identificatori, intervale de tokenuri și etichete de politică în locul textului sensibil din prompturi, argumentelor instrumentelor, rezultatelor instrumentelor sau conținutului amintirilor utilizatorului.

Scopul nu este să păstrați mai mult context, ci să lăsați suficiente dovezi pentru ca un dezvoltator să poată afla ce strategie de context a fost aplicată și dacă aceasta a modificat apelul următor al modelului în modul dorit.

### Exemplu de inginerie a contextului

Să presupunem că vrem ca un agent IA să **"Îmi rezerve o călătorie la Paris."**

• Un agent simplu, care folosește doar ingineria prompturilor, ar putea răspunde pur și simplu: **"Bine, când ați dori să mergeți la Paris?**". A procesat doar întrebarea directă în momentul în care utilizatorul a adresat-o.

• Un agent care folosește strategiile de inginerie a contextului prezentate ar face mult mai mult. Înainte chiar să răspundă, sistemul său ar putea:

  ◦ **Să vă verifice calendarul** pentru a găsi date disponibile (recuperând date în timp real).

 ◦ **Să-și amintească preferințele dvs. de călătorie anterioare** (din memoria pe termen lung) precum compania aeriană preferată, bugetul sau dacă preferați zborurile directe.

 ◦ **Să identifice instrumentele disponibile** pentru rezervarea zborurilor și a hotelurilor.

- Apoi, un exemplu de răspuns ar putea fi: „Salut [Your Name]! Văd că sunteți liber(ă) în prima săptămână din octombrie. Să caut zboruri directe către Paris pentru [Preferred Airline] în limita bugetului dvs. obișnuit de [Budget]?”. Acest răspuns mai bogat și adaptat contextului demonstrează puterea ingineriei contextului.

## Erori frecvente de context

### Otrăvirea contextului

**Ce este:** Atunci când o halucinație (informație falsă generată de LLM) sau o eroare ajunge în context și este invocată în mod repetat, determinând agentul să urmărească obiective imposibile sau să dezvolte strategii absurde.

**Ce trebuie făcut:** Implementați **validarea contextului** și **carantinarea**. Validați informațiile înainte de a le adăuga în memoria pe termen lung. Dacă este detectată o posibilă otrăvire, începeți fire de context noi pentru a împiedica răspândirea informațiilor eronate.

**Exemplu de rezervare a unei călătorii:** Agentul dvs. halucinează un **zbor direct de la un aeroport local mic către un oraș internațional îndepărtat** care, de fapt, nu oferă zboruri internaționale. Detaliul despre acest zbor inexistent este salvat în context. Mai târziu, când îi cereți agentului să facă rezervarea, acesta încearcă în continuare să găsească bilete pentru această rută imposibilă, ceea ce duce la erori repetate.

**Soluție:** Implementați un pas care **validează existența zborurilor și a rutelor printr-un API în timp real** _înainte de_ a adăuga detaliul despre zbor în contextul de lucru al agentului. Dacă validarea eșuează, informația eronată este „carantinată” și nu mai este folosită.

### Distragerea atenției în context

**Ce este:** Atunci când contextul devine atât de amplu, încât modelul se concentrează prea mult asupra istoricului acumulat, în loc să folosească ceea ce a învățat în timpul antrenării, ceea ce duce la acțiuni repetitive sau inutile. Modelele pot începe să facă greșeli chiar înainte ca fereastra de context să fie plină.

**Ce trebuie făcut:** Folosiți **rezumarea contextului**. Comprimați periodic informațiile acumulate în rezumate mai scurte, păstrând detaliile importante și eliminând istoricul redundant. Astfel, concentrarea este „resetată”.

**Exemplu de rezervare a unei călătorii:** Ați discutat mult timp despre diverse destinații de călătorie de vis, inclusiv ați povestit în detaliu excursia cu rucsacul de acum doi ani. Când îi cereți în sfârșit să **"îmi găsească un zbor ieftin pentru** **luna viitoare****,"** agentul se împotmolește în detaliile vechi și irelevante și continuă să întrebe despre echipamentul de drumeție sau itinerariile anterioare, neglijând cererea actuală.

**Soluție:** După un anumit număr de schimburi sau când contextul devine prea amplu, agentul ar trebui să **rezume părțile cele mai recente și relevante ale conversației** – concentrându-se asupra datelor actuale de călătorie și a destinației – și să folosească rezumatul condensat pentru următorul apel LLM, eliminând conversația istorică mai puțin relevantă.

### Confuzia contextului

**Ce este:** Atunci când un context inutil, adesea sub forma unui număr prea mare de instrumente disponibile, determină modelul să genereze răspunsuri greșite sau să apeleze instrumente irelevante. Modelele mai mici sunt deosebit de predispuse la acest lucru.

**Ce trebuie făcut:** Implementați **gestionarea setului de instrumente** folosind tehnici RAG. Stocați descrierile instrumentelor într-o bază de date vectorială și selectați _doar_ instrumentele cele mai relevante pentru fiecare sarcină specifică. Cercetările arată că selecția instrumentelor ar trebui limitată la mai puțin de 30.

**Exemplu de rezervare a unei călătorii:** Agentul dvs. are acces la zeci de instrumente: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, etc. Întrebați: **"Care este cel mai bun mod de a mă deplasa prin Paris?"** Din cauza numărului mare de instrumente, agentul devine confuz și încearcă să apeleze `book_flight` _în_ Paris sau `rent_car` deși preferați transportul public, deoarece descrierile instrumentelor se pot suprapune sau agentul pur și simplu nu poate identifica opțiunea cea mai potrivită.

**Soluție:** Folosiți **RAG pentru descrierile instrumentelor**. Când întrebați cum să vă deplasați prin Paris, sistemul recuperează dinamic _doar_ instrumentele cele mai relevante, precum `rent_car` sau `public_transport_info` în funcție de solicitarea dvs., prezentând LLM-ului un set concentrat de instrumente.

### Conflictul contextului

**Ce este:** Atunci când în context există informații contradictorii, ceea ce duce la raționamente inconsecvente sau răspunsuri finale greșite. Acest lucru se întâmplă adesea când informațiile sosesc în etape, iar presupunerile inițiale, incorecte, rămân în context.

**Ce trebuie făcut:** Folosiți **eliminarea elementelor inutile din context** și **descărcarea**. Eliminarea elementelor inutile înseamnă ștergerea informațiilor învechite sau contradictorii pe măsură ce sosesc detalii noi. Descărcarea oferă modelului un spațiu de lucru separat, o „ciornă”, pentru a procesa informațiile fără a aglomera contextul principal.

**Exemplu de rezervare a unei călătorii:** Inițial îi spui agentului, **"Vreau să zbor la clasa economică."** Mai târziu, în conversație, te răzgândești și spui, **"De fapt, pentru această călătorie, hai să zburăm la clasa business."** Dacă ambele instrucțiuni rămân în context, agentul ar putea primi rezultate de căutare contradictorii sau s-ar putea încurca în privința preferinței pe care ar trebui să o prioritizeze.

**Soluție:** Implementează **eliminarea din context**. Când o instrucțiune nouă o contrazice pe una veche, instrucțiunea mai veche este eliminată sau înlocuită explicit în context. Alternativ, agentul poate folosi un **spațiu de lucru temporar** pentru a reconcilia preferințele contradictorii înainte de a decide, asigurându-se că doar instrucțiunea finală și coerentă îi ghidează acțiunile.

## Mai ai întrebări despre ingineria contextului?

Alătură-te comunității [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultații și a primi răspunsuri la întrebările tale despre agenții AI.
## Lecția anterioară

[Protocoale agentice](../11-agentic-protocols/README.md)

## Lecția următoare

[Memoria agenților AI](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->