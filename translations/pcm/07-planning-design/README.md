[![Planning Design Pattern](../../../translated_images/pcm/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Click di image wey dey up to watch video of dis lesson)_

# Planning Design

## Introduction

Dis lesson go cover

* How to define one clear overall goal and break complex work into smaller tasks wey easy to manage.
* How to use structured output to get responses wey reliable pass and machines fit read.
* How to use event-driven approach to handle tasks wey dey change and inputs wey you no expect.

## Learning Goals

After you don finish dis lesson, you go understand how to:

* Identify and set one overall goal for AI agent, make sure e know clearly wetin e need to achieve.
* Break complex work into smaller subtasks wey easy to manage, then arrange dem for logical order.
* Give agents the correct tools (for example, search tools or data analytics tools), decide when and how dem go use dem, and handle unexpected situations wey come up.
* Check wetin each subtask produce, measure performance, and repeat actions to improve the final result.

## Defining the Overall Goal and Breaking Down a Task

![Defining Goals and Tasks](../../../translated_images/pcm/defining-goals-tasks.d70439e19e37c47a.webp)

Most tasks for real life too complex to handle for one step. AI agent need short, clear objective to guide how e plan and act. For example, consider dis goal:

    "Generate a 3-day travel itinerary."

Even though e simple to state, e still need make am clearer. The clearer the goal, the better the agent (and any human wey dey work together with am) fit focus on getting the correct result, like creating complete travel plan with flight options, hotel recommendations, and activity suggestions.

### Task Decomposition

Big or complex tasks dey easier to manage when you divide dem into smaller subtasks wey get clear goals.
For the travel itinerary example, you fit break the goal into:

* Flight Booking
* Hotel Booking
* Car Rental
* Personalization

You fit give each subtask to agents or processes wey specialize for am. One agent fit specialize for finding the best flight deals, another fit focus on hotel bookings, and so on. One coordinating or “downstream” agent fit gather all these results into one complete itinerary for the end user.

Dis modular approach also make am possible to improve things small small. For example, you fit add agents wey specialize for Food Recommendations or Local Activity Suggestions, then improve the itinerary as time dey go.

### Structured output

Large Language Models (LLMs) fit generate structured output (for example, JSON) wey downstream agents or services fit parse and process more easily. Dis dey especially useful when many agents dey work together, because we fit carry out these tasks after we receive the planning output.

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

For dis example, Semantic Router Agent receive request from user (for example, “I need a hotel plan for my trip.”).

The planner then:

* Receive the Hotel Plan: The planner collect the user message and, based on system prompt (wey include details about available agents), e generate structured travel plan.
* List Agents and Their Tools: The agent registry get list of agents (for example, for flight, hotel, car rental, and activities) together with the functions or tools wey dem provide.
* Send the Plan to the Correct Agents: Depending on how many subtasks dey, the planner either send the message directly to one agent wey specialize for am (for cases wey get only one task) or coordinate through group chat manager so multiple agents fit work together.
* Summarize the Result: At the end, the planner summarize the plan wey e generate so e go clear.
Dis Python code sample show these steps:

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

Wetin follow na the output from the code wey come before, and you fit use dis structured output to send am to `assigned_agent` and summarize the travel plan for the end user.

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

Finish the [Foundry notebook setup](../00-course-setup/README.md#verify-your-setup), then run the [planning notebook](./code_samples/07-python-agent-framework.ipynb). The booking tools na simulation; you no need credentials for any travel service.

### Iterative Planning

Some tasks need back-and-forth or new planning, where wetin one subtask produce dey affect the next one. For example, if the agent discover data format wey e no expect while e dey book flights, e fit need change strategy before e move on to hotel bookings.

Also, feedback from user (for example, person decide say e prefer earlier flight) fit make the agent plan only part of the work again. Dis flexible, step-by-step approach make sure say the final solution match real-life limits and the user preferences as dem dey change.

e.g. sample code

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

For more complete planning, go check Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Blog post</a> for solving complex tasks.

## Summary

For dis article, we don look at example of how we fit create planner wey fit choose available agents as e need. The Planner output break the tasks down and assign agents so dem fit carry dem out. We assume say the agents fit use the functions/and tools wey dem need to do the task. Apart from agents, you fit add other patterns like reflection, summarizer, and round robin chat to customize am more.

## Additional Resources

Magentic One na generalist multi-agent system wey dey solve complex tasks, and e don get impressive results for plenty challenging agentic benchmarks. Reference: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. For dis implementation, the orchestrator dey create plans for specific tasks and give the tasks to available agents. Apart from planning, the orchestrator dey also track progress and plan again when e need to.

### You Get More Questions about the Planning Design Pattern?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours, and get answers to your questions about AI Agents.

## Previous Lesson

[Building AI Agents We Fit Trust](../06-building-trustworthy-agents/README.md)

## Next Lesson

[Multi-Agent Design Pattern](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->