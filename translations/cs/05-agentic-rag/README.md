[![Agentic RAG](../../../translated_images/cs/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

# Agentic RAG

Tato lekce nabízí ucelený přehled Agentic Retrieval-Augmented Generation (Agentic RAG), nově vznikajícího paradigmatu umělé inteligence, v němž velké jazykové modely (LLM) autonomně plánují své další kroky a přitom získávají informace z externích zdrojů. Na rozdíl od statických postupů založených na vyhledání a následném čtení zahrnuje Agentic RAG iterativní volání LLM prokládaná voláním nástrojů nebo funkcí a strukturovanými výstupy. Systém vyhodnocuje výsledky, upřesňuje dotazy, podle potřeby využívá další nástroje a pokračuje v tomto cyklu, dokud nedosáhne uspokojivého řešení.

## Úvod

Pro [poznámkový blok Python](./code_samples/05-python-agent-framework.ipynb) dokončete [nastavení poznámkového bloku Foundry](../00-course-setup/README.md#verify-your-setup). Jeho znalostní báze je v paměti: není potřeba žádná služba, index ani klíč Azure AI Search.

Tato lekce se bude věnovat těmto tématům

- **Porozumění Agentic RAG:**  Seznamte se s nově vznikajícím paradigmatem umělé inteligence, v němž velké jazykové modely (LLM) autonomně plánují své další kroky a přitom získávají informace z externích zdrojů dat.
- **Pochopení iterativního přístupu tvůrce a kontrolora:** Seznamte se se smyčkou iterativních volání LLM prokládaných voláním nástrojů nebo funkcí a strukturovanými výstupy, jejímž cílem je zvýšit správnost a zvládat chybně utvořené dotazy.
- **Prozkoumání praktického využití:** Určete scénáře, ve kterých Agentic RAG vyniká, například prostředí, kde je na prvním místě správnost, složité interakce s databázemi a dlouhé pracovní postupy.

## Cíle výuky

Po dokončení této lekce budete vědět, jak / rozumět následujícímu:

- **Porozumění Agentic RAG:** Seznamte se s nově vznikajícím paradigmatem umělé inteligence, v němž velké jazykové modely (LLM) autonomně plánují své další kroky a přitom získávají informace z externích zdrojů dat.
- **Iterativní přístup tvůrce a kontrolora:** Pochopte koncept smyčky iterativních volání LLM prokládaných voláním nástrojů nebo funkcí a strukturovanými výstupy, jejímž cílem je zvýšit správnost a zvládat chybně utvořené dotazy.
- **Vlastní proces uvažování:** Pochopte schopnost systému řídit vlastní proces uvažování a rozhodovat o přístupu k problémům bez spoléhání na předem definované postupy.
- **Pracovní postup:** Pochopte, jak agentní model samostatně rozhoduje o vyhledání zpráv o tržních trendech, identifikaci údajů o konkurenci, porovnání interních ukazatelů prodeje, syntéze zjištění a vyhodnocení strategie.
- **Iterativní smyčky, integrace nástrojů a paměť:** Seznamte se s tím, jak se systém spoléhá na opakující se interakční vzorec a udržuje si stav a paměť napříč kroky, aby se vyhnul opakovaným smyčkám a mohl přijímat informovaná rozhodnutí.
- **Zvládání selhání a vlastní korekce:** Prozkoumejte robustní mechanismy vlastní korekce systému, včetně opakování a nového zadávání dotazů, používání diagnostických nástrojů a možnosti obrátit se na lidský dohled.
- **Hranice agentnosti:** Pochopte omezení Agentic RAG se zaměřením na autonomii v konkrétní oblasti, závislost na infrastruktuře a respektování ochranných opatření.
- **Praktické případy použití a přínos:** Určete scénáře, ve kterých Agentic RAG vyniká, například prostředí, kde je na prvním místě správnost, složité interakce s databázemi a dlouhé pracovní postupy.
- **Správa, transparentnost a důvěra:** Seznamte se s důležitostí správy a transparentnosti, včetně vysvětlitelného uvažování, kontroly zkreslení a lidského dohledu.

## Co je Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) je nově vznikající paradigma umělé inteligence, v němž velké jazykové modely (LLM) autonomně plánují své další kroky a přitom získávají informace z externích zdrojů. Na rozdíl od statických postupů založených na vyhledání a následném čtení zahrnuje Agentic RAG iterativní volání LLM prokládaná voláním nástrojů nebo funkcí a strukturovanými výstupy. Systém vyhodnocuje výsledky, upřesňuje dotazy, podle potřeby využívá další nástroje a pokračuje v tomto cyklu, dokud nedosáhne uspokojivého řešení. Tento iterativní přístup „tvůrce a kontrolora“ zvyšuje správnost, zvládá chybně utvořené dotazy a zajišťuje vysoce kvalitní výsledky.

Systém aktivně řídí vlastní proces uvažování, přeformulovává neúspěšné dotazy, vybírá jiné metody vyhledávání a integruje více nástrojů – například vektorové vyhledávání v Azure AI Search, databáze SQL nebo vlastní rozhraní API – než dokončí svou odpověď. Charakteristickým rysem agentního systému je jeho schopnost řídit vlastní proces uvažování. Tradiční implementace RAG se spoléhají na předem definované postupy, agentní systém však autonomně určuje pořadí kroků podle kvality nalezených informací.

## Definice Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) je nově vznikající paradigma ve vývoji umělé inteligence, v němž LLM nejen získávají informace z externích zdrojů dat, ale také autonomně plánují své další kroky. Na rozdíl od statických postupů založených na vyhledání a následném čtení nebo pečlivě napsaných sekvencí promptů zahrnuje Agentic RAG smyčku iterativních volání LLM prokládaných voláním nástrojů nebo funkcí a strukturovanými výstupy. Při každém kroku systém vyhodnocuje získané výsledky, rozhoduje, zda upřesnit dotazy, podle potřeby využívá další nástroje a pokračuje v tomto cyklu, dokud nedosáhne uspokojivého řešení.

Tento iterativní způsob fungování „tvůrce a kontrolora“ má zvýšit správnost, zvládat chybně utvořené dotazy do strukturovaných databází (např. NL2SQL) a zajistit vyvážené a kvalitní výsledky. Systém se nespoléhá pouze na pečlivě sestavené řetězce promptů, ale aktivně řídí vlastní proces uvažování. Dokáže přeformulovat neúspěšné dotazy, zvolit jiné metody vyhledávání a integrovat více nástrojů – například vektorové vyhledávání v Azure AI Search, databáze SQL nebo vlastní rozhraní API – než dokončí svou odpověď. Tím odpadá potřeba příliš složitých orchestračních platforem. Relativně jednoduchá smyčka „volání LLM → použití nástroje → volání LLM → …“ může místo toho vytvářet sofistikované a dobře podložené výstupy.

![Základní smyčka Agentic RAG](../../../translated_images/cs/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Vlastní proces uvažování

Charakteristickou vlastností, díky které je systém „agentní“, je jeho schopnost řídit vlastní proces uvažování. Tradiční implementace RAG často závisí na tom, že lidé předem definují cestu pro model: řetězec úvah, který určuje, co a kdy vyhledat.
Když je však systém skutečně agentní, sám interně rozhoduje o tom, jak k problému přistoupit. Pouze nespouští skript; autonomně určuje pořadí kroků podle kvality nalezených informací.
Pokud je například požádán o vytvoření strategie uvedení produktu na trh, nespoléhá se pouze na prompt, který podrobně popisuje celý pracovní postup výzkumu a rozhodování. Agentní model se místo toho samostatně rozhodne:

1. Vyhledat aktuální zprávy o tržních trendech pomocí Bing Web Grounding
2. Identifikovat relevantní údaje o konkurenci pomocí Azure AI Search.
3.	Porovnat historické interní ukazatele prodeje pomocí Azure SQL Database.
4. Syntetizovat zjištění do ucelené strategie koordinované prostřednictvím Azure OpenAI Service.
5.	Vyhodnotit strategii z hlediska nedostatků nebo nesrovnalostí a případně zahájit další kolo vyhledávání.
O všech těchto krocích – upřesňování dotazů, výběru zdrojů a opakování, dokud model není s odpovědí „spokojený“ – rozhoduje model, nikoli člověk, který by je předem naprogramoval.

## Iterativní smyčky, integrace nástrojů a paměť

![Architektura integrace nástrojů](../../../translated_images/cs/tool-integration.0f569710b5c17c10.webp)

Agentní systém se spoléhá na opakující se interakční vzorec:

- **Úvodní volání:** Uživatelský cíl (neboli uživatelský prompt) se předá LLM.
- **Vyvolání nástroje:** Pokud model zjistí, že mu chybí informace nebo že jsou pokyny nejednoznačné, vybere nástroj nebo metodu vyhledávání – například dotaz do vektorové databáze (např. hybridní vyhledávání Azure AI Search nad soukromými daty) nebo strukturované volání SQL – a získá další kontext.
- **Posouzení a upřesnění:** Po prohlédnutí vrácených dat model rozhodne, zda jsou informace dostačující. Pokud ne, upřesní dotaz, vyzkouší jiný nástroj nebo upraví svůj přístup.
- **Opakování do dosažení cíle:** Cyklus pokračuje, dokud model neurčí, že má dostatečně jasné zadání a důkazy, aby mohl poskytnout konečnou, dobře odůvodněnou odpověď.
- **Paměť a stav:** Protože systém uchovává stav a paměť napříč kroky, dokáže si vybavit předchozí pokusy a jejich výsledky, vyhnout se opakovaným smyčkám a během práce přijímat informovanější rozhodnutí.

Postupem času tak vzniká dojem postupně se rozvíjejícího porozumění, díky němuž může model zvládat složité vícekrokové úlohy, aniž by člověk musel neustále zasahovat nebo upravovat prompt.

## Zvládání selhání a vlastní korekce

Součástí autonomie Agentic RAG jsou také robustní mechanismy vlastní korekce. Když systém narazí na slepou uličku – například získá nerelevantní dokumenty nebo narazí na chybně utvořené dotazy – může:

- **Opakovat a zadat nový dotaz:** Místo poskytování málo přínosných odpovědí zkouší nové strategie vyhledávání, přepisuje databázové dotazy nebo se podívá na alternativní datové sady.
- **Použít diagnostické nástroje:** Systém může vyvolat další funkce, které mu pomohou ladit kroky uvažování nebo ověřit správnost získaných dat. Nástroje jako Azure AI Tracing budou důležité pro zajištění robustní pozorovatelnosti a monitorování.
- **Zapojit lidský dohled:** V situacích s vysokými sázkami nebo při opakovaném selhávání může model upozornit na nejistotu a požádat o vedení člověkem. Jakmile člověk poskytne opravnou zpětnou vazbu, model může získanou zkušenost uplatnit i v dalším postupu.

Tento iterativní a dynamický přístup umožňuje modelu neustále se zlepšovat a zajišťuje, že nejde jen o systém s jednorázovým výstupem, ale o systém, který se během dané relace poučí ze svých chyb.

![Mechanismus vlastní korekce](../../../translated_images/cs/self-correction.da87f3783b7f174b.webp)

## Hranice agentnosti

Navzdory své autonomii při plnění úkolu není Agentic RAG obdobou obecné umělé inteligence. Jeho „agentní“ schopnosti jsou omezené na nástroje, zdroje dat a zásady poskytnuté lidskými vývojáři. Nedokáže si vymýšlet vlastní nástroje ani překračovat stanovené hranice oblasti působnosti. Vyniká naopak v dynamické koordinaci dostupných zdrojů.
Klíčové rozdíly oproti pokročilejším formám umělé inteligence zahrnují:

1. **Autonomie v konkrétní oblasti:** Systémy Agentic RAG se zaměřují na dosahování cílů definovaných uživatelem v rámci známé oblasti a ke zlepšení výsledků používají strategie, jako je přepisování dotazů nebo výběr nástrojů.
2. **Závislost na infrastruktuře:** Možnosti systému závisejí na nástrojích a datech integrovaných vývojáři. Bez zásahu člověka nedokáže tyto hranice překročit.
3. **Respektování ochranných opatření:** Etické zásady, pravidla pro dodržování předpisů a firemní směrnice zůstávají velmi důležité. Svoboda agenta je vždy omezena bezpečnostními opatřeními a mechanismy dohledu (doufejme?).

## Praktické případy použití a přínos

Agentic RAG vyniká ve scénářích vyžadujících iterativní upřesňování a přesnost:

1. **Prostředí, kde je na prvním místě správnost:** Při kontrolách souladu s předpisy, regulatorních analýzách nebo právním výzkumu může agentní model opakovaně ověřovat fakta, konzultovat více zdrojů a přepisovat dotazy, dokud nevytvoří důkladně prověřenou odpověď.
2. **Složité interakce s databázemi:** Při práci se strukturovanými daty, kde dotazy často selhávají nebo je potřeba je upravovat, může systém autonomně upřesňovat dotazy pomocí Azure SQL nebo Microsoft Fabric OneLake a zajistit, aby konečné výsledky vyhledávání odpovídaly záměru uživatele.
3. **Dlouhé pracovní postupy:** Delší relace se mohou vyvíjet s tím, jak se objevují nové informace. Agentic RAG může průběžně začleňovat nová data a měnit strategie podle toho, jak se o dané problematice dozvídá více.

## Správa, transparentnost a důvěra

S rostoucí autonomií těchto systémů při uvažování mají zásadní význam správa a transparentnost:

- **Vysvětlitelné uvažování:** Model může poskytnout auditní záznam zadaných dotazů, konzultovaných zdrojů a kroků uvažování, které vedly k závěru. Nástroje jako Azure AI Content Safety a Azure AI Tracing / GenAIOps mohou pomoci zachovat transparentnost a zmírnit rizika.
- **Kontrola zkreslení a vyvážené vyhledávání:** Vývojáři mohou ladit strategie vyhledávání, aby zajistili zohlednění vyvážených a reprezentativních zdrojů dat, a pravidelně auditovat výstupy s cílem odhalit zkreslení nebo vychýlené vzorce pomocí vlastních modelů pro organizace zabývající se pokročilou datovou vědou a využívající Azure Machine Learning.
- **Lidský dohled a soulad s předpisy:** U citlivých úkolů zůstává kontrola člověkem nezbytná. Agentic RAG nenahrazuje lidský úsudek při rozhodování s vysokými sázkami – rozšiřuje jej tím, že poskytuje důkladněji prověřené možnosti.

Je nezbytné mít k dispozici nástroje, které poskytují přehledný záznam činností. Bez nich může být ladění vícekrokového procesu velmi obtížné. Podívejte se na následující příklad běhu agenta od Literal AI (společnosti stojící za Chainlit):

![Příklad běhu agenta](../../../translated_images/cs/AgentRunExample.471a94bc40cbdc0c.webp)

## Závěr

Agentic RAG představuje přirozený vývoj ve způsobu, jakým systémy umělé inteligence zvládají složité úlohy náročné na data. Díky opakujícímu se interakčnímu vzorci, autonomnímu výběru nástrojů a upřesňování dotazů až do dosažení kvalitního výsledku překračuje systém rámec statického následování promptů a stává se adaptivnějším rozhodovacím nástrojem citlivým na kontext. Tyto agentní schopnosti, stále omezené lidsky definovanou infrastrukturou a etickými zásadami, umožňují bohatší, dynamičtější a ve výsledku užitečnější interakce s umělou inteligencí pro podniky i koncové uživatele.

### Máte další otázky ohledně Agentic RAG?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), seznamte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na své otázky o agentech umělé inteligence.

## Další zdroje

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementace generování s rozšířeným vyhledáváním (RAG) pomocí Azure OpenAI Service: Naučte se používat vlastní data se službou Azure OpenAI Service. Tento modul Microsoft Learn nabízí ucelený návod k implementaci RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vyhodnocování a pozorovatelnost v Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Co je Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Kompletní průvodce generováním s rozšířeným vyhledáváním založeným na agentech – Novinky z generace RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: vylepšete svůj RAG pomocí přeformulování dotazů a self-query! Open-source AI kuchařka Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Přidávání agentních vrstev do RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Budoucnost znalostních asistentů: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Jak vytvářet agentní systémy RAG</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Jak pomocí Microsoft Foundry Agent Service škálovat agenty AI</a>

### Akademické články

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterativní zdokonalování pomocí vlastní zpětné vazby</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Jazykoví agenti s verbálním posilovaným učením</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Velké jazykové modely se dokážou samy opravovat pomocí interaktivní kritiky s nástroji</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: Přehled agentního RAG</a>

## Rychlé otestování tohoto agenta (nepovinné)

Jakmile se v [lekci 16](../16-deploying-scalable-agents/README.md) naučíte nasazovat agenty, můžete rychle otestovat `TravelRAGAgent` z této lekce — ověřit, že jeho odpovědi vycházejí ze znalostní báze — pomocí [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Informace o spuštění najdete v části [`tests/README.md`](../tests/README.md).

## Předchozí lekce

[Návrhový vzor použití nástrojů](../04-tool-use/README.md)

## Další lekce

[Vytváření důvěryhodných agentů AI](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->