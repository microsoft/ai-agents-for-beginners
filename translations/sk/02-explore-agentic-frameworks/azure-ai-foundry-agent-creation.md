# Vytvorenie agenta v Microsoft Foundry

V tomto cvičení vytvoríte promptového agenta v projekte Microsoft Foundry a otestujete ho pomocou fiktívnych informácií o letoch. Foundry uloží verziu modelu, pokyny a nástroje a pri jeho vyvolaní spustí cyklus promptového agenta. Toto cvičenie sa nepripája k skutočnej leteckej spoločnosti ani nerezervuje lety.

## Požiadavky

- Predplatné Azure a projekt Microsoft Foundry s nasadeným chatovacím modelom.
- Rola **Foundry User** v projekte. Podľa pokynov v časti [Nastavenie kurzu](../00-course-setup/README.md) sa prihláste a overte si prístup.
- Nasadenie modelu dostupné v oblasti vášho projektu. Volania modelu môžu byť spoplatnené.

## Vytvorenie promptového agenta

1. Otvorte [Microsoft Foundry](https://ai.azure.com) a vyberte svoj projekt.
2. Na domovskej stránke projektu v časti **Vytvorenie agenta** vyberte **Vytvoriť agenta**.
3. Zadajte jedinečný názov agenta, napríklad `flight-assistant-demo`.
4. Vyberte nasadený model.
5. Pridajte pokyny, napríklad:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Výberom možnosti **Vytvoriť** otvorte testovacie prostredie agenta. Ak sa zobrazí výzva, skontrolujte a uložte definíciu agenta.

## Testovanie viacnásobnej konverzácie

1. Opýtajte sa: `What time does Northstar 204 depart?`
2. Položte doplňujúcu otázku: `Which cities does it connect?`
3. Overte, či agent odpovedá na základe fiktívnych pokynov a rozumie doplňujúcej otázke v rámci tej istej konverzácie.

Agent nemá údaje o letoch v reálnom čase. Jeho odpovede ukazujú, ako sa správa promptový agent riadený pokynmi; nejde o informácie o cestovaní.

## Vyskúšanie ukážky prostredia Microsoft Copilot

Prostredie Microsoft Copilot je voliteľné runtime prostredie pre **nového promptového agenta**, nie samostatný typ agenta. Ak ho chcete vyskúšať na portáli, vytvorte ďalšieho promptového agenta a počas vytvárania vyberte možnosť **Použiť prostredie Microsoft Copilot**. V aktuálnej ukážkovej verzii nemožno existujúceho agenta prepnúť na toto runtime prostredie.

Projekt musí byť v podporovanej oblasti a musí obsahovať model, ktorý podporuje uvažovanie a volanie nástrojov. Ukážková verzia predvolene povoľuje nástroje v izolovanom pracovnom priestore v závislosti od zásad služby a organizácie. Testujte s fiktívnymi údajmi, oboznámte sa s obmedzeniami ukážkovej verzie v [príručke k prostrediu Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) a nepoužívajte túto ukážkovú verziu v produkčnej prevádzke.

Pokyny na použitie súpravy SDK nájdete v spustiteľnej [ukážke prostredia promptového agenta](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Vytvorí agenta s jedinečným názvom, vyvolá ho prostredníctvom koncového bodu Responses určeného pre agenta a odstráni konverzáciu aj agenta.

## Kedy zvoliť hosťovaného agenta, ak potrebujete vlastný kód

Hosťovaný agent používa odlišný spôsob nasadenia: dodáte kód aplikácie a architektúru a Foundry spustí výslednú službu. Nasadenie vyžaduje ďalšie povolenia projektu a nastavenie služby; samotná definícia promptového agenta ani lokálny `ResponsesHostServer` nenasadí kód.

Postupujte podľa aktuálnej [stručnej príručky pre hosťovaných agentov](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) a jej [ukážky Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Opisuje povolenia projektu, požiadavky na model a sledovanie, nasadenie, vyvolanie aj vyčistenie. Rozdiel medzi lokálnymi agentmi architektúry a nasadenými agentmi nájdete v [lekcii 16](../16-deploying-scalable-agents/README.md).

## Vyčistenie

Ak už vytvoreného ukážkového agenta nepotrebujete, odstráňte iba jeho. Zdieľaný projekt a nasadenie modelu ponechajte, ak ich používajú iné lekcie alebo účastníci kurzu. Ukážka prostredia súpravy SDK automaticky odstráni vytvorenú verziu a konverzáciu.

## Ďalšie informácie

- [Vytvorenie promptového agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Promptoví agenti v Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Používanie prostredia Microsoft Copilot s promptovými agentmi (ukážková verzia)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Nasadenie hosťovaného agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Riadenie prístupu na základe rolí vo Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->