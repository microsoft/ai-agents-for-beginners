[![Agentic RAG](../../../translated_images/cs/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_

# Agentic RAG

Tato lekce poskytuje komplexní přehled technologie Agentic Retrieval-Augmented Generation (Agentic RAG), nově se rozvíjející paradigma umělé inteligence, v němž velké jazykové modely (LLM) autonomně plánují další kroky a zároveň získávají informace z externích zdrojů. Na rozdíl od statických postupů, které nejprve vyhledávají a poté čtou, Agentic RAG zahrnuje iterativní volání LLM prokládaná voláním nástrojů či funkcí a strukturovanými výstupy. Systém vyhodnocuje výsledky, zpřesňuje dotazy, v případě potřeby používá další nástroje a v tomto cyklu pokračuje, dokud nedosáhne uspokojivého řešení.

## Úvod

V případě [poznámkového bloku Python](./code_samples/05-python-agent-framework.ipynb)dokončete [nastavení poznámkového bloku Foundry](../00-course-setup/README.md#verify-your-setup). Jeho znalostní báze je v paměti: není potřeba služba Azure AI Search, index ani klíč.

V této lekci se budeme věnovat

- **Porozumění technologii Agentic RAG:**  Seznámíte se s nově se rozvíjejícím paradigmatem umělé inteligence, v němž velké jazykové modely (LLM) autonomně plánují další kroky a zároveň získávají informace z externích zdrojů dat.
- **Pochopení iterativního přístupu maker-checker:** Porozumíte cyklu iterativních volání LLM prokládaných voláním nástrojů či funkcí a strukturovanými výstupy, jehož cílem je zvýšit správnost a zpracovávat chybně zadané dotazy.
- **Seznámení s praktickými aplikacemi:** Určíte scénáře, v nichž se Agentic RAG osvědčuje, například prostředí upřednostňující správnost, složité interakce s databázemi a dlouhé pracovní postupy.

## Cíle výuky

Po dokončení této lekce budete vědět, jak/porozumět:

- **Porozumění technologii Agentic RAG:** Seznámíte se s nově se rozvíjejícím paradigmatem umělé inteligence, v němž velké jazykové modely (LLM) autonomně plánují další kroky a zároveň získávají informace z externích zdrojů dat.
- **Iterativní přístup maker-checker:** Pochopíte koncept cyklu iterativních volání LLM prokládaných voláním nástrojů či funkcí a strukturovanými výstupy, jehož cílem je zvýšit správnost a zpracovávat chybně zadané dotazy.
- **Vlastní řízení procesu uvažování:** Porozumíte schopnosti systému řídit vlastní proces uvažování a rozhodovat o tom, jak řešit problémy, aniž by se spoléhal na předem určené postupy.
- **Pracovní postup:** Pochopíte, jak agentický model nezávisle rozhoduje o získání zpráv o tržních trendech, vyhledání údajů o konkurenci, porovnání interních prodejních ukazatelů, syntéze zjištění a vyhodnocení strategie.
- **Iterativní cykly, integrace nástrojů a paměť:** Seznámíte se se závislostí systému na cyklickém vzorci interakce, který zachovává stav a paměť napříč kroky, aby se předešlo opakovaným cyklům a umožnilo informované rozhodování.
- **Zvládání režimů selhání a sebekorekce:** Prozkoumáte robustní mechanismy sebekorekce systému, včetně opakování a nového zadávání dotazů, používání diagnostických nástrojů a přechodu k lidskému dohledu.
- **Hranice autonomie:** Porozumíte omezením technologie Agentic RAG se zaměřením na autonomii v konkrétní oblasti, závislost na infrastruktuře a dodržování ochranných opatření.
- **Praktické případy použití a přínosy:** Určíte scénáře, v nichž se Agentic RAG osvědčuje, například prostředí upřednostňující správnost, složité interakce s databázemi a dlouhé pracovní postupy.
- **Správa, transparentnost a důvěra:** Seznámíte se s významem správy a transparentnosti, včetně vysvětlitelného uvažování, kontroly zkreslení a lidského dohledu.

## Co je Agentic RAG?

Agentic Retrieval-Augmented Generation (Agentic RAG) je nově se rozvíjející paradigma umělé inteligence, v němž velké jazykové modely (LLM) autonomně plánují další kroky a zároveň získávají informace z externích zdrojů. Na rozdíl od statických postupů, které nejprve vyhledávají a poté čtou, Agentic RAG zahrnuje iterativní volání LLM prokládaná voláním nástrojů či funkcí a strukturovanými výstupy. Systém vyhodnocuje výsledky, zpřesňuje dotazy, v případě potřeby používá další nástroje a v tomto cyklu pokračuje, dokud nedosáhne uspokojivého řešení. Tento iterativní přístup „maker-checker“ zvyšuje správnost, zpracovává chybně zadané dotazy a zajišťuje vysoce kvalitní výsledky.

Systém aktivně řídí vlastní proces uvažování, přeformulovává neúspěšné dotazy, volí jiné metody vyhledávání a před dokončením odpovědi integruje více nástrojů, například vektorové vyhledávání v Azure AI Search, databáze SQL nebo vlastní rozhraní API. Rozlišující vlastností agentického systému je schopnost řídit vlastní proces uvažování. Tradiční implementace RAG se spoléhají na předem určené postupy, zatímco agentický systém autonomně stanovuje posloupnost kroků na základě kvality nalezených informací.

## Definice technologie Agentic Retrieval-Augmented Generation (Agentic RAG)

Agentic Retrieval-Augmented Generation (Agentic RAG) je nově se rozvíjející paradigma vývoje umělé inteligence, v němž LLM nejen získávají informace z externích zdrojů dat, ale také autonomně plánují další kroky. Na rozdíl od statických postupů, které nejprve vyhledávají a poté čtou, či pečlivě připravených posloupností promptů, Agentic RAG zahrnuje cyklus iterativních volání LLM prokládaných voláním nástrojů či funkcí a strukturovanými výstupy. Při každém kroku systém vyhodnotí získané výsledky, rozhodne, zda má zpřesnit dotazy, v případě potřeby použije další nástroje a v tomto cyklu pokračuje, dokud nedosáhne uspokojivého řešení.

Tento iterativní provozní přístup „maker-checker“ má zvýšit správnost a zpracovávat chybně zadané dotazy do strukturovaných databází (např. NL2SQL), a zajistit vyvážené a vysoce kvalitní výsledky. Systém se nespoléhá pouze na pečlivě navržené řetězce promptů, ale aktivně řídí vlastní proces uvažování. Dokáže přeformulovat neúspěšné dotazy, zvolit jiné metody vyhledávání a před dokončením odpovědi integrovat více nástrojů, například vektorové vyhledávání v Azure AI Search, databáze SQL nebo vlastní rozhraní API. Tím odpadá potřeba příliš složitých orchestrizačních frameworků. Sofistikované a dobře podložené výstupy může místo toho přinést poměrně jednoduchý cyklus „volání LLM → použití nástroje → volání LLM → …“.

![Základní cyklus Agentic RAG](../../../translated_images/cs/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Vlastní řízení procesu uvažování

Rozlišující vlastností, díky níž je systém „agentický“, je jeho schopnost řídit vlastní proces uvažování. Tradiční implementace RAG často závisejí na tom, že lidé předem určí postup pro model: řetězec úvah, který stanoví, co a kdy vyhledat.
Skutečně agentický systém ale sám rozhoduje, jak k problému přistoupit. Pouze nevykonává skript, ale autonomně určuje posloupnost kroků na základě kvality nalezených informací.
Pokud například dostane za úkol vytvořit strategii uvedení produktu na trh, nespoléhá se pouze na prompt, který podrobně popisuje celý pracovní postup výzkumu a rozhodování. Agentický model se místo toho nezávisle rozhodne:

1. Vyhledat aktuální zprávy o tržních trendech pomocí Bing Web Grounding
2. Vyhledat relevantní údaje o konkurenci pomocí Azure AI Search.
3.	Porovnat historické interní prodejní ukazatele pomocí Azure SQL Database.
4. Syntetizovat zjištění do ucelené strategie, jejíž provedení zajišťuje Azure OpenAI Service.
5.	Vyhodnotit strategii z hlediska nedostatků nebo nesrovnalostí a v případě potřeby zahájit další kolo vyhledávání.
O všech těchto krocích – zpřesňování dotazů, výběru zdrojů a opakování, dokud model není s odpovědí „spokojen“ – rozhoduje model, nikoli předem připravený skript člověka.

## Iterativní cykly, integrace nástrojů a paměť

![Architektura integrace nástrojů](../../../translated_images/cs/tool-integration.0f569710b5c17c10.webp)

Agentický systém se opírá o cyklický vzorec interakce:

- **Úvodní volání:** Cíl uživatele (neboli uživatelský prompt) je předán LLM.
- **Vyvolání nástroje:** Pokud model zjistí, že mu chybí informace nebo že jsou pokyny nejednoznačné, vybere nástroj či metodu vyhledávání, například dotaz do vektorové databáze (např. hybridní vyhledávání Azure AI Search nad soukromými daty) nebo strukturované volání SQL, aby získal další kontext.
- **Vyhodnocení a zpřesnění:** Po kontrole vrácených dat model rozhodne, zda jsou informace dostačující. Pokud ne, zpřesní dotaz, zkusí jiný nástroj nebo upraví svůj přístup.
- **Opakování do dosažení uspokojivého výsledku:** Tento cyklus pokračuje, dokud model neusoudí, že má dostatek jasných informací a důkazů k poskytnutí konečné, dobře zdůvodněné odpovědi.
- **Paměť a stav:** Protože systém napříč kroky uchovává stav a paměť, dokáže si vybavit předchozí pokusy i jejich výsledky, vyhnout se opakovaným cyklům a v průběhu práce se rozhodovat informovaněji.

Postupem času tak vzniká dojem prohlubujícího se porozumění, díky němuž model zvládá složité úlohy s více kroky, aniž by člověk musel neustále zasahovat nebo upravovat prompt.

## Zvládání režimů selhání a sebekorekce

Autonomie technologie Agentic RAG zahrnuje také robustní mechanismy sebekorekce. Když systém narazí na slepou uličku – například získá nerelevantní dokumenty nebo se setká s chybně zadanými dotazy –, může:

- **Opakovat postup a zadat nový dotaz:** Místo poskytnutí málo hodnotné odpovědi model zkusí nové strategie vyhledávání, přeformuluje databázové dotazy nebo prohledá alternativní datové sady.
- **Používat diagnostické nástroje:** Systém může vyvolat další funkce, které mu pomohou ladit jednotlivé kroky uvažování nebo ověřit správnost získaných dat. Nástroje jako Azure AI Tracing budou důležité pro zajištění robustní pozorovatelnosti a monitorování.
- **Zapojit lidský dohled:** V případě vysoce rizikových scénářů nebo opakovaných selhání může model označit nejistotu a požádat člověka o radu. Jakmile člověk poskytne opravnou zpětnou vazbu, model ji může v budoucnu zohlednit.

Tento iterativní a dynamický přístup umožňuje modelu neustále se zlepšovat, takže nejde jen o systém, který odpoví na jediný pokus, ale o systém, který se během dané relace učí ze svých chyb.

![Mechanismus sebekorekce](../../../translated_images/cs/self-correction.da87f3783b7f174b.webp)

## Hranice autonomie

Přestože je Agentic RAG v rámci úlohy autonomní, nelze jej přirovnávat k obecné umělé inteligenci. Jeho „agentické“ schopnosti jsou omezeny nástroji, zdroji dat a zásadami, které mu poskytli lidští vývojáři. Nemůže si vymýšlet vlastní nástroje ani překračovat stanovené hranice oblasti. Vyniká naopak dynamickou orchestrací dostupných prostředků.
Mezi hlavní rozdíly oproti pokročilejším formám umělé inteligence patří:

1. **Autonomie v konkrétní oblasti:** Systémy Agentic RAG se zaměřují na plnění cílů definovaných uživatelem v rámci známé oblasti a ke zlepšení výsledků používají strategie, jako je přeformulování dotazů nebo výběr nástrojů.
2. **Závislost na infrastruktuře:** Schopnosti systému závisí na nástrojích a datech, které integrovali vývojáři. Bez lidského zásahu nemůže tyto hranice překonat.
3. **Dodržování ochranných opatření:** Etické zásady, pravidla pro dodržování předpisů a firemní zásady jsou nadále velmi důležité. Svoboda agenta je vždy omezena bezpečnostními opatřeními a mechanismy dohledu (snad?)

## Praktické případy použití a přínosy

Agentic RAG se osvědčuje ve scénářích vyžadujících iterativní zpřesňování a přesnost:

1. **Prostředí upřednostňující správnost:** Při kontrolách souladu, analýzách předpisů nebo právním výzkumu může agentický model opakovaně ověřovat fakta, konzultovat více zdrojů a přeformulovávat dotazy, dokud nevytvoří důkladně prověřenou odpověď.
2. **Složité interakce s databázemi:** Při práci se strukturovanými daty, kde dotazy často selhávají nebo je třeba je upravovat, může systém autonomně zpřesňovat dotazy pomocí Azure SQL nebo Microsoft Fabric OneLake a zajistit, aby konečné výsledky odpovídaly záměru uživatele.
3. **Rozsáhlé pracovní postupy:** Delší relace se mohou vyvíjet s tím, jak se objevují nové informace. Agentic RAG může průběžně zapracovávat nová data a upravovat strategie podle toho, jak se dozvídá více o dané oblasti problému.

## Správa, transparentnost a důvěra

S rostoucí autonomií těchto systémů při uvažování nabývají správa a transparentnost zásadního významu:

- **Vysvětlitelné uvažování:** Model může poskytnout auditní záznam vytvořených dotazů, konzultovaných zdrojů a kroků uvažování, které vedly k závěru. Nástroje jako Azure AI Content Safety a Azure AI Tracing / GenAIOps mohou pomoci zachovat transparentnost a zmírnit rizika.
- **Kontrola zkreslení a vyvážené vyhledávání:** Vývojáři mohou upravovat strategie vyhledávání tak, aby se zohledňovaly vyvážené a reprezentativní zdroje dat, a pravidelně auditovat výstupy s cílem odhalit zkreslení nebo vychýlené vzorce. Organizace zabývající se pokročilou datovou vědou k tomu mohou použít vlastní modely v Azure Machine Learning.
- **Lidský dohled a dodržování předpisů:** U citlivých úloh zůstává kontrola člověkem zásadní. Agentic RAG nenahrazuje lidský úsudek při rozhodování s vysokými důsledky – rozšiřuje jej o důkladněji prověřené možnosti.

Nezbytné jsou nástroje, které poskytují jasný záznam činností. Bez nich může být ladění vícekrokového procesu velmi obtížné. Podívejte se na následující příklad spuštění agenta od společnosti Literal AI (společnosti stojící za Chainlit) :

![Příklad spuštění agenta](../../../translated_images/cs/AgentRunExample.471a94bc40cbdc0c.webp)

## Závěr

Agentic RAG představuje přirozený vývoj v tom, jak systémy umělé inteligence zvládají složité úlohy náročné na data. Díky cyklickému vzorci interakce, autonomnímu výběru nástrojů a zpřesňování dotazů až do dosažení kvalitního výsledku se systém posouvá od statického následování promptů k adaptivnějšímu rozhodování zohledňujícímu kontext. Tyto agentické schopnosti jsou sice stále omezené infrastrukturou a etickými zásadami stanovenými lidmi, přesto umožňují bohatší, dynamičtější a v konečném důsledku užitečnější interakce s umělou inteligencí pro podniky i koncové uživatele.

### Máte další otázky k technologii Agentic RAG?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a seznamte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na své otázky o agentech AI.

## Další zdroje

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementace generování rozšířeného vyhledáváním (RAG) pomocí Azure OpenAI Service: Naučte se používat vlastní data se službou Azure OpenAI Service. Tento vzdělávací modul Microsoft Learn poskytuje komplexní návod na implementaci RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Vyhodnocování a pozorovatelnost v Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Co je Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Kompletní průvodce generováním rozšířeným vyhledáváním založeným na agentech – novinky z oblasti generování RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">Agentic RAG: vylepšete svůj RAG pomocí přeformulování dotazů a vlastního dotazování! Kuchařka Hugging Face pro open-source AI</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Přidávání agentních vrstev do RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Budoucnost asistentů pro práci se znalostmi: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Jak vytvářet agentní systémy RAG</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Škálování AI agentů pomocí služby Microsoft Foundry Agent Service</a>

### Akademické články

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Iterativní vylepšování pomocí vlastní zpětné vazby</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Jazykoví agenti s verbálním posilovaným učením</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Velké jazykové modely se dokážou samy opravovat pomocí interaktivní kritiky s nástroji</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Agentic Retrieval-Augmented Generation: Přehled agentního RAG</a>

## Testování agenta nanečisto (Volitelné)

Až se naučíte nasazovat agenty v [Lekce 16](../16-deploying-scalable-agents/README.md), můžete rychle otestovat agenta z této lekce `TravelRAGAgent` — ověřit, zda jeho odpovědi zůstávají podložené znalostní bází — pomocí [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Podívejte se na [`tests/README.md`](../tests/README.md) jak ho spustit.

## Předchozí lekce

[Návrhový vzor použití nástrojů](../04-tool-use/README.md)

## Následující lekce

[Vytváření důvěryhodných AI agentů](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->