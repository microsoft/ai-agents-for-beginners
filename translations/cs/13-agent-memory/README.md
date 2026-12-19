# Paměť pro AI agenty 
[![Paměť agentů](../../../translated_images/cs/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Při diskusi o jedinečných výhodách vytváření AI agentů se mluví především o dvou věcech: schopnosti používat nástroje k plnění úkolů a schopnosti se postupem času zlepšovat. Paměť je základem tvorby agentů, kteří se dokážou sami zdokonalovat a poskytovat uživatelům lepší zážitky.

V této lekci se podíváme na to, co paměť pro AI agenty znamená, jak ji můžeme spravovat a využívat ve prospěch našich aplikací.

## Úvod

Tato lekce se zaměří na:

• **Porozumění paměti AI agentů**: Co je paměť a proč je pro agenty nezbytná.

• **Implementace a ukládání paměti**: Praktické způsoby, jak do AI agentů přidat funkce paměti se zaměřením na krátkodobou a dlouhodobou paměť.

• **Vytváření AI agentů, kteří se sami zdokonalují**: Jak paměť agentům umožňuje učit se z předchozích interakcí a postupem času se zlepšovat.

## Dostupné implementace

Tato lekce obsahuje dva obsáhlé výukové kurzy v podobě notebooků:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Implementuje paměť pomocí Mem0 a Azure AI Search s Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Implementuje strukturovanou paměť pomocí Cognee, která automaticky vytváří znalostní graf podložený vektorizovanými reprezentacemi, vizualizuje jej a umožňuje inteligentní vyhledávání

## Cíle výuky

Po dokončení této lekce budete vědět, jak:

• **Rozlišovat mezi různými typy paměti AI agentů**, včetně pracovní, krátkodobé a dlouhodobé paměti i specializovaných forem, jako jsou paměť persony a epizodická paměť.

• **Implementovat a spravovat krátkodobou a dlouhodobou paměť AI agentů** pomocí Microsoft Agent Framework a nástrojů, jako jsou Mem0, Cognee a Whiteboard memory, a integrovat ji s Azure AI Search.

• **Porozumět principům, na kterých jsou založeni AI agenti, kteří se sami zdokonalují** a tomu, jak systémy robustní správy paměti přispívají k průběžnému učení a přizpůsobování.

## Porozumění paměti AI agentů

V zásadě **se pamětí AI agentů rozumějí mechanismy, které jim umožňují uchovávat a vybavovat si informace**. Tyto informace mohou zahrnovat konkrétní podrobnosti konverzace, uživatelské preference, předchozí akce nebo dokonce naučené vzorce.

Bez paměti jsou aplikace AI často bezstavové, což znamená, že každá interakce začíná od nuly. Výsledkem je opakující se a frustrující uživatelská zkušenost, kdy agent „zapomíná“ předchozí kontext nebo preference.

### Proč je paměť důležitá?

inteligence agenta úzce souvisí s jeho schopností vybavovat si a využívat minulé informace. Paměť agentům umožňuje být:

• **Reflexivní**: Učí se z minulých akcí a jejich výsledků.

• **Interaktivní**: Udržují kontext během probíhající konverzace.

• **Proaktivní a reaktivní**: Předvídají potřeby nebo vhodně reagují na základě historických dat.

• **Autonomní**: Fungují samostatněji díky využívání uložených znalostí.

Cílem implementace paměti je, aby agenti byli **spolehlivější a schopnější**.

### Typy paměti

#### Pracovní paměť

Představte si ji jako poznámkový papír, který agent používá během jediného probíhajícího úkolu nebo myšlenkového procesu. Uchovává bezprostřední informace potřebné k výpočtu dalšího kroku.

U AI agentů pracovní paměť často zachycuje nejdůležitější informace z konverzace, i když je celá historie chatu dlouhá nebo zkrácená. Zaměřuje se na získávání klíčových prvků, jako jsou požadavky, návrhy, rozhodnutí a akce.

**Příklad pracovní paměti**

U agenta pro rezervaci cest může pracovní paměť zachytit aktuální požadavek uživatele, například „Chci si rezervovat cestu do Paříže“. Tento konkrétní požadavek se uchovává v bezprostředním kontextu agenta a řídí aktuální interakci.

#### Krátkodobá paměť

Tento typ paměti uchovává informace po dobu jedné konverzace nebo relace. Jde o kontext aktuálního chatu, který agentovi umožňuje odkazovat na předchozí části dialogu.

V ukázkách Python SDK pro [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) to odpovídá `AgentSession`, vytvořené pomocí `agent.create_session()`. Relace je vestavěná krátkodobá paměť frameworku: při opětovném použití stejné relace zachovává dostupný kontext konverzace, ale po jejím ukončení nebo restartování aplikace se tento kontext neuchovává. Pro fakta a preference, které je třeba zachovat i mezi relacemi, použijte dlouhodobou paměť, obvykle prostřednictvím databáze, vektorového indexu nebo jiného trvalého úložiště.

**Příklad krátkodobé paměti**

Když se uživatel zeptá „Kolik by stál let do Paříže?“ a poté naváže otázkou „A co ubytování tam?“, krátkodobá paměť zajistí, že agent ví, že „tam“ označuje „Paříž“, a to v rámci téže konverzace.

#### Dlouhodobá paměť

Jde o informace, které se uchovávají napříč více konverzacemi nebo relacemi. Agentům umožňují po delší dobu pamatovat si uživatelské preference, historické interakce nebo obecné znalosti. To je důležité pro personalizaci.

**Příklad dlouhodobé paměti**

Dlouhodobá paměť může uchovávat informaci, že „Ben rád lyžuje a věnuje se outdoorovým aktivitám, má rád kávu s výhledem na hory a kvůli dřívějšímu zranění se chce vyhnout náročným sjezdovkám“. Tyto informace získané z předchozích interakcí ovlivňují doporučení při budoucím plánování cest, díky čemuž jsou vysoce personalizovaná.

#### Paměť persony

Tento specializovaný typ paměti pomáhá agentovi vytvořit si stálou „osobnost“ neboli „personu“. Agent si díky ní může pamatovat podrobnosti o sobě nebo své zamýšlené roli, takže jsou interakce plynulejší a cílenější.

**Příklad paměti persony**
Pokud je cestovní agent navržen jako „odborník na plánování lyžařských výletů“, může paměť persony tuto roli upevňovat a ovlivňovat jeho odpovědi tak, aby odpovídaly tónu a znalostem odborníka.

#### Pracovní postup/Epizodická paměť

Tato paměť ukládá posloupnost kroků, které agent provádí při plnění složitého úkolu, včetně úspěchů i neúspěchů. Podobá se vzpomínání na konkrétní „epizody“ neboli předchozí zkušenosti, ze kterých se lze poučit.

**Příklad epizodické paměti**

Pokud se agent pokusil rezervovat konkrétní let, ale kvůli nedostupnosti se mu to nepodařilo, epizodická paměť může toto selhání zaznamenat. Při dalším pokusu pak agent může vyzkoušet jiné lety nebo uživatele o problému informovat s lepší znalostí věci.

#### Paměť entit

Zahrnuje extrakci a zapamatování konkrétních entit (jako jsou lidé, místa nebo věci) a událostí z konverzací. Umožňuje agentovi vytvořit strukturované porozumění klíčovým probíraným prvkům.

**Příklad paměti entit**

Z konverzace o minulé cestě může agent extrahovat entity „Paříž“, „Eiffelova věž“ a „večeře v restauraci Le Chat Noir“. Při budoucí interakci si může vybavit „Le Chat Noir“ a nabídnout, že tam znovu provede rezervaci.

#### Strukturované RAG (generování s rozšířeným vyhledáváním)

Ačkoli je RAG širší technika, „strukturované RAG“ je zde zdůrazněno jako výkonná technologie paměti. Extrahuje z různých zdrojů husté, strukturované informace, například z (konverzací, e-mailů a obrázků,) a využívá je ke zvýšení přesnosti, úplnosti a rychlosti odpovědí. Na rozdíl od klasického RAG, které se spoléhá pouze na sémantickou podobnost, strukturované RAG pracuje s vnitřní strukturou informací.

**Příklad strukturovaného RAG**

Namísto pouhého porovnávání klíčových slov může strukturované RAG z e-mailu analyzovat podrobnosti letu, jako jsou (cílová destinace, datum, čas a letecká společnost,) a uložit je strukturovaným způsobem. To umožňuje přesné dotazy, například „Jaký let jsem si v úterý rezervoval do Paříže?“

## Implementace a ukládání paměti

Implementace paměti pro AI agenty zahrnuje systematický proces **správy paměti,**, který zahrnuje vytváření, ukládání, vyhledávání, začleňování a aktualizaci informací, a dokonce i jejich „zapomínání“ (nebo mazání) . Vyhledávání je obzvlášť důležitou součástí.

### Specializované nástroje pro paměť

#### Mem0

Jedním ze způsobů, jak ukládat a spravovat paměť agenta, je používat specializované nástroje, jako je Mem0. Mem0 funguje jako vrstva trvalé paměti, která agentům umožňuje vybavovat si relevantní interakce, ukládat uživatelské preference a faktický kontext a postupem času se učit z úspěchů i neúspěchů. Jde o to, že bezstavoví agenti se díky tomu mění na stavové.

Funguje prostřednictvím **dvoufázového procesu správy paměti: extrakce a aktualizace.**. Zprávy přidané do vlákna agenta se nejprve odesílají do služby Mem0, která využívá velký jazykový model (LLM) ke shrnutí historie konverzace a extrakci nových vzpomínek. V následující fázi aktualizace řízené LLM se určí, zda se mají tyto vzpomínky přidat, upravit nebo odstranit, a uloží se do hybridního úložiště dat, které může zahrnovat vektorové, grafové a klíč-hodnota databáze. Systém podporuje také různé typy paměti a může využívat grafovou paměť ke správě vztahů mezi entitami.

#### Cognee

Dalším účinným přístupem je použití nástroje **Cognee,**, open source sémantické paměti pro AI agenty, která převádí strukturovaná i nestrukturovaná data na prohledávatelné znalostní grafy podložené vektorizovanými reprezentacemi. Cognee nabízí **architekturu se dvěma úložišti,** která kombinuje vyhledávání podle vektorové podobnosti se vztahy v grafu. Agentům tak umožňuje chápat nejen to, které informace jsou si podobné, ale i to, jak spolu jednotlivé pojmy souvisejí.

Vyniká v oblasti **hybridního vyhledávání,** které kombinuje vektorovou podobnost, strukturu grafu a uvažování LLM – od vyhledávání nezpracovaných úseků až po odpovídání na otázky s využitím grafu. Systém uchovává **živou paměť,** která se vyvíjí a rozrůstá, přičemž zůstává prohledávatelná jako jeden propojený graf a podporuje krátkodobý kontext relace i dlouhodobou trvalou paměť.

Výukový kurz v notebooku Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) ukazuje, jak vytvořit tuto sjednocenou vrstvu paměti. Obsahuje praktické příklady načítání různorodých zdrojů dat, vizualizace znalostního grafu a dotazování pomocí různých strategií vyhledávání přizpůsobených konkrétním potřebám agentů.

### Ukládání paměti pomocí RAG

Kromě specializovaných nástrojů pro paměť, jako je Mem0, můžete využít robustní vyhledávací služby, například **Azure AI Search, jakožto backend pro ukládání a vyhledávání vzpomínek,**, zejména u strukturovaného RAG.

Díky tomu můžete odpovědi agenta opřít o vlastní data a zajistit tak jejich větší relevanci a přesnost. Azure AI Search lze použít k ukládání vzpomínek uživatelů týkajících se cestování, katalogů produktů nebo jiných oborově specifických znalostí.

Azure AI Search podporuje funkce, jako je **strukturované RAG,**, které vyniká při extrakci a vyhledávání hustých, strukturovaných informací z rozsáhlých datových sad, například z historie konverzací, e-mailů nebo dokonce obrázků. Ve srovnání s tradičním dělením textu na úseky a vytvářením jejich vektorizovaných reprezentací tak dosahuje „nadlidské přesnosti a úplnosti“ při vyhledávání.

## Vytváření AI agentů, kteří se sami zdokonalují

Běžný vzorec pro agenty, kteří se sami zdokonalují, spočívá v zavedení **"znalostního agenta."**. Tento samostatný agent sleduje hlavní konverzaci mezi uživatelem a primárním agentem. Jeho úkolem je:

1. **Identifikovat cenné informace**: Určit, zda stojí za to uložit některou část konverzace jako obecnou znalost nebo konkrétní uživatelskou preferenci.

2. **Extrahovat a shrnout**: Vytěžit z konverzace zásadní poznatek nebo preferenci.

3. **Uložit do znalostní báze**: Uchovat extrahované informace, často ve vektorové databázi, aby je bylo možné později vyhledat.

4. **Rozšířit budoucí dotazy**: Když uživatel položí nový dotaz, znalostní agent vyhledá relevantní uložené informace a připojí je k uživatelskému promptu, čímž primárnímu agentovi poskytne důležitý kontext (podobně jako u RAG.).

### Optimalizace paměti

• **Řízení latence**: Aby se interakce s uživatelem nezpomalovaly, lze nejprve použít levnější a rychlejší model, který rychle ověří, zda se informace vyplatí uložit nebo vyhledat, a složitější proces extrakce spustit/vyhledávání pouze v případě potřeby.

• **Údržba znalostní báze**: V rostoucí znalostní bázi lze méně často používané informace přesunout do „studeného úložiště“ a řídit tak náklady.

## Máte další otázky ohledně paměti agentů?

Připojte se na [Discord Microsoft Foundry,](https://discord.com/invite/ATgtXmAS5D) kde se můžete setkat s dalšími studenty, účastnit se konzultačních hodin a získat odpovědi na otázky týkající se AI agentů.
## Předchozí lekce

[Práce s kontextem pro AI agenty](../12-context-engineering/README.md)

## Následující lekce

[Seznámení s Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->