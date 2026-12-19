[![Tekoälyagenttikehysten tutkiminen](../../../translated_images/fi/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Tutustu tekoälyagenttikehyksiin

Tekoälyagenttikehykset ovat ohjelmistoalustoja, jotka on suunniteltu helpottamaan tekoälyagenttien luomista, käyttöönottoa ja hallintaa. Ne tarjoavat kehittäjille valmiita komponentteja, abstraktioita ja työkaluja, jotka sujuvoittavat monimutkaisten tekoälyjärjestelmien kehittämistä.

Näiden kehysten avulla kehittäjät voivat keskittyä sovellustensa erityispiirteisiin, sillä ne tarjoavat vakioituja ratkaisuja tekoälyagenttien kehittämisen yleisiin haasteisiin. Ne parantavat tekoälyjärjestelmien rakentamisen skaalautuvuutta, saavutettavuutta ja tehokkuutta.

## Johdanto 

Tässä oppitunnissa käsitellään seuraavia aiheita:

- Mitä tekoälyagenttikehykset ovat ja mitä niiden avulla kehittäjät voivat tehdä?
- Miten tiimit voivat käyttää niitä agenttien ominaisuuksien nopeaan prototypointiin, iterointiin ja parantamiseen?
- Mitä eroja on Microsoftin luomien kehysten ja työkalujen (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Servicen</a> ja <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworkin</a>)?
- Voinko integroida nykyiset Azure-ekosysteemin työkaluni suoraan vai tarvitsenko erillisiä ratkaisuja?
- Mikä Microsoft Foundry Agent Service on ja miten se auttaa minua?
- Mitkä Microsoftin agenttityypit sopivat tarpeisiisi, ja miten Microsoft Copilot -ajoympäristön (esiversio) muuttaa suoritusympäristöä?

## Oppimistavoitteet

Tämän oppitunnin tavoitteena on auttaa sinua ymmärtämään seuraavia asioita:

- Tekoälyagenttikehysten rooli tekoälyn kehittämisessä.
- Tekoälyagenttikehysten hyödyntäminen älykkäiden agenttien rakentamisessa.
- Tekoälyagenttikehysten tarjoamat keskeiset ominaisuudet.
- Microsoft Agent Frameworkin ja Microsoft Foundry Agent Servicen erot.
- Miten Microsoftin agenttityypit valitaan orkestroinnista ja suoritusympäristöstä vastaavan tahon perusteella ja miten agenttityyppi erotetaan Microsoft Copilot -ajoympäristöstä (esiversio).

## Mitä tekoälyagenttikehykset ovat ja mitä niiden avulla kehittäjät voivat tehdä?

Perinteiset tekoälykehykset voivat auttaa integroimaan tekoälyn sovelluksiisi ja parantamaan niitä seuraavilla tavoilla:

- **Personointi**: Tekoäly voi analysoida käyttäjien toimintaa ja mieltymyksiä ja tarjota yksilöllisiä suosituksia, sisältöä ja käyttökokemuksia.
Esimerkki: Netflixin kaltaiset suoratoistopalvelut ehdottavat katseluhistorian perusteella elokuvia ja ohjelmia, mikä lisää käyttäjien sitoutumista ja tyytyväisyyttä.
- **Automaatio ja tehokkuus**: Tekoäly voi automatisoida toistuvia tehtäviä, sujuvoittaa työnkulkuja ja parantaa toiminnan tehokkuutta.
Esimerkki: Asiakaspalvelusovelluksissa tekoälypohjaiset chatbotit käsittelevät yleisiä kyselyitä, mikä lyhentää vastausaikoja ja vapauttaa ihmisasiakaspalvelijat monimutkaisempiin asioihin.
- **Parempi käyttökokemus**: Tekoäly voi parantaa yleistä käyttökokemusta tarjoamalla älykkäitä ominaisuuksia, kuten äänentunnistuksen, luonnollisen kielen käsittelyn ja ennakoivan tekstinsyötön.
Esimerkki: Sirin ja Google Assistantin kaltaiset virtuaaliavustajat ymmärtävät puhekomentoja ja vastaavat niihin tekoälyn avulla, mikä helpottaa laitteiden käyttöä.

### Kaikki tämä kuulostaa hienolta, eikö vain? Miksi sitten tarvitsemme tekoälyagenttikehyksiä?

Tekoälyagenttikehykset tarjoavat enemmän kuin pelkät tekoälykehykset. Ne on suunniteltu mahdollistamaan älykkäiden agenttien luominen. Agentit voivat toimia vuorovaikutuksessa käyttäjien, muiden agenttien ja ympäristön kanssa saavuttaakseen tiettyjä tavoitteita. Ne voivat toimia itsenäisesti, tehdä päätöksiä ja mukautua muuttuviin olosuhteisiin. Tarkastellaanpa joitakin tekoälyagenttikehysten tarjoamia keskeisiä ominaisuuksia:

- **Agenttien yhteistyö ja koordinointi**: Mahdollistavat useiden tekoälyagenttien luomisen niin, että ne voivat työskennellä yhdessä, viestiä keskenään ja koordinoida toimintaansa monimutkaisten tehtävien ratkaisemiseksi.
- **Tehtävien automatisointi ja hallinta**: Tarjoavat mekanismeja monivaiheisten työnkulkujen automatisointiin, tehtävien delegointiin ja agenttien tehtävien dynaamiseen hallintaan.
- **Kontekstin ymmärtäminen ja mukautuminen**: Antavat agenteille kyvyn ymmärtää kontekstia, mukautua muuttuviin ympäristöihin ja tehdä päätöksiä reaaliaikaisten tietojen perusteella.

Yhteenvetona: agenttien avulla voit tehdä enemmän, viedä automaation uudelle tasolle ja luoda älykkäämpiä järjestelmiä, jotka mukautuvat ympäristöönsä ja oppivat siitä.

## Miten agentin ominaisuuksien prototypointia, iterointia ja parantamista voi nopeuttaa?

Ala kehittyy nopeasti, mutta useimmille tekoälyagenttikehyksille yhteisiä ominaisuuksia ovat modulaariset komponentit, yhteistyötyökalut ja reaaliaikainen oppiminen, jotka auttavat prototypoinnissa ja iteroinnissa. Tutustutaanpa niihin:

- **Käytä modulaarisia komponentteja**: Tekoälyn SDK:t tarjoavat valmiita komponentteja, kuten tekoäly- ja muistiliittimiä, luonnollisen kielen tai koodilaajennusten avulla tehtäviä funktiokutsuja, kehotemalleja ja paljon muuta.
- **Hyödynnä yhteistyötyökaluja**: Suunnittele agenteille tietyt roolit ja tehtävät, jotta yhteistyöhön perustuvia työnkulkuja voidaan testata ja parantaa.
- **Opi reaaliajassa**: Toteuta palautesilmukoita, joiden avulla agentit oppivat vuorovaikutuksesta ja mukauttavat toimintaansa dynaamisesti.

### Käytä modulaarisia komponentteja

Microsoft Agent Frameworkin kaltaiset SDK:t tarjoavat valmiita komponentteja, kuten tekoälyliittimiä, työkalumäärittelyjä ja agenttien hallintaa.

**Näin tiimit voivat hyödyntää niitä**: Tiimit voivat koota näistä komponenteista nopeasti toimivan prototyypin alusta aloittamatta, mikä mahdollistaa nopean kokeilun ja iteroinnin.

**Näin se toimii käytännössä**: Voit käyttää valmista jäsennintä käyttäjän syötteen tietojen poimimiseen, muistimoduulia tietojen tallentamiseen ja hakemiseen sekä kehotegeneraattoria käyttäjien kanssa toimimiseen. Näitä komponentteja ei tarvitse rakentaa alusta alkaen.

**Esimerkkikoodi**. Katsotaan esimerkkiä siitä, miten Microsoft Agent Frameworkia voi käyttää `FoundryChatClient` mallin saamiseen vastaamaan käyttäjän syötteeseen työkalukutsujen avulla:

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

Tästä esimerkistä näet, miten valmiin jäsentimen avulla voi poimia käyttäjän syötteestä keskeisiä tietoja, kuten lentovarauspyynnön lähtöpaikan, määränpään ja päivämäärän. Tämän modulaarisen lähestymistavan ansiosta voit keskittyä korkean tason logiikkaan.

### Hyödynnä yhteistyötyökaluja

Microsoft Agent Frameworkin kaltaiset kehykset helpottavat useiden yhdessä työskentelevien agenttien luomista.

**Näin tiimit voivat hyödyntää niitä**: Tiimit voivat suunnitella agenteille tietyt roolit ja tehtävät, jotta yhteistyöhön perustuvia työnkulkuja voidaan testata ja parantaa sekä koko järjestelmän tehokkuutta kasvattaa.

**Näin se toimii käytännössä**: Voit luoda agenttitiimin, jossa kullakin agentilla on erikoistunut tehtävä, kuten tietojen haku, analysointi tai päätöksenteko. Agentit voivat viestiä ja jakaa tietoja saavuttaakseen yhteisen tavoitteen, esimerkiksi vastatakseen käyttäjän kyselyyn tai suorittaakseen tehtävän.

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

Edellisestä koodista näet, miten voit luoda tehtävän, jossa useat agentit työskentelevät yhdessä tietojen analysoimiseksi. Kukin agentti suorittaa tietyn toiminnon, ja tehtävä toteutetaan koordinoimalla agentteja halutun tuloksen saavuttamiseksi. Luomalla erikoistuneita agentteja, joilla on omat roolinsa, voit parantaa tehtävien tehokkuutta ja suorituskykyä.

### Opi reaaliajassa

Kehittyneet kehykset tarjoavat reaaliaikaisen kontekstin ymmärtämisen ja siihen mukautumisen.

**Näin tiimit voivat hyödyntää niitä**: Tiimit voivat toteuttaa palautesilmukoita, joissa agentit oppivat vuorovaikutuksesta ja mukauttavat toimintaansa dynaamisesti. Näin niiden ominaisuudet kehittyvät ja paranevat jatkuvasti.

**Näin se toimii käytännössä**: Agentit voivat analysoida käyttäjäpalautetta, ympäristötietoja ja tehtävien tuloksia päivittääkseen tietämyskantaansa, mukauttaakseen päätöksentekoalgoritmejaan ja parantaakseen suorituskykyään ajan mittaan. Tämän iteratiivisen oppimisprosessin ansiosta agentit voivat mukautua muuttuviin olosuhteisiin ja käyttäjien mieltymyksiin, mikä parantaa koko järjestelmän tehokkuutta.

## Mitä eroja on Microsoft Agent Frameworkilla ja Microsoft Foundry Agent Servicellä?

Näitä lähestymistapoja voi vertailla monin tavoin, mutta tarkastellaanpa niiden suunnitteluun, ominaisuuksiin ja käyttötarkoituksiin liittyviä keskeisiä eroja:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework tarjoaa SDK:t agenttien ja usean agentin työnkulkujen rakentamiseen. `FoundryChatClient` yhdistää sovelluksesi Foundry-projektissa olevaan mallin käyttöönottoon; se ei luo tai julkaise Foundryn hallinnoimaa agenttia. Koodi ja työkalut suoritetaan kutsuvassa prosessissa, ja Azure-identiteetti mahdollistaa avaimettoman käytön.

**Käyttötapaukset**: Tuotantovalmiiden tekoälyagenttien rakentaminen työkalujen käyttöä, monivaiheisia työnkulkuja ja yritysintegraatioita varten.

Seuraavassa esitellään joitakin Microsoft Agent Frameworkin keskeisiä käsitteitä:

- **Agentit**. `FoundryChatClient` on malliasiakas. Kutsumalla `provider.as_agent()` luodaan sovellukseesi Agent Framework -agentti, jolle määritetään nimi, ohjeet ja työkalut. Agentti voi:
  - **Käsitellä käyttäjän viestejä** ja luoda vastauksia Foundry-projektisi mallin käyttöönoton avulla.
  - **Kutsua työkaluja** automaattisesti keskustelun kontekstin perusteella.
  - **Jatkaa keskustelua** kun sovelluksesi käyttää samaa säiettä uudelleen.

  Tässä koodikatkelmassa näytetään, miten agentti luodaan:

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

- **Työkalut**. Kehyksessä voi määrittää työkaluja Python-funktioina, joita agentti voi kutsua automaattisesti. Työkalut rekisteröidään agenttia luotaessa:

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

- **Usean agentin koordinointi**. Voit luoda useita eri erikoistumisalueisiin keskittyviä agentteja ja koordinoida niiden työtä:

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

- **Azure-identiteetin integrointi**. Kehys käyttää `AzureCliCredential` (tai `DefaultAzureCredential`) suojattuun, avaimettomaan todentamiseen, jolloin API-avaimia ei tarvitse hallita suoraan.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (aiemmin Azure AI Agent Service) on hallittu alusta agenttien rakentamiseen, käyttöönottoon ja skaalaamiseen. Se tukee kehoteagentteja, äänipohjaisia kehoteagentteja ja isännöityjä agentteja sekä Microsoft Foundryn tuettuja malleja ja työkaluja.

Foundry tarjoaa identiteetin hallinnan, skaalauksen ja havainnoitavuuden. Valitsemasi agenttityyppi määrittää, hallinnoiko Foundry orkestrointia vai suorittaako se omaa agenttikoodiasi.

Python-muistikirja suorittaa agentin ytimessäsi ja lähettää pyyntöjä projektin Responses-rajapintaan. Jos haluat suorittaa agentin Foundryssa, luo hallittu kehoteagentti tai ota kehyskoodisi käyttöön isännöitynä agenttina.

### Luo hallittu kehoteagentti

Toisin kuin `provider.as_agent()`, `project.agents.create_version()` tallentaa projektiisi versioidun määrityksen. Tässä esimerkissä käytetään kohteen [Kurssin valmistelu](../00-course-setup/README.md)määrityksiä. Esimerkissä valikkoavustajalle esitetään kaksi kysymystä samassa keskustelussa, minkä jälkeen luotu keskustelu ja versio poistetaan.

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

### Luo kehoteagentti Microsoft Copilot -ajoympäristön avulla (esiversio)

Ajoympäristö on valinnainen suoritusympäristö **uudelle kehoteagentille**, ei toinen agenttityyppi. Suorita [ajoympäristön luonti- ja kutsunäyte](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) tietovaraston juuresta, kun olet suorittanut [Kurssin valmistelun](../00-course-setup/README.md). Se käyttää kohteen projektin päätepistettä ja mallin käyttöönottoa `.env`, luo yksilöllisesti nimetyn kehoteagentin, kutsuu sitä agenttikohtaisen Responses-asiakasohjelman kautta ja poistaa sitten keskustelun ja agentin.

Esimerkissä ajoympäristöä pyydetään luomaan kuvitteellinen matkasuunnitelma eristetyssä työtilassaan ja lukemaan se. Sisäiset työtilatyökalut ovat oletusarvoisesti käytössä, mutta mallien ja työkalujen saatavuus määräytyy projektin alueen ja palvelukäytännön mukaan. Projekti tarvitsee roolin **Foundry User**, ja mallin on tuettava päättelyä ja työkalukutsuja alueella, jolla ajoympäristöä tuetaan. Esiversion ominaisuudet voivat muuttua, eikä Microsoft suosittele Foundry-ajoympäristön esiversion käyttöä tuotannossa. Ajoympäristö edellyttää nimenomaista keskustelua ja agenttikohtaista päätepistettä. Älä korvaa niitä projektitason Responses-päätepisteellä tai `previous_response_id`.

### Ota isännöity agentti käyttöön

Isännöity agentti suorittaa kehyskoodiasi Foundryssa. Toisin kuin edellä kuvatussa kehoteagenttiesimerkissä, tässä vaihtoehdossa sovelluskoodi paketoidaan ja otetaan käyttöön, ja siihen tarvitaan rooli **Foundry Project Manager** sekä yhteensopiva projekti/malli ja isännöidyn agentin edellytykset, kuten Application Insights. Noudata ohjeita [isännöidyn agentin pikaoppaassa](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ja sen [Microsoft Agent Frameworkin Responses-esimerkissä](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) saadaksesi ajantasaisen työnkulun agentin luomiseen, käyttöönottoon, kutsumiseen ja siivoamiseen.

Olemassa oleva [oppitunnin 14 LangGraph Responses -isäntä](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) havainnollistaa, miten kehyskoodi voi tarjota Responses-protokollaa paikallisesti; se ei itsessään ole Foundry-käyttöönotto. Katso [oppitunnilta 16](../16-deploying-scalable-agents/README.md) tuotantokäyttöönoton malleja.

### Keskeiset käsitteet

- **Agenttiversio**: Foundryyn tallennettu malli, ohjeet ja työkalut. Kun agenttiin viitataan nimellä, palvelu käyttää kyseistä määritystä kullakin vuorolla.
- **Keskustelu**: palvelinpuolen keskusteluhistoria, jota molemmat kutsut käyttävät. Tunnuksen uudelleenkäyttö auttaa valikkoavustajaa ymmärtämään, mihin sanalla ”se” viitataan.
- **Vastaus**: yhden vuoron tulos, joka voi sisältää tekstiä ja työkalukutsuja. Lue `output_text` tekstimuotoinen vastaus.

Katso [Microsoft Foundryn kehoteagentin pikaoppaasta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) palvelun elinkaari ja esimerkkejä muilla kielillä.

**Käyttötapaukset**: Microsoft Foundry Agent Service on suunniteltu yrityssovelluksiin, joissa tarvitaan suojattua, skaalautuvaa ja joustavaa tekoälyagenttien käyttöönottoa.

## Mitä eroa näillä lähestymistavoilla on?
 
Niissä vaikuttaa olevan päällekkäisyyksiä, mutta niiden suunnitteluun, ominaisuuksiin ja käyttötarkoituksiin liittyy keskeisiä eroja:
 
- **Microsoft Agent Framework (MAF)**: On tuotantovalmis SDK tekoälyagenttien rakentamiseen. Se tarjoaa virtaviivaisen ohjelmointirajapinnan työkalukutsuja, keskustelunhallintaa ja Azure-identiteetin integrointia sisältävien agenttien luomiseen.
- **Microsoft Foundry Agent Service**: On Microsoft Foundryn agenttien alusta ja käyttöönottopalvelu. Se tarjoaa sisäänrakennetut yhteydet esimerkiksi Azure OpenAIhin, Azure AI Searchiin, Bing Searchiin ja koodin suorittamiseen.
 
Etkö vieläkään tiedä, kumman valitsisit?

### Käyttötapaukset
 
Katsotaan, voimmeko auttaa käymällä läpi joitakin yleisiä käyttötapauksia:
 
> K: Rakennan tuotantokäyttöön tarkoitettuja tekoälyagenttisovelluksia ja haluan päästä nopeasti alkuun
>

>V: Microsoft Agent Framework on erinomainen valinta. Se tarjoaa yksinkertaisen, Pythonille ominaisen ohjelmointirajapinnan kohteen `FoundryChatClient` avulla, joten voit määrittää työkaluja ja ohjeita sisältäviä agentteja vain muutamalla koodirivillä.

>K: Tarvitsen yritystason käyttöönoton, johon sisältyvät Azure-integraatiot, kuten Search ja koodin suoritus
>
> A: Microsoft Foundry Agent Service sopii tähän parhaiten. Se on alustapalvelu, joka tarjoaa sisäänrakennetut ominaisuudet useille malleille, Azure AI Searchille, Bing Searchille ja Azure Functionsille. Sen avulla agenttien rakentaminen Foundry Portalissa ja niiden käyttöönotto suuressa mittakaavassa on helppoa.
 
> K: Olen edelleen hämmentynyt, anna vain yksi vaihtoehto
>
> V: Aloita rakentamalla agenttisi Microsoft Agent Frameworkilla ja käytä sitten Microsoft Foundry Agent Serviceä, kun haluat ottaa ne käyttöön ja skaalata niitä tuotantokäytössä. Näin voit kehittää agenttisi logiikkaa nopeasti ja samalla sinulla on selkeä polku yrityskäyttöön.
 
Kootaan keskeiset erot taulukkoon:

| Kehys | Painopiste | Keskeiset käsitteet | Käyttötapaukset |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Virtaviivainen agentti-SDK työkalukutsuilla | Agentit, työkalut, Azure Identity | Tekoälyagenttien rakentaminen, työkalujen käyttö, monivaiheiset työnkulut |
| Microsoft Foundry Agent Service | Joustavat mallit, yritystason tietoturva, koodin luonti, työkalukutsut | Modulaarisuus, yhteistyö, prosessien orkestrointi | Turvallinen, skaalautuva ja joustava tekoälyagenttien käyttöönotto |

## Microsoftin agenttityypit yhdellä silmäyksellä

Microsoft luokittelee agentit alustan mukaan, joten sama sana voi tarkoittaa eri vaihtoehtoja. Aloita yhdellä kysymyksellä: **kuka hallitsee orkestrointia ja suoritusaikaa — Microsoft vai sinä?** Orkestroinnilla tarkoitetaan sen päättämistä, mitä tapahtuu seuraavaksi: kutsutaanko mallia, käytetäänkö työkalua vai delegoidaanko työ. Suoritusaika on ympäristö, joka toteuttaa nämä vaiheet.

Pidä tämä kysymys erillään oppitunnin 01 käyttäytymiseen perustuvista agenttityypeistä. Tavoitteeseen perustuva matka-avustaja voi käyttää useita eri Microsoft-alustoja. Tässä valitset, miten se rakennetaan ja suoritetaan, et muuta sen tavoitetta. Päätä ensin, kuinka paljon agentin suorittamisesta haluat itse vastata, ja vertaa sitten alustavaihtoehtoja.

### Microsoft 365 Copilot

Jos käyttäjäsi työskentelevät Microsoft 365 Copilotissa, valitse Copilotin oman moottorin laajentamisen ja oman moottorinsa sisältävän agentin yhdistämisen välillä. Molemmilla tavoilla agentin voi tuoda sinne, missä ihmiset työskentelevät; tärkeä ero on siinä, kuka hallitsee sen malleja ja orkestrointia.

| Tyyppi | Mikä se on | Kuka suorittaa sen | Rakenna käyttäen |
| --- | --- | --- | --- |
| Deklaratiivinen agentti | Lisää Copilotin orkestrointiin ja malleihin omat ohjeesi, tietosi ja toimintosi. Perii Microsoft 365:n tietoturva-, vaatimustenmukaisuus- ja Responsible AI -vaatimukset. | Microsoft käyttää moottoria Microsoft 365:ssä. Agentin erillistä isännöintiä ei tarvita. | Agent Builder tai Copilot Studio; Work IQ Dev Tools on nykyinen suositus tuetuille pro-code-skenaarioille. |
| Mukautetun moottorin agentti | Voit valita mallit, orkestroinnin, tiedot ja taidot monimutkaisiin, itsenäisiin tai agenttien välisiin skenaarioihin. | Valitsemasi moottori toimii Copilotin sisäänrakennetun orkestroinnin ulkopuolella. Mukautetut ratkaisut on isännöitävä Microsoft 365:n ulkopuolella; Copilot Studio tarjoaa hallitun vaihtoehdon. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Älä valitse pelkästään sovelluksen perusteella, jossa agentti näkyy. Teams- tai Outlook-käyttökokemus ei automaattisesti tarkoita deklaratiivista agenttia. Jos tarvitset käyttökokemuksen taustalle omat mallisi ja orkestrointisi, harkitse sen sijaan mukautetun moottorin agenttia. Mukautetun moottorin tapauksessa vastaat myös siitä, että ratkaisusi täyttää tietoturva-, vaatimustenmukaisuus- ja Responsible AI -vaatimukset.

### Microsoft Foundry Agent Service

Azuressa Foundry Agent Service tarjoaa samankaltaisen valinnan määrityksen ja koodin välillä. Valitse prompt-agentti, kun tarvitsemasi toiminnan kuvaavat ohjeet, malli ja työkalut. Valitse isännöity agentti, kun sovelluksesi tarvitsee kehyksekseen ja orkestrointiin oman toteutuksen.

| Tyyppi | Mikä se on | Kuka suorittaa sen | Valitse tämä, kun |
| --- | --- | --- | --- |
| Prompt-agentti | Versioitu malli-, ohje- ja työkalumääritys, jota kutsutaan Responses API:n kautta. | Foundry suorittaa orkestroinnin ja suoritusaikaisen ympäristön. | Haluat päästä alkuun mahdollisimman nopeasti ottamatta orkestrointikoodia käyttöön. |
| Prompt-agentti ja Microsoft Copilot -harness (esiversio) | Sama prompt-agenttityyppi, jossa on valinnainen hallittu harness-suoritusaikainen ympäristö. | Foundry suorittaa harnessin ja sen eristetyn työtilan. | Tarvitset tuettua monivaiheista tiedosto-, työkalu- tai taitotyöskentelyä ja hyväksyt esiversion rajoitukset. |
| Äänipohjainen prompt-agentti | Reaaliaikainen ääniagentti, joka yhdistetään Voice Liven kautta. | Foundry hallitsee ääniorkestrointia. | Tarvitset puhevuorovaikutusta isännöimättä ääniorkestrointia itse. |
| Isännöity agentti | Säilössä suoritettava oma koodisi ja kehyksesi, kuten Microsoft Agent Framework tai LangGraph. | Sinä omistat agenttilogiikan; Foundry tarjoaa päätepisteen, identiteetin, skaalauksen ja havainnoitavuuden. | Tarvitset oman kehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin. Tämä on kurssin Agent Framework -koodin käyttöönottopolku. |

Foundryn kutsuminen ei edellytä tallennettua agenttia. Kutsu Responses APIa suoraan, jos sovelluksesi toimittaa mallin, ohjeet ja työkalut jokaisessa pyynnössä. Pidä tämä vaihtoehto erillään tallennetusta prompt-agentista: agentin määritys sijaitsee sovelluksessasi eikä versioidussa Foundry-agenttiresurssissa.

> [!NOTE]
> Foundryn deklaratiiviset työnkulut (esiversio) poistui käytöstä 1. joulukuuta 2026. Käytä sen sijaan koodipohjaista orkestrointia Microsoft Agent Frameworkilla. Tämä käytöstäpoisto ei vaikuta isännöityjen agenttien koodipohjaiseen orkestrointiin. Katso [työnkulkujen siirto-ohjeet](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot -harness — suoritusaikainen ympäristö, ei uusi agenttityyppi

Harness on mallin ympärillä toimiva moottori, joka suorittaa agenttisilmukan. **Microsoft Copilot -harness (esiversio)** päättää seuraavan vaiheen suorituksen aikana, kutsuu työkaluja, käyttää taitoja, käsittelee tiedostoja hiekkalaatikossa ja delegoi tehtäviä ala-agenteille. Microsoft suorittaa tämän silmukan ja hiekkalaatikon; sinä toimitat tiedot, taidot ja työkalut.

**Foundryssa (julkisessa esiversiossa)**, 28. lokakuuta 2026 julkistettu harness on prompt-agenttien valinnainen suoritusaikainen ympäristö. Resurssisi pysyy prompt-agenttina, ja kutsut sitä edelleen Responses API:n kautta. Tämän suoritusaikaisen ympäristön valitseminen ei muuta agenttiasi isännöidyksi agentiksi.

Se lisää sisäänrakennetut tiedostojärjestelmä-, komentotulkki-, verkkohaku- ja ala-agenttityökalut sekä tuetut MCP-työkalut ja uudelleenkäytettävät taidot, jotka on paketoitu kansioiksi ja `SKILL.md`. Jokaiselle keskustelulle luodaan erillinen hiekkalaatikkotyötila. Yhdistä tämä ajatus [oppitunnin 12 kontekstisuunnitteluun](../12-context-engineering/README.md): taidot tarjoavat agentille uudelleenkäytettäviä menettelytapoja ja sen työtä tukevan kontekstin.

**Copilot Studiossa (esiversiossa)**, harness on vaihtoehto vakiomuotoiselle harnessille. Kuvaile agentti luonnollisella kielellä sen sijaan, että määrittelisit keskustelunaiheet erikseen. Taidot korvaavat prompt-työkalut, koukut korvaavat aiheet ja koodin tulkki on sisäänrakennettu. Muisti (esiversiossa) lisää aiempien vuorovaikutusten kontekstin; katso [oppitunti 13](../13-agent-memory/README.md) taustalla olevista muistikäsitteistä. Näiden agenttien rakentaminen, testaaminen, arviointi ja käyttö voi kuluttaa Copilot Credits -yksiköitä käytön mukaan laskutettavassa hinnoittelussa.

Tarkista esiversion rajoitukset ennen valintaa. Valitse Foundryssa harness vain agenttia luodessasi; et voi vaihtaa aiemmin luotua agenttia siihen, eikä oman mallin käyttöä tueta. Copilot Studiossa valitset sen myös luomisen yhteydessä, mutta nykyinen dokumentaatio tukee harnessia käyttävän agentin luomista vakiomuotoista harnessia käyttävästä agentista; siirtoa takaisin ei tueta. Älä oleta, että molemmilla alustoilla on samat siirtovaihtoehdot. Microsoft ei suosittele Foundryn harness-esiversiota tuotantokuormille.

### Minkä valitsisin?

> K: Agenttini toimii Teamsissa tai Outlookissa, ja haluan Microsoftin hoitavan kaiken.
>
> V: Valitse deklaratiivinen agentti, joka käyttää Microsoft 365 Copilotin moottoria.

> K: Haluan Azureen nopeimmin käyttöönotettavan hallitun agentin.
>
> V: Aloita Foundryn prompt-agentilla.

> K: Prompt-agenttini tarvitsee monivaiheista tiedosto-, työkalu- ja taitotyöskentelyä, ja esiversio käy.
>
> V: Harkitse prompt-agenttia, jossa on Microsoft Copilot -harness (esiversio).

> K: Tarvitsen oman kehyksen, tilan, väliohjelmiston tai usean agentin orkestroinnin.
>
> V: Valitse Foundryn isännöity agentti.

> K: Tarvitsen omat mallini ja orkestrointini, mutta käyttäjät käyttävät agenttia Microsoft 365 Copilotissa.
>
> V: Valitse mukautetun moottorin agentti.

Nyrkkisääntö: **Haluatko Microsoftin hoitavan älykkään ytimen? Valitse deklaratiivinen tai prompt-agentti. Tarvitsetko älykkään ytimen hallinnan itsellesi? Valitse mukautetun moottorin tai isännöity agentti.** Tässä ”älykkäällä ytimellä” tarkoitetaan orkestrointia, ei pelkästään mallin valintaa.

### Tietotesti

**1. Onko Microsoft Copilot -harness uusi agenttityyppi?**

<details>
<summary>Vastaus</summary>

Ei. Se on suoritusaikainen valinta; Foundryn prompt-agentti pysyy prompt-agenttina.
</details>

**2. Millä Foundryn agenttityypillä otetaan käyttöön Microsoft Agent Framework -koodi?**

<details>
<summary>Vastaus</summary>

Isännöidyllä agentilla.
</details>

**3. Mikä Microsoft 365:n agenttityyppi käyttää Copilotin omaa orkestroijaa?**

<details>
<summary>Vastaus</summary>

Deklaratiivinen agentti.
</details>

## Voinko integroida nykyiset Azure-ekosysteemini työkalut suoraan vai tarvitsenko erillisiä ratkaisuja?

Vastaus on kyllä: voit integroida nykyiset Azure-ekosysteemisi työkalut suoraan erityisesti Microsoft Foundry Agent Serviceen, sillä se on suunniteltu toimimaan saumattomasti muiden Azure-palveluiden kanssa. Voit esimerkiksi integroida Bingin, Azure AI Searchin ja Azure Functionsin. Myös Microsoft Foundryyn on syvä integraatio.

Microsoft Agent Framework integroituu myös Azure-palveluihin seuraavien kautta: `FoundryChatClient` ja Azure Identityn avulla voit kutsua Azure-palveluita suoraan agenttisi työkaluista.

## Esimerkkikoodit

Suorita Foundry-muistikirjaa varten [kurssin määritys- ja kirjautumistarkistukset](../00-course-setup/README.md#verify-your-setup). Erillinen Azure OpenAI -muistikirja kutsuu mallia suoraan; sen onnistunut suoritus ei tarkista, onko sinulla käyttöoikeus Foundry-projektiisi.

- Portaaliharjoitus: [Luo agentti Microsoft Foundryssa](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Luo Foundryn prompt-agentti, jossa on Copilot-harness, ja kutsu sitä (esiversio)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Ota Agent Framework -agentti käyttöön isännöitynä agenttina](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Onko sinulla lisää kysymyksiä tekoälyagenttien kehyksistä?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan vastaanottoaikoihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Viitteet

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworkin yleiskatsaus</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Vertaa Microsoft 365 Copilotin deklaratiivisia ja mukautetun moottorin agentteja</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Servicen yleiskatsaus</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt-agentit Microsoft Foundryssa</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Ota isännöity agentti käyttöön</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Frameworkin isännöidyn agentin esimerkki</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Microsoft Copilot -harnessin käyttö prompt-agenttien kanssa (esiversio)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot -harnessin julkistus Foundryssa (28. lokakuuta 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot -harness Copilot Studiossa (esiversio)</a>

## Edellinen oppitunti

[Johdanto tekoälyagentteihin ja agenttien käyttötapauksiin](../01-intro-to-ai-agents/README.md)

## Seuraava oppitunti

[Agenttisten suunnittelumallien ymmärtäminen](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->