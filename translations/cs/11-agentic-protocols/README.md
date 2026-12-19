# Používání agentních protokolů (MCP, A2A a NLWeb)

[![Agentní protokoly](../../../translated_images/cs/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

S rostoucím využíváním agentů AI roste i potřeba protokolů, které zajišťují standardizaci, bezpečnost a podporují otevřené inovace. V této lekci se budeme věnovat třem protokolům, které se snaží tuto potřebu naplnit: Model Context Protocol (MCP), Agent to Agent (A2A) a Natural Language Web (NLWeb).

## Úvod

V této lekci se budeme věnovat těmto tématům:

• Jak protokol **MCP** umožňuje agentům AI přistupovat k externím nástrojům a datům a plnit tak úkoly uživatelů.

• Jak protokol **A2A** umožňuje komunikaci a spolupráci mezi různými agenty AI.

• Jak protokol **NLWeb** přináší rozhraní v přirozeném jazyce na libovolné webové stránky a umožňuje agentům AI objevovat jejich obsah a pracovat s ním.

## Cíle výuky

• **Určit** hlavní účel a přínosy protokolů MCP, A2A a NLWeb v kontextu agentů AI.

• **Vysvětlit** jak jednotlivé protokoly usnadňují komunikaci a interakci mezi LLM, nástroji a dalšími agenty.

• **Rozpoznat** odlišné role, které jednotlivé protokoly hrají při budování komplexních agentních systémů.

## Model Context Protocol

Protokol **Model Context Protocol (MCP)** je otevřený standard, který aplikacím poskytuje standardizovaný způsob, jak předávat LLM kontext a nástroje. Funguje jako „univerzální adaptér“ k různým zdrojům dat a nástrojům, ke kterým se agenti AI mohou jednotným způsobem připojovat.

Podíváme se na součásti protokolu MCP, jeho výhody oproti přímému používání API a příklad toho, jak by agenti AI mohli využívat server MCP.

### Základní součásti MCP

MCP funguje na základě **architektury klient–server** a jeho hlavními součástmi jsou:

• **Hostitelé** jsou aplikace LLM (například editor kódu, jako je VSCode,) které zahajují připojení k serveru MCP.

• **Klienti** jsou součásti hostitelské aplikace, které udržují spojení jedna ku jedné se servery.

• **Servery** jsou odlehčené programy, které zpřístupňují konkrétní funkce.

Protokol zahrnuje tři základní primitivy, tedy funkce serveru MCP:

• **Nástroje**: Jde o jednotlivé akce nebo funkce, které může agent AI zavolat, aby provedl nějakou činnost. Například služba počasí může zpřístupnit nástroj „získat počasí“ a server elektronického obchodu nástroj „koupit produkt“. Servery MCP uvádějí název a popis každého nástroje a jeho vstupní/výstupní schéma v seznamu dostupných funkcí.

• **Zdroje**: Jde o data nebo dokumenty pouze pro čtení, které může server MCP poskytovat a které si klienti mohou podle potřeby načíst. Patří sem například obsah souborů, záznamy v databázi nebo soubory protokolů. Zdroje mohou být textové (například kód nebo JSON,) nebo binární, (například obrázky nebo PDF.).

• **Výzvy**: Jde o předdefinované šablony, které nabízejí návrhy výzev a umožňují vytvářet komplexnější pracovní postupy.

### Výhody MCP

MCP nabízí agentům AI významné výhody:

• **Dynamické vyhledávání nástrojů**: Agenti mohou od serveru dynamicky získat seznam dostupných nástrojů spolu s popisem jejich funkcí. To se liší od tradičních API, která často vyžadují pevně zakódovanou integraci, takže každá změna API si vyžádá úpravy kódu. MCP nabízí přístup „integrujte jednou“, který přináší větší přizpůsobivost.

• **Interoperabilita napříč LLM**: MCP funguje s různými LLM, takže lze snadno měnit základní modely a vyhodnocovat jejich výkon.

• **Standardizované zabezpečení**: MCP zahrnuje standardní metodu ověřování, která usnadňuje rozšiřování přístupu o další servery MCP. Je to jednodušší než spravovat různé klíče a způsoby ověřování pro jednotlivá tradiční API.

### Příklad MCP

![Schéma MCP](../../../translated_images/cs/mcp-diagram.e4ca1cbd551444a1.webp)

Představme si, že uživatel chce pomocí asistenta AI založeného na MCP rezervovat let.

1. **Připojení**: Asistent AI (klient MCP) se připojí k serveru MCP poskytovanému leteckou společností.

2. **Vyhledání nástrojů**: Klient se zeptá serveru MCP letecké společnosti: „Jaké nástroje máte k dispozici?“ Server odpoví například nástroji „vyhledat lety“ a „rezervovat lety“.

3. **Vyvolání nástroje**: Poté požádáte asistenta AI: „Vyhledej mi let z Portlandu do Honolulu.“ Asistent AI pomocí svého LLM zjistí, že musí zavolat nástroj „vyhledat lety“, a předá serveru MCP příslušné parametry (místo odletu, cílové místo) .

4. **Provedení a odpověď**: Server MCP funguje jako obálka, která provede vlastní volání interního rezervačního API letecké společnosti. Poté obdrží informace o letu (například data JSON,) a odešle je zpět asistentovi AI.

5. **Další interakce**: Asistent AI zobrazí možnosti letů. Jakmile jeden vyberete, může asistent na stejném serveru MCP zavolat nástroj „rezervovat let“ a rezervaci dokončit.

## Protokol agent–agent (A2A)

Zatímco MCP se zaměřuje na propojení LLM s nástroji, protokol **Agent-to-Agent (A2A) protokol** jde ještě o krok dál a umožňuje komunikaci a spolupráci mezi různými agenty AI. A2A propojuje agenty AI napříč různými organizacemi, prostředími a technologickými platformami, aby mohli společně plnit úkol.

Prozkoumáme součásti a výhody protokolu A2A a také příklad jeho využití v naší cestovní aplikaci.

Sešit [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) předává zprávy mezi agenty v rámci jednoho procesu Pythonu. Používá [standardní nastavení kurzu](../00-course-setup/README.md), nikoli klienta ani server A2A.

Chcete-li se místo toho připojit ke vzdálenému agentovi A2A, nainstalujte [volitelné požadavky A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) ve stejném prostředí. V kořenovém adresáři úložiště spusťte `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Tím se nainstaluje náhledový `agent-framework-a2a` adaptér společnosti Microsoft a kompatibilní `a2a-sdk` knihovna protokolu. Příklad klienta najdete v části [Připojení k agentovi A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) .

### Základní součásti A2A

A2A se zaměřuje na umožnění komunikace mezi agenty a jejich spolupráce při plnění dílčích úkolů uživatele. Každá součást protokolu k tomu přispívá:

#### Karta agenta

Podobně jako server MCP sdílí seznam nástrojů, karta agenta obsahuje:
- název agenta.
- Dále **popis obecných úkolů,** které plní.
- Také **seznam konkrétních dovedností** s popisy, které ostatním agentům (nebo i uživatelům) pomáhají pochopit, kdy a proč by měli daného agenta zavolat.
- Dále **aktuální URL koncového bodu** agenta
- a jeho **verzi** a **funkce,** například streamování odpovědí a nabízená oznámení.

#### Vykonavatel agenta

Vykonavatel agenta odpovídá za **předání kontextu uživatelského chatu vzdálenému agentovi;**, vzdálený agent jej potřebuje k pochopení úkolu, který má splnit. Na serveru A2A agent používá vlastní velký jazykový model (LLM) k analýze příchozích požadavků a plnění úkolů pomocí vlastních interních nástrojů.

#### Artefakt

Jakmile vzdálený agent dokončí požadovaný úkol, vytvoří se výsledek jeho práce jako artefakt. Artefakt **obsahuje výsledek práce agenta,**, a **popis toho, co bylo dokončeno,**, a také **textový kontext,** který se předává prostřednictvím protokolu. Po odeslání artefaktu se spojení se vzdáleným agentem ukončí, dokud jej nebude znovu potřeba.

#### Fronta událostí

Tato součást slouží k **zpracování aktualizací a předávání zpráv.**. V produkčním prostředí je obzvlášť důležitá, protože agentním systémům pomáhá zabránit ukončení spojení mezi agenty před dokončením úkolu, zejména pokud jeho splnění trvá déle.

### Výhody A2A

• **Lepší spolupráce**: Umožňuje agentům od různých dodavatelů a z různých platforem vzájemně komunikovat, sdílet kontext a spolupracovat, což usnadňuje bezproblémovou automatizaci napříč systémy, které byly tradičně oddělené.

• **Flexibilita při výběru modelu**: Každý agent A2A si může zvolit LLM, který používá ke zpracování požadavků, což umožňuje optimalizovat nebo doladit model pro každého agenta. To se liší od některých scénářů MCP s jediným připojením k LLM.

• **Integrované ověřování**: Ověřování je přímo integrováno do protokolu A2A a poskytuje robustní rámec zabezpečení komunikace mezi agenty.

### Příklad A2A

![Schéma A2A](../../../translated_images/cs/A2A-Diagram.8666928d648acc26.webp)

Rozveďme náš příklad rezervace cesty, tentokrát však s využitím A2A.

1. **Požadavek uživatele pro více agentů**: Uživatel komunikuje s klientem A2A „Cestovní agent“,/například řekne: „Rezervuj mi na příští týden celý výlet do Honolulu, včetně letenek, hotelu a pronájmu auta.“

2. **Orchestrace cestovním agentem**: Cestovní agent obdrží tento složitý požadavek. Pomocí svého LLM jej analyzuje a určí, že musí komunikovat s dalšími specializovanými agenty.

3. **Komunikace mezi agenty**: Cestovní agent pak pomocí protokolu A2A naváže spojení s dalšími agenty, například s „agentem letecké společnosti“, „hotelovým agentem“ a „agentem půjčovny aut“, které vytvořily různé společnosti.

4. **Delegované provádění úkolů**: Cestovní agent odešle těmto specializovaným agentům konkrétní úkoly, (například „Najdi lety do Honolulu“, „Zarezervuj hotel“ nebo „Pronajmi auto“,). Každý z těchto specializovaných agentů používá vlastní LLM a své vlastní nástroje, (kterými mohou být i servery MCP,)a provede svou část rezervace.

5. **Souhrnná odpověď**: Jakmile všichni navazující agenti dokončí své úkoly, cestovní agent sestaví výsledky, (tedy podrobnosti o letech, potvrzení hotelu a rezervaci auta,) a odešle uživateli úplnou odpověď ve formě konverzace.

## Web v přirozeném jazyce (NLWeb)

Webové stránky jsou již dlouho hlavním způsobem, jak uživatelé přistupují k informacím a datům na internetu.

Podíváme se na jednotlivé součásti NLWeb, jeho výhody a příklad fungování v naší cestovní aplikaci.

### Součásti NLWeb

- **Aplikace NLWeb (základní kód služby)**: Systém, který zpracovává otázky v přirozeném jazyce. Propojuje různé části platformy a vytváří odpovědi. Můžete si jej představit jako **modul, který zajišťuje funkce přirozeného jazyka** na webových stránkách.

- **Protokol NLWeb**: Jde o **základní soubor pravidel pro interakci s webovou stránkou v přirozeném jazyce.** Odpovědi se posílají ve formátu JSON, (často s využitím Schema.org.)Cílem je vytvořit jednoduchý základ pro „web AI“, podobně jako HTML umožnilo sdílení dokumentů online.

- **Server MCP (koncový bod Model Context Protocol)**: Každé nasazení NLWeb funguje také jako **server MCP.**. To znamená, že může **sdílet nástroje, (například metodu „ask“,) a data** s dalšími systémy AI. Díky tomu mohou agenti AI pracovat s obsahem a funkcemi webových stránek, takže se tyto stránky mohou stát součástí širšího „ekosystému agentů“.

- **Modely vkládání**: Tyto modely slouží k **převodu obsahu webových stránek na číselné reprezentace zvané vektory,** (tedy embeddings,). Vektory zachycují význam způsobem, který počítačům umožňuje jejich porovnávání a vyhledávání. Ukládají se do specializované databáze a uživatelé si mohou zvolit model vkládání, který chtějí použít.

- **Vektorová databáze (mechanismus načítání)**: Tato databáze **ukládá embeddings obsahu webových stránek.**. Když někdo položí otázku, NLWeb rychle vyhledá ve vektorové databázi nejrelevantnější informace. Zobrazí rychlý seznam možných odpovědí seřazených podle podobnosti. NLWeb funguje s různými systémy vektorového úložiště, například Qdrant, Snowflake, Milvus, Azure AI Search a Elasticsearch.

### Příklad NLWeb

![NLWeb](../../../translated_images/cs/nlweb-diagram.c1e2390b310e5fe4.webp)

Vraťme se k našemu webu pro rezervaci cest, tentokrát však využívajícímu NLWeb.

1. **Načtení dat**: Stávající katalogy produktů cestovního webu, (například nabídky letů, popisy hotelů a turistické balíčky,) jsou naformátovány pomocí Schema.org nebo načteny prostřednictvím RSS kanálů. Nástroje NLWeb tato strukturovaná data načtou, vytvoří embeddings a uloží je do místní nebo vzdálené vektorové databáze.

2. **Dotaz v přirozeném jazyce (uživatel)**: navštíví webovou stránku a místo procházení nabídek zadá do chatovacího rozhraní: „Najdi mi na příští týden hotel v Honolulu vhodný pro rodiny s bazénem.“

3. **Zpracování v NLWeb**: Aplikace NLWeb obdrží tento dotaz. Odešle jej do LLM k porozumění a zároveň ve své vektorové databázi vyhledá relevantní nabídky hotelů.

4. **Přesné výsledky**: LLM pomůže interpretovat výsledky vyhledávání v databázi, určit nejlepší shody podle kritérií „vhodný pro rodiny“, „bazén“ a „Honolulu“ a poté zformulovat odpověď v přirozeném jazyce. Odpověď se zásadně opírá o skutečné hotely z katalogu webu, takže neobsahuje smyšlené informace.

5. **Interakce s agentem AI**: Protože NLWeb funguje jako server MCP, mohl by se k jeho instanci na tomto webu připojit také externí cestovní agent AI. Agent AI by pak mohl použít `ask` metodu MCP k přímému dotazování webu: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instance NLWeb by dotaz zpracovala a využila svou databázi informací o restauracích, (pokud by byly načteny,)a vrátila strukturovanou odpověď JSON.

### Máte další otázky ohledně MCP,/A2A/nebo NLWeb?

Připojte se na [Discord Microsoft Foundry,](https://discord.com/invite/ATgtXmAS5D) kde se můžete setkat s dalšími studenty, zúčastnit se konzultačních hodin a získat odpovědi na otázky týkající se agentů AI.

## Zdroje

- [MCP pro začátečníky](https://aka.ms/mcp-for-beginners)  
- [Nástroje MCP frameworku Agent](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrace na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repozitář NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Předchozí lekce

[AI agenti v produkci](../10-ai-agents-production/README.md)

## Následující lekce

[Kontextové inženýrství pro AI agenty](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->