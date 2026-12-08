[![Dizajn s više agenata](../../../translated_images/hr/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknite gornju sliku za prikaz videozapisa ove lekcije)_

# Obrasci dizajna s više agenata

Čim počnete raditi na projektu koji uključuje više agenata, morat ćete razmotriti obrazac dizajna s više agenata. Međutim, možda neće odmah biti jasno kada prijeći na više agenata i koje su prednosti toga.

## Uvod

[Bilježnica s više agenata](./code_samples/08-python-agent-framework.ipynb) koristi jednu implementaciju Foundryja za sve agente. Dovršite [postavljanje tečaja](../00-course-setup/README.md#verify-your-setup); za ovu bilježnicu nije potrebna veza s Bingom.

U ovoj lekciji želimo odgovoriti na sljedeća pitanja:

- U kojim su scenarijima primjenjivi sustavi s više agenata?
- Koje su prednosti korištenja sustava s više agenata u odnosu na jednog agenta koji obavlja više zadataka?
- Koji su osnovni elementi implementacije obrasca dizajna s više agenata?
- Kako možemo pratiti međusobnu interakciju više agenata?

## Ciljevi učenja

Nakon ove lekcije trebali biste moći:

- Prepoznati scenarije u kojima su primjenjivi sustavi s više agenata
- Prepoznati prednosti korištenja sustava s više agenata u odnosu na jednog agenta.
- Razumjeti osnovne elemente implementacije obrasca dizajna s više agenata.

Koja je šira slika?

*Sustavi s više agenata obrazac su dizajna koji omogućuje većem broju agenata da surađuju kako bi ostvarili zajednički cilj*.

Ovaj se obrazac široko primjenjuje u raznim područjima, uključujući robotiku, autonomne sustave i distribuirano računalstvo.

## Scenariji u kojima su primjenjivi sustavi s više agenata

U kojim su scenarijima sustavi s više agenata dobar izbor? Postoji mnogo scenarija u kojima je korisno primijeniti više agenata, osobito u sljedećim slučajevima:

- **Velika radna opterećenja**: Velika radna opterećenja mogu se podijeliti na manje zadatke i dodijeliti različitim agentima, što omogućuje paralelnu obradu i brže dovršavanje. Primjer za to je obrada velike količine podataka.
- **Složeni zadaci**: Složeni zadaci, baš kao i velika radna opterećenja, mogu se podijeliti na manje podzadatke i dodijeliti različitim agentima, od kojih je svaki specijaliziran za određeni aspekt zadatka. Dobar primjer za to su autonomna vozila, u kojima različiti agenti upravljaju navigacijom, otkrivanjem prepreka i komunikacijom s drugim vozilima.
- **Različita stručna znanja**: Različiti agenti mogu imati različita stručna znanja, što im omogućuje da se učinkovitije od jednog agenta bave različitim aspektima zadatka. Dobar primjer za ovaj slučaj je zdravstvo, u kojem agenti mogu upravljati dijagnostikom, planovima liječenja i praćenjem pacijenata.

## Prednosti korištenja sustava s više agenata u odnosu na jednog agenta

Sustav s jednim agentom može dobro funkcionirati za jednostavne zadatke, ali korištenje više agenata može donijeti nekoliko prednosti kod složenijih zadataka:

- **Specijalizacija**: Svaki agent može biti specijaliziran za određeni zadatak. Ako jedan agent nije specijaliziran, može obavljati sve, ali se može zbuniti oko toga što treba učiniti kad se suoči sa složenim zadatkom. Primjerice, može na kraju obaviti zadatak za koji nije najprikladniji.
- **Skalabilnost**: Lakše je povećati kapacitet sustava dodavanjem agenata nego preopterećivanjem jednog agenta.
- **Otpornost na pogreške**: Ako jedan agent zakaže, drugi mogu nastaviti s radom, čime se osigurava pouzdanost sustava.

Uzmimo za primjer rezerviranje putovanja za korisnika. Sustav s jednim agentom morao bi upravljati svim aspektima postupka rezervacije putovanja, od pronalaženja letova do rezerviranja hotela i najma automobila. Da bi to postigao, jedan bi agent morao imati alate za obavljanje svih tih zadataka. To bi moglo dovesti do složenog i monolitnog sustava koji je teško održavati i skalirati. S druge strane, sustav s više agenata mogao bi imati različite agente specijalizirane za pronalaženje letova, rezerviranje hotela i najam automobila. Time bi sustav bio modularniji, lakši za održavanje i skalabilniji.

Usporedite to s turističkom agencijom koja posluje kao mala obiteljska trgovina i onom koja posluje kao franšiza. U maloj obiteljskoj agenciji jedan bi agent upravljao svim aspektima postupka rezervacije putovanja, dok bi u franšizi različiti agenti upravljali različitim aspektima tog postupka.

## Osnovni elementi implementacije obrasca dizajna s više agenata

Prije nego što implementirate obrazac dizajna s više agenata, morate razumjeti osnovne elemente od kojih se taj obrazac sastoji.

Konkretizirajmo to ponovnim primjerom rezerviranja putovanja za korisnika. U ovom bi slučaju osnovni elementi obuhvaćali:

- **Komunikacija među agentima**: Agenti za pronalaženje letova, rezerviranje hotela i najam automobila moraju komunicirati i razmjenjivati informacije o korisnikovim preferencijama i ograničenjima. Morate odlučiti o protokolima i metodama te komunikacije. Konkretno, to znači da agent za pronalaženje letova mora komunicirati s agentom za rezerviranje hotela kako bi se hotel rezervirao za iste datume kao i let. To znači da agenti moraju razmijeniti informacije o datumima korisnikova putovanja, pa morate odlučiti *koji agenti dijele informacije i kako ih dijele*.
- **Mehanizmi koordinacije**: Agenti moraju koordinirati svoje postupke kako bi se zadovoljile korisnikove preferencije i ograničenja. Korisnikova preferencija može biti da želi hotel blizu zračne luke, dok ograničenje može biti da su automobili za najam dostupni samo u zračnoj luci. To znači da agent za rezerviranje hotela mora koordinirati s agentom za najam automobila kako bi se zadovoljile korisnikove preferencije i ograničenja. To znači da morate odlučiti *kako agenti koordiniraju svoje postupke*.
- **Arhitektura agenata**: Agenti moraju imati unutarnju strukturu koja im omogućuje donošenje odluka i učenje iz interakcija s korisnikom. To znači da agent za pronalaženje letova mora imati unutarnju strukturu koja mu omogućuje odlučivanje o tome koje letove preporučiti korisniku. Dakle, morate odlučiti *kako agenti donose odluke i uče iz svojih interakcija s korisnikom*. Primjer učenja i napretka agenta mogao bi biti da agent za pronalaženje letova koristi model strojnog učenja kako bi korisniku preporučio letove na temelju njegovih prijašnjih preferencija.
- **Pregled interakcija među agentima**: Morate moći pratiti međusobnu interakciju više agenata. To znači da su vam potrebni alati i tehnike za praćenje aktivnosti i interakcija agenata. To mogu biti alati za bilježenje i nadzor, alati za vizualizaciju i pokazatelji uspješnosti.
- **Obrasci sustava s više agenata**: Postoje različiti obrasci za implementaciju sustava s više agenata, kao što su centralizirana, decentralizirana i hibridna arhitektura. Morate odlučiti koji obrazac najbolje odgovara vašem slučaju upotrebe.
- **Čovjek u petlji**: U većini će slučajeva čovjek biti uključen u proces, a agentima morate dati upute kada zatražiti ljudsku intervenciju. To se može dogoditi ako korisnik zatraži određeni hotel ili let koji agenti nisu preporučili ili ako prije rezerviranja leta ili hotela zatraži potvrdu.

## Pregled interakcija među agentima

Važno je moći pratiti međusobnu interakciju više agenata. Takav je pregled ključan za otklanjanje pogrešaka i optimizaciju te za osiguravanje učinkovitosti cijelog sustava. Da biste to postigli, potrebni su vam alati i tehnike za praćenje aktivnosti i interakcija agenata. To mogu biti alati za bilježenje i nadzor, alati za vizualizaciju i pokazatelji uspješnosti.

Primjerice, pri rezerviranju putovanja za korisnika mogli biste imati nadzornu ploču koja prikazuje status svakog agenta, korisnikove preferencije i ograničenja te interakcije među agentima. Ta bi nadzorna ploča mogla prikazivati datume korisnikova putovanja, letove koje je preporučio agent za letove, hotele koje je preporučio agent za hotele i automobile za najam koje je preporučio agent za najam automobila. Tako biste jasno vidjeli kako agenti međusobno komuniciraju i zadovoljavaju li se korisnikove preferencije i ograničenja.

Pogledajmo svaki od ovih aspekata detaljnije.

- **Alati za bilježenje i nadzor**: Trebali biste bilježiti svaku radnju koju agent poduzme. Zapisnik može sadržavati informacije o agentu koji je poduzeo radnju, samoj radnji, vremenu njezina poduzimanja i ishodu. Te se informacije zatim mogu koristiti za otklanjanje pogrešaka, optimizaciju i druge svrhe.

- **Alati za vizualizaciju**: Alati za vizualizaciju mogu vam pomoći da na intuitivniji način vidite interakcije među agentima. Primjerice, mogli biste imati graf koji prikazuje tijek informacija među agentima. To bi vam moglo pomoći u prepoznavanju uskih grla, neučinkovitosti i drugih problema u sustavu.

- **Pokazatelji uspješnosti**: Pokazatelji uspješnosti mogu vam pomoći pratiti učinkovitost sustava s više agenata. Primjerice, mogli biste pratiti vrijeme potrebno za dovršetak zadatka, broj zadataka dovršenih u jedinici vremena i točnost preporuka agenata. Te vam informacije mogu pomoći u prepoznavanju područja za poboljšanje i optimizaciji sustava.

## Obrasci sustava s više agenata

Pogledajmo konkretne obrasce koje možemo koristiti za izradu aplikacija s više agenata. Evo nekoliko zanimljivih obrazaca koje vrijedi razmotriti:

### Grupni razgovor

Ovaj je obrazac koristan kada želite izraditi aplikaciju za grupni razgovor u kojoj više agenata može međusobno komunicirati. Tipični slučajevi upotrebe ovog obrasca uključuju timsku suradnju, korisničku podršku i društveno umrežavanje.

U ovom obrascu svaki agent predstavlja korisnika u grupnom razgovoru, a poruke se razmjenjuju među agentima pomoću protokola za razmjenu poruka. Agenti mogu slati poruke u grupni razgovor, primati poruke iz njega i odgovarati na poruke drugih agenata.

Ovaj se obrazac može implementirati centraliziranom arhitekturom, u kojoj se sve poruke usmjeravaju putem središnjeg poslužitelja, ili decentraliziranom arhitekturom, u kojoj se poruke razmjenjuju izravno.

![Grupni razgovor](../../../translated_images/hr/multi-agent-group-chat.ec10f4cde556babd.webp)

### Predaja

Ovaj je obrazac koristan kada želite izraditi aplikaciju u kojoj više agenata može međusobno predavati zadatke.

Tipični slučajevi upotrebe ovog obrasca uključuju korisničku podršku, upravljanje zadacima i automatizaciju tijeka rada.

U ovom obrascu svaki agent predstavlja zadatak ili korak u tijeku rada, a agenti mogu predavati zadatke drugim agentima na temelju unaprijed definiranih pravila.

![Predaja](../../../translated_images/hr/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Kolaborativno filtriranje

Ovaj je obrazac koristan kada želite izraditi aplikaciju u kojoj više agenata može surađivati na davanju preporuka korisnicima.

Više agenata surađuje zato što svaki agent može imati različita stručna znanja i na različite načine pridonositi davanju preporuka.

Uzmimo za primjer korisnika koji želi preporuku za najbolju dionicu za kupnju na burzi.

- **Stručnjak za industriju**:. Jedan bi agent mogao biti stručnjak za određenu industriju.
- **Tehnička analiza**: Drugi bi agent mogao biti stručnjak za tehničku analizu.
- **Fundamentalna analiza**: a još jedan agent mogao bi biti stručnjak za fundamentalnu analizu. Surađujući, ti agenti mogu korisniku dati cjelovitiju preporuku.

![Preporuka](../../../translated_images/hr/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenarij: Postupak povrata novca

Razmotrimo scenarij u kojem kupac pokušava dobiti povrat novca za proizvod. U tom postupku može sudjelovati prilično velik broj agenata, no podijelimo ih na agente specifične za taj postupak i opće agente koji se mogu koristiti i u drugim postupcima.

**Agenti specifični za postupak povrata novca**:

U nastavku su navedeni neki agenti koji bi mogli sudjelovati u postupku povrata novca:

- **Agent kupca**: Ovaj agent predstavlja kupca i odgovoran je za pokretanje postupka povrata novca.
- **Agent prodavatelja**: Ovaj agent predstavlja prodavatelja i odgovoran je za obradu povrata novca.
- **Agent za plaćanje**: Ovaj agent predstavlja postupak plaćanja i odgovoran je za povrat kupčeva novca.
- **Agent za rješavanje problema**: Ovaj agent predstavlja postupak rješavanja problema i odgovoran je za rješavanje svih problema koji se pojave tijekom postupka povrata novca.
- **Agent za usklađenost**: Ovaj agent predstavlja postupak usklađivanja i odgovoran je za osiguravanje da je postupak povrata novca usklađen s propisima i pravilima.

**Opći agenti**:

Ti se agenti mogu koristiti i u drugim dijelovima vašeg poslovanja.

- **Agent za dostavu**: Ovaj agent predstavlja postupak dostave i odgovoran je za slanje proizvoda natrag prodavatelju. Taj se agent može koristiti i u postupku povrata novca i za opću dostavu proizvoda, primjerice nakon kupnje.
- **Agent za povratne informacije**: Ovaj agent predstavlja postupak prikupljanja povratnih informacija i odgovoran je za njihovo prikupljanje od kupca. Povratne informacije mogu se prikupiti u bilo kojem trenutku, a ne samo tijekom postupka povrata novca.
- **Agent za eskalaciju**: Ovaj agent predstavlja postupak eskalacije i odgovoran je za prosljeđivanje problema višoj razini podrške. Ovu vrstu agenta možete koristiti u svakom postupku u kojem je potrebno eskalirati problem.
- **Agent za obavijesti**: Ovaj agent predstavlja postupak obavještavanja i odgovoran je za slanje obavijesti kupcu u različitim fazama postupka povrata novca.
- **Analitički agent**: Ovaj agent predstavlja postupak analize i odgovoran je za analizu podataka povezanih s postupkom povrata novca.
- **Agent za reviziju**: Ovaj agent predstavlja postupak revizije i odgovoran je za reviziju postupka povrata novca kako bi se osiguralo da se on provodi ispravno.
- **Agent za izvješćivanje**: Ovaj agent predstavlja postupak izvješćivanja i odgovoran je za izradu izvješća o postupku povrata novca.
- **Agent za znanje**: Ovaj agent predstavlja postupak upravljanja znanjem i odgovoran je za održavanje baze znanja s informacijama povezanima s postupkom povrata novca. Ovaj agent može biti upućen i u povrate novca i u druge dijelove vašeg poslovanja.
- **Sigurnosni agent**: Ovaj agent predstavlja sigurnosni postupak i odgovoran je za osiguravanje sigurnosti postupka povrata novca.
- **Agent za kvalitetu**: Ovaj agent predstavlja postupak osiguravanja kvalitete i odgovoran je za osiguravanje kvalitete postupka povrata novca.

Ranije je navedeno prilično mnogo agenata, kako onih specifičnih za postupak povrata novca tako i općih agenata koji se mogu koristiti u drugim dijelovima vašeg poslovanja. Nadamo se da vam je ovo dalo ideju o tome kako odlučiti koje agente koristiti u svom sustavu s više agenata.

## Zadatak

Osmislite sustav s više agenata za proces korisničke podrške. Utvrdite koji su agenti uključeni u proces, njihove uloge i odgovornosti te kako međusobno komuniciraju. Razmotrite agente specifične za proces korisničke podrške i opće agente koji se mogu koristiti u drugim dijelovima vašeg poslovanja.

> Razmislite prije nego što pročitate sljedeće rješenje; možda će vam trebati više agenata nego što mislite.

> SAVJET: Razmislite o različitim fazama procesa korisničke podrške i o agentima potrebnima za svaki sustav.

## Rješenje

[Rješenje](./solution/solution.md)

## Provjera znanja

### Pitanje 1

Koji je scenarij najprikladniji za sustav s više agenata?

- [ ] A1: Bot za podršku odgovara na česta pitanja koristeći jednu bazu znanja i mali skup alata.
- [ ] A2: Tijek rada za povrat novca zahtijeva zasebne uloge za prijevare, plaćanja i usklađenost, od kojih svaka ima vlastite alate, a njihove rezultate treba koordinirati.
- [ ] A3: Isti jednostavan zahtjev za klasifikaciju stiže tisućama puta na sat.

### Pitanje 2

Kada je jedan agent obično bolji izbor?

- [ ] A1: Zadatak se može obaviti pomoću jednog skupa uputa i alata, bez predaje specijalistima.
- [ ] A2: Agent ima pristup više od jednog alata.
- [ ] A3: Tijek rada zahtijeva zasebne uloge s različitim dozvolama i neovisnim revizijskim tragovima.

[Rješenja kviza](./solution/solution-quiz.md)

## Sažetak

U ovoj smo lekciji razmotrili obrazac dizajna sustava s više agenata, uključujući scenarije u kojima je prikladno koristiti više agenata, prednosti korištenja više agenata umjesto jednog agenta, osnovne elemente implementacije obrasca dizajna sustava s više agenata te načine praćenja međusobne interakcije više agenata.

### Imate još pitanja o obrascu dizajna sustava s više agenata?

Pridružite se poslužitelju [Microsoft Foundry na Discordu](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.

## Dodatni resursi

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentacija za Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Obrasci agentičkog dizajna</a>


## Prethodna lekcija

[Planiranje dizajna](../07-planning-design/README.md)

## Sljedeća lekcija

[Metakognicija u AI agentima](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->