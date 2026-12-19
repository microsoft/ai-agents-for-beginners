[![AI এজেন্ট ফ্রেমওয়ার্কসমূহ অন্বেষণ](../../../translated_images/bn/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(এই পাঠের ভিডিও দেখতে উপরের ছবিতে ক্লিক করুন)_

# AI এজেন্ট ফ্রেমওয়ার্কসমূহ অন্বেষণ

AI এজেন্ট ফ্রেমওয়ার্ক হলো এমন সফটওয়্যার প্ল্যাটফর্ম, যা AI এজেন্ট তৈরি, স্থাপন এবং পরিচালনা সহজ করার জন্য নকশা করা হয়েছে। এই ফ্রেমওয়ার্কগুলো ডেভেলপারদের আগে থেকে তৈরি উপাদান, অ্যাবস্ট্রাকশন এবং টুল দেয়, যা জটিল AI সিস্টেমের উন্নয়নকে সহজ করে।

এই ফ্রেমওয়ার্কগুলো AI এজেন্ট তৈরির সাধারণ চ্যালেঞ্জগুলো মোকাবিলায় মানসম্মত পদ্ধতি সরবরাহ করে, ফলে ডেভেলপাররা তাদের অ্যাপ্লিকেশনের স্বতন্ত্র দিকগুলোতে মনোযোগ দিতে পারেন। এগুলো AI সিস্টেম তৈরিতে স্কেলযোগ্যতা, সহজলভ্যতা এবং দক্ষতা বাড়ায়।

## ভূমিকা 

এই পাঠে আলোচনা করা হবে:

- AI এজেন্ট ফ্রেমওয়ার্ক কী এবং এগুলো ডেভেলপারদের কী করতে সক্ষম করে?
- দলগুলো কীভাবে এগুলো ব্যবহার করে দ্রুত প্রোটোটাইপ তৈরি, পুনরাবৃত্তি এবং এজেন্টের সক্ষমতা উন্নত করতে পারে?
- Microsoft-এর তৈরি ফ্রেমওয়ার্ক ও টুলগুলোর মধ্যে পার্থক্য কী (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> এবং <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- আমি কি আমার বিদ্যমান Azure ইকোসিস্টেমের টুলগুলো সরাসরি যুক্ত করতে পারি, নাকি স্বতন্ত্র সমাধান দরকার?
- Microsoft Foundry Agent Service কী এবং এটি কীভাবে আমাকে সাহায্য করছে?
- কোন Microsoft এজেন্টের ধরন আপনার প্রয়োজনের সঙ্গে মানানসই, এবং Microsoft Copilot harness-এর (প্রিভিউ) রানটাইম কীভাবে পরিবর্তন করে?

## শেখার লক্ষ্য

এই পাঠের লক্ষ্য হলো আপনাকে বুঝতে সাহায্য করা:

- AI উন্নয়নে AI এজেন্ট ফ্রেমওয়ার্কের ভূমিকা।
- বুদ্ধিমান এজেন্ট তৈরি করতে AI এজেন্ট ফ্রেমওয়ার্ক কীভাবে কাজে লাগানো যায়।
- AI এজেন্ট ফ্রেমওয়ার্কের মাধ্যমে পাওয়া গুরুত্বপূর্ণ সক্ষমতাগুলো।
- Microsoft Agent Framework এবং Microsoft Foundry Agent Service-এর পার্থক্য।
- অর্কেস্ট্রেশন ও রানটাইমের মালিক কে, সেই অনুযায়ী Microsoft এজেন্টের ধরন বেছে নেওয়া এবং এজেন্টের ধরন ও Microsoft Copilot harness-এর মধ্যে পার্থক্য করা (প্রিভিউ).

## AI এজেন্ট ফ্রেমওয়ার্ক কী এবং এগুলো ডেভেলপারদের কী করতে সক্ষম করে?

প্রচলিত AI ফ্রেমওয়ার্কগুলো আপনার অ্যাপে AI যুক্ত করতে এবং নিচের উপায়গুলোতে অ্যাপগুলোকে আরও উন্নত করতে সাহায্য করতে পারে:

- **ব্যক্তিগতকরণ**: AI ব্যবহারকারীর আচরণ ও পছন্দ বিশ্লেষণ করে ব্যক্তিগতকৃত সুপারিশ, বিষয়বস্তু এবং অভিজ্ঞতা দিতে পারে।
উদাহরণ: Netflix-এর মতো স্ট্রিমিং পরিষেবা দেখার ইতিহাসের ভিত্তিতে সিনেমা ও অনুষ্ঠান সুপারিশ করতে AI ব্যবহার করে, যা ব্যবহারকারীর সম্পৃক্ততা ও সন্তুষ্টি বাড়ায়।
- **স্বয়ংক্রিয়করণ ও দক্ষতা**: AI পুনরাবৃত্তিমূলক কাজ স্বয়ংক্রিয় করতে, কর্মপ্রবাহকে সহজ করতে এবং পরিচালনগত দক্ষতা বাড়াতে পারে।
উদাহরণ: গ্রাহকসেবা অ্যাপগুলো সাধারণ জিজ্ঞাসার উত্তর দিতে AI-চালিত চ্যাটবট ব্যবহার করে, ফলে উত্তর দেওয়ার সময় কমে এবং মানব এজেন্টরা আরও জটিল সমস্যায় মনোযোগ দেওয়ার সুযোগ পান।
- **উন্নত ব্যবহারকারী অভিজ্ঞতা**: ভয়েস শনাক্তকরণ, স্বাভাবিক ভাষা প্রক্রিয়াকরণ এবং পূর্বাভাসমূলক লেখার মতো বুদ্ধিমান বৈশিষ্ট্য দিয়ে AI সামগ্রিক ব্যবহারকারী অভিজ্ঞতা উন্নত করতে পারে।
উদাহরণ: Siri এবং Google Assistant-এর মতো ভার্চুয়াল সহকারী কণ্ঠস্বরের নির্দেশ বুঝতে ও তার জবাব দিতে AI ব্যবহার করে, ফলে ব্যবহারকারীরা সহজে তাদের ডিভাইসের সঙ্গে মিথস্ক্রিয়া করতে পারেন।

### সবই চমৎকার শোনাচ্ছে, তাই না? তাহলে AI এজেন্ট ফ্রেমওয়ার্কের প্রয়োজন কেন?

AI এজেন্ট ফ্রেমওয়ার্ক কেবল AI ফ্রেমওয়ার্কের চেয়ে বেশি কিছু। এগুলো এমন বুদ্ধিমান এজেন্ট তৈরির জন্য নকশা করা হয়েছে, যারা নির্দিষ্ট লক্ষ্য অর্জনে ব্যবহারকারী, অন্য এজেন্ট এবং পরিবেশের সঙ্গে মিথস্ক্রিয়া করতে পারে। এই এজেন্টগুলো স্বায়ত্তশাসিত আচরণ প্রদর্শন করতে, সিদ্ধান্ত নিতে এবং পরিবর্তিত পরিস্থিতির সঙ্গে মানিয়ে নিতে পারে। AI এজেন্ট ফ্রেমওয়ার্ক যে কয়েকটি গুরুত্বপূর্ণ সক্ষমতা দেয়, সেগুলো দেখা যাক:

- **এজেন্টদের সহযোগিতা ও সমন্বয়**: জটিল কাজ সমাধানে একসঙ্গে কাজ, যোগাযোগ এবং সমন্বয় করতে পারে এমন একাধিক AI এজেন্ট তৈরির সুযোগ দেয়।
- **কাজ স্বয়ংক্রিয়করণ ও ব্যবস্থাপনা**: বহু-ধাপের কর্মপ্রবাহ স্বয়ংক্রিয় করা, কাজ ভাগ করে দেওয়া এবং এজেন্টদের মধ্যে গতিশীলভাবে কাজ পরিচালনার ব্যবস্থা দেয়।
- **প্রাসঙ্গিকতা বোঝা ও মানিয়ে নেওয়া**: এজেন্টদের প্রেক্ষাপট বুঝতে, পরিবর্তিত পরিবেশের সঙ্গে মানিয়ে নিতে এবং রিয়েল-টাইম তথ্যের ভিত্তিতে সিদ্ধান্ত নিতে সক্ষম করে।

সংক্ষেপে, এজেন্ট আপনাকে আরও বেশি কিছু করতে, স্বয়ংক্রিয়করণকে পরবর্তী স্তরে নিতে এবং পরিবেশ থেকে শিখে মানিয়ে নিতে পারে এমন আরও বুদ্ধিমান সিস্টেম তৈরি করতে সাহায্য করে।

## এজেন্টের সক্ষমতা কীভাবে দ্রুত প্রোটোটাইপ, পুনরাবৃত্তি এবং উন্নত করা যায়?

এই ক্ষেত্র দ্রুত বদলাচ্ছে, তবে বেশিরভাগ AI এজেন্ট ফ্রেমওয়ার্কে কিছু সাধারণ বিষয় রয়েছে—যেমন মডিউলার উপাদান, সহযোগিতার টুল এবং রিয়েল-টাইমে শেখা—যেগুলো দ্রুত প্রোটোটাইপ তৈরি ও পুনরাবৃত্তিতে সাহায্য করে। চলুন এগুলো দেখে নেওয়া যাক:

- **মডিউলার উপাদান ব্যবহার করুন**: AI SDK-তে AI ও মেমরি সংযোগকারী, স্বাভাবিক ভাষা বা কোড প্লাগইন ব্যবহার করে ফাংশন কলিং, প্রম্পট টেমপ্লেটসহ আগে থেকে তৈরি উপাদান থাকে।
- **সহযোগিতার টুল কাজে লাগান**: নির্দিষ্ট ভূমিকা ও কাজসহ এজেন্ট নকশা করুন, যাতে তারা সহযোগিতামূলক কর্মপ্রবাহ পরীক্ষা ও পরিমার্জন করতে পারে।
- **রিয়েল-টাইমে শিখুন**: ফিডব্যাক লুপ তৈরি করুন, যাতে এজেন্টরা মিথস্ক্রিয়া থেকে শিখে গতিশীলভাবে তাদের আচরণ সামঞ্জস্য করতে পারে।

### মডিউলার উপাদান ব্যবহার করুন

Microsoft Agent Framework-এর মতো SDK-তে AI সংযোগকারী, টুলের সংজ্ঞা এবং এজেন্ট ব্যবস্থাপনার মতো আগে থেকে তৈরি উপাদান থাকে।

**দলগুলো কীভাবে এগুলো ব্যবহার করতে পারে**: শুরু থেকে তৈরি না করেই দলগুলো এসব উপাদান দ্রুত একত্র করে কার্যকর প্রোটোটাইপ বানাতে পারে, ফলে দ্রুত পরীক্ষা-নিরীক্ষা ও পুনরাবৃত্তি সম্ভব হয়।

**বাস্তবে এটি যেভাবে কাজ করে**: ব্যবহারকারীর ইনপুট থেকে তথ্য বের করতে আগে থেকে তৈরি পার্সার, ডেটা সংরক্ষণ ও পুনরুদ্ধারে মেমরি মডিউল এবং ব্যবহারকারীদের সঙ্গে মিথস্ক্রিয়ায় প্রম্পট জেনারেটর ব্যবহার করতে পারেন—এসব উপাদান শুরু থেকে তৈরি করার দরকার নেই।

**উদাহরণ কোড**. চলুন দেখি, কীভাবে আপনি Microsoft Agent Framework ব্যবহার করে `FoundryChatClient` টুল কলিংয়ের মাধ্যমে মডেলকে ব্যবহারকারীর ইনপুটের জবাব দিতে পারেন:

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

এই উদাহরণে দেখা যায়, ব্যবহারকারীর ইনপুট থেকে মূল তথ্য—যেমন ফ্লাইট বুকিংয়ের অনুরোধে যাত্রার স্থান, গন্তব্য এবং তারিখ—বের করতে কীভাবে আগে থেকে তৈরি পার্সার কাজে লাগানো যায়। এই মডিউলার পদ্ধতি আপনাকে উচ্চ-স্তরের লজিকে মনোযোগ দিতে সাহায্য করে।

### সহযোগিতার টুল কাজে লাগান

Microsoft Agent Framework-এর মতো ফ্রেমওয়ার্ক একসঙ্গে কাজ করতে পারে এমন একাধিক এজেন্ট তৈরিতে সহায়তা করে।

**দলগুলো কীভাবে এগুলো ব্যবহার করতে পারে**: দলগুলো নির্দিষ্ট ভূমিকা ও কাজসহ এজেন্ট নকশা করতে পারে, যাতে তারা সহযোগিতামূলক কর্মপ্রবাহ পরীক্ষা ও পরিমার্জন করে সামগ্রিক সিস্টেমের দক্ষতা বাড়াতে পারে।

**বাস্তবে এটি যেভাবে কাজ করে**: আপনি এজেন্টদের একটি দল তৈরি করতে পারেন, যেখানে প্রত্যেক এজেন্টের বিশেষায়িত কাজ থাকবে—যেমন ডেটা পুনরুদ্ধার, বিশ্লেষণ বা সিদ্ধান্ত গ্রহণ। ব্যবহারকারীর প্রশ্নের উত্তর দেওয়া বা কোনো কাজ সম্পন্ন করার মতো সাধারণ লক্ষ্য অর্জনে এজেন্টরা যোগাযোগ ও তথ্য আদান-প্রদান করতে পারে।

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

আগের কোডে দেখা যায়, ডেটা বিশ্লেষণে একাধিক এজেন্টের সম্মিলিত কাজ লাগে এমন একটি টাস্ক কীভাবে তৈরি করা যায়। প্রত্যেক এজেন্ট নির্দিষ্ট কাজ সম্পন্ন করে, আর কাঙ্ক্ষিত ফল পেতে এজেন্টদের সমন্বয়ের মাধ্যমে টাস্কটি সম্পন্ন হয়। বিশেষায়িত ভূমিকা দিয়ে নিবেদিত এজেন্ট তৈরি করলে কাজের দক্ষতা ও কার্যকারিতা বাড়াতে পারেন।

### রিয়েল-টাইমে শিখুন

উন্নত ফ্রেমওয়ার্কগুলো রিয়েল-টাইমে প্রেক্ষাপট বোঝা ও তার সঙ্গে মানিয়ে নেওয়ার সক্ষমতা দেয়।

**দলগুলো কীভাবে এগুলো ব্যবহার করতে পারে**: দলগুলো ফিডব্যাক লুপ তৈরি করতে পারে, যাতে এজেন্টরা মিথস্ক্রিয়া থেকে শিখে গতিশীলভাবে তাদের আচরণ সামঞ্জস্য করে; এর ফলে সক্ষমতা ক্রমাগত উন্নত ও পরিমার্জিত হয়।

**বাস্তবে এটি যেভাবে কাজ করে**: এজেন্টরা ব্যবহারকারীর ফিডব্যাক, পরিবেশগত ডেটা এবং কাজের ফল বিশ্লেষণ করে তাদের জ্ঞানভান্ডার হালনাগাদ করতে, সিদ্ধান্ত গ্রহণের অ্যালগরিদম সামঞ্জস্য করতে এবং সময়ের সঙ্গে কর্মদক্ষতা বাড়াতে পারে। এই পুনরাবৃত্তিমূলক শেখার প্রক্রিয়া এজেন্টদের পরিবর্তিত পরিস্থিতি ও ব্যবহারকারীর পছন্দের সঙ্গে মানিয়ে নিতে সাহায্য করে, ফলে সামগ্রিক সিস্টেমের কার্যকারিতা বাড়ে।

## Microsoft Agent Framework এবং Microsoft Foundry Agent Service-এর পার্থক্য কী?

এই পদ্ধতিগুলোর তুলনা করার অনেক উপায় আছে, তবে নকশা, সক্ষমতা এবং লক্ষ্যভিত্তিক ব্যবহারের ক্ষেত্র অনুযায়ী কয়েকটি মূল পার্থক্য দেখা যাক:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework এজেন্ট এবং বহু-এজেন্ট কর্মপ্রবাহ তৈরির জন্য SDK সরবরাহ করে। `FoundryChatClient` এটি আপনার অ্যাপ্লিকেশনকে Foundry প্রজেক্টের একটি মডেল ডিপ্লয়মেন্টের সঙ্গে সংযুক্ত করে; এটি Foundry-পরিচালিত এজেন্ট তৈরি বা প্রকাশ করে না। কোড ও টুলগুলো কলকারী প্রসেসে চলে, আর Azure identity কী ছাড়াই প্রবেশাধিকার দেয়।

**ব্যবহারের ক্ষেত্র**: টুল ব্যবহার, বহু-ধাপের কর্মপ্রবাহ এবং এন্টারপ্রাইজ ইন্টিগ্রেশনের পরিস্থিতিসহ প্রোডাকশন-প্রস্তুত AI এজেন্ট তৈরি।

Microsoft Agent Framework-এর কয়েকটি গুরুত্বপূর্ণ মূল ধারণা নিচে দেওয়া হলো:

- **এজেন্ট**. `FoundryChatClient` হলো মডেল ক্লায়েন্ট। এটি কল করলে `provider.as_agent()` আপনার অ্যাপ্লিকেশনে একটি Agent Framework এজেন্ট তৈরি হয়, যার নাম, নির্দেশনা এবং টুল নির্ধারিত থাকে। এজেন্টটি পারে:
  - **ব্যবহারকারীর বার্তা প্রক্রিয়াকরণ করতে** এবং আপনার Foundry প্রজেক্টের মডেল ডিপ্লয়মেন্ট ব্যবহার করে উত্তর তৈরি করতে।
  - **টুল কল করতে** কথোপকথনের প্রেক্ষাপট অনুযায়ী স্বয়ংক্রিয়ভাবে।
  - **কথোপকথন চালিয়ে যেতে** যখন আপনার অ্যাপ্লিকেশন একই থ্রেড পুনরায় ব্যবহার করে।

  এজেন্ট তৈরির কোডের একটি উদাহরণ এখানে দেওয়া হলো:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **টুল**. ফ্রেমওয়ার্কটি Python ফাংশনকে টুল হিসেবে সংজ্ঞায়িত করতে সমর্থন করে, যেগুলো এজেন্ট স্বয়ংক্রিয়ভাবে চালাতে পারে। এজেন্ট তৈরির সময় টুলগুলো নিবন্ধিত হয়:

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

- **বহু-এজেন্ট সমন্বয়**. আপনি ভিন্ন ভিন্ন বিশেষায়নসহ একাধিক এজেন্ট তৈরি করে তাদের কাজের সমন্বয় করতে পারেন:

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

- **Azure Identity ইন্টিগ্রেশন**. ফ্রেমওয়ার্কটি ব্যবহার করে `AzureCliCredential` (অথবা `DefaultAzureCredential`) নিরাপদ, কী-ছাড়া প্রমাণীকরণের জন্য, ফলে সরাসরি API key পরিচালনার প্রয়োজন হয় না।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (আগে Azure AI Agent Service নামে পরিচিত) এজেন্ট তৈরি, স্থাপন এবং স্কেল করার একটি পরিচালিত প্ল্যাটফর্ম। এটি Microsoft Foundry-এর সমর্থিত মডেল ও টুলসহ prompt agent, voice-based prompt agent এবং hosted agent সমর্থন করে।

Foundry পরিচয়, স্কেলিং এবং পর্যবেক্ষণযোগ্যতা দেয়। আপনার বেছে নেওয়া এজেন্টের ধরন নির্ধারণ করে Foundry অর্কেস্ট্রেশন পরিচালনা করবে, নাকি আপনার নিজের এজেন্ট কোড চালাবে।

প্রধান Python notebook এজেন্টকে আপনার kernel-এ চালায় এবং প্রজেক্টের Responses API-তে অনুরোধ পাঠায়। এর বদলে Foundry-তে এজেন্ট চালাতে একটি পরিচালিত prompt agent তৈরি করুন, অথবা আপনার ফ্রেমওয়ার্ক কোড hosted agent হিসেবে ডিপ্লয় করুন।

### পরিচালিত prompt agent তৈরি করুন

এর বিপরীতে `provider.as_agent()`, `project.agents.create_version()` আপনার প্রজেক্টে সংস্করণযুক্ত একটি সংজ্ঞা সংরক্ষণ করে। এই উদাহরণে [কোর্স সেটআপ](../00-course-setup/README.md)থেকে কনফিগারেশন ব্যবহার করা হয়েছে। এটি একই কথোপকথনে একটি মেনু সহকারীকে দুটি প্রশ্ন করে, তারপর কথোপকথন ও তৈরি করা সংস্করণটি মুছে দেয়।

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Microsoft Copilot harness দিয়ে prompt agent তৈরি করুন (প্রিভিউ)

harness হলো একটি ঐচ্ছিক রানটাইম **নতুন prompt agent-এর**, জন্য, এটি অন্য কোনো এজেন্টের ধরন নয়। চালান [harness তৈরির ও আহ্বানের নমুনাটি](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) সম্পন্ন করার পর repository root থেকে [কোর্স সেটআপ](../00-course-setup/README.md)। এটি `.env`এ থাকা প্রজেক্ট endpoint ও মডেল ডিপ্লয়মেন্ট ব্যবহার করে, স্বতন্ত্র নামের একটি prompt agent তৈরি করে, agent-scoped Responses client-এর মাধ্যমে সেটিকে আহ্বান করে, তারপর কথোপকথন ও এজেন্ট মুছে দেয়।

নমুনাটি harness-কে তার বিচ্ছিন্ন কর্মক্ষেত্রে একটি কাল্পনিক ভ্রমণসূচি তৈরি ও পড়তে বলে। বিল্ট-ইন কর্মক্ষেত্রের টুলগুলো ডিফল্টভাবে সক্রিয় থাকে, তবে মডেল ও টুলের প্রাপ্যতা প্রজেক্টের অঞ্চল এবং পরিষেবা নীতির ওপর নির্ভর করে। প্রজেক্টে প্রয়োজন **Foundry User**, ভূমিকা, এবং মডেলটিকে harness সমর্থন করে এমন অঞ্চলে reasoning ও tool calling সমর্থন করতে হবে। প্রিভিউ বৈশিষ্ট্য পরিবর্তিত হতে পারে, এবং Microsoft প্রোডাকশনে Foundry harness preview ব্যবহারের সুপারিশ করে না। harness-এর জন্য স্পষ্টভাবে একটি কথোপকথন এবং agent-scoped endpoint দিতে হয়; এর বদলে project-level Responses endpoint বা `previous_response_id`.

### hosted agent ডিপ্লয় করুন

hosted agent Foundry-তে আপনার ফ্রেমওয়ার্ক কোড চালায়। উপরের prompt-agent উদাহরণের মতো নয়, এই পদ্ধতিতে অ্যাপ্লিকেশন কোড প্যাকেজ ও ডিপ্লয় করা হয় এবং এর জন্য **Foundry Project Manager** ভূমিকা, সামঞ্জস্যপূর্ণ প্রজেক্ট/মডেল এবং Application Insights-এর মতো hosted-agent-এর পূর্বশর্ত প্রয়োজন। অনুসরণ করুন [hosted-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) এবং এর [Microsoft Agent Framework Responses নমুনা](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) হালনাগাদ, শুরু থেকে শেষ পর্যন্ত তৈরি, ডিপ্লয়, আহ্বান ও পরিষ্কার করার কর্মপ্রবাহের জন্য।

বিদ্যমান [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) দেখায়, কীভাবে ফ্রেমওয়ার্ক কোড স্থানীয়ভাবে Responses প্রোটোকল পরিবেশন করতে পারে; এটি নিজে Foundry ডিপ্লয়মেন্ট নয়। দেখুন [Lesson 16](../16-deploying-scalable-agents/README.md) প্রোডাকশনে ডিপ্লয় করার ধরনগুলোর জন্য।

### মূল ধারণা

- **এজেন্ট সংস্করণ**: Foundry-তে সংরক্ষিত মডেল, নির্দেশনা ও টুল। এজেন্টকে নাম দিয়ে উল্লেখ করলে পরিষেবাটি প্রতিটি ধাপে সেই সংজ্ঞা ব্যবহার করতে পারে।
- **কথোপকথন**: পরিষেবার পাশে সংরক্ষিত ইতিহাস, যা উভয় কলের মধ্যে ভাগ করা হয়। এর ID পুনরায় ব্যবহার করলে মেনু সহকারী বুঝতে পারে “এটি” বলতে কী বোঝানো হয়েছে।
- **রেসপন্স**: একটি ধাপের ফল, যার মধ্যে লেখা ও টুল কল থাকতে পারে। পড়ুন `output_text` লেখার উত্তর পেতে।

দেখুন [Microsoft Foundry prompt-agent quickstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) পরিষেবার জীবনচক্র ও অন্যান্য ভাষার উদাহরণের জন্য।

**ব্যবহারের ক্ষেত্র**: Microsoft Foundry Agent Service নিরাপদ, স্কেলযোগ্য এবং নমনীয় AI এজেন্ট ডিপ্লয়মেন্টের প্রয়োজন আছে এমন এন্টারপ্রাইজ অ্যাপ্লিকেশনের জন্য নকশা করা হয়েছে।

## এই পদ্ধতিগুলোর মধ্যে পার্থক্য কী?
 
দুটি পদ্ধতির মধ্যে মিল আছে বলে মনে হতে পারে, তবে নকশা, সক্ষমতা এবং লক্ষ্যভিত্তিক ব্যবহারের ক্ষেত্র অনুযায়ী কিছু গুরুত্বপূর্ণ পার্থক্য রয়েছে:
 
- **Microsoft Agent Framework (MAF)**: AI এজেন্ট তৈরির জন্য একটি প্রোডাকশন-প্রস্তুত SDK। এটি টুল কলিং, কথোপকথন ব্যবস্থাপনা এবং Azure identity ইন্টিগ্রেশনসহ এজেন্ট তৈরির জন্য সরলীকৃত API দেয়।
- **Microsoft Foundry Agent Service**: Microsoft Foundry-তে এজেন্টের জন্য একটি প্ল্যাটফর্ম ও ডিপ্লয়মেন্ট পরিষেবা। এটি Azure OpenAI, Azure AI Search, Bing Search এবং কোড এক্সিকিউশনের মতো পরিষেবার সঙ্গে বিল্ট-ইন সংযোগ দেয়।
 
এখনও বুঝতে পারছেন না কোনটি বেছে নেবেন?

### ব্যবহারের ক্ষেত্র
 
কয়েকটি সাধারণ ব্যবহারের ক্ষেত্র দেখে আমরা আপনাকে সিদ্ধান্ত নিতে সাহায্য করতে পারি:
 
> প্রশ্ন: আমি প্রোডাকশন AI এজেন্ট অ্যাপ্লিকেশন তৈরি করছি এবং দ্রুত শুরু করতে চাই
>

>উত্তর: Microsoft Agent Framework একটি চমৎকার পছন্দ। এটি `FoundryChatClient` এর মাধ্যমে একটি সহজ, Python-ধাঁচের API দেয়, যার সাহায্যে কয়েক লাইনের কোডেই টুল ও নির্দেশনাসহ এজেন্ট নির্ধারণ করা যায়।

>প্রশ্ন: Search ও কোড এক্সিকিউশনের মতো Azure ইন্টিগ্রেশনসহ এন্টারপ্রাইজ-মানের ডিপ্লয়মেন্ট আমার দরকার
>
> উ: Microsoft Foundry Agent Service সবচেয়ে উপযুক্ত। এটি একটি প্ল্যাটফর্ম পরিষেবা, যাতে একাধিক মডেল, Azure AI Search, Bing Search এবং Azure Functions-এর জন্য অন্তর্নির্মিত সুবিধা রয়েছে। Foundry Portal-এ সহজেই আপনার এজেন্ট তৈরি করে বৃহৎ পরিসরে ডেপ্লয় করা যায়।
 
> প্র: আমি এখনও বিভ্রান্ত—শুধু একটি বিকল্প বলুন
>
> উ: এজেন্ট তৈরি করতে Microsoft Agent Framework দিয়ে শুরু করুন, এরপর উৎপাদন পরিবেশে ডেপ্লয় ও স্কেল করার প্রয়োজন হলে Microsoft Foundry Agent Service ব্যবহার করুন। এই পদ্ধতিতে এন্টারপ্রাইজে ডেপ্লয় করার সুস্পষ্ট পথ রেখে এজেন্টের লজিকে দ্রুত পুনরাবৃত্তি করতে পারবেন।
 
মূল পার্থক্যগুলো একটি সারণিতে সংক্ষেপে দেখি:

| ফ্রেমওয়ার্ক | মূল লক্ষ্য | মূল ধারণা | ব্যবহারের ক্ষেত্র |
| --- | --- | --- | --- |
| Microsoft Agent Framework | টুল কলিং-সহ সরলীকৃত এজেন্ট SDK | এজেন্ট, টুল, Azure Identity | AI এজেন্ট তৈরি, টুল ব্যবহার, বহু-ধাপের ওয়ার্কফ্লো |
| Microsoft Foundry Agent Service | নমনীয় মডেল, এন্টারপ্রাইজ নিরাপত্তা, কোড তৈরি, টুল কলিং | মডিউলারিটি, সহযোগিতা, প্রক্রিয়া অর্কেস্ট্রেশন | নিরাপদ, স্কেলযোগ্য ও নমনীয় AI এজেন্ট ডেপ্লয়মেন্ট |

## Microsoft এজেন্টের ধরন এক নজরে

Microsoft প্ল্যাটফর্ম অনুযায়ী এজেন্টকে শ্রেণিবদ্ধ করে, তাই একই শব্দে ভিন্ন ভিন্ন বিকল্প বোঝাতে পারে। একটি প্রশ্ন দিয়ে শুরু করুন: **অর্কেস্ট্রেশন ও রানটাইমের নিয়ন্ত্রণ কার হাতে—Microsoft-এর, নাকি আপনার?** অর্কেস্ট্রেশন বলতে পরবর্তী পদক্ষেপ কী হবে তা নির্ধারণ করা বোঝায়: কোনো মডেল কল করা, টুল ব্যবহার করা, নাকি কাজ অর্পণ করা। রানটাইম হলো সেই পরিবেশ, যা এসব পদক্ষেপ সম্পাদন করে।

এই প্রশ্নটিকে Lesson 01-এ আলোচিত আচরণভিত্তিক এজেন্টের ধরন থেকে আলাদা রাখুন। লক্ষ্যভিত্তিক ভ্রমণ সহকারী কয়েকটি ভিন্ন Microsoft প্ল্যাটফর্ম ব্যবহার করতে পারে। এখানে আপনি এজেন্টটি কীভাবে তৈরি ও চালাবেন, তা বেছে নিচ্ছেন—এর লক্ষ্য বদলাচ্ছেন না। প্রথমে ঠিক করুন, এজেন্টের কার্যসম্পাদনের কতটা নিয়ন্ত্রণ আপনার হাতে রাখতে হবে; তারপর প্ল্যাটফর্মের বিকল্পগুলো তুলনা করুন।

### Microsoft 365 Copilot

আপনার ব্যবহারকারীরা Microsoft 365 Copilot-এ কাজ করলে, Copilot-এর নিজস্ব ইঞ্জিন সম্প্রসারণ করা এবং নিজস্ব ইঞ্জিনসহ কোনো এজেন্ট সংযুক্ত করার মধ্যে বেছে নিন। দুই পদ্ধতিতেই মানুষ যেখানে কাজ করে সেখানে এজেন্ট রাখা যায়; মূল পার্থক্য হলো, এর মডেল ও অর্কেস্ট্রেশনের নিয়ন্ত্রণ কার হাতে।

| ধরন | এটি কী | কে চালায় | যা দিয়ে তৈরি করবেন |
| --- | --- | --- | --- |
| ডিক্লারেটিভ এজেন্ট | Copilot-এর অর্কেস্ট্রেটর ও মডেলে আপনার নির্দেশনা, জ্ঞান এবং অ্যাকশন যোগ করে। Microsoft 365-এর নিরাপত্তা, কমপ্লায়েন্স এবং Responsible AI-এর শর্তাবলি উত্তরাধিকারসূত্রে পায়। | Microsoft Microsoft 365-এ ইঞ্জিনটি চালায়। অতিরিক্ত এজেন্ট হোস্টিংয়ের প্রয়োজন নেই। | Agent Builder বা Copilot Studio; সমর্থিত প্রো-কোড পরিস্থিতির জন্য বর্তমান সুপারিশ হলো Work IQ Dev Tools। |
| কাস্টম ইঞ্জিন এজেন্ট | জটিল, স্বয়ংক্রিয় বা এজেন্ট-টু-এজেন্ট পরিস্থিতির জন্য মডেল, অর্কেস্ট্রেশন, জ্ঞান এবং দক্ষতা বেছে নেওয়ার সুযোগ দেয়। | আপনার বেছে নেওয়া ইঞ্জিন Copilot-এর অন্তর্নির্মিত অর্কেস্ট্রেশনের বাইরে চলে। কাস্টম সমাধান Microsoft 365-এর বাইরে হোস্ট করতে হয়; Copilot Studio একটি পরিচালিত বিকল্প দেয়। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

এজেন্টটি যে অ্যাপে দেখা যায়, শুধু তার ভিত্তিতে বেছে নেবেন না। Teams বা Outlook-এ অভিজ্ঞতা থাকলেই সেটি ডিক্লারেটিভ এজেন্ট হয়ে যায় না। সেই অভিজ্ঞতার পেছনে নিজস্ব মডেল ও অর্কেস্ট্রেশন প্রয়োজন হলে কাস্টম ইঞ্জিন এজেন্ট বিবেচনা করুন। কাস্টম ইঞ্জিন ব্যবহার করলে আপনার সমাধান যেন নিরাপত্তা, কমপ্লায়েন্স এবং Responsible AI-এর শর্ত পূরণ করে, সেটি নিশ্চিত করার দায়িত্বও আপনার।

### Microsoft Foundry Agent Service

Azure-এ Foundry Agent Service কনফিগারেশন ও কোডের মধ্যে একই ধরনের বিকল্প দেয়। নির্দেশনা, মডেল এবং টুল দিয়েই আপনার প্রয়োজন বোঝানো গেলে prompt agent বেছে নিন। আপনার অ্যাপ্লিকেশনকে ফ্রেমওয়ার্ক ও অর্কেস্ট্রেশন সরবরাহ করতে হলে hosted agent বেছে নিন।

| ধরন | এটি কী | কে চালায় | যখন এটি বেছে নেবেন |
| --- | --- | --- | --- |
| Prompt agent | মডেল, নির্দেশনা ও টুলের সংস্করণযুক্ত কনফিগারেশন, যা Responses API-এর মাধ্যমে আহ্বান করা হয়। | Foundry অর্কেস্ট্রেশন ও রানটাইম চালায়। | অর্কেস্ট্রেশন কোড ডেপ্লয় না করে দ্রুততম উপায়টি চান। |
| Microsoft Copilot harness-সহ prompt agent (প্রিভিউ) | একই prompt agent-এর ধরন, তবে ঐচ্ছিক পরিচালিত harness রানটাইমসহ। | Foundry harness এবং এর বিচ্ছিন্ন ওয়ার্কস্পেস চালায়। | সমর্থিত বহু-ধাপের ফাইল, টুল বা skill-ভিত্তিক কাজ প্রয়োজন এবং প্রিভিউয়ের সীমাবদ্ধতা মেনে নিতে পারবেন। |
| ভয়েসভিত্তিক prompt agent | Voice Live-এর মাধ্যমে সংযুক্ত রিয়েল-টাইম ভয়েস এজেন্ট। | Foundry ভয়েস অর্কেস্ট্রেশন পরিচালনা করে। | ভয়েস অর্কেস্ট্রেশন হোস্ট না করেই কথোপকথনভিত্তিক মিথস্ক্রিয়া চান। |
| Hosted agent | আপনার কোড ও ফ্রেমওয়ার্ক—যেমন Microsoft Agent Framework বা LangGraph—একটি কনটেইনারে চলে। | এজেন্টের লজিকের মালিক আপনি; Foundry এন্ডপয়েন্ট, পরিচয়, স্কেলিং এবং পর্যবেক্ষণযোগ্যতা সরবরাহ করে। | আপনার নিজস্ব ফ্রেমওয়ার্ক, স্টেট, মিডলওয়্যার বা বহু-এজেন্ট অর্কেস্ট্রেশন প্রয়োজন। কোর্সের Agent Framework কোড ডেপ্লয় করার পথ এটিই। |

Foundry কল করতে কোনো সংরক্ষিত এজেন্ট থাকা আবশ্যক নয়। প্রতিটি অনুরোধে আপনার অ্যাপ্লিকেশন মডেল, নির্দেশনা এবং টুল সরবরাহ করলে সরাসরি Responses API কল করুন। এই বিকল্পটিকে সংরক্ষিত prompt agent থেকে আলাদা রাখুন: এজেন্টের সংজ্ঞা সংস্করণযুক্ত Foundry এজেন্ট রিসোর্সে নয়, আপনার অ্যাপ্লিকেশনে থাকে।

> [!NOTE]
> Foundry declarative workflows (প্রিভিউ) ১ ডিসেম্বর ২০২৬-এ অবসরে যাচ্ছে। এর পরিবর্তে Microsoft Agent Framework দিয়ে কোডভিত্তিক অর্কেস্ট্রেশন ব্যবহার করুন। এই অবসরের ফলে hosted agent-এ কোডভিত্তিক অর্কেস্ট্রেশন প্রভাবিত হবে না। দেখুন [ওয়ার্কফ্লো মাইগ্রেশনের নির্দেশিকা](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness—নতুন এজেন্টের ধরন নয়, একটি রানটাইম

Harness হলো মডেলের চারপাশের এমন একটি ইঞ্জিন, যা এজেন্টের লুপ চালায়। **Microsoft Copilot harness (প্রিভিউ)** রানটাইমে পরবর্তী পদক্ষেপ ঠিক করে, টুল কল করে, skill প্রয়োগ করে, স্যান্ডবক্সে ফাইল নিয়ে কাজ করে এবং সাবএজেন্টদের কাছে কাজ অর্পণ করে। Microsoft সেই লুপ ও স্যান্ডবক্স চালায়; আপনি জ্ঞান, skill এবং টুল সরবরাহ করেন।

**Foundry-তে (পাবলিক প্রিভিউ)**, ২৮ অক্টোবর ২০২৬-এ ঘোষণা করা হয়েছে, harness হলো prompt agent-এর জন্য একটি ঐচ্ছিক রানটাইম। আপনার রিসোর্স prompt agent-ই থাকে এবং আপনি এখনও Responses API-এর মাধ্যমে এটি আহ্বান করেন। এই রানটাইম নির্বাচন করলে আপনার এজেন্ট hosted agent-এ পরিণত হয় না।

এতে অন্তর্নির্মিত ফাইল-সিস্টেম, শেল, ওয়েব-ফেচ এবং সাবএজেন্ট টুলের পাশাপাশি সমর্থিত MCP টুল ও পুনর্ব্যবহারযোগ্য skill যোগ হয়, যেগুলো ফোল্ডার হিসেবে প্যাকেজ করা থাকে, যার নাম `SKILL.md`। প্রতিটি কথোপকথনের জন্য আলাদা স্যান্ডবক্সযুক্ত ওয়ার্কস্পেস তৈরি হয়। এই ধারণাটিকে [Lesson 12-এর কনটেক্সট ইঞ্জিনিয়ারিং](../12-context-engineering/README.md)-এর সঙ্গে মিলিয়ে দেখুন: skill এজেন্টকে কাজের জন্য পুনর্ব্যবহারযোগ্য পদ্ধতি ও সহায়ক প্রসঙ্গ দেয়।

**Copilot Studio-তে (প্রিভিউ)**, harness হলো স্ট্যান্ডার্ড harness-এর বিকল্প। স্পষ্ট কথোপকথনের topic তৈরি না করে সাধারণ ভাষায় এজেন্টের বর্ণনা দিন। skill prompt tool-এর বদলে ব্যবহার হয়, hook topic-এর বদলে ব্যবহৃত হয় এবং code interpreter অন্তর্নির্মিত থাকে। মেমরি (প্রিভিউ) আগের মিথস্ক্রিয়া থেকে প্রসঙ্গ যোগ করে; পর্যালোচনা করুন [Lesson 13](../13-agent-memory/README.md) অন্তর্নিহিত মেমরির ধারণাগুলোর জন্য। ব্যবহারভিত্তিক বিলিংয়ের মাধ্যমে এসব এজেন্ট তৈরি, পরীক্ষা, মূল্যায়ন এবং ব্যবহার করতে Copilot Credits খরচ হতে পারে।

এটি বেছে নেওয়ার আগে প্রিভিউয়ের সীমা যাচাই করুন। Foundry-তে এজেন্ট তৈরির সময়ই harness নির্বাচন করুন; বিদ্যমান এজেন্টে এটি বদলানো যায় না এবং নিজস্ব মডেল ব্যবহারের সুবিধা সমর্থিত নয়। Copilot Studio-তেও তৈরির সময়ই নির্বাচন করতে হয়, তবে বর্তমান নথি অনুযায়ী standard-harness এজেন্ট থেকে harness-চালিত এজেন্ট তৈরি করা যায়; আবার আগেরটিতে ফেরানো সমর্থিত নয়। দুই প্ল্যাটফর্মে মাইগ্রেশনের বিকল্প একই হবে—এমন ধরে নেবেন না। Microsoft উৎপাদন কাজের জন্য Foundry harness-এর প্রিভিউ ব্যবহারের সুপারিশ করে না।

### কোনটি বেছে নেব?

> প্র: আমার এজেন্ট Teams বা Outlook-এ থাকে, আর চাই Microsoft সবকিছু চালাক।
>
> উ: Microsoft 365 Copilot-এর ইঞ্জিন ব্যবহার করে একটি ডিক্লারেটিভ এজেন্ট বেছে নিন।

> প্র: Azure-এ দ্রুততম নিয়ন্ত্রিত এজেন্টটি চাই।
>
> উ: Foundry prompt agent দিয়ে শুরু করুন।

> প্র: আমার prompt agent-এর বহু-ধাপের ফাইল, টুল এবং skill-ভিত্তিক কাজ দরকার, আর প্রিভিউ ব্যবহার করতে আপত্তি নেই।
>
> উ: Microsoft Copilot harness-সহ prompt agent বিবেচনা করুন (প্রিভিউ).

> প্র: আমার নিজস্ব ফ্রেমওয়ার্ক, স্টেট, মিডলওয়্যার বা বহু-এজেন্ট অর্কেস্ট্রেশন দরকার।
>
> উ: Foundry hosted agent বেছে নিন।

> প্র: আমার নিজস্ব মডেল ও অর্কেস্ট্রেশন দরকার, তবে ব্যবহারকারীরা Microsoft 365 Copilot-এ এজেন্টের সঙ্গে যোগাযোগ করবেন।
>
> উ: কাস্টম ইঞ্জিন এজেন্ট বেছে নিন।

মনে রাখার সহজ নিয়ম: **Microsoft-কে কি মূল নিয়ন্ত্রণ দিতে চান? ডিক্লারেটিভ বা prompt agent। নিজে নিয়ন্ত্রণ করতে চান? কাস্টম ইঞ্জিন বা hosted agent.** এখানে “মূল নিয়ন্ত্রণ” বলতে অর্কেস্ট্রেশন বোঝায়, শুধু মডেল নির্বাচন নয়।

### জ্ঞান যাচাই

**১. Microsoft Copilot harness কি নতুন এজেন্টের ধরন?**

<details>
<summary>উত্তর</summary>

না। এটি রানটাইম বেছে নেওয়ার বিষয়; Foundry prompt agent prompt agent-ই থাকে।
</details>

**২. Foundry-এর কোন এজেন্টের ধরন Microsoft Agent Framework কোড ডেপ্লয় করে?**

<details>
<summary>উত্তর</summary>

Hosted agent।
</details>

**৩. Microsoft 365-এর কোন এজেন্টের ধরন Copilot-এর নিজস্ব অর্কেস্ট্রেটর ব্যবহার করে?**

<details>
<summary>উত্তর</summary>

ডিক্লারেটিভ এজেন্ট।
</details>

## আমি কি আমার বিদ্যমান Azure ইকোসিস্টেমের টুলগুলো সরাসরি সংযুক্ত করতে পারি, নাকি স্বতন্ত্র সমাধান দরকার?

উত্তর হলো হ্যাঁ—আপনি বিদ্যমান Azure ইকোসিস্টেমের টুলগুলো সরাসরি সংযুক্ত করতে পারেন, বিশেষ করে Microsoft Foundry Agent Service-এর সঙ্গে, কারণ এটি অন্যান্য Azure পরিষেবার সঙ্গে নির্বিঘ্নে কাজ করার জন্য তৈরি। উদাহরণস্বরূপ, Bing, Azure AI Search এবং Azure Functions সংযুক্ত করতে পারেন। Microsoft Foundry-এর সঙ্গেও এর গভীর সংযোগ রয়েছে।

Microsoft Agent Framework-ও Azure পরিষেবার সঙ্গে সংযুক্ত হয় `FoundryChatClient` এবং Azure identity-এর মাধ্যমে, ফলে আপনার এজেন্ট টুল থেকে সরাসরি Azure পরিষেবা কল করতে পারেন।

## নমুনা কোড

Foundry নোটবুকের জন্য সম্পন্ন করুন [কোর্স সেটআপ এবং সাইন-ইন যাচাই](../00-course-setup/README.md#verify-your-setup)। আলাদা Azure OpenAI নোটবুকটি সরাসরি একটি মডেল কল করে; সেখানে সফলভাবে চালানো হলে আপনার Foundry প্রজেক্টে অ্যাক্সেস যাচাই হয় না।

- পোর্টাল অনুশীলন: [Microsoft Foundry-তে একটি এজেন্ট তৈরি করুন](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness-সহ Foundry prompt agent তৈরি ও আহ্বান করুন (প্রিভিউ)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [একটি hosted Agent Framework এজেন্ট ডেপ্লয় করুন](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Framework নিয়ে আরও প্রশ্ন আছে?

যোগ দিন [Microsoft Foundry Discord-এ](https://discord.com/invite/ATgtXmAS5D) অন্য শিক্ষার্থীদের সঙ্গে পরিচিত হতে, অফিস আওয়ার্সে অংশ নিতে এবং AI এজেন্ট-সংক্রান্ত প্রশ্নের উত্তর পেতে।

## তথ্যসূত্র

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework-এর সংক্ষিপ্ত বিবরণ</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot-এর ডিক্লারেটিভ ও কাস্টম ইঞ্জিন এজেন্টের তুলনা</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service-এর সংক্ষিপ্ত বিবরণ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry-তে prompt agent</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">একটি hosted agent ডেপ্লয় করুন</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent নমুনা</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">prompt agent-এর সঙ্গে Microsoft Copilot harness ব্যবহার (প্রিভিউ)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry-তে Microsoft Copilot harness ঘোষণার বিবরণ (২৮ অক্টোবর ২০২৬)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio-তে Microsoft Copilot harness (প্রিভিউ)</a>

## আগের পাঠ

[AI এজেন্ট ও এজেন্ট ব্যবহারের ক্ষেত্রের পরিচিতি](../01-intro-to-ai-agents/README.md)

## পরের পাঠ

[Agentic Design Pattern বোঝা](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->