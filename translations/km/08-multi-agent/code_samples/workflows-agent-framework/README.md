# ការបង្កើតកម្មវិធីពហុភ្នាក់ងារដោយប្រើ Microsoft Agent Framework Workflow

មេរៀននេះនឹងណែនាំអ្នកឱ្យយល់ដឹង និងបង្កើតកម្មវិធីពហុភ្នាក់ងារដោយប្រើ Microsoft Agent Framework។ យើងនឹងស្វែងយល់ពីគោលគំនិតស្នូលនៃប្រព័ន្ធពហុភ្នាក់ងារ សិក្សាស៊ីជម្រៅអំពីស្ថាបត្យកម្មនៃសមាសភាគ Workflow របស់ framework ហើយពិនិត្យមើលឧទាហរណ៍ជាក់ស្តែងទាំងក្នុង Python និង .NET សម្រាប់លំនាំ workflow ផ្សេងៗ។

### តម្រូវការជាមុនរបស់ Microsoft Foundry សម្រាប់ workflow មានលក្ខខណ្ឌ

workflow មានលក្ខខណ្ឌក្នុងមេរៀនទី 8 ត្រូវការគម្រោង Foundry ដែលមាន deployment គាំទ្រ Responses API, structured output និងឧបករណ៍ដែលបានភ្ជាប់មកជាមួយរបស់គំរូ។ វាក៏ត្រូវការធនធាន **Grounding with Bing Search** ដែលមានការបង់ប្រាក់ និងបានភ្ជាប់ទៅគម្រោងផងដែរ។ អត្តសញ្ញាណដែលបានចូលគណនីត្រូវការតួនាទី **Foundry User** នៅលើគម្រោង និងសិទ្ធិប្រើការតភ្ជាប់ Bing។ សូមស្នើឱ្យអ្នកគ្រប់គ្រងគម្រោងដែលមានតួនាទី **Foundry Project Manager** បង្កើត ឬផ្លាស់ប្តូរការតភ្ជាប់។ អនុវត្តតាម [ការរៀបចំវគ្គសិក្សា](../../../00-course-setup/README.md) សម្រាប់ការចូល Azure និងការរៀបចំការតភ្ជាប់។

## 1\. ការយល់ដឹងអំពីប្រព័ន្ធពហុភ្នាក់ងារ

ភ្នាក់ងារ AI គឺជាប្រព័ន្ធដែលមានសមត្ថភាពលើសពី Large Language Model (LLM) ស្តង់ដារ។ វាអាចយល់ឃើញបរិស្ថានរបស់ខ្លួន ធ្វើការសម្រេចចិត្ត និងចាត់វិធានការដើម្បីសម្រេចគោលដៅជាក់លាក់។ ប្រព័ន្ធពហុភ្នាក់ងារមានភ្នាក់ងារច្រើនដែលសហការគ្នាដើម្បីដោះស្រាយបញ្ហាដែលភ្នាក់ងារតែមួយពិបាក ឬមិនអាចដោះស្រាយបានដោយខ្លួនឯង។

### សេណារីយ៉ូកម្មវិធីទូទៅ

  * **ការដោះស្រាយបញ្ហាស្មុគស្មាញ**: បំបែកកិច្ចការធំមួយ (ឧ. រៀបចំព្រឹត្តិការណ៍ទូទាំងក្រុមហ៊ុន) ទៅជាកិច្ចការរងតូចៗដែលដោះស្រាយដោយភ្នាក់ងារឯកទេស (ឧ. ភ្នាក់ងារថវិកា ភ្នាក់ងារដឹកជញ្ជូន ភ្នាក់ងារទីផ្សារ)។
  * **ជំនួយការនិម្មិត**: ភ្នាក់ងារជំនួយការសំខាន់ម្នាក់ប្រគល់កិច្ចការដូចជា ការរៀបចំកាលវិភាគ ការស្រាវជ្រាវ និងការកក់ ទៅឱ្យភ្នាក់ងារឯកទេសផ្សេងទៀត។
  * **ការបង្កើតមាតិកាដោយស្វ័យប្រវត្តិ**: workflow ដែលភ្នាក់ងារមួយព្រាងមាតិកា ភ្នាក់ងារមួយទៀតពិនិត្យភាពត្រឹមត្រូវ និងសំនៀង ហើយភ្នាក់ងារទីបីផ្សព្វផ្សាយវា។

### លំនាំពហុភ្នាក់ងារ

ប្រព័ន្ធពហុភ្នាក់ងារអាចរៀបចំតាមលំនាំជាច្រើន ដែលកំណត់ពីរបៀបអន្តរកម្មរបស់វា៖

  * **តាមលំដាប់**: ភ្នាក់ងារធ្វើការតាមលំដាប់ដែលបានកំណត់ជាមុន ដូចជាខ្សែសង្វាក់ផលិតកម្ម។ លទ្ធផលរបស់ភ្នាក់ងារមួយក្លាយជាធាតុបញ្ចូលសម្រាប់ភ្នាក់ងារបន្ទាប់។
  * **ស្របគ្នា**: ភ្នាក់ងារធ្វើការស្របគ្នាលើផ្នែកផ្សេងៗនៃកិច្ចការ ហើយលទ្ធផលរបស់ពួកវាត្រូវបានប្រមូលផ្តុំនៅចុងក្រោយ។
  * **មានលក្ខខណ្ឌ**: workflow ដើរតាមផ្លូវផ្សេងៗ ដោយផ្អែកលើលទ្ធផលរបស់ភ្នាក់ងារ ស្រដៀងនឹងសេចក្តីថ្លែងការណ៍ if-then-else។

## 2\. ស្ថាបត្យកម្ម Workflow របស់ Microsoft Agent Framework

ប្រព័ន្ធ workflow របស់ Agent Framework គឺជាម៉ាស៊ីនរៀបចំលំដាប់ប្រតិបត្តិការកម្រិតខ្ពស់ ដែលត្រូវបានរចនាឡើងដើម្បីគ្រប់គ្រងអន្តរកម្មស្មុគស្មាញរវាងភ្នាក់ងារច្រើន។ វាត្រូវបានបង្កើតឡើងលើស្ថាបត្យកម្មផ្អែកលើក្រាហ្វ ដែលប្រើ [ម៉ូដែលប្រតិបត្តិតាមបែប Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf) ដែលដំណើរការការកែច្នៃជាជំហានសមកាលកម្មហៅថា "supersteps"។

### សមាសភាគស្នូល

ស្ថាបត្យកម្មនេះមានផ្នែកសំខាន់ៗបី៖

1.  **Executors**: ទាំងនេះជាឯកតាកែច្នៃមូលដ្ឋាន។ ក្នុងឧទាហរណ៍របស់យើង `Agent` គឺជាប្រភេទ executor មួយ។ executor នីមួយៗអាចមាន message handler ច្រើន ដែលត្រូវបានហៅដោយស្វ័យប្រវត្តិដោយផ្អែកលើប្រភេទសារដែលបានទទួល។
2.  **Edges**: ទាំងនេះកំណត់ផ្លូវដែលសារធ្វើដំណើររវាង executor។ Edges អាចមានលក្ខខណ្ឌ ដែលអនុញ្ញាតឱ្យបញ្ជូនព័ត៌មានតាមក្រាហ្វ workflow ដោយថាមវន្ត។
3.  **Workflow**: សមាសភាគនេះរៀបចំដំណើរការទាំងមូល ដោយគ្រប់គ្រង executor, edges និងលំហូរប្រតិបត្តិការទូទៅ។ វាធានាថាសារត្រូវបានដំណើរការតាមលំដាប់ត្រឹមត្រូវ និងបញ្ជូនព្រឹត្តិការណ៍ជាបន្តបន្ទាប់សម្រាប់ការត្រួតពិនិត្យ។

*ដ្យាក្រាមបង្ហាញសមាសភាគស្នូលនៃប្រព័ន្ធ workflow។*

រចនាសម្ព័ន្ធនេះអនុញ្ញាតឱ្យបង្កើតកម្មវិធីដែលរឹងមាំ និងអាចពង្រីកបាន ដោយប្រើលំនាំមូលដ្ឋានដូចជា ខ្សែតាមលំដាប់ fan-out/fan-in សម្រាប់ការកែច្នៃស្របគ្នា និងតក្កវិជ្ជា switch-case សម្រាប់លំហូរមានលក្ខខណ្ឌ។

## 3\. ឧទាហរណ៍ជាក់ស្តែង និងការវិភាគកូដ

ឥឡូវនេះ យើងមកស្វែងយល់ពីរបៀបអនុវត្តលំនាំ workflow ផ្សេងៗដោយប្រើ framework។ យើងនឹងពិនិត្យមើលកូដ Python និង .NET សម្រាប់ឧទាហរណ៍នីមួយៗ។

### ករណីទី 1៖ Workflow តាមលំដាប់មូលដ្ឋាន

នេះជាលំនាំសាមញ្ញបំផុត ដែលលទ្ធផលរបស់ភ្នាក់ងារមួយត្រូវបានបញ្ជូនដោយផ្ទាល់ទៅភ្នាក់ងារមួយទៀត។ សេណារីយ៉ូរបស់យើងពាក់ព័ន្ធនឹងភ្នាក់ងារ `FrontDesk` សណ្ឋាគារ ដែលផ្តល់អនុសាសន៍ធ្វើដំណើរ ហើយបន្ទាប់មកត្រូវបានពិនិត្យដោយភ្នាក់ងារ `Concierge`។

*ដ្យាក្រាម workflow មូលដ្ឋាន FrontDesk -\> Concierge។*

#### ប្រវត្តិសេណារីយ៉ូ

អ្នកដំណើរស្នើសុំអនុសាសន៍សម្រាប់ទីក្រុងប៉ារីស។

1.  ភ្នាក់ងារ `FrontDesk` ដែលត្រូវបានរចនាឱ្យឆ្លើយខ្លីៗ ណែនាំឱ្យទៅទស្សនាសារមន្ទីរ Louvre។
2.  ភ្នាក់ងារ `Concierge` ដែលផ្តល់អាទិភាពដល់បទពិសោធន៍ពិតប្រាកដ ទទួលបានអនុសាសន៍នេះ។ វាពិនិត្យអនុសាសន៍ និងផ្តល់មតិកែលម្អ ដោយណែនាំជម្រើសដែលមានលក្ខណៈក្នុងតំបន់ជាង និងមិនសូវមានភ្ញៀវទេសចរ។

#### ការវិភាគការអនុវត្ត Python

ក្នុងឧទាហរណ៍ Python យើងកំណត់ និងបង្កើតភ្នាក់ងារទាំងពីរជាមុន ដោយភ្នាក់ងារនីមួយៗមានសេចក្តីណែនាំជាក់លាក់។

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

បន្ទាប់មក ប្រើ `WorkflowBuilder` ដើម្បីបង្កើតក្រាហ្វ។ `front_desk_agent` ត្រូវបានកំណត់ជាចំណុចចាប់ផ្តើម ហើយបង្កើត edge ដើម្បីភ្ជាប់លទ្ធផលរបស់វាទៅនឹង `reviewer_agent`។

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

ជាចុងក្រោយ workflow ត្រូវបានដំណើរការដោយប្រើប្រអប់បញ្ចូលដំបូងរបស់អ្នកប្រើ។

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### ការវិភាគការអនុវត្ត .NET (C\#)

ការអនុវត្ត .NET ប្រើតក្កវិជ្ជាស្រដៀងគ្នាខ្លាំង។ ដំបូង កំណត់ constants សម្រាប់ឈ្មោះ និងសេចក្តីណែនាំរបស់ភ្នាក់ងារ។

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

ភ្នាក់ងារ .NET ប្រើ Responses client ដែលភ្ជាប់ជាមួយម៉ូដែលរួមគ្នា ពីគម្រោង Microsoft Foundry។ `WorkflowBuilder` បញ្ជូនអនុសាសន៍ពីផ្នែកទទួលភ្ញៀវទៅអ្នកពិនិត្យ។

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

បន្ទាប់មក workflow ត្រូវបានដំណើរការជាមួយសាររបស់អ្នកប្រើ ហើយលទ្ធផលត្រូវបានបញ្ជូនត្រឡប់មកវិញជាបន្តបន្ទាប់។

### ករណីទី 2៖ Workflow តាមលំដាប់ច្រើនជំហាន

លំនាំនេះពង្រីកលំដាប់មូលដ្ឋាន ដោយបន្ថែមភ្នាក់ងារច្រើនទៀត។ វាស័ក្តិសមសម្រាប់ដំណើរការដែលត្រូវការដំណាក់កាលច្រើនក្នុងការកែលម្អ ឬបម្លែង។

#### ប្រវត្តិសេណារីយ៉ូ

អ្នកប្រើផ្តល់រូបភាពបន្ទប់ទទួលភ្ញៀវមួយ ហើយស្នើសុំតម្លៃគ្រឿងសង្ហារឹម។

1.  **Sales-Agent**: កំណត់អត្តសញ្ញាណគ្រឿងសង្ហារឹមក្នុងរូបភាព ហើយបង្កើតបញ្ជី។
2.  **Price-Agent**: ទទួលបញ្ជីទំនិញ ហើយផ្តល់ការបែងចែកតម្លៃលម្អិត រួមទាំងជម្រើសថវិកា កម្រិតមធ្យម និងកម្រិតខ្ពស់។
3.  **Quote-Agent**: ទទួលបញ្ជីដែលមានតម្លៃ ហើយរៀបចំវាជាឯកសារសម្រង់តម្លៃផ្លូវការក្នុង Markdown។

*ដ្យាក្រាម workflow Sales -\> Price -\> Quote។*

#### ការវិភាគការអនុវត្ត Python

កំណត់ភ្នាក់ងារបីនាក់ ដោយភ្នាក់ងារនីមួយៗមានតួនាទីឯកទេស។ បង្កើត workflow ដោយប្រើ `add_edge` ដើម្បីបង្កើតខ្សែ៖ `sales_agent` -\> `price_agent` -\> `quote_agent`។

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

ធាតុបញ្ចូលគឺជា `ChatMessage` ដែលមានទាំងអត្ថបទ និង URI របស់រូបភាព។ framework ដោះស្រាយការបញ្ជូនលទ្ធផលរបស់ភ្នាក់ងារនីមួយៗទៅភ្នាក់ងារបន្ទាប់តាមលំដាប់ រហូតដល់បង្កើតសម្រង់តម្លៃចុងក្រោយ។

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

#### ការវិភាគការអនុវត្ត .NET (C\#)

ឧទាហរណ៍ .NET ធ្វើតាមកំណែ Python។ បង្កើតភ្នាក់ងារបីនាក់ (`salesAgent`, `priceAgent`, `quoteAgent`)។ `WorkflowBuilder` ភ្ជាប់ពួកវាតាមលំដាប់។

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

សាររបស់អ្នកប្រើត្រូវបានបង្កើតឡើងដោយមានទាំងទិន្នន័យរូបភាព (ជាបៃ) និងប្រអប់បញ្ចូលជាអត្ថបទ។ វិធីសាស្ត្រ `InProcessExecution.RunStreamingAsync` ចាប់ផ្តើម workflow ហើយលទ្ធផលចុងក្រោយត្រូវបានចាប់យកពីស្ទ្រីម។

### ករណីទី 3៖ Workflow ស្របគ្នា

លំនាំនេះប្រើនៅពេលអាចអនុវត្តកិច្ចការក្នុងពេលដំណាលគ្នា ដើម្បីសន្សំពេលវេលា។ វាពាក់ព័ន្ធនឹង "fan-out" ទៅកាន់ភ្នាក់ងារច្រើន និង "fan-in" ដើម្បីប្រមូលផ្តុំលទ្ធផល។

#### ប្រវត្តិសេណារីយ៉ូ

អ្នកប្រើស្នើសុំរៀបចំផែនការធ្វើដំណើរទៅទីក្រុង Seattle។

1.  **Dispatcher (Fan-Out)**: សំណើរបស់អ្នកប្រើត្រូវបានផ្ញើទៅភ្នាក់ងារពីរនាក់ក្នុងពេលតែមួយ។
2.  **Researcher-Agent**: ស្រាវជ្រាវតំបន់ទេសចរណ៍ អាកាសធាតុ និងចំណុចសំខាន់ៗដែលត្រូវពិចារណាសម្រាប់ការធ្វើដំណើរទៅទីក្រុង Seattle ក្នុងខែធ្នូ។
3.  **Plan-Agent**: បង្កើតកាលវិភាគធ្វើដំណើរលម្អិតប្រចាំថ្ងៃដោយឯករាជ្យ។
4.  **Aggregator (Fan-In)**: លទ្ធផលពីអ្នកស្រាវជ្រាវ និងអ្នករៀបចំផែនការត្រូវបានប្រមូល ហើយបង្ហាញរួមគ្នាជាលទ្ធផលចុងក្រោយ។

*ដ្យាក្រាម workflow ស្របគ្នារបស់ Researcher និង Planner។*

#### ការវិភាគការអនុវត្ត Python

សៀវភៅកត់ត្រាប្រើ executor `InputDispatcher` ដើម្បីផ្ញើសំណើដូចគ្នាទៅភ្នាក់ងារទាំងពីរ។ បន្ទាប់មក `WorkflowBuilder` បំបែកសារនោះទៅកាន់ភ្នាក់ងារទាំងពីរ ហើយកំណត់ភ្នាក់ងារទាំងពីរជា executor លទ្ធផល៖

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

ភ្នាក់ងារទាំងពីរទទួលសំណើដើមដោយឯករាជ្យពីគ្នា។ អ្នករៀបចំផែនការបង្កើតកាលវិភាគធ្វើដំណើរពីសំណើនោះ ប៉ុន្តែមិនអាចប្រើចម្លើយរបស់អ្នកស្រាវជ្រាវក្នុងក្រាហ្វនេះបានទេ។ បញ្ជូនព្រឹត្តិការណ៍លទ្ធផលរបស់ workflow ជាបន្តបន្ទាប់ ដើម្បីដាក់ស្លាកចម្លើយនីមួយៗជាមួយ `event.executor_id` របស់វា។ លំដាប់បញ្ចប់អាចខុសគ្នា ដូច្នេះកុំសន្និដ្ឋានដោយផ្អែកលើទីតាំងចម្លើយ។

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

ប្រសិនបើអ្នករៀបចំផែនការត្រូវប្រើលទ្ធផលស្រាវជ្រាវរបស់អ្នកស្រាវជ្រាវ សូមប្រើ edge តាមលំដាប់ជំនួស fan-out៖

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ក្រាហ្វតាមលំដាប់បញ្ជូនលទ្ធផលរបស់អ្នកស្រាវជ្រាវទៅអ្នករៀបចំផែនការ មុនពេលអ្នករៀបចំផែនការចាប់ផ្តើមដំណើរការ។ សូមមើល [ឧទាហរណ៍ workflow តាមលំដាប់](#case-2-multi-step-sequential-workflow) សម្រាប់លំនាំនេះ។

#### ការវិភាគការអនុវត្ត .NET (C\#)

ក្នុង .NET លំនាំនេះត្រូវការការកំណត់ច្បាស់លាស់ជាងមុន។ បង្កើត executor ផ្ទាល់ខ្លួន (`ConcurrentStartExecutor` និង `ConcurrentAggregationExecutor`) ដើម្បីគ្រប់គ្រងតក្កវិជ្ជា fan-out និង fan-in។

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

បន្ទាប់មក `WorkflowBuilder` ប្រើ `AddFanOutEdge` និង `AddFanInBarrierEdge` ដើម្បីបង្កើតក្រាហ្វដោយប្រើ executor ផ្ទាល់ខ្លួនទាំងនេះ និងភ្នាក់ងារ។

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ករណីទី 4៖ Workflow មានលក្ខខណ្ឌ

workflow មានលក្ខខណ្ឌបន្ថែមតក្កវិជ្ជាបែងចែកផ្លូវ ដែលអនុញ្ញាតឱ្យប្រព័ន្ធដើរតាមផ្លូវផ្សេងៗ ដោយផ្អែកលើលទ្ធផលកម្រិតមធ្យម។

#### ប្រវត្តិសេណារីយ៉ូ

workflow នេះធ្វើស្វ័យប្រវត្តិកម្មការបង្កើត និងការផ្សព្វផ្សាយមេរៀនបច្ចេកទេស។

1.  **Evangelist-Agent**: សរសេរសេចក្តីព្រាងមេរៀនដោយផ្អែកលើគ្រោង និង URLs ដែលបានផ្តល់ឱ្យ។
2.  **ContentReviewer-Agent**: ពិនិត្យសេចក្តីព្រាង។ វាពិនិត្យថាចំនួនពាក្យលើសពី 200 ពាក្យឬអត់។
3.  **Conditional Branch**:
      * **ប្រសិនបើយល់ព្រម (`Yes`)**: workflow បន្តទៅកាន់ `Publisher-Agent`។
      * **ប្រសិនបើបដិសេធ (`No`)**: workflow ឈប់ ហើយបង្ហាញមូលហេតុនៃការបដិសេធ។
4.  **Publisher-Agent**: ប្រសិនបើសេចក្តីព្រាងត្រូវបានយល់ព្រម ភ្នាក់ងារនេះរក្សាទុកមាតិកាទៅក្នុងឯកសារ Markdown។

#### ការវិភាគការអនុវត្ត Python

ឧទាហរណ៍នេះប្រើមុខងារផ្ទាល់ខ្លួនមួយ `select_targets` ដើម្បីអនុវត្តតក្កវិជ្ជាមានលក្ខខណ្ឌ។ មុខងារនេះត្រូវបានបញ្ជូនទៅ `add_multi_selection_edge_group` ហើយណែនាំ workflow ដោយផ្អែកលើវាល `review_result` ពីលទ្ធផលរបស់អ្នកពិនិត្យ។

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

executor ផ្ទាល់ខ្លួនដូចជា `to_reviewer_result` ត្រូវបានប្រើដើម្បីញែកលទ្ធផល JSON ពីភ្នាក់ងារ និងបម្លែងវាទៅជាវត្ថុដែលមានប្រភេទទិន្នន័យច្បាស់លាស់ ដែលមុខងារជ្រើសរើសអាចពិនិត្យបាន។

#### ការវិភាគការអនុវត្ត .NET (C\#)

ក្នុង .NET អ្នកព្រាងប្រើការតភ្ជាប់ Grounding with Bing Search របស់គម្រោង។ ចម្លើយដែលមានរចនាសម្ព័ន្ធរបស់អ្នកពិនិត្យក្លាយជា `ReviewResult`; លក្ខខណ្ឌ edge ដែលមានប្រភេទទិន្នន័យច្បាស់លាស់ជ្រើសរើស publisher Code Interpreter ឬសេចក្តីជូនដំណឹងសម្រាប់ការកែសម្រួល។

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

មានតែ `Yes` ប៉ុណ្ណោះដែលទៅដល់ `publishExecutor`; `No` បញ្ជូនមូលហេតុ និងសេចក្តីព្រាងត្រឡប់ទៅកែសម្រួល។ executor ពិនិត្យបដិសេធតម្លៃផ្សេងទៀតទាំងអស់។

## សេចក្តីសន្និដ្ឋាន

Microsoft Agent Framework Workflow ផ្តល់មូលដ្ឋានគ្រឹះដ៏រឹងមាំ និងបត់បែនបានសម្រាប់រៀបចំប្រព័ន្ធពហុភ្នាក់ងារដែលស្មុគស្មាញ។ តាមរយៈការប្រើប្រាស់ស្ថាបត្យកម្មផ្អែកលើក្រាហ្វ និងសមាសភាគស្នូលរបស់វា អ្នកអភិវឌ្ឍន៍អាចរចនា និងអនុវត្ត workflow ទំនើបទាំងក្នុង Python និង .NET។ មិនថាកម្មវិធីរបស់អ្នកត្រូវការការកែច្នៃតាមលំដាប់សាមញ្ញ ការប្រតិបត្តិស្របគ្នា ឬតក្កវិជ្ជាមានលក្ខខណ្ឌដែលប្រែប្រួលតាមស្ថានភាពទេ framework នេះផ្តល់ឧបករណ៍សម្រាប់បង្កើតដំណោះស្រាយដែលមានថាមពល អាចពង្រីកបាន និងមានសុវត្ថិភាពប្រភេទសម្រាប់ AI។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->