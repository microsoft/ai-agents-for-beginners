# AI agenti pre začiatočníkov – študijná príručka

Používajte túto príručku ako praktického sprievodcu pri absolvovaní kurzu. Jej
cieľom nie je nahradiť lekcie. Pomôže vám rozhodnúť sa, kde začať, na čo sa
v jednotlivých lekciách zamerať a ako prepojiť jednotlivé myšlienky do malej funkčnej ukážky
agenta.

Ak ste tu prvýkrát, začnite jednoducho:

1. Prečítajte si [Nastavenie kurzu](./00-course-setup/README.md).
2. Absolvujte lekcie 01 – 06 v uvedenom poradí.
3. Počas učenia majte na pamäti jeden malý nápad na ukážku.
4. Po každej lekcii sa opýtajte: „Čo teraz môj agent dokáže, čo predtým nedokázal
   ?“

## Jednoduchá ukážka, ktorú majte na pamäti

Dobrým spôsobom, ako sa naučiť pracovať s agentmi, je sledovať jeden nápad na ukážku počas celého kurzu.

Príklad ukážky: **agent – pomocník pri kurze**.

Používateľ sa opýta:

> „Chcem sa naučiť, ako agenti používajú nástroje. Nájdite vhodné lekcie, zhrňte, čo
> by som si mal prečítať ako prvé, a zadajte mi krátku praktickú úlohu.“

Bežný chatbot môže odpovedať na základe toho, čo už vie. Agent dokáže viac:

1. **Čítať alebo vyhľadávať v súboroch kurzu** a nájsť tak vhodné lekcie.
2. **Používať nástroje** na získanie odkazov na lekcie, príkladov alebo podporných materiálov.
3. **Plánovať** krátku študijnú cestu namiesto poskytnutia jednej dlhej odpovede.
4. **Používať kontext** z aktuálnej konverzácie, aby sa držal
   cieľa študujúceho.
5. **Zapamätať si užitočné preferencie** ak aplikácia podporuje pamäť.
6. **Zobrazovať priebehy, citácie alebo záznamy** aby používateľ vedel pochopiť, čo sa stalo.
7. **Uplatňovať ochranné pravidlá** pred rizikovými akciami alebo použitím citlivých údajov.

Pri štúdiu každej lekcie sa vráťte k tejto ukážke a opýtajte sa: akú novú schopnosť
by táto lekcia priniesla?

## K čomu smerujete

Na konci kurzu by ste mali vedieť vysvetliť a vytvárať agentové systémy,
ktoré kombinujú tieto časti:

| Časť | Význam jednoduchými slovami | V ukážke |
|------|------------------------|-------------|
| Model | Nástroj na uvažovanie, ktorý interpretuje požiadavku používateľa | Rozumie, že študujúci hľadá lekcie o používaní nástrojov |
| Nástroje | Funkcie, rozhrania API, súbory, prehliadače alebo služby, ktoré môže agent používať | Vyhľadáva v repozitári alebo načítava obsah lekcií |
| Znalosti | Dokumenty alebo údaje, o ktoré sa odpoveď opiera | Súbory README kurzu a materiály k lekciám |
| Kontext | Informácie zahrnuté v nasledujúcom volaní modelu | Cieľ používateľa a výsledky nástrojov |
| Pamäť | Informácie uložené na neskoršie použitie | Študujúci uprednostňuje praktické príklady v Pythone |
| Plánovanie | Rozdelenie väčšieho cieľa na menšie kroky | Nájsť lekcie, zhrnúť ich a navrhnúť cvičenie |
| Orchestrace | Smerovanie práce medzi nástrojmi, krokmi alebo agentmi | Plánovač zavolá nástroj na vyhľadávanie a potom nástroj na zhrnutie |
| Dôvera | Bezpečnosť, ochrana, vyhodnocovanie a pozorovateľnosť | Zaznamenáva volania nástrojov a pred dôležitými akciami sa pýta na potvrdenie |

## Modely, poskytovatelia a prihlasovanie

Vo väčšine cloudových príkladov v Pythone sa používa **Microsoft Agent Framework (MAF)** spolu s
`FoundryChatClient` a nasadením modelu v projekte **Microsoft Foundry** .
Kód agenta a nástroje sa spúšťajú vo vašej aplikácii alebo jadre notebooku; volanie
`as_agent()` nevytvorí uloženého agenta Foundry. Niekoľko lekcií volá priamo Azure
OpenAI prostredníctvom rozhrania Responses API, zatiaľ čo lekcia 17 sa spúšťa lokálne pomocou
Foundry Local. Riaďte sa predpokladmi jednotlivých lekcií a pokynmi v časti [Nastavenie kurzu](./00-course-setup/README.md).

Ak chcete používať Foundry, prihláste sa pomocou `az login` v tom istom prostredí ako vaše jadro Jupyter
. Podporovaný je osobný účet Microsoft s predplatným Azure;
nepotrebujete pracovný ani školský účet ani nového tenanta. Projekt Foundry
musí byť vo vybranom tenantovi a predplatnom a prihlásený používateľ musí mať
rolu **Foundry User** ( (predtým **Azure AI User**) ) alebo rovnocenné povolenia dátovej roviny
pre daný projekt. V časti Nastavenie kurzu sa vysvetľuje výber tenanta, voliteľné
`AZURE_TENANT_ID`, priradenie roly a overenie nastavenia.

Kurz pripína závislosti základnej súpravy SDK v [`requirements.txt`](../../requirements.txt).
Niektoré lekcie majú samostatné predpoklady. Napríklad pracovný postup v lekcii 11
predvádza spoluprácu v rámci jedného procesu a nevyžaduje súpravu SDK A2A; nainštalujte
samostatne pripnuté [voliteľné požiadavky A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
iba pri pripájaní k vzdialenému agentovi A2A.

Poskytovateľa vyberte podľa lekcie a svojho prostredia:

- **Microsoft Foundry** — hlavná cloudová cesta pre notebooky agent frameworku.
- **Azure OpenAI** — používa sa priamo v konkrétnych ukážkach; jeho koncový bod a nastavenia
  nasadenia sú oddelené od nastavení projektu Foundry.
- **Foundry Local** — spúšťa modely na zariadení prostredníctvom rozhrania API kompatibilného s OpenAI,
  bez cloudového projektu. Pozrite si [Nastavenie kurzu](./00-course-setup/README.md).
- **MiniMax** — voliteľný poskytovateľ kompatibilný s OpenAI pre vybrané ukážky.

Ukážky kurzu už nepoužívajú GitHub Models, ktorého prevádzka sa skončila v júli 2026 a
ktorý nepodporuje rozhranie Responses API. Historické poznámky k vydaniam môžu stále spomínať
prechod.

Ak chcete porovnať **agentov Foundry založených na výzvach**, **hostovaných agentov**, a voliteľné prostredie
**Microsoft Copilot harness** , začnite [prehľadom typov agentov v lekcii 02
.](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness je voľbou prostredia na spúšťanie agenta založeného na výzve, nie samostatným typom agenta;
stále ide o predbežnú verziu a jeho používanie v produkcii sa neodporúča.

## Vyberte si študijnú cestu

Môžete absolvovať celý kurz v poradí alebo preskočiť na cestu podľa toho, čo chcete
vytvoriť.

| Ak je vaším cieľom... | Začnite | Potom si preštudujte |
|-----------------------|------------|------------|
| Pochopiť, čo sú agenti | 01, 02, 03 | 04, 05, 06 |
| Vytvoriť agenta, ktorý používa nástroje | 04 | 05, 07, 14 |
| Vytvoriť agenta založeného na RAG | 05 | 04, 06, 12 |
| Navrhnúť viacstupňové pracovné postupy | 07 | 08, 09, 14 |
| Pochopiť systémy s viacerými agentmi | 08 | 07, 09, 11 |
| Pripraviť agentov na produkčné nasadenie | 06, 10 | 12, 13, 16, 18 |
| Nasadiť agentov vo Foundry a škálovať ich | 10, 16 | 06, 13, 18 |
| Vytvárať lokálnych / agentov fungujúcich primárne offline | 17 | 04, 05, 11 |
| Preskúmať protokoly a automatizáciu prehliadača | 11, 15 | 10, 18 |

Tip: Ak s agentmi len začínate, nevynechávajte lekcie 01 – 06. Poskytnú vám
slovník pojmov, ktorý budete potrebovať pri zvyšku kurzu.

## Sprievodca jednotlivými lekciami

| Lekcia | Čo sa naučíte | Čo si po lekcii vyskúšať |
|--------|----------------|---------------------------|
| [01 – Úvod do agentov AI](./01-intro-to-ai-agents/README.md) | Čím sa agent líši od základného chatbota. | Vysvetlite svoj nápad na ukážku ako agenta, nie iba ako chatovaciu aplikáciu. |
| [02 – Agentové frameworky](./02-explore-agentic-frameworks/README.md) | Ako frameworky pomáhajú s modelmi, nástrojmi, stavom a pracovnými postupmi a aké sú rozdiely medzi typmi agentov od Microsoftu. | Rozhodnite sa, či vaša ukážka potrebuje agenta spúšťaného v rámci procesu, uloženého agenta založeného na výzve, predbežné prostredie harness alebo hostovaného agenta. |
| [03 – Vzory návrhu agentov](./03-agentic-design-patterns/README.md) | Bežné vzory na navrhovanie správania agentov. | Pred písaním kódu načrtnite cestu používateľa. |
| [04 – Používanie nástrojov](./04-tool-use/README.md) | Ako agenti volajú nástroje, aby získali údaje alebo vykonali akciu. | Určte jeden nástroj, ktorý by váš ukážkový agent potreboval. |
| [05 – Agentový RAG](./05-agentic-rag/README.md) | Ako vyhľadávanie opiera odpovede agentov o dokumenty alebo údaje. | Rozhodnite, v akom zdroji znalostí má vaša ukážka vyhľadávať. |
| [06 – Dôveryhodní agenti](./06-building-trustworthy-agents/README.md) | Ako pridať ochranné pravidlá, dohľad a bezpečnejšie správanie. | Pridajte pravidlo, podľa ktorého sa má agent najprv opýtať používateľa. |
| [07 – Návrh plánovania](./07-planning-design/README.md) | Ako agenti rozdeľujú väčšie ciele na menšie kroky. | Napíšte trojkrokový plán pre požiadavku z vašej ukážky. |
| [08 – Návrh systémov s viacerými agentmi](./08-multi-agent/README.md) | Ako sekvenčné závislosti a súbežné rozvetvenie/a zlúčenie pracovných postupov koordinujú špecializovaných agentov. | Rozhodnite, či môžu agenti pracovať nezávisle, alebo či jeden musí dostať výstup iného. |
| [09 – Metakognícia](./09-metacognition/README.md) | Ako môžu agenti kontrolovať a zlepšovať vlastné výstupy. | Pred odpoveďou agenta pridajte záverečnú vlastnú kontrolu. |
| [10 – Agenti AI v produkcii](./10-ai-agents-production/README.md) | Čo sa zmení, keď sa agent presunie z ukážky do produkcie. | Vymenujte, čo by ste monitorovali: kvalitu, náklady, latenciu a zlyhania. |
| [11 – Protokoly pre agentov](./11-agentic-protocols/README.md) | Ako MCP, A2A a NLWeb prepájajú agentov s nástrojmi, údajmi a ďalšími agentmi. Príklady MCP používajú aktuálnu súpravu SDK Python 2.x; pracovný postup v notebooku prebieha v rámci jedného procesu a vzdialené závislosti A2A sú voliteľné. | Určte, kde by štandardný protokol mohol zjednodušiť integráciu, a rozlišujte medzi lokálnou spoluprácou a vzdialenou komunikáciou A2A. |
| [12 – Tvorba kontextu](./12-context-engineering/README.md) | Ako vyberať, skracovať, izolovať a spravovať kontext. | Rozhodnite, čo patrí do výzvy a čo má zostať mimo nej. |
| [13 – Pamäť agentov](./13-agent-memory/README.md) | Ako môžu agenti ukladať užitočné informácie medzi jednotlivými interakciami. | Vyberte jednu bezpečnú preferenciu, ktorú by si vaša ukážka mohla zapamätať. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Špecifické stavebné prvky frameworku pre agentov a pracovné postupy, ako aj hosťovanie agentov LangChain/a LangGraph vo Microsoft Foundry. | Prepojte kroky svojej ukážky s konceptmi frameworku. |
| [15 – Agenti na ovládanie počítača](./15-browser-use/README.md) | Ako môžu agenti pracovať s prehliadačom alebo používateľským rozhraním vrátane príkladov z reálneho sveta, ako je Microsoft Project Opal. | Vyberte jednu úlohu v prehliadači, pri ktorej má byť stále potrebné potvrdenie používateľa. |
| [16 – Nasadzovanie škálovateľných agentov](./16-deploying-scalable-agents/README.md) | Ako previesť agenta od prototypu k škálovateľnému a pozorovateľnému produkčnému nasadeniu vo Microsoft Foundry (hostovaní agenti, smerovanie modelov, ukladanie do vyrovnávacej pamäte, brány vyhodnocovania, dymové testy). | Vymenujte produkčné požiadavky, ktoré vaša ukážka ešte musí splniť: hostovanie, smerovanie, náklady, vyhodnocovanie. |
| [17 – Vytváranie lokálnych agentov AI](./17-creating-local-ai-agents/README.md) | Ako vytvárať agentov fungujúcich primárne lokálne, ktorí sa spúšťajú výhradne na vašom počítači pomocou Foundry Local a Qwen (lokálne nástroje, lokálny RAG, lokálny MCP). | Rozhodnite, ktoré časti vašej ukážky majú zostať súkromné a spúšťať sa lokálne. |
| [18 – Zabezpečenie agentov AI](./18-securing-ai-agents/README.md) | Ako zabezpečiť, aby sa akcie agentov dali lepšie kontrolovať a aby bolo možné odhaliť zásahy do záznamov. | Rozhodnite, ktoré akcie vo vašej ukážke sa majú zaznamenávať alebo potvrdiť záznamom. |

## Overovanie nasadených agentov pomocou dymových testov

Pri nasadzovaní agenta (v lekcii 16), je **dymový test** najlacnejším prvým
overením, že nasadenie skutočne odpovedá. Tento repozitár obsahuje pripravené
katalógy v priečinku [tests/](./tests/README.md) pre agentov, ktorých možno nasadiť v lekciách
01, 04, 05 a 16; sú napojené na
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Spustite ich na karte **Actions** po nasadení agenta z príslušnej lekcie.
Dymové testy sú prvou kontrolnou bránou — offline a online vyhodnocovanie v (lekciách 10 a 16)
vám povie, aký *dobrý* agent je.

## Kľúčové myšlienky vysvetlené jednoducho

### Nástroje

Nástroj je niečo, čo môže agent zavolať, aby vykonal prácu mimo modelu. Dobrý nástroj
má jasný názov, úzko vymedzenú úlohu, typované vstupy, predvídateľný výstup a bezpečný spôsob
zlyhania.

Nástroj pre ukážku pomocníka pri kurze by mohol byť napríklad:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG a znalosti

RAG pomáha agentovi odpovedať na základe zdrojových materiálov namiesto hádania. V tomto
kurze môžu byť zdrojovými materiálmi súbory README lekcií, ukážky kódu alebo externé
zdroje, na ktoré odkazujú lekcie.

RAG použite, keď má odpoveď vychádzať z dokumentov, údajov alebo aktuálnych
projektových súborov.

### Plánovanie

Plánovanie je užitočné, keď má požiadavka viac než jeden krok. Plány majte stručné a
dostatočne prehľadné, aby si ich vývojár alebo používateľ mohol skontrolovať.

Plán pre ukážku by mohol vyzerať takto:

1. Nájdite lekcie súvisiace s používaním nástrojov.
2. Zhrňte najrelevantnejšie lekcie.
3. Odporučte jednu praktickú úlohu.

### Kontext

Kontext predstavuje to, čo model práve vidí. Príliš málo kontextu môže spôsobiť, že agent
prehliadne dôležité podrobnosti. Príliš veľa kontextu môže agenta spomaliť, zvýšiť náklady
alebo ho ľahšie zmiasť.

Dobrá práca s kontextom znamená vybrať správne informácie pre nasledujúce
volanie modelu.

### Pamäť

Pamäť obsahuje informácie uložené na neskôr. Neukladajte všetko. Informácie ukladajte
iba vtedy, keď sú užitočné, bezpečné a dajú sa jednoducho aktualizovať alebo odstrániť.

Užitočné môže byť napríklad zapamätať si, že „študujúci uprednostňuje príklady v Pythone“.
Citlivé osobné údaje si zvyčajne netreba pamätať.

### Hodnotenie a observabilita

Hodnotenie sa pýta: urobil agent správnu vec?

Observabilita sa pýta: vieme zistiť, ako k tomu došlo?

Pri agentoch v produkčnom prostredí sledujte volania modelu, volania nástrojov, načítaný kontext,
latenciu, náklady, zlyhania a spätnú väzbu používateľov.

### Dôvera a bezpečnosť

Dôveryhodní agenti potrebujú viac než len užitočný prompt. Používajte nástroje s minimálnymi oprávneniami,
schválenie človekom pri akciách s veľkým dosahom, podľa potreby odstránenie citlivých údajov a záznamy alebo
potvrdenia o akciách, ktoré treba auditovať.

## 15-minútová rutina na zopakovanie

Po každej lekcii použite túto rutinu:

1. **Zhrňte lekciu jednou vetou.**
2. **Pomenujte novú schopnosť agenta.** Napríklad: používanie nástrojov, vyhľadávanie,
   plánovanie, pamäť, observabilita alebo bezpečnosť.
3. **Pridajte ju do ukážky kurzového pomocníka.** Čo sa teraz v ukážke zmenilo?
4. **Nájdite riziko.** Čo by sa mohlo pokaziť, keby sa táto schopnosť zneužila?
5. **Napíšte jednu testovaciu otázku.** Ako by ste overili, že sa agent správa správne?

## Rýchle sebahodnotenie

Skôr než budete pokračovať, skúste odpovedať na tieto otázky:

1. Čo dokáže agent sám, čo bežný chatbot nedokáže?
2. Aký nástroj bude váš agent potrebovať ako prvý a prečo?
3. Aký zdroj znalostí by mal byť základom odpovede agenta?
4. Aký kontext treba zahrnúť do nasledujúceho volania modelu?
5. Čo by si mal agent zapamätať a čo by si nemal ukladať?
6. Kedy by mal agent požiadať o schválenie človekom?
7. Aké záznamy, stopy alebo potvrdenia by vám neskôr pomohli pri ladení alebo audite agenta?

## Odporúčané záverečné cvičenie

Na konci kurzu vytvorte malého agenta, ktorý pomáha študentovi orientovať sa v tomto
úložisku.

Základná verzia:

- Prijíma tému od používateľa.
- Nájde najrelevantnejšie lekcie.
- Zhrnie, čo si prečítať ako prvé.
- Navrhne jednu praktickú úlohu.
- Ukáže, ktoré súbory lekcií alebo odkazy použil.

Rozšírená verzia:

- Zapamätá si preferovaný programovací jazyk študenta.
- Pred odpoveďou použije jednoduchý plán.
- Pred záverečnou odpoveďou pridá krok sebakontroly.
- Zaznamenáva volania nástrojov a načítané zdroje.
- Pred spustením úloh s prehliadačom alebo automatizáciou používateľského rozhrania požiada o potvrdenie.

Získate tak malú, ale realistickú možnosť precvičiť si nástroje, RAG, plánovanie,
kontext, pamäť, observabilitu a dôveru v rámci jedného projektu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->