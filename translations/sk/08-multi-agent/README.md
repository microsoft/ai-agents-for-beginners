[![Návrh viacagentových systémov](../../../translated_images/sk/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknutím na obrázok vyššie zobrazíte video tejto lekcie)_

# Vzory návrhu viacagentových systémov

Len čo začnete pracovať na projekte, ktorý zahŕňa viacero agentov, budete musieť zvážiť vzor návrhu viacagentového systému. Nemusí však byť hneď jasné, kedy prejsť na viac agentov a aké sú výhody tohto prístupu.

## Úvod

V [multiagentovom zápisníku](./code_samples/08-python-agent-framework.ipynb) sa pre všetkých agentov používa jedno nasadenie Foundry. Dokončite [nastavenie kurzu](../00-course-setup/README.md#verify-your-setup); pre tento zápisník nie je potrebné pripojenie k službe Bing.

V tejto lekcii sa pokúsime odpovedať na tieto otázky:

- V akých situáciách sa hodí použiť viac agentov?
- Aké výhody má použitie viacerých agentov oproti jednému agentovi, ktorý vykonáva viacero úloh?
- Z akých stavebných prvkov pozostáva implementácia vzoru návrhu viacagentového systému?
- Ako môžeme sledovať, ako spolu jednotliví agenti komunikujú?

## Ciele vzdelávania

Po absolvovaní tejto lekcie by ste mali vedieť:

- Určiť situácie, v ktorých sa hodí použiť viac agentov
- Rozpoznať výhody použitia viacerých agentov oproti jednému agentovi.
- Porozumieť stavebným prvkom implementácie vzoru návrhu viacagentového systému.

Aký je širší kontext?

*Viacagentové systémy sú vzorom návrhu, ktorý umožňuje viacerým agentom spolupracovať na dosiahnutí spoločného cieľa*.

Tento vzor sa široko využíva v rôznych oblastiach vrátane robotiky, autonómnych systémov a distribuovaných výpočtov.

## Situácie vhodné na použitie viacerých agentov

V akých situáciách sa teda oplatí použiť viac agentov? Existuje mnoho situácií, v ktorých je výhodné nasadiť viac agentov, najmä v týchto prípadoch:

- **Veľký objem práce**: Veľký objem práce možno rozdeliť na menšie úlohy a priradiť ich rôznym agentom. Vďaka paralelnému spracovaniu sa úlohy dokončia rýchlejšie. Príkladom je rozsiahla úloha spracovania údajov.
- **Zložité úlohy**: Zložité úlohy možno, podobne ako veľký objem práce, rozdeliť na menšie čiastkové úlohy a priradiť ich rôznym agentom, z ktorých každý sa špecializuje na konkrétnu časť úlohy. Dobrým príkladom sú autonómne vozidlá, v ktorých rôzni agenti zabezpečujú navigáciu, detekciu prekážok a komunikáciu s ostatnými vozidlami.
- **Rôzne odborné znalosti**: Rôzni agenti môžu mať rôzne odborné znalosti, vďaka ktorým dokážu jednotlivé časti úlohy zvládnuť efektívnejšie než jeden agent. Dobrým príkladom je zdravotníctvo, kde agenti môžu zabezpečovať diagnostiku, plánovanie liečby a monitorovanie pacientov.

## Výhody použitia viacerých agentov oproti jednému agentovi

Systém s jedným agentom môže dobre fungovať pri jednoduchých úlohách, pri zložitejších úlohách však použitie viacerých agentov prináša niekoľko výhod:

- **Špecializácia**: Každý agent sa môže špecializovať na konkrétnu úlohu. Ak sa jeden agent nešpecializuje, môže síce zvládnuť všetko, no pri zložitej úlohe nemusí vedieť, čo má robiť. Môže sa napríklad pustiť do úlohy, na ktorú sa nehodí najlepšie.
- **Škálovateľnosť**: Systémy možno jednoduchšie škálovať pridávaním ďalších agentov, než preťažovaním jediného agenta.
- **Odolnosť voči zlyhaniam**: Ak jeden agent zlyhá, ostatní môžu pokračovať v činnosti, čím sa zaistí spoľahlivosť systému.

Uveďme si príklad: rezerváciu cesty pre používateľa. Systém s jedným agentom by musel zvládnuť všetky aspekty rezervácie cesty, od hľadania letov až po rezerváciu hotelov a áut na prenájom. Aby to jeden agent dokázal, potreboval by nástroje na vykonávanie všetkých týchto úloh. Výsledkom by mohol byť zložitý monolitický systém, ktorý sa ťažko udržiava a škáluje. Viacagentový systém by, naopak, mohol obsahovať rôznych agentov špecializovaných na hľadanie letov, rezerváciu hotelov a rezerváciu áut na prenájom. Systém by tak bol modulárnejší, jednoduchšie udržiavateľný a škálovateľný.

Porovnajme to s cestovnou kanceláriou, ktorú prevádzkuje rodinný podnik, a kanceláriou fungujúcou ako franšíza. V rodinnom podniku by jeden agent zabezpečoval všetky aspekty rezervácie cesty, zatiaľ čo vo franšíze by rôzni agenti riešili jednotlivé časti rezervácie.

## Stavebné prvky implementácie vzoru návrhu viacagentového systému

Skôr než budete môcť implementovať vzor návrhu viacagentového systému, musíte porozumieť jeho stavebným prvkom.

Vysvetlime si to konkrétnejšie na príklade rezervácie cesty pre používateľa. V tomto prípade medzi stavebné prvky patria:

- **Komunikácia medzi agentmi**: Agenti, ktorí hľadajú lety a rezervujú hotely a autá na prenájom, musia komunikovať a zdieľať informácie o preferenciách a obmedzeniach používateľa. Musíte určiť protokoly a metódy tejto komunikácie. Konkrétne to znamená, že agent hľadajúci lety musí komunikovať s agentom rezervujúcim hotely, aby sa hotel rezervoval na rovnaké dátumy ako let. Agenti si teda musia vymieňať informácie o dátumoch cesty používateľa, a preto musíte určiť, *ktorí agenti si budú vymieňať informácie a ako si ich budú vymieňať*.
- **Mechanizmy koordinácie**: Agenti musia koordinovať svoje činnosti, aby sa zabezpečilo splnenie preferencií a obmedzení používateľa. Používateľ môže napríklad preferovať hotel blízko letiska, pričom dostupné autá na prenájom môžu byť len na letisku. Agent rezervujúci hotely preto musí koordinovať svoju činnosť s agentom rezervujúcim autá, aby sa splnili preferencie a obmedzenia používateľa. To znamená, že musíte určiť, *ako budú agenti koordinovať svoje činnosti*.
- **Architektúra agentov**: Agenti potrebujú vnútornú štruktúru, ktorá im umožní rozhodovať sa a učiť sa zo svojich interakcií s používateľom. Agent hľadajúci lety napríklad potrebuje vnútornú štruktúru, ktorá mu umožní rozhodnúť, ktoré lety používateľovi odporučiť. To znamená, že musíte určiť, *ako sa budú agenti rozhodovať a učiť zo svojich interakcií s používateľom*. Príkladom učenia a zlepšovania agenta môže byť model strojového učenia, ktorý agent hľadajúci lety používa na odporúčanie letov na základe predchádzajúcich preferencií používateľa.
- **Prehľad o interakciách medzi agentmi**: Musíte mať prehľad o tom, ako spolu jednotliví agenti komunikujú. Potrebujete preto nástroje a techniky na sledovanie činností a interakcií agentov. Môže ísť napríklad o nástroje na zaznamenávanie a monitorovanie, vizualizačné nástroje a metriky výkonu.
- **Vzory viacagentových systémov**: Existujú rôzne vzory implementácie viacagentových systémov, napríklad centralizované, decentralizované a hybridné architektúry. Musíte si vybrať vzor, ktorý najlepšie vyhovuje vášmu prípadu použitia.
- **Človek v procese**: Vo väčšine prípadov bude do procesu zapojený človek a agentom musíte určiť, kedy majú požiadať o jeho zásah. Používateľ môže napríklad požiadať o konkrétny hotel alebo let, ktorý agenti neodporučili, alebo o potvrdenie pred rezerváciou letu či hotela.

## Prehľad o interakciách medzi agentmi

Je dôležité mať prehľad o tom, ako spolu jednotliví agenti komunikujú. Takýto prehľad je nevyhnutný na ladenie, optimalizáciu a zaistenie celkovej efektívnosti systému. Potrebujete preto nástroje a techniky na sledovanie činností a interakcií agentov. Môže ísť napríklad o nástroje na zaznamenávanie a monitorovanie, vizualizačné nástroje a metriky výkonu.

Pri rezervácii cesty pre používateľa môžete mať napríklad informačný panel, ktorý zobrazuje stav každého agenta, preferencie a obmedzenia používateľa a interakcie medzi agentmi. Na paneli sa môžu zobrazovať dátumy cesty používateľa, lety odporúčané agentom pre lety, hotely odporúčané hotelovým agentom a autá na prenájom odporúčané agentom pre autá. Získate tak jasný prehľad o tom, ako spolu agenti komunikujú a či sa plnia preferencie a obmedzenia používateľa.

Pozrime sa podrobnejšie na jednotlivé aspekty.

- **Nástroje na zaznamenávanie a monitorovanie**: Mali by ste zaznamenávať každú činnosť agenta. Záznam môže obsahovať informácie o agentovi, ktorý činnosť vykonal, o vykonanej činnosti, čase jej vykonania a jej výsledku. Tieto informácie možno potom využiť na ladenie, optimalizáciu a ďalšie účely.

- **Vizualizačné nástroje**: Vizualizačné nástroje vám môžu pomôcť intuitívnejšie zobraziť interakcie medzi agentmi. Môžete mať napríklad graf znázorňujúci tok informácií medzi agentmi. Pomôže vám to identifikovať úzke miesta, neefektívnosť a ďalšie problémy v systéme.

- **Metriky výkonu**: Metriky výkonu vám môžu pomôcť sledovať efektívnosť viacagentového systému. Môžete napríklad sledovať čas potrebný na dokončenie úlohy, počet úloh dokončených za jednotku času a presnosť odporúčaní agentov. Tieto informácie vám pomôžu identifikovať oblasti, ktoré treba zlepšiť, a optimalizovať systém.

## Vzory viacagentových systémov

Pozrime sa na konkrétne vzory, ktoré môžeme použiť na vytváranie aplikácií s viacerými agentmi. Zvážte napríklad tieto zaujímavé vzory:

### Skupinový chat

Tento vzor sa hodí na vytvorenie aplikácie skupinového chatu, v ktorej môžu viacerí agenti navzájom komunikovať. Typickými prípadmi použitia sú tímová spolupráca, zákaznícka podpora a sociálne siete.

V tomto vzore každý agent zastupuje používateľa v skupinovom chate a správy si vymieňajú pomocou komunikačného protokolu. Agenti môžu posielať správy do skupinového chatu, prijímať ich z neho a odpovedať na správy od ostatných agentov.

Tento vzor možno implementovať pomocou centralizovanej architektúry, v ktorej sa všetky správy smerujú cez centrálny server, alebo decentralizovanej architektúry, v ktorej sa správy vymieňajú priamo.

![Skupinový chat](../../../translated_images/sk/multi-agent-group-chat.ec10f4cde556babd.webp)

### Odovzdávanie úloh

Tento vzor sa hodí na vytvorenie aplikácie, v ktorej si viacerí agenti môžu navzájom odovzdávať úlohy.

Typickými prípadmi použitia sú zákaznícka podpora, správa úloh a automatizácia pracovných postupov.

V tomto vzore každý agent zastupuje úlohu alebo krok pracovného postupu a agenti si môžu odovzdávať úlohy na základe vopred definovaných pravidiel.

![Odovzdanie úlohy](../../../translated_images/sk/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Kolaboratívne filtrovanie

Tento vzor sa hodí na vytvorenie aplikácie, v ktorej viacerí agenti spolupracujú na odporúčaniach pre používateľov.

Spolupráca viacerých agentov je užitočná preto, že každý agent môže mať odlišné odborné znalosti a rôznym spôsobom prispievať k tvorbe odporúčaní.

Predstavme si, že používateľ chce odporúčanie, ktorú akciu kúpiť na akciovom trhu.

- **Odborník na dané odvetvie**:. Jeden agent môže byť odborníkom na konkrétne odvetvie.
- **Technická analýza**: Ďalší agent môže byť odborníkom na technickú analýzu.
- **Fundamentálna analýza**: A ďalší agent môže byť odborníkom na fundamentálnu analýzu. Spoluprácou môžu títo agenti používateľovi poskytnúť komplexnejšie odporúčanie.

![Odporúčanie](../../../translated_images/sk/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenár: Vrátenie peňazí

Predstavte si situáciu, keď sa zákazník snaží získať peniaze späť za produkt. Do procesu môže byť zapojených viacero agentov, rozdeľme si ich však na agentov určených pre tento proces a všeobecných agentov, ktorých možno použiť aj v iných procesoch.

**Agenti určení pre proces vrátenia peňazí**:

V procese vrátenia peňazí môžu byť zapojení napríklad títo agenti:

- **Agent zákazníka**: Tento agent zastupuje zákazníka a zodpovedá za začatie procesu vrátenia peňazí.
- **Agent predajcu**: Tento agent zastupuje predajcu a zodpovedá za spracovanie vrátenia peňazí.
- **Platobný agent**: Tento agent zastupuje platobný proces a zodpovedá za vrátenie platby zákazníkovi.
- **Agent riešenia problémov**: Tento agent zastupuje proces riešenia problémov a zodpovedá za riešenie problémov, ktoré vzniknú počas procesu vrátenia peňazí.
- **Agent pre dodržiavanie predpisov**: Tento agent zastupuje proces dodržiavania predpisov a zodpovedá za to, aby bol proces vrátenia peňazí v súlade s predpismi a pravidlami.

**Všeobecní agenti**:

Týchto agentov možno použiť aj v iných častiach vášho podnikania.

- **Agent pre dopravu**: Tento agent zastupuje proces dopravy a zodpovedá za odoslanie produktu späť predajcovi. Možno ho použiť pri vrátení peňazí aj pri bežnej doprave produktu, napríklad po jeho zakúpení.
- **Agent pre spätnú väzbu**: Tento agent zastupuje proces získavania spätnej väzby a zodpovedá za jej zhromažďovanie od zákazníka. Spätnú väzbu možno získavať kedykoľvek, nielen počas procesu vrátenia peňazí.
- **Agent pre eskaláciu**: Tento agent zastupuje proces eskalácie a zodpovedá za postúpenie problémov na vyššiu úroveň podpory. Tento typ agenta môžete použiť v každom procese, v ktorom je potrebné problém eskalovať.
- **Agent pre upozornenia**: Tento agent zastupuje proces upozorňovania a zodpovedá za zasielanie upozornení zákazníkovi v rôznych fázach procesu vrátenia peňazí.
- **Analytický agent**: Tento agent zastupuje analytický proces a zodpovedá za analýzu údajov súvisiacich s procesom vrátenia peňazí.
- **Agent pre audit**: Tento agent zastupuje proces auditu a zodpovedá za kontrolu procesu vrátenia peňazí, aby sa zabezpečilo jeho správne vykonávanie.
- **Agent pre vykazovanie**: Tento agent zastupuje proces vykazovania a zodpovedá za vytváranie správ o procese vrátenia peňazí.
- **Agent pre znalosti**: Tento agent zastupuje proces správy znalostí a zodpovedá za udržiavanie znalostnej databázy informácií súvisiacich s procesom vrátenia peňazí. Môže mať znalosti o vrátení peňazí aj o ďalších častiach vášho podnikania.
- **Bezpečnostný agent**: Tento agent zastupuje bezpečnostný proces a zodpovedá za zaistenie bezpečnosti procesu vrátenia peňazí.
- **Agent pre kvalitu**: Tento agent zastupuje proces riadenia kvality a zodpovedá za zaistenie kvality procesu vrátenia peňazí.

Vyššie sme uviedli pomerne veľa agentov – jednak tých, ktorí sú určení pre konkrétny proces vrátenia peňazí, ale aj všeobecných agentov, ktorých možno použiť v iných častiach vášho podnikania. Dúfame, že vám to pomôže rozhodnúť sa, ktorých agentov použiť vo svojom viacagentovom systéme.

## Zadanie

Navrhnite systém s viacerými agentmi pre proces zákazníckej podpory. Určte agentov zapojených do procesu, ich úlohy a zodpovednosti a spôsob, akým spolu komunikujú. Zvážte agentov špecifických pre proces zákazníckej podpory aj všeobecných agentov, ktorých možno využiť aj v iných oblastiach vášho podnikania.

> Skôr než si prečítate nasledujúce riešenie, trochu sa zamyslite – možno budete potrebovať viac agentov, než si myslíte.

> TIP: Zamyslite sa nad rôznymi fázami procesu zákazníckej podpory a zvážte aj agentov potrebných pre každý systém.

## Riešenie

[Riešenie](./solution/solution.md)

## Overenie znalostí

### Otázka 1

Ktorý scenár sa najviac hodí pre systém s viacerými agentmi?

- [ ] A1: Bot podpory odpovedá na bežné otázky pomocou jednej znalostnej databázy a malej sady nástrojov.
- [ ] A2: Pracovný postup pri vrátení peňazí vyžaduje samostatné roly pre boj proti podvodom, platby a dodržiavanie predpisov, pričom každá má vlastné nástroje a ich výsledky treba koordinovať.
- [ ] A3: Tá istá jednoduchá požiadavka na klasifikáciu prichádza tisíckrát za hodinu.

### Otázka 2

Kedy je zvyčajne lepšou voľbou jeden agent?

- [ ] A1: Úlohu možno zvládnuť pomocou jednej sady pokynov a nástrojov bez odovzdávania špecialistom.
- [ ] A2: Agent má prístup k viac než jednému nástroju.
- [ ] A3: Pracovný postup vyžaduje samostatné roly s rôznymi oprávneniami a nezávislými auditnými záznamami.

[Kvíz – riešenie](./solution/solution-quiz.md)

## Zhrnutie

V tejto lekcii sme sa venovali návrhovému vzoru systému s viacerými agentmi vrátane scenárov, v ktorých sa dá použiť, výhod viacerých agentov oproti jednému agentovi, základných stavebných prvkov jeho implementácie a spôsobov, ako sledovať vzájomnú interakciu agentov.

### Máte ďalšie otázky o návrhovom vzore systému s viacerými agentmi?

Pridajte sa na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o AI agentoch.

## Ďalšie zdroje

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentácia k Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Návrhové vzory agentov</a>


## Predchádzajúca lekcia

[Návrh plánovania](../07-planning-design/README.md)

## Nasledujúca lekcia

[Metakognícia v AI agentoch](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->