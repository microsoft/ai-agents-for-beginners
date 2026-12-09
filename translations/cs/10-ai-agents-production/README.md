# AI agenti v produkčním prostředí: observabilita a vyhodnocování

[![AI agenti v produkčním prostředí](../../../translated_images/cs/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Jak se AI agenti posouvají od experimentálních prototypů ke skutečným aplikacím, je stále důležitější umět porozumět jejich chování, sledovat jejich výkon a systematicky vyhodnocovat jejich výstupy.

## Cíle výuky

Po absolvování této lekce budete vědět, jak:
- porozumět základním konceptům observability a vyhodnocování agentů
- používat techniky ke zlepšení výkonu, nákladů a efektivity agentů
- systematicky vyhodnocovat své AI agenty a vědět, co při tom sledovat
- řídit náklady při nasazování AI agentů do produkčního prostředí
- instrumentovat agenty vytvořené pomocí Microsoft Agent Framework

Cílem je vybavit vás znalostmi, které vám umožní proměnit agenty typu „černá skříňka“ v transparentní, snadno spravovatelné a spolehlivé systémy.

_**Poznámka:** Je důležité nasazovat bezpečné a důvěryhodné AI agenty. Podívejte se také na lekci [Vytváření důvěryhodných AI agentů](../06-building-trustworthy-agents/README.md)._

## Traces a spans

Nástroje observability, jako jsou [Langfuse](https://langfuse.com/) nebo [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), obvykle reprezentují běhy agentů jako traces a spans.

- **Trace** představuje celý úkol agenta od začátku do konce (například zpracování uživatelského dotazu).
- **Spans** jsou jednotlivé kroky v rámci trace (například volání jazykového modelu nebo načtení dat).

![Strom trace v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez observability může AI agent působit jako „černá skříňka“ – jeho vnitřní stav a uvažování jsou neprůhledné, takže je obtížné diagnostikovat problémy nebo optimalizovat výkon. Díky observability se agenti stávají „skleněnými skříňkami“, které nabízejí transparentnost nezbytnou pro budování důvěry a zajištění toho, že fungují podle očekávání.

## Proč je observability v produkčním prostředí důležitá

Přechod AI agentů do produkčního prostředí přináší nové výzvy a požadavky. Observability už není jen „příjemným bonusem“, ale zásadní schopností:

*   **Ladění chyb a analýza jejich hlavní příčiny**: Když agent selže nebo vytvoří neočekávaný výstup, nástroje observability poskytnou traces, které pomohou určit zdroj chyby. To je obzvlášť důležité u složitých agentů, kteří mohou zahrnovat několik volání LLM, interakce s nástroji a podmíněnou logiku.
*   **Správa latence a nákladů**: AI agenti se často spoléhají na LLM a další externí API, jejichž použití se účtuje za token nebo volání. Observability umožňuje přesné sledování těchto volání a pomáhá identifikovat operace, které jsou příliš pomalé nebo nákladné. Týmy tak mohou optimalizovat prompty, vybírat efektivnější modely nebo přepracovat pracovní postupy, aby řídily provozní náklady a zajistily dobrou uživatelskou zkušenost.
*   **Důvěra, bezpečnost a soulad s předpisy**: V mnoha aplikacích je důležité zajistit, aby se agenti chovali bezpečně a eticky. Observability poskytuje auditní záznam akcí a rozhodnutí agenta. Lze jej využít k odhalování a zmírňování problémů, jako jsou prompt injection, generování škodlivého obsahu nebo nesprávné nakládání s osobními údaji (PII). Můžete například procházet traces a zjistit, proč agent poskytl určitou odpověď nebo použil konkrétní nástroj.
*   **Průběžné zlepšování**: Data z observability tvoří základ iterativního vývojového procesu. Sledováním výkonu agentů v reálném světě mohou týmy identifikovat oblasti ke zlepšení, shromažďovat data pro doladění modelů a ověřovat dopad změn. Vzniká tak zpětnovazební smyčka, v níž poznatky z online vyhodnocování v produkčním prostředí informují o offline experimentech a zdokonalování, což postupně zlepšuje výkon agentů.

## Klíčové metriky ke sledování

Ke sledování a porozumění chování agenta je třeba zaznamenávat řadu metrik a signálů. Konkrétní metriky se mohou lišit podle účelu agenta, některé jsou však důležité vždy.

Zde jsou některé z nejběžnějších metrik, které nástroje observability sledují:

**Latence:** Jak rychle agent odpovídá? Dlouhá doba čekání negativně ovlivňuje uživatelskou zkušenost. Latenci úloh i jednotlivých kroků byste měli měřit pomocí trasování běhů agenta. Například agenta, kterému všechna volání modelu trvají 20 sekund, lze zrychlit použitím rychlejšího modelu nebo paralelním spouštěním volání modelu.

**Náklady:** Kolik stojí jeden běh agenta? AI agenti využívají volání LLM účtovaná podle počtu tokenů nebo externí API. Časté používání nástrojů či více promptů může náklady rychle zvýšit. Pokud například agent volá LLM pětkrát kvůli jen nepatrnému zlepšení kvality, musíte posoudit, zda se náklady vyplatí, nebo zda byste mohli počet volání snížit či použít levnější model. Sledování v reálném čase může také pomoci odhalit neočekávané nárůsty (například chyby způsobující nadměrné smyčky volání API).

**Chyby požadavků:** U kolika požadavků agent selhal? Může jít o chyby API nebo neúspěšná volání nástrojů. Chcete-li agenta v produkčním prostředí vůči těmto problémům zodolnit, můžete nastavit záložní řešení nebo opakování pokusů. Například když poskytovatel LLM A nefunguje, přepnete jako zálohu na poskytovatele LLM B.

**Zpětná vazba uživatelů:** Přímé hodnocení od uživatelů přináší cenné poznatky. Může zahrnovat výslovné hodnocení (👍 palec nahoru/👎 palec dolů, ⭐ 1–5 hvězdiček) nebo textové komentáře. Pokud se opakovaně objevuje negativní zpětná vazba, měli byste zpozornět, protože to značí, že agent nefunguje podle očekávání.

**Implicitní zpětná vazba uživatelů:** Chování uživatelů poskytuje nepřímou zpětnou vazbu i bez výslovného hodnocení. Může jít například o okamžité přeformulování otázky, opakované dotazy nebo kliknutí na tlačítko opakování. Pokud si například všimnete, že se uživatelé opakovaně ptají na stejnou otázku, značí to, že agent nefunguje podle očekávání.

**Přesnost:** Jak často agent vytváří správné nebo žádoucí výstupy? Definice přesnosti se liší (například správnost řešení problému, přesnost vyhledávání informací, spokojenost uživatelů). Prvním krokem je definovat, jak vypadá úspěch u vašeho agenta. Přesnost můžete sledovat pomocí automatických kontrol, skóre vyhodnocení nebo štítků dokončení úlohy. Například můžete traces označovat jako „úspěšné“ nebo „neúspěšné“.

**Metriky automatizovaného vyhodnocování:** Můžete také nastavit automatizované vyhodnocování. Můžete například použít LLM ke skórování výstupu agenta, například k posouzení, zda je užitečný a přesný. Existuje také několik open source knihoven, které pomáhají skórovat různé aspekty agenta. Například [RAGAS](https://docs.ragas.io/) pro agenty RAG nebo [LLM Guard](https://github.com/protectai/llm-guard) k odhalování škodlivého jazyka nebo prompt injection.

V praxi poskytuje nejlepší přehled o stavu AI agenta kombinace těchto metrik. V [ukázkovém notebooku](./code_samples/10-expense_claim-demo.ipynb) této kapitoly vám ukážeme, jak tyto metriky vypadají na reálných příkladech. Nejprve se ale podíváme, jak vypadá typický pracovní postup vyhodnocování.

## Instrumentace agenta

Chcete-li shromažďovat data trasování, budete muset instrumentovat svůj kód. Cílem je instrumentovat kód agenta tak, aby vytvářel traces a metriky, které může platforma observability zachytit, zpracovat a vizualizovat.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) se stalo oborovým standardem pro observability LLM. Poskytuje sadu rozhraní API, SDK a nástrojů pro generování, shromažďování a export telemetrických dat.

Existuje mnoho instrumentačních knihoven, které obalují stávající frameworky agentů a usnadňují export spanů OpenTelemetry do nástroje observability. Microsoft Agent Framework nativně integruje OpenTelemetry. Níže je uveden příklad instrumentace agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Ukázkový notebook](./code_samples/10-expense_claim-demo.ipynb) v této kapitole předvede, jak instrumentovat agenta MAF.

**Ruční vytváření spanů:** Instrumentační knihovny poskytují dobrý základ, často jsou však zapotřebí podrobnější nebo vlastní informace. Můžete ručně vytvářet spany a přidávat tak vlastní aplikační logiku. Ještě důležitější je, že mohou automaticky či ručně vytvořené spany obohatit o vlastní atributy (známé také jako tagy nebo metadata). Tyto atributy mohou zahrnovat data specifická pro danou oblast, průběžné výpočty nebo jakýkoli kontext užitečný pro ladění či analýzu, například `user_id`, `session_id` nebo `model_version`.

Příklad ručního vytváření traces a spanů pomocí [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3):

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Vyhodnocování agentů

Observability nám poskytuje metriky, zatímco vyhodnocování je proces analýzy těchto dat (a provádění testů), který určuje, jak dobře AI agent funguje a jak jej lze zlepšit. Jinými slovy, když už máte traces a metriky, jak je využijete k posouzení agenta a rozhodování?

Pravidelné vyhodnocování je důležité, protože AI agenti často nejsou determinističtí a mohou se vyvíjet (v důsledku aktualizací nebo změn chování modelu) – bez vyhodnocování byste nevěděli, zda váš „chytrý agent“ skutečně odvádí dobrou práci, nebo zda se jeho výkon zhoršil.

Vyhodnocování AI agentů se dělí do dvou kategorií: **online vyhodnocování** a **offline vyhodnocování**. Obojí je užitečné a vzájemně se doplňuje. Obvykle začínáme offline vyhodnocováním, protože jde o nezbytné minimum před nasazením jakéhokoli agenta.

### Offline vyhodnocování

![Položky datové sady v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Při tomto postupu se agent vyhodnocuje v kontrolovaném prostředí, obvykle pomocí testovacích datových sad, nikoli živých dotazů uživatelů. Používáte kurátorované datové sady, u kterých znáte očekávaný výstup nebo správné chování, a poté na nich agenta spustíte.

Pokud jste například vytvořili agenta pro slovní úlohy z matematiky, můžete mít [testovací datovou sadu](https://huggingface.co/datasets/openai/gsm8k) se 100 úlohami se známými odpověďmi. Offline vyhodnocování se často provádí během vývoje (a může být součástí CI/CD pipeline) za účelem ověření zlepšení nebo ochrany před regresí. Výhodou je, že je **opakovatelný a poskytuje jasné metriky přesnosti, protože máte k dispozici referenční hodnoty**. Můžete také simulovat uživatelské dotazy a porovnávat odpovědi agenta s ideálními odpověďmi nebo použít výše popsané automatizované metriky.

Hlavní výzvou offline vyhodnocování je zajistit, aby byla testovací datová sada komplexní a zůstala relevantní – agent může dobře fungovat na pevně dané testovací sadě, ale v produkčním prostředí se setkat se zcela odlišnými dotazy. Proto byste měli testovací sady průběžně aktualizovat o nové okrajové případy a příklady odpovídající skutečným situacím​. Užitečná je kombinace malých sad „kouřových testů“ a větších vyhodnocovacích sad: malé sady pro rychlé kontroly a větší sady pro širší metriky výkonu​.

### Online vyhodnocování

![Přehled metrik observability](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Jde o vyhodnocování agenta v živém prostředí skutečného světa, tedy během jeho reálného používání v produkčním prostředí. Online vyhodnocování zahrnuje průběžné sledování výkonu agenta při interakcích se skutečnými uživateli a analýzu výsledků.

Můžete například sledovat míru úspěšnosti, skóre spokojenosti uživatelů nebo jiné metriky na živém provozu. Výhodou online vyhodnocování je, že **zachycuje i věci, které byste v laboratorním prostředí nemuseli předvídat** – můžete pozorovat drift modelu v čase (pokud se efektivita agenta zhoršuje se změnou vzorců vstupů) a zachytit neočekávané dotazy nebo situace, které nebyly součástí testovacích dat​. Poskytuje skutečný obraz toho, jak se agent chová v reálném světě.

Online vyhodnocování často zahrnuje shromažďování implicitní i explicitní zpětné vazby od uživatelů, jak už bylo popsáno, a případně provádění stínových testů nebo A/B testů (kdy nová verze agenta běží souběžně se starou, aby bylo možné je porovnat). Výzvou je, že získat spolehlivá označení nebo skóre pro živé interakce může být obtížné – můžete se spoléhat na zpětnou vazbu uživatelů nebo následné metriky (například zda uživatel klikl na výsledek).

### Kombinace obou přístupů

Online a offline vyhodnocování se navzájem nevylučují; naopak se velmi dobře doplňují. Poznatky z online monitorování (například nové typy uživatelských dotazů, u kterých agent podává slabý výkon) lze využít k rozšíření a zlepšení offline testovacích datových sad. Agenty, které si vedou dobře v offline testech, lze naopak s větší jistotou nasadit a sledovat online.

Mnoho týmů ve skutečnosti používá tento cyklus:

_offline vyhodnocení -> nasazení -> online monitorování -> shromáždění nových případů selhání -> přidání do offline datové sady -> zdokonalení agenta -> opakování_.

## Běžné problémy

Při nasazování AI agentů do produkčního prostředí se můžete setkat s různými problémy. Zde jsou některé běžné problémy a jejich možná řešení:

| **Problém**    | **Možné řešení**   |
| ------------- | ------------------ |
| AI agent neplní úkoly konzistentně | - Upravte prompt zadaný AI agentovi; jasně stanovte cíle.<br>- Zvažte, zda by rozdělení úkolů na dílčí úkoly a jejich zpracování více agenty mohlo pomoci. |
| AI agent se dostává do nepřetržitých smyček  | - Zajistěte jasné podmínky ukončení, aby agent věděl, kdy proces zastavit.<br>- U složitých úkolů vyžadujících uvažování a plánování použijte větší model specializovaný na úlohy vyžadující uvažování. |
| Volání nástrojů AI agentem nefungují dobře   | - Otestujte a ověřte výstup nástroje mimo systém agenta.<br>- Upravte definované parametry, prompty a názvy nástrojů.  |
| Systém více agentů nefunguje konzistentně | - Upravte prompty pro jednotlivé agenty tak, aby byly konkrétní a navzájem odlišné.<br>- Vytvořte hierarchický systém, který pomocí směrovacího agenta nebo kontrolního agenta určí, který agent je pro daný úkol vhodný. |

Mnohé z těchto problémů lze účinněji identifikovat, pokud máte zavedenou observability. Traces a metriky, o kterých jsme mluvili dříve, pomáhají přesně určit, kde v pracovním postupu agenta problémy vznikají, a výrazně tak zefektivňují ladění a optimalizaci.

## Řízení nákladů

Zde je několik strategií, jak řídit náklady na nasazení AI agentů do produkčního prostředí:

**Používání menších modelů:** Malé jazykové modely (SLM) mohou dobře fungovat v určitých agentních případech použití a výrazně sníží náklady. Jak už bylo zmíněno, nejlepším způsobem, jak zjistit, jak dobře bude SLM fungovat ve vašem případě použití, je vytvořit systém vyhodnocování, který určí a porovná jeho výkon s většími modely. Zvažte použití SLM pro jednodušší úlohy, jako je klasifikace záměrů nebo extrakce parametrů, a větší modely si ponechte pro komplexní uvažování.

**Používání směrovacího modelu:** Podobnou strategií je využívat různorodé modely různých velikostí. Pomocí LLM/SLM nebo bezserverové funkce můžete směrovat požadavky podle jejich složitosti k nejvhodnějším modelům. To také pomůže snížit náklady a zároveň zajistit odpovídající výkon pro správné úlohy. Jednoduché dotazy například směrujte k menším a rychlejším modelům a nákladné velké modely používejte jen pro úlohy vyžadující komplexní uvažování.

**Ukládání odpovědí do mezipaměti:** Identifikace běžných požadavků a úloh a poskytnutí odpovědí ještě předtím, než projdou vaším agentním systémem, je dobrým způsobem, jak snížit počet podobných požadavků. Můžete dokonce implementovat postup, který pomocí jednodušších modelů AI určí, nakolik se požadavek podobá požadavkům uloženým v mezipaměti. Tato strategie může výrazně snížit náklady u často kladených otázek nebo běžných pracovních postupů.

## Podívejme se, jak to funguje v praxi

Chcete-li spustit [notebook pro vyhodnocování Foundry](./code_samples/10-python-agent-framework.ipynb), dokončete [nastavení kurzu](../00-course-setup/README.md#verify-your-setup). Jeho evaluátor používá stejné nasazení modelu a nevyžaduje externí telemetrickou službu.

V [ukázkovém notebooku této části](./code_samples/10-expense_claim-demo.ipynb) uvidíme příklady toho, jak můžeme pomocí nástrojů pro pozorovatelnost monitorovat a vyhodnocovat našeho agenta.


### Máte další otázky ohledně agentů AI v produkčním prostředí?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde se můžete seznámit s dalšími studenty, zúčastnit se konzultačních hodin a získat odpovědi na své otázky ohledně agentů AI.

## Předchozí lekce

[Návrhový vzor metakognice](../09-metacognition/README.md)

## Další lekce

[Agentní protokoly](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->