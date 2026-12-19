[![Jak navrhovat dobré agenty AI](../../../translated_images/cs/lesson-3-thumbnail.1092dd7a8f1074a5.webp)](https://youtu.be/m9lM8qqoOEA?si=4KimounNKvArQQ0K)

> _(Kliknutím na obrázek výše zobrazíte video k této lekci)_
# Principy návrhu agentů AI

## Úvod

O vytváření agentních systémů lze uvažovat mnoha způsoby. Vzhledem k tomu, že nejednoznačnost je v návrhu generativní AI vlastností, nikoli chybou, bývá pro vývojáře někdy obtížné vůbec určit, kde začít. Vytvořili jsme soubor principů návrhu UX zaměřených na člověka, které vývojářům pomohou vytvářet agentní systémy orientované na zákazníka a řešit jeho obchodní potřeby. Tyto principy návrhu nepředstavují závaznou architekturu, ale spíše výchozí bod pro týmy, které definují a vytvářejí prostředí agentů.

Obecně by agenti měli:

- Rozšiřovat a posilovat lidské schopnosti (brainstorming, řešení problémů, automatizace atd.)
- Doplňovat mezery ve znalostech (pomáhat mi rychle se zorientovat v oblastech znalostí, překládat atd.)
- Usnadňovat spolupráci a podporovat ji způsobem, který nám jako jednotlivcům při práci s ostatními vyhovuje
- Pomáhat nám stát se lepší verzí sebe sama (např. životní kouč/organizátor úkolů, který nám pomáhá osvojit si dovednosti emoční regulace a všímavosti, budovat odolnost atd.)

## Tato lekce se věnuje

- Co jsou principy návrhu agentů
- Jaká doporučení dodržovat při uplatňování těchto principů návrhu
- Příklady využití principů návrhu

## Cíle výuky

Po dokončení této lekce budete schopni:

1. Vysvětlit, co jsou principy návrhu agentů
2. Vysvětlit doporučení pro používání principů návrhu agentů
3. Porozumět tomu, jak vytvořit agenta podle principů návrhu agentů

## Principy návrhu agentů

![Principy návrhu agentů](../../../translated_images/cs/agentic-design-principles.1cfdf8b6d3cc73c2.webp)

### Prostor (agenta)

Jde o prostředí, ve kterém agent funguje. Tyto principy nám pomáhají navrhovat agenty pro interakci ve fyzickém i digitálním světě.

- **Propojovat, nikoli nahrazovat** – pomáhají propojovat lidi s dalšími lidmi, událostmi a využitelnými znalostmi, a umožňují tak spolupráci a navazování kontaktů.
- Agenti propojují události, znalosti a lidi.
- Agenti sbližují lidi. Jejich cílem není lidi nahrazovat ani znevažovat.
- **Snadno dostupný, ale občas neviditelný** – agent většinou funguje na pozadí a upozorní nás jen tehdy, když je to relevantní a vhodné.
  - Agent lze snadno najít a mají k němu přístup oprávnění uživatelé na jakémkoli zařízení či platformě.
  - Agent podporuje multimodální vstupy a výstupy (zvuk, hlas, text atd.).
  - Agent může plynule přecházet mezi popředím a pozadím, stejně jako mezi proaktivním a reaktivním režimem, podle toho, jak vnímá potřeby uživatele.
  - Agent může fungovat neviditelně, jeho procesy na pozadí i spolupráce s dalšími agenty jsou však pro uživatele transparentní a uživatel je může ovládat.

### Čas (agenta)

Popisuje, jak agent funguje v čase. Tyto principy nám pomáhají navrhovat agenty, kteří pracují s minulostí, přítomností i budoucností.

- **Minulost**: Reflektování historie, která zahrnuje stav i kontext.
  - Agent poskytuje relevantnější výsledky na základě analýzy bohatších historických dat, která zahrnují nejen události, osoby či stavy.
  - Agent vytváří souvislosti mezi minulými událostmi a aktivně reflektuje vzpomínky, aby mohl reagovat na současné situace.
- **Přítomnost**: Spíše pobízet než upozorňovat.
  - Agent uplatňuje komplexní přístup k interakci s lidmi. Když dojde k události, Agent jde nad rámec statického oznámení či jiné formální statické komunikace. Může zjednodušit pracovní postupy nebo dynamicky vytvářet podněty, které ve správný okamžik nasměrují pozornost uživatele.
  - Agent poskytuje informace na základě kontextu prostředí i společenských a kulturních změn a přizpůsobuje je záměrům uživatele.
  - Interakce s agentem může být postupná a rozvíjet se/a dlouhodobě růst svou složitostí, aby uživatele posilovala.
- **Budoucnost**: Přizpůsobování a vývoj.
  - Agent se přizpůsobuje různým zařízením, platformám a modalitám.
  - Agent se přizpůsobuje chování uživatele i jeho potřebám v oblasti přístupnosti a lze jej libovolně přizpůsobit.
  - Agent se utváří a vyvíjí na základě průběžné interakce s uživatelem.

### Jádro (agenta)

Jde o klíčové prvky, které tvoří jádro návrhu agenta.

- **Přijímat nejistotu, ale budovat důvěru**.
  - Určitá míra nejistoty agenta je očekávaná. Nejistota je klíčovým prvkem návrhu agenta.
  - Důvěra a transparentnost jsou základními pilíři návrhu agenta.
  - Lidé mají pod kontrolou, kdy je agent zapnutý/a kdy vypnutý, a stav agenta je vždy jasně viditelný.

## Doporučení pro uplatňování těchto principů

Při používání výše uvedených principů návrhu se řiďte těmito doporučeními:

1. **Transparentnost**: Informujte uživatele o zapojení AI a o tom, jak funguje (včetně jejích předchozích akcí), a také o tom, jak poskytovat zpětnou vazbu a upravovat systém.
2. **Kontrola**: Umožněte uživateli systém a jeho vlastnosti upravovat, nastavit předvolby, přizpůsobovat je a mít nad nimi kontrolu (včetně možnosti zapomenout).
3. **Konzistence**: Usilujte o konzistentní multimodální prostředí napříč zařízeními a koncovými body. Pokud možno používejte známé prvky uživatelského rozhraní/a uživatelského prostředí (např. ikonu mikrofonu pro hlasovou interakci) a co nejvíce snižujte kognitivní zátěž zákazníka (např. stručnými odpověďmi, vizuálními pomůckami a obsahem „Další informace“).

## Jak navrhnout cestovního agenta podle těchto principů a doporučení

Představte si, že navrhujete cestovního agenta. Při uplatňování principů návrhu a doporučení můžete postupovat takto:

1. **Transparentnost** – Dejte uživateli vědět, že cestovní agent využívá AI. Uveďte základní pokyny, jak začít (např. zprávu „Dobrý den“ nebo ukázkové výzvy). Tyto informace jasně uveďte na stránce produktu. Zobrazte seznam výzev, které uživatel zadal dříve. Vysvětlete, jak poskytnout zpětnou vazbu (palec nahoru či dolů, tlačítko Odeslat zpětnou vazbu atd.). Jasně uveďte, zda má agent omezení týkající se používání nebo témat.
2. **Kontrola** – Zajistěte, aby bylo jasné, jak může uživatel upravit agenta po jeho vytvoření, například prostřednictvím systémové výzvy. Umožněte uživateli zvolit míru podrobnosti odpovědí agenta, jeho styl psaní i případná omezení témat, o kterých by agent neměl mluvit. Umožněte uživateli zobrazit a odstranit všechny související soubory či data, výzvy a předchozí konverzace.
3. **Konzistence** – Zajistěte, aby ikony pro sdílení výzvy, přidání souboru či fotografie a označení někoho nebo něčeho byly standardní a snadno rozpoznatelné. K označení nahrávání souboru použijte ikonu kancelářské sponky/a ke sdílení s agentem a ikonu obrázku pro nahrávání grafiky.

## Ukázkové kódy

Použijte stejné přihlášení k rozhraní CLI, projekt Foundry a nasazení modelu jako v lekcích 01 a 02. Pokud dojde k chybě přihlašovacích údajů, zkontrolujte [tenanta, předplatné a roli v projektu](../00-course-setup/README.md#verify-your-setup) až poté případně změňte účty.

- Python: [Agent Framework](./code_samples/03-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/03-dotnet-agent-framework.md)


## Máte další otázky ohledně návrhových vzorů agentů AI?

Připojte se k serveru [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na otázky týkající se vašich agentů AI.

## Další zdroje

- <a href="https://openai.com" target="_blank">Postupy pro správu agentních systémů AI | OpenAI</a>
- <a href="https://microsoft.com" target="_blank">Projekt HAX Toolkit – Microsoft Research</a>
- <a href="https://responsibleaitoolbox.ai" target="_blank">Sada nástrojů pro odpovědnou AI</a>

## Předchozí lekce

[Seznámení s agentními frameworky](../02-explore-agentic-frameworks/README.md)

## Další lekce

[Návrhový vzor používání nástrojů](../04-tool-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->