# Průvodce kurzem AI agentů pro začátečníky

Používejte tohoto průvodce jako praktického pomocníka při procházení kurzem. Je
určen jako doplněk lekcí, nikoli jako jejich náhrada. Pomůže vám rozhodnout se, kde začít, na co
se v jednotlivých lekcích zaměřit a jak propojit jednotlivé myšlenky do malé funkční ukázky
agenta.

Pokud jste tu poprvé, začněte jednoduše:

1. Přečtěte si [Nastavení kurzu](./00-course-setup/README.md).
2. Absolvujte postupně lekce 01–06.
3. Při studiu mějte na paměti jeden malý nápad na ukázku.
4. Po každé lekci se zeptejte: „Co teď můj agent dokáže, co předtím
   nedokázal?“

## Jednoduchá ukázka, na kterou nezapomenout

Dobrým způsobem, jak se učit o agentech, je provést jeden nápad na ukázku celým kurzem.

Příklad ukázky: **agent pro pomoc s kurzem**.

Uživatel se zeptá:

> „Chci se dozvědět, jak agenti používají nástroje. Najdi vhodné lekce, shrň, co
> bych si měl přečíst jako první, a zadej mi krátký praktický úkol.“

Běžný chatbot může odpovídat na základě toho, co už ví. Agent dokáže víc:

1. **Číst nebo prohledávat soubory kurzu** a najít tak vhodné lekce.
2. **Používat nástroje** k získání odkazů na lekce, příkladů nebo doplňujících materiálů.
3. **Plánovat** krátkou studijní cestu místo jedné dlouhé odpovědi.
4. **Využívat kontext** z aktuální konverzace, aby se držel
   cíle studujícího.
5. **Pamatovat si užitečné preference** pokud aplikace podporuje paměť.
6. **Zobrazovat trasování, citace nebo protokoly** aby uživatel pochopil, co se stalo.
7. **Používat ochranná opatření** před provedením rizikových akcí nebo použitím citlivých údajů.

Při studiu každé lekce se vraťte k této ukázce a zeptejte se: jakou novou schopnost
by tato lekce přidala?

## K čemu směřujete

Na konci kurzu byste měli umět vysvětlit a vytvářet agentní systémy,
které kombinují tyto části:

| Součást | Význam jednoduchými slovy | V ukázce |
|------|------------------------|-------------|
| Model | Vykreslovací jádro, které interpretuje požadavek uživatele | Rozumí tomu, že studující chce lekce o používání nástrojů |
| Nástroje | Funkce, rozhraní API, soubory, prohlížeče nebo služby, které může agent používat | Prohledá úložiště nebo načte obsah lekce |
| Znalosti | Dokumenty nebo data, o které se odpověď opírá | Soubory README kurzu a studijní materiály |
| Kontext | Informace zahrnuté do následujícího volání modelu | Cíl uživatele a výsledky nástrojů |
| Paměť | Informace uložené pro pozdější použití | Studující upřednostňuje praktické příklady v Pythonu |
| Plánování | Rozdělení většího cíle na menší kroky | Najít lekce, shrnout je, navrhnout procvičení |
| Orchestrace | Směrování práce mezi nástroji, kroky nebo agenty | Plánovač zavolá vyhledávací nástroj a poté nástroj pro shrnutí |
| Důvěryhodnost | Bezpečnost, zabezpečení, hodnocení a pozorovatelnost | Zaznamenává volání nástrojů a před akcemi s významným dopadem se ptá |

## Modely, poskytovatelé a přihlášení

Většina cloudových příkladů v Pythonu používá **Microsoft Agent Framework (MAF)** spolu s
`FoundryChatClient` a nasazením modelu v projektu **Microsoft Foundry** .
Kód agenta a nástroje se spouštějí ve vaší aplikaci nebo jádře notebooku; volání
`as_agent()` nevytvoří uloženého agenta Foundry. Několik lekcí volá Azure OpenAI
přímo prostřednictvím rozhraní Responses API, zatímco lekce 17 se spouští lokálně s
Foundry Local. Řiďte se předpoklady jednotlivých lekcí a pokyny v části [Nastavení kurzu](./00-course-setup/README.md).

Ve Foundry se přihlaste pomocí `az login` ve stejném prostředí jako vaše jádro
Jupyter. Je podporován osobní účet Microsoft s předplatným Azure;
nepotřebujete pracovní ani školní účet ani nového tenanta. Projekt Foundry
musí být ve vybraném tenantovi a předplatném a přihlášený uživatel potřebuje
roli **Foundry User** (uživatel Foundry), (dříve **Azure AI User**) nebo odpovídající oprávnění řídicí roviny dat
k projektu. Nastavení kurzu vysvětluje výběr tenanta, volitelné
`AZURE_TENANT_ID`, přiřazení role a ověření nastavení.

Kurz připíná verze základních závislostí SDK v souboru [`requirements.txt`](../../requirements.txt).
Některé lekce mají samostatné předpoklady. Například pracovní postup v lekci 11
předvádí spolupráci v rámci jednoho procesu a nevyžaduje SDK A2A; instalujte
samostatně připnuté [volitelné požadavky A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
pouze při připojování ke vzdálenému agentovi A2A.

Poskytovatele vyberte podle lekce a svého prostředí:

- **Microsoft Foundry** — hlavní cloudová možnost pro notebooky s agentním frameworkem.
- **Azure OpenAI** — některé ukázky tuto službu používají přímo; její koncový bod a nastavení nasazení
  se liší od nastavení projektu Foundry.
- **Foundry Local** — spouští modely přímo na zařízení prostřednictvím rozhraní API kompatibilního s OpenAI,
  bez cloudového projektu. Viz [Nastavení kurzu](./00-course-setup/README.md).
- **MiniMax** — volitelný poskytovatel kompatibilní s OpenAI pro vybrané ukázky.

Ukázky kurzu už nepoužívají GitHub Models, jehož provoz byl ukončen v červenci 2026 a
který nepodporuje rozhraní Responses API. Historické poznámky k vydání mohou stále zmiňovat
migraci.

Chcete-li porovnat agenty promptů ve **Foundry**, **a hostované agenty**, s volitelným běhovým prostředím
**Microsoft Copilot harness** , začněte [přehledem typů agentů v lekci 02
kurzu](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness je volbou běhového prostředí pro agenta promptu, nikoli samostatným typem agenta;
stále je ve fázi preview a nedoporučuje se pro produkční zátěž.

## Vyberte si studijní cestu

Můžete projít celý kurz popořadě nebo přeskočit na cestu podle toho, co chcete
vytvořit.

| Pokud je vaším cílem… | Začněte | Poté si prostudujte |
|-----------------------|------------|------------|
| Pochopit, co jsou agenti | 01, 02, 03 | 04, 05, 06 |
| Vytvořit agenta, který používá nástroje | 04 | 05, 07, 14 |
| Vytvořit agenta založeného na RAG | 05 | 04, 06, 12 |
| Navrhovat vícekrokové pracovní postupy | 07 | 08, 09, 14 |
| Pochopit systémy s více agenty | 08 | 07, 09, 11 |
| Připravit agenty pro produkční nasazení | 06, 10 | 12, 13, 16, 18 |
| Nasazovat a škálovat agenty ve Foundry | 10, 16 | 06, 13, 18 |
| Vytvářet lokální / agenty navržené pro práci bez připojení | 17 | 04, 05, 11 |
| Prozkoumat protokoly a automatizaci prohlížeče | 11, 15 | 10, 18 |

Tip: Pokud s agenty začínáte, nepřeskakujte lekce 01–06. Poskytnou vám
slovní zásobu, kterou budete potřebovat ve zbytku kurzu.

## Průvodce jednotlivými lekcemi

| Lekce | Co se naučíte | Vyzkoušejte po lekci |
|--------|----------------|---------------------------|
| [01 – Úvod do AI agentů](./01-intro-to-ai-agents/README.md) | Čím se agent liší od základního chatbota. | Vysvětlete svůj nápad na ukázku jako agenta, nejen jako chatovací aplikaci. |
| [02 – Agentní frameworky](./02-explore-agentic-frameworks/README.md) | Jak frameworky pomáhají s modely, nástroji, stavem a pracovními postupy a jaké jsou rozdíly mezi typy agentů Microsoft. | Rozhodněte, zda vaše ukázka potřebuje agenta v rámci jednoho procesu, uloženého agenta promptu, běhové prostředí harness ve verzi preview, nebo hostovaného agenta. |
| [03 – Návrhové vzory agentů](./03-agentic-design-patterns/README.md) | Běžné vzory pro návrh chování agentů. | Než začnete psát kód, načrtněte cestu uživatele. |
| [04 – Používání nástrojů](./04-tool-use/README.md) | Jak agenti volají nástroje, aby získali data nebo provedli akci. | Určete jeden nástroj, který by váš demonstrační agent potřeboval. |
| [05 – Agentní RAG](./05-agentic-rag/README.md) | Jak vyhledávání opírá odpovědi agentů o dokumenty nebo data. | Rozhodněte, jaký zdroj znalostí by měla vaše ukázka prohledávat. |
| [06 – Důvěryhodní agenti](./06-building-trustworthy-agents/README.md) | Jak přidat ochranná opatření, dohled a bezpečnější chování. | Přidejte pravidlo určující, kdy se má agent nejprve zeptat uživatele. |
| [07 – Návrh plánování](./07-planning-design/README.md) | Jak agenti rozdělují větší cíle na menší kroky. | Napište tříkrokový plán pro požadavek ve své ukázce. |
| [08 – Návrh systémů s více agenty](./08-multi-agent/README.md) | Jak závislosti mezi sekvenčními kroky a souběžné pracovní postupy typu fan-out/a fan-in koordinují specializované agenty. | Rozhodněte, zda mohou agenti pracovat nezávisle, nebo zda jeden musí obdržet výstup jiného. |
| [09 – Metakognice](./09-metacognition/README.md) | Jak mohou agenti kontrolovat a zlepšovat vlastní výstupy. | Před odpovědí agenta přidejte závěrečnou vlastní kontrolu. |
| [10 – AI agenti v produkčním prostředí](./10-ai-agents-production/README.md) | Co se změní, když se agent přesune z ukázky do produkčního prostředí. | Sepište, co byste sledovali: kvalitu, náklady, latenci a selhání. |
| [11 – Agentní protokoly](./11-agentic-protocols/README.md) | Jak MCP, A2A a NLWeb propojují agenty s nástroji, daty a dalšími agenty. Příklady MCP používají aktuální Python SDK řady 2.x; pracovní postup v notebooku probíhá v rámci jednoho procesu a vzdálené závislosti A2A jsou volitelné. | Určete, kde by standardní protokol mohl zjednodušit integraci, a rozlišujte mezi místní spoluprací a vzdálenou komunikací A2A. |
| [12 – Inženýrství kontextu](./12-context-engineering/README.md) | Jak vybírat, zkracovat, izolovat a spravovat kontext. | Rozhodněte, co patří do promptu a co by v něm být nemělo. |
| [13 – Paměť agentů](./13-agent-memory/README.md) | Jak mohou agenti ukládat užitečné informace napříč interakcemi. | Vyberte jednu bezpečnou preferenci, kterou by si vaše ukázka mohla zapamatovat. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Stavební bloky specifické pro framework určené agentům a pracovním postupům, včetně hostování agentů LangChain/a LangGraph ve službě Microsoft Foundry. | Přiřaďte kroky své ukázky ke konceptům frameworku. |
| [15 – Agenti ovládající počítač](./15-browser-use/README.md) | Jak mohou agenti pracovat s prohlížečem nebo uživatelským rozhraním, včetně reálných příkladů, jako je Microsoft Project Opal. | Vyberte jeden úkol v prohlížeči, který by měl stále vyžadovat potvrzení uživatele. |
| [16 – Nasazování škálovatelných agentů](./16-deploying-scalable-agents/README.md) | Jak převést agenta z prototypu na škálovatelné a pozorovatelné produkční nasazení ve službě Microsoft Foundry (hostovaní agenti, směrování modelů, ukládání do mezipaměti, hodnoticí brány, kouřové testy). | Sepište, jaké produkční aspekty musí vaše ukázka ještě vyřešit: hostování, směrování, náklady a hodnocení. |
| [17 – Vytváření lokálních AI agentů](./17-creating-local-ai-agents/README.md) | Jak vytvářet agenty navržené pro lokální provoz, kteří běží výhradně na vašem počítači s Foundry Local a Qwen (lokální nástroje, lokální RAG, lokální MCP). | Rozhodněte, které části vaší ukázky by měly zůstat soukromé a běžet lokálně. |
| [18 – Zabezpečení AI agentů](./18-securing-ai-agents/README.md) | Jak zajistit, aby bylo možné akce agentů lépe auditovat a odhalit jejich pozměnění. | Rozhodněte, které akce ve vaší ukázce by se měly zaznamenávat nebo opatřit potvrzením. |

## Ověřování nasazených agentů pomocí kouřových testů

Když nasadíte agenta (v lekci 16), je **kouřový test** nejlevnější první
kontrolou, zda nasazení skutečně odpovídá. Toto úložiště obsahuje připravené ke spuštění
katalogy ve složce [tests/](./tests/README.md) pro agenty, které lze nasadit, v lekcích
01, 04, 05 a 16; jsou propojeny s akcí
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) na GitHubu
. Spusťte je na kartě **Actions** po nasazení agenta z dané lekce.
Kouřové testy jsou první kontrolní branou — offline a online hodnocení v (lekcích 10 a 16)
vám řekne, jak *dobrý* agent je.

## Klíčové myšlenky vysvětlené jednoduše

### Nástroje

Nástroj je něco, co může agent zavolat, aby vykonal práci mimo model. Dobrý nástroj
má jasný název, úzce vymezenou funkci, typované vstupy, předvídatelný výstup a bezpečný způsob
selhání.

V ukázce pomocníka pro kurz by nástrojem mohlo být:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG a znalosti

RAG pomáhá agentovi odpovídat na základě zdrojových materiálů, místo aby hádal. V tomto
kurzu by takovým zdrojovým materiálem mohly být soubory README lekcí, ukázky kódu nebo externí
zdroje odkazované v lekcích.

RAG použijte, pokud má odpověď vycházet z dokumentů, dat nebo aktuálních
souborů projektu.

### Plánování

Plánování je užitečné, když má požadavek více než jeden krok. Plány udržujte stručné a
dostatečně přehledné, aby je mohl zkontrolovat vývojář nebo uživatel.

Plán pro ukázku by mohl vypadat takto:

1. Najít lekce související s používáním nástrojů.
2. Shrnout nejdůležitější lekce.
3. Doporučit jeden praktický úkol.

### Kontext

Kontext je to, co model právě vidí. Příliš málo kontextu může způsobit, že agent
přehlédne důležité podrobnosti. Příliš mnoho kontextu může agenta zpomalit, zvýšit náklady
nebo způsobit, že se snadněji splete.

Dobré inženýrství kontextu znamená vybrat správné informace pro následující
volání modelu.

### Paměť

Paměť obsahuje informace uložené pro pozdější použití. Neukládejte všechno. Ukládejte informace
pouze tehdy, jsou-li užitečné a bezpečné a lze je snadno aktualizovat nebo smazat.

Užitečné může být například zapamatovat si, že „studující upřednostňuje příklady v Pythonu“.
Zapamatování citlivých osobních údajů obvykle vhodné není.

### Evaluace a observabilita

Evaluace se ptá: udělal agent správnou věc?

Observabilita se ptá: dokážeme zjistit, jak k tomu došlo?

U agentů v produkčním prostředí sledujte volání modelu, volání nástrojů, načtený kontext,
latenci, náklady, selhání a zpětnou vazbu od uživatelů.

### Důvěra a zabezpečení

Důvěryhodní agenti potřebují víc než jen užitečný prompt. Používejte nástroje s nejmenšími potřebnými oprávněními,
vyžadujte schválení člověkem u důležitých akcí, podle potřeby redigujte data a pořizujte protokoly nebo
potvrzení o akcích, které je nutné auditovat.

## Patnáctiminutová rutina pro opakování

Po každé lekci použijte tuto rutinu:

1. **Shrňte lekci jednou větou.**
2. **Pojmenujte novou schopnost agenta.** Například: používání nástrojů, vyhledávání,
   plánování, paměť, observabilita nebo zabezpečení.
3. **Přidejte ji do ukázky pomocníka pro kurz.** Co se nyní v ukázce změní?
4. **Najděte riziko.** Co by se mohlo pokazit, kdyby někdo tuto schopnost zneužil?
5. **Napište jednu testovací otázku.** Jak byste ověřili, že se agent chová správně?

## Rychlé sebehodnocení

Než budete pokračovat, zkuste odpovědět na tyto otázky:

1. Co dokáže agent, co běžný chatbot sám od sebe nedokáže?
2. Jaký nástroj bude váš agent potřebovat jako první a proč?
3. O jaký zdroj znalostí by se měla odpověď agenta opírat?
4. Jaký kontext by měl být zahrnut do dalšího volání modelu?
5. Co by si měl agent pamatovat a co by se měl vyvarovat ukládání?
6. Kdy by měl agent požádat o schválení člověkem?
7. Jaké protokoly, trasování nebo potvrzení by vám později pomohly agenta ladit nebo auditovat?

## Navrhované závěrečné cvičení

Na konci kurzu vytvořte malého agenta, který studentovi pomůže zorientovat se v tomto
repozitáři.

Minimální verze:

- Přijme od uživatele téma.
- Najde nejrelevantnější lekce.
- Shrne, co si přečíst jako první.
- Navrhne jeden praktický úkol.
- Ukáže, které soubory lekcí nebo odkazy použil.

Rozšířená verze:

- Zapamatuje si preferovaný programovací jazyk studenta.
- Před odpovědí použije jednoduchý plán.
- Před závěrečnou odpovědí přidá krok sebehodnocení.
- Zaznamenává volání nástrojů a načtené zdroje.
- Před spuštěním úloh s prohlížečem nebo automatizací uživatelského rozhraní požádá o potvrzení.

Získáte tak malý, ale realistický způsob, jak si v jednom projektu procvičit používání nástrojů, RAG, plánování,
kontext, paměť, observabilitu a důvěru.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->