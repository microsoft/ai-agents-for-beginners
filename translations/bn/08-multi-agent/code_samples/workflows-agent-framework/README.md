# Microsoft Agent Framework Workflow দিয়ে মাল্টি-এজেন্ট অ্যাপ্লিকেশন তৈরি

এই টিউটোরিয়ালে Microsoft Agent Framework ব্যবহার করে মাল্টি-এজেন্ট অ্যাপ্লিকেশন বোঝা এবং তৈরি করার ধাপগুলো দেখানো হবে। আমরা মাল্টি-এজেন্ট সিস্টেমের মূল ধারণাগুলো জানব, ফ্রেমওয়ার্কের Workflow কম্পোনেন্টের আর্কিটেকচার বিস্তারিতভাবে দেখব এবং বিভিন্ন workflow প্যাটার্নের জন্য Python ও .NET—উভয় ভাষায় ব্যবহারিক উদাহরণ পর্যালোচনা করব।

### কন্ডিশনাল workflow-এর জন্য Microsoft Foundry-এর পূর্বশর্ত

Lesson 8-এর কন্ডিশনাল workflow-এর জন্য এমন একটি Foundry প্রজেক্ট প্রয়োজন, যাতে Responses API, structured output এবং নমুনার অন্তর্নির্মিত টুলগুলো সমর্থন করে এমন একটি deployment রয়েছে। এ ছাড়া প্রজেক্টের সঙ্গে সংযুক্ত একটি পেইড **Grounding with Bing Search** রিসোর্সও প্রয়োজন। সাইন-ইন করা পরিচয়ের প্রজেক্টে **Foundry User** ভূমিকা এবং Bing সংযোগ ব্যবহারের অনুমতি থাকতে হবে। সংযোগ তৈরি বা পরিবর্তন করতে **Foundry Project Manager** ভূমিকার কোনো প্রজেক্ট অ্যাডমিনিস্ট্রেটরকে বলুন। Azure-এ সাইন-ইন এবং সংযোগ সেটআপের জন্য [Course Setup](../../../00-course-setup/README.md) অনুসরণ করুন।

## 1\. মাল্টি-এজেন্ট সিস্টেম বোঝা

AI Agent হলো এমন একটি সিস্টেম, যার সক্ষমতা সাধারণ Large Language Model (LLM)-এর চেয়েও বেশি। এটি তার পরিবেশ উপলব্ধি করতে, সিদ্ধান্ত নিতে এবং নির্দিষ্ট লক্ষ্য অর্জনের জন্য পদক্ষেপ নিতে পারে। মাল্টি-এজেন্ট সিস্টেমে একাধিক এজেন্ট একসঙ্গে কাজ করে এমন কোনো সমস্যা সমাধান করে, যা একক এজেন্টের পক্ষে একা সমাধান করা কঠিন বা অসম্ভব।

### সাধারণ অ্যাপ্লিকেশন পরিস্থিতি

  * **জটিল সমস্যা সমাধান**: একটি বড় কাজকে (যেমন, পুরো কোম্পানির একটি ইভেন্টের পরিকল্পনা) বিশেষায়িত এজেন্টদের পরিচালিত ছোট ছোট উপ-কাজে ভাগ করা (যেমন, বাজেট এজেন্ট, লজিস্টিকস এজেন্ট, মার্কেটিং এজেন্ট)।
  * **ভার্চুয়াল সহকারী**: একটি প্রধান সহকারী এজেন্ট সময়সূচি তৈরি, গবেষণা এবং বুকিংয়ের মতো কাজ অন্য বিশেষায়িত এজেন্টদের অর্পণ করে।
  * **স্বয়ংক্রিয় কনটেন্ট তৈরি**: এমন একটি workflow, যেখানে একটি এজেন্ট কনটেন্টের খসড়া তৈরি করে, আরেকটি নির্ভুলতা ও ভঙ্গির জন্য তা পর্যালোচনা করে এবং তৃতীয়টি তা প্রকাশ করে।

### মাল্টি-এজেন্ট প্যাটার্ন

মাল্টি-এজেন্ট সিস্টেম বিভিন্ন প্যাটার্নে সাজানো যেতে পারে, যা নির্ধারণ করে এজেন্টগুলো কীভাবে পরস্পরের সঙ্গে যোগাযোগ করবে:

  * **ক্রমিক**: এজেন্টগুলো আগে থেকে নির্ধারিত ক্রমে কাজ করে, যেমন অ্যাসেম্বলি লাইনে। একটি এজেন্টের আউটপুট পরেরটির ইনপুট হয়।
  * **সমসাময়িক**: এজেন্টগুলো কোনো কাজের বিভিন্ন অংশে সমান্তরালে কাজ করে এবং শেষে তাদের ফলাফল একত্র করা হয়।
  * **শর্তাধীন**: কোনো এজেন্টের আউটপুটের ভিত্তিতে workflow ভিন্ন ভিন্ন পথে এগোয়, অনেকটা if-then-else বিবৃতির মতো।

## 2\. Microsoft Agent Framework Workflow আর্কিটেকচার

Agent Framework-এর workflow সিস্টেম হলো একটি উন্নত orchestration ইঞ্জিন, যা একাধিক এজেন্টের মধ্যে জটিল মিথস্ক্রিয়া পরিচালনার জন্য তৈরি। এটি গ্রাফ-ভিত্তিক আর্কিটেকচারে নির্মিত এবং এতে [Pregel-ধাঁচের এক্সিকিউশন মডেল](https://kowshik.github.io/JPregel/pregel_paper.pdf) ব্যবহার করা হয়, যেখানে "superstep" নামে পরিচিত সমন্বিত ধাপে প্রসেসিং সম্পন্ন হয়।

### মূল কম্পোনেন্ট

আর্কিটেকচারটি তিনটি প্রধান অংশ নিয়ে গঠিত:

1.  **এক্সিকিউটর**: এগুলো হলো মৌলিক প্রসেসিং ইউনিট। আমাদের উদাহরণে, একটি `Agent` হলো এক ধরনের এক্সিকিউটর। প্রতিটি এক্সিকিউটরের একাধিক মেসেজ হ্যান্ডলার থাকতে পারে, যা প্রাপ্ত মেসেজের ধরনের ভিত্তিতে স্বয়ংক্রিয়ভাবে চালু হয়।
2.  **এজ**: এগুলো এক্সিকিউটরগুলোর মধ্যে মেসেজ চলাচলের পথ নির্ধারণ করে। এজে শর্ত থাকতে পারে, যা workflow গ্রাফের মধ্যে তথ্যের গতিশীল রাউটিং সম্ভব করে।
3.  **Workflow**: এই কম্পোনেন্টটি এক্সিকিউটর, এজ এবং এক্সিকিউশনের সামগ্রিক প্রবাহ পরিচালনা করে পুরো প্রক্রিয়ার orchestration করে। এটি নিশ্চিত করে যে মেসেজগুলো সঠিক ক্রমে প্রসেস হচ্ছে এবং পর্যবেক্ষণযোগ্যতার জন্য ইভেন্ট স্ট্রিম করে।

*workflow সিস্টেমের মূল কম্পোনেন্টগুলো দেখানো একটি চিত্র।*

এই কাঠামোটি ক্রমিক চেইন, সমান্তরাল প্রসেসিংয়ের জন্য fan-out/fan-in এবং শর্তাধীন প্রবাহের জন্য switch-case লজিকের মতো মৌলিক প্যাটার্ন ব্যবহার করে শক্তিশালী ও স্কেলযোগ্য অ্যাপ্লিকেশন তৈরি করতে সহায়তা করে।

## 3\. ব্যবহারিক উদাহরণ ও কোড বিশ্লেষণ

এবার, ফ্রেমওয়ার্ক ব্যবহার করে কীভাবে বিভিন্ন workflow প্যাটার্ন বাস্তবায়ন করা যায় তা দেখা যাক। প্রতিটি উদাহরণের জন্য Python এবং .NET—উভয় ভাষার কোড পর্যালোচনা করব।

### উদাহরণ 1: মৌলিক ক্রমিক Workflow

এটি সবচেয়ে সহজ প্যাটার্ন, যেখানে একটি এজেন্টের আউটপুট সরাসরি অন্য এজেন্টের কাছে পাঠানো হয়। আমাদের পরিস্থিতিতে একটি হোটেলের `FrontDesk` এজেন্ট ভ্রমণের সুপারিশ করে, যা পরে `Concierge` এজেন্ট পর্যালোচনা করে।

*মৌলিক FrontDesk -\> Concierge workflow-এর চিত্র।*

#### পরিস্থিতির পটভূমি

একজন ভ্রমণকারী প্যারিসে ঘোরার জন্য সুপারিশ চান।

1.  সংক্ষিপ্ত উত্তর দেওয়ার জন্য তৈরি `FrontDesk` এজেন্টটি লুভর মিউজিয়াম ঘুরে দেখার পরামর্শ দেয়।
2.  খাঁটি অভিজ্ঞতাকে অগ্রাধিকার দেওয়া `Concierge` এজেন্টটি এই পরামর্শ পায়। এটি সুপারিশটি পর্যালোচনা করে এবং আরও স্থানীয়, কম পর্যটকসমাগমপূর্ণ বিকল্পের পরামর্শ দিয়ে মতামত জানায়।

#### Python বাস্তবায়ন বিশ্লেষণ

Python উদাহরণে, প্রথমে আমরা দুটি এজেন্ট সংজ্ঞায়িত ও তৈরি করি, প্রতিটির জন্য নির্দিষ্ট নির্দেশনা থাকে।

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

এরপর, গ্রাফ তৈরি করতে `WorkflowBuilder` ব্যবহার করা হয়। `front_desk_agent`-কে শুরুর পয়েন্ট হিসেবে সেট করা হয় এবং এর আউটপুটকে `reviewer_agent`-এর সঙ্গে সংযুক্ত করতে একটি এজ তৈরি করা হয়।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

সবশেষে, ব্যবহারকারীর প্রাথমিক প্রম্পট দিয়ে workflow চালানো হয়।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) বাস্তবায়ন বিশ্লেষণ

.NET বাস্তবায়নের লজিকও অনেকটা একই রকম। প্রথমে এজেন্টগুলোর নাম ও নির্দেশনার জন্য ধ্রুবক সংজ্ঞায়িত করা হয়।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET এজেন্টগুলো Microsoft Foundry প্রজেক্টের একটি মডেল-সমর্থিত Responses ক্লায়েন্ট ভাগ করে ব্যবহার করে। `WorkflowBuilder` ফ্রন্ট ডেস্কের সুপারিশটি পর্যালোচকের কাছে পাঠায়।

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

এরপর ব্যবহারকারীর মেসেজ দিয়ে workflow চালানো হয় এবং ফলাফলগুলো স্ট্রিম করে ফেরত পাঠানো হয়।

### উদাহরণ 2: বহু-ধাপের ক্রমিক Workflow

এই প্যাটার্নে আরও এজেন্ট যুক্ত করে মৌলিক ক্রমটিকে প্রসারিত করা হয়। একাধিক ধাপে পরিমার্জন বা রূপান্তর প্রয়োজন এমন প্রক্রিয়ার জন্য এটি আদর্শ।

#### পরিস্থিতির পটভূমি

একজন ব্যবহারকারী বসার ঘরের একটি ছবি দিয়ে আসবাবপত্রের দর জানতে চান।

1.  **বিক্রয়-এজেন্ট**: ছবিতে থাকা আসবাবপত্র শনাক্ত করে একটি তালিকা তৈরি করে।
2.  **দাম-এজেন্ট**: আইটেমের তালিকা নিয়ে বাজেট, মাঝারি-দামের এবং প্রিমিয়াম বিকল্পসহ বিস্তারিত মূল্য বিভাজন দেয়।
3.  **দরপত্র-এজেন্ট**: মূল্য নির্ধারিত তালিকাটি পেয়ে সেটিকে Markdown-এ একটি আনুষ্ঠানিক দরপত্রের নথি হিসেবে সাজায়।

*Sales -\> Price -\> Quote workflow-এর চিত্র।*

#### Python বাস্তবায়ন বিশ্লেষণ

তিনটি এজেন্ট সংজ্ঞায়িত করা হয়, প্রতিটির রয়েছে বিশেষায়িত ভূমিকা। একটি চেইন তৈরি করতে `add_edge` ব্যবহার করে workflow তৈরি করা হয়: `sales_agent` -\> `price_agent` -\> `quote_agent`।

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

ইনপুট হলো একটি `ChatMessage`, যাতে টেক্সট এবং ছবির URI—দুটিই থাকে। চূড়ান্ত দরপত্র তৈরি না হওয়া পর্যন্ত ফ্রেমওয়ার্ক ক্রমানুসারে প্রতিটি এজেন্টের আউটপুট পরের এজেন্টের কাছে পাঠায়।

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) বাস্তবায়ন বিশ্লেষণ

.NET উদাহরণটি Python সংস্করণের অনুরূপ। তিনটি এজেন্ট (`salesAgent`, `priceAgent`, `quoteAgent`) তৈরি করা হয়। `WorkflowBuilder` তাদের ক্রমানুসারে সংযুক্ত করে।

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

ব্যবহারকারীর মেসেজটি ছবির ডেটা (বাইট হিসেবে) এবং টেক্সট প্রম্পট—দুটিই দিয়ে তৈরি করা হয়। `InProcessExecution.RunStreamingAsync` মেথডটি workflow শুরু করে এবং স্ট্রিম থেকে চূড়ান্ত আউটপুট সংগ্রহ করা হয়।

### উদাহরণ 3: সমসাময়িক Workflow

সময় বাঁচাতে কাজগুলো একই সময়ে সম্পন্ন করা সম্ভব হলে এই প্যাটার্ন ব্যবহার করা হয়। এতে একাধিক এজেন্টের কাছে "fan-out" করে পাঠানো হয় এবং ফলাফল একত্র করতে "fan-in" করা হয়।

#### পরিস্থিতির পটভূমি

একজন ব্যবহারকারী সিয়াটলে ভ্রমণের পরিকল্পনা করতে বলেন।

1.  **ডিসপ্যাচার (Fan-Out)**: ব্যবহারকারীর অনুরোধটি একই সময়ে দুটি এজেন্টের কাছে পাঠানো হয়।
2.  **গবেষক-এজেন্ট**: ডিসেম্বর মাসে সিয়াটল ভ্রমণের আকর্ষণীয় স্থান, আবহাওয়া এবং গুরুত্বপূর্ণ বিবেচ্য বিষয়গুলো নিয়ে গবেষণা করে।
3.  **পরিকল্পনাকারী-এজেন্ট**: স্বাধীনভাবে প্রতিদিনের বিস্তারিত ভ্রমণসূচি তৈরি করে।
4.  **সমন্বয়কারী (Fan-In)**: গবেষক এবং পরিকল্পনাকারী—উভয়ের আউটপুট সংগ্রহ করে চূড়ান্ত ফলাফল হিসেবে একসঙ্গে উপস্থাপন করা হয়।

*গবেষক ও পরিকল্পনাকারীর সমসাময়িক workflow-এর চিত্র।*

#### Python বাস্তবায়ন বিশ্লেষণ

নোটবুকে একটি `InputDispatcher` এক্সিকিউটর ব্যবহার করে একই অনুরোধ দুটি এজেন্টের কাছে পাঠানো হয়। এরপর `WorkflowBuilder` বার্তাটি দুই দিকে পাঠায় এবং উভয় এজেন্টকে আউটপুট এক্সিকিউটর হিসেবে নির্ধারণ করে:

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

উভয় এজেন্টই স্বাধীনভাবে মূল অনুরোধটি পায়। পরিকল্পনাকারী সেই অনুরোধ থেকে ভ্রমণসূচি তৈরি করে; এই গ্রাফে সে গবেষকের উত্তর ব্যবহার করতে পারে না। প্রতিটি উত্তরকে তার `event.executor_id` দিয়ে চিহ্নিত করতে workflow-এর আউটপুট ইভেন্টগুলো স্ট্রিম করুন; সম্পন্ন হওয়ার ক্রম ভিন্ন হতে পারে, তাই উত্তরের অবস্থানের ভিত্তিতে কোনো অর্থ ধরে নেবেন না।

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

পরিকল্পনাকারীকে গবেষকের ফলাফল ব্যবহার করতে হলে fan-out-এর পরিবর্তে একটি ক্রমিক এজ ব্যবহার করুন:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ক্রমিক গ্রাফে পরিকল্পনাকারী চালানোর আগে গবেষকের আউটপুট পরিকল্পনাকারীর কাছে পাঠানো হয়। এই প্যাটার্নের জন্য [ক্রমিক workflow উদাহরণ](#case-2-multi-step-sequential-workflow) দেখুন।

#### .NET (C\#) বাস্তবায়ন বিশ্লেষণ

.NET-এ এই প্যাটার্নটির জন্য আরও সুস্পষ্ট সংজ্ঞা প্রয়োজন। fan-out এবং fan-in লজিক পরিচালনা করতে কাস্টম এক্সিকিউটর (`ConcurrentStartExecutor` এবং `ConcurrentAggregationExecutor`) তৈরি করা হয়।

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

এরপর `WorkflowBuilder` এই কাস্টম এক্সিকিউটর এবং এজেন্টগুলো দিয়ে গ্রাফ তৈরি করতে `AddFanOutEdge` ও `AddFanInBarrierEdge` ব্যবহার করে।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### উদাহরণ 4: কন্ডিশনাল Workflow

কন্ডিশনাল workflow-এ শাখাভিত্তিক লজিক যোগ করা হয়, যার ফলে মধ্যবর্তী ফলাফলের ভিত্তিতে সিস্টেম ভিন্ন ভিন্ন পথে এগোতে পারে।

#### পরিস্থিতির পটভূমি

এই workflow একটি প্রযুক্তিগত টিউটোরিয়াল তৈরি ও প্রকাশের প্রক্রিয়া স্বয়ংক্রিয় করে।

1.  **এভাঞ্জেলিস্ট-এজেন্ট**: দেওয়া আউটলাইন এবং URL-এর ভিত্তিতে টিউটোরিয়ালের একটি খসড়া লেখে।
2.  **কনটেন্ট-রিভিউয়ার-এজেন্ট**: খসড়াটি পর্যালোচনা করে। এটি যাচাই করে শব্দসংখ্যা ২০০-এর বেশি কি না।
3.  **শর্তাধীন শাখা**:
      * **অনুমোদিত হলে (`Yes`)**: workflow `Publisher-Agent`-এ এগিয়ে যায়।
      * **প্রত্যাখ্যাত হলে (`No`)**: workflow থেমে যায় এবং প্রত্যাখ্যানের কারণ জানায়।
4.  **প্রকাশক-এজেন্ট**: খসড়াটি অনুমোদিত হলে এই এজেন্ট কনটেন্টটি একটি Markdown ফাইলে সংরক্ষণ করে।

#### Python বাস্তবায়ন বিশ্লেষণ

এই উদাহরণে শর্তাধীন লজিক বাস্তবায়নের জন্য `select_targets` নামের একটি কাস্টম ফাংশন ব্যবহার করা হয়েছে। এই ফাংশনটি `add_multi_selection_edge_group`-এ পাঠানো হয় এবং পর্যালোচকের আউটপুটের `review_result` ফিল্ডের ভিত্তিতে workflow পরিচালনা করে।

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
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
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

এজেন্টের JSON আউটপুট পার্স করে সেটিকে এমন strongly-typed অবজেক্টে রূপান্তর করতে `to_reviewer_result`-এর মতো কাস্টম এক্সিকিউটর ব্যবহার করা হয়, যা নির্বাচন ফাংশন পরীক্ষা করতে পারে।

#### .NET (C\#) বাস্তবায়ন বিশ্লেষণ

.NET-এ খসড়া-লেখক প্রজেক্টের Grounding with Bing Search সংযোগ ব্যবহার করে। পর্যালোচকের structured response একটি `ReviewResult`-এ রূপান্তরিত হয়; টাইপ করা এজ-কন্ডিশনগুলো Code Interpreter প্রকাশক অথবা সংশোধনের বিজ্ঞপ্তি নির্বাচন করে।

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

শুধু `Yes`-ই `publishExecutor`-এ পৌঁছায়; `No` সংশোধনের জন্য কারণ ও খসড়াটি ফেরত পাঠায়। পর্যালোচনা এক্সিকিউটর অন্য যেকোনো মান প্রত্যাখ্যান করে।

## উপসংহার

Microsoft Agent Framework Workflow জটিল মাল্টি-এজেন্ট সিস্টেমের orchestration করার জন্য একটি শক্তিশালী ও নমনীয় ভিত্তি প্রদান করে। এর গ্রাফ-ভিত্তিক আর্কিটেকচার এবং মূল কম্পোনেন্টগুলো কাজে লাগিয়ে ডেভেলপাররা Python ও .NET—উভয় ভাষায় উন্নত workflow ডিজাইন ও বাস্তবায়ন করতে পারেন। আপনার অ্যাপ্লিকেশনে সাধারণ ক্রমিক প্রসেসিং, সমান্তরাল এক্সিকিউশন অথবা গতিশীল শর্তাধীন লজিক—যেটিই প্রয়োজন হোক না কেন, এই ফ্রেমওয়ার্ক শক্তিশালী, স্কেলযোগ্য এবং টাইপ-নিরাপদ AI-চালিত সমাধান তৈরির সরঞ্জাম দেয়।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->