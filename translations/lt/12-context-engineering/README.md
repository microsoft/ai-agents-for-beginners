# Konteksto inžinerija DI agentams

[![Konteksto inžinerija](../../../translated_images/lt/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

Svarbu suprasti programos, kuriai kuriate DI agentą, sudėtingumą, kad agentas būtų patikimas. Turime kurti DI agentus, kurie veiksmingai valdo informaciją ir sprendžia sudėtingus poreikius, peržengiančius promptų inžinerijos ribas.

Šioje pamokoje aptarsime, kas yra konteksto inžinerija ir koks jos vaidmuo kuriant DI agentus.

## Įvadas

Šioje pamokoje aptarsime:

• **Kas yra konteksto inžinerija** ir kuo ji skiriasi nuo promptų inžinerijos.

• **Veiksmingos konteksto inžinerijos strategijas**, įskaitant tai, kaip rašyti, pasirinkti, glaudinti ir izoliuoti informaciją.

• **Dažniausias konteksto klaidas** kurios gali sutrikdyti DI agento veikimą, ir kaip jas ištaisyti.

## Mokymosi tikslai

Baigę šią pamoką, suprasite, kaip:

• **apibrėžti konteksto inžineriją** ir atskirti ją nuo promptų inžinerijos;

• **nustatyti pagrindinius konteksto komponentus** didelių kalbos modelių ((LLM)) programose;

• **taikyti konteksto rašymo, pasirinkimo, glaudinimo ir izoliavimo strategijas** agento veikimui pagerinti;

• **atpažinti dažniausias konteksto klaidas** tokias kaip užnuodijimas, dėmesio blaškymas, painiava ir konfliktai, ir taikyti jų mažinimo metodus.

## Kas yra konteksto inžinerija?

DI agentams kontekstas lemia, kaip planuojami tam tikri agento veiksmai. Konteksto inžinerija – tai praktika, užtikrinanti, kad DI agentas turėtų reikiamą informaciją kitam užduoties žingsniui atlikti. Konteksto lango dydis ribotas, todėl kurdami agentus turime kurti sistemas ir procesus, padedančius į konteksto langą įtraukti, iš jo pašalinti ir jame sutraukti informaciją.

### Promptų inžinerija ir konteksto inžinerija

Promptų inžinerija orientuota į vieną nekintančių instrukcijų rinkinį, kuris veiksmingai nukreipia DI agentų veiksmus pagal tam tikras taisykles. Konteksto inžinerija – tai dinamiško informacijos rinkinio, įskaitant pradinį promptą, valdymas, kad DI agentas laikui bėgant turėtų tai, ko jam reikia. Pagrindinė konteksto inžinerijos idėja – užtikrinti, kad šį procesą būtų galima pakartoti ir kad jis būtų patikimas.

### Konteksto tipai

[![Konteksto tipai](../../../translated_images/lt/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Svarbu nepamiršti, kad kontekstas nėra vienas dalykas. DI agentui reikalinga informacija gali būti gaunama iš įvairių šaltinių, o mes turime užtikrinti, kad agentas galėtų jais naudotis:

DI agentui gali tekti valdyti šių tipų kontekstą:

• **Instrukcijos:** Tai tarsi agento „taisyklės“ – promptai, sistemos pranešimai, kelių pavyzdžių rinkiniai (parodantys DI, kaip ką nors atlikti), taip pat įrankių, kuriuos jis gali naudoti, aprašymai. Čia promptų inžinerija susijungia su konteksto inžinerija.

• **Žinios:** Tai apima faktus, iš duomenų bazių gautą informaciją arba agento sukauptus ilgalaikius prisiminimus. Tai gali apimti papildytosios generacijos pagal paiešką integravimą (RAG) sistemoje, jei agentui reikia pasiekti skirtingas žinių saugyklas ir duomenų bazes.

• **Įrankiai:** Tai išorinių funkcijų, API ir MCP serverių, kuriuos agentas gali iškviesti, aprašai bei atsiliepimai (rezultatai) gaunami juos naudojant.

• **Pokalbio istorija:** Vykstantis dialogas su naudotoju. Laikui bėgant šie pokalbiai ilgėja ir sudėtingėja, todėl užima vietą konteksto lange.

• **Naudotojo nuostatos:** Informacija apie tai, kas naudotojui patinka ar nepatinka, sukaupta laikui bėgant. Ją galima išsaugoti ir pasitelkti priimant svarbius sprendimus, kad naudotojui būtų geriau padedama.

## Veiksmingos konteksto inžinerijos strategijos

### Planavimo strategijos

[![Geriausios konteksto inžinerijos praktikos](../../../translated_images/lt/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Gera konteksto inžinerija prasideda nuo gero planavimo. Šis metodas padės pradėti galvoti, kaip taikyti konteksto inžinerijos principus:

1. **Aiškiai apibrėžkite rezultatus** – Reikėtų aiškiai apibrėžti DI agentams skiriamų užduočių rezultatus. Atsakykite į klausimą: „Kaip atrodys pasaulis, kai DI agentas atliks savo užduotį?“ Kitaip tariant, kokį pokytį, informaciją ar atsakymą naudotojas turėtų gauti po sąveikos su DI agentu?
2. **Susiekite kontekstą** – Apibrėžę DI agento rezultatus, turite atsakyti į klausimą: „Kokios informacijos DI agentui reikia šiai užduočiai atlikti?“ Taip galėsite pradėti nustatyti, kur galima rasti tą informaciją.
3. **Sukurkite konteksto duomenų srautus** – Dabar, kai žinote, kur yra informacija, turite atsakyti į klausimą: „Kaip agentas ją gaus?“ Tai galima padaryti įvairiais būdais, pavyzdžiui, naudojant RAG, MCP serverius ir kitus įrankius.

### Praktinės strategijos

Planavimas svarbus, tačiau kai informacija pradeda patekti į agento konteksto langą, reikia praktinių jos valdymo strategijų:

#### Konteksto valdymas

Nors dalis informacijos į konteksto langą įtraukiama automatiškai, konteksto inžinerija reiškia aktyvesnį šios informacijos valdymą, kurį galima atlikti taikant kelias strategijas:

 1. **Agento juodraštinė atmintinė**
 Ji leidžia DI agentui vienos sesijos metu užsirašyti svarbią informaciją apie vykdomas užduotis ir sąveiką su naudotoju. Ji turėtų būti laikoma už konteksto lango ribų – faile arba vykdymo aplinkos objekte, kurį agentas prireikus galėtų pasiekti vėliau tos sesijos metu.

 2. **Prisiminimai**
 Juodraštinės atmintinės tinka informacijai, saugomai už vienos sesijos konteksto lango ribų, valdyti. Prisiminimai leidžia agentams išsaugoti ir gauti svarbią informaciją per kelias sesijas. Tai gali būti santraukos, naudotojo nuostatos ir atsiliepimai, padėsiantys tobulinti veikimą ateityje.

 3. **Konteksto glaudinimas**
  Kai konteksto langas plečiasi ir artėja prie ribos, galima taikyti tokius metodus kaip apibendrinimas ir apkarpymas. Tai reiškia, kad paliekama tik aktualiausia informacija arba pašalinami senesni pranešimai.
  
 4. **Daugelio agentų sistemos**
  Daugelio agentų sistemos kūrimas yra viena iš konteksto inžinerijos formų, nes kiekvienas agentas turi savo konteksto langą. Kuriant tokias sistemas taip pat reikia suplanuoti, kaip šis kontekstas bus bendrinamas ir perduodamas skirtingiems agentams.
  
 5. **Smėliadėžės aplinkos**
  Jei agentui reikia paleisti kodą arba apdoroti didelį dokumente esančios informacijos kiekį, rezultatams apdoroti gali prireikti daug žetonų. Užuot saugojęs visa tai konteksto lange, agentas gali naudoti smėliadėžės aplinką, kurioje vykdomas kodas, o agentas perskaito tik rezultatus ir kitą svarbią informaciją.
  
 6. **Vykdymo būsenos objektai**
   Tai daroma kuriant informacijos talpyklas, padedančias valdyti situacijas, kai agentui reikia pasiekti tam tikrą informaciją. Vykdydamas sudėtingą užduotį agentas gali jose nuosekliai išsaugoti kiekvieno dalinio užduoties žingsnio rezultatus, kad kontekstas liktų susietas tik su ta konkrečia daline užduotimi.

#### Konteksto tikrinimas

Pritaikius vieną iš šių strategijų, verta patikrinti, kokią informaciją iš tikrųjų gavo kitas modelio iškvietimas. Naudingas derinimo klausimas:

> Ar agentas įkėlė per daug konteksto, netinkamą kontekstą, ar jam trūko reikalingo konteksto?

Norint atsakyti į šį klausimą, nereikia registruoti neapdorotų promptų, įrankių išvesties ar atminties turinio. Produkcinėje aplinkoje verčiau naudoti nedidelius konteksto tikrinimo įrašus, kuriuose fiksuojami kiekiai, ID, maišos ir politikos žymos:

- **Pasirinkimas:** Fiksuokite, kiek galimų fragmentų, įrankių ar prisiminimų buvo apsvarstyta, kiek jų pasirinkta ir kokia taisyklė ar įvertis lėmė kitų atmetimą.
- **Glaudinimas:** Užregistruokite šaltinio diapazoną arba sekimo ID, santraukos ID, apytikslį žetonų skaičių prieš glaudinimą ir po jo bei tai, ar neapdorotas turinys nebuvo įtrauktas į kitą iškvietimą.
- **Izoliavimas:** Nurodykite, kuri dalinė užduotis buvo vykdoma atskirame agente, sesijoje ar smėliadėžėje, kokia ribotos apimties santrauka buvo grąžinta ir ar didelė įrankio išvestis liko už pagrindinio agento konteksto ribų.
- **Atmintis ir RAG:** Saugokite gautų dokumentų ID, atminties ID, įverčius, pasirinktus ID ir redagavimo būseną, o ne visą gautą tekstą.
- **Sauga ir privatumas:** Vietoj jautraus prompto teksto, įrankių argumentų, įrankių rezultatų ar naudotojo atminties turinio rinkitės maišas, ID, žetonų intervalus ir politikos žymas.

Tikslas nėra išsaugoti daugiau konteksto. Reikia palikti pakankamai duomenų, kad kūrėjas galėtų nustatyti, kokia konteksto strategija buvo taikyta ir ar ji norimu būdu paveikė kitą modelio iškvietimą.

### Konteksto inžinerijos pavyzdys

Tarkime, norime, kad DI agentas **"Užsakyk man kelionę į Paryžių."**

• Paprastas agentas, naudojantis vien promptų inžineriją, galėtų tiesiog atsakyti: **"Gerai, kada norėtumėte vykti į Paryžių?**". Jis apdorojo tik jūsų tiesioginį klausimą tuo metu, kai naudotojas jį uždavė.

• Agentas, taikantis aptartas konteksto inžinerijos strategijas, nuveiktų kur kas daugiau. Prieš atsakydama sistema galėtų:

  ◦ **Patikrinti jūsų kalendorių** ir rasti laisvas datas (bei gauti naujausius duomenis).

 ◦ **Prisiminti ankstesnes kelionių nuostatas** (iš ilgalaikės atminties) pavyzdžiui, pageidaujamą oro linijų bendrovę, biudžetą ar tai, ar teikiate pirmenybę tiesioginiams skrydžiams.

 ◦ **Nustatyti galimus įrankius** skrydžiams ir viešbučiams užsakyti.

- Tuomet atsakymas galėtų būti toks: „Sveiki [Your Name]! Matau, kad pirmąją spalio savaitę esate laisvi. Ar paieškoti tiesioginių skrydžių į Paryžių [Preferred Airline] neviršijant įprasto jūsų biudžeto – [Budget]?“ Toks išsamesnis, kontekstą įvertinantis atsakymas parodo konteksto inžinerijos galią.

## Dažniausios konteksto klaidos

### Konteksto užnuodijimas

**Kas tai:** Kai haliucinacija (klaidinga LLM sugeneruota informacija) arba klaida patenka į kontekstą ir yra nuolat juo remiamasi, todėl agentas siekia neįmanomų tikslų arba kuria beprasmiškas strategijas.

**Ką daryti:** Įdiekite **konteksto tikrinimą** ir **izoliavimą**. Patikrinkite informaciją prieš įtraukdami ją į ilgalaikę atmintį. Aptikę galimą užnuodijimą, pradėkite naujas konteksto gijas, kad klaidinga informacija neplistų.

**Kelionės užsakymo pavyzdys:** Jūsų agentas haliucinuoja **tiesioginį skrydį iš mažo vietinio oro uosto į tolimą tarptautinį miestą** kuris iš tikrųjų nevykdo tarptautinių skrydžių. Ši neegzistuojančio skrydžio informacija išsaugoma kontekste. Vėliau, kai paprašote agento užsakyti skrydį, jis vis bando rasti bilietų šiam neįmanomam maršrutui, todėl klaidos kartojasi.

**Sprendimas:** Įdiekite žingsnį, kuris **patikrina, ar skrydis ir maršrutas egzistuoja, naudodamas realiojo laiko API** _prieš_ įtraukdamas skrydžio informaciją į agento darbinį kontekstą. Jei patikra nepavyksta, klaidinga informacija „izoliuojama“ ir daugiau nenaudojama.

### Konteksto blaškymas

**Kas tai:** Kai kontekstas tampa toks didelis, kad modelis pernelyg sutelkia dėmesį į sukauptą istoriją, užuot pasitelkęs mokymo metu įgytas žinias, todėl veiksmai kartojasi arba yra nenaudingi. Modeliai gali pradėti klysti dar net neužsipildžius konteksto langui.

**Ką daryti:** Taikykite **konteksto apibendrinimą**. Periodiškai glaudinkite sukauptą informaciją į trumpesnes santraukas, palikdami svarbias detales ir pašalindami pasikartojančią istoriją. Tai padeda „iš naujo“ sutelkti dėmesį.

**Kelionės užsakymo pavyzdys:** Ilgai aptarinėjote įvairias svajonių kelionių kryptis, įskaitant išsamų pasakojimą apie prieš dvejus metus vykusią kelionę su kuprine. Kai galiausiai paprašote **"surasti man pigų skrydį** **kitą mėnesį****,"** agentas įklimpsta į senas, nesvarbias detales ir vis klausinėja apie jūsų kelionės su kuprine įrangą ar ankstesnius maršrutus, užuot atsižvelgęs į dabartinį prašymą.

**Sprendimas:** Po tam tikro pokalbio ėjimų skaičiaus arba kai kontekstas tampa per didelis, agentas turėtų **apibendrinti naujausias ir svarbiausias pokalbio dalis** – sutelkdamas dėmesį į dabartines kelionės datas ir kelionės tikslą – ir kitam LLM iškvietimui naudoti šią glaustą santrauką, atsisakydamas mažiau svarbios ankstesnio pokalbio dalies.

### Konteksto painiava

**Kas tai:** Kai nereikalingas kontekstas, dažnai pernelyg daug galimų įrankių, paskatina modelį pateikti netinkamus atsakymus arba iškviesti nesusijusius įrankius. Mažesni modeliai tam ypač neatsparūs.

**Ką daryti:** Įdiekite **įrankių rinkinio valdymą** taikydami RAG metodus. Įrankių aprašymus saugokite vektorinėje duomenų bazėje ir pasirinkite _tik_ kiekvienai konkrečiai užduočiai aktualiausius įrankius. Tyrimai rodo, kad pasirinkimų skaičių verta apriboti iki mažiau nei 30 įrankių.

**Kelionės užsakymo pavyzdys:** Jūsų agentas turi prieigą prie dešimčių įrankių: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, ir t. t. Jūs klausiate: **"Koks geriausias būdas keliauti po Paryžių?"** Dėl didelio įrankių skaičiaus agentas pasimeta ir bando iškviesti `book_flight` _Paryžiuje_ arba `rent_car` nors teikiate pirmenybę viešajam transportui, nes įrankių aprašymai gali persidengti arba agentas tiesiog nesugeba nustatyti tinkamiausio įrankio.

**Sprendimas:** Naudokite **RAG įrankių aprašymams**. Kai klausiate, kaip keliauti po Paryžių, sistema dinamiškai gauna _tik_ aktualiausius įrankius, pavyzdžiui, `rent_car` arba `public_transport_info` pagal jūsų užklausą ir pateikia LLM tikslinį įrankių rinkinį.

### Konteksto konfliktas

**Kas tai:** Kai kontekste yra prieštaringos informacijos, todėl samprotavimas tampa nenuoseklus arba pateikiami netinkami galutiniai atsakymai. Taip dažnai nutinka, kai informacija gaunama etapais, o ankstyvos klaidingos prielaidos lieka kontekste.

**Ką daryti:** Naudokite **konteksto apkarpymą** ir **iškėlimą**. Apkarpymas reiškia pasenusios arba prieštaringos informacijos pašalinimą, kai gaunama naujų duomenų. Iškėlus informaciją, modelis gali ją apdoroti atskiroje „juodraštinėje atmintinėje“, neapkraudamas pagrindinio konteksto.

**Kelionės užsakymo pavyzdys:** Iš pradžių agentui pasakote, **"Noriu skristi ekonomine klase."** Vėliau pokalbio metu persigalvojate ir sakote, **"Tiesą sakant, šioje kelionėje skriskime verslo klase."** Jei abi instrukcijos liks kontekste, agentas gali gauti prieštaringus paieškos rezultatus arba sutrikti ir nežinoti, kuriai nuostatai teikti pirmenybę.

**Sprendimas:** Įgyvendinkite **konteksto apkarpymą**. Kai nauja instrukcija prieštarauja senai, senoji instrukcija pašalinama arba kontekste aiškiai pakeičiama kita. Arba agentas gali naudoti **juodraštį** prieštaringoms nuostatoms suderinti prieš priimdamas sprendimą ir taip užtikrinti, kad jo veiksmus lemtų tik galutinė, nuosekli instrukcija.

## Turite daugiau klausimų apie konteksto inžineriją?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) kad susipažintumėte su kitais besimokančiaisiais, dalyvautumėte konsultacijų valandose ir gautumėte atsakymus į klausimus apie DI agentus.
## Ankstesnė pamoka

[Agentiniai protokolai](../11-agentic-protocols/README.md)

## Kita pamoka

[DI agentų atmintis](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->