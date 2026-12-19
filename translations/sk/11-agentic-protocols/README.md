# Používanie agentických protokolov (MCP, A2A a NLWeb)

[![Agentické protokoly](../../../translated_images/sk/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknutím na obrázok vyššie zobrazíte video tejto lekcie)_

S rastúcim využívaním agentov umelej inteligencie rastie aj potreba protokolov, ktoré zabezpečia štandardizáciu, bezpečnosť a podporu otvorených inovácií. V tejto lekcii sa budeme venovať 3 protokolom, ktoré sa snažia túto potrebu naplniť – Model Context Protocol (MCP), Agent to Agent (A2A) a Natural Language Web (NLWeb).

## Úvod

V tejto lekcii sa budeme venovať:

• Ako **MCP** umožňuje agentom umelej inteligencie pristupovať k externým nástrojom a údajom na plnenie úloh používateľov.

• Ako **A2A** umožňuje komunikáciu a spoluprácu medzi rôznymi agentmi umelej inteligencie.

• Ako **NLWeb** prináša rozhrania v prirodzenom jazyku na ľubovoľné webové sídlo a umožňuje agentom umelej inteligencie objavovať obsah a pracovať s ním.

## Ciele vzdelávania

• **Určiť** základný účel a výhody MCP, A2A a NLWeb v kontexte agentov umelej inteligencie.

• **Vysvetliť** ako jednotlivé protokoly umožňujú komunikáciu a interakciu medzi LLM, nástrojmi a ďalšími agentmi.

• **Rozpoznať** osobitné úlohy jednotlivých protokolov pri vytváraní komplexných agentických systémov.

## Model Context Protocol

Protokol **Model Context Protocol (MCP)** je otvorený štandard, ktorý poskytuje štandardizovaný spôsob, ako aplikáciám umožniť poskytovať kontext a nástroje pre LLM. Funguje ako „univerzálny adaptér“ na rôzne zdroje údajov a nástroje, ku ktorým sa agenti umelej inteligencie môžu pripájať jednotným spôsobom.

Pozrime sa na súčasti MCP, jeho výhody v porovnaní s priamym používaním API a na príklad toho, ako by agenti umelej inteligencie mohli používať server MCP.

### Základné súčasti MCP

MCP funguje na základe **architektúry klient-server** a jeho základnými súčasťami sú:

• **Hostitelia** sú aplikácie LLM (napríklad editor kódu, ako je VSCode,) ktoré nadväzujú spojenie so serverom MCP.

• **Klienti** sú súčasti hostiteľskej aplikácie, ktoré udržiavajú spojenia typu jeden k jednému so servermi.

• **Servery** sú ľahké programy, ktoré sprístupňujú konkrétne funkcie.

Protokol obsahuje tri základné primitívy, ktoré predstavujú funkcie servera MCP:

• **Nástroje**: Ide o samostatné akcie alebo funkcie, ktoré môže agent umelej inteligencie zavolať na vykonanie určitej činnosti. Napríklad meteorologická služba môže sprístupniť nástroj „získať počasie“ a server elektronického obchodu nástroj „kúpiť produkt“. Servery MCP vo svojom zozname funkcií uvádzajú názov, opis a vstupnú/a výstupnú schému každého nástroja.

• **Zdroje**: Ide o údaje alebo dokumenty určené iba na čítanie, ktoré môže server MCP poskytovať a klienti si ich môžu na požiadanie načítať. Príkladmi sú obsah súborov, záznamy v databáze alebo súbory denníka. Zdroje môžu byť textové, (napríklad kód alebo JSON,) alebo binárne, (napríklad obrázky alebo súbory PDF.).

• **Výzvy**: Ide o vopred definované šablóny s navrhovanými výzvami, ktoré umožňujú vytvárať zložitejšie pracovné postupy.

### Výhody MCP

MCP prináša agentom umelej inteligencie významné výhody:

• **Dynamické vyhľadávanie nástrojov**: Agenti môžu dynamicky získavať zoznam dostupných nástrojov zo servera spolu s opismi ich funkcií. To sa líši od tradičných API, pri ktorých integrácie často vyžadujú statické naprogramovanie, takže každá zmena API si vyžaduje aktualizáciu kódu. MCP ponúka prístup „integrujte raz“, ktorý prináša väčšiu prispôsobivosť.

• **Interoperabilita medzi LLM**: MCP funguje s rôznymi LLM, takže možno flexibilne meniť základné modely a vyhodnocovať, ktoré dosahujú lepší výkon.

• **Štandardizované zabezpečenie**: MCP obsahuje štandardnú metódu overovania, ktorá uľahčuje rozširovanie prístupu o ďalšie servery MCP. Je to jednoduchšie než spravovať rôzne kľúče a spôsoby overovania pre rôzne tradičné API.

### Príklad MCP

![Diagram MCP](../../../translated_images/sk/mcp-diagram.e4ca1cbd551444a1.webp)

Predstavte si, že používateľ si chce rezervovať let pomocou asistenta umelej inteligencie využívajúceho MCP.

1. **Pripojenie**: Asistent umelej inteligencie (klient MCP) sa pripojí k serveru MCP, ktorý poskytuje letecká spoločnosť.

2. **Vyhľadanie nástrojov**: Klient sa opýta servera MCP leteckej spoločnosti: „Aké nástroje máte k dispozícii?“ Server odpovie nástrojmi, ako sú „vyhľadať lety“ a „rezervovať lety“.

3. **Vyvolanie nástroja**: Potom požiadate asistenta umelej inteligencie: „Vyhľadaj mi let z Portlandu do Honolulu.“ Asistent pomocou svojho LLM zistí, že musí zavolať nástroj „vyhľadať lety“, a serveru MCP odošle príslušné parametre (miesto odletu a cieľ) .

4. **Vykonanie a odpoveď**: Server MCP, ktorý funguje ako obalová vrstva, vykoná skutočné volanie interného rezervačného rozhrania API leteckej spoločnosti. Potom prijme informácie o lete (napríklad údaje JSON,) a odošle ich späť asistentovi umelej inteligencie.

5. **Ďalšia interakcia**: Asistent umelej inteligencie zobrazí možnosti letov. Keď si jeden vyberiete, asistent môže na tom istom serveri MCP zavolať nástroj „rezervovať let“ a dokončiť rezerváciu.

## Protokol Agent to Agent (A2A)

Zatiaľ čo MCP sa zameriava na pripájanie LLM k nástrojom, protokol **Agent to Agent (A2A) ide ešte o krok ďalej tým, že** umožňuje komunikáciu a spoluprácu medzi rôznymi agentmi umelej inteligencie. A2A prepája agentov umelej inteligencie naprieč rôznymi organizáciami, prostrediami a technologickými platformami, aby mohli plniť spoločnú úlohu.

Pozrieme sa na súčasti a výhody A2A, ako aj na príklad jeho využitia v našej cestovnej aplikácii.

Zápisník [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) vymieňa správy medzi agentmi v jednom procese Pythonu. Používa [štandardné nastavenie kurzu](../00-course-setup/README.md), nie klienta ani server A2A.

Ak sa chcete namiesto toho pripojiť k vzdialenému agentovi A2A, nainštalujte si [voliteľné požiadavky A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) v tom istom prostredí. V koreňovom adresári úložiska spustite `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Tým sa nainštaluje ukážkový adaptér od spoločnosti Microsoft `agent-framework-a2a` a kompatibilná `a2a-sdk` knižnica protokolu. Pozrite si [časť Pripojenie k agentovi A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) s príkladom klienta.

### Základné súčasti A2A

A2A sa zameriava na umožnenie komunikácie medzi agentmi a ich spolupráce pri plnení čiastkovej úlohy používateľa. Každá súčasť protokolu k tomu prispieva:

#### Karta agenta

Podobne ako server MCP poskytuje zoznam nástrojov, karta agenta obsahuje:
- Názov agenta.
- Všeobecný **opis úloh,** ktoré plní.
- Zoznam konkrétnych **zručností** s opismi, ktoré pomáhajú ostatným agentom (alebo dokonca ľudským používateľom) pochopiť, kedy a prečo by chceli daného agenta zavolať.
- Aktuálnu **URL koncového bodu** agenta
- Verziu **a** funkcie **agenta, napríklad streamované odpovede a nabíjacie oznámenia.** agenta, napríklad streamované odpovede a nabíjacie oznámenia.

#### Vykonávateľ agenta

Vykonávateľ agenta zodpovedá za **odovzdanie kontextu používateľského chatu vzdialenému agentovi;**, vzdialený agent ho potrebuje na pochopenie úlohy, ktorú treba splniť. Na serveri A2A agent používa vlastný veľký jazykový model (LLM,) aby spracoval prichádzajúce požiadavky a plnil úlohy pomocou vlastných interných nástrojov.

#### Artefakt

Po dokončení požadovanej úlohy vzdialeným agentom sa vytvorí artefakt predstavujúci výsledok jeho práce. Artefakt **obsahuje výsledok práce agenta,**, jej **opis**, a **textový kontext,** ktoré sa odosielajú prostredníctvom protokolu. Po odoslaní artefaktu sa spojenie so vzdialeným agentom ukončí, kým ho nebude treba znova.

#### Front udalostí

Táto súčasť slúži na **spracovanie aktualizácií a odovzdávanie správ.**. V produkčných agentických systémoch je obzvlášť dôležitá, aby sa spojenie medzi agentmi neukončilo pred dokončením úlohy, najmä ak jej splnenie môže trvať dlhšie.

### Výhody A2A

• **Rozšírená spolupráca**: Umožňuje agentom od rôznych dodávateľov a platforiem vzájomne komunikovať, zdieľať kontext a spolupracovať, čím uľahčuje bezproblémovú automatizáciu naprieč systémami, ktoré boli tradične oddelené.

• **Flexibilita pri výbere modelu**: Každý agent A2A si môže sám zvoliť LLM, ktorý bude používať na spracovanie požiadaviek, čo umožňuje optimalizovať alebo doladiť modely pre jednotlivých agentov. To sa líši od použitia jediného pripojenia k LLM v niektorých scenároch MCP.

• **Zabudované overovanie**: Overovanie je integrované priamo do protokolu A2A a poskytuje robustný bezpečnostný rámec pre interakcie medzi agentmi.

### Príklad A2A

![Diagram A2A](../../../translated_images/sk/A2A-Diagram.8666928d648acc26.webp)

Rozšírme náš scenár rezervácie cesty, tentoraz však s použitím A2A.

1. **Požiadavka používateľa pre viacerých agentov**: Používateľ komunikuje s klientom A2A „Cestovný agent“,/napríklad tak, že povie: „Rezervuj mi na budúci týždeň celý výlet do Honolulu vrátane letov, hotela a prenájmu auta.“

2. **Koordinácia cestovným agentom**: Cestovný agent prijme túto zložitú požiadavku. Pomocou svojho LLM ju analyzuje a určí, že musí komunikovať s ďalšími špecializovanými agentmi.

3. **Komunikácia medzi agentmi**: Cestovný agent potom pomocou protokolu A2A nadviaže spojenie s nadväzujúcimi agentmi, napríklad s agentom leteckej spoločnosti, hotelovým agentom a agentom autopožičovne, ktorých vytvorili rôzne spoločnosti.

4. **Vykonanie delegovaných úloh**: Cestovný agent odošle týmto špecializovaným agentom konkrétne úlohy, (napríklad „Nájdi lety do Honolulu“, „Rezervuj hotel“ a „Prenajmi auto“,). Každý z týchto špecializovaných agentov používa vlastný LLM a vlastné nástroje, (ktorými môžu byť aj servery MCP,)a vykoná svoju konkrétnu časť rezervácie.

5. **Súhrnná odpoveď**: Keď všetci nadväzujúci agenti dokončia svoje úlohy, cestovný agent zhromaždí výsledky, (teda podrobnosti o letoch, potvrdenie hotela a rezerváciu auta,) a odošle používateľovi súhrnnú odpoveď v štýle konverzácie.

## Web v prirodzenom jazyku (NLWeb)

Webové sídla sú už dlho hlavným spôsobom, ktorým používatelia pristupujú k informáciám a údajom na internete.

Pozrime sa na jednotlivé súčasti NLWeb, jeho výhody a príklad fungovania NLWeb v našej cestovnej aplikácii.

### Súčasti NLWeb

- **Aplikácia NLWeb (Základný kód služby)**: Systém, ktorý spracúva otázky v prirodzenom jazyku. Prepája rôzne časti platformy a vytvára odpovede. Môžete si ho predstaviť ako **motor, ktorý poháňa funkcie prirodzeného jazyka** na webovom sídle.

- **Protokol NLWeb**: Ide o **základnú sústavu pravidiel pre interakciu v prirodzenom jazyku** s webovým sídlom. Odpovede odosiela vo formáte JSON, (často s použitím Schema.org.)Jeho cieľom je vytvoriť jednoduchý základ pre „web umelej inteligencie“, podobne ako HTML umožnilo zdieľať dokumenty online.

- **Server MCP (Koncový bod Model Context Protocol)**: Každá konfigurácia NLWeb funguje aj ako **server MCP.**. To znamená, že dokáže **zdieľať nástroje, (napríklad metódu „ask“,) a údaje** s ďalšími systémami umelej inteligencie. V praxi to umožňuje agentom umelej inteligencie využívať obsah a funkcie webového sídla, vďaka čomu sa môže stať súčasťou širšieho „ekosystému agentov“.

- **Modely vkladania**: Tieto modely sa používajú na **prevod obsahu webového sídla na číselné reprezentácie nazývané vektory** ((vloženia).)Tieto vektory zachytávajú význam tak, aby ich počítače mohli porovnávať a vyhľadávať. Ukladajú sa do osobitnej databázy a používatelia si môžu vybrať, ktorý model vkladania chcú používať.

- **Vektorová databáza (Mechanizmus vyhľadávania)**: Táto databáza **ukladá vloženia obsahu webového sídla.**. Keď niekto položí otázku, NLWeb vo vektorovej databáze rýchlo vyhľadá najrelevantnejšie informácie. Zobrazí rýchly zoznam možných odpovedí zoradených podľa podobnosti. NLWeb funguje s rôznymi systémami vektorového úložiska, ako sú Qdrant, Snowflake, Milvus, Azure AI Search a Elasticsearch.

### NLWeb v praxi

![NLWeb](../../../translated_images/sk/nlweb-diagram.c1e2390b310e5fe4.webp)

Predstavte si znova naše webové sídlo na rezerváciu ciest, tentoraz však s podporou NLWeb.

1. **Príjem údajov**: Existujúce katalógy produktov cestovného webového sídla, (napríklad ponuky letov, opisy hotelov a balíky zájazdov,) sú naformátované pomocou Schema.org alebo načítané prostredníctvom informačných kanálov RSS. Nástroje NLWeb prijímajú tieto štruktúrované údaje, vytvárajú vloženia a ukladajú ich do lokálnej alebo vzdialenej vektorovej databázy.

2. **Dopyt v prirodzenom jazyku (Človek)**: Používateľ navštívi webové sídlo a namiesto prechádzania ponukami zadá do chatovacieho rozhrania: „Nájdi mi na budúci týždeň hotel v Honolulu vhodný pre rodiny s bazénom.“

3. **Spracovanie v NLWeb**: Aplikácia NLWeb prijme tento dopyt. Odošle ho do LLM na interpretáciu a zároveň vo svojej vektorovej databáze vyhľadá relevantné ponuky hotelov.

4. **Presné výsledky**: LLM pomáha interpretovať výsledky vyhľadávania v databáze, nájsť najlepšie zhody podľa kritérií „vhodný pre rodiny“, „bazén“ a „Honolulu“ a potom sformulovať odpoveď v prirodzenom jazyku. Odpoveď sa, čo je dôležité, odvoláva na skutočné hotely z katalógu webového sídla, takže neobsahuje vymyslené informácie.

5. **Interakcia s agentom umelej inteligencie**: Keďže NLWeb funguje ako server MCP, k jeho inštancii na tomto webovom sídle sa môže pripojiť aj externý cestovný agent umelej inteligencie. Agent potom môže použiť `ask` metódu MCP na priamy dopyt na webové sídlo: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Inštancia NLWeb by dopyt spracovala s využitím svojej databázy informácií o reštauráciách, (ak sú načítané,)a vrátila štruktúrovanú odpoveď JSON.

### Máte ďalšie otázky o MCP,/A2A/alebo NLWeb?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na otázky o agentoch umelej inteligencie.

## Zdroje

- [MCP pre začiatočníkov](https://aka.ms/mcp-for-beginners)  
- [Nástroje MCP pre Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrácia na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repozitár NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Predchádzajúca lekcia

[AI agenti v produkcii](../10-ai-agents-production/README.md)

## Nasledujúca lekcia

[Kontextové inžinierstvo pre AI agentov](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->