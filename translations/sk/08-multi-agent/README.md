[![Návrh viacagentového systému](../../../translated_images/sk/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknutím na obrázok vyššie zobrazíte video tejto lekcie)_

# Návrhové vzory viacagentových systémov

Hneď ako začnete pracovať na projekte, ktorý zahŕňa viacerých agentov, budete musieť zvážiť návrhový vzor viacagentového systému. Nemusí však byť hneď jasné, kedy prejsť na viacagentový systém a aké sú jeho výhody.

## Úvod

[Notebook s viacerými agentmi](./code_samples/08-python-agent-framework.ipynb) používa jedno nasadenie Foundry pre všetkých agentov. Dokončite [nastavenie kurzu](../00-course-setup/README.md#verify-your-setup); pre tento notebook nie je potrebné pripojenie k Bingu.

V tejto lekcii sa pokúsime odpovedať na nasledujúce otázky:

- V akých scenároch možno použiť viacagentové systémy?
- Aké sú výhody používania viacerých agentov oproti jedinému agentovi, ktorý vykonáva viacero úloh?
- Aké sú stavebné prvky implementácie návrhového vzoru viacagentového systému?
- Ako môžeme sledovať, ako spolu viacerí agenti interagujú?

## Ciele vzdelávania

Po tejto lekcii by ste mali vedieť:

- Určiť scenáre, v ktorých možno použiť viacagentové systémy
- Rozpoznať výhody používania viacerých agentov oproti jedinému agentovi.
- Pochopiť stavebné prvky implementácie návrhového vzoru viacagentového systému.

Aký je širší kontext?

*Viacagentové systémy sú návrhový vzor, ktorý umožňuje viacerým agentom spolupracovať na dosiahnutí spoločného cieľa*.

Tento vzor sa široko používa v rôznych oblastiach vrátane robotiky, autonómnych systémov a distribuovaných výpočtov.

## Scenáre vhodné pre viacagentové systémy

V akých scenároch je teda vhodné použiť viacagentové systémy? Odpoveď je, že existuje veľa scenárov, v ktorých je využitie viacerých agentov výhodné, najmä v nasledujúcich prípadoch:

- **Veľké pracovné zaťaženie**: Veľké pracovné zaťaženie možno rozdeliť na menšie úlohy a priradiť rôznym agentom, čo umožňuje paralelné spracovanie a rýchlejšie dokončenie. Príkladom je rozsiahla úloha spracovania údajov.
- **Zložité úlohy**: Zložité úlohy možno podobne ako veľké pracovné zaťaženie rozdeliť na menšie čiastkové úlohy a priradiť rôznym agentom, z ktorých každý sa špecializuje na konkrétny aspekt úlohy. Dobrým príkladom sú autonómne vozidlá, v ktorých rôzni agenti riadia navigáciu, detekciu prekážok a komunikáciu s ostatnými vozidlami.
- **Rozmanité odborné znalosti**: Rôzni agenti môžu mať rozmanité odborné znalosti, vďaka čomu dokážu efektívnejšie než jediný agent riešiť rôzne aspekty úlohy. Dobrým príkladom je zdravotníctvo, kde agenti môžu riadiť diagnostiku, plány liečby a monitorovanie pacientov.

## Výhody používania viacerých agentov oproti jedinému agentovi

Systém s jediným agentom môže dobre fungovať pri jednoduchých úlohách, no pri zložitejších úlohách môže použitie viacerých agentov priniesť niekoľko výhod:

- **Špecializácia**: Každý agent sa môže špecializovať na konkrétnu úlohu. Ak jediný agent nie je špecializovaný, môže síce robiť všetko, ale pri zložitej úlohe sa môže pomýliť v tom, čo má robiť. Môže sa napríklad stať, že sa pustí do úlohy, na ktorú sa nehodí najlepšie.
- **Škálovateľnosť**: Škálovanie systémov je jednoduchšie pridaním ďalších agentov než preťažovaním jediného agenta.
- **Odolnosť voči zlyhaniam**: Ak jeden agent zlyhá, ostatní môžu pokračovať v práci, čím sa zabezpečí spoľahlivosť systému.

Uveďme si príklad: rezerváciu cesty pre používateľa. Systém s jediným agentom by musel zvládnuť všetky aspekty procesu rezervácie cesty, od vyhľadania letov až po rezerváciu hotelov a áut z požičovne. Aby to jediný agent zvládol, potreboval by nástroje na vykonávanie všetkých týchto úloh. Výsledkom by mohol byť zložitý monolitický systém, ktorý sa ťažko udržiava a škáluje. Viacagentový systém by naopak mohol obsahovať rôznych agentov špecializovaných na vyhľadávanie letov, rezerváciu hotelov a áut z požičovne. Systém by tak bol modulárnejší, jednoduchšie udržiavateľný a škálovateľný.

Porovnajte to s cestovnou kanceláriou prevádzkovanou ako rodinný obchod a cestovnou kanceláriou prevádzkovanou ako franšíza. V rodinnom obchode by jediný agent riešil všetky aspekty procesu rezervácie cesty, zatiaľ čo vo franšíze by rôzni agenti riešili rôzne aspekty procesu rezervácie cesty.

## Stavebné prvky implementácie návrhového vzoru viacagentového systému

Skôr než budete môcť implementovať návrhový vzor viacagentového systému, musíte porozumieť stavebným prvkom, z ktorých sa tento vzor skladá.

Vysvetlime si to konkrétnejšie na príklade rezervácie cesty pre používateľa. V tomto prípade by stavebné prvky zahŕňali:

- **Komunikácia medzi agentmi**: Agenti zodpovední za vyhľadávanie letov, rezerváciu hotelov a áut z požičovne si musia vymieňať informácie o preferenciách a obmedzeniach používateľa. Musíte rozhodnúť o protokoloch a spôsoboch tejto komunikácie. Konkrétne to znamená, že agent vyhľadávajúci lety musí komunikovať s agentom rezervujúcim hotely, aby sa zabezpečila rezervácia hotela na rovnaké dátumy ako let. Agenti si teda musia vymieňať informácie o dátumoch cesty používateľa, čo znamená, že sa musíte rozhodnúť, *ktorí agenti si vymieňajú informácie a ako si ich vymieňajú*.
- **Koordinačné mechanizmy**: Agenti musia koordinovať svoje činnosti, aby zabezpečili splnenie preferencií a obmedzení používateľa. Používateľ môže napríklad uprednostňovať hotel blízko letiska, zatiaľ čo obmedzením môže byť, že autá z požičovne sú dostupné iba na letisku. To znamená, že agent rezervujúci hotely musí koordinovať svoju činnosť s agentom rezervujúcim autá z požičovne, aby sa splnili preferencie a obmedzenia používateľa. Musíte teda rozhodnúť, *ako agenti koordinujú svoje činnosti*.
- **Architektúra agentov**: Agenti musia mať vnútornú štruktúru, ktorá im umožňuje rozhodovať sa a učiť sa zo svojich interakcií s používateľom. To znamená, že agent vyhľadávajúci lety musí mať vnútornú štruktúru, ktorá mu umožňuje rozhodovať o tom, ktoré lety odporučí používateľovi. Musíte teda rozhodnúť, *ako sa agenti rozhodujú a učia zo svojich interakcií s používateľom*. Príkladom toho, ako sa agent učí a zlepšuje, môže byť agent vyhľadávajúci lety, ktorý na odporúčanie letov používateľovi na základe jeho predchádzajúcich preferencií používa model strojového učenia.
- **Prehľad o interakciách medzi agentmi**: Musíte mať prehľad o tom, ako spolu viacerí agenti interagujú. To znamená, že potrebujete nástroje a techniky na sledovanie činnosti a interakcií agentov. Môže ísť o nástroje na zaznamenávanie a monitorovanie, nástroje na vizualizáciu a ukazovatele výkonu.
- **Vzory viacagentových systémov**: Existujú rôzne vzory implementácie viacagentových systémov, napríklad centralizované, decentralizované a hybridné architektúry. Musíte sa rozhodnúť, ktorý vzor najlepšie vyhovuje vášmu prípadu použitia.
- **Človek v procese**: Vo väčšine prípadov bude súčasťou procesu človek a agentom musíte určiť, kedy majú požiadať o jeho zásah. Používateľ môže napríklad požiadať o konkrétny hotel alebo let, ktorý agenti neodporučili, alebo požiadať o potvrdenie pred rezerváciou letu či hotela.

## Prehľad o interakciách medzi agentmi

Je dôležité, aby ste mali prehľad o tom, ako spolu viacerí agenti interagujú. Tento prehľad je nevyhnutný na ladenie, optimalizáciu a zabezpečenie celkovej efektívnosti systému. Na tento účel potrebujete nástroje a techniky na sledovanie činnosti a interakcií agentov. Môže ísť o nástroje na zaznamenávanie a monitorovanie, nástroje na vizualizáciu a ukazovatele výkonu.

Napríklad pri rezervácii cesty pre používateľa môžete mať informačný panel, ktorý zobrazuje stav každého agenta, preferencie a obmedzenia používateľa a interakcie medzi agentmi. Na tomto paneli môžu byť zobrazené dátumy cesty používateľa, lety odporúčané letovým agentom, hotely odporúčané hotelovým agentom a autá z požičovne odporúčané agentom pre požičovne áut. Získate tak jasný prehľad o tom, ako spolu agenti interagujú a či sú splnené preferencie a obmedzenia používateľa.

Pozrime sa podrobnejšie na každý z týchto aspektov.

- **Nástroje na zaznamenávanie a monitorovanie**: Zaznamenávať by sa mala každá činnosť agenta. Záznam môže obsahovať informácie o agentovi, ktorý činnosť vykonal, o vykonanej činnosti, čase jej vykonania a jej výsledku. Tieto informácie možno následne použiť na ladenie, optimalizáciu a ďalšie účely.

- **Nástroje na vizualizáciu**: Nástroje na vizualizáciu vám môžu pomôcť intuitívnejšie zobraziť interakcie medzi agentmi. Môžete mať napríklad graf znázorňujúci tok informácií medzi agentmi. To vám môže pomôcť identifikovať úzke miesta, neefektívnosť a ďalšie problémy v systéme.

- **Ukazovatele výkonu**: Ukazovatele výkonu vám môžu pomôcť sledovať efektívnosť viacagentového systému. Môžete napríklad sledovať čas potrebný na dokončenie úlohy, počet úloh dokončených za jednotku času a presnosť odporúčaní agentov. Tieto informácie vám môžu pomôcť identifikovať oblasti, ktoré treba zlepšiť, a optimalizovať systém.

## Vzory viacagentových systémov

Pozrime sa na konkrétne vzory, ktoré môžeme použiť na vytváranie viacagentových aplikácií. Tu je niekoľko zaujímavých vzorov, ktoré stoja za zváženie:

### Skupinový chat

Tento vzor je užitočný, keď chcete vytvoriť aplikáciu skupinového chatu, v ktorej môžu viacerí agenti komunikovať. Typické prípady použitia tohto vzoru zahŕňajú tímovú spoluprácu, zákaznícku podporu a sociálne siete.

V tomto vzore každý agent predstavuje používateľa skupinového chatu a správy sa medzi agentmi vymieňajú pomocou komunikačného protokolu. Agenti môžu posielať správy do skupinového chatu, prijímať správy zo skupinového chatu a odpovedať na správy od ostatných agentov.

Tento vzor možno implementovať pomocou centralizovanej architektúry, v ktorej sa všetky správy smerujú cez centrálny server, alebo decentralizovanej architektúry, v ktorej sa správy vymieňajú priamo.

![Skupinový chat](../../../translated_images/sk/multi-agent-group-chat.ec10f4cde556babd.webp)

### Odovzdanie úlohy

Tento vzor je užitočný, keď chcete vytvoriť aplikáciu, v ktorej si viacerí agenti môžu navzájom odovzdávať úlohy.

Typické prípady použitia tohto vzoru zahŕňajú zákaznícku podporu, správu úloh a automatizáciu pracovných postupov.

V tomto vzore každý agent predstavuje úlohu alebo krok v pracovnom postupe a agenti môžu na základe vopred stanovených pravidiel odovzdávať úlohy iným agentom.

![Odovzdanie úlohy](../../../translated_images/sk/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Kolaboratívne filtrovanie

Tento vzor je užitočný, keď chcete vytvoriť aplikáciu, v ktorej viacerí agenti spolupracujú na poskytovaní odporúčaní používateľom.

Viacerí agenti by mali spolupracovať preto, že každý z nich môže mať odlišné odborné znalosti a môže rôznym spôsobom prispieť k procesu tvorby odporúčaní.

Uveďme si príklad používateľa, ktorý chce odporúčanie, ktorú akciu je najlepšie kúpiť na akciovom trhu.

- **Odborník na odvetvie**:. Jeden agent môže byť odborníkom na konkrétne odvetvie.
- **Technická analýza**: Ďalší agent môže byť odborníkom na technickú analýzu.
- **Fundamentálna analýza**: a ďalší agent môže byť odborníkom na fundamentálnu analýzu. Spoluprácou môžu títo agenti poskytnúť používateľovi komplexnejšie odporúčanie.

![Odporúčanie](../../../translated_images/sk/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenár: Proces vrátenia peňazí

Predstavte si situáciu, keď sa zákazník snaží získať späť peniaze za produkt. Do tohto procesu môže byť zapojených pomerne veľa agentov, rozdeľme si ich však na agentov určených konkrétne pre tento proces a všeobecných agentov, ktorých možno použiť aj v iných procesoch.

**Agenti určení konkrétne pre proces vrátenia peňazí**:

V procese vrátenia peňazí môžu byť zapojení napríklad nasledujúci agenti:

- **Agent zákazníka**: Tento agent zastupuje zákazníka a zodpovedá za začatie procesu vrátenia peňazí.
- **Agent predajcu**: Tento agent zastupuje predajcu a zodpovedá za spracovanie vrátenia peňazí.
- **Agent platieb**: Tento agent zastupuje proces platby a zodpovedá za vrátenie peňazí zákazníkovi.
- **Agent riešenia problémov**: Tento agent zastupuje proces riešenia problémov a zodpovedá za vyriešenie všetkých problémov, ktoré sa vyskytnú počas procesu vrátenia peňazí.
- **Agent súladu s predpismi**: Tento agent zastupuje proces zabezpečenia súladu a zodpovedá za to, aby proces vrátenia peňazí prebiehal v súlade s predpismi a zásadami.

**Všeobecní agenti**:

Týchto agentov možno využiť aj v iných častiach vášho podnikania.

- **Agent dopravy**: Tento agent zastupuje proces dopravy a zodpovedá za odoslanie produktu späť predajcovi. Tohto agenta možno použiť pri procese vrátenia peňazí aj pri bežnom odosielaní produktu zakúpeného napríklad prostredníctvom nákupu.
- **Agent spätnej väzby**: Tento agent zastupuje proces získavania spätnej väzby a zodpovedá za jej zhromažďovanie od zákazníka. Spätnú väzbu možno získavať kedykoľvek, nielen počas procesu vrátenia peňazí.
- **Agent eskalácie**: Tento agent zastupuje proces eskalácie a zodpovedá za postúpenie problémov na vyššiu úroveň podpory. Tento typ agenta môžete použiť pri každom procese, v ktorom potrebujete eskalovať problém.
- **Agent upozornení**: Tento agent zastupuje proces upozorňovania a zodpovedá za zasielanie upozornení zákazníkovi v rôznych fázach procesu vrátenia peňazí.
- **Analytický agent**: Tento agent zastupuje analytický proces a zodpovedá za analýzu údajov súvisiacich s procesom vrátenia peňazí.
- **Agent auditu**: Tento agent zastupuje proces auditu a zodpovedá za audit procesu vrátenia peňazí s cieľom zabezpečiť, aby sa vykonával správne.
- **Agent vykazovania**: Tento agent zastupuje proces vykazovania a zodpovedá za vytváranie správ o procese vrátenia peňazí.
- **Agent znalostí**: Tento agent zastupuje proces správy znalostí a zodpovedá za udržiavanie znalostnej databázy informácií súvisiacich s procesom vrátenia peňazí. Tento agent môže mať znalosti o vrátení peňazí aj o ďalších častiach vášho podnikania.
- **Bezpečnostný agent**: Tento agent zastupuje bezpečnostný proces a zodpovedá za zaistenie bezpečnosti procesu vrátenia peňazí.
- **Agent kvality**: Tento agent zastupuje proces zabezpečenia kvality a zodpovedá za zaistenie kvality procesu vrátenia peňazí.

Vyššie sme uviedli pomerne veľa agentov, a to tak pre konkrétny proces vrátenia peňazí, ako aj všeobecných agentov, ktorých možno použiť v iných častiach vášho podnikania. Dúfame, že vám to poskytne predstavu o tom, ako sa rozhodnúť, ktorých agentov použiť vo vašom viacagentovom systéme.

## Zadanie

Navrhnite viacagentový systém pre proces zákazníckej podpory. Identifikujte agentov zapojených do procesu, ich roly a zodpovednosti a spôsob, akým navzájom spolupracujú. Zvážte agentov špecifických pre proces zákazníckej podpory aj všeobecných agentov, ktorých možno použiť aj v iných oblastiach vášho podnikania.

> Skôr než si prečítate nasledujúce riešenie, zamyslite sa nad tým; možno budete potrebovať viac agentov, než si myslíte.

> TIP: Zamyslite sa nad rôznymi fázami procesu zákazníckej podpory a zvážte aj agentov potrebných pre každý systém.

## Riešenie

[Riešenie](./solution/solution.md)

## Kontrolné otázky

### Otázka 1

Ktorý scenár sa najviac hodí pre viacagentový systém?

- [ ] A1: Podporný bot odpovedá na bežné otázky pomocou jednej znalostnej databázy a malej sady nástrojov.
- [ ] A2: Pracovný postup vrátenia peňazí vyžaduje samostatné roly pre podvody, platby a dodržiavanie predpisov, pričom každá má vlastné nástroje a ich výsledky sa musia koordinovať.
- [ ] A3: Rovnaká jednoduchá požiadavka na klasifikáciu prichádza tisíckrát za hodinu.

### Otázka 2

Kedy je zvyčajne lepšou voľbou jeden agent?

- [ ] A1: Úlohu možno zvládnuť pomocou jednej sady pokynov a nástrojov bez odovzdávania špecialistom.
- [ ] A2: Agent má prístup k viac než jednému nástroju.
- [ ] A3: Pracovný postup vyžaduje samostatné roly s rôznymi oprávneniami a nezávislými auditnými záznamami.

[Kvíz s riešeniami](./solution/solution-quiz.md)

## Zhrnutie

V tejto lekcii sme sa venovali návrhovému vzoru s viacerými agentmi vrátane scenárov, v ktorých je použitie viacerých agentov vhodné, výhod ich použitia oproti jedinému agentovi, základných stavebných prvkov implementácie tohto návrhového vzoru a spôsobu, ako mať prehľad o vzájomnej interakcii viacerých agentov.

### Máte ďalšie otázky o návrhovom vzore s viacerými agentmi?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde sa môžete stretnúť s ďalšími študentmi, zúčastniť sa konzultačných hodín a získať odpovede na otázky o AI agentoch.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentácia k Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Návrhové vzory agentových systémov</a>


## Predchádzajúca lekcia

[Návrh plánovania](../07-planning-design/README.md)

## Nasledujúca lekcia

[Metakognícia v AI agentoch](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->