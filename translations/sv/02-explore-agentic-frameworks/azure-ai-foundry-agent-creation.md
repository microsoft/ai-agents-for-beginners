# Skapa en agent i Microsoft Foundry

I den här övningen skapar du en promptagent i ett Microsoft Foundry-projekt och testar den med fiktiv flyginformation. Foundry lagrar en version av modellen, instruktioner och verktyg och kör sedan promptagentens loop när du anropar den. Den här övningen ansluter inte till ett riktigt flygbolag och bokar inga flygresor.

## Förutsättningar

- En Azure-prenumeration och ett Microsoft Foundry-projekt med en distribuerad chattmodell.
- Rollen **Foundry User** i projektet. Följ [Kurskonfiguration](../00-course-setup/README.md) för att logga in och verifiera åtkomsten.
- En modelldistribution som är tillgänglig i projektets region. Modellanrop kan medföra kostnader.

## Skapa en promptagent

1. Öppna [Microsoft Foundry](https://ai.azure.com) och välj ditt projekt.
2. På projektets startsida väljer du **Create an agent** under **Build an agent**.
3. Ange ett unikt agentnamn, till exempel `flight-assistant-demo`.
4. Välj en distribuerad modell.
5. Lägg till instruktioner, till exempel:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Välj **Create** för att öppna agentens lekplats. Granska och spara agentdefinitionen om du uppmanas att göra det.

## Testa en konversation med flera turer

1. Fråga: `What time does Northstar 204 depart?`
2. Ställ en följdfråga: `Which cities does it connect?`
3. Bekräfta att agenten svarar utifrån de fiktiva instruktionerna och förstår följdfrågan i samma konversation.

Agenten har inga flygdata i realtid. Svaren visar hur en promptagent som styrs av instruktioner fungerar; de är inte reseinformation.

## Prova förhandsversionen av Microsoft Copilot harness

Microsoft Copilot harness är en valfri körningsmiljö för en **ny promptagent**, inte en separat agenttyp. Om du vill prova den i portalen skapar du en till promptagent och väljer **Use the Microsoft Copilot harness** under skapandet. I den aktuella förhandsversionen går det inte att byta en befintlig agent till den här körningsmiljön.

Projektet måste finnas i en region som stöds och ha en modell som stöder resonemang och verktygsanrop. Förhandsversionen aktiverar isolerade arbetsyteverktyg som standard, med förbehåll för tjänstens policy och organisationens policy. Testa med fiktiva data, kontrollera begränsningarna för förhandsversionen i [Copilot harness-guiden](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) och använd inte den här förhandsversionen för produktionsarbetsbelastningar.

Mer information om SDK-vägen finns i det körbara [prompt-agent-harness-exemplet](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Det skapar en agent med ett unikt namn, anropar den via en agentomfattad Responses-slutpunkt och tar bort konversationen och agenten.

## Välj en värdbaserad agent när du behöver egen kod

En värdbaserad agent är en annan distributionsväg: du tillhandahåller programkoden och ramverket, och Foundry kör den resulterande tjänsten. Distribution kräver ytterligare projektbehörigheter och tjänstkonfiguration; en promptagentdefinition eller en lokal `ResponsesHostServer` räcker inte i sig för att distribuera kod.

Följ den aktuella [snabbstarten för värdbaserade agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) och dess [exempel med Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Där beskrivs projektbehörigheter, förutsättningar för modeller och spårning, distribution, anrop och rensning. En jämförelse mellan lokala ramverksagenter och distribuerade agenter finns i [lektion 16](../16-deploying-scalable-agents/README.md).

## Rensa

Ta bara bort demagenten som du skapade om du inte längre behöver den. Behåll det delade projektet och modelldistributionen om de används av andra lektioner eller deltagare. SDK-harness-exemplet tar automatiskt bort versionen och konversationen som det skapade.

## Vidare läsning

- [Skapa en promptagent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Promptagenter i Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Använd Microsoft Copilot harness med promptagenter (förhandsversion)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Distribuera en värdbaserad agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Rollbaserad åtkomstkontroll i Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->