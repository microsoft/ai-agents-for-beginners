# AI Agents for Beginners - vodič za učenje

Koristite ovaj vodič kao praktičnu pomoć tijekom pohađanja tečaja. On
nije zamjena za lekcije. Pomaže vam odlučiti odakle početi, na što
obratiti pozornost u svakoj lekciji i kako povezati ideje u malu funkcionalnu
demonstraciju agenta.

Ako ste ovdje prvi put, počnite jednostavno:

1. Pročitajte [Postavljanje tečaja](./00-course-setup/README.md).
2. Prođite lekcije 01–06 redom.
3. Tijekom učenja imajte na umu jednu jednostavnu ideju za demonstraciju.
4. Nakon svake lekcije zapitajte se: „Što moj agent sada može učiniti, a nije mogao
   prije?”

## Jednostavna demonstracija koju vrijedi imati na umu

Dobar način učenja o agentima jest pratiti jednu ideju za demonstraciju kroz cijeli tečaj.

Primjer demonstracije: **agent koji pomaže pri učenju tečaja**.

Korisnik pita:

> „Želim naučiti kako agenti koriste alate. Pronađi odgovarajuće lekcije, sažmi što
> bih prvo trebao pročitati i daj mi kratak zadatak za vježbu.”

Običan chatbot može odgovoriti na temelju onoga što već zna. Agent može više:

1. **Čitati ili pretraživati datoteke tečaja** kako bi pronašao odgovarajuće lekcije.
2. **Koristiti alate** za dohvaćanje poveznica na lekcije, primjera ili dodatnih materijala.
3. **Planirati** kratak put učenja umjesto davanja jednog dugog odgovora.
4. **Koristiti kontekst** trenutačnog razgovora kako bi ostao usredotočen na polaznikov
   cilj.
5. **Pamtiti korisne postavke** ako aplikacija podržava memoriju.
6. **Prikazivati tragove izvođenja, izvore ili zapisnike** kako bi korisnik mogao razumjeti što se dogodilo.
7. **Primjenjivati zaštitne mjere** prije poduzimanja rizičnih radnji ili korištenja osjetljivih podataka.

Dok proučavate svaku lekciju, vratite se ovoj demonstraciji i zapitajte se: koju bi novu mogućnost
ova lekcija dodala?

## Što ćete postupno izgraditi

Do kraja tečaja trebali biste moći objasniti i izgraditi sustave agenata
koji kombiniraju ove dijelove:

| Dio | Jednostavno objašnjenje | U demonstraciji |
|------|------------------------|-------------|
| Model | Mehanizam za zaključivanje koji tumači korisnikov zahtjev | Razumije da polaznik želi lekcije o korištenju alata |
| Alati | Funkcije, API-ji, datoteke, preglednici ili usluge koje agent može koristiti | Pretražuje repozitorij ili dohvaća sadržaj lekcija |
| Znanje | Dokumenti ili podaci na kojima se temelji odgovor | Datoteke README tečaja i materijali lekcija |
| Kontekst | Informacije uključene u sljedeći poziv modelu | Korisnikov cilj i rezultati alata |
| Memorija | Informacije spremljene za kasniju upotrebu | Polaznik preferira praktične primjere u Pythonu |
| Planiranje | Razlaganje većeg cilja na manje korake | Pronaći lekcije, sažeti ih i predložiti vježbu |
| Orkestracija | Usmjeravanje posla između alata, koraka ili agenata | Planer poziva alat za pretraživanje, a zatim alat za sažimanje |
| Povjerenje | Sigurnost, zaštita, evaluacija i mogućnost praćenja | Bilježi pozive alata i traži potvrdu prije radnji s velikim posljedicama |

## Modeli, pružatelji usluga i prijava

Većina primjera u Pythonu za oblak koristi **Microsoft Agent Framework (MAF)** s
`FoundryChatClient` i implementacijom modela u projektu **Microsoft Foundry** .
Kod agenta i alati izvode se u vašoj aplikaciji ili jezgri bilježnice; pozivanje
`as_agent()` ne stvara spremljenog Foundry agenta. Nekoliko lekcija poziva Azure
OpenAI izravno putem Responses API-ja, dok se lekcija 17 izvodi lokalno uz
Foundry Local. Pratite preduvjete svake lekcije i upute u odjeljku [Postavljanje tečaja](./00-course-setup/README.md).

Za Foundry se prijavite pomoću `az login` u istom okruženju kao vaša Jupyter
jezgra. Podržan je osobni Microsoft račun s pretplatom na Azure;
ne trebate poslovni ili školski račun ni novog zakupnika. Foundry projekt
mora biti u odabranom zakupniku i pretplati, a prijavljeni korisnik mora imati
ulogu **Foundry User** u projektu (prije **Azure AI User**) ili ekvivalentne dozvole
za podatkovnu razinu projekta. Postavljanje tečaja objašnjava odabir zakupnika, neobavezni
`AZURE_TENANT_ID`, dodjelu uloga i provjeru postavki.

Tečaj fiksira verzije svojih osnovnih SDK ovisnosti u datoteci [`requirements.txt`](../../requirements.txt).
Neke lekcije imaju zasebne preduvjete. Na primjer, tijek rada u lekciji 11
prikazuje suradnju unutar procesa i ne zahtijeva A2A SDK; instalirajte
zasebno fiksirane [neobavezne A2A ovisnosti](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
samo pri povezivanju s udaljenim A2A agentom.

Odaberite pružatelja usluga prema lekciji i svojem okruženju:

- **Microsoft Foundry** — glavni način korištenja oblaka za bilježnice koje koriste agent-framework.
- **Azure OpenAI** — izravno se koristi u određenim primjerima; njegove postavke krajnje točke i implementacije
  odvojene su od postavki Foundry projekta.
- **Foundry Local** — pokreće modele na uređaju putem API-ja kompatibilnog s OpenAI-jem,
  bez projekta u oblaku. Pogledajte [Postavljanje tečaja](./00-course-setup/README.md).
- **MiniMax** — neobavezni pružatelj usluga kompatibilan s OpenAI-jem za odabrane primjere.

Primjeri u tečaju više ne koriste GitHub Models, koji je ukinut u srpnju 2026. i
ne podržava Responses API. Starije napomene o izdanjima možda još spominju
migraciju.

Za usporedbu **Foundry prompt agenata**, **hostiranih agenata**, i neobaveznog
**Microsoft Copilot harness** izvršnog okruženja počnite s [pregledom vrsta agenata
u lekciji 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness je odabir izvršnog okruženja za prompt agenta, a ne zasebna vrsta agenta;
još je u pretpregledu i ne preporučuje se za produkcijsku upotrebu.

## Odaberite svoj put učenja

Možete proći cijeli tečaj redom ili prijeći na put koji odgovara onome što želite
izgraditi.

| Ako vam je cilj... | Počnite s | Zatim proučite |
|-----------------------|------------|------------|
| Razumjeti što su agenti | 01, 02, 03 | 04, 05, 06 |
| Izgraditi agenta koji koristi alate | 04 | 05, 07, 14 |
| Izgraditi agenta temeljenog na RAG-u | 05 | 04, 06, 12 |
| Osmisliti višekoračne tijekove rada | 07 | 08, 09, 14 |
| Razumjeti višeagentske sustave | 08 | 07, 09, 11 |
| Pripremiti agente za produkciju | 06, 10 | 12, 13, 16, 18 |
| Implementirati i skalirati agente na Foundryju | 10, 16 | 06, 13, 18 |
| Izgraditi lokalne / agente koji prvenstveno rade izvan mreže | 17 | 04, 05, 11 |
| Istražiti protokole i automatizaciju preglednika | 11, 15 | 10, 18 |

Savjet: ako ste početnik u radu s agentima, nemojte preskočiti lekcije 01–06. One vam daju
pojmovnik koji će vam trebati za ostatak tečaja.

## Vodič kroz lekcije

| Lekcija | Što učite | Isprobajte nakon lekcije |
|--------|----------------|---------------------------|
| [01 - Uvod u AI agente](./01-intro-to-ai-agents/README.md) | Po čemu se agent razlikuje od osnovnog chatbota. | Objasnite svoju ideju za demonstraciju kao agenta, a ne samo kao aplikaciju za razgovor. |
| [02 - Agentski okviri](./02-explore-agentic-frameworks/README.md) | Kako okviri pomažu s modelima, alatima, stanjem i tijekovima rada te koje su razlike između vrsta Microsoftovih agenata. | Odlučite treba li vašoj demonstraciji agent unutar procesa, spremljeni prompt agent, izvršno okruženje harness u pretpregledu ili hostirani agent. |
| [03 - Obrasci dizajna agenata](./03-agentic-design-patterns/README.md) | Uobičajeni obrasci za oblikovanje ponašanja agenata. | Skicirajte korisnički put prije pisanja koda. |
| [04 - Korištenje alata](./04-tool-use/README.md) | Kako agenti pozivaju alate za dohvaćanje podataka ili poduzimanje radnji. | Definirajte jedan alat koji bi vašem demonstracijskom agentu bio potreban. |
| [05 - Agentski RAG](./05-agentic-rag/README.md) | Kako dohvaćanje informacija omogućuje agentu da odgovore temelji na dokumentima ili podacima. | Odlučite koji bi izvor znanja vaša demonstracija trebala pretraživati. |
| [06 - Pouzdani agenti](./06-building-trustworthy-agents/README.md) | Kako dodati zaštitne mjere, nadzor i sigurnije ponašanje. | Dodajte jedno pravilo koje određuje kada agent prvo treba pitati korisnika. |
| [07 - Dizajn planiranja](./07-planning-design/README.md) | Kako agenti razlažu veće ciljeve na manje korake. | Napišite plan u tri koraka za zahtjev u svojoj demonstraciji. |
| [08 - Dizajn višeagentskih sustava](./08-multi-agent/README.md) | Kako sekvencijalne ovisnosti i istodobni tijekovi rada s grananjem/i objedinjavanjem koordiniraju specijalizirane agente. | Odlučite mogu li agenti raditi neovisno ili jedan mora primiti rezultat drugoga. |
| [09 - Metakognicija](./09-metacognition/README.md) | Kako agenti mogu pregledavati i poboljšavati vlastite rezultate. | Dodajte završnu samoprovjeru prije nego što agent odgovori. |
| [10 - AI agenti u produkciji](./10-ai-agents-production/README.md) | Što se mijenja kada agent prijeđe iz demonstracije u produkciju. | Navedite što biste pratili: kvalitetu, troškove, latenciju i pogreške. |
| [11 - Agentski protokoli](./11-agentic-protocols/README.md) | Kako MCP, A2A i NLWeb povezuju agente s alatima, podacima i drugim agentima. MCP primjeri koriste aktualni Python SDK 2.x; tijek rada u bilježnici odvija se unutar procesa, a ovisnosti za udaljeni A2A nisu obavezne. | Utvrdite gdje bi standardni protokol mogao pojednostaviti integraciju i razlikujte lokalnu suradnju od udaljene A2A komunikacije. |
| [12 - Inženjering konteksta](./12-context-engineering/README.md) | Kako odabrati, skratiti, izolirati i upravljati kontekstom. | Odlučite što pripada u uputu, a što treba izostaviti. |
| [13 - Memorija agenta](./13-agent-memory/README.md) | Kako agenti mogu spremati korisne informacije između interakcija. | Odaberite jednu sigurnu korisničku postavku koju bi vaša demonstracija mogla zapamtiti. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Sastavni dijelovi okvira za agente i tijekove rada te hostiranje LangChain/LangGraph agenata na Microsoft Foundryju. | Povežite korake svoje demonstracije s konceptima okvira. |
| [15 - Agenti za korištenje računala](./15-browser-use/README.md) | Kako agenti mogu komunicirati s preglednikom ili korisničkim sučeljem, uključujući primjere iz stvarnog svijeta kao što je Microsoft Project Opal. | Odaberite jedan zadatak u pregledniku koji bi i dalje trebao zahtijevati korisničku potvrdu. |
| [16 - Implementacija skalabilnih agenata](./16-deploying-scalable-agents/README.md) | Kako agenta od prototipa dovesti do skalabilne produkcijske implementacije koju je moguće pratiti na Microsoft Foundryju (hostirani agenti, usmjeravanje modela, predmemoriranje, evaluacijske kontrolne točke, osnovni testovi). | Navedite što vašoj demonstraciji još treba za produkciju: hosting, usmjeravanje, troškove i evaluaciju. |
| [17 - Izrada lokalnih AI agenata](./17-creating-local-ai-agents/README.md) | Kako izgraditi agente koji prvenstveno rade lokalno i u potpunosti se izvode na vašem računalu uz Foundry Local i Qwen (lokalni alati, lokalni RAG, lokalni MCP). | Odlučite koji dijelovi vaše demonstracije trebaju ostati privatni i izvoditi se lokalno. |
| [18 - Osiguravanje AI agenata](./18-securing-ai-agents/README.md) | Kako radnje agenata učiniti pogodnijima za reviziju i osigurati vidljivost neovlaštenih izmjena. | Odlučite koje radnje u vašoj demonstraciji treba zapisivati ili za njih izdavati potvrde. |

## Provjera implementiranih agenata osnovnim testovima

Kada implementirate agenta (lekcija 16), **osnovni test** najjednostavnija je početna
provjera odgovara li implementirani agent doista. Ovaj repozitorij sadrži kataloge
spremne za pokretanje u mapi [tests/](./tests/README.md) za agente koji se mogu implementirati u lekcijama
01, 04, 05 i 16, povezane s
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
akcijom. Pokrenite ih na kartici **Actions** nakon implementacije agenta iz lekcije.
Osnovni testovi prva su kontrolna točka — izvanmrežna i mrežna evaluacija (lekcije 10 i 16)
pokazuju koliko je agent *dobar* .

## Ključni pojmovi objašnjeni početnicima

### Alati

Alat je nešto što agent može pozvati kako bi obavio posao izvan modela. Dobar alat
ima jasan naziv, usko definiranu zadaću, tipizirane ulaze, predvidljiv izlaz i siguran način
postupanja u slučaju pogreške.

U demonstraciji agenta koji pomaže pri učenju tečaja alat bi mogao biti:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG i znanje

RAG pomaže agentu odgovarati na temelju izvornog materijala umjesto nagađanja. U ovom
tečaju izvorni materijal mogu biti datoteke README lekcija, primjeri koda ili vanjski
resursi povezani iz lekcija.

Koristite RAG kada bi se odgovor trebao temeljiti na dokumentima, podacima ili trenutačnim
datotekama projekta.

### Planiranje

Planiranje je korisno kada zahtjev ima više koraka. Planovi neka budu kratki i
dovoljno vidljivi da ih razvojni programer ili korisnik može pregledati.

Za demonstraciju plan bi mogao biti:

1. Pronaći lekcije povezane s korištenjem alata.
2. Sažeti najrelevantnije lekcije.
3. Preporučiti jedan zadatak za vježbu.

### Kontekst

Kontekst je ono što model trenutačno vidi. Zbog premalo konteksta agent može
propustiti važne detalje. Previše konteksta može usporiti agenta, povećati troškove
ili ga lakše zbuniti.

Dobar inženjering konteksta znači odabrati odgovarajuće informacije za sljedeći
poziv modelu.

### Memorija

Memorija su informacije spremljene za kasnije. Nemojte spremati sve. Spremajte informacije
samo kada su korisne, sigurne i lako ih je ažurirati ili izbrisati.

Na primjer, može biti korisno zapamtiti da „polaznik preferira primjere u Pythonu”.
Pamćenje osjetljivih osobnih podataka obično nije.

### Evaluacija i opažljivost

Evaluacija postavlja pitanje: je li agent učinio pravu stvar?

Opažljivost postavlja pitanje: možemo li vidjeti kako se to dogodilo?

Za agente u produkciji pratite pozive modela, pozive alata, dohvaćeni kontekst,
latenciju, troškove, pogreške i povratne informacije korisnika.

### Povjerenje i sigurnost

Pouzdanim agentima potrebno je više od korisnog upita. Upotrebljavajte alate s najmanjim potrebnim ovlastima,
ljudsko odobrenje za radnje s velikim učinkom, redigiranje podataka gdje je potrebno te zapisnike ili
potvrde za radnje koje je potrebno revidirati.

## Rutina pregleda od 15 minuta

Primijenite ovu rutinu nakon svake lekcije:

1. **Sažmite lekciju u jednoj rečenici.**
2. **Navedite novu sposobnost agenta.** Na primjer: upotreba alata, dohvaćanje,
   planiranje, memorija, opažljivost ili sigurnost.
3. **Dodajte je demonstraciji pomoćnika za tečaj.** Što se sada mijenja u demonstraciji?
4. **Pronađite rizik.** Što bi moglo poći po zlu ako se ta sposobnost zloupotrijebi?
5. **Napišite jedno testno pitanje.** Kako biste provjerili ponaša li se agent dobro?

## Brza samoprovjera

Prije nego što nastavite, pokušajte odgovoriti na ova pitanja:

1. Što agent može učiniti, a običan chatbot ne može učiniti samostalno?
2. Koji bi alat vašem agentu prvo trebao i zašto?
3. Koji bi izvor znanja trebao biti temelj agentova odgovora?
4. Koji kontekst treba uključiti u sljedeći poziv modela?
5. Čega bi se agent trebao sjećati, a što ne bi trebao pohranjivati?
6. Kada bi agent trebao zatražiti ljudsko odobrenje?
7. Koji bi vam zapisnici, tragovi ili potvrde pomogli da kasnije otklonite pogreške agenta ili ga revidirate?

## Predložena završna vježba

Na kraju tečaja izradite malog agenta koji pomaže polazniku snalaziti se u ovom
repozitoriju.

Minimalna verzija:

- Prihvaća temu od korisnika.
- Pronalazi najrelevantnije lekcije.
- Sažima što prvo pročitati.
- Predlaže jedan praktični zadatak.
- Prikazuje koje su datoteke lekcija ili poveznice upotrijebljene.

Napredna verzija:

- Pamti programski jezik koji polaznik preferira.
- Koristi jednostavan plan prije odgovaranja.
- Dodaje korak samoprovjere prije završnog odgovora.
- Bilježi pozive alata i dohvaćene izvore.
- Traži potvrdu prije pokretanja zadataka automatizacije preglednika ili korisničkog sučelja.

Tako dobivate malen, ali realističan način za vježbanje alata, RAG-a, planiranja,
konteksta, memorije, opažljivosti i povjerenja u jednom projektu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->