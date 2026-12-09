# AI agenti pre začiatočníkov – študijná príručka

Túto príručku používajte ako praktického sprievodcu počas kurzu.
Nemá nahradiť jednotlivé lekcie. Pomôže vám rozhodnúť sa, kde začať, čo
si v každej lekcii všímať a ako spojiť jednotlivé nápady do malej funkčnej
ukážky agenta.

Ak ste tu prvýkrát, začnite jednoducho:

1. Prečítajte si [nastavenie kurzu](./00-course-setup/README.md).
2. Absolvujte lekcie 01 – 06 v uvedenom poradí.
3. Pri učení majte na pamäti jeden jednoduchý nápad na ukážku.
4. Po každej lekcii sa spýtajte: „Čo teraz môj agent dokáže, čo predtým
   nedokázal?“

## Jednoduchá ukážka, ktorú môžete mať na pamäti

Dobrý spôsob, ako sa učiť o agentoch, je sledovať v celom kurze jeden nápad na ukážku.

Príklad ukážky: **agent pomáhajúci s kurzom**.

Používateľ sa pýta:

> „Chcem sa naučiť, ako agenti používajú nástroje. Nájdi vhodné lekcie, zhrň, čo
> by som si mal prečítať ako prvé, a daj mi krátku praktickú úlohu.“

Bežný chatbot dokáže odpovedať na základe toho, čo už vie. Agent dokáže viac:

1. **Čítať súbory kurzu alebo v nich vyhľadávať** a nájsť vhodné lekcie.
2. **Používať nástroje** na získanie odkazov na lekcie, príkladov alebo podporných materiálov.
3. **Naplánovať** krátku vzdelávaciu cestu namiesto jednej dlhej odpovede.
4. **Využívať kontext** aktuálnej konverzácie, aby sa sústredil na cieľ
   študujúceho.
5. **Zapamätať si užitočné preferencie** ak aplikácia podporuje pamäť.
6. **Zobraziť stopy, citácie alebo záznamy** aby používateľ pochopil, čo sa stalo.
7. **Uplatniť bezpečnostné opatrenia** pred vykonaním rizikových akcií alebo použitím citlivých údajov.

Pri štúdiu každej lekcie sa vráťte k tejto ukážke a spýtajte sa: akú novú schopnosť
by táto lekcia pridala?

## Čo sa postupne naučíte vytvoriť

Na konci kurzu by ste mali vedieť vysvetliť a vytvoriť systémy agentov,
ktoré kombinujú tieto súčasti:

| Súčasť | Jednoduché vysvetlenie | V ukážke |
|------|------------------------|-------------|
| Model | Mechanizmus uvažovania, ktorý interpretuje požiadavku používateľa | Rozumie tomu, že študujúci chce lekcie o používaní nástrojov |
| Nástroje | Funkcie, API, súbory, prehliadače alebo služby, ktoré agent môže používať | Prehľadáva repozitár alebo získava obsah lekcií |
| Znalosti | Dokumenty alebo údaje, z ktorých odpoveď vychádza | Súbory README kurzu a materiály lekcií |
| Kontext | Informácie zahrnuté do ďalšieho volania modelu | Cieľ používateľa a výsledky nástrojov |
| Pamäť | Informácie uložené na neskoršie použitie | Študujúci uprednostňuje praktické príklady v jazyku Python |
| Plánovanie | Rozdelenie väčšieho cieľa na menšie kroky | Nájsť lekcie, zhrnúť ich a navrhnúť precvičovanie |
| Orchestrácia | Rozdeľovanie práce medzi nástroje, kroky alebo agentov | Plánovač zavolá vyhľadávací nástroj a potom nástroj na zhrnutie |
| Dôveryhodnosť | Bezpečnosť, zabezpečenie, hodnotenie a pozorovateľnosť | Zaznamenáva volania nástrojov a pred závažnými akciami si vyžiada súhlas |

## Modely, poskytovatelia a prihlásenie

Väčšina cloudových príkladov v jazyku Python používa **Microsoft Agent Framework (MAF)** spolu s
`FoundryChatClient` a nasadením modelu v projekte **Microsoft Foundry** .
Kód agenta a nástroje bežia vo vašej aplikácii alebo v jadre notebooku; volanie
`as_agent()` nevytvorí uloženého agenta Foundry. Niekoľko lekcií používa Azure
OpenAI priamo cez Responses API, zatiaľ čo lekcia 17 beží lokálne pomocou
Foundry Local. Postupujte podľa predpokladov každej lekcie a podľa [nastavenia kurzu](./00-course-setup/README.md).

Do Foundry sa prihláste pomocou `az login` v rovnakom prostredí, v akom beží vaše jadro
Jupyter. Podporované je osobné konto Microsoft s predplatným Azure;
nepotrebujete pracovné ani školské konto ani nového tenanta. Projekt Foundry
musí byť vo vybranom tenantovi a predplatnom a prihlásený používateľ potrebuje
rolu **Foundry User** pre projekt (predtým **Azure AI User**) alebo rovnocenné oprávnenia
na prístup k jeho údajom. Nastavenie kurzu vysvetľuje výber tenanta, voliteľné
`AZURE_TENANT_ID`, priradenie roly a overenie nastavenia.

Kurz má pevne určené verzie základných závislostí SDK v súbore [`requirements.txt`](../../requirements.txt).
Niektoré lekcie majú samostatné predpoklady. Napríklad pracovný postup lekcie 11
ukazuje spoluprácu v rámci jedného procesu a nevyžaduje A2A SDK; nainštalujte
samostatne verziami určené [voliteľné závislosti A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
iba pri pripájaní k vzdialenému agentovi A2A.

Poskytovateľa si vyberte podľa lekcie a svojho prostredia:

- **Microsoft Foundry** — hlavná cloudová možnosť pre notebooky agent-framework.
- **Azure OpenAI** — používa sa priamo v konkrétnych príkladoch; jeho koncový bod a nastavenia
  nasadenia sú oddelené od nastavení projektu Foundry.
- **Foundry Local** — spúšťa modely na zariadení cez API kompatibilné s OpenAI,
  bez cloudového projektu. Pozrite si [nastavenie kurzu](./00-course-setup/README.md).
- **MiniMax** — voliteľný poskytovateľ kompatibilný s OpenAI pre vybrané príklady.

Príklady v kurze už nepoužívajú GitHub Models, ktorý bol ukončený v júli 2026 a
nepodporuje Responses API. Staršie poznámky k vydaniam môžu ešte spomínať
migráciu.

Ak chcete porovnať **promptových agentov Foundry**, **hostovaných agentov**, a voliteľné
**Microsoft Copilot harness** ako behové prostredie, začnite [prehľadom typov agentov
v lekcii 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness je voľba behového prostredia pre promptového agenta, nie samostatný typ agenta;
zostáva vo verzii preview a neodporúča sa na produkčné použitie.

## Vyberte si svoju vzdelávaciu cestu

Môžete absolvovať celý kurz postupne alebo si vybrať cestu podľa toho, čo chcete
vytvoriť.

| Ak je vaším cieľom... | Začnite lekciami | Potom študujte |
|-----------------------|------------|------------|
| Pochopiť, čo sú agenti | 01, 02, 03 | 04, 05, 06 |
| Vytvoriť agenta, ktorý používa nástroje | 04 | 05, 07, 14 |
| Vytvoriť agenta založeného na RAG | 05 | 04, 06, 12 |
| Navrhnúť viackrokové pracovné postupy | 07 | 08, 09, 14 |
| Pochopiť systémy viacerých agentov | 08 | 07, 09, 11 |
| Pripraviť agentov na produkciu | 06, 10 | 12, 13, 16, 18 |
| Nasadiť a škálovať agentov vo Foundry | 10, 16 | 06, 13, 18 |
| Vytvoriť lokálnych agentov / agentov primárne fungujúcich offline | 17 | 04, 05, 11 |
| Preskúmať protokoly a automatizáciu prehliadača | 11, 15 | 10, 18 |

Tip: Ak s agentmi začínate, nevynechajte lekcie 01 – 06. Poskytnú vám
slovnú zásobu, ktorú budete potrebovať vo zvyšku kurzu.

## Sprievodca jednotlivými lekciami

| Lekcia | Čo sa naučíte | Vyskúšajte po lekcii |
|--------|----------------|---------------------------|
| [01 – Úvod do AI agentov](./01-intro-to-ai-agents/README.md) | Čím sa agent líši od základného chatbota. | Vysvetlite svoj nápad na ukážku ako agenta, nielen ako chatovaciu aplikáciu. |
| [02 – Agentové frameworky](./02-explore-agentic-frameworks/README.md) | Ako frameworky pomáhajú s modelmi, nástrojmi, stavom a pracovnými postupmi a aké sú rozdiely medzi typmi agentov Microsoft. | Vyberte, či vaša ukážka potrebuje agenta v rámci procesu, uloženého promptového agenta, behové prostredie harness vo verzii preview alebo hostovaného agenta. |
| [03 – Návrhové vzory agentov](./03-agentic-design-patterns/README.md) | Bežné vzory na navrhovanie správania agentov. | Pred písaním kódu načrtnite postup používateľa. |
| [04 – Používanie nástrojov](./04-tool-use/README.md) | Ako agenti volajú nástroje na získanie údajov alebo vykonanie akcie. | Definujte jeden nástroj, ktorý by agent vo vašej ukážke potreboval. |
| [05 – Agentový RAG](./05-agentic-rag/README.md) | Ako vyhľadávanie podkladov umožňuje agentom opierať odpovede o dokumenty alebo údaje. | Rozhodnite, v akom zdroji znalostí má vaša ukážka vyhľadávať. |
| [06 – Dôveryhodní agenti](./06-building-trustworthy-agents/README.md) | Ako pridať bezpečnostné opatrenia, dohľad a bezpečnejšie správanie. | Pridajte jedno pravidlo určujúce, kedy sa má agent najprv opýtať používateľa. |
| [07 – Návrh plánovania](./07-planning-design/README.md) | Ako agenti rozdeľujú väčšie ciele na menšie kroky. | Napíšte trojkrokový plán pre požiadavku vo vašej ukážke. |
| [08 – Návrh systémov viacerých agentov](./08-multi-agent/README.md) | Ako sekvenčné závislosti a súbežné rozvetvenie/zlúčenie pracovných postupov koordinujú špecializovaných agentov. | Rozhodnite, či môžu agenti pracovať nezávisle alebo či jeden musí dostať výstup druhého. |
| [09 – Metakognícia](./09-metacognition/README.md) | Ako môžu agenti kontrolovať a zlepšovať vlastné výstupy. | Pridajte záverečnú sebakontrolu pred odpoveďou agenta. |
| [10 – AI agenti v produkcii](./10-ai-agents-production/README.md) | Čo sa zmení, keď agent prejde z ukážky do produkcie. | Uveďte, čo by ste monitorovali: kvalitu, náklady, latenciu a zlyhania. |
| [11 – Agentové protokoly](./11-agentic-protocols/README.md) | Ako MCP, A2A a NLWeb prepájajú agentov s nástrojmi, údajmi a ďalšími agentmi. Príklady MCP používajú aktuálne Python SDK verzie 2.x; pracovný postup v notebooku prebieha v rámci procesu a závislosti pre vzdialené A2A sú voliteľné. | Určite, kde by štandardný protokol mohol zjednodušiť integráciu, a rozlíšte lokálnu spoluprácu od vzdialenej komunikácie cez A2A. |
| [12 – Kontextové inžinierstvo](./12-context-engineering/README.md) | Ako vyberať, skracovať, izolovať a spravovať kontext. | Rozhodnite, čo patrí do promptu a čo má zostať mimo neho. |
| [13 – Pamäť agenta](./13-agent-memory/README.md) | Ako si agenti môžu ukladať užitočné informácie medzi interakciami. | Vyberte jednu bezpečnú preferenciu, ktorú by si vaša ukážka mohla zapamätať. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Stavebné prvky frameworku pre agentov a pracovné postupy a hostovanie agentov LangChain/LangGraph v Microsoft Foundry. | Priraďte kroky svojej ukážky ku konceptom frameworku. |
| [15 – Agenti používajúci počítač](./15-browser-use/README.md) | Ako môžu agenti pracovať s prehliadačom alebo používateľským rozhraním vrátane príkladov z praxe, ako je Microsoft Project Opal. | Vyberte jednu úlohu v prehliadači, ktorá by mala aj naďalej vyžadovať potvrdenie používateľa. |
| [16 – Nasadzovanie škálovateľných agentov](./16-deploying-scalable-agents/README.md) | Ako prejsť od prototypu agenta k škálovateľnému a pozorovateľnému produkčnému nasadeniu v Microsoft Foundry (hostovaní agenti, smerovanie modelov, ukladanie do vyrovnávacej pamäte, hodnotiace brány, základné overovacie testy). | Uveďte produkčné oblasti, ktoré vaša ukážka ešte musí riešiť: hostovanie, smerovanie, náklady a hodnotenie. |
| [17 – Vytváranie lokálnych AI agentov](./17-creating-local-ai-agents/README.md) | Ako vytvoriť primárne lokálnych agentov, ktorí bežia úplne na vašom počítači pomocou Foundry Local a Qwen (lokálne nástroje, lokálny RAG, lokálne MCP). | Rozhodnite, ktoré časti vašej ukážky majú zostať súkromné a bežať lokálne. |
| [18 – Zabezpečenie AI agentov](./18-securing-ai-agents/README.md) | Ako dosiahnuť, aby boli akcie agentov lepšie auditovateľné a aby bolo možné odhaliť neoprávnené zásahy. | Rozhodnite, ktoré akcie vo vašej ukážke sa majú zaznamenávať alebo potvrdiť záznamom. |

## Overovanie nasadených agentov základnými testami

Keď nasadíte agenta (lekcia 16), **základný overovací test** je najlacnejšou prvou
kontrolou toho, či nasadenie skutočne odpovedá. Tento repozitár obsahuje pripravené
katalógy v priečinku [tests/](./tests/README.md) pre agentov, ktorých možno nasadiť v lekciách
01, 04, 05 a 16, prepojené s GitHub Action
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) .
Po nasadení agenta danej lekcie ich spustite na karte **Actions** .
Základné overovacie testy sú prvou kontrolnou bránou — offline a online hodnotenie (lekcie 10 a 16)
vám povedia, aký *dobrý* agent je.

## Kľúčové myšlienky zrozumiteľné pre začiatočníkov

### Nástroje

Nástroj je niečo, čo môže agent zavolať na vykonanie práce mimo modelu. Dobrý nástroj
má jasný názov, úzko vymedzenú úlohu, typované vstupy, predvídateľný výstup a bezpečný spôsob
spracovania zlyhania.

V ukážke agenta pomáhajúceho s kurzom môže byť nástrojom napríklad:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG a znalosti

RAG pomáha agentovi odpovedať na základe zdrojových materiálov namiesto hádania. V tomto
kurze môžu byť zdrojovými materiálmi súbory README lekcií, príklady kódu alebo externé
zdroje, na ktoré lekcie odkazujú.

RAG používajte, keď má byť odpoveď založená na dokumentoch, údajoch alebo aktuálnych
súboroch projektu.

### Plánovanie

Plánovanie je užitočné, keď požiadavka zahŕňa viac ako jeden krok. Plány udržiavajte krátke a
dostatočne viditeľné, aby ich vývojár alebo používateľ mohol skontrolovať.

Plán ukážky môže vyzerať takto:

1. Nájsť lekcie súvisiace s používaním nástrojov.
2. Zhrnúť najrelevantnejšie lekcie.
3. Odporučiť jednu praktickú úlohu.

### Kontext

Kontext je to, čo model práve vidí. Príliš málo kontextu môže spôsobiť, že agent
prehliadne dôležité detaily. Príliš veľa kontextu môže agenta spomaliť, zvýšiť náklady
alebo ho ľahšie zmiasť.

Dobré kontextové inžinierstvo znamená vybrať správne informácie pre ďalšie
volanie modelu.

### Pamäť

Pamäť sú informácie uložené na neskôr. Neukladajte všetko. Informácie ukladajte
iba vtedy, keď sú užitočné, bezpečné a dajú sa ľahko aktualizovať alebo odstrániť.

Užitočné môže byť napríklad zapamätať si, že „študujúci uprednostňuje príklady v jazyku Python“.
Zapamätanie citlivých osobných údajov zvyčajne nie je.

### Vyhodnocovanie a pozorovateľnosť

Vyhodnocovanie sa pýta: urobil agent správnu vec?

Pozorovateľnosť sa pýta: môžeme vidieť, ako sa to stalo?

Pri agentoch v produkcii sledujte volania modelu, volania nástrojov, získaný kontext,
latenciu, náklady, zlyhania a spätnú väzbu od používateľov.

### Dôvera a bezpečnosť

Dôveryhodní agenti potrebujú viac než len užitočný prompt. Používajte nástroje s minimálnymi oprávneniami,
ľudské schválenie pri činnostiach s veľkým dosahom, podľa potreby redakciu údajov a protokoly alebo
potvrdenia o činnostiach, ktoré je potrebné auditovať.

## 15-minútová rutina na zopakovanie

Po každej lekcii použite túto rutinu:

1. **Zhrňte lekciu jednou vetou.**
2. **Pomenujte novú schopnosť agenta.** Napríklad: používanie nástrojov, vyhľadávanie,
   plánovanie, pamäť, pozorovateľnosť alebo bezpečnosť.
3. **Pridajte ju do ukážky pomocníka kurzu.** Čo sa teraz zmení v ukážke?
4. **Nájdite riziko.** Čo by sa mohlo pokaziť, ak by sa táto schopnosť zneužila?
5. **Vymyslite jednu testovaciu otázku.** Ako by ste overili, že sa agent správa správne?

## Rýchle sebahodnotenie

Skôr než budete pokračovať, skúste odpovedať na tieto otázky:

1. Čo dokáže agent, čo bežný chatbot nedokáže sám?
2. Aký nástroj by váš agent potreboval ako prvý a prečo?
3. Aký zdroj znalostí by mal byť základom odpovede agenta?
4. Aký kontext by mal byť zahrnutý do nasledujúceho volania modelu?
5. Čo by si mal agent zapamätať a čo by sa mal vyhnúť ukladať?
6. Kedy by mal agent požiadať o ľudské schválenie?
7. Aké protokoly, záznamy priebehu alebo potvrdenia by vám neskôr pomohli ladiť agenta alebo vykonať jeho audit?

## Navrhované záverečné cvičenie

Na konci kurzu vytvorte malého agenta, ktorý pomáha študentovi orientovať sa v tomto
repozitári.

Minimálna verzia:

- Prijme od používateľa tému.
- Nájde najrelevantnejšie lekcie.
- Zhrnie, čo si prečítať ako prvé.
- Navrhne jednu praktickú úlohu.
- Ukáže, ktoré súbory lekcií alebo odkazy použil.

Rozšírená verzia:

- Zapamätá si preferovaný programovací jazyk študenta.
- Pred odpoveďou použije jednoduchý plán.
- Pred záverečnou odpoveďou pridá krok sebahodnotenia.
- Zaznamenáva volania nástrojov a získané zdroje.
- Pred spustením úloh automatizácie prehliadača alebo používateľského rozhrania požiada o potvrdenie.

Získate tak malý, ale realistický spôsob, ako si v jednom projekte precvičiť nástroje, RAG, plánovanie,
kontext, pamäť, pozorovateľnosť a dôveru.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->