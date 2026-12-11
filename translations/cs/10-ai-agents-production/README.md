# AI agenti v produkci: observabilita a evaluace

[![AI agenti v produkci](../../../translated_images/cs/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

S tím, jak se AI agenti přesouvají od experimentálních prototypů ke skutečným aplikacím, je stále důležitější umět porozumět jejich chování, sledovat jejich výkon a systematicky vyhodnocovat jejich výstupy.

## Cíle výuky

Po absolvování této lekce budete vědět, jak/porozumět:
- základním konceptům observability a evaluace agentů
- technikám pro zlepšení výkonu, nákladů a efektivity agentů
- tomu, co a jak u svých AI agentů systematicky vyhodnocovat
- tomu, jak při nasazování AI agentů do produkce řídit náklady
- tomu, jak instrumentovat agenty vytvořené pomocí Microsoft Agent Framework

Cílem je vybavit vás znalostmi, díky nimž proměníte své agenty „černé skříňky“ v transparentní, spravovatelné a spolehlivé systémy.

_**Poznámka:** Je důležité nasazovat bezpečné a důvěryhodné AI agenty. Podívejte se také na lekci [Budování důvěryhodných AI agentů](../06-building-trustworthy-agents/README.md) .._

## Traces a spans

Nástroje observability, jako jsou [Langfuse](https://langfuse.com/) nebo [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) obvykle znázorňují běhy agentů jako traces a spans.

- **Trace** představuje kompletní úlohu agenta od začátku do konce (například zpracování uživatelského dotazu).
- **Spans** jsou jednotlivé kroky v rámci trace (například volání jazykového modelu nebo načtení dat).

![Strom trace v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Bez observability může AI agent působit jako „černá skříňka“ – jeho vnitřní stav a uvažování jsou neprůhledné, takže je obtížné diagnostikovat problémy nebo optimalizovat výkon. Díky observability se z agentů stávají „skleněné skříňky“, které zajišťují transparentnost nezbytnou pro budování důvěry a ověření, že fungují podle očekávání. 

## Proč je observabilita v produkčním prostředí důležitá

Přechod AI agentů do produkčního prostředí přináší novou sadu výzev a požadavků. Observabilita už není jen „příjemným bonusem“, ale zásadní schopností:

*   **Ladění a analýza prvotních příčin**: Když agent selže nebo vytvoří neočekávaný výstup, nástroje observability poskytují traces potřebné k určení zdroje chyby. To je zvlášť důležité u složitých agentů, kteří mohou zahrnovat více volání LLM, interakce s nástroji a podmíněnou logiku.
*   **Správa latence a nákladů**: AI agenti často závisejí na LLM a dalších externích API, jejichž používání se účtuje za token nebo volání. Observabilita umožňuje tato volání přesně sledovat a pomáhá určit operace, které jsou příliš pomalé nebo nákladné. Týmy tak mohou optimalizovat prompty, vybírat efektivnější modely nebo přepracovat pracovní postupy, řídit provozní náklady a zajistit dobrou uživatelskou zkušenost.
*   **Důvěra, bezpečnost a soulad s předpisy**: V mnoha aplikacích je důležité zajistit, aby se agenti chovali bezpečně a eticky. Observabilita poskytuje auditní stopu akcí a rozhodnutí agenta. Lze ji využít k odhalení a zmírnění problémů, jako je prompt injection, generování škodlivého obsahu nebo nesprávné nakládání s osobními údaji (PII). Můžete například procházet traces a zjistit, proč agent poskytl určitou odpověď nebo použil konkrétní nástroj.
*   **Smyčky průběžného zlepšování**: Data z observability jsou základem iterativního vývojového procesu. Sledováním výkonu agentů v reálném světě mohou týmy určit oblasti ke zlepšení, shromažďovat data pro dolaďování modelů a ověřovat dopad změn. Vzniká tak zpětnovazební smyčka, v níž poznatky z produkce získané online evaluací slouží k offline experimentování a zdokonalování, což vede k postupnému zlepšování výkonu agenta.

## Klíčové metriky ke sledování

Ke sledování a porozumění chování agenta je třeba sledovat řadu metrik a signálů. Konkrétní metriky se mohou lišit podle účelu agenta, ale některé jsou důležité vždy.

Zde jsou některé z nejběžnějších metrik, které nástroje observability sledují:

**Latence:** Jak rychle agent odpovídá? Dlouhé čekání negativně ovlivňuje uživatelskou zkušenost. Pomocí trasování běhů agenta byste měli měřit latenci úloh i jednotlivých kroků. Agenta, kterému všechny volání modelu trvají 20 sekund, lze například zrychlit použitím rychlejšího modelu nebo souběžným spouštěním volání modelu.

**Náklady:** Kolik stojí jeden běh agenta? AI agenti využívají volání LLM účtovaná za token nebo externí API. Časté používání nástrojů či více promptů může náklady rychle zvýšit. Pokud například agent pětkrát volá LLM kvůli jen nepatrnému zlepšení kvality, musíte posoudit, zda jsou tyto náklady oprávněné, nebo zda můžete počet volání snížit či použít levnější model. Monitorování v reálném čase může také pomoci odhalit neočekávané nárůsty (například chyby způsobující nadměrné smyčky volání API).

**Chyby požadavků:** Kolik požadavků agent nezpracoval úspěšně? Může jít o chyby API nebo neúspěšná volání nástrojů. Aby byl agent v produkci vůči těmto problémům odolnější, můžete nastavit náhradní řešení nebo opakování pokusů. Například když poskytovatel LLM A nefunguje, přepnete jako zálohu na poskytovatele LLM B.

**Zpětná vazba uživatelů:** Přímé hodnocení uživateli přináší cenné poznatky. Může zahrnovat výslovná hodnocení (👍 palec nahoru/👎 palec dolů, ⭐ 1–5 hvězdiček) nebo textové komentáře. Opakovaně negativní zpětná vazba by vás měla upozornit, protože jde o známku toho, že agent nefunguje podle očekávání. 

**Implicitní zpětná vazba uživatelů:** Chování uživatelů poskytuje nepřímou zpětnou vazbu i bez výslovného hodnocení. Může jít o okamžité přeformulování otázky, opakované dotazy nebo kliknutí na tlačítko pro opakování. Pokud si například všimnete, že uživatelé opakovaně pokládají stejnou otázku, je to známka toho, že agent nefunguje podle očekávání.

**Přesnost:** Jak často agent vytváří správné nebo žádoucí výstupy? Definice přesnosti se liší (například správnost řešení problémů, přesnost vyhledávání informací, spokojenost uživatelů). Prvním krokem je definovat, jak vypadá úspěch vašeho agenta. Přesnost můžete sledovat pomocí automatizovaných kontrol, skóre evaluace nebo štítků dokončení úloh. Traces můžete například označit jako „úspěšné“ nebo „neúspěšné“. 

**Automatizované metriky evaluace:** Můžete také nastavit automatizované evaluace. Například můžete pomocí LLM ohodnotit výstup agenta, třeba z hlediska užitečnosti či přesnosti. Existuje také několik knihoven s otevřeným zdrojovým kódem, které pomáhají hodnotit různé aspekty agenta. Například [RAGAS](https://docs.ragas.io/) pro agenty RAG nebo [LLM Guard](https://github.com/protectai/llm-guard) k odhalování škodlivého jazyka nebo prompt injection. 

V praxi poskytuje nejlepší přehled o stavu AI agenta kombinace těchto metrik. V tomto [ukázkovém notebooku](./code_samples/10-expense_claim-demo.ipynb)si ukážeme, jak tyto metriky vypadají na skutečných příkladech. Nejprve se ale podíváme, jak vypadá typický pracovní postup evaluace.

## Instrumentace agenta

Chcete-li shromažďovat data trasování, musíte instrumentovat svůj kód. Cílem je instrumentovat kód agenta tak, aby vytvářel traces a metriky, které může platforma observability zaznamenávat, zpracovávat a vizualizovat.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) se stalo oborovým standardem pro observabilitu LLM. Poskytuje sadu API, SDK a nástrojů pro generování, shromažďování a export telemetrických dat. 

Existuje mnoho knihoven pro instrumentaci, které obalují stávající frameworky agentů a usnadňují export spans OpenTelemetry do nástroje observability. Microsoft Agent Framework nativně integruje OpenTelemetry. Níže je příklad instrumentace agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Tento [ukázkový notebook](./code_samples/10-expense_claim-demo.ipynb) v této kapitole ukáže, jak instrumentovat agenta MAF.

**Ruční vytváření spans:** Knihovny pro instrumentaci poskytují dobrý základ, často jsou však zapotřebí podrobnější nebo vlastní informace. Spans můžete vytvářet ručně a přidat do nich vlastní aplikační logiku. Ještě důležitější je, že tak můžete obohatit automaticky nebo ručně vytvořené spans o vlastní atributy (známé také jako tagy nebo metadata). Tyto atributy mohou zahrnovat data specifická pro daný obor, průběžné výpočty nebo jakýkoli kontext užitečný pro ladění či analýzu, například `user_id`, `session_id`, nebo `model_version`.

Příklad ručního vytváření traces a spans pomocí [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluace agentů

Observabilita nám poskytuje metriky, ale evaluace je proces analýzy těchto dat (a provádění testů) za účelem zjištění, jak dobře AI agent funguje a jak jej lze zlepšit. Jinými slovy, když už máte traces a metriky, jak je využijete k posouzení agenta a rozhodování? 

Pravidelná evaluace je důležitá, protože AI agenti často nejsou determinističtí a mohou se měnit (v důsledku aktualizací nebo driftu chování modelu) – bez evaluace byste nevěděli, zda váš „chytrý agent“ skutečně dobře plní svou úlohu, nebo zda se jeho výkon zhoršil.

Evaluace AI agentů se dělí do dvou kategorií: **online evaluace** a **offline evaluace**. Obě jsou užitečné a vzájemně se doplňují. Obvykle začínáme offline evaluací, protože jde o nezbytné minimum před nasazením jakéhokoli agenta.

### Offline evaluace

![Položky datové sady v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Při této evaluaci se agent posuzuje v kontrolovaném prostředí, obvykle pomocí testovacích datových sad, nikoli živých uživatelských dotazů. Používají se připravené datové sady, u kterých znáte očekávaný výstup nebo správné chování, a na nich se agent spouští. 

Pokud jste například vytvořili agenta pro slovní úlohy z matematiky, můžete mít [testovací datovou sadu](https://huggingface.co/datasets/openai/gsm8k) se 100 úlohami se známými odpověďmi. Offline evaluace se často provádí během vývoje (a může být součástí CI/a CD pipeline) k ověření zlepšení nebo prevenci regresí. Její výhodou je, že je **opakovatelná a umožňuje získat jasné metriky přesnosti, protože máte k dispozici správné výsledky**. Můžete také simulovat uživatelské dotazy a porovnávat odpovědi agenta s ideálními odpověďmi nebo použít výše popsané automatizované metriky. 

Hlavní výzvou offline evaluace je zajistit, aby byla testovací datová sada dostatečně komplexní a zůstala relevantní – agent může v pevně dané testovací sadě dosahovat dobrých výsledků, ale v produkci se setkat se zcela odlišnými dotazy. Testovací sady byste proto měli průběžně aktualizovat o nové okrajové případy a příklady odrážející situace z reálného světa. Užitečná je kombinace malých sad „kouřových testů“ a rozsáhlejších evaluačních sad: malé sady pro rychlé kontroly a větší sady pro komplexnější metriky výkonu.

### Online evaluace 

![Přehled metrik observability](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Jde o evaluaci agenta v živém prostředí skutečného světa, tedy při reálném používání v produkci. Online evaluace zahrnuje průběžné sledování výkonu agenta při skutečných interakcích s uživateli a analýzu výsledků. 

Můžete například sledovat úspěšnost, skóre spokojenosti uživatelů nebo jiné metriky na živém provozu. Výhodou online evaluace je, že **zachycuje situace, které byste v laboratorním prostředí nemuseli předvídat** – můžete sledovat drift modelu v čase (pokud se účinnost agenta s proměnou vzorců vstupů zhoršuje) a zachytit neočekávané dotazy nebo situace, které nebyly v testovacích datech. Poskytuje skutečný obraz toho, jak se agent chová v reálném provozu. 

Online evaluace často zahrnuje shromažďování implicitní a výslovné zpětné vazby od uživatelů, jak už bylo zmíněno, a případně také provádění testů ve stínovém režimu nebo A/B testů (kdy nová verze agenta běží souběžně se starou, aby bylo možné výsledky porovnat). Výzvou je, že získat spolehlivé štítky nebo skóre pro živé interakce může být obtížné – můžete se spoléhat na zpětnou vazbu uživatelů nebo metriky následných kroků (například na to, zda uživatel klikl na výsledek). 

### Kombinace obou přístupů

Online a offline evaluace se navzájem nevylučují; naopak se skvěle doplňují. Poznatky z online monitorování (například nové typy uživatelských dotazů, se kterými si agent neporadí) lze využít k rozšíření a vylepšení offline testovacích datových sad. Agenty, které si dobře vedou v offline testech, lze naopak s větší jistotou nasadit a sledovat online. 

Mnoho týmů ve skutečnosti používá tento cyklus: 

_offline evaluace –> nasazení –> online monitorování –> shromažďování nových případů selhání –> přidání do offline datové sady –> zdokonalování agenta –> opakování_.

## Běžné problémy

Při nasazování AI agentů do produkce můžete narazit na různé problémy. Zde jsou některé běžné potíže a možná řešení:

| **Problém**    | **Možné řešení**   |
| ------------- | ------------------ |
| AI agent neplní úlohy konzistentně | - Upřesněte prompt zadaný AI agentovi; jasně stanovte cíle.<br>- Zjistěte, zda by pomohlo rozdělení úloh na dílčí úlohy, které zpracují různí agenti. |
| AI agent se dostává do nekonečných smyček  | - Zajistěte jasné podmínky ukončení, aby agent věděl, kdy má proces zastavit.<br>- U složitých úloh vyžadujících uvažování a plánování použijte větší model specializovaný na úlohy tohoto typu. |
| Volání nástrojů AI agentem nefungují správně   | - Otestujte a ověřte výstup nástroje mimo systém agenta.<br>- Upřesněte definované parametry, prompty a názvy nástrojů.  |
| Systém více agentů nefunguje konzistentně | - Upřesněte prompty zadané jednotlivým agentům a zajistěte, aby byly konkrétní a navzájem odlišné.<br>- Vytvořte hierarchický systém s „směrovacím“ nebo řídicím agentem, který určí, který agent je pro danou úlohu nejvhodnější. |

Mnoho z těchto problémů lze účinněji odhalit, pokud je zavedena observabilita. Dříve probírané traces a metriky pomáhají přesně určit, kde v pracovním postupu agenta problémy vznikají, a výrazně tak zefektivňují ladění a optimalizaci.

## Řízení nákladů

Zde je několik strategií, jak řídit náklady na nasazení AI agentů do produkce:

**Používání menších modelů:** Malé jazykové modely (SLM) mohou dobře fungovat v některých agentních případech použití a výrazně snížit náklady. Jak už bylo zmíněno, nejlepším způsobem, jak zjistit, jak si SLM povede ve vašem případě použití, je vytvořit systém vyhodnocování, který určí a porovná jeho výkon s většími modely. Zvažte použití SLM pro jednodušší úlohy, jako je klasifikace záměrů nebo extrakce parametrů, a větší modely si ponechte pro komplexní uvažování.

**Používání směrovacího modelu:** Podobnou strategií je používat různé modely různých velikostí. K přesměrování požadavků na nejvhodnější modely podle složitosti můžete použít LLM/SLM nebo bezserverovou funkci. Pomůže to snížit náklady a zároveň zajistit dostatečný výkon pro příslušné úlohy. Jednoduché dotazy můžete například směrovat na menší a rychlejší modely a nákladné velké modely používat jen pro úlohy vyžadující komplexní uvažování.

**Ukládání odpovědí do mezipaměti:** Dobrým způsobem, jak snížit objem podobných požadavků, je identifikovat běžné požadavky a úlohy a připravit odpovědi ještě předtím, než projdou vaším agentním systémem. Můžete dokonce zavést postup, který pomocí jednodušších modelů AI určí, nakolik se požadavek podobá požadavkům uloženým v mezipaměti. Tato strategie může výrazně snížit náklady na často kladené otázky nebo běžné pracovní postupy.

## Podívejme se, jak to funguje v praxi

Chcete-li spustit [poznámkový blok pro vyhodnocování ve Foundry](./code_samples/10-python-agent-framework.ipynb), dokončete [nastavení kurzu](../00-course-setup/README.md#verify-your-setup). Jeho vyhodnocovací nástroj používá stejné nasazení modelu a nevyžaduje externí službu telemetrie.

V [ukázkovém poznámkovém bloku této části](./code_samples/10-expense_claim-demo.ipynb)uvidíme příklady, jak můžeme pomocí nástrojů observability monitorovat a vyhodnocovat našeho agenta.


### Máte další otázky ohledně agentů AI v produkčním prostředí?

Připojte se na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, navštivte konzultační hodiny a získejte odpovědi na své otázky ohledně agentů AI.

## Připraveni nasadit?

Nyní víte, jak sledovat agenta pomocí tras, úseků a metrik a jak ho vyhodnocovat offline i online. Na těchto poznatcích staví pozdější lekce, včetně lekce 16 o nasazování ve velkém měřítku. Pokud hledáte samostatný kurz od začátku do konce, který spojuje postupy pro produkční prostředí při práci s jediným agentem, podívejte se na:

**[Tvorba agentů AI od nuly až do produkce](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je určen k absolvování v daném pořadí a využívá jeden příklad: **agenta pro zaškolování vývojářů**. Provede tohoto agenta celým životním cyklem:

- **Návrh**, a poté **sestavení** pomocí Microsoft Agent Framework.
- **Vyhodnocení** v Microsoft Foundry s využitím principů offline a online vyhodnocování z této lekce.
- **Nasazení** jako hostovaného agenta a jeho příprava pro produkční prostředí: správa a řízení, paměť, sada nástrojů přes MCP a A2A.

Tento kurz představuje koncepty produkčního prostředí v několika lekcích, zatímco kurz Zero To Production je spojuje do uceleného průvodce od začátku do konce, který pracuje s jediným agentem.

## Předchozí lekce

[Návrhový vzor metakognice](../09-metacognition/README.md)

## Další lekce

[Agentní protokoly](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->