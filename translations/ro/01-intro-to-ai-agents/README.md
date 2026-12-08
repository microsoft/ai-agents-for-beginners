[![Introducere în agenții AI](../../../translated_images/ro/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Faceți clic pe imaginea de mai sus pentru a urmări videoclipul acestei lecții)_

# Introducere în agenții AI și cazurile de utilizare a agenților

Bun venit la cursul **Agenți AI pentru începători**! Acest curs vă oferă cunoștințele de bază — și cod funcțional real — de care aveți nevoie pentru a începe să construiți agenți AI de la zero.

Veniți să ne salutați în <a href="https://discord.gg/kzRShWzttr" target="_blank">Comunitatea Azure AI de pe Discord</a> — este plină de cursanți și dezvoltatori AI care vă vor răspunde cu plăcere la întrebări.

Înainte să începem să construim, să ne asigurăm că înțelegem cu adevărat ce *este* un agent AI și când are sens să folosim unul.

---

## Introducere

Această lecție acoperă:

- Ce sunt agenții AI și ce tipuri există
- Pentru ce tipuri de sarcini sunt cei mai potriviți agenții AI
- Elementele de bază pe care le veți folosi la proiectarea unei soluții bazate pe agenți

## Obiective de învățare

La finalul acestei lecții, ar trebui să puteți:

- Explica ce este un agent AI și prin ce se deosebește de o soluție AI obișnuită
- Ști când să apelați la un agent AI (și când să nu o faceți)
- Schița un proiect de bază pentru o soluție bazată pe agenți, destinată unei probleme din lumea reală

---

## Definirea agenților AI și tipurile de agenți AI

### Ce sunt agenții AI?

Iată o modalitate simplă de a-i înțelege:

> **Agenții AI sunt sisteme care le permit modelelor lingvistice mari (LLM) să *facă lucruri* — oferindu-le instrumente și cunoștințe pentru a acționa asupra lumii, nu doar pentru a răspunde la solicitări.**

Să detaliem puțin:

- **Sistem** — Un agent AI nu este un singur lucru. Este o colecție de componente care lucrează împreună. În esență, fiecare agent are trei componente:
  - **Mediu** — Spațiul în care lucrează agentul. Pentru un agent de rezervări de călătorii, acesta ar fi chiar platforma de rezervări.
  - **Senzori** — Modul în care agentul citește starea actuală a mediului său. Agentul nostru de călătorii ar putea verifica disponibilitatea hotelurilor sau prețurile zborurilor.
  - **Actuatori** — Modul în care agentul acționează. Agentul de călătorii ar putea rezerva o cameră, trimite o confirmare sau anula o rezervare.

![Ce sunt agenții AI?](../../../translated_images/ro/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modele lingvistice mari** — Agenții existau și înainte de LLM-uri, dar acestea sunt cele care fac agenții moderni atât de puternici. Ele pot înțelege limbajul natural, pot raționa în funcție de context și pot transforma o solicitare vagă a unui utilizator într-un plan concret de acțiune.

- **Efectuarea de acțiuni** — Fără un sistem de agent, un LLM doar generează text. Într-un sistem de agent, LLM-ul poate chiar să *execute* pași — să caute într-o bază de date, să apeleze un API, să trimită un mesaj.

- **Accesul la instrumente** — Instrumentele pe care le poate folosi agentul depind de (1) mediul în care rulează și (2) ce a ales dezvoltatorul să-i ofere. Un agent de călătorii ar putea căuta zboruri, dar nu ar putea edita fișele clienților — totul depinde de ce configurați.

- **Memorie + cunoștințe** — Agenții pot avea memorie pe termen scurt (conversația curentă) și memorie pe termen lung (o bază de date cu clienți, interacțiuni anterioare). Agentul de călătorii ar putea „să-și amintească” faptul că preferați locurile la geam.

---

### Diferitele tipuri de agenți AI

Nu toți agenții sunt construiți la fel. Iată o prezentare a principalelor tipuri, folosind ca exemplu continuu un agent de rezervări de călătorii:

| **Tip de agent** | **Ce face** | **Exemplu de agent de călătorii** |
|---|---|---|
| **Agenți reflex simpli** | Urmează reguli codificate — fără memorie, fără planificare. | Primește un e-mail cu o reclamație → îl redirecționează către serviciul de asistență pentru clienți. Atât. |
| **Agenți reflex bazați pe modele** | Păstrează un model intern al lumii și îl actualizează pe măsură ce lucrurile se schimbă. | Urmărește prețurile istorice ale zborurilor și semnalează rutele care s-au scumpit brusc. |
| **Agenți bazați pe obiective** | Au un obiectiv în minte și găsesc cum să-l atingă pas cu pas. | Rezervă o călătorie completă (zboruri, mașină, hotel), pornind de la locația actuală, pentru a vă duce la destinație. |
| **Agenți bazați pe utilitate** | Nu găsesc doar *o* soluție — găsesc-o pe *cea mai bună*, evaluând compromisurile. | Echilibrează costul și comoditatea pentru a găsi călătoria cu cel mai mare scor în funcție de preferințele dvs. |
| **Agenți cu capacitate de învățare** | Devin mai buni în timp, învățând din feedback. | Ajustează recomandările viitoare de rezervare pe baza rezultatelor sondajelor de după călătorie. |
| **Agenți ierarhici** | Un agent de nivel înalt împarte activitatea în subactivități și le delegă agenților de nivel inferior. | O solicitare de „anulare a călătoriei” este împărțită în: anularea zborului, anularea hotelului, anularea închirierii mașinii — fiecare fiind gestionată de un subagent. |
| **Sisteme multi-agent (MAS)** | Mai mulți agenți independenți care lucrează împreună (sau concurează). | Cooperare: agenți separați se ocupă de hoteluri, zboruri și divertisment. Concurență: mai mulți agenți concurează pentru a ocupa camerele de hotel la cel mai bun preț. |

Platformele Microsoft clasifică agenții și în funcție de cine gestionează orchestrarea — logica ce decide care este următorul pas. Aceste opțiuni de platformă sunt distincte de tipurile bazate pe comportament de mai sus: asistentul dvs. de călătorii ar putea folosi orchestrarea Microsoft sau propriul cod. Comparați opțiunile în [Tipurile de agenți Microsoft pe scurt în Lecția 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Când să utilizați agenți AI

Doar pentru că *puteți* folosi un agent AI nu înseamnă că ar trebui să o faceți întotdeauna. Iată situațiile în care agenții excelează:

![Când să utilizați agenți AI?](../../../translated_images/ro/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Probleme cu soluții deschise** — Când pașii necesari pentru a rezolva o problemă nu pot fi programați în prealabil. Aveți nevoie ca LLM-ul să găsească dinamic calea de urmat.
- **Procese cu mai mulți pași** — Sarcini care necesită utilizarea instrumentelor pe parcursul mai multor ture, nu doar o singură căutare sau generare.
- **Îmbunătățire în timp** — Când doriți ca sistemul să devină mai inteligent pe baza feedbackului utilizatorilor sau a semnalelor din mediu.

Vom analiza mai în detaliu când să utilizați (și când *să nu* utilizați) agenți AI în lecția **Construirea unor agenți AI de încredere**, mai târziu în curs.

---

## Noțiuni de bază despre soluțiile bazate pe agenți

### Dezvoltarea agenților

Primul lucru pe care îl faceți când construiți un agent este să definiți *ce poate face* — instrumentele, acțiunile și comportamentele sale.

În acest curs, folosim **Microsoft Foundry Agent Service** ca platformă principală. Aceasta acceptă:

- Modele de la furnizori precum OpenAI, Mistral și Meta (Llama)
- Date licențiate de la furnizori precum Tripadvisor
- Definiții standardizate de instrumente OpenAPI 3.0

### Tipare bazate pe agenți

Comunicați cu LLM-urile prin solicitări. În cazul agenților, nu puteți întotdeauna să redactați manual fiecare solicitare — agentul trebuie să acționeze în mai mulți pași. Aici intervin **tiparele bazate pe agenți**. Acestea sunt strategii reutilizabile pentru solicitarea și orchestrarea LLM-urilor într-un mod mai scalabil și mai fiabil.

Acest curs este structurat în jurul celor mai comune și utile tipare bazate pe agenți.

### Cadre de lucru bazate pe agenți

Cadrele de lucru bazate pe agenți le oferă dezvoltatorilor șabloane, instrumente și infrastructură gata de utilizare pentru construirea agenților. Acestea facilitează:

- Conectarea instrumentelor și a funcționalităților
- Observarea activității agentului (și depanarea atunci când ceva nu merge bine)
- Colaborarea între mai mulți agenți

În acest curs, ne concentrăm pe **Microsoft Agent Framework (MAF)** pentru construirea de agenți pregătiți pentru producție.

---

## Exemple de cod

Înainte de a rula notebookul Python, parcurgeți [configurarea cursului și verificările de conectare](../00-course-setup/README.md#verify-your-setup). Este suficient să aveți un cont Microsoft personal cu acces la proiectul Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Aveți întrebări?

Alăturați-vă [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a lua legătura cu alți cursanți, a participa la sesiuni de întrebări și răspunsuri și a primi răspunsuri la întrebările despre agenții AI din partea comunității.


---

## Testarea rapidă a acestui agent (opțional)

După ce învățați să implementați agenți în [Lecția 16](../16-deploying-scalable-agents/README.md), puteți adăuga o verificare rapidă a stării după implementare pentru `TravelAgent` din această lecție, folosind catalogul gata pregătit [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consultați [`tests/README.md`](../tests/README.md) pentru a afla cum să îl rulați.

---

## Lecția anterioară

[Configurarea cursului](../00-course-setup/README.md)

## Lecția următoare

[Explorarea cadrelor de lucru bazate pe agenți](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->