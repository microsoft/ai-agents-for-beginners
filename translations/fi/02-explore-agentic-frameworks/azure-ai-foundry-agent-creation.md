# Luo agentti Microsoft Foundryssa

Tässä harjoituksessa luot kehoteagentin Microsoft Foundry -projektiin ja testaat sitä kuvitteellisilla lentotiedoilla. Foundry tallentaa mallin version, ohjeet ja työkalut ja suorittaa sitten kehoteagentin toimintaketjun, kun käynnistät sen. Tämä harjoitus ei muodosta yhteyttä oikeaan lentoyhtiöön eikä varaa lentoja.

## Edellytykset

- Azure-tilaus ja Microsoft Foundry -projekti, jossa on käyttöön otettu keskustelumalli.
- Projektin **Foundry User** -rooli. Seuraa ohjeita [Kurssin määritys](../00-course-setup/README.md) kirjautuaksesi sisään ja varmistaaksesi käyttöoikeudet.
- Käyttöön otetun mallin on oltava saatavilla projektisi alueella. Mallikutsut voivat aiheuttaa kustannuksia.

## Luo kehoteagentti

1. Avaa [Microsoft Foundry](https://ai.azure.com) ja valitse projektisi.
2. Valitse projektin etusivulta kohdasta **Rakenna agentti**, kohta **Luo agentti**.
3. Anna agentille yksilöllinen nimi, esimerkiksi `flight-assistant-demo`.
4. Valitse käyttöön otettu malli.
5. Lisää esimerkiksi seuraavat ohjeet:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Valitse **Luo** avataksesi agentin leikkikentän. Tarkista agentin määritys ja tallenna se, jos sitä pyydetään.

## Testaa monivuoroista keskustelua

1. Kysy: `What time does Northstar 204 depart?`
2. Esitä jatkokysymys: `Which cities does it connect?`
3. Varmista, että agentti vastaa kuvitteellisten ohjeiden perusteella ja ymmärtää jatkokysymyksen samassa keskustelussa.

Agentilla ei ole reaaliaikaisia lentotietoja. Sen vastaukset havainnollistavat ohjeisiin perustuvan kehoteagentin toimintaa; ne eivät ole matkustustietoja.

## Kokeile Microsoft Copilot -ajoympäristön esikatselua

Microsoft Copilot -ajoympäristö on valinnainen ajoympäristö **uudelle kehoteagentille**, eikä erillinen agenttityyppi. Voit kokeilla sitä portaalissa luomalla toisen kehoteagentin ja valitsemalla luomisen aikana vaihtoehdon **Käytä Microsoft Copilot -ajoympäristöä** Et voi vaihtaa olemassa olevaa agenttia tähän ajoympäristöön nykyisessä esikatselussa.

Projektin on sijaittava tuetulla alueella, ja siinä on oltava päättelyä ja työkalujen käyttöä tukeva malli. Esikatselu ottaa eristetyt työtilatyökalut oletusarvoisesti käyttöön palvelun ja organisaation käytäntöjen mukaisesti. Testaa kuvitteellisilla tiedoilla, tarkista esikatselun rajoitukset oppaasta [Copilot-ajoympäristön opas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), äläkä käytä tätä esikatselua tuotantokuormituksiin.

SDK-toteutusta varten katso suoritettava [kehoteagentin ajoympäristön esimerkki](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Se luo yksilöllisesti nimetyn agentin, kutsuu sitä agenttikohtaisen Responses-päätepisteen kautta ja poistaa keskustelun ja agentin.

## Valitse isännöity agentti, kun tarvitset omaa koodiasi

Isännöity agentti on eri käyttöönottotapa: toimitat sovelluskoodin ja kehyksen, ja Foundry suorittaa tuloksena syntyvän palvelun. Käyttöönotto edellyttää projektin lisäkäyttöoikeuksia ja palvelun määritystä; kehoteagentin määritys tai paikallinen `ResponsesHostServer` ei yksinään ota koodia käyttöön.

Seuraa ajantasaista ohjetta [isännöidyn agentin pikaopas](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ja sen [Microsoft Agent Frameworkin Responses-esimerkki](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Siinä kuvataan projektin käyttöoikeudet, mallin ja jäljityksen edellytykset, käyttöönotto, kutsuminen ja siivous. Katso kohdasta [Oppitunti 16](../16-deploying-scalable-agents/README.md).

## Siivoa resurssit

Poista vain luomasi esittelyagentti, jos et enää tarvitse sitä. Säilytä jaettu projekti ja mallin käyttöönotto, jos muut oppitunnit tai oppijat käyttävät niitä. SDK-ajoympäristöesimerkki poistaa automaattisesti luomansa version ja keskustelun.

## Lisätietoja

- [Kehoteagentin luominen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Kehoteagentit Microsoft Foundryssa](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Microsoft Copilot -ajoympäristön käyttäminen kehoteagenttien kanssa (esikatselu)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Isännöidyn agentin käyttöönotto](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundryn roolipohjainen käyttöoikeuksien hallinta](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->