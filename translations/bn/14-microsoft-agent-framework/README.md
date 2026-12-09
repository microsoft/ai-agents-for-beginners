# Microsoft Agent Framework অন্বেষণ

![Agent Framework](../../../translated_images/bn/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ভূমিকা

এই পাঠে আলোচনা করা হবে:

- Microsoft Agent Framework বোঝা: মূল বৈশিষ্ট্য ও মূল্য  
- Microsoft Agent Framework-এর মূল ধারণাগুলো অন্বেষণ
- উন্নত MAF প্যাটার্ন: ওয়ার্কফ্লো, মিডলওয়্যার এবং মেমরি

## শেখার লক্ষ্য

এই পাঠ সম্পন্ন করার পর, আপনি জানতে পারবেন কীভাবে:

- Microsoft Agent Framework ব্যবহার করে প্রোডাকশন-প্রস্তুত AI এজেন্ট তৈরি করতে হয়
- আপনার এজেন্টিক ব্যবহারের ক্ষেত্রে Microsoft Agent Framework-এর মূল বৈশিষ্ট্যগুলো প্রয়োগ করতে হয়
- ওয়ার্কফ্লো, মিডলওয়্যার এবং অবজারভেবিলিটিসহ উন্নত প্যাটার্ন ব্যবহার করতে হয়

## কোডের নমুনা 

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)-এর কোডের নমুনাগুলো এই রিপোজিটরির `xx-python-agent-framework` এবং `xx-dotnet-agent-framework` ফাইলের মধ্যে পাওয়া যাবে।

## Microsoft Agent Framework বোঝা

![Framework Intro](../../../translated_images/bn/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) হলো AI এজেন্ট তৈরির জন্য Microsoft-এর সমন্বিত ফ্রেমওয়ার্ক। এটি প্রোডাকশন এবং গবেষণা—উভয় পরিবেশে দেখা যায় এমন বিভিন্ন ধরনের এজেন্টিক ব্যবহারের ক্ষেত্রে কাজ করার নমনীয়তা দেয়, যার মধ্যে রয়েছে:

- **ধারাবাহিক এজেন্ট অর্কেস্ট্রেশন**—যেসব পরিস্থিতিতে ধাপে ধাপে ওয়ার্কফ্লো প্রয়োজন।
- **সমকালীন অর্কেস্ট্রেশন**—যেসব পরিস্থিতিতে এজেন্টদের একই সময়ে কাজ সম্পন্ন করতে হয়।
- **গ্রুপ চ্যাট অর্কেস্ট্রেশন**—যেসব পরিস্থিতিতে এজেন্টরা একটি কাজে একসঙ্গে সহযোগিতা করতে পারে।
- **হ্যান্ডঅফ অর্কেস্ট্রেশন**—যেসব পরিস্থিতিতে উপকাজগুলো সম্পন্ন হওয়ার সঙ্গে সঙ্গে এজেন্টরা একে অপরের কাছে কাজ হস্তান্তর করে।
- **ম্যাগনেটিক অর্কেস্ট্রেশন**—যেসব পরিস্থিতিতে একজন ম্যানেজার এজেন্ট কাজের তালিকা তৈরি ও সংশোধন করে এবং কাজটি সম্পন্ন করার জন্য সাবএজেন্টদের সমন্বয় পরিচালনা করে।

প্রোডাকশনে AI এজেন্ট সরবরাহ করার জন্য MAF-এ আরও রয়েছে:

- **অবজারভেবিলিটি**—OpenTelemetry ব্যবহার করে, যেখানে AI এজেন্টের প্রতিটি কার্যক্রম—যেমন টুল কল, অর্কেস্ট্রেশনের ধাপ, রিজনিং প্রবাহ এবং পারফরম্যান্স পর্যবেক্ষণ—Microsoft Foundry ড্যাশবোর্ডের মাধ্যমে দেখা যায়।
- **নিরাপত্তা**—Microsoft Foundry-তে এজেন্টগুলোকে নেটিভভাবে হোস্ট করার মাধ্যমে, যাতে ভূমিকা-ভিত্তিক অ্যাক্সেস, ব্যক্তিগত ডেটা ব্যবস্থাপনা এবং অন্তর্নির্মিত কনটেন্ট সুরক্ষার মতো নিরাপত্তা নিয়ন্ত্রণ অন্তর্ভুক্ত রয়েছে।
- **স্থায়িত্ব**—এজেন্ট থ্রেড এবং ওয়ার্কফ্লো থামানো, আবার শুরু করা এবং ত্রুটি থেকে পুনরুদ্ধার করা যায়, যা দীর্ঘ সময় ধরে চলা প্রক্রিয়া চালাতে সক্ষম করে।
- **নিয়ন্ত্রণ**—হিউম্যান-ইন-দ্য-লুপ ওয়ার্কফ্লো সমর্থিত, যেখানে কাজগুলোকে মানুষের অনুমোদন প্রয়োজন বলে চিহ্নিত করা হয়।

Microsoft Agent Framework আন্তঃকার্যক্ষমতার ওপরও গুরুত্ব দেয়:

- **ক্লাউড-নিরপেক্ষ হওয়া**—এজেন্ট কনটেইনারে, অন-প্রেমিসে এবং একাধিক ভিন্ন ক্লাউডে চলতে পারে।
- **প্রোভাইডার-নিরপেক্ষ হওয়া**—Azure OpenAI এবং OpenAI-সহ আপনার পছন্দের SDK ব্যবহার করে এজেন্ট তৈরি করা যায়।
- **ওপেন স্ট্যান্ডার্ড একীভূত করা**—অন্যান্য এজেন্ট এবং টুল খুঁজে পেতে ও ব্যবহার করতে এজেন্টরা Agent-to-Agent(A2A) এবং Model Context Protocol (MCP)-এর মতো প্রোটোকল ব্যবহার করতে পারে।
- **প্লাগইন ও কানেক্টর**—Microsoft Fabric, SharePoint, Pinecone এবং Qdrant-এর মতো ডেটা ও মেমরি পরিষেবার সঙ্গে সংযোগ স্থাপন করা যায়।

Microsoft Agent Framework-এর কয়েকটি মূল ধারণায় এই বৈশিষ্ট্যগুলো কীভাবে প্রয়োগ করা হয়, তা দেখা যাক।

আপনার Microsoft Agent Framework কোড স্থানীয়ভাবে চালান, হোস্টেড এজেন্ট হিসেবে Microsoft Foundry-তে ডেপ্লয় করুন, অথবা Foundry প্রম্পট এজেন্টের সঙ্গে সংযুক্ত করুন। প্রম্পট এজেন্ট ব্যবহার করলে Foundry সেই এজেন্টের অর্কেস্ট্রেশন চালায়; হোস্টেড এজেন্ট ডেপ্লয় করলে আপনার কোড অর্কেস্ট্রেশনের দায়িত্বে থাকে, আর Foundry হোস্টিং পরিচালনা করে। ফ্রেমওয়ার্ক নির্বাচনকে রানটাইম এবং হোস্টিং নির্বাচনের থেকে আলাদা করতে [পাঠ ০২-এ Microsoft এজেন্টের ধরন এক নজরে দেখুন](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)।

## Microsoft Agent Framework-এর মূল ধারণা

### এজেন্ট

![Agent Framework](../../../translated_images/bn/agent-components.410a06daf87b4fef.webp)

**এজেন্ট তৈরি**

ইনফারেন্স পরিষেবা (LLM প্রোভাইডার) নির্ধারণ করে, AI এজেন্টের অনুসরণের জন্য
নির্দেশাবলির একটি সেট তৈরি করে এবং একটি `name` নির্ধারণ করে এজেন্ট তৈরি করা হয়।
উদাহরণগুলো চালানোর আগে কোর্সের নির্ভরতা ইনস্টল করুন এবং আপনার Microsoft Foundry প্রজেক্ট কনফিগার করুন
[কোর্স সেটআপ নির্দেশিকা](../00-course-setup/README.md) অনুসরণ করে।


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

স্বতন্ত্র Azure OpenAI এন্ডপয়েন্টের জন্য [পাঠ ২-এর Azure OpenAI নমুনা](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) দেখুন।
OpenAI-ও ব্যবহার করলে, আপনার পরিবেশে `OPENAI_API_KEY` সেট করুন। `OpenAIChatClient`
Responses API ব্যবহার করে এবং `OpenAIChatCompletionClient` Chat Completions API ব্যবহার করে।

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-সামঞ্জস্যপূর্ণ Chat Completions এন্ডপয়েন্টের জন্য এর বেস URL এবং মডেল নির্দিষ্ট করুন।
এই [MiniMax](https://platform.minimaxi.com/) উদাহরণের জন্য `MINIMAX_API_KEY`-ও প্রয়োজন।

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A প্রোটোকল ব্যবহারকারী রিমোট এজেন্টের জন্য [পাঠ ১১-এর A2A নমুনা](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb) দেখুন।

**এজেন্ট চালানো**

সম্পূর্ণ প্রতিক্রিয়ার জন্য `agent.run()` ব্যবহার করুন। আপডেট আসার সঙ্গে সঙ্গে পেতে,
`agent.run(..., stream=True)`-এর ওপর ইটারেট করুন।

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

প্রতিটি এজেন্ট রানেও প্যারামিটার কাস্টমাইজ করার বিকল্প থাকতে পারে—যেমন এজেন্টের ব্যবহৃত `max_tokens`, এজেন্ট যে `tools` কল করতে পারে, এমনকি এজেন্টের জন্য ব্যবহৃত `model` নিজেও।

ব্যবহারকারীর কাজ সম্পন্ন করার জন্য নির্দিষ্ট মডেল বা টুলের প্রয়োজন হলে এটি কাজে লাগে।

**টুল**

এজেন্ট নির্ধারণের সময় টুল সংজ্ঞায়িত করা যায়:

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

`agent.create_session()` ব্যবহার করুন এবং কথোপকথনের অবস্থা বিভিন্ন ধাপে ধরে রাখতে
প্রতিটি রানে একই সেশন পাস করুন। সেশন ছাড়া চালানো কোনো রান পরবর্তী রানের
সঙ্গে প্রসঙ্গ ভাগ করে না।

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

ব্যবহারকারীর কাজ সম্পন্ন করতে এজেন্ট টুল এবং LLM-এর সঙ্গে মিথস্ক্রিয়া করে। কিছু পরিস্থিতিতে, আমরা এই মিথস্ক্রিয়াগুলোর মাঝখানে কোনো কাজ সম্পাদন বা ট্র্যাক করতে চাই। এজেন্ট মিডলওয়্যার আমাদের তা করতে সাহায্য করে:

*ফাংশন মিডলওয়্যার*

এই মিডলওয়্যার এজেন্ট এবং তার কল করা ফাংশন/টুলের মাঝখানে কোনো কাজ সম্পাদন করতে দেয়। ফাংশন কলে লগিং করতে চাইলে এটি ব্যবহার করা যেতে পারে।

নিচের কোডে `next` নির্ধারণ করে পরবর্তী মিডলওয়্যার নাকি আসল ফাংশনটি কল করা হবে।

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

এই মিডলওয়্যার এজেন্ট এবং LLM-এ পাঠানো অনুরোধগুলোর মাঝখানে কোনো কাজ সম্পাদন বা লগ করতে দেয়।

এতে AI পরিষেবায় পাঠানো `messages`-এর মতো গুরুত্বপূর্ণ তথ্য থাকে।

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

`Agentic Memory` পাঠে আলোচনা করা হয়েছে, বিভিন্ন প্রসঙ্গে এজেন্টকে কাজ করতে সক্ষম করার জন্য মেমরি একটি গুরুত্বপূর্ণ উপাদান। MAF-এ বিভিন্ন ধরনের মেমরি রয়েছে:

*ইন-মেমরি স্টোরেজ*

অ্যাপ্লিকেশন চলাকালীন সেশনে সংরক্ষিত মেমরিই হলো এটি।

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*স্থায়ী বার্তা*

বিভিন্ন সেশনের কথোপকথনের ইতিহাস সংরক্ষণের সময় এই মেমরি ব্যবহার করা হয়। এটি `chat_message_store_factory` ব্যবহার করে সংজ্ঞায়িত করা হয়:

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*ডাইনামিক মেমরি*

এজেন্ট চালানোর আগে এই মেমরি প্রসঙ্গে যোগ করা হয়। এই মেমরিগুলো mem0-এর মতো বাহ্যিক পরিষেবায় সংরক্ষণ করা যায়:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**এজেন্ট অবজারভেবিলিটি**

নির্ভরযোগ্য ও রক্ষণাবেক্ষণযোগ্য এজেন্টিক সিস্টেম তৈরির জন্য অবজারভেবিলিটি গুরুত্বপূর্ণ। উন্নত অবজারভেবিলিটির জন্য ট্রেসিং এবং মিটার সরবরাহ করতে MAF OpenTelemetry-এর সঙ্গে একীভূত হয়।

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

MAF কোনো কাজ সম্পন্ন করার জন্য পূর্বনির্ধারিত ধাপসম্বলিত ওয়ার্কফ্লো সরবরাহ করে, যেখানে ওই ধাপগুলোর উপাদান হিসেবে AI এজেন্ট অন্তর্ভুক্ত থাকে।

ওয়ার্কফ্লো বিভিন্ন উপাদান দিয়ে তৈরি, যা নিয়ন্ত্রণ প্রবাহ আরও ভালোভাবে পরিচালনা করতে দেয়। ওয়ার্কফ্লো **মাল্টি-এজেন্ট অর্কেস্ট্রেশন** এবং ওয়ার্কফ্লোর অবস্থা সংরক্ষণের জন্য **চেকপয়েন্টিং**-ও সক্ষম করে।

ওয়ার্কফ্লোর মূল উপাদানগুলো হলো:

**এক্সিকিউটর**

এক্সিকিউটর ইনপুট বার্তা গ্রহণ করে, নির্ধারিত কাজ সম্পাদন করে এবং এরপর একটি আউটপুট বার্তা তৈরি করে। এর মাধ্যমে বৃহত্তর কাজটি সম্পন্ন করার দিকে ওয়ার্কফ্লো এগিয়ে যায়। এক্সিকিউটর AI এজেন্ট বা কাস্টম লজিক—যেকোনোটি হতে পারে।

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

*শর্তাধীন এজ* - নির্দিষ্ট শর্ত পূরণ হলে সক্রিয় হয়। উদাহরণস্বরূপ, হোটেলের কক্ষ পাওয়া না গেলে একজন এক্সিকিউটর অন্য বিকল্প প্রস্তাব করতে পারে।

*সুইচ-কেস এজ* - নির্ধারিত শর্তের ভিত্তিতে বার্তাগুলোকে বিভিন্ন এক্সিকিউটরের কাছে পাঠায়। উদাহরণস্বরূপ, কোনো ভ্রমণকারীর অগ্রাধিকারভিত্তিক অ্যাক্সেস থাকলে তার কাজ অন্য ওয়ার্কফ্লোর মাধ্যমে পরিচালিত হবে।

*ফ্যান-আউট এজ* - একটি বার্তা একাধিক লক্ষ্যে পাঠায়।

*ফ্যান-ইন এজ* - বিভিন্ন এক্সিকিউটর থেকে একাধিক বার্তা সংগ্রহ করে একটি লক্ষ্যে পাঠায়।

**ইভেন্ট**

ওয়ার্কফ্লোর অবজারভেবিলিটি উন্নত করতে, MAF-এ এক্সিকিউশনের জন্য বিল্ট-ইন ইভেন্ট রয়েছে, যার মধ্যে আছে:

- `WorkflowStartedEvent`  - ওয়ার্কফ্লো এক্সিকিউশন শুরু হয়
- `WorkflowOutputEvent` - ওয়ার্কফ্লো একটি আউটপুট তৈরি করে
- `WorkflowErrorEvent` - ওয়ার্কফ্লোতে একটি ত্রুটি দেখা দেয়
- `ExecutorInvokeEvent`  - এক্সিকিউটর প্রক্রিয়াকরণ শুরু করে
- `ExecutorCompleteEvent`  -  এক্সিকিউটর প্রক্রিয়াকরণ শেষ করে
- `RequestInfoEvent` - একটি অনুরোধ পাঠানো হয়

## উন্নত MAF প্যাটার্ন

উপরের অংশগুলোতে Microsoft Agent Framework-এর মূল ধারণাগুলো আলোচনা করা হয়েছে। আরও জটিল এজেন্ট তৈরি করার সময় বিবেচনা করার মতো কয়েকটি উন্নত প্যাটার্ন এখানে দেওয়া হলো:

- **মিডলওয়্যার কম্পোজিশন**: এজেন্টের আচরণ সূক্ষ্মভাবে নিয়ন্ত্রণ করতে ফাংশন এবং চ্যাট মিডলওয়্যার ব্যবহার করে একাধিক মিডলওয়্যার হ্যান্ডলার (লগিং, প্রমাণীকরণ, রেট-লিমিটিং) চেইন করুন।
- **ওয়ার্কফ্লো চেকপয়েন্টিং**: দীর্ঘ সময় ধরে চলা এজেন্ট প্রক্রিয়া সংরক্ষণ ও পুনরায় চালু করতে ওয়ার্কফ্লো ইভেন্ট এবং সিরিয়ালাইজেশন ব্যবহার করুন।
- **ডাইনামিক টুল নির্বাচন**: প্রতিটি কোয়েরির জন্য কেবল প্রাসঙ্গিক টুলগুলো দেখাতে টুলের বিবরণের ওপর RAG-কে MAF-এর টুল রেজিস্ট্রেশনের সঙ্গে মিলিয়ে ব্যবহার করুন।
- **মাল্টি-এজেন্ট হ্যান্ডঅফ**: বিশেষায়িত এজেন্টগুলোর মধ্যে কাজ হস্তান্তর পরিচালনা করতে ওয়ার্কফ্লো এজ এবং শর্তাধীন রাউটিং ব্যবহার করুন।

## Microsoft Foundry-তে LangChain / LangGraph এজেন্ট হোস্ট করা

Microsoft Agent Framework **ফ্রেমওয়ার্ক-আন্তঃকার্যক্ষম**—আপনি শুধু MAF দিয়ে লেখা এজেন্টেই সীমাবদ্ধ নন। আগে থেকে **LangChain** বা **LangGraph** দিয়ে তৈরি এজেন্ট থাকলে, সেটিকে **Microsoft Foundry হোস্টেড এজেন্ট** হিসেবে চালাতে পারেন। এতে Foundry আপনার জন্য রানটাইম, সেশন, স্কেলিং, পরিচয় এবং প্রোটোকল এন্ডপয়েন্ট পরিচালনা করবে, আর আপনার এজেন্টের লজিক LangGraph-এই থাকবে।

এটি `langchain_azure_ai.agents.hosting` প্যাকেজ ব্যবহার করে করা হয়, যা কম্পাইল করা LangGraph গ্রাফকে Foundry হোস্টেড এজেন্টের ব্যবহৃত একই প্রোটোকলের মাধ্যমে উন্মুক্ত করে।

**১. হোস্টিং এক্সট্রা ইনস্টল করুন:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` এক্সট্রাটি Foundry প্রোটোকল লাইব্রেরিগুলো ইনস্টল করে: `azure-ai-agentserver-responses` (OpenAI-সামঞ্জস্যপূর্ণ `/responses` এন্ডপয়েন্ট) এবং `azure-ai-agentserver-invocations` (সাধারণ `/invocations` এন্ডপয়েন্ট)।

**২. হোস্টিং প্রোটোকল বেছে নিন:**

| প্রোটোকল | হোস্ট ক্লাস | এন্ডপয়েন্ট | কখন ব্যবহার করবেন |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-সামঞ্জস্যপূর্ণ চ্যাট, স্ট্রিমিং, প্রতিক্রিয়ার ইতিহাস এবং কথোপকথনের থ্রেডিং চাইলে—কথোপকথনমূলক এজেন্টের জন্য এটিই প্রস্তাবিত ডিফল্ট। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | কাস্টম JSON কাঠামো, ওয়েবহুক-ধাঁচের এন্ডপয়েন্ট বা কথোপকথনবহির্ভূত প্রক্রিয়াকরণ প্রয়োজন হলে। |

যেহেতু **Foundry-তে এজেন্ট-ধাঁচের ডেভেলপমেন্টের জন্য Responses API-ই প্রধান API**, তাই অধিকাংশ এজেন্টের জন্য `ResponsesHostServer` দিয়ে শুরু করুন।

**৩. এনভায়রনমেন্ট ভেরিয়েবল কনফিগার করুন** (প্রথমে `az login`, যাতে `DefaultAzureCredential` প্রমাণীকরণ করতে পারে):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

পরে Foundry-তে হোস্টেড এজেন্ট হিসেবে এজেন্টটি চলার সময় প্ল্যাটফর্ম স্বয়ংক্রিয়ভাবে `FOUNDRY_PROJECT_ENDPOINT` যোগ করে।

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

`python main.py` দিয়ে এটি স্থানীয়ভাবে চালান, তারপর `http://localhost:8088/responses`-এ একটি Responses অনুরোধ পাঠান।

**মূল আচরণ:**

- **কথোপকথন**: ক্লায়েন্টরা `previous_response_id` বা `conversation` আইডি পাস করে কথোপকথন চালিয়ে যেতে পারে। আপনার গ্রাফ LangGraph চেকপয়েন্টার দিয়ে কম্পাইল করা থাকলে, Foundry কথোপকথনের অবস্থা চেকপয়েন্টের সঙ্গে যুক্ত করে (প্রোডাকশনে স্থায়ী চেকপয়েন্টার ব্যবহার করুন; স্থানীয় পরীক্ষার জন্য `MemorySaver` যথেষ্ট)।
- **হিউম্যান-ইন-দ্য-লুপ**: আপনার গ্রাফে LangGraph `interrupt()` ব্যবহার করা হলে, `ResponsesHostServer` মুলতুবি থাকা ইন্টারাপ্টকে Responses `function_call` / `mcp_approval_request` আইটেম হিসেবে প্রকাশ করে এবং ক্লায়েন্টরা সংশ্লিষ্ট `function_call_output` / `mcp_approval_response` দিয়ে পুনরায় শুরু করে।
- **Foundry-তে ডেপ্লয়**: এই স্থানীয় `ResponsesHostServer` উদাহরণটি একা Foundry ডেপ্লয়মেন্ট টেমপ্লেট নয়। প্রকৃত ডেপ্লয়মেন্টের জন্য বর্তমান [হোস্টেড-এজেন্ট কুইকস্টার্ট](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) অনুসরণ করুন, এর LangChain/LangGraph পথ বেছে নিন এবং রক্ষণাবেক্ষণাধীন [Foundry হোস্টেড-এজেন্ট নমুনা](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ব্যবহার করুন। ডেপ্লয়মেন্টের জন্য **Foundry Project Manager** ভূমিকা এবং প্রজেক্টের অতিরিক্ত পূর্বশর্ত প্রয়োজন; রিসোর্স প্রভিশন করার আগে টেমপ্লেটটি পর্যালোচনা করুন।

এই উদাহরণের একটি চালানো যায় এমন স্থানীয় সংস্করণ [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)-এ রয়েছে। Invocations প্রোটোকল, কাস্টম রিকোয়েস্ট স্কিমা এবং সমস্যা সমাধানসহ LangGraph হোস্টিংয়ের সম্পূর্ণ নির্দেশিকার জন্য, [Foundry-তে LangGraph এজেন্টকে হোস্টেড এজেন্ট হিসেবে হোস্ট করুন](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) দেখুন।

## কোডের নমুনা 

Microsoft Agent Framework-এর কোডের নমুনাগুলো এই রিপোজিটরিতে `xx-python-agent-framework` এবং `xx-dotnet-agent-framework` ফাইলের অধীনে পাওয়া যাবে।

## Microsoft Agent Framework সম্পর্কে আরও প্রশ্ন আছে?

অন্যান্য শিক্ষার্থীদের সঙ্গে পরিচিত হতে, অফিস আওয়ারে অংশ নিতে এবং আপনার AI Agents-সংক্রান্ত প্রশ্নের উত্তর পেতে [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)-এ যোগ দিন।
## আগের পাঠ

[AI এজেন্টের জন্য মেমরি](../13-agent-memory/README.md)

## পরবর্তী পাঠ

[কম্পিউটার ব্যবহারকারী এজেন্ট (CUA) তৈরি করা](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->