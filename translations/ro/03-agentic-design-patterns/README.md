[![Cum să proiectezi agenți AI buni](../../../translated_images/ro/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Fă clic pe imaginea de mai sus pentru a vedea videoclipul acestei lecții)_
# Principii de proiectare agentică AI

## Introducere

Există multe moduri de a aborda construirea sistemelor agentice AI. Având în vedere că ambiguitatea este o caracteristică, nu o eroare, în proiectarea IA generative, uneori le este dificil inginerilor să-și dea seama de unde să înceapă. Am creat un set de principii de proiectare UX centrate pe oameni, pentru a le permite dezvoltatorilor să construiască sisteme agentice centrate pe clienți, care să le rezolve nevoile de afaceri. Aceste principii de proiectare nu reprezintă o arhitectură prescriptivă, ci mai degrabă un punct de plecare pentru echipele care definesc și dezvoltă experiențe agentice.

În general, agenții ar trebui să:

- Extindă și amplifice capacitățile umane (brainstorming, rezolvarea problemelor, automatizare etc.)
- Acopere lacunele de cunoștințe (să mă pună la curent cu domenii de cunoștințe, traducere etc.)
- Faciliteze și sprijine colaborarea în modurile în care noi, ca indivizi, preferăm să lucrăm cu ceilalți
- Ne ajute să devenim versiuni mai bune ale noastre (de exemplu, antrenor de viață/organizator de sarcini, ajutându-ne să învățăm abilități de reglare emoțională și mindfulness, să ne dezvoltăm reziliența etc.)

## Ce vei învăța în această lecție

- Care sunt principiile de proiectare agentică
- Ce îndrumări trebuie urmate la implementarea acestor principii de proiectare
- Care sunt câteva exemple de utilizare a principiilor de proiectare

## Obiective de învățare

După finalizarea acestei lecții, vei putea:

1. Să explici care sunt principiile de proiectare agentică
2. Să explici îndrumările pentru utilizarea principiilor de proiectare agentică
3. Să înțelegi cum să construiești un agent folosind principiile de proiectare agentică

## Principiile de proiectare agentică

![Principii de proiectare agentică](../../../translated_images/ro/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agentul (spațiu)

Acesta este mediul în care funcționează agentul. Aceste principii ne ghidează în proiectarea agenților care interacționează cu lumile fizice și digitale.

- **Conectare, nu izolare** – ajută la conectarea oamenilor cu alți oameni, evenimente și cunoștințe care pot fi puse în practică, pentru a facilita colaborarea și conectarea.
- Agenții ajută la conectarea evenimentelor, cunoștințelor și oamenilor.
- Agenții îi apropie pe oameni. Nu sunt proiectați să-i înlocuiască sau să-i desconsidere.
- **Ușor accesibil, dar uneori invizibil** – agentul funcționează în mare parte în fundal și ne atrage atenția doar atunci când este relevant și potrivit.
  - Agentul este ușor de descoperit și accesibil utilizatorilor autorizați pe orice dispozitiv sau platformă.
  - Agentul acceptă intrări și oferă ieșiri multimodale (sunet, voce, text etc.).
  - Agentul poate trece fără probleme din prim-plan în fundal și de la proactiv la reactiv, în funcție de modul în care percepe nevoile utilizatorului.
  - Agentul poate funcționa într-o formă invizibilă, însă traseul proceselor sale din fundal și colaborarea cu alți agenți sunt transparente pentru utilizator și pot fi controlate de acesta.

### Agentul (timp)

Acesta este modul în care agentul funcționează în timp. Aceste principii ne ghidează în proiectarea agenților care interacționează cu trecutul, prezentul și viitorul.

- **Trecut**: Reflectarea asupra istoricului, care include atât starea, cât și contextul.
  - Agentul oferă rezultate mai relevante pe baza analizei unor date istorice mai ample, care depășesc evenimentul, persoanele sau stările luate izolat.
  - Agentul stabilește conexiuni pornind de la evenimente din trecut și reflectează activ asupra memoriei pentru a interacționa cu situațiile curente.
- **Acum**: Mai multe îndrumări, mai puține notificări.
  - Agentul adoptă o abordare cuprinzătoare a interacțiunii cu oamenii. Când are loc un eveniment, agentul depășește notificările statice sau alte formalități statice. Agentul poate simplifica fluxurile sau genera dinamic indicații pentru a îndrepta atenția utilizatorului la momentul potrivit.
  - Agentul furnizează informații pe baza contextului, a schimbărilor sociale și culturale și a intenției utilizatorului.
  - Interacțiunea cu agentul poate fi graduală, evoluând și sporind în complexitate pentru a le oferi utilizatorilor mai multă putere pe termen lung.
- **Viitor**: Adaptare și evoluție.
  - Agentul se adaptează la diverse dispozitive, platforme și modalități.
  - Agentul se adaptează la comportamentul utilizatorului și la nevoile de accesibilitate și poate fi personalizat liber.
  - Agentul este modelat și evoluează prin interacțiunea continuă cu utilizatorul.

### Agentul (nucleu)

Acestea sunt elementele-cheie din nucleul proiectării unui agent.

- **Acceptarea incertitudinii, dar consolidarea încrederii**.
  - Este de așteptat un anumit nivel de incertitudine al agentului. Incertitudinea este un element-cheie al proiectării agenților.
  - Încrederea și transparența sunt fundamentele proiectării agenților.
  - Oamenii controlează momentul în care agentul este pornit/oprit, iar starea agentului este vizibilă în mod clar în orice moment.

## Îndrumări pentru implementarea acestor principii

Când folosești principiile de proiectare prezentate anterior, urmează aceste îndrumări:

1. **Transparență**: Informează utilizatorul că este implicată IA, cum funcționează aceasta (inclusiv acțiunile anterioare) și cum poate oferi feedback și modifica sistemul.
2. **Control**: Permite utilizatorului să personalizeze, să specifice preferințe și să configureze sistemul, precum și să controleze sistemul și atributele acestuia (inclusiv posibilitatea de a uita).
3. **Consecvență**: Urmărește să oferi experiențe multimodale consecvente pe dispozitive și puncte de acces diferite. Folosește, pe cât posibil, elemente UI/UX familiare (de exemplu, pictograma microfonului pentru interacțiunea vocală) și redu cât mai mult posibil efortul cognitiv al clientului (de exemplu, urmărește să oferi răspunsuri concise, materiale vizuale și conținut de tipul „Află mai multe”).

## Cum să proiectezi un agent de turism folosind aceste principii și îndrumări

Imaginează-ți că proiectezi un agent de turism. Iată cum ai putea aborda utilizarea principiilor și îndrumărilor de proiectare:

1. **Transparență** – Informează utilizatorul că agentul de turism este un agent bazat pe IA. Oferă câteva instrucțiuni de bază despre cum să înceapă (de exemplu, un mesaj de tipul „Salut”, exemple de solicitări). Documentează clar acest lucru pe pagina produsului. Afișează lista solicitărilor pe care utilizatorul le-a făcut în trecut. Explică în mod clar cum poate oferi feedback (aprecieri pozitive și negative, butonul Trimite feedback etc.). Precizează clar dacă agentul are restricții de utilizare sau de subiect.
2. **Control** – Asigură-te că utilizatorului îi este clar cum poate modifica agentul după ce acesta a fost creat, de exemplu, prin Promptul de sistem. Permite utilizatorului să aleagă cât de detaliat este agentul, stilul de redactare și orice subiecte despre care agentul nu ar trebui să vorbească. Permite utilizatorului să vizualizeze și să șteargă fișierele sau datele asociate, solicitările și conversațiile anterioare.
3. **Consecvență** – Asigură-te că pictogramele pentru Partajare solicitare, adăugarea unui fișier sau a unei fotografii și etichetarea unei persoane sau a unui lucru sunt standard și ușor de recunoscut. Folosește pictograma agrafei pentru a indica încărcarea/partajarea unui fișier cu agentul și pictograma unei imagini pentru a indica încărcarea unei imagini.

## Exemple de cod

Folosește aceeași autentificare CLI, același proiect Foundry și aceeași implementare a modelului ca în lecțiile 01 și 02. Dacă apare o eroare de acreditări, verifică [rolul de entitate găzduită, abonament și proiect](../00-course-setup/README.md#verify-your-setup) înainte de a schimba conturile.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Mai ai întrebări despre tiparele de proiectare agentică AI?

Alătură-te comunității [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de întrebări și răspunsuri și a primi răspunsuri la întrebările despre agenții AI.

## Resurse suplimentare

- <a href="https://openai.com" target="_blank">Practici pentru guvernarea sistemelor de IA agentică | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Proiectul HAX Toolkit - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Trusa de instrumente pentru IA responsabilă</a>

## Lecția anterioară

[Explorarea cadrelor agentice](../02-explore-agentic-frameworks/README.md)

## Lecția următoare

[Tipar de proiectare pentru utilizarea instrumentelor](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->