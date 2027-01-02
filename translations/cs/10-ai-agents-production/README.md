# AI agenti v produkčním prostředí: observabilita a evaluace

[![AI agenti v produkčním prostředí](../../../translated_images/cs/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Jak se AI agenti přesouvají od experimentálních prototypů ke skutečným aplikacím, nabývá na důležitosti schopnost porozumět jejich chování, sledovat jejich výkon a systematicky vyhodnocovat jejich výstupy.

## Cíle výuky

Po absolvování této lekce budete vědět, jak/porozumět:
- Základním konceptům observability a evaluace agentů
- Technikám pro zlepšování výkonu, nákladů a efektivity agentů
- Tomu, co a jak u svých AI agentů systematicky vyhodnocovat
- Tomu, jak při nasazování AI agentů do produkčního prostředí kontrolovat náklady
- Tomu, jak instrumentovat agenty vytvořené pomocí Microsoft Agent Framework

Cílem je vybavit vás znalostmi, které vám umožní proměnit vaše agenty typu „černá skříňka“ v transparentní, spravovatelné a spolehlivé systémy.

_**Poznámka:** Je důležité nasazovat bezpečné a důvěryhodné AI agenty. Podívejte se také na lekci [Tvorba důvěryhodných AI agentů](../06-building-trustworthy-agents/README.md) .._

## Traces a spans

Nástroje observability, jako jsou [Langfuse](https://langfuse.com/) nebo [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) , obvykle znázorňují běhy agentů jako traces a spans.

- **Trace** představuje kompletní úlohu agenta od začátku do konce (například zpracování uživatelského dotazu).
- **Spans** jsou jednotlivé kroky v rámci trace (například volání jazykového modelu nebo načítání dat).

![Strom trace v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez observability může AI agent působit jako „černá skříňka“ – jeho vnitřní stav a uvažování jsou neprůhledné, takže je obtížné diagnostikovat problémy nebo optimalizovat výkon. Díky observability se z agentů stávají „skleněné skříňky“, které poskytují transparentnost nezbytnou pro budování důvěry a zajištění toho, že fungují podle očekávání. 

## Proč je observabilita v produkčním prostředí důležitá

Přechod AI agentů do produkčního prostředí přináší nové výzvy a požadavky. Observabilita už není jen „příjemným bonusem“, ale zásadní schopností:

*   **Ladění a analýza hlavních příčin**: Když agent selže nebo vytvoří neočekávaný výstup, nástroje observability poskytnou traces potřebné k určení zdroje chyby. To je obzvlášť důležité u složitých agentů, kteří mohou využívat několik volání LLM, interakce s nástroji a podmíněnou logiku.
*   **Správa latence a nákladů**: AI agenti se často spoléhají na LLM a další externí API, jejichž používání se účtuje za token nebo volání. Observabilita umožňuje tato volání přesně sledovat a pomáhá určit operace, které jsou příliš pomalé nebo nákladné. Týmy tak mohou optimalizovat prompty, vybírat efektivnější modely nebo přepracovat pracovní postupy, aby řídily provozní náklady a zajistily dobrou uživatelskou zkušenost.
*   **Důvěra, bezpečnost a soulad s předpisy**: V mnoha aplikacích je důležité zajistit, aby se agenti chovali bezpečně a eticky. Observabilita poskytuje auditní stopu akcí a rozhodnutí agenta. Lze ji využít k odhalení a zmírnění problémů, jako je prompt injection, generování škodlivého obsahu nebo nesprávné nakládání s osobně identifikovatelnými údaji (PII). Můžete například prohlížet traces a zjistit, proč agent poskytl určitou odpověď nebo použil konkrétní nástroj.
*   **Cykly průběžného zlepšování**: Data z observability jsou základem iterativního vývojového procesu. Sledováním výkonu agentů v reálném světě mohou týmy určit oblasti ke zlepšení, shromáždit data pro dolaďování modelů a ověřit dopad změn. Vzniká tak zpětnovazební smyčka, v níž poznatky z online evaluace v produkčním prostředí ovlivňují offline experimentování a zdokonalování, což postupně vede k lepšímu výkonu agentů.

## Klíčové metriky ke sledování

Pro sledování a pochopení chování agentů je třeba monitorovat řadu metrik a signálů. Konkrétní metriky se mohou lišit podle účelu agenta, některé jsou však důležité vždy.

Zde jsou některé z nejběžnějších metrik, které nástroje observability monitorují:

**Latence:** Jak rychle agent odpovídá? Dlouhé čekání negativně ovlivňuje uživatelskou zkušenost. Měřte latenci úloh i jednotlivých kroků pomocí trasování běhů agenta. Agenta, kterému například všechna volání modelu trvají 20 sekund, lze zrychlit použitím rychlejšího modelu nebo paralelním spouštěním volání modelu.

**Náklady:** Kolik stojí jeden běh agenta? Používání LLM agenty se účtuje za tokeny nebo volání externích API. Časté používání nástrojů nebo více promptů může náklady rychle zvýšit. Pokud například agent volá LLM pětkrát kvůli jen nepatrnému zlepšení kvality, musíte posoudit, zda jsou náklady oprávněné, nebo zda lze snížit počet volání či použít levnější model. Monitorování v reálném čase může také pomoci odhalit neočekávané nárůsty (například chyby způsobující nadměrné smyčky volání API).

**Chyby požadavků:** U kolika požadavků agent selhal? Může jít o chyby API nebo neúspěšná volání nástrojů. Aby byl agent v produkčním prostředí odolnější vůči těmto problémům, můžete nastavit náhradní řešení nebo opakování. Pokud například poskytovatel LLM A nefunguje, přepnete jako zálohu na poskytovatele LLM B.

**Zpětná vazba uživatelů:** Přímé hodnocení od uživatelů přináší cenné poznatky. Může zahrnovat výslovné hodnocení (👍 palec nahoru/👎 palec dolů, ⭐ 1–5 hvězdiček) nebo textové komentáře. Opakovaná negativní zpětná vazba by vás měla upozornit, protože signalizuje, že agent nefunguje podle očekávání. 

**Implicitní zpětná vazba uživatelů:** Chování uživatelů poskytuje nepřímou zpětnou vazbu i bez výslovného hodnocení. Může jít o okamžité přeformulování otázky, opakované dotazy nebo kliknutí na tlačítko pro opakování. Pokud například vidíte, že uživatelé opakovaně pokládají stejnou otázku, signalizuje to, že agent nefunguje podle očekávání.

**Přesnost:** Jak často agent vytváří správné nebo žádoucí výstupy? Definice přesnosti se liší (například správnost řešení problémů, přesnost vyhledávání informací, spokojenost uživatelů). Nejprve je třeba definovat, jak vypadá úspěch vašeho agenta. Přesnost můžete sledovat prostřednictvím automatizovaných kontrol, výsledků evaluace nebo označení dokončení úlohy. Například můžete traces označovat jako „úspěšné“ či „neúspěšné“. 

**Automatizované metriky evaluace:** Můžete také nastavit automatizované evaluace. Například můžete použít LLM k ohodnocení výstupu agenta, třeba zda je užitečný, přesný, či nikoli. Existuje také několik open source knihoven, které pomáhají hodnotit různé aspekty agenta. Například [RAGAS](https://docs.ragas.io/) pro agenty RAG nebo [LLM Guard](https://github.com/protectai/llm-guard) k detekci škodlivého jazyka nebo prompt injection. 

V praxi poskytuje nejlepší přehled o stavu AI agenta kombinace těchto metrik. V této kapitole [ukázkový notebook](./code_samples/10-expense_claim-demo.ipynb)ukážeme, jak tyto metriky vypadají na konkrétních příkladech, nejprve se ale podíváme, jak vypadá typický pracovní postup evaluace.

## Instrumentace agenta

Ke shromažďování dat pro trasování je třeba instrumentovat kód. Cílem je instrumentovat kód agenta tak, aby vytvářel traces a metriky, které platforma observability může zachytávat, zpracovávat a vizualizovat.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) se stalo průmyslovým standardem pro observabilitu LLM. Poskytuje sadu API, SDK a nástrojů pro generování, shromažďování a export telemetrických dat. 

Existuje mnoho knihoven pro instrumentaci, které obalují stávající frameworky agentů a usnadňují export spans OpenTelemetry do nástroje observability. Microsoft Agent Framework nativně integruje OpenTelemetry. Níže je příklad instrumentace agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

V tomto [ukázkovém notebooku](./code_samples/10-expense_claim-demo.ipynb) v této kapitole předvedeme, jak instrumentovat vašeho agenta MAF.

**Ruční vytváření spans:** Knihovny pro instrumentaci poskytují dobrý základ, ale často je potřeba podrobnějších nebo vlastních informací. Spans můžete vytvářet ručně a přidávat do nich vlastní aplikační logiku. Ještě důležitější je, že do automaticky nebo ručně vytvořených spans můžete přidávat vlastní atributy (známé také jako tagy nebo metadata). Tyto atributy mohou zahrnovat data specifická pro danou oblast podnikání, průběžné výpočty nebo jakýkoli kontext užitečný pro ladění či analýzu, například `user_id`, `session_id`, případně `model_version`.

Příklad ručního vytváření traces a spans pomocí [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluace agentů

Observabilita nám poskytuje metriky, zatímco evaluace je proces jejich analýzy (a provádění testů) za účelem určení, jak dobře si AI agent vede a jak ho lze zlepšit. Jinými slovy, jakmile máte k dispozici traces a metriky, jak je využijete k posouzení agenta a k rozhodování? 

Pravidelná evaluace je důležitá, protože AI agenti jsou často nedeterminističtí a mohou se měnit (v důsledku aktualizací nebo driftu chování modelu) – bez evaluace byste nevěděli, zda váš „chytrý agent“ skutečně dobře plní svou práci, nebo zda se jeho výkon zhoršil.

Evaluace AI agentů se dělí do dvou kategorií: **online evaluace** a **offline evaluace**. Obě jsou přínosné a vzájemně se doplňují. Obvykle začínáme offline evaluací, protože jde o nezbytné minimum před nasazením jakéhokoli agenta.

### Offline evaluace

![Položky datasetu v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Při tomto postupu se agent vyhodnocuje v kontrolovaném prostředí, obvykle pomocí testovacích datasetů, nikoli živých uživatelských dotazů. Používají se připravené datasety, u kterých znáte očekávaný výstup nebo správné chování, a na nich pak spustíte agenta. 

Pokud jste například vytvořili agenta pro řešení slovních úloh z matematiky, můžete mít [testovací dataset](https://huggingface.co/datasets/openai/gsm8k) se 100 úlohami se známými odpověďmi. Offline evaluace se často provádí během vývoje (a může být součástí kanálů CI/CD) pro ověření zlepšení nebo prevenci zhoršení výkonu. Výhodou je, že evaluaci lze **opakovat a získat jasné metriky přesnosti, protože máte k dispozici správné odpovědi**. Můžete také simulovat uživatelské dotazy a porovnávat odpovědi agenta s ideálními odpověďmi nebo použít výše popsané automatizované metriky. 

Hlavní výzvou offline evaluace je zajistit, aby byl testovací dataset komplexní a zůstal relevantní – agent si může dobře vést na pevně dané testovací sadě, ale v produkčním prostředí se setkat se zcela odlišnými dotazy. Proto je třeba testovací sady průběžně aktualizovat o nové okrajové případy a příklady odpovídající situacím ze skutečného světa. Užitečná je kombinace malých sad „kouřových testů“ a rozsáhlejších evaluačních sad: malé sady pro rychlé kontroly a větší sady pro širší metriky výkonu.

### Online evaluace 

![Přehled metrik observability](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Jde o evaluaci agenta v živém prostředí skutečného světa, tedy při skutečném používání v produkčním prostředí. Online evaluace zahrnuje průběžné sledování výkonu agenta při skutečných interakcích s uživateli a analýzu výsledků. 

Můžete například sledovat úspěšnost, skóre spokojenosti uživatelů nebo jiné metriky v živém provozu. Výhodou online evaluace je, že **zachycuje i situace, které by vás v laboratorním prostředí nenapadly** – můžete sledovat drift modelu v čase (pokud účinnost agenta klesá s tím, jak se mění vzorce vstupů) a zachytit neočekávané dotazy nebo situace, které nebyly ve vašich testovacích datech. Poskytuje skutečný obraz toho, jak se agent chová v praxi. 

Online evaluace často zahrnuje shromažďování implicitní a výslovné zpětné vazby od uživatelů, jak už bylo zmíněno, a případně také testy v režimu shadow nebo A/B testy (při nichž souběžně běží nová verze agenta, aby ji bylo možné porovnat se starou). Problémem je, že může být obtížné získat spolehlivá označení nebo skóre pro živé interakce – můžete se spoléhat na zpětnou vazbu uživatelů nebo následné metriky (například zda uživatel klikl na výsledek). 

### Kombinace obou přístupů

Online a offline evaluace se vzájemně nevylučují; naopak se skvěle doplňují. Poznatky z online monitorování (například nové typy uživatelských dotazů, se kterými si agent neporadí) lze využít k rozšíření a zlepšení offline testovacích datasetů. Agenty, které si dobře vedou v offline testech, lze naopak s větší jistotou nasadit a monitorovat online. 

Mnoho týmů ve skutečnosti používá tento cyklus: 

_offline evaluace –> nasazení –> online monitorování –> shromáždění nových případů selhání –> přidání do offline datasetu –> vylepšení agenta –> opakování_.

## Běžné problémy

Při nasazování AI agentů do produkčního prostředí se můžete setkat s různými problémy. Zde jsou některé běžné problémy a jejich možná řešení:

| **Problém**    | **Možné řešení**   |
| ------------- | ------------------ |
| AI agent neprovádí úlohy konzistentně | - Upravte prompt zadaný AI agentovi a jasně stanovte cíle.<br>- Zjistěte, zda může pomoci rozdělení úloh na dílčí úlohy, které zpracují různí agenti. |
| AI agent se dostává do nekonečných smyček  | - Stanovte jasná pravidla a podmínky ukončení, aby agent věděl, kdy proces zastavit.<br>- U složitých úloh vyžadujících uvažování a plánování použijte větší model specializovaný na úlohy vyžadující uvažování. |
| Volání nástrojů AI agentem nefungují dobře   | - Otestujte a ověřte výstup nástroje mimo systém agenta.<br>- Upravte definované parametry, prompty a názvy nástrojů.  |
| Systém více agentů nefunguje konzistentně | - Upravte prompty pro jednotlivé agenty tak, aby byly konkrétní a navzájem se odlišovaly.<br>- Vytvořte hierarchický systém s agentem pro „směrování“ nebo řídicím agentem, který určí, který agent je pro daný úkol vhodný. |

Mnohé z těchto problémů lze účinněji odhalit, pokud je zavedena observabilita. Dříve popsané traces a metriky pomáhají přesně určit, kde v pracovním postupu agenta problémy vznikají, a výrazně tak zefektivňují ladění a optimalizaci.

## Řízení nákladů

Zde je několik strategií pro řízení nákladů při nasazování AI agentů do produkčního prostředí:

**Používání menších modelů:** Malé jazykové modely (SLM) mohou dobře fungovat v některých případech použití agentů a výrazně sníží náklady. Jak už bylo zmíněno, nejlepší způsob, jak zjistit, jak dobře bude SLM fungovat ve vašem konkrétním případě použití, je vytvořit evaluační systém, který určí a porovná jeho výkon s většími modely. Zvažte použití SLM pro jednodušší úlohy, jako je klasifikace záměrů nebo extrakce parametrů, a větší modely si nechte na složité uvažování.

**Používání směrovacího modelu:** Podobnou strategií je využívat různé modely a jejich velikosti. Ke směrování požadavků podle složitosti k nejvhodnějším modelům můžete použít LLM,/SLM nebo bezserverovou funkci. Pomůže to také snížit náklady a zároveň zajistit výkon potřebný pro příslušné úlohy. Například směrujte jednoduché dotazy na menší a rychlejší modely a nákladné velké modely používejte jen pro složité úlohy vyžadující uvažování.

**Ukládání odpovědí do mezipaměti:** Dobrým způsobem, jak snížit množství podobných požadavků, je rozpoznat běžné požadavky a úlohy a poskytnout odpovědi ještě předtím, než projdou vaším agentním systémem. Můžete dokonce zavést postup, který pomocí jednodušších modelů AI určí, nakolik se požadavek podobá požadavkům uloženým v mezipaměti. Tato strategie může výrazně snížit náklady u často kladených otázek nebo běžných pracovních postupů.

## Podívejme se, jak to funguje v praxi

Chcete-li spustit [evaluační zápisník Foundry](./code_samples/10-python-agent-framework.ipynb), dokončete [nastavení kurzu](../00-course-setup/README.md#verify-your-setup). Jeho evaluátor používá stejné nasazení modelu a nevyžaduje externí službu telemetrie.

V [ukázkovém zápisníku této části](./code_samples/10-expense_claim-demo.ipynb)uvidíme příklady využití nástrojů observability k monitorování a evaluaci našeho agenta.


### Máte další otázky ohledně agentů AI v produkčním prostředí?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na své otázky o agentech AI.

## Jste připraveni nasadit řešení?

Nyní víte, jak agenta sledovat pomocí tras, úseků a metrik a jak ho evaluovat offline i online. Tyto myšlenky se dále rozvíjejí v následujících lekcích, včetně lekce 16 o nasazení ve velkém měřítku. Pokud hledáte samostatný kurz od začátku do konce, který spojuje postupy pro produkční prostředí na jednom agentovi, podívejte se na:

**[Vytváření agentů AI od základů až po produkční nasazení](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je určen k postupnému absolvování a pracuje s jedním příkladem: **agentem pro zaškolování vývojářů**. Tento agent projde celým životním cyklem:

- **Návrh**, a poté **vytvoření** pomocí Microsoft Agent Framework.
- **Evaluace** v Microsoft Foundry s využitím myšlenek offline a online evaluace z této lekce.
- **Nasazení** jako hostovaného agenta a příprava na produkční prostředí: správu, paměť, sadu nástrojů přes MCP a A2A.

Tento kurz představuje koncepty pro produkční prostředí v několika lekcích, zatímco kurz Od základů až po produkční nasazení je spojuje do ucelené cesty s jedním agentem.

## Předchozí lekce

[Návrhový vzor metakognice](../09-metacognition/README.md)

## Další lekce

[Agentní protokoly](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->