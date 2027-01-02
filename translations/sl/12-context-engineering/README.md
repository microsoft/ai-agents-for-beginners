# Inženiring konteksta za agente UI

[![Inženiring konteksta](../../../translated_images/sl/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

Razumevanje zapletenosti aplikacije, za katero gradite agenta UI, je pomembno za njegovo zanesljivost. Graditi moramo agente UI, ki učinkovito upravljajo informacije, da bi zadostili kompleksnim potrebam, ki presegajo promptno inženirstvo.

V tej lekciji bomo obravnavali, kaj je inženiring konteksta in kakšna je njegova vloga pri gradnji agentov UI.

## Uvod

V tej lekciji bomo obravnavali:

• **Kaj je inženiring konteksta** in zakaj se razlikuje od promptnega inženirstva.

• **Strategije za učinkovit inženiring konteksta**, vključno s tem, kako zapisovati, izbirati, stiskati in izolirati informacije.

• **Pogoste napake v kontekstu** ki lahko iztirijo vašega agenta UI, in kako jih odpraviti.

## Učni cilji

Po zaključku te lekcije boste razumeli, kako:

• **opredeliti inženiring konteksta** in ga razlikovati od promptnega inženirstva.

• **prepoznati ključne sestavine konteksta** v aplikacijah velikih jezikovnih modelov (LLM) .

• **uporabiti strategije za zapisovanje, izbiranje, stiskanje in izoliranje konteksta** za izboljšanje delovanja agenta.

• **prepoznati pogoste napake v kontekstu** kot so zastrupljanje, odvračanje pozornosti, zmeda in konflikt, ter uporabiti tehnike za njihovo ublažitev.

## Kaj je inženiring konteksta?

Pri agentih UI kontekst usmerja načrtovanje dejanj agenta UI. Inženiring konteksta je praksa zagotavljanja, da ima agent UI prave informacije za izvedbo naslednjega koraka naloge. Velikost kontekstnega okna je omejena, zato moramo kot snovalci agentov zgraditi sisteme in procese za upravljanje dodajanja, odstranjevanja in zgoščevanja informacij v kontekstnem oknu.

### Promptno inženirstvo in inženiring konteksta

Promptno inženirstvo se osredotoča na en sam nabor statičnih navodil, ki agenta UI učinkovito usmerjajo z določenimi pravili. Inženiring konteksta pa pomeni upravljanje dinamičnega nabora informacij, vključno z začetnim pozivom, da zagotovimo, da ima agent UI sčasoma vse, kar potrebuje. Osrednja zamisel inženiringa konteksta je, da ta proces postane ponovljiv in zanesljiv.

### Vrste konteksta

[![Vrste konteksta](../../../translated_images/sl/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Pomembno je vedeti, da kontekst ni le ena sama stvar. Informacije, ki jih potrebuje agent UI, lahko prihajajo iz različnih virov, naša naloga pa je zagotoviti, da ima agent dostop do njih:

Vrste konteksta, ki jih bo agent UI morda moral upravljati, vključujejo:

• **Navodila:** Ta so podobna agentovim »pravilom« – pozivom, sistemskim sporočilom in primerom few-shot, (ki UI prikazujejo, kako nekaj narediti), ter opisom orodij, ki jih lahko uporablja. Tu se področji promptnega inženirstva in inženiringa konteksta prepletata.

• **Znanje:** To vključuje dejstva, informacije, pridobljene iz podatkovnih baz, in dolgoročne spomine, ki jih je agent nabral. Sem spada tudi vključitev sistema Retrieval Augmented Generation (RAG) , če agent potrebuje dostop do različnih zbirk znanja in podatkovnih baz.

• **Orodja:** To so opredelitve zunanjih funkcij, API-jev in strežnikov MCP, ki jih lahko agent pokliče, skupaj s povratnimi informacijami (o rezultatih) njihove uporabe.

• **Zgodovina pogovora:** Tekoči dialog z uporabnikom. Sčasoma postajajo ti pogovori daljši in zapletenejši, zato zavzamejo prostor v kontekstnem oknu.

• **Uporabniške preference:** Informacije o tem, kaj je uporabniku všeč ali ne, ki se jih agent sčasoma nauči. Te informacije lahko shrani in jih uporabi pri sprejemanju pomembnih odločitev, da bi pomagal uporabniku.

## Strategije za učinkovit inženiring konteksta

### Strategije načrtovanja

[![Najboljše prakse za inženiring konteksta](../../../translated_images/sl/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Dober inženiring konteksta se začne z dobrim načrtovanjem. Spodaj je pristop, ki vam bo pomagal začeti razmišljati o uporabi koncepta inženiringa konteksta:

1. **Jasno opredelite rezultate** – Rezultati nalog, dodeljenih agentom UI, morajo biti jasno opredeljeni. Odgovorite na vprašanje: »Kako bo videti svet, ko bo agent UI končal svojo nalogo?« Z drugimi besedami: kakšno spremembo, informacijo ali odgovor naj bi uporabnik dobil po interakciji z agentom UI?
2. **Začrtajte kontekst** – Ko opredelite rezultate dela agenta UI, morate odgovoriti na vprašanje: »Katere informacije potrebuje agent UI za dokončanje te naloge?« Tako lahko začnete določati, kje so te informacije na voljo.
3. **Ustvarite kontekstne cevovode** – Zdaj, ko veste, kje so informacije, morate odgovoriti na vprašanje: »Kako bo agent pridobil te informacije?« To lahko dosežete na različne načine, med drugim z RAG, uporabo strežnikov MCP in drugimi orodji.

### Praktične strategije

Načrtovanje je pomembno, toda ko začnejo informacije pritekati v kontekstno okno agenta, potrebujemo praktične strategije za njihovo upravljanje:

#### Upravljanje konteksta

Nekatere informacije se bodo v kontekstno okno dodale samodejno, vendar inženiring konteksta pomeni, da pri upravljanju teh informacij prevzamemo aktivnejšo vlogo. To lahko storimo z nekaj strategijami:

 1. **Agentova beležka**
 Agentu UI omogoča, da si med posamezno sejo zapisuje pomembne informacije o trenutnih nalogah in interakcijah z uporabnikom. Beležka mora biti shranjena zunaj kontekstnega okna, v datoteki ali objektu med izvajanjem, do katerega lahko agent po potrebi pozneje dostopa v tej seji.

 2. **Spomini**
 Beležke so primerne za upravljanje informacij zunaj kontekstnega okna posamezne seje. Spomini agentom omogočajo shranjevanje in pridobivanje pomembnih informacij v več sejah. To lahko vključuje povzetke, uporabniške preference in povratne informacije za prihodnje izboljšave.

 3. **Stiskanje konteksta**
  Ko se kontekstno okno veča in približuje svoji omejitvi, lahko uporabimo tehnike, kot sta povzemanje in krajšanje. Pri tem ohranimo le najpomembnejše informacije ali odstranimo starejša sporočila.
  
 4. **Večagentni sistemi**
  Razvoj večagentnega sistema je oblika inženiringa konteksta, saj ima vsak agent svoje kontekstno okno. Pri gradnji takih sistemov je treba načrtovati tudi, kako se kontekst deli in posreduje različnim agentom.
  
 5. **Pesku podobna okolja**
  Če mora agent zagnati kodo ali obdelati velike količine informacij v dokumentu, lahko obdelava rezultatov zahteva veliko število žetonov. Namesto da vse to shranjuje v kontekstnem oknu, lahko agent uporabi peskovniško okolje, v katerem zažene kodo in prebere le rezultate ter druge pomembne informacije.
  
 6. **Objekti stanja med izvajanjem**
   To dosežemo z ustvarjanjem vsebnikov informacij za upravljanje situacij, v katerih agent potrebuje dostop do določenih informacij. Pri kompleksni nalogi bi tako agent lahko shranjeval rezultate vsakega podopravila sproti, korak za korakom, kontekst pa bi ostal povezan le s tem podopravilom.

#### Pregled konteksta

Ko uporabite eno od teh strategij, je vredno preveriti, kaj je dejansko prejela naslednja zahteva za model. Pri odpravljanju napak si lahko pomagate z vprašanjem:

> Ali je agent naložil preveč konteksta, napačen kontekst ali pa je spregledal kontekst, ki ga je potreboval?

Za odgovor na to vprašanje vam ni treba beležiti surovih pozivov, izhodov orodij ali vsebine spominov. V produkciji raje uporabljajte majhne zapise za pregled konteksta, ki zajemajo števila, ID-je, zgoščene vrednosti in oznake pravilnikov:

- **Izbiranje:** Spremljajte, koliko kandidatnih odlomkov, orodij ali spominov je bilo upoštevanih, koliko jih je bilo izbranih ter katero pravilo ali ocena je povzročila izločitev preostalih.
- **Stiskanje:** Zabeležite izvorni obseg ali ID sledi, ID povzetka, ocenjeno število žetonov pred stiskanjem in po njem ter podatek o tem, ali je bila surova vsebina izključena iz naslednje zahteve.
- **Izolacija:** Zabeležite, katero podopravilo se je izvedlo v ločenem agentu, seji ali peskovniku, kakšen omejen povzetek je bil vrnjen in ali je obsežen izhod orodja ostal zunaj konteksta nadrejenega agenta.
- **Pomnilnik in RAG:** Namesto celotnega pridobljenega besedila shranite ID-je pridobljenih dokumentov, ID-je spominov, ocene, izbrane ID-je in stanje redakcije.
- **Varnost in zasebnost:** Namesto občutljivega besedila pozivov, argumentov orodij, rezultatov orodij ali vsebine uporabniških spominov raje uporabljajte zgoščene vrednosti, ID-je, razrede števila žetonov in oznake pravilnikov.

Cilj ni ohraniti več konteksta. Ohraniti želimo dovolj dokazov, da lahko razvijalec ugotovi, katera strategija konteksta je bila uporabljena in ali je predvideno vplivala na naslednjo zahtevo za model.

### Primer inženiringa konteksta

Recimo, da želimo, da agent UI **"Rezerviraj mi potovanje v Pariz."**

• Preprost agent, ki uporablja samo promptno inženirstvo, bi lahko zgolj odgovoril: **"V redu, kdaj želite iti v Pariz?**". Obdelal je le vaše neposredno vprašanje v trenutku, ko ga je uporabnik zastavil.

• Agent, ki uporablja opisane strategije inženiringa konteksta, bi naredil veliko več. Preden bi sploh odgovoril, bi lahko njegov sistem:

  ◦ **preveril vaš koledar** in poiskal proste datume (ter pridobil podatke v realnem času).

 ◦ **priklical pretekle potovalne preference** (iz dolgoročnega pomnilnika) na primer o vaši priljubljeni letalski družbi, proračunu ali tem, ali imate raje direktne lete.

 ◦ **poiskal razpoložljiva orodja** za rezervacijo letov in hotelov.

- Primer odgovora bi se lahko glasil: »Živjo [Your Name]! Vidim, da ste prosti prvi teden oktobra. Naj poiščem direktne lete v Pariz [Preferred Airline] v okviru vašega običajnega proračuna [Budget]?« Ta bogatejši odgovor, prilagojen kontekstu, ponazarja moč inženiringa konteksta.

## Pogoste napake v kontekstu

### Zastrupljanje konteksta

**Kaj je to:** Ko halucinacija ((napačna informacija, ki jo ustvari LLM)) ali napaka vstopi v kontekst in se nanjo večkrat sklicujemo, zaradi česar agent sledi nedosegljivim ciljem ali razvije nesmiselne strategije.

**Kaj storiti:** Uvedite **preverjanje konteksta** in **karanteno**. Preverite informacije, preden jih dodate v dolgoročni pomnilnik. Če zaznate morebitno zastrupljanje, začnite nove niti konteksta, da preprečite širjenje napačnih informacij.

**Primer rezervacije potovanja:** Vaš agent si izmisli **direkten let z majhnega lokalnega letališča v oddaljeno mednarodno mesto** ki sploh ne ponuja mednarodnih letov. Ta neobstoječi podatek o letu se shrani v kontekst. Pozneje, ko agenta prosite za rezervacijo, še naprej išče vozovnice za to nemogočo pot, kar vodi do ponavljajočih se napak.

**Rešitev:** Uvedite korak, ki **z API-jem v realnem času preveri obstoj leta in pot** _preden_ podatek o letu doda v delovni kontekst agenta. Če preverjanje ne uspe, se napačna informacija »da v karanteno« in se je ne uporablja več.

### Odvračanje pozornosti v kontekstu

**Kaj je to:** Ko kontekst postane tako obsežen, da se model preveč osredotoča na nakopičeno zgodovino namesto na znanje, pridobljeno med učenjem, kar vodi v ponavljajoča se ali nekoristna dejanja. Modeli lahko začnejo delati napake, še preden je kontekstno okno polno.

**Kaj storiti:** Uporabite **povzemanje konteksta**. Občasno stisnite nakopičene informacije v krajše povzetke, pri čemer ohranite pomembne podrobnosti in odstranite odvečno zgodovino. Tako boste pomagali »ponastaviti« fokus.

**Primer rezervacije potovanja:** Že dolgo se pogovarjate o različnih sanjskih destinacijah, vključno s podrobnim pripovedovanjem o svojem pohodniškem potovanju izpred dveh let. Ko končno prosite agenta, naj **"mi poišče poceni let za** **naslednji mesec****,"** se agent zaplete v stare, nepomembne podrobnosti in vas še naprej sprašuje o pohodniški opremi ali preteklih načrtih poti, namesto da bi upošteval vašo trenutno zahtevo.

**Rešitev:** Po določenem številu izmenjav ali ko kontekst postane preobsežen, naj agent **povzame najnovejše in najpomembnejše dele pogovora** – osredotoči naj se na trenutne datume potovanja in cilj – ter ta zgoščeni povzetek uporabi pri naslednji zahtevi za LLM, manj pomemben zgodovinski klepet pa zavrže.

### Zmeda v kontekstu

**Kaj je to:** Ko nepotreben kontekst, pogosto v obliki prevelikega števila razpoložljivih orodij, povzroči, da model ustvari slabe odgovore ali pokliče nepomembna orodja. Manjši modeli so za to še posebej dovzetni.

**Kaj storiti:** Uvedite **upravljanje nabora orodij** z uporabo tehnik RAG. Opise orodij shranite v vektorsko podatkovno bazo in izberite _samo_ najpomembnejša orodja za posamezno nalogo. Raziskave kažejo, da je izbiro orodij priporočljivo omejiti na manj kot 30.

**Primer rezervacije potovanja:** Vaš agent ima dostop do več deset orodij: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`itd. Vprašate: **"Kako se je najbolje premikati po Parizu?"** Zaradi velikega števila orodij se agent zmede in poskuša poklicati `book_flight` _v_ Parizu ali `rent_car` čeprav imate raje javni prevoz, saj se opisi orodij morda prekrivajo ali agent preprosto ne zna izbrati najprimernejšega.

**Rešitev:** Uporabite **RAG za opise orodij**. Ko vprašate, kako se premikati po Parizu, sistem dinamično pridobi _samo_ najpomembnejša orodja, na primer `rent_car` ali `public_transport_info` glede na vaše vprašanje ter modelu LLM predstavi osredotočen nabor orodij.

### Konflikt v kontekstu

**Kaj je to:** Ko so v kontekstu nasprotujoče si informacije, kar vodi v nedosledno sklepanje ali slabe končne odgovore. To se pogosto zgodi, ko informacije prihajajo postopoma, zgodnje napačne predpostavke pa ostanejo v kontekstu.

**Kaj storiti:** Uporabite **obrezovanje konteksta** in **prenos obdelave drugam**. Obrezovanje pomeni odstranjevanje zastarelih ali nasprotujočih si informacij ob prihodu novih podrobnosti. Prenos obdelave drugam modelu zagotovi ločen delovni prostor v obliki »beležke«, v katerem lahko obdeluje informacije, ne da bi obremenjeval glavni kontekst.

**Primer rezervacije potovanja:** Svojemu agentu najprej poveste, **"Želim leteti v ekonomskem razredu."** Pozneje v pogovoru si premislite in rečete, **"Pravzaprav bi za to potovanje raje letel v poslovnem razredu."** Če obe navodili ostaneta v kontekstu, lahko agent prejme nasprotujoče si rezultate iskanja ali se zmede glede tega, kateri izbiri naj da prednost.

**Rešitev:** Uvedite **obrezovanje konteksta**. Ko je novo navodilo v nasprotju s starim, se starejše navodilo odstrani ali v kontekstu izrecno razveljavi. Agent lahko namesto tega uporabi **začasni zapis** za uskladitev nasprotujočih si želja pred odločitvijo, s čimer zagotovi, da njegova dejanja usmerja samo končno, dosledno navodilo.

## Imate še vprašanja o inženiringu konteksta?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) in spoznajte druge udeležence, udeležite se govorilnih ur ter dobite odgovore na vprašanja o agentih umetne inteligence.
## Prejšnja lekcija

[Protokoli agentov](../11-agentic-protocols/README.md)

## Naslednja lekcija

[Pomnilnik za agente umetne inteligence](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->