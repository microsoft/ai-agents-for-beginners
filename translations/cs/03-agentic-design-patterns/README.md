[![Jak navrhovat dobré agenty AI](../../../translated_images/cs/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_
# Principy návrhu agentů AI

## Úvod

Existuje mnoho způsobů, jak přemýšlet o vytváření agentních systémů AI. Vzhledem k tomu, že nejednoznačnost je v návrhu generativní AI vlastností, nikoli chybou, bývá pro inženýry někdy obtížné zjistit, kde vůbec začít. Vytvořili jsme sadu principů návrhu UX zaměřených na člověka, které vývojářům umožňují vytvářet agentní systémy zaměřené na zákazníky a řešit tak jejich obchodní potřeby. Tyto principy návrhu nepředstavují předepsanou architekturu, ale spíše výchozí bod pro týmy, které definují a vytvářejí agentní prostředí.

Obecně by agenti měli:

- Rozšiřovat a zvyšovat lidské schopnosti (brainstorming, řešení problémů, automatizace atd.)
- Vyplňovat mezery ve znalostech (rychle mě seznámit s určitou oblastí znalostí, překládat atd.)
- Usnadňovat a podporovat spolupráci způsobem, jakým jako jednotlivci s ostatními rádi pracujeme
- Pomáhat nám stát se lepšími verzemi sebe sama (např. životní kouč/mistr úkolů, pomoc s osvojováním dovedností emoční regulace a všímavosti, budování odolnosti atd.)

## Tato lekce se bude věnovat

- Jaké jsou principy agentního návrhu
- Jaké pokyny dodržovat při uplatňování těchto principů návrhu
- Příklady využití principů návrhu

## Cíle výuky

Po dokončení této lekce budete schopni:

1. Vysvětlit, jaké jsou principy agentního návrhu
2. Vysvětlit pokyny pro používání principů agentního návrhu
3. Porozumět tomu, jak vytvořit agenta s využitím principů agentního návrhu

## Principy agentního návrhu

![Principy agentního návrhu](../../../translated_images/cs/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Agent (prostor)

Jde o prostředí, ve kterém agent funguje. Tyto principy určují, jak navrhujeme agenty pro interakci ve fyzickém a digitálním světě.

- **Propojovat, nikoli oddělovat** – pomáhat propojovat lidi s dalšími lidmi, událostmi a využitelnými znalostmi a umožňovat tak spolupráci a navazování kontaktů.
- Agenti pomáhají propojovat události, znalosti a lidi.
- Agenti sbližují lidi. Nejsou navrženi tak, aby lidi nahrazovali nebo znevažovali.
- **Snadno dostupný, ale občas neviditelný** – agent funguje převážně na pozadí a upozorní nás jen tehdy, když je to relevantní a vhodné.
  - Oprávnění uživatelé mohou agenta snadno najít a používat na jakémkoli zařízení nebo platformě.
  - Agent podporuje multimodální vstupy a výstupy (zvuk, hlas, text atd.).
  - Agent může plynule přecházet mezi popředím a pozadím, mezi proaktivním a reaktivním režimem podle toho, jak vnímá potřeby uživatele.
  - Agent může fungovat neviditelně, ale jeho procesy na pozadí a spolupráce s dalšími agenty jsou pro uživatele transparentní a uživatel je může ovládat.

### Agent (čas)

Jde o to, jak agent funguje v čase. Tyto principy určují, jak navrhujeme agenty, kteří interagují s minulostí, přítomností a budoucností.

- **Minulost**: Ohlížení za historií, která zahrnuje stav i kontext.
  - Agent poskytuje relevantnější výsledky na základě analýzy bohatších historických dat, která nezahrnují pouze událost, osoby nebo stavy.
  - Agent vytváří souvislosti na základě minulých událostí a aktivně pracuje se vzpomínkami, aby mohl reagovat na současné situace.
- **Přítomnost**: Upozorňování namísto pouhého oznamování.
  - Agent uplatňuje komplexní přístup k interakci s lidmi. Když dojde k události, agent jde nad rámec statického oznámení nebo jiné statické formality. Může zjednodušit postupy nebo dynamicky vytvářet podněty, které ve správný okamžik nasměrují pozornost uživatele.
  - Agent poskytuje informace podle kontextu prostředí, společenských a kulturních změn a záměru uživatele.
  - Interakce s agentem může probíhat postupně a její složitost se může vyvíjet či růst, aby uživatele dlouhodobě podporovala.
- **Budoucnost**: Přizpůsobování se a vývoj.
  - Agent se přizpůsobuje různým zařízením, platformám a modalitám.
  - Agent se přizpůsobuje chování uživatele i jeho potřebám v oblasti přístupnosti a lze jej libovolně přizpůsobit.
  - Agent se utváří a vyvíjí prostřednictvím průběžné interakce s uživatelem.

### Agent (jádro)

Toto jsou klíčové prvky, které tvoří jádro návrhu agenta.

- **Přijměte nejistotu, ale budujte důvěru**.
  - Očekává se určitá míra nejistoty agenta. Nejistota je klíčovým prvkem návrhu agenta.
  - Důvěra a transparentnost jsou základními vrstvami návrhu agenta.
  - Lidé rozhodují o tom, kdy je agent zapnutý či vypnutý, a jeho stav je vždy jasně viditelný.

## Pokyny pro uplatňování těchto principů

Při používání výše uvedených principů návrhu se řiďte následujícími pokyny:

1. **Transparentnost**: Informujte uživatele o zapojení AI, o tom, jak funguje (včetně předchozích akcí), a o tom, jak poskytovat zpětnou vazbu a upravovat systém.
2. **Ovládání**: Umožněte uživateli přizpůsobovat systém, nastavovat předvolby, personalizovat jej a ovládat systém i jeho atributy (včetně možnosti zapomenout).
3. **Konzistence**: Usilujte o konzistentní multimodální prostředí napříč zařízeními a koncovými body. Kde je to možné, používejte známé prvky uživatelského rozhraní a prostředí (např. ikonu mikrofonu pro hlasovou interakci) a co nejvíce snižujte kognitivní zátěž zákazníka (např. stručnými odpověďmi, vizuálními pomůckami a obsahem „Další informace“).

## Jak navrhnout cestovního agenta s využitím těchto principů a pokynů

Představte si, že navrhujete cestovního agenta. Takto můžete přemýšlet o využití principů a pokynů pro návrh:

1. **Transparentnost** – Uživatel by měl vědět, že cestovní agent využívá AI. Poskytněte základní pokyny, jak začít (např. zprávu „Dobrý den“ nebo ukázkové výzvy). Jasně to uveďte na stránce produktu. Zobrazte seznam výzev, které uživatel zadal v minulosti. Jasně uveďte, jak lze poskytnout zpětnou vazbu (palec nahoru a dolů, tlačítko Odeslat zpětnou vazbu atd.). Jasně popište případná omezení používání agenta nebo témat, o kterých může mluvit.
2. **Ovládání** – Zajistěte, aby bylo jasné, jak může uživatel agenta upravit po jeho vytvoření, například prostřednictvím systémové výzvy. Umožněte uživateli zvolit, jak podrobný agent bude, jakým stylem bude psát a o čem by agent neměl mluvit. Umožněte uživateli zobrazit a odstranit všechny související soubory nebo data, výzvy a předchozí konverzace.
3. **Konzistence** – Zajistěte, aby ikony pro sdílení výzvy, přidání souboru či fotografie a označení osoby nebo věci byly standardní a snadno rozpoznatelné. Ikonou kancelářské sponky označte nahrání či sdílení souboru s agentem a ikonou obrázku nahrání grafiky.

## Ukázkové kódy

Použijte stejné přihlášení přes CLI, projekt Foundry a nasazení modelu jako v lekcích 01 a 02. Pokud dojde k chybě ověření přihlašovacích údajů, před změnou účtu zkontrolujte [roli tenanta, předplatného a projektu](../00-course-setup/README.md#verify-your-setup).

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Máte další otázky k návrhovým vzorům agentů AI?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), kde se můžete setkat s dalšími studenty, účastnit se konzultačních hodin a získat odpovědi na otázky týkající se agentů AI.

## Další zdroje

- <a href="https://openai.com" target="_blank">Postupy pro správu agentních systémů AI | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projekt HAX Toolkit – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Sada nástrojů pro odpovědnou AI</a>

## Předchozí lekce

[Prozkoumání agentních frameworků](../02-explore-agentic-frameworks/README.md)

## Další lekce

[Návrhový vzor použití nástrojů](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->