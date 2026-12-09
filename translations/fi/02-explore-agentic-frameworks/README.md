[![Tekoälyagenttikehysten tutkiminen](../../../translated_images/fi/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Tutustu tekoälyagenttikehyksiin

Tekoälyagenttikehykset ovat ohjelmistoalustoja, jotka on suunniteltu yksinkertaistamaan tekoälyagenttien luomista, käyttöönottoa ja hallintaa. Nämä kehykset tarjoavat kehittäjille valmiita komponentteja, abstraktioita ja työkaluja, jotka sujuvoittavat monimutkaisten tekoälyjärjestelmien kehittämistä.

Nämä kehykset auttavat kehittäjiä keskittymään sovellustensa ainutlaatuisiin ominaisuuksiin tarjoamalla standardoituja ratkaisuja tekoälyagenttien kehittämisen yleisiin haasteisiin. Ne parantavat skaalautuvuutta, saavutettavuutta ja tehokkuutta tekoälyjärjestelmien rakentamisessa.

## Johdanto 

Tässä oppitunnissa käsitellään seuraavia aiheita:

- Mitä tekoälyagenttikehykset ovat ja mitä niiden avulla kehittäjät voivat tehdä?
- Miten tiimit voivat käyttää niitä prototyyppien nopeaan luomiseen, iterointiin ja agentin ominaisuuksien parantamiseen?
- Mitä eroja on Microsoftin luomien kehysten ja työkalujen välillä (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ja <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Voinko integroida nykyisen Azure-ekosysteemini työkalut suoraan vai tarvitsenko erillisiä ratkaisuja?
- Mikä Microsoft Foundry Agent Service on ja miten se auttaa minua?
- Mitkä Microsoftin agenttityypit vastaavat tarpeitasi, ja miten Microsoft Copilot -ajoympäristö (esiversio) muuttaa suoritusympäristöä?

## Oppimistavoitteet

Tämän oppitunnin tavoitteena on auttaa sinua ymmärtämään:

- Tekoälyagenttikehysten rooli tekoälyn kehittämisessä.
- Tekoälyagenttikehysten hyödyntäminen älykkäiden agenttien rakentamiseen.
- Tekoälyagenttikehysten tarjoamat keskeiset ominaisuudet.
- Microsoft Agent Frameworkin ja Microsoft Foundry Agent Servicen erot.
- Miten valita Microsoftin agenttityyppejä orkestroinnista ja suoritusympäristöstä vastaavan tahon perusteella sekä miten erottaa agenttityyppi Microsoft Copilot -ajoympäristöstä (esiversio).

## Mitä tekoälyagenttikehykset ovat ja mitä ne mahdollistavat kehittäjille?

Perinteiset tekoälykehykset voivat auttaa sinua integroimaan tekoälyn sovelluksiisi ja parantamaan sovelluksia seuraavilla tavoilla:

- **Personointi**: Tekoäly voi analysoida käyttäjien toimintaa ja mieltymyksiä tarjotakseen personoituja suosituksia, sisältöä ja kokemuksia.
Esimerkki: Netflixin kaltaiset suoratoistopalvelut ehdottavat tekoälyn avulla elokuvia ja ohjelmia katseluhistorian perusteella, mikä lisää käyttäjien sitoutumista ja tyytyväisyyttä.
- **Automaatio ja tehokkuus**: Tekoäly voi automatisoida toistuvia tehtäviä, sujuvoittaa työnkulkuja ja parantaa toiminnan tehokkuutta.
Esimerkki: Asiakaspalvelusovellukset käyttävät tekoälypohjaisia chatbotteja yleisten tiedustelujen käsittelyyn, mikä lyhentää vastausaikoja ja vapauttaa ihmisagentit monimutkaisempiin ongelmiin.
- **Parempi käyttökokemus**: Tekoäly voi parantaa käyttökokemusta kokonaisuudessaan tarjoamalla älykkäitä ominaisuuksia, kuten puheentunnistusta, luonnollisen kielen käsittelyä ja ennakoivaa tekstinsyöttöä.
Esimerkki: Sirin ja Google Assistantin kaltaiset virtuaaliavustajat ymmärtävät ja käsittelevät puhekomentoja tekoälyn avulla, mikä helpottaa käyttäjien vuorovaikutusta laitteidensa kanssa.

### Kaikki kuulostaa hienolta, eikö? Miksi sitten tarvitsemme tekoälyagenttikehyksiä?

Tekoälyagenttikehykset ovat muutakin kuin pelkkiä tekoälykehyksiä. Ne on suunniteltu mahdollistamaan älykkäiden agenttien luominen. Nämä agentit voivat olla vuorovaikutuksessa käyttäjien, muiden agenttien ja ympäristön kanssa saavuttaakseen tiettyjä tavoitteita. Ne voivat toimia itsenäisesti, tehdä päätöksiä ja mukautua muuttuviin olosuhteisiin. Tutustutaan joihinkin tekoälyagenttikehysten tarjoamiin keskeisiin ominaisuuksiin:

- **Agenttien yhteistyö ja koordinointi**: Mahdollistaa useiden tekoälyagenttien luomisen niin, että ne voivat työskennellä yhdessä, viestiä keskenään ja koordinoida toimintaansa monimutkaisten tehtävien ratkaisemiseksi.
- **Tehtävien automatisointi ja hallinta**: Tarjoaa mekanismeja monivaiheisten työnkulkujen automatisointiin, tehtävien delegointiin ja agenttien tehtävien dynaamiseen hallintaan.
- **Kontekstin ymmärtäminen ja mukautuminen**: Antaa agenteille kyvyn ymmärtää kontekstia, mukautua muuttuviin ympäristöihin ja tehdä päätöksiä reaaliaikaisten tietojen perusteella.

Yhteenvetona: agenttien avulla voit tehdä enemmän, viedä automaation seuraavalle tasolle ja luoda älykkäämpiä järjestelmiä, jotka voivat mukautua ympäristöönsä ja oppia siitä.

## Miten prototyyppejä voi luoda nopeasti sekä agentin ominaisuuksia iteroida ja parantaa?

Tämä ala kehittyy nopeasti, mutta useimmissa tekoälyagenttikehyksissä on yhteisiä ominaisuuksia, jotka auttavat prototyyppien nopeassa luonnissa ja iteroinnissa: modulaariset komponentit, yhteistyötyökalut ja reaaliaikainen oppiminen. Tutustutaan näihin tarkemmin:

- **Käytä modulaarisia komponentteja**: Tekoälyn SDK:t tarjoavat valmiita komponentteja, kuten tekoäly- ja muistiliittimiä, luonnollista kieltä tai koodilaajennuksia hyödyntäviä funktiokutsuja, kehotemalleja ja paljon muuta.
- **Hyödynnä yhteistyötyökaluja**: Suunnittele agenteille tietyt roolit ja tehtävät, jotta ne voivat testata ja kehittää yhteistyöhön perustuvia työnkulkuja.
- **Opi reaaliaikaisesti**: Ota käyttöön palautesilmukoita, joiden avulla agentit oppivat vuorovaikutustilanteista ja mukauttavat toimintaansa dynaamisesti.

### Käytä modulaarisia komponentteja

Microsoft Agent Frameworkin kaltaiset SDK:t tarjoavat valmiita komponentteja, kuten tekoälyliittimiä, työkalumäärityksiä ja agenttien hallintaa.

**Miten tiimit voivat käyttää näitä**: Tiimit voivat koota näistä komponenteista nopeasti toimivan prototyypin aloittamatta tyhjästä, mikä mahdollistaa nopean kokeilun ja iteroinnin.

**Miten tämä toimii käytännössä**: Voit käyttää valmista jäsennintä tietojen poimimiseen käyttäjän syötteestä, muistimoduulia tietojen tallentamiseen ja hakemiseen sekä kehotegeneraattoria käyttäjien kanssa viestimiseen ilman, että näitä komponentteja tarvitsee rakentaa alusta alkaen.

**Esimerkkikoodi**. Katsotaan esimerkkiä siitä, miten voit käyttää Microsoft Agent Frameworkia yhdessä `FoundryChatClient` kanssa, jotta malli vastaa käyttäjän syötteeseen työkalukutsujen avulla:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Tästä esimerkistä näet, miten voit hyödyntää valmista jäsennintä käyttäjän syötteestä saatavien tärkeiden tietojen, kuten lentovarauspyynnön lähtöpaikan, määränpään ja päivämäärän, poimimiseen. Tämän modulaarisen lähestymistavan ansiosta voit keskittyä korkean tason logiikkaan.

### Hyödynnä yhteistyötyökaluja

Microsoft Agent Frameworkin kaltaiset kehykset helpottavat useiden yhdessä työskentelevien agenttien luomista.

**Miten tiimit voivat käyttää näitä**: Tiimit voivat suunnitella agenteille tietyt roolit ja tehtävät, joiden avulla ne voivat testata ja kehittää yhteistyöhön perustuvia työnkulkuja sekä parantaa järjestelmän tehokkuutta kokonaisuudessaan.

**Miten tämä toimii käytännössä**: Voit luoda agenttitiimin, jossa jokaisella agentilla on oma erityistehtävänsä, kuten tietojen haku, analysointi tai päätöksenteko. Nämä agentit voivat viestiä keskenään ja jakaa tietoja yhteisen tavoitteen saavuttamiseksi, esimerkiksi vastatakseen käyttäjän kyselyyn tai suorittaakseen tehtävän.

**Esimerkkikoodi (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Edellisestä koodista näet, miten voit luoda tehtävän, jossa useat agentit analysoivat tietoja yhdessä. Kukin agentti suorittaa tietyn tehtävän, ja tehtävä toteutetaan koordinoimalla agenttien toimintaa halutun lopputuloksen saavuttamiseksi. Luomalla erikoistuneita agentteja, joilla on omat roolinsa, voit parantaa tehtävien tehokkuutta ja suorituskykyä.

### Opi reaaliaikaisesti

Kehittyneet kehykset tarjoavat ominaisuuksia kontekstin ymmärtämiseen ja mukautumiseen reaaliaikaisesti.

**Miten tiimit voivat käyttää näitä**: Tiimit voivat ottaa käyttöön palautesilmukoita, joiden avulla agentit oppivat vuorovaikutustilanteista ja mukauttavat toimintaansa dynaamisesti. Näin ominaisuuksia voidaan parantaa ja kehittää jatkuvasti.

**Miten tämä toimii käytännössä**: Agentit voivat analysoida käyttäjäpalautetta, ympäristötietoja ja tehtävien tuloksia päivittääkseen tietämyskantaansa, mukauttaakseen päätöksentekoalgoritmejaan ja parantaakseen suorituskykyään ajan myötä. Tämä iteratiivinen oppimisprosessi auttaa agentteja mukautumaan muuttuviin olosuhteisiin ja käyttäjien mieltymyksiin, mikä tehostaa järjestelmää kokonaisuudessaan.

## Mitä eroja on Microsoft Agent Frameworkilla ja Microsoft Foundry Agent Servicellä?

Näitä lähestymistapoja voi vertailla monin tavoin, mutta tarkastellaan niiden suunnittelun, ominaisuuksien ja käyttötarkoitusten keskeisiä eroja:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework tarjoaa SDK:t agenttien ja moniagenttityönkulkujen rakentamiseen. `FoundryChatClient` yhdistää sovelluksesi Foundry-projektin mallin käyttöönottoon. Se ei luo tai julkaise Foundryn hallinnoimaa agenttia. Koodi ja työkalut suoritetaan kutsuvassa prosessissa, ja Azure-identiteetti mahdollistaa avaimettoman käytön.

**Käyttötarkoitukset**: Tuotantovalmiiden tekoälyagenttien rakentaminen työkalujen käyttöä, monivaiheisia työnkulkuja ja yritystason integrointiskenaarioita varten.

Seuraavassa on joitakin Microsoft Agent Frameworkin keskeisiä peruskäsitteitä:

- **Agentit**. `FoundryChatClient` on malliasiakasohjelma. Kutsumalla funktiota `provider.as_agent()` luot sovellukseesi Agent Framework -agentin, jolle määritetään nimi, ohjeet ja työkalut. Agentti voi:
  - **Käsitellä käyttäjän viestejä** ja luoda vastauksia Foundry-projektisi mallin käyttöönoton avulla.
  - **Kutsua työkaluja** automaattisesti keskustelun kontekstin perusteella.
  - **Jatkaa keskustelua**, kun sovelluksesi käyttää uudelleen samaa keskusteluketjua.

  Tässä on koodikatkelma, jossa näytetään agentin luominen:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Työkalut**. Kehyksen avulla voi määrittää työkaluja Python-funktioina, joita agentti voi kutsua automaattisesti. Työkalut rekisteröidään agenttia luotaessa:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Moniagenttien koordinointi**. Voit luoda useita eri erikoistumisalueisiin keskittyviä agentteja ja koordinoida niiden työtä:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure-identiteetin integrointi**. Kehys käyttää tunnistautumiseen `AzureCliCredential`- (tai `DefaultAzureCredential`-)toimintoa, joka tarjoaa suojatun ja avaimettoman käytön ja poistaa API-avainten suoran hallinnan tarpeen.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (aiemmin Azure AI Agent Service) on hallittu alusta agenttien rakentamiseen, käyttöönottoon ja skaalaukseen. Se tukee kehoteagentteja, puhepohjaisia kehoteagentteja ja isännöityjä agentteja sekä Microsoft Foundryn tuettuja malleja ja työkaluja.

Foundry tarjoaa identiteetin hallinnan, skaalauksen ja havainnoitavuuden. Valitsemasi agenttityyppi määrittää, hallinnoiko Foundry orkestrointia vai suorittaako se omaa agenttikoodiasi.

Python-muistikirjan pääohjelma suorittaa agentin ytimessäsi ja lähettää pyyntöjä projektin Responses API:lle. Jos haluat suorittaa agentin Foundryssa, luo hallittu kehoteagentti tai ota kehyskoodisi käyttöön isännöitynä agenttina.

### Hallitun kehoteagentin luominen

Toisin kuin `provider.as_agent()`, `project.agents.create_version()` tallentaa projektiisi versioidun määrityksen. Tässä esimerkissä käytetään [kurssin määrityksessä](../00-course-setup/README.md) annettuja asetuksia. Esimerkissä valikkoavustajalle esitetään kaksi kysymystä samassa keskustelussa, minkä jälkeen keskustelu ja luotu versio poistetaan.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Kehoteagentin luominen Microsoft Copilot -ajoympäristön (esiversio) avulla

Ajoympäristö on valinnainen suoritusympäristö **uudelle kehoteagentille**, ei erillinen agenttityyppi. Suorita [ajoympäristön luonti- ja kutsuesimerkki](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) repositorion juuresta, kun olet tehnyt [kurssin määrityksen](../00-course-setup/README.md). Esimerkissä käytetään projektin päätepistettä ja mallin käyttöönottoa kohteessa `.env`, luodaan yksilöllisesti nimetty kehoteagentti ja kutsutaan sitä agenttikohtaisen Responses-asiakasohjelman kautta. Tämän jälkeen keskustelu ja agentti poistetaan.

Esimerkissä ajoympäristöä pyydetään luomaan kuvitteellinen matkasuunnitelma eristetyssä työtilassaan ja lukemaan se. Sisäiset työtilatyökalut ovat oletusarvoisesti käytössä, mutta mallien ja työkalujen saatavuus riippuu projektin alueesta ja palvelukäytännöistä. Projekti tarvitsee **Foundry User** -roolin, ja mallin on tuettava päättelyä ja työkalukutsuja alueella, joka tukee ajoympäristöä. Esiversion ominaisuudet voivat muuttua, eikä Microsoft suosittele Foundryn ajoympäristön esiversiota tuotantokäyttöön. Ajoympäristö edellyttää erillistä keskustelua ja agenttikohtaista päätepistettä. Älä korvaa niitä projektitason Responses-päätepisteellä tai kohteella `previous_response_id`.

### Isännöidyn agentin käyttöönotto

Isännöity agentti suorittaa kehyskoodisi Foundryssa. Toisin kuin edellä kuvattu kehoteagenttiesimerkki, tässä toimintatavassa sovelluskoodi paketoidaan ja otetaan käyttöön. Se edellyttää **Foundry Project Manager** -roolia, yhteensopivaa projektia ja mallia sekä isännöidyn agentin edellytyksiä, kuten Application Insightsia. Katso [isännöidyn agentin pika-aloitusopas](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ja sen [Microsoft Agent Frameworkin Responses-esimerkki](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic), joista löydät ajantasaisen kokonaisvaltaisen työnkulun luontiin, käyttöönottoon, kutsumiseen ja siivoamiseen.

Nykyinen [oppitunnin 14 LangGraph Responses -isäntä](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) havainnollistaa, miten kehyskoodi voi palvella Responses-protokollaa paikallisesti. Se ei kuitenkaan yksinään ole Foundry-käyttöönotto. Katso [oppitunnista 16](../16-deploying-scalable-agents/README.md) tuotantokäyttöönoton malleja.

### Keskeiset käsitteet

- **Agenttiversio**: Foundryyn tallennettu malli, ohjeet ja työkalut. Kun agenttiin viitataan nimellä, palvelu käyttää kyseistä määritystä jokaisella vuorolla.
- **Keskustelu**: Palvelun puolella säilytettävä historia, jota molemmat kutsut käyttävät. Tunnuksen uudelleenkäyttö auttaa valikkoavustajaa ymmärtämään, mihin ”se” viittaa.
- **Vastaus**: Yhden vuoron tulos, joka voi sisältää tekstiä ja työkalukutsuja. Lue tekstivastaus kohteesta `output_text`.

Katso [Microsoft Foundryn kehoteagentin pika-aloitusoppaasta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) palvelun elinkaari ja esimerkkejä muilla kielillä.

**Käyttötarkoitukset**: Microsoft Foundry Agent Service on suunniteltu yrityssovelluksiin, jotka edellyttävät suojattua, skaalautuvaa ja joustavaa tekoälyagenttien käyttöönottoa.

## Miten nämä lähestymistavat eroavat toisistaan?
 
Lähestymistavat vaikuttavat päällekkäisiltä, mutta niiden suunnittelussa, ominaisuuksissa ja käyttötarkoituksissa on keskeisiä eroja:
 
- **Microsoft Agent Framework (MAF)**: Tuotantovalmis SDK tekoälyagenttien rakentamiseen. Se tarjoaa virtaviivaisen ohjelmointirajapinnan agenttien luomiseen, ja se tukee työkalukutsuja, keskustelujen hallintaa ja Azure-identiteetin integrointia.
- **Microsoft Foundry Agent Service**: Microsoft Foundryn alusta ja käyttöönottopalvelu agenteille. Se tarjoaa sisäiset yhteydet palveluihin, kuten Azure OpenAIhin, Azure AI Searchiin, Bing Searchiin ja koodin suoritukseen.
 
Etkö vieläkään ole varma, kumman valitsisit?

### Käyttötarkoitukset
 
Katsotaan, voimmeko auttaa sinua käymällä läpi joitakin yleisiä käyttötapauksia:
 
> K: Rakennan tuotantokäyttöön tarkoitettuja tekoälyagenttisovelluksia ja haluan päästä nopeasti alkuun
>

>V: Microsoft Agent Framework on erinomainen valinta. Se tarjoaa yksinkertaisen, Python-tyylisen ohjelmointirajapinnan kohteen `FoundryChatClient` kautta, joten voit määrittää työkaluja ja ohjeita käyttäviä agentteja vain muutamalla koodirivillä.

>K: Tarvitsen yritystason käyttöönoton, jossa on Azure-integraatioita, kuten haku ja koodin suoritus
>
> V: Microsoft Foundry Agent Service sopii tähän parhaiten. Se on alustapalvelu, joka tarjoaa sisäänrakennetut ominaisuudet useille malleille, Azure AI Searchille, Bing Searchille ja Azure Functionsille. Sen avulla agenttien rakentaminen Foundry-portaalissa ja niiden käyttöönotto laajassa mittakaavassa on helppoa.
 
> K: Olen yhä hämmentynyt. Anna vain yksi vaihtoehto
>
> V: Aloita rakentamalla agenttisi Microsoft Agent Frameworkilla ja käytä sitten Microsoft Foundry Agent Serviceä, kun sinun on otettava ne käyttöön ja skaalattava niitä tuotantoympäristössä. Tämän lähestymistavan avulla voit kehittää agenttisi logiikkaa nopeasti ja samalla säilyttää selkeän polun yrityskäyttöön.
 
Tehdään yhteenveto keskeisistä eroista taulukossa:

| Kehys | Painopiste | Keskeiset käsitteet | Käyttötapaukset |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Virtaviivainen agentti-SDK, jossa on työkalukutsut | Agentit, työkalut, Azure Identity | Tekoälyagenttien rakentaminen, työkalujen käyttö, monivaiheiset työnkulut |
| Microsoft Foundry Agent Service | Joustavat mallit, yritystason tietoturva, koodin generointi, työkalukutsut | Modulaarisuus, yhteistyö, prosessien orkestrointi | Tietoturvallinen, skaalautuva ja joustava tekoälyagenttien käyttöönotto |

## Microsoft-agenttityypit yhdellä silmäyksellä

Microsoft luokittelee agentit alustan mukaan, joten sama sana voi kuvata eri vaihtoehtoja. Aloita yhdestä kysymyksestä: **kuka omistaa orkestroinnin ja suoritusympäristön — Microsoft vai sinä?** Orkestrointi tarkoittaa seuraavan toiminnon päättämistä: kutsutaanko mallia, käytetäänkö työkalua vai delegoidaanko työ. Suoritusympäristö on ympäristö, jossa nämä vaiheet suoritetaan.

Pidä tämä kysymys erillään oppitunnin 01 toimintaan perustuvista agenttityypeistä. Tavoitepohjainen matka-avustaja voi käyttää useita eri Microsoft-alustoja. Tässä valitset, miten agentti rakennetaan ja suoritetaan, et muuta sen tavoitetta. Päätä ensin, kuinka suuren osan agentin suorituksesta sinun on omistettava, ja vertaile sitten alustavaihtoehtoja.

### Microsoft 365 Copilot

Jos käyttäjäsi työskentelevät Microsoft 365 Copilotissa, valitse, laajennatko Copilotin omaa moottoria vai yhdistätkö siihen agentin, jolla on oma moottori. Molemmilla tavoilla agentti voidaan tuoda sinne, missä ihmiset työskentelevät; tärkeä ero on siinä, kuka hallitsee sen malleja ja orkestrointia.

| Tyyppi | Mikä se on | Kuka suorittaa sen | Rakenna työkalulla |
| --- | --- | --- | --- |
| Deklaratiivinen agentti | Lisää omat ohjeesi, tietosi ja toimintosi Copilotin orkestroijaan ja malleihin. Perii Microsoft 365:n tietoturva-, vaatimustenmukaisuus- ja vastuullisen tekoälyn vaatimukset. | Microsoft suorittaa moottorin Microsoft 365:ssä. Agenttia ei tarvitse ylläpitää erikseen. | Agent Builder tai Copilot Studio; Work IQ Dev Tools on nykyinen suositus tuetuille ammattikoodauskäyttötapauksille. |
| Mukautetun moottorin agentti | Voit valita mallit, orkestroinnin, tiedot ja taidot monimutkaisiin, autonomisiin tai agenttien välisiin käyttötapauksiin. | Valitsemasi moottori toimii Copilotin sisäänrakennetun orkestroinnin ulkopuolella. Mukautetut ratkaisut on ylläpidettävä Microsoft 365:n ulkopuolella; Copilot Studio tarjoaa hallitun vaihtoehdon. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Älä valitse pelkästään sen perusteella, missä sovelluksessa agentti näkyy. Teams- tai Outlook-kokemus ei automaattisesti tarkoita deklaratiivista agenttia. Jos tarvitset kokemuksen taustalle omat mallisi ja orkestrointisi, harkitse sen sijaan mukautetun moottorin agenttia. Mukautetun moottorin kanssa vastuullasi on myös varmistaa, että ratkaisusi täyttää sen tietoturva-, vaatimustenmukaisuus- ja vastuullisen tekoälyn vaatimukset.

### Microsoft Foundry Agent Service

Azuressa Foundry Agent Service tarjoaa samankaltaisen valinnan määrityksen ja koodin välillä. Valitse kehoteagentti, kun tarpeesi kuvaavat ohjeet, malli ja työkalut. Valitse isännöity agentti, kun sovelluksesi tarvitsee toimittaa kehyksen ja orkestroinnin.

| Tyyppi | Mikä se on | Kuka suorittaa sen | Valitse tämä, kun |
| --- | --- | --- | --- |
| Kehoteagentti | Mallin, ohjeiden ja työkalujen versioitu määritys, jota käytetään Responses API:n kautta. | Foundry suorittaa orkestroinnin ja suoritusympäristön. | Haluat nopeimman tavan ilman orkestrointikoodin käyttöönottoa. |
| Kehoteagentti ja Microsoft Copilot -ajoympäristö (esiversio) | Sama kehoteagenttityyppi, jossa on valinnainen hallittu ajoympäristö. | Foundry suorittaa ajoympäristön ja sen eristetyn työtilan. | Tarvitset tuettua monivaiheista tiedosto-, työkalu- tai taitotyöskentelyä ja hyväksyt esiversion rajoitukset. |
| Äänipohjainen kehoteagentti | Reaaliaikainen ääniagentti, joka on yhdistetty Voice Liven kautta. | Foundry hallitsee äänen orkestrointia. | Tarvitset puhutun vuorovaikutuksen etkä halua ylläpitää äänen orkestrointia. |
| Isännöity agentti | Koodisi ja kehyksesi, kuten Microsoft Agent Framework tai LangGraph, toimivat säilössä. | Omistat agentin logiikan; Foundry tarjoaa päätepisteen, identiteetin, skaalauksen ja havainnoitavuuden. | Tarvitset oman kehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin. Tämä on kurssin Agent Framework -koodin käyttöönottopolku. |

Foundryn käyttäminen ei edellytä tallennettua agenttia. Kutsu Responses API:a suoraan, jos sovelluksesi toimittaa mallin, ohjeet ja työkalut jokaisessa pyynnössä. Erota tämä vaihtoehto tallennetusta kehoteagentista: agentin määritelmä sijaitsee sovelluksessasi eikä versioidussa Foundry-agenttiresurssissa.

> [!NOTE]
> Foundryn deklaratiiviset työnkulut (esiversio) poistettiin käytöstä 1. joulukuuta 2026. Käytä sen sijaan koodipohjaista orkestrointia Microsoft Agent Frameworkilla. Tämä käytöstä poistaminen ei vaikuta isännöityjen agenttien koodipohjaiseen orkestrointiin. Katso [työnkulkujen siirto-ohjeet](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot -ajoympäristö — suoritusympäristö, ei uusi agenttityyppi

Ajoympäristö on mallia ympäröivä moottori, joka suorittaa agentin toimintasilmukan. **Microsoft Copilot -ajoympäristö (esiversio)** päättää suorituksen aikana seuraavan vaiheen, kutsuu työkaluja, soveltaa taitoja, käsittelee tiedostoja hiekkalaatikossa ja delegoi tehtäviä aliagenteille. Microsoft suorittaa toimintasilmukan ja hiekkalaatikon; sinä toimitat tiedot, taidot ja työkalut.

**Foundryssa (julkinen esiversio)**, jonka julkaisusta ilmoitettiin 28. lokakuuta 2026, ajoympäristö on valinnainen suoritusympäristö kehoteagenteille. Resurssisi pysyy kehoteagenttina, ja käytät sitä edelleen Responses API:n kautta. Tämän suoritusympäristön valitseminen ei muuta agenttiasi isännöidyksi agentiksi.

Se lisää sisäänrakennetut tiedostojärjestelmä-, komentotulkki-, verkkohaku- ja aliagenttityökalut sekä tuetut MCP-työkalut ja uudelleenkäytettävät taidot, jotka on paketoitu kansioiksi, joissa on `SKILL.md`. Jokainen keskustelu saa erillisen hiekkalaatikoidun työtilan. Yhdistä tämä [kontekstisuunnitteluun oppitunnilla 12](../12-context-engineering/README.md): taidot tarjoavat agentille uudelleenkäytettäviä toimintatapoja ja sitä tukevaa kontekstia sen työhön.

**Copilot Studiossa (esiversio)** ajoympäristö on vaihtoehto vakioajoympäristölle. Kuvaile agenttia luonnollisella kielellä sen sijaan, että määrittelisit keskusteluaiheita erikseen. Taidot korvaavat kehotetyökalut, koukut korvaavat aiheet, ja kooditulkin käyttö on sisäänrakennettu. Muisti (esiversio) lisää kontekstia aiemmista vuorovaikutuksista; tutustu [oppituntiin 13](../13-agent-memory/README.md) taustalla olevien muistikäsitteiden osalta. Näiden agenttien rakentaminen, testaaminen, arviointi ja käyttö voivat kuluttaa Copilot-krediittejä käytön mukaan määräytyvän laskutuksen kautta.

Tarkista esiversion rajoitukset ennen valintaa. Foundryssa ajoympäristön voi valita vain agenttia luotaessa; olemassa olevaa agenttia ei voi vaihtaa, eikä oman mallin käyttöä tueta. Copilot Studiossa valinta tehdään myös agenttia luotaessa, mutta nykyisen dokumentaation mukaan vakioajoympäristöä käyttävästä agentista voi luoda ajoympäristöä käyttävän agentin; takaisin siirtymistä ei tueta. Älä oleta, että näiden kahden alustan siirtovaihtoehdot ovat samanlaiset. Microsoft ei suosittele Foundryn ajoympäristön esiversion käyttöä tuotantokuormille.

### Minkä minun pitäisi valita?

> K: Agenttini toimii Teamsissa tai Outlookissa, ja haluan Microsoftin suorittavan kaiken.
>
> V: Valitse deklaratiivinen agentti, joka käyttää Microsoft 365 Copilotin moottoria.

> K: Haluan nopeimmin käyttöön otettavan hallitun agentin Azuressa.
>
> V: Aloita Foundry-kehoteagentilla.

> K: Kehoteagenttini tarvitsee monivaiheista tiedosto-, työkalu- ja taitotyöskentelyä, ja esiversio käy.
>
> V: Harkitse kehoteagenttia, jossa käytetään Microsoft Copilot -ajoympäristöä (esiversio).

> K: Tarvitsen oman kehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin.
>
> V: Valitse Foundry-isännöity agentti.

> K: Tarvitsen omat mallini ja orkestrointini, mutta käyttäjät kohtaavat agentin Microsoft 365 Copilotissa.
>
> V: Valitse mukautetun moottorin agentti.

Nyrkkisääntö: **Haluatko Microsoftin suorittavan aivot? Valitse deklaratiivinen agentti tai kehoteagentti. Tarvitsetko aivojen omistajuuden? Valitse mukautetun moottorin agentti tai isännöity agentti.** Tässä ”aivot” tarkoittavat orkestrointia, eivät pelkkää mallin valintaa.

### Osaamisen tarkistus

**1. Onko Microsoft Copilot -ajoympäristö uusi agenttityyppi?**

<details>
<summary>Vastaus</summary>

Ei. Se on suoritusympäristön valinta; Foundry-kehoteagentti pysyy kehoteagenttina.
</details>

**2. Mikä Foundry-agenttityyppi ottaa käyttöön Microsoft Agent Framework -koodia?**

<details>
<summary>Vastaus</summary>

Isännöity agentti.
</details>

**3. Mikä Microsoft 365 -agenttityyppi käyttää Copilotin omaa orkestroijaa?**

<details>
<summary>Vastaus</summary>

Deklaratiivinen agentti.
</details>

## Voinko integroida Azure-ekosysteemini nykyiset työkalut suoraan vai tarvitsenko erillisiä ratkaisuja?

Vastaus on kyllä: voit integroida nykyiset Azure-ekosysteemisi työkalut suoraan erityisesti Microsoft Foundry Agent Serviceen, sillä se on rakennettu toimimaan saumattomasti muiden Azure-palveluiden kanssa. Voit esimerkiksi integroida Bingin, Azure AI Searchin ja Azure Functionsin. Se integroituu myös tiiviisti Microsoft Foundryn kanssa.

Microsoft Agent Framework integroituu myös Azure-palveluihin `FoundryChatClient`:n ja Azure Identityn kautta, joten voit kutsua Azure-palveluita suoraan agenttisi työkaluista.

## Esimerkkikoodit

Suorita Foundry-muistikirjaa varten [kurssin määritys- ja kirjautumistarkistukset](../00-course-setup/README.md#verify-your-setup). Erillinen Azure OpenAI -muistikirja kutsuu mallia suoraan; sen onnistunut suoritus ei tarkista käyttöoikeutta Foundry-projektiisi.

- Portaaliharjoitus: [Luo agentti Microsoft Foundryssa](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Luo Foundry-kehoteagentti ja kutsu sitä Copilot-ajoympäristössä (esiversio)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Ota käyttöön isännöity Agent Framework -agentti](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Onko sinulla lisää kysymyksiä tekoälyagenttikehyksistä?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan vastaanottoaikoihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Viitteet

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworkin yleiskatsaus</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilotin deklaratiivisten ja mukautetun moottorin agenttien vertailu</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Servicen yleiskatsaus</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Kehoteagentit Microsoft Foundryssa</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Ota käyttöön isännöity agentti</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Frameworkin isännöidyn agentin esimerkki</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Microsoft Copilot -ajoympäristön käyttäminen kehoteagenttien kanssa (esiversio)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot -ajoympäristö Foundryssa -ilmoitus (28. lokakuuta 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot -ajoympäristö Copilot Studiossa (esiversio)</a>

## Edellinen oppitunti

[Tekoälyagenttien ja niiden käyttötapausten esittely](../01-intro-to-ai-agents/README.md)

## Seuraava oppitunti

[Agenttisten suunnittelumallien ymmärtäminen](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->