[![Planavimo projektavimo šablonas](../../../translated_images/lt/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Planavimo projektavimas

## Įvadas

Šioje pamokoje aptarsime

* Aiškaus bendro tikslo apibrėžimą ir sudėtingos užduoties suskaidymą į įveikiamas užduotis.
* Struktūrizuotos išvesties naudojimą, kad atsakymai būtų patikimesni ir nuskaitomi kompiuteriu.
* Įvykiais pagrįsto metodo taikymą dinaminėms užduotims ir netikėtoms įvestims apdoroti.

## Mokymosi tikslai

Baigę šią pamoką, suprasite, kaip:

* Nustatyti bendrą AI agento tikslą ir užtikrinti, kad jis aiškiai žinotų, ką reikia pasiekti.
* Suskaidyti sudėtingą užduotį į įveikiamas smulkesnes užduotis ir išdėstyti jas logiška seka.
* Aprūpinti agentus tinkamais įrankiais (pvz., paieškos arba duomenų analizės įrankiais), nuspręsti, kada ir kaip juos naudoti, ir spręsti iškylančias netikėtas situacijas.
* Įvertinti smulkesnių užduočių rezultatus, pamatuoti našumą ir kartoti veiksmus, kad būtų pagerintas galutinis rezultatas.

## Bendro tikslo apibrėžimas ir užduoties suskaidymas

![Tikslų ir užduočių apibrėžimas](../../../translated_images/lt/defining-goals-tasks.d70439e19e37c47a.webp)

Dauguma realaus pasaulio užduočių yra pernelyg sudėtingos, kad jas būtų galima atlikti vienu žingsniu. AI agentui reikia glausto tikslo, kuris padėtų planuoti ir veikti. Pavyzdžiui, apsvarstykite šį tikslą:

    "Generate a 3-day travel itinerary."

Nors jį paprasta suformuluoti, jį vis tiek reikia patikslinti. Kuo aiškesnis tikslas, tuo geriau agentas (ir visi su juo bendradarbiaujantys žmonės) gali sutelkti dėmesį į tinkamo rezultato siekimą, pavyzdžiui, parengti išsamų kelionės planą su skrydžių pasirinkimais, viešbučių rekomendacijomis ir veiklos pasiūlymais.

### Užduočių skaidymas

Didelės arba sudėtingos užduotys tampa lengviau įveikiamos, kai suskaidomos į mažesnes, tikslo siekiančias užduotis.
Kelionės plano pavyzdyje tikslą būtų galima suskaidyti į:

* Skrydžio užsakymas
* Viešbučio užsakymas
* Automobilio nuoma
* Pritaikymas pagal asmeninius poreikius

Tada kiekvieną smulkesnę užduotį gali atlikti jai skirti agentai arba procesai. Vienas agentas gali specializuotis ieškodamas geriausių skrydžių pasiūlymų, kitas – užsakydamas viešbučius ir t. t. Koordinuojantis arba „žemesnės grandies“ agentas gali sujungti šiuos rezultatus į vientisą kelionės planą galutiniam naudotojui.

Šis modulinis metodas taip pat leidžia palaipsniui tobulinti sprendimą. Pavyzdžiui, galėtumėte pridėti specializuotų agentų, kurie teiktų maisto rekomendacijas arba pasiūlymus dėl vietinių veiklų, ir laikui bėgant tobulinti kelionės planą.

### Struktūrizuota išvestis

Dideli kalbos modeliai (LLM) gali generuoti struktūrizuotą išvestį (pvz., JSON), kurią žemesnės grandies agentams ar paslaugoms lengviau išanalizuoti ir apdoroti. Tai ypač naudinga kelių agentų aplinkoje, kurioje šias užduotis galime vykdyti gavę planavimo išvestį.

Toliau pateiktas Python kodo fragmentas parodo paprastą planavimo agentą, kuris suskaido tikslą į smulkesnes užduotis ir sugeneruoja struktūrizuotą planą:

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

### Planavimo agentas su kelių agentų orkestravimu

Šiame pavyzdyje semantinio maršrutizavimo agentas gauna naudotojo užklausą (pvz., „Man reikia kelionės viešbučių plano.“).

Tada planuotojas:

* Gauna viešbučių planą: planuotojas apdoroja naudotojo pranešimą ir, remdamasis sistemos raginimu (įskaitant informaciją apie galimus agentus), sugeneruoja struktūrizuotą kelionės planą.
* Išvardija agentus ir jų įrankius: agentų registre pateiktas agentų (pvz., skrydžių, viešbučių, automobilių nuomos ir veiklų agentų) sąrašas bei jų siūlomos funkcijos ar įrankiai.
* Nukreipia planą atitinkamiems agentams: atsižvelgdamas į smulkesnių užduočių skaičių, planuotojas arba siunčia pranešimą tiesiogiai specializuotam agentui (kai reikia atlikti vieną užduotį), arba koordinuoja darbą per grupės pokalbių tvarkytuvą, kai bendradarbiauja keli agentai.
* Apibendrina rezultatą: galiausiai planuotojas aiškumo dėlei apibendrina sugeneruotą planą.
Toliau pateiktame Python kodo pavyzdyje pavaizduoti šie veiksmai:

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

Toliau pateikiama ankstesnio kodo išvestis. Tada galite naudoti šią struktūrizuotą išvestį, kad nukreiptumėte ją į `assigned_agent` ir apibendrintumėte kelionės planą galutiniam naudotojui.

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

Atlikite [Foundry bloknoto sąranką](../00-course-setup/README.md#verify-your-setup), tada paleiskite [planavimo bloknotą](./code_samples/07-python-agent-framework.ipynb). Jame naudojami imituojami užsakymo įrankiai; kelionių paslaugų kredencialų nereikia.

### Iteracinis planavimas

Kai kurioms užduotims reikia grįžtamojo ryšio arba pakartotinio planavimo, kai vienos smulkesnės užduoties rezultatas daro įtaką kitai. Pavyzdžiui, jei užsakydamas skrydžius agentas aptinka netikėtą duomenų formatą, prieš pereidamas prie viešbučių užsakymo jam gali tekti pritaikyti savo strategiją.

Be to, naudotojo atsiliepimai (pvz., žmogui nusprendus, kad jis teikia pirmenybę ankstesniam skrydžiui) gali paskatinti iš dalies perplanuoti. Šis dinamiškas, iteracinis metodas užtikrina, kad galutinis sprendimas atitiktų realaus pasaulio apribojimus ir kintančius naudotojo pageidavimus.

pvz., kodo pavyzdys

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

Jei norite išsamesnio planavimo, peržiūrėkite „Magnetic One“ <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">tinklaraščio įrašą</a> apie sudėtingų užduočių sprendimą.

## Santrauka

Šiame straipsnyje aptarėme pavyzdį, kaip sukurti planuotoją, kuris gali dinamiškai pasirinkti apibrėžtus galimus agentus. Planuotojo išvestis suskaido užduotis ir priskiria agentus, kad jos būtų įvykdytos. Daroma prielaida, kad agentai turi prieigą prie užduočiai atlikti reikalingų funkcijų ir įrankių. Be agentų, galite įtraukti ir kitus šablonus, tokius kaip refleksija, apibendrinimas ir ciklinis pokalbis, kad sprendimą galėtumėte dar labiau pritaikyti.

## Papildomi ištekliai

„Magentic One“ – universali kelių agentų sistema, skirta sudėtingoms užduotims spręsti; ji pasiekė įspūdingų rezultatų atliekant kelis sudėtingus agentų veikimo etaloninius bandymus. Nuoroda: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">„Magentic One“</a>. Šiame įgyvendinime orkestratorius sudaro konkrečioms užduotims skirtus planus ir deleguoja šias užduotis galimiems agentams. Be planavimo, orkestratorius taip pat naudoja sekimo mechanizmą užduoties eigai stebėti ir prireikus planą sudaryti iš naujo.

### Turite daugiau klausimų apie planavimo projektavimo šabloną?

Prisijunkite prie [„Microsoft Foundry“ „Discord“](https://discord.com/invite/ATgtXmAS5D), susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose ir gaukite atsakymus į klausimus apie AI agentus.

## Ankstesnė pamoka

[Patikimų AI agentų kūrimas](../06-building-trustworthy-agents/README.md)

## Kita pamoka

[Kelių agentų projektavimo šablonas](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->