[![ప్రణాళిక రూపకల్పన నమూనా](../../../translated_images/te/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(ఈ పాఠం వీడియోను చూడటానికి పై చిత్రంపై క్లిక్ చేయండి)_

# ప్రణాళిక రూపకల్పన

## పరిచయం

ఈ పాఠంలో కవర్ చేసేవి

* స్పష్టమైన మొత్తం లక్ష్యాన్ని నిర్వచించి, సంక్లిష్ట పనిని నిర్వహించగల పనులుగా విభజించడం.
* మరింత విశ్వసనీయమైన, యంత్రం చదవగల ప్రతిస్పందనల కోసం నిర్మాణబద్ధమైన అవుట్‌పుట్‌ను ఉపయోగించడం.
* మారుతున్న పనులు, ఊహించని ఇన్‌పుట్‌లను నిర్వహించడానికి ఈవెంట్-ఆధారిత విధానాన్ని అనుసరించడం.

## అభ్యాస లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు వీటి గురించి అవగాహన పొందుతారు:

* AI ఏజెంట్‌కు మొత్తం లక్ష్యాన్ని గుర్తించి, నిర్దేశించడం; తద్వారా సాధించాల్సినది దానికి స్పష్టంగా తెలుస్తుంది.
* సంక్లిష్టమైన పనిని నిర్వహించగల ఉపపనులుగా విభజించి, వాటిని తార్కిక క్రమంలో అమర్చడం.
* ఏజెంట్లకు సరైన సాధనాలను అందించడం (ఉదా., శోధన సాధనాలు లేదా డేటా విశ్లేషణ సాధనాలు)వాటిని ఎప్పుడు, ఎలా ఉపయోగించాలో నిర్ణయించడం, అలాగే ఎదురయ్యే ఊహించని పరిస్థితులను నిర్వహించడం.
* ఉపపనుల ఫలితాలను మూల్యాంకనం చేయడం, పనితీరును కొలవడం, తుది అవుట్‌పుట్‌ను మెరుగుపరచడానికి చర్యలను పునరావృతంగా మెరుగుపరచడం.

## మొత్తం లక్ష్యాన్ని నిర్వచించడం, పనిని విభజించడం

![లక్ష్యాలు, పనులను నిర్వచించడం](../../../translated_images/te/defining-goals-tasks.d70439e19e37c47a.webp)

వాస్తవ ప్రపంచంలోని చాలా పనులు ఒకే దశలో పూర్తి చేయడానికి చాలా సంక్లిష్టంగా ఉంటాయి. AI ఏజెంట్‌కు తన ప్రణాళిక, చర్యలకు దిశానిర్దేశం చేసే సంక్షిప్త లక్ష్యం అవసరం. ఉదాహరణకు, ఈ లక్ష్యాన్ని పరిశీలించండి:

    "Generate a 3-day travel itinerary."

దీన్ని చెప్పడం సులభమే అయినప్పటికీ, ఇంకా మెరుగుదల అవసరం. లక్ష్యం ఎంత స్పష్టంగా ఉంటే, ఏజెంట్ అంత మెరుగ్గా (మరియు దానితో కలిసి పనిచేసే మానవ సహచరులు) సరైన ఫలితాన్ని సాధించడంపై దృష్టి పెట్టగలరు. ఉదాహరణకు, విమాన ఎంపికలు, హోటల్ సిఫార్సులు, కార్యకలాపాల సూచనలతో కూడిన సమగ్ర ప్రయాణ ప్రణాళికను రూపొందించవచ్చు.

### పనుల విభజన

పెద్ద లేదా సంక్లిష్టమైన పనులను చిన్న, లక్ష్యాధారిత ఉపపనులుగా విభజిస్తే వాటిని నిర్వహించడం సులభమవుతుంది.
ప్రయాణ ప్రణాళిక ఉదాహరణ కోసం, లక్ష్యాన్ని ఇలా విభజించవచ్చు:

* విమాన బుకింగ్
* హోటల్ బుకింగ్
* కారు అద్దె
* వ్యక్తిగతీకరణ

ఆ తర్వాత ప్రతి ఉపపనిని ప్రత్యేక ఏజెంట్లు లేదా ప్రక్రియలతో నిర్వహించవచ్చు. ఒక ఏజెంట్ ఉత్తమ విమాన టికెట్ ఆఫర్‌లను వెతకడంలో నైపుణ్యం కలిగి ఉండవచ్చు; మరొకటి హోటల్ బుకింగ్‌లపై దృష్టి పెడుతుంది. ఇలా వచ్చిన ఫలితాలను సమన్వయ ఏజెంట్ లేదా “తదుపరి దశ” ఏజెంట్ ఒక సమగ్ర ప్రయాణ ప్రణాళికగా సంకలనం చేసి తుది వినియోగదారుకు అందించవచ్చు.

ఈ మాడ్యులర్ విధానం దశలవారీగా మెరుగుదలలు చేయడానికి కూడా వీలు కల్పిస్తుంది. ఉదాహరణకు, ఆహార సిఫార్సులు లేదా స్థానిక కార్యకలాపాల సూచనల కోసం ప్రత్యేక ఏజెంట్లను జోడించి, కాలక్రమేణా ప్రయాణ ప్రణాళికను మెరుగుపరచవచ్చు.

### నిర్మాణబద్ధమైన అవుట్‌పుట్

పెద్ద భాషా నమూనాలు (LLMలు) నిర్మాణబద్ధమైన అవుట్‌పుట్‌ను రూపొందించగలవు (ఉదా., JSON) ఇది తదుపరి దశలోని ఏజెంట్లు లేదా సేవలు సులభంగా చదివి ప్రాసెస్ చేయగలిగేలా ఉంటుంది. ప్రణాళిక అవుట్‌పుట్ అందిన తర్వాత ఈ పనులను అమలు చేయగల బహుళ-ఏజెంట్ సందర్భంలో ఇది ప్రత్యేకంగా ఉపయోగపడుతుంది.

లక్ష్యాన్ని ఉపపనులుగా విభజించి, నిర్మాణబద్ధమైన ప్రణాళికను రూపొందించే సరళమైన ప్రణాళిక ఏజెంట్‌ను ఈ క్రింది Python కోడ్ స్నిపెట్ చూపిస్తుంది:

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

ఈ ఉదాహరణలో, Semantic Router Agent వినియోగదారు అభ్యర్థనను స్వీకరిస్తుంది (ఉదా., "నా ప్రయాణం కోసం హోటల్ ప్రణాళిక కావాలి.").

ఆ తర్వాత ప్రణాళికకర్త:

* హోటల్ ప్రణాళికను స్వీకరిస్తుంది: ప్రణాళికకర్త వినియోగదారు సందేశాన్ని తీసుకుని, సిస్టమ్ ప్రాంప్ట్ ఆధారంగా (అందుబాటులో ఉన్న ఏజెంట్ల వివరాలతో సహా)నిర్మాణబద్ధమైన ప్రయాణ ప్రణాళికను రూపొందిస్తుంది.
* ఏజెంట్లు, వాటి సాధనాలను జాబితా చేస్తుంది: ఏజెంట్ రిజిస్ట్రీలో ఏజెంట్ల జాబితా ఉంటుంది (ఉదా., విమానాలు, హోటళ్లు, కారు అద్దె, కార్యకలాపాల కోసం) అలాగే అవి అందించే ఫంక్షన్‌లు లేదా సాధనాల జాబితా ఉంటుంది.
* ప్రణాళికను సంబంధిత ఏజెంట్లకు పంపుతుంది: ఉపపనుల సంఖ్యను బట్టి, ప్రణాళికకర్త సందేశాన్ని నేరుగా ఒక ప్రత్యేక ఏజెంట్‌కు పంపుతుంది (ఒకే పని ఉన్న సందర్భాల్లో) లేదా బహుళ-ఏజెంట్ సహకారం కోసం గ్రూప్ చాట్ మేనేజర్ ద్వారా సమన్వయం చేస్తుంది.
* ఫలితాన్ని సంక్షిప్తంగా వివరిస్తుంది: చివరగా, స్పష్టత కోసం రూపొందించిన ప్రణాళికను ప్రణాళికకర్త సంక్షిప్తంగా వివరిస్తుంది.
ఈ దశలను క్రింది Python కోడ్ నమూనా వివరిస్తుంది:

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

మునుపటి కోడ్ ఫలితం ఇది; ఈ నిర్మాణబద్ధమైన అవుట్‌పుట్‌ను ఉపయోగించి `assigned_agent` ప్రయాణ ప్రణాళికను తుది వినియోగదారుకు పంపించి, దాని సారాంశాన్ని అందించవచ్చు.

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

పూర్తి చేయండి [Foundry నోట్‌బుక్ సెటప్](../00-course-setup/README.md#verify-your-setup)ఆ తర్వాత అమలు చేయండి [ప్రణాళిక నోట్‌బుక్](./code_samples/07-python-agent-framework.ipynb)దీనిలోని బుకింగ్ సాధనాలు అనుకరణ మాత్రమే; ప్రయాణ సేవల ఆధారాలు అవసరం లేదు.

### పునరావృత ప్రణాళిక

కొన్ని పనులకు ముందుకు-వెనుకకు జరిగే ప్రక్రియ లేదా మళ్లీ ప్రణాళిక రూపొందించడం అవసరం; ఒక ఉపపని ఫలితం తదుపరి పనిని ప్రభావితం చేయవచ్చు. ఉదాహరణకు, విమానాలను బుక్ చేస్తున్నప్పుడు ఊహించని డేటా ఫార్మాట్‌ను ఏజెంట్ గుర్తిస్తే, హోటల్ బుకింగ్‌లకు వెళ్లే ముందు తన వ్యూహాన్ని మార్చుకోవాల్సి రావచ్చు.

అదనంగా, వినియోగదారు అభిప్రాయం (ఉదా., ముందున్న విమానాన్ని ఇష్టపడతానని ఒక వ్యక్తి నిర్ణయించడం) పాక్షికంగా మళ్లీ ప్రణాళిక రూపొందించడానికి దారితీయవచ్చు. ఈ చురుకైన, పునరావృత విధానం తుది పరిష్కారం వాస్తవ ప్రపంచ పరిమితులకు, మారుతున్న వినియోగదారు అభిరుచులకు అనుగుణంగా ఉండేలా చేస్తుంది.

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

మరింత సమగ్ర ప్రణాళిక కోసం Magnetic Oneను తప్పక పరిశీలించండి <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">బ్లాగ్ పోస్ట్</a> సంక్లిష్టమైన పనులను పరిష్కరించడానికి.

## సారాంశం

ఈ వ్యాసంలో, అందుబాటులో ఉన్న నిర్వచిత ఏజెంట్లను చురుకుగా ఎంచుకోగల ప్రణాళికకర్తను ఎలా సృష్టించవచ్చో ఒక ఉదాహరణను చూశాం. ప్రణాళికకర్త అవుట్‌పుట్ పనులను విభజించి, వాటిని అమలు చేయడానికి ఏజెంట్లకు కేటాయిస్తుంది. ఏజెంట్లకు ఫంక్షన్‌లకు/పనిని నిర్వహించడానికి అవసరమైన సాధనాలకు ప్రాప్యత ఉందని భావించాం. ఏజెంట్లతో పాటు, మరింత అనుకూలీకరించడానికి రిఫ్లెక్షన్, సారాంశకర్త, రౌండ్-రాబిన్ చాట్ వంటి ఇతర నమూనాలను కూడా చేర్చవచ్చు.

## అదనపు వనరులు

Magentic One — సంక్లిష్టమైన పనులను పరిష్కరించడానికి రూపొందించిన సాధారణ ప్రయోజన బహుళ-ఏజెంట్ వ్యవస్థ. అనేక సవాలుతో కూడిన ఏజెంట్ బెంచ్‌మార్క్‌లలో ఇది ఆకట్టుకునే ఫలితాలను సాధించింది. సూచన: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>ఈ అమలులో, ఆర్కెస్ట్రేటర్ పని-నిర్దిష్ట ప్రణాళికలను రూపొందించి, అందుబాటులో ఉన్న ఏజెంట్లకు పనులను అప్పగిస్తుంది. ప్రణాళికతో పాటు, పని పురోగతిని పర్యవేక్షించడానికి, అవసరమైనప్పుడు మళ్లీ ప్రణాళిక రూపొందించడానికి ఆర్కెస్ట్రేటర్ ట్రాకింగ్ విధానాన్ని కూడా ఉపయోగిస్తుంది.

### ప్రణాళిక రూపకల్పన నమూనా గురించి మరిన్ని ప్రశ్నలు ఉన్నాయా?

చేరండి [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ఇతర అభ్యాసకులను కలవడానికి, కార్యాలయ వేళలకు హాజరు కావడానికి, మీ AI ఏజెంట్ల ప్రశ్నలకు సమాధానాలు పొందడానికి.

## మునుపటి పాఠం

[విశ్వసనీయ AI ఏజెంట్ల నిర్మాణం](../06-building-trustworthy-agents/README.md)

## తదుపరి పాఠం

[బహుళ-ఏజెంట్ రూపకల్పన నమూనా](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->