# Microsoft Agent Framework অন্বেষণ

![Agent Framework](../../../translated_images/bn/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ভূমিকা

এই পাঠে আলোচনা করা হবে:

- Microsoft Agent Framework বোঝা: মূল বৈশিষ্ট্য ও সুবিধা  
- Microsoft Agent Framework-এর মূল ধারণাগুলো অন্বেষণ
- উন্নত MAF প্যাটার্ন: ওয়ার্কফ্লো, মিডলওয়্যার ও মেমরি

## শেখার লক্ষ্য

এই পাঠ শেষ করার পর, আপনি জানতে পারবেন কীভাবে:

- Microsoft Agent Framework ব্যবহার করে প্রোডাকশন-প্রস্তুত AI এজেন্ট তৈরি করতে হয়
- আপনার Agentic ব্যবহারের ক্ষেত্রে Microsoft Agent Framework-এর মূল বৈশিষ্ট্যগুলো প্রয়োগ করতে হয়
- ওয়ার্কফ্লো, মিডলওয়্যার ও পর্যবেক্ষণযোগ্যতাসহ উন্নত প্যাটার্ন ব্যবহার করতে হয়

## কোডের উদাহরণ 

এর কোডের উদাহরণ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) এই রিপোজিটরিতে পাওয়া যাবে `xx-python-agent-framework` এবং `xx-dotnet-agent-framework` ফাইলগুলোর অধীনে।

## Microsoft Agent Framework বোঝা

![Framework পরিচিতি](../../../translated_images/bn/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) হলো AI এজেন্ট তৈরির জন্য Microsoft-এর সমন্বিত ফ্রেমওয়ার্ক। এটি প্রোডাকশন ও গবেষণা—উভয় পরিবেশে দেখা যায় এমন বিভিন্ন ধরনের এজেন্ট-ভিত্তিক ব্যবহারের ক্ষেত্রে সমাধান দেওয়ার নমনীয়তা দেয়, যেমন:

- **ক্রমিক এজেন্ট অর্কেস্ট্রেশন** যেসব ক্ষেত্রে ধাপে ধাপে ওয়ার্কফ্লো প্রয়োজন।
- **সমসাময়িক অর্কেস্ট্রেশন** যেসব ক্ষেত্রে এজেন্টদের একই সময়ে কাজ সম্পন্ন করতে হয়।
- **গ্রুপ চ্যাট অর্কেস্ট্রেশন** যেসব ক্ষেত্রে এজেন্টরা একটি কাজে একসঙ্গে সহযোগিতা করতে পারে।
- **হস্তান্তর অর্কেস্ট্রেশন** যেসব ক্ষেত্রে উপকাজ সম্পন্ন হওয়ার সঙ্গে সঙ্গে এজেন্টরা কাজটি পরস্পরের কাছে হস্তান্তর করে।
- **ম্যাগনেটিক অর্কেস্ট্রেশন** যেসব ক্ষেত্রে একজন ম্যানেজার এজেন্ট কাজের তালিকা তৈরি ও সংশোধন করে এবং কাজটি সম্পন্ন করতে সাবএজেন্টদের সমন্বয় পরিচালনা করে।

প্রোডাকশনে AI এজেন্ট সরবরাহ করতে MAF-এ আরও যেসব বৈশিষ্ট্য অন্তর্ভুক্ত করা হয়েছে:

- **পর্যবেক্ষণযোগ্যতা** OpenTelemetry ব্যবহারের মাধ্যমে, যেখানে Microsoft Foundry ড্যাশবোর্ডের সাহায্যে AI এজেন্টের প্রতিটি কাজ—টুল আহ্বান, অর্কেস্ট্রেশনের ধাপ, রিজনিং প্রবাহ এবং কর্মক্ষমতা পর্যবেক্ষণসহ—দেখা যায়।
- **নিরাপত্তা** Microsoft Foundry-তে সরাসরি এজেন্ট হোস্ট করার মাধ্যমে, যেখানে ভূমিকা-ভিত্তিক প্রবেশাধিকার, ব্যক্তিগত ডেটা ব্যবস্থাপনা এবং অন্তর্নির্মিত কনটেন্ট নিরাপত্তার মতো নিয়ন্ত্রণ অন্তর্ভুক্ত রয়েছে।
- **ত্রুটি-সহনশীলতা** কারণ এজেন্ট থ্রেড ও ওয়ার্কফ্লো বিরতি নিতে, আবার শুরু করতে এবং ত্রুটি থেকে পুনরুদ্ধার করতে পারে, যা দীর্ঘ সময় ধরে চলা প্রক্রিয়াগুলো সম্ভব করে।
- **নিয়ন্ত্রণ** কারণ মানব-সম্পৃক্ত ওয়ার্কফ্লো সমর্থিত, যেখানে কাজগুলোকে মানুষের অনুমোদন প্রয়োজন বলে চিহ্নিত করা যায়।

Microsoft Agent Framework-এর আরেকটি লক্ষ্য হলো আন্তঃকার্যক্ষমতা, যা নিশ্চিত করা হয়:

- **ক্লাউড-নিরপেক্ষ হওয়ার মাধ্যমে** - এজেন্ট কনটেইনারে, অন-প্রিমাইসে এবং বিভিন্ন ক্লাউডে চলতে পারে।
- **প্রদানকারী-নিরপেক্ষ হওয়ার মাধ্যমে** - Azure OpenAI ও OpenAI-সহ আপনার পছন্দের SDK ব্যবহার করে এজেন্ট তৈরি করা যায়।
- **উন্মুক্ত মান সমন্বিত করার মাধ্যমে** - এজেন্টরা এমন প্রোটোকল ব্যবহার করতে পারে, যেমন Agent-to-Agent(A2A) এবং Model Context Protocol (MCP) যার সাহায্যে অন্য এজেন্ট ও টুল খুঁজে বের করে ব্যবহার করা যায়।
- **প্লাগইন ও সংযোগকারী** - Microsoft Fabric, SharePoint, Pinecone ও Qdrant-এর মতো ডেটা ও মেমরি পরিষেবার সঙ্গে সংযোগ স্থাপন করা যায়।

Microsoft Agent Framework-এর কয়েকটি মূল ধারণায় এই বৈশিষ্ট্যগুলো কীভাবে প্রয়োগ করা হয়, তা দেখা যাক।

আপনার Microsoft Agent Framework কোড স্থানীয়ভাবে চালান, Microsoft Foundry-তে হোস্টেড এজেন্ট হিসেবে স্থাপন করুন, অথবা Foundry prompt agent-এর সঙ্গে সংযুক্ত করুন। Prompt agent ব্যবহার করলে Foundry ওই এজেন্টের অর্কেস্ট্রেশন চালায়; হোস্টেড এজেন্ট স্থাপন করলে আপনার কোড অর্কেস্ট্রেশনের দায়িত্বে থাকে, আর Foundry হোস্টিং পরিচালনা করে। দেখুন [পাঠ ০২-এ Microsoft এজেন্টের ধরন এক নজরে](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) যাতে ফ্রেমওয়ার্কের পছন্দকে রানটাইম ও হোস্টিংয়ের পছন্দ থেকে আলাদা করে বুঝতে পারেন।

## Microsoft Agent Framework-এর মূল ধারণা

### এজেন্ট

![Agent Framework](../../../translated_images/bn/agent-components.410a06daf87b4fef.webp)

**এজেন্ট তৈরি**

এজেন্ট তৈরি করতে ইনফারেন্স পরিষেবা নির্ধারণ করতে হয় (LLM প্রদানকারী), একটি
AI এজেন্টের অনুসরণ করার জন্য নির্দেশাবলির সেট এবং নির্ধারিত একটি `name`.
কোর্সের নির্ভরতা ইনস্টল করুন এবং আপনার Microsoft Foundry প্রকল্প কনফিগার করুন
ব্যবহার করে [কোর্স সেটআপ নির্দেশিকা](../00-course-setup/README.md) চালানোর আগে
এই উদাহরণগুলো।

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

স্বতন্ত্র Azure OpenAI এন্ডপয়েন্টের জন্য দেখুন [পাঠ ২-এর Azure OpenAI নমুনা](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework-এ দুটি OpenAI ক্লায়েন্টও রয়েছে। এদের পার্থক্য হলো, কোন
API-তে তারা কল করে:

• **`OpenAIChatClient`**: Responses API ব্যবহার করে, যা আরও নতুন API এবং এই কোর্সে এজেন্ট ও টুলের জন্য ব্যবহৃত হয়।

• **`OpenAIChatCompletionClient`**: Chat Completions API ব্যবহার করে, যা পুরোনো “বার্তা পাঠান, একটি বার্তা ফেরত পান” API; অনেক বিদ্যমান অ্যাপ এখনও এটি ব্যবহার করে।

এই কোর্সে, উভয় ক্লায়েন্টই Microsoft Foundry-তে একটি মডেল ডিপ্লয়মেন্টের সঙ্গে সংযুক্ত হয়। এগুলোতে পাস করুন
তাদের `azure_endpoint` এবং `credential`, ব্যবহার করে `AZURE_OPENAI_ENDPOINT` এবং
`AZURE_OPENAI_DEPLOYMENT` থেকে পাওয়া মানগুলো [কোর্স সেটআপ নির্দেশিকা](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

কোনটি বেছে নেবেন তা নিশ্চিত না হলে, বেছে নিন `OpenAIChatClient`। `model` মানটি হলো
আপনার Foundry ডিপ্লয়মেন্টের নাম, তাই এটি অনুসরণ করে
[Foundry মডেল অবসরের সময়সূচি](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAI-এর সময়সূচির পরিবর্তে।

OpenAI-সামঞ্জস্যপূর্ণ Chat Completions এন্ডপয়েন্টের জন্য, এর বেস URL ও মডেল নির্দিষ্ট করুন।
এই [MiniMax](https://platform.minimaxi.com/) উদাহরণটির জন্য আরও প্রয়োজন `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A প্রোটোকল ব্যবহারকারী রিমোট এজেন্টের জন্য দেখুন [পাঠ ১১-এর A2A নমুনা](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**এজেন্ট চালানো**

সম্পূর্ণ প্রতিক্রিয়ার জন্য ব্যবহার করুন `agent.run()` আপডেট আসার সঙ্গে সঙ্গে পেতে,
এর ওপর ইটারেট করুন `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

প্রতিটি এজেন্ট রানেও প্যারামিটার কাস্টমাইজ করার বিকল্প থাকতে পারে, যেমন `max_tokens` এজেন্ট যে মডেল ব্যবহার করে, `tools` এজেন্ট যে টুলগুলো কল করতে পারে, এমনকি `model` এজেন্টের জন্য ব্যবহৃত নিজস্ব

ব্যবহারকারীর কাজ সম্পন্ন করতে নির্দিষ্ট মডেল বা টুল প্রয়োজন হলে এটি কাজে লাগে।

**টুল**

এজেন্ট নির্ধারণ করার সময় টুল সংজ্ঞায়িত করা যায়:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

এবং এজেন্ট চালানোর সময়ও:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**এজেন্ট সেশন**

ব্যবহার করুন `agent.create_session()` এবং প্রতিটি রানে একই সেশন পাস করুন, যাতে বজায় থাকে
রানগুলোর মধ্যে কথোপকথনের অবস্থা। সেশন ছাড়া চালানো কোনো রান প্রেক্ষাপট ভাগ করে না
পরবর্তী রানের সঙ্গে।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

পরে ব্যবহারের জন্য সেশনটি সিরিয়ালাইজ করে সংরক্ষণ করতে পারেন:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**এজেন্ট মিডলওয়্যার**

ব্যবহারকারীর কাজ সম্পন্ন করতে এজেন্টরা টুল ও LLM-এর সঙ্গে কাজ করে। কিছু পরিস্থিতিতে, এই মিথস্ক্রিয়াগুলোর মাঝখানে কোনো কাজ সম্পাদন বা অনুসরণ করতে চাই। এজেন্ট মিডলওয়্যার আমাদের তা করতে সাহায্য করে:

*ফাংশন মিডলওয়্যার*

এই মিডলওয়্যার এজেন্ট ও তার কল করা ফাংশন/টুলের মাঝখানে কোনো কাজ সম্পাদনের সুযোগ দেয়। উদাহরণস্বরূপ, ফাংশন কলের লগ রাখতে চাইলে এটি ব্যবহার করা যেতে পারে।

নিচের কোডে `next` পরবর্তী মিডলওয়্যার নাকি প্রকৃত ফাংশন কল হবে তা নির্ধারণ করে।

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*চ্যাট মিডলওয়্যার*

এই মিডলওয়্যার এজেন্ট ও LLM-এর কাছে পাঠানো অনুরোধগুলোর মাঝখানে কোনো কাজ সম্পাদন বা লগ করার সুযোগ দেয়।

এতে গুরুত্বপূর্ণ তথ্য রয়েছে, যেমন `messages` যা AI পরিষেবায় পাঠানো হচ্ছে।

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**এজেন্ট মেমরি**

এর [এজেন্ট মেমরি পাঠে](../13-agent-memory/README.md)আপনি দেখেছেন, মেমরি কেন গুরুত্বপূর্ণ:
এটি এজেন্টকে আপনার বলা কথা মনে রাখতে সাহায্য করে, ফলে আপনাকে বারবার বলতে হয় না।
Microsoft Agent Framework মেমরির জন্য তিনটি মৌলিক উপাদান দেয়, এবং প্রতিটি
আগেরটির ওপর ভিত্তি করে গড়ে ওঠে। একসঙ্গে তিনটিই ব্যবহার করার প্রয়োজন নেই। সেশন দিয়ে শুরু করুন এবং
এজেন্টের প্রয়োজন অনুযায়ী অন্যগুলো যোগ করুন।

*সেশনের মাধ্যমে স্বল্পমেয়াদি মেমরি*

একটি **সেশন** একটি কথোপকথনের ইতিহাস ধরে রাখে। একে এজেন্টের এমন একটি নোটবুক হিসেবে ভাবুন, যা সে
আপনার সঙ্গে কথা বলার সময় ব্যবহার করে। ওপরের এজেন্ট সেশন অংশে আপনি সেশন সম্পর্কে জেনেছেন:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

অতিরিক্ত কিছু সেটআপ করার দরকার নেই। Agent Framework সেশনে বার্তাগুলো আপনার জন্য
সংরক্ষণ করে, একটি অন্তর্নির্মিত **ইতিহাস প্রদানকারী** (যে উপাদান বার্তা লোড ও সংরক্ষণ করে)
নামক `InMemoryHistoryProvider`ব্যবহার করে। এই নোটবুকটি শুধু আপনার প্রোগ্রাম চলা পর্যন্ত থাকে।

*পরে ব্যবহারের জন্য কথোপকথন সংরক্ষণ*

অ্যাপ পুনরায় চালু হওয়ার পর কথোপকথন চালিয়ে যেতে, সেশনটি সংরক্ষণ করে আবার লোড করুন।
`to_dict()` সেশনটিকে—তার ইতিহাসসহ—সাধারণ ডেটায় রূপান্তর করে, যা JSON হিসেবে সংরক্ষণ করতে পারবেন:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

পুনরুদ্ধার করা সেশনে আগের
বার্তাগুলো এখনও রয়েছে বলে এজেন্ট “Lisbon” উত্তর দিতে পারে। বাস্তব অ্যাপে সাধারণত একটি স্থানীয় ফাইলে না রেখে, প্রতিটি ব্যবহারকারীর জন্য আলাদা সংরক্ষিত সেশন ডেটাবেসে রাখা হবে।
স্থানীয় ফাইলে।

*কনটেক্সট প্রদানকারীর মাধ্যমে দীর্ঘমেয়াদি মেমরি*

কখনও কখনও কোনো এজেন্টের উচিত একটি তথ্য মনে রাখা, *আলাদা* কথোপকথনজুড়ে, যেমন কোনো
ভ্রমণকারীর পছন্দের আসন। একটি **কনটেক্সট প্রদানকারী** এটি পরিচালনা করে। এটি একটি ছোট ক্লাস, যার মধ্যে রয়েছে
দুটি হুক, যা Agent Framework প্রতিটি রানে কল করে:

• **`before_run`**: মডেল কল করার আগে চলে। এজেন্টের কী মনে রাখা উচিত, তা যোগ করতে এটি ব্যবহার করুন—যেমন “এই ভ্রমণকারী জানালার পাশের আসন পছন্দ করেন।”

• **`after_run`**: মডেল উত্তর দেওয়ার পর চলে। মনে রাখার মতো নতুন তথ্য শনাক্ত করতে এটি ব্যবহার করুন।

এক ধরনের পছন্দ মনে রাখে—এমন একটি ছোট প্রদানকারী এখানে দেওয়া হলো:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

এটি ব্যবহার করতে প্রদানকারীটিকে পাস করুন `as_agent()` একই `client` যা আপনি এই পাঠের
শুরুতে তৈরি করেছেন:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

দ্বিতীয় রানটি নতুন সেশন দিয়ে শুরু হয়, তাই এটি প্রথম কথোপকথন দেখতে পায় না।
তবুও এজেন্ট জানালার পাশের আসন প্রস্তাব করে, কারণ `before_run` সংরক্ষিত পছন্দটি যোগ করেছে
এর নির্দেশাবলিতে। সেশন আগের মতোই কাজ করে: আপনি নিজের প্রদানকারী না দিলে Agent Framework স্বয়ংক্রিয়ভাবে তার
অন্তর্নির্মিত ইতিহাস প্রদানকারী যোগ করে।

এই উদাহরণে সব ব্যবহারকারীর পছন্দ মেমরিতে রাখা হয়েছে, যা শেখার জন্য ঠিক আছে।
বাস্তব অ্যাপে, প্রতিটি ব্যবহারকারীর পছন্দ ডেটাবেসে সংরক্ষণ করবেন। আগে থেকে তৈরি মেমরি পরিষেবাও একইভাবে যুক্ত হয়। উদাহরণস্বরূপ, ঐচ্ছিক
প্যাকেজটি `agent-framework-mem0` প্যাকেজ (প্রি-রিলিজ
লেখার সময়) সরবরাহ করে `Mem0ContextProvider`যা মেমরি সংরক্ষণ করে
[Mem0](../13-agent-memory/README.md#mem0).

**এজেন্ট পর্যবেক্ষণযোগ্যতা**

নির্ভরযোগ্য ও রক্ষণাবেক্ষণযোগ্য এজেন্ট-ভিত্তিক সিস্টেম তৈরিতে পর্যবেক্ষণযোগ্যতা গুরুত্বপূর্ণ। উন্নত পর্যবেক্ষণযোগ্যতার জন্য MAF OpenTelemetry-এর সঙ্গে একীভূত হয়ে ট্রেসিং ও মেট্রিক সরবরাহ করে।

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### ওয়ার্কফ্লো

MAF-এ কোনো কাজ সম্পন্ন করার জন্য পূর্বনির্ধারিত ধাপসম্বলিত ওয়ার্কফ্লো রয়েছে, যেখানে ওই ধাপগুলোর উপাদান হিসেবে AI এজেন্ট অন্তর্ভুক্ত করা যায়।

ওয়ার্কফ্লো বিভিন্ন উপাদান দিয়ে তৈরি, যা নিয়ন্ত্রণ প্রবাহ আরও ভালোভাবে পরিচালনা করতে সাহায্য করে। ওয়ার্কফ্লো আরও সমর্থন করে **মাল্টি-এজেন্ট অর্কেস্ট্রেশন** এবং **চেকপয়েন্টিং** ওয়ার্কফ্লোর অবস্থা সংরক্ষণ করতে।

ওয়ার্কফ্লোর মূল উপাদানগুলো হলো:

**এক্সিকিউটর**

এক্সিকিউটর ইনপুট বার্তা গ্রহণ করে, নির্ধারিত কাজ সম্পাদন করে এবং তারপর একটি আউটপুট বার্তা তৈরি করে। এর মাধ্যমে বৃহত্তর কাজটি সম্পন্ন করার দিকে ওয়ার্কফ্লো এগিয়ে যায়। এক্সিকিউটর AI এজেন্ট বা কাস্টম লজিক—যেকোনোটি হতে পারে।

**এজ**

ওয়ার্কফ্লোতে বার্তার প্রবাহ নির্ধারণ করতে এজ ব্যবহার করা হয়। এগুলো হতে পারে:

*সরাসরি এজ* - এক্সিকিউটরগুলোর মধ্যে সরল, এক-থেকে-এক সংযোগ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*শর্তাধীন এজ* - নির্দিষ্ট শর্ত পূরণ হলে সক্রিয় হয়। উদাহরণস্বরূপ, হোটেলের কক্ষ না পাওয়া গেলে কোনো এক্সিকিউটর অন্য বিকল্প প্রস্তাব করতে পারে।

*সুইচ-কেস এজ* - নির্ধারিত শর্তের ভিত্তিতে বার্তা বিভিন্ন এক্সিকিউটরের কাছে পাঠায়। উদাহরণস্বরূপ, কোনো ভ্রমণকারীর অগ্রাধিকারমূলক প্রবেশাধিকার থাকলে তার কাজ অন্য ওয়ার্কফ্লোর মাধ্যমে পরিচালিত হবে।

*ফ্যান-আউট এজ* - একটি বার্তা একাধিক গন্তব্যে পাঠায়।

*ফ্যান-ইন এজ* - বিভিন্ন এক্সিকিউটর থেকে একাধিক বার্তা সংগ্রহ করে একটি গন্তব্যে পাঠায়।

**ইভেন্ট**

প্রতিটি `event.type` এ পরীক্ষা করুন `WorkflowEvent` কী ঘটেছে তা দেখতে:

- `started` - ওয়ার্কফ্লো কার্যকর হওয়া শুরু হয়
- `output` - ওয়ার্কফ্লো একটি আউটপুট তৈরি করে `event.data`
- `failed` - ওয়ার্কফ্লো ত্রুটিসহ শেষ হয়
- `executor_invoked` - একজন এক্সিকিউটর প্রক্রিয়াকরণ শুরু করে
- `executor_completed` - একজন এক্সিকিউটর প্রক্রিয়াকরণ শেষ করে
- `request_info` - একজন এক্সিকিউটর ইনপুট চায়। ব্যবহার করুন `event.request_id` উত্তর পাঠাতে।

## উন্নত MAF প্যাটার্ন

উপরের অংশগুলোতে Microsoft Agent Framework-এর মূল ধারণাগুলো আলোচনা করা হয়েছে। আরও জটিল এজেন্ট তৈরি করার সময় বিবেচনা করার মতো কয়েকটি উন্নত প্যাটার্ন হলো:

- **মিডলওয়্যার কম্পোজিশন**: একাধিক মিডলওয়্যার হ্যান্ডলারকে শৃঙ্খলাবদ্ধ করুন (লগিং, প্রমাণীকরণ, রেট-লিমিটিং) এবং এজেন্টের আচরণ সূক্ষ্মভাবে নিয়ন্ত্রণ করতে ফাংশন ও চ্যাট মিডলওয়্যার ব্যবহার করুন।
- **ওয়ার্কফ্লো চেকপয়েন্টিং**: দীর্ঘক্ষণ চলা এজেন্ট প্রক্রিয়া সংরক্ষণ ও পুনরায় শুরু করতে ওয়ার্কফ্লো ইভেন্ট এবং সিরিয়ালাইজেশন ব্যবহার করুন।
- **গতিশীল টুল নির্বাচন**: প্রতি কোয়েরিতে কেবল প্রাসঙ্গিক টুলগুলো দেখাতে টুলের বিবরণের ওপর RAG-কে MAF-এর টুল রেজিস্ট্রেশনের সঙ্গে সমন্বয় করুন।
- **মাল্টি-এজেন্ট হস্তান্তর**: বিশেষায়িত এজেন্টদের মধ্যে কাজ হস্তান্তরের অর্কেস্ট্রেশনে ওয়ার্কফ্লো এজ ও শর্তাধীন রাউটিং ব্যবহার করুন।

## LangChain হোস্ট করা / Microsoft Foundry-তে LangGraph এজেন্ট

Microsoft Agent Framework **ফ্রেমওয়ার্ক-ইন্টারঅপারেবল** — আপনি শুধু MAF দিয়ে লেখা এজেন্টের মধ্যেই সীমাবদ্ধ নন। আপনার যদি ইতিমধ্যেই **LangChain** বা **LangGraph** দিয়ে তৈরি কোনো এজেন্ট থাকে, তাহলে আপনি সেটিকে **Microsoft Foundry hosted agent** হিসেবে চালাতে পারেন, যাতে Foundry আপনার হয়ে রানটাইম, সেশন, স্কেলিং, পরিচয় এবং প্রোটোকল এন্ডপয়েন্ট পরিচালনা করে, আর আপনার এজেন্টের লজিক LangGraph-এ থাকে।

এটি `langchain_azure_ai.agents.hosting` প্যাকেজের মাধ্যমে করা হয়, যা Foundry hosted agents যে প্রোটোকল ব্যবহার করে, সেই একই প্রোটোকলে একটি কম্পাইল করা LangGraph গ্রাফ প্রকাশ করে।

**1. হোস্টিং এক্সট্রা ইনস্টল করুন:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` এক্সট্রাটি Foundry প্রোটোকল লাইব্রেরিগুলো ইনস্টল করে: `azure-ai-agentserver-responses` (OpenAI-সামঞ্জস্যপূর্ণ `/responses` এন্ডপয়েন্ট) এবং `azure-ai-agentserver-invocations` (জেনেরিক `/invocations` এন্ডপয়েন্ট)।

**2. একটি হোস্টিং প্রোটোকল বেছে নিন:**

| প্রোটোকল | হোস্ট ক্লাস | এন্ডপয়েন্ট | কখন ব্যবহার করবেন |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-সামঞ্জস্যপূর্ণ চ্যাট, স্ট্রিমিং, রেসপন্সের ইতিহাস এবং কথোপকথনের থ্রেডিং চাইলে — কথোপকথনমূলক এজেন্টের জন্য এটিই প্রস্তাবিত ডিফল্ট। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | কাস্টম JSON বিন্যাস, ওয়েবহুক-ধাঁচের এন্ডপয়েন্ট বা কথোপকথনবিহীন প্রসেসিংয়ের প্রয়োজন হলে। |

যেহেতু **Responses API হলো Foundry-তে এজেন্ট-ধাঁচের ডেভেলপমেন্টের প্রধান API**, তাই বেশিরভাগ এজেন্টের ক্ষেত্রে `ResponsesHostServer` দিয়ে শুরু করুন।

**3. এনভায়রনমেন্ট ভেরিয়েবল কনফিগার করুন** (প্রথমে `az login`, যাতে `DefaultAzureCredential` প্রমাণীকরণ করতে পারে):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

পরে যখন এজেন্টটি Foundry-তে hosted agent হিসেবে চলবে, তখন প্ল্যাটফর্ম স্বয়ংক্রিয়ভাবে `FOUNDRY_PROJECT_ENDPOINT` ইনজেক্ট করবে।

**4. Responses প্রোটোকলের মাধ্যমে একটি LangGraph এজেন্ট প্রকাশ করুন:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

এটি স্থানীয়ভাবে `python main.py` দিয়ে চালান, তারপর `http://localhost:8088/responses`-এ একটি Responses অনুরোধ পাঠান।

**মূল আচরণগুলো:**

- **কথোপকথন**: ক্লায়েন্টরা `previous_response_id` অথবা একটি `conversation` ID পাঠিয়ে কথোপকথন চালিয়ে যেতে পারে। আপনার গ্রাফটি যদি LangGraph checkpointer দিয়ে কম্পাইল করা হয়, তাহলে Foundry কথোপকথনের অবস্থা checkpoint-এর সঙ্গে যুক্ত করে (প্রোডাকশনে একটি স্থায়ী checkpointer ব্যবহার করুন; স্থানীয় পরীক্ষার জন্য `MemorySaver` যথেষ্ট)।
- **মানুষ-ইন-দ্য-লুপ**: আপনার গ্রাফে LangGraph `interrupt()` ব্যবহার করা হলে, `ResponsesHostServer` মুলতুবি থাকা interrupt-টিকে Responses `function_call` / `mcp_approval_request` আইটেম হিসেবে প্রকাশ করে, এবং ক্লায়েন্টরা একটি মিলে যাওয়া `function_call_output` / `mcp_approval_response` দিয়ে পুনরায় শুরু করে।
- **Foundry-তে ডিপ্লয় করুন**: এই স্থানীয় `ResponsesHostServer` উদাহরণটি নিজে থেকে Foundry ডিপ্লয়মেন্ট টেমপ্লেট নয়। প্রকৃত ডিপ্লয়মেন্টের জন্য, বর্তমান [hosted-agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) অনুসরণ করুন, এর LangChain/LangGraph পথ বেছে নিন এবং রক্ষণাবেক্ষণ করা [Foundry hosted-agent sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ব্যবহার করুন। ডিপ্লয়মেন্টের জন্য **Foundry Project Manager** ভূমিকা এবং প্রকল্পের অতিরিক্ত পূর্বশর্ত প্রয়োজন; রিসোর্স প্রভিশন করার আগে টেমপ্লেটটি পর্যালোচনা করুন।

এই উদাহরণের চালানো যায় এমন স্থানীয় সংস্করণটি [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)-এ রয়েছে। Invocations প্রোটোকল, কাস্টম অনুরোধ স্কিমা এবং সমস্যা সমাধানসহ LangGraph হোস্টিংয়ের সম্পূর্ণ নির্দেশিকার জন্য দেখুন [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)।

## কোডের নমুনা 

Microsoft Agent Framework-এর কোডের নমুনাগুলো এই রিপোজিটরির `xx-python-agent-framework` এবং `xx-dotnet-agent-framework` ফাইলগুলোর অধীনে পাওয়া যাবে।

## Microsoft Agent Framework সম্পর্কে আরও প্রশ্ন আছে?

অন্যান্য শিক্ষার্থীর সঙ্গে পরিচিত হতে, অফিস আওয়ারে অংশ নিতে এবং আপনার AI Agents-সংক্রান্ত প্রশ্নের উত্তর পেতে [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)-এ যোগ দিন।
## আগের পাঠ

[AI এজেন্টের জন্য মেমোরি](../13-agent-memory/README.md)

## পরের পাঠ

[কম্পিউটার ব্যবহারের এজেন্ট তৈরি (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->