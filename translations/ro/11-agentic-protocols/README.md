# Utilizarea protocoalelor agentice (MCP, A2A și NLWeb)

[![Protocoale agentice](../../../translated_images/ro/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

Pe măsură ce crește utilizarea agenților AI, crește și nevoia de protocoale care să asigure standardizarea și securitatea și să susțină inovația deschisă. În această lecție, vom aborda 3 protocoale care încearcă să răspundă acestei nevoi - Model Context Protocol (MCP), Agent to Agent (A2A) și Natural Language Web (NLWeb).

## Introducere

În această lecție, vom aborda:

• Cum **MCP** le permite agenților AI să acceseze instrumente și date externe pentru a îndeplini sarcinile utilizatorilor.

• Cum **A2A** permite comunicarea și colaborarea între diferiți agenți AI.

• Cum **NLWeb** aduce interfețe în limbaj natural pe orice site web, permițând agenților AI să descopere și să interacționeze cu conținutul.

## Obiective de învățare

• **Identificați** scopul de bază și avantajele MCP, A2A și NLWeb în contextul agenților AI.

• **Explicați** modul în care fiecare protocol facilitează comunicarea și interacțiunea dintre LLM-uri, instrumente și alți agenți.

• **Recunoașteți** rolurile distincte pe care le are fiecare protocol în construirea unor sisteme agentice complexe.

## Model Context Protocol

Protocolul **Model Context Protocol (MCP)** este un standard deschis care oferă o modalitate standardizată prin care aplicațiile pot furniza context și instrumente LLM-urilor. Astfel, se creează un „adaptor universal” pentru diferite surse de date și instrumente, la care agenții AI se pot conecta într-un mod consecvent.

Să analizăm componentele MCP, avantajele față de utilizarea directă a API-urilor și un exemplu de utilizare a unui server MCP de către agenții AI.

### Componentele de bază ale MCP

MCP funcționează pe baza unei **arhitecturi client-server** iar componentele de bază sunt:

• **Gazdele** sunt aplicații LLM (de exemplu, un editor de cod precum VSCode,) care inițiază conexiunile la un server MCP.

• **Clienții** sunt componente din cadrul aplicației gazdă care mențin conexiuni individuale cu serverele.

• **Serverele** sunt programe ușoare care expun anumite capabilități.

Protocolul include trei primitive de bază, reprezentând capabilitățile unui server MCP:

• **Instrumente**: Acestea sunt acțiuni sau funcții distincte pe care un agent AI le poate apela pentru a efectua o acțiune. De exemplu, un serviciu meteo poate expune un instrument „get weather”, iar un server de comerț electronic poate expune un instrument „purchase product”. Serverele MCP anunță numele, descrierea și schema de intrare/și de ieșire pentru fiecare instrument în lista capabilităților lor.

• **Resurse**: Acestea sunt elemente de date sau documente doar pentru citire pe care le poate furniza un server MCP, iar clienții le pot prelua la cerere. Printre exemple se numără conținutul fișierelor, înregistrările din bazele de date sau fișierele jurnal. Resursele pot fi text (precum codul sau JSON) sau binare, (precum imaginile sau fișierele PDF).

• **Solicitări**: Acestea sunt șabloane predefinite care oferă sugestii de solicitări și permit fluxuri de lucru mai complexe.

### Avantajele MCP

MCP oferă avantaje semnificative pentru agenții AI:

• **Descoperirea dinamică a instrumentelor**: Agenții pot primi dinamic de la un server o listă a instrumentelor disponibile, împreună cu descrieri ale funcțiilor acestora. Spre deosebire de API-urile tradiționale, care necesită adesea integrare programată static, astfel încât orice modificare a API-ului impune actualizări de cod, MCP oferă o abordare de tipul „integrează o singură dată”, sporind adaptabilitatea.

• **Interoperabilitate între LLM-uri**: MCP funcționează cu diferite LLM-uri, oferind flexibilitatea de a schimba modelele de bază pentru a evalua care oferă performanțe mai bune.

• **Securitate standardizată**: MCP include o metodă standard de autentificare, simplificând scalarea atunci când se adaugă accesul la servere MCP suplimentare. Aceasta este mai simplă decât gestionarea unor chei și tipuri de autentificare diferite pentru diverse API-uri tradiționale.

### Exemplu MCP

![Diagramă MCP](../../../translated_images/ro/mcp-diagram.e4ca1cbd551444a1.webp)

Imaginați-vă că un utilizator dorește să rezerve un zbor folosind un asistent AI bazat pe MCP.

1. **Conectare**: Asistentul AI (clientul MCP) se conectează la un server MCP furnizat de o companie aeriană.

2. **Descoperirea instrumentelor**: Clientul întreabă serverul MCP al companiei aeriene: „Ce instrumente aveți disponibile?” Serverul răspunde cu instrumente precum „search flights” și „book flights”.

3. **Apelarea unui instrument**: Apoi îi ceri asistentului AI: „Te rog să cauți un zbor din Portland către Honolulu”. Folosind LLM-ul său, asistentul AI identifică faptul că trebuie să apeleze instrumentul „search flights” și îi transmite parametrii relevanți (originea, destinația) serverului MCP.

4. **Executare și răspuns**: Serverul MCP, acționând ca un wrapper, efectuează apelul propriu-zis către API-ul intern de rezervări al companiei aeriene. Apoi primește informațiile despre zbor (de exemplu, date JSON) și le trimite asistentului AI.

5. **Interacțiune ulterioară**: Asistentul AI prezintă opțiunile de zbor. După ce selectezi un zbor, asistentul poate apela instrumentul „book flight” de pe același server MCP, finalizând rezervarea.

## Protocol agent-la-agent (A2A)

În timp ce MCP se concentrează pe conectarea LLM-urilor la instrumente, protocolul **Agent-to-Agent (A2A) duce lucrurile** mai departe, permițând comunicarea și colaborarea între diferiți agenți AI. A2A conectează agenți AI din organizații, medii și infrastructuri tehnologice diferite pentru a îndeplini o sarcină comună.

Vom analiza componentele și avantajele A2A, precum și un exemplu de aplicare în aplicația noastră de călătorii.

Caietul [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) transmite mesaje între agenți într-un singur proces Python. Acesta folosește [configurația standard a cursului](../00-course-setup/README.md), nu un client sau server A2A.

Pentru a vă conecta la un agent A2A la distanță, instalați [cerințele opționale A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) în același mediu. Din rădăcina depozitului, executați `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Aceasta instalează adaptorul preview `agent-framework-a2a` al Microsoft și biblioteca de protocol `a2a-sdk` compatibilă. Consultați [Conectarea la un agent A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) pentru un exemplu de client.

### Componentele de bază A2A

A2A se concentrează pe facilitarea comunicării dintre agenți și pe colaborarea lor pentru a îndeplini o sub-sarcină a utilizatorului. Fiecare componentă a protocolului contribuie la acest lucru:

#### Fișa agentului

Similar modului în care un server MCP partajează o listă de instrumente, o fișă a agentului conține:
- Numele agentului.
- O **descriere a sarcinilor generale** pe care le îndeplinește.
- O **listă de competențe specifice** cu descrieri care îi ajută pe ceilalți agenți (sau chiar pe utilizatorii umani) să înțeleagă când și de ce ar putea dori să apeleze agentul respectiv.
- Adresa URL **curentă a punctului final** al agentului
- Versiunea **și** capabilitățile **agentului, precum răspunsurile în flux și notificările push.** ale agentului.

#### Executorul agentului

Executorul agentului este responsabil de **transmiterea contextului conversației utilizatorului către agentul la distanță;**, agentul la distanță are nevoie de acesta pentru a înțelege sarcina care trebuie îndeplinită. Într-un server A2A, un agent își folosește propriul model lingvistic de mari dimensiuni (LLM-ul) pentru a analiza solicitările primite și a executa sarcini folosind propriile instrumente interne.

#### Artefact

După ce un agent la distanță finalizează sarcina solicitată, rezultatul muncii sale este creat sub forma unui artefact. Un artefact **conține rezultatul muncii agentului,**, o **descriere a ceea ce a fost realizat**, și **contextul textual** transmis prin protocol. După trimiterea artefactului, conexiunea cu agentul la distanță este închisă până când este din nou necesară.

#### Coada de evenimente

Această componentă este utilizată pentru **gestionarea actualizărilor și transmiterea mesajelor.**. Este deosebit de importantă în sistemele agentice de producție, pentru a împiedica închiderea conexiunii dintre agenți înainte de finalizarea unei sarcini, mai ales când îndeplinirea acesteia poate dura mult timp.

### Avantajele A2A

• **Colaborare îmbunătățită**: Permite agenților de la furnizori și platforme diferite să interacționeze, să partajeze context și să colaboreze, facilitând automatizarea fără întreruperi între sisteme care în mod tradițional nu sunt conectate.

• **Flexibilitate în alegerea modelelor**: Fiecare agent A2A poate decide ce LLM folosește pentru a răspunde solicitărilor, permițând optimizarea sau ajustarea fină a modelelor pentru fiecare agent, spre deosebire de o singură conexiune LLM în unele scenarii MCP.

• **Autentificare integrată**: Autentificarea este integrată direct în protocolul A2A, oferind un cadru solid de securitate pentru interacțiunile dintre agenți.

### Exemplu A2A

![Diagramă A2A](../../../translated_images/ro/A2A-Diagram.8666928d648acc26.webp)

Să dezvoltăm scenariul nostru de rezervare a unei călătorii, de data aceasta folosind A2A.

1. **Solicitarea utilizatorului către mai mulți agenți**: Un utilizator interacționează cu un client A2A „Travel Agent”/un agent, de exemplu spunând: „Te rog să rezervi o călătorie completă la Honolulu pentru săptămâna viitoare, cu zboruri, hotel și mașină închiriată”.

2. **Orchestrarea de către Travel Agent**: Travel Agent primește această solicitare complexă. Își folosește LLM-ul pentru a analiza sarcina și a stabili că trebuie să interacționeze cu alți agenți specializați.

3. **Comunicarea între agenți**: Apoi, Travel Agent folosește protocolul A2A pentru a se conecta la agenți din aval, precum „Airline Agent”, „Hotel Agent” și „Car Rental Agent”, creați de companii diferite.

4. **Executarea sarcinilor delegate**: Travel Agent trimite sarcini specifice acestor agenți specializați, (de exemplu, „Găsește zboruri către Honolulu”, „Rezervă un hotel”, „Închiriază o mașină”). Fiecare dintre acești agenți specializați, care își rulează propriile LLM-uri și își utilizează propriile instrumente, (care ar putea fi chiar servere MCP,)își îndeplinește partea specifică din procesul de rezervare.

5. **Răspuns consolidat**: După ce toți agenții din aval își finalizează sarcinile, Travel Agent compilează rezultatele (detaliile zborurilor, confirmarea hotelului și rezervarea mașinii) și îi trimite utilizatorului un răspuns complet, în stil conversațional.

## Web în limbaj natural (NLWeb)

De multă vreme, site-urile web sunt principala modalitate prin care utilizatorii accesează informații și date de pe internet.

Să analizăm componentele și avantajele NLWeb, precum și un exemplu de funcționare a NLWeb folosind aplicația noastră de călătorii.

### Componentele NLWeb

- **Aplicația NLWeb (Codul serviciului de bază)**: Sistemul care procesează întrebările în limbaj natural. Acesta conectează diferitele părți ale platformei pentru a genera răspunsuri. Îl puteți considera **motorul care pune în funcțiune caracteristicile de limbaj natural** ale unui site web.

- **Protocolul NLWeb**: Acesta este un **set de reguli de bază pentru interacțiunea în limbaj natural** cu un site web. Returnează răspunsuri în format JSON, (adesea folosind Schema.org). Scopul său este să creeze o bază simplă pentru „webul AI”, așa cum HTML a făcut posibilă partajarea documentelor online.

- **Server MCP (Punct final Model Context Protocol)**: Fiecare configurație NLWeb funcționează și ca un **server MCP.**. Asta înseamnă că poate **partaja instrumente, (precum o metodă „ask”,) și date** cu alte sisteme AI. În practică, acest lucru face ca conținutul și funcționalitățile site-ului web să poată fi folosite de agenții AI, permițând site-ului să devină parte a unui „ecosistem de agenți” mai larg.

- **Modele de embedding**: Aceste modele sunt folosite pentru a **converti conținutul site-ului web în reprezentări numerice numite vectori,** (adică embeddings.)Acești vectori surprind sensul într-un mod care le permite computerelor să compare și să caute. Sunt stocați într-o bază de date specială, iar utilizatorii pot alege ce model de embedding doresc să folosească.

- **Bază de date vectorială (Mecanism de regăsire)**: Această bază de date **stochează embeddings-urile conținutului site-ului web.**. Când cineva pune o întrebare, NLWeb verifică baza de date vectorială pentru a găsi rapid cele mai relevante informații. Oferă o listă rapidă de răspunsuri posibile, ordonate după similaritate. NLWeb funcționează cu diferite sisteme de stocare vectorială, precum Qdrant, Snowflake, Milvus, Azure AI Search și Elasticsearch.

### NLWeb printr-un exemplu

![NLWeb](../../../translated_images/ro/nlweb-diagram.c1e2390b310e5fe4.webp)

Să revenim la site-ul nostru de rezervări de călătorii, de data aceasta bazat pe NLWeb.

1. **Ingestia datelor**: Cataloagele de produse existente ale site-ului de călătorii, (de exemplu, liste de zboruri, descrieri de hoteluri și pachete turistice,) sunt formatate folosind Schema.org sau încărcate prin fluxuri RSS. Instrumentele NLWeb ingerează aceste date structurate, creează embeddings și le stochează într-o bază de date vectorială locală sau la distanță.

2. **Interogare în limbaj natural (Utilizator uman)**: Un utilizator accesează site-ul web și, în loc să navigheze prin meniuri, scrie într-o interfață de chat: „Găsește-mi un hotel potrivit pentru familii, în Honolulu, cu piscină, pentru săptămâna viitoare”.

3. **Procesarea de către NLWeb**: Aplicația NLWeb primește această interogare. O trimite unui LLM pentru interpretare și, simultan, caută în baza de date vectorială listări relevante de hoteluri.

4. **Rezultate precise**: LLM-ul ajută la interpretarea rezultatelor căutării din baza de date, identifică cele mai bune potriviri pe baza criteriilor „potrivit pentru familii”, „piscină” și „Honolulu”, apoi formulează un răspuns în limbaj natural. Este esențial că răspunsul face referire la hoteluri reale din catalogul site-ului, evitând informațiile inventate.

5. **Interacțiunea cu agenții AI**: Deoarece NLWeb funcționează ca server MCP, un agent AI extern de călătorii s-ar putea conecta și la această instanță NLWeb a site-ului. Agentul AI ar putea apoi să folosească `ask` metoda MCP pentru a interoga direct site-ul: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instanța NLWeb ar procesa solicitarea, utilizând baza sa de date cu informații despre restaurante, (dacă acestea au fost încărcate,)și ar returna un răspuns JSON structurat.

### Mai aveți întrebări despre MCP,/A2A/sau NLWeb?

Alăturați-vă [serverului Microsoft Foundry de pe Discord](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la orele de consultanță și a primi răspunsuri la întrebările despre agenții AI.

## Resurse

- [MCP pentru începători](https://aka.ms/mcp-for-beginners)  
- [Instrumente MCP pentru Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrarea la MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repozitoriul NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Lecția anterioară

[Agenți AI în producție](../10-ai-agents-production/README.md)

## Lecția următoare

[Ingineria contextului pentru agenții AI](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->