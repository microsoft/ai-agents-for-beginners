[![Uvod u AI agente](../../../translated_images/hr/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknite sliku iznad da biste pogledali videozapis ove lekcije)_

# Uvod u AI agente i primjeri njihove primjene

Dobro došli u **AI Agents for Beginners** program! Ovaj vam tečaj pruža temeljno znanje — i funkcionalni kod — koji su vam potrebni za izradu AI agenata od nule.

Navratite u <a href="https://discord.gg/kzRShWzttr" target="_blank">zajednicu Azure AI na Discordu</a> — okuplja polaznike i stručnjake za AI koji rado odgovaraju na pitanja.

Prije nego što počnemo s izradom, provjerimo razumijemo li doista što AI agent *jest* i kada ga ima smisla upotrijebiti.

---

## Uvod

U ovoj ćete lekciji naučiti:

- što su AI agenti i koje vrste postoje
- za koje su vrste zadataka AI agenti najprikladniji
- koje ćete osnovne sastavne dijelove upotrebljavati pri osmišljavanju agentskog rješenja

## Ciljevi učenja

Po završetku ove lekcije moći ćete:

- objasniti što je AI agent i po čemu se razlikuje od uobičajenog AI rješenja
- znati kada upotrijebiti AI agenta (a kada ne)
- osmisliti osnovni nacrt agentskog rješenja za problem iz stvarnog svijeta

---

## Definiranje AI agenata i vrste AI agenata

### Što su AI agenti?

Jednostavno ih možete shvatiti ovako:

> **AI agenti su sustavi koji velikim jezičnim modelima (LLM-ovima) omogućuju da doista *nešto poduzmu* — tako što im daju alate i znanje za djelovanje u svijetu, a ne samo za odgovaranje na upite.**

Pojasnimo to malo:

- **Sustav** — AI agent nije samo jedna stvar. To je skup dijelova koji djeluju zajedno. Svaki agent u osnovi ima tri sastavna dijela:
  - **Okruženje** — Prostor u kojem agent radi. Kod agenta za rezervaciju putovanja to bi bila sama platforma za rezervacije.
  - **Senzori** — Način na koji agent očitava trenutačno stanje svojeg okruženja. Naš bi agent za putovanja mogao provjeravati dostupnost hotela ili cijene letova.
  - **Aktuatori** — Način na koji agent poduzima radnje. Agent za putovanja mogao bi rezervirati sobu, poslati potvrdu ili otkazati rezervaciju.

![Što su AI agenti?](../../../translated_images/hr/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Veliki jezični modeli** — Agenti su postojali i prije LLM-ova, no upravo LLM-ovi čine suvremene agente toliko moćnima. Mogu razumjeti prirodni jezik, zaključivati na temelju konteksta i pretvoriti nejasan korisnički zahtjev u konkretan plan djelovanja.

- **Izvršavanje radnji** — Bez agentskog sustava LLM samo generira tekst. U sklopu agentskog sustava LLM može doista *izvršavati* korake — pretraživati bazu podataka, pozivati API ili slati poruku.

- **Pristup alatima** — Alati koje agent može upotrebljavati ovise o (1) okruženju u kojem se izvršava i o tome (2) koje mu je alate razvojni inženjer odlučio omogućiti. Agent za putovanja možda može pretraživati letove, ali ne i uređivati korisničke zapise — sve ovisi o tome što ste povezali.

- **Memorija i znanje** — Agenti mogu imati kratkoročnu memoriju (trenutačnog razgovora) i dugoročnu memoriju (baze podataka o korisnicima, prethodnih interakcija). Agent za putovanja mogao bi se „sjetiti” da preferirate sjedala do prozora.

---

### Različite vrste AI agenata

Agenti se ne izrađuju svi na isti način. U nastavku je pregled glavnih vrsta, uz primjer agenta za rezervaciju putovanja:

| **Vrsta agenta** | **Što radi** | **Primjer agenta za putovanja** |
|---|---|---|
| **Jednostavni reaktivni agenti** | Slijede unaprijed programirana pravila — bez memorije i planiranja. | Uoči e-poruku s pritužbom → proslijedi je korisničkoj podršci. I to je sve. |
| **Reaktivni agenti temeljeni na modelu** | Održavaju interni model svijeta i ažuriraju ga kako se stvari mijenjaju. | Prate povijesne cijene letova i označavaju rute čije su cijene iznenada porasle. |
| **Agenti temeljeni na ciljevima** | Imaju cilj i korak po korak utvrđuju kako ga ostvariti. | Rezerviraju cijelo putovanje (letove, automobil, hotel) od vaše trenutačne lokacije do odredišta. |
| **Agenti temeljeni na korisnosti** | Ne pronalaze samo *neko* rješenje, već pronalaze *najbolje* rješenje procjenjujući kompromise. | Usklađuju cijenu i praktičnost kako bi pronašli putovanje koje najbolje odgovara vašim preferencijama. |
| **Agenti koji uče** | S vremenom postaju bolji učeći iz povratnih informacija. | Prilagođavaju buduće preporuke za rezervacije na temelju rezultata anketa nakon putovanja. |
| **Hijerarhijski agenti** | Agent više razine dijeli posao na podzadatke i delegira ih agentima niže razine. | Zahtjev za „otkazivanje putovanja” dijeli se na otkazivanje leta, hotela i najma automobila — svaki podzadatak obrađuje zaseban podagent. |
| **Sustavi s više agenata (MAS)** | Više neovisnih agenata koji rade zajedno (ili se natječu). | Suradnja: zasebni agenti obrađuju hotele, letove i zabavne sadržaje. Natjecanje: više se agenata natječe za popunjavanje hotelskih soba po najboljoj cijeni. |

Microsoftove platforme klasificiraju agente i prema tome tko upravlja orkestracijom — logikom koja određuje koji se korak izvršava sljedeći. Te se mogućnosti platforme razlikuju od prethodno navedenih vrsta koje se temelje na ponašanju: vaš bi pomoćnik za putovanja mogao upotrebljavati Microsoftovu orkestraciju ili vaš vlastiti kod. Usporedite mogućnosti u odjeljku [Pregled vrsta agenata u Microsoftu u lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kada upotrebljavati AI agente

To što *možete* upotrijebiti AI agenta ne znači da biste to uvijek *trebali*. Evo situacija u kojima agenti doista dolaze do izražaja:

![Kada upotrebljavati AI agente?](../../../translated_images/hr/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemi otvorenog tipa** — Kada se koraci za rješavanje problema ne mogu unaprijed programirati. Potrebno je da LLM dinamički odredi put do rješenja.
- **Procesi s više koraka** — Zadaci koji zahtijevaju upotrebu alata tijekom više koraka, a ne samo jedno dohvaćanje ili generiranje sadržaja.
- **Poboljšavanje s vremenom** — Kada želite da sustav postane pametniji na temelju povratnih informacija korisnika ili signala iz okruženja.

Detaljnije ćemo razmotriti kada (i kada ne *treba*) upotrebljavati AI agente u lekciji **Izrada pouzdanih AI agenata** koja slijedi u ovom tečaju.

---

## Osnove agentskih rješenja

### Razvoj agenata

Prvi je korak pri izradi agenta definirati *što može raditi* — njegove alate, radnje i ponašanja.

U ovom tečaju upotrebljavamo **Microsoft Foundry Agent Service** kao glavnu platformu. Ona podržava:

- modele pružatelja kao što su OpenAI, Mistral i Meta (Llama)
- licencirane podatke pružatelja kao što je Tripadvisor
- standardizirane definicije alata OpenAPI 3.0

### Agentski obrasci

S LLM-ovima komunicirate putem upita. Kod agenata ne možete uvijek ručno izraditi svaki upit — agent mora poduzimati radnje kroz mnogo koraka. Tu na scenu stupaju **agentski obrasci** To su strategije za višekratnu upotrebu koje omogućuju skalabilnije i pouzdanije slanje upita LLM-ovima i njihovu orkestraciju.

Ovaj se tečaj temelji na najčešćim i najkorisnijim agentskim obrascima.

### Agentski okviri

Agentski okviri razvojnim inženjerima pružaju gotove predloške, alate i infrastrukturu za izradu agenata. Olakšavaju:

- povezivanje alata i mogućnosti
- praćenje rada agenta (i otklanjanje pogrešaka kada nešto pođe po zlu)
- suradnju više agenata

U ovom se tečaju usredotočujemo na **Microsoft Agent Framework (MAF)** za izradu agenata spremnih za produkciju.

---

## Primjeri koda

Prije pokretanja Pythonove bilježnice dovršite [postavljanje tečaja i provjere prijave](../00-course-setup/README.md#verify-your-setup). Dovoljan je osobni Microsoftov račun s pristupom projektu Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Imate pitanja?

Pridružite se [zajednici Microsoft Foundry na Discordu](https://discord.com/invite/ATgtXmAS5D) kako biste se povezali s drugim polaznicima, sudjelovali u otvorenim terminima za konzultacije i dobili odgovore zajednice na pitanja o AI agentima.


---

## Brzo testiranje ovog agenta (Neobavezno)

Kada naučite implementirati agente u [lekciji 16](../16-deploying-scalable-agents/README.md), možete dodati brzu provjeru ispravnosti nakon implementacije za ovu lekciju `TravelAgent` iz gotovog kataloga [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Pogledajte [`tests/README.md`](../tests/README.md) kako je pokrenuti.

---

## Prethodna lekcija

[Postavljanje tečaja](../00-course-setup/README.md)

## Sljedeća lekcija

[Istraživanje agentskih okvira](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->