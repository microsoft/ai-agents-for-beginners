# Opprett en agent i Microsoft Foundry

I denne øvelsen oppretter du en promptagent i et Microsoft Foundry-prosjekt og tester den med fiktiv flyinformasjon. Foundry lagrer en versjon av modellen, instruksjoner og verktøy, og kjører deretter promptagentens løkke når du kaller den. Denne øvelsen kobler ikke til et ekte flyselskap eller bestiller flyreiser.

## Forutsetninger

- Et Azure-abonnement og et Microsoft Foundry-prosjekt med en distribuert chatmodell.
- Rollen **Foundry User** i prosjektet. Følg [Kursoppsett](../00-course-setup/README.md) for å logge på og bekrefte tilgangen.
- En modelldistribusjon som er tilgjengelig i prosjektets region. Modellkall kan medføre kostnader.

## Opprett en promptagent

1. Åpne [Microsoft Foundry](https://ai.azure.com) og velg prosjektet ditt.
2. Velg **Create an agent** på prosjektets startside under **Build an agent**.
3. Angi et unikt agentnavn, for eksempel `flight-assistant-demo`.
4. Velg en distribuert modell.
5. Legg til instruksjoner, for eksempel:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Velg **Create** for å åpne agentens lekeplass. Se gjennom og lagre agentdefinisjonen hvis du blir bedt om det.

## Test en samtale med flere turer

1. Spør: `What time does Northstar 204 depart?`
2. Still et oppfølgingsspørsmål: `Which cities does it connect?`
3. Bekreft at agenten svarer ut fra de fiktive instruksjonene og forstår oppfølgingsspørsmålet i den samme samtalen.

Agenten har ingen flydata i sanntid. Svarene viser hvordan en instruksjonsbasert promptagent fungerer; de er ikke reiseinformasjon.

## Prøv forhåndsvisningen av Microsoft Copilot-harnessen

Microsoft Copilot-harnessen er et valgfritt kjøretidsmiljø for en **ny promptagent**, ikke en egen agenttype. Hvis du vil prøve den i portalen, oppretter du en ny promptagent og velger **Use the Microsoft Copilot harness** under opprettelsen. I den gjeldende forhåndsvisningen kan du ikke bytte en eksisterende agent til dette kjøretidsmiljøet.

Prosjektet må være i en støttet region og ha en modell som støtter resonnering og verktøykall. Forhåndsvisningen aktiverer isolerte arbeidsområdeverktøy som standard, med forbehold om tjeneste- og organisasjonspolicy. Test med fiktive data, sjekk begrensningene for forhåndsvisningen i [Copilot-harness-veiledningen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), og ikke bruk denne forhåndsvisningen for produksjonsarbeidsbelastninger.

For SDK-metoden kan du se det kjørbare [eksempelet på promptagent-harnessen](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Det oppretter en agent med et unikt navn, kaller den via et Responses-endepunkt som er avgrenset til agenten, og fjerner samtalen og agenten.

## Velg en driftet agent når du trenger din egen kode

En driftet agent er en annen distribusjonsmetode: Du leverer programkoden og rammeverket, og Foundry kjører den resulterende tjenesten. Distribusjon krever ytterligere prosjekttillatelser og tjenesteoppsett; en promptagentdefinisjon eller en lokal `ResponsesHostServer` alene distribuerer ikke kode.

Følg den gjeldende [hurtigstartveiledningen for driftede agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) og det tilhørende [Microsoft Agent Framework Responses-eksempelet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Den beskriver prosjekttillatelser, forutsetninger for modeller og sporing, distribusjon, kjøring og opprydding. Se [Leksjon 16](../16-deploying-scalable-agents/README.md) for forskjellen mellom lokale rammeverksagenter og distribuerte agenter.

## Rydd opp

Slett bare demagenten du opprettet hvis du ikke lenger trenger den. Behold det delte prosjektet og modelldistribusjonen hvis de brukes av andre leksjoner eller deltakere. SDK-harness-eksempelet fjerner versjonen og samtalen det opprettet, automatisk.

## Videre lesning

- [Opprett en promptagent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Promptagenter i Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Bruk Microsoft Copilot-harnessen med promptagenter (forhåndsvisning)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Distribuer en driftet agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Rollebasert tilgangskontroll i Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->