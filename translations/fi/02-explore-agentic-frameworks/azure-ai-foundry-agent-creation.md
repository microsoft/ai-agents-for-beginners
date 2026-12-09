# Luo agentti Microsoft Foundryssa

Tässä harjoituksessa luot kehoteagentin Microsoft Foundry -projektiin ja testaat sitä kuvitteellisilla lentotiedoilla. Foundry tallentaa mallin version, ohjeet ja työkalut ja suorittaa sitten kehoteagentin silmukan, kun käynnistät sen. Tämä harjoitus ei muodosta yhteyttä oikeaan lentoyhtiöön eikä varaa lentoja.

## Edellytykset

- Azure-tilaus ja Microsoft Foundry -projekti, johon on otettu käyttöön keskustelumalli.
- Projektin **Foundry User** -rooli. Kirjaudu sisään ja varmista käyttöoikeutesi noudattamalla ohjeita kohdassa [Kurssin määritys](../00-course-setup/README.md).
- Mallin käyttöönotto projektisi alueella. Mallikutsut voivat aiheuttaa kuluja.

## Kehoteagentin luominen

1. Avaa [Microsoft Foundry](https://ai.azure.com) ja valitse projektisi.
2. Valitse projektin aloitussivun **Build an agent** -kohdasta **Create an agent**.
3. Anna yksilöllinen agentin nimi, kuten `flight-assistant-demo`.
4. Valitse käyttöön otettu malli.
5. Lisää esimerkiksi seuraavat ohjeet:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Avaa agentin leikkikenttä valitsemalla **Create**. Tarkista agentin määritys ja tallenna se, jos sitä pyydetään.

## Monivaiheisen keskustelun testaaminen

1. Kysy: `What time does Northstar 204 depart?`
2. Esitä jatkokysymys: `Which cities does it connect?`
3. Varmista, että agentti vastaa kuvitteellisten ohjeiden perusteella ja ymmärtää jatkokysymyksen samassa keskustelussa.

Agentilla ei ole reaaliaikaisia lentotietoja. Sen vastaukset havainnollistavat ohjeisiin perustuvan kehoteagentin toimintaa; ne eivät ole matkustustietoja.

## Microsoft Copilot -ajoympäristön esiversion kokeileminen

Microsoft Copilot -ajoympäristö on valinnainen ajoympäristö **uudelle kehoteagentille**, ei erillinen agenttityyppi. Voit kokeilla sitä portaalissa luomalla toisen kehoteagentin ja valitsemalla luomisen aikana **Use the Microsoft Copilot harness**. Et voi vaihtaa olemassa olevaa agenttia tähän ajoympäristöön nykyisessä esiversiossa.

Projektin on sijaittava tuetulla alueella, ja siinä on oltava päättelyä ja työkalujen kutsumista tukeva malli. Esiversio ottaa eristetyn työtilan työkalut oletusarvoisesti käyttöön palvelun ja organisaation käytäntöjen mukaisesti. Testaa kuvitteellisilla tiedoilla, tarkista esiversion rajoitukset [Copilot-ajoympäristön oppaasta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) äläkä käytä tätä esiversiota tuotantotyökuormiin.

SDK-vaihtoehtoa varten katso suoritettava [kehoteagentin ajoympäristöesimerkki](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Se luo yksilöllisesti nimetyn agentin, kutsuu sitä agenttiin rajatun Responses-päätepisteen kautta ja poistaa keskustelun ja agentin.

## Valitse isännöity agentti, kun tarvitset omaa koodiasi

Isännöity agentti on erillinen käyttöönottotapa: toimitat sovelluskoodin ja kehyksen, ja Foundry suorittaa niistä syntyvän palvelun. Käyttöönotto edellyttää projektin lisäkäyttöoikeuksia ja palvelun määritystä; kehoteagentin määritys tai pelkkä paikallinen `ResponsesHostServer` ei ota koodia käyttöön.

Noudata ajantasaista [isännöidyn agentin pika-aloitusohjetta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ja sen [Microsoft Agent Framework Responses -esimerkkiä](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Siinä käsitellään projektin käyttöoikeuksia, mallin ja jäljityksen edellytyksiä, käyttöönottoa, kutsumista ja siivousta. Katso kohdasta [Oppitunti 16](../16-deploying-scalable-agents/README.md) paikallisten kehysagenttien ja käyttöönotettujen agenttien erot.

## Siivoaminen

Poista luomasi esittelyagentti vain, jos et enää tarvitse sitä. Säilytä jaettu projekti ja mallin käyttöönotto, jos muut oppitunnit tai oppijat käyttävät niitä. SDK-ajoympäristöesimerkki poistaa luomansa version ja keskustelun automaattisesti.

## Lisätietoja

- [Kehoteagentin luominen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Kehoteagentit Microsoft Foundryssa](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Microsoft Copilot -ajoympäristön käyttäminen kehoteagenttien kanssa (esiversio)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Isännöidyn agentin käyttöönotto](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundryn roolipohjainen käyttöoikeuksien hallinta](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->