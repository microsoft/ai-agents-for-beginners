[![Suunnittelumalli](../../../translated_images/fi/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Napsauta yllä olevaa kuvaa nähdäksesi tämän oppitunnin videon)_

# Suunnittelu

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

* Selkeän yleistavoitteen määrittely ja monimutkaisen tehtävän jakaminen hallittaviin osatehtäviin.
* Jäsennellyn tulosteen hyödyntäminen luotettavampien ja koneellisesti luettavien vastausten saamiseksi.
* Tapahtumalähtöisen lähestymistavan soveltaminen dynaamisten tehtävien ja odottamattomien syötteiden käsittelyyn.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi ymmärrät seuraavat asiat:

* Määrittää ja asettaa tekoälyagentille yleistavoitteen varmistaen, että se tietää selkeästi, mitä pitää saavuttaa.
* Jakaa monimutkaisen tehtävän hallittaviin osatehtäviin ja järjestää ne loogiseen järjestykseen.
* Varustaa agentit sopivilla työkaluilla (esim. hakutyökaluilla tai data-analytiikkatyökaluilla), päättää milloin ja miten niitä käytetään sekä käsitellä esiin tulevia odottamattomia tilanteita.
* Arvioida osatehtävien tuloksia, mitata suorituskykyä ja kehittää toimintaa iteratiivisesti lopputuloksen parantamiseksi.

## Yleistavoitteen määrittely ja tehtävän pilkkominen

![Tavoitteiden ja tehtävien määrittely](../../../translated_images/fi/defining-goals-tasks.d70439e19e37c47a.webp)

Useimmat tosielämän tehtävät ovat liian monimutkaisia ratkaistaviksi yhdellä kertaa. Tekoälyagentti tarvitsee ytimekkään tavoitteen, joka ohjaa sen suunnittelua ja toimintaa. Tarkastellaan esimerkiksi seuraavaa tavoitetta:

    "Generate a 3-day travel itinerary."

Vaikka tavoite on helppo esittää, sitä on silti täsmennettävä. Mitä selkeämpi tavoite on, sitä paremmin agentti (ja mahdolliset ihmisyhteistyökumppanit) voivat keskittyä oikean lopputuloksen saavuttamiseen, esimerkiksi kattavan matkasuunnitelman laatimiseen, joka sisältää lentovaihtoehtoja, hotellisuosituksia ja ehdotuksia aktiviteeteiksi.

### Tehtävän pilkkominen

Suuret tai monimutkaiset tehtävät muuttuvat helpommin hallittaviksi, kun ne jaetaan pienempiin, tavoitteellisiin osatehtäviin.
Matkasuunnitelmaesimerkin tavoitteen voisi jakaa seuraaviin osatehtäviin:

* Lentojen varaaminen
* Hotellin varaaminen
* Auton vuokraaminen
* Henkilökohtaistaminen

Jokainen osatehtävä voidaan sitten antaa erikoistuneiden agenttien tai prosessien hoidettavaksi. Yksi agentti voi erikoistua parhaiden lentotarjousten etsimiseen, toinen keskittyä hotellivarauksiin ja niin edelleen. Koordinoiva eli ”jatkokäsittelyä tekevä” agentti voi sitten koota nämä tulokset yhdeksi yhtenäiseksi matkasuunnitelmaksi loppukäyttäjälle.

Tämä modulaarinen lähestymistapa mahdollistaa myös asteittaiset parannukset. Voit esimerkiksi lisätä erikoistuneita agentteja ruokasuosituksia tai paikallisia aktiviteettiehdotuksia varten ja kehittää matkasuunnitelmaa ajan myötä.

### Jäsennelty tuloste

Suuret kielimallit (LLM:t) voivat tuottaa jäsenneltyä tulostetta (esim. JSON), jota jatkokäsittelyä tekevien agenttien tai palveluiden on helpompi jäsentää ja käsitellä. Tämä on erityisen hyödyllistä moniagenttisessa ympäristössä, jossa voimme toteuttaa nämä tehtävät suunnittelutulosteen saatuamme.

Seuraava Python-koodiesimerkki näyttää yksinkertaisen suunnitteluagentin, joka jakaa tavoitteen osatehtäviin ja luo jäsennellyn suunnitelman:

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

### Suunnitteluagentti moniagenttisella orkestroinnilla

Tässä esimerkissä semanttinen reititinagentti vastaanottaa käyttäjän pyynnön (esim. ”Tarvitsen matkalleni hotellisuunnitelman.”).

Suunnittelija tekee sitten seuraavaa:

* Vastaanottaa hotellisuunnitelmaa koskevan pyynnön: Suunnittelija ottaa käyttäjän viestin ja luo jäsennellyn matkasuunnitelman järjestelmäkehotteen (joka sisältää käytettävissä olevien agenttien tiedot) perusteella.
* Luettelee agentit ja niiden työkalut: Agenttirekisterissä on luettelo agenteista (esim. lentoja, hotelleja, autonvuokrausta ja aktiviteetteja varten) sekä niiden tarjoamista funktioista tai työkaluista.
* Reitittää suunnitelman vastaaville agenteille: Osatehtävien määrästä riippuen suunnittelija joko lähettää viestin suoraan erikoistuneelle agentille (yhden tehtävän tilanteissa) tai koordinoi toimintaa ryhmäkeskustelun hallinnan avulla moniagenttista yhteistyötä varten.
* Tiivistää lopputuloksen: Lopuksi suunnittelija tiivistää luodun suunnitelman selkeyden vuoksi.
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

Edellinen koodi tuottaa seuraavan tulosteen. Voit sitten käyttää tätä jäsenneltyä tulostetta reitittääksesi sen kohteeseen `assigned_agent` ja tiivistääksesi matkasuunnitelman loppukäyttäjälle.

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

Suorita [Foundry-muistikirjan määritys](../00-course-setup/README.md#verify-your-setup) ja käynnistä sitten [suunnittelumuistikirja](./code_samples/07-python-agent-framework.ipynb). Sen varaustyökalut ovat simuloituja; matkapalvelun tunnistetietoja ei tarvita.

### Iteratiivinen suunnittelu

Jotkin tehtävät vaativat vuorovaikutusta tai suunnitelman uudelleentarkastelua, jolloin yhden osatehtävän tulos vaikuttaa seuraavaan. Jos agentti esimerkiksi havaitsee lentojen varaamisen yhteydessä odottamattoman tietomuodon, sen on ehkä mukautettava strategiaansa ennen hotellivarausten käsittelyä.

Lisäksi käyttäjän palaute (esim. se, että ihminen päättää suosivansa aikaisempaa lentoa) voi käynnistää suunnitelman osittaisen uudelleentarkastelun. Tämä dynaaminen ja iteratiivinen lähestymistapa varmistaa, että lopullinen ratkaisu vastaa tosielämän rajoitteita ja muuttuvia käyttäjämieltymyksiä.

esim. koodiesimerkki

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

Kattavampaa suunnittelua varten tutustu Magnetic Onea käsittelevään <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">blogikirjoitukseen</a>, jossa käsitellään monimutkaisten tehtävien ratkaisemista.

## Yhteenveto

Tässä artikkelissa tarkastelimme esimerkkiä suunnittelijasta, joka voi valita määritellyistä käytettävissä olevista agenteista dynaamisesti. Suunnittelijan tuloste pilkkoo tehtävät ja määrittää agentit niiden suorittamista varten. Oletuksena on, että agenteilla on käytössään tehtävän suorittamiseen tarvittavat funktiot/työkalut. Agenttien lisäksi voit sisällyttää muita malleja, kuten reflektointia, tiivistäjää ja vuorotteluun perustuvaa keskustelua, mukauttaaksesi ratkaisua edelleen.

## Lisäresurssit

Magentic One – yleiskäyttöinen moniagenttijärjestelmä monimutkaisten tehtävien ratkaisemiseen, joka on saavuttanut vaikuttavia tuloksia useissa vaativissa agenttijärjestelmien vertailutesteissä. Viite: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Tässä toteutuksessa orkestroija luo tehtäväkohtaisia suunnitelmia ja delegoi tehtävät käytettävissä oleville agenteille. Suunnittelun lisäksi orkestroija käyttää myös seurantamekanismia tehtävän etenemisen tarkkailuun ja suunnitelman uudelleentarkasteluun tarpeen mukaan.

### Lisää kysyttävää suunnittelumallista?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D), jossa voit tavata muita oppijoita, osallistua vastaanottoaikoihin ja saada vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Edellinen oppitunti

[Luotettavien tekoälyagenttien rakentaminen](../06-building-trustworthy-agents/README.md)

## Seuraava oppitunti

[Moniagenttinen suunnittelumalli](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->