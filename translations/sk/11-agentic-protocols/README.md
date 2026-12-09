# Používanie agentických protokolov (MCP, A2A a NLWeb)

[![Agentické protokoly](../../../translated_images/sk/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknutím na obrázok vyššie si pozriete video tejto lekcie)_

S rastúcim využívaním agentov AI rastie aj potreba protokolov, ktoré zabezpečujú štandardizáciu, bezpečnosť a podporujú otvorené inovácie. V tejto lekcii sa budeme venovať 3 protokolom, ktoré sa snažia túto potrebu naplniť – Model Context Protocol (MCP), Agent to Agent (A2A) a Natural Language Web (NLWeb).

## Úvod

V tejto lekcii sa budeme venovať:

• Ako **MCP** umožňuje agentom AI pristupovať k externým nástrojom a údajom na plnenie úloh používateľov.

•  Ako **A2A** umožňuje komunikáciu a spoluprácu medzi rôznymi agentmi AI.

• Ako **NLWeb** prináša rozhrania v prirodzenom jazyku na ľubovoľnú webovú lokalitu a umožňuje agentom AI objavovať jej obsah a pracovať s ním.

## Ciele vzdelávania

• **Identifikovať** hlavný účel a výhody protokolov MCP, A2A a NLWeb v kontexte agentov AI.

• **Vysvetliť**, ako jednotlivé protokoly uľahčujú komunikáciu a interakciu medzi LLM, nástrojmi a inými agentmi.

• **Rozpoznať** rôzne úlohy, ktoré jednotlivé protokoly zohrávajú pri vytváraní komplexných agentických systémov.

## Model Context Protocol

**Model Context Protocol (MCP)** je otvorený štandard, ktorý aplikáciám poskytuje štandardizovaný spôsob, ako poskytovať kontext a nástroje pre LLM. Umožňuje vytvoriť „univerzálny adaptér“ pre rôzne zdroje údajov a nástroje, ku ktorým sa agenti AI môžu pripájať jednotným spôsobom.

Pozrime sa na súčasti MCP, jeho výhody v porovnaní s priamym používaním rozhraní API a príklad toho, ako by agenti AI mohli používať server MCP.

### Základné súčasti MCP

MCP používa **architektúru klient-server** a jeho hlavné súčasti sú:

• **Hostitelia** sú aplikácie LLM (napríklad editor kódu, ako je VSCode), ktoré nadväzujú spojenia so serverom MCP.

• **Klienti** sú súčasti hostiteľskej aplikácie, ktoré udržiavajú spojenia jedna k jednej so servermi.

• **Servery** sú odľahčené programy, ktoré sprístupňujú konkrétne funkcie.

Protokol obsahuje tri základné primitívy, ktoré predstavujú funkcie servera MCP:

• **Nástroje**: Ide o samostatné akcie alebo funkcie, ktoré môže agent AI zavolať na vykonanie akcie. Napríklad meteorologická služba môže sprístupniť nástroj „získať počasie“ alebo server elektronického obchodu môže sprístupniť nástroj „kúpiť produkt“. Servery MCP vo svojom zozname funkcií uvádzajú názov, popis a schému vstupov/výstupov každého nástroja.

• **Zdroje**: Ide o údaje alebo dokumenty iba na čítanie, ktoré môže server MCP poskytovať a klienti ich môžu na požiadanie načítať. Patria sem napríklad obsah súborov, záznamy v databáze alebo súbory denníkov. Zdroje môžu byť textové (napríklad kód alebo JSON) alebo binárne (napríklad obrázky alebo súbory PDF).

• **Výzvy**: Ide o preddefinované šablóny, ktoré poskytujú navrhované výzvy a umožňujú tak vytvárať komplexnejšie pracovné postupy.

### Výhody MCP

MCP prináša agentom AI významné výhody:

• **Dynamické vyhľadávanie nástrojov**: Agenti môžu dynamicky získavať zoznam dostupných nástrojov zo servera spolu s popisom ich funkcií. To sa líši od tradičných rozhraní API, ktoré často vyžadujú statické programovanie integrácií, takže každá zmena rozhrania API si vyžaduje aktualizáciu kódu. MCP ponúka prístup „integrujte raz“, ktorý vedie k väčšej prispôsobivosti.

• **Interoperabilita medzi LLM**: MCP funguje s rôznymi LLM, takže poskytuje flexibilitu pri výmene základných modelov s cieľom vyhodnotiť, ktorý dosahuje lepší výkon.

• **Štandardizované zabezpečenie**: MCP zahŕňa štandardnú metódu overovania, čím zlepšuje škálovateľnosť pri pridávaní prístupu k ďalším serverom MCP. Je to jednoduchšie než spravovať rôzne kľúče a typy overovania pre rôzne tradičné rozhrania API.

### Príklad MCP

![Diagram MCP](../../../translated_images/sk/mcp-diagram.e4ca1cbd551444a1.webp)

Predstavte si, že používateľ chce pomocou asistenta AI využívajúceho MCP rezervovať let.

1. **Pripojenie**: Asistent AI (klient MCP) sa pripojí k serveru MCP, ktorý poskytuje letecká spoločnosť.

2. **Vyhľadanie nástrojov**: Klient sa opýta servera MCP leteckej spoločnosti: „Aké nástroje máte k dispozícii?“ Server odpovie nástrojmi, ako sú „vyhľadať lety“ a „rezervovať lety“.

3. **Vyvolanie nástroja**: Potom požiadate asistenta AI: „Vyhľadaj, prosím, let z Portlandu do Honolulu.“ Asistent AI pomocou svojho LLM zistí, že musí zavolať nástroj „vyhľadať lety“, a odovzdá serveru MCP príslušné parametre (miesto odletu, cieľ).

4. **Vykonanie a odpoveď**: Server MCP, ktorý slúži ako obal, vykoná skutočné volanie interného rezervačného rozhrania API leteckej spoločnosti. Potom prijme informácie o lete (napríklad údaje JSON) a odošle ich asistentovi AI.

5. **Ďalšia interakcia**: Asistent AI zobrazí možnosti letov. Keď si vyberiete let, asistent môže na tom istom serveri MCP zavolať nástroj „rezervovať let“ a dokončiť rezerváciu.

## Protokol agent-agent (A2A)

Zatiaľ čo MCP sa zameriava na prepájanie LLM s nástrojmi, **protokol Agent-to-Agent (A2A)** ide ešte o krok ďalej a umožňuje komunikáciu a spoluprácu medzi rôznymi agentmi AI. A2A prepája agentov AI naprieč rôznymi organizáciami, prostrediami a technologickými zásobníkmi, aby mohli plniť spoločnú úlohu.

Preskúmame súčasti a výhody A2A spolu s príkladom jeho použitia v našej cestovnej aplikácii.

[Zápisník cestovnej aplikácie](./code_samples/11-a2a-agent-framework.ipynb) odovzdáva správy medzi agentmi v rámci jedného procesu Pythonu. Používa [štandardné nastavenie kurzu](../00-course-setup/README.md), nie klienta ani server A2A.

Ak sa namiesto toho chcete pripojiť k vzdialenému agentovi A2A, nainštalujte si v rovnakom prostredí [voliteľné požiadavky A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt). V koreňovom adresári úložiska spustite `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Tým sa nainštaluje adaptér `agent-framework-a2a` od spoločnosti Microsoft vo verzii Preview a kompatibilná knižnica protokolu `a2a-sdk`. Príklad klienta nájdete v časti [Pripojenie k agentovi A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python).

### Základné súčasti A2A

A2A sa zameriava na umožnenie komunikácie medzi agentmi a ich spoluprácu pri plnení čiastkových úloh používateľa. K tomu prispievajú jednotlivé súčasti protokolu:

#### Karta agenta

Podobne ako server MCP zdieľa zoznam nástrojov, karta agenta obsahuje:
- Názov agenta.
- **Popis všeobecných úloh**, ktoré plní.
- **Zoznam konkrétnych zručností** s popismi, ktoré pomáhajú ostatným agentom (alebo dokonca ľudským používateľom) pochopiť, kedy a prečo by mali daného agenta zavolať.
- **Aktuálnu URL koncového bodu** agenta
- **Verziu** a **funkcie** agenta, ako sú streamované odpovede a push oznámenia.

#### Vykonávateľ agenta

Vykonávateľ agenta zodpovedá za **odovzdanie kontextu používateľovej konverzácie vzdialenému agentovi**, ktorý ho potrebuje na pochopenie úlohy, ktorú má splniť. Na serveri A2A používa agent svoj vlastný veľký jazykový model (LLM) na spracovanie prichádzajúcich požiadaviek a vykonávanie úloh pomocou vlastných interných nástrojov.

#### Výsledok

Keď vzdialený agent dokončí požadovanú úlohu, vytvorí sa výstup jeho práce ako výsledok. Výsledok **obsahuje výstup práce agenta**, **popis dokončenej úlohy** a **textový kontext**, ktorý sa odovzdáva prostredníctvom protokolu. Po odoslaní výsledku sa spojenie so vzdialeným agentom uzavrie, kým ho nebude opäť potrebné použiť.

#### Rad udalostí

Táto súčasť slúži na **spracovanie aktualizácií a odovzdávanie správ**. V produkčnom prostredí je pre agentické systémy obzvlášť dôležitá, pretože bráni uzavretiu spojenia medzi agentmi pred dokončením úlohy, najmä ak jej dokončenie trvá dlhšie.

### Výhody A2A

• **Lepšia spolupráca**: Umožňuje agentom od rôznych dodávateľov a z rôznych platforiem vzájomne komunikovať, zdieľať kontext a spolupracovať, čím uľahčuje bezproblémovú automatizáciu naprieč systémami, ktoré boli tradične oddelené.

• **Flexibilný výber modelov**: Každý agent A2A sa môže rozhodnúť, ktorý LLM použije na spracovanie svojich požiadaviek, čo umožňuje používať pre jednotlivé agenty optimalizované alebo doladené modely. To sa líši od použitia jediného pripojenia LLM v niektorých scenároch MCP.

• **Zabudované overovanie**: Overovanie je priamo integrované do protokolu A2A a poskytuje robustný rámec zabezpečenia interakcií medzi agentmi.

### Príklad A2A

![Diagram A2A](../../../translated_images/sk/A2A-Diagram.8666928d648acc26.webp)

Rozveďme náš scenár rezervácie cesty, tentoraz však s použitím A2A.

1. **Požiadavka používateľa pre viacerých agentov**: Používateľ komunikuje s klientom/agentom A2A „Cestovný agent“, napríklad tak, že povie: „Rezervuj mi, prosím, na budúci týždeň celý výlet do Honolulu vrátane letov, hotela a prenajatého auta.“

2. **Orchestrácia cestovným agentom**: Cestovný agent prijme túto komplexnú požiadavku. Pomocou svojho LLM o nej uvažuje a určí, že musí spolupracovať s ďalšími špecializovanými agentmi.

3. **Komunikácia medzi agentmi**: Cestovný agent potom použije protokol A2A na pripojenie k nadväzujúcim agentom, ako sú „Agent leteckej spoločnosti“, „Hotelový agent“ a „Agent autopožičovne“, ktorých vytvorili rôzne spoločnosti.

4. **Delegované vykonávanie úloh**: Cestovný agent odošle týmto špecializovaným agentom konkrétne úlohy (napríklad „Nájdi lety do Honolulu“, „Rezervuj hotel“, „Prenajmi auto“). Každý z týchto špecializovaných agentov používa vlastné LLM a nástroje (ktorými môžu byť aj samotné servery MCP) a vykoná svoju konkrétnu časť rezervácie.

5. **Zjednotená odpoveď**: Keď všetci nadväzujúci agenti dokončia svoje úlohy, cestovný agent zhromaždí výsledky (údaje o letoch, potvrdenie hotela, rezerváciu auta) a odošle používateľovi komplexnú odpoveď v štýle konverzácie.

## Natural Language Web (NLWeb)

Webové lokality sú už dlho hlavným spôsobom, akým používatelia pristupujú k informáciám a údajom na internete.

Pozrime sa na jednotlivé súčasti NLWeb, jeho výhody a príklad toho, ako NLWeb funguje, na našej cestovnej aplikácii.

### Súčasti NLWeb

- **Aplikácia NLWeb (základný kód služby)**: Systém, ktorý spracúva otázky v prirodzenom jazyku. Prepája rôzne časti platformy a vytvára odpovede. Môžete si ju predstaviť ako **stroj, ktorý poháňa funkcie webovej lokality využívajúce prirodzený jazyk**.

- **Protokol NLWeb**: Ide o **základnú súpravu pravidiel pre interakciu s webovou lokalitou v prirodzenom jazyku**. Odpovede odosiela vo formáte JSON (často s použitím Schema.org). Jeho účelom je vytvoriť jednoduchý základ pre „web s AI“, rovnako ako HTML umožnilo zdieľať dokumenty online.

- **Server MCP (koncový bod Model Context Protocol)**: Každá inštancia NLWeb funguje aj ako **server MCP**. To znamená, že môže iným systémom AI **sprístupňovať nástroje (napríklad metódu „ask“) a údaje**. V praxi sa tak obsah a funkcie webovej lokality stanú dostupnými pre agentov AI a lokalita sa môže stať súčasťou širšieho „ekosystému agentov“.

- **Modely vkladania**: Tieto modely sa používajú na **prevod obsahu webovej lokality na číselné reprezentácie nazývané vektory** (vloženia). Tieto vektory zachytávajú význam spôsobom, ktorý umožňuje počítačom porovnávať ich a vyhľadávať v nich. Ukladajú sa do špeciálnej databázy a používatelia si môžu vybrať, ktorý model vkladania chcú použiť.

- **Vektorová databáza (mechanizmus načítania)**: Táto databáza **ukladá vloženia obsahu webovej lokality**. Keď niekto položí otázku, NLWeb skontroluje vektorovú databázu a rýchlo nájde najrelevantnejšie informácie. Zobrazí rýchly zoznam možných odpovedí zoradených podľa podobnosti. NLWeb funguje s rôznymi systémami vektorového úložiska, ako sú Qdrant, Snowflake, Milvus, Azure AI Search a Elasticsearch.

### NLWeb na príklade

![NLWeb](../../../translated_images/sk/nlweb-diagram.c1e2390b310e5fe4.webp)

Vráťme sa k našej webovej lokalite na rezerváciu ciest, tentoraz však využíva NLWeb.

1. **Príjem údajov**: Existujúce katalógy produktov cestovnej webovej lokality (napríklad zoznamy letov, popisy hotelov a ponuky zájazdov) sa naformátujú pomocou Schema.org alebo načítajú prostredníctvom informačných kanálov RSS. Nástroje NLWeb načítajú tieto štruktúrované údaje, vytvoria vloženia a uložia ich do lokálnej alebo vzdialenej vektorovej databázy.

2. **Dopyt v prirodzenom jazyku (človek)**: Používateľ navštívi webovú lokalitu a namiesto prechádzania ponukami napíše do rozhrania chatu: „Nájdi mi hotel v Honolulu vhodný pre rodiny s bazénom na budúci týždeň.“

3. **Spracovanie pomocou NLWeb**: Aplikácia NLWeb prijme tento dopyt. Odošle ho LLM na porozumenie a súčasne vo svojej vektorovej databáze vyhľadá relevantné ponuky hotelov.

4. **Presné výsledky**: LLM pomáha interpretovať výsledky vyhľadávania v databáze, identifikovať najlepšie zhody na základe kritérií „vhodný pre rodiny“, „bazén“ a „Honolulu“ a následne sformulovať odpoveď v prirodzenom jazyku. Dôležité je, že odpoveď odkazuje na skutočné hotely z katalógu webovej lokality, čím sa predchádza vymysleným informáciám.

5. **Interakcia s agentom AI**: Keďže NLWeb funguje ako server MCP, k inštancii NLWeb tejto webovej lokality sa môže pripojiť aj externý cestovný agent AI. Agent AI potom môže použiť metódu MCP `ask` na priame vyhľadávanie na webovej lokalite: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Inštancia NLWeb to spracuje pomocou svojej databázy informácií o reštauráciách (ak je načítaná) a vráti štruktúrovanú odpoveď JSON.

### Máte ďalšie otázky o MCP/A2A/NLWeb?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde sa stretnete s ďalšími študentmi, zúčastníte sa konzultačných hodín a získate odpovede na otázky o svojich agentoch AI.

## Zdroje

- [MCP pre začiatočníkov](https://aka.ms/mcp-for-beginners)  
- [Nástroje MCP pre Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrácia na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repozitár NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Predchádzajúca lekcia

[AI agenti v produkcii](../10-ai-agents-production/README.md)

## Nasledujúca lekcia

[Inžinierstvo kontextu pre AI agentov](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->