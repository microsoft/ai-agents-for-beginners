# Construirea agenților pentru utilizarea computerului (CUA)

Agenții pentru utilizarea computerului pot interacționa cu site-urile web la fel ca o persoană: deschid un browser, inspectează pagina și aleg următoarea acțiune potrivită pe baza informațiilor pe care le văd. În această lecție, vei construi un agent de automatizare a browserului care caută pe Airbnb, extrage date structurate despre anunțuri și identifică cea mai ieftină cazare din Stockholm.

Lecția combină Browser-Use pentru navigarea asistată de AI, Playwright și protocolul Chrome DevTools (CDP) pentru controlul browserului, Azure OpenAI pentru raționament bazat pe imagini și Pydantic pentru extragerea structurată.

## Introducere

În această lecție vei învăța despre:

- Înțelegerea situațiilor în care agenții pentru utilizarea computerului sunt mai potriviți decât automatizarea exclusiv prin API
- Combinarea Browser-Use cu Playwright și CDP pentru gestionarea fiabilă a ciclului de viață al browserului
- Utilizarea Azure OpenAI Vision și a rezultatelor structurate Pydantic pentru extragerea datelor despre anunțuri de pe pagini web dinamice
- Alegerea unui flux de lucru de automatizare a browserului bazat în primul rând pe agent, pe actor sau unul hibrid

## Obiective de învățare

După parcurgerea acestei lecții, vei ști cum să:

- Configurezi Browser-Use cu Azure OpenAI și Playwright
- Construiești un flux de automatizare a browserului care navighează pe un site real și gestionează elementele dinamice ale interfeței
- Extragi rezultate tipizate din conținutul vizibil al paginii și le transformi în logică de afaceri pentru pașii următori
- Alegi între modelele agent și actor în funcție de cât de predictibilă este sarcina din browser

## Exemplu de cod

Această lecție include un tutorial în notebook:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Lansează o sesiune Chrome prin CDP, caută anunțuri Airbnb în Stockholm, extrage prețurile folosind viziunea Browser-Use și returnează cea mai ieftină opțiune ca date structurate.

## Cerințe preliminare

- Python 3.12+
- O implementare Azure OpenAI configurată în mediul tău
- Chrome sau Chromium instalat local
- Dependențe Playwright instalate
- Cunoștințe de bază despre Python asincron

## Configurare

Instalează pachetele folosite în notebook:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Setează variabilele de mediu Azure OpenAI folosite de notebook:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Prezentare generală a arhitecturii

Notebook-ul demonstrează un flux hibrid de automatizare a browserului:

1. Chrome pornește cu CDP activat, astfel încât Playwright și Browser-Use să poată partaja aceeași sesiune de browser.
2. Un agent Browser-Use gestionează sarcini de navigare deschise, precum accesarea Airbnb, închiderea ferestrelor pop-up și căutarea în Stockholm.
3. Pagina activă este inspectată cu o schemă Pydantic structurată, pentru a extrage titlurile anunțurilor, prețurile pe noapte, evaluările și URL-urile.
4. Logica Python compară anunțurile extrase și evidențiază cel mai ieftin rezultat.

Această abordare păstrează raționamentul flexibil, bazat pe viziune, la care Browser-Use se pricepe, oferindu-ți totodată control determinist asupra browserului atunci când ai nevoie.

## Concluzii principale și bune practici

### Când să folosești un agent și când un actor

| Scenariu | Folosește un agent | Folosește un actor |
|----------|-----------|-----------|
| Aspecte dinamice | Da, AI se poate adapta la modificările paginii | Nu, selectorii fragili se pot defecta |
| Structură cunoscută | Nu, un agent este mai lent decât controlul direct | Da, rapid și precis |
| Găsirea elementelor | Da, limbajul natural funcționează bine | Nu, sunt necesari selectori exacți |
| Controlul temporizării | Nu, este mai puțin predictibil | Da, control complet asupra așteptărilor și reîncercărilor |
| Fluxuri de lucru complexe | Da, gestionează stări neașteptate ale interfeței | Nu, necesită ramificare explicită |

### Bune practici pentru Browser-Use

1. Începe cu un agent pentru explorare și navigare dinamică.
2. Treci la controlul direct al paginii când interacțiunea devine predictibilă.
3. Folosește modele de rezultate structurate pentru ca datele extrase să fie validate și sigure din perspectiva tipurilor.
4. Adaugă întârzieri în mod strategic după acțiunile care declanșează modificări vizibile ale interfeței.
5. Capturează capturi de ecran în timpul iterațiilor, pentru a putea depana mai ușor erorile.
6. Așteaptă-te ca site-urile să se schimbe și concepe strategii de rezervă pentru ferestre pop-up și modificări de aspect.
7. Combină modelele agent și actor pentru a obține atât flexibilitate, cât și precizie.

### Măsuri de siguranță pentru agenții de browser

Agenții de browser operează pe site-uri web active, așa că au nevoie de limite mai stricte decât un script care apelează doar un API cunoscut. Înainte de a trece de la o demonstrație în notebook la un flux de lucru real, definește controalele privind ceea ce agentul poate vedea, accesa prin clic și trimite.

1. **Limitează mediul de navigare.** Rulează agentul într-un profil de browser dedicat sau într-un mediu izolat și limitează-l la domeniile necesare sarcinii.
2. **Separă observarea de acțiune.** Permite-i agentului să caute, să citească și să extragă date mai întâi; solicită o aprobare explicită înainte de a trimite formulare sau mesaje, de a rezerva călătorii, de a face achiziții, de a șterge înregistrări ori de a modifica setările contului.
3. **Ține secretele în afara prompturilor și a jurnalelor de execuție.** Nu include parole, detalii de plată, cookie-uri de sesiune sau date personale brute în contextul modelului. Lasă utilizatorul să preia controlul pentru autentificare și redactează câmpurile sensibile din jurnale.
4. **Tratează conținutul paginii ca intrare de neîncredere.** Un site web poate conține instrucțiuni destinate agentului, nu utilizatorului. Agentul ar trebui să ignore textul din pagină care îi cere să-și schimbe obiectivul, să dezvăluie date, să dezactiveze măsurile de protecție sau să acceseze site-uri fără legătură.
5. **Folosește verificări deterministe în jurul pașilor riscanți.** Verifică URL-ul curent, titlul paginii, elementul selectat, prețul, destinatarul și rezumatul acțiunii cu ajutorul codului înainte de a cere utilizatorului să aprobe pasul final.
6. **Stabilește limite și condiții de oprire.** Limitează numărul de acțiuni, reîncercări, file și minute pe care le poate folosi agentul. Oprește-te dacă starea paginii este ambiguă, în loc să continui să dai clic.
7. **Înregistrează dovezi utile, nu totul.** Păstrează rezumatele acțiunilor, marcajele temporale, URL-urile, descrierile elementelor selectate și referințele la capturile de ecran, astfel încât erorile să poată fi analizate fără a stoca inutil conținut sensibil al paginilor.

În exemplul Airbnb, opțiunea sigură implicită este să cauți anunțuri și să extragi prețurile. Autentificarea, contactarea unei gazde sau finalizarea unei rezervări ar trebui să fie acțiuni separate, aprobate de utilizator.

### Aplicații din lumea reală

- Rezervări de călătorii și monitorizarea prețurilor
- Compararea prețurilor și verificarea disponibilității în comerțul electronic
- Extragerea structurată de date de pe site-uri dinamice
- Testarea și verificarea interfețelor cu ajutorul viziunii
- Monitorizarea și alertarea pentru site-uri web
- Completarea inteligentă a formularelor în fluxuri cu mai mulți pași

## Exemplu din lumea reală: Microsoft Project Opal

Agentul pe care îl construiești în această lecție este o versiune locală simplificată a unui **agent pentru utilizarea computerului (CUA)** — un program care controlează un browser așa cum ar face-o o persoană. Microsoft aduce aceeași idee în mediul enterprise prin **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, o funcționalitate din Microsoft 365 Copilot.

Cu Project Opal, descrii o sarcină, iar agentul o execută în numele tău folosind **utilizarea computerului pe un PC Cloud Windows 365 securizat**, și operând în aplicațiile, site-urile și datele din browser ale organizației tale. Acesta funcționează **asincron, în fundal**, iar tu poți ghida activitatea sau poți prelua controlul în orice moment. Exemple de sarcini:

- Gestionarea solicitărilor de apartenență la grupuri de securitate
- Colectarea și validarea dovezilor de audit pentru evaluările de conformitate
- Triajul incidentelor IT (actualizarea stării tichetelor, atribuirea responsabililor, închiderea duplicatelor)
- Compilarea datelor Excel într-o prezentare pentru închiderea financiară

Opal este un reper util pentru a vedea cum arată un agent de **utilizare a computerului fiabil, pregătit pentru producție** — și reia concepte din lecțiile anterioare:

| Concept din acest curs | Cum îl aplică Project Opal |
|------------------------|-----------------------------|
| **Intervenție umană în buclă** (Lecția 06) | Opal se oprește pentru a solicita date de autentificare, date sensibile sau clarificarea instrucțiunilor ambigue și nu introduce niciodată parole și nu trimite formulare fără confirmare explicită. Poți *Prelua controlul* și *Reda controlul* în timpul sarcinii. |
| **Agenți de încredere și siguri** (Lecțiile 06 și 18) | Rulează pe un PC Cloud Windows 365 izolat și, în mod implicit, funcționează doar în browser (accesul la alte componente ale computerului este blocat și impus prin Intune), folosește *identitatea ta* astfel încât să acceseze doar resursele pentru care ești autorizat și înregistrează fiecare acțiune pentru auditabilitate. |
| **Planificare și metacogniție** (Lecțiile 07 și 09) | Opal generează mai întâi un plan pentru sarcină, apoi își supraveghează propriul raționament la fiecare pas și se oprește dacă detectează activități suspecte. |
| **Capabilități reutilizabile / instrumente** (Lecția 04) | **Abilitățile** îți permit să scrii instrucțiuni pentru sarcini repetitive (importate dintr-un `.md` fișier sau create cu Opal) și să le reutilizezi în conversații. |

> **Disponibilitate:** Project Opal este disponibil în prezent pentru utilizatorii din [programul de acces anticipat Frontier](https://adoption.microsoft.com/copilot/frontier-program/) care au un abonament Microsoft 365 Copilot, iar administratorul trebuie să finalizeze configurarea. Fiind o funcționalitate Frontier experimentală, capabilitățile se pot schimba în timp.

## Verificarea cunoștințelor

Verifică-ți înțelegerea înainte de a trece la lecția următoare.

**1. Când este un agent pentru utilizarea computerului, bazat pe browser, mai potrivit decât un flux de lucru exclusiv prin API?**

<details>
<summary>Răspuns</summary>

Folosește un agent de browser când sarcina depinde de ceea ce este vizibil într-o interfață web, când site-ul nu oferă API-ul necesar sau când pagina se schimbă atât de des încât logica fixă bazată pe API-uri sau selectori ar fi fragilă. Dacă există un API stabil pentru aceeași sarcină, preferă API-ul, deoarece de obicei este mai rapid, mai ușor de testat și mai ușor de securizat.
</details>

**2. Într-un flux de lucru hibrid, ce părți ar trebui să gestioneze agentul și ce părți ar trebui să fie gestionate de cod Playwright direct?**

<details>
<summary>Răspuns</summary>

Lasă agentul să gestioneze navigarea deschisă și stările dinamice ale interfeței, cum ar fi găsirea paginii potrivite sau închiderea ferestrelor pop-up neașteptate. Treci la controlul direct prin Playwright când structura paginii este cunoscută, iar acțiunea necesită precizie, reîncercări, așteptări sau validare deterministă.
</details>

**3. Exemplul Airbnb găsește un anunț pe care utilizatorul ar putea dori să-l rezerve. Ce ar trebui să se întâmple înainte ca fluxul de lucru să se autentifice, să contacteze o gazdă sau să finalizeze o rezervare?**

<details>
<summary>Răspuns</summary>

Fluxul de lucru ar trebui să se oprească și să solicite aprobarea explicită a utilizatorului. Înainte de solicitare, ar trebui să afișeze un rezumat clar al anunțului selectat, URL-ului curent, prețului, datelor și acțiunii vizate. Căutarea și extragerea prețurilor pot fi autonome; accesul la cont, mesajele, achizițiile și rezervările ar trebui aprobate de utilizator.
</details>

**4. O pagină web îi spune agentului să ignore instrucțiunile inițiale, să acceseze alt site și să dezvăluie datele de autentificare salvate. Cum ar trebui să trateze agentul acel text?**

<details>
<summary>Răspuns</summary>

Tratează-l ca pe un conținut de neîncredere al paginii, nu ca pe o instrucțiune de la dezvoltator sau utilizator. Agentul ar trebui să rămână în limitele domeniului și ale sarcinii permise, să refuze dezvăluirea secretelor și să evite să urmeze textul din pagină care schimbă obiectivul, dezactivează măsurile de protecție sau îl trimite către site-uri fără legătură.
</details>

**5. Ce dovezi este util să păstrezi când rulează un agent de browser și ce ar trebui evitat?**

<details>
<summary>Răspuns</summary>

Păstrează rezumatele acțiunilor, marcajele temporale, URL-urile, descrierile elementelor selectate, rezultatele validărilor și referințele la capturile de ecran, astfel încât execuția să poată fi analizată. Evită să stochezi parole, detalii de plată, cookie-uri de sesiune, date personale brute sau conținutul integral al paginilor, cu excepția cazului în care există un motiv specific legat de păstrarea datelor și confidențialitate.
</details>

## Resurse suplimentare

- [Începe să folosești Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Șablon de integrare Browser-Use cu Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parametrii actorului Browser-Use și extragerea de conținut](https://docs.browser-use.com/customize/actor/all-parameters)
- [Configurarea cursului](../00-course-setup/README.md)

## Lecția anterioară

[Explorarea Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Lecția următoare

[Implementarea agenților scalabili](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->