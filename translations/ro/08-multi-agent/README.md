[![Proiectarea sistemelor multi-agent](../../../translated_images/ro/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Tipare de proiectare multi-agent

De îndată ce începeți să lucrați la un proiect care implică mai mulți agenți, va trebui să luați în considerare tiparul de proiectare multi-agent. Totuși, s-ar putea să nu fie clar imediat când să treceți la mai mulți agenți și care sunt avantajele.

## Introducere

[Notebookul multi-agent](./code_samples/08-python-agent-framework.ipynb) folosește o singură implementare Foundry pentru toți agenții. Finalizați [configurarea cursului](../00-course-setup/README.md#verify-your-setup); pentru acest notebook nu este necesară o conexiune Bing.

În această lecție, ne propunem să răspundem la următoarele întrebări:

- În ce scenarii se pot aplica sistemele multi-agent?
- Care sunt avantajele utilizării mai multor agenți față de un singur agent care îndeplinește mai multe sarcini?
- Care sunt elementele de bază pentru implementarea tiparului de proiectare multi-agent?
- Cum putem vedea modul în care interacționează între ei mai mulți agenți?

## Obiective de învățare

După această lecție, ar trebui să puteți:

- Identifica scenarii în care se pot aplica sistemele multi-agent
- Recunoaște avantajele utilizării mai multor agenți față de un singur agent.
- Înțelege elementele de bază pentru implementarea tiparului de proiectare multi-agent.

Care este imaginea de ansamblu?

*Sistemele multi-agent sunt un tipar de proiectare care permite mai multor agenți să colaboreze pentru a atinge un obiectiv comun*.

Acest tipar este utilizat pe scară largă în diverse domenii, inclusiv în robotică, sisteme autonome și calcul distribuit.

## Scenarii în care se aplică sistemele multi-agent

Așadar, în ce scenarii este utilă utilizarea mai multor agenți? Răspunsul este că există multe scenarii în care folosirea mai multor agenți este benefică, în special în următoarele cazuri:

- **Volume mari de lucru**: Volumele mari de lucru pot fi împărțite în sarcini mai mici și atribuite unor agenți diferiți, permițând procesarea paralelă și finalizarea mai rapidă. Un exemplu în acest sens este o sarcină de procesare a unor volume mari de date.
- **Sarcini complexe**: Sarcinile complexe, la fel ca volumele mari de lucru, pot fi împărțite în subsarcini mai mici și atribuite unor agenți diferiți, fiecare specializat într-un anumit aspect al sarcinii. Un exemplu bun în acest sens sunt vehiculele autonome, în care agenți diferiți gestionează navigarea, detectarea obstacolelor și comunicarea cu alte vehicule.
- **Expertiză diversificată**: Agenții diferiți pot avea expertiză diversificată, ceea ce le permite să gestioneze diferite aspecte ale unei sarcini mai eficient decât un singur agent. Un exemplu bun în acest caz este domeniul sănătății, în care agenții pot gestiona diagnosticarea, planurile de tratament și monitorizarea pacienților.

## Avantajele utilizării mai multor agenți față de un singur agent

Un sistem cu un singur agent poate funcționa bine pentru sarcini simple, dar pentru sarcini mai complexe, utilizarea mai multor agenți poate oferi câteva avantaje:

- **Specializare**: Fiecare agent poate fi specializat pentru o anumită sarcină. Lipsa specializării unui singur agent înseamnă că aveți un agent care poate face orice, dar care se poate încurca în privința a ceea ce trebuie să facă atunci când se confruntă cu o sarcină complexă. De exemplu, ar putea ajunge să îndeplinească o sarcină pentru care nu este cel mai potrivit.
- **Scalabilitate**: Este mai ușor să scalați sistemele adăugând mai mulți agenți decât supraîncărcând un singur agent.
- **Toleranță la defecțiuni**: Dacă un agent se defectează, ceilalți pot continua să funcționeze, asigurând fiabilitatea sistemului.

Să luăm un exemplu: rezervarea unei călătorii pentru un utilizator. Un sistem cu un singur agent ar trebui să gestioneze toate aspectele procesului de rezervare a călătoriei, de la găsirea zborurilor până la rezervarea hotelurilor și a mașinilor închiriate. Pentru a realiza acest lucru cu un singur agent, agentul ar trebui să aibă instrumente pentru gestionarea tuturor acestor sarcini. Acest lucru ar putea duce la un sistem complex și monolitic, dificil de întreținut și de scalat. Pe de altă parte, un sistem multi-agent ar putea avea agenți diferiți, specializați în găsirea zborurilor, rezervarea hotelurilor și închirierea mașinilor. Astfel, sistemul ar deveni mai modular, mai ușor de întreținut și scalabil.

Comparați acest lucru cu o agenție de turism administrată ca o afacere de familie, în comparație cu una administrată ca o franciză. Agenția de familie ar avea un singur agent care să gestioneze toate aspectele procesului de rezervare a călătoriei, în timp ce franciza ar avea agenți diferiți care să gestioneze aspecte diferite ale procesului de rezervare a călătoriei.

## Elementele de bază pentru implementarea tiparului de proiectare multi-agent

Înainte de a putea implementa tiparul de proiectare multi-agent, trebuie să înțelegeți elementele de bază care îl alcătuiesc.

Să facem acest lucru mai concret, analizând din nou exemplul rezervării unei călătorii pentru un utilizator. În acest caz, elementele de bază ar include:

- **Comunicarea între agenți**: Agenții care găsesc zboruri, rezervă hoteluri și închiriază mașini trebuie să comunice și să împărtășească informații despre preferințele și constrângerile utilizatorului. Trebuie să decideți asupra protocoalelor și metodelor pentru această comunicare. Concret, aceasta înseamnă că agentul care găsește zboruri trebuie să comunice cu agentul care rezervă hoteluri pentru a se asigura că hotelul este rezervat pentru aceleași date ca zborul. Asta înseamnă că agenții trebuie să împărtășească informații despre datele călătoriei utilizatorului, deci trebuie să decideți *care agenți împărtășesc informații și cum le împărtășesc*.
- **Mecanisme de coordonare**: Agenții trebuie să-și coordoneze acțiunile pentru a se asigura că sunt respectate preferințele și constrângerile utilizatorului. O preferință a utilizatorului ar putea fi dorința de a avea un hotel aproape de aeroport, în timp ce o constrângere ar putea fi faptul că mașinile închiriate sunt disponibile numai la aeroport. Aceasta înseamnă că agentul care rezervă hoteluri trebuie să se coordoneze cu agentul care închiriază mașini pentru a se asigura că sunt respectate preferințele și constrângerile utilizatorului. Asta înseamnă că trebuie să decideți *cum își coordonează agenții acțiunile*.
- **Arhitectura agenților**: Agenții trebuie să aibă o structură internă care să le permită să ia decizii și să învețe din interacțiunile cu utilizatorul. Aceasta înseamnă că agentul care găsește zboruri trebuie să aibă o structură internă care să-i permită să decidă ce zboruri să recomande utilizatorului. Asta înseamnă că trebuie să decideți *cum iau agenții decizii și învață din interacțiunile cu utilizatorul*. De exemplu, agentul care găsește zboruri ar putea utiliza un model de învățare automată pentru a-i recomanda utilizatorului zboruri pe baza preferințelor sale anterioare.
- **Vizibilitatea interacțiunilor multi-agent**: Trebuie să puteți vedea modul în care interacționează între ei mai mulți agenți. Asta înseamnă că trebuie să aveți instrumente și tehnici pentru urmărirea activităților și interacțiunilor agenților. Acestea ar putea lua forma unor instrumente de înregistrare și monitorizare, instrumente de vizualizare și indicatori de performanță.
- **Tipare multi-agent**: Există tipare diferite pentru implementarea sistemelor multi-agent, precum arhitecturile centralizate, descentralizate și hibride. Trebuie să decideți ce tipar se potrivește cel mai bine cazului dvs. de utilizare.
- **Intervenția umană**: În majoritatea cazurilor, va exista o persoană implicată, iar dvs. trebuie să le indicați agenților când să solicite intervenția umană. De exemplu, un utilizator ar putea solicita un anumit hotel sau zbor pe care agenții nu l-au recomandat ori ar putea cere confirmarea înainte de rezervarea unui zbor sau a unui hotel.

## Vizibilitatea interacțiunilor multi-agent

Este important să puteți vedea modul în care interacționează între ei mai mulți agenți. Această vizibilitate este esențială pentru depanare, optimizare și asigurarea eficienței generale a sistemului. Pentru a realiza acest lucru, trebuie să aveți instrumente și tehnici pentru urmărirea activităților și interacțiunilor agenților. Acestea ar putea lua forma unor instrumente de înregistrare și monitorizare, instrumente de vizualizare și indicatori de performanță.

De exemplu, în cazul rezervării unei călătorii pentru un utilizator, ați putea avea un tablou de bord care arată starea fiecărui agent, preferințele și constrângerile utilizatorului și interacțiunile dintre agenți. Acest tablou de bord ar putea afișa datele călătoriei utilizatorului, zborurile recomandate de agentul de zboruri, hotelurile recomandate de agentul hotelier și mașinile închiriate recomandate de agentul de închiriere. Astfel, ați obține o imagine clară asupra modului în care interacționează agenții și dacă sunt respectate preferințele și constrângerile utilizatorului.

Să analizăm mai detaliat fiecare dintre aceste aspecte.

- **Instrumente de înregistrare și monitorizare**: Este de dorit să se înregistreze fiecare acțiune întreprinsă de un agent. O intrare în jurnal ar putea stoca informații despre agentul care a întreprins acțiunea, acțiunea întreprinsă, momentul în care a fost întreprinsă și rezultatul acesteia. Aceste informații pot fi apoi utilizate pentru depanare, optimizare și altele.

- **Instrumente de vizualizare**: Instrumentele de vizualizare vă pot ajuta să vedeți interacțiunile dintre agenți într-un mod mai intuitiv. De exemplu, ați putea avea un grafic care arată fluxul de informații dintre agenți. Acesta v-ar putea ajuta să identificați blocaje, ineficiențe și alte probleme din sistem.

- **Indicatori de performanță**: Indicatorii de performanță vă pot ajuta să urmăriți eficiența sistemului multi-agent. De exemplu, ați putea urmări timpul necesar finalizării unei sarcini, numărul de sarcini finalizate pe unitate de timp și acuratețea recomandărilor făcute de agenți. Aceste informații vă pot ajuta să identificați zonele care necesită îmbunătățiri și să optimizați sistemul.

## Tipare multi-agent

Să analizăm câteva tipare concrete pe care le putem folosi pentru a crea aplicații multi-agent. Iată câteva tipare interesante pe care merită să le luăm în considerare:

### Chat de grup

Acest tipar este util atunci când doriți să creați o aplicație de chat de grup în care mai mulți agenți pot comunica între ei. Printre cazurile obișnuite de utilizare a acestui tipar se numără colaborarea în echipă, asistența pentru clienți și rețelele sociale.

În acest tipar, fiecare agent reprezintă un utilizator din chatul de grup, iar mesajele sunt schimbate între agenți folosind un protocol de mesagerie. Agenții pot trimite mesaje către chatul de grup, pot primi mesaje de la chatul de grup și pot răspunde la mesajele altor agenți.

Acest tipar poate fi implementat folosind o arhitectură centralizată, în care toate mesajele sunt direcționate printr-un server central, sau o arhitectură descentralizată, în care mesajele sunt schimbate direct.

![Chat de grup](../../../translated_images/ro/multi-agent-group-chat.ec10f4cde556babd.webp)

### Predare

Acest tipar este util atunci când doriți să creați o aplicație în care mai mulți agenți își pot pasa sarcini unii altora.

Printre cazurile obișnuite de utilizare a acestui tipar se numără asistența pentru clienți, gestionarea sarcinilor și automatizarea fluxurilor de lucru.

În acest tipar, fiecare agent reprezintă o sarcină sau un pas într-un flux de lucru, iar agenții pot pasa sarcini altor agenți pe baza unor reguli predefinite.

![Predare](../../../translated_images/ro/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Filtrare colaborativă

Acest tipar este util atunci când doriți să creați o aplicație în care mai mulți agenți pot colabora pentru a le face recomandări utilizatorilor.

Motivul pentru care ați dori colaborarea mai multor agenți este că fiecare agent poate avea o expertiză diferită și poate contribui în moduri diferite la procesul de recomandare.

Să luăm exemplul unui utilizator care dorește o recomandare privind cea mai bună acțiune de cumpărat pe piața bursieră.

- **Expert în industrie**:. Un agent ar putea fi expert într-o anumită industrie.
- **Analiză tehnică**: Un alt agent ar putea fi expert în analiza tehnică.
- **Analiză fundamentală**: iar un alt agent ar putea fi expert în analiza fundamentală. Prin colaborare, acești agenți îi pot oferi utilizatorului o recomandare mai cuprinzătoare.

![Recomandare](../../../translated_images/ro/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenariu: Procesul de rambursare

Să luăm în considerare un scenariu în care un client încearcă să obțină rambursarea unui produs. În acest proces pot fi implicați destul de mulți agenți, dar să împărțim agenții în agenți specializați în acest proces și agenți generali care pot fi utilizați și în alte procese.

**Agenți specializați în procesul de rambursare**:

Iată câțiva agenți care ar putea fi implicați în procesul de rambursare:

- **Agentul clientului**: Acest agent reprezintă clientul și este responsabil de inițierea procesului de rambursare.
- **Agentul vânzătorului**: Acest agent reprezintă vânzătorul și este responsabil de procesarea rambursării.
- **Agentul de plată**: Acest agent reprezintă procesul de plată și este responsabil de rambursarea plății clientului.
- **Agentul de soluționare**: Acest agent reprezintă procesul de soluționare și este responsabil de rezolvarea oricăror probleme apărute în timpul procesului de rambursare.
- **Agentul de conformitate**: Acest agent reprezintă procesul de conformitate și este responsabil de asigurarea respectării reglementărilor și politicilor în procesul de rambursare.

**Agenți generali**:

Acești agenți pot fi utilizați și în alte părți ale afacerii dvs.

- **Agentul de expediere**: Acest agent reprezintă procesul de expediere și este responsabil de expedierea produsului înapoi către vânzător. Acest agent poate fi utilizat atât în procesul de rambursare, cât și pentru expedierea generală a unui produs achiziționat, de exemplu.
- **Agentul de feedback**: Acest agent reprezintă procesul de colectare a feedbackului și este responsabil de colectarea feedbackului de la client. Feedbackul poate fi solicitat oricând, nu doar în timpul procesului de rambursare.
- **Agentul de escaladare**: Acest agent reprezintă procesul de escaladare și este responsabil de escaladarea problemelor către un nivel superior de asistență. Puteți utiliza acest tip de agent pentru orice proces în care trebuie să escaladați o problemă.
- **Agentul de notificare**: Acest agent reprezintă procesul de notificare și este responsabil de trimiterea notificărilor către client în diferite etape ale procesului de rambursare.
- **Agentul de analiză**: Acest agent reprezintă procesul de analiză și este responsabil de analizarea datelor legate de procesul de rambursare.
- **Agentul de audit**: Acest agent reprezintă procesul de audit și este responsabil de auditarea procesului de rambursare pentru a se asigura că acesta se desfășoară corect.
- **Agentul de raportare**: Acest agent reprezintă procesul de raportare și este responsabil de generarea rapoartelor privind procesul de rambursare.
- **Agentul de cunoștințe**: Acest agent reprezintă procesul de gestionare a cunoștințelor și este responsabil de întreținerea unei baze de cunoștințe cu informații legate de procesul de rambursare. Acest agent poate avea cunoștințe atât despre rambursări, cât și despre alte părți ale afacerii dvs.
- **Agentul de securitate**: Acest agent reprezintă procesul de securitate și este responsabil de asigurarea securității procesului de rambursare.
- **Agentul de calitate**: Acest agent reprezintă procesul de asigurare a calității și este responsabil de asigurarea calității procesului de rambursare.

Au fost enumerați destul de mulți agenți, atât pentru procesul specific de rambursare, cât și agenți generali care pot fi utilizați în alte părți ale afacerii dvs. Sperăm că acest lucru vă oferă o idee despre cum puteți decide ce agenți să utilizați în sistemul dvs. multi-agent.

## Temă

Proiectați un sistem multi-agent pentru un proces de asistență pentru clienți. Identificați agenții implicați în proces, rolurile și responsabilitățile lor și modul în care interacționează între ei. Luați în considerare atât agenții specifici procesului de asistență pentru clienți, cât și agenții generali care pot fi utilizați în alte părți ale afacerii dvs.

> Gândiți-vă înainte de a citi următoarea soluție; este posibil să aveți nevoie de mai mulți agenți decât credeți.

> SFAT: Gândiți-vă la diferitele etape ale procesului de asistență pentru clienți și luați în considerare și agenții necesari pentru orice sistem.

## Soluție

[Soluție](./solution/solution.md)

## Verificarea cunoștințelor

### Întrebarea 1

Care scenariu se potrivește cel mai bine unui sistem multi-agent?

- [ ] A1: Un bot de asistență răspunde la întrebări frecvente folosind o singură bază de cunoștințe și un set restrâns de instrumente.
- [ ] A2: Un flux de lucru pentru rambursări necesită roluri distincte pentru fraudă, plăți și conformitate, fiecare cu propriile instrumente, iar rezultatele acestora trebuie coordonate.
- [ ] A3: Aceeași solicitare simplă de clasificare este primită de mii de ori pe oră.

### Întrebarea 2

Când este de obicei mai potrivit un singur agent?

- [ ] A1: Sarcina poate fi gestionată cu un singur set de instrucțiuni și instrumente, fără transferuri către specialiști.
- [ ] A2: Agentul are acces la mai mult de un instrument.
- [ ] A3: Fluxul de lucru necesită roluri distincte, cu permisiuni diferite și jurnale de audit independente.

[Chestionar cu soluții](./solution/solution-quiz.md)

## Rezumat

În această lecție, am analizat modelul de proiectare multi-agent, inclusiv scenariile în care se aplică sistemele multi-agent, avantajele utilizării sistemelor multi-agent față de un singur agent, elementele de bază pentru implementarea modelului de proiectare multi-agent și modul de a vedea cum interacționează agenții multipli între ei.

### Mai aveți întrebări despre modelul de proiectare multi-agent?

Alăturați-vă [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni cu experți și a primi răspunsuri la întrebările dvs. despre agenții AI.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Documentația Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Modele de proiectare agentică</a>


## Lecția anterioară

[Proiectarea planificării](../07-planning-design/README.md)

## Lecția următoare

[Metacogniția în agenții AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->