# Vytvoření agenta v Microsoft Foundry

V tomto cvičení vytvoříte agenta s promptem v projektu Microsoft Foundry a otestujete ho pomocí fiktivních informací o letech. Foundry ukládá verzi modelu, pokyny a nástroje a při jeho vyvolání spouští cyklus agenta s promptem. Toto cvičení se nepřipojuje ke skutečné letecké společnosti ani nerezervuje lety.

## Požadavky

- Předplatné Azure a projekt Microsoft Foundry s nasazeným modelem chatu.
- Role **Foundry User** v projektu. Přihlaste se a ověřte přístup podle pokynů v části [Nastavení kurzu](../00-course-setup/README.md).
- Nasazení modelu dostupné v oblasti vašeho projektu. Volání modelu mohou být zpoplatněna.

## Vytvoření agenta s promptem

1. Otevřete [Microsoft Foundry](https://ai.azure.com) a vyberte svůj projekt.
2. Na domovské stránce projektu v části **Vytvořit agenta** vyberte **Vytvořit agenta**.
3. Zadejte jedinečný název agenta, například `flight-assistant-demo`.
4. Zvolte nasazený model.
5. Přidejte například tyto pokyny:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Výběrem možnosti **Vytvořit** otevřete testovací prostředí agenta. Pokud se zobrazí výzva, zkontrolujte definici agenta a uložte ji.

## Testování konverzace s více tahy

1. Zeptejte se: `What time does Northstar 204 depart?`
2. Položte doplňující otázku: `Which cities does it connect?`
3. Ověřte, že agent odpovídá na základě fiktivních pokynů a rozumí doplňující otázce v rámci stejné konverzace.

Agent nemá k dispozici data o letech v reálném čase. Jeho odpovědi ukazují, jak se chová agent s promptem založený na pokynech; nejde o informace o cestování.

## Vyzkoušení náhledu prostředí Microsoft Copilot harness

Microsoft Copilot harness je volitelné běhové prostředí pro **nového agenta s promptem**, nikoli samostatný typ agenta. Pokud ho chcete vyzkoušet na portálu, vytvořte dalšího agenta s promptem a při vytváření vyberte **Použít Microsoft Copilot harness**. V aktuálním náhledu nelze existujícího agenta přepnout na toto běhové prostředí.

Projekt musí být v podporované oblasti a musí obsahovat model podporující uvažování a volání nástrojů. Náhled ve výchozím nastavení povoluje izolované nástroje pracovního prostoru s výhradou zásad služby a organizace. Testujte s fiktivními daty, seznamte se s omezeními náhledu v [příručce k Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) a nepoužívejte tento náhled pro produkční úlohy.

Informace o použití sady SDK najdete ve spustitelné [ukázce harnessu agenta s promptem](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Vytvoří agenta s jedinečným názvem, vyvolá ho prostřednictvím koncového bodu Responses vymezeného na agenta a odstraní konverzaci i agenta.

## Kdy zvolit hostovaného agenta, pokud potřebujete vlastní kód

Hostovaný agent využívá jiný způsob nasazení: dodáte kód aplikace a framework a Foundry spustí výslednou službu. Nasazení vyžaduje další oprávnění projektu a nastavení služby; samotná definice agenta s promptem ani místní `ResponsesHostServer` kód nenasadí.

Postupujte podle aktuálního [rychlého startu pro hostované agenty](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) a jeho [ukázky Responses pro Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Jsou v něm popsána oprávnění projektu, požadavky na model a trasování, nasazení, vyvolání i vyčištění. Rozdíl mezi místními agenty frameworku a nasazenými agenty najdete v [lekci 16](../16-deploying-scalable-agents/README.md).

## Vyčištění

Pokud už vytvořeného ukázkového agenta nepotřebujete, odstraňte pouze jeho. Sdílený projekt a nasazení modelu ponechte, pokud je využívají jiné lekce nebo účastníci. Ukázka harnessu pro sadu SDK automaticky odstraní vytvořenou verzi a konverzaci.

## Další četba

- [Vytvoření agenta s promptem](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agenti s prompty v Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Použití Microsoft Copilot harness s agenty s prompty (náhled)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Nasazení hostovaného agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Řízení přístupu na základě rolí ve Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->