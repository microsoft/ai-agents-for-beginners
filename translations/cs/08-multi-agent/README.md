[![Návrh víceagentního systému](../../../translated_images/cs/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

# Vzory návrhu víceagentních systémů

Jakmile začnete pracovat na projektu zahrnujícím více agentů, budete muset zvážit vzor návrhu víceagentního systému. Nemusí však být hned jasné, kdy přejít na více agentů a jaké to má výhody.

## Úvod

Tento [víceagentní poznámkový blok](./code_samples/08-python-agent-framework.ipynb) využívá pro všechny agenty jedno nasazení Foundry. Dokončete [nastavení kurzu](../00-course-setup/README.md#verify-your-setup); pro tento poznámkový blok není potřeba připojení k Bingu.

V této lekci se pokusíme odpovědět na následující otázky:

- V jakých situacích lze využít více agentů?
- Jaké jsou výhody použití více agentů oproti jednomu samostatnému agentovi, který plní více úkolů?
- Jaké jsou základní stavební prvky implementace vzoru návrhu víceagentního systému?
- Jak můžeme sledovat vzájemnou interakci více agentů?

## Cíle výuky

Po této lekci byste měli být schopni:

- Rozpoznat situace, v nichž lze využít více agentů
- Rozpoznat výhody použití více agentů oproti jednomu samostatnému agentovi.
- Porozumět základním stavebním prvkům implementace vzoru návrhu víceagentního systému.

Jaký je širší kontext?

*Více agentů je návrhový vzor, který umožňuje několika agentům spolupracovat na dosažení společného cíle*.

Tento vzor se široce používá v různých oblastech, například v robotice, autonomních systémech a distribuovaných výpočtech.

## Situace vhodné pro více agentů

V jakých situacích se tedy vyplatí použít více agentů? Existuje mnoho situací, v nichž je nasazení více agentů přínosné, zejména v těchto případech:

- **Rozsáhlé úlohy**: Rozsáhlé úlohy lze rozdělit na menší úkoly a přidělit různým agentům, což umožňuje paralelní zpracování a rychlejší dokončení. Příkladem je rozsáhlá úloha zpracování dat.
- **Složité úlohy**: Složité úlohy lze stejně jako rozsáhlé úlohy rozdělit na menší dílčí úkoly a přidělit různým agentům, z nichž každý se specializuje na konkrétní aspekt úlohy. Dobrým příkladem jsou autonomní vozidla, v nichž různí agenti zajišťují navigaci, detekci překážek a komunikaci s ostatními vozidly.
- **Rozmanité odborné znalosti**: Různí agenti mohou mít rozmanité odborné znalosti, a díky tomu mohou jednotlivé aspekty úlohy zvládat efektivněji než jediný agent. Dobrým příkladem je zdravotnictví, kde agenti mohou zajišťovat diagnostiku, plány léčby a sledování pacientů.

## Výhody použití více agentů oproti jednomu samostatnému agentovi

Systém s jedním agentem může dobře fungovat u jednoduchých úloh, ale pro složitější úlohy nabízí použití více agentů několik výhod:

- **Specializace**: Každý agent se může specializovat na konkrétní úlohu. Pokud se jeden agent na nic konkrétního nespecializuje, může sice zvládnout všechno, ale při řešení složité úlohy si nemusí vědět rady. Může například skončit u úkolu, pro který se nejméně hodí.
- **Škálovatelnost**: Systémy lze snadněji škálovat přidáváním dalších agentů než přetěžováním jediného agenta.
- **Odolnost proti chybám**: Pokud jeden agent selže, ostatní mohou pokračovat v práci, což zajišťuje spolehlivost systému.

Uveďme příklad: rezervace cesty pro uživatele. Systém s jedním agentem by musel zvládnout všechny aspekty procesu rezervace, od hledání letů po rezervaci hotelů a pronájem aut. Aby to agent zvládl sám, potřeboval by nástroje pro všechny tyto úkoly. Výsledkem by mohl být složitý monolitický systém, který se obtížně udržuje a škáluje. Naproti tomu systém s více agenty by mohl mít různé agenty specializované na hledání letů, rezervaci hotelů a pronájem aut. Systém by tak byl modulárnější, snadněji udržovatelný a škálovatelný.

Představte si rozdíl mezi cestovní kanceláří provozovanou jako malý rodinný podnik a cestovní kanceláří fungující jako franšíza. V malém rodinném podniku by jeden agent zajišťoval všechny aspekty rezervace cesty, zatímco ve franšíze by se jednotlivým aspektům rezervace věnovali různí agenti.

## Základní stavební prvky implementace vzoru návrhu víceagentního systému

Než budete moci implementovat vzor návrhu víceagentního systému, musíte porozumět jeho základním stavebním prvkům.

Ukažme si to konkrétněji na příkladu rezervace cesty pro uživatele. Základní stavební prvky by v tomto případě zahrnovaly:

- **Komunikace mezi agenty**: Agenti, kteří hledají lety, rezervují hotely a pronajímají auta, spolu musí komunikovat a sdílet informace o preferencích a omezeních uživatele. Je třeba rozhodnout o protokolech a metodách této komunikace. Konkrétně to znamená, že agent hledající lety musí komunikovat s agentem rezervujícím hotely, aby zajistili rezervaci hotelu na stejné termíny jako let. Agenti tedy musí sdílet informace o termínech cesty uživatele, a vy proto musíte rozhodnout, *kteří agenti si budou předávat informace a jakým způsobem*.
- **Mechanismy koordinace**: Agenti musí koordinovat své činnosti, aby byly splněny preference a omezení uživatele. Uživatel může například preferovat hotel v blízkosti letiště, zatímco omezením může být, že auta k pronájmu jsou k dispozici pouze na letišti. Agent rezervující hotely proto musí koordinovat svou činnost s agentem zajišťujícím pronájem aut, aby byly preference a omezení uživatele splněny. To znamená, že se musíte rozhodnout, *jak budou agenti koordinovat své činnosti*.
- **Architektura agentů**: Agenti musí mít vnitřní strukturu, která jim umožní rozhodovat se a učit se z interakcí s uživatelem. To znamená, že agent hledající lety musí mít vnitřní strukturu umožňující rozhodovat, které lety uživateli doporučí. Musíte se tedy rozhodnout, *jak se agenti budou rozhodovat a učit z interakcí s uživatelem*. Příkladem toho, jak se agent může učit a zlepšovat, je agent hledající lety, který může pomocí modelu strojového učení doporučovat uživateli lety na základě jeho předchozích preferencí.
- **Přehled o interakcích mezi více agenty**: Musíte mít přehled o tom, jak spolu jednotliví agenti interagují. K tomu potřebujete nástroje a techniky pro sledování činností a interakcí agentů. Může jít například o nástroje pro protokolování a monitorování, nástroje pro vizualizaci a metriky výkonu.
- **Vzory víceagentních systémů**: Pro implementaci víceagentních systémů existují různé vzory, například centralizované, decentralizované a hybridní architektury. Musíte zvolit vzor, který nejlépe odpovídá vašemu případu použití.
- **Člověk v procesu**: Ve většině případů bude součástí procesu člověk a agentům budete muset určit, kdy mají požádat o zásah člověka. Uživatel může například požádat o konkrétní hotel nebo let, které agenti nedoporučili, případně o potvrzení před rezervací letu či hotelu.

## Přehled o interakcích mezi více agenty

Je důležité mít přehled o tom, jak spolu jednotliví agenti interagují. Tento přehled je nezbytný pro ladění, optimalizaci a zajištění celkové efektivity systému. K tomu potřebujete nástroje a techniky pro sledování činností a interakcí agentů. Může jít například o nástroje pro protokolování a monitorování, nástroje pro vizualizaci a metriky výkonu.

Například při rezervaci cesty pro uživatele můžete mít řídicí panel, který zobrazuje stav každého agenta, preference a omezení uživatele i interakce mezi agenty. Na tomto panelu mohou být uvedeny termíny cesty uživatele, lety doporučené agentem pro lety, hotely doporučené hotelovým agentem a auta k pronájmu doporučená agentem pro pronájem aut. Získáte tak jasný přehled o tom, jak spolu agenti interagují a zda jsou preference a omezení uživatele splněny.

Podívejme se podrobněji na jednotlivé aspekty.

- **Nástroje pro protokolování a monitorování**: Měli byste zaznamenávat každou akci, kterou agent provede. Záznam může obsahovat informace o agentovi, který akci provedl, o provedené akci, době jejího provedení a jejím výsledku. Tyto informace pak lze využít k ladění, optimalizaci a dalším účelům.

- **Nástroje pro vizualizaci**: Nástroje pro vizualizaci vám mohou pomoci přehledněji zobrazit interakce mezi agenty. Můžete například vytvořit graf znázorňující tok informací mezi agenty. Pomůže vám to identifikovat úzká místa, neefektivitu a další problémy v systému.

- **Metriky výkonu**: Metriky výkonu vám mohou pomoci sledovat efektivitu víceagentního systému. Můžete například měřit dobu potřebnou k dokončení úlohy, počet úloh dokončených za jednotku času a přesnost doporučení agentů. Tyto informace vám pomohou odhalit oblasti vhodné ke zlepšení a optimalizovat systém.

## Vzory víceagentních systémů

Pojďme se podívat na konkrétní vzory, které můžeme použít k vytváření víceagentních aplikací. Zvažte například tyto zajímavé vzory:

### Skupinový chat

Tento vzor se hodí, když chcete vytvořit aplikaci skupinového chatu, v níž spolu mohou komunikovat různí agenti. Typickými případy použití jsou týmová spolupráce, zákaznická podpora a sociální sítě.

V tomto vzoru každý agent zastupuje jednoho uživatele ve skupinovém chatu a agenti si vyměňují zprávy prostřednictvím komunikačního protokolu. Mohou posílat zprávy do skupinového chatu, přijímat zprávy ze skupinového chatu a odpovídat na zprávy ostatních agentů.

Tento vzor lze implementovat pomocí centralizované architektury, v níž jsou všechny zprávy směrovány přes centrální server, nebo decentralizované architektury, v níž se zprávy vyměňují přímo.

![Skupinový chat](../../../translated_images/cs/multi-agent-group-chat.ec10f4cde556babd.webp)

### Předání úkolu

Tento vzor se hodí, když chcete vytvořit aplikaci, v níž si mohou různí agenti předávat úkoly.

Typickými případy použití tohoto vzoru jsou zákaznická podpora, správa úkolů a automatizace pracovních postupů.

V tomto vzoru každý agent představuje úkol nebo krok pracovního postupu a agenti si mohou předávat úkoly podle předem stanovených pravidel.

![Předání](../../../translated_images/cs/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Kolaborativní filtrování

Tento vzor se hodí, když chcete vytvořit aplikaci, v níž mohou různí agenti spolupracovat na doporučeních pro uživatele.

Více agentů může spolupracovat proto, že každý z nich může mít jiné odborné znalosti a různým způsobem přispívat k procesu doporučování.

Uveďme příklad uživatele, který chce doporučit nejlepší akcii ke koupi na akciovém trhu.

- **Odborník na dané odvětví**:. Jeden agent může být odborníkem na konkrétní odvětví.
- **Technická analýza**: Další agent může být odborníkem na technickou analýzu.
- **Fundamentální analýza**: a další agent může být odborníkem na fundamentální analýzu. Díky spolupráci mohou tito agenti uživateli poskytnout komplexnější doporučení.

![Doporučení](../../../translated_images/cs/multi-agent-filtering.d959cb129dc9f608.webp)

## Scénář: Proces vrácení peněz

Představte si situaci, kdy se zákazník snaží získat zpět peníze za produkt. Do procesu může být zapojeno několik agentů, ale rozdělme je na agenty určené pro tento proces a obecné agenty, které lze využít i v jiných procesech.

**Agenti určení pro proces vrácení peněz**:

Do procesu vrácení peněz mohou být zapojeni například tito agenti:

- **Agent zákazníka**: Tento agent zastupuje zákazníka a odpovídá za zahájení procesu vrácení peněz.
- **Agent prodejce**: Tento agent zastupuje prodejce a odpovídá za zpracování vrácení peněz.
- **Platební agent**: Tento agent zastupuje platební proces a odpovídá za vrácení platby zákazníkovi.
- **Agent pro řešení problémů**: Tento agent zastupuje proces řešení problémů a odpovídá za vyřešení případných potíží během procesu vrácení peněz.
- **Agent pro dodržování předpisů**: Tento agent zastupuje proces zajištění souladu s předpisy a odpovídá za to, že proces vrácení peněz dodržuje příslušné předpisy a zásady.

**Obecní agenti**:

Tyto agenty lze využít i v dalších částech vašeho podnikání.

- **Agent pro dopravu**: Tento agent zastupuje proces dopravy a odpovídá za odeslání produktu zpět prodejci. Lze ho využít jak při vrácení peněz, tak například při běžném doručení produktu zakoupeného zákazníkem.
- **Agent pro zpětnou vazbu**: Tento agent zastupuje proces získávání zpětné vazby a odpovídá za její shromažďování od zákazníků. Zpětnou vazbu lze získat kdykoli, nejen během procesu vrácení peněz.
- **Agent pro eskalaci**: Tento agent zastupuje proces eskalace a odpovídá za předávání problémů na vyšší úroveň podpory. Tento typ agenta můžete použít v jakémkoli procesu, v němž je třeba problém eskalovat.
- **Agent pro oznámení**: Tento agent zastupuje proces zasílání oznámení a odpovídá za informování zákazníka v různých fázích procesu vrácení peněz.
- **Analytický agent**: Tento agent zastupuje analytický proces a odpovídá za analýzu dat souvisejících s procesem vrácení peněz.
- **Auditní agent**: Tento agent zastupuje proces auditu a odpovídá za kontrolu procesu vrácení peněz, aby se zajistilo, že probíhá správně.
- **Agent pro vytváření sestav**: Tento agent zastupuje proces vytváření sestav a odpovídá za generování sestav o procesu vrácení peněz.
- **Znalostní agent**: Tento agent zastupuje proces správy znalostí a odpovídá za udržování znalostní báze informací souvisejících s procesem vrácení peněz. Může mít znalosti nejen o vracení peněz, ale také o dalších částech vašeho podnikání.
- **Bezpečnostní agent**: Tento agent zastupuje bezpečnostní proces a odpovídá za zajištění bezpečnosti procesu vrácení peněz.
- **Agent pro kvalitu**: Tento agent zastupuje proces řízení kvality a odpovídá za zajištění kvality procesu vrácení peněz.

Výše jsme uvedli poměrně mnoho agentů, a to jak těch určených pro proces vrácení peněz, tak obecných agentů, které lze využít i v jiných částech vašeho podnikání. Doufáme, že vám to pomůže představit si, jak vybírat agenty pro svůj víceagentní systém.

## Zadání

Navrhněte systém s více agenty pro proces zákaznické podpory. Určete, kteří agenti se procesu účastní, jaké mají role a odpovědnosti a jak spolu komunikují. Zvažte jak agenty specifické pro proces zákaznické podpory, tak obecné agenty, které lze využít i v jiných částech vašeho podnikání.

> Než si přečtete následující řešení, chvíli se zamyslete; možná budete potřebovat více agentů, než si myslíte.

> TIP: Zamyslete se nad různými fázemi procesu zákaznické podpory a zvažte také agenty potřebné pro jakýkoli systém.

## Řešení

[Řešení](./solution/solution.md)

## Ověření znalostí

### Otázka 1

Který scénář se nejlépe hodí pro systém s více agenty?

- [ ] A1: Podpora prostřednictvím bota odpovídá na běžné otázky pomocí jedné znalostní báze a malé sady nástrojů.
- [ ] A2: Pracovní postup pro vracení peněz vyžaduje samostatné role pro odhalování podvodů, platby a dodržování předpisů, z nichž každá má vlastní nástroje, a jejich výsledky je třeba koordinovat.
- [ ] A3: Stejný jednoduchý požadavek na klasifikaci přichází tisíckrát za hodinu.

### Otázka 2

Kdy je obvykle lepší volbou jediný agent?

- [ ] A1: Úkol lze zvládnout pomocí jediné sady pokynů a nástrojů, bez předávání specialistům.
- [ ] A2: Agent má přístup k více než jednomu nástroji.
- [ ] A3: Pracovní postup vyžaduje samostatné role s různými oprávněními a nezávislými auditními záznamy.

[Řešení kvízu](./solution/solution-quiz.md)

## Shrnutí

V této lekci jsme se věnovali návrhovému vzoru s více agenty, včetně scénářů, pro které je vhodný, výhod použití více agentů oproti jedinému agentovi, základních stavebních prvků pro implementaci tohoto návrhového vzoru a způsobů, jak sledovat vzájemnou komunikaci více agentů.

### Máte další otázky k návrhovému vzoru s více agenty?

Připojte se k [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, navštivte konzultační hodiny a získejte odpovědi na otázky týkající se agentů AI.

## Další zdroje

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentace k Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Agentní návrhové vzory</a>


## Předchozí lekce

[Návrh plánování](../07-planning-design/README.md)

## Následující lekce

[Metakognice v agentech AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->