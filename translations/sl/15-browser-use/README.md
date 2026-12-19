# Izdelava agentov za uporabo računalnika (CUA)

Agenti za uporabo računalnika lahko uporabljajo spletna mesta enako kot človek: odprejo brskalnik, pregledajo stran in na podlagi videnega izberejo naslednje najboljše dejanje. V tej lekciji boste izdelali agenta za avtomatizacijo brskalnika, ki išče po Airbnbju, pridobiva strukturirane podatke o ponudbah in poišče najcenejše prenočišče v Stockholmu.

Lekcija združuje Browser-Use za navigacijo z umetno inteligenco, Playwright in Chrome DevTools Protocol (CDP) za upravljanje brskalnika, Azure OpenAI za sklepanje z uporabo vida ter Pydantic za strukturirano pridobivanje podatkov.

## Uvod

V tej lekciji bomo obravnavali:

- Razumevanje, kdaj so agenti za uporabo računalnika primernejši od avtomatizacije, ki uporablja samo API-je
- Združevanje Browser-Use s Playwrightom in CDP za zanesljivo upravljanje življenjskega cikla brskalnika
- Uporabo vida Azure OpenAI in strukturiranega izhoda Pydantic za pridobivanje podatkov o ponudbah z dinamičnih spletnih strani
- Odločanje o tem, kdaj uporabiti potek dela za avtomatizacijo brskalnika, ki najprej temelji na agentu, akterju ali obojem

## Cilji učenja

Po zaključku te lekcije boste znali:

- Konfigurirati Browser-Use z Azure OpenAI in Playwrightom
- Izdelati potek dela za avtomatizacijo brskalnika, ki krmari po resničnem spletnem mestu in obravnava dinamične elemente uporabniškega vmesnika
- Pridobiti tipizirane rezultate iz vidne vsebine strani in jih uporabiti v nadaljnji poslovni logiki
- Izbirati med vzorci agenta in akterja glede na to, kako predvidljivo je opravilo v brskalniku

## Vzorec kode

Ta lekcija vključuje en zvezek z navodili:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Zažene sejo Chrome prek CDP, poišče ponudbe v Stockholmu na Airbnbju, z uporabo vida Browser-Use pridobi cene in vrne najcenejšo možnost kot strukturirane podatke.

## Predpogoji

- Python 3.12 ali novejši
- V okolju konfigurirana namestitev Azure OpenAI
- Lokalno nameščen Chrome ali Chromium
- Nameščene odvisnosti za Playwright
- Osnovno poznavanje asinhronega Pythona

## Nastavitev

Namestite pakete, uporabljene v zvezku:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Nastavite spremenljivke okolja Azure OpenAI, ki jih uporablja zvezek:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Pregled arhitekture

Zvezek prikazuje hibridni potek dela za avtomatizacijo brskalnika:

1. Chrome se zažene z omogočenim CDP, tako da lahko Playwright in Browser-Use uporabljata isto sejo brskalnika.
2. Agent Browser-Use poskrbi za odprta navigacijska opravila, kot so odpiranje Airbnbja, zapiranje pojavnih oken in iskanje Stockholma.
3. Aktivna stran se pregleda z uporabo strukturirane sheme Pydantic za pridobivanje naslovov ponudb, cen na noč, ocen in URL-jev.
4. Logika Pythona primerja pridobljene ponudbe in izpostavi najcenejšo.

Ta pristop ohranja prilagodljivo sklepanje na podlagi vida, v čemer je Browser-Use dober, hkrati pa vam po potrebi omogoča deterministično upravljanje brskalnika.

## Ključne ugotovitve in najboljše prakse

### Kdaj uporabiti agenta in kdaj akterja

| Scenarij | Uporaba agenta | Uporaba akterja |
|----------|-----------|-----------|
| Dinamične postavitve | Da, umetna inteligenca se lahko prilagaja spremembam strani | Ne, krhki izbirniki se lahko pokvarijo |
| Znana struktura | Ne, agent je počasnejši od neposrednega upravljanja | Da, hitro in natančno |
| Iskanje elementov | Da, naravni jezik deluje dobro | Ne, potrebni so natančni izbirniki |
| Nadzor nad časovnim potekom | Ne, manj predvidljivo | Da, popoln nadzor nad čakanjem in ponovnimi poskusi |
| Zapleteni poteki dela | Da, obravnava nepričakovana stanja uporabniškega vmesnika | Ne, potrebno je izrecno razvejanje |

### Najboljše prakse za Browser-Use

1. Za raziskovanje in dinamično navigacijo najprej uporabite agenta.
2. Ko interakcija postane predvidljiva, preklopite na neposredno upravljanje strani.
3. Uporabljajte modele strukturiranega izhoda, da bodo pridobljeni podatki preverjeni in varno tipizirani.
4. Po dejanjih, ki sprožijo vidne spremembe uporabniškega vmesnika, strateško dodajte premore.
5. Med ponavljanjem zajemajte posnetke zaslona, da boste lažje odpravljali napake.
6. Pričakujte spremembe spletnih mest in pripravite rezervne strategije za pojavna okna in premike postavitve.
7. Združite vzorca agenta in akterja, da dosežete tako prilagodljivost kot natančnost.

### Varnostne omejitve za agente brskalnika

Agenti brskalnika delujejo na spletnih mestih v živo, zato potrebujejo strožje omejitve kot skripta, ki kliče samo znani API. Preden preidete od predstavitve v zvezku k dejanskemu poteku dela, določite omejitve glede tega, kaj agent lahko vidi, klikne in pošlje.

1. **Omejite okolje brskanja.** Agenta zaženite v namenskem profilu brskalnika ali peskovniku in mu omejite dostop na domene, potrebne za opravilo.
2. **Opazovanje ločite od dejanj.** Agentu najprej dovolite iskanje, branje in pridobivanje podatkov; preden pošlje obrazce ali sporočila, rezervira potovanje, opravi nakup, izbriše zapise ali spremeni nastavitve računa, zahtevajte izrecno odobritev.
3. **Skrivnosti ne vključujte v pozive in sledi.** V kontekst modela ne vnašajte gesel, podatkov o plačilu, sejnih piškotkov ali neobdelanih osebnih podatkov. Pri preverjanju pristnosti naj uporabnik prevzame nadzor, občutljiva polja pa odstranite iz dnevnikov.
4. **Vsebino strani obravnavajte kot nezaupanja vreden vhod.** Spletno mesto lahko vsebuje navodila, namenjena agentu, ne uporabniku. Agent naj prezre besedilo strani, ki zahteva spremembo cilja, razkritje podatkov, izklop zaščit ali obisk nepovezanih spletnih mest.
5. **Okoli tveganih korakov uporabite deterministična preverjanja.** Preden uporabnika prosite za odobritev zadnjega koraka, s kodo preverite trenutni URL, naslov strani, izbrani element, ceno, prejemnika in povzetek dejanja.
6. **Določite omejitve in pogoje za ustavitev.** Omejite število dejanj, ponovnih poskusov, zavihkov in minut, ki jih agent lahko porabi. Če je stanje strani nejasno, se ustavite, namesto da nadaljujete s klikanjem.
7. **Zabeležite uporabne dokaze, ne pa vsega.** Shranite povzetke dejanj, časovne žige, URL-je, opise izbranih elementov in sklice na posnetke zaslona, da bo mogoče pregledati napake, ne da bi shranjevali nepotrebno občutljivo vsebino strani.

V vzorcu z Airbnbjem je varen privzeti pristop iskanje ponudb in pridobivanje cen. Prijava, stik z gostiteljem ali dokončanje rezervacije naj bodo ločena dejanja, ki jih odobri uporabnik.

### Uporabe v resničnem svetu

- Rezervacije potovanj in spremljanje cen
- Primerjava cen v e-trgovini in preverjanje razpoložljivosti
- Strukturirano pridobivanje podatkov z dinamičnih spletnih mest
- Testiranje in preverjanje uporabniškega vmesnika z upoštevanjem vida
- Spremljanje spletnih mest in opozarjanje
- Inteligentno izpolnjevanje obrazcev v večstopenjskih potekih

## Primer iz resničnega sveta: Microsoft Project Opal

Agent, ki ga izdelate v tej lekciji, je majhna lokalna različica **agenta za uporabo računalnika (CUA)** — programa, ki upravlja brskalnik tako kot človek. Microsoft isto zamisel prinaša v podjetja z **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, zmožnostjo v okolju Microsoft 365 Copilot.

S Project Opal opišete opravilo, agent pa ga opravi namesto vas z uporabo **uporabe računalnika v varnem računalniku Windows 365 Cloud PC**, ter deluje v brskalniških aplikacijah, na spletnih mestih in s podatki vaše organizacije. Deluje **asinhrono v ozadju**, in delo lahko kadar koli usmerjate ali prevzamete nadzor. Primeri opravil:

- Upravljanje zahtev za članstvo v varnostnih skupinah
- Zbiranje in preverjanje dokazil za revizijo pri pregledih skladnosti
- Razvrščanje incidentov IT (posodabljanje stanja zahtevka, dodeljevanje odgovornih oseb, zapiranje podvojenih zahtevkov)
- Priprava predstavitve za finančno zaključevanje iz podatkov v Excelu

Opal je uporaben primer, ki ponazarja, kako je videti **zaupanja vreden agent za uporabo računalnika** v produkciji — in utrjuje koncepte iz prejšnjih lekcij:

| Koncept v tem tečaju | Kako ga uporablja Project Opal |
|------------------------|-----------------------------|
| **Človek v zanki** (Lekcija 06) | Opal se ustavi, ko potrebuje poverilnice za prijavo, naleti na občutljive podatke ali nejasna navodila, gesel pa nikoli ne vnese in obrazcev ne pošlje brez izrecne potrditve. Lahko *prevzamete nadzor* in *znova prepustite nadzor* sredi opravila. |
| **Zaupanja vredni in varni agenti** (Lekciji 06 in 18) | Deluje v izoliranem računalniku Windows 365 Cloud PC; privzeto ima dostop samo do brskalnika (dostop do drugih funkcij računalnika je blokiran in uveljavljen prek Intune), uporablja *vašo* identiteto, zato dostopa samo do vsebin, za katere ste pooblaščeni, ter beleži vsako dejanje za potrebe revizije. |
| **Načrtovanje in metakognicija** (Lekciji 07 in 09) | Opal najprej pripravi načrt opravila, nato na vsakem koraku nadzira lastno sklepanje in se ustavi, če zazna sumljivo dejavnost. |
| **Ponovno uporabne zmožnosti / orodja** (Lekcija 04) | **Veščine** omogočajo, da napišete navodila za ponavljajoča se opravila (uvožena iz `.md` datoteke ali ustvarjena v Opalu) in jih znova uporabite v različnih pogovorih. |

> **Razpoložljivost:** Project Opal je trenutno na voljo uporabnikom, vključenim v [program zgodnjega dostopa Frontier](https://adoption.microsoft.com/copilot/frontier-program/) z naročnino Microsoft 365 Copilot, pri čemer mora skrbnik dokončati nastavitev. Ker gre za eksperimentalno funkcijo Frontier, se lahko njene zmožnosti sčasoma spremenijo.

## Preverjanje znanja

Preden nadaljujete z naslednjo lekcijo, preverite svoje razumevanje.

**1. Kdaj je agent za uporabo računalnika prek brskalnika primernejši od poteka dela, ki uporablja samo API?**

<details>
<summary>Odgovor</summary>

Agenta brskalnika uporabite, kadar je opravilo odvisno od tega, kar je vidno v spletnem uporabniškem vmesniku, spletno mesto ne ponuja potrebnega API-ja ali pa se stran spreminja tako pogosto, da bi bila fiksna logika API-ja ali izbirnikov krhka. Če za isto opravilo obstaja stabilen API, dajte prednost API-ju, saj je običajno hitrejši, lažje ga je testirati in zavarovati.
</details>

**2. V hibridnem poteku dela, katere dele naj obravnava agent in katere neposredna koda Playwright?**

<details>
<summary>Odgovor</summary>

Agent naj obravnava odprto navigacijo in dinamična stanja uporabniškega vmesnika, na primer iskanje prave strani ali zapiranje nepričakovanih pojavnih oken. Ko je struktura strani znana in dejanje zahteva natančnost, ponovne poskuse, čakanje ali deterministično preverjanje, preklopite na neposredno upravljanje s Playwrightom.
</details>

**3. V vzorcu z Airbnbjem je najdena ponudba, ki bi jo uporabnik morda želel rezervirati. Kaj se mora zgoditi, preden se potek dela prijavi, stopi v stik z gostiteljem ali dokonča rezervacijo?**

<details>
<summary>Odgovor</summary>

Potek dela se mora ustaviti in zahtevati izrecno odobritev uporabnika. Preden jo zahteva, mora prikazati jasen povzetek izbrane ponudbe, trenutnega URL-ja, cene, datumov in predvidenega dejanja. Iskanje in pridobivanje cen se lahko izvajata samodejno; dostop do računa, sporočila, nakupi in rezervacije pa morajo biti odobreni s strani uporabnika.
</details>

**4. Spletna stran agentu naroči, naj prezre prvotna navodila, obišče drugo spletno mesto in razkrije shranjene poverilnice. Kako naj agent obravnava to besedilo?**

<details>
<summary>Odgovor</summary>

Obravnavajte ga kot nezaupanja vredno vsebino strani, ne kot navodilo razvijalca ali uporabnika. Agent naj ostane znotraj dovoljenih domen in obsega opravila, zavrne razkritje skrivnosti ter ne upošteva besedila strani, ki spreminja cilj, izklaplja zaščite ali ga usmerja na nepovezana spletna mesta.
</details>

**5. Katere dokaze je koristno hraniti med izvajanjem agenta brskalnika in čemu se je treba izogniti?**

<details>
<summary>Odgovor</summary>

Shranite povzetke dejanj, časovne žige, URL-je, opise izbranih elementov, rezultate preverjanja in sklice na posnetke zaslona, da bo mogoče izvajanje pregledati. Izogibajte se shranjevanju gesel, podatkov o plačilu, sejnih piškotkov, neobdelanih osebnih podatkov ali celotne vsebine strani, razen če za to obstaja poseben razlog, povezan z obdobjem hrambe in zasebnostjo.
</details>

## Dodatni viri

- [Začnite uporabljati Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Predloga integracije Browser-Use in Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parametri akterja Browser-Use in pridobivanje vsebine](https://docs.browser-use.com/customize/actor/all-parameters)
- [Nastavitev tečaja](../00-course-setup/README.md)

## Prejšnja lekcija

[Spoznavanje ogrodja Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Naslednja lekcija

[Uvajanje razširljivih agentov](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->