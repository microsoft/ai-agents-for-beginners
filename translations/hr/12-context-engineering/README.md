# Inženjerstvo konteksta za AI agente

[![Inženjerstvo konteksta](../../../translated_images/hr/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

Razumijevanje složenosti aplikacije za koju izrađujete AI agenta važno je za izradu pouzdanog agenta. Moramo izraditi AI agente koji učinkovito upravljaju informacijama kako bi zadovoljili složene potrebe koje nadilaze inženjerstvo upita.

U ovoj ćemo lekciji razmotriti što je inženjerstvo konteksta i kakvu ulogu ima u izradi AI agenata.

## Uvod

U ovoj ćete lekciji naučiti:

• **što je inženjerstvo konteksta** i po čemu se razlikuje od inženjerstva upita.

• **strategije za učinkovito inženjerstvo konteksta**, uključujući pisanje, odabir, sažimanje i izdvajanje informacija.

• **uobičajene pogreške s kontekstom** koje mogu omesti vašeg AI agenta i kako ih ispraviti.

## Ciljevi učenja

Nakon dovršetka ove lekcije znat ćete i razumjeti kako:

• **definirati inženjerstvo konteksta** i razlikovati ga od inženjerstva upita.

• **prepoznati ključne sastavnice konteksta** u aplikacijama velikih jezičnih modela (LLM-a) .

• **primijeniti strategije pisanja, odabira, sažimanja i izdvajanja konteksta** kako biste poboljšali rad agenata.

• **prepoznati uobičajene pogreške s kontekstom** kao što su trovanje, odvlačenje pažnje, zbunjivanje i sukob te primijeniti tehnike ublažavanja.

## Što je inženjerstvo konteksta?

Za AI agente kontekst je ono što usmjerava planiranje njihovih radnji. Inženjerstvo konteksta praksa je osiguravanja da AI agent ima prave informacije za dovršetak sljedećeg koraka zadatka. Budući da je veličina kontekstnog prozora ograničena, kao graditelji agenata moramo izraditi sustave i procese za upravljanje dodavanjem, uklanjanjem i sažimanjem informacija u kontekstnom prozoru.

### Inženjerstvo upita u usporedbi s inženjerstvom konteksta

Inženjerstvo upita usredotočeno je na jedan skup statičnih uputa za učinkovito usmjeravanje AI agenata skupom pravila. Inženjerstvo konteksta odnosi se na upravljanje dinamičnim skupom informacija, uključujući početni upit, kako bi AI agent s vremenom imao sve što mu je potrebno. Glavna je zamisao inženjerstva konteksta učiniti taj proces ponovljivim i pouzdanim.

### Vrste konteksta

[![Vrste konteksta](../../../translated_images/hr/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Važno je upamtiti da kontekst nije samo jedna stvar. Informacije koje su potrebne AI agentu mogu dolaziti iz različitih izvora, a na nama je da osiguramo da agent ima pristup tim izvorima:

Vrste konteksta kojima će AI agent možda morati upravljati uključuju:

• **Upute:** One su poput agentovih „pravila” – upiti, poruke sustava, primjeri s nekoliko primjera (koji pokazuju AI-ju kako nešto učiniti)i opisi alata koje može upotrijebiti. Tu se područje inženjerstva upita isprepliće s inženjerstvom konteksta.

• **Znanje:** Obuhvaća činjenice, informacije dohvaćene iz baza podataka ili dugoročna sjećanja koja je agent prikupio. U to spada integracija sustava za generiranje uz dohvat (RAG) ako agentu treba pristup različitim spremištima znanja i bazama podataka.

• **Alati:** To su definicije vanjskih funkcija, API-ja i MCP poslužitelja koje agent može pozivati, kao i povratne informacije (rezultati) koje dobiva njihovom upotrebom.

• **Povijest razgovora:** Razgovor koji se odvija s korisnikom. S vremenom ti razgovori postaju dulji i složeniji, pa zauzimaju prostor u kontekstnom prozoru.

• **Korisničke postavke:** Informacije o tome što se korisniku sviđa ili ne sviđa, naučene tijekom vremena. One se mogu pohraniti i upotrijebiti pri donošenju važnih odluka kako bi se korisniku pomoglo.

## Strategije za učinkovito inženjerstvo konteksta

### Strategije planiranja

[![Najbolje prakse inženjerstva konteksta](../../../translated_images/hr/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Dobro inženjerstvo konteksta počinje dobrim planiranjem. Evo pristupa koji će vam pomoći da počnete razmišljati o primjeni koncepta inženjerstva konteksta:

1. **Jasno definirajte rezultate** – Rezultati zadataka koji će se dodijeliti AI agentima trebaju biti jasno definirani. Odgovorite na pitanje: „Kako će svijet izgledati kada AI agent dovrši zadatak?” Drugim riječima, kakvu promjenu, informaciju ili odgovor korisnik treba dobiti nakon interakcije s AI agentom?
2. **Mapirajte kontekst** – Nakon što definirate rezultate rada AI agenta, trebate odgovoriti na pitanje: „Koje informacije trebaju AI agentu da bi dovršio ovaj zadatak?” Tako možete početi mapirati gdje se te informacije nalaze.
3. **Izradite procesne tokove za kontekst** – Sada kada znate gdje se informacije nalaze, trebate odgovoriti na pitanje: „Kako će agent doći do tih informacija?” To se može učiniti na razne načine, uključujući RAG, upotrebu MCP poslužitelja i drugih alata.

### Praktične strategije

Planiranje je važno, no kad informacije počnu ulaziti u kontekstni prozor našeg agenta, potrebne su nam praktične strategije za upravljanje njima:

#### Upravljanje kontekstom

Iako se neke informacije automatski dodaju u kontekstni prozor, inženjerstvo konteksta podrazumijeva aktivnije upravljanje tim informacijama, što se može postići s nekoliko strategija:

 1. **Agentova bilježnica**
 To AI agentu omogućuje da tijekom jedne sesije bilježi relevantne informacije o trenutačnim zadacima i interakcijama s korisnikom. Bilješke bi se trebale nalaziti izvan kontekstnog prozora, u datoteci ili objektu tijekom izvođenja, koji agent prema potrebi može dohvatiti kasnije tijekom sesije.

 2. **Sjećanja**
 Bilježnice su prikladne za upravljanje informacijama izvan kontekstnog prozora jedne sesije. Sjećanja agentima omogućuju pohranu i dohvaćanje relevantnih informacija tijekom više sesija. To mogu biti sažeci, korisničke postavke i povratne informacije za buduća poboljšanja.

 3. **Sažimanje konteksta**
  Kada kontekstni prozor naraste i približi se svojem ograničenju, mogu se primijeniti tehnike poput sažimanja i skraćivanja. To može podrazumijevati zadržavanje samo najrelevantnijih informacija ili uklanjanje starijih poruka.
  
 4. **Sustavi s više agenata**
  Razvoj sustava s više agenata jedan je od oblika inženjerstva konteksta jer svaki agent ima vlastiti kontekstni prozor. Način dijeljenja i prosljeđivanja konteksta različitim agentima još je jedan čimbenik koji treba isplanirati pri izradi takvih sustava.
  
 5. **Okruženja s izoliranim izvršavanjem**
  Ako agent treba pokrenuti neki kod ili obraditi velike količine informacija iz dokumenta, obrada rezultata može zahtijevati mnogo tokena. Umjesto da se sve to pohranjuje u kontekstni prozor, agent može upotrijebiti izolirano okruženje u kojem se taj kod može pokrenuti, a zatim pročitati samo rezultate i druge relevantne informacije.
  
 6. **Objekti stanja tijekom izvođenja**
   To se postiže stvaranjem spremnika informacija za upravljanje situacijama u kojima agent treba pristup određenim informacijama. Kod složenog zadatka agent tako može pohranjivati rezultate svakog podzadatka korak po korak, čime se kontekst zadržava povezanim samo s tim određenim podzadatkom.

#### Pregled konteksta

Nakon primjene neke od ovih strategija vrijedi provjeriti što je sljedeći poziv modelu doista primio. Korisno pitanje za otklanjanje poteškoća glasi:

> Je li agent učitao previše konteksta, pogrešan kontekst ili propustio kontekst koji mu je bio potreban?

Ne morate bilježiti sirove upite, izlaze alata ni sadržaj sjećanja da biste odgovorili na to pitanje. U produkcijskom okruženju radije upotrebljavajte sažete zapise o pregledu konteksta koji bilježe količine, ID-jeve, sažetke i oznake pravila:

- **Odabir:** Pratite koliko je kandidatskih isječaka, alata ili sjećanja razmotreno, koliko ih je odabrano te koje je pravilo ili ocjena uzrokovala odbacivanje ostalih.
- **Sažimanje:** Zabilježite raspon izvora ili ID praćenja, ID sažetka, procijenjeni broj tokena prije i nakon sažimanja te je li sirovi sadržaj izostavljen iz sljedećeg poziva.
- **Izdvajanje:** Zabilježite koji je podzadatak pokrenut u zasebnom agentu, sesiji ili izoliranom okruženju, kakav je sažetak s ograničenim opsegom vraćen te je li opsežan izlaz alata ostao izvan konteksta nadređenog agenta.
- **Sjećanje i RAG:** Pohranjujte ID-jeve dohvaćenih dokumenata i sjećanja, ocjene, odabrane ID-jeve i status uklanjanja osobnih podataka umjesto cjelovitog dohvaćenog teksta.
- **Sigurnost i privatnost:** Dajte prednost sažecima, ID-jevima, rasponima tokena i oznakama pravila umjesto osjetljivom tekstu upita, argumentima alata, rezultatima alata ili sadržaju korisničkih sjećanja.

Cilj nije zadržati više konteksta. Cilj je ostaviti dovoljno dokaza da razvojni inženjer može utvrditi koja je strategija konteksta primijenjena i je li promijenila sljedeći poziv modelu na željeni način.

### Primjer inženjerstva konteksta

Recimo da želimo da AI agent **"rezervira putovanje u Pariz."**

• Jednostavan agent koji se služi samo inženjerstvom upita mogao bi jednostavno odgovoriti: **"Dobro, kada biste željeli ići u Pariz?**". Obradio je samo vaše izravno pitanje u trenutku kada ga je korisnik postavio.

• Agent koji se služi opisanim strategijama inženjerstva konteksta učinio bi mnogo više. Prije nego što uopće odgovori, sustav bi mogao:

  ◦ **provjeriti vaš kalendar** kako bi pronašao slobodne datume (i dohvatiti podatke u stvarnom vremenu).

 ◦ **prisjetiti se vaših dosadašnjih putnih preferencija** (iz dugoročnog pamćenja) primjerice željene zrakoplovne tvrtke, proračuna ili sklonosti izravnim letovima.

 ◦ **prepoznati dostupne alate** za rezervaciju letova i hotela.

- Primjer odgovora mogao bi glasiti: „Bok [Your Name]! vidim da ste slobodni prvi tjedan listopada. Želite li da potražim izravne letove za Pariz [Preferred Airline] unutar vašeg uobičajenog proračuna od [Budget]?” Ovaj bogatiji odgovor, prilagođen kontekstu, pokazuje snagu inženjerstva konteksta.

## Uobičajene pogreške s kontekstom

### Trovanje konteksta

**Što je to:** Kada halucinacija (netočna informacija koju je generirao LLM) ili pogreška uđe u kontekst i opetovano se uzima u obzir, zbog čega agent slijedi nemoguće ciljeve ili razvija besmislene strategije.

**Što učiniti:** Uvedite **provjeru valjanosti konteksta** i **karantenu**. Provjerite valjanost informacija prije dodavanja u dugoročno pamćenje. Ako se otkrije moguće trovanje, započnite nove niti konteksta kako biste spriječili širenje netočnih informacija.

**Primjer rezervacije putovanja:** Vaš agent halucinira **izravni let iz male lokalne zračne luke u udaljeni međunarodni grad** koji zapravo nema međunarodne letove. Ta nepostojeća informacija o letu sprema se u kontekst. Kasnije, kada zatražite od agenta da rezervira let, on stalno pokušava pronaći karte za tu nemoguću rutu, što dovodi do ponovljenih pogrešaka.

**Rješenje:** Uvedite korak koji **provjerava postojanje letova i ruta putem API-ja s podacima u stvarnom vremenu** _prije_ dodavanja pojedinosti o letu u radni kontekst agenta. Ako provjera ne uspije, netočna informacija stavlja se u „karantenu” i više se ne upotrebljava.

### Odvlačenje pažnje konteksta

**Što je to:** Kada kontekst postane toliko opsežan da se model previše usredotočuje na prikupljenu povijest umjesto da se služi onime što je naučio tijekom treniranja, što dovodi do ponavljajućih ili nekorisnih radnji. Modeli mogu početi griješiti i prije nego što se kontekstni prozor popuni.

**Što učiniti:** Primijenite **sažimanje konteksta**. Povremeno sažmite prikupljene informacije u kraće sažetke, zadržavajući važne pojedinosti i uklanjajući suvišnu povijest. To pomaže „resetirati” fokus.

**Primjer rezervacije putovanja:** Dugo ste razgovarali o raznim odredištima iz snova, uključujući detaljan opis putovanja s ruksakom od prije dvije godine. Kada napokon zatražite da **"mi pronađeš jeftin let za** **sljedeći mjesec****,"** agent se zaglavi u starim, nevažnim pojedinostima pa vas stalno pita o opremi za putovanje s ruksakom ili prijašnjim planovima putovanja, zanemarujući vaš trenutačni zahtjev.

**Rješenje:** Nakon određenog broja razmjena ili kada kontekst postane preopsežan, agent bi trebao **sažeti najnovije i najrelevantnije dijelove razgovora** – usredotočujući se na vaše trenutačne datume putovanja i odredište – te upotrijebiti taj sažetak za sljedeći poziv LLM-u, odbacujući manje relevantnu povijest razgovora.

### Zbunjenost konteksta

**Što je to:** Kada nepotreban kontekst, često u obliku prevelikog broja dostupnih alata, navede model da generira loše odgovore ili poziva irelevantne alate. Manji modeli osobito su podložni toj pojavi.

**Što učiniti:** Uvedite **upravljanje skupom dostupnih alata** primjenom tehnika RAG-a. Pohranite opise alata u vektorsku bazu podataka i odaberite _samo_ najrelevantnije alate za svaki pojedini zadatak. Istraživanja pokazuju da broj odabranih alata treba ograničiti na manje od 30.

**Primjer rezervacije putovanja:** Vaš agent ima pristup desecima alata: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, itd. Pitate: **"Koji je najbolji način kretanja po Parizu?"** Zbog golemog broja alata agent se zbuni i pokuša pozvati `book_flight` _unutar_ Pariza ili `rent_car` iako preferirate javni prijevoz, jer se opisi alata mogu preklapati ili agent jednostavno ne može odrediti koji je najbolji.

**Rješenje:** Primijenite **RAG na opise alata**. Kada pitate o kretanju po Parizu, sustav dinamički dohvaća _samo_ najrelevantnije alate, kao što su `rent_car` ili `public_transport_info` na temelju vašeg upita te LLM-u predstavlja usmjereni skup alata.

### Sukob konteksta

**Što je to:** Kada se u kontekstu nalaze proturječne informacije, što dovodi do nedosljednog zaključivanja ili loših konačnih odgovora. To se često događa kada informacije pristižu u fazama, a rane, netočne pretpostavke ostanu u kontekstu.

**Što učiniti:** Primijenite **pročišćavanje konteksta** i **izdvajanje**. Pročišćavanje znači uklanjanje zastarjelih ili proturječnih informacija kako pristižu nove pojedinosti. Izdvajanje modelu daje zaseban radni prostor „bilježnice” za obradu informacija bez zatrpavanja glavnog konteksta.

**Primjer rezervacije putovanja:** U početku svojem agentu kažete, **"Želim letjeti ekonomskom klasom."** Kasnije tijekom razgovora predomislite se i kažete, **"Zapravo, za ovo putovanje radije bih putovao poslovnom klasom."** Ako obje upute ostanu u kontekstu, agent bi mogao dobiti proturječne rezultate pretraživanja ili se zbuniti oko toga kojoj sklonosti dati prednost.

**Rješenje:** Primijenite **obrezivanje konteksta**. Kad je nova uputa u suprotnosti sa starom, starija se uputa uklanja iz konteksta ili se izričito poništava. Druga je mogućnost da agent upotrijebi **radnu bilježnicu** kako bi uskladio proturječne sklonosti prije donošenja odluke i osigurao da njegove postupke usmjerava samo konačna, usklađena uputa.

## Imate još pitanja o inženjerstvu konteksta?

Pridružite se [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kako biste upoznali druge polaznike, sudjelovali u terminima za konzultacije i dobili odgovore na pitanja o AI agentima.
## Prethodna lekcija

[Protokoli za agente](../11-agentic-protocols/README.md)

## Sljedeća lekcija

[Memorija za AI agente](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->