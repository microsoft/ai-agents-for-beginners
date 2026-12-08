[![Agentic RAG](../../../translated_images/ro/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Agentic RAG

Această lecție oferă o prezentare cuprinzătoare a Generării augmentate prin recuperare agentică (Agentic RAG), o paradigmă emergentă de inteligență artificială în care modelele lingvistice mari (LLM-uri) își planifică autonom următorii pași în timp ce extrag informații din surse externe. Spre deosebire de tiparele statice de recuperare urmată de citire, Agentic RAG implică apeluri iterative către LLM, întrerupte de apeluri de instrumente sau funcții și de rezultate structurate. Sistemul evaluează rezultatele, rafinează interogările, apelează instrumente suplimentare dacă este necesar și continuă acest ciclu până când obține o soluție satisfăcătoare.

## Introducere

Pentru [notebookul Python](./code_samples/05-python-agent-framework.ipynb), completați [configurarea notebookului Foundry](../00-course-setup/README.md#verify-your-setup). Baza sa de cunoștințe este în memorie: nu este necesar niciun serviciu, index sau cheie Azure AI Search.

Această lecție va aborda

- **Înțelegerea Agentic RAG:** Aflați despre paradigma emergentă din inteligența artificială în care modelele lingvistice mari (LLM-uri) își planifică autonom următorii pași în timp ce extrag informații din surse de date externe.
- **Înțelegerea stilului iterativ maker-checker:** Înțelegeți bucla de apeluri iterative către LLM, întrerupte de apeluri de instrumente sau funcții și de rezultate structurate, concepute pentru a îmbunătăți corectitudinea și a gestiona interogările incorecte.
- **Explorarea aplicațiilor practice:** Identificați scenarii în care Agentic RAG excelează, precum mediile în care corectitudinea este prioritară, interacțiunile complexe cu bazele de date și fluxurile de lucru extinse.

## Obiective de învățare

După finalizarea acestei lecții, veți ști cum să/veți înțelege:

- **Înțelegerea Agentic RAG:** Aflați despre paradigma emergentă din inteligența artificială în care modelele lingvistice mari (LLM-uri) își planifică autonom următorii pași în timp ce extrag informații din surse de date externe.
- **Stilul iterativ maker-checker:** Înțelegeți conceptul unei bucle de apeluri iterative către LLM, întrerupte de apeluri de instrumente sau funcții și de rezultate structurate, concepute pentru a îmbunătăți corectitudinea și a gestiona interogările incorecte.
- **Asumarea procesului de raționament:** Înțelegeți capacitatea sistemului de a-și asuma propriul proces de raționament, luând decizii despre modul de abordare a problemelor fără a se baza pe trasee predefinite.
- **Flux de lucru:** Înțelegeți cum un model agentic decide în mod independent să recupereze rapoarte despre tendințele pieței, să identifice date despre concurenți, să coreleze indicatorii interni de vânzări, să sintetizeze constatările și să evalueze strategia.
- **Bucle iterative, integrarea instrumentelor și memoria:** Aflați despre dependența sistemului de un tipar de interacțiune în buclă, care menține starea și memoria de-a lungul pașilor pentru a evita buclele repetitive și a lua decizii în cunoștință de cauză.
- **Gestionarea modurilor de eșec și autocorectarea:** Explorați mecanismele robuste de autocorectare ale sistemului, inclusiv iterarea și reluarea interogărilor, utilizarea instrumentelor de diagnosticare și recurgerea la supravegherea umană.
- **Limitele agenției:** Înțelegeți limitările Agentic RAG, concentrându-vă pe autonomia specifică domeniului, dependența de infrastructură și respectarea măsurilor de protecție.
- **Cazuri de utilizare practice și valoare:** Identificați scenarii în care Agentic RAG excelează, precum mediile în care corectitudinea este prioritară, interacțiunile complexe cu bazele de date și fluxurile de lucru extinse.
- **Guvernanță, transparență și încredere:** Aflați despre importanța guvernanței și transparenței, inclusiv raționamentul explicabil, controlul prejudecăților și supravegherea umană.

## Ce este Agentic RAG?

Generarea augmentată prin recuperare agentică (Agentic RAG) este o paradigmă emergentă de inteligență artificială în care modelele lingvistice mari (LLM-uri) își planifică autonom următorii pași în timp ce extrag informații din surse externe. Spre deosebire de tiparele statice de recuperare urmată de citire, Agentic RAG implică apeluri iterative către LLM, întrerupte de apeluri de instrumente sau funcții și de rezultate structurate. Sistemul evaluează rezultatele, rafinează interogările, apelează instrumente suplimentare dacă este necesar și continuă acest ciclu până când obține o soluție satisfăcătoare. Acest stil iterativ „maker-checker” îmbunătățește corectitudinea, gestionează interogările incorecte și asigură rezultate de înaltă calitate.

Sistemul își asumă activ propriul proces de raționament, rescriind interogările eșuate, alegând metode diferite de recuperare și integrând mai multe instrumente — precum căutarea vectorială în Azure AI Search, baze de date SQL sau API-uri personalizate — înainte de a-și finaliza răspunsul. Calitatea distinctivă a unui sistem agentic este capacitatea sa de a-și asuma propriul proces de raționament. Implementările RAG tradiționale se bazează pe trasee predefinite, însă un sistem agentic determină autonom succesiunea pașilor în funcție de calitatea informațiilor pe care le găsește.

## Definirea Generării augmentate prin recuperare agentică (Agentic RAG)

Generarea augmentată prin recuperare agentică (Agentic RAG) este o paradigmă emergentă în dezvoltarea inteligenței artificiale, în care LLM-urile nu doar extrag informații din surse de date externe, ci își planifică și autonom următorii pași. Spre deosebire de tiparele statice de recuperare urmată de citire sau de secvențele de prompturi atent programate, Agentic RAG implică o buclă de apeluri iterative către LLM, întrerupte de apeluri de instrumente sau funcții și de rezultate structurate. La fiecare pas, sistemul evaluează rezultatele obținute, decide dacă să-și rafineze interogările, apelează instrumente suplimentare dacă este necesar și continuă acest ciclu până când obține o soluție satisfăcătoare.

Acest stil iterativ de operare „maker-checker” este conceput pentru a îmbunătăți corectitudinea, a gestiona interogările incorecte către baze de date structurate (de exemplu, NL2SQL) și a asigura rezultate echilibrate și de înaltă calitate. În loc să se bazeze exclusiv pe lanțuri de prompturi proiectate cu atenție, sistemul își asumă activ propriul proces de raționament. Poate rescrie interogările care eșuează, poate alege metode diferite de recuperare și poate integra mai multe instrumente — precum căutarea vectorială în Azure AI Search, baze de date SQL sau API-uri personalizate — înainte de a-și finaliza răspunsul. Astfel, nu mai sunt necesare cadre de orchestrare excesiv de complexe. În schimb, o buclă relativ simplă de tipul „apel LLM → utilizarea instrumentului → apel LLM → …” poate produce rezultate sofisticate și bine fundamentate.

![Bucla de bază Agentic RAG](../../../translated_images/ro/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Asumarea procesului de raționament

Calitatea distinctivă care face un sistem „agentic” este capacitatea sa de a-și asuma propriul proces de raționament. Implementările RAG tradiționale depind adesea de oameni care definesc în prealabil un traseu pentru model: un lanț de gândire care specifică ce trebuie recuperat și când.
Dar, atunci când un sistem este cu adevărat agentic, acesta decide intern cum să abordeze problema. Nu execută doar un script; determină autonom succesiunea pașilor în funcție de calitatea informațiilor pe care le găsește.
De exemplu, dacă i se cere să creeze o strategie de lansare a unui produs, nu se bazează exclusiv pe un prompt care specifică întregul flux de lucru pentru cercetare și luarea deciziilor. În schimb, modelul agentic decide în mod independent să:

1. Recupereze rapoarte actuale despre tendințele pieței folosind Bing Web Grounding
2. Identifice date relevante despre concurenți folosind Azure AI Search.
3.	Coreleze indicatorii istorici interni de vânzări folosind Azure SQL Database.
4. Sintetizeze constatările într-o strategie coerentă, orchestrată prin Azure OpenAI Service.
5.	Evalueze strategia pentru a identifica lacune sau inconsecvențe și să solicite o nouă rundă de recuperare, dacă este necesar.
Toți acești pași — rafinarea interogărilor, alegerea surselor și iterarea până când este „mulțumit” de răspuns — sunt deciși de model, nu programați în prealabil de un om.

## Bucle iterative, integrarea instrumentelor și memoria

![Arhitectura integrării instrumentelor](../../../translated_images/ro/tool-integration.0f569710b5c17c10.webp)

Un sistem agentic se bazează pe un tipar de interacțiune în buclă:

- **Apel inițial:** Obiectivul utilizatorului (adică promptul utilizatorului) este prezentat LLM-ului.
- **Apelarea unui instrument:** Dacă modelul identifică informații lipsă sau instrucțiuni ambigue, selectează un instrument sau o metodă de recuperare — precum o interogare către o bază de date vectorială (de exemplu, căutarea hibridă Azure AI Search în date private) sau un apel SQL structurat — pentru a aduna mai mult context.
- **Evaluare și rafinare:** După ce examinează datele returnate, modelul decide dacă informațiile sunt suficiente. Dacă nu, rafinează interogarea, încearcă un alt instrument sau își ajustează abordarea.
- **Repetare până la obținerea unui rezultat satisfăcător:** Acest ciclu continuă până când modelul stabilește că are suficientă claritate și dovezi pentru a oferi un răspuns final, bine argumentat.
- **Memorie și stare:** Deoarece sistemul menține starea și memoria de-a lungul pașilor, își poate aminti încercările anterioare și rezultatele acestora, evitând buclele repetitive și luând decizii mai bine informate pe măsură ce avansează.

În timp, acest lucru creează impresia unei înțelegeri în evoluție, permițând modelului să gestioneze sarcini complexe, cu mai mulți pași, fără a fi nevoie ca un om să intervină constant sau să reformuleze promptul.

## Gestionarea modurilor de eșec și autocorectarea

Autonomia Agentic RAG include și mecanisme robuste de autocorectare. Când sistemul ajunge într-un impas — de exemplu, recuperează documente irelevante sau întâlnește interogări incorecte — poate:

- **Itera și relua interogările:** În loc să returneze răspunsuri de mică valoare, modelul încearcă noi strategii de căutare, rescrie interogări către baze de date sau analizează seturi de date alternative.
- **Utiliza instrumente de diagnosticare:** Sistemul poate apela funcții suplimentare concepute pentru a-l ajuta să depaneze pașii de raționament sau să confirme corectitudinea datelor recuperate. Instrumente precum Azure AI Tracing vor fi importante pentru a asigura o observabilitate și o monitorizare solide.
- **Recurge la supravegherea umană:** În situații cu risc ridicat sau în care eșecurile se repetă, modelul poate semnala incertitudinea și poate solicita îndrumare umană. După ce omul oferă feedback corectiv, modelul poate integra acea lecție în continuare.

Această abordare iterativă și dinamică permite modelului să se îmbunătățească în mod continuu, asigurându-se că nu este doar un sistem cu o singură încercare, ci unul care învață din greșelile făcute în cadrul unei sesiuni.

![Mecanism de autocorectare](../../../translated_images/ro/self-correction.da87f3783b7f174b.webp)

## Limitele agenției

În ciuda autonomiei sale în cadrul unei sarcini, Agentic RAG nu este echivalent cu inteligența artificială generală. Capacitățile sale „agentice” sunt limitate la instrumentele, sursele de date și politicile furnizate de dezvoltatorii umani. Nu poate inventa propriile instrumente și nici nu poate depăși limitele domeniului stabilit. În schimb, excelează în orchestrarea dinamică a resurselor disponibile.
Diferențele esențiale față de forme mai avansate de inteligență artificială includ:

1. **Autonomie specifică domeniului:** Sistemele Agentic RAG urmăresc atingerea obiectivelor definite de utilizator într-un domeniu cunoscut, folosind strategii precum rescrierea interogărilor sau selectarea instrumentelor pentru a îmbunătăți rezultatele.
2. **Dependență de infrastructură:** Capacitățile sistemului depind de instrumentele și datele integrate de dezvoltatori. Fără intervenția umană, acesta nu poate depăși aceste limite.
3. **Respectarea măsurilor de protecție:** Ghidurile etice, regulile de conformitate și politicile de afaceri rămân foarte importante. Libertatea agentului este întotdeauna limitată de măsurile de siguranță și de mecanismele de supraveghere (sperăm?)

## Cazuri de utilizare practice și valoare

Agentic RAG excelează în scenariile care necesită rafinare iterativă și precizie:

1. **Medii în care corectitudinea este prioritară:** În verificări de conformitate, analize de reglementare sau cercetări juridice, modelul agentic poate verifica în mod repetat faptele, consulta mai multe surse și rescrie interogările până când produce un răspuns verificat în detaliu.
2. **Interacțiuni complexe cu bazele de date:** Atunci când lucrează cu date structurate, pentru care interogările pot eșua frecvent sau pot necesita ajustări, sistemul își poate rafina autonom interogările folosind Azure SQL sau Microsoft Fabric OneLake, asigurându-se că rezultatul final al recuperării corespunde intenției utilizatorului.
3. **Fluxuri de lucru extinse:** Sesiunile mai lungi pot evolua pe măsură ce apar informații noi. Agentic RAG poate integra continuu date noi și își poate schimba strategiile pe măsură ce află mai multe despre domeniul problemei.

## Guvernanță, transparență și încredere

Pe măsură ce aceste sisteme devin mai autonome în raționamentul lor, guvernanța și transparența sunt esențiale:

- **Raționament explicabil:** Modelul poate furniza o pistă de audit a interogărilor efectuate, a surselor consultate și a pașilor de raționament urmați pentru a ajunge la concluzie. Instrumente precum Azure AI Content Safety și Azure AI Tracing / GenAIOps pot contribui la menținerea transparenței și la atenuarea riscurilor.
- **Controlul prejudecăților și recuperare echilibrată:** Dezvoltatorii pot ajusta strategiile de recuperare pentru a se asigura că sunt luate în considerare surse de date echilibrate și reprezentative și pot audita periodic rezultatele pentru a detecta prejudecăți sau tipare distorsionate, folosind modele personalizate pentru organizațiile avansate în știința datelor care utilizează Azure Machine Learning.
- **Supraveghere umană și conformitate:** Pentru sarcinile sensibile, revizuirea umană rămâne esențială. Agentic RAG nu înlocuiește judecata umană în deciziile cu risc ridicat — o completează, oferind opțiuni verificate mai amănunțit.

Este esențial să existe instrumente care oferă o evidență clară a acțiunilor. Fără ele, depanarea unui proces cu mai mulți pași poate fi foarte dificilă. Vedeți exemplul următor al unei rulări de agent de la Literal AI (compania din spatele Chainlit):

![Exemplu de rulare a agentului](../../../translated_images/ro/AgentRunExample.471a94bc40cbdc0c.webp)

## Concluzie

Agentic RAG reprezintă o evoluție firească în modul în care sistemele de inteligență artificială gestionează sarcinile complexe, care necesită multe date. Adoptând un tipar de interacțiune în buclă, selectând autonom instrumentele și rafinând interogările până la obținerea unui rezultat de înaltă calitate, sistemul depășește simpla urmărire statică a prompturilor și devine un factor de decizie mai adaptabil și mai conștient de context. Deși rămân limitate de infrastructurile definite de oameni și de ghidurile etice, aceste capacități agentice permit interacțiuni cu inteligența artificială mai bogate, mai dinamice și, în cele din urmă, mai utile atât pentru companii, cât și pentru utilizatorii finali.

### Mai aveți întrebări despre Agentic RAG?

Alăturați-vă [Discordului Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de întrebări și răspunsuri și a primi răspunsuri la întrebările despre agenții AI.

## Resurse suplimentare

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementarea generării augmentate prin recuperare (RAG) cu Azure OpenAI Service: Aflați cum să vă folosiți propriile date cu Azure OpenAI Service. Acest modul Microsoft Learn oferă un ghid cuprinzător pentru implementarea RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluarea și observabilitatea în Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Ce este Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Un ghid complet pentru generarea augmentată prin recuperare bazată pe agenți – Noutăți din domeniul RAG generativ</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG agentic: îmbunătățește-ți RAG-ul cu reformularea interogărilor și interogarea autonomă! Cartea de bucate AI open-source Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Adăugarea unor straturi agentice la RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Viitorul asistenților pentru cunoaștere: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Cum să construiești sisteme RAG agentice</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Folosirea Microsoft Foundry Agent Service pentru a scala agenții AI</a>

### Lucrări academice

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Rafinare iterativă cu feedback propriu</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Agenți lingvistici cu învățare prin consolidare verbală</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Modelele lingvistice mari se pot autocorecta prin evaluare interactivă cu instrumente</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Generarea augmentată prin recuperare agentică: o analiză a RAG-ului agentic</a>

## Testarea rapidă a acestui agent (opțional)

După ce înveți să implementezi agenți în [Lecția 16](../16-deploying-scalable-agents/README.md), poți testa rapid `TravelRAGAgent` din această lecție — verificând dacă răspunsurile sale rămân ancorate în baza de cunoștințe — cu [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Consultă [`tests/README.md`](../tests/README.md) pentru a afla cum să-l rulezi.

## Lecția anterioară

[Model de proiectare pentru utilizarea instrumentelor](../04-tool-use/README.md)

## Lecția următoare

[Construirea unor agenți AI de încredere](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->