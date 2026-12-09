[![Uvod u AI agente](../../../translated_images/hr/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknite gornju sliku da biste pogledali videozapis za ovu lekciju)_

# Uvod u AI agente i slučajevi upotrebe agenata

Dobro došli na tečaj **AI agenti za početnike**! Ovaj tečaj pruža vam temeljno znanje — i funkcionalan kod — kako biste počeli izrađivati AI agente od nule.

Navratite i pozdravite nas u <a href="https://discord.gg/kzRShWzttr" target="_blank">zajednici Azure AI na Discordu</a> — puna je polaznika i razvojnih inženjera AI-ja koji rado odgovaraju na pitanja.

Prije nego što počnemo izrađivati, pobrinimo se da doista razumijemo što je AI agent i kada ga ima smisla upotrijebiti.

---

## Uvod

Ova lekcija obuhvaća:

- Što su AI agenti i koje vrste postoje
- Za koje su vrste zadataka AI agenti najprikladniji
- Osnovne sastavne dijelove koje ćete koristiti pri osmišljavanju agentskog rješenja

## Ciljevi učenja

Na kraju ove lekcije trebali biste moći:

- Objasniti što je AI agent i po čemu se razlikuje od uobičajenog AI rješenja
- Znati kada se odlučiti za AI agenta (a kada ne)
- Osmisliti osnovni dizajn agentskog rješenja za problem iz stvarnog svijeta

---

## Definicija AI agenata i vrste AI agenata

### Što su AI agenti?

Evo jednostavnog načina da o tome razmišljate:

> **AI agenti su sustavi koji velikim jezičnim modelima (LLM-ovima) omogućuju da zaista *rade stvari* — dajući im alate i znanje za djelovanje u svijetu, a ne samo za odgovaranje na upite.**

Razložimo to:

- **Sustav** — AI agent nije samo jedna stvar. To je skup dijelova koji rade zajedno. U svojoj je srži svaki agent sastavljen od triju dijelova:
  - **Okruženje** — Prostor u kojem agent radi. Za agenta za rezervaciju putovanja to bi bila sama platforma za rezervacije.
  - **Senzori** — Način na koji agent očitava trenutačno stanje svojeg okruženja. Naš agent za putovanja mogao bi provjeravati dostupnost hotela ili cijene letova.
  - **Aktuatori** — Način na koji agent poduzima radnje. Agent za putovanja mogao bi rezervirati sobu, poslati potvrdu ili otkazati rezervaciju.

![Što su AI agenti?](../../../translated_images/hr/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Veliki jezični modeli** — Agenti su postojali i prije LLM-ova, ali upravo oni čine moderne agente toliko moćnima. Mogu razumjeti prirodni jezik, zaključivati o kontekstu i pretvoriti neodređen korisnički zahtjev u konkretan plan djelovanja.

- **Izvršavanje radnji** — Bez agentskog sustava LLM samo generira tekst. Unutar agentskog sustava LLM može i *izvršavati* korake — pretraživati bazu podataka, pozivati API ili slati poruku.

- **Pristup alatima** — Alati koje agent može upotrebljavati ovise o (1) okruženju u kojem se izvodi i (2) onome što mu je razvojni inženjer odlučio omogućiti. Agent za putovanja možda može pretraživati letove, ali ne i uređivati korisničke zapise — sve ovisi o tome što povežete.

- **Memorija + znanje** — Agenti mogu imati kratkoročnu memoriju (trenutačni razgovor) i dugoročnu memoriju (bazu podataka o korisnicima, prošle interakcije). Agent za putovanja mogao bi „zapamtiti” da više volite sjedala do prozora.

---

### Različite vrste AI agenata

Nisu svi agenti izrađeni na isti način. Evo pregleda glavnih vrsta, uz primjer agenta za rezervaciju putovanja:

| **Vrsta agenta** | **Što radi** | **Primjer agenta za putovanja** |
|---|---|---|
| **Jednostavni refleksni agenti** | Slijede unaprijed zadana pravila — bez memorije i planiranja. | Uoči poruku e-pošte s pritužbom → proslijedi je službi za korisnike. I to je sve. |
| **Refleksni agenti temeljeni na modelu** | Održavaju interni model svijeta i ažuriraju ga kako se stvari mijenjaju. | Prate povijesne cijene letova i označavaju rute koje su odjednom postale skupe. |
| **Agenti usmjereni na cilj** | Imaju cilj i smišljaju kako ga korak po korak ostvariti. | Rezerviraju cijelo putovanje (letove, automobil, hotel), polazeći od vaše trenutačne lokacije kako bi vas odveli do odredišta. |
| **Agenti temeljeni na korisnosti** | Ne pronalaze samo *neko* rješenje — pronalaze *najbolje* rješenje vrednujući kompromise. | Usklađuju cijenu i praktičnost kako bi pronašli putovanje koje najbolje odgovara vašim željama. |
| **Agenti koji uče** | S vremenom postaju bolji učeći iz povratnih informacija. | Prilagođavaju buduće preporuke za rezervacije na temelju rezultata anketa nakon putovanja. |
| **Hijerarhijski agenti** | Agent više razine dijeli posao na podzadatke i delegira ih agentima niže razine. | Zahtjev za „otkazivanje putovanja” dijeli se na otkazivanje leta, hotela i najma automobila — za svaki je zadužen podagent. |
| **Sustavi s više agenata (MAS)** | Više neovisnih agenata radi zajedno (ili se natječe). | Suradnički: zasebni agenti brinu se o hotelima, letovima i zabavi. Natjecateljski: više se agenata natječe za popunjavanje hotelskih soba po najboljoj cijeni. |

Platforme tvrtke Microsoft klasificiraju agente i prema tome tko upravlja orkestracijom — logikom koja određuje koji se korak izvršava sljedeći. Ti se odabiri platforme razlikuju od prethodno navedenih vrsta temeljenih na ponašanju: vaš pomoćnik za putovanja mogao bi upotrebljavati Microsoftovu orkestraciju ili vaš vlastiti kod. Usporedite mogućnosti u članku [Vrste agenata u Microsoftu ukratko, u lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kada upotrebljavati AI agente

To što *možete* upotrijebiti AI agenta ne znači da biste to uvijek *trebali*. Evo situacija u kojima se agenti zaista ističu:

![Kada upotrebljavati AI agente?](../../../translated_images/hr/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Problemi otvorenog tipa** — Kada se koraci za rješavanje problema ne mogu unaprijed programirati. Potrebno je da LLM dinamički pronađe put do rješenja.
- **Procesi s više koraka** — Zadaci koji zahtijevaju upotrebu alata kroz nekoliko poteza, a ne samo jedno dohvaćanje podataka ili generiranje.
- **Poboljšavanje tijekom vremena** — Kada želite da sustav postaje pametniji na temelju povratnih informacija korisnika ili signala iz okruženja.

U kasnijoj lekciji tečaja **Izrada pouzdanih AI agenata** detaljnije ćemo razmotriti kada upotrebljavati (a kada *ne upotrebljavati*) AI agente.

---

## Osnove agentskih rješenja

### Razvoj agenata

Prvo što trebate učiniti pri izradi agenta jest definirati *što može raditi* — njegove alate, radnje i ponašanja.

U ovom tečaju kao glavnu platformu upotrebljavamo **Microsoft Foundry Agent Service**. Podržava:

- Modele pružatelja usluga kao što su OpenAI, Mistral i Meta (Llama)
- Licencirane podatke pružatelja usluga kao što je Tripadvisor
- Standardizirane definicije alata OpenAPI 3.0

### Agentski obrasci

S LLM-ovima komunicirate putem upita. Kod agenata ne možete uvijek ručno izraditi svaki upit — agent mora poduzimati radnje kroz mnogo koraka. Tu na scenu stupaju **agentski obrasci**. To su strategije za ponovnu upotrebu pri oblikovanju upita za LLM-ove i njihovoj orkestraciji na skalabilniji i pouzdaniji način.

Ovaj je tečaj strukturiran oko najčešćih i najkorisnijih agentskih obrazaca.

### Agentski okviri

Agentski okviri razvojnim inženjerima pružaju gotove predloške, alate i infrastrukturu za izradu agenata. Olakšavaju:

- Povezivanje alata i mogućnosti
- Praćenje onoga što agent radi (i otklanjanje pogrešaka kada nešto pođe po zlu)
- Suradnju između više agenata

U ovom se tečaju usredotočujemo na **Microsoft Agent Framework (MAF)** za izradu agenata spremnih za produkciju.

---

## Ogledni primjeri koda

Prije pokretanja bilježnice Python dovršite [postavljanje tečaja i provjere prijave](../00-course-setup/README.md#verify-your-setup). Dovoljan je osobni Microsoftov račun s pristupom projektu Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Imate pitanja?

Pridružite se [Discordu za Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) kako biste se povezali s drugim polaznicima, sudjelovali u terminima za konzultacije i dobili odgovore zajednice na svoja pitanja o AI agentima.


---

## Brzo testiranje ovog agenta (neobavezno)

Kada naučite implementirati agente u [lekciji 16](../16-deploying-scalable-agents/README.md), možete dodati brzu provjeru ispravnosti nakon implementacije za `TravelAgent` iz ove lekcije pomoću gotovog kataloga [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). U članku [`tests/README.md`](../tests/README.md) potražite upute za njegovo pokretanje.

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