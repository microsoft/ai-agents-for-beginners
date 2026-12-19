# Microsoft Agent Framework Workflow দিয়ে মাল্টি-এজেন্ট অ্যাপ্লিকেশন তৈরি

এই টিউটোরিয়ালে Microsoft Agent Framework ব্যবহার করে মাল্টি-এজেন্ট অ্যাপ্লিকেশন বোঝা ও তৈরি করার পদ্ধতি দেখানো হবে। আমরা মাল্টি-এজেন্ট সিস্টেমের মূল ধারণাগুলো অন্বেষণ করব, ফ্রেমওয়ার্কের Workflow উপাদানের স্থাপত্য বিশদে দেখব এবং বিভিন্ন ওয়ার্কফ্লো প্যাটার্নের জন্য Python ও .NET-এ ব্যবহারিক উদাহরণ অনুসরণ করব।

### শর্তসাপেক্ষ ওয়ার্কফ্লোর জন্য Microsoft Foundry-এর পূর্বশর্ত

Lesson 8-এর শর্তসাপেক্ষ ওয়ার্কফ্লোর জন্য এমন একটি Foundry প্রজেক্ট দরকার, যেখানে Responses API, structured output এবং নমুনার অন্তর্নির্মিত টুলগুলো সমর্থন করে এমন একটি deployment রয়েছে। এ ছাড়া একটি অর্থপ্রদত্ত **Bing Search-এর মাধ্যমে গ্রাউন্ডিং** রিসোর্সও প্রজেক্টের সঙ্গে সংযুক্ত থাকতে হবে। সাইন-ইন করা পরিচয়ের প্রয়োজন **Foundry User** প্রজেক্টে এবং Bing সংযোগ ব্যবহারের অনুমতি। সংযোগ তৈরি বা পরিবর্তন করতে **Foundry Project Manager** ভূমিকার অধিকার থাকা কোনো প্রজেক্ট প্রশাসকের সঙ্গে যোগাযোগ করুন। অনুসরণ করুন [কোর্স সেটআপ](../../../00-course-setup/README.md) Azure-এ সাইন-ইন এবং সংযোগ সেটআপের জন্য।

## 1\. মাল্টি-এজেন্ট সিস্টেম বোঝা

একটি AI Agent হলো এমন একটি সিস্টেম, যা একটি সাধারণ বৃহৎ ভাষা মডেলের ক্ষমতার বাইরেও কাজ করতে পারে (LLM)। এটি পরিবেশ উপলব্ধি করতে, সিদ্ধান্ত নিতে এবং নির্দিষ্ট লক্ষ্য অর্জনের জন্য পদক্ষেপ নিতে পারে। মাল্টি-এজেন্ট সিস্টেমে একাধিক এজেন্ট একসঙ্গে কাজ করে এমন সমস্যা সমাধান করে, যা একক কোনো এজেন্টের পক্ষে একা সমাধান করা কঠিন বা অসম্ভব।

### সাধারণ প্রয়োগের ক্ষেত্র

  * **জটিল সমস্যা সমাধান**: একটি বড় কাজকে (যেমন, পুরো কোম্পানির একটি অনুষ্ঠানের পরিকল্পনা) বিশেষায়িত এজেন্টদের পরিচালিত ছোট ছোট উপ-কাজে ভাগ করা (যেমন, বাজেট এজেন্ট, লজিস্টিকস এজেন্ট, মার্কেটিং এজেন্ট).
  * **ভার্চুয়াল সহকারী**: একটি প্রধান সহকারী এজেন্ট সময়সূচি তৈরি, গবেষণা ও বুকিংয়ের মতো কাজ অন্য বিশেষায়িত এজেন্টদের দিয়ে করায়।
  * **স্বয়ংক্রিয় কনটেন্ট তৈরি**: এমন একটি ওয়ার্কফ্লো, যেখানে একজন এজেন্ট কনটেন্টের খসড়া তৈরি করে, আরেকজন নির্ভুলতা ও ভঙ্গি যাচাই করে এবং তৃতীয়জন তা প্রকাশ করে।

### মাল্টি-এজেন্ট প্যাটার্ন

মাল্টি-এজেন্ট সিস্টেমকে কয়েকটি প্যাটার্নে সাজানো যায়, যা এজেন্টগুলোর পারস্পরিক যোগাযোগের ধরন নির্ধারণ করে:

  * **ক্রমিক**: এজেন্টগুলো পূর্বনির্ধারিত ক্রমে কাজ করে, যেমন একটি অ্যাসেম্বলি লাইন। একটি এজেন্টের আউটপুট পরের এজেন্টের ইনপুট হয়।
  * **সমসাময়িক**: এজেন্টগুলো একটি কাজের বিভিন্ন অংশে সমান্তরালভাবে কাজ করে এবং শেষে তাদের ফলাফল একত্র করা হয়।
  * **শর্তসাপেক্ষ**: একটি এজেন্টের আউটপুটের ভিত্তিতে ওয়ার্কফ্লো বিভিন্ন পথে এগোয়, যা if-then-else স্টেটমেন্টের মতো।

## 2\. Microsoft Agent Framework Workflow-এর স্থাপত্য

Agent Framework-এর ওয়ার্কফ্লো সিস্টেম হলো একাধিক এজেন্টের জটিল পারস্পরিক ক্রিয়া পরিচালনার জন্য তৈরি একটি উন্নত অর্কেস্ট্রেশন ইঞ্জিন। এটি গ্রাফ-ভিত্তিক স্থাপত্যে তৈরি, যেখানে ব্যবহার করা হয় [Pregel-ধাঁচের নির্বাহ মডেল](https://kowshik.github.io/JPregel/pregel_paper.pdf); এখানে "superstep" নামের সমন্বিত ধাপে প্রক্রিয়াকরণ সম্পন্ন হয়।

### মূল উপাদান

এই স্থাপত্যে তিনটি প্রধান অংশ রয়েছে:

1.  **এক্সিকিউটর**: এগুলো হলো প্রক্রিয়াকরণের মৌলিক একক। আমাদের উদাহরণে, একটি `Agent` হলো এক ধরনের এক্সিকিউটর। প্রতিটি এক্সিকিউটরের একাধিক মেসেজ হ্যান্ডলার থাকতে পারে, যা প্রাপ্ত মেসেজের ধরন অনুযায়ী স্বয়ংক্রিয়ভাবে চালু হয়।
2.  **এজ**: এগুলো এক্সিকিউটরগুলোর মধ্যে মেসেজ যাওয়ার পথ নির্ধারণ করে। এজে শর্ত থাকতে পারে, যার ফলে ওয়ার্কফ্লো গ্রাফের মধ্য দিয়ে তথ্যের গতিপথ গতিশীলভাবে নির্ধারণ করা যায়।
3.  **ওয়ার্কফ্লো**: এই উপাদানটি পুরো প্রক্রিয়ার অর্কেস্ট্রেশন করে, এক্সিকিউটর, এজ এবং সামগ্রিক নির্বাহের প্রবাহ পরিচালনা করে। এটি নিশ্চিত করে যে মেসেজ সঠিক ক্রমে প্রক্রিয়াকৃত হচ্ছে এবং পর্যবেক্ষণযোগ্যতার জন্য ইভেন্ট স্ট্রিম করা হচ্ছে।

*ওয়ার্কফ্লো সিস্টেমের মূল উপাদানগুলোর চিত্র.*

এই কাঠামোটি ক্রমিক চেইন, ফ্যান-আউট/সমান্তরাল প্রক্রিয়াকরণের জন্য ফ্যান-ইন এবং শর্তসাপেক্ষ প্রবাহের জন্য switch-case লজিকের মতো মৌলিক প্যাটার্ন ব্যবহার করে দৃঢ় ও সম্প্রসারণযোগ্য অ্যাপ্লিকেশন তৈরির সুযোগ দেয়।

## 3\. ব্যবহারিক উদাহরণ ও কোড বিশ্লেষণ

এখন, ফ্রেমওয়ার্ক ব্যবহার করে বিভিন্ন ওয়ার্কফ্লো প্যাটার্ন কীভাবে বাস্তবায়ন করা যায় তা দেখা যাক। প্রতিটি উদাহরণের জন্য আমরা Python ও .NET—দুই ধরনের কোডই দেখব।

### উদাহরণ ১: সাধারণ ক্রমিক ওয়ার্কফ্লো

এটি সবচেয়ে সরল প্যাটার্ন, যেখানে একজন এজেন্টের আউটপুট সরাসরি আরেকজনের কাছে পাঠানো হয়। আমাদের উদাহরণে একটি হোটেলের `FrontDesk` এজেন্ট ভ্রমণের সুপারিশ করে, এরপর তা পর্যালোচনা করে একজন `Concierge` এজেন্ট।

*সাধারণ FrontDesk -\> Concierge ওয়ার্কফ্লোর চিত্র.*

#### পরিস্থিতির পটভূমি

একজন ভ্রমণকারী প্যারিসে বেড়ানোর জন্য সুপারিশ চান।

1.  সংক্ষিপ্ত উত্তর দেওয়ার জন্য তৈরি `FrontDesk` এজেন্টটি লুভর জাদুঘর ঘুরে দেখার পরামর্শ দেয়।
2.  যে `Concierge` এজেন্টটি আসল অভিজ্ঞতাকে অগ্রাধিকার দেয়, সে এই পরামর্শটি পায়। সে সুপারিশটি পর্যালোচনা করে এবং আরও স্থানীয় ও কম পর্যটক-নির্ভর বিকল্পের পরামর্শ দিয়ে মতামত জানায়।

#### Python বাস্তবায়ন বিশ্লেষণ

Python উদাহরণে, প্রথমে আমরা দুটি এজেন্ট নির্ধারণ ও তৈরি করি, যাদের প্রত্যেকের জন্য নির্দিষ্ট নির্দেশনা রয়েছে।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

এরপর, `WorkflowBuilder` গ্রাফ তৈরি করতে ব্যবহার করা হয়। `front_desk_agent` ওয়ার্কফ্লো শুরু করে এবং এর প্রতিক্রিয়া `reviewer_agent`এ পাঠায়। পর্যালোচকের প্রতিক্রিয়াই ওয়ার্কফ্লোর আউটপুট।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

সবশেষে, প্রাথমিক ব্যবহারকারী প্রম্পট দিয়ে ওয়ার্কফ্লো চালানো হয়।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) বাস্তবায়ন বিশ্লেষণ

.NET বাস্তবায়নে প্রায় একই যুক্তি অনুসরণ করা হয়েছে। প্রথমে এজেন্টদের নাম ও নির্দেশনার জন্য ধ্রুবক নির্ধারণ করা হয়।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET-এর এজেন্টগুলো Microsoft Foundry প্রজেক্টের একটি মডেল-চালিত Responses ক্লায়েন্ট ভাগ করে ব্যবহার করে। `WorkflowBuilder` ফ্রন্ট ডেস্কের সুপারিশটি পর্যালোচকের কাছে পাঠায়।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

এরপর ব্যবহারকারীর বার্তা দিয়ে ওয়ার্কফ্লো চালানো হয় এবং ফলাফলগুলো স্ট্রিম করে ফেরত পাঠানো হয়।

### উদাহরণ ২: বহু-ধাপের ক্রমিক ওয়ার্কফ্লো

এই প্যাটার্নে আরও এজেন্ট যুক্ত করে সাধারণ ক্রমিক ধারা সম্প্রসারিত করা হয়। একাধিক ধাপে পরিমার্জন বা রূপান্তর প্রয়োজন এমন প্রক্রিয়ার জন্য এটি আদর্শ।

#### পরিস্থিতির পটভূমি

একজন ব্যবহারকারী বসার ঘরের বর্ণনা বা ছবির ভিত্তিতে আসবাবের মূল্য জানতে চান।

1.  **Sales-Agent**: আসবাবের জিনিসগুলো শনাক্ত করে একটি তালিকা তৈরি করে।
2.  **Price-Agent**: জিনিসগুলোর তালিকা নিয়ে বাজেট, মধ্যম ও প্রিমিয়াম—এই তিন ধরনের বিকল্পসহ বিস্তারিত মূল্য বিভাজন দেয়।
3.  **Quote-Agent**: মূল্যসহ তালিকাটি নিয়ে Markdown-এ একটি আনুষ্ঠানিক কোটেশন নথি তৈরি করে।

*Sales -\> Price -\> Quote ওয়ার্কফ্লোর চিত্র.*

#### Python বাস্তবায়ন বিশ্লেষণ

তিনটি এজেন্ট নির্ধারণ করা হয়, প্রত্যেকের বিশেষায়িত ভূমিকা রয়েছে। ওয়ার্কফ্লো তৈরি করতে ব্যবহার করা হয় `add_edge` একটি চেইন তৈরি করতে: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

ইনপুট হলো ঘরের একটি পাঠ্য বিবরণ। প্রতিটি এজেন্ট তার প্রতিক্রিয়া পরবর্তী এজেন্টের কাছে পাঠায়। Quote-Agent-এর প্রতিক্রিয়াই ওয়ার্কফ্লোর আউটপুট।

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) বাস্তবায়ন বিশ্লেষণ

.NET উদাহরণটি Python সংস্করণের অনুরূপ। তিনটি এজেন্ট (`salesAgent`, `priceAgent`, `quoteAgent`) তৈরি করা হয়। `WorkflowBuilder` এগুলোকে ক্রমানুসারে যুক্ত করে।

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

ব্যবহারকারীর বার্তাটি তৈরি করা হয় ছবির ডেটা (বাইট হিসেবে) এবং পাঠ্য প্রম্পটসহ। `InProcessExecution.RunStreamingAsync` পদ্ধতিটি ওয়ার্কফ্লো শুরু করে এবং স্ট্রিম থেকে চূড়ান্ত আউটপুট সংগ্রহ করা হয়।

### উদাহরণ ৩: সমসাময়িক ওয়ার্কফ্লো

সময় বাঁচাতে কাজগুলো একসঙ্গে করা সম্ভব হলে এই প্যাটার্ন ব্যবহার করা হয়। এতে একাধিক এজেন্টের কাছে "ফ্যান-আউট" করা হয় এবং ফলাফল একত্র করতে "ফ্যান-ইন" করা হয়।

#### পরিস্থিতির পটভূমি

একজন ব্যবহারকারী সিয়াটলে ভ্রমণের পরিকল্পনা করতে বলেন।

1.  **Dispatcher (ফ্যান-আউট)**: ব্যবহারকারীর অনুরোধ একই সময়ে দুটি এজেন্টের কাছে পাঠানো হয়।
2.  **Researcher-Agent**: ডিসেম্বরে সিয়াটল ভ্রমণের জন্য আকর্ষণীয় স্থান, আবহাওয়া ও গুরুত্বপূর্ণ বিবেচ্য বিষয় নিয়ে গবেষণা করে।
3.  **Plan-Agent**: স্বাধীনভাবে দিনভিত্তিক বিস্তারিত ভ্রমণসূচি তৈরি করে।
4.  **Aggregator (ফ্যান-ইন)**: গবেষক ও পরিকল্পনাকারী—দুজনের আউটপুট একত্র করে চূড়ান্ত ফলাফল হিসেবে উপস্থাপন করা হয়।

*সমসাময়িক Researcher ও Planner ওয়ার্কফ্লোর চিত্র.*

#### Python বাস্তবায়ন বিশ্লেষণ

নোটবুকে একটি `InputDispatcher` এক্সিকিউটর ব্যবহার করে একই অনুরোধ দুই এজেন্টের কাছে পাঠানো হয়। `WorkflowBuilder` এরপর সেই মেসেজটি একাধিক পথে পাঠায় এবং দুই এজেন্টকেই আউটপুট এক্সিকিউটর হিসেবে নির্ধারণ করে:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

দুই এজেন্টই স্বাধীনভাবে মূল অনুরোধটি পায়। Planner সেই অনুরোধ থেকে ভ্রমণসূচি তৈরি করে; এই গ্রাফে সে Researcher-এর প্রতিক্রিয়া ব্যবহার করতে পারে না। প্রতিটি উত্তরকে তার `event.executor_id`দিয়ে চিহ্নিত করতে ওয়ার্কফ্লোর আউটপুট ইভেন্ট স্ট্রিম করুন; সম্পন্ন হওয়ার ক্রম বদলাতে পারে, তাই প্রতিক্রিয়ার অবস্থানের ভিত্তিতে অর্থ নির্ধারণ করবেন না।

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Planner-কে Researcher-এর অনুসন্ধান ব্যবহার করতে হলে, ফ্যান-আউটের বদলে একটি ক্রমিক এজ ব্যবহার করুন:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ক্রমিক গ্রাফে Planner চালানোর আগে Researcher-এর আউটপুট Planner-এর কাছে পাঠানো হয়। প্যাটার্নটির জন্য দেখুন [ক্রমিক ওয়ার্কফ্লোর উদাহরণ](#case-2-multi-step-sequential-workflow) ।

#### .NET (C\#) বাস্তবায়ন বিশ্লেষণ

.NET-এ এই প্যাটার্নের জন্য আরও স্পষ্টভাবে সংজ্ঞায়িত করা প্রয়োজন। কাস্টম এক্সিকিউটর (`ConcurrentStartExecutor` এবং `ConcurrentAggregationExecutor`) ফ্যান-আউট ও ফ্যান-ইন লজিক পরিচালনার জন্য তৈরি করা হয়।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

এরপর `WorkflowBuilder` ব্যবহার করে `AddFanOutEdge` এবং `AddFanInBarrierEdge` এই কাস্টম এক্সিকিউটর ও এজেন্ট দিয়ে গ্রাফ তৈরি করতে ব্যবহার করে।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### উদাহরণ ৪: শর্তসাপেক্ষ ওয়ার্কফ্লো

শর্তসাপেক্ষ ওয়ার্কফ্লোতে শাখাভিত্তিক যুক্তি যোগ করা হয়, যাতে মধ্যবর্তী ফলাফলের ওপর ভিত্তি করে সিস্টেম বিভিন্ন পথে এগোতে পারে।

#### পরিস্থিতির পটভূমি

এই ওয়ার্কফ্লো একটি প্রযুক্তিগত টিউটোরিয়াল তৈরি ও প্রকাশের কাজ স্বয়ংক্রিয় করে।

1.  **Evangelist-Agent**: প্রদত্ত রূপরেখা ও URL-এর ভিত্তিতে টিউটোরিয়ালের খসড়া লেখে।
2.  **ContentReviewer-Agent**: খসড়াটি পর্যালোচনা করে। শব্দসংখ্যা ২০০-এর বেশি কি না তা যাচাই করে।
3.  **শর্তসাপেক্ষ শাখা**:
      * **অনুমোদিত হলে (`Yes`)**: ওয়ার্কফ্লো এগিয়ে যায় `Publisher-Agent`.
      * **প্রত্যাখ্যাত হলে (`No`)**: ওয়ার্কফ্লো থেমে যায় এবং প্রত্যাখ্যানের কারণ দেখায়।
4.  **Publisher-Agent**: খসড়াটি অনুমোদিত হলে, এই এজেন্ট কনটেন্টটি Markdown ফাইলে সংরক্ষণ করে।

#### Python বাস্তবায়ন বিশ্লেষণ

এই উদাহরণে একটি কাস্টম ফাংশন ব্যবহার করা হয়েছে, `select_targets`শর্তসাপেক্ষ যুক্তি বাস্তবায়নের জন্য। এই ফাংশনটি পাঠানো হয় `add_multi_selection_edge_group` এবং `review_result` পর্যালোচকের আউটপুটের ফিল্ডের ভিত্তিতে ওয়ার্কফ্লোর গতিপথ নির্ধারণ করে।

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

এ ধরনের কাস্টম এক্সিকিউটর `to_reviewer_result` এজেন্টদের JSON আউটপুট পার্স করে শক্তভাবে টাইপ করা অবজেক্টে রূপান্তরের জন্য ব্যবহার করা হয়, যা নির্বাচন ফাংশন পরীক্ষা করতে পারে।

#### .NET (C\#) বাস্তবায়ন বিশ্লেষণ

.NET-এ খসড়া লেখক Bing Search সংযোগসহ একটি প্রজেক্ট Grounding ব্যবহার করে। পর্যালোচকের কাঠামোবদ্ধ প্রতিক্রিয়া একটি `ReviewResult`হয়ে ওঠে; টাইপ করা এজের শর্ত Code Interpreter পাবলিশার অথবা সংশোধনী বিজ্ঞপ্তি নির্বাচন করে।

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

শুধু `Yes` পৌঁছায় `publishExecutor`; `No` সংশোধনের জন্য কারণ ও খসড়াটি ফেরত পাঠায়। রিভিউ এক্সিকিউটর অন্য যেকোনো মান প্রত্যাখ্যান করে।

## উপসংহার

Microsoft Agent Framework Workflow জটিল মাল্টি-এজেন্ট সিস্টেমের অর্কেস্ট্রেশনের জন্য একটি দৃঢ় ও নমনীয় ভিত্তি সরবরাহ করে। এর গ্রাফ-ভিত্তিক স্থাপত্য ও মূল উপাদান কাজে লাগিয়ে ডেভেলপাররা Python ও .NET—উভয় ক্ষেত্রেই উন্নত ওয়ার্কফ্লো নকশা ও বাস্তবায়ন করতে পারেন। আপনার অ্যাপ্লিকেশনে সাধারণ ক্রমিক প্রক্রিয়াকরণ, সমান্তরাল নির্বাহ কিংবা গতিশীল শর্তসাপেক্ষ যুক্তি—যেটিই প্রয়োজন হোক, এই ফ্রেমওয়ার্ক শক্তিশালী, সম্প্রসারণযোগ্য এবং টাইপ-নিরাপদ AI-চালিত সমাধান তৈরির সরঞ্জাম দেয়।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->