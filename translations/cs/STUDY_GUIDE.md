# AI Agents for Beginners – studijní průvodce

Používejte tohoto průvodce jako praktického společníka při procházení kurzem.
Nemá nahrazovat jednotlivé lekce. Pomůže vám rozhodnout se, kde začít, čeho si
v jednotlivých lekcích všímat a jak propojit získané poznatky do malé funkční
ukázky agenta.

Pokud jste tu poprvé, začněte jednoduše:

1. Přečtěte si [nastavení kurzu](./00-course-setup/README.md).
2. Projděte lekce 01–06 v uvedeném pořadí.
3. Při učení mějte na paměti jeden jednoduchý nápad na ukázku.
4. Po každé lekci se zeptejte: „Co můj agent nyní dokáže, co
   předtím nedokázal?“

## Jednoduchá ukázka, kterou můžete mít na paměti

Dobrým způsobem, jak se učit o agentech, je sledovat jeden nápad na ukázku napříč kurzem.

Příklad ukázky: **agent jako pomocník při studiu kurzu**.

Uživatel se zeptá:

> „Chci se dozvědět, jak agenti používají nástroje. Najdi vhodné lekce, shrň, co
> bych si měl nejdříve přečíst, a navrhni mi krátký praktický úkol.“

Běžný chatbot dokáže odpovědět na základě toho, co už ví. Agent toho dokáže více:

1. **Číst nebo prohledávat soubory kurzu** a najít vhodné lekce.
2. **Používat nástroje** k získání odkazů na lekce, příkladů nebo podpůrných materiálů.
3. **Naplánovat** krátký studijní postup místo jedné dlouhé odpovědi.
4. **Využít kontext** aktuální konverzace a soustředit se na
   cíl studujícího.
5. **Zapamatovat si užitečné preference** pokud aplikace podporuje paměť.
6. **Zobrazit záznamy průběhu, citace nebo logy** aby uživatel pochopil, co se stalo.
7. **Použít ochranná pravidla** před provedením rizikových akcí nebo použitím citlivých dat.

Při studiu každé lekce se k této ukázce vraťte a zeptejte se: jakou novou schopnost
by tato lekce přidala?

## K čemu směřujete

Na konci kurzu byste měli být schopni vysvětlit a vytvářet systémy agentů,
které kombinují tyto části:

| Část | Jednoduché vysvětlení | V ukázce |
|------|------------------------|-------------|
| Model | Uvažovací mechanismus, který interpretuje požadavek uživatele | Rozpozná, že studující chce lekce o používání nástrojů |
| Nástroje | Funkce, API, soubory, prohlížeče nebo služby, které agent může použít | Prohledá repozitář nebo načte obsah lekcí |
| Znalosti | Dokumenty nebo data, o která se odpověď opírá | Soubory README kurzu a materiály lekcí |
| Kontext | Informace zahrnuté do dalšího volání modelu | Cíl uživatele a výsledky nástrojů |
| Paměť | Informace uložené pro pozdější použití | Studující dává přednost praktickým příkladům v Pythonu |
| Plánování | Rozdělení většího cíle na menší kroky | Najít lekce, shrnout je a navrhnout procvičení |
| Orchestrace | Rozdělování práce mezi nástroje, kroky nebo agenty | Plánovací agent zavolá vyhledávací nástroj a poté nástroj pro shrnutí |
| Důvěryhodnost | Bezpečnost, zabezpečení, vyhodnocování a pozorovatelnost | Zaznamenává volání nástrojů a před akcemi s významným dopadem se ptá |

## Modely, poskytovatelé a přihlášení

Většina cloudových příkladů v Pythonu používá **Microsoft Agent Framework (MAF)** s
`FoundryChatClient` a nasazeným modelem v projektu **Microsoft Foundry** .
Kód agenta a nástroje běží ve vaší aplikaci nebo jádru notebooku; volání
`as_agent()` nevytváří uloženého agenta Foundry. Několik lekcí volá Azure
OpenAI přímo prostřednictvím Responses API, zatímco lekce 17 běží lokálně pomocí
Foundry Local. Řiďte se požadavky jednotlivých lekcí a pokyny v části [nastavení kurzu](./00-course-setup/README.md).

Pro Foundry se přihlaste pomocí `az login` ve stejném prostředí, v němž běží vaše jádro Jupyter.
Podporován je osobní účet Microsoft s předplatným Azure;
nepotřebujete pracovní ani školní účet ani nového tenanta. Projekt Foundry
musí být ve vybraném tenantovi a předplatném a přihlášený uživatel potřebuje
roli **Foundry User** v projektu (dříve **Azure AI User**) nebo rovnocenná oprávnění
v datové rovině. Nastavení kurzu vysvětluje výběr tenanta, volitelný
`AZURE_TENANT_ID`, přiřazení role a ověření nastavení.

Kurz pevně stanovuje verze hlavních závislostí SDK v [`requirements.txt`](../../requirements.txt).
Některé lekce mají samostatné požadavky. Například workflow v lekci 11
předvádí spolupráci v rámci procesu a nevyžaduje A2A SDK; nainstalujte
samostatně verzované [volitelné závislosti A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
pouze při připojování ke vzdálenému agentovi A2A.

Vyberte poskytovatele podle lekce a svého prostředí:

- **Microsoft Foundry** – hlavní cloudová varianta pro notebooky agent-framework.
- **Azure OpenAI** – používá se přímo v určitých příkladech; nastavení jeho koncového bodu a nasazení
  je oddělené od nastavení projektu Foundry.
- **Foundry Local** – spouští modely na zařízení prostřednictvím API kompatibilního s OpenAI,
  bez cloudového projektu. Viz [nastavení kurzu](./00-course-setup/README.md).
- **MiniMax** – volitelný poskytovatel kompatibilní s OpenAI pro vybrané příklady.

Příklady v kurzu již nepoužívají GitHub Models, který byl ukončen v červenci 2026 a
nepodporuje Responses API. Historické poznámky k vydáním mohou stále zmiňovat
migraci.

Pro porovnání **promptových agentů Foundry**, **hostovaných agentů**, a volitelného běhového prostředí
**Microsoft Copilot harness** začněte částí [přehled typů agentů
v lekci 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness je volbou běhového prostředí pro promptového agenta, nikoli samostatným typem agenta;
zůstává v režimu preview a nedoporučuje se pro produkční nasazení.

## Vyberte si svou studijní cestu

Můžete projít celý kurz v daném pořadí nebo přeskočit na cestu podle toho, co chcete
vytvořit.

| Pokud je vaším cílem... | Začněte lekcemi | Poté studujte |
|-----------------------|------------|------------|
| Pochopit, co jsou agenti | 01, 02, 03 | 04, 05, 06 |
| Vytvořit agenta používajícího nástroje | 04 | 05, 07, 14 |
| Vytvořit agenta založeného na RAG | 05 | 04, 06, 12 |
| Navrhnout vícekrokové workflow | 07 | 08, 09, 14 |
| Pochopit multiagentní systémy | 08 | 07, 09, 11 |
| Připravit agenty pro produkci | 06, 10 | 12, 13, 16, 18 |
| Nasazovat a škálovat agenty na Foundry | 10, 16 | 06, 13, 18 |
| Vytvořit lokální / agenty primárně pracující offline | 17 | 04, 05, 11 |
| Prozkoumat protokoly a automatizaci prohlížeče | 11, 15 | 10, 18 |

Tip: pokud s agenty začínáte, nepřeskakujte lekce 01–06. Poskytnou vám
slovní zásobu potřebnou pro zbytek kurzu.

## Průvodce jednotlivými lekcemi

| Lekce | Co se naučíte | Co vyzkoušet po lekci |
|--------|----------------|---------------------------|
| [01 – Úvod do AI agentů](./01-intro-to-ai-agents/README.md) | Čím se agent liší od základního chatbota. | Vysvětlete svůj nápad na ukázku jako agenta, nikoli jen jako chatovací aplikaci. |
| [02 – Frameworky pro agenty](./02-explore-agentic-frameworks/README.md) | Jak frameworky pomáhají s modely, nástroji, stavem a workflow a jaké jsou rozdíly mezi typy agentů Microsoft. | Rozhodněte, zda vaše ukázka potřebuje agenta běžícího v procesu, uloženého promptového agenta, běhové prostředí harness ve verzi preview nebo hostovaného agenta. |
| [03 – Návrhové vzory pro agenty](./03-agentic-design-patterns/README.md) | Běžné vzory pro návrh chování agentů. | Před psaním kódu načrtněte cestu uživatele. |
| [04 – Používání nástrojů](./04-tool-use/README.md) | Jak agenti volají nástroje, aby získali data nebo provedli akci. | Definujte jeden nástroj, který by váš ukázkový agent potřeboval. |
| [05 – Agentní RAG](./05-agentic-rag/README.md) | Jak vyhledávání umožňuje agentům opírat odpovědi o dokumenty nebo data. | Rozhodněte, jaký zdroj znalostí má vaše ukázka prohledávat. |
| [06 – Důvěryhodní agenti](./06-building-trustworthy-agents/README.md) | Jak přidat ochranná pravidla, dohled a bezpečnější chování. | Přidejte jedno pravidlo určující, kdy se má agent nejprve zeptat uživatele. |
| [07 – Návrh plánování](./07-planning-design/README.md) | Jak agenti rozdělují větší cíle na menší kroky. | Napište tříkrokový plán pro požadavek ve své ukázce. |
| [08 – Návrh multiagentních systémů](./08-multi-agent/README.md) | Jak sekvenční závislosti a souběžná workflow typu fan-out/fan-in koordinují specializované agenty. | Rozhodněte, zda mohou agenti pracovat nezávisle, nebo zda jeden musí obdržet výstup druhého. |
| [09 – Metakognice](./09-metacognition/README.md) | Jak mohou agenti kontrolovat a zlepšovat vlastní výstup. | Přidejte závěrečnou sebekontrolu před odpovědí agenta. |
| [10 – AI agenti v produkci](./10-ai-agents-production/README.md) | Co se změní, když agent přejde z ukázky do produkce. | Vypište, co byste sledovali: kvalitu, náklady, latenci a selhání. |
| [11 – Protokoly pro agenty](./11-agentic-protocols/README.md) | Jak MCP, A2A a NLWeb propojují agenty s nástroji, daty a dalšími agenty. Příklady MCP používají aktuální Python SDK verze 2.x; workflow v notebooku běží v rámci procesu a závislosti pro vzdálené A2A jsou volitelné. | Určete, kde by standardní protokol mohl zjednodušit integraci, a rozlišujte místní spolupráci od vzdálené komunikace A2A. |
| [12 – Kontextové inženýrství](./12-context-engineering/README.md) | Jak vybírat, zkracovat, izolovat a spravovat kontext. | Rozhodněte, co patří do promptu a co by mělo zůstat mimo něj. |
| [13 – Paměť agenta](./13-agent-memory/README.md) | Jak si mohou agenti ukládat užitečné informace napříč interakcemi. | Vyberte jednu bezpečnou preferenci, kterou by si vaše ukázka mohla zapamatovat. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Stavební prvky frameworku pro agenty a workflow a také hostování agentů LangChain/LangGraph na Microsoft Foundry. | Přiřaďte kroky své ukázky k pojmům frameworku. |
| [15 – Agenti používající počítač](./15-browser-use/README.md) | Jak mohou agenti pracovat s prohlížečem nebo uživatelským rozhraním, včetně skutečných příkladů, jako je Microsoft Project Opal. | Vyberte jeden úkol v prohlížeči, který by měl nadále vyžadovat potvrzení uživatele. |
| [16 – Nasazování škálovatelných agentů](./16-deploying-scalable-agents/README.md) | Jak převést agenta z prototypu do škálovatelného a pozorovatelného produkčního nasazení na Microsoft Foundry (hostovaní agenti, směrování modelů, ukládání do mezipaměti, kontrolní brány hodnocení, smoke testy). | Vypište, co vaše ukázka ještě potřebuje pro produkci: hostování, směrování, náklady a vyhodnocování. |
| [17 – Vytváření lokálních AI agentů](./17-creating-local-ai-agents/README.md) | Jak vytvářet primárně lokální agenty, kteří běží výhradně na vašem počítači pomocí Foundry Local a Qwen (lokální nástroje, lokální RAG, lokální MCP). | Rozhodněte, které části vaší ukázky mají zůstat soukromé a běžet lokálně. |
| [18 – Zabezpečení AI agentů](./18-securing-ai-agents/README.md) | Jak zajistit lepší auditovatelnost akcí agentů a možnost odhalit manipulaci s nimi. | Rozhodněte, které akce ve vaší ukázce mají být zaznamenávány nebo potvrzovány dokladem. |

## Ověřování nasazených agentů pomocí smoke testů

Když nasadíte agenta (lekce 16), je **smoke test** nejlevnější první
kontrolou, zda nasazený agent skutečně odpovídá. Tento repozitář obsahuje připravené
katalogy testů v adresáři [tests/](./tests/README.md) pro nasaditelné agenty z lekcí
01, 04, 05 a 16, propojené s GitHub Action
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) .
Po nasazení agenta dané lekce je spusťte na kartě **Actions** .
Smoke testy jsou první kontrolní branou – offline a online vyhodnocování (lekce 10 a 16)
vám řekne, jak *dobrý* agent je.

## Klíčové pojmy srozumitelně pro začátečníky

### Nástroje

Nástroj je něco, co může agent zavolat, aby vykonal práci mimo model. Dobrý nástroj
má jasný název, úzce vymezený úkol, typované vstupy, předvídatelný výstup a bezpečný způsob
ošetření selhání.

V ukázce pomocníka při studiu kurzu by nástrojem mohlo být:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG a znalosti

RAG pomáhá agentovi odpovídat na základě zdrojových materiálů místo hádání. V tomto
kurzu mohou být zdrojovými materiály soubory README lekcí, ukázky kódu nebo externí
zdroje odkazované z lekcí.

RAG použijte, když se odpověď má opírat o dokumenty, data nebo aktuální
soubory projektu.

### Plánování

Plánování je užitečné, když požadavek zahrnuje více než jeden krok. Plány udržujte krátké a
dostatečně přehledné, aby je vývojář nebo uživatel mohl zkontrolovat.

Plán ukázky by mohl vypadat takto:

1. Najít lekce související s používáním nástrojů.
2. Shrnout nejdůležitější lekce.
3. Doporučit jeden praktický úkol.

### Kontext

Kontext je to, co model právě vidí. Příliš málo kontextu může způsobit, že agentovi
uniknou důležité detaily. Příliš mnoho kontextu může agenta zpomalit, zvýšit náklady
nebo usnadnit jeho zmatení.

Dobré kontextové inženýrství znamená vybrat správné informace pro další
volání modelu.

### Paměť

Paměť jsou informace uložené na později. Neukládejte vše. Ukládejte informace
pouze tehdy, když jsou užitečné, bezpečné a snadno se aktualizují nebo mažou.

Například může být užitečné zapamatovat si, že „studující dává přednost příkladům v Pythonu“.
Zapamatovat si citlivé osobní údaje obvykle není.

### Vyhodnocování a pozorovatelnost

Vyhodnocování se ptá: udělal agent správnou věc?

Pozorovatelnost se ptá: můžeme zjistit, jak k tomu došlo?

U agentů v produkčním prostředí sledujte volání modelu, volání nástrojů, načtený kontext,
latenci, náklady, selhání a zpětnou vazbu od uživatelů.

### Důvěra a zabezpečení

Důvěryhodní agenti potřebují víc než jen nápomocný prompt. Používejte nástroje s minimálními oprávněními,
lidské schválení u akcí s velkým dopadem, podle potřeby redakci dat a protokoly nebo
potvrzení akcí, které je nutné auditovat.

## Patnáctiminutová rutina pro opakování

Po každé lekci použijte tuto rutinu:

1. **Shrňte lekci jednou větou.**
2. **Pojmenujte novou schopnost agenta.** Například: používání nástrojů,
   vyhledávání, plánování, paměť, pozorovatelnost nebo zabezpečení.
3. **Přidejte ji do ukázky pomocníka kurzu.** Co se teď v ukázce změní?
4. **Najděte riziko.** Co by se mohlo pokazit, kdyby byla tato schopnost zneužita?
5. **Napište jednu testovací otázku.** Jak byste ověřili, že se agent chová správně?

## Rychlá sebekontrola

Než budete pokračovat, zkuste odpovědět na tyto otázky:

1. Co dokáže agent sám, co běžný chatbot nedokáže?
2. Jaký nástroj bude váš agent potřebovat jako první a proč?
3. Jaký zdroj znalostí by měl být základem odpovědi agenta?
4. Jaký kontext by měl být zahrnut do dalšího volání modelu?
5. Co by si měl agent pamatovat a co by se měl vyvarovat ukládání?
6. Kdy by měl agent požádat o lidské schválení?
7. Jaké protokoly, trasování nebo potvrzení by vám pomohly agenta později ladit nebo auditovat?

## Doporučené závěrečné cvičení

Na konci kurzu vytvořte malého agenta, který pomáhá studentovi orientovat se v tomto
repozitáři.

Minimální verze:

- Přijme od uživatele téma.
- Najde nejrelevantnější lekce.
- Shrne, co si přečíst jako první.
- Navrhne jeden praktický úkol.
- Ukáže, které soubory lekcí nebo odkazy byly použity.

Rozšířená verze:

- Zapamatuje si preferovaný programovací jazyk studenta.
- Před odpovědí použije jednoduchý plán.
- Před závěrečnou odpovědí přidá krok sebekontroly.
- Zaznamenává volání nástrojů a načtené zdroje.
- Před otevřením prohlížeče nebo zahájením úloh automatizace uživatelského rozhraní požádá o potvrzení.

To vám poskytne malý, ale realistický způsob, jak si v jednom projektu procvičit nástroje, RAG, plánování,
kontext, paměť, pozorovatelnost a důvěru.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->