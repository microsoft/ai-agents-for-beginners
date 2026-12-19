# Memorie pentru agenții AI 
[![Memoria agenților](../../../translated_images/ro/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Când discutăm despre beneficiile specifice ale creării agenților AI, sunt menționate în principal două aspecte: capacitatea de a apela instrumente pentru a finaliza sarcini și capacitatea de a se îmbunătăți în timp. Memoria stă la baza creării unor agenți care se auto-îmbunătățesc și pot oferi experiențe mai bune utilizatorilor noștri.

În această lecție, vom analiza ce înseamnă memoria pentru agenții AI, cum o putem gestiona și cum o putem folosi în beneficiul aplicațiilor noastre.

## Introducere

În această lecție vom aborda:

• **Înțelegerea memoriei agenților AI**: Ce este memoria și de ce este esențială pentru agenți.

• **Implementarea și stocarea memoriei**: Metode practice de adăugare a capabilităților de memorie agenților AI, cu accent pe memoria pe termen scurt și pe termen lung.

• **Crearea agenților AI care se auto-îmbunătățesc**: Cum le permite memoria agenților să învețe din interacțiunile anterioare și să se îmbunătățească în timp.

## Implementări disponibile

Această lecție include două tutoriale detaliate în notebook-uri:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementează memoria folosind Mem0 și Azure AI Search cu Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementează memoria structurată folosind Cognee, construind automat un graf de cunoștințe bazat pe reprezentări vectoriale, vizualizând graful și permițând regăsirea inteligentă

## Obiective de învățare

După parcurgerea acestei lecții, vei ști cum să:

• **Diferențiezi între diverse tipuri de memorie pentru agenții AI**, inclusiv memoria de lucru, pe termen scurt și pe termen lung, precum și forme specializate, cum ar fi memoria de tip persona și memoria episodică.

• **Implementezi și gestionezi memoria pe termen scurt și pe termen lung pentru agenții AI** folosind Microsoft Agent Framework, instrumente precum Mem0, Cognee și Whiteboard memory, precum și integrarea cu Azure AI Search.

• **Înțelegi principiile din spatele agenților AI care se auto-îmbunătățesc** și modul în care sistemele robuste de gestionare a memoriei contribuie la învățarea și adaptarea continuă.

## Înțelegerea memoriei agenților AI

În esență, **memoria agenților AI se referă la mecanismele care le permit să păstreze și să-și amintească informații**. Aceste informații pot fi detalii specifice despre o conversație, preferințe ale utilizatorului, acțiuni anterioare sau chiar tipare învățate.

Fără memorie, aplicațiile AI sunt adesea lipsite de stare, ceea ce înseamnă că fiecare interacțiune începe de la zero. Acest lucru duce la o experiență repetitivă și frustrantă pentru utilizator, în care agentul „uită” contextul sau preferințele anterioare.

### De ce este importantă memoria?

Inteligența unui agent este strâns legată de capacitatea sa de a-și aminti și de a utiliza informații din trecut. Memoria le permite agenților să fie:

• **Reflexivi**: Învață din acțiunile și rezultatele anterioare.

• **Interactivi**: Mențin contextul pe parcursul unei conversații.

• **Proactivi și reactivi**: Anticipează nevoile sau răspund adecvat pe baza datelor istorice.

• **Autonomi**: Funcționează mai independent bazându-se pe cunoștințele stocate.

Scopul implementării memoriei este de a-i face pe agenți mai **fiabili și capabili**.

### Tipuri de memorie

#### Memoria de lucru

Gândește-te la aceasta ca la o foaie de ciornă pe care un agent o folosește în timpul unei singure sarcini sau al unui singur proces de gândire aflat în desfășurare. Ea păstrează informațiile imediate necesare pentru a calcula pasul următor.

Pentru agenții AI, memoria de lucru reține adesea cele mai relevante informații dintr-o conversație, chiar dacă istoricul complet al chatului este lung sau trunchiat. Se concentrează pe extragerea elementelor-cheie, precum cerințe, propuneri, decizii și acțiuni.

**Exemplu de memorie de lucru**

În cazul unui agent de rezervări de călătorii, memoria de lucru ar putea reține solicitarea curentă a utilizatorului, cum ar fi „Vreau să rezerv o călătorie la Paris”. Această cerință specifică este păstrată în contextul imediat al agentului pentru a ghida interacțiunea curentă.

#### Memoria pe termen scurt

Acest tip de memorie păstrează informațiile pe durata unei singure conversații sau sesiuni. Este contextul chatului curent, care îi permite agentului să facă referire la mesajele anterioare din dialog.

În [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) exemplele SDK-ului Python, acest lucru corespunde lui `AgentSession`, creată cu `agent.create_session()`. Sesiunea este memoria pe termen scurt încorporată în framework: păstrează contextul conversației disponibil cât timp este reutilizată aceeași sesiune, însă contextul nu este păstrat după încheierea sesiunii sau repornirea aplicației. Folosește memoria pe termen lung pentru informațiile și preferințele care trebuie să persiste între sesiuni, de regulă prin intermediul unei baze de date, al unui index vectorial sau al unui alt spațiu de stocare persistent.

**Exemplu de memorie pe termen scurt**

Dacă un utilizator întreabă „Cât ar costa un zbor spre Paris?” și apoi continuă cu „Dar cazarea acolo?”, memoria pe termen scurt se asigură că agentul știe că „acolo” se referă la „Paris” în cadrul aceleiași conversații.

#### Memoria pe termen lung

Acestea sunt informații care persistă de-a lungul mai multor conversații sau sesiuni. Le permite agenților să-și amintească preferințele utilizatorului, interacțiunile istorice sau cunoștințele generale pe perioade îndelungate. Acest lucru este important pentru personalizare.

**Exemplu de memorie pe termen lung**

O memorie pe termen lung ar putea stoca faptul că „Ben se bucură de schi și de activități în aer liber, îi place cafeaua cu vedere la munte și vrea să evite pârtiile de schi avansate din cauza unei accidentări anterioare”. Aceste informații, învățate din interacțiuni precedente, influențează recomandările din sesiunile viitoare de planificare a călătoriilor, făcându-le foarte personalizate.

#### Memoria de tip persona

Acest tip specializat de memorie îl ajută pe agent să dezvolte o „personalitate” sau o „persona” consecventă. Îi permite agentului să-și amintească detalii despre sine sau despre rolul pe care trebuie să-l îndeplinească, făcând interacțiunile mai fluide și mai bine direcționate.

**Exemplu de memorie de tip persona**
Dacă agentul de călătorii este conceput ca un „expert în planificarea excursiilor la schi”, memoria de tip persona ar putea consolida acest rol, influențând răspunsurile astfel încât să reflecte tonul și cunoștințele unui expert.

#### Flux de lucru/Memoria episodică

Această memorie stochează succesiunea pașilor pe care îi parcurge un agent în timpul unei sarcini complexe, inclusiv reușitele și eșecurile. Este ca și cum și-ar aminti anumite „episoade” sau experiențe anterioare din care să învețe.

**Exemplu de memorie episodică**

Dacă agentul a încercat să rezerve un anumit zbor, dar nu a reușit din cauza lipsei de disponibilitate, memoria episodică ar putea înregistra acest eșec, permițându-i agentului să încerce zboruri alternative sau să informeze utilizatorul despre problemă într-un mod mai bine documentat la următoarea încercare.

#### Memoria entităților

Aceasta presupune extragerea și reținerea unor entități specifice (precum persoane, locuri sau lucruri) și evenimente din conversații. Îi permite agentului să-și formeze o înțelegere structurată a elementelor-cheie discutate.

**Exemplu de memorie a entităților**

Dintr-o conversație despre o călătorie anterioară, agentul ar putea extrage „Paris”, „Turnul Eiffel” și „cina la restaurantul Le Chat Noir” ca entități. Într-o interacțiune viitoare, agentul și-ar putea aminti de „Le Chat Noir” și s-ar putea oferi să facă o nouă rezervare acolo.

#### RAG structurat (Generare cu augmentare prin recuperare)

Deși RAG este o tehnică mai amplă, „RAG structurat” este evidențiat ca o tehnologie puternică pentru memorie. Extrage informații dense și structurate din diverse surse (conversații, e-mailuri, imagini) și le folosește pentru a îmbunătăți precizia, capacitatea de recuperare și viteza răspunsurilor. Spre deosebire de RAG-ul clasic, care se bazează exclusiv pe similaritatea semantică, RAG-ul structurat utilizează structura inerentă a informațiilor.

**Exemplu de RAG structurat**

În loc să potrivească doar cuvinte-cheie, RAG-ul structurat ar putea analiza detaliile zborului (destinația, data, ora, compania aeriană) dintr-un e-mail și să le stocheze într-un mod structurat. Astfel, devin posibile interogări precise, precum „Ce zbor am rezervat spre Paris marți?”

## Implementarea și stocarea memoriei

Implementarea memoriei pentru agenții AI presupune un proces sistematic de **gestionare a memoriei**, care include generarea, stocarea, recuperarea, integrarea, actualizarea și chiar „uitarea” (sau ștergerea) informațiilor. Recuperarea este un aspect deosebit de important.

### Instrumente specializate pentru memorie

#### Mem0

O modalitate de a stoca și gestiona memoria agentului este folosirea unor instrumente specializate, precum Mem0. Mem0 funcționează ca un strat de memorie persistentă, permițând agenților să-și amintească interacțiunile relevante, să stocheze preferințele utilizatorului și contextul factual și să învețe în timp din reușite și eșecuri. Ideea este ca agenții fără stare să devină agenți cu stare.

Funcționează printr-o **conductă de memorie în două etape: extragere și actualizare**. Mai întâi, mesajele adăugate la firul agentului sunt trimise serviciului Mem0, care folosește un model lingvistic de mari dimensiuni (LLM) pentru a rezuma istoricul conversației și a extrage amintiri noi. Apoi, o etapă de actualizare bazată pe LLM stabilește dacă aceste amintiri trebuie adăugate, modificate sau șterse și le stochează într-un spațiu de date hibrid, care poate include baze de date vectoriale, de grafuri și cheie-valoare. Sistemul acceptă, de asemenea, diverse tipuri de memorie și poate integra memoria de graf pentru gestionarea relațiilor dintre entități.

#### Cognee

O altă abordare puternică este folosirea **Cognee**, o memorie semantică open-source pentru agenții AI, care transformă date structurate și nestructurate în grafuri de cunoștințe interogabile, bazate pe reprezentări vectoriale. Cognee oferă o **arhitectură cu stocare duală** care combină căutarea după similaritate vectorială cu relațiile din graf, permițând agenților să înțeleagă nu doar ce informații sunt similare, ci și cum se raportează conceptele unele la altele.

Se remarcă prin **recuperarea hibridă** care îmbină similaritatea vectorială, structura grafului și raționamentul LLM — de la căutarea fragmentelor brute până la răspunsuri la întrebări care țin cont de graf. Sistemul menține o **memorie dinamică** care evoluează și se dezvoltă, rămânând în același timp interogabilă ca un graf conectat, și care acceptă atât contextul sesiunii pe termen scurt, cât și memoria persistentă pe termen lung.

Tutorialul în notebook pentru Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) demonstrează construirea acestui strat unificat de memorie, cu exemple practice de preluare a datelor din surse diverse, vizualizarea grafului de cunoștințe și interogarea folosind diferite strategii de căutare adaptate nevoilor specifice ale agenților.

### Stocarea memoriei cu RAG

Pe lângă instrumentele specializate pentru memorie, precum Mem0, poți folosi servicii de căutare robuste, cum ar fi **Azure AI Search ca soluție de backend pentru stocarea și recuperarea amintirilor**, în special pentru RAG structurat.

Astfel, poți fundamenta răspunsurile agentului pe propriile tale date, asigurând răspunsuri mai relevante și mai exacte. Azure AI Search poate fi folosit pentru a stoca amintiri despre călătorii specifice utilizatorilor, cataloage de produse sau orice alte cunoștințe specifice unui domeniu.

Azure AI Search acceptă funcționalități precum **RAG structurat**, care excelează în extragerea și recuperarea informațiilor dense și structurate din seturi mari de date, precum istoricul conversațiilor, e-mailuri sau chiar imagini. Comparativ cu abordările tradiționale bazate pe fragmentarea textului și reprezentări vectoriale, oferă „precizie și capacitate de recuperare supraomenești”.

## Crearea agenților AI care se auto-îmbunătățesc

Un tipar des întâlnit pentru agenții care se auto-îmbunătățesc presupune introducerea unui **"agent de cunoștințe"**. Acest agent separat observă conversația principală dintre utilizator și agentul principal. Rolul său este să:

1. **Identifice informații valoroase**: Stabilească dacă vreo parte a conversației merită salvată drept cunoștințe generale sau preferință specifică a utilizatorului.

2. **Extragă și să rezume**: Distileze învățătura esențială sau preferința din conversație.

3. **Stocheze informațiile într-o bază de cunoștințe**: Persiste aceste informații extrase, adesea într-o bază de date vectorială, astfel încât să poată fi recuperate ulterior.

4. **Augmenteze interogările viitoare**: Când utilizatorul inițiază o interogare nouă, agentul de cunoștințe recuperează informațiile relevante stocate și le adaugă la promptul utilizatorului, oferindu-i agentului principal un context esențial (similar cu RAG).

### Optimizări pentru memorie

• **Gestionarea latenței**: Pentru a evita încetinirea interacțiunilor cu utilizatorii, se poate folosi inițial un model mai ieftin și mai rapid pentru a verifica prompt dacă informațiile merită stocate sau recuperate, apelând la procesul de extragere mai complex/de recuperare doar atunci când este necesar.

• **Întreținerea bazei de cunoștințe**: Pe măsură ce baza de cunoștințe se extinde, informațiile folosite mai rar pot fi mutate în „stocare la rece” pentru a gestiona costurile.

## Ai mai multe întrebări despre memoria agenților?

Alătură-te comunității [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a cunoaște alți cursanți, a participa la orele de consultații și a primi răspunsuri la întrebările tale despre agenții AI.
## Lecția anterioară

[Ingineria contextului pentru agenții AI](../12-context-engineering/README.md)

## Lecția următoare

[Explorarea Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->