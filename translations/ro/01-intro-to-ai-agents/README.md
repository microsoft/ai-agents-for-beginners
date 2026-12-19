[![Introducere în agenții AI](../../../translated_images/ro/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Dați clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_

# Introducere în agenții AI și cazuri de utilizare a agenților

Bun venit la cursul **AI Agents for Beginners** !! Acest curs vă oferă cunoștințele de bază — și cod funcțional — necesare pentru a începe să creați agenți AI de la zero.

Veniți să ne salutați în <a href="https://discord.gg/kzRShWzttr" target="_blank">comunitatea Azure AI Discord</a> — este plină de cursanți și creatori de soluții AI care vă pot răspunde cu plăcere la întrebări.

Înainte să trecem la construire, să ne asigurăm că înțelegem cu adevărat ce *este* un agent AI și când are sens să-l folosim.

---

## Introducere

Această lecție prezintă:

- Ce sunt agenții AI și ce tipuri există
- Ce tipuri de sarcini sunt cele mai potrivite pentru agenții AI
- Componentele de bază pe care le veți folosi la proiectarea unei soluții agentice

## Obiective de învățare

La sfârșitul acestei lecții, veți putea să:

- Explicați ce este un agent AI și prin ce diferă de o soluție AI obișnuită
- Știți când să apelați la un agent AI (și când nu)
- Schițați o proiectare de bază a unei soluții agentice pentru o problemă din lumea reală

---

## Definirea agenților AI și tipurile de agenți AI

### Ce sunt agenții AI?

Iată o modalitate simplă de a privi lucrurile:

> **Agenții AI sunt sisteme care le permit modelelor lingvistice mari (MLM-urilor) să *acționeze* — oferindu-le instrumente și cunoștințe pentru a acționa asupra lumii, nu doar pentru a răspunde la solicitări.**

Să analizăm puțin mai detaliat:

- **Sistem** — Un agent AI nu este un singur lucru. Este o colecție de componente care lucrează împreună. La bază, fiecare agent are trei elemente:
  - **Mediu** — Spațiul în care lucrează agentul. Pentru un agent de rezervări de călătorii, acesta ar fi chiar platforma de rezervări.
  - **Senzori** — Modul în care agentul citește starea actuală a mediului său. Agentul nostru de călătorii ar putea verifica disponibilitatea hotelurilor sau prețurile zborurilor.
  - **Elemente de acționare** — Modul în care agentul acționează. Agentul de călătorii ar putea rezerva o cameră, trimite o confirmare sau anula o rezervare.

![Ce sunt agenții AI?](../../../translated_images/ro/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Modele lingvistice mari** — Agenții existau și înaintea MLM-urilor, dar MLM-urile sunt cele care fac agenții moderni atât de puternici. Acestea pot înțelege limbajul natural, pot raționa în funcție de context și pot transforma o solicitare vagă a utilizatorului într-un plan de acțiune concret.

- **Executarea acțiunilor** — Fără un sistem de agent, un MLM generează doar text. Într-un sistem de agent, MLM-ul poate efectiv *executa* pași — să caute într-o bază de date, să apeleze un API, să trimită un mesaj.

- **Accesul la instrumente** — Instrumentele pe care le poate folosi agentul depind de (1) mediul în care rulează și de (2) ce a ales dezvoltatorul să-i ofere. Un agent de călătorii ar putea căuta zboruri, dar nu ar putea modifica înregistrările clienților — totul depinde de ceea ce configurați.

- **Memorie + cunoștințe** — Agenții pot avea memorie pe termen scurt (conversația curentă) și memorie pe termen lung (o bază de date cu clienți, interacțiuni anterioare). Agentul de călătorii și-ar putea „aminti” că preferați locurile la geam.

---

### Diferitele tipuri de agenți AI

Nu toți agenții sunt construiți la fel. Iată o prezentare a principalelor tipuri, folosind drept exemplu un agent de rezervări de călătorii:

| **Tip de agent** | **Ce face** | **Exemplu de agent de călătorii** |
|---|---|---|
| **Agenți cu reflexe simple** | Urmează reguli prestabilite — fără memorie și fără planificare. | Detectează un e-mail de reclamație → îl redirecționează către serviciul de relații cu clienții. Atât. |
| **Agenți cu reflexe bazate pe model** | Păstrează un model intern al lumii și îl actualizează pe măsură ce lucrurile se schimbă. | Urmărește prețurile istorice ale zborurilor și semnalează rutele care au devenit brusc scumpe. |
| **Agenți orientați spre obiective** | Au un obiectiv în vedere și stabilesc cum să-l atingă pas cu pas. | Rezervă o călătorie completă (zboruri, mașină, hotel) pornind de la locația dvs. actuală pentru a vă duce la destinație. |
| **Agenți bazați pe utilitate** | Nu găsește doar *o* soluție, ci o găsește pe cea *mai bună* cântărind compromisurile. | Echilibrează costul și comoditatea pentru a găsi călătoria care corespunde cel mai bine preferințelor dvs. |
| **Agenți cu capacitate de învățare** | Se îmbunătățesc în timp, învățând din feedback. | Își adaptează recomandările viitoare de rezervare pe baza rezultatelor sondajelor completate după călătorie. |
| **Agenți ierarhici** | Un agent de nivel superior împarte activitatea în subactivități și le deleagă agenților de nivel inferior. | O solicitare de „anulare a călătoriei” este împărțită în: anularea zborului, anularea hotelului, anularea închirierii mașinii — fiecare fiind gestionată de un subagent. |
| **Sisteme multiagent (SMA)** | Mai mulți agenți independenți care lucrează împreună (sau concurează). | Cooperare: agenți separați se ocupă de hoteluri, zboruri și divertisment. Concurență: mai mulți agenți se întrec pentru a ocupa camerele de hotel la cel mai bun preț. |

Platformele Microsoft clasifică agenții și în funcție de cine execută orchestrarea — logica ce decide care pas urmează. Aceste opțiuni de platformă sunt separate de tipurile de mai sus, bazate pe comportament: asistentul dvs. de călătorii ar putea folosi orchestrarea Microsoft sau propriul cod. Comparați opțiunile în [Tipurile de agenți Microsoft, pe scurt, în lecția 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Când să folosiți agenți AI

Doar pentru că *puteți* folosi un agent AI nu înseamnă că întotdeauna *ar trebui*. Iată situațiile în care agenții excelează cu adevărat:

![Când să folosiți agenți AI?](../../../translated_images/ro/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Probleme deschise** — Când pașii pentru rezolvarea unei probleme nu pot fi programați în prealabil. Aveți nevoie ca MLM-ul să găsească dinamic calea de urmat.
- **Procese cu mai mulți pași** — Sarcini care necesită folosirea instrumentelor pe parcursul mai multor runde, nu doar o singură căutare sau generare.
- **Îmbunătățire în timp** — Când doriți ca sistemul să devină mai inteligent pe baza feedbackului utilizatorilor sau a semnalelor din mediu.

Vom analiza mai în detaliu când (și când *nu*) să folosiți agenți AI în lecția **Crearea unor agenți AI de încredere** de mai târziu din curs.

---

## Noțiuni de bază despre soluțiile agentice

### Dezvoltarea agenților

Primul lucru pe care îl faceți când construiți un agent este să definiți *ce poate face* — instrumentele, acțiunile și comportamentele sale.

În acest curs, folosim **Microsoft Foundry Agent Service** ca platformă principală. Aceasta acceptă:

- Modele de la furnizori precum OpenAI, Mistral și Meta (Llama)
- Date licențiate de la furnizori precum Tripadvisor
- Definiții standardizate ale instrumentelor OpenAPI 3.0

### Modele agentice

Comunicați cu MLM-urile prin solicitări. În cazul agenților, nu puteți întotdeauna să redactați manual fiecare solicitare — agentul trebuie să acționeze pe parcursul mai multor pași. Aici intervin **modelele agentice** . Acestea sunt strategii reutilizabile pentru solicitarea și orchestrarea MLM-urilor într-un mod mai scalabil și mai fiabil.

Acest curs este structurat în jurul celor mai comune și utile modele agentice.

### Cadre de dezvoltare agentică

Cadrele de dezvoltare agentică oferă dezvoltatorilor șabloane, instrumente și infrastructură gata de utilizare pentru crearea agenților. Acestea facilitează:

- Configurarea instrumentelor și a capacităților
- Observarea activităților agentului (și depanarea atunci când ceva nu funcționează)
- Colaborarea între mai mulți agenți

În acest curs, ne concentrăm pe **Microsoft Agent Framework (MAF)** pentru a crea agenți pregătiți pentru producție.

---

## Exemple de cod

Înainte de a rula blocnotesul Python, efectuați [pașii de configurare a cursului și verificările de conectare](../00-course-setup/README.md#verify-your-setup). Este suficient un cont Microsoft personal cu acces la proiectul Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Aveți întrebări?

Alăturați-vă [serverului Microsoft Foundry de pe Discord](https://discord.com/invite/ATgtXmAS5D) pentru a lua legătura cu alți cursanți, a participa la sesiuni de consultații și a primi răspunsuri din partea comunității la întrebările despre agenții AI.


---

## Testarea sumară a acestui agent (Opțional)

După ce învățați să implementați agenți în [Lecția 16](../16-deploying-scalable-agents/README.md), puteți adăuga o verificare rapidă a stării după implementare pentru `TravelAgent` acestei lecții, folosind catalogul gata de utilizare [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Consultați [`tests/README.md`](../tests/README.md) pentru a afla cum să o rulați.

---

## Lecția anterioară

[Configurarea cursului](../00-course-setup/README.md)

## Lecția următoare

[Explorarea cadrelor de dezvoltare agentică](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->