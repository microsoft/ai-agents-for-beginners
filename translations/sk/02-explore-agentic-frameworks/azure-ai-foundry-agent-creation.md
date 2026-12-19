# Vytvorte agenta v Microsoft Foundry

V tomto cvičení vytvoríte agenta s promptom v projekte Microsoft Foundry a otestujete ho pomocou fiktívnych informácií o letoch. Foundry ukladá verziu modelu, pokyny a nástroje a potom pri jeho vyvolaní spustí cyklus agenta s promptom. Toto cvičenie sa nepripája k skutočnej leteckej spoločnosti ani nerezervuje lety.

## Predpoklady

- Predplatné Azure a projekt Microsoft Foundry s nasadeným chatovacím modelom.
- Rola **Foundry User** v projekte. Postupujte podľa [Nastavenie kurzu](../00-course-setup/README.md) , aby ste sa prihlásili a overili prístup.
- Nasadenie modelu dostupné v oblasti vášho projektu. Volania modelu môžu byť spoplatnené.

## Vytvorenie agenta s promptom

1. Otvorte [Microsoft Foundry](https://ai.azure.com) a vyberte svoj projekt.
2. Na domovskej stránke projektu v časti **Vytvoriť agenta**, vyberte **Vytvoriť agenta**.
3. Zadajte jedinečný názov agenta, napríklad `flight-assistant-demo`.
4. Vyberte nasadený model.
5. Pridajte pokyny, napríklad:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Vyberte **Vytvoriť** a otvorte tak ihrisko agenta. Ak sa zobrazí výzva, skontrolujte a uložte definíciu agenta.

## Testovanie konverzácie s viacerými ťahmi

1. Spýtajte sa: `What time does Northstar 204 depart?`
2. Položte doplňujúcu otázku: `Which cities does it connect?`
3. Potvrďte, že agent odpovedá na základe fiktívnych pokynov a rozumie doplňujúcej otázke v rámci tej istej konverzácie.

Agent nemá údaje o letoch v reálnom čase. Jeho odpovede ilustrujú správanie agenta s promptom, ktorý sa riadi pokynmi; nejde o informácie o cestovaní.

## Vyskúšajte ukážku prostredia Microsoft Copilot harness

Microsoft Copilot harness je voliteľné runtime prostredie pre **nového agenta s promptom**, , nejde o samostatný typ agenta. Ak si ho chcete vyskúšať na portáli, vytvorte ďalšieho agenta s promptom a počas vytvárania vyberte **Použiť Microsoft Copilot harness** . V aktuálnej ukážkovej verzii nemôžete existujúceho agenta prepnúť na toto runtime prostredie.

Projekt musí byť v podporovanej oblasti a musí mať model podporujúci uvažovanie a volanie nástrojov. Ukážková verzia predvolene povoľuje izolované nástroje pracovného priestoru, v súlade so zásadami služby a organizácie. Testujte s fiktívnymi údajmi, pozrite si obmedzenia ukážkovej verzie v [sprievodcovi Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)a túto ukážkovú verziu nepoužívajte v produkčných úlohách.

Pri postupe s SDK si pozrite spustiteľnú [ukážku prostredia prompt-agent harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Vytvorí agenta s jedinečným názvom, vyvolá ho prostredníctvom koncového bodu Responses určeného pre agenta a odstráni konverzáciu aj agenta.

## Výber hostovaného agenta, keď potrebujete vlastný kód

Hostovaný agent predstavuje inú cestu nasadenia: dodáte kód aplikácie a framework a Foundry spustí výslednú službu. Nasadenie vyžaduje ďalšie povolenia projektu a nastavenie služby; definícia agenta s promptom alebo lokálny `ResponsesHostServer` samotný nenasadzuje kód.

Postupujte podľa aktuálneho [stručného návodu na hostovaného agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) a jeho [ukážky Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Sú v nej zdokumentované povolenia projektu, predpoklady pre model a trasovanie, nasadenie, vyvolanie a vyčistenie. Rozdiel medzi lokálnymi agentmi frameworku a nasadenými agentmi nájdete v [Lekcii 16](../16-deploying-scalable-agents/README.md).

## Vyčistenie

Ak demo agenta, ktorého ste vytvorili, už nepotrebujete, odstráňte iba jeho. Zdieľaný projekt a nasadenie modelu ponechajte, ak ich používajú iné lekcie alebo študenti. Ukážka prostredia SDK automaticky odstráni vytvorenú verziu a konverzáciu.

## Ďalšie čítanie

- [Vytvorenie agenta s promptom](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agenti s promptom v Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Používanie Microsoft Copilot harness s agentmi s promptom (ukážka)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Nasadenie hostovaného agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Riadenie prístupu na základe rolí vo Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->