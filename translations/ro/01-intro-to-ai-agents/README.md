[![Introducere în agenții AI](../../../translated_images/ro/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Faceți clic pe imaginea de mai sus pentru a viziona videoclipul lecției)_

# Introducere în agenții AI și cazuri de utilizare

Bine ați venit la cursul **Agenți AI pentru începători**! Acest curs vă oferă cunoștințele fundamentale — și codul de lucru real — pentru a începe să construiți agenți AI de la zero.

Veniți să spuneți bună în <a href="https://discord.gg/kzRShWzttr" target="_blank">Comunitatea Azure AI Discord</a> — este plină de cursanți și constructori AI care sunt bucuroși să răspundă la întrebări.

Înainte să începem construcția, să ne asigurăm că înțelegem cu adevărat ce este un agent AI și când are sens să folosești unul.

---

## Introducere

Această lecție acoperă:

- Ce sunt agenții AI și tipurile diferite care există
- Ce tipuri de sarcini sunt cele mai potrivite pentru agenții AI
- Componentele esențiale pe care le veți folosi când proiectați o soluție agentică

## Obiectivele de învățare

La sfârșitul acestei lecții, ar trebui să puteți:

- Explicați ce este un agent AI și cum se diferențiază de o soluție AI obișnuită
- Să știți când să utilizați un agent AI (și când să nu o faceți)
- Să schițați un design de bază pentru o soluție agentică pentru o problemă din lumea reală

---

## Definirea agenților AI și tipurile acestora

### Ce sunt agenții AI?

Iată o modalitate simplă de a gândi:

> **Agenții AI sunt sisteme care permit modelelor mari de limbaj (LLM-uri) să facă cu adevărat *lucruri* — oferindu-le unelte și cunoștințe pentru a acționa asupra lumii, nu doar să răspundă la solicitări.**

Să detaliem puțin asta:

- **Sistem** — Un agent AI nu este doar un singur lucru. Este o colecție de părți care lucrează împreună. În esență, fiecare agent are trei componente:
  - **Mediul** — Spațiul în care agentul operează. Pentru un agent de rezervări de călătorii, acesta ar fi chiar platforma de rezervări.
  - **Senzori** — Cum agentul citește starea actuală a mediului său. Agentul nostru de călătorii poate verifica disponibilitatea hotelurilor sau prețurile biletelor de avion.
  - **Actuatori** — Cum agentul ia acțiune. Agentul de călătorii poate rezerva o cameră, trimite o confirmare sau anula o rezervare.

![Ce sunt agenții AI?](../../../translated_images/ro/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modelele mari de limbaj** — Agenții au existat înaintea LLM-urilor, dar acestea din urmă fac agenții moderni atât de puternici. Ele pot înțelege limbaj natural, pot raționa despre context și pot transforma o cerere vagă a utilizatorului într-un plan concret de acțiune.

- **Executarea acțiunilor** — Fără un sistem agent, un LLM doar generează text. În interiorul unui sistem agent, LLM-ul poate de fapt *executa* pași — căutând în bază de date, apelând o API, trimițând un mesaj.

- **Acces la unelte** — Ce unelte poate folosi agentul depinde de (1) mediul în care rulează și (2) ce a ales dezvoltatorul să îi ofere. Un agent de călătorii ar putea căuta zboruri, dar nu ar putea edita datele clienților — totul depinde ce îi conectați.

- **Memorie + Cunoștințe** — Agenții pot avea memorie pe termen scurt (conversația curentă) și memorie pe termen lung (o bază de date a clienților, interacțiuni anterioare). Agentul de călătorii ar putea „ține minte” că preferați locurile la geam.

---

### Tipurile diferite de agenți AI

Nu toți agenții sunt construiți la fel. Iată o clasificare a principalelor tipuri, folosind un agent de rezervări ca exemplu continuu:

| **Tip agent** | **Ce face** | **Exemplu agent de călătorii** |
|---|---|---|
| **Agenți reflex simpli** | Urmează reguli prestabilite — fără memorie, fără planificare. | Primește un e-mail de reclamație → îl redirecționează către serviciul clienți. Atât. |
| **Agenți reflex bazati pe model** | Menține un model intern al lumii și îl actualizează pe măsură ce lucrurile se schimbă. | Monitorizează prețurile istorice ale zborurilor și semnalează rutele care devin brusc scumpe. |
| **Agenți bazati pe obiective** | Are un obiectiv în minte și îl atinge pas cu pas. | Rezervă un întreg traseu (zboruri, mașină, hotel) de la locația curentă până la destinație. |
| **Agenți bazati pe utilitate** | Nu găsește doar *o* soluție — găsește *cea mai bună* cântărind compromisurile. | Echilibrează costul vs. comoditatea pentru a găsi călătoria care se potrivește cel mai bine preferințelor tale. |
| **Agenți învățăcei** | Se îmbunătățesc în timp învățând din feedback. | Ajustează recomandările viitoare de rezervări în funcție de sondajele după călătorie. |
| **Agenți ierarhici** | Un agent de nivel înalt împarte munca în subtascuri și deleagă subagenților. | O solicitare „anulează călătoria” este împărțită în: anulează zborul, anulează hotelul, anulează mașina — fiecare gestionată de un subagent. |
| **Sisteme multi-agent (MAS)** | Mai mulți agenți independenți lucrează împreună (sau concurează). | Cooperativ: agenți separați gestionează hotelurile, zborurile și divertismentul. Competitiv: mai mulți agenți concurează să umple camerele la hotel la cel mai bun preț. |

Platformele Microsoft clasifică agenții și după cine controlează orchestrarea — logica care decide care pas urmează. Aceste alegeri ale platformei sunt separate de tipurile bazate pe comportament de mai sus: asistentul tău de călătorii poate folosi orchestrarea Microsoft sau propriul tău cod. Compară opțiunile în [Tipuri de agenți Microsoft pe scurt în Lecția 02](../02-explore-agentic-frameworks/README.md#tipuri-de-agenți-microsoft-pe-scurt).

---

## Când să folosești agenți AI

Doar pentru că *poți* folosi un agent AI nu înseamnă că trebuie întotdeauna să o faci. Iată situațiile în care agenții strălucesc cu adevărat:

![Când să folosești agenți AI?](../../../translated_images/ro/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Probleme cu soluții deschise** — Când pașii pentru rezolvarea unei probleme nu pot fi programați în avans. Ai nevoie ca LLM-ul să descopere calea dinamic.
- **Procese cu mai mulți pași** — Sarcini care necesită folosirea unor unelte pe mai multe etape, nu doar o simplă căutare sau generare.
- **Îmbunătățire în timp** — Când vrei ca sistemul să devină mai inteligent pe baza feedback-ului utilizatorului sau a semnalelor din mediu.

Vom explora mai în detaliu când (și când *nu*) să folosești agenți AI în lecția **Construirea agenților AI de încredere** mai târziu în curs.

---

## Baze pentru soluții agentice

### Dezvoltarea unui agent

Primul lucru pe care îl faci când construiești un agent este să definești *ce poate face* — uneltele, acțiunile și comportamentele sale.

În acest curs, folosim **Microsoft Foundry Agent Service** ca platformă principală. Aceasta suportă:

- Modele de la furnizori precum OpenAI, Mistral și Meta (Llama)
- Date licențiate de la furnizori precum Tripadvisor
- Definiții standardizate ale uneltelor OpenAPI 3.0

### Modele agentice

Comunici cu LLM-urile prin prompturi. Cu agenții, nu poți crea manual fiecare prompt — agentul trebuie să acționeze pe mai mulți pași. Aici intră în joc **Modelele agentice**. Ele sunt strategii reutilizabile pentru transmiterea comenzilor și orchestrarea LLM-urilor într-un mod scalabil și fiabil.

Acest curs este structurat în jurul celor mai comune și utile modele agentice.

### Framework-uri agentice

Framework-urile agentice oferă dezvoltatorilor template-uri gata făcute, unelte și infrastructură pentru construirea agenților. Ele facilitează:

- Conectarea uneltelor și capacităților
- Observarea acțiunilor agentului (și depanarea când apar erori)
- Colaborarea între mai mulți agenți

În acest curs, ne concentrăm pe **Microsoft Agent Framework (MAF)** pentru construirea agenților pregătiți pentru producție.

---

## Exemple de cod

Gata să vezi cum funcționează în practică? Iată exemplele de cod pentru această lecție:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Ai întrebări?

Alătură-te la [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a te conecta cu alți cursanți, a participa la orele de birou și a primi răspunsuri la întrebările tale despre agenții AI de la comunitate.


---

## Test rapid al acestui agent (opțional)

Odată ce înveți să implementezi agenți în [Lecția 16](../16-deploying-scalable-agents/README.md), poți adăuga un control rapid post-implementare pentru `TravelAgent` al acestei lecții cu catalogul gata făcut [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Vezi [`tests/README.md`](../tests/README.md) pentru cum să-l rulezi.

---

## Lecția anterioară

[Configurarea cursului](../00-course-setup/README.md)

## Lecția următoare

[Explorarea framework-urilor agentice](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->