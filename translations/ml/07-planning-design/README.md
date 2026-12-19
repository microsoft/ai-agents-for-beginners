[![പ്ലാനിംഗ് ഡിസൈൻ പാറ്റേൺ](../../../translated_images/ml/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(ഈ പാഠത്തിന്റെ വീഡിയോ കാണാൻ മുകളിലെ ചിത്രത്തിൽ ക്ലിക്കുചെയ്യുക)_

# പ്ലാനിംഗ് ഡിസൈൻ

## ആമുഖം

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നത്

* വ്യക്തമായ ഒരു മൊത്തത്തിലുള്ള ലക്ഷ്യം നിർവചിച്ച് സങ്കീർണ്ണമായ ഒരു പ്രവർത്തനത്തെ കൈകാര്യം ചെയ്യാനാകുന്ന ചെറിയ പ്രവർത്തനങ്ങളായി വിഭജിക്കൽ.
* കൂടുതൽ വിശ്വസനീയവും യന്ത്രങ്ങൾക്ക് വായിക്കാനാകുന്നതുമായ പ്രതികരണങ്ങൾക്കായി ഘടനാപരമായ ഔട്ട്പുട്ട് പ്രയോജനപ്പെടുത്തൽ.
* ചലനാത്മകമായ പ്രവർത്തനങ്ങളും പ്രതീക്ഷിക്കാത്ത ഇൻപുട്ടുകളും കൈകാര്യം ചെയ്യാൻ ഇവന്റ്-ഡ്രൈവൻ സമീപനം പ്രയോഗിക്കൽ.

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയാൽ, നിങ്ങൾക്ക് താഴെപ്പറയുന്നവയെക്കുറിച്ച് ധാരണയുണ്ടാകും:

* ഒരു AI ഏജന്റിനായി മൊത്തത്തിലുള്ള ലക്ഷ്യം തിരിച്ചറിയുകയും നിശ്ചയിക്കുകയും ചെയ്യുക; എന്താണ് നേടേണ്ടതെന്ന് അതിന് വ്യക്തമായി അറിയുന്നുവെന്ന് ഉറപ്പാക്കുക.
* സങ്കീർണ്ണമായ ഒരു പ്രവർത്തനത്തെ കൈകാര്യം ചെയ്യാനാകുന്ന ഉപപ്രവർത്തനങ്ങളായി വിഭജിച്ച് അവയെ യുക്തിസഹമായ ക്രമത്തിൽ ക്രമീകരിക്കുക.
* ഏജന്റുകൾക്ക് അനുയോജ്യമായ ഉപകരണങ്ങൾ നൽകുക (ഉദാ., തിരയൽ ഉപകരണങ്ങൾ അല്ലെങ്കിൽ ഡാറ്റാ അനലിറ്റിക്സ് ഉപകരണങ്ങൾ), അവ എപ്പോൾ, എങ്ങനെ ഉപയോഗിക്കണമെന്ന് തീരുമാനിക്കുകയും ഉണ്ടാകുന്ന അപ്രതീക്ഷിത സാഹചര്യങ്ങൾ കൈകാര്യം ചെയ്യുകയും ചെയ്യുക.
* ഉപപ്രവർത്തനങ്ങളുടെ ഫലങ്ങൾ വിലയിരുത്തുക, പ്രകടനം അളക്കുക, അന്തിമ ഔട്ട്പുട്ട് മെച്ചപ്പെടുത്താൻ പ്രവർത്തനങ്ങളിൽ ആവർത്തിച്ച് മാറ്റം വരുത്തുക.

## മൊത്തത്തിലുള്ള ലക്ഷ്യം നിർവചിക്കുകയും ഒരു പ്രവർത്തനം വിഭജിക്കുകയും ചെയ്യൽ

![ലക്ഷ്യങ്ങളും പ്രവർത്തനങ്ങളും നിർവചിക്കൽ](../../../translated_images/ml/defining-goals-tasks.d70439e19e37c47a.webp)

യഥാർത്ഥ ലോകത്തിലെ മിക്ക പ്രവർത്തനങ്ങളും ഒരൊറ്റ ഘട്ടത്തിൽ പൂർത്തിയാക്കാൻ കഴിയാത്തവിധം സങ്കീർണ്ണമാണ്. ആസൂത്രണത്തിനും പ്രവർത്തനങ്ങൾക്കും വഴികാട്ടാൻ ഒരു AI ഏജന്റിന് സംക്ഷിപ്തമായ ഒരു ലക്ഷ്യം ആവശ്യമാണ്. ഉദാഹരണത്തിന്, ഈ ലക്ഷ്യം പരിഗണിക്കുക:

    "Generate a 3-day travel itinerary."

പ്രസ്താവിക്കാൻ ഇത് ലളിതമാണെങ്കിലും, ഇനിയും കൂടുതൽ വ്യക്തത വരുത്തേണ്ടതുണ്ട്. ലക്ഷ്യം കൂടുതൽ വ്യക്തമാകുമ്പോൾ, ഏജന്റിനും (അതുമായി സഹകരിക്കുന്ന ഏതൊരു മനുഷ്യനും) ശരിയായ ഫലം നേടുന്നതിൽ കൂടുതൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കാനാകും; ഉദാഹരണത്തിന്, വിമാന ഓപ്ഷനുകൾ, ഹോട്ടൽ ശുപാർശകൾ, പ്രവർത്തന നിർദേശങ്ങൾ എന്നിവ ഉൾപ്പെടുന്ന സമഗ്രമായ ഒരു യാത്രാപദ്ധതി തയ്യാറാക്കുക.

### പ്രവർത്തന വിഭജനം

വലിയതോ സങ്കീർണ്ണമോ ആയ പ്രവർത്തനങ്ങളെ ചെറിയതും ലക്ഷ്യകേന്ദ്രീകൃതവുമായ ഉപപ്രവർത്തനങ്ങളായി വിഭജിക്കുമ്പോൾ അവ കൂടുതൽ എളുപ്പത്തിൽ കൈകാര്യം ചെയ്യാനാകും.
യാത്രാപദ്ധതിയുടെ ഉദാഹരണത്തിൽ, ലക്ഷ്യത്തെ ഇങ്ങനെ ഉപപ്രവർത്തനങ്ങളായി വിഭജിക്കാം:

* വിമാന ടിക്കറ്റ് ബുക്കിങ്
* ഹോട്ടൽ ബുക്കിങ്
* കാർ വാടകയ്ക്ക് എടുക്കൽ
* വ്യക്തിഗതമാക്കൽ

ഓരോ ഉപപ്രവർത്തനവും അതിനായി പ്രത്യേകം നിയോഗിച്ച ഏജന്റുകൾക്കോ പ്രക്രിയകൾക്കോ കൈകാര്യം ചെയ്യാം. ഒരു ഏജന്റ് മികച്ച വിമാനനിരക്കുകൾ തിരയുന്നതിൽ വൈദഗ്ധ്യം നേടിയിരിക്കാം, മറ്റൊന്ന് ഹോട്ടൽ ബുക്കിങ്ങിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കാം, എന്നിങ്ങനെ. തുടർന്ന്, ഏകോപിപ്പിക്കുന്ന അല്ലെങ്കിൽ “ഡൗൺസ്ട്രീം” ഏജന്റിന് ഈ ഫലങ്ങൾ ഒരുമിപ്പിച്ച് അന്തിമ ഉപയോക്താവിനായി ഒരു ഏകീകൃത യാത്രാപദ്ധതി തയ്യാറാക്കാനാകും.

ഈ മോഡുലാർ സമീപനം ഘട്ടംഘട്ടമായുള്ള മെച്ചപ്പെടുത്തലുകളും സാധ്യമാക്കുന്നു. ഉദാഹരണത്തിന്, ഭക്ഷണ ശുപാർശകൾക്കോ പ്രാദേശിക പ്രവർത്തന നിർദേശങ്ങൾക്കോ വേണ്ടി പ്രത്യേക ഏജന്റുകളെ ചേർക്കുകയും കാലക്രമേണ യാത്രാപദ്ധതി മെച്ചപ്പെടുത്തുകയും ചെയ്യാം.

### ഘടനാപരമായ ഔട്ട്പുട്ട്

വലിയ ഭാഷാ മോഡലുകൾ (LLMs) ഘടനാപരമായ ഔട്ട്പുട്ട് സൃഷ്ടിക്കാനാകും (ഉദാ., JSON) ഇത് ഡൗൺസ്ട്രീം ഏജന്റുകൾക്കോ സേവനങ്ങൾക്കോ പാഴ്സ് ചെയ്യാനും പ്രോസസ്സ് ചെയ്യാനും എളുപ്പമാണ്. പ്ലാനിംഗ് ഔട്ട്പുട്ട് ലഭിച്ചശേഷം ഈ പ്രവർത്തനങ്ങൾ നടപ്പിലാക്കാനാകുന്ന മൾട്ടി-ഏജന്റ് സാഹചര്യത്തിൽ ഇത് പ്രത്യേകിച്ചും പ്രയോജനകരമാണ്.

ഒരു ലക്ഷ്യത്തെ ഉപപ്രവർത്തനങ്ങളായി വിഭജിച്ച് ഘടനാപരമായ പ്ലാൻ സൃഷ്ടിക്കുന്ന ലളിതമായ പ്ലാനിംഗ് ഏജന്റിനെ താഴെക്കൊടുത്തിരിക്കുന്ന Python കോഡ് കാണിക്കുന്നു:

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

### മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷനോടുകൂടിയ പ്ലാനിംഗ് ഏജന്റ്

ഈ ഉദാഹരണത്തിൽ, ഒരു Semantic Router Agent ഉപയോക്താവിന്റെ അഭ്യർത്ഥന സ്വീകരിക്കുന്നു (ഉദാ., “എന്റെ യാത്രയ്ക്കായി ഒരു ഹോട്ടൽ പ്ലാൻ വേണം.”).

തുടർന്ന് പ്ലാനർ:

* ഹോട്ടൽ പ്ലാൻ സ്വീകരിക്കുന്നു: പ്ലാനർ ഉപയോക്താവിന്റെ സന്ദേശം സ്വീകരിച്ച്, ഒരു സിസ്റ്റം പ്രോംപ്റ്റിന്റെ അടിസ്ഥാനത്തിൽ (ലഭ്യമായ ഏജന്റുകളുടെ വിശദാംശങ്ങൾ ഉൾപ്പെടെ)ഘടനാപരമായ ഒരു യാത്രാപ്ലാൻ സൃഷ്ടിക്കുന്നു.
* ഏജന്റുകളെയും അവയുടെ ഉപകരണങ്ങളെയും പട്ടികപ്പെടുത്തുന്നു: ഏജന്റ് രജിസ്ട്രിയിൽ ഏജന്റുകളുടെ പട്ടികയുണ്ട് (ഉദാ., വിമാനങ്ങൾ, ഹോട്ടലുകൾ, കാർ വാടക, പ്രവർത്തനങ്ങൾ എന്നിവയ്ക്കുള്ളവ) അവർ നൽകുന്ന ഫംഗ്ഷനുകളോ ഉപകരണങ്ങളോ സഹിതം.
* പ്ലാൻ ബന്ധപ്പെട്ട ഏജന്റുകൾക്ക് കൈമാറുന്നു: ഉപപ്രവർത്തനങ്ങളുടെ എണ്ണത്തെ ആശ്രയിച്ച്, പ്ലാനർ സന്ദേശം നേരിട്ട് ഒരു പ്രത്യേക ഏജന്റിന് അയയ്ക്കുന്നു (ഒറ്റ പ്രവർത്തനമുള്ള സാഹചര്യങ്ങളിൽ) അല്ലെങ്കിൽ മൾട്ടി-ഏജന്റ് സഹകരണത്തിനായി ഒരു ഗ്രൂപ്പ് ചാറ്റ് മാനേജർ മുഖേന ഏകോപിപ്പിക്കുന്നു.
* ഫലം സംഗ്രഹിക്കുന്നു: ഒടുവിൽ, വ്യക്തതയ്ക്കായി പ്ലാനർ സൃഷ്ടിച്ച പ്ലാൻ സംഗ്രഹിക്കുന്നു.
താഴെക്കൊടുത്തിരിക്കുന്ന Python കോഡ് ഉദാഹരണം ഈ ഘട്ടങ്ങൾ കാണിക്കുന്നു:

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

മുമ്പത്തെ കോഡിന്റെ ഔട്ട്പുട്ടാണ് താഴെ കാണുന്നത്; തുടർന്ന് ഈ ഘടനാപരമായ ഔട്ട്പുട്ട് ഉപയോഗിച്ച് `assigned_agent` യാത്രാപ്ലാൻ അന്തിമ ഉപയോക്താവിന് കൈമാറാനും സംഗ്രഹിക്കാനും കഴിയും.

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

പൂർത്തിയാക്കുക [Foundry നോട്ട്ബുക്ക് സജ്ജീകരണം](../00-course-setup/README.md#verify-your-setup), തുടർന്ന് പ്രവർത്തിപ്പിക്കുക [പ്ലാനിംഗ് നോട്ട്ബുക്ക്](./code_samples/07-python-agent-framework.ipynb). ഇതിലെ ബുക്കിങ് ഉപകരണങ്ങൾ സിമുലേറ്റ് ചെയ്തവയാണ്; യാത്രാ സേവനങ്ങളുടെ ക്രെഡൻഷ്യലുകൾ ആവശ്യമില്ല.

### ആവർത്തനാത്മകമായ പ്ലാനിംഗ്

ചില പ്രവർത്തനങ്ങൾക്ക് മുന്നോട്ടും പിന്നോട്ടുമുള്ള ഇടപെടലോ വീണ്ടും ആസൂത്രണം ചെയ്യലോ ആവശ്യമാണ്; ഒരു ഉപപ്രവർത്തനത്തിന്റെ ഫലം അടുത്തതിനെ സ്വാധീനിക്കും. ഉദാഹരണത്തിന്, വിമാനങ്ങൾ ബുക്ക് ചെയ്യുന്നതിനിടെ അപ്രതീക്ഷിതമായ ഡാറ്റാ ഫോർമാറ്റ് ഏജന്റ് കണ്ടെത്തിയാൽ, ഹോട്ടൽ ബുക്കിങ്ങിലേക്ക് കടക്കുന്നതിനുമുമ്പ് അതിന് തന്ത്രം മാറ്റേണ്ടിവന്നേക്കാം.

കൂടാതെ, ഉപയോക്തൃ പ്രതികരണം (ഉദാ., നേരത്തെയുള്ള വിമാനം വേണമെന്ന് ഒരു മനുഷ്യൻ തീരുമാനിക്കുന്നത്) ഭാഗികമായ പുനഃആസൂത്രണത്തിന് കാരണമാകാം. ഈ ചലനാത്മകവും ആവർത്തനാത്മകവുമായ സമീപനം, അന്തിമ പരിഹാരം യഥാർത്ഥ ലോകത്തിലെ നിയന്ത്രണങ്ങൾക്കും മാറിക്കൊണ്ടിരിക്കുന്ന ഉപയോക്തൃ മുൻഗണനകൾക്കും അനുസൃതമാണെന്ന് ഉറപ്പാക്കുന്നു.

ഉദാ., സാമ്പിൾ കോഡ്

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

കൂടുതൽ സമഗ്രമായ പ്ലാനിംഗിനായി Magnetic One പരിശോധിക്കുക <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ബ്ലോഗ് പോസ്റ്റ്</a> സങ്കീർണ്ണമായ പ്രവർത്തനങ്ങൾ പരിഹരിക്കുന്നതിന്.

## സംഗ്രഹം

ലഭ്യമായ നിർവചിത ഏജന്റുകളെ ചലനാത്മകമായി തിരഞ്ഞെടുക്കാനാകുന്ന ഒരു പ്ലാനർ എങ്ങനെ സൃഷ്ടിക്കാമെന്നതിന്റെ ഉദാഹരണം ഈ ലേഖനത്തിൽ നമ്മൾ പരിശോധിച്ചു. പ്ലാനറിന്റെ ഔട്ട്പുട്ട് പ്രവർത്തനങ്ങളെ വിഭജിച്ച് അവ നടപ്പിലാക്കാനായി ഏജന്റുകളെ നിയോഗിക്കുന്നു. ഈ ഏജന്റുകൾക്ക് ആവശ്യമായ ഫംഗ്ഷനുകളിലേക്ക് ആക്സസ് ഉണ്ടെന്ന് കരുതുന്നു/പ്രവർത്തനം നിർവഹിക്കാൻ ആവശ്യമായ ഉപകരണങ്ങളിലേക്ക്. ഏജന്റുകൾക്കു പുറമേ, കൂടുതൽ ഇഷ്ടാനുസൃതമാക്കുന്നതിനായി reflection, summarizer, round robin chat തുടങ്ങിയ മറ്റ് പാറ്റേണുകളും ഉൾപ്പെടുത്താം.

## കൂടുതൽ വിഭവങ്ങൾ

Magentic One - സങ്കീർണ്ണമായ പ്രവർത്തനങ്ങൾ പരിഹരിക്കുന്നതിനുള്ള ഒരു ജനറലിസ്റ്റ് മൾട്ടി-ഏജന്റ് സിസ്റ്റം; വെല്ലുവിളി നിറഞ്ഞ ഒന്നിലധികം ഏജന്റിക് ബെഞ്ച്മാർക്കുകളിൽ ശ്രദ്ധേയമായ ഫലങ്ങൾ കൈവരിച്ചിട്ടുണ്ട്. റഫറൻസ്: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. ഈ ഇംപ്ലിമെന്റേഷനിൽ, ഓർക്കസ്ട്രേറ്റർ പ്രവർത്തനത്തിന് പ്രത്യേകമായ പ്ലാനുകൾ സൃഷ്ടിക്കുകയും ലഭ്യമായ ഏജന്റുകൾക്ക് ഈ പ്രവർത്തനങ്ങൾ ഏൽപ്പിക്കുകയും ചെയ്യുന്നു. പ്ലാനിംഗിനുപുറമേ, പ്രവർത്തനത്തിന്റെ പുരോഗതി നിരീക്ഷിക്കാനും ആവശ്യാനുസരണം വീണ്ടും പ്ലാൻ ചെയ്യാനും ഓർക്കസ്ട്രേറ്റർ ഒരു ട്രാക്കിങ് സംവിധാനവും ഉപയോഗിക്കുന്നു.

### പ്ലാനിംഗ് ഡിസൈൻ പാറ്റേണിനെക്കുറിച്ച് കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ?

ചേരുക [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) മറ്റ് പഠിതാക്കളുമായി പരിചയപ്പെടാനും, ഓഫീസ് അവറിൽ പങ്കെടുക്കാനും, നിങ്ങളുടെ AI ഏജന്റുകളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നേടാനും.

## മുൻ പാഠം

[വിശ്വസനീയമായ AI ഏജന്റുകൾ നിർമ്മിക്കൽ](../06-building-trustworthy-agents/README.md)

## അടുത്ത പാഠം

[മൾട്ടി-ഏജന്റ് ഡിസൈൻ പാറ്റേൺ](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->