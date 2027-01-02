[![পরিকল্পনা নকশার প্যাটার্ন](../../../translated_images/bn/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(এই পাঠের ভিডিও দেখতে উপরের ছবিতে ক্লিক করুন)_

# পরিকল্পনা নকশা

## ভূমিকা

এই পাঠে আলোচনা করা হবে

* একটি সুস্পষ্ট সামগ্রিক লক্ষ্য নির্ধারণ করা এবং জটিল কাজকে পরিচালনাযোগ্য কাজে ভাগ করা।
* আরও নির্ভরযোগ্য ও যন্ত্র-পাঠযোগ্য উত্তর পেতে কাঠামোবদ্ধ আউটপুট কাজে লাগানো।
* গতিশীল কাজ এবং অপ্রত্যাশিত ইনপুট সামলাতে ইভেন্ট-চালিত পদ্ধতি প্রয়োগ করা।

## শেখার লক্ষ্য

এই পাঠ সম্পন্ন করার পর, আপনি বুঝতে পারবেন:

* একটি AI এজেন্টের জন্য সামগ্রিক লক্ষ্য চিহ্নিত ও নির্ধারণ করা, যাতে সে স্পষ্টভাবে জানে কী অর্জন করতে হবে।
* একটি জটিল কাজকে পরিচালনাযোগ্য উপকাজে ভাগ করা এবং সেগুলোকে যৌক্তিক ক্রমে সাজানো।
* এজেন্টদের উপযুক্ত টুল দেওয়া (যেমন, সার্চ টুল বা ডেটা বিশ্লেষণের টুল)এগুলো কখন ও কীভাবে ব্যবহার করা হবে তা নির্ধারণ করা এবং উদ্ভূত অপ্রত্যাশিত পরিস্থিতি সামলানো।
* উপকাজের ফলাফল মূল্যায়ন করা, কর্মদক্ষতা পরিমাপ করা এবং চূড়ান্ত আউটপুট উন্নত করতে পদক্ষেপগুলো পুনরাবৃত্তি করা।

## সামগ্রিক লক্ষ্য নির্ধারণ ও কাজকে ভাগ করা

![লক্ষ্য ও কাজ নির্ধারণ](../../../translated_images/bn/defining-goals-tasks.d70439e19e37c47a.webp)

বাস্তব জগতের অধিকাংশ কাজ এক ধাপে সম্পন্ন করার জন্য খুব জটিল। AI এজেন্টের পরিকল্পনা ও পদক্ষেপ পরিচালনার জন্য একটি সংক্ষিপ্ত উদ্দেশ্য প্রয়োজন। উদাহরণস্বরূপ, এই লক্ষ্যটি বিবেচনা করুন:

    "Generate a 3-day travel itinerary."

লক্ষ্যটি সহজে বলা গেলেও, এটিকে আরও পরিমার্জন করতে হবে। লক্ষ্য যত স্পষ্ট হবে, এজেন্ট তত ভালোভাবে (এবং সহযোগী মানুষেরা) সঠিক ফলাফল অর্জনে মনোযোগ দিতে পারবে, যেমন ফ্লাইটের বিকল্প, হোটেলের সুপারিশ এবং কার্যকলাপের পরামর্শসহ একটি পূর্ণাঙ্গ ভ্রমণসূচি তৈরি করা।

### কাজের বিভাজন

বড় বা জটিল কাজকে ছোট, লক্ষ্যভিত্তিক উপকাজে ভাগ করলে সেগুলো আরও সহজে সামলানো যায়।
ভ্রমণসূচির উদাহরণের ক্ষেত্রে, লক্ষ্যটিকে এভাবে ভাগ করা যেতে পারে:

* ফ্লাইট বুকিং
* হোটেল বুকিং
* গাড়ি ভাড়া
* ব্যক্তিগত পছন্দ অনুযায়ী সাজানো

এরপর প্রতিটি উপকাজ নির্দিষ্ট এজেন্ট বা প্রক্রিয়ার মাধ্যমে সম্পন্ন করা যায়। একজন এজেন্ট সেরা ফ্লাইটের অফার খুঁজতে বিশেষজ্ঞ হতে পারে, আরেকজন হোটেল বুকিংয়ে মনোযোগ দিতে পারে, ইত্যাদি। সমন্বয়কারী বা “পরবর্তী ধাপের” এজেন্ট এই ফলাফলগুলো একত্র করে শেষ ব্যবহারকারীর জন্য একটি সুসংহত ভ্রমণসূচি তৈরি করতে পারে।

এই মডিউলার পদ্ধতিতে ধাপে ধাপে উন্নতিও করা যায়। উদাহরণস্বরূপ, খাবারের সুপারিশ বা স্থানীয় কার্যকলাপের পরামর্শ দেওয়ার জন্য বিশেষায়িত এজেন্ট যোগ করা এবং সময়ের সঙ্গে ভ্রমণসূচিটি পরিমার্জন করা যেতে পারে।

### কাঠামোবদ্ধ আউটপুট

বৃহৎ ভাষা মডেল (LLM) কাঠামোবদ্ধ আউটপুট তৈরি করতে পারে (যেমন, JSON) যা পরবর্তী ধাপের এজেন্ট বা পরিষেবার জন্য পার্স ও প্রক্রিয়া করা সহজ। বহু-এজেন্ট পরিবেশে এটি বিশেষভাবে উপযোগী, কারণ পরিকল্পনার আউটপুট পাওয়ার পর আমরা এই কাজগুলো সম্পাদন করতে পারি।

নিচের Python কোডের অংশে একটি সরল পরিকল্পনা এজেন্টকে লক্ষ্যকে উপকাজে ভাগ করে কাঠামোবদ্ধ পরিকল্পনা তৈরি করতে দেখানো হয়েছে:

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

### বহু-এজেন্ট সমন্বয়সহ পরিকল্পনা এজেন্ট

এই উদাহরণে, একটি Semantic Router Agent ব্যবহারকারীর অনুরোধ গ্রহণ করে (যেমন, “আমার ভ্রমণের জন্য একটি হোটেল পরিকল্পনা দরকার।”).

এরপর পরিকল্পনাকারী:

* হোটেল পরিকল্পনা গ্রহণ করে: পরিকল্পনাকারী ব্যবহারকারীর বার্তা নেয় এবং সিস্টেম প্রম্পটের ভিত্তিতে (যার মধ্যে উপলভ্য এজেন্টগুলোর বিবরণ থাকে)একটি কাঠামোবদ্ধ ভ্রমণ পরিকল্পনা তৈরি করে।
* এজেন্ট ও তাদের টুলের তালিকা তৈরি করে: এজেন্ট রেজিস্ট্রিতে এজেন্টগুলোর একটি তালিকা থাকে (যেমন, ফ্লাইট, হোটেল, গাড়ি ভাড়া এবং কার্যকলাপের জন্য) সেই সঙ্গে তাদের দেওয়া ফাংশন বা টুলগুলোরও তালিকা থাকে।
* পরিকল্পনাটি সংশ্লিষ্ট এজেন্টদের কাছে পাঠায়: উপকাজের সংখ্যার ওপর নির্ভর করে, পরিকল্পনাকারী বার্তাটি সরাসরি নির্দিষ্ট এজেন্টের কাছে পাঠায় (একক-কাজের পরিস্থিতিতে) অথবা বহু-এজেন্ট সহযোগিতার জন্য গ্রুপ চ্যাট ম্যানেজারের মাধ্যমে সমন্বয় করে।
* ফলাফলের সারসংক্ষেপ করে: সবশেষে, স্পষ্টতার জন্য পরিকল্পনাকারী তৈরি করা পরিকল্পনার সারসংক্ষেপ করে।
নিচের Python কোডের নমুনায় এই ধাপগুলো দেখানো হয়েছে:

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

আগের কোডের আউটপুটটি নিচে দেওয়া হলো; এরপর আপনি এই কাঠামোবদ্ধ আউটপুটটি ব্যবহার করে পরিকল্পনাটি পাঠাতে পারেন `assigned_agent` এবং শেষ ব্যবহারকারীর কাছে ভ্রমণ পরিকল্পনার সারসংক্ষেপ দিতে পারেন।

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

সম্পন্ন করুন [Foundry নোটবুক সেটআপ](../00-course-setup/README.md#verify-your-setup)এরপর চালান [পরিকল্পনা নোটবুক](./code_samples/07-python-agent-framework.ipynb)। এর বুকিং টুলগুলো সিমুলেটেড; ভ্রমণ পরিষেবার কোনো ক্রেডেনশিয়ালের প্রয়োজন নেই।

### পুনরাবৃত্তিমূলক পরিকল্পনা

কিছু কাজের ক্ষেত্রে বারবার আদান-প্রদান বা নতুন করে পরিকল্পনা করা প্রয়োজন হয়, যেখানে একটি উপকাজের ফলাফল পরবর্তী কাজকে প্রভাবিত করে। উদাহরণস্বরূপ, ফ্লাইট বুক করার সময় এজেন্ট যদি অপ্রত্যাশিত ডেটা ফরম্যাট খুঁজে পায়, তবে হোটেল বুকিংয়ে যাওয়ার আগে তাকে কৌশল মানিয়ে নিতে হতে পারে।

এ ছাড়া, ব্যবহারকারীর মতামত (যেমন, কোনো মানুষের সিদ্ধান্ত যে তিনি আগের ফ্লাইটটি পছন্দ করেন) আংশিক পুনঃপরিকল্পনার সূচনা করতে পারে। এই গতিশীল, পুনরাবৃত্তিমূলক পদ্ধতি নিশ্চিত করে যে চূড়ান্ত সমাধান বাস্তব জগতের সীমাবদ্ধতা ও পরিবর্তনশীল ব্যবহারকারীর পছন্দের সঙ্গে সামঞ্জস্যপূর্ণ।

যেমন, নমুনা কোড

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

আরও ব্যাপক পরিকল্পনার জন্য Magnetic One সম্পর্কে দেখে নিন <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">ব্লগ পোস্ট</a> জটিল কাজ সমাধানের বিষয়ে।

## সারসংক্ষেপ

এই প্রবন্ধে আমরা এমন একটি পরিকল্পনাকারী তৈরির উদাহরণ দেখেছি, যা উপলভ্য ও সংজ্ঞায়িত এজেন্টগুলোকে গতিশীলভাবে বেছে নিতে পারে। পরিকল্পনাকারীর আউটপুট কাজগুলোকে ভাগ করে এবং সেগুলো সম্পাদনের জন্য এজেন্টদের নির্দিষ্ট করে দেয়। ধরে নেওয়া হয়েছে যে এজেন্টদের ফাংশনগুলোতে প্রবেশাধিকার আছে/কাজটি সম্পাদনের জন্য প্রয়োজনীয় টুলগুলো। এজেন্টের পাশাপাশি, আরও কাস্টমাইজ করার জন্য আপনি reflection, summarizer এবং round robin chat-এর মতো অন্যান্য প্যাটার্নও অন্তর্ভুক্ত করতে পারেন।

## অতিরিক্ত রিসোর্স

Magentic One — জটিল কাজ সমাধানের জন্য একটি সাধারণ-উদ্দেশ্যের বহু-এজেন্ট সিস্টেম, যা একাধিক কঠিন agentic বেঞ্চমার্কে চিত্তাকর্ষক ফলাফল অর্জন করেছে। সূত্র: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>। এই বাস্তবায়নে অর্কেস্ট্রেটর কাজ-নির্দিষ্ট পরিকল্পনা তৈরি করে এবং উপলভ্য এজেন্টদের কাছে কাজগুলো অর্পণ করে। পরিকল্পনা করার পাশাপাশি, অর্কেস্ট্রেটর কাজের অগ্রগতি পর্যবেক্ষণ করতে একটি ট্র্যাকিং ব্যবস্থাও ব্যবহার করে এবং প্রয়োজন অনুসারে পুনরায় পরিকল্পনা করে।

### পরিকল্পনা নকশার প্যাটার্ন নিয়ে আরও প্রশ্ন আছে?

যোগ দিন [Microsoft Foundry Discord-এ](https://discord.com/invite/ATgtXmAS5D) অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হতে, অফিস আওয়ারে অংশ নিতে এবং AI এজেন্ট-সংক্রান্ত প্রশ্নের উত্তর পেতে।

## আগের পাঠ

[বিশ্বস্ত AI এজেন্ট তৈরি](../06-building-trustworthy-agents/README.md)

## পরের পাঠ

[বহু-এজেন্ট নকশার প্যাটার্ন](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->