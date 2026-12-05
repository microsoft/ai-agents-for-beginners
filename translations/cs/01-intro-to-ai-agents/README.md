[![Úvod do AI agentů](../../../translated_images/cs/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klikněte na obrázek výše pro zhlédnutí videa k této lekci)_

# Úvod do AI agentů a případy použití agentů

Vítejte v kurzu **AI agenti pro začátečníky**! Tento kurz vám poskytne základy — a skutečný funkční kód — k tomu, abyste mohli začít vytvářet AI agenty od nuly.

Přijďte pozdravit do <a href="https://discord.gg/kzRShWzttr" target="_blank">komunity Azure AI na Discordu</a> — je plná studentů a tvůrců AI, kteří rádi odpovídají na otázky.

Než se pustíme do stavění, ujistěme se, že skutečně rozumíme, co AI agent *je* a kdy dává smysl jej použít.

---

## Úvod

Tato lekce zahrnuje:

- Co jsou AI agenti a jaké jsou různé typy
- Jaké úkoly jsou pro AI agenty nejvhodnější
- Základní stavební bloky, které budete používat při navrhování agentického řešení

## Cíle učení

Na konci této lekce byste měli být schopni:

- Vysvětlit, co je AI agent a jak se liší od běžného AI řešení
- Vědět, kdy použít AI agenta (a kdy ne)
- Navrhnout základní design agentického řešení pro reálný problém

---

## Definování AI agentů a typy AI agentů

### Co jsou AI agenti?

Zde je jednoduchý způsob, jak na to nahlédnout:

> **AI agenti jsou systémy, které umožňují velkým jazykovým modelům (LLM) skutečně *něco dělat* — tím, že jim dávají nástroje a znalosti k jednání ve světě, nejen reagovat na podněty.**

Pojďme si to trochu rozebrat:

- **Systém** — AI agent není jen jedna věc. Je to soubor částí, které spolupracují. V jádru má každý agent tři části:
  - **Prostředí** — Prostor, ve kterém agent pracuje. Pro cestovního agenta by to byla rezervační platforma samotná.
  - **Senzory** — Jak agent čte aktuální stav svého prostředí. Náš cestovní agent by mohl kontrolovat dostupnost hotelů nebo ceny letů.
  - **Aktuátory** — Jak agent jedná. Cestovní agent může zarezervovat pokoj, poslat potvrzení nebo zrušit rezervaci.

![Co jsou AI agenti?](../../../translated_images/cs/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Velké jazykové modely** — Agenti existovali před LLM, ale LLM dělají moderní agenty tak výkonnými. Rozumí přirozenému jazyku, uvažují o kontextu a proměňují vágní uživatelský požadavek v konkrétní plán akce.

- **Provádění akcí** — Bez agentního systému LLM jen generuje text. V agentním systému může LLM skutečně *provádět* kroky — prohledávat databázi, zavolat API, poslat zprávu.

- **Přístup k nástrojům** — Jaké nástroje agent může používat závisí na (1) prostředí, ve kterém běží, a (2) co mu vývojář přidal. Cestovní agent může hledat lety, ale neumí upravovat záznamy zákazníků — vše záleží na zapojení.

- **Paměť + Znalosti** — Agenti mohou mít krátkodobou paměť (aktuální konverzace) a dlouhodobou paměť (databáze zákazníků, minulá interakce). Cestovní agent může „pamatovat“, že preferujete sedadla u okna.

---

### Různé typy AI agentů

Ne všechny agenty se staví stejně. Zde je rozdělení hlavních typů s využitím cestovního agenta jako příkladu:

| **Typ agenta** | **Co dělá** | **Příklad cestovního agenta** |
|---|---|---|
| **Jednoduchí reflexní agenti** | Dodržují předem daná pravidla — bez paměti, bez plánování. | Vidí stížnost v emailu → předá ji zákaznickému servisu. Tím to končí. |
| **Modelově založení reflexní agenti** | Mají vnitřní model světa, který aktualizují podle změn. | Sledují historické ceny letů a upozorní na trasy, které najednou zdražily. |
| **Cílově založení agenti** | Mají za cíl a krok za krokem zjišťují, jak jej dosáhnout. | Zarezervují celou cestu (lety, auto, hotel) od vaší současné lokace k cíli. |
| **Agentí založení na užitku** | Nehledají jen *nějaké* řešení — hledají *nejlepší* vážením kompromisů. | Vyvažují cenu a pohodlí, aby našli cestu, která nejvíce vyhovuje vašim preferencím. |
| **Učící se agenti** | Zlepšují se v čase učením z feedbacku. | Přizpůsobují budoucí doporučení na základě dotazníků po cestě. |
| **Hierarchičtí agenti** | Vyšší agent rozděluje práci na podúkoly a deleguje je nižším agentům. | Požadavek "zrušit cestu" se rozdělí na: zrušit let, zrušit hotel, zrušit půjčení auta — každý řeší podagent. |
| **Systémy s více agenty (MAS)** | Více nezávislých agentů pracuje spolu (nebo soupeří). | Kooperativně: samostatní agenti řeší hotely, lety a zábavu. Konkurenčně: víc agentů soutěží o nejlepší ceny hotelových pokojů. |

Platformy Microsoftu také klasifikují agenty podle toho, kdo řídí orchestraci — logiku, která rozhoduje, který krok přijde jako další. Tyto platformové volby jsou oddělené od výše uvedených typů podle chování: váš cestovní asistent může používat Microsoft orchestraci nebo váš vlastní kód. Porovnejte možnosti v [Přehled typech agentů Microsoftu v lekci 02](../02-explore-agentic-frameworks/README.md#rychlý-přehled-typů-agentů-microsoft).

---

## Kdy použít AI agenty

Jen proto, že můžete použít AI agenta, neznamená, že byste jej měli vždy používat. Zde jsou situace, kdy agenti skutečně vynikají:

![Kdy používat AI agenty?](../../../translated_images/cs/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Otevřené problémy** — když nelze dopředu naprogramovat kroky k vyřešení problému. Potřebujete, aby LLM dynamicky našel cestu.
- **Vícefázové procesy** — úkoly, které vyžadují použití nástrojů přes několik kroků, nejen jeden dotaz nebo generování.
- **Zlepšování v čase** — když chcete, aby se systém zlepšoval na základě uživatelských ohlasů nebo signálů z prostředí.

Hlouběji se podíváme na to, kdy (a kdy *ne*) používat AI agenty v lekci **Budování důvěryhodných AI agentů** později v kurzu.

---

## Základy agentických řešení

### Vývoj agentů

První, co uděláte při stavbě agenta, je definovat *co může dělat* — jeho nástroje, akce a chování.

V tomto kurzu používáme jako hlavní platformu **Microsoft Foundry Agent Service**. Podporuje:

- Modely od poskytovatelů jako OpenAI, Mistral a Meta (Llama)
- Licencovaná data od poskytovatelů jako Tripadvisor
- Standardizované definice nástrojů OpenAPI 3.0

### Agentické vzory

Komunikujete s LLM přes promptování. U agentů nemůžete vždy ručně vytvářet každý prompt — agent musí jednat přes mnoho kroků. Zde přicházejí na řadu **agentické vzory**. Jsou to opakovaně použitelné strategie pro promptování a orchestraci LLM škálovatelným a spolehlivým způsobem.

Tento kurz je strukturován kolem nejběžnějších a nejpoužitelnějších agentických vzorů.

### Agentické frameworky

Agentické frameworky dávají vývojářům předpřipravené šablony, nástroje a infrastrukturu pro stavbu agentů. Usnadňují:

- Propojit nástroje a funkčnosti
- Sledovat, co agent dělá (a ladit chyby)
- Spolupracovat více agentů

V tomto kurzu se zaměřujeme na **Microsoft Agent Framework (MAF)** pro stavbu produkčně připravených agentů.

---

## Ukázky kódu

Připravení vidět to v akci? Tady jsou ukázky kódu k této lekci:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Máte otázky?

Připojte se do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) a spojte se s dalšími studenty, zúčastněte se konzultací a získejte odpovědi na své otázky o AI agentech od komunity.


---

## Rychlý test tohoto agenta (volitelně)

Jakmile se naučíte nasazovat agenty v [Lekci 16](../16-deploying-scalable-agents/README.md), můžete k této lekci přidat rychlou kontrolu stavu po nasazení pro `TravelAgent` pomocí připraveného katalogu [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Viz [`tests/README.md`](../tests/README.md) jak jej spustit.

---

## Předchozí lekce

[Nastavení kurzu](../00-course-setup/README.md)

## Následující lekce

[Prozkoumávání agentických frameworků](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->