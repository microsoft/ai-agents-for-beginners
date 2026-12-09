# Utilizarea protocoalelor agentice (MCP, A2A și NLWeb)

[![Protocoale agentice](../../../translated_images/ro/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

Pe măsură ce utilizarea agenților AI crește, crește și nevoia de protocoale care să asigure standardizarea, securitatea și sprijinirea inovării deschise. În această lecție, vom prezenta 3 protocoale care urmăresc să răspundă acestei nevoi: Model Context Protocol (MCP), Agent to Agent (A2A) și Natural Language Web (NLWeb).

## Introducere

În această lecție, vom aborda:

• Cum le permite **MCP** agenților AI să acceseze instrumente și date externe pentru a îndeplini sarcinile utilizatorilor.

• Cum facilitează **A2A** comunicarea și colaborarea între diferiți agenți AI.

• Cum aduce **NLWeb** interfețe în limbaj natural pe orice site web, permițând agenților AI să descopere și să utilizeze conținutul.

## Obiective de învățare

• **Identificați** scopul principal și beneficiile MCP, A2A și NLWeb în contextul agenților AI.

• **Explicați** modul în care fiecare protocol facilitează comunicarea și interacțiunea dintre LLM-uri, instrumente și alți agenți.

• **Recunoașteți** rolurile distincte pe care le are fiecare protocol în construirea unor sisteme agentice complexe.

## Model Context Protocol

**Model Context Protocol (MCP)** este un standard deschis care oferă o modalitate standardizată prin care aplicațiile pot furniza context și instrumente LLM-urilor. Acesta permite conectarea agenților AI la diferite surse de date și instrumente printr-un „adaptor universal”, într-un mod consecvent.

Să analizăm componentele MCP, beneficiile sale față de utilizarea directă a API-urilor și un exemplu despre cum ar putea agenții AI să folosească un server MCP.

### Componentele de bază ale MCP

MCP funcționează pe baza unei **arhitecturi client-server**, iar componentele de bază sunt:

• **Gazdele** sunt aplicații LLM (de exemplu, un editor de cod precum VSCode) care inițiază conexiunile la un server MCP.

• **Clienții** sunt componente din aplicația gazdă care mențin conexiuni unu-la-unu cu serverele.

• **Serverele** sunt programe ușoare care expun capabilități specifice.

Protocolul include trei primitive de bază, care reprezintă capabilitățile unui server MCP:

• **Instrumente**: Acestea sunt acțiuni sau funcții distincte pe care un agent AI le poate apela pentru a efectua o acțiune. De exemplu, un serviciu meteo ar putea expune un instrument „get weather”, iar un server de comerț electronic ar putea expune un instrument „purchase product”. Serverele MCP publică în lista capabilităților numele, descrierea și schema de intrare/ieșire a fiecărui instrument.

• **Resurse**: Acestea sunt elemente de date sau documente disponibile doar pentru citire pe care un server MCP le poate furniza, iar clienții le pot prelua la cerere. Exemplele includ conținutul fișierelor, înregistrări din baze de date sau fișiere jurnal. Resursele pot fi text (cum ar fi cod sau JSON) sau binare (cum ar fi imagini sau PDF-uri).

• **Prompturi**: Acestea sunt șabloane predefinite care oferă prompturi sugerate și permit fluxuri de lucru mai complexe.

### Beneficiile MCP

MCP oferă avantaje semnificative agenților AI:

• **Descoperirea dinamică a instrumentelor**: Agenții pot primi dinamic de la un server o listă a instrumentelor disponibile, împreună cu descrieri ale funcțiilor acestora. Acest lucru contrastează cu API-urile tradiționale, care necesită adesea integrarea prin cod static, ceea ce înseamnă că orice modificare a API-ului necesită actualizări ale codului. MCP oferă o abordare de tipul „integrează o singură dată”, ceea ce duce la o adaptabilitate mai mare.

• **Interoperabilitate între LLM-uri**: MCP funcționează cu diferite LLM-uri, oferind flexibilitatea de a schimba modelele de bază pentru a le evalua și a obține performanțe mai bune.

• **Securitate standardizată**: MCP include o metodă standard de autentificare, ceea ce îmbunătățește scalabilitatea atunci când se adaugă accesul la servere MCP suplimentare. Acest lucru este mai simplu decât gestionarea unor chei și tipuri de autentificare diferite pentru diverse API-uri tradiționale.

### Exemplu MCP

![Diagramă MCP](../../../translated_images/ro/mcp-diagram.e4ca1cbd551444a1.webp)

Imaginați-vă că un utilizator dorește să rezerve un zbor folosind un asistent AI bazat pe MCP.

1. **Conectare**: Asistentul AI (clientul MCP) se conectează la un server MCP furnizat de o companie aeriană.

2. **Descoperirea instrumentelor**: Clientul întreabă serverul MCP al companiei aeriene: „Ce instrumente aveți disponibile?” Serverul răspunde cu instrumente precum „search flights” și „book flights”.

3. **Apelarea instrumentului**: Apoi îi cereți asistentului AI: „Te rog să cauți un zbor din Portland către Honolulu.” Asistentul AI, folosindu-și LLM-ul, identifică faptul că trebuie să apeleze instrumentul „search flights” și transmite parametrii relevanți (origine, destinație) serverului MCP.

4. **Executare și răspuns**: Serverul MCP, care acționează ca un înveliș, efectuează apelul propriu-zis către API-ul intern de rezervări al companiei aeriene. Apoi primește informațiile despre zbor (de exemplu, date JSON) și le trimite înapoi asistentului AI.

5. **Interacțiune ulterioară**: Asistentul AI prezintă opțiunile de zbor. După ce selectați un zbor, asistentul poate apela instrumentul „book flight” de pe același server MCP, finalizând rezervarea.

## Agent-to-Agent Protocol (A2A)

În timp ce MCP se concentrează pe conectarea LLM-urilor la instrumente, protocolul **Agent-to-Agent (A2A)** merge un pas mai departe, permițând comunicarea și colaborarea între diferiți agenți AI. A2A conectează agenți AI din diferite organizații, medii și stive tehnologice, pentru a îndeplini o sarcină comună.

Vom analiza componentele și beneficiile A2A, precum și un exemplu de aplicare în aplicația noastră de călătorii.

[Notebookul travel-agent](./code_samples/11-a2a-agent-framework.ipynb) transmite mesaje între agenți în cadrul unui singur proces Python. Acesta folosește [configurația standard a cursului](../00-course-setup/README.md), nu un client sau server A2A.

Pentru a vă conecta la un agent A2A la distanță, instalați în schimb [cerințele opționale pentru A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) în același mediu. Din rădăcina depozitului, rulați `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Acest lucru instalează adaptorul `agent-framework-a2a` de previzualizare de la Microsoft și biblioteca de protocol compatibilă `a2a-sdk`. Consultați [Conectarea la un agent A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) pentru un exemplu de client.

### Componentele de bază A2A

A2A se concentrează pe facilitarea comunicării între agenți și pe colaborarea acestora pentru a finaliza o sarcină secundară a utilizatorului. Fiecare componentă a protocolului contribuie la acest lucru:

#### Fișa agentului

Similar modului în care un server MCP publică o listă de instrumente, o fișă a agentului conține:
- Numele agentului.
- O **descriere a sarcinilor generale** pe care le îndeplinește.
- O **listă de competențe specifice**, cu descrieri care îi ajută pe alți agenți (sau chiar pe utilizatorii umani) să înțeleagă când și de ce ar dori să apeleze agentul respectiv.
- **URL-ul punctului final curent** al agentului
- **Versiunea** și **capabilitățile** agentului, precum răspunsurile în flux și notificările push.

#### Executorul agentului

Executorul agentului este responsabil de **transmiterea contextului conversației utilizatorului către agentul la distanță**; agentul la distanță are nevoie de acesta pentru a înțelege sarcina care trebuie îndeplinită. Într-un server A2A, un agent își folosește propriul model lingvistic de mari dimensiuni (LLM) pentru a analiza cererile primite și a executa sarcini folosind propriile instrumente interne.

#### Artefact

După ce un agent la distanță a finalizat sarcina solicitată, produsul muncii sale este creat sub forma unui artefact. Un artefact **conține rezultatul activității agentului**, o **descriere a ceea ce a fost finalizat** și **contextul textual** transmis prin protocol. După trimiterea artefactului, conexiunea cu agentul la distanță este închisă până când este din nou necesară.

#### Coadă de evenimente

Această componentă este utilizată pentru **gestionarea actualizărilor și transmiterea mesajelor**. Este deosebit de importantă în producție pentru sistemele agentice, pentru a împiedica închiderea conexiunii dintre agenți înainte ca o sarcină să fie finalizată, mai ales când finalizarea sarcinilor poate dura mai mult.

### Beneficiile A2A

• **Colaborare îmbunătățită**: Permite agenților de la diferiți furnizori și de pe diferite platforme să interacționeze, să partajeze context și să colaboreze, facilitând automatizarea fără întreruperi în sisteme care, în mod tradițional, nu sunt conectate.

• **Flexibilitate în alegerea modelului**: Fiecare agent A2A poate decide ce LLM folosește pentru a-și procesa solicitările, permițând utilizarea unor modele optimizate sau ajustate fin pentru fiecare agent, spre deosebire de o singură conexiune LLM în unele scenarii MCP.

• **Autentificare integrată**: Autentificarea este integrată direct în protocolul A2A, oferind un cadru robust de securitate pentru interacțiunile dintre agenți.

### Exemplu A2A

![Diagramă A2A](../../../translated_images/ro/A2A-Diagram.8666928d648acc26.webp)

Să dezvoltăm scenariul rezervării unei călătorii, de data aceasta folosind A2A.

1. **Solicitarea utilizatorului către mai mulți agenți**: Un utilizator interacționează cu un client/agent A2A „Travel Agent”, poate spunând: „Te rog să rezervi o călătorie completă la Honolulu pentru săptămâna viitoare, incluzând zboruri, un hotel și o mașină închiriată”.

2. **Orchestrarea de către agentul de călătorii**: Agentul de călătorii primește această solicitare complexă. Își folosește LLM-ul pentru a raționa asupra sarcinii și a stabili că trebuie să interacționeze cu alți agenți specializați.

3. **Comunicarea între agenți**: Agentul de călătorii folosește apoi protocolul A2A pentru a se conecta la agenții din aval, precum un „Airline Agent”, un „Hotel Agent” și un „Car Rental Agent”, creați de companii diferite.

4. **Executarea sarcinilor delegate**: Agentul de călătorii trimite sarcini specifice acestor agenți specializați (de exemplu, „Găsește zboruri către Honolulu”, „Rezervă un hotel”, „Închiriază o mașină”). Fiecare dintre acești agenți specializați, care rulează propriile LLM-uri și utilizează propriile instrumente (care ar putea fi chiar servere MCP), își îndeplinește partea specifică a rezervării.

5. **Răspuns consolidat**: După ce toți agenții din aval își finalizează sarcinile, agentul de călătorii compilează rezultatele (detaliile zborului, confirmarea hotelului, rezervarea mașinii) și trimite utilizatorului un răspuns cuprinzător, în stil conversațional.

## Natural Language Web (NLWeb)

De mult timp, site-urile web reprezintă principala modalitate prin care utilizatorii accesează informații și date pe internet.

Să analizăm diferitele componente ale NLWeb, beneficiile NLWeb și un exemplu al modului în care funcționează NLWeb în aplicația noastră de călătorii.

### Componentele NLWeb

- **Aplicația NLWeb (codul serviciului de bază)**: Sistemul care procesează întrebările în limbaj natural. Acesta conectează diferitele părți ale platformei pentru a crea răspunsuri. Îl puteți considera **motorul care alimentează funcțiile de limbaj natural** ale unui site web.

- **Protocolul NLWeb**: Acesta este un **set de reguli de bază pentru interacțiunea în limbaj natural** cu un site web. Trimite răspunsuri în format JSON (adesea folosind Schema.org). Scopul său este să creeze o bază simplă pentru „webul AI”, la fel cum HTML a făcut posibilă partajarea documentelor online.

- **Serverul MCP (punctul final Model Context Protocol)**: Fiecare configurare NLWeb funcționează și ca **server MCP**. Aceasta înseamnă că poate **partaja instrumente (precum o metodă „ask”) și date** cu alte sisteme AI. În practică, astfel conținutul și funcționalitățile site-ului web pot fi utilizate de agenți AI, permițând site-ului să devină parte a unui „ecosistem de agenți” mai larg.

- **Modele de embedding**: Aceste modele sunt utilizate pentru a **converti conținutul site-ului web în reprezentări numerice numite vectori** (embeddinguri). Acești vectori surprind semnificația într-un mod pe care calculatoarele îl pot compara și căuta. Ei sunt stocați într-o bază de date specială, iar utilizatorii pot alege modelul de embedding pe care doresc să îl folosească.

- **Baza de date vectorială (mecanism de regăsire)**: Această bază de date **stochează embeddingurile conținutului site-ului web**. Când cineva pune o întrebare, NLWeb verifică baza de date vectorială pentru a găsi rapid cele mai relevante informații. Aceasta oferă o listă rapidă de răspunsuri posibile, ordonate în funcție de similaritate. NLWeb funcționează cu diferite sisteme de stocare vectorială, precum Qdrant, Snowflake, Milvus, Azure AI Search și Elasticsearch.

### NLWeb printr-un exemplu

![NLWeb](../../../translated_images/ro/nlweb-diagram.c1e2390b310e5fe4.webp)

Să revenim la site-ul nostru de rezervări pentru călătorii, dar de data aceasta acesta este bazat pe NLWeb.

1. **Ingerarea datelor**: Cataloagele de produse existente ale site-ului de călătorii (de exemplu, liste de zboruri, descrieri de hoteluri, pachete turistice) sunt formatate folosind Schema.org sau încărcate prin fluxuri RSS. Instrumentele NLWeb ingerează aceste date structurate, creează embeddinguri și le stochează într-o bază de date vectorială locală sau la distanță.

2. **Interogare în limbaj natural (utilizator)**: Un utilizator accesează site-ul și, în loc să navigheze prin meniuri, scrie într-o interfață de chat: „Găsește-mi un hotel potrivit pentru familii, în Honolulu, cu piscină, pentru săptămâna viitoare”.

3. **Procesarea NLWeb**: Aplicația NLWeb primește această interogare. O trimite unui LLM pentru interpretare și, în același timp, caută în baza sa de date vectorială anunțuri relevante de hoteluri.

4. **Rezultate exacte**: LLM-ul ajută la interpretarea rezultatelor căutării din baza de date, identifică cele mai potrivite opțiuni pe baza criteriilor „potrivit pentru familii”, „piscină” și „Honolulu”, apoi formulează un răspuns în limbaj natural. Important este că răspunsul face referire la hoteluri reale din catalogul site-ului, evitând informațiile inventate.

5. **Interacțiunea cu agentul AI**: Deoarece NLWeb funcționează ca server MCP, un agent de călătorii AI extern s-ar putea conecta și la instanța NLWeb a acestui site. Agentul AI ar putea apoi utiliza metoda MCP `ask` pentru a interoga direct site-ul: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instanța NLWeb ar procesa solicitarea, folosind baza sa de date cu informații despre restaurante (dacă a fost încărcată), și ar returna un răspuns JSON structurat.

### Mai aveți întrebări despre MCP/A2A/NLWeb?

Alăturați-vă [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultații și a primi răspunsuri la întrebările despre agenții AI.

## Resurse

- [MCP pentru începători](https://aka.ms/mcp-for-beginners)  
- [Instrumente MCP pentru Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrarea la MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Depozitul NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Lecția anterioară

[Agenți AI în producție](../10-ai-agents-production/README.md)

## Lecția următoare

[Ingineria contextului pentru agenți AI](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->