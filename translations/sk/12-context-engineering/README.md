# Kontextové inžinierstvo pre AI agentov

[![Kontextové inžinierstvo](../../../translated_images/sk/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Kliknutím na obrázok vyššie si pozriete video k tejto lekcii)_

Pochopenie zložitosti aplikácie, pre ktorú vytvárate AI agenta, je dôležité na to, aby bol spoľahlivý. Musíme vytvárať AI agentov, ktorí efektívne spravujú informácie a riešia zložité potreby nad rámec promptového inžinierstva.

V tejto lekcii sa pozrieme na to, čo je kontextové inžinierstvo a akú úlohu zohráva pri tvorbe AI agentov.

## Úvod

V tejto lekcii sa budeme venovať:

• **Čo je kontextové inžinierstvo** a čím sa líši od promptového inžinierstva.

• **Stratégiám efektívneho kontextového inžinierstva**, vrátane toho, ako informácie zapisovať, vyberať, komprimovať a izolovať.

• **Bežným zlyhaniam kontextu** ktoré môžu narušiť fungovanie vášho AI agenta, a tomu, ako ich napraviť.

## Ciele učenia

Po dokončení tejto lekcie budete vedieť a rozumieť tomu, ako:

• **Definovať kontextové inžinierstvo** a odlíšiť ho od promptového inžinierstva.

• **Identifikovať kľúčové súčasti kontextu** v aplikáciách veľkých jazykových modelov (LLM) .

• **Uplatňovať stratégie na zapisovanie, výber, komprimovanie a izolovanie kontextu** s cieľom zlepšiť výkon agenta.

• **Rozpoznať bežné zlyhania kontextu** ako sú otrávenie, rozptýlenie, zmätenie a konflikt, a používať techniky na ich zmiernenie.

## Čo je kontextové inžinierstvo?

Pri AI agentoch kontext určuje, aké kroky bude AI agent plánovať. Kontextové inžinierstvo je prax zabezpečenia toho, aby mal AI agent k dispozícii správne informácie na vykonanie ďalšieho kroku úlohy. Veľkosť kontextového okna je obmedzená, preto ako tvorcovia agentov musíme vytvárať systémy a procesy na spravovanie pridávania, odstraňovania a zhŕňania informácií v kontextovom okne.

### Promptové inžinierstvo verzus kontextové inžinierstvo

Promptové inžinierstvo sa zameriava na jednu súpravu nemenných pokynov, ktoré účinne usmerňujú AI agentov pomocou súboru pravidiel. Kontextové inžinierstvo sa zaoberá spravovaním dynamickej súpravy informácií vrátane úvodného promptu, aby mal AI agent v priebehu času všetko potrebné. Hlavnou myšlienkou kontextového inžinierstva je zabezpečiť, aby bol tento proces opakovateľný a spoľahlivý.

### Typy kontextu

[![Typy kontextu](../../../translated_images/sk/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Je dôležité pamätať na to, že kontext nie je len jedna vec. Informácie, ktoré AI agent potrebuje, môžu pochádzať z rôznych zdrojov a je na nás, aby sme zabezpečili, že k nim agent bude mať prístup:

Typy kontextu, ktoré môže AI agent potrebovať spravovať, zahŕňajú:

• **Pokyny:** Sú to akési „pravidlá“ agenta – prompty, systémové správy, príklady few-shot (ukazujúce AI, ako niečo urobiť), a opisy nástrojov, ktoré môže používať. Práve tu sa zameranie promptového inžinierstva spája s kontextovým inžinierstvom.

• **Znalosti:** Patria sem fakty, informácie získané z databáz alebo dlhodobé spomienky, ktoré agent nazbieral. Zahŕňa to aj integráciu systému generovania s rozšíreným vyhľadávaním (RAG) , ak agent potrebuje prístup k rôznym úložiskám znalostí a databázam.

• **Nástroje:** Sú to definície externých funkcií, API a serverov MCP, ktoré môže agent vyvolať, spolu so spätnou väzbou (vo forme výsledkov) z ich použitia.

• **História konverzácie:** Prebiehajúci dialóg s používateľom. Postupom času sú tieto konverzácie dlhšie a zložitejšie, a preto zaberajú miesto v kontextovom okne.

• **Preferencie používateľa:** Informácie, ktoré sa časom dozvieme o tom, čo sa používateľovi páči alebo nepáči. Môžu sa ukladať a využívať pri dôležitých rozhodnutiach, aby sme používateľovi pomohli.

## Stratégie efektívneho kontextového inžinierstva

### Stratégie plánovania

[![Osvedčené postupy kontextového inžinierstva](../../../translated_images/sk/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Dobré kontextové inžinierstvo sa začína dobrým plánovaním. Tu je postup, ktorý vám pomôže zamyslieť sa nad tým, ako uplatniť koncept kontextového inžinierstva:

1. **Definujte jasné výsledky** – Výsledky úloh, ktorými budú AI agenti poverení, by mali byť jasne definované. Odpovedzte na otázku: „Ako bude vyzerať situácia, keď AI agent dokončí svoju úlohu?“ Inými slovami, akú zmenu, informáciu alebo odpoveď by mal používateľ získať po interakcii s AI agentom.
2. **Zmapujte kontext** – Keď definujete výsledky práce AI agenta, musíte odpovedať na otázku: „Aké informácie potrebuje AI agent na dokončenie tejto úlohy?“ Takto môžete začať mapovať, kde sa tieto informácie nachádzajú.
3. **Vytvorte kontextové postupy** – Keď už viete, kde sa informácie nachádzajú, musíte odpovedať na otázku: „Ako agent tieto informácie získa?“ Dá sa to dosiahnuť rôznymi spôsobmi vrátane RAG, používania serverov MCP a iných nástrojov.

### Praktické stratégie

Plánovanie je dôležité, no keď informácie začnú prúdiť do kontextového okna nášho agenta, potrebujeme praktické stratégie na ich spravovanie:

#### Spravovanie kontextu

Niektoré informácie sa do kontextového okna pridajú automaticky, no kontextové inžinierstvo znamená aktívnejšie pracovať s týmito informáciami. Pomôcť pritom môže niekoľko stratégií:

 1. **Pracovný poznámkový blok agenta**
 Umožňuje AI agentovi zapisovať si poznámky o dôležitých informáciách týkajúcich sa aktuálnych úloh a interakcií s používateľom počas jednej relácie. Mal by byť uložený mimo kontextového okna, v súbore alebo objekte za behu programu, ktorý si agent môže v prípade potreby počas tejto relácie neskôr načítať.

 2. **Spomienky**
 Pracovné poznámkové bloky sú vhodné na spravovanie informácií mimo kontextového okna jednej relácie. Spomienky umožňujú agentom ukladať a načítavať dôležité informácie naprieč viacerými reláciami. Môžu zahŕňať súhrny, preferencie používateľa a spätnú väzbu na budúce vylepšenia.

 3. **Komprimovanie kontextu**
  Keď sa kontextové okno zväčšuje a blíži k svojmu limitu, možno použiť techniky ako sumarizácia a skracovanie. Patria sem postupy, pri ktorých sa ponechajú iba najdôležitejšie informácie alebo sa odstránia staršie správy.
  
 4. **Systémy s viacerými agentmi**
  Vývoj systému s viacerými agentmi je formou kontextového inžinierstva, pretože každý agent má vlastné kontextové okno. Pri vytváraní takýchto systémov treba naplánovať aj spôsob zdieľania a odovzdávania kontextu medzi jednotlivými agentmi.
  
 5. **Prostredia sandbox**
  Ak agent potrebuje spustiť kód alebo spracovať veľké množstvo informácií v dokumente, samotné spracovanie výsledkov môže spotrebovať veľa tokenov. Namiesto uchovávania všetkého v kontextovom okne môže agent použiť prostredie sandbox, ktoré spustí daný kód a umožní mu načítať iba výsledky a ďalšie relevantné informácie.
  
 6. **Objekty stavu za behu programu**
   Dosahuje sa to vytváraním kontajnerov s informáciami, ktoré spravujú situácie, keď agent potrebuje prístup k určitým údajom. Pri zložitej úlohe to agentovi umožní ukladať výsledky jednotlivých podúloh krok za krokom, takže kontext zostane naviazaný iba na danú podúlohu.

#### Kontrola kontextu

Po uplatnení niektorej z týchto stratégií sa oplatí skontrolovať, čo ďalšie volanie modelu skutočne dostalo. Užitočná otázka pri ladení znie:

> Načítal agent priveľa kontextu, nesprávny kontext alebo mu chýbal kontext, ktorý potreboval?

Na zodpovedanie tejto otázky nemusíte zaznamenávať surové prompty, výstupy nástrojov ani obsah spomienok. V produkčnom prostredí uprednostňujte malé záznamy o kontrole kontextu, ktoré zachytávajú počty, identifikátory, haše a označenia politík:

- **Výber:** Sledujte, koľko kandidátskych úryvkov, nástrojov alebo spomienok sa posudzovalo, koľko sa ich vybralo a ktoré pravidlo alebo skóre viedlo k odfiltrovaniu ostatných.
- **Kompresia:** Zaznamenajte zdrojový rozsah alebo identifikátor trasovania, identifikátor súhrnu, odhadovaný počet tokenov pred kompresiou a po nej a informáciu o tom, či bol surový obsah z nasledujúceho volania vylúčený.
- **Izolácia:** Poznačte si, ktorá podúloha prebehla v samostatnom agentovi, relácii alebo prostredí sandbox, aký ohraničený súhrn sa vrátil a či veľký výstup nástroja zostal mimo kontextu nadradeného agenta.
- **Spomienky a RAG:** Namiesto úplného načítaného textu ukladajte identifikátory načítaných dokumentov, identifikátory spomienok, skóre, vybrané identifikátory a stav redakcie.
- **Bezpečnosť a súkromie:** Namiesto citlivého textu promptov, argumentov nástrojov, výsledkov nástrojov alebo obsahu spomienok používateľa uprednostňujte haše, identifikátory, rozsahy počtu tokenov a označenia politík.

Cieľom nie je uchovávať viac kontextu. Ide o to ponechať dostatok dôkazov, aby vývojár vedel určiť, ktorá stratégia spravovania kontextu sa použila a či zamýšľaným spôsobom ovplyvnila nasledujúce volanie modelu.

### Príklad kontextového inžinierstva

Povedzme, že chceme, aby AI agent **"Zarezervuj mi cestu do Paríža."**

• Jednoduchý agent, ktorý používa iba promptové inžinierstvo, by mohol odpovedať len: **"Dobre, kedy by ste chceli ísť do Paríža?**". Spracoval iba vašu priamu otázku v čase, keď ste ju položili.

• Agent využívajúci stratégie kontextového inžinierstva, ktorým sme sa venovali, by urobil oveľa viac. Ešte pred odpoveďou by napríklad mohol:

  ◦ **Skontrolovať váš kalendár** a nájsť voľné termíny (načítaním údajov v reálnom čase).

 ◦ **Vybaviť si vaše predchádzajúce cestovateľské preferencie** (z dlhodobej pamäte) napríklad preferovanú leteckú spoločnosť, rozpočet alebo to, či uprednostňujete priame lety.

 ◦ **Zistiť, ktoré nástroje sú k dispozícii** na rezerváciu letov a hotelov.

- Príklad odpovede by potom mohol znieť: „Ahoj [Your Name]! vidím, že máš voľno prvý októbrový týždeň. Mám vyhľadať priame lety do Paríža v rámci [Preferred Airline] tvojho obvyklého rozpočtu [Budget]?“ Takáto bohatšia odpoveď zohľadňujúca kontext ukazuje silu kontextového inžinierstva.

## Bežné zlyhania kontextu

### Otrávenie kontextu

**Čo to je:** Keď sa halucinácia (nepravdivá informácia vygenerovaná LLM) alebo chyba dostane do kontextu a opakovane sa na ňu odkazuje, čo spôsobí, že agent začne sledovať nedosiahnuteľné ciele alebo vytvárať nezmyselné stratégie.

**Čo robiť:** Zaveďte **overovanie kontextu** a **karanténu**. Pred pridaním informácií do dlhodobej pamäte ich overujte. Ak sa zistí možné otrávenie, začnite nové kontextové vlákna, aby sa nesprávne informácie ďalej nešírili.

**Príklad rezervácie cesty:** Agent si vymyslí **priamy let z malého miestneho letiska do vzdialeného medzinárodného mesta** ktoré v skutočnosti nemá medzinárodné lety. Tento neexistujúci údaj o lete sa uloží do kontextu. Keď neskôr požiadate agenta o rezerváciu, opakovane sa pokúša nájsť letenky na tejto nemožnej trase, čo vedie k ďalším chybám.

**Riešenie:** Zaveďte krok, ktorý **overí existenciu letu a trasy pomocou rozhrania API s údajmi v reálnom čase** _pred_ pridaním údajov o lete do pracovného kontextu agenta. Ak overenie zlyhá, nesprávna informácia sa „umiestni do karantény“ a ďalej sa nepoužíva.

### Rozptýlenie kontextom

**Čo to je:** Keď sa kontext natoľko zväčší, že sa model príliš sústreďuje na nahromadenú históriu namiesto využívania toho, čo sa naučil počas trénovania. To vedie k opakovaným alebo neužitočným činnostiam. Modely môžu začať robiť chyby ešte pred zaplnením kontextového okna.

**Čo robiť:** Použite **sumarizáciu kontextu**. Nahromadené informácie pravidelne komprimujte do kratších súhrnov, v ktorých ponecháte dôležité podrobnosti a odstránite nadbytočnú históriu. Pomáha to „obnoviť“ sústredenie.

**Príklad rezervácie cesty:** Dlho ste sa rozprávali o rôznych vysnívaných cestovateľských destináciách vrátane podrobného opisu svojho dvojročného výletu s batohom. Keď napokon požiadate agenta, aby **"mi našiel lacný let na** **budúci mesiac****,"** agent sa zamotá v starých, nepodstatných detailoch a stále sa vypytuje na vašu výbavu na cestu s batohom alebo na predchádzajúce itineráre, pričom zanedbáva vašu aktuálnu požiadavku.

**Riešenie:** Po určitom počte výmen alebo keď sa kontext príliš zväčší by mal agent **zhrnúť najnovšie a najrelevantnejšie časti konverzácie** – so zameraním na aktuálne dátumy cesty a cieľovú destináciu – a pri ďalšom volaní LLM použiť tento skrátený súhrn, pričom menej relevantnú históriu konverzácie zahodí.

### Zmätenie kontextom

**Čo to je:** Keď nadbytočný kontext, často v podobe priveľkého množstva dostupných nástrojov, spôsobí, že model vytvára nesprávne odpovede alebo volá nerelevantné nástroje. Menšie modely sú na to obzvlášť náchylné.

**Čo robiť:** Zaveďte **spravovanie súpravy nástrojov** pomocou techník RAG. Opisy nástrojov ukladajte do vektorovej databázy a vyberajte _iba_ najrelevantnejšie nástroje pre každú konkrétnu úlohu. Výskumy ukazujú, že výber nástrojov je vhodné obmedziť na menej než 30.

**Príklad rezervácie cesty:** Váš agent má prístup k desiatkam nástrojov: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, atď. Požiadate ho: **"Aký je najlepší spôsob dopravy po Paríži?"** Pre veľký počet nástrojov sa agent zmäti a pokúsi sa zavolať `book_flight` _v rámci_ Paríža alebo `rent_car` hoci uprednostňujete verejnú dopravu, pretože opisy nástrojov sa môžu prekrývať alebo agent jednoducho nevie rozpoznať ten najvhodnejší.

**Riešenie:** Použite **RAG nad opismi nástrojov**. Keď sa opýtate na dopravu po Paríži, systém dynamicky načíta _iba_ najrelevantnejšie nástroje, napríklad `rent_car` alebo `public_transport_info` podľa vašej požiadavky a modelu LLM predloží cielenú „súpravu“ nástrojov.

### Konflikt kontextu

**Čo to je:** Keď sú v kontexte protichodné informácie, čo vedie k nekonzistentnému uvažovaniu alebo nesprávnym konečným odpovediam. Často sa to stáva, keď informácie prichádzajú postupne a v kontexte zostávajú pôvodné nesprávne predpoklady.

**Čo robiť:** Použite **prečisťovanie kontextu** a **odkladanie mimo kontextu**. Prečisťovanie znamená odstraňovať zastarané alebo protichodné informácie, keď prichádzajú nové podrobnosti. Odkladanie mimo kontextu poskytuje modelu samostatný pracovný „poznámkový blok“ na spracovanie informácií bez zahltenia hlavného kontextu.

**Príklad rezervácie cestovania:** Najprv svojmu agentovi poviete: **"Chcem letieť v ekonomickej triede."** Neskôr počas rozhovoru zmeníte názor a poviete: **"Vlastne, na túto cestu poďme v biznis triede."** Ak obe pokyny zostanú v kontexte, agent môže dostať protichodné výsledky vyhľadávania alebo sa zmiasť, ktorú preferenciu má uprednostniť.

**Riešenie:** Implementujte **orezávanie kontextu**. Keď nový pokyn odporuje staršiemu, starší pokyn sa z kontextu odstráni alebo sa výslovne nahradí. Agent môže prípadne použiť **poznámkový blok** na zosúladenie protichodných preferencií pred rozhodnutím, aby jeho konanie určoval iba konečný, konzistentný pokyn.

## Máte ďalšie otázky o inžinierstve kontextu?

Pridajte sa ku komunite [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o AI agentoch.
## Predchádzajúca lekcia

[Agentické protokoly](../11-agentic-protocols/README.md)

## Nasledujúca lekcia

[Pamäť pre AI agentov](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->