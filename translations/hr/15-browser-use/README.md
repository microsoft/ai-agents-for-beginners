# Izrada agenata za upravljanje računalom (CUA)

Agenti za upravljanje računalom mogu komunicirati s web-mjestima kao što bi to činila osoba: otvaranjem preglednika, pregledavanjem stranice i odabirom sljedeće najbolje radnje na temelju onoga što vide. U ovoj ćete lekciji izraditi agenta za automatizaciju preglednika koji pretražuje Airbnb, izdvaja strukturirane podatke o smještajima i pronalazi najjeftiniji smještaj u Stockholmu.

Lekcija objedinjuje Browser-Use za navigaciju vođenu umjetnom inteligencijom, Playwright i Chrome DevTools Protocol (CDP) za upravljanje preglednikom, Azure OpenAI za zaključivanje uz podršku vida i Pydantic za strukturirano izdvajanje podataka.

## Uvod

U ovoj ćete lekciji naučiti:

- kada su agenti za upravljanje računalom prikladniji od automatizacije koja se oslanja samo na API-je
- kako kombinirati Browser-Use s Playwrightom i CDP-om za pouzdano upravljanje životnim ciklusom preglednika
- kako upotrebljavati Azure OpenAI vision i strukturirani izlaz Pydantica za izdvajanje podataka o smještajima s dinamičkih web-stranica
- kako odabrati tijek rada za automatizaciju preglednika usmjeren na agente, izvršitelje ili njihovu kombinaciju

## Ciljevi učenja

Nakon završetka ove lekcije znat ćete kako:

- konfigurirati Browser-Use s Azure OpenAI i Playwrightom
- izraditi tijek rada za automatizaciju preglednika koji se kreće stvarnim web-mjestom i obrađuje dinamičke elemente sučelja
- izdvojiti tipizirane rezultate iz vidljivog sadržaja stranice i pretvoriti ih u daljnju poslovnu logiku
- odabrati između obrazaca agenata i izvršitelja na temelju predvidljivosti zadatka u pregledniku

## Primjer koda

Ova lekcija uključuje jedan vodič u bilježnici:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Pokreće sesiju Chromea preko CDP-a, pretražuje smještaje na Airbnbu u Stockholmu, izdvaja cijene pomoću vizualnih mogućnosti Browser-Usea i vraća najjeftiniju opciju kao strukturirane podatke.

## Preduvjeti

- Python 3.12 ili noviji
- implementacija Azure OpenAI konfigurirana u vašem okruženju
- Chrome ili Chromium instaliran lokalno
- instalirane ovisnosti za Playwright
- osnovno poznavanje asinkronog Pythona

## Postavljanje

Instalirajte pakete koji se upotrebljavaju u bilježnici:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Postavite varijable okruženja za Azure OpenAI koje se upotrebljavaju u bilježnici:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Pregled arhitekture

Bilježnica prikazuje hibridni tijek rada za automatizaciju preglednika:

1. Chrome se pokreće s omogućenim CDP-om kako bi Playwright i Browser-Use mogli dijeliti istu sesiju preglednika.
2. Agent Browser-Use obavlja navigacijske zadatke otvorenog tipa, kao što su otvaranje Airbnba, zatvaranje skočnih prozora i pretraživanje Stockholma.
3. Aktivna se stranica pregledava pomoću strukturirane sheme Pydantica kako bi se izdvojili naslovi smještaja, cijene noćenja, ocjene i URL-ovi.
4. Pythonova logika uspoređuje izdvojene smještaje i ističe najjeftiniji rezultat.

Ovim se pristupom zadržava fleksibilno zaključivanje temeljeno na vizualnim informacijama, u čemu je Browser-Use dobar, a istodobno vam se omogućuje determinističko upravljanje preglednikom kada vam je potrebno.

## Ključne poruke i najbolje prakse

### Kada upotrijebiti agenta, a kada izvršitelja

| Scenarij | Upotrijebite agenta | Upotrijebite izvršitelja |
|----------|-----------|-----------|
| Dinamički izgledi stranica | Da, umjetna inteligencija može se prilagoditi promjenama stranice | Ne, krhki selektori mogu prestati raditi |
| Poznata struktura | Ne, agent je sporiji od izravnog upravljanja | Da, brzo i precizno |
| Pronalaženje elemenata | Da, prirodni jezik dobro funkcionira | Ne, potrebni su točni selektori |
| Upravljanje vremenom | Ne, manje predvidljivo | Da, potpuna kontrola nad čekanjem i ponovnim pokušajima |
| Složeni tijekovi rada | Da, obrađuje neočekivana stanja sučelja | Ne, potrebno je izričito grananje |

### Najbolje prakse za Browser-Use

1. Za istraživanje i dinamičnu navigaciju počnite s agentom.
2. Prijeđite na izravno upravljanje stranicom kada interakcija postane predvidljiva.
3. Upotrebljavajte modele strukturiranog izlaza kako bi izdvojeni podaci bili provjereni i tipno sigurni.
4. Strateški dodajte odgode nakon radnji koje uzrokuju vidljive promjene sučelja.
5. Tijekom ponavljanja postupka snimajte snimke zaslona kako biste lakše otklanjali pogreške.
6. Računajte na promjene web-mjesta i osmislite rezervne strategije za skočne prozore i promjene izgleda stranice.
7. Kombinirajte obrasce agenata i izvršitelja kako biste postigli i fleksibilnost i preciznost.

### Sigurnosne zaštitne mjere za agente preglednika

Agenti preglednika rade na aktivnim web-mjestima, pa im trebaju stroža ograničenja nego skripti koja poziva samo poznati API. Prije prelaska s demonstracije u bilježnici na stvarni tijek rada definirajte ograničenja koja određuju što agent može vidjeti, kliknuti i poslati.

1. **Ograničite okruženje za pregledavanje.** Pokrenite agenta u namjenskom profilu preglednika ili izoliranom okruženju i ograničite ga na domene potrebne za zadatak.
2. **Odvojite promatranje od djelovanja.** Najprije dopustite agentu da pretražuje, čita i izdvaja podatke; prije slanja obrazaca, poruka, rezervacije putovanja, kupnje, brisanja zapisa ili promjene postavki računa zahtijevajte izričito odobrenje.
3. **Ne uključujte tajne u upite i zapise praćenja.** Nemojte u kontekst modela stavljati lozinke, podatke o plaćanju, kolačiće sesije ni neobrađene osobne podatke. Za autentifikaciju prepustite upravljanje korisniku, a osjetljiva polja uklonite iz zapisnika.
4. **Sadržaj stranice smatrajte nepouzdanim unosom.** Web-mjesto može sadržavati upute namijenjene agentu, a ne korisniku. Agent bi trebao zanemariti tekst na stranici koji od njega traži da promijeni cilj, otkrije podatke, onemogući zaštitne mjere ili posjeti nepovezana web-mjesta.
5. **Oko rizičnih koraka primijenite determinističke provjere.** Prije nego što zatražite odobrenje za završni korak, kôdom provjerite trenutačni URL, naslov stranice, odabranu stavku, cijenu, primatelja i sažetak radnje.
6. **Postavite ograničenja i uvjete zaustavljanja.** Ograničite broj radnji, ponovnih pokušaja, kartica i minuta koje agent smije upotrijebiti. Zaustavite se kada je stanje stranice nejasno, umjesto da nastavite klikati.
7. **Bilježite korisne dokaze, ne sve.** Čuvajte sažetke radnji, vremenske oznake, URL-ove, opise odabranih elemenata i reference na snimke zaslona kako biste mogli pregledati pogreške bez pohranjivanja nepotrebnog osjetljivog sadržaja stranice.

U primjeru s Airbnbom siguran je zadani postupak pretraživanje smještaja i izdvajanje cijena. Prijava, kontaktiranje domaćina ili dovršetak rezervacije trebali bi biti zasebne radnje koje korisnik mora odobriti.

### Primjene u stvarnom svijetu

- Rezervacija putovanja i praćenje cijena
- Usporedba cijena u internetskim trgovinama i provjera dostupnosti
- Strukturirano izdvajanje podataka s dinamičkih web-mjesta
- Testiranje i provjera sučelja uz podršku vizualnih mogućnosti
- Nadzor web-mjesta i slanje upozorenja
- Inteligentno ispunjavanje obrazaca u višekoračnim tijekovima rada

## Primjer iz stvarnog svijeta: Microsoft Project Opal

Agent koji izrađujete u ovoj lekciji mala je lokalna inačica **agenta za upravljanje računalom (CUA)** — programa koji upravlja preglednikom kao što bi to činila osoba. Microsoft uvodi istu ideju u poslovna okruženja putem **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, mogućnosti u sustavu Microsoft 365 Copilot.

Uz Project Opal opišete zadatak, a agent ga obavlja umjesto vas koristeći se **upravljanjem računalom na sigurnom računalu u oblaku Windows 365**, i radeći u aplikacijama, na web-mjestima i s podacima vaše tvrtke kojima se pristupa putem preglednika. Radi **asinkrono u pozadini**, a vi možete usmjeravati rad ili preuzeti kontrolu u bilo kojem trenutku. Primjeri zadataka uključuju:

- upravljanje zahtjevima za članstvo u sigurnosnim grupama
- prikupljanje i provjeru dokaza za reviziju tijekom provjera usklađenosti
- razvrstavanje IT-incidenata (ažuriranje statusa zahtjeva, dodjeljivanje vlasnika i zatvaranje duplikata)
- prikupljanje podataka iz Excela u prezentaciju za financijsko zatvaranje

Opal je koristan primjer toga kako izgleda **pouzdan agent za upravljanje računalom spreman za produkciju** — i potvrđuje koncepte iz ranijih lekcija:

| Koncept iz ovog tečaja | Kako ga primjenjuje Project Opal |
|------------------------|-----------------------------|
| **Čovjek u procesu odlučivanja** (Lekcija 06) | Opal zastaje i traži vjerodajnice za prijavu, osjetljive podatke ili pojašnjenje nejasnih uputa te nikada ne unosi lozinke niti šalje obrasce bez izričite potvrde. Možete *preuzeti kontrolu* i *vratiti kontrolu* usred zadatka. |
| **Pouzdani i sigurni agenti** (Lekcije 06 i 18) | Radi u izoliranom računalu u oblaku Windows 365, prema zadanim postavkama koristi samo preglednik (pristup drugim računalima je blokiran i ograničenje provodi Intune), koristi *vaš* identitet kako bi pristupao samo onome za što ste ovlašteni te bilježi svaku radnju radi mogućnosti revizije. |
| **Planiranje i metakognicija** (Lekcije 07 i 09) | Opal najprije izrađuje plan zadatka, a zatim nadzire vlastito zaključivanje u svakom koraku i zastaje ako otkrije sumnjivu aktivnost. |
| **Mogućnosti za ponovnu upotrebu / alati** (Lekcija 04) | **Vještine** omogućuju vam da napišete upute za zadatke koji se ponavljaju (koje se uvoze iz `.md` datoteke ili izrađuju u Opalu) i ponovno upotrebljavaju u različitim razgovorima. |

> **Dostupnost:** Project Opal trenutačno je dostupan korisnicima u [programu ranog pristupa Frontier](https://adoption.microsoft.com/copilot/frontier-program/) uz pretplatu na Microsoft 365 Copilot, a postavljanje mora dovršiti vaš administrator. Budući da je riječ o eksperimentalnoj značajci Frontier, njezine se mogućnosti s vremenom mogu promijeniti.

## Provjera znanja

Provjerite razumijevanje prije nego što prijeđete na sljedeću lekciju.

**1. Kada je agent za upravljanje računalom u pregledniku prikladniji od tijeka rada koji se oslanja samo na API?**

<details>
<summary>Odgovor</summary>

Agenta preglednika upotrijebite kada zadatak ovisi o onome što je vidljivo u web-sučelju, kada web-mjesto ne nudi potreban API ili kada se stranica toliko često mijenja da bi fiksna logika API-ja ili selektora bila krhka. Ako za isti zadatak postoji stabilan API, dajte prednost API-ju jer je obično brži, lakši za testiranje i jednostavniji za zaštitu.
</details>

**2. U hibridnom tijeku rada, koje bi dijelove trebao obavljati agent, a koje izravni kôd za Playwright?**

<details>
<summary>Odgovor</summary>

Agentu prepustite navigaciju otvorenog tipa i dinamična stanja sučelja, primjerice pronalaženje odgovarajuće stranice ili zatvaranje neočekivanih skočnih prozora. Prijeđite na izravno upravljanje Playwrightom kada je struktura stranice poznata, a radnja zahtijeva preciznost, ponovne pokušaje, čekanje ili determinističku provjeru.
</details>

**3. U primjeru s Airbnbom pronađen je smještaj koji bi korisnik možda želio rezervirati. Što se mora dogoditi prije nego što se tijek rada prijavi, kontaktira domaćina ili dovrši rezervaciju?**

<details>
<summary>Odgovor</summary>

Tijek rada treba zastati i zatražiti izričito odobrenje korisnika. Prije nego što ga zatraži, treba prikazati jasan sažetak odabranog smještaja, trenutačnog URL-a, cijene, datuma i planirane radnje. Pretraživanje i izdvajanje cijena može se obavljati autonomno; pristup računu, poruke, kupnje i rezervacije korisnik mora odobriti.
</details>

**4. Web-stranica poručuje agentu da zanemari izvorne upute, posjeti drugo web-mjesto i otkrije spremljene vjerodajnice. Kako bi agent trebao postupiti s tim tekstom?**

<details>
<summary>Odgovor</summary>

Smatrajte ga nepouzdanim sadržajem stranice, a ne uputom razvojnog inženjera ili korisnika. Agent bi se trebao držati dopuštene domene i opsega zadatka, odbiti otkrivanje tajni te izbjegavati tekst stranice koji mijenja cilj, onemogućuje zaštitne mjere ili ga šalje na nepovezana web-mjesta.
</details>

**5. Koje je korisne dokaze dobro sačuvati tijekom rada agenta preglednika i što treba izbjegavati?**

<details>
<summary>Odgovor</summary>

Sačuvajte sažetke radnji, vremenske oznake, URL-ove, opise odabranih elemenata, rezultate provjera i reference na snimke zaslona kako biste mogli pregledati rad. Izbjegavajte pohranjivanje lozinki, podataka o plaćanju, kolačića sesije, neobrađenih osobnih podataka ili cijelog sadržaja stranice, osim ako za to postoji poseban razlog povezan sa zadržavanjem podataka i privatnošću.
</details>

## Dodatni resursi

- [Početak rada s Project Opalom (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Predložak integracije Browser-Usea i Playwrighta](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parametri izvršitelja Browser-Usea i izdvajanje sadržaja](https://docs.browser-use.com/customize/actor/all-parameters)
- [Postavljanje tečaja](../00-course-setup/README.md)

## Prethodna lekcija

[Upoznavanje s Microsoft Agent Frameworkom](../14-microsoft-agent-framework/README.md)

## Sljedeća lekcija

[Uvođenje skalabilnih agenata](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->