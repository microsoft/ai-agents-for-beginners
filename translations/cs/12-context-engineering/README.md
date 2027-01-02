# Inženýrství kontextu pro agenty AI

[![Inženýrství kontextu](../../../translated_images/cs/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

Pochopení složitosti aplikace, pro kterou vytváříte agenta AI, je důležité pro vytvoření spolehlivého agenta. Musíme vytvářet agenty AI, kteří účinně spravují informace, aby dokázali řešit komplexní potřeby nad rámec prompt engineeringu.

V této lekci se podíváme na to, co je inženýrství kontextu a jakou roli hraje při vytváření agentů AI.

## Úvod

V této lekci se budeme věnovat:

• **Co je inženýrství kontextu** a proč se liší od prompt engineeringu.

• **Strategie pro efektivní inženýrství kontextu**, včetně toho, jak informace vytvářet, vybírat, komprimovat a izolovat.

• **Častá selhání kontextu** která mohou narušit fungování vašeho agenta AI, a jak je napravit.

## Cíle výuky

Po dokončení této lekce budete rozumět tomu, jak:

• **Definovat inženýrství kontextu** a odlišit ho od prompt engineeringu.

• **Určit klíčové součásti kontextu** v aplikacích velkých jazykových modelů (LLM) .

• **Používat strategie pro vytváření, výběr, kompresi a izolaci kontextu** za účelem zlepšení výkonu agenta.

• **Rozpoznat častá selhání kontextu** jako je otrávení, rozptýlení, zmatení a konflikt, a používat techniky k jejich zmírnění.

## Co je inženýrství kontextu?

U agentů AI kontext určuje plánování kroků, které agent podnikne. Inženýrství kontextu je postup, který zajišťuje, aby měl agent AI k dispozici správné informace pro dokončení dalšího kroku úlohy. Velikost kontextového okna je omezená, a proto musíme jako tvůrci agentů vytvářet systémy a procesy pro správu přidávání, odebírání a zhušťování informací v kontextovém okně.

### Prompt engineering vs. inženýrství kontextu

Prompt engineering se zaměřuje na jednu sadu statických pokynů, které agenty AI účinně vedou pomocí souboru pravidel. Inženýrství kontextu se zabývá správou dynamické sady informací, včetně úvodního promptu, aby měl agent AI v průběhu času vše potřebné. Hlavní myšlenkou inženýrství kontextu je učinit tento proces opakovatelným a spolehlivým.

### Typy kontextu

[![Typy kontextu](../../../translated_images/cs/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Je důležité mít na paměti, že kontext není jen jedna věc. Informace, které agent AI potřebuje, mohou pocházet z různých zdrojů a je na nás, abychom zajistili, že k nim agent bude mít přístup:

Mezi typy kontextu, které může agent AI potřebovat spravovat, patří:

• **Pokyny:** Jde o „pravidla“ agenta – prompty, systémové zprávy, příklady few-shot (ukazující AI, jak něco udělat)a popisy nástrojů, které může používat. Právě zde se propojuje zaměření prompt engineeringu s inženýrstvím kontextu.

• **Znalosti:** Patří sem fakta, informace získané z databází nebo dlouhodobé vzpomínky, které agent nashromáždil. Zahrnuje to také integraci systému generování s rozšířeným vyhledáváním (RAG) pro případ, že agent potřebuje přístup k různým úložištím znalostí a databázím.

• **Nástroje:** Jde o definice externích funkcí, API a serverů MCP, které může agent volat, a také o zpětnou vazbu (výsledky) získané při jejich používání.

• **Historie konverzace:** Probíhající dialog s uživatelem. Časem jsou tyto konverzace delší a složitější, takže zabírají místo v kontextovém okně.

• **Preference uživatele:** Informace o tom, co se uživateli v průběhu času líbí nebo nelíbí. Lze je ukládat a využívat při důležitých rozhodnutích, která mají uživateli pomoci.

## Strategie pro efektivní inženýrství kontextu

### Strategie plánování

[![Osvědčené postupy pro inženýrství kontextu](../../../translated_images/cs/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Dobré inženýrství kontextu začíná dobrým plánováním. Následující postup vám pomůže začít přemýšlet o tom, jak tento přístup uplatnit:

1. **Jasně definujte výsledky** – Výsledky úloh, které budou agenti AI dostávat, by měly být jasně definované. Odpovězte si na otázku: „Jak bude vypadat svět, až agent AI úlohu dokončí?“ Jinými slovy, jakou změnu, informaci nebo odpověď by měl uživatel získat po interakci s agentem AI.
2. **Zmapujte kontext** – Jakmile definujete výsledky práce agenta AI, musíte si odpovědět na otázku: „Jaké informace potřebuje agent AI k dokončení této úlohy?“ Pak můžete začít mapovat, kde se tyto informace nacházejí.
3. **Vytvořte kontextové toky** – Když už víte, kde se informace nacházejí, musíte si odpovědět na otázku: „Jak agent tyto informace získá?“ Lze to provést různými způsoby, například pomocí RAG, serverů MCP a dalších nástrojů.

### Praktické strategie

Plánování je důležité, ale jakmile začnou informace proudit do kontextového okna agenta, potřebujeme praktické strategie pro jejich správu:

#### Správa kontextu

Některé informace se do kontextového okna přidají automaticky, ale inženýrství kontextu znamená převzít nad nimi aktivnější kontrolu. Toho lze dosáhnout několika strategiemi:

 1. **Pracovní poznámky agenta**
 Agent AI si díky nim může během jedné relace zapisovat důležité informace o aktuálních úlohách a interakcích s uživatelem. Měly by být uloženy mimo kontextové okno – v souboru nebo objektu za běhu – odkud je agent může v případě potřeby během této relace později načíst.

 2. **Paměti**
 Pracovní poznámky se hodí ke správě informací mimo kontextové okno jedné relace. Paměti umožňují agentům ukládat a načítat důležité informace napříč více relacemi. Může jít například o souhrny, preference uživatele a zpětnou vazbu pro budoucí vylepšení.

 3. **Komprese kontextu**
  Jakmile se kontextové okno zaplní a blíží se svému limitu, lze použít techniky, jako je shrnutí a ořezávání. To zahrnuje buď ponechání pouze nejdůležitějších informací, nebo odstranění starších zpráv.
  
 4. **Systémy s více agenty**
  Vývoj systému s více agenty je jednou z forem inženýrství kontextu, protože každý agent má vlastní kontextové okno. Při vytváření těchto systémů je třeba naplánovat také to, jak se bude kontext sdílet a předávat mezi jednotlivými agenty.
  
 5. **Prostředí sandboxu**
  Pokud agent potřebuje spustit kód nebo zpracovat velké množství informací v dokumentu, může zpracování výsledků spotřebovat značné množství tokenů. Místo ukládání všeho do kontextového okna může agent využít prostředí sandboxu, které kód spustí a agentovi umožní přečíst pouze výsledky a další důležité informace.
  
 6. **Objekty stavu za běhu**
   Dosáhnete toho vytvořením kontejnerů s informacemi, které agentovi zpřístupní údaje potřebné v konkrétních situacích. U komplexní úlohy může agent postupně ukládat výsledky každého dílčího kroku, takže kontext zůstane propojený pouze s danou dílčí úlohou.

#### Kontrola kontextu

Po použití některé z těchto strategií stojí za to ověřit, co další volání modelu skutečně obdrželo. Při ladění si můžete položit užitečnou otázku:

> Načetl agent příliš mnoho kontextu, nesprávný kontext, nebo mu naopak chyběl potřebný kontext?

K zodpovězení této otázky nemusíte zaznamenávat celé prompty, výstupy nástrojů ani obsah paměti. V produkčním prostředí upřednostňujte stručné záznamy o kontrole kontextu, které zachycují počty, ID, hashe a štítky zásad:

- **Výběr:** Sledujte, kolik kandidátních úryvků, nástrojů nebo vzpomínek se zvažovalo, kolik jich bylo vybráno a jaké pravidlo nebo skóre způsobilo vyřazení ostatních.
- **Komprese:** Zaznamenejte rozsah zdroje nebo ID trasování, ID souhrnu, odhadovaný počet tokenů před kompresí a po ní a také to, zda byl původní obsah z dalšího volání vyloučen.
- **Izolace:** Poznamenejte si, která dílčí úloha běžela v samostatném agentovi, relaci nebo sandboxu, jaký omezený souhrn se vrátil a zda rozsáhlý výstup nástroje zůstal mimo kontext nadřazeného agenta.
- **Paměť a RAG:** Ukládejte ID načtených dokumentů, ID pamětí, skóre, vybraná ID a stav redakce namísto celého načteného textu.
- **Bezpečnost a ochrana soukromí:** Namísto citlivého textu promptů, argumentů nástrojů, jejich výsledků nebo obsahu uživatelské paměti upřednostňujte hashe, ID, rozsahy počtu tokenů a štítky zásad.

Cílem není uchovávat více kontextu. Je jím zanechat dostatek důkazů, aby vývojář dokázal zjistit, která strategie práce s kontextem se použila a zda zamýšleným způsobem ovlivnila další volání modelu.

### Příklad inženýrství kontextu

Představme si, že chceme, aby agent AI **"Zarezervuj mi cestu do Paříže."**

• Jednoduchý agent používající pouze prompt engineering by mohl odpovědět: **"Dobře, kdy byste chtěli jet do Paříže??**". Zpracoval pouze vaši přímou otázku v okamžiku, kdy ji uživatel položil.

• Agent využívající popsané strategie inženýrství kontextu by toho udělal mnohem více. Ještě před odpovědí by například mohl:

  ◦ **Zkontrolovat váš kalendář** a najít volné termíny (získat aktuální údaje).

 ◦ **Vybavit si vaše dřívější cestovní preference** (z dlouhodobé paměti) například preferovanou leteckou společnost, rozpočet nebo to, zda dáváte přednost přímým letům.

 ◦ **Zjistit, které nástroje jsou k dispozici** pro rezervaci letů a hotelů.

- Příklad odpovědi by pak mohl znít: „Ahoj [Your Name]! Vidím, že máte volno první týden v říjnu. Mám vyhledat přímé lety do Paříže [Preferred Airline] u vaší obvyklé letecké společnosti [Budget]v rámci vašeho obvyklého rozpočtu?“ Tato bohatší odpověď zohledňující kontext ukazuje sílu inženýrství kontextu.

## Častá selhání kontextu

### Otrávení kontextu

**Co to je:** Když se do kontextu dostane halucinace (nepravdivá informace vytvořená LLM) nebo chyba a opakovaně se na ně odkazuje, může agent začít sledovat nedosažitelné cíle nebo vytvářet nesmyslné strategie.

**Jak postupovat:** Zaveďte **ověřování kontextu** a **karanténu**. Před přidáním informací do dlouhodobé paměti je ověřujte. Pokud zjistíte možné otrávení, začněte s novými kontextovými vlákny, abyste zabránili šíření chybných informací.

**Příklad rezervace cesty:** Agent si vymyslí **přímý let z malého místního letiště do vzdáleného mezinárodního města** které ve skutečnosti mezinárodní lety nenabízí. Tento neexistující let se uloží do kontextu. Když později požádáte agenta o rezervaci, bude se opakovaně pokoušet najít letenky na této nemožné trase, což povede k opakovaným chybám.

**Řešení:** Zaveďte krok, který **ověří existenci letu a trasu pomocí rozhraní API s aktuálními údaji** _před_ přidáním údajů o letu do pracovního kontextu agenta. Pokud ověření selže, chybná informace se „umístí do karantény“ a dále se nepoužívá.

### Rozptýlení kontextem

**Co to je:** Když se kontext natolik rozroste, že se model příliš soustředí na nahromaděnou historii namísto využití toho, co se naučil při trénování. To vede k opakovaným nebo neužitečným akcím. Modely mohou začít chybovat ještě předtím, než se kontextové okno zaplní.

**Jak postupovat:** Používejte **shrnování kontextu**. Nahromaděné informace pravidelně zhušťujte do kratších souhrnů, které zachovají důležité podrobnosti a odstraní nadbytečnou historii. Tím pomůžete znovu „zaostřit“ pozornost.

**Příklad rezervace cesty:** Dlouho jste probírali různé vysněné destinace, včetně podrobného vyprávění o cestě s batohem, kterou jste podnikli před dvěma lety. Když nakonec požádáte agenta, aby **"mi našel levný let na** **příští měsíc****,"** zahltí ho staré, nepodstatné podrobnosti a bude se vás dál ptát na vybavení na cestu s batohem nebo na dřívější itineráře, místo aby se věnoval aktuální žádosti.

**Řešení:** Po určitém počtu zpráv nebo když se kontext příliš rozroste by měl agent **shrnout nejnovější a nejdůležitější části konverzace** – zaměřit se na vaše aktuální termíny a cílovou destinaci – a pro další volání LLM použít tento zhuštěný souhrn, zatímco méně důležitou historii konverzace zahodí.

### Zmatení kontextem

**Co to je:** Když zbytečný kontext, často v podobě příliš mnoha dostupných nástrojů, způsobí, že model vytváří špatné odpovědi nebo volá irelevantní nástroje. Menší modely jsou k tomu obzvlášť náchylné.

**Jak postupovat:** Zaveďte **správu sady dostupných nástrojů** pomocí technik RAG. Ukládejte popisy nástrojů do vektorové databáze a vybírejte _pouze_ nejrelevantnější nástroje pro každý konkrétní úkol. Výzkumy ukazují, že počet vybraných nástrojů by měl být nižší než 30.

**Příklad rezervace cesty:** Agent má přístup k desítkám nástrojů: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`atd. Požádáte ho: **"Jak se nejlépe pohybovat po Paříži?"** Vzhledem k obrovskému počtu nástrojů se agent zmate a pokusí se zavolat `book_flight` _v rámci_ Paříže nebo `rent_car` přestože dáváte přednost veřejné dopravě, protože se popisy nástrojů mohou překrývat nebo agent nedokáže určit, který nástroj je nejlepší.

**Řešení:** Používejte **RAG nad popisy nástrojů**. Když se zeptáte na možnosti dopravy po Paříži, systém dynamicky načte _pouze_ nejrelevantnější nástroje, například `rent_car` nebo `public_transport_info` podle vašeho dotazu a předá LLM úzce zaměřenou sadu nástrojů.

### Konflikt v kontextu

**Co to je:** Když kontext obsahuje protichůdné informace, což vede k nekonzistentnímu uvažování nebo špatným závěrečným odpovědím. Často k tomu dochází, když informace přicházejí postupně a v kontextu zůstávají původní nesprávné předpoklady.

**Jak postupovat:** Používejte **pročišťování kontextu** a **odkládání informací**. Pročišťování znamená odstraňovat zastaralé nebo protichůdné informace, jakmile přicházejí nové podrobnosti. Odkládání informací poskytuje modelu samostatný pracovní prostor „poznámkového bloku“, kde může informace zpracovávat, aniž by zahlcoval hlavní kontext.

**Příklad rezervace cesty:** Nejprve svému agentovi řeknete, **"Chci letět v ekonomické třídě."** Později během konverzace změníte názor a řeknete, **"Vlastně, na tuto cestu zvolme business třídu."** Pokud obě instrukce zůstanou v kontextu, agent může získat protichůdné výsledky vyhledávání nebo být zmatený ohledně toho, které preferenci má dát přednost.

**Řešení:** Použijte **ořezávání kontextu**. Když je nová instrukce v rozporu se starou, starší instrukce se z kontextu odstraní nebo se výslovně přepíše. Agent může také použít **pracovní poznámkový blok** k vyřešení protichůdných preferencí před rozhodnutím, čímž zajistí, že jeho jednání bude řídit pouze konečná, konzistentní instrukce.

## Máte další otázky ohledně práce s kontextem?

Připojte se na [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na své otázky týkající se AI agentů.
## Předchozí lekce

[Agentní protokoly](../11-agentic-protocols/README.md)

## Další lekce

[Paměť pro AI agenty](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->