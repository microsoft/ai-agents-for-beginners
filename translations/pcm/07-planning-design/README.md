[![Planning Design Pattern](../../../translated_images/pcm/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Click di image wey dey top to watch video of dis lesson)_

# Planning Design

## Introduction

Dis lesson go cover

* How to define one clear overall goal and break complex task into tasks wey you fit manage.
* How to use structured output so responses go more reliable and machines fit read am.
* How to use event-driven approach to handle tasks wey fit change and inputs wey no expect.

## Learning Goals

After you finish dis lesson, you go understand:

* How to identify and set overall goal for AI agent, so e go clearly know wetin e need achieve.
* How to break complex task into smaller tasks wey you fit manage and arrange dem in logical order.
* How to give agents the correct tools (e.g., search tools or data analytics tools), decide when and how dem go use am, and handle unexpected situations wey fit happen.
* How to assess wetin subtasks achieve, measure performance, and repeat actions to improve the final output.

## How to Define the Overall Goal and Break Down a Task

![How to Define Goals and Tasks](../../../translated_images/pcm/defining-goals-tasks.d70439e19e37c47a.webp)

Most tasks for real life too complex to handle in one step. AI agent need one short objective to guide e planning and actions. For example, think about dis goal:

    "Generate a 3-day travel itinerary."

Even though e simple to state, e still need more work to make am clear. The clearer the goal be, the better the agent (and any human wey dey work with am) fit focus on getting the right result, like creating complete travel plan with flight options, hotel recommendations, and activity suggestions.

### How to Break Task Down

Big or complex tasks dey easier to manage when you split dem into smaller subtasks wey focus on goals.
For the travel plan example, you fit break the goal into:

* Flight Booking
* Hotel Booking
* Car Rental
* Personalization

You fit then give each subtask to agents or processes wey specialize for am. One agent fit specialize for searching for the best flight deals, another one fit focus on hotel bookings, and so on. One agent wey dey coordinate or dey work “downstream” fit then join these results together into one complete travel plan for the end user.

Dis modular approach also make am possible to add improvements bit by bit. For example, you fit add agents wey specialize for Food Recommendations or Local Activity Suggestions and improve the travel plan over time.

### Structured output

Large Language Models (LLMs) fit generate structured output (e.g. JSON) wey downstream agents or services fit read and process more easily. Dis dey especially useful when plenty agents dey involved, because we fit carry out these tasks after we receive the planning output.

Dis Python code example show simple planning agent wey dey break one goal into subtasks and generate structured plan:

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

### Planning Agent with Multi-Agent Orchestration

For dis example, one Semantic Router Agent receive request from user (e.g., "I need a hotel plan for my trip.").

The planner then:

* E Receive the Hotel Plan: The planner take the user's message and, based on system prompt (wey include the details of available agents), generate structured travel plan.
* E List Agents and Their Tools: The agent registry keep list of agents (e.g., for flight, hotel, car rental, and activities) together with the functions or tools wey dem offer.
* E Route the Plan to the Agents Weh Need Am: Depending on the number of subtasks, the planner either send the message straight to one agent wey specialize for am (for single-task situations) or coordinate through group chat manager for agents to work together.
* E Summarize the Result: At the end, the planner summarize the plan wey e generate so e go clear.
Dis Python code example show these steps:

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

Wetin come next na the output from the code wey dey before. You fit then use dis structured output to route to `assigned_agent` and summarize the travel plan for the end user.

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

Complete the [Foundry notebook setup](../00-course-setup/README.md#verify-your-setup), then run the [planning notebook](./code_samples/07-python-agent-framework.ipynb). Dem simulate the booking tools; you no need credentials for travel services.

### Iterative Planning

Some tasks need back-and-forth or planning again, where wetin one subtask achieve fit affect the next one. For example, if the agent discover data format wey e no expect while e dey book flights, e fit need to change e strategy before e move to hotel bookings.

As well, feedback from user (e.g. person decide say e prefer earlier flight) fit make the agent plan again for part of the task. Dis flexible approach, wey dey repeat planning, make sure say the final solution match real-life limits and the way user preferences dey change.

e.g sample code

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

For more complete planning, check out Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Blogpost</a> to solve complex tasks.

## Summary

For dis article, we don look one example of how we fit create planner wey fit choose available agents wey we define, as things dey change. The Planner output dey break tasks down and assign agents so dem fit carry dem out. We assume say the agents fit use the functions/tools wey dem need to do the task. Apart from the agents, you fit add other patterns like reflection, summarizer, and round robin chat to customize am more.

## Extra Resources

Magentic One - Generalist multi-agent system wey dey solve complex tasks and don get impressive results for plenty challenging agentic benchmarks. Reference: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. For dis implementation, the orchestrator dey create plans for specific tasks and give these tasks to the agents wey dey available. Apart from planning, the orchestrator dey also use tracking method to monitor how the task dey progress and plan again as e need.

### You Get More Questions about Planning Design Pattern?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours and get answers to your AI Agents questions.

## Lesson Wey Come Before

[How to Build AI Agents People Fit Trust](../06-building-trustworthy-agents/README.md)

## Lesson Wey Come Next

[Multi-Agent Design Pattern](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->