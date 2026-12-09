# Een agent maken in Microsoft Foundry

In deze oefening maak je een promptagent in een Microsoft Foundry-project en test je deze met fictieve vluchtinformatie. Foundry slaat een versie van het model, instructies en hulpprogramma's op en voert vervolgens de promptagentlus uit wanneer je deze aanroept. Deze oefening maakt geen verbinding met een echte luchtvaartmaatschappij en boekt geen vluchten.

## Vereisten

- Een Azure-abonnement en een Microsoft Foundry-project met een geïmplementeerd chatmodel.
- De rol **Foundry User** in het project. Volg [Cursus instellen](../00-course-setup/README.md) om je aan te melden en de toegang te controleren.
- Een modelimplementatie die beschikbaar is in de regio van je project. Voor modelaanroepen kunnen kosten in rekening worden gebracht.

## Een promptagent maken

1. Open [Microsoft Foundry](https://ai.azure.com) en selecteer je project.
2. Selecteer op de startpagina van het project onder **Een agent bouwen** de optie **Een agent maken**.
3. Voer een unieke agentnaam in, zoals `flight-assistant-demo`.
4. Kies een geïmplementeerd model.
5. Voeg instructies toe, zoals:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Selecteer **Maken** om de agentplayground te openen. Controleer en sla de agentdefinitie op als daarom wordt gevraagd.

## Een gesprek met meerdere beurten testen

1. Vraag: `What time does Northstar 204 depart?`
2. Stel een vervolgvraag: `Which cities does it connect?`
3. Controleer of de agent antwoordt op basis van de fictieve instructies en de vervolgvraag in hetzelfde gesprek begrijpt.

De agent heeft geen realtime vluchtgegevens. De antwoorden laten zien hoe een promptagent op basis van instructies zich gedraagt; het is geen reisinformatie.

## Probeer de preview van de Microsoft Copilot-harnas

De Microsoft Copilot-harnas is een optionele runtime voor een **nieuwe promptagent**, geen afzonderlijk agenttype. Als je deze wilt uitproberen in de portal, maak je een andere promptagent en selecteer je tijdens het maken **De Microsoft Copilot-harnas gebruiken**. In de huidige preview kun je een bestaande agent niet naar deze runtime overschakelen.

Het project moet zich in een ondersteunde regio bevinden en een model hebben dat redeneren en het aanroepen van hulpprogramma's ondersteunt. De preview schakelt standaard hulpprogramma's voor geïsoleerde werkruimten in, onder voorbehoud van service- en organisatiebeleid. Test met fictieve gegevens, bekijk de beperkingen van de preview in de [Copilot-harnashandleiding](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) en gebruik deze preview niet voor productieworkloads.

Zie voor het SDK-traject het uitvoerbare [voorbeeld van de promptagent-harnas](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Dit maakt een agent met een unieke naam, roept deze aan via een Responses-eindpunt dat aan de agent is gekoppeld en verwijdert het gesprek en de agent.

## Kies een gehoste agent wanneer je je eigen code nodig hebt

Een gehoste agent is een ander implementatietraject: je levert de toepassingscode en het framework aan, en Foundry voert de resulterende service uit. Voor implementatie zijn aanvullende projectmachtigingen en service-instellingen vereist; een promptagentdefinitie of alleen een lokale `ResponsesHostServer` implementeert geen code.

Volg de actuele [snelstartgids voor gehoste agents](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) en het [Microsoft Agent Framework Responses-voorbeeld](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Hierin worden projectmachtigingen, vereisten voor modellen en tracering, implementatie, aanroepen en opschonen beschreven. Zie [Les 16](../16-deploying-scalable-agents/README.md) voor het verschil tussen lokale frameworkagents en geïmplementeerde agents.

## Opschonen

Verwijder alleen de demo-agent die je hebt gemaakt als je deze niet meer nodig hebt. Behoud het gedeelde project en de modelimplementatie als deze door andere lessen of cursisten worden gebruikt. Het SDK-harnasvoorbeeld verwijdert automatisch de versie en het gesprek dat het heeft gemaakt.

## Verder lezen

- [Een promptagent maken](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Promptagents in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [De Microsoft Copilot-harnas gebruiken met promptagents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Een gehoste agent implementeren](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Op rollen gebaseerd toegangsbeheer in Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->