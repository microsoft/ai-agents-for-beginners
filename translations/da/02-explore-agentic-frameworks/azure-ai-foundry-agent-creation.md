# Opret en agent i Microsoft Foundry

I denne øvelse opretter du en promptagent i et Microsoft Foundry-projekt og tester den med fiktive flyoplysninger. Foundry gemmer en version af modellen, instruktionerne og værktøjerne og kører derefter promptagentens løkke, når du starter den. Denne øvelse opretter ikke forbindelse til et rigtigt flyselskab eller bestiller flyrejser.

## Forudsætninger

- Et Azure-abonnement og et Microsoft Foundry-projekt med en udrullet chatmodel.
- Rollen **Foundry User** på projektet. Følg [Kursusopsætning](../00-course-setup/README.md) for at logge på og bekræfte adgangen.
- En modeludrulning, der er tilgængelig i projektets område. Modelkald kan medføre omkostninger.

## Opret en promptagent

1. Åbn [Microsoft Foundry](https://ai.azure.com) og vælg dit projekt.
2. På projektets startside skal du under **Opret en agent**, vælge **Opret en agent**.
3. Angiv et entydigt agentnavn, f.eks. `flight-assistant-demo`.
4. Vælg en udrullet model.
5. Tilføj instruktioner, f.eks.:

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
3. Bekræft, at agenten svarer ud fra de fiktive instruktioner og forstår opfølgningsspørgsmålet i den samme samtale.

Agenten har ingen flydata i realtid. Dens svar viser, hvordan en instruktionsbaseret promptagent fungerer; de er ikke rejseoplysninger.

## Prøv forhåndsvisningen af Microsoft Copilot-harnessen

Microsoft Copilot-harnessen er et valgfrit kørselsmiljø til en **ny promptagent**, og ikke en separat agenttype. Hvis du vil prøve den i portalen, skal du oprette en anden promptagent og vælge **Brug Microsoft Copilot-harnessen** under oprettelsen. I den aktuelle forhåndsvisning kan du ikke skifte en eksisterende agent til dette kørselsmiljø.

Projektet skal være i et understøttet område og have en model, der understøtter ræsonnering og værktøjskald. Forhåndsvisningen aktiverer som standard værktøjer til isolerede arbejdsområder, afhængigt af tjenestens politik og organisationens politik. Test med fiktive data, se begrænsningerne for forhåndsvisningen i [vejledningen til Copilot-harnessen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), og brug ikke denne forhåndsvisning til produktionsarbejdsbelastninger.

Se den kørbare [eksempelkode til promptagent-harnessen](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)for SDK-tilgangen. Den opretter en agent med et entydigt navn, starter den via et Responses-slutpunkt, der er knyttet til agenten, og fjerner samtalen og agenten.

## Vælg en hostet agent, når du har brug for din egen kode

En hostet agent er en anden udrulningsmetode: Du leverer programkoden og frameworket, og Foundry kører den resulterende tjeneste. Udrulning kræver yderligere projekttilladelser og konfiguration af tjenesten; en promptagentdefinition eller en lokal `ResponsesHostServer` agent udruller ikke kode i sig selv.

Følg den aktuelle [hurtigstart til hostede agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) og dens [Responses-eksempelkode til Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Den dokumenterer projekttilladelser, forudsætninger for model og sporing, udrulning, start og oprydning. Se [Lektion 16](../16-deploying-scalable-agents/README.md).

## Ryd op

Slet kun demagenten, du har oprettet, hvis du ikke længere har brug for den. Behold det delte projekt og modeludrulningen, hvis de bruges af andre lektioner eller kursister. SDK-harnessens eksempelkode fjerner automatisk den version og samtale, den har oprettet.

## Yderligere læsning

- [Opret en promptagent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Promptagenter i Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Brug Microsoft Copilot-harnessen med promptagenter (forhåndsvisning)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Udrul en hostet agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Rollebaseret adgangskontrol i Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->