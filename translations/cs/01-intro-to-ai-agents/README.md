[![Úvod do AI agentů](../../../translated_images/cs/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknutím na obrázek výše si přehrajete video k této lekci)_

# Úvod do AI agentů a případy jejich použití

Vítejte v kurzu **AI agenti pro začátečníky**! Tento kurz vám poskytne základní znalosti — a funkční ukázky kódu — potřebné k tomu, abyste mohli začít vytvářet AI agenty od základů.

Přijďte se pozdravit do <a href="https://discord.gg/kzRShWzttr" target="_blank">komunity Azure AI na Discordu</a> — najdete tu spoustu lidí, kteří se učí a vytvářejí AI a rádi odpoví na vaše otázky.

Než se pustíme do vytváření, ujistěme se, že opravdu rozumíme tomu, co *AI agent* je a kdy má smysl ho použít.

---

## Úvod

Tato lekce se věnuje:

- Co jsou AI agenti a jaké různé typy existují
- Pro jaké druhy úloh jsou AI agenti nejvhodnější
- Základní stavební prvky, které využijete při návrhu agentního řešení

## Cíle výuky

Na konci této lekce byste měli umět:

- Vysvětlit, co je AI agent a čím se liší od běžného řešení AI
- Vědět, kdy sáhnout po AI agentovi (a kdy ne)
- Načrtnout návrh základního agentního řešení pro problém z reálného světa

---

## Definice AI agentů a jejich typy

### Co jsou AI agenti?

Jednoduše si to můžete představit takto:

> **AI agenti jsou systémy, které umožňují velkým jazykovým modelům (LLM) skutečně *něco dělat* — poskytují jim nástroje a znalosti, aby mohly jednat ve světě, nejen odpovídat na zadání.**

Pojďme si to trochu rozebrat:

- **Systém** — AI agent není jen jedna věc. Je to soubor částí, které spolupracují. Každý agent má v jádru tři součásti:
  - **Prostředí** — Prostor, ve kterém agent pracuje. Pro agenta, který rezervuje cestovní služby, by to byla samotná rezervační platforma.
  - **Senzory** — Způsob, jakým agent zjišťuje aktuální stav svého prostředí. Náš cestovní agent může kontrolovat dostupnost hotelů nebo ceny letenek.
  - **Akční členy** — Způsob, jakým agent provádí akce. Cestovní agent může rezervovat pokoj, odeslat potvrzení nebo zrušit rezervaci.

![Co jsou AI agenti?](../../../translated_images/cs/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Velké jazykové modely** — Agenti existovali už před LLM, ale právě díky LLM jsou moderní agenti tak mocní. Dokážou rozumět přirozenému jazyku, uvažovat v kontextu a převést vágní požadavek uživatele na konkrétní plán činnosti.

- **Provádění akcí** — Bez agentního systému LLM pouze generuje text. V agentním systému může LLM skutečně *provádět* kroky — prohledávat databázi, volat API nebo odesílat zprávy.

- **Přístup k nástrojům** — To, jaké nástroje může agent používat, závisí na (1) prostředí, ve kterém běží, a (2) tom, jaké nástroje mu vývojář zpřístupnil. Cestovní agent může vyhledávat lety, ale nemusí mít možnost upravovat záznamy zákazníků — záleží na tom, co mu nastavíte.

- **Paměť + znalosti** — Agenti mohou mít krátkodobou paměť (aktuální konverzaci) i dlouhodobou paměť (databázi zákazníků, minulé interakce). Cestovní agent si může „pamatovat“, že dáváte přednost sedadlům u okna.

---

### Různé typy AI agentů

Ne všichni agenti jsou vytvořeni stejně. Níže je přehled hlavních typů na příkladu cestovního rezervačního agenta:

| **Typ agenta** | **Co dělá** | **Příklad cestovního agenta** |
|---|---|---|
| **Jednoduché reflexní agenty** | Řídí se pevně zakódovanými pravidly — bez paměti a plánování. | Zaznamená e-mail se stížností → přepošle ho zákaznickému servisu. To je vše. |
| **Modelově založené reflexní agenty** | Udržují si interní model světa a aktualizují ho, když se věci mění. | Sledují historické ceny letenek a upozorňují na trasy, jejichž ceny náhle vzrostly. |
| **Cílově orientovaní agenti** | Mají stanovený cíl a hledají postup, jak ho krok za krokem dosáhnout. | Zarezervují celou cestu (lety, auto, hotel) z vaší současné polohy do cílové destinace. |
| **Agenti založení na užitku** | Nehledají jen *nějaké* řešení — výběrem kompromisů hledají to *nejlepší*. | Vyvažují náklady a pohodlí a hledají cestu, která nejlépe odpovídá vašim preferencím. |
| **Učící se agenti** | Postupem času se zlepšují tím, že se učí ze zpětné vazby. | Upravují budoucí doporučení rezervací na základě výsledků dotazníků po cestě. |
| **Hierarchičtí agenti** | Agent na vyšší úrovni rozděluje práci na dílčí úlohy a deleguje je na agenty nižší úrovně. | Požadavek „zrušit cestu“ se rozdělí na zrušení letu, hotelu a pronájmu auta — každou část vyřídí dílčí agent. |
| **Systémy více agentů (MAS)** | Více nezávislých agentů spolupracuje (nebo soutěží). | Spolupráce: samostatní agenti zajišťují hotely, lety a zábavu. Soutěž: více agentů soupeří o obsazení hotelových pokojů za nejlepší cenu. |

Platformy Microsoftu také rozdělují agenty podle toho, kdo řídí orchestrace — logiku, která určuje, který krok následuje. Tyto volby platformy jsou nezávislé na výše uvedených typech založených na chování: váš cestovní asistent může využívat orchestraci Microsoftu nebo vlastní kód. Porovnejte možnosti v článku [Typy agentů Microsoftu v kostce v lekci 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kdy používat AI agenty

To, že AI agenta *můžete* použít, ještě neznamená, že byste ho měli používat vždy. Tady jsou situace, ve kterých agenti skutečně vynikají:

![Kdy používat AI agenty?](../../../translated_images/cs/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Otevřené problémy** — Když nelze předem naprogramovat kroky potřebné k vyřešení problému. LLM musí dynamicky najít vhodný postup.
- **Vícekrokové procesy** — Úlohy, které vyžadují použití nástrojů v několika krocích, nejen jediné vyhledání nebo vygenerování odpovědi.
- **Postupné zlepšování** — Když chcete, aby se systém zlepšoval na základě zpětné vazby uživatelů nebo signálů z prostředí.

Podrobněji se podíváme na to, kdy AI agenty používat (a kdy je *nepoužívat*) v pozdější lekci **Vytváření důvěryhodných AI agentů**.

---

## Základy agentních řešení

### Vývoj agentů

Při vytváření agenta nejprve určíte, *co dokáže* — jeho nástroje, akce a chování.

V tomto kurzu používáme jako hlavní platformu **Microsoft Foundry Agent Service**. Podporuje:

- Modely od poskytovatelů, jako jsou OpenAI, Mistral a Meta (Llama)
- Licencovaná data od poskytovatelů, jako je Tripadvisor
- Standardizované definice nástrojů OpenAPI 3.0

### Agentní vzory

S LLM komunikujete pomocí promptů. U agentů nelze vždy každý prompt ručně připravit — agent musí provádět akce v mnoha krocích. Právě k tomu slouží **agentní vzory**. Jde o opakovaně použitelné strategie pro zadávání promptů a orchestraci LLM, které zajišťují lepší škálovatelnost a spolehlivost.

Tento kurz je sestaven podle nejběžnějších a nejužitečnějších agentních vzorů.

### Agentní frameworky

Agentní frameworky poskytují vývojářům hotové šablony, nástroje a infrastrukturu pro vytváření agentů. Usnadňují:

- Propojení nástrojů a funkcí
- Sledování činnosti agenta (a ladění, když se něco pokazí)
- Spolupráci více agentů

V tomto kurzu se zaměřujeme na **Microsoft Agent Framework (MAF)** pro vytváření agentů připravených k nasazení do produkce.

---

## Ukázky kódu

Než spustíte notebook Pythonu, dokončete [nastavení kurzu a kontroly přihlášení](../00-course-setup/README.md#verify-your-setup). Stačí osobní účet Microsoft s přístupem k projektu Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Máte otázky?

Připojte se k [Discordu Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), spojte se s ostatními účastníky kurzu, navštivte konzultační hodiny a nechte si od komunity zodpovědět otázky o AI agentech.


---

## Smoke testování tohoto agenta (volitelné)

Jakmile se v [lekci 16](../16-deploying-scalable-agents/README.md) naučíte nasazovat agenty, můžete pro `TravelAgent` z této lekce přidat rychlou kontrolu stavu po nasazení pomocí připraveného katalogu [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Pokyny ke spuštění najdete v části [`tests/README.md`](../tests/README.md).

---

## Předchozí lekce

[Nastavení kurzu](../00-course-setup/README.md)

## Následující lekce

[Seznámení s agentními frameworky](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->