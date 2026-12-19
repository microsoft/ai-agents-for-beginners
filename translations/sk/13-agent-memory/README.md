# Pamäť pre agentov AI 
[![Pamäť agenta](../../../translated_images/sk/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Pri diskusii o jedinečných výhodách vytvárania agentov AI sa hovorí najmä o dvoch veciach: o schopnosti volať nástroje na plnenie úloh a o schopnosti časom sa zlepšovať. Pamäť je základom vytvárania sebazlepšujúceho sa agenta, ktorý môže našim používateľom poskytovať lepšie skúsenosti.

V tejto lekcii sa pozrieme na to, čo znamená pamäť pre agentov AI, ako ju spravovať a ako ju využiť v prospech našich aplikácií.

## Úvod

V tejto lekcii sa budeme venovať týmto témam:

• **Porozumenie pamäti agentov AI**: Čo je pamäť a prečo je pre agentov nevyhnutná.

• **Implementácia a ukladanie pamäte**: Praktické metódy pridávania pamäťových schopností do agentov AI so zameraním na krátkodobú a dlhodobú pamäť.

• **Vytváranie sebazlepšujúcich sa agentov AI**: Ako pamäť umožňuje agentom učiť sa z minulých interakcií a časom sa zlepšovať.

## Dostupné implementácie

Táto lekcia obsahuje dva podrobné návody v notebookoch:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementuje pamäť pomocou nástrojov Mem0 a Azure AI Search s Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementuje štruktúrovanú pamäť pomocou nástroja Cognee, automaticky vytvára znalostný graf podložený vektormi, vizualizuje graf a umožňuje inteligentné vyhľadávanie

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

• **Rozlišovať medzi rôznymi typmi pamäte agentov AI**, vrátane pracovnej, krátkodobej a dlhodobej pamäte, ako aj špecializovaných foriem, napríklad pamäte persony a epizodickej pamäte.

• **Implementovať a spravovať krátkodobú a dlhodobú pamäť agentov AI** pomocou Microsoft Agent Framework, s využitím nástrojov ako Mem0, Cognee a Whiteboard memory a integrácie s Azure AI Search.

• **Porozumieť princípom sebazlepšujúcich sa agentov AI** a tomu, ako robustné systémy správy pamäte prispievajú k neustálemu učeniu a prispôsobovaniu.

## Porozumenie pamäti agentov AI

V podstate **pamäť agentov AI označuje mechanizmy, ktoré im umožňujú uchovávať a vybavovať si informácie**. Môže ísť o konkrétne podrobnosti rozhovoru, preferencie používateľa, predchádzajúce činnosti alebo dokonca naučené vzorce.

Bez pamäte sú aplikácie AI často bezstavové, čo znamená, že každá interakcia sa začína od začiatku. To vedie k opakujúcim sa a frustrujúcim používateľským skúsenostiam, pri ktorých agent „zabudne“ predchádzajúci kontext alebo preferencie.

### Prečo je pamäť dôležitá?

Inteligencia agenta úzko súvisí s jeho schopnosťou vybavovať si a využívať minulé informácie. Pamäť umožňuje agentom byť:

• **Reflexívnymi**: Učia sa z minulých činností a ich výsledkov.

• **Interaktívnymi**: Udržiavajú kontext počas prebiehajúceho rozhovoru.

• **Proaktívnymi a reaktívnymi**: Predvídajú potreby alebo vhodne reagujú na základe historických údajov.

• **Autonómnymi**: Fungujú samostatnejšie vďaka využívaniu uložených znalostí.

Cieľom implementácie pamäte je, aby agenti boli **spoľahlivejší a schopnejší**.

### Typy pamäte

#### Pracovná pamäť

Predstavte si ju ako kus pomocného papiera, ktorý agent používa počas jednej prebiehajúcej úlohy alebo myšlienkového procesu. Obsahuje okamžité informácie potrebné na výpočet ďalšieho kroku.

V prípade agentov AI pracovná pamäť často zachytáva najdôležitejšie informácie z rozhovoru, aj keď je celá história chatu dlhá alebo skrátená. Zameriava sa na vyňatie kľúčových prvkov, ako sú požiadavky, návrhy, rozhodnutia a činnosti.

**Príklad pracovnej pamäte**

V cestovnom rezervačnom agentovi môže pracovná pamäť zachytávať aktuálnu požiadavku používateľa, napríklad „Chcem si rezervovať cestu do Paríža“. Táto konkrétna požiadavka sa uchováva v bezprostrednom kontexte agenta, aby usmerňovala prebiehajúcu interakciu.

#### Krátkodobá pamäť

Tento typ pamäte uchováva informácie počas jedného rozhovoru alebo relácie. Ide o kontext aktuálneho chatu, vďaka ktorému sa agent môže odvolávať na predchádzajúce časti dialógu.

V ukážkach [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) pre súpravu SDK Python sa to mapuje na `AgentSession`, vytvorenú pomocou `agent.create_session()`. Relácia je vstavaná krátkodobá pamäť tohto frameworku: sprístupňuje kontext rozhovoru počas opätovného používania tej istej relácie, ale po jej skončení alebo reštarte aplikácie sa tento kontext neuchováva. Na fakty a preferencie, ktoré sa majú zachovať aj medzi reláciami, používajte dlhodobú pamäť, zvyčajne prostredníctvom databázy, vektorového indexu alebo iného trvalého úložiska.

**Príklad krátkodobej pamäte**

Ak sa používateľ opýta: „Koľko by stál let do Paríža?“ a potom nadviaže otázkou „A čo ubytovanie tam?“, krátkodobá pamäť zabezpečí, že agent bude vedieť, že „tam“ označuje „Paríž“ v rámci toho istého rozhovoru.

#### Dlhodobá pamäť

Ide o informácie, ktoré pretrvávajú počas viacerých rozhovorov alebo relácií. Agentom umožňujú dlhodobo si pamätať preferencie používateľa, predchádzajúce interakcie alebo všeobecné znalosti. Je to dôležité pre personalizáciu.

**Príklad dlhodobej pamäte**

Dlhodobá pamäť môže uchovávať informáciu, že „Ben rád lyžuje a venuje sa outdoorovým aktivitám, má rád kávu s výhľadom na hory a pre zranenie z minulosti sa chce vyhnúť náročným lyžiarskym svahom“. Tieto informácie získané z predchádzajúcich interakcií ovplyvňujú odporúčania pri budúcom plánovaní ciest, vďaka čomu sú vysoko personalizované.

#### Pamäť persony

Tento špecializovaný typ pamäte pomáha agentovi vytvoriť si konzistentnú „osobnosť“ alebo „personu“. Agent si vďaka nemu môže pamätať podrobnosti o sebe alebo o svojej zamýšľanej úlohe, čím sú interakcie plynulejšie a cielenejšie.

**Príklad pamäte persony**
Ak je cestovný agent navrhnutý ako „expert na plánovanie lyžovačiek“, pamäť persony môže posilňovať túto úlohu a ovplyvňovať jeho odpovede tak, aby zodpovedali tónu a znalostiam odborníka.

#### Pracovná/epizodická pamäť

Táto pamäť uchováva postupnosť krokov, ktoré agent vykoná pri riešení zložitej úlohy, vrátane úspechov a neúspechov. Je to ako pamätať si konkrétne „epizódy“ alebo minulé skúsenosti, z ktorých sa možno poučiť.

**Príklad epizodickej pamäte**

Ak sa agent pokúsil rezervovať konkrétny let, ale nepodarilo sa mu to pre nedostupnosť, epizodická pamäť môže tento neúspech zaznamenať. Pri ďalšom pokuse tak agent môže skúsiť alternatívne lety alebo používateľa o probléme informovať na základe lepších podkladov.

#### Pamäť entít

Zahŕňa vyhľadávanie a zapamätávanie konkrétnych entít, (ako sú ľudia, miesta alebo veci,) a udalostí z rozhovorov. Agentovi umožňuje vytvárať štruktúrované porozumenie kľúčovým prvkom, o ktorých sa hovorilo.

**Príklad pamäte entít**

Z rozhovoru o minulej ceste môže agent vybrať ako entity „Paríž“, „Eiffelova veža“ a „večera v reštaurácii Le Chat Noir“. Pri budúcej interakcii si môže spomenúť na „Le Chat Noir“ a ponúknuť vytvorenie novej rezervácie.

#### Štruktúrované RAG (generovanie rozšírené o vyhľadávanie)

Hoci je RAG širšia technika, „štruktúrované RAG“ sa uvádza ako výkonná technológia pamäte. Z rôznych zdrojov získava rozsiahle štruktúrované informácie, (ako sú rozhovory, e-maily a obrázky,) a využíva ich na zvýšenie presnosti, úplnosti vyhľadávania a rýchlosti odpovedí. Na rozdiel od klasického RAG, ktoré sa spolieha výlučne na sémantickú podobnosť, štruktúrované RAG pracuje s prirodzenou štruktúrou informácií.

**Príklad štruktúrovaného RAG**

Namiesto jednoduchého porovnávania kľúčových slov môže štruktúrované RAG analyzovať podrobnosti o lete, (ako sú cieľová destinácia, dátum, čas a letecká spoločnosť,) z e-mailu a uložiť ich štruktúrovaným spôsobom. Vďaka tomu možno klásť presné otázky, napríklad „Aký let do Paríža som si rezervoval na utorok?“

## Implementácia a ukladanie pamäte

Implementácia pamäte pre agentov AI zahŕňa systematický proces **správy pamäte,**, ktorý zahŕňa vytváranie, ukladanie, vyhľadávanie, integráciu, aktualizáciu a dokonca aj „zabúdanie“ (alebo odstraňovanie) informácií. Vyhľadávanie je mimoriadne dôležitou súčasťou.

### Špecializované nástroje pamäte

#### Mem0

Jedným zo spôsobov ukladania a správy pamäte agenta je používanie špecializovaných nástrojov, ako je Mem0. Mem0 funguje ako vrstva trvalej pamäte, ktorá agentom umožňuje vybavovať si relevantné interakcie, ukladať preferencie používateľov a faktický kontext a časom sa učiť z úspechov aj neúspechov. Zmyslom je premeniť bezstavových agentov na stavových.

Funguje prostredníctvom **dvojfázového procesu správy pamäte: extrakcie a aktualizácie**. Najprv sa správy pridané do vlákna agenta odošlú do služby Mem0, ktorá pomocou veľkého jazykového modelu (LLM) zhrnie históriu rozhovoru a vyberie nové spomienky. Následne fáza aktualizácie riadená modelom LLM určí, či sa majú tieto spomienky pridať, upraviť alebo odstrániť, a uloží ich do hybridného dátového úložiska, ktoré môže zahŕňať vektorové, grafové databázy a databázy kľúč-hodnota. Tento systém podporuje aj rôzne typy pamäte a môže využívať grafovú pamäť na správu vzťahov medzi entitami.

#### Cognee

Ďalším účinným prístupom je použitie nástroja **Cognee,**, open-source sémantickej pamäte pre agentov AI, ktorá premieňa štruktúrované aj neštruktúrované údaje na prehľadávateľné znalostné grafy podložené vektormi. Cognee poskytuje **architektúru s dvoma úložiskami,** ktorá kombinuje vyhľadávanie podľa vektorovej podobnosti so vzťahmi v grafe a umožňuje agentom porozumieť nielen tomu, ktoré informácie sú podobné, ale aj tomu, ako spolu súvisia jednotlivé pojmy.

Vyniká v oblasti **hybridného vyhľadávania,** ktoré prepája vektorovú podobnosť, štruktúru grafu a uvažovanie LLM – od vyhľadávania nespracovaných častí textu až po zodpovedanie otázok s ohľadom na graf. Systém udržiava **priebežne sa rozvíjajúcu pamäť,** ktorá sa vyvíja a rozrastá, pričom zostáva prehľadávateľná ako jeden prepojený graf a podporuje krátkodobý kontext relácie aj dlhodobú trvalú pamäť.

Návod v notebooku Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) ukazuje, ako vytvoriť túto jednotnú vrstvu pamäte, a ponúka praktické príklady načítania rôznych zdrojov údajov, vizualizácie znalostného grafu a vyhľadávania pomocou rôznych stratégií prispôsobených konkrétnym potrebám agentov.

### Ukladanie pamäte pomocou RAG

Okrem špecializovaných nástrojov pamäte, ako je Mem0, môžete využiť robustné vyhľadávacie služby, napríklad **Azure AI Search ako backend na ukladanie a vyhľadávanie spomienok,**, najmä pri štruktúrovanom RAG.

Vďaka tomu môžete odpovede agenta opierať o vlastné údaje a zabezpečiť ich vyššiu relevanciu a presnosť. Azure AI Search možno použiť na ukladanie používateľských spomienok na cesty, katalógov produktov alebo akýchkoľvek iných znalostí špecifických pre danú doménu.

Azure AI Search podporuje funkcie, ako je **štruktúrované RAG,**, ktoré vyniká získavaním a vyhľadávaním rozsiahlych štruktúrovaných informácií z veľkých súborov údajov, ako sú história rozhovorov, e-maily alebo dokonca obrázky. V porovnaní s tradičnými prístupmi založenými na rozdeľovaní textu na časti a vytváraní vektorových reprezentácií poskytuje „nadľudskú presnosť a úplnosť vyhľadávania“.

## Vytváranie sebazlepšujúcich sa agentov AI

Bežný vzor pri vytváraní sebazlepšujúcich sa agentov zahŕňa zavedenie **"agenta znalostí"**. Tento samostatný agent sleduje hlavný rozhovor medzi používateľom a primárnym agentom. Jeho úlohou je:

1. **Identifikovať cenné informácie**: Určiť, či sa nejaká časť rozhovoru oplatí uložiť ako všeobecnú znalosť alebo konkrétnu preferenciu používateľa.

2. **Extrahovať a zhrnúť**: Vystihnúť podstatu získaných poznatkov alebo preferencií z rozhovoru.

3. **Uložiť do znalostnej bázy**: Uchovať získané informácie, často vo vektorovej databáze, aby sa dali neskôr vyhľadať.

4. **Rozšíriť budúce otázky**: Keď používateľ zadá nový dopyt, agent znalostí vyhľadá relevantné uložené informácie a pripojí ich k používateľovej výzve, čím poskytne primárnemu agentovi dôležitý kontext (podobne ako pri RAG).

### Optimalizácie pamäte

• **Správa latencie**: Aby sa používateľské interakcie nespomaľovali, možno najprv použiť lacnejší a rýchlejší model na rýchle overenie, či sa informáciu oplatí uložiť alebo vyhľadať, a zložitejší proces extrakcie/a vyhľadávania spustiť iba vtedy, keď je to potrebné.

• **Údržba znalostnej bázy**: V prípade rozrastajúcej sa znalostnej bázy možno menej často používané informácie presunúť do „studeného úložiska“, aby sa riadili náklady.

## Máte ďalšie otázky o pamäti agentov?

Pridajte sa na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a stretnite sa s ďalšími študentmi, zúčastnite sa konzultačných hodín a získajte odpovede na svoje otázky o agentoch AI.
## Predchádzajúca lekcia

[Kontextové inžinierstvo pre agentov AI](../12-context-engineering/README.md)

## Nasledujúca lekcia

[Objavovanie Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->