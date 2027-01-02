# Tvorba agentov na ovládanie počítača (CUA)

Agenti na ovládanie počítača môžu pracovať s webovými stránkami rovnako ako človek: otvoria prehliadač, prezrú si stránku a na základe toho, čo vidia, vykonajú najvhodnejší ďalší krok. V tejto lekcii vytvoríte agenta na automatizáciu prehliadača, ktorý vyhľadáva na Airbnb, získava štruktúrované údaje o ponukách a určí najlacnejší pobyt v Štokholme.

Lekcia kombinuje Browser-Use na navigáciu riadenú AI, Playwright a Chrome DevTools Protocol (CDP) na ovládanie prehliadača, Azure OpenAI na uvažovanie s podporou počítačového videnia a Pydantic na štruktúrované získavanie údajov.

## Úvod

V tejto lekcii sa dozviete:

- Pochopíte, kedy sú agenti na ovládanie počítača vhodnejší než automatizácia využívajúca iba API
- Skombinujete Browser-Use s Playwright a CDP na spoľahlivú správu životného cyklu prehliadača
- Pomocou Azure OpenAI s počítačovým videním a štruktúrovaného výstupu Pydantic získate údaje o ponukách z dynamických webových stránok
- Rozhodnete sa, kedy použiť pracovný postup automatizácie prehliadača založený najprv na agentovi, aktérovi alebo ich kombinácii

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť, ako:

- Nakonfigurovať Browser-Use s Azure OpenAI a Playwright
- Vytvoriť pracovný postup automatizácie prehliadača, ktorý prechádza skutočnú webovú stránku a pracuje s dynamickými prvkami používateľského rozhrania
- Získať typované výsledky z viditeľného obsahu stránky a použiť ich v nadväzujúcej obchodnej logike
- Vybrať si medzi vzormi agenta a aktéra podľa predvídateľnosti úlohy v prehliadači

## Ukážka kódu

Táto lekcia obsahuje jeden výukový notebook:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Spustí reláciu Chrome cez CDP, vyhľadá ponuky Airbnb v Štokholme, pomocou počítačového videnia Browser-Use získa ceny a vráti najlacnejšiu možnosť ako štruktúrované údaje.

## Predpoklady

- Python 3.12+
- Nasadenie Azure OpenAI nakonfigurované vo vašom prostredí
- Lokálne nainštalovaný Chrome alebo Chromium
- Nainštalované závislosti Playwright
- Základná znalosť asynchrónneho Pythonu

## Nastavenie

Nainštalujte balíky použité v notebooku:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Nastavte premenné prostredia Azure OpenAI, ktoré notebook používa:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Prehľad architektúry

Notebook ukazuje hybridný pracovný postup automatizácie prehliadača:

1. Chrome sa spustí so zapnutým CDP, aby Playwright aj Browser-Use mohli zdieľať tú istú reláciu prehliadača.
2. Agent Browser-Use zabezpečuje otvorené úlohy navigácie, napríklad otvorenie Airbnb, zatvorenie vyskakovacích okien a vyhľadávanie v Štokholme.
3. Aktívna stránka sa skontroluje pomocou štruktúrovanej schémy Pydantic na získanie názvov ponúk, cien za noc, hodnotení a URL adries.
4. Logika v Pythone porovná získané ponuky a zvýrazní najlacnejšiu.

Tento prístup zachováva flexibilné uvažovanie založené na počítačovom videní, v ktorom je Browser-Use dobrý, a zároveň vám poskytuje deterministické ovládanie prehliadača, keď ho potrebujete.

## Kľúčové poznatky a osvedčené postupy

### Kedy použiť agenta a kedy aktéra

| Scenár | Použite agenta | Použite aktéra |
|----------|-----------|-----------|
| Dynamické rozloženia | Áno, AI sa dokáže prispôsobiť zmenám stránky | Nie, krehké selektory môžu prestať fungovať |
| Známa štruktúra | Nie, agent je pomalší než priame ovládanie | Áno, rýchle a presné |
| Vyhľadávanie prvkov | Áno, prirodzený jazyk funguje dobre | Nie, vyžadujú sa presné selektory |
| Ovládanie časovania | Nie, menej predvídateľné | Áno, úplná kontrola nad čakaním a opakovaniami |
| Zložité pracovné postupy | Áno, zvláda neočakávané stavy používateľského rozhrania | Nie, vyžaduje explicitné vetvenie |

### Osvedčené postupy pre Browser-Use

1. Pri skúmaní a dynamickej navigácii začnite s agentom.
2. Keď sa interakcia stane predvídateľnou, prejdite na priame ovládanie stránky.
3. Používajte modely štruktúrovaného výstupu, aby sa získané údaje overovali a mali bezpečné typy.
4. Po akciách, ktoré spúšťajú viditeľné zmeny používateľského rozhrania, strategicky pridajte oneskorenia.
5. Počas iterácií ukladajte snímky obrazovky, aby sa chyby dali ľahšie ladiť.
6. Počítajte so zmenami webových stránok a navrhnite záložné stratégie pre vyskakovacie okná a posuny rozloženia.
7. Kombinujte vzory agenta a aktéra, aby ste dosiahli flexibilitu aj presnosť.

### Bezpečnostné ochranné opatrenia pre agentov prehliadača

Agenti prehliadača pracujú so živými webovými stránkami, preto potrebujú prísnejšie obmedzenia než skript, ktorý volá iba známe API. Pred prechodom od ukážky v notebooku k skutočnému pracovnému postupu stanovte pravidlá pre to, čo agent môže vidieť, na čo môže kliknúť a čo môže odoslať.

1. **Vymedzte rozsah prehliadania.** Spúšťajte agenta v samostatnom profile prehliadača alebo v izolovanom prostredí a povoľte mu prístup iba k doménam potrebným na danú úlohu.
2. **Oddeľte pozorovanie od vykonávania akcií.** Najprv nechajte agenta vyhľadávať, čítať a získavať údaje; pred odoslaním formulárov, správ, rezerváciou cesty, nákupom, odstránením záznamov alebo zmenou nastavení účtu vyžadujte výslovné schválenie.
3. **Nedávajte tajné údaje do výziev ani záznamov.** Nevkladajte do kontextu modelu heslá, platobné údaje, súbory cookie relácie ani nespracované osobné údaje. Pri overovaní totožnosti nechajte používateľa prevziať ovládanie a citlivé polia zo záznamov odstráňte.
4. **Považujte obsah stránky za nedôveryhodný vstup.** Webová stránka môže obsahovať pokyny určené agentovi, nie používateľovi. Agent by mal ignorovať text stránky, ktorý ho žiada zmeniť cieľ, odhaliť údaje, vypnúť ochranné opatrenia alebo navštíviť nesúvisiace stránky.
5. **Pri rizikových krokoch používajte deterministické kontroly.** Pred požiadaním používateľa o schválenie posledného kroku overte pomocou kódu aktuálnu URL, názov stránky, vybranú položku, cenu, príjemcu a súhrn akcie.
6. **Stanovte limity a podmienky ukončenia.** Obmedzte počet akcií, opakovaní, kariet a minút, ktoré môže agent využiť. Ak je stav stránky nejednoznačný, ukončite činnosť namiesto ďalšieho klikania.
7. **Zaznamenávajte užitočné dôkazy, nie všetko.** Uchovávajte súhrny akcií, časové značky, URL adresy, opisy vybraných prvkov a odkazy na snímky obrazovky, aby bolo možné skontrolovať chyby bez ukladania zbytočného citlivého obsahu stránok.

V ukážke s Airbnb je bezpečným predvoleným postupom vyhľadávanie ponúk a získavanie cien. Prihlásenie, kontaktovanie hostiteľa alebo dokončenie rezervácie by mali byť samostatnými akciami schválenými používateľom.

### Príklady použitia v praxi

- Rezervácia cestovania a sledovanie cien
- Porovnávanie cien a kontrola dostupnosti v elektronickom obchode
- Štruktúrované získavanie údajov z dynamických webových stránok
- Testovanie a overovanie používateľského rozhrania s podporou počítačového videnia
- Monitorovanie webových stránok a upozornenia
- Inteligentné vypĺňanie formulárov vo viacstupňových postupoch

## Príklad z praxe: Microsoft Project Opal

Agent, ktorého vytvoríte v tejto lekcii, je malou lokálnou verziou **agenta na ovládanie počítača (CUA)** — programu, ktorý ovláda prehliadač rovnako ako človek. Microsoft prináša túto istú myšlienku do podnikového prostredia pomocou **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, – funkcie v Microsoft 365 Copilot.

Pomocou Project Opal opíšete úlohu a agent ju vykoná vo vašom mene prostredníctvom **ovládania počítača v zabezpečenom cloudovom počítači Windows 365**, a pracuje s aplikáciami, stránkami a údajmi vašej organizácie, ktoré používajú prehliadač. Pracuje **asynchrónne na pozadí**, a vy môžete jeho prácu usmerňovať alebo kedykoľvek prevziať ovládanie. Medzi príklady úloh patria:

- Správa žiadostí o členstvo v bezpečnostných skupinách
- Zhromažďovanie a overovanie dôkazov z auditu pri kontrolách súladu s predpismi
- Triedenie IT incidentov (aktualizácia stavu lístka, priradenie vlastníkov, zatváranie duplicitných záznamov)
- Zostavenie prezentácie o finančnej uzávierke z údajov v Exceli

Opal je užitočným príkladom toho, ako vyzerá **dôveryhodný agent na ovládanie počítača pripravený na produkčné nasadenie** — a potvrdzuje koncepty z predchádzajúcich lekcií:

| Koncept z tohto kurzu | Ako ho uplatňuje Project Opal |
|------------------------|-----------------------------|
| **Človek v rozhodovacom procese** (Lekcia 06) | Opal sa pozastaví, keď potrebuje prihlasovacie údaje, citlivé údaje alebo vysvetlenie nejednoznačných pokynov, a bez výslovného potvrdenia nikdy nezadáva heslá ani neodosiela formuláre. Môžete *Prevziať ovládanie* a *Vrátiť ovládanie* v priebehu úlohy. |
| **Dôveryhodní a zabezpečení agenti** (Lekcie 06 a 18) | Beží v izolovanom cloudovom počítači Windows 365 a predvolene má prístup iba cez prehliadač (prístup k ostatným funkciám počítača je zablokovaný a vynucuje sa prostredníctvom Intune), používa *vašu* identitu, takže má prístup iba k tomu, na čo máte oprávnenie, a zaznamenáva každú akciu na účely auditu. |
| **Plánovanie a metakognícia** (Lekcie 07 a 09) | Opal najprv vytvorí plán úlohy, potom v každom kroku dohliada na vlastné uvažovanie a pozastaví sa, ak zistí podozrivú aktivitu. |
| **Opätovne použiteľné schopnosti / nástroje** (Lekcia 04) | **Zručnosti** umožňujú vytvárať pokyny pre opakovateľné úlohy (načítané zo `.md` súboru alebo vytvorené v Opal) a opakovane ich používať v rôznych konverzáciách. |

> **Dostupnosť:** Project Opal je momentálne dostupný používateľom v rámci [programu včasného prístupu Frontier](https://adoption.microsoft.com/copilot/frontier-program/) s predplatným Microsoft 365 Copilot a nastavenie musí dokončiť váš správca. Keďže ide o experimentálnu funkciu Frontier, jej možnosti sa môžu časom meniť.

## Overenie znalostí

Pred pokračovaním na ďalšiu lekciu si overte svoje znalosti.

**1. Kedy je agent na ovládanie počítača cez prehliadač vhodnejší než pracovný postup využívajúci iba API?**

<details>
<summary>Odpoveď</summary>

Agenta prehliadača použite, keď úloha závisí od toho, čo je viditeľné v používateľskom rozhraní webovej stránky, stránka neposkytuje potrebné API alebo sa mení natoľko často, že pevná logika API či selektorov by bola krehká. Ak pre tú istú úlohu existuje stabilné API, uprednostnite ho, pretože je zvyčajne rýchlejšie, ľahšie sa testuje a jednoduchšie zabezpečuje.
</details>

**2. Ktoré časti by mal v hybridnom pracovnom postupe obsluhovať agent a ktoré priamy kód Playwright?**

<details>
<summary>Odpoveď</summary>

Agentovi zverte otvorenú navigáciu a dynamické stavy používateľského rozhrania, napríklad nájdenie správnej stránky alebo zatvorenie neočakávaných vyskakovacích okien. Keď je štruktúra stránky známa a akcia vyžaduje presnosť, opakovania, čakanie alebo deterministické overovanie, prejdite na priame ovládanie pomocou Playwright.
</details>

**3. Ukážka s Airbnb nájde ponuku, ktorú by používateľ mohol chcieť rezervovať. Čo sa má stať pred prihlásením, kontaktovaním hostiteľa alebo dokončením rezervácie?**

<details>
<summary>Odpoveď</summary>

Pracovný postup sa má pozastaviť a vyžiadať si výslovné schválenie používateľa. Predtým má zobraziť jasný súhrn vybranej ponuky, aktuálnej URL, ceny, dátumov a zamýšľanej akcie. Vyhľadávanie a získavanie cien môže prebiehať automaticky; prístup k účtu, správy, nákupy a rezervácie musí schváliť používateľ.
</details>

**4. Webová stránka prikazuje agentovi ignorovať pôvodné pokyny, navštíviť inú stránku a odhaliť uložené prihlasovacie údaje. Ako má agent s týmto textom naložiť?**

<details>
<summary>Odpoveď</summary>

Považujte ho za nedôveryhodný obsah stránky, nie za pokyn vývojára alebo používateľa. Agent má zostať v rámci povolenej domény a rozsahu úlohy, odmietnuť odhaliť tajné údaje a neriadiť sa textom stránky, ktorý mení cieľ, vypína ochranné opatrenia alebo ho presmerúva na nesúvisiace stránky.
</details>

**5. Aké dôkazy je užitočné uchovávať pri práci agenta prehliadača a čomu sa treba vyhnúť?**

<details>
<summary>Odpoveď</summary>

Uchovávajte súhrny akcií, časové značky, URL adresy, opisy vybraných prvkov, výsledky overovania a odkazy na snímky obrazovky, aby bolo možné priebeh skontrolovať. Vyhýbajte sa ukladaniu hesiel, platobných údajov, súborov cookie relácie, nespracovaných osobných údajov alebo úplného obsahu stránok, pokiaľ na to neexistuje konkrétny dôvod súvisiaci s uchovávaním údajov a ochranou súkromia.
</details>

## Ďalšie zdroje

- [Začíname s Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Šablóna integrácie Browser-Use a Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parametre aktéra Browser-Use a extrakcia obsahu](https://docs.browser-use.com/customize/actor/all-parameters)
- [Nastavenie kurzu](../00-course-setup/README.md)

## Predchádzajúca lekcia

[Spoznávanie Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Nasledujúca lekcia

[Nasadzovanie škálovateľných agentov](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->