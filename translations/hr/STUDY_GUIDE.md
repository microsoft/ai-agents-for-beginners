# AI agenti za početnike – vodič za učenje

Koristite ovaj vodič kao praktičan priručnik dok prolazite kroz tečaj. On
nije zamišljen kao zamjena za lekcije. Pomaže vam odlučiti odakle početi, na što
obratiti pozornost u svakoj lekciji i kako povezati ideje u malu radnu demonstraciju
agenta.

Ako ste ovdje prvi put, počnite jednostavno:

1. Pročitajte [Postavljanje tečaja](./00-course-setup/README.md).
2. Prođite lekcije 01–06 redom.
3. Dok učite, imajte na umu ideju za malu demonstraciju.
4. Nakon svake lekcije zapitajte se: „Što moj agent sada može učiniti, a prije nije
   mogao?”

## Jednostavna demonstracija koju trebate imati na umu

Dobar način za učenje o agentima jest pratiti jednu ideju za demonstraciju kroz cijeli tečaj.

Primjer demonstracije: **agent koji pomaže pri učenju**.

Korisnik pita:

> „Želim naučiti kako agenti koriste alate. Pronađi odgovarajuće lekcije, sažmi što
> bih prvo trebao pročitati i zadaj mi kratak praktični zadatak.”

Običan chatbot može odgovoriti na temelju onoga što već zna. Agent može više:

1. **Čitati ili pretraživati datoteke tečaja** kako bi pronašao odgovarajuće lekcije.
2. **Koristiti alate** za dohvaćanje poveznica na lekcije, primjera ili popratnog materijala.
3. **Planirati** kratak put učenja umjesto davanja jednog dugog odgovora.
4. **Koristiti kontekst** iz trenutačnog razgovora kako bi ostao usredotočen na korisnikov
   cilj.
5. **Pamtiti korisne postavke** ako aplikacija podržava memoriju.
6. **Prikazivati tragove izvođenja, citate ili zapisnike** kako bi korisnik mogao razumjeti što se dogodilo.
7. **Primjenjivati zaštitne mjere** prije poduzimanja rizičnih radnji ili korištenja osjetljivih podataka.

Dok proučavate svaku lekciju, vratite se ovoj demonstraciji i zapitajte se: koju bi novu mogućnost
ova lekcija dodala?

## Čemu težite

Do kraja tečaja trebali biste moći objasniti i izraditi agentske sustave
koji objedinjuju ove dijelove:

| Dio | Značenje jednostavnim riječima | U demonstraciji |
|------|------------------------|-------------|
| Model | Mehanizam za zaključivanje koji tumači korisnikov zahtjev | Razumije da polaznik želi lekcije o korištenju alata |
| Alati | Funkcije, API-ji, datoteke, preglednici ili usluge koje agent može koristiti | Pretražuje repozitorij ili dohvaća sadržaj lekcija |
| Znanje | Dokumenti ili podaci koji utemeljuju odgovor | Datoteke README tečaja i materijali za lekcije |
| Kontekst | Informacije uključene u sljedeći poziv modelu | Korisnikov cilj i rezultati alata |
| Memorija | Informacije spremljene za kasniju upotrebu | Polaznik preferira praktične primjere u Pythonu |
| Planiranje | Razlaganje većeg cilja na manje korake | Pronaći lekcije, sažeti ih i predložiti vježbu |
| Orkestracija | Usmjeravanje rada kroz alate, korake ili agente | Planer poziva alat za pretraživanje, a zatim alat za sažimanje |
| Povjerenje | Sigurnost, zaštita, evaluacija i vidljivost rada | Bilježi pozive alata i traži potvrdu prije radnji s velikim učinkom |

## Modeli, pružatelji usluga i prijava

Većina primjera za Python u oblaku koristi **Microsoft Agent Framework (MAF)** s
`FoundryChatClient` i implementacijom modela u projektu **Microsoft Foundry** .
Kod agenta i alati rade u vašoj aplikaciji ili jezgri bilježnice; pozivanje
`as_agent()` ne stvara spremljenog agenta u Foundryju. Neke lekcije pozivaju Azure
OpenAI izravno putem Responses API-ja, dok se lekcija 17 izvodi lokalno uz
Foundry Local. Slijedite preduvjete za svaku lekciju i upute za [Postavljanje tečaja](./00-course-setup/README.md).

Za Foundry se prijavite pomoću `az login` u istom okruženju kao i vaša jezgra Jupytera
. Podržan je osobni Microsoftov račun s pretplatom na Azure;
nije vam potreban poslovni ili školski račun ni novi klijent. Projekt Foundry
mora biti u odabranom klijentu i pretplati, a prijavljeni korisnik mora imati
ulogu **Foundry User** ulogu (koja se prije zvala **Azure AI User**) ili ekvivalentna dopuštenja za podatkovnu ravninu
u projektu. U odjeljku Postavljanje tečaja objašnjavaju se odabir klijenta, neobavezno
`AZURE_TENANT_ID`, dodjela uloge i provjera postavljanja.

Tečaj navodi fiksne verzije temeljnih ovisnosti SDK-a u [`requirements.txt`](../../requirements.txt).
Neke lekcije imaju zasebne preduvjete. Primjerice, tijek rada iz lekcije 11
prikazuje suradnju unutar procesa i ne zahtijeva A2A SDK; instalirajte zasebno navedene
neobavezne A2A ovisnosti [samo pri povezivanju s udaljenim A2A agentom.](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
Odaberite pružatelja usluga prema lekciji i svojem okruženju:

Odaberite pružatelja usluga prema lekciji i svojem okruženju:

- **Microsoft Foundry** — primarni put u oblaku za bilježnice s agent frameworkom.
- **Azure OpenAI** — izravno ga koriste određeni primjeri; njegove krajnje točke i postavke implementacije
  odvojene su od postavki projekta Foundry.
- **Foundry Local** — lokalno pokreće modele putem API-ja kompatibilnog s OpenAI-jem,
  bez projekta u oblaku. Pogledajte [Postavljanje tečaja](./00-course-setup/README.md).
- **MiniMax** — neobavezni pružatelj usluga kompatibilan s OpenAI-jem za odabrane primjere.

Primjeri u tečaju više ne koriste GitHub Models, čija je podrška ukinuta u srpnju 2026. i
koji ne podržava Responses API. U povijesnim bilješkama uz izdanja možda se još spominje
migracija.

Za usporedbu **agentskih promptova u Foundryju**, **hostiranih agenata**, i neobaveznog okruženja za izvođenje
**Microsoft Copilot harness** , počnite s pregledom [vrsta agenata u lekciji 02
u pregledu](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness je izbor okruženja za izvođenje agenta s promptom, a ne zasebna vrsta agenta;
još je u pretpregledu i ne preporučuje se za produkcijska radna opterećenja.

## Odaberite svoj put učenja

Možete proći cijeli tečaj redom ili prijeći na put prema onome što želite
izraditi.

| Ako vam je cilj... | Počnite s | Zatim proučite |
|-----------------------|------------|------------|
| Razumjeti što su agenti | 01, 02, 03 | 04, 05, 06 |
| Izraditi agenta koji koristi alate | 04 | 05, 07, 14 |
| Izraditi agenta temeljenog na RAG-u | 05 | 04, 06, 12 |
| Osmisliti tijekove rada u više koraka | 07 | 08, 09, 14 |
| Razumjeti sustave s više agenata | 08 | 07, 09, 11 |
| Pripremiti agente za produkciju | 06, 10 | 12, 13, 16, 18 |
| Implementirati i skalirati agente u Foundryju | 10, 16 | 06, 13, 18 |
| Izraditi lokalne / agente koji prvenstveno rade izvan mreže | 17 | 04, 05, 11 |
| Istražiti protokole i automatizaciju preglednika | 11, 15 | 10, 18 |

Savjet: ako ste novi u području agenata, nemojte preskakati lekcije 01–06. One vam daju
pojmovnik koji će vam trebati za ostatak tečaja.

## Vodič po lekcijama

| Lekcija | Što ćete naučiti | Pokušajte ovo nakon lekcije |
|--------|----------------|---------------------------|
| [01 - Uvod u AI agente](./01-intro-to-ai-agents/README.md) | Po čemu se agent razlikuje od osnovnog chatbota. | Objasnite svoju ideju demonstracije kao agenta, a ne samo kao aplikacije za razgovor. |
| [02 - Agentski okviri](./02-explore-agentic-frameworks/README.md) | Kako okviri pomažu u radu s modelima, alatima, stanjem i tijekovima rada te po čemu se razlikuju vrste agenata Microsofta. | Odlučite treba li vašoj demonstraciji agent unutar procesa, spremljeni agentski prompt, okruženje izvođenja harness u pretpregledu ili hostirani agent. |
| [03 - Obrasci agentskog dizajna](./03-agentic-design-patterns/README.md) | Uobičajeni obrasci za oblikovanje ponašanja agenata. | Nacrtajte korisnički put prije pisanja koda. |
| [04 - Korištenje alata](./04-tool-use/README.md) | Kako agenti pozivaju alate radi dohvaćanja podataka ili poduzimanja radnji. | Odredite jedan alat koji bi vaš demonstracijski agent trebao. |
| [05 - Agentski RAG](./05-agentic-rag/README.md) | Kako dohvaćanje utemeljuje odgovore agenata u dokumentima ili podacima. | Odlučite koji bi izvor znanja vaša demonstracija trebala pretraživati. |
| [06 - Pouzdani agenti](./06-building-trustworthy-agents/README.md) | Kako dodati zaštitne mjere, nadzor i sigurnije ponašanje. | Dodajte pravilo za situacije u kojima agent prvo treba pitati korisnika. |
| [07 - Dizajn planiranja](./07-planning-design/README.md) | Kako agenti razlažu veće ciljeve na manje korake. | Napišite plan u tri koraka za zahtjev u svojoj demonstraciji. |
| [08 - Dizajn sustava s više agenata](./08-multi-agent/README.md) | Kako se koordiniraju tijekovi rada s uzastopnim ovisnostima i/paralelnim grananjem i objedinjavanjem rada među specijaliziranim agentima. | Odlučite mogu li agenti raditi neovisno ili jedan mora primiti izlaz drugoga. |
| [09 - Metakognicija](./09-metacognition/README.md) | Kako agenti mogu pregledati i poboljšati vlastiti izlaz. | Dodajte završnu samoprovjeru prije nego što agent odgovori. |
| [10 - AI agenti u produkciji](./10-ai-agents-production/README.md) | Što se mijenja kada agent prijeđe iz demonstracije u produkciju. | Navedite što biste nadzirali: kvalitetu, troškove, latenciju i pogreške. |
| [11 - Agentski protokoli](./11-agentic-protocols/README.md) | Kako MCP, A2A i NLWeb povezuju agente s alatima, podacima i drugim agentima. Primjeri za MCP koriste aktualni Python SDK 2.x; tijek rada u bilježnici odvija se unutar procesa, a udaljene A2A ovisnosti nisu obavezne. | Utvrdite gdje bi standardni protokol mogao pojednostavniti integraciju i razlikujte lokalnu suradnju od udaljene A2A komunikacije. |
| [12 - Inženjerstvo konteksta](./12-context-engineering/README.md) | Kako odabrati, skratiti, izolirati i upravljati kontekstom. | Odlučite što pripada promptu, a što treba izostaviti. |
| [13 - Memorija agenata](./13-agent-memory/README.md) | Kako agenti mogu spremati korisne informacije između interakcija. | Odaberite jednu sigurnu postavku koju bi vaša demonstracija mogla zapamtiti. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Gradivni blokovi specifični za okvir za agente i tijekove rada te hostiranje agenata LangChain/i LangGraph na platformi Microsoft Foundry. | Povežite korake svoje demonstracije s pojmovima okvira. |
| [15 - Agenti za upravljanje računalom](./15-browser-use/README.md) | Kako agenti mogu komunicirati s preglednikom ili korisničkim sučeljem, uključujući primjere iz stvarnog svijeta kao što je Microsoft Project Opal. | Odaberite zadatak u pregledniku za koji bi i dalje trebala potvrda korisnika. |
| [16 - Implementacija agenata velikog opsega](./16-deploying-scalable-agents/README.md) | Kako prenijeti agenta od prototipa do skalabilne i vidljive produkcijske implementacije na platformi Microsoft Foundry (hostirani agenti, usmjeravanje modela, predmemoriranje, kontrolne točke evaluacije, testovi ispravnosti). | Navedite koje produkcijske potrebe vaša demonstracija još mora zadovoljiti: hosting, usmjeravanje, troškovi, evaluacija. |
| [17 - Izrada lokalnih AI agenata](./17-creating-local-ai-agents/README.md) | Kako izraditi agente koji prvenstveno rade lokalno i u cijelosti se izvode na vašem računalu uz Foundry Local i Qwen (lokalni alati, lokalni RAG, lokalni MCP). | Odlučite koji bi dijelovi vaše demonstracije trebali ostati privatni i raditi lokalno. |
| [18 - Zaštita AI agenata](./18-securing-ai-agents/README.md) | Kako učiniti radnje agenata lakšima za nadzor i otpornima na neovlaštene izmjene. | Odlučite koje bi radnje u vašoj demonstraciji trebalo bilježiti ili za njih izdati potvrde. |

## Provjera implementiranih agenata testovima ispravnosti

Kada implementirate agenta (iz lekcije 16), **test ispravnosti** najjeftinija je početna
provjera odgovara li implementacija doista. Ovaj repozitorij sadrži kataloge spremne za pokretanje
u odjeljku [tests/](./tests/README.md) za agente koji se mogu implementirati u lekcijama
01, 04, 05 i 16, povezane s
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
radnjom. Pokrenite ih na kartici **Actions** nakon implementacije agenta iz lekcije.
Testovi ispravnosti prva su kontrolna točka — izvanmrežna i mrežna evaluacija u (lekcijama 10 i 16)
govori vam koliko je agent *dobar* .

## Ključne ideje objašnjene jednostavnim riječima

### Alati

Alat je nešto što agent može pozvati kako bi obavio posao izvan modela. Dobar alat
ima jasan naziv, usko definiranu zadaću, tipizirane ulaze, predvidljiv izlaz i siguran način
neuspjeha.

Za demonstraciju pomoćnika pri učenju, alat bi mogao biti:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG i znanje

RAG pomaže agentu da odgovara na temelju izvornog materijala, umjesto da nagađa. U ovom
tečaju taj izvorni materijal mogu biti datoteke README lekcija, primjeri koda ili vanjski
resursi povezani iz lekcija.

Koristite RAG kada odgovor treba biti utemeljen na dokumentima, podacima ili aktualnim
datotekama projekta.

### Planiranje

Planiranje je korisno kada zahtjev ima više od jednog koraka. Planovi trebaju biti kratki i
dovoljno jasni da ih razvojni inženjer ili korisnik može pregledati.

Plan za demonstraciju mogao bi glasiti:

1. Pronađi lekcije povezane s korištenjem alata.
2. Sažmi najrelevantnije lekcije.
3. Preporuči jedan praktični zadatak.

### Kontekst

Kontekst je ono što model trenutačno vidi. Premalo konteksta može uzrokovati da agent
propusti važne pojedinosti. Previše konteksta može usporiti agenta, povećati troškove
ili ga učiniti podložnijim zabuni.

Dobro inženjerstvo konteksta podrazumijeva odabir pravih informacija za sljedeći poziv
modelu.

### Memorija

Memorija su informacije spremljene za kasniju upotrebu. Nemojte spremati sve. Spremajte informacije
samo kada su korisne, sigurne i jednostavne za ažuriranje ili brisanje.

Primjerice, može biti korisno zapamtiti „polaznik preferira primjere u Pythonu”.
Osjetljive osobne podatke obično ne treba pamtiti.

### Evaluacija i opažljivost

Evaluacija postavlja pitanje: je li agent učinio ono što je trebalo?

Opažljivost postavlja pitanje: možemo li vidjeti kako se to dogodilo?

Za agente u produkciji pratite pozive modela, pozive alata, dohvaćeni kontekst,
latenciju, troškove, pogreške i povratne informacije korisnika.

### Povjerenje i sigurnost

Pouzdanim agentima potrebno je više od korisnog prompta. Upotrebljavajte alate s najmanjim potrebnim ovlastima,
zatražite ljudsko odobrenje za radnje s velikim utjecajem, po potrebi anonimizirajte podatke te vodite zapise ili
potvrde o radnjama koje treba revidirati.

## Rutina za pregled u 15 minuta

Primijenite ovu rutinu nakon svake lekcije:

1. **Sažmite lekciju u jednoj rečenici.**
2. **Navedite novu sposobnost agenta.** Na primjer: korištenje alata, dohvaćanje,
   planiranje, pamćenje, opažljivost ili sigurnost.
3. **Dodajte je demonstraciji pomoćnika za tečaj.** Što se sada mijenja u demonstraciji?
4. **Pronađite rizik.** Što bi moglo poći po zlu ako se ta sposobnost zloupotrijebi?
5. **Napišite jedno testno pitanje.** Kako biste provjerili ponaša li se agent dobro?

## Brza samoprovjera

Prije nego što nastavite, pokušajte odgovoriti na ova pitanja:

1. Što agent može učiniti samostalno, a običan chatbot ne može?
2. Koji bi alat vašem agentu prvi trebao i zašto?
3. Koji bi izvor znanja trebao biti temelj agentova odgovora?
4. Koji kontekst treba uključiti u sljedeći poziv modela?
5. Čega bi se agent trebao sjećati, a što bi trebao izbjegavati pohranjivati?
6. Kada bi agent trebao zatražiti ljudsko odobrenje?
7. Koji bi vam zapisi, tragovi ili potvrde kasnije pomogli otkloniti pogreške u agentu ili ga revidirati?

## Predložena završna vježba

Na kraju tečaja izradite malog agenta koji učeniku pomaže snalaziti se u ovom
repozitoriju.

Minimalna verzija:

- Prihvaća temu od korisnika.
- Pronalazi najrelevantnije lekcije.
- Sažima što prvo pročitati.
- Predlaže jedan praktični zadatak.
- Prikazuje koje su datoteke lekcija ili poveznice upotrijebljene.

Napredna verzija:

- Pamti učenikov željeni programski jezik.
- Prije odgovaranja koristi jednostavan plan.
- Dodaje korak samoprovjere prije konačnog odgovora.
- Bilježi pozive alata i dohvaćene izvore.
- Traži potvrdu prije otvaranja preglednika ili pokretanja zadataka automatizacije korisničkog sučelja.

Ovo vam pruža malen, ali realističan način za vježbanje alata, RAG-a, planiranja,
konteksta, pamćenja, opažljivosti i povjerenja u jednom projektu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->