[![Cum să proiectezi agenți AI eficienți](../../../translated_images/ro/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Fă clic pe imaginea de mai sus pentru a viziona videoclipul acestei lecții)_
# Principiile de proiectare agentică pentru AI

## Introducere

Există multe moduri de a aborda construirea sistemelor agentice de AI. Având în vedere că ambiguitatea este o caracteristică, nu un defect, în proiectarea AI generative, uneori le este dificil inginerilor să-și dea seama de unde să înceapă. Am creat un set de principii de proiectare UX centrate pe oameni, pentru a le permite dezvoltatorilor să construiască sisteme agentice centrate pe client, care să răspundă nevoilor afacerii lor. Aceste principii de proiectare nu reprezintă o arhitectură prescriptivă, ci mai degrabă un punct de plecare pentru echipele care definesc și dezvoltă experiențe cu agenți.

În general, agenții ar trebui să:

- Extindă și amplifice capacitățile umane (generare de idei, rezolvarea problemelor, automatizare etc.)
- Acopere lacunele de cunoștințe (să mă ajute să mă pun la curent cu domenii de cunoaștere, traduceri etc.)
- Faciliteze și să sprijine colaborarea în modurile în care preferăm, ca indivizi, să lucrăm cu ceilalți
- Ne ajute să devenim versiuni mai bune ale noastre (de exemplu, antrenor de viață/coordonator de sarcini, care ne ajută să învățăm reglarea emoțională și abilitățile de mindfulness, să ne dezvoltăm reziliența etc.)

## Ce vei învăța în această lecție

- Care sunt principiile de proiectare agentică
- Care sunt câteva recomandări de urmat la implementarea acestor principii de proiectare
- Care sunt câteva exemple de utilizare a principiilor de proiectare

## Obiective de învățare

După parcurgerea acestei lecții, vei putea să:

1. Explici ce sunt principiile de proiectare agentică
2. Explici recomandările pentru utilizarea principiilor de proiectare agentică
3. Înțelegi cum să construiești un agent folosind principiile de proiectare agentică

## Principiile de proiectare agentică

![Principiile de proiectare agentică](../../../translated_images/ro/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (Spațiu)

Acesta este mediul în care funcționează agentul. Aceste principii ne ghidează în proiectarea agenților care interacționează în lumi fizice și digitale.

- **Conectare, nu înlocuire** – ajută la conectarea oamenilor cu alte persoane, evenimente și cunoștințe utile, pentru a facilita colaborarea și conexiunile.
- Agenții ajută la conectarea evenimentelor, cunoștințelor și oamenilor.
- Agenții îi apropie pe oameni. Nu sunt concepuți să înlocuiască sau să desconsidere oamenii.
- **Ușor accesibil, dar uneori invizibil** – agentul funcționează în mare parte în fundal și ne atrage atenția doar atunci când este relevant și potrivit.
  - Agentul poate fi găsit și accesat cu ușurință de către utilizatorii autorizați, pe orice dispozitiv sau platformă.
  - Agentul acceptă intrări și oferă rezultate multimodale (sunet, voce, text etc.).
  - Agentul poate trece fără probleme din prim-plan în fundal și de la un comportament proactiv la unul reactiv, în funcție de modul în care percepe nevoile utilizatorului.
  - Agentul poate funcționa într-un mod invizibil, însă utilizatorul poate vedea și controla traseul proceselor sale din fundal și colaborarea cu alți agenți.

### Agent (Timp)

Acesta este modul în care funcționează agentul de-a lungul timpului. Aceste principii ne ghidează în proiectarea agenților care interacționează cu trecutul, prezentul și viitorul.

- **Trecut**: Reflectarea asupra istoricului, care include atât starea, cât și contextul.
  - Agentul oferă rezultate mai relevante pe baza analizei unor date istorice mai bogate, care depășesc evenimentul, persoanele sau stările luate separat.
  - Agentul stabilește conexiuni între evenimentele din trecut și reflectează activ asupra memoriei pentru a interacționa cu situațiile prezente.
- **Prezent**: Să ofere sugestii, nu doar notificări.
  - Agentul adoptă o abordare cuprinzătoare a interacțiunii cu oamenii. Când are loc un eveniment, agentul depășește limitele unei notificări statice sau ale unei alte formalități statice. Agentul poate simplifica fluxurile sau poate genera dinamic indicii pentru a îndrepta atenția utilizatorului la momentul potrivit.
  - Agentul oferă informații în funcție de mediul contextual și de schimbările sociale și culturale, adaptându-le intenției utilizatorului.
  - Interacțiunea cu agentul poate fi graduală și poate evolua/devenind mai complexă pentru a-i ajuta pe utilizatori să-și dezvolte capacitățile pe termen lung.
- **Viitor**: Adaptare și evoluție.
  - Agentul se adaptează la diferite dispozitive, platforme și modalități.
  - Agentul se adaptează comportamentului și nevoilor de accesibilitate ale utilizatorului și poate fi personalizat în mod liber.
  - Agentul este modelat de interacțiunea continuă cu utilizatorul și evoluează prin aceasta.

### Agent (Nucleu)

Acestea sunt elementele esențiale ale proiectării unui agent.

- **Acceptarea incertitudinii și consolidarea încrederii**.
  - Este de așteptat ca agentul să aibă un anumit grad de incertitudine. Incertitudinea este un element-cheie al proiectării agenților.
  - Încrederea și transparența sunt elemente fundamentale ale proiectării agenților.
  - Oamenii controlează când agentul este activ/și inactiv, iar starea agentului este vizibilă în permanență.

## Recomandări pentru implementarea acestor principii

Când aplici principiile de proiectare de mai sus, urmează aceste recomandări:

1. **Transparență**: Informează utilizatorul că este implicat AI-ul și cum funcționează (inclusiv acțiunile anterioare), precum și cum poate oferi feedback și modifica sistemul.
2. **Control**: Permite-i utilizatorului să personalizeze sistemul, să specifice preferințe și să aibă control asupra sistemului și atributelor acestuia (inclusiv posibilitatea de a uita).
3. **Consecvență**: Urmărește să oferi experiențe multimodale consecvente pe diferite dispozitive și puncte de acces. Folosește elemente UI familiare/și UX, acolo unde este posibil (de exemplu, pictograma unui microfon pentru interacțiunea vocală) și redu cât mai mult posibil efortul cognitiv al clientului (de exemplu, urmărește să oferi răspunsuri concise, elemente vizuale și conținut de tipul „Află mai multe”).

## Cum să proiectezi un agent de călătorie folosind aceste principii și recomandări

Imaginează-ți că proiectezi un agent de călătorie. Iată cum ai putea aborda utilizarea principiilor și recomandărilor de proiectare:

1. **Transparență** – Informează utilizatorul că agentul de călătorie este un agent bazat pe AI. Oferă câteva instrucțiuni de bază despre cum să înceapă (de exemplu, un mesaj de salut, exemple de solicitări). Documentează clar aceste informații pe pagina produsului. Afișează lista solicitărilor pe care le-a făcut utilizatorul în trecut. Explică clar cum poate oferi feedback (aprecieri pozitive și negative, butonul „Trimite feedback” etc.). Explică în mod clar dacă agentul are restricții de utilizare sau de subiect.
2. **Control** – Asigură-te că utilizatorul știe cum poate modifica agentul după ce acesta a fost creat, de exemplu, modificând solicitarea de sistem. Permite-i utilizatorului să aleagă cât de detaliat este agentul, stilul de scriere și orice restricții privind subiectele pe care agentul nu ar trebui să le abordeze. Permite-i utilizatorului să vizualizeze și să șteargă orice fișiere sau date asociate, solicitări și conversații anterioare.
3. **Consecvență** – Asigură-te că pictogramele pentru Partajare solicitare, adăugarea unui fișier sau a unei fotografii și etichetarea unei persoane sau a unui element sunt standard și ușor de recunoscut. Folosește pictograma agrafei pentru a indica încărcarea unui fișier/partajat cu agentul și o pictogramă de imagine pentru a indica încărcarea elementelor grafice.

## Exemple de cod

Folosește aceeași autentificare CLI, același proiect Foundry și aceeași implementare a modelului ca în lecțiile 01 și 02. Dacă apare o eroare de acreditări, verifică [rolul în tenant, abonament și proiect](../00-course-setup/README.md#verify-your-setup) înainte de a schimba conturile.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Ai mai multe întrebări despre modelele de proiectare agentică pentru AI?

Alătură-te [serverului Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) pentru a întâlni alți cursanți, a participa la sesiuni de consultanță și a primi răspunsuri la întrebările tale despre agenții AI.

## Resurse suplimentare

- <a href="https://openai.com" target="_blank">Practici pentru guvernanța sistemelor de AI agentică | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Proiectul HAX Toolkit - Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Trusa de instrumente pentru AI responsabilă</a>

## Lecția anterioară

[Explorarea cadrelor de lucru agentice](../02-explore-agentic-frameworks/README.md)

## Lecția următoare

[Model de proiectare pentru utilizarea instrumentelor](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->