# Microsoft Agent Framework অন্বেষণ

![Agent Framework](../../../translated_images/bn/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ভূমিকা

এই পাঠে আলোচনা করা হবে:

- Microsoft Agent Framework-এর মূল বৈশিষ্ট্য ও মূল্য বোঝা  
- Microsoft Agent Framework-এর মূল ধারণাগুলো অন্বেষণ
- উন্নত MAF প্যাটার্ন: ওয়ার্কফ্লো, মিডলওয়্যার ও মেমরি

## শেখার লক্ষ্য

এই পাঠ সম্পন্ন করার পর, আপনি জানতে পারবেন কীভাবে:

- Microsoft Agent Framework ব্যবহার করে প্রোডাকশন-প্রস্তুত AI এজেন্ট তৈরি করতে হয়
- আপনার Agentic ব্যবহারের ক্ষেত্রে Microsoft Agent Framework-এর মূল বৈশিষ্ট্য প্রয়োগ করতে হয়
- ওয়ার্কফ্লো, মিডলওয়্যার ও পর্যবেক্ষণযোগ্যতাসহ উন্নত প্যাটার্ন ব্যবহার করতে হয়

## কোড নমুনা 

এর কোড নমুনা [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) এই রিপোজিটরিতে পাওয়া যাবে `xx-python-agent-framework` এবং `xx-dotnet-agent-framework` ফাইলগুলোর অধীনে।

## Microsoft Agent Framework বোঝা

![Framework পরিচিতি](../../../translated_images/bn/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) হলো AI এজেন্ট তৈরির জন্য Microsoft-এর সমন্বিত ফ্রেমওয়ার্ক। এটি প্রোডাকশন ও গবেষণা—উভয় পরিবেশে দেখা যায় এমন বিভিন্ন ধরনের agentic ব্যবহারের ক্ষেত্রে কাজ করার নমনীয়তা দেয়, যার মধ্যে রয়েছে:

- **ক্রমিক এজেন্ট অর্কেস্ট্রেশন** যেসব ক্ষেত্রে ধাপে ধাপে ওয়ার্কফ্লো প্রয়োজন।
- **সমসাময়িক অর্কেস্ট্রেশন** যেসব ক্ষেত্রে এজেন্টদের একই সময়ে কাজ সম্পন্ন করতে হয়।
- **গ্রুপ চ্যাট অর্কেস্ট্রেশন** যেসব ক্ষেত্রে এজেন্টরা একটি কাজ একসঙ্গে সম্পন্ন করতে সহযোগিতা করতে পারে।
- **হস্তান্তর অর্কেস্ট্রেশন** যেসব ক্ষেত্রে উপকাজগুলো সম্পন্ন হওয়ার সঙ্গে সঙ্গে এজেন্টরা একে অপরের কাছে কাজ হস্তান্তর করে।
- **ম্যাগনেটিক অর্কেস্ট্রেশন** যেসব ক্ষেত্রে একজন ম্যানেজার এজেন্ট কাজের তালিকা তৈরি ও পরিবর্তন করে এবং কাজ সম্পন্ন করতে সাবএজেন্টদের সমন্বয় করে।

প্রোডাকশনে AI এজেন্ট সরবরাহ করতে MAF-এ আরও রয়েছে:

- **পর্যবেক্ষণযোগ্যতা** OpenTelemetry ব্যবহারের মাধ্যমে, যেখানে AI এজেন্টের প্রতিটি কাজ—টুল আহ্বান, অর্কেস্ট্রেশনের ধাপ, রিজনিং প্রবাহ এবং Microsoft Foundry ড্যাশবোর্ডের মাধ্যমে পারফরম্যান্স পর্যবেক্ষণসহ—ট্র্যাক করা হয়।
- **নিরাপত্তা** এজেন্টগুলোকে Microsoft Foundry-তে স্থানীয়ভাবে হোস্ট করার মাধ্যমে, যেখানে ভূমিকা-ভিত্তিক অ্যাক্সেস, ব্যক্তিগত ডেটা ব্যবস্থাপনা এবং অন্তর্নির্মিত কনটেন্ট নিরাপত্তার মতো নিরাপত্তা নিয়ন্ত্রণ রয়েছে।
- **স্থিতিস্থাপকতা** কারণ এজেন্ট থ্রেড ও ওয়ার্কফ্লো বিরতি নিতে, আবার শুরু করতে এবং ত্রুটি থেকে পুনরুদ্ধার করতে পারে, যা দীর্ঘক্ষণ চলা প্রক্রিয়া চালানো সম্ভব করে।
- **নিয়ন্ত্রণ** কারণ হিউম্যান-ইন-দ্য-লুপ ওয়ার্কফ্লো সমর্থিত, যেখানে কাজগুলোকে মানুষের অনুমোদন প্রয়োজন বলে চিহ্নিত করা যায়।

Microsoft Agent Framework-এর আরেকটি লক্ষ্য হলো বিভিন্ন ব্যবস্থার সঙ্গে আন্তঃকার্যক্ষমতা নিশ্চিত করা, যা অর্জিত হয়:

- **ক্লাউড-নিরপেক্ষ হওয়ার মাধ্যমে** - এজেন্ট কনটেইনারে, অন-প্রেমিসেসে এবং একাধিক ভিন্ন ক্লাউডে চলতে পারে।
- **প্রোভাইডার-নিরপেক্ষ হওয়ার মাধ্যমে** - Azure OpenAI এবং OpenAI-সহ আপনার পছন্দের SDK ব্যবহার করে এজেন্ট তৈরি করা যায়
- **ওপেন স্ট্যান্ডার্ড একীভূত করার মাধ্যমে** - এজেন্টরা Agent-to-Agent-এর মতো প্রোটোকল(A2A) এবং Model Context Protocol (MCP) ব্যবহার করে অন্য এজেন্ট ও টুল খুঁজে পেতে এবং ব্যবহার করতে পারে।
- **প্লাগইন ও কানেক্টর** - Microsoft Fabric, SharePoint, Pinecone এবং Qdrant-এর মতো ডেটা ও মেমরি সার্ভিসে সংযোগ করা যায়।

চলুন দেখি, Microsoft Agent Framework-এর কয়েকটি মূল ধারণায় এসব বৈশিষ্ট্য কীভাবে প্রয়োগ করা হয়।

আপনার Microsoft Agent Framework কোড স্থানীয়ভাবে চালান, Microsoft Foundry-তে হোস্টেড এজেন্ট হিসেবে ডিপ্লয় করুন, অথবা Foundry prompt agent-এর সঙ্গে সংযুক্ত করুন। Prompt agent ব্যবহার করলে Foundry সেই এজেন্টের অর্কেস্ট্রেশন চালায়; আর হোস্টেড এজেন্ট ডিপ্লয় করলে আপনার কোড অর্কেস্ট্রেশনের দায়িত্বে থাকে এবং Foundry হোস্টিং পরিচালনা করে। দেখে নিন [পাঠ ০২-এ Microsoft এজেন্টের ধরনগুলো এক নজরে](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) যাতে আপনার ফ্রেমওয়ার্ক নির্বাচনকে রানটাইম ও হোস্টিংয়ের পছন্দ থেকে আলাদা করে বিবেচনা করতে পারেন।

## Microsoft Agent Framework-এর মূল ধারণা

### এজেন্ট

![Agent Framework](../../../translated_images/bn/agent-components.410a06daf87b4fef.webp)

**এজেন্ট তৈরি করা**

ইনফারেন্স সার্ভিস নির্ধারণ করে এজেন্ট তৈরি করা হয় (LLM প্রদানকারী), একটি
AI এজেন্টের অনুসরণ করার নির্দেশাবলির সেট এবং নির্ধারিত `name`.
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

Agent Framework-এ দুটি OpenAI ক্লায়েন্টও রয়েছে। এদের পার্থক্য হলো, তারা কোন
API-তে কল করে:

• **`OpenAIChatClient`**: Responses API ব্যবহার করে; এটি নতুন API, যা এই কোর্সে এজেন্ট ও টুলের জন্য ব্যবহৃত হয়।

• **`OpenAIChatCompletionClient`**: Chat Completions API ব্যবহার করে; এটি পুরোনো “বার্তা পাঠান, একটি বার্তা ফিরে পান” API, যা এখনও অনেক বিদ্যমান অ্যাপ ব্যবহার করে।

এই কোর্সে, উভয় ক্লায়েন্টই Microsoft Foundry-তে থাকা একটি মডেল ডিপ্লয়মেন্টের সঙ্গে সংযুক্ত হয়। এগুলোতে পাস করুন
এবং `azure_endpoint` ও `credential`, ব্যবহার করে `AZURE_OPENAI_ENDPOINT` এবং
`AZURE_OPENAI_DEPLOYMENT` মানগুলো [কোর্স সেটআপ নির্দেশিকা](../00-course-setup/README.md):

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

কোনটি বেছে নেবেন বুঝতে না পারলে, বেছে নিন `OpenAIChatClient`। `model` মানটি হলো
আপনার Foundry ডিপ্লয়মেন্টের নাম, তাই এটি অনুসরণ করে
[Foundry মডেল অবসরের সময়সূচি](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAI-এর সময়সূচির পরিবর্তে।

OpenAI-সামঞ্জস্যপূর্ণ Chat Completions এন্ডপয়েন্টের জন্য এর বেস URL ও মডেল নির্দিষ্ট করুন।
এই [MiniMax](https://platform.minimaxi.com/) উদাহরণটির জন্য এটিও প্রয়োজন `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A প্রোটোকল ব্যবহারকারী রিমোট এজেন্টের জন্য দেখুন [পাঠ ১১-এর A2A নমুনা](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**এজেন্ট চালানো**

ব্যবহার করুন `agent.run()` সম্পূর্ণ প্রতিক্রিয়া পেতে। আপডেট আসার সঙ্গে সঙ্গে পেতে চাইলে,
এর ওপর পুনরাবৃত্তি করুন `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

প্রতিটি এজেন্ট রানেও প্যারামিটার কাস্টমাইজ করার বিকল্প থাকতে পারে, যেমন `max_tokens` এজেন্ট যে মডেল ব্যবহার করে, `tools` এজেন্ট যে টুলগুলো কল করতে পারে এবং এমনকি `model` এজেন্টের জন্য ব্যবহৃতটিও

ব্যবহারকারীর কাজ সম্পন্ন করতে নির্দিষ্ট মডেল বা টুল প্রয়োজন হলে এটি কাজে লাগে।

**টুল**

এজেন্ট নির্ধারণের সময়ও টুল নির্ধারণ করা যায়:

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

ব্যবহার করুন `agent.create_session()` এবং প্রতিটি রানে একই সেশন পাস করুন, যাতে
বিভিন্ন ধাপে কথোপকথনের অবস্থা বজায় থাকে। সেশন ছাড়া চালানো কোনো রান পরবর্তী রানের সঙ্গে প্রসঙ্গ ভাগ করে না
।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

পরে ব্যবহারের জন্য সেশনটি সিরিয়ালাইজ করেও সংরক্ষণ করতে পারেন:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**এজেন্ট মিডলওয়্যার**

ব্যবহারকারীর কাজ সম্পন্ন করতে এজেন্টরা টুল ও LLM-এর সঙ্গে কাজ করে। কিছু পরিস্থিতিতে, এই পারস্পরিক ক্রিয়ার মাঝখানে আমরা কিছু চালাতে বা ট্র্যাক করতে চাই। এজেন্ট মিডলওয়্যার এটি করার সুযোগ দেয়:

*ফাংশন মিডলওয়্যার*

এই মিডলওয়্যার এজেন্ট ও ফাংশন/টুলের মধ্যে কোনো কাজ চালাতে দেয়, যেটি এজেন্ট কল করবে। উদাহরণস্বরূপ, ফাংশন কল লগ করতে চাইলে এটি ব্যবহার করা যেতে পারে।

নিচের কোডে `next` পরের মিডলওয়্যার, নাকি আসল ফাংশন কল হবে তা নির্ধারণ করে।

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*চ্যাট মিডলওয়্যার*

এই মিডলওয়্যার এজেন্ট ও LLM-এ পাঠানো অনুরোধের মধ্যে কোনো কাজ চালাতে বা লগ করতে দেয়।

এতে গুরুত্বপূর্ণ তথ্য থাকে, যেমন `messages` AI সার্ভিসে পাঠানো হচ্ছে এমন

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**এজেন্ট মেমরি**

এ [এজেন্ট মেমরি পাঠে](../13-agent-memory/README.md)আপনি দেখেছেন, মেমরি কেন গুরুত্বপূর্ণ:
এটি এজেন্টকে আপনার বলা কথা মনে রাখতে সাহায্য করে, ফলে আপনাকে বারবার একই কথা বলতে হয় না।
Microsoft Agent Framework মেমরির জন্য তিনটি ভিত্তি দেয়, যার প্রত্যেকটি
আগেরটির ওপর তৈরি। একসঙ্গে তিনটিই দরকার নেই। সেশন দিয়ে শুরু করুন এবং
আপনার এজেন্টের প্রয়োজন হলে বাকিগুলো যোগ করুন।

*সেশন দিয়ে স্বল্পমেয়াদি মেমরি*

একটি **সেশন** একটি কথোপকথনের ইতিহাস ধরে রাখে। এটিকে এজেন্টের
কথা বলার সময় ব্যবহৃত নোটপ্যাড হিসেবে ভাবুন। উপরের এজেন্ট সেশন অংশে আপনি সেশনের সঙ্গে পরিচিত হয়েছেন:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

অতিরিক্ত কিছু সেট আপ করার দরকার নেই। Agent Framework সেশনে বার্তাগুলো
আপনার জন্য সংরক্ষণ করে, একটি অন্তর্নির্মিত **ইতিহাস প্রদানকারী** (ব্যবহার করে—এটি বার্তা লোড ও সংরক্ষণ করে এমন একটি উপাদান)
যার নাম `InMemoryHistoryProvider`। আপনার প্রোগ্রাম চলা পর্যন্তই এই নোটপ্যাড থাকে।

*পরে ব্যবহারের জন্য কথোপকথন সংরক্ষণ*

অ্যাপ পুনরায় চালু হওয়ার পর কথোপকথন চালিয়ে যেতে, সেশনটি সংরক্ষণ করে আবার লোড করুন।
`to_dict()` ইতিহাসসহ সেশনটিকে সংরক্ষণযোগ্য সাধারণ ডেটায়, যেমন JSON-এ, রূপান্তর করে:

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
বার্তাগুলো থাকায় এজেন্ট “লিসবন” উত্তর দিতে পারে। বাস্তব অ্যাপে সাধারণত স্থানীয় ফাইলে না রেখে
প্রতিটি ব্যবহারকারীর জন্য একটি করে সংরক্ষিত সেশন ডেটাবেসে রাখা হয়।

*কনটেক্সট প্রোভাইডার দিয়ে দীর্ঘমেয়াদি মেমরি*

কখনও কখনও এজেন্টের কোনো তথ্য মনে রাখা উচিত *বিভিন্ন* কথোপকথন জুড়ে, যেমন কোনো
ভ্রমণকারীর পছন্দের আসন। একটি **কনটেক্সট প্রোভাইডার** এটি পরিচালনা করে। এটি একটি ছোট ক্লাস, যাতে রয়েছে
দুটি হুক, যেগুলো Agent Framework প্রতিটি রানে কল করে:

• **`before_run`**: মডেল কল করার আগে চলে। এজেন্টের কী মনে রাখা উচিত, যেমন “এই ভ্রমণকারী জানালার পাশের আসন পছন্দ করেন”—তা যোগ করতে এটি ব্যবহার করুন।

• **`after_run`**: মডেলের উত্তর দেওয়ার পরে চলে। মনে রাখার মতো নতুন তথ্য শনাক্ত করতে এটি ব্যবহার করুন।

এখানে একটি ছোট প্রোভাইডার দেওয়া হলো, যা এক ধরনের পছন্দ মনে রাখে:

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

এটি ব্যবহার করতে প্রোভাইডারটি পাস করুন `as_agent()` এবং একই `client` ব্যবহার করুন, যা আপনি এই পাঠের
শুরুতে তৈরি করেছিলেন:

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

দ্বিতীয় রানটি নতুন সেশন দিয়ে শুরু হয়, তাই এটি প্রথম কথোপকথন দেখতে পারে না। তবু
এজেন্ট জানালার পাশের আসনের পরামর্শ দেয়, কারণ `before_run` সংরক্ষিত পছন্দটি যোগ করেছে
এর নির্দেশাবলিতে। সেশনও আগের মতোই কাজ করে: আপনি নিজেরটি সরবরাহ না করলে Agent Framework স্বয়ংক্রিয়ভাবে
নিজস্ব ইতিহাস প্রদানকারী যোগ করে।

এই উদাহরণে সব ব্যবহারকারীর পছন্দ মেমরিতে রাখা হয়, যা শেখার জন্য ঠিক আছে।
বাস্তব অ্যাপে সেগুলো ডেটাবেসে ব্যবহারকারীভিত্তিকভাবে সংরক্ষণ করবেন। তৈরি-প্রস্তুত মেমরি সার্ভিসও
একইভাবে যুক্ত হয়। উদাহরণস্বরূপ, ঐচ্ছিক `agent-framework-mem0` প্যাকেজটি (লেখার সময়
প্রি-রিলিজ অবস্থায় ছিল) সরবরাহ করে `Mem0ContextProvider`, যা মেমরি সংরক্ষণ করে
[Mem0-তে](../13-agent-memory/README.md#mem0).

**এজেন্ট পর্যবেক্ষণযোগ্যতা**

নির্ভরযোগ্য ও রক্ষণাবেক্ষণযোগ্য agentic সিস্টেম তৈরিতে পর্যবেক্ষণযোগ্যতা গুরুত্বপূর্ণ। উন্নত পর্যবেক্ষণযোগ্যতার জন্য MAF ট্রেসিং ও মিটার সরবরাহ করতে OpenTelemetry-এর সঙ্গে সমন্বিত হয়।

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

MAF-এ কাজ সম্পন্ন করার জন্য পূর্বনির্ধারিত ধাপসমৃদ্ধ ওয়ার্কফ্লো রয়েছে, যেখানে সেই ধাপগুলোর উপাদান হিসেবে AI এজেন্ট যুক্ত করা যায়।

ওয়ার্কফ্লো বিভিন্ন উপাদান দিয়ে তৈরি, যা নিয়ন্ত্রণ প্রবাহ আরও ভালোভাবে পরিচালনা করতে দেয়। ওয়ার্কফ্লো আরও সম্ভব করে **মাল্টি-এজেন্ট অর্কেস্ট্রেশন** এবং **চেকপয়েন্টিং** ওয়ার্কফ্লোর অবস্থা সংরক্ষণের জন্য।

একটি ওয়ার্কফ্লোর মূল উপাদানগুলো হলো:

**এক্সিকিউটর**

এক্সিকিউটর ইনপুট বার্তা গ্রহণ করে, নির্ধারিত কাজ সম্পাদন করে এবং তারপর একটি আউটপুট বার্তা তৈরি করে। এর মাধ্যমে বৃহত্তর কাজটি সম্পন্ন করার দিকে ওয়ার্কফ্লো এগিয়ে যায়। এক্সিকিউটর AI এজেন্ট বা কাস্টম লজিক—যেকোনোটি হতে পারে।

**এজ**

ওয়ার্কফ্লোতে বার্তার প্রবাহ নির্ধারণ করতে এজ ব্যবহার করা হয়। এগুলো হতে পারে:

*সরাসরি এজ* - এক্সিকিউটরগুলোর মধ্যে সরল এক-থেকে-এক সংযোগ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*শর্তসাপেক্ষ এজ* - নির্দিষ্ট শর্ত পূরণ হলে সক্রিয় হয়। উদাহরণস্বরূপ, হোটেলের ঘর পাওয়া না গেলে কোনো এক্সিকিউটর অন্য বিকল্পের পরামর্শ দিতে পারে।

*সুইচ-কেস এজ* - নির্ধারিত শর্তের ভিত্তিতে বার্তা বিভিন্ন এক্সিকিউটরের কাছে পাঠায়। উদাহরণস্বরূপ, ভ্রমণকারী গ্রাহকের অগ্রাধিকারমূলক অ্যাক্সেস থাকলে তার কাজ অন্য ওয়ার্কফ্লোর মাধ্যমে পরিচালিত হবে।

*ফ্যান-আউট এজ* - একটি বার্তা একাধিক গন্তব্যে পাঠায়।

*ফ্যান-ইন এজ* - বিভিন্ন এক্সিকিউটরের একাধিক বার্তা সংগ্রহ করে একটি গন্তব্যে পাঠায়।

**ইভেন্ট**

ওয়ার্কফ্লোর আরও ভালো পর্যবেক্ষণযোগ্যতার জন্য MAF কার্যসম্পাদনের সময় ব্যবহারের অন্তর্নির্মিত ইভেন্ট দেয়, যেমন:

- `WorkflowStartedEvent`  - ওয়ার্কফ্লো কার্যকর করা শুরু হয়
- `WorkflowOutputEvent` - ওয়ার্কফ্লো আউটপুট তৈরি করে
- `WorkflowErrorEvent` - ওয়ার্কফ্লোতে ত্রুটি দেখা দেয়
- `ExecutorInvokeEvent`  - এক্সিকিউটর প্রক্রিয়াকরণ শুরু করে
- `ExecutorCompleteEvent`  - এক্সিকিউটর প্রক্রিয়াকরণ শেষ করে
- `RequestInfoEvent` - একটি অনুরোধ পাঠানো হয়

## উন্নত MAF প্যাটার্ন

উপরের অংশগুলোতে Microsoft Agent Framework-এর মূল ধারণাগুলো আলোচনা করা হয়েছে। আরও জটিল এজেন্ট তৈরি করার সময় বিবেচনা করার মতো কিছু উন্নত প্যাটার্ন হলো:

- **মিডলওয়্যার সংযোজন**: একাধিক মিডলওয়্যার হ্যান্ডলার শৃঙ্খলাবদ্ধ করুন (লগিং, অথেনটিকেশন, রেট-লিমিটিং) এজেন্টের আচরণ সূক্ষ্মভাবে নিয়ন্ত্রণ করতে ফাংশন ও চ্যাট মিডলওয়্যার ব্যবহার করে।
- **ওয়ার্কফ্লো চেকপয়েন্টিং**: দীর্ঘক্ষণ চলা এজেন্ট প্রক্রিয়া সংরক্ষণ ও পুনরায় শুরু করতে ওয়ার্কফ্লো ইভেন্ট ও সিরিয়ালাইজেশন ব্যবহার করুন।
- **গতিশীল টুল নির্বাচন**: প্রতি কোয়েরিতে কেবল প্রাসঙ্গিক টুলগুলো দেখাতে টুলের বর্ণনার ওপর RAG-কে MAF-এর টুল রেজিস্ট্রেশনের সঙ্গে একত্র করুন।
- **মাল্টি-এজেন্ট হস্তান্তর**: বিশেষায়িত এজেন্টগুলোর মধ্যে কাজ হস্তান্তর অর্কেস্ট্রেট করতে ওয়ার্কফ্লো এজ ও শর্তসাপেক্ষ রাউটিং ব্যবহার করুন।

## হোস্টিং LangChain / Microsoft Foundry-তে LangGraph এজেন্ট

Microsoft Agent Framework হলো **ফ্রেমওয়ার্ক-সমন্বয়যোগ্য** — আপনাকে MAF দিয়ে লেখা এজেন্টেই সীমাবদ্ধ থাকতে হবে না। আপনার যদি আগে থেকেই তৈরি কোনো এজেন্ট থাকে **LangChain** অথবা **LangGraph**, তাহলে সেটিকে চালাতে পারেন একটি **Microsoft Foundry hosted agent** হিসেবে, যাতে Foundry আপনার হয়ে রানটাইম, সেশন, স্কেলিং, পরিচয় এবং প্রোটোকল এন্ডপয়েন্ট পরিচালনা করে, আর আপনার এজেন্টের লজিক LangGraph-এ থাকে।

এটি করা হয় `langchain_azure_ai.agents.hosting` প্যাকেজের মাধ্যমে, যা Foundry hosted agent-রা যে একই প্রোটোকল ব্যবহার করে সেগুলোর মাধ্যমে কম্পাইল করা LangGraph গ্রাফকে উন্মুক্ত করে।

**১. হোস্টিং এক্সট্রা ইনস্টল করুন:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

এই `hosting` এক্সট্রাটি Foundry প্রোটোকল লাইব্রেরিগুলো ইনস্টল করে: `azure-ai-agentserver-responses` (OpenAI-সামঞ্জস্যপূর্ণ `/responses` এন্ডপয়েন্টটি) এবং `azure-ai-agentserver-invocations` (সাধারণ `/invocations` এন্ডপয়েন্টটি).

**২. হোস্টিং প্রোটোকল বেছে নিন:**

| প্রোটোকল | হোস্ট ক্লাস | এন্ডপয়েন্ট | কখন ব্যবহার করবেন |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | আপনার OpenAI-সামঞ্জস্যপূর্ণ চ্যাট, স্ট্রিমিং, প্রতিক্রিয়ার ইতিহাস এবং কথোপকথনের থ্রেডিং দরকার—কথোপকথনভিত্তিক এজেন্টের জন্য এটিই প্রস্তাবিত ডিফল্ট। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | আপনার কাস্টম JSON কাঠামো, ওয়েবহুক-ধাঁচের এন্ডপয়েন্ট অথবা কথোপকথনবহির্ভূত প্রসেসিং দরকার। |

যেহেতু **Responses API হলো Foundry-তে এজেন্টধর্মী ডেভেলপমেন্টের প্রাথমিক API**, তাই শুরু করুন `ResponsesHostServer` দিয়ে—বেশিরভাগ এজেন্টের জন্য।

**৩. পরিবেশ ভেরিয়েবল কনফিগার করুন** (`az login` প্রথমে, যাতে `DefaultAzureCredential` প্রমাণীকরণ করতে পারে):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

এজেন্টটি পরে Foundry-তে hosted agent হিসেবে চললে, প্ল্যাটফর্ম `FOUNDRY_PROJECT_ENDPOINT` স্বয়ংক্রিয়ভাবে সেট করে।

**৪. Responses প্রোটোকলের মাধ্যমে LangGraph এজেন্ট উন্মুক্ত করুন:**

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

স্থানীয়ভাবে এটি চালান `python main.py`, তারপর Responses অনুরোধ পাঠান `http://localhost:8088/responses`.

**মূল আচরণগুলো:**

- **কথোপকথন**: ক্লায়েন্টরা পাঠিয়ে কথোপকথন চালিয়ে যেতে পারে `previous_response_id` অথবা একটি `conversation` ID। আপনার গ্রাফ LangGraph checkpointer দিয়ে কম্পাইল করা হলে, Foundry কথোপকথনের অবস্থা checkpoint-এর সঙ্গে যুক্ত করে (প্রোডাকশনে টেকসই checkpointer ব্যবহার করুন; `MemorySaver` স্থানীয় পরীক্ষার জন্য যথেষ্ট।).
- **মানব-ইন-দ্য-লুপ**: আপনার গ্রাফ LangGraph ব্যবহার করলে `interrupt()`, `ResponsesHostServer` মুলতুবি interrupt-টিকে Responses `function_call` / `mcp_approval_request` আইটেম হিসেবে প্রকাশ করে, এবং ক্লায়েন্টরা মিলে যাওয়া একটি দিয়ে কাজ চালিয়ে যায় `function_call_output` / `mcp_approval_response`.
- **Foundry-তে স্থাপন**: এই স্থানীয় `ResponsesHostServer` উদাহরণটি একা Foundry স্থাপনার টেমপ্লেট নয়। প্রকৃত স্থাপনার জন্য, বর্তমান [hosted-agent দ্রুতশুরুর নির্দেশিকা](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)বেছে নিন, এর LangChain/LangGraph পথটি নির্বাচন করুন এবং রক্ষণাবেক্ষণ করা [Foundry hosted-agent নমুনাটি](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ব্যবহার করুন। স্থাপনার জন্য **Foundry Project Manager** ভূমিকা এবং প্রকল্প-সংক্রান্ত অতিরিক্ত পূর্বশর্ত প্রয়োজন; রিসোর্স তৈরি করার আগে টেমপ্লেটটি পর্যালোচনা করুন।

এই উদাহরণটির স্থানীয়ভাবে চালানো যায় এমন সংস্করণ রয়েছে [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)-এ। Invocations প্রোটোকল, কাস্টম অনুরোধ স্কিমা এবং সমস্যা সমাধানসহ LangGraph হোস্টিংয়ের সম্পূর্ণ নির্দেশিকার জন্য দেখুন [LangGraph এজেন্টকে Foundry hosted agent হিসেবে হোস্ট করুন](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## কোডের নমুনা 

Microsoft Agent Framework-এর কোডের নমুনাগুলো এই রিপোজিটরিতে রয়েছে `xx-python-agent-framework` এবং `xx-dotnet-agent-framework` ফাইলগুলোতে।

## Microsoft Agent Framework সম্পর্কে আরও প্রশ্ন আছে?

যোগ দিন [Microsoft Foundry Discord-এ](https://discord.com/invite/ATgtXmAS5D) অন্যান্য শিক্ষার্থীদের সঙ্গে পরিচিত হতে, অফিস আওয়ারে অংশ নিতে এবং AI এজেন্ট-সংক্রান্ত প্রশ্নের উত্তর পেতে।
## আগের পাঠ

[AI এজেন্টের মেমোরি](../13-agent-memory/README.md)

## পরের পাঠ

[কম্পিউটার ব্যবহারের এজেন্ট তৈরি (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->