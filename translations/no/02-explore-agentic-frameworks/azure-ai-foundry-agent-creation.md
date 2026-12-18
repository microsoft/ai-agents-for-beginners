# Opprett en agent i Microsoft Foundry

I denne øvelsen oppretter du en promptagent i et Microsoft Foundry-prosjekt og tester den med fiktiv flyinformasjon. Foundry lagrer en versjon av modellen, instruksjoner og verktøy, og kjører deretter promptagentens løkke når du starter den. Denne øvelsen kobler ikke til et ekte flyselskap eller bestiller flyreiser.

## Forutsetninger

- Et Azure-abonnement og et Microsoft Foundry-prosjekt med en distribuert chatmodell.
- Rollen **Foundry User** på prosjektet. Følg [Kursoppsett](../00-course-setup/README.md) for å logge på og bekrefte tilgangen.
- En modelldistribusjon som er tilgjengelig i prosjektets region. Modellkall kan medføre kostnader.

## Opprett en promptagent

1. Åpne [Microsoft Foundry](https://ai.azure.com) og velg prosjektet ditt.
2. På prosjektets startside, under **Bygg en agent**, velger du **Opprett en agent**.
3. Skriv inn et unikt agentnavn, for eksempel `flight-assistant-demo`.
4. Velg en distribuert modell.
5. Legg til instruksjoner, for eksempel:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Velg **Opprett** for å åpne agentens lekeplass. Se gjennom og lagre agentdefinisjonen hvis du blir bedt om det.

## Test en samtale med flere runder

1. Spør: `What time does Northstar 204 depart?`
2. Still et oppfølgingsspørsmål: `Which cities does it connect?`
3. Bekreft at agenten svarer ut fra de fiktive instruksjonene og forstår oppfølgingsspørsmålet i samme samtale.

Agenten har ingen sanntidsdata om flyreiser. Svarene viser hvordan en instruksjonsbasert promptagent oppfører seg; de er ikke reiseinformasjon.

## Prøv forhåndsversjonen av Microsoft Copilot-harnessen

Microsoft Copilot-harnessen er et valgfritt kjøremiljø for en **ny promptagent**, ikke en separat agenttype. Hvis du vil prøve den i portalen, oppretter du en ny promptagent og velger **Bruk Microsoft Copilot-harnessen** under opprettelsen. I den nåværende forhåndsversjonen kan du ikke bytte en eksisterende agent til dette kjøremiljøet.

Prosjektet må ligge i en støttet region og ha en modell som støtter resonnering og verktøykall. Forhåndsversjonen aktiverer isolerte arbeidsområdeverktøy som standard, med forbehold om tjeneste- og organisasjonspolicyer. Test med fiktive data, les om begrensningene i forhåndsversjonen i [veiledningen for Copilot-harnessen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), og ikke bruk denne forhåndsversjonen for produksjonsarbeidsbelastninger.

Hvis du vil bruke SDK-et, kan du se det kjørbare eksempelet på [prompt-agent-harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Det oppretter en agent med et unikt navn, starter den via et Responses-endepunkt som er avgrenset til agenten, og fjerner samtalen og agenten.

## Velg en vertet agent når du trenger din egen kode

En vertet agent følger en annen distribusjonsbane: Du leverer programkoden og rammeverket, og Foundry kjører den resulterende tjenesten. Distribusjon krever ytterligere prosjekttillatelser og tjenesteoppsett; en promptagentdefinisjon eller en lokal `ResponsesHostServer` alene distribuerer ikke kode.

Følg den gjeldende [hurtigstartveiledningen for vertede agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) og [Microsoft Agent Framework-eksempelet med Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Den beskriver prosjekttillatelser, forutsetninger for modeller og sporing, distribusjon, kjøring og opprydding. Hvis du vil vite forskjellen mellom lokale rammeverksagenter og distribuerte agenter, kan du se [Leksjon 16](../16-deploying-scalable-agents/README.md).

## Rydd opp

Slett bare demoveragenten du opprettet, hvis du ikke lenger trenger den. Behold det delte prosjektet og modelldistribusjonen hvis andre leksjoner eller elever bruker dem. SDK-harness-eksempelet fjerner automatisk versjonen og samtalen det opprettet.

## Videre lesning

- [Opprett en promptagent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Promptagenter i Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Bruk Microsoft Copilot-harnessen med promptagenter (forhåndsversjon)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Distribuer en vertet agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Rollebasert tilgangskontroll i Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->