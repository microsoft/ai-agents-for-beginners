[![ప్రణాళిక రూపకల్పన నమూనా](../../../translated_images/te/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(ఈ పాఠం వీడియోను చూడటానికి పై చిత్రంపై క్లిక్ చేయండి)_

# ప్రణాళిక రూపకల్పన

## పరిచయం

ఈ పాఠంలో చర్చించేవి

* స్పష్టమైన మొత్తం లక్ష్యాన్ని నిర్వచించి, సంక్లిష్టమైన పనిని నిర్వహించగలిగే పనులుగా విభజించడం.
* మరింత విశ్వసనీయమైన, మెషీన్ చదవగలిగే ప్రతిస్పందనల కోసం నిర్మాణాత్మక అవుట్‌పుట్‌ను ఉపయోగించడం.
* డైనమిక్ పనులు, ఊహించని ఇన్‌పుట్‌లను నిర్వహించడానికి ఈవెంట్-ఆధారిత విధానాన్ని అమలు చేయడం.

## అభ్యాస లక్ష్యాలు

ఈ పాఠాన్ని పూర్తిచేసిన తర్వాత, మీరు వీటిని అర్థం చేసుకుంటారు:

* AI ఏజెంట్‌కు మొత్తం లక్ష్యాన్ని గుర్తించి నిర్దేశించడం, తద్వారా సాధించాల్సినది దానికి స్పష్టంగా తెలుస్తుంది.
* సంక్లిష్టమైన పనిని నిర్వహించగలిగే ఉపపనులుగా విభజించి, వాటిని తార్కిక క్రమంలో అమర్చడం.
* ఏజెంట్‌లకు సరైన సాధనాలను (ఉదా., శోధన సాధనాలు లేదా డేటా విశ్లేషణ సాధనాలు) అందించడం, వాటిని ఎప్పుడు, ఎలా ఉపయోగించాలో నిర్ణయించడం, ఎదురయ్యే ఊహించని పరిస్థితులను నిర్వహించడం.
* ఉపపనుల ఫలితాలను మూల్యాంకనం చేయడం, పనితీరును కొలవడం, తుది అవుట్‌పుట్‌ను మెరుగుపరచడానికి చర్యలను పునరావృతం చేయడం.

## మొత్తం లక్ష్యాన్ని నిర్వచించడం, పనిని విభజించడం

![లక్ష్యాలు, పనులను నిర్వచించడం](../../../translated_images/te/defining-goals-tasks.d70439e19e37c47a.webp)

వాస్తవ ప్రపంచంలోని చాలా పనులు ఒక్క దశలో పూర్తిచేయడానికి చాలా సంక్లిష్టంగా ఉంటాయి. AI ఏజెంట్‌కు తన ప్రణాళిక, చర్యలకు దిశానిర్దేశం చేసే సంక్షిప్త లక్ష్యం అవసరం. ఉదాహరణకు, ఈ లక్ష్యాన్ని పరిగణించండి:

    "Generate a 3-day travel itinerary."

లక్ష్యాన్ని చెప్పడం సులభమే అయినప్పటికీ, దాన్ని ఇంకా మెరుగుపరచాల్సి ఉంటుంది. లక్ష్యం ఎంత స్పష్టంగా ఉంటే, సరైన ఫలితాన్ని సాధించడంపై ఏజెంట్ (మరియు దానితో కలిసి పనిచేసే మానవ సహచరులు) అంత మెరుగ్గా దృష్టి పెట్టగలరు. ఉదాహరణకు, విమాన ఎంపికలు, హోటల్ సిఫార్సులు, కార్యకలాపాల సూచనలతో కూడిన సమగ్ర ప్రయాణ ప్రణాళికను రూపొందించడం.

### పనుల విభజన

పెద్ద లేదా సంక్లిష్టమైన పనులను లక్ష్య-ఆధారిత చిన్న ఉపపనులుగా విభజిస్తే, వాటిని నిర్వహించడం మరింత సులభమవుతుంది.
ప్రయాణ ప్రణాళిక ఉదాహరణ కోసం, లక్ష్యాన్ని ఇలా విభజించవచ్చు:

* విమాన బుకింగ్
* హోటల్ బుకింగ్
* కారు అద్దె
* వ్యక్తిగతీకరణ

ప్రతి ఉపపనిని ప్రత్యేక ఏజెంట్‌లు లేదా ప్రక్రియలు నిర్వహించవచ్చు. ఒక ఏజెంట్ ఉత్తమ విమాన ధరల కోసం శోధించడంలో ప్రత్యేకత కలిగి ఉండవచ్చు, మరొకటి హోటల్ బుకింగ్‌లపై దృష్టి పెట్టవచ్చు, ఇలా కొనసాగుతుంది. ఆ తర్వాత సమన్వయ ఏజెంట్ లేదా “దిగువ స్థాయి” ఏజెంట్ ఈ ఫలితాలను ఒక సమగ్రమైన ప్రయాణ ప్రణాళికగా సంకలనం చేసి తుది వినియోగదారుకు అందించవచ్చు.

ఈ మాడ్యులర్ విధానం దశలవారీ మెరుగుదలలను కూడా అనుమతిస్తుంది. ఉదాహరణకు, ఆహార సిఫార్సులు లేదా స్థానిక కార్యకలాపాల సూచనల కోసం ప్రత్యేక ఏజెంట్‌లను జోడించి, కాలక్రమేణా ప్రయాణ ప్రణాళికను మెరుగుపరచవచ్చు.

### నిర్మాణాత్మక అవుట్‌పుట్

పెద్ద భాషా నమూనాలు (LLMలు) నిర్మాణాత్మక అవుట్‌పుట్‌ను (ఉదా., JSON) రూపొందించగలవు. దిగువ స్థాయి ఏజెంట్‌లు లేదా సేవలు దాన్ని సులభంగా పార్స్ చేసి ప్రాసెస్ చేయగలవు. బహుళ-ఏజెంట్ సందర్భంలో ఇది ప్రత్యేకంగా ఉపయోగకరంగా ఉంటుంది; ఎందుకంటే ప్రణాళిక అవుట్‌పుట్ అందిన తర్వాత ఈ పనులను అమలు చేయవచ్చు.

కింది Python కోడ్ స్నిపెట్, లక్ష్యాన్ని ఉపపనులుగా విభజించి నిర్మాణాత్మక ప్రణాళికను రూపొందించే ఒక సరళమైన ప్రణాళిక ఏజెంట్‌ను చూపిస్తుంది:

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

### బహుళ-ఏజెంట్ ఆర్కెస్ట్రేషన్‌తో కూడిన ప్రణాళిక ఏజెంట్

ఈ ఉదాహరణలో, సెమాంటిక్ రౌటర్ ఏజెంట్ వినియోగదారు అభ్యర్థనను స్వీకరిస్తుంది (ఉదా., "నా ప్రయాణానికి హోటల్ ప్రణాళిక కావాలి.").

ఆ తర్వాత ప్రణాళికకర్త:

* హోటల్ ప్రణాళికను స్వీకరిస్తుంది: ప్రణాళికకర్త వినియోగదారు సందేశాన్ని తీసుకుని, అందుబాటులో ఉన్న ఏజెంట్‌ల వివరాలతో కూడిన సిస్టమ్ ప్రాంప్ట్ ఆధారంగా నిర్మాణాత్మక ప్రయాణ ప్రణాళికను రూపొందిస్తుంది.
* ఏజెంట్‌లు, వాటి సాధనాలను జాబితా చేస్తుంది: ఏజెంట్ రిజిస్ట్రీలో ఏజెంట్‌ల జాబితా (ఉదా., విమానాలు, హోటల్, కారు అద్దె, కార్యకలాపాల కోసం) వాటి ఫంక్షన్‌లు లేదా సాధనాలతో సహా ఉంటుంది.
* ప్రణాళికను సంబంధిత ఏజెంట్‌లకు పంపుతుంది: ఉపపనుల సంఖ్యను బట్టి, ప్రణాళికకర్త సందేశాన్ని నేరుగా ప్రత్యేక ఏజెంట్‌కు పంపుతుంది (ఒకే పని సందర్భాల్లో) లేదా బహుళ-ఏజెంట్ సహకారం కోసం గ్రూప్ చాట్ మేనేజర్ ద్వారా సమన్వయం చేస్తుంది.
* ఫలితాన్ని సంగ్రహిస్తుంది: చివరగా, స్పష్టత కోసం రూపొందించిన ప్రణాళికను ప్రణాళికకర్త సంగ్రహిస్తుంది.
కింది Python కోడ్ నమూనా ఈ దశలను వివరిస్తుంది:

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

మునుపటి కోడ్ నుంచి వచ్చిన అవుట్‌పుట్ ఇది. ఆ తర్వాత ఈ నిర్మాణాత్మక అవుట్‌పుట్‌ను ఉపయోగించి `assigned_agent` కు రౌట్ చేసి, ప్రయాణ ప్రణాళికను తుది వినియోగదారుకు సంగ్రహంగా అందించవచ్చు.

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

[Foundry నోట్‌బుక్ సెటప్‌ను](../00-course-setup/README.md#verify-your-setup) పూర్తి చేసి, ఆపై [ప్రణాళిక నోట్‌బుక్‌ను](./code_samples/07-python-agent-framework.ipynb) రన్ చేయండి. దాని బుకింగ్ సాధనాలు అనుకరణ చేయబడినవి; ప్రయాణ సేవల క్రెడెన్షియల్స్ అవసరం లేదు.

### పునరావృత ప్రణాళిక

కొన్ని పనులకు పరస్పర చర్చ లేదా మళ్లీ ప్రణాళిక వేయడం అవసరం. ఒక ఉపపని ఫలితం తర్వాతి పనిని ప్రభావితం చేయవచ్చు. ఉదాహరణకు, విమానాలు బుక్ చేస్తున్నప్పుడు ఏజెంట్ ఊహించని డేటా ఫార్మాట్‌ను గుర్తిస్తే, హోటల్ బుకింగ్‌లకు వెళ్లే ముందు తన వ్యూహాన్ని మార్చుకోవాల్సి రావచ్చు.

అదనంగా, వినియోగదారు అభిప్రాయం (ఉదా., ముందస్తు విమానాన్ని ఇష్టపడుతున్నట్లు ఒక వ్యక్తి నిర్ణయించుకోవడం) పాక్షికంగా మళ్లీ ప్రణాళిక వేయడానికి కారణమవుతుంది. ఈ డైనమిక్, పునరావృత విధానం తుది పరిష్కారం వాస్తవ ప్రపంచ పరిమితులు, మారుతున్న వినియోగదారు ప్రాధాన్యతలకు అనుగుణంగా ఉండేలా చేస్తుంది.

ఉదా., నమూనా కోడ్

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

మరింత సమగ్ర ప్రణాళిక కోసం, సంక్లిష్టమైన పనులను పరిష్కరించడానికి Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">బ్లాగ్ పోస్ట్</a>ను తప్పక చూడండి.

## సారాంశం

ఈ వ్యాసంలో, అందుబాటులో ఉన్న నిర్వచించిన ఏజెంట్‌లను డైనమిక్‌గా ఎంచుకోగల ప్రణాళికకర్తను ఎలా సృష్టించవచ్చో ఒక ఉదాహరణ చూశాం. ప్రణాళికకర్త అవుట్‌పుట్ పనులను విభజించి, వాటిని అమలు చేయగలిగేలా ఏజెంట్‌లకు కేటాయిస్తుంది. పనిని నిర్వహించడానికి అవసరమైన ఫంక్షన్‌లు/సాధనాలకు ఏజెంట్‌లకు ప్రాప్యత ఉందని భావించబడుతుంది. ఏజెంట్‌లతో పాటు, మరింత అనుకూలీకరించడానికి ప్రతిబింబం, సంగ్రహణ, రౌండ్ రాబిన్ చాట్ వంటి ఇతర నమూనాలను కూడా చేర్చవచ్చు.

## అదనపు వనరులు

Magentic One - సంక్లిష్టమైన పనులను పరిష్కరించడానికి రూపొందించిన సాధారణ-ప్రయోజన బహుళ-ఏజెంట్ వ్యవస్థ. ఇది అనేక సవాలుతో కూడిన ఏజెంట్ బెంచ్‌మార్క్‌లలో ఆకట్టుకునే ఫలితాలను సాధించింది. సూచన: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. ఈ అమలులో ఆర్కెస్ట్రేటర్ పని-నిర్దిష్ట ప్రణాళికలను రూపొందించి, అందుబాటులో ఉన్న ఏజెంట్‌లకు ఆ పనులను అప్పగిస్తుంది. ప్రణాళికతో పాటు, ఆర్కెస్ట్రేటర్ పని పురోగతిని పర్యవేక్షించడానికి ట్రాకింగ్ విధానాన్ని కూడా ఉపయోగిస్తుంది; అవసరమైనప్పుడు మళ్లీ ప్రణాళిక వేస్తుంది.

### ప్రణాళిక రూపకల్పన నమూనా గురించి మరిన్ని ప్రశ్నలు ఉన్నాయా?

ఇతర అభ్యాసకులను కలవడానికి, కార్యాలయ వేళల్లో పాల్గొనడానికి, మీ AI ఏజెంట్‌ల ప్రశ్నలకు సమాధానాలు పొందడానికి [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)లో చేరండి.

## మునుపటి పాఠం

[విశ్వసనీయ AI ఏజెంట్‌లను నిర్మించడం](../06-building-trustworthy-agents/README.md)

## తదుపరి పాఠం

[బహుళ-ఏజెంట్ రూపకల్పన నమూనా](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->