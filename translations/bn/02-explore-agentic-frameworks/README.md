[![AI এজেন্ট ফ্রেমওয়ার্ক অনুসন্ধান](../../../translated_images/bn/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(ভিডিওটি দেখার জন্য উপরের ছবিটি ক্লিক করুন)_

# AI এজেন্ট ফ্রেমওয়ার্ক অনুসন্ধান

AI এজেন্ট ফ্রেমওয়ার্কগুলি এমন সফটওয়্যার প্ল্যাটফর্ম যা AI এজেন্ট তৈরি, প্রয়োগ এবং পরিচালনাকে সহজ করে তোলে। এই ফ্রেমওয়ার্কগুলি ডেভেলপারদের জন্য পূর্বনির্মিত উপাদান, বিমূর্ততা এবং সরঞ্জাম সরবরাহ করে যা জটিল AI সিস্টেমের উন্নয়নকে দ্রুততর করে।

এই ফ্রেমওয়ার্কগুলি AI এজেন্ট উন্নয়নের সাধারণ চ্যালেঞ্জগুলির জন্য মানসম্মত পদ্ধতি প্রদান করে ডেভেলপারদের তাদের অ্যাপ্লিকেশনের স্বতন্ত্র দিকগুলিতে মনোযোগ কেন্দ্রীভূত করতে সাহায্য করে। এগুলি AI সিস্টেম নির্মাণে স্কেলেবিলিটি, প্রবেশযোগ্যতা এবং দক্ষতা উন্নত করে।

## পরিচিতি

এই পাঠে আলোচনা করা হবে:

- AI Agent Framework কী এবং এগুলি ডেভেলপারদের কী অর্জন করতে সক্ষম করে?
- কীভাবে দলগুলি দ্রুত প্রোটোটাইপ তৈরি, পুনরাবৃত্তি এবং তাদের এজেন্টের সক্ষমতা উন্নত করতে পারে?
- Microsoft দ্বারা নির্মিত ফ্রেমওয়ার্ক ও সরঞ্জামগুলোর মধ্যে পার্থক্য কী (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> এবং <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- আমি কি আমার বিদ্যমান Azure ইকোসিস্টেম সরঞ্জাম সরাসরি সংযুক্ত করতে পারি, নাকি আলাদা সমাধান দরকার?
- Microsoft Foundry Agent Service কী এবং এটি কিভাবে সাহায্য করছে?
- কোন Microsoft এজেন্ট টাইপ আপনার প্রয়োজন মেটাবে এবং Microsoft Copilot harness (প্রিভিউ) কীভাবে রuntime পরিবর্তন করে?

## শেখার লক্ষ্য

এই পাঠের লক্ষ্য হল আপনাকে বুঝতে সাহায্য করা:

- AI Agent Framework এর ভূমিকা AI উন্নয়নে।
- কীভাবে AI Agent Framework ব্যবহার করে বুদ্ধিমান এজেন্ট তৈরি করা যায়।
- AI Agent Framework দ্বারা সক্ষম করা প্রধান ক্ষমতা।
- Microsoft Agent Framework এবং Microsoft Foundry Agent Service এর পার্থক্য।
- যেভাবে Microsoft এজেন্ট টাইপ নির্বাচন করবেন যিনি অরকেস্ট্রেশন ও রuntime পরিচালনা করেন এবং Microsoft Copilot harness (প্রিভিউ) থেকে এজেন্ট টাইপ আলাদা করবেন।

## AI Agent Framework কী এবং এগুলো ডেভেলপারদের কী করতে সক্ষম করে?

প্রচলিত AI ফ্রেমওয়ার্ক আপনার অ্যাপে AI সংযোজন করতে সাহায্য করে এবং নিম্নলিখিতভাবে এগুলোকে উন্নত করে:

- **ব্যক্তিগতকরণ**: AI ব্যবহারকারীর আচরণ এবং পছন্দ বিশ্লেষণ করে ব্যক্তিগতকৃত সুপারিশ, বিষয়বস্তু এবং অভিজ্ঞতা প্রদান করতে পারে।
উদাহরণ: Netflix-এর মত স্ট্রিমিং পরিষেবাগুলো AI ব্যবহার করে দর্শন ইতিহাসের ওপর ভিত্তি করে চলচ্চিত্র এবং শো সাজেস্ট করে, ব্যবহারকারীর আকর্ষণ ও সন্তুষ্টি বাড়ায়।
- **অটোমেশন এবং দক্ষতা**: AI পুনরাবৃত্তিমূলক কাজগুলো স্বয়ংক্রিয় করতে, ওয়ার্কফ্লো সুষ্ঠুভাবে পরিচালনা করতে, এবং কার্যক্রমে দক্ষতা বাড়াতে পারে।
উদাহরণ: গ্রাহক সেবা অ্যাপস AI চালিত চ্যাটবট ব্যবহার করে সাধারণ প্রশ্নের উত্তর দেয়, উত্তর সময় কমায় এবং জটিল সমস্যার জন্য মানব এজেন্টদের সময় দেয়।
- **উন্নত ব্যবহারকারী অভিজ্ঞতা**: AI ভয়েস স্বীকৃতি, প্রাকৃতিক ভাষা প্রক্রিয়াকরণ, এবং পূর্বাভাসমূলক টেক্সটের মতো বুদ্ধিমান বৈশিষ্ট্য প্রদান করে সামগ্রিক ব্যবহারকারী অভিজ্ঞতা উন্নত করে।
উদাহরণ: Siri ও Google Assistant এর মত ভার্চুয়াল সহকারী AI ব্যবহার করে ভয়েস কমান্ড বুঝে এবং সাড়া দেয়, যন্ত্রের সাথে ইন্টারঅ্যাকশন সহজ করে তোলে।

### সবটাই দারুন শোনাচ্ছে, তাহলে AI Agent Framework কেন দরকার?

AI Agent ফ্রেমওয়ার্ক শুধুমাত্র AI ফ্রেমওয়ার্কের চেয়ে বেশি কিছু প্রতিনিধিত্ব করে। এটি এমন বুদ্ধিমান এজেন্ট তৈরির জন্য ডিজাইন করা হয়েছে যারা ব্যবহারকারী, অন্যান্য এজেন্ট এবং পরিবেশের সাথে যোগাযোগ করতে পারে এবং নির্দিষ্ট লক্ষ্য পূরণ করে। এজেন্টগুলি স্বয়ংক্রিয় আচরণ প্রদর্শন করতে পারে, সিদ্ধান্ত নিতে পারে, এবং পরিবর্তিত পরিস্থিতির সাথে মানিয়ে নিতে পারে। AI Agent Framework দ্বারা সক্ষম কিছু মূল ক্ষমতা নিচে দেওয়া হল:

- **এজেন্ট সহযোগিতা এবং সমন্বয়**: একাধিক AI এজেন্ট তৈরি করতে সক্ষম করে যারা একসাথে কাজ করতে, যোগাযোগ করতে এবং জটিল কাজ সমাধান করতে সমন্বয় সাধন করতে পারে।
- **কার্য স্বয়ংক্রিয়করণ এবং ব্যবস্থাপনা**: বহু-ধাপীয় ওয়ার্কফ্লো স্বয়ংক্রিয়করণ, কাজ বরাদ্দ এবং এজেন্টদের মধ্যকার গতিশীল কাজ ব্যবস্থাপনার প্রক্রিয়া প্রদান করে।
- **প্রাসঙ্গিক বোঝাপড়া এবং অভিযোজন**: এজেন্টদের প্রাসঙ্গিকতা বোঝার, পরিবেশের পরিবর্তনের সাথে মানিয়ে নেওয়ার এবং বাস্তব সময় তথ্যের ওপর ভিত্তি করে সিদ্ধান্ত নেওয়ার ক্ষমতা প্রদান করে।

সংক্ষেপে, এজেন্টরা আপনাকে আরও বেশি কিছু করতে দেয়, অটোমেশনকে নতুন স্তরে নিয়ে যায়, আরও বুদ্ধিমান সিস্টেম তৈরি করে যা তাদের পরিবেশ থেকে শিখতে এবং মানিয়ে নিতে পারে।

## কীভাবে দ্রুত প্রোটোটাইপ তৈরি, পুনরাবৃত্তি এবং এজেন্টের সক্ষমতা উন্নত করবেন?

দ্রুত পরিবর্তনশীল এই ক্ষেত্র, তবে বেশিরভাগ AI Agent Framework-এ কিছু সাধারণ দিক আছে যা দ্রুত প্রোটোটাইপ ও পুনরাবৃত্তি করতে সাহায্য করে, যথা মডিউল উপাদান, সহযোগিতামূলক সরঞ্জাম এবং বাস্তব-সময়ের শিক্ষা। আসুন এগুলো দেখি:

- **মডিউলার উপাদান ব্যবহার করুন**: AI SDK পূর্বনির্মিত উপাদান যেমন AI ও মেমোরি সংযোগকারী, প্রাকৃতিক ভাষা বা কোড প্লাগইন দিয়ে ফাংশন কলিং, প্রম্পট টেমপ্লেট প্রভৃতি সরবরাহ করে।
- **সহযোগিতামূলক সরঞ্জাম ব্যবহার করুন**: নির্দিষ্ট ভূমিকা ও কাজ সহ এজেন্ট ডিজাইন করুন, যাতে তারা সহযোগিতামূলক ওয়ার্কফ্লো পরীক্ষা ও পরিমার্জন করতে পারে।
- **বাস্তব-সময়ে শিখুন**: যেখানে এজেন্টরা ইন্টারঅ্যাকশন থেকে শেখে এবং গতিশীলভাবে তাদের আচরণ সংশোধন করে এমন ফিডব্যাক লুপ বাস্তবায়ন করুন।

### মডিউলার উপাদান ব্যবহার করুন

Microsoft Agent Framework-এর মত SDK পূর্বনির্মিত উপাদান যেমন AI সংযোগকারী, টুল সংজ্ঞা, এবং এজেন্ট ব্যবস্থাপনা সরবরাহ করে।

**দলের জন্য সুবিধা**: দলগুলি দ্রুত এই উপাদানগুলো একত্র করে কার্যকর প্রোটোটাইপ তৈরি করতে পারে, যা দ্রুত পরীক্ষা-নিরীক্ষা ও পুনরাবৃত্তি সম্ভব করে।

**অভ্যাসিকভাবে কাজ করে কিভাবে**: ব্যবহারকারী ইনপুট থেকে তথ্য আহরণ করার জন্য পূর্বনির্মিত পার্সার, ডেটা সংরক্ষণ ও আহরণের জন্য মেমোরি মডিউল, এবং ব্যবহারকারীর সাথে ইন্টারঅ্যাকশনের জন্য প্রম্পট জেনারেটর ব্যবহার করতে পারেন, সবকিছু শূন্য থেকে তৈরি না করেই।

**উদাহরণ কোড**: Microsoft Agent Framework কে `FoundryChatClient` এর সাথে ব্যবহার করে মডেলকে টুল কলিং এর মাধ্যমে ব্যবহারকারীর ইনপুটে সাড়া দেওয়ার উদাহরণ দেখে নেওয়া যাক:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

এই উদাহরণ থেকে আপনি দেখতে পাচ্ছেন কীভাবে পূর্বনির্মিত পার্সার ব্যবহার করে ব্যবহারকারীর ইনপুট থেকে মূল তথ্য যেমন যাত্রা স্থান, গন্তব্য, এবং তারিখ আহরণ করা যায়। এই মডিউলার পদ্ধতি আপনাকে উচ্চ স্তরের লজিকে ফোকাস করতে দেয়।

### সহযোগিতামূলক সরঞ্জাম ব্যবহার করুন

Microsoft Agent Framework এর মত ফ্রেমওয়ার্কগুলি একাধিক এজেন্ট তৈরি করতে সাহায্য করে যা একসাথে কাজ করতে পারে।

**দলের জন্য সুবিধা**: দলগুলি নির্দিষ্ট ভূমিকা এবং কাজসহ এজেন্ট ডিজাইন করতে পারে, যাতে তারা সহযোগিতামূলক ওয়ার্কফ্লো পরীক্ষা ও পরিমার্জন করে সামগ্রিক সিস্টেম দক্ষতা উন্নত করতে পারে।

**অভ্যাসিকভাবে কাজ করে কিভাবে**: আপনি এমন এক দল তৈরি করতে পারেন যেখানে প্রতিটি এজেন্টের নির্দিষ্ট ফাংশন যেমন ডেটা আহরণ, বিশ্লেষণ বা সিদ্ধান্ত গ্রহণ থাকে। এজেন্টরা একে অপরের সঙ্গে যোগাযোগ ও তথ্য শেয়ার করে একটি সাধারণ লক্ষ্য অর্জন করে, যেমন ব্যবহারকারীর প্রশ্নের উত্তর দেয়া বা কোনো কাজ শেষ করা।

**উদাহরণ কোড (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

পূর্বের কোডে আপনি দেখতে পারেন কিভাবে একাধিক এজেন্টকে নিয়ে একটি কাজ তৈরি করা হয়েছে যা তথ্য বিশ্লেষণ করে। প্রতিটি এজেন্ট নির্দিষ্ট ফাংশন সম্পাদন করে, এবং কাজটি সমন্বয় করে যাতে কাঙ্ক্ষিত ফলাফল অর্জিত হয়। বিশেষায়িত ভূমিকা দিয়ে এজেন্ট তৈরি করে কাজের দক্ষতা ও পারফরম্যান্স উন্নত করা যায়।

### বাস্তব-সময়ে শিখুন

উন্নত ফ্রেমওয়ার্কগুলো বাস্তব-সময়ের প্রসঙ্গ বোঝার এবং অভিযোজনের ক্ষমতা প্রদান করে।

**দলের জন্য সুবিধা**: দলগুলো এমন ফিডব্যাক লুপ বাস্তবায়ন করতে পারে যেখানে এজেন্টরা ইন্টারঅ্যাকশন থেকে শেখে এবং গতিশীলভাবে তাদের আচরণ সংশোধন করে, যা ধারাবাহিক উন্নতি ও সক্ষমতা পরিমার্জনে সহায়ক।

**অভ্যাসিকভাবে কাজ করে কিভাবে**: এজেন্টরা ব্যবহারকারীর প্রতিক্রিয়া, পরিবেশগত তথ্য, এবং কাজের ফলাফল বিশ্লেষণ করে তাদের জ্ঞানভান্ডার আপডেট করে, সিদ্ধান্ত গ্রহণ অ্যালগরিদম সমন্বয় করে, এবং সময়ের সাথে পারফরম্যান্স উন্নত করে। এই পুনরাবৃত্তিমূলক শেখার প্রক্রিয়া এজেন্টদের পরিবর্তিত পরিস্থিতি এবং ব্যবহারকারীর পছন্দ অনুযায়ী মানিয়ে নিতে সক্ষম করে, যার ফলে সামগ্রিক সিস্টেমের কার্যকারিতা বৃদ্ধি পায়।

## Microsoft Agent Framework এবং Microsoft Foundry Agent Service মধ্যে পার্থক্য কী?

এই পদ্ধতিগুলো তুলনা করার অনেক উপায় আছে, তবে আসুন তাদের ডিজাইন, ক্ষমতা এবং লক্ষ্য ব্যবহার ক্ষেত্রের দিক থেকে কিছু মূল পার্থক্য দেখি:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework একটি সহজ-সরঞ্জাম যুক্ত SDK যা `FoundryChatClient` ব্যবহার করে AI এজেন্ট তৈরি করতে দেয়। এটি ডেভেলপারদের Azure OpenAI মডেল ব্যবহার করে এজেন্ট তৈরি করতে সক্ষম করে, যার মধ্যে রয়েছে স্বয়ংক্রিয় টুল কলিং, কথোপকথন ব্যবস্থাপনা এবং Azure পরিচয়ে এন্টারপ্রাইজ-গ্রেড নিরাপত্তা।

**ব্যবহার ক্ষেত্র**: টুল ব্যবহারের মাধ্যমে উৎপাদন-সিদ্ধ AI এজেন্ট তৈরী, বহু ধাপের ওয়ার্কফ্লো এবং এন্টারপ্রাইজ ইন্টিগ্রেশন পরিস্থিতিতে।

Microsoft Agent Framework এর কিছু গুরুত্বপূর্ণ মূল ধারণা এখানে:

- **এজেন্ট**। একটি এজেন্ট `FoundryChatClient` মাধ্যমে তৈরি হয় এবং একটি নাম, নির্দেশনা এবং টুল দিয়ে কনফিগার করা হয়। এজেন্ট করতে পারে:
  - **ব্যবহারকারীর বার্তা প্রক্রিয়াকরণ** এবং Azure OpenAI মডেল ব্যবহার করে উত্তর জেনারেট করা।
  - **টুল কল করুন** কথোপকথনের প্রসঙ্গ অনুযায়ী স্বয়ংক্রিয়ভাবে।
  - **কথোপকথনের অবস্থা বজায় রাখা** একাধিক ইন্টারঅ্যাকশনের মধ্যে।

  এখানে একটি এজেন্ট তৈরির উদাহরণ কোড:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **টুল**। ফ্রেমওয়ার্ক টুলগুলোকে পাইথন ফাংশন হিসেবে সংজ্ঞায়িত করার সুযোগ দেয় যা এজেন্ট স্বয়ংক্রিয়ভাবে কল করতে পারে। টুলগুলি এজেন্ট তৈরির সময় নিবন্ধিত হয়:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **একাধিক এজেন্ট সমন্বয়**। আলাদা দক্ষতার সাথে একাধিক এজেন্ট তৈরি ও তাদের কাজ সমন্বয় করা যায়:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure পরিচয় ইন্টিগ্রেশন**। ফ্রেমওয়ার্কটি API কীগুলো সরাসরি ব্যবস্থাপনা করার প্রয়োজন ছাড়াই নিরাপদ ও কিলেস প্রমাণীকরণের জন্য `AzureCliCredential` (অথবা `DefaultAzureCredential`) ব্যবহার করে।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (পূর্বে Azure AI Agent Service নাম ছিল) একটি ব্যবস্থাপনা প্ল্যাটফর্ম যা এজেন্ট নির্মাণ, প্রয়োগ এবং স্কেলিং এর জন্য। এটি প্রম্পট এজেন্ট, ভয়েস ভিত্তিক প্রম্পট এজেন্ট এবং হোস্টেড এজেন্ট সাপোর্ট করে, Microsoft Foundry থেকে মডেল ও টুল দিয়ে।

Foundry পরিচয়, স্কেলিং, এবং পর্যবেক্ষণ প্রদান করে। এজেন্টের ধরনের ওপর নির্ভর করে Foundry অরকেস্ট্রেশন পরিচালনা করে বা আপনাকে নিজের এজেন্ট কোড চালাতে দেয়।

এই কোর্স Microsoft Agent Framework কে Foundry Agent Service V2 সহ ব্যবহার করে। আপনি যখন Foundry-ব্যবস্থাপিত হোস্টিং চান তখন আপনার ফ্রেমওয়ার্ক কোড হোস্টেড এজেন্ট হিসেবে ডিপ্লয় করুন।

প্রিভিউ স্থিতি ক্ষমতার ওপর নির্ভর করে। Microsoft Copilot harness (প্রিভিউ) একটি ঐচ্ছিক রuntime, পুরো পরিষেবার স্থিতি নয়।

SDK স্নিপেট এবং থ্রেড/রান ধারণাগুলো নিচে পুরনো Agent Service API উদাহরণ দেখায়, যা কোর্সের V2 Responses API স্ট্যাক নয়। সেই মডেলের জন্য লিঙ্ক করা [বর্তমান প্রম্পট-এজেন্ট ডকুমেন্টেশন](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) ব্যবহার করুন। পুরনো উদাহরণটি ব্যবহারকারী-সংজ্ঞায়িত টুল দিয়ে একটি এজেন্ট তৈরি করে:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### মূল ধারণা

Microsoft Foundry Agent Service এর মূল ধারণাগুলো:

- **এজেন্ট**। Microsoft Foundry Agent Service Microsoft Foundry-র সাথে ইন্টিগ্রেটেড। Foundry-র মধ্যে একটি AI এজেন্ট "স্মার্ট" মাইক্রোসার্ভিস হিসেবে কাজ করে যা প্রশ্নের উত্তর (RAG), কাজ সম্পাদন বা ওয়ার্কফ্লো সম্পূর্ণ অটোমেশন করতে পারে। এটি তৈরি করে জেনারেটিভ AI মডেল এবং সরঞ্জামের সমন্বয়ে যা বাস্তব-জগতের ডেটা উৎস অ্যাক্সেস ও ইন্টারঅ্যাকশনে সক্ষম। নিচে একটি এজেন্টের উদাহরণ:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    এই উদাহরণে একটি এজেন্ট তৈরি হয়েছে মডেল হিসাবে `gpt-5-mini`, নাম হিসেবে `my-agent`, এবং নির্দেশনা হিসাবে `You are helpful agent`। এজেন্টটিকে কোড ব্যাখ্যা করার কাজ করার জন্য টুল এবং সম্পদসহ সজ্জিত করা হয়েছে।

- **থ্রেড এবং বার্তা**। থ্রেড আরেকটি গুরুত্বপূর্ণ ধারণা। এটি একটি এজেন্ট ও ব্যবহারকারীর মধ্যে কথোপকথন বা ইন্টারঅ্যাকশনের প্রতিনিধিত্ব করে। থ্রেড ব্যবহার করে কথোপকথনের অগ্রগতি ট্র্যাক করা, প্রসঙ্গ তথ্য সংরক্ষণ এবং ইন্টারঅ্যাকশন অবস্থান পরিচালনা করা যায়। নিচে একটি থ্রেডের উদাহরণ:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    আগের কোডে একটি থ্রেড তৈরি করা হয়েছে। তারপর থ্রেডে একটি বার্তা পাঠানো হয়েছে। `create_and_process_run` কল করে এজেন্টকে থ্রেডে কাজ করতে বলা হয়েছে। শেষে বার্তাগুলো আহরণ ও লগ করা হয়েছে এজেন্টের প্রতিক্রিয়া দেখতে। বার্তাগুলো কথোপকথনের অগ্রগতি নির্দেশ করে ব্যবহারকারী ও এজেন্টের মধ্যে। বার্তাগুলো বিভিন্ন প্রকারের হতে পারে যেমন টেক্সট, ছবি বা ফাইল, যা মোটেও হতে পারে এজেন্টের কাজের ফলাফল। একজন ডেভেলপার এই তথ্য ব্যবহার করে আরও প্রক্রিয়াকরণ বা ব্যবহারকারীর সামনে উপস্থাপন করতে পারেন।

- **Microsoft Agent Framework সাথে ইন্টিগ্রেশন**। Microsoft Foundry Agent Service Microsoft Agent Framework এর সাথে নির্বিঘ্নে কাজ করে, যা মানে আপনি `FoundryChatClient` ব্যবহার করে এজেন্ট তৈরি করতে পারেন এবং Agent Service এর মাধ্যমে উৎপাদন পৰিস্থিতিতে প্রয়োগ করতে পারেন।

**ব্যবহার ক্ষেত্র**: Microsoft Foundry Agent Service এমন এন্টারপ্রাইজ অ্যাপ্লিকেশনের জন্য ডিজাইন যা নিরাপদ, স্কেলযোগ্য, এবং নমনীয় AI এজেন্ট প্রয়োগ দরকার।

## এই পদ্ধতিগুলোর মধ্যে পার্থক্য কী?
 
কিছুটা ওভারল্যাপ মনে হলেও, ডিজাইন, ক্ষমতা, এবং লক্ষ্য ব্যবহারে কিছু মূল পার্থক্য আছে:
 
- **Microsoft Agent Framework (MAF)**: AI এজেন্ট তৈরির জন্য একটি উৎপাদন-সিদ্ধ SDK। এটি টুল কলিং, কথোপকথন ব্যবস্থাপনা এবং Azure পরিচয় ইন্টিগ্রেশনের জন্য একটি সরলাত্মক API প্রদান করে।
- **Microsoft Foundry Agent Service**: Microsoft Foundry-তে একটি প্ল্যাটফর্ম ও ডিপ্লয়মেন্ট সার্ভিস। এটি Azure OpenAI, Azure AI Search, Bing Search এবং কোড কার্যকরির মতো সেবাদের সাথে অন্তর্নির্মিত সংযোগ প্রদান করে।
 
এখনও কোনটি নির্বাচন করবেন নিশ্চিত নন?

### ব্যবহার ক্ষেত্র
 
সাধারণ কিছু ব্যবহার ক্ষেত্র দেখে নিই, হয়ত আমরা আপনাকে সাহায্য করতে পারি:
 
> প্রশ্ন: আমি দ্রুত শুরু করার জন্য উৎপাদন AI এজেন্ট অ্যাপ্লিকেশন তৈরি করছি
>

>উত্তর: Microsoft Agent Framework একটি চমৎকার পছন্দ। এটি একটি সহজ, পাইথনিক API `FoundryChatClient` এর মাধ্যমে প্রদান করে যা খুব কম কোড লাইনে এজেন্টকে টুল ও নির্দেশনা সহ সংজ্ঞায়িত করতে দেয়।

>প্রশ্ন: আমাকে এন্টারপ্রাইজ-গ্রেড ডিপ্লয়মেন্ট করতে হবে Azure ইন্টিগ্রেশনের সাথে যেমন সার্চ এবং কোড কার্যকরির মতো
>
> উত্তর: Microsoft Foundry Agent Service সবচেয়ে উপযুক্ত। এটি একটি প্ল্যাটফর্ম পরিষেবা যা একাধিক মডেল, Azure AI Search, Bing Search এবং Azure Functions-এর জন্য অন্তর্নির্মিত ক্ষমতা দেয়। এটি Foundry Portal-এ আপনার এজেন্ট তৈরি ও স্কেলিং সহজ করে তোলে।
 
> প্রশ্ন: আমি এখনও বিভ্রান্ত, শুধু আমাকে একটি বিকল্প দিন
>
> উত্তর: প্রথমে Microsoft Agent Framework দিয়ে আপনার এজেন্ট তৈরি শুরু করুন, তারপর প্রয়োজনে Microsoft Foundry Agent Service ব্যবহার করে উৎপাদনে ডিপ্লয় ও স্কেল করুন। এই পন্থায় আপনি এজেন্ট লজিকে দ্রুত পুনরাবৃত্তি করতে পারবেন এবং এন্টারপ্রাইজ ডিপ্লয়মেন্টের একটি স্পষ্ট পথ পাবেন।
 
প্রধান পার্থক্যগুলো টেবিলে সংক্ষেপে দেওয়া হলো:

| ফ্রেমওয়ার্ক | ফোকাস | মূল ধারণা | ব্যবহার ক্ষেত্র |
| --- | --- | --- | --- |
| Microsoft Agent Framework | সরলীকৃত এজেন্ট SDK টুল কলিং সহ | এজেন্ট, টুলস, Azure পরিচয় | AI এজেন্ট তৈরি, টুল ব্যবহার, বহু-স্তরীয় ওয়ার্কফ্লো |
| Microsoft Foundry Agent Service | নমনীয় মডেল, এন্টারপ্রাইজ সিকিউরিটি, কোড জেনারেশন, টুল কলিং | মডুলারিটি, সহযোগিতা, প্রক্রিয়া সমন্বয় | নিরাপদ, স্কেলেবল এবং নমনীয় AI এজেন্ট ডিপ্লয়মেন্ট |

## মাইক্রোসফ্ট এজেন্ট টাইপস একটি নজরে

মাইক্রোসফ্ট প্ল্যাটফর্মের মাধ্যমে এজেন্ট শ্রেণীবদ্ধ করে, তাই একই শব্দটি বিভিন্ন পছন্দ বর্ণনা করতে পারে। একটি প্রশ্ন দিয়ে শুরু করুন: **কার দায়িত্ব অর্কেস্ট্রেশন এবং রানটাইম — মাইক্রোসফ্ট নাকি আপনি?** অর্কেস্ট্রেশন মানে পরবর্তী কী হবে তা সিদ্ধান্ত নেওয়া: একটি মডেল কল করা, একটি টুল ব্যবহার করা, বা কাজভার দেবার কর্তব্য। রানটাইম হল পরিবেশ যা সেই ধাপগুলি সম্পাদন করে।

এই প্রশ্নটিকে লেসন ০১ এ আচরণ-ভিত্তিক এজেন্ট ধরণের থেকে আলাদা রাখুন। একটি লক্ষ্য-ভিত্তিক ট্রাভেল অ্যাসিস্ট্যান্ট বেশ কয়েকটি ভিন্ন মাইক্রোসফ্ট প্ল্যাটফর্ম ব্যবহার করতে পারে। এখানে, আপনি যেভাবে এটি তৈরি ও চালাবেন তা নির্বাচন করছেন, এর লক্ষ্য পরিবর্তন করছেন না। প্রথমে ঠিক করুন আপনি এজেন্টের কতটুকু কার্যকরী অংশ নিজের নিয়ন্ত্রণে রাখতে চান, তারপর প্ল্যাটফর্ম অপশনের তুলনা করুন।

### Microsoft 365 Copilot

যদি আপনার ব্যবহারকারীরা Microsoft 365 Copilot এ কাজ করেন, তাহলে Copilot এর নিজস্ব ইঞ্জিন সম্প্রসারণের মধ্যে থেকে অথবা নিজস্ব ইঞ্জিন সহ একটি এজেন্ট সংযুক্ত করার মধ্যে নির্বাচন করুন। উভয় পদ্ধতি এজেন্টকে যেখানে ব্যবহারকারীরা কাজ করেন সেখানে রাখতে পারে; গুরুত্বপূর্ণ পার্থক্য হল কে তার মডেল ও অর্কেস্ট্রেশন নিয়ন্ত্রণ করে।

| টাইপ | এটি কি | কে চালায় | কী দিয়ে তৈরি করবেন |
| --- | --- | --- | --- |
| ঘোষণামূলক এজেন্ট | আপনার নির্দেশনা, জ্ঞান এবং কাজগুলো Copilot এর অর্কেস্ট্রেটর এবং মডেলগুলোর সাথে যুক্ত করে। Microsoft 365 এর সিকিউরিটি, কমপ্লায়েন্স ও দায়িত্বশীল AI প্রয়োজনীয়তা গ্রহণ করে। | মাইক্রোসফ্ট Microsoft 365 তে ইঞ্জিন চালায়। অতিরিক্ত এজেন্ট হোস্টিং প্রয়োজন নেই। | Agent Builder বা Copilot Studio; Work IQ Dev Tools বর্তমানে সমর্থিত প্রো-কোড পরিস্থিতির জন্য সুপারিশ করা হয়। |
| কাস্টম ইঞ্জিন এজেন্ট | জটিল, স্বায়ত্তশাসিত বা এজেন্ট-টু-এজেন্ট পরিস্থিতির জন্য মডেল, অর্কেস্ট্রেশন, জ্ঞান এবং দক্ষতা নির্বাচন করতে দেয়। | আপনার নির্বাচিত ইঞ্জিন Copilot এর অন্তর্নির্মিত অর্কেস্ট্রেশনের বাইরে চলে। কাস্টম সমাধান Microsoft 365 এর বাইরে হোস্টিং প্রয়োজন; Copilot Studio একটি ব্যবস্থাপনা বিকল্প প্রদান করে। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

শুধু অ্যাপের কারণে এজেন্ট নির্বাচন করবেন না যেখানে এজেন্ট প্রদর্শিত হয়। Teams বা Outlook অভিজ্ঞতা স্বয়ংক্রিয়ভাবে ঘোষণামূলক এজেন্ট নির্দেশ করে না। যদি আপনি সেই অভিজ্ঞতার পেছনে নিজস্ব মডেল ও অর্কেস্ট্রেশন চান, তাহলে একটি কাস্টম ইঞ্জিন এজেন্ট বিবেচনা করুন। কাস্টম ইঞ্জিনের ক্ষেত্রে আপনি নিশ্চিত করতেই হবে যে আপনার সমাধান তার নিরাপত্তা, কমপ্লায়েন্স এবং দায়িত্বশীল AI প্রয়োজনীয়তা পূরণ করে।

### Microsoft Foundry Agent Service

Azure এ, Foundry Agent Service কনফিগারেশন এবং কোডের মধ্যে একটি মিলিত পছন্দ প্রদান করে। যখন নির্দেশনা, মডেল এবং টুলস যা আপনার প্রয়োজন বর্ণনা করে তখন একটি প্রম্পট এজেন্ট নির্বাচন করুন। যখন আপনার অ্যাপ্লিকেশনকে ফ্রেমওয়ার্ক এবং অর্কেস্ট্রেশন সরবরাহ করতে হবে তখন হোস্টেড এজেন্ট নির্বাচন করুন।

| টাইপ | এটি কি | কে চালায় | কখন এটি নির্বাচন করবেন |
| --- | --- | --- | --- |
| প্রম্পট এজেন্ট | মডেল, নির্দেশনা এবং টুলসের একটি সংস্করণযুক্ত কনফিগারেশন, Responses API এর মাধ্যমে আহ্বান করা হয়। | Foundry অর্কেস্ট্রেশন এবং রানটাইম চালায়। | আপনি সবচেয়ে দ্রুত পথ চান যা অর্কেস্ট্রেশন কোড স্থাপন ছাড়াই। |
| ভয়েস-ভিত্তিক প্রম্পট এজেন্ট | Voice Live এর মাধ্যমে সংযুক্ত একটি রিয়েল-টাইম ভয়েস এজেন্ট। | Foundry ভয়েস অর্কেস্ট্রেশন পরিচালনা করে। | আপনি ভয়েস অর্কেস্ট্রেশন হোস্ট না করে কথ্য আলাপচারিতা প্রয়োজন। |
| হোস্টেড এজেন্ট | আপনার কোড এবং ফ্রেমওয়ার্ক, যেমন Microsoft Agent Framework বা LangGraph, একটি কন্টেইনারে চলমান। | আপনি এজেন্ট লজিকের মালিক; Foundry এন্ডপয়েন্ট, পরিচয়, স্কেলিং, এবং অবজারভেবিলিটি সরবরাহ করে। | আপনি আপনার নিজস্ব ফ্রেমওয়ার্ক, অবস্থা, মিডলওয়্যার বা বহু-এজেন্ট অর্কেস্ট্রেশন চান। এটি কোর্সের Agent Framework কোডের ডিপ্লয়মেন্ট পথ। |

Foundry কল করার জন্য একটি সংরক্ষিত এজেন্ট প্রয়োজন হয় না। আপনার অ্যাপ্লিকেশন যদি প্রতিটি অনুরোধে মডেল, নির্দেশনা এবং টুল সরবরাহ করে, তাহলে Responses API সরাসরি কল করুন। এই বিকল্পটি একটি সংরক্ষিত প্রম্পট এজেন্ট থেকে আলাদা রাখুন: এজেন্ট সংজ্ঞা আপনার অ্যাপ্লিকেশনে থাকে, নয় যে একটি সংস্করণযুক্ত Foundry এজেন্ট রিসোর্সে।

> [!NOTE]
> Foundry ঘোষণামূলক ওয়ার্কফ্লো (প্রিভিউ) ১ ডিসেম্বর ২০২৬ তারিখে অবসরপ্রাপ্ত হয়েছে। এটির পরিবর্তে Microsoft Agent Framework সহ কোড-ভিত্তিক অর্কেস্ট্রেশন ব্যবহার করুন। এই অবসরগ্রহণ হোস্টেড এজেন্টে কোড-ভিত্তিক অর্কেস্ট্রেশনে প্রভাব ফেলে না। [ওয়ার্কফ্লো মাইগ্রেশন গাইডেন্স](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) দেখুন।

### Microsoft Copilot harness — একটি রানটাইম, নতুন এজেন্ট টাইপ নয়

একটি harness হল সেই ইঞ্জিন যা মডেলের চারপাশে থাকে এবং এজেন্ট লুপ চালায়। **Microsoft Copilot harness (প্রিভিউ)** রানটাইমে পরবর্তী ধাপ নির্ধারণ করে, টুল কল করে, দক্ষতা প্রয়োগ করে, স্যান্ডবক্সে ফাইল নিয়ে কাজ করে, এবং সাবএজেন্টদের কাজ ভাগ করে দেয়। Microsoft সেই লুপ এবং স্যান্ডবক্স চালায়; আপনি জ্ঞান, দক্ষতা, এবং টুল সরবরাহ করেন।

**Foundry তে (পাবলিক প্রিভিউ)**, যা ২৮ অক্টোবর ২০২৬ সালে ঘোষণা করা হয়েছে, harness হল প্রম্পট এজেন্টদের জন্য একটি ঐচ্ছিক রানটাইম। আপনার রিসোর্স প্রম্পট এজেন্টই থাকে, এবং আপনি এখনও Responses API এর মাধ্যমে এটি আহ্বান করেন। এই রানটাইম নির্বাচন করলে আপনার এজেন্ট হোস্টেড এজেন্টে রূপান্তরিত হয় না।

এটি বিল্ট-ইন ফাইল-সিস্টেম, শেল, ওয়েব-ফেচ, এবং সাবএজেন্ট টুল যোগ করে, পাশাপাশি সমর্থিত MCP টুল এবং `SKILL.md` সহ প্যাকেজকৃত পুনঃব্যবহারযোগ্য দক্ষতা। প্রতিটি কথোপকথন আলাদাভাবে স্যান্ডবক্সড কাজের জায়গা পায়। এই ধারণাটি [লেসন ১২ তে প্রসঙ্গ প্রকৌশল](../12-context-engineering/README.md) এর সাথে যুক্ত করুন: দক্ষতাগুলো এজেন্টকে পুনরায় ব্যবহারযোগ্য পদ্ধতি এবং তার কাজের জন্য সহায়ক প্রসঙ্গ প্রদান করে।

**Copilot Studio তে (প্রিভিউ)**, harness হল স্ট্যান্ডার্ড harness এর বিকল্প। স্পষ্ট কথোপকথন বিষয় তৈরি না করে প্রাকৃতিক ভাষায় এজেন্ট বর্ণনা করুন। দক্ষতা প্রম্পট টুলসের পরিবর্তে আসে, হুক থিমের পরিবর্তে, এবং কোড ইন্টারপ্রেটার অন্তর্ভুক্ত। মেমরি (প্রিভিউ) পূর্বের আলাপচারিতা থেকে প্রসঙ্গ যোগ করে; অন্তর্নিহিত মেমরি ধারণাগুলির জন্য [লেসন ১৩](../13-agent-memory/README.md) দেখুন। এই এজেন্ট তৈরি, পরীক্ষা, মূল্যায়ন এবং ব্যবহার Copilot Credits খরচ করতে পারে ব্যবহারের ভিত্তিতে বিলিংয়ের মাধ্যমে।

প্রিভিউ সীমা পরীক্ষা করে তারপর নির্বাচন করুন। Foundry তে, এজেন্ট তৈরির সময় harness নির্বাচিত হয়; বিদ্যমান এজেন্ট পরিবর্তন করা যায় না, এবং নিজস্ব মডেল আনার সমর্থন নেই। Copilot Studio তে, আপনি তৈরির সময় নির্বাচন করেন, তবে বর্তমান ডকুমেন্টেশন স্ট্যান্ডার্ড harness এজেন্ট থেকে harness-চালিত এজেন্ট তৈরি সমর্থন করে; ফিরে যাওয়া সমর্থিত নয়। এই দুই প্ল্যাটফর্মের মাইগ্রেশন বিকল্প একই বলে অনুমান করবেন না। মাইক্রোসফ্ট Foundry harness প্রিভিউ প্রোডাকশন কাজের জন্য সুপারিশ করে না।

### আমি কোনটি নির্বাচন করব?

> প্ৰ: আমার এজেন্ট Teams বা Outlook এ থাকে, এবং আমি চাই মাইক্রোসফ্ট সব কিছু চালাকরে।
>
> উ: Microsoft 365 Copilot এর ইঞ্জিন ব্যবহার করে একটি ঘোষণামূলক এজেন্ট নির্বাচন করুন।

> প্ৰ: আমি Azure এ দ্রুততম শাসিত এজেন্ট চাই।
>
> উ: Foundry প্রম্পট এজেন্ট দিয়ে শুরু করুন।

> প্ৰ: আমার প্রম্পট এজেন্টের মাল্টি-স্টেপ ফাইল, টুল, এবং দক্ষতা কাজ প্রয়োজন, এবং প্রিভিউ ঠিক আছে।
>
> উ: Microsoft Copilot harness (প্রিভিউ) সহ প্রম্পট এজেন্ট বিবেচনা করুন।

> প্ৰ: আমি আমার নিজস্ব ফ্রেমওয়ার্ক, অবস্থা, মিডলওয়্যার, অথবা বহু-এজেন্ট অর্কেস্ট্রেশন চাই।
>
> উ: Foundry হোস্টেড এজেন্ট নির্বাচন করুন।

> প্ৰ: আমি আমার নিজস্ব মডেল এবং অর্কেস্ট্রেশন চাই, তবে ব্যবহারকারীরা Microsoft 365 Copilot এ এজেন্টের সাথে দেখা করে।
>
> উ: কাস্টম ইঞ্জিন এজেন্ট নির্বাচন করুন।

মূল কথা: **মাইক্রোসফ্ট ব্রেন চালাকরে? ঘোষণামূলক বা প্রম্পট এজেন্ট। ব্রেন নিজেই নিয়ন্ত্রণ করতে চান? কাস্টম ইঞ্জিন বা হোস্টেড এজেন্ট।** এখানে "ব্রেন" মানে অর্কেস্ট্রেশন, শুধুমাত্র মডেল নির্বাচনের নয়।

### জ্ঞানের যাচাই

**১. Microsoft Copilot harness কি একটি নতুন এজেন্ট টাইপ?**

<details>
<summary>উত্তর</summary>

না। এটি একটি রানটাইম পছন্দ; একটি Foundry প্রম্পট এজেন্ট প্রম্পট এজেন্টই থাকে।
</details>

**২. কোন Foundry এজেন্ট টাইপ Microsoft Agent Framework কোড প্রদান করে?**

<details>
<summary>উত্তর</summary>

একটি হোস্টেড এজেন্ট।
</details>

**৩. কোন Microsoft 365 এজেন্ট টাইপ Copilot এর নিজস্ব অর্কেস্ট্রেটর ব্যবহার করে?**

<details>
<summary>উত্তর</summary>

একটি ঘোষণামূলক এজেন্ট।
</details>

## আমি কি আমার বিদ্যমান Azure ইকোসিস্টেম টুল সরাসরি সংযুক্ত করতে পারি, না কি আলাদা সমাধানের প্রয়োজন?

উত্তর হল হ্যাঁ, বিশেষ করে Microsoft Foundry Agent Service এর সাথে আপনি আপনার বিদ্যমান Azure ইকোসিস্টেমের টুল সরাসরি সংযুক্ত করতে পারেন, কারণ এটি অন্যান্য Azure সেবার সাথে নির্বিঘ্নে কাজ করার জন্য নির্মিত। উদাহরণস্বরূপ আপনি Bing, Azure AI Search, এবং Azure Functions সংযুক্ত করতে পারেন। Microsoft Foundry এর সাথেও গভীর সংযুক্তি রয়েছে।

Microsoft Agent Framework এছাড়াও `FoundryChatClient` এবং Azure পরিচয়ের মাধ্যমে Azure সেবাগুলোর সাথে একীভূত হয়, যা আপনাকে আপনার এজেন্ট টুল থেকে সরাসরি Azure সেবাগুলো কল করার অনুমতি দেয়।

## নমুনা কোড

- পাইথন: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- পাইথন: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworks সম্পর্কে আরও প্রশ্ন আছে?

অন্যান্য শিক্ষার্থীদের সাথে মেলামেশা করতে, অফিস আওয়ার এ অংশ নিতে এবং আপনার AI Agents সম্পর্কিত প্রশ্নের উত্তর পেতে [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) এ যোগ দিন।

## রেফারেন্স

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework ওভারভিউ</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot এর ঘোষণামূলক ও কাস্টম ইঞ্জিন এজেন্টের তুলনা</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service ওভারভিউ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry তে প্রম্পট এজেন্ট</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">প্রম্পট এজেন্টের সাথে Microsoft Copilot harness ব্যবহার (প্রিভিউ)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry এ Microsoft Copilot harness ঘোষণা (২৮ অক্টোবর ২০২৬)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio তে Microsoft Copilot harness (প্রিভিউ)</a>

## আগের লেসন

[AI এজেন্ট এবং এজেন্ট ব্যবহারের পরিচিতি](../01-intro-to-ai-agents/README.md)

## পরবর্তী লেসন

[Agentic Design Patterns বোঝা](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->