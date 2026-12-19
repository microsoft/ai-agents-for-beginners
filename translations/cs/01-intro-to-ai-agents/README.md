[![Úvod do AI agentů](../../../translated_images/cs/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknutím na obrázek výše spustíte video k této lekci)_

# Úvod do AI agentů a případy jejich použití

Vítejte v kurzu **AI agenti pro začátečníky** kurzu! Tento kurz vám poskytne základní znalosti i funkční kód, se kterými můžete začít vytvářet AI agenty od nuly.

Přijďte nás pozdravit v komunitě <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord</a> — najdete tam spoustu studentů a tvůrců AI, kteří vám rádi odpoví na otázky.

Než se pustíme do vytváření, ujistěme se, že skutečně rozumíme tomu, co AI agent *je* a kdy má smysl ho použít.

---

## Úvod

V této lekci se probírá:

- Co jsou AI agenti a jaké existují jejich typy
- Pro jaké úlohy se AI agenti nejlépe hodí
- Základní stavební prvky, které použijete při navrhování agentického řešení

## Cíle výuky

Na konci této lekce byste měli umět:

- Vysvětlit, co je AI agent a čím se liší od běžného řešení AI
- Vědět, kdy sáhnout po AI agentovi (a kdy ne)
- Navrhnout základní podobu agentického řešení skutečného problému

---

## Definice AI agentů a typy AI agentů

### Co jsou AI agenti?

Můžeme si to představit jednoduše:

> **AI agenti jsou systémy, které umožňují velkým jazykovým modelům (LLM) skutečně *jednat* — tím, že jim poskytují nástroje a znalosti k působení ve světě, místo aby pouze odpovídaly na výzvy.**

Pojďme si to trochu rozebrat:

- **Systém** — AI agent není jen jedna věc. Je to soubor částí, které spolupracují. Každý agent má v jádru tři součásti:
  - **Prostředí** — Prostor, ve kterém agent pracuje. U agenta pro rezervaci cest by to byla samotná rezervační platforma.
  - **Senzory** — Způsob, jakým agent zjišťuje aktuální stav svého prostředí. Náš cestovní agent by mohl ověřovat dostupnost hotelů nebo ceny letenek.
  - **Aktuátory** — Způsob, jakým agent provádí akce. Cestovní agent by mohl rezervovat pokoj, odeslat potvrzení nebo zrušit rezervaci.

![Co jsou AI agenti?](../../../translated_images/cs/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Velké jazykové modely** — Agenti existovali už před LLM, ale právě LLM dělají moderní agenty tak výkonnými. Rozumějí přirozenému jazyku, uvažují v kontextu a dokážou vágní požadavek uživatele proměnit v konkrétní plán činnosti.

- **Provádění akcí** — Bez agentního systému LLM pouze generuje text. V agentním systému může LLM skutečně *provádět* jednotlivé kroky — prohledávat databázi, volat rozhraní API, odesílat zprávy.

- **Přístup k nástrojům** — Nástroje, které může agent používat, závisí na (1) prostředí, ve kterém běží, a na tom, (2) co mu vývojář zpřístupnil. Cestovní agent může vyhledávat lety, ale nemůže upravovat záznamy zákazníků — záleží na tom, co mu připojíte.

- **Paměť a znalosti** — Agenti mohou mít krátkodobou paměť (aktuální konverzaci) i dlouhodobou paměť (databázi zákazníků, předchozí interakce). Cestovní agent si může „pamatovat“, že dáváte přednost sedadlům u okna.

---

### Různé typy AI agentů

Ne všichni agenti jsou vytvořeni stejně. Zde je přehled hlavních typů na příkladu agenta pro rezervaci cest:

| **Typ agenta** | **Co dělá** | **Příklad cestovního agenta** |
|---|---|---|
| **Jednoduché reflexní agenty** | Řídí se pevně zakódovanými pravidly — bez paměti a plánování. | Uvidí e-mail se stížností → přepošle ho zákaznickému servisu. A tím to končí. |
| **Modelové reflexní agenty** | Udržují si interní model světa a aktualizují ho podle toho, jak se věci mění. | Sledují historické ceny letenek a upozorňují na trasy, jejichž ceny náhle vzrostly. |
| **Cílově orientovaní agenti** | Mají stanovený cíl a postupně hledají způsob, jak ho dosáhnout. | Zarezervuje celý výlet (lety, auto, hotel) z vaší aktuální polohy do cílové destinace. |
| **Agenti založení na užitku** | Nenajdou jen *nějaké* řešení — najdou to *nejlepší* zvážením různých kompromisů. | Vyvažují cenu a pohodlí a hledají cestu, která nejlépe odpovídá vašim preferencím. |
| **Učící se agenti** | Postupem času se zlepšují tím, že se učí ze zpětné vazby. | Upravují budoucí doporučení rezervací podle výsledků dotazníku po cestě. |
| **Hierarchičtí agenti** | Agent vyšší úrovně rozděluje práci na dílčí úlohy a deleguje je agentům nižší úrovně. | Požadavek „zrušit cestu“ se rozdělí na zrušení letu, hotelu a pronájmu auta — každé vyřizuje samostatný podřízený agent. |
| **Systémy s více agenty (MAS)** | Spolupracuje více nezávislých agentů (nebo si konkurují). | Spolupráce: samostatní agenti zajišťují hotely, lety a zábavu. Konkurence: několik agentů soupeří o rezervaci hotelových pokojů za nejlepší cenu. |

Platformy Microsoftu také rozlišují agenty podle toho, kdo řídí orchestraci — logiku, která rozhoduje, jaký krok následuje. Tyto volby platformy jsou oddělené od výše uvedených typů založených na chování: váš cestovní asistent může využívat orchestraci Microsoftu nebo váš vlastní kód. Možnosti porovnáte v přehledu [Typy agentů Microsoftu v kostce v lekci 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kdy používat AI agenty

To, že *můžete* použít AI agenta, ještě neznamená, že byste ho vždy *měli*. Tady jsou situace, ve kterých se agenti opravdu osvědčí:

![Kdy používat AI agenty?](../../../translated_images/cs/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Otevřené problémy** — Když nelze kroky k vyřešení problému předem naprogramovat. LLM musí dynamicky najít postup.
- **Vícekrokové procesy** — Úlohy, které vyžadují použití nástrojů v několika kolech, nikoli jen jediné vyhledání nebo generování.
- **Postupné zlepšování** — Když chcete, aby se systém zlepšoval na základě zpětné vazby uživatelů nebo signálů z prostředí.

Podrobněji se podíváme na to, kdy (a kdy *ne*) používat AI agenty v lekci **Budování důvěryhodných AI agentů** , která následuje později v kurzu.

---

## Základy agentických řešení

### Vývoj agentů

První věcí při vytváření agenta je určit, *co dokáže* — tedy jeho nástroje, akce a chování.

V tomto kurzu používáme jako hlavní platformu **Microsoft Foundry Agent Service** . Podporuje:

- Modely od poskytovatelů, jako jsou OpenAI, Mistral a Meta (Llama)
- Licencovaná data od poskytovatelů, jako je Tripadvisor
- Standardizované definice nástrojů OpenAPI 3.0

### Agentické vzory

S LLM komunikujete prostřednictvím výzev. U agentů nemůžete vždy každou výzvu ručně připravit — agent musí provádět akce v mnoha krocích. Právě k tomu slouží **agentické vzory** . Jde o opakovaně použitelné strategie pro zadávání výzev a orchestraci LLM, které umožňují škálovatelnější a spolehlivější řešení.

Tento kurz je uspořádán podle nejběžnějších a nejužitečnějších agentických vzorů.

### Agentické frameworky

Agentické frameworky poskytují vývojářům připravené šablony, nástroje a infrastrukturu pro vytváření agentů. Usnadňují:

- Propojování nástrojů a funkcí
- Sledování činnosti agenta (a ladění, když se něco pokazí)
- Spolupráci více agentů

V tomto kurzu se zaměříme na **Microsoft Agent Framework (MAF)** pro vytváření agentů připravených pro produkční prostředí.

---

## Ukázky kódu

Než spustíte notebook Pythonu, dokončete [nastavení kurzu a kontroly přihlášení](../00-course-setup/README.md#verify-your-setup). Stačí osobní účet Microsoft s přístupem k projektu Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Máte otázky?

Připojte se k serveru [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a spojte se s ostatními studenty, zúčastněte se konzultačních hodin a získejte odpovědi na otázky o AI agentech od komunity.


---

## Testování tohoto agenta (Volitelné)

Až se naučíte nasazovat agenty v [lekci 16](../16-deploying-scalable-agents/README.md), můžete pro tuto lekci přidat rychlou kontrolu stavu po nasazení `TravelAgent` pomocí připraveného katalogu [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Postup spuštění najdete v [`tests/README.md`](../tests/README.md) .

---

## Předchozí lekce

[Nastavení kurzu](../00-course-setup/README.md)

## Další lekce

[Seznámení s agentickými frameworky](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->