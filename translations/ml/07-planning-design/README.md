[![പ്ലാനിങ് ഡിസൈൻ പാറ്റേൺ](../../../translated_images/ml/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(ഈ പാഠത്തിന്റെ വീഡിയോ കാണാൻ മുകളിലെ ചിത്രത്തിൽ ക്ലിക്ക് ചെയ്യുക)_

# പ്ലാനിങ് ഡിസൈൻ

## ആമുഖം

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നവ:

* വ്യക്തമായ ഒരു മൊത്തത്തിലുള്ള ലക്ഷ്യം നിർവചിക്കുകയും സങ്കീർണ്ണമായ ഒരു ദൗത്യത്തെ കൈകാര്യം ചെയ്യാവുന്ന ദൗത്യങ്ങളായി വിഭജിക്കുകയും ചെയ്യുക.
* കൂടുതൽ വിശ്വസനീയവും മെഷീന് വായിക്കാവുന്നതുമായ പ്രതികരണങ്ങൾക്കായി ഘടനാപരമായ ഔട്ട്പുട്ട് പ്രയോജനപ്പെടുത്തുക.
* ചലനാത്മകമായ ദൗത്യങ്ങളും പ്രതീക്ഷിക്കാത്ത ഇൻപുട്ടുകളും കൈകാര്യം ചെയ്യാൻ ഇവന്റ്-അധിഷ്ഠിത സമീപനം പ്രയോഗിക്കുക.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങൾക്ക് താഴെപ്പറയുന്നവയെക്കുറിച്ച് അറിവുണ്ടാകും:

* ഒരു AI ഏജന്റിനായി മൊത്തത്തിലുള്ള ലക്ഷ്യം തിരിച്ചറിയുകയും സജ്ജമാക്കുകയും ചെയ്യുക, കൈവരിക്കേണ്ടത് എന്താണെന്ന് അതിന് വ്യക്തമായി അറിയുന്നുവെന്ന് ഉറപ്പാക്കുക.
* സങ്കീർണ്ണമായ ഒരു ദൗത്യത്തെ കൈകാര്യം ചെയ്യാവുന്ന ഉപദൗത്യങ്ങളായി വിഭജിക്കുകയും അവയെ യുക്തിസഹമായ ക്രമത്തിൽ ക്രമീകരിക്കുകയും ചെയ്യുക.
* ഏജന്റുകൾക്ക് അനുയോജ്യമായ ഉപകരണങ്ങൾ (ഉദാ., തിരയൽ ഉപകരണങ്ങൾ അല്ലെങ്കിൽ ഡാറ്റാ അനലിറ്റിക്സ് ഉപകരണങ്ങൾ) നൽകുക, അവ എപ്പോൾ, എങ്ങനെ ഉപയോഗിക്കണമെന്ന് തീരുമാനിക്കുക, ഉണ്ടാകുന്ന അപ്രതീക്ഷിത സാഹചര്യങ്ങൾ കൈകാര്യം ചെയ്യുക.
* ഉപദൗത്യങ്ങളുടെ ഫലങ്ങൾ വിലയിരുത്തുക, പ്രകടനം അളക്കുക, അന്തിമ ഔട്ട്പുട്ട് മെച്ചപ്പെടുത്താൻ പ്രവർത്തനങ്ങൾ ആവർത്തിച്ച് പരിഷ്കരിക്കുക.

## മൊത്തത്തിലുള്ള ലക്ഷ്യം നിർവചിക്കുകയും ഒരു ദൗത്യം വിഭജിക്കുകയും ചെയ്യുക

![ലക്ഷ്യങ്ങളും ദൗത്യങ്ങളും നിർവചിക്കൽ](../../../translated_images/ml/defining-goals-tasks.d70439e19e37c47a.webp)

യഥാർത്ഥ ലോകത്തിലെ മിക്ക ദൗത്യങ്ങളും ഒറ്റ ഘട്ടത്തിൽ പൂർത്തിയാക്കാൻ കഴിയാത്തത്ര സങ്കീർണ്ണമാണ്. ആസൂത്രണത്തിനും പ്രവർത്തനങ്ങൾക്കും വഴികാട്ടാൻ ഒരു AI ഏജന്റിന് സംക്ഷിപ്തമായ ഒരു ലക്ഷ്യം ആവശ്യമാണ്. ഉദാഹരണത്തിന്, ഈ ലക്ഷ്യം പരിഗണിക്കുക:

    "Generate a 3-day travel itinerary."

ലക്ഷ്യം പറയാൻ ലളിതമാണെങ്കിലും, അതിന് ഇനിയും വ്യക്തത വരുത്തേണ്ടതുണ്ട്. ലക്ഷ്യം എത്രത്തോളം വ്യക്തമാകുന്നുവോ, ശരിയായ ഫലം കൈവരിക്കുന്നതിൽ ഏജന്റിനും (അതുമായി സഹകരിക്കുന്ന മനുഷ്യർക്കും) അത്രത്തോളം ശ്രദ്ധ കേന്ദ്രീകരിക്കാനാകും. ഉദാഹരണത്തിന്, വിമാനയാത്രാ ഓപ്ഷനുകൾ, ഹോട്ടൽ നിർദേശങ്ങൾ, പ്രവർത്തന നിർദേശങ്ങൾ എന്നിവ ഉൾക്കൊള്ളുന്ന സമഗ്രമായൊരു യാത്രാവിവരണം തയ്യാറാക്കുക.

### ദൗത്യവിഭജനം

വലിയതോ സങ്കീർണ്ണമോ ആയ ദൗത്യങ്ങൾ, ചെറിയ ലക്ഷ്യാധിഷ്ഠിത ഉപദൗത്യങ്ങളായി വിഭജിക്കുമ്പോൾ കൂടുതൽ എളുപ്പത്തിൽ കൈകാര്യം ചെയ്യാനാകും.
യാത്രാവിവരണത്തിന്റെ ഉദാഹരണത്തിൽ, ലക്ഷ്യത്തെ ഇങ്ങനെ വിഭജിക്കാം:

* വിമാനടിക്കറ്റ് ബുക്കിങ്
* ഹോട്ടൽ ബുക്കിങ്
* കാർ വാടകയ്‌ക്കെടുക്കൽ
* വ്യക്തിഗതമാക്കൽ

ഓരോ ഉപദൗത്യവും പ്രത്യേക ഏജന്റുകൾക്കോ പ്രക്രിയകൾക്കോ നൽകി കൈകാര്യം ചെയ്യാം. ഒരു ഏജന്റ് മികച്ച വിമാനനിരക്കുകൾ തിരയുന്നതിൽ വിദഗ്ധനായിരിക്കാം, മറ്റൊന്ന് ഹോട്ടൽ ബുക്കിങ്ങുകളിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കാം, അങ്ങനെ തുടരാം. തുടർന്ന്, ഏകോപിപ്പിക്കുന്ന അല്ലെങ്കിൽ “ഡൗൺസ്ട്രീം” ഏജന്റിന് ഈ ഫലങ്ങളെല്ലാം സമാഹരിച്ച് അന്തിമ ഉപയോക്താവിനായി ഒരൊറ്റ സമഗ്രമായ യാത്രാവിവരണമാക്കാം.

ഈ മോഡുലാർ സമീപനം ക്രമേണ മെച്ചപ്പെടുത്തലുകൾ നടത്താനും അനുവദിക്കുന്നു. ഉദാഹരണത്തിന്, ഭക്ഷണ നിർദേശങ്ങൾക്കോ പ്രാദേശിക പ്രവർത്തന നിർദേശങ്ങൾക്കോ പ്രത്യേക ഏജന്റുകളെ ചേർക്കുകയും കാലക്രമേണ യാത്രാവിവരണം മെച്ചപ്പെടുത്തുകയും ചെയ്യാം.

### ഘടനാപരമായ ഔട്ട്പുട്ട്

വലിയ ഭാഷാ മോഡലുകൾക്ക് (LLM-കൾ) ഘടനാപരമായ ഔട്ട്പുട്ട് (ഉദാ., JSON) സൃഷ്ടിക്കാനാകും. ഇത് ഡൗൺസ്ട്രീം ഏജന്റുകൾക്കോ സേവനങ്ങൾക്കോ പാഴ്സ് ചെയ്യാനും പ്രോസസ്സ് ചെയ്യാനും എളുപ്പമാണ്. പ്ലാനിങ് ഔട്ട്പുട്ട് ലഭിച്ചുകഴിഞ്ഞാൽ ഈ ദൗത്യങ്ങൾ പ്രവർത്തനക്ഷമമാക്കാൻ കഴിയുന്ന മൾട്ടി-ഏജന്റ് സാഹചര്യത്തിൽ ഇത് പ്രത്യേകിച്ചും പ്രയോജനകരമാണ്.

ഒരു ലക്ഷ്യത്തെ ഉപദൗത്യങ്ങളായി വിഭജിച്ച് ഘടനാപരമായ പ്ലാൻ സൃഷ്ടിക്കുന്ന ലളിതമായ പ്ലാനിങ് ഏജന്റിനെ താഴെയുള്ള Python കോഡ് കാണിക്കുന്നു:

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

### മൾട്ടി-ഏജന്റ് ഓർക്കസ്‌ട്രേഷനോടുകൂടിയ പ്ലാനിങ് ഏജന്റ്

ഈ ഉദാഹരണത്തിൽ, ഒരു സെമാന്റിക് റൂട്ടർ ഏജന്റിന് ഉപയോക്താവിന്റെ അഭ്യർത്ഥന ലഭിക്കുന്നു (ഉദാ., "എന്റെ യാത്രയ്ക്കായി ഒരു ഹോട്ടൽ പ്ലാൻ വേണം.").

തുടർന്ന് പ്ലാനർ:

* ഹോട്ടൽ പ്ലാൻ സ്വീകരിക്കുന്നു: പ്ലാനർ ഉപയോക്താവിന്റെ സന്ദേശം സ്വീകരിച്ച്, സിസ്റ്റം പ്രോംപ്റ്റിന്റെ (ലഭ്യമായ ഏജന്റുകളുടെ വിശദാംശങ്ങൾ ഉൾപ്പെടെ) അടിസ്ഥാനത്തിൽ ഘടനാപരമായ ഒരു യാത്രാ പ്ലാൻ സൃഷ്ടിക്കുന്നു.
* ഏജന്റുകളെയും അവയുടെ ഉപകരണങ്ങളെയും പട്ടികപ്പെടുത്തുന്നു: ഏജന്റ് രജിസ്ട്രിയിൽ വിമാനയാത്ര, ഹോട്ടൽ, കാർ വാടകയ്‌ക്കെടുക്കൽ, പ്രവർത്തനങ്ങൾ എന്നിവയ്ക്കുള്ള ഏജന്റുകളുടെ പട്ടികയും അവ നൽകുന്ന ഫംഗ്‌ഷനുകളോ ഉപകരണങ്ങളോ ഉൾപ്പെടുന്നു.
* പ്ലാൻ ബന്ധപ്പെട്ട ഏജന്റുകളിലേക്ക് റൂട്ട് ചെയ്യുന്നു: ഉപദൗത്യങ്ങളുടെ എണ്ണമനുസരിച്ച്, പ്ലാനർ ഒന്നിലധികം ഏജന്റുകളുടെ സഹകരണത്തിനായി സന്ദേശം നേരിട്ട് ഒരു പ്രത്യേക ഏജന്റിന് (ഒറ്റ-ദൗത്യ സാഹചര്യങ്ങളിൽ) അയയ്ക്കുകയോ ഗ്രൂപ്പ് ചാറ്റ് മാനേജർ വഴി ഏകോപിപ്പിക്കുകയോ ചെയ്യുന്നു.
* ഫലം സംഗ്രഹിക്കുന്നു: ഒടുവിൽ, വ്യക്തതയ്ക്കായി പ്ലാനർ സൃഷ്ടിച്ച പ്ലാൻ സംഗ്രഹിക്കുന്നു.
ഈ ഘട്ടങ്ങൾ താഴെയുള്ള Python കോഡ് ഉദാഹരണത്തിൽ കാണിച്ചിരിക്കുന്നു:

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

മുമ്പത്തെ കോഡിന്റെ ഔട്ട്പുട്ട് താഴെ കാണാം. തുടർന്ന് ഈ ഘടനാപരമായ ഔട്ട്പുട്ട് ഉപയോഗിച്ച് `assigned_agent`-ലേക്ക് റൂട്ട് ചെയ്യാനും അന്തിമ ഉപയോക്താവിനായി യാത്രാ പ്ലാൻ സംഗ്രഹിക്കാനും കഴിയും.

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

[Foundry നോട്ട്ബുക്ക് സജ്ജീകരണം](../00-course-setup/README.md#verify-your-setup) പൂർത്തിയാക്കിയ ശേഷം, [പ്ലാനിങ് നോട്ട്ബുക്ക്](./code_samples/07-python-agent-framework.ipynb) പ്രവർത്തിപ്പിക്കുക. അതിലെ ബുക്കിങ് ഉപകരണങ്ങൾ അനുകരണാത്മകമാണ്; യാത്രാ സേവന ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ല.

### ആവർത്തിച്ചുള്ള ആസൂത്രണം

ചില ദൗത്യങ്ങൾക്ക് തിരക്കിട്ടുള്ള ആശയവിനിമയമോ വീണ്ടും ആസൂത്രണം ചെയ്യലോ ആവശ്യമാണ്; അതായത്, ഒരു ഉപദൗത്യത്തിന്റെ ഫലം അടുത്തതിനെ സ്വാധീനിക്കുന്നു. ഉദാഹരണത്തിന്, വിമാനങ്ങൾ ബുക്ക് ചെയ്യുമ്പോൾ അപ്രതീക്ഷിതമായൊരു ഡാറ്റാ ഫോർമാറ്റ് ഏജന്റ് കണ്ടെത്തിയാൽ, ഹോട്ടൽ ബുക്കിങ്ങിലേക്ക് നീങ്ങുന്നതിനു മുമ്പ് അതിന്റെ തന്ത്രം പൊരുത്തപ്പെടുത്തേണ്ടി വന്നേക്കാം.

കൂടാതെ, ഉപയോക്താവിന്റെ പ്രതികരണം (ഉദാ., നേരത്തെയുള്ള വിമാനമാണ് ഇഷ്ടമെന്ന് ഒരാൾ തീരുമാനിക്കുന്നത്) ഭാഗികമായി വീണ്ടും ആസൂത്രണം ചെയ്യാൻ ഇടയാക്കാം. ഈ ചലനാത്മകവും ആവർത്തനാത്മകവുമായ സമീപനം അന്തിമ പരിഹാരം യഥാർത്ഥ ലോകത്തിലെ നിയന്ത്രണങ്ങൾക്കും മാറിക്കൊണ്ടിരിക്കുന്ന ഉപയോക്തൃ മുൻഗണനകൾക്കും അനുയോജ്യമാണെന്ന് ഉറപ്പാക്കുന്നു.

ഉദാ., മാതൃകാ കോഡ്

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

കൂടുതൽ സമഗ്രമായ ആസൂത്രണത്തിനായി, സങ്കീർണ്ണമായ ദൗത്യങ്ങൾ പരിഹരിക്കുന്നതിനെക്കുറിച്ചുള്ള Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ബ്ലോഗ് പോസ്റ്റ്</a> പരിശോധിക്കുക.

## സംഗ്രഹം

നിർവചിച്ചിരിക്കുന്ന ലഭ്യമായ ഏജന്റുകളെ ചലനാത്മകമായി തിരഞ്ഞെടുക്കാൻ കഴിയുന്ന ഒരു പ്ലാനർ സൃഷ്ടിക്കുന്നതെങ്ങനെയെന്നതിന്റെ ഉദാഹരണം ഈ ലേഖനത്തിൽ നമ്മൾ പരിശോധിച്ചു. പ്ലാനറിന്റെ ഔട്ട്പുട്ട് ദൗത്യങ്ങളെ വിഭജിക്കുകയും അവ നിർവഹിക്കാനായി ഏജന്റുകളെ നിയോഗിക്കുകയും ചെയ്യുന്നു. ദൗത്യം നിർവഹിക്കാൻ ആവശ്യമായ ഫംഗ്‌ഷനുകളിലേക്കോ ഉപകരണങ്ങളിലേക്കോ ഏജന്റുകൾക്ക് പ്രവേശനമുണ്ടെന്ന് കരുതുന്നു. ഏജന്റുകൾക്കു പുറമേ, കൂടുതൽ ഇഷ്ടാനുസൃതമാക്കുന്നതിനായി പ്രതിഫലനം, സംഗ്രഹകൻ, റൗണ്ട് റോബിൻ ചാറ്റ് തുടങ്ങിയ മറ്റ് പാറ്റേണുകളും ഉൾപ്പെടുത്താം.

## അധിക വിഭവങ്ങൾ

Magentic One - സങ്കീർണ്ണമായ ദൗത്യങ്ങൾ പരിഹരിക്കുന്നതിനുള്ള ഒരു ജനറലിസ്റ്റ് മൾട്ടി-ഏജന്റ് സിസ്റ്റം. വെല്ലുവിളി നിറഞ്ഞ ഒന്നിലധികം ഏജന്റിക് ബെഞ്ച്മാർക്കുകളിൽ ഇത് ശ്രദ്ധേയമായ ഫലങ്ങൾ കൈവരിച്ചിട്ടുണ്ട്. അവലംബം: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. ഈ നടപ്പാക്കലിൽ ഓർക്കസ്‌ട്രേറ്റർ ദൗത്യത്തിനനുസരിച്ചുള്ള പ്ലാനുകൾ സൃഷ്ടിക്കുകയും ലഭ്യമായ ഏജന്റുകൾക്ക് ഈ ദൗത്യങ്ങൾ ഏൽപ്പിക്കുകയും ചെയ്യുന്നു. ആസൂത്രണത്തിനു പുറമേ, ദൗത്യത്തിന്റെ പുരോഗതി നിരീക്ഷിക്കാനും ആവശ്യമുള്ളപ്പോൾ വീണ്ടും ആസൂത്രണം ചെയ്യാനും ഓർക്കസ്‌ട്രേറ്റർ ഒരു ട്രാക്കിങ് സംവിധാനവും ഉപയോഗിക്കുന്നു.

### പ്ലാനിങ് ഡിസൈൻ പാറ്റേണിനെക്കുറിച്ച് കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ?

മറ്റ് പഠിതാക്കളെ കാണാനും ഓഫീസ് അവേഴ്സിൽ പങ്കെടുക്കാനും നിങ്ങളുടെ AI ഏജന്റുകളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം ലഭിക്കാനും [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)-ൽ ചേരുക.

## മുൻ പാഠം

[വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കൽ](../06-building-trustworthy-agents/README.md)

## അടുത്ത പാഠം

[മൾട്ടി-ഏജന്റ് ഡിസൈൻ പാറ്റേൺ](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->