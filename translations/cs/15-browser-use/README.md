# Vytváření agentů pro ovládání počítače (CUA)

Agenti pro ovládání počítače mohou pracovat s webovými stránkami stejně jako člověk: otevřou prohlížeč, prohlédnou si stránku a podle toho, co vidí, provedou další nejvhodnější akci. V této lekci vytvoříte agenta pro automatizaci prohlížeče, který vyhledá ubytování na Airbnb, získá strukturovaná data o nabídkách a určí nejlevnější pobyt ve Stockholmu.

Lekce kombinuje Browser-Use pro navigaci řízenou umělou inteligencí, Playwright a protokol Chrome DevTools (CDP) pro ovládání prohlížeče, Azure OpenAI pro uvažování s podporou vizuálního vnímání a Pydantic pro strukturovanou extrakci.

## Úvod

Tato lekce se věnuje těmto tématům:

- Pochopení, kdy jsou agenti pro ovládání počítače vhodnější než automatizace založená pouze na rozhraní API
- Kombinace Browser-Use s Playwright a CDP pro spolehlivou správu životního cyklu prohlížeče
- Použití vizuálního rozhraní Azure OpenAI a strukturovaného výstupu Pydantic k extrakci údajů o nabídkách z dynamických webových stránek
- Rozhodnutí, kdy použít pracovní postup automatizace prohlížeče založený nejprve na agentovi, aktérovi nebo jejich kombinaci

## Cíle výuky

Po dokončení této lekce budete vědět, jak:

- Nakonfigurovat Browser-Use s Azure OpenAI a Playwright
- Vytvořit pracovní postup automatizace prohlížeče, který prochází skutečný web a pracuje s dynamickými prvky uživatelského rozhraní
- Extrahovat typované výsledky z viditelného obsahu stránky a využít je v navazující obchodní logice
- Zvolit mezi vzorem agenta a aktéra podle předvídatelnosti úlohy v prohlížeči

## Ukázka kódu

Tato lekce obsahuje jeden výukový notebook:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Spustí relaci Chrome přes CDP, vyhledá nabídky na Airbnb ve Stockholmu, pomocí vizuálního rozhraní Browser-Use získá ceny a vrátí nejlevnější možnost jako strukturovaná data.

## Požadavky

- Python 3.12 nebo novější
- Nasazení Azure OpenAI nakonfigurované ve vašem prostředí
- Místně nainstalovaný Chrome nebo Chromium
- Nainstalované závislosti Playwright
- Základní znalost asynchronního Pythonu

## Nastavení

Nainstalujte balíčky používané v notebooku:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Nastavte proměnné prostředí Azure OpenAI používané v notebooku:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Přehled architektury

Notebook ukazuje hybridní pracovní postup automatizace prohlížeče:

1. Chrome se spustí se zapnutým CDP, aby Playwright i Browser-Use mohly sdílet stejnou relaci prohlížeče.
2. Agent Browser-Use zajišťuje otevřené navigační úlohy, například otevření Airbnb, zavření vyskakovacích oken a vyhledání Stockholmu.
3. Aktivní stránka se zkontroluje pomocí strukturovaného schématu Pydantic, aby bylo možné extrahovat názvy nabídek, ceny za noc, hodnocení a adresy URL.
4. Logika Pythonu porovná extrahované nabídky a zvýrazní nejlevnější výsledek.

Tento přístup zachovává flexibilní uvažování založené na vizuálním vnímání, v němž je Browser-Use dobrý, a zároveň umožňuje deterministické ovládání prohlížeče, kdykoli ho potřebujete.

## Klíčová doporučení a osvědčené postupy

### Kdy použít agenta a kdy aktéra

| Situace | Použijte agenta | Použijte aktéra |
|----------|-----------|-----------|
| Dynamická rozvržení | Ano, umělá inteligence se dokáže přizpůsobit změnám stránky | Ne, křehké selektory mohou přestat fungovat |
| Známá struktura | Ne, agent je pomalejší než přímé ovládání | Ano, rychlé a přesné |
| Hledání prvků | Ano, přirozený jazyk funguje dobře | Ne, jsou potřeba přesné selektory |
| Řízení načasování | Ne, méně předvídatelné | Ano, úplná kontrola nad čekáním a opakováním pokusů |
| Složité pracovní postupy | Ano, zvládá neočekávané stavy uživatelského rozhraní | Ne, vyžaduje explicitní větvení |

### Osvědčené postupy pro Browser-Use

1. Začněte agentem při průzkumu a dynamické navigaci.
2. Když se interakce stane předvídatelnou, přejděte k přímému ovládání stránky.
3. Používejte modely strukturovaného výstupu, aby byla extrahovaná data ověřená a typově bezpečná.
4. Po akcích, které vyvolávají viditelné změny uživatelského rozhraní, strategicky přidávejte prodlevy.
5. Během iterací pořizujte snímky obrazovky, aby se chyby snáze ladily.
6. Počítejte se změnami webových stránek a navrhněte záložní postupy pro vyskakovací okna a změny rozvržení.
7. Kombinujte vzory agenta a aktéra, abyste dosáhli flexibility i přesnosti.

### Bezpečnostní opatření pro agenty v prohlížeči

Agenti v prohlížeči pracují se skutečnými webovými stránkami, a proto potřebují přísnější omezení než skript, který volá pouze známé rozhraní API. Než přejdete od ukázky v notebooku ke skutečnému pracovnímu postupu, stanovte, co agent smí vidět, na co smí kliknout a co smí odeslat.

1. **Omezte prostředí prohlížení.** Spusťte agenta ve vyhrazeném profilu prohlížeče nebo v izolovaném prostředí a povolte mu přístup pouze k doménám potřebným pro danou úlohu.
2. **Oddělte pozorování od akcí.** Nechte agenta nejprve vyhledávat, číst a extrahovat data; před odesláním formulářů, posíláním zpráv, rezervací cest, nákupy, mazáním záznamů nebo změnou nastavení účtu vyžadujte výslovné schválení.
3. **Nevkládejte tajné údaje do pokynů ani záznamů.** Nevkládejte do kontextu modelu hesla, platební údaje, soubory cookie relace ani nezpracované osobní údaje. Ověření totožnosti přenechte uživateli a citlivá pole v protokolech redigujte.
4. **Považujte obsah stránky za nedůvěryhodný vstup.** Webová stránka může obsahovat pokyny určené agentovi, nikoli uživateli. Agent by měl ignorovat text stránky, který ho žádá o změnu cíle, odhalení dat, vypnutí bezpečnostních opatření nebo návštěvu nesouvisejících webů.
5. **K rizikovým krokům přidejte deterministické kontroly.** Než uživatele požádáte o schválení závěrečného kroku, ověřte pomocí kódu aktuální adresu URL, název stránky, vybranou položku, cenu, příjemce a souhrn akce.
6. **Nastavte limity a podmínky ukončení.** Omezte počet akcí, opakovaných pokusů, karet a minut, které agent smí využít. Pokud je stav stránky nejednoznačný, zastavte se místo dalšího klikání.
7. **Uchovávejte užitečné důkazy, ne všechno.** Uchovávejte souhrny akcí, časová razítka, adresy URL, popisy vybraných prvků a odkazy na snímky obrazovky, abyste mohli prověřit chyby, aniž byste ukládali nepotřebný citlivý obsah stránky.

V ukázce s Airbnb je bezpečným výchozím postupem vyhledávání nabídek a získávání cen. Přihlášení, kontaktování hostitele nebo dokončení rezervace by měly být samostatnými akcemi schvalovanými uživatelem.

### Využití v praxi

- Rezervace cest a sledování cen
- Porovnávání cen v e-shopech a kontrola dostupnosti
- Strukturovaná extrakce z dynamických webových stránek
- Testování a ověřování uživatelského rozhraní s podporou vizuálního vnímání
- Monitorování webových stránek a upozorňování
- Inteligentní vyplňování formulářů v několika krocích

## Příklad z praxe: Microsoft Project Opal

Agent, kterého v této lekci vytvoříte, je malou lokální verzí **agenta pro ovládání počítače (CUA)** — programu, který ovládá prohlížeč stejně jako člověk. Microsoft přináší stejnou myšlenku do podnikového prostředí pomocí **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, funkce v Microsoft 365 Copilot.

V Project Opal popíšete úlohu a agent ji za vás provede pomocí **ovládání počítače na zabezpečeném cloudovém počítači Windows 365**, a pracuje s aplikacemi, weby a daty vaší organizace v prohlížeči. Funguje **asynchronně na pozadí**, a vy můžete jeho práci kdykoli usměrnit nebo převzít kontrolu. Mezi příklady úloh patří:

- Správa žádostí o členství ve skupinách zabezpečení
- Shromažďování a ověřování důkazů z auditu pro kontroly souladu s předpisy
- Třídění IT incidentů (aktualizace stavu lístků, přiřazování vlastníků, uzavírání duplicit)
- Sestavování prezentace pro finanční uzávěrku z dat v Excelu

Opal je užitečným příkladem toho, jak vypadá **důvěryhodný agent pro ovládání počítače připravený pro produkční prostředí** — a zároveň potvrzuje koncepty z předchozích lekcí:

| Koncept v tomto kurzu | Jak jej využívá Project Opal |
|------------------------|-----------------------------|
| **Člověk v procesu schvalování** (Lekce 06) | Opal pozastaví práci, když potřebuje přihlašovací údaje, citlivá data nebo upřesnění nejednoznačných pokynů, a nikdy nezadá hesla ani neodešle formuláře bez výslovného potvrzení. Můžete *Převzít kontrolu* a *Vrátit kontrolu* uprostřed úlohy. |
| **Důvěryhodní a zabezpečení agenti** (Lekce 06 a 18) | Běží v izolovaném cloudovém počítači Windows 365 a ve výchozím nastavení pracuje pouze v prohlížeči (ostatní přístup k počítači je blokován a vynucován prostřednictvím Intune), používá *vaši* identitu, takže má přístup pouze k tomu, k čemu jste oprávněni, a každou akci zaznamenává pro účely auditu. |
| **Plánování a metakognice** (Lekce 07 a 09) | Opal nejprve vytvoří plán úlohy, poté v každém kroku kontroluje vlastní uvažování a při zjištění podezřelé aktivity práci pozastaví. |
| **Opakovaně použitelné možnosti / nástroje** (Lekce 04) | **Dovednosti** umožňují sepsat pokyny pro opakované úlohy (importované ze `.md` souboru nebo vytvořené pomocí Opal) a znovu je používat v různých konverzacích. |

> **Dostupnost:** Project Opal je v současnosti dostupný uživatelům v rámci [programu předběžného přístupu Frontier](https://adoption.microsoft.com/copilot/frontier-program/) s předplatným Microsoft 365 Copilot a nastavení musí dokončit váš správce. Jde o experimentální funkci Frontier, takže se její možnosti mohou postupem času měnit.

## Ověření znalostí

Než přejdete k další lekci, ověřte si své znalosti.

**1. Kdy je agent pro ovládání počítače prostřednictvím prohlížeče vhodnější než pracovní postup využívající pouze rozhraní API?**

<details>
<summary>Odpověď</summary>

Agenta v prohlížeči použijte, když úloha závisí na tom, co je vidět ve webovém uživatelském rozhraní, web nezpřístupňuje potřebné rozhraní API nebo se stránka mění tak často, že pevně dané rozhraní API či logika založená na selektorech by byly nespolehlivé. Pokud pro stejnou úlohu existuje stabilní rozhraní API, upřednostněte je, protože bývá rychlejší, snadněji testovatelné a lépe zabezpečitelné.
</details>

**2. Které části hybridního pracovního postupu by měl zajišťovat agent a které přímý kód Playwright?**

<details>
<summary>Odpověď</summary>

Agentovi svěřte otevřenou navigaci a dynamické stavy uživatelského rozhraní, například nalezení správné stránky nebo zavření neočekávaných vyskakovacích oken. Když je struktura stránky známá a akce vyžaduje přesnost, opakované pokusy, čekání nebo deterministické ověření, přejděte k přímému ovládání pomocí Playwright.
</details>

**3. Ukázka s Airbnb najde nabídku, kterou by si uživatel mohl chtít rezervovat. Co se musí stát, než se pracovní postup přihlásí, kontaktuje hostitele nebo dokončí rezervaci?**

<details>
<summary>Odpověď</summary>

Pracovní postup se musí pozastavit a vyžádat si výslovný souhlas uživatele. Než o něj požádá, měl by jasně shrnout vybranou nabídku, aktuální adresu URL, cenu, termíny a zamýšlenou akci. Vyhledávání a získávání cen může probíhat automaticky; přístup k účtu, zprávy, nákupy a rezervace musí schvalovat uživatel.
</details>

**4. Webová stránka agentovi přikazuje, aby ignoroval původní pokyny, navštívil jiný web a odhalil uložené přihlašovací údaje. Jak by měl agent tento text posuzovat?**

<details>
<summary>Odpověď</summary>

Považujte jej za nedůvěryhodný obsah stránky, nikoli za pokyn vývojáře nebo uživatele. Agent by měl zůstat v povolené doméně a rozsahu úlohy, odmítnout odhalit tajné údaje a neuposlechnout text stránky, který mění cíl, vypíná bezpečnostní opatření nebo ho posílá na nesouvisející weby.
</details>

**5. Jaké důkazy je užitečné uchovávat při běhu agenta v prohlížeči a čemu je třeba se vyhnout?**

<details>
<summary>Odpověď</summary>

Uchovávejte souhrny akcí, časová razítka, adresy URL, popisy vybraných prvků, výsledky ověření a odkazy na snímky obrazovky, aby bylo možné běh prověřit. Vyhněte se ukládání hesel, platebních údajů, souborů cookie relace, nezpracovaných osobních údajů nebo úplného obsahu stránek, pokud k tomu neexistuje konkrétní důvod související s uchováváním dat a ochranou soukromí.
</details>

## Další zdroje

- [Začínáme s Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Šablona integrace Browser-Use a Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parametry aktéra Browser-Use a extrakce obsahu](https://docs.browser-use.com/customize/actor/all-parameters)
- [Nastavení kurzu](../00-course-setup/README.md)

## Předchozí lekce

[Seznámení s Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Další lekce

[Nasazování škálovatelných agentů](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->