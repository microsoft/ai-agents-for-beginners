[![Návrh více agentů](../../../translated_images/cs/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

# Návrhové vzory pro více agentů

Jakmile začnete pracovat na projektu, který zahrnuje více agentů, budete muset zvážit návrhový vzor pro více agentů. Nemusí však být hned jasné, kdy přejít k více agentům a jaké to přináší výhody.

## Úvod

[Poznámkový blok pro více agentů](./code_samples/08-python-agent-framework.ipynb) používá jedno nasazení Foundry pro všechny agenty. Dokončete [nastavení kurzu](../00-course-setup/README.md#verify-your-setup); pro tento poznámkový blok není potřeba připojení k Bingu.

V této lekci se pokusíme zodpovědět následující otázky:

- Pro jaké scénáře se hodí více agentů?
- Jaké jsou výhody použití více agentů oproti jedinému agentovi, který plní více úkolů?
- Jaké jsou základní stavební kameny implementace návrhového vzoru pro více agentů?
- Jak můžeme zjistit, jak spolu jednotliví agenti komunikují?

## Cíle výuky

Po absolvování této lekce byste měli být schopni:

- Určit scénáře, pro které se hodí více agentů
- Rozpoznat výhody použití více agentů oproti jedinému agentovi.
- Porozumět základním stavebním kamenům implementace návrhového vzoru pro více agentů.

Jaký je širší kontext?

*Více agentů je návrhový vzor, který umožňuje několika agentům spolupracovat na dosažení společného cíle*.

Tento vzor se široce používá v různých oblastech, včetně robotiky, autonomních systémů a distribuovaných výpočtů.

## Scénáře vhodné pro více agentů

Pro jaké scénáře je tedy použití více agentů vhodné? Existuje mnoho scénářů, ve kterých je nasazení více agentů přínosné, zejména v následujících případech:

- **Velké objemy práce**: Velké objemy práce lze rozdělit na menší úkoly a přiřadit je různým agentům, což umožňuje paralelní zpracování a rychlejší dokončení. Příkladem je rozsáhlá úloha zpracování dat.
- **Složité úkoly**: Složité úkoly lze stejně jako velké objemy práce rozdělit na menší dílčí úkoly a přiřadit je různým agentům, z nichž každý se specializuje na konkrétní aspekt úkolu. Dobrým příkladem jsou autonomní vozidla, kde různí agenti zajišťují navigaci, detekci překážek a komunikaci s ostatními vozidly.
- **Různorodé odborné znalosti**: Různí agenti mohou mít rozmanité odborné znalosti, díky nimž dokážou efektivněji než jediný agent řešit různé aspekty úkolu. Dobrým příkladem je zdravotnictví, kde agenti mohou zajišťovat diagnostiku, léčebné plány a sledování pacientů.

## Výhody použití více agentů oproti jedinému agentovi

Systém s jediným agentem může dobře fungovat u jednoduchých úkolů, ale u složitějších úkolů přináší použití více agentů několik výhod:

- **Specializace**: Každý agent se může specializovat na konkrétní úkol. Pokud se jediný agent na nic specializuje, dokáže sice všechno, ale při řešení složitého úkolu může být zmatený. Může například nakonec provádět úkol, pro který se nehodí nejlépe.
- **Škálovatelnost**: Systémy lze snadněji škálovat přidáváním dalších agentů než přetěžováním jediného agenta.
- **Odolnost proti chybám**: Pokud jeden agent selže, ostatní mohou pokračovat v činnosti, což zajišťuje spolehlivost systému.

Uveďme si příklad: uživateli rezervujeme cestu. Systém s jediným agentem by musel zvládat všechny aspekty procesu rezervace, od hledání letů až po rezervaci hotelů a pronájem aut. Aby to jediný agent zvládl, potřeboval by nástroje pro řešení všech těchto úkolů. Výsledkem by mohl být složitý monolitický systém, který se obtížně udržuje a škáluje. Systém s více agenty by naopak mohl mít samostatné agenty specializované na vyhledávání letů, rezervaci hotelů a pronájem aut. Systém by tak byl modulárnější, snadněji udržovatelný a škálovatelný.

Porovnejme to s cestovní kanceláří provozovanou jako malý rodinný podnik a s cestovní kanceláří provozovanou jako franšíza. V malém rodinném podniku by jeden agent zajišťoval všechny aspekty procesu rezervace cesty, zatímco ve franšíze by různí agenti zajišťovali různé aspekty tohoto procesu.

## Základní stavební kameny implementace návrhového vzoru pro více agentů

Než budete moci implementovat návrhový vzor pro více agentů, musíte porozumět základním stavebním kamenům, z nichž se tento vzor skládá.

Uveďme si to konkrétněji na příkladu rezervace cesty pro uživatele. V tomto případě by mezi základní stavební kameny patřily:

- **Komunikace mezi agenty**: Agenti zajišťující vyhledávání letů, rezervaci hotelů a pronájem aut spolu musí komunikovat a sdílet informace o uživatelových preferencích a omezeních. Musíte rozhodnout o protokolech a metodách této komunikace. Konkrétně to znamená, že agent vyhledávající lety musí komunikovat s agentem rezervujícím hotely, aby zajistil rezervaci hotelu na stejné termíny jako let. Agenti tedy musí sdílet informace o termínech cesty uživatele, což znamená, že se musíte rozhodnout, *kteří agenti sdílejí informace a jakým způsobem je sdílejí*.
- **Mechanismy koordinace**: Agenti musí koordinovat své činnosti, aby byly splněny uživatelovy preference a omezení. Uživatel může například upřednostňovat hotel blízko letiště, zatímco omezením může být, že půjčovny aut jsou k dispozici pouze na letišti. To znamená, že agent rezervující hotely musí koordinovat svou činnost s agentem zajišťujícím pronájem aut, aby byly splněny uživatelovy preference a omezení. Musíte se tedy rozhodnout, *jak budou agenti koordinovat své činnosti*.
- **Architektura agentů**: Agenti potřebují vnitřní strukturu, která jim umožní rozhodovat se a učit se z interakcí s uživatelem. To znamená, že agent vyhledávající lety musí mít vnitřní strukturu umožňující rozhodovat o tom, které lety uživateli doporučí. Musíte se tedy rozhodnout, *jak se budou agenti rozhodovat a učit z interakcí s uživatelem*. Příkladem toho, jak se agent může učit a zlepšovat, je agent vyhledávající lety, který používá model strojového učení k doporučování letů uživateli na základě jeho předchozích preferencí.
- **Přehled o interakcích mezi agenty**: Musíte mít přehled o tom, jak spolu jednotliví agenti komunikují. To znamená, že potřebujete nástroje a techniky pro sledování činností a interakcí agentů. Může jít o nástroje pro zaznamenávání a monitorování, vizualizační nástroje a výkonnostní metriky.
- **Vzory pro více agentů**: Existují různé vzory pro implementaci systémů s více agenty, například centralizované, decentralizované a hybridní architektury. Musíte se rozhodnout, který vzor nejlépe odpovídá vašemu případu použití.
- **Člověk v procesu**: Ve většině případů bude člověk součástí procesu a budete muset agentům určit, kdy mají požádat o lidský zásah. Může jít například o situaci, kdy uživatel požaduje konkrétní hotel nebo let, který agenti nedoporučili, nebo chce před rezervací letu či hotelu potvrdit svůj výběr.

## Přehled o interakcích mezi agenty

Je důležité mít přehled o tom, jak spolu jednotliví agenti komunikují. Tento přehled je zásadní pro ladění, optimalizaci a zajištění celkové efektivity systému. K tomu potřebujete nástroje a techniky pro sledování činností a interakcí agentů. Může jít o nástroje pro zaznamenávání a monitorování, vizualizační nástroje a výkonnostní metriky.

Když například uživateli rezervujete cestu, můžete mít řídicí panel, který zobrazuje stav každého agenta, uživatelovy preference a omezení a interakce mezi agenty. Na tomto panelu by se mohly zobrazovat termíny cesty uživatele, lety doporučené agentem pro lety, hotely doporučené hotelovým agentem a auta doporučená agentem pro pronájem aut. Získáte tak jasnou představu o tom, jak spolu agenti komunikují a zda jsou uživatelovy preference a omezení splněny.

Podívejme se na jednotlivé aspekty podrobněji.

- **Nástroje pro zaznamenávání a monitorování**: Je vhodné zaznamenávat každou činnost, kterou agent provede. Záznam může obsahovat informace o agentovi, který činnost provedl, o provedené činnosti, čase jejího provedení a jejím výsledku. Tyto informace lze následně využít k ladění, optimalizaci a dalším účelům.

- **Vizualizační nástroje**: Vizualizační nástroje vám pomohou intuitivněji zobrazit interakce mezi agenty. Můžete například použít graf znázorňující tok informací mezi agenty. Díky tomu můžete odhalit úzká místa, neefektivitu a další problémy systému.

- **Výkonnostní metriky**: Výkonnostní metriky vám pomohou sledovat efektivitu systému s více agenty. Můžete například sledovat dobu potřebnou k dokončení úkolu, počet úkolů dokončených za jednotku času a přesnost doporučení agentů. Tyto informace vám pomohou určit oblasti, které je třeba zlepšit, a optimalizovat systém.

## Vzory pro více agentů

Podívejme se na několik konkrétních vzorů, které můžeme použít k vytváření aplikací s více agenty. Zde je několik zajímavých vzorů, které stojí za zvážení:

### Skupinový chat

Tento vzor se hodí, když chcete vytvořit aplikaci skupinového chatu, ve které spolu může komunikovat více agentů. Mezi typické případy použití tohoto vzoru patří týmová spolupráce, zákaznická podpora a sociální sítě.

V tomto vzoru každý agent představuje uživatele skupinového chatu a zprávy se mezi agenty vyměňují pomocí komunikačního protokolu. Agenti mohou do skupinového chatu odesílat zprávy, přijímat z něj zprávy a odpovídat na zprávy ostatních agentů.

Tento vzor lze implementovat pomocí centralizované architektury, ve které jsou všechny zprávy směrovány přes centrální server, nebo decentralizované architektury, ve které se zprávy vyměňují přímo.

![Skupinový chat](../../../translated_images/cs/multi-agent-group-chat.ec10f4cde556babd.webp)

### Předání

Tento vzor se hodí, když chcete vytvořit aplikaci, ve které si mohou agenti vzájemně předávat úkoly.

Mezi typické případy použití tohoto vzoru patří zákaznická podpora, správa úkolů a automatizace pracovních postupů.

V tomto vzoru každý agent představuje úkol nebo krok pracovního postupu a agenti si mohou předávat úkoly na základě předem stanovených pravidel.

![Předání](../../../translated_images/cs/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Kolaborativní filtrování

Tento vzor se hodí, když chcete vytvořit aplikaci, ve které může více agentů spolupracovat na vytváření doporučení pro uživatele.

Spolupráce více agentů je užitečná proto, že každý agent může mít jiné odborné znalosti a různými způsoby přispívat k vytváření doporučení.

Uveďme si příklad uživatele, který chce doporučit nejlepší akcii ke koupi na akciovém trhu.

- **Odborník na odvětví**:. Jeden agent může být odborníkem na konkrétní odvětví.
- **Technická analýza**: Další agent může být odborníkem na technickou analýzu.
- **Fundamentální analýza**: A další agent může být odborníkem na fundamentální analýzu. Díky spolupráci mohou tito agenti uživateli poskytnout komplexnější doporučení.

![Doporučení](../../../translated_images/cs/multi-agent-filtering.d959cb129dc9f608.webp)

## Scénář: Proces vrácení peněz

Představme si situaci, kdy se zákazník snaží získat peníze zpět za produkt. Do tohoto procesu může být zapojeno poměrně dost agentů, ale rozdělme je na agenty určené přímo pro tento proces a obecné agenty, které lze využít i v jiných procesech.

**Agenti určení pro proces vrácení peněz**:

Níže uvádíme několik agentů, kteří by se mohli zapojit do procesu vrácení peněz:

- **Agent zákazníka**: Tento agent zastupuje zákazníka a odpovídá za zahájení procesu vrácení peněz.
- **Agent prodejce**: Tento agent zastupuje prodejce a odpovídá za zpracování vrácení peněz.
- **Platební agent**: Tento agent zastupuje platební proces a odpovídá za vrácení platby zákazníkovi.
- **Agent pro řešení problémů**: Tento agent zastupuje proces řešení problémů a odpovídá za řešení případných potíží, které vzniknou během procesu vrácení peněz.
- **Agent pro dodržování předpisů**: Tento agent zastupuje proces zajištění souladu a odpovídá za zajištění toho, aby proces vrácení peněz probíhal v souladu s předpisy a zásadami.

**Obecní agenti**:

Tyto agenty mohou využívat i jiné části vašeho podniku.

- **Přepravní agent**: Tento agent zastupuje přepravní proces a odpovídá za odeslání produktu zpět prodejci. Lze jej využít jak při vrácení peněz, tak například při běžné přepravě produktu zakoupeného zákazníkem.
- **Agent pro zpětnou vazbu**: Tento agent zastupuje proces získávání zpětné vazby a odpovídá za její shromažďování od zákazníka. Zpětnou vazbu lze získávat kdykoli, nejen během procesu vrácení peněz.
- **Agent pro eskalaci**: Tento agent zastupuje proces eskalace a odpovídá za předávání problémů na vyšší úroveň podpory. Tento typ agenta můžete použít v jakémkoli procesu, ve kterém potřebujete problém eskalovat.
- **Notifikační agent**: Tento agent zastupuje proces zasílání oznámení a odpovídá za odesílání oznámení zákazníkovi v různých fázích procesu vrácení peněz.
- **Analytický agent**: Tento agent zastupuje analytický proces a odpovídá za analýzu dat souvisejících s procesem vrácení peněz.
- **Auditní agent**: Tento agent zastupuje proces auditu a odpovídá za audit procesu vrácení peněz, aby se zajistilo, že probíhá správně.
- **Reportingový agent**: Tento agent zastupuje proces vytváření reportů a odpovídá za tvorbu reportů o procesu vrácení peněz.
- **Znalostní agent**: Tento agent zastupuje proces správy znalostí a odpovídá za udržování znalostní báze s informacemi souvisejícími s procesem vrácení peněz. Tento agent může mít znalosti jak o vracení peněz, tak o dalších částech vašeho podniku.
- **Bezpečnostní agent**: Tento agent zastupuje bezpečnostní proces a odpovídá za zajištění bezpečnosti procesu vrácení peněz.
- **Agent kvality**: Tento agent zastupuje proces zajištění kvality a odpovídá za zajištění kvality procesu vrácení peněz.

Výše jsme uvedli poměrně dost agentů, a to jak těch určených přímo pro proces vrácení peněz, tak obecných agentů, které lze využít i v jiných částech vašeho podniku. Doufejme, že vám to pomůže představit si, jak se rozhodnout, které agenty ve svém systému s více agenty použít.

## Zadání

Navrhněte systém s více agenty pro proces zákaznické podpory. Určete agenty zapojené do procesu, jejich role a odpovědnosti a způsob, jakým spolu vzájemně komunikují. Zvažte jak agenty specifické pro proces zákaznické podpory, tak obecné agenty, které lze využít i v jiných částech vašeho podnikání.

> Než si přečtete následující řešení, zamyslete se nad tím; možná budete potřebovat více agentů, než si myslíte.

> TIP: Zamyslete se nad různými fázemi procesu zákaznické podpory a také nad agenty potřebnými pro jakýkoli systém.

## Řešení

[Řešení](./solution/solution.md)

## Ověření znalostí

### Otázka 1

Který scénář je nejvhodnější pro systém s více agenty?

- [ ] A1: Bot podpory odpovídá na běžné otázky pomocí jedné znalostní báze a malé sady nástrojů.
- [ ] A2: Pracovní postup pro vrácení peněz vyžaduje samostatné role pro odhalování podvodů, platby a dodržování předpisů, z nichž každá má vlastní nástroje, a jejich výsledky je třeba koordinovat.
- [ ] A3: Stejný jednoduchý požadavek na klasifikaci přichází tisíckrát za hodinu.

### Otázka 2

Kdy je obvykle lepší volbou jediný agent?

- [ ] A1: Úkol lze zvládnout pomocí jedné sady pokynů a nástrojů, bez předávání mezi specialisty.
- [ ] A2: Agent má přístup k více než jednomu nástroji.
- [ ] A3: Pracovní postup vyžaduje samostatné role s různými oprávněními a nezávislými auditními záznamy.

[Řešení kvízu](./solution/solution-quiz.md)

## Shrnutí

V této lekci jsme se podívali na návrhový vzor systému s více agenty, včetně scénářů, ve kterých je použití více agentů vhodné, výhod používání více agentů oproti jedinému agentovi, stavebních prvků implementace tohoto návrhového vzoru a způsobů, jak získat přehled o vzájemné interakci více agentů.

### Máte další otázky k návrhovému vzoru systému s více agenty?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde se můžete setkat s dalšími studenty, účastnit se konzultačních hodin a získat odpovědi na otázky týkající se agentů AI.

## Další zdroje

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentace k Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Návrhové vzory pro agentní systémy</a>


## Předchozí lekce

[Návrh plánování](../07-planning-design/README.md)

## Následující lekce

[Metakognice u agentů AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->