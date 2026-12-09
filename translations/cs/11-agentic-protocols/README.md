# Používání agentických protokolů (MCP, A2A a NLWeb)

[![Agentické protokoly](../../../translated_images/cs/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

S rostoucím využíváním AI agentů roste i potřeba protokolů, které zajišťují standardizaci, zabezpečení a podporu otevřených inovací. V této lekci se zaměříme na 3 protokoly, které se snaží tuto potřebu naplnit – Model Context Protocol (MCP), Agent to Agent (A2A) a Natural Language Web (NLWeb).

## Úvod

V této lekci se zaměříme na:

• Jak **MCP** umožňuje AI agentům přistupovat k externím nástrojům a datům za účelem plnění úkolů uživatelů.

•  Jak **A2A** umožňuje komunikaci a spolupráci mezi různými AI agenty.

• Jak **NLWeb** přináší rozhraní v přirozeném jazyce na libovolné webové stránky a umožňuje AI agentům objevovat jejich obsah a pracovat s ním.

## Cíle výuky

• **Určit** hlavní účel a přínosy MCP, A2A a NLWeb v kontextu AI agentů.

• **Vysvětlit**, jak jednotlivé protokoly usnadňují komunikaci a interakci mezi LLM, nástroji a dalšími agenty.

• **Rozpoznat** odlišné role, které jednotlivé protokoly hrají při vytváření komplexních agentických systémů.

## Model Context Protocol

**Model Context Protocol (MCP)** je otevřený standard, který aplikacím poskytuje standardizovaný způsob předávání kontextu a nástrojů modelům LLM. Umožňuje vytvořit „univerzální adaptér“ pro různé zdroje dat a nástroje, ke kterým se AI agenti mohou připojit jednotným způsobem.

Podíváme se na součásti MCP, jeho výhody ve srovnání s přímým použitím API a na příklad toho, jak mohou AI agenti využívat server MCP.

### Základní součásti MCP

MCP funguje na **architektuře klient-server** a jeho hlavními součástmi jsou:

• **Hostitelé** jsou aplikace LLM (například editor kódu jako VSCode), které zahajují připojení k serveru MCP.

• **Klienti** jsou součásti hostitelské aplikace, které udržují připojení jedna ku jedné k serverům.

• **Servery** jsou odlehčené programy, které zpřístupňují konkrétní funkce.

Součástí protokolu jsou tři základní primitiva, tedy funkce serveru MCP:

• **Nástroje**: Jedná se o samostatné akce nebo funkce, které může AI agent zavolat a provést tak nějakou činnost. Služba počasí může například zpřístupnit nástroj „získat počasí“ a server elektronického obchodu nástroj „koupit produkt“. Servery MCP ve výčtu svých funkcí uvádějí název, popis a vstupní/výstupní schéma každého nástroje.

• **Zdroje**: Jedná se o položky dat nebo dokumenty pouze pro čtení, které může server MCP poskytovat a klienti si je mohou na vyžádání načíst. Příkladem je obsah souborů, záznamy v databázi nebo soubory protokolů. Zdroje mohou být textové (například kód nebo JSON) nebo binární (například obrázky nebo soubory PDF).

• **Výzvy**: Jedná se o předdefinované šablony, které nabízejí doporučené výzvy a umožňují tak vytvářet komplexnější pracovní postupy.

### Výhody MCP

MCP přináší AI agentům významné výhody:

• **Dynamické vyhledávání nástrojů**: Agenti mohou dynamicky získávat seznam dostupných nástrojů ze serveru spolu s popisy jejich funkcí. To se liší od tradičních API, která často vyžadují statické naprogramování integrací, takže každá změna API vyžaduje aktualizaci kódu. MCP nabízí přístup „integrujte jednou“, který přináší větší přizpůsobivost.

• **Interoperabilita napříč modely LLM**: MCP funguje s různými modely LLM a umožňuje flexibilně měnit základní modely a vyhodnocovat, které podávají lepší výsledky.

• **Standardizované zabezpečení**: MCP obsahuje standardní metodu ověřování, což usnadňuje rozšiřování při přidávání přístupu k dalším serverům MCP. Je to jednodušší než spravovat různé klíče a typy ověřování pro různá tradiční API.

### Příklad MCP

![Diagram MCP](../../../translated_images/cs/mcp-diagram.e4ca1cbd551444a1.webp)

Představte si, že si uživatel chce pomocí AI asistenta využívajícího MCP rezervovat let.

1. **Připojení**: AI asistent (klient MCP) se připojí k serveru MCP, který poskytuje letecká společnost.

2. **Vyhledání nástrojů**: Klient se serveru MCP letecké společnosti zeptá: „Jaké nástroje máte k dispozici?“ Server odpoví nástroji, jako jsou „vyhledat lety“ a „rezervovat lety“.

3. **Vyvolání nástroje**: Poté požádáte AI asistenta: „Vyhledej prosím let z Portlandu do Honolulu.“ AI asistent pomocí svého modelu LLM zjistí, že potřebuje zavolat nástroj „vyhledat lety“, a předá serveru MCP příslušné parametry (místo odletu, cílovou destinaci).

4. **Provedení a odpověď**: Server MCP funguje jako obal a provede skutečné volání interního rezervačního API letecké společnosti. Poté přijme informace o letu (například data ve formátu JSON) a odešle je zpět AI asistentovi.

5. **Další interakce**: AI asistent zobrazí možnosti letů. Jakmile jeden vyberete, asistent může na stejném serveru MCP zavolat nástroj „rezervovat let“ a rezervaci dokončit.

## Protokol Agent-to-Agent (A2A)

Zatímco MCP se zaměřuje na propojení modelů LLM s nástroji, **protokol Agent-to-Agent (A2A)** jde o krok dál a umožňuje komunikaci a spolupráci mezi různými AI agenty. A2A propojuje AI agenty napříč různými organizacemi, prostředími a technologickými platformami, aby společně plnili úkol.

Prozkoumáme součásti a výhody A2A a také příklad jeho využití v naší cestovní aplikaci.

[Notebook cestovního agenta](./code_samples/11-a2a-agent-framework.ipynb) předává zprávy mezi agenty v rámci jednoho procesu Pythonu. Využívá [standardní nastavení kurzu](../00-course-setup/README.md), nikoli klienta ani server A2A.

Chcete-li se místo toho připojit ke vzdálenému agentovi A2A, nainstalujte ve stejném prostředí [volitelné požadavky A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt). Spusťte z kořenového adresáře úložiště `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Tím se nainstaluje předběžná verze adaptéru `agent-framework-a2a` od Microsoftu a kompatibilní knihovna protokolu `a2a-sdk`. Příklad klienta najdete v části [Připojení k agentovi A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python).

### Základní součásti A2A

A2A se zaměřuje na umožnění komunikace mezi agenty a jejich spolupráce při plnění dílčích úkolů uživatele. K tomu přispívá každá součást protokolu:

#### Karta agenta

Podobně jako server MCP poskytuje seznam nástrojů obsahuje karta agenta:
- Název agenta.
- **Popis obecných úloh**, které agent plní.
- **Seznam konkrétních dovedností** s popisy, které ostatním agentům (nebo i uživatelům) pomáhají pochopit, kdy a proč by daného agenta chtěli zavolat.
- **Aktuální adresa URL koncového bodu** agenta
- **Verzi** a **funkce** agenta, například streamované odpovědi a nabízená oznámení.

#### Vykonavatel agenta

Vykonavatel agenta zodpovídá za **předání kontextu uživatelského chatu vzdálenému agentovi**; vzdálený agent jej potřebuje, aby pochopil úkol, který má splnit. Na serveru A2A používá agent svůj vlastní velký jazykový model (LLM) k analýze příchozích požadavků a plnění úkolů pomocí vlastních interních nástrojů.

#### Artefakt

Jakmile vzdálený agent dokončí požadovaný úkol, vytvoří se výsledek jeho práce jako artefakt. Artefakt **obsahuje výsledek práce agenta**, **popis toho, co bylo dokončeno**, a **textový kontext**, který se předává prostřednictvím protokolu. Po odeslání artefaktu se spojení se vzdáleným agentem uzavře, dokud jej nebude znovu potřeba.

#### Fronta událostí

Tato součást slouží k **zpracování aktualizací a předávání zpráv**. V produkčním prostředí je pro agentické systémy obzvlášť důležitá, protože brání předčasnému ukončení spojení mezi agenty před dokončením úkolu, zejména pokud jeho splnění trvá delší dobu.

### Výhody A2A

• **Rozšířená spolupráce**: Umožňuje agentům od různých dodavatelů a na různých platformách komunikovat, sdílet kontext a spolupracovat, což usnadňuje bezproblémovou automatizaci napříč systémy, které byly dříve oddělené.

• **Flexibilní výběr modelu**: Každý agent A2A se může rozhodnout, který model LLM bude používat ke zpracování požadavků, a umožňuje tak optimalizované nebo doladěné modely pro jednotlivé agenty. To se liší od některých scénářů MCP, kde se používá jediné připojení k modelu LLM.

• **Integrované ověřování**: Ověřování je přímo součástí protokolu A2A a poskytuje robustní bezpečnostní rámec pro interakce mezi agenty.

### Příklad A2A

![Diagram A2A](../../../translated_images/cs/A2A-Diagram.8666928d648acc26.webp)

Rozšiřme náš scénář rezervace cesty, tentokrát však s využitím A2A.

1. **Požadavek uživatele víceagentnímu systému**: Uživatel komunikuje s klientem/agentem A2A „Cestovní agent“, například řekne: „Rezervuj mi prosím na příští týden celý výlet do Honolulu, včetně letů, hotelu a pronájmu auta.“

2. **Koordinace cestovním agentem**: Cestovní agent obdrží tento komplexní požadavek. Pomocí svého modelu LLM úkol analyzuje a určí, že musí komunikovat s dalšími specializovanými agenty.

3. **Komunikace mezi agenty**: Cestovní agent pak pomocí protokolu A2A naváže spojení s navazujícími agenty, například s „agentem letecké společnosti“, „hotelovým agentem“ a „agentem půjčovny aut“, které vytvořily různé společnosti.

4. **Delegované plnění úkolů**: Cestovní agent odešle těmto specializovaným agentům konkrétní úkoly (například „Najdi lety do Honolulu“, „Zarezervuj hotel“, „Půjč auto“). Každý z těchto specializovaných agentů, který používá vlastní modely LLM a nástroje (jimiž mohou být i samotné servery MCP), provede příslušnou část rezervace.

5. **Souhrnná odpověď**: Jakmile všichni navazující agenti dokončí své úkoly, cestovní agent shrne výsledky (podrobnosti o letu, potvrzení hotelu, rezervaci auta) a odešle uživateli ucelenou odpověď ve stylu chatu.

## Natural Language Web (NLWeb)

Webové stránky jsou již dlouho hlavním způsobem, jak uživatelé získávají informace a data na internetu.

Podíváme se na jednotlivé součásti NLWeb, jeho výhody a na příklad fungování NLWeb v naší cestovní aplikaci.

### Součásti NLWeb

- **Aplikace NLWeb (kód hlavní služby)**: Systém, který zpracovává otázky v přirozeném jazyce. Propojuje různé části platformy a vytváří odpovědi. Lze si ji představit jako **motor, který pohání funkce webu pro práci s přirozeným jazykem**.

- **Protokol NLWeb**: Jedná se o **základní soubor pravidel pro interakci s webem v přirozeném jazyce**. Odesílá odpovědi ve formátu JSON (často s použitím Schema.org). Jeho účelem je vytvořit jednoduchý základ pro „web s umělou inteligencí“, podobně jako HTML umožnilo sdílení dokumentů online.

- **Server MCP (koncový bod Model Context Protocol)**: Každé nastavení NLWeb funguje také jako **server MCP**. To znamená, že může s dalšími systémy AI **sdílet nástroje (například metodu „ask“) a data**. Obsah a funkce webu tak mohou v praxi využívat AI agenti a web se může stát součástí širšího „ekosystému agentů“.

- **Vkládací modely**: Tyto modely slouží k **převodu obsahu webu na číselné reprezentace zvané vektory** (vložení). Vektory zachycují význam způsobem, který počítačům umožňuje porovnávat a vyhledávat. Ukládají se do specializované databáze a uživatelé si mohou zvolit, který vkládací model chtějí používat.

- **Vektorová databáze (mechanismus vyhledávání)**: Tato databáze **ukládá vektory obsahu webu**. Když někdo položí otázku, NLWeb vektorovou databázi zkontroluje a rychle najde nejrelevantnější informace. Nabídne rychlý seznam možných odpovědí seřazených podle podobnosti. NLWeb funguje s různými systémy vektorového úložiště, například Qdrant, Snowflake, Milvus, Azure AI Search a Elasticsearch.

### Příklad NLWeb

![NLWeb](../../../translated_images/cs/nlweb-diagram.c1e2390b310e5fe4.webp)

Vraťme se znovu k našemu webu pro rezervaci cest, tentokrát však s podporou NLWeb.

1. **Načtení dat**: Existující katalogy produktů cestovního webu (například nabídky letů, popisy hotelů, zájezdy) jsou formátovány pomocí Schema.org nebo načteny prostřednictvím kanálů RSS. Nástroje NLWeb tato strukturovaná data načtou, vytvoří vektory a uloží je do místní nebo vzdálené vektorové databáze.

2. **Dotaz v přirozeném jazyce (člověk)**: Uživatel navštíví web a místo procházení nabídek napíše do chatovacího rozhraní: „Najdi mi na příští týden hotel v Honolulu vhodný pro rodiny s dětmi a s bazénem.“

3. **Zpracování v NLWeb**: Aplikace NLWeb obdrží tento dotaz. Odešle jej modelu LLM k pochopení a zároveň vyhledá relevantní nabídky hotelů ve své vektorové databázi.

4. **Přesné výsledky**: Model LLM pomůže interpretovat výsledky vyhledávání z databáze, určit nejvhodnější nabídky podle kritérií „vhodný pro rodiny s dětmi“, „bazén“ a „Honolulu“ a poté sestavit odpověď v přirozeném jazyce. Důležité je, že odpověď uvádí skutečné hotely z katalogu webu, takže nedochází k vymýšlení informací.

5. **Interakce s AI agentem**: Protože NLWeb funguje jako server MCP, může se k instanci NLWeb na tomto webu připojit také externí AI cestovní agent. AI agent pak může použít metodu MCP `ask` a dotázat se přímo webu: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instance NLWeb dotaz zpracuje, využije svou databázi informací o restauracích (pokud je načtena) a vrátí strukturovanou odpověď JSON.

### Máte další otázky ohledně MCP/A2A/NLWeb?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde se můžete setkat s dalšími studenty, zúčastnit se konzultačních hodin a získat odpovědi na otázky týkající se AI agentů.

## Zdroje

- [MCP pro začátečníky](https://aka.ms/mcp-for-beginners)  
- [Nástroje MCP frameworku agentů](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrace na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repozitář NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Předchozí lekce

[AI agenti v produkci](../10-ai-agents-production/README.md)

## Další lekce

[Inženýrství kontextu pro AI agenty](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->