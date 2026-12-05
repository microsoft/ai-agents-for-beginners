[![Tutustu tekoälyagenttikehyksiin](../../../translated_images/fi/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Napsauta yllä olevaa kuvaa nähdäksesi tämän oppitunnin videon)_

# Tutustu tekoälyagenttikehyksiin

Tekoälyagenttikehykset ovat ohjelmistoalustoja, jotka on suunniteltu yksinkertaistamaan tekoälyagenttien luomista, käyttöönottoa ja hallintaa. Nämä kehykset tarjoavat kehittäjille valmiita komponentteja, abstraktioita ja työkaluja, jotka sujuvoittavat monimutkaisten tekoälyjärjestelmien kehittämistä.

Kehykset auttavat kehittäjiä keskittymään sovellustensa ainutlaatuisiin osa-alueisiin tarjoamalla standardoituja lähestymistapoja yleisiin tekoälyagenttien kehityksen haasteisiin. Ne parantavat skaalautuvuutta, saavutettavuutta ja tehokkuutta tekoälyjärjestelmien rakentamisessa.

## Johdanto

Tässä oppitunnissa käsitellään:

- Mitä tekoälyagenttikehykset ovat ja mitä ne mahdollistavat kehittäjille?
- Kuinka tiimit voivat käyttää näitä nopeaan prototypointiin, iterointiin ja agenttiensa kyvykkyyksien parantamiseen?
- Mitkä ovat Microsoftin luomien kehysten ja työkalujen (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ja <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>) erot?
- Voinko integroida nykyiset Azure-ekosysteemini työkalut suoraan vai tarvitsenko erillisiä ratkaisuja?
- Mikä on Microsoft Foundry Agent Service ja miten se auttaa minua?
- Mitkä Microsoftin agenttityypit sopivat tarpeisiisi ja miten Microsoft Copilot -alusta (esikatselu) muuttaa suoritusaikaa?

## Oppimistavoitteet

Tämän oppitunnin tavoitteena on auttaa sinua ymmärtämään:

- Tekoälyagenttikehysten rooli tekoälykehityksessä.
- Kuinka hyödyntää tekoälyagenttikehyksiä älykkäiden agenttien rakentamiseen.
- Tärkeimmät tekoälyagenttikehysten mahdollistamat kyvykkyydet.
- Erot Microsoft Agent Frameworkin ja Microsoft Foundry Agent Servicen välillä.
- Kuinka valita Microsoftin agenttityypit sen perusteella, kuka hallinnoi orkestrointia ja suoritusaikaa, sekä erottaa agenttityypin Microsoft Copilot -alustasta (esikatselu).

## Mitä ovat tekoälyagenttikehykset ja mitä ne mahdollistavat kehittäjille?

Perinteiset tekoälykehykset auttavat sinua integroimaan tekoälyn sovelluksiisi ja parantamaan näitä sovelluksia seuraavilla tavoilla:

- **Personalisointi**: Tekoäly analysoi käyttäjän käyttäytymistä ja mieltymyksiä tarjoten personoituja suosituksia, sisältöä ja kokemuksia.
Esimerkki: Netflixin kaltaiset suoratoistopalvelut käyttävät tekoälyä ehdottamaan elokuvia ja sarjoja katseluhistorian perusteella, lisäten käyttäjien sitoutumista ja tyytyväisyyttä.
- **Automaatio ja tehokkuus**: Tekoäly automatisoi toistuvia tehtäviä, virtaviivaistaa työnkulkuja ja parantaa operatiivista tehokkuutta.
Esimerkki: Asiakaspalvelusovellukset käyttävät tekoälypohjaisia chatbotteja yleisten kyselyiden käsittelyyn, lyhentäen vastausaikoja ja vapauttaen ihmiskollegoita monimutkaisempiin tehtäviin.
- **Parannettu käyttökokemus**: Tekoäly parantaa kokonaiskäyttökokemusta tarjoamalla älykkäitä ominaisuuksia, kuten puheentunnistuksen, luonnollisen kielen käsittelyn ja ennakoivan tekstin.
Esimerkki: Virtuaaliassistentit kuten Siri ja Google Assistant käyttävät tekoälyä ymmärtämään ja vastaamaan äänikomentoihin, helpottaen käyttäjien laitteiden kanssa vuorovaikutusta.

### Kuulostaa hienolta, mutta miksi tarvitsemme tekoälyagenttikehystä?

Tekoälyagenttikehykset edustavat enemmän kuin pelkkiä tekoälykehyksiä. Niiden avulla voidaan luoda älykkäitä agenteja, jotka voivat olla vuorovaikutuksessa käyttäjien, muiden agenttien ja ympäristön kanssa saavuttaakseen tiettyjä tavoitteita. Nämä agentit voivat osoittaa autonomista käyttäytymistä, tehdä päätöksiä ja sopeutua muuttuviin olosuhteisiin. Tarkastellaan joitain tekoälyagenttikehysten mahdollistamia keskeisiä kyvykkyyksiä:

- **Agenttien yhteistyö ja koordinointi**: Mahdollistaa useiden tekoälyagenttien luomisen, jotka voivat työskennellä yhdessä, kommunikoida ja koordinoida ratkaistakseen monimutkaisia tehtäviä.
- **Tehtävien automaatio ja hallinta**: Tarjoaa mekanismeja monivaiheisten työnkulkujen automatisointiin, tehtävien delegointiin ja dynaamiseen tehtävien hallintaan agenttien kesken.
- **Kontekstuaalinen ymmärrys ja sopeutuminen**: Varustaa agentit kyvyllä ymmärtää konteksti, sopeutua muuttuviin ympäristöihin ja tehdä päätöksiä reaaliaikaisen tiedon perusteella.

Yhteenvetona agentit antavat sinun tehdä enemmän, nostaa automaation uudelle tasolle ja luoda älykkäämpiä järjestelmiä, jotka voivat sopeutua ja oppia ympäristöstään.

## Kuinka nopeasti prototyypittää, iterroida ja parantaa agentin kyvykkyyksiä?

Tämä ala kehittyy nopeasti, mutta useimmissa tekoälyagenttikehyksissä on joitakin yhteisiä piirteitä, jotka auttavat sinua prototyypittämään ja iteratiivisesti kehittämään agentin kyvykkyyksiä, nimittäin moduulikomponentit, yhteistyövälineet ja reaaliaikainen oppiminen. Tutustutaan näihin:

- **Käytä modulaarisia komponentteja**: Tekoäly-SDK:t tarjoavat valmiita komponentteja, kuten tekoäly- ja muistiliittimiä, funktiokutsuja luonnollisella kielellä tai koodiplugineilla, kehotusmalleja ja muuta.
- **Hyödynnä yhteistyövälineitä**: Suunnittele agenteille erityisiä rooleja ja tehtäviä, jotta ne voivat testata ja parantaa yhteistyön työnkulkuja.
- **Opiskele reaaliajassa**: Toteuta palautesilmukoita, joissa agentit oppivat vuorovaikutuksista ja säätävät käyttäytymistään dynaamisesti.

### Käytä modulaarisia komponentteja

SDK:t kuten Microsoft Agent Framework tarjoavat valmiita komponentteja, kuten tekoälyliittimiä, työkalumäärittelyjä ja agenttien hallintaa.

**Kuinka tiimit voivat käyttää näitä**: Tiimit voivat nopeasti yhdistellä näitä komponentteja toimivan prototyypin luomiseksi ilman alusta aloittamista, mikä mahdollistaa nopean kokeilun ja iteroinnin.

**Miten se toimii käytännössä**: Voit käyttää valmista parseria tietojen erotteluun käyttäjän syötteestä, muistimoduulia tietojen tallentamiseen ja hakemiseen sekä kehotingeneraattoria käyttäjän kanssa vuorovaikutukseen, kaikki ilman että sinun tarvitsee rakentaa näitä komponentteja alusta alkaen.

**Esimerkkikoodi**. Tarkastellaan esimerkkiä siitä, kuinka voit käyttää Microsoft Agent Frameworkia yhdessä `FoundryChatClient` kanssa, jotta malli vastaa käyttäjän syötteeseen työkalukutsun avulla:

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

Tässä esimerkissä näet, kuinka voit hyödyntää valmista parseria poimiaksesi avaintiedot käyttäjän syötteestä, kuten lennon lähtöpaikan, määränpään ja päivämäärän varauspyynnössä. Tämä modulaarinen lähestymistapa antaa sinun keskittyä korkeamman tason logiikkaan.

### Hyödynnä yhteistyövälineitä

Kehykset kuten Microsoft Agent Framework helpottavat useiden agenttien luomista, jotka voivat työskennellä yhdessä.

**Kuinka tiimit voivat käyttää näitä**: Tiimit voivat suunnitella agenteille erityisiä rooleja ja tehtäviä, mahdollistamalla yhteistyön työnkulkujen testaamisen ja parantamisen sekä kokonaisjärjestelmän tehokkuuden kasvattamisen.

**Miten se toimii käytännössä**: Voit luoda agenttitiimin, jossa jokaisella agentilla on erikoistunut tehtävä, kuten tietojen haku, analyysi tai päätöksenteko. Nämä agentit voivat kommunikoida ja jakaa tietoa saavuttaakseen yhteisen tavoitteen, kuten vastaamaan käyttäjän tiedusteluun tai suorittamaan tehtävän.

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

Edellisessä koodissa näet, kuinka voit luoda tehtävän, joka sisältää useiden agenttien yhteistoimintaa tiedon analysoimiseksi. Jokainen agentti suorittaa erityisen toiminnon, ja tehtävä toteutetaan koordinoimalla agenttien toimintaa halutun lopputuloksen saavuttamiseksi. Luomalla erityyppisiä agentteja voit parantaa tehtävien tehokkuutta ja suorituskykyä.

### Opiskele reaaliajassa

Kehittyneet kehykset tarjoavat kyvykkyyksiä reaaliaikaiseen kontekstin ymmärtämiseen ja sopeutumiseen.

**Kuinka tiimit voivat käyttää näitä**: Tiimit voivat toteuttaa palautesilmukoita, joissa agentit oppivat vuorovaikutuksista ja säätävät käyttäytymistään dynaamisesti, mikä johtaa kyvykkyyksien jatkuvaan parantamiseen ja hiomiseen.

**Miten se toimii käytännössä**: Agentit voivat analysoida käyttäjäpalautetta, ympäristötietoja ja tehtävien tuloksia päivittääkseen tietopohjaansa, säätääkseen päätöksentekoalgoritmejaan ja parantaakseen suorituskykyään ajan myötä. Tämä iteratiivinen oppimisprosessi mahdollistaa agenttien sopeutumisen muuttuviin olosuhteisiin ja käyttäjäpreferensseihin, parantaen järjestelmän kokonaistehokkuutta.

## Mitä eroja Microsoft Agent Frameworkilla ja Microsoft Foundry Agent Servicellä on?

Näitä lähestymistapoja voi vertailla monin tavoin, mutta tarkastellaan joitakin keskeisiä eroja suunnittelun, kyvykkyyksien ja kohdekäyttötapausten osalta:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework tarjoaa kevyen SDK:n tekoälyagenttien rakentamiseen `FoundryChatClient` avulla. Se mahdollistaa agenttien luomisen, jotka hyödyntävät Azure OpenAI -malleja sisäänrakennetulla työkalukutsulla, keskustelun hallinnalla ja yritystason turvallisuudella Azure-tunnistautumisen kautta.

**Käyttötapaukset**: Tuotantovalmiiden tekoälyagenttien rakentaminen, joihin kuuluu työkalujen käyttö, monivaiheiset työnkulut ja yritysintegraatiot.

Tässä muutamia Microsoft Agent Frameworkin keskeisiä käsitteitä:

- **Agentit**. Agentti luodaan `FoundryChatClient` avulla ja konfiguroidaan nimellä, ohjeilla ja työkaluilla. Agentti voi:
  - **Käsitellä käyttäjän viestejä** ja tuottaa vastauksia Azure OpenAI -mallien avulla.
  - **Kutsua työkaluja** automaattisesti keskustelukontekstin perusteella.
  - **Ylläpitää keskustelun tilaa** useiden vuorovaikutusten ajan.

  Tässä on koodipätkä, joka näyttää agentin luomisen:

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

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Työkalut**. Kehys tukee työkalujen määrittelyä Python-funktioina, joita agentti voi kutsua automaattisesti. Työkalut rekisteröidään agentin luomisen yhteydessä:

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

- **Moniagenttikoordinointi**. Voit luoda useita agentteja eri erikoisaloilla ja koordinoida heidän työtään:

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

- **Azure Identity -integraatio**. Kehys käyttää `AzureCliCredential` (tai `DefaultAzureCredential`) turvalliseen, avaimettomaan tunnistautumiseen, mikä poistaa API-avainten hallinnan tarpeen.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (entinen Azure AI Agent Service) on hallittu alusta agenttien rakentamiseen, käyttöönottoon ja skaalaamiseen. Se tukee prompt-agentteja, puhekäyttöisiä prompt-agentteja ja isännöityjä agentteja, ja tarjoaa Microsoft Foundryn tukemat mallit ja työkalut.

Foundry tarjoaa tunnistautumisen, skaalautuvuuden ja näkyvyyden. Valintasi agenttityypin osalta määrittää, hallitseeko Foundry orkestrointia tai suoritetaanko oma agenttikoodisi.

Tämä kurssi käyttää Microsoft Agent Frameworkia yhdessä Foundry Agent Service V2:n kanssa. Ota kehyskoodisi käyttöön isännöitynä agenttina, kun haluat Foundry-hallinnoidun hostingin.

Esikatselutila riippuu kyvykkyydestä. Microsoft Copilot -alusta (esikatselu) on valinnainen suoritusaika, ei koko palvelun tila.

Alla olevat SDK-esimerkit ja säie-/suorituskonseptit kuvaavat vanhempaa Agent Service -sovellusliittymää, eivät tämän kurssin V2 Responses API -pinoa. Käytä linkitettyä [nykyistä prompt-agenttien dokumentaatiota](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) tuon mallin kanssa. Vanhempi esimerkki luo agentin käyttäjän määrittelemällä työkalulla:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Keskeiset käsitteet

Microsoft Foundry Agent Servicellä on seuraavat keskeiset käsitteet:

- **Agentti**. Microsoft Foundry Agent Service integroituu Microsoft Foundryn kanssa. Microsoft Foundryn sisällä tekoälyagentti toimii "älykkäänä" mikropalveluna, jota voidaan käyttää kysymyksiin vastaamiseen (RAG), toimien suorittamiseen tai työnkulkujen täydelliseen automatisointiin. Tämä saavutetaan yhdistämällä generatiivisen tekoälyn mallin voima työkaluihin, jotka mahdollistavat yhteyden ja vuorovaikutuksen todellisten tietolähteiden kanssa. Tässä esimerkki agentista:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Tässä esimerkissä agentti luodaan mallilla `gpt-5-mini`, nimellä `my-agent` ja ohjeilla `You are helpful agent`. Agentilla on työkalut ja resurssit koodin tulkkaustehtävien suorittamiseen.

- **Säie ja viestit**. Säie on toinen tärkeä käsite. Se edustaa keskustelua tai vuorovaikutusta agentin ja käyttäjän välillä. Säikeitä voidaan käyttää seuramaan keskustelun etenemistä, tallentamaan kontekstitietoa ja hallitsemaan vuorovaikutuksen tilaa. Tässä esimerkki säikeestä:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    Edellisessä koodissa säie luodaan. Tämän jälkeen säikeeseen lähetetään viesti. Kutsumalla `create_and_process_run` pyydetään agenttia tekemään työtä säikeellä. Lopuksi viestit haetaan ja kirjataan agentin vastauksen tarkastelemiseksi. Viestit osoittavat keskustelun etenemisen käyttäjän ja agentin välillä. On myös tärkeää ymmärtää, että viestit voivat olla eri tyyppejä, kuten tekstiä, kuvaa tai tiedostoa, eli agentin työ on tuottanut esimerkiksi kuvan tai tekstivasteen. Kehittäjänä voit sitten käyttää tätä tietoa vastauksen jatkokäsittelyyn tai esittämiseen käyttäjälle.

- **Integroituu Microsoft Agent Frameworkiin**. Microsoft Foundry Agent Service toimii saumattomasti Microsoft Agent Frameworkin kanssa, mikä tarkoittaa, että voit rakentaa agentteja käyttäen `FoundryChatClient` ja ottaa ne käyttöön Agent Servicen kautta tuotantotilanteissa.

**Käyttötapaukset**: Microsoft Foundry Agent Service on suunniteltu yrityssovelluksiin, jotka vaativat turvallista, skaalautuvaa ja joustavaa tekoälyagenttien käyttöönottoa.

## Mitkä ovat erot näiden lähestymistapojen välillä?
 
Vaikka ne vaikuttavat päällekkäisiltä, on olemassa muutamia keskeisiä eroja suunnittelun, kyvykkyyksien ja kohdekäyttötapausten osalta:
 
- **Microsoft Agent Framework (MAF)**: On tuotantovalmis SDK tekoälyagenttien rakentamiseen. Se tarjoaa sujuvan API:n agenttien luomiseen työkalukutsulla, keskustelun hallinnalla ja Azure-tunnistautumisen integraatiolla.
- **Microsoft Foundry Agent Service**: On alusta ja käyttöönottopalvelu Microsoft Foundryssa agentteja varten. Se tarjoaa sisäisen yhteyden palveluihin kuten Azure OpenAI, Azure AI Search, Bing Search ja koodinajon.
 
Et ole vielä varma, kumpi valita?

### Käyttötapaukset
 
Katsotaan, voimmeko auttaa sinua tutkimalla joitakin yleisiä käyttötapauksia:
 
> K: Rakennan tuotantokelpoisia tekoälyagenttisovelluksia ja haluan päästä nopeasti alkuun
>

>V: Microsoft Agent Framework on erinomainen valinta. Se tarjoaa yksinkertaisen, Python-tyyppisen API:n `FoundryChatClient` kautta, jonka avulla voit määritellä agentit työkaluineen ja ohjeineen vain muutamalla koodirivillä.

>K: Tarvitsen yritystason käyttöönoton Azure-integraatioilla, kuten haun ja koodin suorituksen kanssa
>
> V: Microsoft Foundry Agent Service sopii parhaiten. Se on alusta, joka tarjoaa sisäänrakennettuja kyvykkyyksiä useille malleille, Azure AI Searchille, Bing Searchille ja Azure Functionsille. Sen avulla voit helposti rakentaa agenttisi Foundry-portaalissa ja ottaa ne käyttöön laajassa mittakaavassa.
 
> K: Olen edelleen epävarma, anna minulle vain yksi vaihtoehto
>
> V: Aloita Microsoft Agent Frameworkilla agenttien rakentamiseksi ja käytä sitten Microsoft Foundry Agent Servicea, kun haluat ottaa ne käyttöön tuotannossa ja skaalata niitä. Tämä tapa antaa sinun iteroida agenttilogiikkaa nopeasti, mutta selkeän polun yrityskäyttöön.
 
Tiivistetään keskeiset erot taulukkoon:

| Kehys | Keskitys | Keskeiset käsitteet | Käyttötapaukset |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Virtaviivainen agenttien SDK työkalukutsujen kanssa | Agentit, työkalut, Azure Identity | AI-agenttien rakentaminen, työkalujen käyttö, monivaiheiset työnkulut |
| Microsoft Foundry Agent Service | Joustavat mallit, yritystason turvallisuus, Koodin generointi, Työkalukutsut | Moduulisuus, yhteistyö, prosessien orkestrointi | Turvallinen, skaalautuva ja joustava AI-agenttien käyttöönotto |

## Microsoft-agenttityypit yhdellä silmäyksellä

Microsoft luokittelee agentit alustan mukaan, joten sama sana voi tarkoittaa eri vaihtoehtoja. Aloita yhdellä kysymyksellä: **kuka omistaa orkestroinnin ja ajon — Microsoft vai sinä?** Orkestrointi tarkoittaa päätösten tekemistä seuraavasta askeleesta: kutsutaanko malli, käytetäänkö työkalua vai delegoidaanko työ. Ajonaikainen ympäristö toteuttaa nämä vaiheet.

Pidä tämä kysymys erillään käyttäytymispohjaisista agenttityypeistä Oppitunnissa 01. Tavoitepohjainen matkustavien assistentti voi hyödyntää useita eri Microsoft-alustoja. Tässä valitset, miten rakennat ja suoritat sen, et muuttaen sen tavoitetta. Päätä ensin, kuinka suuren osan agentin suorituksesta haluat omistaa, sitten vertaile alusta-vaihtoehtoja.

### Microsoft 365 Copilot

Jos käyttäjäsi työskentelevät Microsoft 365 Copilotissa, valitse Copilotin oman moottorin laajentaminen tai agentin yhdistäminen omalla moottorilla. Molemmat lähestymistavat asettavat agentin sinne, missä ihmiset työskentelevät; tärkeä ero on siinä, kuka ohjaa sen malleja ja orkestrointia.

| Tyyppi | Mikä se on | Kuka sitä käyttää | Rakenna käyttäen |
| --- | --- | --- | --- |
| Deklaratiivinen agentti | Lisää ohjeesi, tietosi ja toimintasi Copilotin orkestroijaan ja malleihin. Perii Microsoft 365:n turvallisuus-, vaatimustenmukaisuus- ja Responsible AI -vaatimukset. | Microsoft ylläpitää moottoria Microsoft 365:ssa. Ei ylimääräistä agentin isännöintiä. | Agent Builder tai Copilot Studio; Work IQ Dev Tools on nykyinen suositus koodin ammattilaisille. |
| Mukautettu moottori-agentti | Anna mallien, orkestroinnin, tiedon ja taitojen valinta monimutkaisille, autonomisille tai agenttien välisille tilanteille. | Valitsemasi moottori toimii Copilotin sisäänrakennetun orkestroinnin ulkopuolella. Mukautetut ratkaisut vaativat isännöinnin Microsoft 365:n ulkopuolella; Copilot Studio tarjoaa hallitun vaihtoehdon. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Älä valitse pelkästään sovelluksen perusteella, jossa agentti näkyy. Teams- tai Outlook-kokemus ei automaattisesti tarkoita deklaratiivista agenttia. Jos tarvitset omat mallit ja orkestroinnin kyseisen kokemuksen taustalle, harkitse mukautettua moottori-agenttia. Mukautetulla moottorilla olet myös vastuussa ratkaisusi turvallisuus-, vaatimustenmukaisuus- ja Responsible AI -vaatimusten täyttämisestä.

### Microsoft Foundry Agent Service

Azurella Foundry Agent Service tarjoaa samankaltaisen valinnan konfiguraation ja koodin välillä. Valitse ohjeagentti, kun ohjeet, malli ja työkalut kuvaavat tarpeesi. Valitse isännöity agentti, kun sovelluksesi tarvitsee toimittaa kehys ja orkestroinnin.

| Tyyppi | Mikä se on | Kuka sitä käyttää | Valitse, kun |
| --- | --- | --- | --- |
| Ohjeagentti | Versionhallittu konfiguraatio mallista, ohjeista ja työkaluista, kutsutaan Responses API:n kautta. | Foundry ylläpitää orkestroinnin ja ajon. | Haluat nopeimman polun ilman orkestrointikoodin käyttöönottoa. |
| Äänipohjainen ohjeagentti | Reaaliaikainen äänipohjainen agentti, joka on yhdistetty Voice Liven kautta. | Foundry hoitaa äänen orkestroinnin. | Tarvitset puhekäyttöiset vuorovaikutukset ilman ääniorkestroinnin isännöintiä. |
| Isännöity agentti | Oma koodisi ja kehys, kuten Microsoft Agent Framework tai LangGraph, joka ajetaan kontissa. | Omistat agentin logiikan; Foundry tarjoaa päätepisteen, identiteetin, skaalaamisen ja seurannan. | Tarvitset oman kehyksen, tilan, välikerrokset tai moni-agenttien orkestroinnin. Tämä on kurssin Agent Framework -koodin käyttöönottopolku. |

Foundryn kutsuminen ei edellytä tallennettua agenttia. Kutsu Responses API:ta suoraan, jos sovelluksesi tarjoaa mallin, ohjeet ja työkalut jokaisessa pyynnössä. Pidä tämä vaihtoehto erillään tallennetusta ohjeagentista: agentin määritelmä asuu sovelluksessasi, ei versionhallittuna Foundry-agenttina.

> [!NOTE]
> Foundryn deklaratiiviset työnkulut (esikatselu) poistuvat käytöstä 1. joulukuuta 2026. Käytä koodipohjaista orkestrointia Microsoft Agent Frameworkin kanssa sen sijaan. Tämä poistaminen ei vaikuta koodipohjaiseen orkestrointiin isännöidyissä agenteissa. Katso [työnkulun siirtymäohjeet](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — ajonaikainen ympäristö, ei uusi agenttityyppi

Harness on moottori mallin ympärillä, joka suorittaa agentin silmukan. **Microsoft Copilot harness (esikatselu)** päättää seuraavan askeleen ajonaikana, kutsuu työkaluja, soveltaa taitoja, käsittelee tiedostoja hiekkalaatikossa ja delegoi tehtäviä alagentille. Microsoft ylläpitää silmukkaa ja hiekkalaatikkoa; sinä toimitat tiedot, taidot ja työkalut.

**Foundryssä (julkinen esikatselu)**, joka julkistettiin 28. lokakuuta 2026, harness on valinnainen ajoympäristö ohjeagenteille. Resurssisi pysyy ohjeagenttina, ja kutsut sitä silti Responses API:n kautta. Tämä ajoympäristön valinta ei muunna agenttiasi isännöidyksi agentiksi.

Se lisää sisäänrakennetut tiedostojärjestelmän, shellin, web-hakutoiminnot ja alagenttityökalut MCP:n tukemien työkalujen ja uudelleenkäytettävien taitojen kanssa, jotka on pakattu kansioiksi käyttäen `SKILL.md`. Jokainen keskustelu saa oman eristetyn työtilan. Yhdistä tämä ajatus [kontekstiinsinöörin oppituntiin 12](../12-context-engineering/README.md): taidot antavat agentille uudelleenkäytettäviä proseduureja ja tukevan kontekstin työhön.

**Copilot Studiossa (esikatselu)**, harness on vaihtoehto vakiomalliin nähden. Kuvaile agenttia luonnollisella kielellä sen sijaan, että kirjoittaisit eksplisiittisiä keskustelun aiheita. Taidot korvaavat ohjetyökalut, koukut korvaavat aiheet, ja koodin tulkki on sisäänrakennettu. Muisti (esikatselu) lisää kontekstia aiemmista vuorovaikutuksista; tutustu [Oppituntiin 13](../13-agent-memory/README.md) muistikonsepteihin. Näiden agenttien rakentaminen, testaaminen, arviointi ja käyttö voivat kuluttaa Copilot-krediittejä käytön mukaan laskutettuna.

Tarkista esikatselualueet ennen valintaa. Foundryssä valitse harness vain agentin luonnin yhteydessä; et voi vaihtaa olemassa olevaa agenttia, ja oman mallin tuomista ei tueta. Copilot Studiossa valinta tehdään myös luonnin yhteydessä, mutta nykyinen dokumentaatio tukee harness-voimakkaan agentin luomista standardiharness-agentista; paluuta ei tueta. Älä oleta, että molemmilla alustoilla on identtiset siirtymävaihtoehdot. Microsoft ei suosittele Foundry harness -esikatselua tuotantokuormille.

### Kumpi minun pitäisi valita?

> K: Agenttini toimii Teamsissa tai Outlookissa, ja haluan Microsoftin hallitsevan kaiken.
>
> V: Valitse deklaratiivinen agentti, joka käyttää Microsoft 365 Copilotin moottoria.

> K: Haluan nopeimman säännellyn agentin Azuren kautta.
>
> V: Aloita Foundryn ohjeagentilla.

> K: Ohjeagenttini tarvitsee monivaiheista tiedostojen, työkalujen ja taitojen käsittelyä, ja esikatselu on sopiva.
>
> V: Harkitse ohjeagenttia Microsoft Copilot harnessilla (esikatselu).

> K: Tarvitsen oman kehyksen, tilan, välikerrokset tai moni-agenttien orkestroinnin.
>
> V: Valitse Foundryn isännöity agentti.

> K: Tarvitsen omat mallit ja orkestroinnin, mutta käyttäjät kohtaavat agentin Microsoft 365 Copilotissa.
>
> V: Valitse mukautettu moottori-agentti.

Nyrkkisääntö: **Haluatko Microsoftin hallitsevan "aivoja"? Valitse deklaratiivinen tai ohjeagentti. Tarvitsetko omistajuuden "aivoihin"? Valitse mukautettu moottori- tai isännöity agentti.** Tässä "aivot" tarkoittaa orkestrointia, ei pelkästään mallin valintaa.

### Tietovisa

**1. Onko Microsoft Copilot harness uusi agenttityyppi?**

<details>
<summary>Vastaus</summary>

Ei. Se on ajonaikainen valinta; Foundryn ohjeagentti pysyy ohjeagenttina.
</details>

**2. Mikä Foundry-agenttityyppi ottaa käyttöön Microsoft Agent Framework -koodin?**

<details>
<summary>Vastaus</summary>

Isännöity agentti.
</details>

**3. Mikä Microsoft 365-agenttityyppi käyttää Copilotin omaa orkestroijaa?**

<details>
<summary>Vastaus</summary>

Deklaratiivinen agentti.
</details>

## Voinko integroida olemassa olevat Azure-ekosysteemityökaluni suoraan vai tarvitsenko erillisiä ratkaisuja?

Vastaus on kyllä, voit integroida olemassa olevat Azure-ekosysteemityökalut suoraan erityisesti Microsoft Foundry Agent Servicen kanssa, sillä se on rakennettu toimimaan saumattomasti muiden Azure-palveluiden kanssa. Voisit esimerkiksi integroida Bingin, Azure AI Searchin ja Azure Functionit. Lisäksi on syvä integraatio Microsoft Foundryn kanssa.

Microsoft Agent Framework integroituu myös Azure-palveluiden kanssa `FoundryChatClient` ja Azure Identityn kautta, jolloin voit kutsua Azure-palveluita suoraan agenttityökaluistasi.

## Esimerkkikoodeja

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Onko sinulla lisää kysymyksiä AI-agenttikehyksistä?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tavataksesi muita oppijoita, osallistuaksesi toimistoaikoihin ja saadaksesi vastauksia AI-agenttikysymyksiisi.

## Viitteet

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework - yleiskatsaus</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Vertaa Microsoft 365 Copilotin deklaratiivisia ja mukautettuja moottori-agentteja</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Servicen yleiskatsaus</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Ohjeagentit Microsoft Foundryssä</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Käytä Microsoft Copilot harnessia ohjeagenttien kanssa (esikatselu)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Microsoft Copilot harness - Foundryn julkistus (28. lokakuuta 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness Copilot Studiossa (esikatselu)</a>

## Edellinen oppitunti

[Johdanto AI-agentteihin ja agenttikäyttötapauksiin](../01-intro-to-ai-agents/README.md)

## Seuraava oppitunti

[Agenttisuunnittelumallien ymmärtäminen](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->