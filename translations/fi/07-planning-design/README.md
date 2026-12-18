[![Suunnittelumallin suunnittelu](../../../translated_images/fi/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Suunnittelumallin suunnittelu

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

* Selkeän kokonaistavoitteen määrittäminen ja monimutkaisen tehtävän jakaminen hallittaviksi osatehtäviksi.
* Jäsennellyn tulosteen hyödyntäminen luotettavampien ja koneellisesti luettavien vastausten saamiseksi.
* Tapahtumapohjaisen lähestymistavan soveltaminen dynaamisten tehtävien ja odottamattomien syötteiden käsittelyyn.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi ymmärrät seuraavat asiat:

* Määrität ja asetat tekoälyagentille kokonaistavoitteen, jotta se tietää selkeästi, mitä sen on saavutettava.
* Jaotat monimutkaisen tehtävän hallittaviksi osatehtäviksi ja järjestät ne loogiseen järjestykseen.
* Varustat agentit sopivilla työkaluilla (esimerkiksi hakutyökaluilla tai data-analytiikkatyökaluilla), päätät, milloin ja miten niitä käytetään, ja käsittelet esiin tulevat odottamattomat tilanteet.
* Arvioit osatehtävien tuloksia, mittaat suorituskykyä ja toistat toimia lopputuloksen parantamiseksi.

## Kokonaistavoitteen määrittäminen ja tehtävän jakaminen osiin

![Tavoitteiden ja tehtävien määrittäminen](../../../translated_images/fi/defining-goals-tasks.d70439e19e37c47a.webp)

Useimmat todellisen maailman tehtävät ovat liian monimutkaisia ratkaistavaksi yhdellä kertaa. Tekoälyagentti tarvitsee tiiviin tavoitteen ohjaamaan suunnitteluaan ja toimintaansa. Tarkastellaan esimerkiksi seuraavaa tavoitetta:

    "Generate a 3-day travel itinerary."

Vaikka tavoite on helppo ilmaista, sitä on silti tarkennettava. Mitä selkeämpi tavoite on, sitä paremmin agentti (ja mahdolliset ihmisyhteistyökumppanit) voivat keskittyä oikeanlaisen lopputuloksen saavuttamiseen, kuten kattavan matkasuunnitelman laatimiseen lentovaihtoehtoineen, hotellisuosituksineen ja aktiviteettiehdotuksineen.

### Tehtävän jakaminen osiin

Suuret tai monimutkaiset tehtävät on helpompi hallita, kun ne jaetaan pienempiin, tavoitteellisiin osatehtäviin.
Matkasuunnitelmaesimerkin tavoite voitaisiin jakaa seuraavasti:

* Lentojen varaaminen
* Hotellin varaaminen
* Auton vuokraaminen
* Mukauttaminen käyttäjän mukaan

Kukin osatehtävä voidaan sitten antaa erikoistuneiden agenttien tai prosessien hoidettavaksi. Yksi agentti voi erikoistua parhaiden lentotarjousten etsimiseen, toinen keskittyä hotellivarauksiin ja niin edelleen. Koordinoiva eli ”jatkokäsittelystä” vastaava agentti voi sitten koota tulokset yhdeksi yhtenäiseksi matkasuunnitelmaksi loppukäyttäjälle.

Tämä modulaarinen lähestymistapa mahdollistaa myös vaiheittaiset parannukset. Voit esimerkiksi lisätä erikoistuneita agentteja ruokasuosituksia tai paikallisia aktiviteettiehdotuksia varten ja hioa matkasuunnitelmaa ajan mittaan.

### Jäsennelty tuloste

Suuret kielimallit (LLM:t) voivat tuottaa jäsenneltyä tulostetta (esimerkiksi JSON-muodossa) jota jatkokäsittelyn agenttien tai palveluiden on helpompi jäsentää ja käsitellä. Tämä on erityisen hyödyllistä usean agentin ympäristössä, jossa nämä tehtävät voidaan käynnistää suunnittelutulosteen vastaanottamisen jälkeen.

Seuraava Python-koodikatkelma havainnollistaa yksinkertaista suunnitteluagenttia, joka jakaa tavoitteen osatehtäviksi ja luo jäsennellyn suunnitelman:

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### Suunnitteluagentti usean agentin orkestroinnissa

Tässä esimerkissä Semantic Router Agent vastaanottaa käyttäjän pyynnön (esimerkiksi ”Tarvitsen hotellisuunnitelman matkaani varten.”).

Suunnittelija tekee sitten seuraavaa:

* Vastaanottaa hotellisuunnitelman: Suunnittelija ottaa käyttäjän viestin ja luo järjestelmäkehotteen perusteella (mukaan lukien käytettävissä olevien agenttien tiedot)jäsennellyn matkasuunnitelman.
* Listaa agentit ja niiden työkalut: Agenttirekisterissä on luettelo agenteista (esimerkiksi lentoja, hotelleja, autonvuokrausta ja aktiviteetteja varten) sekä niiden tarjoamista toiminnoista ja työkaluista.
* Reitittää suunnitelman asianmukaisille agenteille: Osatehtävien määrästä riippuen suunnittelija joko lähettää viestin suoraan erikoistuneelle agentille (yhden tehtävän tapauksissa) tai koordinoi toimintaa ryhmäkeskustelun hallinnan avulla usean agentin yhteistyötä varten.
* Tiivistää tuloksen: Lopuksi suunnittelija tiivistää luodun suunnitelman selkeyden vuoksi.
Seuraava Python-koodiesimerkki havainnollistaa näitä vaiheita:

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

Seuraavassa on edellisen koodin tuloste, jonka jälkeen voit käyttää tätä jäsenneltyä tulostetta reitittääksesi sen `assigned_agent` ja tiivistääksesi matkasuunnitelman loppukäyttäjälle.

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

Viimeistele [Foundry-muistikirjan määritys](../00-course-setup/README.md#verify-your-setup), suorita sitten [suunnittelumuistikirja](./code_samples/07-python-agent-framework.ipynb). Varaustyökalut ovat simuloituja, eikä matkailupalveluiden tunnistetietoja tarvita.

### Iteratiivinen suunnittelu

Jotkin tehtävät vaativat vuorovaikutteista etenemistä tai suunnitelman uudelleenarviointia, jossa yhden osatehtävän tulos vaikuttaa seuraavaan. Jos agentti esimerkiksi havaitsee odottamattoman tietomuodon lentoja varatessaan, sen on ehkä mukautettava toimintatapaansa ennen hotellivarausten käsittelyä.

Lisäksi käyttäjän palaute (esimerkiksi ihmisen päätös valita aikaisempi lento) voi käynnistää suunnitelman osittaisen uudelleenarvioinnin. Tämä dynaaminen ja iteratiivinen lähestymistapa varmistaa, että lopullinen ratkaisu vastaa todellisen maailman rajoitteita ja käyttäjän muuttuvia mieltymyksiä.

esimerkkikoodi

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

Kattavampaa suunnittelua varten tutustu Magnetic Oneen <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogikirjoitus</a> monimutkaisten tehtävien ratkaisemisesta.

## Yhteenveto

Tässä artikkelissa tarkastelimme esimerkkiä suunnittelijan luomisesta niin, että se voi valita käytettävissä olevat määritetyt agentit dynaamisesti. Suunnittelijan tuloste jakaa tehtävät osiin ja osoittaa ne agenteille suoritettaviksi. Oletuksena on, että agenteilla on käytettävissään tehtävän suorittamiseen tarvittavat toiminnot/ja työkalut. Agenttien lisäksi voit sisällyttää muita malleja, kuten reflektion, tiivistäjän ja vuorotellen puhumisen sisältävän keskustelun, mukauttaaksesi toimintaa edelleen.

## Lisäresurssit

Magentic One – yleiskäyttöinen moniagenttijärjestelmä monimutkaisten tehtävien ratkaisemiseen, joka on saavuttanut vaikuttavia tuloksia useissa haastavissa agenttijärjestelmien vertailutesteissä. Lähde: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Tässä toteutuksessa orkestroija luo tehtäväkohtaisia suunnitelmia ja delegoi tehtävät käytettävissä oleville agenteille. Suunnittelun lisäksi orkestroija käyttää seurantamekanismia tehtävän edistymisen tarkkailuun ja suunnitelmien uudelleenarviointiin tarpeen mukaan.

### Onko sinulla lisää kysymyksiä suunnittelumallista?

Liity [Microsoft Foundry Discord -palvelimelle](https://discord.com/invite/ATgtXmAS5D) tavataksesi muita oppijoita, osallistuaksesi vastaanottoaikoihin ja saadaksesi vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Edellinen oppitunti

[Luotettavien tekoälyagenttien rakentaminen](../06-building-trustworthy-agents/README.md)

## Seuraava oppitunti

[Moniagenttijärjestelmän suunnittelumalli](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->