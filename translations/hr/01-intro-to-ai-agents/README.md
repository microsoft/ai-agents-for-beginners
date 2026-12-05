[![Uvod u AI agente](../../../translated_images/hr/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknite na gornju sliku za gledanje video lekcije)_

# Uvod u AI agente i primjere korištenja agenata

Dobrodošli na tečaj **AI agenti za početnike**! Ovaj tečaj daje vam osnovno znanje — i pravi radni kod — za početak izgradnje AI agenata od nule.

Javite se u <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord zajednicu</a> — puna je učenika i kreatora AI-ja koji rado odgovaraju na pitanja.

Prije nego što počnemo graditi, pobrinimo se da zaista razumijemo što AI agent *jest* i kada ima smisla koristiti ga.

---

## Uvod

Ova lekcija obuhvaća:

- Što su AI agenti i različite vrste koje postoje
- Koje vrste zadataka su najbolje za AI agente
- Osnovne gradivne blokove koje ćete koristiti pri dizajniranju agentnog rješenja

## Ciljevi učenja

Do kraja ove lekcije trebali biste biti u stanju:

- Objasniti što je AI agent i kako se razlikuje od uobičajenog AI rješenja
- Znati kada koristiti AI agent (a kada ne)
- Skicirati osnovni dizajn agentnog rješenja za stvarni problem

---

## Definiranje AI agenata i vrste AI agenata

### Što su AI agenti?

Evo jednostavan način razmišljanja o tome:

> **AI agenti su sustavi koji omogućuju Velikim jezičnim modelima (LLM) da zapravo *izvršavaju radnje* — dajući im alate i znanje da djeluju na svijet, a ne samo da odgovaraju na upite.**

Razložimo to malo:

- **Sustav** — AI agent nije samo jedna stvar. To je skup dijelova koji rade zajedno. U svojoj srži svaki agent ima tri dijela:
  - **Okruženje** — Prostor u kojem agent radi. Za agenta za rezervaciju putovanja to bi bila sama platforma za rezervacije.
  - **Senzori** — Kako agent čita trenutačno stanje svog okruženja. Naš agent za putovanja može provjeravati dostupnost hotela ili cijene letova.
  - **Aktuatori** — Kako agent poduzima radnje. Agent za putovanja može rezervirati sobu, poslati potvrdu ili otkazati rezervaciju.

![Što su AI agenti?](../../../translated_images/hr/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Veliki jezični modeli** — Agenti su postojali i prije LLM-a, ali LLM-ovi su ono što moderne agente čini tako moćnima. Oni mogu razumjeti prirodan jezik, razmišljati o kontekstu i pretvoriti nejasan korisnički zahtjev u konkretan plan djelovanja.

- **Izvršavanje radnji** — Bez agentnog sustava, LLM samo generira tekst. Unutar agentnog sustava, LLM može zapravo *izvršavati* korake — pretraživati bazu podataka, pozivati API, slati poruke.

- **Pristup alatima** — Koje alate agent može koristiti ovisi o (1) okruženju u kojem radi i (2) što mu je developer omogućio. Agent za putovanja možda može pretraživati letove, ali ne može uređivati korisničke zapise — sve ovisi što ste mu spojili.

- **Memorija + Znanje** — Agenti mogu imati kratkoročnu memoriju (trenutni razgovor) i dugoročnu memoriju (bazom podataka o korisnicima, prošlim interakcijama). Agent za putovanja može "pamtiti" da preferirate sjedala pokraj prozora.

---

### Različite vrste AI agenata

Nisu svi agenti građeni na isti način. Evo podjele glavnih vrsta, koristeći agenta za rezervaciju putovanja kao primjer:

| **Vrsta agenta** | **Što radi** | **Primjer s agentom za putovanja** |
|---|---|---|
| **Jednostavni refleksni agenti** | Slijedi unaprijed definirana pravila — bez memorije, bez planiranja. | Vidi pritužbu putem emaila → prosljeđuje korisničkoj službi. To je to. |
| **Refleksni agenti temeljeni na modelu** | Drži unutarnji model svijeta i ažurira ga kako se stvari mijenjaju. | Prati povijesne cijene letova i označava rute koje su iznenada skupe. |
| **Agenti s ciljem** | Imaju cilj i korak po korak ga pokušavaju ostvariti. | Rezervira cijelo putovanje (letove, auto, hotel) od vaše trenutačne lokacije do odredišta. |
| **Agenti temeljeni na korisnosti** | Ne pronalaze samo *rješenje* — već *najbolje* rješenje procjenjujući kompromise. | Uravnotežuje cijenu i pogodnost da nađe putovanje koje najbolje odgovara vašim preferencijama. |
| **Učeći agenti** | Postaju bolji tijekom vremena učeći iz povratnih informacija. | Prilagođava buduće preporuke za rezervacije na temelju rezultata ankete nakon putovanja. |
| **Hijerarhijski agenti** | Visoko razina agent dijeli posao na podzadatke i delegira ih nižerazinskim agentima. | Za zahtjev "otkaži putovanje" radnje su podijeljene na: otkaži let, otkaži hotel, otkaži najam auta — svaki dio radi pod-agent. |
| **Sustavi s više agenata (MAS)** | Više neovisnih agenata koji rade zajedno (ili se natječu). | Kooperativno: zasebni agenti rješavaju hotele, letove i zabavu. Natjecateljski: nekoliko agenata se natječe da popune hotelske sobe po najboljoj cijeni. |

Microsoft platforme također klasificiraju agente po tome tko upravlja orkestracijom — logikom koja odlučuje koji će se korak dogoditi sljedeći. Ove platformske opcije su zasebne od vrsta temeljenih na ponašanju navedenih gore: vaš asistent za putovanja može koristiti Microsoftovu orkestraciju ili vlastiti kod. Usporedite opcije u [Vrste Microsoft agenata na prvi pogled u lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-tipovi-agenata-na-prvi-pogled).

---

## Kada koristiti AI agente

Samo zato što *možete* koristiti AI agenta, ne znači da uvijek *trebate*. Evo situacija u kojima agenti stvarno pokazuju snagu:

![Kada koristiti AI agente?](../../../translated_images/hr/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Otvoreni problemi** — Kada se koraci za rješavanje problema ne mogu unaprijed programirati. Trebate da LLM dinamički pronađe put.
- **Višekoračni procesi** — Zadatci koji zahtijevaju korištenje alata kroz više koraka, ne samo jedinstvenog pretraživanja ili generiranja.
- **Poboljšanje tijekom vremena** — Kada želite da sustav postaje pametniji na temelju povratnih informacija korisnika ili signala iz okoline.

Detaljnije ćemo obraditi kada (i kada *ne*) koristiti AI agente u lekciji **Izgradnja pouzdanih AI agenata** kasnije u tečaju.

---

## Osnove agentnih rješenja

### Razvoj agenata

Prva stvar koju napravite kod izrade agenta je definirati *što agent može raditi* — njegove alate, radnje i ponašanja.

U ovom tečaju koristimo **Microsoft Foundry Agent Service** kao glavnu platformu. Ona podržava:

- Modele od pružatelja poput OpenAI, Mistral i Meta (Llama)
- Licencirane podatke od pružatelja poput Tripadvisor
- Standardizirane OpenAPI 3.0 definicije alata

### Agentni obrasci

Komunicirate s LLM-ovima putem upita. Kod agenata ne možete uvijek ručno pisati svaki upit — agent treba djelovati kroz mnogo koraka. Tu uskaču **Agentni obrasci**. To su ponovljivo korištene strategije za upite i orkestraciju LLM-ova na skalabilniji i pouzdaniji način.

Ovaj tečaj strukturiran je oko najčešćih i najkorisnijih agentnih obrazaca.

### Agentni okviri

Agentni okviri daju developerima gotove predloške, alate i infrastrukturu za izradu agenata. Olakšavaju:

- Spajanje alata i sposobnosti
- Praćenje što agent radi (i ispravljanje grešaka kad nešto pođe po zlu)
- Suradnju između više agenata

U ovom tečaju fokusiramo se na **Microsoft Agent Framework (MAF)** za izgradnju agenata spremnih za proizvodnju.

---

## Primjeri koda

Spremni vidjeti to u akciji? Evo primjera koda za ovu lekciju:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Imate pitanja?

Pridružite se [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) da se povežete s drugim učenicima, sudjelujete na radnim satima i dobijete odgovore za pitanja o AI agentima od zajednice.


---

## Testiranje ovog agenta (opcionalno)

Nakon što naučite kako implementirati agente u [Lekciji 16](../16-deploying-scalable-agents/README.md), možete dodati brzu provjeru zdravlja nakon implementacije za `TravelAgent` ove lekcije sa spremnim katalogom [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Pogledajte [`tests/README.md`](../tests/README.md) kako ga pokrenuti.

---

## Prethodna lekcija

[Postavljanje tečaja](../00-course-setup/README.md)

## Sljedeća lekcija

[Istraživanje agentnih okvira](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->