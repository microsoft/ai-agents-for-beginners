[![Dizajn s više agenata](../../../translated_images/hr/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknite sliku iznad da biste pogledali videozapis ove lekcije)_

# Obrasci dizajna s više agenata

Čim počnete raditi na projektu koji uključuje više agenata, morat ćete razmotriti obrazac dizajna s više agenata. Međutim, možda neće odmah biti jasno kada prijeći na više agenata i koje su prednosti takvog pristupa.

## Uvod

Bilježnica [s više agenata](./code_samples/08-python-agent-framework.ipynb) koristi jednu implementaciju Foundryja za sve agente. Dovršite [postavljanje okruženja za tečaj](../00-course-setup/README.md#verify-your-setup); za ovu bilježnicu nije potrebna veza s Bingom.

U ovoj lekciji nastojimo odgovoriti na sljedeća pitanja:

- U kojim su scenarijima primjenjivi sustavi s više agenata?
- Koje su prednosti upotrebe više agenata u odnosu na jednog agenta koji obavlja više zadataka?
- Koji su osnovni elementi implementacije obrasca dizajna s više agenata?
- Kako možemo pratiti međusobnu interakciju više agenata?

## Ciljevi učenja

Nakon ove lekcije trebali biste moći:

- prepoznati scenarije u kojima su primjenjivi sustavi s više agenata
- prepoznati prednosti upotrebe više agenata u odnosu na jednog agenta.
- razumjeti osnovne elemente implementacije obrasca dizajna s više agenata.

Koja je šira slika?

*Više agenata obrazac je dizajna koji omogućuje suradnju više agenata radi postizanja zajedničkog cilja*.

Ovaj se obrazac široko primjenjuje u raznim područjima, uključujući robotiku, autonomne sustave i distribuirano računalstvo.

## Scenariji u kojima su primjenjivi sustavi s više agenata

U kojim je scenarijima dobro koristiti više agenata? Postoji mnogo scenarija u kojima je korisno primijeniti više agenata, a osobito u sljedećim slučajevima:

- **Velika radna opterećenja**: Velika radna opterećenja mogu se podijeliti na manje zadatke i dodijeliti različitim agentima, što omogućuje paralelnu obradu i brže dovršavanje. Primjer je velika zadaća obrade podataka.
- **Složeni zadaci**: Složeni zadaci, poput velikih radnih opterećenja, mogu se podijeliti na manje podzadatke i dodijeliti različitim agentima, od kojih je svaki specijaliziran za određeni aspekt zadatka. Dobar je primjer autonomno vozilo, u kojem različiti agenti upravljaju navigacijom, otkrivanjem prepreka i komunikacijom s drugim vozilima.
- **Raznolika stručnost**: Različiti agenti mogu imati različita područja stručnosti, što im omogućuje učinkovitije rješavanje pojedinih aspekata zadatka nego što bi to mogao jedan agent. Primjer je zdravstvo, gdje agenti mogu upravljati dijagnostikom, planovima liječenja i praćenjem pacijenata.

## Prednosti upotrebe više agenata u odnosu na jednog agenta

Sustav s jednim agentom može dobro funkcionirati za jednostavne zadatke, no za složenije zadatke upotreba više agenata donosi nekoliko prednosti:

- **Specijalizacija**: Svaki agent može biti specijaliziran za određeni zadatak. Ako jedan agent nije specijaliziran, može obavljati sve, ali bi se mogao zbuniti oko toga što učiniti kad naiđe na složen zadatak. Primjerice, mogao bi na kraju obavljati zadatak za koji nije najprikladniji.
- **Skalabilnost**: Lakše je skalirati sustave dodavanjem agenata nego preopterećivanjem jednog agenta.
- **Otpornost na pogreške**: Ako jedan agent zakaže, ostali mogu nastaviti raditi, čime se osigurava pouzdanost sustava.

Razmotrimo primjer: rezervaciju putovanja za korisnika. Sustav s jednim agentom morao bi upravljati svim aspektima postupka rezervacije, od pronalaženja letova do rezervacije hotela i automobila. Da bi to mogao, agent bi morao imati alate za sve te zadatke. To bi moglo dovesti do složenog, monolitnog sustava koji je teško održavati i skalirati. Sustav s više agenata, s druge strane, mogao bi imati različite agente specijalizirane za pronalaženje letova, rezervaciju hotela i najam automobila. Takav bi sustav bio modularniji, lakši za održavanje i skalabilniji.

Usporedite to s turističkom agencijom koju vodi obitelj u odnosu na agenciju koja posluje kao franšiza. U obiteljskoj bi agenciji jedan agent upravljao svim aspektima postupka rezervacije putovanja, dok bi u franšizi različiti agenti upravljali različitim aspektima tog postupka.

## Osnovni elementi implementacije obrasca dizajna s više agenata

Prije implementacije obrasca dizajna s više agenata trebate razumjeti osnovne elemente od kojih se taj obrazac sastoji.

Pojasnimo to konkretnije tako da ponovno razmotrimo primjer rezervacije putovanja za korisnika. U tom bi slučaju osnovni elementi uključivali:

- **Komunikacija među agentima**: Agenti za pronalaženje letova, rezervaciju hotela i najam automobila moraju komunicirati i razmjenjivati informacije o korisnikovim željama i ograničenjima. Trebate odlučiti o protokolima i metodama te komunikacije. Konkretno, agent za pronalaženje letova mora komunicirati s agentom za rezervaciju hotela kako bi se osiguralo da je hotel rezerviran za iste datume kao i let. To znači da agenti moraju razmjenjivati informacije o korisnikovim datumima putovanja, pa trebate odlučiti *koji agenti razmjenjuju informacije i kako ih razmjenjuju*.
- **Mehanizmi koordinacije**: Agenti moraju koordinirati svoje radnje kako bi se ispunile korisnikove želje i ograničenja. Korisnik bi, primjerice, mogao željeti hotel blizu zračne luke, dok bi ograničenje moglo biti da su automobili za najam dostupni samo u zračnoj luci. To znači da agent za rezervaciju hotela mora koordinirati s agentom za najam automobila kako bi se ispunile korisnikove želje i ograničenja. Stoga trebate odlučiti *kako agenti koordiniraju svoje radnje*.
- **Arhitektura agenata**: Agenti moraju imati unutarnju strukturu koja im omogućuje donošenje odluka i učenje iz interakcija s korisnikom. To znači da agent za pronalaženje letova mora imati unutarnju strukturu za odlučivanje o tome koje letove preporučiti korisniku. Stoga trebate odlučiti *kako agenti donose odluke i uče iz svojih interakcija s korisnikom*. Primjer načina na koji agent može učiti i napredovati jest da agent za pronalaženje letova koristi model strojnog učenja za preporuku letova korisniku na temelju njegovih prethodnih preferencija.
- **Vidljivost interakcija među agentima**: Morate moći pratiti međusobnu interakciju više agenata. To znači da su vam potrebni alati i tehnike za praćenje aktivnosti i interakcija agenata. To mogu biti alati za zapisivanje i nadzor, alati za vizualizaciju i metrike performansi.
- **Obrasci za sustave s više agenata**: Postoje različiti obrasci za implementaciju sustava s više agenata, primjerice centralizirane, decentralizirane i hibridne arhitekture. Trebate odabrati obrazac koji najbolje odgovara vašem slučaju upotrebe.
- **Čovjek u petlji**: U većini slučajeva čovjek će biti uključen u proces, a agentima ćete morati odrediti kada da zatraže ljudsku intervenciju. To može biti slučaj kada korisnik zatraži određeni hotel ili let koji agenti nisu preporučili ili zatraži potvrdu prije rezervacije leta ili hotela.

## Vidljivost interakcija među agentima

Važno je da možete pratiti međusobnu interakciju više agenata. Ta je vidljivost ključna za otklanjanje pogrešaka, optimizaciju i osiguravanje učinkovitosti sustava u cjelini. Da biste to postigli, potrebni su vam alati i tehnike za praćenje aktivnosti i interakcija agenata. To mogu biti alati za zapisivanje i nadzor, alati za vizualizaciju i metrike performansi.

Primjerice, pri rezervaciji putovanja za korisnika mogli biste imati nadzornu ploču koja prikazuje status svakog agenta, korisnikove želje i ograničenja te interakcije među agentima. Na toj bi se nadzornoj ploči mogli prikazati korisnikovi datumi putovanja, letovi koje je preporučio agent za letove, hoteli koje je preporučio hotelski agent i automobili za najam koje je preporučio agent za najam automobila. Tako biste jasno vidjeli kako agenti međusobno komuniciraju i ispunjavaju li se korisnikove želje i ograničenja.

Pogledajmo svaki od tih aspekata detaljnije.

- **Alati za zapisivanje i nadzor**: Trebali biste bilježiti svaku radnju koju agent poduzme. Zapis može sadržavati podatke o agentu koji je poduzeo radnju, samoj radnji, vremenu njezina poduzimanja i ishodu. Te se informacije zatim mogu upotrijebiti za otklanjanje pogrešaka, optimizaciju i druge svrhe.

- **Alati za vizualizaciju**: Alati za vizualizaciju mogu vam pomoći da na intuitivniji način uočite interakcije među agentima. Primjerice, mogli biste imati grafikon koji prikazuje tijek informacija među agentima. To bi vam pomoglo prepoznati uska grla, neučinkovitosti i druge probleme u sustavu.

- **Metrike performansi**: Metrike performansi mogu vam pomoći pratiti učinkovitost sustava s više agenata. Primjerice, mogli biste pratiti vrijeme potrebno za dovršetak zadatka, broj zadataka dovršenih u jedinici vremena i točnost preporuka agenata. Te vam informacije mogu pomoći prepoznati područja za poboljšanje i optimizirati sustav.

## Obrasci za sustave s više agenata

Pogledajmo neke konkretne obrasce koje možemo upotrijebiti za izradu aplikacija s više agenata. Evo nekoliko zanimljivih obrazaca koje vrijedi razmotriti:

### Grupni razgovor

Ovaj je obrazac koristan kada želite izraditi aplikaciju za grupni razgovor u kojoj više agenata može međusobno komunicirati. Uobičajeni slučajevi upotrebe uključuju timsku suradnju, korisničku podršku i društveno umrežavanje.

U ovom obrascu svaki agent predstavlja korisnika u grupnom razgovoru, a poruke se razmjenjuju među agentima putem protokola za razmjenu poruka. Agenti mogu slati poruke u grupni razgovor, primati poruke iz njega i odgovarati na poruke drugih agenata.

Ovaj se obrazac može implementirati centraliziranom arhitekturom, u kojoj se sve poruke usmjeravaju preko središnjeg poslužitelja, ili decentraliziranom arhitekturom, u kojoj se poruke razmjenjuju izravno.

![Grupni razgovor](../../../translated_images/hr/multi-agent-group-chat.ec10f4cde556babd.webp)

### Predaja zadatka

Ovaj je obrazac koristan kada želite izraditi aplikaciju u kojoj više agenata može međusobno predavati zadatke.

Uobičajeni slučajevi upotrebe ovog obrasca uključuju korisničku podršku, upravljanje zadacima i automatizaciju tijekova rada.

U ovom obrascu svaki agent predstavlja zadatak ili korak u tijeku rada, a agenti mogu predavati zadatke drugim agentima prema unaprijed definiranim pravilima.

![Predaja zadatka](../../../translated_images/hr/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Suradničko filtriranje

Ovaj je obrazac koristan kada želite izraditi aplikaciju u kojoj više agenata surađuje na davanju preporuka korisnicima.

Suradnja više agenata korisna je zato što svaki agent može imati drukčiju stručnost i na drukčiji način pridonijeti davanju preporuke.

Razmotrimo primjer korisnika koji želi preporuku za najbolju dionicu za kupnju na burzi.

- **Stručnjak za određenu industriju**:. Jedan bi agent mogao biti stručnjak za određenu industriju.
- **Tehnička analiza**: Drugi bi agent mogao biti stručnjak za tehničku analizu.
- **Fundamentalna analiza**: a još jedan agent mogao bi biti stručnjak za fundamentalnu analizu. Suradnjom ti agenti mogu korisniku pružiti sveobuhvatniju preporuku.

![Preporuka](../../../translated_images/hr/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenarij: postupak povrata novca

Zamislite scenarij u kojem korisnik pokušava dobiti povrat novca za proizvod. U postupak može biti uključeno podosta agenata, no podijelimo ih na agente namijenjene baš tom postupku i opće agente koji se mogu upotrebljavati i u drugim postupcima.

**Agenti namijenjeni postupku povrata novca**:

U postupak povrata novca mogli bi biti uključeni sljedeći agenti:

- **Korisnički agent**: Ovaj agent predstavlja korisnika i odgovoran je za pokretanje postupka povrata novca.
- **Prodavateljski agent**: Ovaj agent predstavlja prodavatelja i odgovoran je za obradu povrata novca.
- **Agent za plaćanja**: Ovaj agent predstavlja postupak plaćanja i odgovoran je za povrat novca koji je korisnik platio.
- **Agent za rješavanje problema**: Ovaj agent predstavlja postupak rješavanja problema i odgovoran je za rješavanje svih poteškoća nastalih tijekom postupka povrata novca.
- **Agent za usklađenost**: Ovaj agent predstavlja postupak usklađivanja i odgovoran je za osiguravanje usklađenosti postupka povrata novca s propisima i pravilima.

**Opći agenti**:

Ti se agenti mogu upotrebljavati u drugim dijelovima vašeg poslovanja.

- **Agent za dostavu**: Ovaj agent predstavlja postupak dostave i odgovoran je za povratnu dostavu proizvoda prodavatelju. Ovaj se agent može upotrebljavati i u postupku povrata novca i za uobičajenu dostavu proizvoda, primjerice nakon kupnje.
- **Agent za povratne informacije**: Ovaj agent predstavlja postupak prikupljanja povratnih informacija i odgovoran je za njihovo prikupljanje od korisnika. Povratne informacije mogu se prikupljati u bilo kojem trenutku, a ne samo tijekom postupka povrata novca.
- **Agent za eskalaciju**: Ovaj agent predstavlja postupak eskalacije i odgovoran je za prosljeđivanje problema višoj razini podrške. Tu vrstu agenta možete upotrijebiti u svakom postupku u kojem je potrebno eskalirati problem.
- **Agent za obavijesti**: Ovaj agent predstavlja postupak slanja obavijesti i odgovoran je za slanje obavijesti korisniku u različitim fazama postupka povrata novca.
- **Analitički agent**: Ovaj agent predstavlja analitički postupak i odgovoran je za analizu podataka povezanih s postupkom povrata novca.
- **Agent za reviziju**: Ovaj agent predstavlja postupak revizije i odgovoran je za provjeru ispravnog provođenja postupka povrata novca.
- **Agent za izvješćivanje**: Ovaj agent predstavlja postupak izvješćivanja i odgovoran je za izradu izvješća o postupku povrata novca.
- **Agent za znanje**: Ovaj agent predstavlja upravljanje znanjem i odgovoran je za održavanje baze znanja s informacijama o postupku povrata novca. Ovaj agent može imati znanje o povratima novca, ali i o drugim dijelovima vašeg poslovanja.
- **Sigurnosni agent**: Ovaj agent predstavlja sigurnosni postupak i odgovoran je za osiguravanje sigurnosti postupka povrata novca.
- **Agent za kvalitetu**: Ovaj agent predstavlja postupak upravljanja kvalitetom i odgovoran je za osiguravanje kvalitete postupka povrata novca.

Prethodno je navedeno podosta agenata, i onih namijenjenih baš postupku povrata novca i općih agenata koji se mogu upotrebljavati u drugim dijelovima vašeg poslovanja. Nadamo se da vam je ovo dalo predodžbu o tome kako odlučiti koje agente upotrijebiti u sustavu s više agenata.

## Zadatak

Osmislite sustav s više agenata za proces korisničke podrške. Utvrdite koji su agenti uključeni u proces, koje su njihove uloge i odgovornosti te kako međusobno surađuju. Razmotrite i agente specifične za proces korisničke podrške i opće agente koji se mogu upotrebljavati u drugim dijelovima vašeg poslovanja.

> Razmislite prije nego što pročitate sljedeće rješenje; možda će vam trebati više agenata nego što mislite.

> SAVJET: Razmislite o različitim fazama procesa korisničke podrške i o agentima potrebnima za bilo koji sustav.

## Rješenje

[Rješenje](./solution/solution.md)

## Provjera znanja

### Pitanje 1

Za koji je scenarij sustav s više agenata najprikladniji?

- [ ] A1: Bot za podršku odgovara na česta pitanja koristeći jednu bazu znanja i mali skup alata.
- [ ] A2: Tijek rada za povrat novca zahtijeva zasebne uloge za prijevare, plaćanja i usklađenost, pri čemu svaka ima vlastite alate, a njihovi se rezultati moraju koordinirati.
- [ ] A3: Isti jednostavan zahtjev za klasifikaciju stiže tisućama puta na sat.

### Pitanje 2

Kada je obično bolje odabrati jednog agenta?

- [ ] A1: Zadatak se može obaviti jednim skupom uputa i alata, bez predaje specijalistima.
- [ ] A2: Agent ima pristup više od jednog alata.
- [ ] A3: Tijek rada zahtijeva zasebne uloge s različitim dopuštenjima i neovisnim revizijskim tragovima.

[Rješenja kviza](./solution/solution-quiz.md)

## Sažetak

U ovoj smo lekciji razmotrili obrazac dizajna s više agenata, uključujući scenarije u kojima je primjenjiv, prednosti upotrebe više agenata u odnosu na jednog agenta, osnovne sastavnice implementacije tog obrasca dizajna te načine praćenja međusobne interakcije više agenata.

### Imate li još pitanja o obrascu dizajna s više agenata?

Pridružite se poslužitelju [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o agentima umjetne inteligencije.

## Dodatni resursi

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentacija okvira Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Obrasci dizajna agenata</a>


## Prethodna lekcija

[Dizajn planiranja](../07-planning-design/README.md)

## Sljedeća lekcija

[Metakognicija u agentima umjetne inteligencije](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->