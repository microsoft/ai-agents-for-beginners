[![Agentic RAG](../../../translated_images/ro/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Agentic RAG

Această lecție oferă o prezentare cuprinzătoare a Generării augmentate cu recuperare agentică (Agentic RAG), o paradigmă emergentă de inteligență artificială în care modelele lingvistice mari (LLM-uri) își planifică în mod autonom următorii pași, extrăgând totodată informații din surse externe. Spre deosebire de tiparele statice de recuperare urmată de citire, Agentic RAG implică apeluri iterative către LLM, intercalate cu apeluri de instrumente sau funcții și rezultate structurate. Sistemul evaluează rezultatele, rafinează interogările, apelează instrumente suplimentare dacă este necesar și continuă acest ciclu până când obține o soluție satisfăcătoare.

## Introducere

Pentru [notebookul Python](./code_samples/05-python-agent-framework.ipynb), parcurgeți pașii de [configurare a notebookului Foundry](../00-course-setup/README.md#verify-your-setup). Baza sa de cunoștințe este în memorie: nu este necesar niciun serviciu Azure AI Search, index sau cheie.

În această lecție vom aborda

- **Înțelegerea Agentic RAG:**  Aflați despre paradigma emergentă în inteligența artificială, în care modelele lingvistice mari (LLM-uri) își planifică în mod autonom următorii pași, extrăgând informații din surse de date externe.
- **Înțelegerea abordării iterative de tip creator-verificator:** Înțelegeți bucla de apeluri iterative către LLM, intercalate cu apeluri de instrumente sau funcții și rezultate structurate, concepută pentru a îmbunătăți corectitudinea și a gestiona interogările formate incorect.
- **Explorarea aplicațiilor practice:** Identificați scenariile în care Agentic RAG excelează, precum mediile în care corectitudinea este prioritară, interacțiunile complexe cu bazele de date și fluxurile de lucru extinse.

## Obiective de învățare

După finalizarea acestei lecții, veți ști cum să/înțelegeți:

- **Înțelegerea Agentic RAG:** Aflați despre paradigma emergentă în inteligența artificială, în care modelele lingvistice mari (LLM-uri) își planifică în mod autonom următorii pași, extrăgând informații din surse de date externe.
- **Abordarea iterativă de tip creator-verificator:** Înțelegeți conceptul unei bucle de apeluri iterative către LLM, intercalate cu apeluri de instrumente sau funcții și rezultate structurate, concepută pentru a îmbunătăți corectitudinea și a gestiona interogările formate incorect.
- **Asumarea procesului de raționare:** Înțelegeți capacitatea sistemului de a-și asuma propriul proces de raționare și de a lua decizii privind abordarea problemelor, fără a se baza pe trasee predefinite.
- **Flux de lucru:** Înțelegeți cum un model agentic decide în mod independent să recupereze rapoarte despre tendințele pieței, să identifice date despre concurenți, să coreleze indicatorii interni de vânzări, să sintetizeze constatările și să evalueze strategia.
- **Bucle iterative, integrarea instrumentelor și memorie:** Aflați despre dependența sistemului de un tipar de interacțiune în buclă, care menține starea și memoria pe parcursul etapelor pentru a evita buclele repetitive și a lua decizii în cunoștință de cauză.
- **Gestionarea modurilor de eșec și autocorectarea:** Explorați mecanismele robuste de autocorectare ale sistemului, inclusiv iterarea și reluarea interogărilor, utilizarea instrumentelor de diagnosticare și recurgerea la supraveghere umană.
- **Limitele autonomiei:** Înțelegeți limitele Agentic RAG, concentrându-vă pe autonomia specifică domeniului, dependența de infrastructură și respectarea măsurilor de protecție.
- **Cazuri practice de utilizare și valoare:** Identificați scenariile în care Agentic RAG excelează, precum mediile în care corectitudinea este prioritară, interacțiunile complexe cu bazele de date și fluxurile de lucru extinse.
- **Guvernanță, transparență și încredere:** Aflați despre importanța guvernanței și a transparenței, inclusiv raționamentul explicabil, controlul prejudecăților și supravegherea umană.

## Ce este Agentic RAG?

Generarea augmentată cu recuperare agentică (Agentic RAG) este o paradigmă emergentă de inteligență artificială în care modelele lingvistice mari (LLM-uri) își planifică în mod autonom următorii pași, extrăgând totodată informații din surse externe. Spre deosebire de tiparele statice de recuperare urmată de citire, Agentic RAG implică apeluri iterative către LLM, intercalate cu apeluri de instrumente sau funcții și rezultate structurate. Sistemul evaluează rezultatele, rafinează interogările, apelează instrumente suplimentare dacă este necesar și continuă acest ciclu până când obține o soluție satisfăcătoare. Această abordare iterativă de tip „creator-verificator” îmbunătățește corectitudinea, gestionează interogările formate incorect și asigură rezultate de înaltă calitate.

Sistemul își asumă activ propriul proces de raționare, rescriind interogările care au eșuat, alegând metode diferite de recuperare și integrând mai multe instrumente — precum căutarea vectorială în Azure AI Search, baze de date SQL sau API-uri personalizate — înainte de a-și finaliza răspunsul. Trăsătura distinctivă a unui sistem agentic este capacitatea sa de a-și asuma propriul proces de raționare. Implementările RAG tradiționale se bazează pe trasee predefinite, însă un sistem agentic determină în mod autonom succesiunea pașilor în funcție de calitatea informațiilor găsite.

## Definirea generării augmentate cu recuperare agentică (Agentic RAG)

Generarea augmentată cu recuperare agentică (Agentic RAG) este o paradigmă emergentă în dezvoltarea inteligenței artificiale, în care LLM-urile nu doar extrag informații din surse de date externe, ci își planifică și în mod autonom următorii pași. Spre deosebire de tiparele statice de recuperare urmată de citire sau de secvențele de solicitări scrise cu atenție, Agentic RAG implică o buclă de apeluri iterative către LLM, intercalate cu apeluri de instrumente sau funcții și rezultate structurate. La fiecare pas, sistemul evaluează rezultatele obținute, decide dacă să-și rafineze interogările, apelează instrumente suplimentare dacă este necesar și continuă acest ciclu până când ajunge la o soluție satisfăcătoare.

Această abordare iterativă de tip „creator-verificator” este concepută pentru a îmbunătăți corectitudinea, a gestiona interogările formate incorect adresate bazelor de date structurate (de exemplu, NL2SQL)și a asigura rezultate echilibrate și de înaltă calitate. În loc să se bazeze exclusiv pe lanțuri de solicitări proiectate cu atenție, sistemul își asumă activ propriul proces de raționare. Poate rescrie interogările care eșuează, poate alege metode diferite de recuperare și poate integra mai multe instrumente — precum căutarea vectorială în Azure AI Search, baze de date SQL sau API-uri personalizate — înainte de a-și finaliza răspunsul. Astfel, nu mai este nevoie de cadre de orchestrare excesiv de complexe. În schimb, o buclă relativ simplă de tipul „apel LLM → utilizare instrument → apel LLM → …” poate produce rezultate sofisticate și bine fundamentate.

![Bucla de bază Agentic RAG](../../../translated_images/ro/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Asumarea procesului de raționare

Trăsătura distinctivă care face ca un sistem să fie „agentic” este capacitatea sa de a-și asuma propriul proces de raționare. Implementările RAG tradiționale depind adesea de oameni care definesc în prealabil un traseu pentru model: un lanț de raționament care stabilește ce trebuie recuperat și când.
Însă, atunci când un sistem este cu adevărat agentic, acesta decide intern cum să abordeze problema. Nu doar execută un script, ci determină în mod autonom succesiunea pașilor, în funcție de calitatea informațiilor pe care le găsește.
De exemplu, dacă i se cere să creeze o strategie de lansare a unui produs, nu se bazează exclusiv pe o solicitare care descrie în detaliu întregul flux de cercetare și luare a deciziilor. În schimb, modelul agentic decide în mod independent să:

1. Recupereze rapoarte actuale despre tendințele pieței folosind Bing Web Grounding
2. Identifice date relevante despre concurenți folosind Azure AI Search.
3.	Coreleze indicatorii istorici interni de vânzări folosind Azure SQL Database.
4. Sintetizeze constatările într-o strategie coerentă, orchestrată prin Azure OpenAI Service.
5.	Evalueze strategia pentru a identifica lacune sau neconcordanțe și să inițieze o nouă rundă de recuperare dacă este necesar.
Toți acești pași — rafinarea interogărilor, alegerea surselor și iterarea până când modelul este „mulțumit” de răspuns — sunt deciși de model, nu predefiniți de un om.

## Bucle iterative, integrarea instrumentelor și memorie

![Arhitectura integrării instrumentelor](../../../translated_images/ro/tool-integration.0f569710b5c17c10.webp)

Un sistem agentic se bazează pe un tipar de interacțiune în buclă:

- **Apel inițial:** Obiectivul utilizatorului (adică solicitarea utilizatorului) este transmis LLM-ului.
- **Apelarea unui instrument:** Dacă modelul identifică informații lipsă sau instrucțiuni ambigue, selectează un instrument sau o metodă de recuperare — precum o interogare către o bază de date vectorială (de exemplu, căutarea hibridă Azure AI Search în date private) sau un apel SQL structurat — pentru a obține mai mult context.
- **Evaluare și rafinare:** După examinarea datelor returnate, modelul decide dacă informațiile sunt suficiente. Dacă nu sunt, rafinează interogarea, încearcă un alt instrument sau își ajustează abordarea.
- **Repetare până la obținerea unui rezultat satisfăcător:** Acest ciclu continuă până când modelul stabilește că dispune de suficientă claritate și de dovezi pentru a oferi un răspuns final, bine argumentat.
- **Memorie și stare:** Deoarece sistemul păstrează starea și memoria de la o etapă la alta, își poate aminti încercările anterioare și rezultatele acestora, evitând buclele repetitive și luând decizii mai bine fundamentate pe măsură ce avansează.

În timp, acest lucru creează impresia unei înțelegeri în continuă evoluție, permițând modelului să gestioneze sarcini complexe, cu mai mulți pași, fără a necesita intervenția constantă a unei persoane sau reformularea solicitării.

## Gestionarea modurilor de eșec și autocorectarea

Autonomia Agentic RAG include și mecanisme robuste de autocorectare. Atunci când sistemul ajunge într-un impas — de exemplu, recuperează documente irelevante sau întâlnește interogări formate incorect — poate:

- **Să itereze și să repete interogarea:** În loc să returneze răspunsuri cu valoare redusă, modelul încearcă noi strategii de căutare, rescrie interogările către baze de date sau examinează seturi alternative de date.
- **Să utilizeze instrumente de diagnosticare:** Sistemul poate apela funcții suplimentare concepute pentru a-l ajuta să depisteze probleme în pașii de raționare sau să confirme corectitudinea datelor recuperate. Instrumente precum Azure AI Tracing vor fi importante pentru a permite observabilitatea și monitorizarea robuste.
- **Să recurgă la supraveghere umană:** În situații cu risc ridicat sau în cazuri de eșec repetat, modelul poate semnala incertitudinea și poate solicita îndrumare umană. După ce persoana oferă feedback corectiv, modelul poate integra această lecție pe viitor.

Această abordare iterativă și dinamică permite modelului să se îmbunătățească în mod continuu, asigurându-se că nu este doar un sistem cu o singură încercare, ci unul care învață din greșelile făcute în cadrul unei sesiuni.

![Mecanism de autocorectare](../../../translated_images/ro/self-correction.da87f3783b7f174b.webp)

## Limitele autonomiei

În ciuda autonomiei de care dispune în cadrul unei sarcini, Agentic RAG nu este echivalent cu inteligența artificială generală. Capacitățile sale „agentice” sunt limitate la instrumentele, sursele de date și politicile oferite de dezvoltatorii umani. Nu își poate inventa propriile instrumente și nici nu poate depăși limitele domeniului stabilite. În schimb, excelează la orchestrarea dinamică a resurselor disponibile.
Printre diferențele esențiale față de formele mai avansate de inteligență artificială se numără:

1. **Autonomie specifică domeniului:** Sistemele Agentic RAG se concentrează pe atingerea obiectivelor definite de utilizator într-un domeniu cunoscut, folosind strategii precum rescrierea interogărilor sau selectarea instrumentelor pentru a îmbunătăți rezultatele.
2. **Dependent de infrastructură:** Capacitățile sistemului depind de instrumentele și datele integrate de dezvoltatori. Fără intervenție umană, acesta nu poate depăși aceste limite.
3. **Respectarea măsurilor de protecție:** Ghidurile etice, regulile de conformitate și politicile de afaceri rămân foarte importante. Libertatea agentului este întotdeauna limitată de măsurile de siguranță și de mecanismele de supraveghere (sperăm?)

## Cazuri practice de utilizare și valoare

Agentic RAG excelează în scenariile care necesită rafinare iterativă și precizie:

1. **Medii în care corectitudinea este prioritară:** În verificările de conformitate, analizele de reglementare sau cercetarea juridică, modelul agentic poate verifica în mod repetat faptele, consulta mai multe surse și rescrie interogările până când produce un răspuns verificat în detaliu.
2. **Interacțiuni complexe cu bazele de date:** Atunci când lucrează cu date structurate, unde interogările pot eșua frecvent sau pot necesita ajustări, sistemul își poate rafina autonom interogările folosind Azure SQL sau Microsoft Fabric OneLake, asigurându-se că rezultatele finale corespund intenției utilizatorului.
3. **Fluxuri de lucru extinse:** Sesiunile de durată mai mare pot evolua pe măsură ce apar informații noi. Agentic RAG poate integra continuu date noi și își poate schimba strategiile pe măsură ce află mai multe despre domeniul problemei.

## Guvernanță, transparență și încredere

Pe măsură ce aceste sisteme devin mai autonome în raționare, guvernanța și transparența sunt esențiale:

- **Raționament explicabil:** Modelul poate furniza o pistă de audit cu interogările efectuate, sursele consultate și pașii de raționare parcurși pentru a ajunge la concluzie. Instrumente precum Azure AI Content Safety și Azure AI Tracing / GenAIOps pot contribui la menținerea transparenței și la reducerea riscurilor.
- **Controlul prejudecăților și recuperarea echilibrată:** Dezvoltatorii pot ajusta strategiile de recuperare pentru a se asigura că sunt luate în considerare surse de date echilibrate și reprezentative și pot audita periodic rezultatele pentru a detecta prejudecăți sau tipare distorsionate, folosind modele personalizate pentru organizațiile avansate de știința datelor care utilizează Azure Machine Learning.
- **Supraveghere umană și conformitate:** Pentru sarcinile sensibile, verificarea umană rămâne esențială. Agentic RAG nu înlocuiește judecata umană în deciziile cu miză mare, ci o completează, oferind opțiuni verificate mai riguros.

Este esențial să existe instrumente care oferă o evidență clară a acțiunilor. Fără acestea, depanarea unui proces cu mai mulți pași poate fi foarte dificilă. Consultați următorul exemplu de la Literal AI (compania din spatele Chainlit) pentru o execuție a agentului:

![Exemplu de execuție a agentului](../../../translated_images/ro/AgentRunExample.471a94bc40cbdc0c.webp)

## Concluzie

Agentic RAG reprezintă o evoluție firească a modului în care sistemele de inteligență artificială gestionează sarcini complexe, care implică volume mari de date. Adoptând un tipar de interacțiune în buclă, selectând autonom instrumente și rafinând interogările până la obținerea unui rezultat de înaltă calitate, sistemul depășește executarea statică a solicitărilor și devine un factor de decizie mai adaptabil și mai conștient de context. Deși rămân limitate de infrastructurile și regulile etice definite de oameni, aceste capacități agentice permit interacțiuni cu inteligența artificială mai bogate, mai dinamice și, în cele din urmă, mai utile atât pentru întreprinderi, cât și pentru utilizatorii finali.

### Aveți mai multe întrebări despre Agentic RAG?

Alăturați-vă [serverului Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările despre agenții de inteligență artificială.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementarea generării augmentate cu recuperare (RAG) cu Azure OpenAI Service: Aflați cum să vă utilizați propriile date cu Azure OpenAI Service. Acest modul Microsoft Learn oferă un ghid cuprinzător despre implementarea RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluare și observabilitate în Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Ce este Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Ghid complet pentru generarea augmentată cu recuperare bazată pe agenți – Știri din domeniul generării RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG agentic: îmbunătățește-ți semnificativ RAG-ul prin reformularea interogărilor și interogarea automată! Colecția de rețete AI open-source de la Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Adăugarea straturilor agentice la RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Viitorul asistenților de cunoaștere: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Cum să construiești sisteme RAG agentice</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Folosirea Microsoft Foundry Agent Service pentru a-ți scala agenții AI</a>

### Articole academice

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: rafinare iterativă cu feedback propriu</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: agenți lingvistici cu învățare prin consolidare verbală</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: modelele lingvistice mari se pot autocorecta prin evaluare interactivă cu instrumente</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Generarea augmentată prin regăsire agentică: o analiză a RAG-ului agentic</a>

## Testarea rapidă a acestui agent (Opțional)

După ce înveți să implementezi agenți în [Lecția 16](../16-deploying-scalable-agents/README.md), poți testa rapid agentul acestei lecții `TravelRAGAgent` — verificând dacă răspunsurile sale rămân ancorate în baza de cunoștințe — cu [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Vezi [`tests/README.md`](../tests/README.md) pentru a afla cum să-l rulezi.

## Lecția anterioară

[Model de proiectare pentru utilizarea instrumentelor](../04-tool-use/README.md)

## Lecția următoare

[Construirea unor agenți AI de încredere](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->