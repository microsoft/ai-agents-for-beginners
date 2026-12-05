# AI Agentní pro začátečníky - Studijní příručka

Použijte tuto příručku jako praktického průvodce během absolvování kurzu. Není
určena k nahrazení lekcí. Pomůže vám rozhodnout, kde začít, na co
se v každé lekci zaměřit a jak propojit nápady do malé funkční agentní
ukázky.

Jestliže jste zde poprvé, začněte jednoduše:

1. Přečtěte si [Nastavení kurzu](./00-course-setup/README.md).
2. Dokončete lekce 01-06 v pořadí.
3. Mějte na paměti jednu malou demo myšlenku, zatímco se učíte.
4. Po každé lekci se zeptejte: „Co už můj agent dokáže, co předtím nedokázal?“
   

## Jednoduché demo k zapamatování

Dobrý způsob, jak se naučit agenty, je sledovat jednu demo myšlenku během celého kurzu.

Příklad demoverze: **asistent kurzu - agent**.

Uživatel se ptá:

> „Chci se naučit, jak agenti používají nástroje. Najdi správné lekce, shrň, co
> bych měl nejdříve přečíst, a dej mi krátký praktický úkol.“

Běžný chatbot odpoví z toho, co už ví. Agent může udělat víc:

1. **Číst nebo vyhledávat v souborech kurzu** za účelem nalezení správných lekcí.
2. **Používat nástroje** pro získání odkazů na lekce, příkladů nebo podpůrného materiálu.
3. **Plánovat** krátkou učební cestu místo jedné dlouhé odpovědi.
4. **Využívat kontext** z aktuální konverzace, aby zůstal soustředěn na cíl studenta.
   
5. **Pamatovat si užitečné preference**, pokud aplikace podporuje paměť.
6. **Ukazovat stopy, citace nebo záznamy**, aby uživatel pochopil, co se stalo.
7. **Používat ochranná opatření** před nebezpečnými akcemi nebo použitím citlivých dat.

Při studiu každé lekce se vraťte k tomuto demu a zeptejte se: jakou novou schopnost by tato lekce přidala?


## K čemu směřujete

Na konci kurzu byste měli být schopni vysvětlit a vytvořit agentní systémy,
které kombinují tyto části:

| Část | Význam v obyčejné řeči | V demu |
|------|------------------------|-------------|
| Model | Motor uvažování, který interpretuje uživatelův požadavek | Chápe, že student chce lekce o používání nástrojů |
| Nástroje | Funkce, API, soubory, prohlížeče nebo služby, které může agent použít | Vyhledává v repozitáři nebo získává obsah lekcí |
| Znalosti | Dokumenty nebo data používaná pro zakotvení odpovědi | README soubory kurzu a materiál lekce |
| Kontext | Informace zahrnuté v další výzvě modelu | Cíl uživatele a výsledky nástrojů |
| Paměť | Informace uložené pro pozdější použití | Student preferuje praktické příklady v Pythonu |
| Plánování | Rozdělení většího cíle na menší kroky | Najít lekce, shrnout je, navrhnout praxi |
| Orchestrace | Směrování práce přes nástroje, kroky nebo agenty | Plánovač volá vyhledávací nástroj a pak shrnovač |
| Důvěra | Bezpečnost, ochrana, hodnocení a pozorovatelnost | Záznamy volání nástrojů a žádost před zásadními akcemi |

## Modely a poskytovatelé

Ukázkové kódy tohoto kurzu používají **Microsoft Agent Framework (MAF)** a cílí na **Azure OpenAI Responses API** — doporučené API do budoucna, které kombinuje chat completions, volání nástrojů, multimodální vstup a stavové konverzace v jednom API rozhraní. Připojujete se buď přes **Microsoft Foundry** projekt (s `FoundryChatClient`), nebo přímo k Azure OpenAI (s `OpenAIChatClient`).

Při práci na lekcích máte několik možností poskytovatelů:

- **Microsoft Foundry / Azure OpenAI (Responses API)** — hlavní cesta používaná v celém kurzu. Přihlaste se pomocí `az login` pro bezklíčovou autentizaci Entra ID.
- **Foundry Local** — spuštění modelů plně na zařízení přes OpenAI-kompatibilní API (žádný cloud, žádné API klíče). Ideální pro offline experimentování bez nákladů. Viz [Nastavení kurzu](./00-course-setup/README.md).
- **MiniMax** — OpenAI-kompatibilní poskytovatel s modely s velkým kontextem, použitelný jako drop-in alternativa.

> **Poznámka:** GitHub Models je zastaralý (ukončení v červenci 2026) a nepodporuje Responses API. Ukázky byly aktualizovány na použití Azure OpenAI / Microsoft Foundry místo něj.

## Vyberte si svou cestu učení

Můžete absolvovat celý kurz po sobě, nebo přejít na cestu podle toho, co chcete
vytvořit.

| Pokud je vaším cílem... | Začněte s | Poté studujte |
|-----------------------|------------|------------|
| Pochopit, co jsou agenti | 01, 02, 03 | 04, 05, 06 |
| Vytvořit agenta, který používá nástroje | 04 | 05, 07, 14 |
| Vytvořit agenta založeného na RAG | 05 | 04, 06, 12 |
| Navrhnout vícekrokové pracovní postupy | 07 | 08, 09, 14 |
| Pochopit multi-agentní systémy | 08 | 07, 09, 11 |
| Připravit agenty pro produkci | 06, 10 | 12, 13, 16, 18 |
| Nasadit a škálovat agenty na Foundry | 10, 16 | 06, 13, 18 |
| Vytvořit lokální / offline-první agenty | 17 | 04, 05, 11 |
| Prozkoumat protokoly a automatizaci v prohlížeči | 11, 15 | 10, 18 |

Tip: pokud jste v agenty noví, nevynechávejte lekce 01–06. Poskytnou vám
slovník, který budete potřebovat pro zbytek kurzu.

## Průvodce po lekcích

| Lekce | Co se naučíte | Vyzkoušejte po lekci |
|--------|----------------|---------------------------|
| [01 - Úvod do AI agentů](./01-intro-to-ai-agents/README.md) | Čím se agent liší od běžného chatbota. | Vysvětlete svůj nápad na demo jako agenta, ne jen jako chatovou aplikaci. |
| [02 - Agentní frameworky](./02-explore-agentic-frameworks/README.md) | Jak frameworky pomáhají s modely, nástroji, stavem a workflow. | Určete, které části vašeho dema by spravoval framework. |
| [03 - Agentní designové vzory](./03-agentic-design-patterns/README.md) | Běžné vzory pro navrhování chování agenta. | Nakreslete uživatelskou cestu před psaním kódu. |
| [04 - Použití nástrojů](./04-tool-use/README.md) | Jak agenti volají nástroje pro získání dat nebo akcí. | Definujte jeden nástroj, který by váš demo agent potřeboval. |
| [05 - Agentní RAG](./05-agentic-rag/README.md) | Jak retrieval zakládá odpovědi agenta na dokumentech nebo datech. | Rozhodněte, jaký zdroj znalostí by vaše demo mělo prohledávat. |
| [06 - Důvěryhodní agenti](./06-building-trustworthy-agents/README.md) | Jak přidat ochraná opatření, dohled a bezpečnější chování. | Přidejte pravidlo, kdy by měl agent nejprve požádat uživatele. |
| [07 - Návrh plánování](./07-planning-design/README.md) | Jak agenti rozdělují větší cíle na menší kroky. | Napište tříkrokový plán pro vaši demo žádost. |
| [08 - Multi-agentní design](./08-multi-agent/README.md) | Kdy rozdělit práci mezi specializované agenty. | Rozhodněte, zda vaše demo potřebuje jednoho nebo více agentů. |
| [09 - Metakognice](./09-metacognition/README.md) | Jak agenti mohou revidovat a zlepšovat svůj výstup. | Přidejte závěrečnou vlastní kontrolu před odpovědí agenta. |
| [10 - AI agenti v produkci](./10-ai-agents-production/README.md) | Co se změní, když agent přejde z dema do produkce. | Vyjmenujte, co byste monitorovali: kvalitu, náklady, latenci, selhání. |
| [11 - Agentní protokoly](./11-agentic-protocols/README.md) | Jak protokoly propojují agenty s nástroji a dalšími agenty. | Určete, kde by standardní protokol mohl zjednodušit integraci. |
| [12 - Kontextové inženýrství](./12-context-engineering/README.md) | Jak vybrat, oříznout, izolovat a spravovat kontext. | Rozhodněte, co patří do promptu a co má zůstat venku. |
| [13 - Paměť agenta](./13-agent-memory/README.md) | Jak agenti mohou ukládat užitečné informace přes interakce. | Vyberte jednu bezpečnou preferenci, kterou by vaše demo mohlo pamatovat. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Frameworkově specifické stavební bloky pro agenty a workflow, plus hostování LangChain/LangGraph agentů na Microsoft Foundry. | Namapujte kroky vašeho dema na pojmy frameworku. |
| [15 - Agentní použití počítače](./15-browser-use/README.md) | Jak agenti mohou interagovat s prohlížečem nebo uživatelským rozhraním, včetně reálných příkladů jako Microsoft Project Opal. | Vyberte jednu úlohu v prohlížeči, která by stále měla vyžadovat potvrzení uživatele. |
| [16 - Nasazení škálovatelných agentů](./16-deploying-scalable-agents/README.md) | Jak přenést agenta z prototypu do škálovatelného, dohledatelného produkčního nasazení na Microsoft Foundry (hostování agentů, směrování modelů, caching, hodnoticí brány, smoke testy). | Vyjmenujte produkční požadavky, které vaše demo ještě potřebuje: hostování, směrování, náklady, hodnocení. |
| [17 - Vytváření lokálních AI agentů](./17-creating-local-ai-agents/README.md) | Jak vytvořit offline-první agenty, kteří běží kompletně na vašem počítači s Foundry Local a Qwen (lokální nástroje, lokální RAG, lokální MCP). | Rozhodněte, které části vašeho dema by měly zůstat soukromé a běžet lokálně. |
| [18 - Zabezpečení AI agentů](./18-securing-ai-agents/README.md) | Jak učinit akce agenta auditovatelnější a obtížněji zmanipulovatelné. | Rozhodněte, které akce ve vašem dema by měly být logovány nebo potvrzeny. |

## Validace nasazených agentů pomocí smoke testů

Když nasadíte agenta (lekce 16), **smoke test** je nejlevnější první
kontrola, že nasazení skutečně odpovídá. Tento repozitář dodává připravené ke spuštění
katalogy pod [tests/](./tests/README.md) pro deployovatelné agenty z lekcí
01, 04, 05 a 16, připojené k
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
akci. Spusťte je na záložce **Actions** po nasazení agenta dané lekce.
Smoke testy jsou první branou — offline a online vyhodnocení (lekce 10 a 16)
vám řeknou, jak *dobrý* agent je.

## Klíčové myšlenky v uživatelsky přívětivých termínech

### Nástroje

Nástroj je něco, co agent může zavolat pro práci mimo model. Dobrý nástroj
má jasný název, úzký úkol, typované vstupy, předvídatelný výstup a bezpečný způsob
selhání.

Pro demo pomocníka kurzu může být nástroj:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG a znalosti

RAG pomáhá agentovi odpovídat z výchozích materiálů místo hádání. V tomto
kurzu může být zdrojovým materiálem README lekcí, ukázkové kódy nebo externí
zdroje propojené z lekcí.

Používejte RAG, když by odpověď měla být založena na dokumentech, datech nebo aktuálních
souborech projektu.

### Plánování

Plánování je užitečné, když žádost má více než jeden krok. Udržujte plány krátké a
dostatečně viditelné, aby je mohl zkontrolovat vývojář nebo uživatel.

Pro demo by mohl být plán:

1. Najít lekce týkající se používání nástrojů.
2. Shrňte nejrelevantnější lekce.
3. Doporučte jeden praktický úkol.

### Kontext

Kontext je to, co model právě vidí. Příliš málo kontextu může způsobit, že agent
přehlédne důležité detaily. Příliš mnoho kontextu může způsobit, že agent bude pomalejší,
nákladnější nebo snadněji zmatený.

Dobré kontextové inženýrství znamená vybrat správné informace pro další volání modelu.




pouze když jsou užitečné, bezpečné a snadno aktualizovatelné nebo mazatelné.


Obvykle není vhodné pamatovat si citlivá osobní data.








latenci, náklady, selhání a zpětnou vazbu uživatelů.




lidské schválení pro akce s vysokým dopadem, redakci dat tam, kde je třeba, a logy nebo
potvrzení o akcích, které musí být auditovatelné.






2. **Pojmenujte novou schopnost agenta.** Například: použití nástroje, retrieval,
   plánování, paměť, pozorovatelnost nebo bezpečnost.
3. **Přidejte ji do demo pomocníka kurzu.** Co se v demu nyní mění?
4. **Najděte riziko.** Co by se mohlo pokazit, pokud by se tato schopnost zneužila?
5. **Napište jednu testovací otázku.** Jak byste zkontrolovali, že agent dobře funguje?






2. Jaký nástroj by váš agent potřeboval nejdřív a proč?
3. Jaký zdroj znalostí by měl zakládat odpověď agenta?
4. Jaký kontext by měl být zahrnut v dalším volání modelu?
5. Co by si agent měl pamatovat a co by se měl vyhnout ukládání?
6. Kdy by měl agent požádat o lidské schválení?
7. Jaké logy, stopy nebo potvrzení by vám pomohly později s laděním nebo auditem agenta?




Na konci kurzu vytvořte malého agenta, který pomůže studentovi orientovat se v tomto
úložišti.

Minimální verze:

- Přijmout téma od uživatele.
- Najít nejrelevantnější lekce.
- Shrnout, co číst jako první.
- Navrhnout jeden praktický úkol.
- Ukázat, které soubory lekcí nebo odkazy byly použity.

Rozšířená verze:

- Zapamatovat si preferovaný programovací jazyk studenta.
- Použít jednoduchý plán před odpovědí.
- Přidat krok vlastní kontroly před konečnou odpovědí.
- Zaznamenávat volání nástrojů a získané zdroje.
- Požádat o potvrzení před otevřením prohlížeče nebo spuštěním automatizace uživatelského rozhraní.

Tím získáte malý, ale realistický způsob, jak procvičit nástroje, RAG, plánování,
kontext, paměť, sledovatelnost a důvěru v jednom projektu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->