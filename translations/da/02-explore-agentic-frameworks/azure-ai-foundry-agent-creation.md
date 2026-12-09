# Opret en agent i Microsoft Foundry

I denne øvelse opretter du en prompt-agent i et Microsoft Foundry-projekt og tester den med fiktive flyoplysninger. Foundry gemmer en version af modellen, instruktioner og værktøjer og kører derefter prompt-agentens løkke, når du kalder den. Denne øvelse opretter ikke forbindelse til et rigtigt flyselskab eller booker fly.

## Forudsætninger

- Et Azure-abonnement og et Microsoft Foundry-projekt med en udrullet chatmodel.
- Rollen **Foundry User** på projektet. Følg [Kursusopsætning](../00-course-setup/README.md) for at logge på og bekræfte adgangen.
- En modelinstallation, der er tilgængelig i projektets region. Modelkald kan medføre gebyrer.

## Opret en prompt-agent

1. Åbn [Microsoft Foundry](https://ai.azure.com), og vælg dit projekt.
2. Vælg **Opret en agent** under **Byg en agent** på projektets startside.
3. Angiv et entydigt agentnavn, f.eks. `flight-assistant-demo`.
4. Vælg en udrullet model.
5. Tilføj instruktioner som:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Vælg **Opret** for at åbne agentens legeplads. Gennemse og gem agentdefinitionen, hvis du bliver bedt om det.

## Test en samtale med flere ture

1. Spørg: `What time does Northstar 204 depart?`
2. Stil et opfølgende spørgsmål: `Which cities does it connect?`
3. Bekræft, at agenten svarer ud fra de fiktive instruktioner og forstår det opfølgende spørgsmål i den samme samtale.

Agenten har ingen flydata i realtid. Dens svar demonstrerer, hvordan en instruktionsbaseret prompt-agent opfører sig; de er ikke rejseoplysninger.

## Prøv forhåndsvisningen af Microsoft Copilot-harnessen

Microsoft Copilot-harnessen er et valgfrit kørselsmiljø for en **ny prompt-agent**, ikke en separat agenttype. Hvis du vil prøve den i portalen, skal du oprette en anden prompt-agent og vælge **Brug Microsoft Copilot-harnessen** under oprettelsen. I den aktuelle forhåndsvisning kan du ikke skifte en eksisterende agent til dette kørselsmiljø.

Projektet skal være i en understøttet region og have en model, der understøtter ræsonnering og værktøjskald. Forhåndsvisningen aktiverer som standard værktøjer til isolerede arbejdsområder, underlagt tjenestens og organisationens politik. Test med fiktive data, gennemgå begrænsningerne for forhåndsvisningen i [vejledningen til Copilot-harnessen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), og brug ikke denne forhåndsvisning til produktionsbelastninger.

Se det kørbare [eksempel på en prompt-agent-harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) for SDK-metoden. Det opretter en agent med et entydigt navn, kalder den via et Responses-slutpunkt, der er afgrænset til agenten, og fjerner samtalen og agenten.

## Vælg en hostet agent, når du har brug for din egen kode

En hostet agent er en anden udrulningsmetode: Du leverer programkoden og rammeværket, og Foundry kører den resulterende tjeneste. Udrulning kræver yderligere projekttilladelser og tjenesteopsætning; en prompt-agentdefinition eller en lokal `ResponsesHostServer` alene udruller ikke kode.

Følg den aktuelle [hurtigstart til hostede agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) og dens [eksempel på Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Den beskriver projekttilladelser, forudsætninger for modeller og sporing, udrulning, kald og oprydning. Se [Lektion 16](../16-deploying-scalable-agents/README.md) for at få oplysninger om forskellen mellem lokale framework-agenter og udrullede agenter.

## Ryd op

Slet kun demoagenten, du oprettede, hvis du ikke længere har brug for den. Behold det delte projekt og modelinstallationen, hvis de bruges af andre lektioner eller kursister. SDK-harness-eksemplet fjerner automatisk den version og samtale, det oprettede.

## Yderligere læsning

- [Opret en prompt-agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Prompt-agenter i Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Brug Microsoft Copilot-harnessen med prompt-agenter (forhåndsvisning)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Udrul en hostet agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Rollebaseret adgangskontrol i Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->