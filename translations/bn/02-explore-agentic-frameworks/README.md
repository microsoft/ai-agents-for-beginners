[![AI এজেন্ট ফ্রেমওয়ার্কগুলো ঘুরে দেখা](../../../translated_images/bn/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(এই পাঠের ভিডিও দেখতে উপরের ছবিতে ক্লিক করুন)_

# AI এজেন্ট ফ্রেমওয়ার্কগুলো ঘুরে দেখা

AI এজেন্ট ফ্রেমওয়ার্ক হলো এমন সফটওয়্যার প্ল্যাটফর্ম, যা AI এজেন্ট তৈরি, স্থাপন ও পরিচালনা সহজ করার জন্য নকশা করা হয়েছে। এই ফ্রেমওয়ার্কগুলো ডেভেলপারদের আগে থেকে তৈরি উপাদান, অ্যাবস্ট্রাকশন ও টুল দেয়, যা জটিল AI সিস্টেমের উন্নয়নকে সহজ করে।

এই ফ্রেমওয়ার্কগুলো AI এজেন্ট তৈরির সাধারণ চ্যালেঞ্জগুলো মোকাবিলায় মানসম্মত পদ্ধতি দিয়ে ডেভেলপারদের তাদের অ্যাপ্লিকেশনের বিশেষ দিকগুলোতে মনোযোগ দিতে সাহায্য করে। এগুলো AI সিস্টেম তৈরির স্কেলযোগ্যতা, সহজলভ্যতা ও দক্ষতা বাড়ায়।

## ভূমিকা 

এই পাঠে আলোচনা করা হবে:

- AI এজেন্ট ফ্রেমওয়ার্ক কী এবং এগুলো ডেভেলপারদের কী করতে সক্ষম করে?
- দলগুলো কীভাবে এগুলো ব্যবহার করে দ্রুত প্রোটোটাইপ তৈরি, পুনরাবৃত্তি এবং তাদের এজেন্টের সক্ষমতা উন্নত করতে পারে?
- Microsoft-এর তৈরি ফ্রেমওয়ার্ক ও টুলগুলোর মধ্যে পার্থক্য কী (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> এবং <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- আমি কি আমার বিদ্যমান Azure ইকোসিস্টেমের টুলগুলো সরাসরি যুক্ত করতে পারি, নাকি স্বতন্ত্র সমাধান দরকার?
- Microsoft Foundry Agent Service কী এবং এটি কীভাবে আমাকে সাহায্য করছে?
- Microsoft-এর কোন ধরনের এজেন্ট আপনার প্রয়োজনের সঙ্গে মানানসই, এবং Microsoft Copilot harness কীভাবে (প্রিভিউ) রানটাইম পরিবর্তন করে?

## শেখার লক্ষ্য

এই পাঠের লক্ষ্য আপনাকে নিচের বিষয়গুলো বুঝতে সাহায্য করা:

- AI উন্নয়নে AI এজেন্ট ফ্রেমওয়ার্কের ভূমিকা।
- বুদ্ধিমান এজেন্ট তৈরি করতে AI এজেন্ট ফ্রেমওয়ার্ক কীভাবে কাজে লাগাতে হয়।
- AI এজেন্ট ফ্রেমওয়ার্কের মাধ্যমে সম্ভব হওয়া মূল সক্ষমতাগুলো।
- Microsoft Agent Framework এবং Microsoft Foundry Agent Service-এর পার্থক্য।
- অর্কেস্ট্রেশন ও রানটাইমের দায়িত্ব কার, তার ভিত্তিতে Microsoft-এর এজেন্টের ধরন বেছে নেওয়া এবং এজেন্টের ধরন ও Microsoft Copilot harness-এর মধ্যে পার্থক্য বোঝা (প্রিভিউ).

## AI এজেন্ট ফ্রেমওয়ার্ক কী এবং এগুলো ডেভেলপারদের কী করতে সক্ষম করে?

প্রচলিত AI ফ্রেমওয়ার্কগুলো আপনার অ্যাপে AI যুক্ত করতে এবং নিচের উপায়গুলোতে অ্যাপগুলোকে উন্নত করতে সাহায্য করতে পারে:

- **ব্যক্তিগতকরণ**: AI ব্যবহারকারীর আচরণ ও পছন্দ বিশ্লেষণ করে ব্যক্তিগতকৃত সুপারিশ, বিষয়বস্তু ও অভিজ্ঞতা দিতে পারে।
উদাহরণ: Netflix-এর মতো স্ট্রিমিং পরিষেবা দেখার ইতিহাসের ভিত্তিতে সিনেমা ও অনুষ্ঠান সাজেস্ট করতে AI ব্যবহার করে, যা ব্যবহারকারীর সম্পৃক্ততা ও সন্তুষ্টি বাড়ায়।
- **স্বয়ংক্রিয়করণ ও দক্ষতা**: AI পুনরাবৃত্তিমূলক কাজ স্বয়ংক্রিয় করতে, কর্মপ্রবাহ সহজ করতে এবং পরিচালনাগত দক্ষতা বাড়াতে পারে।
উদাহরণ: গ্রাহকসেবা অ্যাপগুলো সাধারণ প্রশ্নের উত্তর দিতে AI-চালিত চ্যাটবট ব্যবহার করে। এতে উত্তর দেওয়ার সময় কমে এবং আরও জটিল সমস্যার জন্য মানব এজেন্টরা সময় পান।
- **উন্নত ব্যবহারকারী অভিজ্ঞতা**: কণ্ঠ শনাক্তকরণ, স্বাভাবিক ভাষা প্রক্রিয়াকরণ এবং পূর্বাভাসমূলক লেখার মতো বুদ্ধিমান বৈশিষ্ট্য দিয়ে AI সামগ্রিক ব্যবহারকারী অভিজ্ঞতা উন্নত করতে পারে।
উদাহরণ: Siri ও Google Assistant-এর মতো ভার্চুয়াল সহকারী কণ্ঠের নির্দেশ বুঝতে ও তার জবাব দিতে AI ব্যবহার করে, ফলে ব্যবহারকারীরা সহজে নিজেদের ডিভাইসের সঙ্গে যোগাযোগ করতে পারেন।

### সবই তো দারুণ শোনাচ্ছে, তাই না? তাহলে AI এজেন্ট ফ্রেমওয়ার্কের দরকার কেন?

AI এজেন্ট ফ্রেমওয়ার্ক শুধু AI ফ্রেমওয়ার্কের চেয়ে বেশি কিছু। এগুলো এমন বুদ্ধিমান এজেন্ট তৈরির জন্য নকশা করা হয়েছে, যারা নির্দিষ্ট লক্ষ্য অর্জনে ব্যবহারকারী, অন্য এজেন্ট এবং পরিবেশের সঙ্গে মিথস্ক্রিয়া করতে পারে। এই এজেন্টগুলো স্বায়ত্তশাসিত আচরণ দেখাতে, সিদ্ধান্ত নিতে এবং পরিবর্তিত পরিস্থিতির সঙ্গে মানিয়ে নিতে পারে। AI এজেন্ট ফ্রেমওয়ার্কের মাধ্যমে সম্ভব হওয়া কয়েকটি মূল সক্ষমতা দেখে নেওয়া যাক:

- **এজেন্টদের সহযোগিতা ও সমন্বয়**: জটিল কাজ সমাধানে একসঙ্গে কাজ, যোগাযোগ ও সমন্বয় করতে পারে—এমন একাধিক AI এজেন্ট তৈরির সুযোগ দেয়।
- **কাজ স্বয়ংক্রিয়করণ ও ব্যবস্থাপনা**: একাধিক ধাপের কর্মপ্রবাহ স্বয়ংক্রিয় করা, কাজ বণ্টন করা এবং এজেন্টদের মধ্যে গতিশীলভাবে কাজ পরিচালনার ব্যবস্থা দেয়।
- **প্রাসঙ্গিকতা বোঝা ও অভিযোজন**: এজেন্টকে প্রাসঙ্গিকতা বুঝতে, পরিবর্তনশীল পরিবেশের সঙ্গে মানিয়ে নিতে এবং রিয়েল-টাইম তথ্যের ভিত্তিতে সিদ্ধান্ত নিতে সক্ষম করে।

সংক্ষেপে, এজেন্ট আপনাকে আরও বেশি কিছু করতে, স্বয়ংক্রিয়করণকে পরবর্তী পর্যায়ে নিতে এবং পরিবেশ থেকে শিখে তার সঙ্গে মানিয়ে নিতে পারে—এমন আরও বুদ্ধিমান সিস্টেম তৈরি করতে সাহায্য করে।

## কীভাবে দ্রুত প্রোটোটাইপ তৈরি, পুনরাবৃত্তি এবং এজেন্টের সক্ষমতা উন্নত করবেন?

এই ক্ষেত্র দ্রুত বদলাচ্ছে, তবে বেশির ভাগ AI এজেন্ট ফ্রেমওয়ার্কে কিছু সাধারণ বিষয় আছে, যা দ্রুত প্রোটোটাইপ তৈরি ও পুনরাবৃত্তিতে সাহায্য করে—যেমন মডিউলার উপাদান, সহযোগিতামূলক টুল এবং রিয়েল-টাইমে শেখা। চলুন এগুলো দেখে নেওয়া যাক:

- **মডিউলার উপাদান ব্যবহার করুন**: AI SDK-গুলো আগে থেকে তৈরি উপাদান দেয়—যেমন AI ও মেমোরি সংযোগকারী, স্বাভাবিক ভাষা বা কোড প্লাগইন ব্যবহার করে ফাংশন কল করা, প্রম্পট টেমপ্লেট এবং আরও অনেক কিছু।
- **সহযোগিতামূলক টুল কাজে লাগান**: নির্দিষ্ট ভূমিকা ও কাজ দিয়ে এজেন্ট নকশা করুন, যাতে তারা সহযোগিতামূলক কর্মপ্রবাহ পরীক্ষা ও পরিমার্জন করতে পারে।
- **রিয়েল-টাইমে শিখুন**: ফিডব্যাক লুপ তৈরি করুন, যাতে এজেন্ট মিথস্ক্রিয়া থেকে শিখে গতিশীলভাবে নিজেদের আচরণ সামঞ্জস্য করতে পারে।

### মডিউলার উপাদান ব্যবহার করুন

Microsoft Agent Framework-এর মতো SDK-তে আগে থেকে তৈরি উপাদান থাকে—যেমন AI সংযোগকারী, টুলের সংজ্ঞা এবং এজেন্ট ব্যবস্থাপনা।

**দলগুলো যেভাবে এগুলো ব্যবহার করতে পারে**: দলগুলো একেবারে শূন্য থেকে শুরু না করেই এসব উপাদান দ্রুত একত্র করে কার্যকর প্রোটোটাইপ বানাতে পারে, ফলে দ্রুত পরীক্ষা-নিরীক্ষা ও পুনরাবৃত্তি সম্ভব হয়।

**বাস্তবে এটি যেভাবে কাজ করে**: ব্যবহারকারীর ইনপুট থেকে তথ্য বের করতে আগে থেকে তৈরি পার্সার, ডেটা সংরক্ষণ ও পুনরুদ্ধারে মেমোরি মডিউল এবং ব্যবহারকারীর সঙ্গে কথোপকথনে প্রম্পট জেনারেটর ব্যবহার করতে পারেন—এসব উপাদান শূন্য থেকে তৈরি করার দরকার নেই।

**কোডের উদাহরণ**. চলুন দেখি, কীভাবে Microsoft Agent Framework ব্যবহার করে `FoundryChatClient` টুল কলিংয়ের মাধ্যমে ব্যবহারকারীর ইনপুটের জবাব দিতে মডেলকে কাজে লাগানো যায়:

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

এই উদাহরণে দেখতে পাচ্ছেন, ব্যবহারকারীর ইনপুট থেকে—যেমন ফ্লাইট বুকিংয়ের অনুরোধে যাত্রার স্থান, গন্তব্য ও তারিখ—মূল তথ্য বের করতে আগে থেকে তৈরি পার্সার কীভাবে কাজে লাগানো যায়। এই মডিউলার পদ্ধতিতে আপনি উচ্চ-স্তরের যুক্তির দিকে মনোযোগ দিতে পারেন।

### সহযোগিতামূলক টুল কাজে লাগান

Microsoft Agent Framework-এর মতো ফ্রেমওয়ার্ক একাধিক এজেন্ট তৈরি করতে সহায়তা করে, যারা একসঙ্গে কাজ করতে পারে।

**দলগুলো যেভাবে এগুলো ব্যবহার করতে পারে**: দলগুলো নির্দিষ্ট ভূমিকা ও কাজ দিয়ে এজেন্ট নকশা করতে পারে, যাতে তারা সহযোগিতামূলক কর্মপ্রবাহ পরীক্ষা ও পরিমার্জন করে সামগ্রিক সিস্টেমের দক্ষতা বাড়াতে পারে।

**বাস্তবে এটি যেভাবে কাজ করে**: আপনি এজেন্টদের একটি দল তৈরি করতে পারেন, যেখানে প্রত্যেকের বিশেষায়িত কাজ থাকে—যেমন ডেটা সংগ্রহ, বিশ্লেষণ বা সিদ্ধান্ত নেওয়া। কোনো ব্যবহারকারীর প্রশ্নের উত্তর দেওয়া বা কোনো কাজ সম্পন্ন করার মতো অভিন্ন লক্ষ্য অর্জনে এজেন্টরা যোগাযোগ ও তথ্য বিনিময় করতে পারে।

**কোডের উদাহরণ (Microsoft Agent Framework)**:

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

আগের কোডে দেখতে পাচ্ছেন, ডেটা বিশ্লেষণে একাধিক এজেন্টের সম্মিলিত কাজ লাগে—এমন একটি কাজ কীভাবে তৈরি করা যায়। প্রতিটি এজেন্ট নির্দিষ্ট কাজ করে, আর কাঙ্ক্ষিত ফল অর্জনে তাদের সমন্বয় করে কাজটি সম্পন্ন হয়। বিশেষায়িত ভূমিকার জন্য নিবেদিত এজেন্ট তৈরি করে কাজের দক্ষতা ও কার্যকারিতা বাড়াতে পারেন।

### রিয়েল-টাইমে শিখুন

উন্নত ফ্রেমওয়ার্ক রিয়েল-টাইমে প্রাসঙ্গিকতা বোঝা ও মানিয়ে নেওয়ার সক্ষমতা দেয়।

**দলগুলো যেভাবে এগুলো ব্যবহার করতে পারে**: দলগুলো ফিডব্যাক লুপ তৈরি করতে পারে, যাতে এজেন্ট মিথস্ক্রিয়া থেকে শিখে গতিশীলভাবে নিজেদের আচরণ সামঞ্জস্য করে—ফলে সক্ষমতার ক্রমাগত উন্নতি ও পরিমার্জন হয়।

**বাস্তবে এটি যেভাবে কাজ করে**: এজেন্ট ব্যবহারকারীর ফিডব্যাক, পরিবেশের ডেটা ও কাজের ফলাফল বিশ্লেষণ করে নিজেদের জ্ঞানভান্ডার হালনাগাদ করতে, সিদ্ধান্ত গ্রহণের অ্যালগরিদম সামঞ্জস্য করতে এবং সময়ের সঙ্গে কার্যকারিতা বাড়াতে পারে। এই পুনরাবৃত্তিমূলক শেখার প্রক্রিয়া এজেন্টকে পরিবর্তিত পরিস্থিতি ও ব্যবহারকারীর পছন্দের সঙ্গে মানিয়ে নিতে সাহায্য করে, যা সামগ্রিক সিস্টেমের কার্যকারিতা বাড়ায়।

## Microsoft Agent Framework এবং Microsoft Foundry Agent Service-এর পার্থক্য কী?

এই পদ্ধতিগুলোর তুলনা করার অনেক উপায় আছে। চলুন, নকশা, সক্ষমতা ও লক্ষ্য ব্যবহারের ক্ষেত্রের কয়েকটি মূল পার্থক্য দেখি:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework এজেন্ট ও বহু-এজেন্ট কর্মপ্রবাহ তৈরির জন্য SDK দেয়। `FoundryChatClient` আপনার অ্যাপ্লিকেশনকে Foundry প্রজেক্টের একটি মডেল ডিপ্লয়মেন্টের সঙ্গে সংযুক্ত করে; এটি Foundry-পরিচালিত এজেন্ট তৈরি বা প্রকাশ করে না। কোড ও টুল কলকারী প্রক্রিয়ায় চলে, আর Azure identity কী ছাড়াই অ্যাক্সেস দেয়।

**ব্যবহারের ক্ষেত্র**: টুল ব্যবহার, বহু-ধাপের কর্মপ্রবাহ এবং এন্টারপ্রাইজ ইন্টিগ্রেশন পরিস্থিতিসহ উৎপাদন-প্রস্তুত AI এজেন্ট তৈরি।

Microsoft Agent Framework-এর কয়েকটি গুরুত্বপূর্ণ মূল ধারণা নিচে দেওয়া হলো:

- **এজেন্ট**. `FoundryChatClient` হলো মডেল ক্লায়েন্ট। কল করলে `provider.as_agent()` আপনার অ্যাপ্লিকেশনে একটি Agent Framework এজেন্ট তৈরি হয়, যা নাম, নির্দেশনা ও টুল দিয়ে কনফিগার করা হয়। এজেন্টটি যা করতে পারে:
  - **ব্যবহারকারীর বার্তা প্রক্রিয়া করা** এবং আপনার Foundry প্রজেক্টে মডেল ডিপ্লয়মেন্ট ব্যবহার করে জবাব তৈরি করা।
  - **টুল কল করা** কথোপকথনের প্রাসঙ্গিকতার ভিত্তিতে স্বয়ংক্রিয়ভাবে।
  - **কথোপকথন চালিয়ে যাওয়া** যখন আপনার অ্যাপ্লিকেশন একই থ্রেড পুনরায় ব্যবহার করে।

  এজেন্ট তৈরি করার একটি কোড স্নিপেট এখানে দেওয়া হলো:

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

- **টুল**. ফ্রেমওয়ার্কে Python ফাংশনকে টুল হিসেবে সংজ্ঞায়িত করা যায়, যেগুলো এজেন্ট স্বয়ংক্রিয়ভাবে চালাতে পারে। এজেন্ট তৈরির সময় টুলগুলো নিবন্ধিত হয়:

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

- **একাধিক এজেন্টের সমন্বয়**. আপনি ভিন্ন ভিন্ন বিশেষায়িত একাধিক এজেন্ট তৈরি করে তাদের কাজ সমন্বয় করতে পারেন:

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

- **Azure identity ইন্টিগ্রেশন**. ফ্রেমওয়ার্কটি নিরাপদ, কী-বিহীন প্রমাণীকরণের জন্য `AzureCliCredential` (অথবা `DefaultAzureCredential`) ব্যবহার করে, ফলে সরাসরি API key পরিচালনার দরকার হয় না।

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (আগে Azure AI Agent Service নামে পরিচিত) এজেন্ট তৈরি, ডিপ্লয় ও স্কেল করার জন্য পরিচালিত প্ল্যাটফর্ম। এটি Microsoft Foundry-এর সমর্থিত মডেল ও টুলসহ prompt agent, voice-based prompt agent এবং hosted agent সমর্থন করে।

Foundry পরিচয় যাচাই, স্কেলিং ও পর্যবেক্ষণযোগ্যতা দেয়। কোন ধরনের এজেন্ট বেছে নেবেন, তার ওপর নির্ভর করে Foundry অর্কেস্ট্রেশন পরিচালনা করবে, নাকি আপনার নিজের এজেন্ট কোড চালাবে।

মূল Python নোটবুকটি আপনার kernel-এ এজেন্ট চালায় এবং প্রজেক্টের Responses API-তে অনুরোধ পাঠায়। এর বদলে Foundry-তে এজেন্ট চালাতে একটি পরিচালিত prompt agent তৈরি করুন, অথবা আপনার ফ্রেমওয়ার্ক কোড hosted agent হিসেবে ডিপ্লয় করুন।

### পরিচালিত prompt agent তৈরি করুন

এর বিপরীতে `provider.as_agent()`, `project.agents.create_version()` আপনার প্রজেক্টে সংস্করণযুক্ত সংজ্ঞা সংরক্ষণ করে। এই উদাহরণে [কোর্স সেটআপ](../00-course-setup/README.md)থেকে নেওয়া কনফিগারেশন ব্যবহার করা হয়েছে। এটি একই কথোপকথনে মেনু সহকারীকে দুটি প্রশ্ন করে, তারপর তৈরি করা কথোপকথন ও সংস্করণটি মুছে দেয়।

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

harness হলো **নতুন prompt agent-এর**, জন্য ঐচ্ছিক রানটাইম; এটি আরেক ধরনের এজেন্ট নয়। [harness তৈরির ও ব্যবহারের নমুনা](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) চালান [কোর্স সেটআপ](../00-course-setup/README.md)সম্পন্ন করার পর repository-এর root directory থেকে। এটি `.env`-এর প্রজেক্ট endpoint ও model deployment ব্যবহার করে, স্বতন্ত্র নামের একটি prompt agent তৈরি করে, agent-নির্দিষ্ট Responses client-এর মাধ্যমে সেটি চালায়, তারপর কথোপকথন ও এজেন্ট মুছে দেয়।

নমুনাটি harness-কে তার বিচ্ছিন্ন workspace-এ একটি কাল্পনিক ভ্রমণসূচি তৈরি ও পড়তে বলে। বিল্ট-ইন workspace টুলগুলো ডিফল্টভাবে সক্রিয় থাকে, তবে মডেল ও টুলের প্রাপ্যতা প্রজেক্টের অঞ্চল ও পরিষেবা নীতির ওপর নির্ভর করে। প্রজেক্টে দরকার **Foundry User**, এবং মডেলটিকে harness সমর্থন করে এমন অঞ্চলে reasoning ও tool calling সমর্থন করতে হবে। প্রিভিউ বৈশিষ্ট্য পরিবর্তিত হতে পারে, আর Microsoft উৎপাদনে Foundry harness প্রিভিউ ব্যবহারের পরামর্শ দেয় না। harness-এর জন্য স্পষ্টভাবে নির্দিষ্ট conversation ও agent-নির্দিষ্ট endpoint দরকার; এর বদলে project-level Responses endpoint বা `previous_response_id`.

### hosted agent ডিপ্লয় করুন

hosted agent Foundry-তে আপনার ফ্রেমওয়ার্ক কোড চালায়। উপরের prompt-agent উদাহরণের বিপরীতে, এই পদ্ধতিতে অ্যাপ্লিকেশন কোড প্যাকেজ ও ডিপ্লয় করতে হয় এবং দরকার **Foundry Project Manager** ভূমিকা, একটি সামঞ্জস্যপূর্ণ প্রজেক্ট/মডেল এবং Application Insights-এর মতো hosted agent-এর পূর্বশর্ত। অনুসরণ করুন [hosted-agent দ্রুতশুরুর নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) এবং তার [Microsoft Agent Framework Responses নমুনা](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) —তৈরি, ডিপ্লয়, চালানো ও পরিষ্কার করার হালনাগাদ, শুরু থেকে শেষ পর্যন্ত কর্মপ্রবাহের জন্য।

বিদ্যমান [পাঠ ১৪-এর LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) দেখায়, কীভাবে ফ্রেমওয়ার্ক কোড স্থানীয়ভাবে Responses protocol পরিবেশন করতে পারে; তবে এটি নিজে Foundry ডিপ্লয়মেন্ট নয়। দেখুন [পাঠ ১৬](../16-deploying-scalable-agents/README.md) উৎপাদনে ডিপ্লয়মেন্টের ধরন জানতে।

### মূল ধারণা

- **এজেন্ট সংস্করণ**: Foundry-তে সংরক্ষিত মডেল, নির্দেশনা ও টুল। এজেন্টকে নাম দিয়ে উল্লেখ করলে পরিষেবাটি প্রতিটি ধাপে সেই সংজ্ঞা ব্যবহার করতে পারে।
- **কথোপকথন**: পরিষেবা-স্তরে সংরক্ষিত ইতিহাস, যা দুটি কলেই ব্যবহৃত হয়। এর ID পুনরায় ব্যবহার করলে মেনু সহকারী বুঝতে পারে “এটি” বলতে কী বোঝানো হয়েছে।
- **Response**: একটি ধাপের ফলাফল, যাতে লেখা ও টুল কল থাকতে পারে। পড়ুন `output_text` লেখায় দেওয়া উত্তর পেতে।

দেখুন [Microsoft Foundry prompt-agent দ্রুতশুরুর নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) পরিষেবা জীবনচক্র ও অন্যান্য ভাষার উদাহরণের জন্য।

**ব্যবহারের ক্ষেত্র**: Microsoft Foundry Agent Service নিরাপদ, স্কেলযোগ্য ও নমনীয় AI এজেন্ট ডিপ্লয়মেন্ট দরকার—এমন এন্টারপ্রাইজ অ্যাপ্লিকেশনের জন্য তৈরি।

## এই পদ্ধতিগুলোর মধ্যে পার্থক্য কী?
 
দুটির মধ্যে কিছু মিল আছে বলে মনে হতে পারে, তবে নকশা, সক্ষমতা ও লক্ষ্য ব্যবহারের ক্ষেত্রের দিক থেকে কয়েকটি মূল পার্থক্য রয়েছে:
 
- **Microsoft Agent Framework (MAF)**: AI এজেন্ট তৈরির জন্য উৎপাদন-প্রস্তুত SDK। এটি টুল কলিং, কথোপকথন ব্যবস্থাপনা ও Azure identity ইন্টিগ্রেশনসহ এজেন্ট তৈরি করার সরলীকৃত API দেয়।
- **Microsoft Foundry Agent Service**: Microsoft Foundry-তে এজেন্টের জন্য একটি প্ল্যাটফর্ম ও ডিপ্লয়মেন্ট পরিষেবা। এটি Azure OpenAI, Azure AI Search, Bing Search এবং কোড এক্সিকিউশনের মতো পরিষেবায় বিল্ট-ইন সংযোগ দেয়।
 
এখনও ঠিক করতে পারছেন না কোনটি বেছে নেবেন?

### ব্যবহারের ক্ষেত্র
 
চলুন, কিছু সাধারণ ব্যবহারের ক্ষেত্র দেখে সিদ্ধান্ত নিতে সাহায্য করার চেষ্টা করি:
 
> প্রশ্ন: আমি উৎপাদনে ব্যবহারের জন্য AI এজেন্ট অ্যাপ্লিকেশন তৈরি করছি এবং দ্রুত শুরু করতে চাই
>

>উত্তর: Microsoft Agent Framework দারুণ একটি পছন্দ। এটি `FoundryChatClient` এর মাধ্যমে সহজ, Python-ধাঁচের API দেয়, যার সাহায্যে মাত্র কয়েক লাইনের কোডে টুল ও নির্দেশনাসহ এজেন্ট সংজ্ঞায়িত করা যায়।

>প্রশ্ন: Search ও কোড এক্সিকিউশনের মতো Azure ইন্টিগ্রেশনসহ এন্টারপ্রাইজ-মানের ডিপ্লয়মেন্ট দরকার
>
> A: Microsoft Foundry Agent Service সবচেয়ে উপযুক্ত। এটি এমন একটি প্ল্যাটফর্ম পরিষেবা, যা একাধিক মডেল, Azure AI Search, Bing Search এবং Azure Functions-এর জন্য অন্তর্নির্মিত সক্ষমতা প্রদান করে। Foundry Portal-এ আপনার এজেন্ট তৈরি করা এবং সেগুলো বৃহৎ পরিসরে ডেপ্লয় করা এটি সহজ করে তোলে।
 
> Q: আমি এখনও বিভ্রান্ত, শুধু আমাকে একটি বিকল্প বলুন
>
> A: আপনার এজেন্ট তৈরি করতে Microsoft Agent Framework দিয়ে শুরু করুন, তারপর উৎপাদন পরিবেশে সেগুলো ডেপ্লয় ও স্কেল করার প্রয়োজন হলে Microsoft Foundry Agent Service ব্যবহার করুন। এই পদ্ধতিতে এন্টারপ্রাইজ পর্যায়ে ডেপ্লয় করার একটি সুস্পষ্ট পথ বজায় রেখেই আপনি আপনার এজেন্টের লজিকে দ্রুত পুনরাবৃত্তি করতে পারবেন।
 
মূল পার্থক্যগুলো একটি সারণিতে সংক্ষেপে দেখি:

| ফ্রেমওয়ার্ক | লক্ষ্য | মূল ধারণা | ব্যবহারের ক্ষেত্র |
| --- | --- | --- | --- |
| Microsoft Agent Framework | টুল কলিংসহ সহজতর এজেন্ট SDK | এজেন্ট, টুল, Azure Identity | AI এজেন্ট তৈরি, টুল ব্যবহার, বহু-ধাপের ওয়ার্কফ্লো |
| Microsoft Foundry Agent Service | নমনীয় মডেল, এন্টারপ্রাইজ নিরাপত্তা, কোড তৈরি, টুল কলিং | মডিউলারিটি, সহযোগিতা, প্রক্রিয়া অর্কেস্ট্রেশন | নিরাপদ, স্কেলযোগ্য ও নমনীয় AI এজেন্ট ডেপ্লয়মেন্ট |

## Microsoft এজেন্টের ধরন এক নজরে

Microsoft প্ল্যাটফর্ম অনুযায়ী এজেন্টকে শ্রেণিবদ্ধ করে, তাই একই শব্দ দিয়ে বিভিন্ন বিকল্প বোঝানো হতে পারে। একটি প্রশ্ন দিয়ে শুরু করুন: **অর্কেস্ট্রেশন ও রানটাইমের দায়িত্ব কার—Microsoft-এর, নাকি আপনার?** অর্কেস্ট্রেশন বলতে পরবর্তী পদক্ষেপ কী হবে তা নির্ধারণ করাকে বোঝায়: একটি মডেল কল করা, কোনো টুল ব্যবহার করা, নাকি কাজ অর্পণ করা। রানটাইম হলো সেই পরিবেশ, যা এই পদক্ষেপগুলো সম্পাদন করে।

এই প্রশ্নটিকে Lesson 01-এ আলোচিত আচরণভিত্তিক এজেন্টের ধরন থেকে আলাদা রাখুন। লক্ষ্যভিত্তিক একটি ভ্রমণ সহকারী Microsoft-এর একাধিক প্ল্যাটফর্ম ব্যবহার করতে পারে। এখানে আপনি কীভাবে এটি তৈরি ও চালাবেন তা বেছে নিচ্ছেন, এর লক্ষ্য পরিবর্তন করছেন না। প্রথমে ঠিক করুন এজেন্টের কার্যসম্পাদনের কতটা দায়িত্ব আপনাকে নিতে হবে, তারপর প্ল্যাটফর্মের বিকল্পগুলো তুলনা করুন।

### Microsoft 365 Copilot

আপনার ব্যবহারকারীরা যদি Microsoft 365 Copilot-এ কাজ করেন, তাহলে Copilot-এর নিজস্ব ইঞ্জিন সম্প্রসারিত করা এবং নিজস্ব ইঞ্জিনসহ একটি এজেন্টকে সংযুক্ত করার মধ্যে থেকে বেছে নিন। উভয় পদ্ধতিতেই এজেন্টকে মানুষ যেখানে কাজ করেন সেখানে রাখা যায়; গুরুত্বপূর্ণ পার্থক্য হলো এর মডেল ও অর্কেস্ট্রেশন কে নিয়ন্ত্রণ করে।

| ধরন | এটি কী | কে চালায় | যা দিয়ে তৈরি করবেন |
| --- | --- | --- | --- |
| ডিক্লারেটিভ এজেন্ট | Copilot-এর অর্কেস্ট্রেটর ও মডেলে আপনার নির্দেশনা, জ্ঞান এবং অ্যাকশন যোগ করে। Microsoft 365-এর নিরাপত্তা, কমপ্লায়েন্স এবং দায়িত্বশীল AI-এর প্রয়োজনীয়তা উত্তরাধিকারসূত্রে পায়। | Microsoft 365-এ Microsoft ইঞ্জিনটি চালায়। এজেন্ট হোস্ট করার জন্য অতিরিক্ত কিছু লাগে না। | Agent Builder বা Copilot Studio; সমর্থিত প্রো-কোড পরিস্থিতির জন্য Work IQ Dev Tools বর্তমানে সুপারিশকৃত। |
| কাস্টম ইঞ্জিন এজেন্ট | জটিল, স্বায়ত্তশাসিত বা এজেন্ট-টু-এজেন্ট পরিস্থিতির জন্য মডেল, অর্কেস্ট্রেশন, জ্ঞান এবং দক্ষতা বেছে নিতে দেয়। | আপনার নির্বাচিত ইঞ্জিন Copilot-এর অন্তর্নির্মিত অর্কেস্ট্রেশনের বাইরে চলে। কাস্টম সমাধানগুলোর জন্য Microsoft 365-এর বাইরে হোস্টিং দরকার; Copilot Studio একটি পরিচালিত বিকল্প দেয়। | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework। |

এজেন্টটি যে অ্যাপে দেখা যায়, শুধু তার ভিত্তিতে বেছে নেবেন না। Teams বা Outlook-এ কাজ করলেই সেটি স্বয়ংক্রিয়ভাবে ডিক্লারেটিভ এজেন্ট হয়ে যায় না। সেই অভিজ্ঞতার পেছনে আপনার নিজস্ব মডেল ও অর্কেস্ট্রেশন দরকার হলে, তার বদলে কাস্টম ইঞ্জিন এজেন্ট বিবেচনা করুন। কাস্টম ইঞ্জিনের ক্ষেত্রে আপনার সমাধানটি নিরাপত্তা, কমপ্লায়েন্স এবং দায়িত্বশীল AI-এর প্রয়োজনীয়তা পূরণ করছে কি না, তা নিশ্চিত করার দায়িত্বও আপনার।

### Microsoft Foundry Agent Service

Azure-এ Foundry Agent Service কনফিগারেশন ও কোডের মধ্যে একই ধরনের একটি বেছে নেওয়ার সুযোগ দেয়। নির্দেশনা, একটি মডেল এবং টুলই আপনার প্রয়োজন বর্ণনা করলে prompt agent বেছে নিন। আপনার অ্যাপ্লিকেশনকে ফ্রেমওয়ার্ক ও অর্কেস্ট্রেশন দিতে হলে hosted agent বেছে নিন।

| ধরন | এটি কী | কে চালায় | কখন বেছে নেবেন |
| --- | --- | --- | --- |
| Prompt agent | Responses API-এর মাধ্যমে আহ্বান করা মডেল, নির্দেশনা ও টুলের একটি সংস্করণভিত্তিক কনফিগারেশন। | Foundry অর্কেস্ট্রেশন ও রানটাইম চালায়। | অর্কেস্ট্রেশন কোড ডেপ্লয় না করেই দ্রুততম উপায় চাইলে। |
| Microsoft Copilot harness-সহ prompt agent (প্রিভিউ) | একই prompt-agent ধরন, সঙ্গে ঐচ্ছিক পরিচালিত harness রানটাইম। | Foundry harness ও এর বিচ্ছিন্ন ওয়ার্কস্পেস চালায়। | আপনার সমর্থিত বহু-ধাপের ফাইল, টুল বা দক্ষতাভিত্তিক কাজ দরকার এবং প্রিভিউর সীমাবদ্ধতা মেনে নিতে পারলে। |
| ভয়েসভিত্তিক prompt agent | Voice Live-এর মাধ্যমে সংযুক্ত একটি রিয়েল-টাইম ভয়েস এজেন্ট। | Foundry ভয়েস অর্কেস্ট্রেশন পরিচালনা করে। | ভয়েস অর্কেস্ট্রেশন হোস্ট না করেই কথোপকথনভিত্তিক মিথস্ক্রিয়া চাইলে। |
| Hosted agent | আপনার কোড ও ফ্রেমওয়ার্ক, যেমন Microsoft Agent Framework বা LangGraph, একটি কন্টেইনারে চলে। | এজেন্টের লজিকের দায়িত্ব আপনার; Foundry এন্ডপয়েন্ট, পরিচয়, স্কেলিং এবং পর্যবেক্ষণযোগ্যতা সরবরাহ করে। | আপনার নিজস্ব ফ্রেমওয়ার্ক, অবস্থা, মিডলওয়্যার বা বহু-এজেন্ট অর্কেস্ট্রেশন দরকার হলে। কোর্সের Agent Framework কোডের জন্য এটিই ডেপ্লয়মেন্টের পথ। |

Foundry কল করার জন্য সংরক্ষিত এজেন্ট থাকা আবশ্যক নয়। আপনার অ্যাপ্লিকেশন প্রতিটি অনুরোধে মডেল, নির্দেশনা এবং টুল সরবরাহ করলে সরাসরি Responses API কল করুন। এই বিকল্পটিকে সংরক্ষিত prompt agent থেকে আলাদা রাখুন: সংস্করণভিত্তিক Foundry এজেন্ট রিসোর্সে নয়, এজেন্টের সংজ্ঞা আপনার অ্যাপ্লিকেশনে থাকে।

> [!NOTE]
> Foundry declarative workflows (প্রিভিউ) ১ ডিসেম্বর ২০২৬-এ অবসরপ্রাপ্ত হয়েছে। এর পরিবর্তে Microsoft Agent Framework দিয়ে কোডভিত্তিক অর্কেস্ট্রেশন ব্যবহার করুন। এই অবসরের ফলে hosted agent-এ কোডভিত্তিক অর্কেস্ট্রেশনে কোনো প্রভাব পড়ে না। [ওয়ার্কফ্লো মাইগ্রেশন নির্দেশিকা](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) দেখুন।

### Microsoft Copilot harness — নতুন এজেন্টের ধরন নয়, একটি রানটাইম

Harness হলো মডেলের চারপাশের সেই ইঞ্জিন, যা এজেন্টের লুপ চালায়। **Microsoft Copilot harness (প্রিভিউ)** রানটাইমে পরবর্তী পদক্ষেপ নির্ধারণ করে, টুল কল করে, দক্ষতা প্রয়োগ করে, স্যান্ডবক্সে ফাইল নিয়ে কাজ করে এবং সাবএজেন্টদের কাছে কাজ অর্পণ করে। Microsoft সেই লুপ ও স্যান্ডবক্স চালায়; আপনি জ্ঞান, দক্ষতা এবং টুল সরবরাহ করেন।

**Foundry-তে (সর্বজনীন প্রিভিউ)**, ২৮ অক্টোবর ২০২৬-এ ঘোষিত এই harness হলো prompt agent-এর জন্য একটি ঐচ্ছিক রানটাইম। আপনার রিসোর্সটি prompt agent-ই থাকে এবং আপনি এখনও Responses API-এর মাধ্যমে এটিকে আহ্বান করেন। এই রানটাইম নির্বাচন করলে আপনার এজেন্ট hosted agent-এ রূপান্তরিত হয় না।

এতে অন্তর্নির্মিত ফাইল-সিস্টেম, শেল, ওয়েব-ফেচ এবং সাবএজেন্ট টুল যোগ হয়; পাশাপাশি সমর্থিত MCP টুল এবং `SKILL.md`-সহ ফোল্ডার হিসেবে প্যাকেজ করা পুনর্ব্যবহারযোগ্য দক্ষতাও থাকে। প্রতিটি কথোপকথনের জন্য আলাদা স্যান্ডবক্সযুক্ত ওয়ার্কস্পেস তৈরি হয়। এই ধারণাটিকে [Lesson 12-এর কনটেক্সট ইঞ্জিনিয়ারিং](../12-context-engineering/README.md)-এর সঙ্গে মিলিয়ে দেখুন: দক্ষতা এজেন্টকে তার কাজের জন্য পুনর্ব্যবহারযোগ্য পদ্ধতি ও সহায়ক প্রসঙ্গ দেয়।

**Copilot Studio-তে (প্রিভিউ)**, harness হলো স্ট্যান্ডার্ড harness-এর একটি বিকল্প। স্পষ্ট কথোপকথনের বিষয়বস্তু তৈরি না করে স্বাভাবিক ভাষায় এজেন্টের বর্ণনা দিন। দক্ষতা prompt tool-কে প্রতিস্থাপন করে, hook বিষয়বস্তুকে প্রতিস্থাপন করে এবং code interpreter অন্তর্নির্মিত। Memory (প্রিভিউ) আগের মিথস্ক্রিয়া থেকে প্রসঙ্গ যোগ করে; অন্তর্নিহিত মেমরির ধারণাগুলো জানতে [Lesson 13](../13-agent-memory/README.md) দেখুন। ব্যবহারভিত্তিক বিলিংয়ের মাধ্যমে এই এজেন্ট তৈরি, পরীক্ষা, মূল্যায়ন এবং ব্যবহার করলে Copilot Credits খরচ হতে পারে।

এটি বেছে নেওয়ার আগে প্রিভিউর সীমাবদ্ধতাগুলো যাচাই করুন। Foundry-তে এজেন্ট তৈরি করার সময়ই harness নির্বাচন করতে হয়; বিদ্যমান এজেন্টে এটি পরিবর্তন করা যায় না এবং নিজের মডেল নিয়ে আসা সমর্থিত নয়। Copilot Studio-তেও তৈরির সময় নির্বাচন করতে হয়, তবে বর্তমান নথি অনুযায়ী স্ট্যান্ডার্ড-harness এজেন্ট থেকে harness-চালিত এজেন্ট তৈরি করা সমর্থিত; আবার আগেরটিতে ফেরানো সমর্থিত নয়। দুই প্ল্যাটফর্মে মাইগ্রেশনের বিকল্প একই—এমনটি ধরে নেবেন না। উৎপাদন-পর্যায়ের কাজের জন্য Microsoft Foundry harness প্রিভিউ সুপারিশ করে না।

### কোনটি বেছে নেব?

> Q: আমার এজেন্ট Teams বা Outlook-এ থাকে এবং আমি চাই Microsoft সবকিছু চালাক।
>
> A: Microsoft 365 Copilot-এর ইঞ্জিন ব্যবহার করে একটি ডিক্লারেটিভ এজেন্ট বেছে নিন।

> Q: Azure-এ পরিচালিত এজেন্ট দ্রুততম উপায়ে চাই।
>
> A: Foundry prompt agent দিয়ে শুরু করুন।

> Q: আমার prompt agent-এর বহু-ধাপের ফাইল, টুল ও দক্ষতাভিত্তিক কাজ দরকার, আর প্রিভিউ ব্যবহার করতে আমার আপত্তি নেই।
>
> A: Microsoft Copilot harness-সহ prompt agent (প্রিভিউ) বিবেচনা করুন।

> Q: আমার নিজস্ব ফ্রেমওয়ার্ক, অবস্থা, মিডলওয়্যার বা বহু-এজেন্ট অর্কেস্ট্রেশন দরকার।
>
> A: Foundry hosted agent বেছে নিন।

> Q: আমার নিজস্ব মডেল ও অর্কেস্ট্রেশন দরকার, কিন্তু ব্যবহারকারীরা এজেন্টের সঙ্গে Microsoft 365 Copilot-এ কাজ করবেন।
>
> A: কাস্টম ইঞ্জিন এজেন্ট বেছে নিন।

সাধারণ নিয়ম: **Microsoft-কে কি মূল নিয়ন্ত্রণ দিতে চান? ডিক্লারেটিভ বা prompt agent। মূল নিয়ন্ত্রণ কি নিজের হাতে রাখতে হবে? কাস্টম ইঞ্জিন বা hosted agent।** এখানে "মূল নিয়ন্ত্রণ" বলতে অর্কেস্ট্রেশন বোঝানো হয়েছে, শুধু মডেল নির্বাচন নয়।

### জ্ঞান যাচাই

**1. Microsoft Copilot harness কি নতুন এজেন্টের ধরন?**

<details>
<summary>উত্তর</summary>

না। এটি রানটাইমের একটি বিকল্প; Foundry prompt agent prompt agent-ই থাকে।
</details>

**2. কোন Foundry এজেন্টের ধরন Microsoft Agent Framework কোড ডেপ্লয় করে?**

<details>
<summary>উত্তর</summary>

Hosted agent।
</details>

**3. কোন Microsoft 365 এজেন্টের ধরন Copilot-এর নিজস্ব অর্কেস্ট্রেটর ব্যবহার করে?**

<details>
<summary>উত্তর</summary>

ডিক্লারেটিভ এজেন্ট।
</details>

## আমি কি আমার বিদ্যমান Azure ইকোসিস্টেমের টুলগুলো সরাসরি সংহত করতে পারি, নাকি স্বতন্ত্র সমাধান দরকার?

উত্তর হলো হ্যাঁ, আপনি আপনার বিদ্যমান Azure ইকোসিস্টেমের টুলগুলো সরাসরি সংহত করতে পারেন—বিশেষ করে Microsoft Foundry Agent Service-এর সঙ্গে, কারণ এটি অন্যান্য Azure পরিষেবার সঙ্গে নির্বিঘ্নে কাজ করার জন্য তৈরি। উদাহরণস্বরূপ, আপনি Bing, Azure AI Search এবং Azure Functions সংহত করতে পারেন। Microsoft Foundry-এর সঙ্গেও এর গভীর সংহতকরণ রয়েছে।

Microsoft Agent Framework-ও `FoundryChatClient` এবং Azure identity-এর মাধ্যমে Azure পরিষেবার সঙ্গে সংহত হয়, যার ফলে আপনি এজেন্টের টুল থেকে সরাসরি Azure পরিষেবায় কল করতে পারেন।

## নমুনা কোড

Foundry নোটবুকের জন্য [কোর্স সেটআপ ও সাইন-ইন যাচাই](../00-course-setup/README.md#verify-your-setup) সম্পূর্ণ করুন। আলাদা Azure OpenAI নোটবুকটি সরাসরি একটি মডেলে কল করে; সেখানে সফলভাবে চালানো হলে আপনার Foundry প্রোজেক্টে অ্যাক্সেস আছে কি না, তা যাচাই হয় না।

- পোর্টাল অনুশীলন: [Microsoft Foundry-তে একটি এজেন্ট তৈরি করুন](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness-সহ একটি Foundry prompt agent তৈরি ও আহ্বান করুন (প্রিভিউ)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [একটি hosted Agent Framework এজেন্ট ডেপ্লয় করুন](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworks নিয়ে আরও প্রশ্ন আছে?

অন্যান্য শিক্ষার্থীর সঙ্গে পরিচিত হতে, অফিস আওয়ারে যোগ দিতে এবং AI Agents-সংক্রান্ত প্রশ্নের উত্তর পেতে [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)-এ যোগ দিন।

## তথ্যসূত্র

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework-এর সংক্ষিপ্ত বিবরণ</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot-এর ডিক্লারেটিভ ও কাস্টম ইঞ্জিন এজেন্টের তুলনা</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service-এর সংক্ষিপ্ত বিবরণ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry-তে prompt agent</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">একটি hosted agent ডেপ্লয় করুন</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent নমুনা</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">prompt agent-এর সঙ্গে Microsoft Copilot harness ব্যবহার করুন (প্রিভিউ)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry-তে Microsoft Copilot harness-এর ঘোষণা (২৮ অক্টোবর ২০২৬)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio-তে Microsoft Copilot harness (প্রিভিউ)</a>

## আগের পাঠ

[AI এজেন্ট ও এজেন্ট ব্যবহারের ক্ষেত্রের পরিচিতি](../01-intro-to-ai-agents/README.md)

## পরবর্তী পাঠ

[এজেন্টিক ডিজাইন প্যাটার্ন বোঝা](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->