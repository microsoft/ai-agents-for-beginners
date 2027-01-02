# ការបង្កើតកម្មវិធីពហុភ្នាក់ងារដោយប្រើ Microsoft Agent Framework Workflow

មេរៀននេះនឹងណែនាំអ្នកឱ្យយល់ដឹង និងបង្កើតកម្មវិធីពហុភ្នាក់ងារដោយប្រើ Microsoft Agent Framework។ យើងនឹងស្វែងយល់ពីគោលគំនិតស្នូលនៃប្រព័ន្ធពហុភ្នាក់ងារ ពិនិត្យស៊ីជម្រៅលើស្ថាបត្យកម្មនៃសមាសភាគ Workflow របស់ Framework ហើយសិក្សាឧទាហរណ៍ជាក់ស្តែងទាំងក្នុង Python និង .NET សម្រាប់លំនាំ Workflow ផ្សេងៗ។

### តម្រូវការជាមុនរបស់ Microsoft Foundry សម្រាប់ conditional workflow

conditional workflow ក្នុងមេរៀនទី 8 ត្រូវការគម្រោង Foundry ដែលមាន deployment គាំទ្រ Responses API, structured output និងឧបករណ៍ដែលបានបង្កប់ក្នុងគំរូ។ វាក៏ត្រូវការ **Grounding with Bing Search** ដែលបានបង់ប្រាក់ និងភ្ជាប់ទៅគម្រោងផងដែរ។ អត្តសញ្ញាណដែលបានចូលគណនីត្រូវមានសិទ្ធិ **Foundry User** លើគម្រោង និងសិទ្ធិប្រើការតភ្ជាប់ Bing។ សូមស្នើអ្នកគ្រប់គ្រងគម្រោងដែលមានសិទ្ធិ **Foundry Project Manager** ឱ្យបង្កើត ឬផ្លាស់ប្តូរការតភ្ជាប់។ សូមអនុវត្តតាម [ការរៀបចំវគ្គសិក្សា](../../../00-course-setup/README.md) សម្រាប់ការចូល Azure និងការរៀបចំការតភ្ជាប់។

## 1\. ការយល់ដឹងអំពីប្រព័ន្ធពហុភ្នាក់ងារ

ភ្នាក់ងារ AI គឺជាប្រព័ន្ធដែលមានសមត្ថភាពលើសពី (LLM)ធម្មតា។ វាអាចយល់ដឹងពីបរិស្ថានរបស់វា ធ្វើការសម្រេចចិត្ត និងចាត់វិធានការដើម្បីសម្រេចគោលដៅជាក់លាក់។ ប្រព័ន្ធពហុភ្នាក់ងាររួមមានភ្នាក់ងារជាច្រើនដែលសហការគ្នាដើម្បីដោះស្រាយបញ្ហាដែលពិបាក ឬមិនអាចឱ្យភ្នាក់ងារតែមួយដោះស្រាយបានដោយខ្លួនឯង។

### សេណារីយ៉ូកម្មវិធីទូទៅ

  * **ការដោះស្រាយបញ្ហាស្មុគស្មាញ**: បំបែកកិច្ចការធំមួយ (ឧ. ការរៀបចំព្រឹត្តិការណ៍ទូទាំងក្រុមហ៊ុន) ជាកិច្ចការរងតូចៗដែលដោះស្រាយដោយភ្នាក់ងារឯកទេស (ឧ. ភ្នាក់ងារថវិកា ភ្នាក់ងារដឹកជញ្ជូន និងភ្នាក់ងារទីផ្សារ).
  * **ជំនួយការនិម្មិត**: ភ្នាក់ងារជំនួយការចម្បងប្រគល់កិច្ចការដូចជាការរៀបចំកាលវិភាគ ការស្រាវជ្រាវ និងការកក់ ទៅឱ្យភ្នាក់ងារឯកទេសផ្សេងទៀត។
  * **ការបង្កើតមាតិកាដោយស្វ័យប្រវត្តិ**: លំហូរការងារដែលភ្នាក់ងារមួយព្រាងមាតិកា ភ្នាក់ងារមួយទៀតពិនិត្យភាពត្រឹមត្រូវ និងសំនៀង ហើយភ្នាក់ងារទីបីផ្សព្វផ្សាយវា។

### លំនាំពហុភ្នាក់ងារ

ប្រព័ន្ធពហុភ្នាក់ងារអាចរៀបចំតាមលំនាំជាច្រើន ដែលកំណត់របៀបអន្តរកម្មរបស់វា៖

  * **តាមលំដាប់**: ភ្នាក់ងារធ្វើការតាមលំដាប់ដែលបានកំណត់ជាមុន ដូចជាខ្សែដំឡើង។ លទ្ធផលពីភ្នាក់ងារមួយក្លាយជាធាតុបញ្ចូលសម្រាប់ភ្នាក់ងារបន្ទាប់។
  * **ដំណាលគ្នា**: ភ្នាក់ងារធ្វើការស្របគ្នាលើផ្នែកផ្សេងៗនៃកិច្ចការ ហើយលទ្ធផលរបស់ពួកវាត្រូវបានបញ្ចូលគ្នានៅចុងក្រោយ។
  * **តាមលក្ខខណ្ឌ**: លំហូរការងារដើរតាមផ្លូវផ្សេងៗគ្នា ដោយផ្អែកលើលទ្ធផលរបស់ភ្នាក់ងារមួយ ស្រដៀងនឹងសេចក្តីថ្លែងការណ៍ if-then-else។

## 2\. ស្ថាបត្យកម្ម Workflow របស់ Microsoft Agent Framework

ប្រព័ន្ធ Workflow របស់ Agent Framework គឺជាម៉ាស៊ីនរៀបចំលំដាប់ប្រតិបត្តិការកម្រិតខ្ពស់ ដែលត្រូវបានរចនាឡើងដើម្បីគ្រប់គ្រងអន្តរកម្មស្មុគស្មាញរវាងភ្នាក់ងារច្រើន។ វាត្រូវបានបង្កើតឡើងលើស្ថាបត្យកម្មផ្អែកលើក្រាហ្វ ដែលប្រើ [គំរូប្រតិបត្តិតាមបែប Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf)ដែលដំណើរការជាជំហានដែលធ្វើសមកាលកម្ម ហៅថា "supersteps"។

### សមាសភាគស្នូល

ស្ថាបត្យកម្មនេះមានសមាសភាគសំខាន់បី៖

1.  **កម្មវិធីប្រតិបត្តិ**: ទាំងនេះគឺជាឯកតាដំណើរការមូលដ្ឋាន។ ក្នុងឧទាហរណ៍របស់យើង `Agent` គឺជាប្រភេទមួយនៃកម្មវិធីប្រតិបត្តិ។ កម្មវិធីប្រតិបត្តិនីមួយៗអាចមានឧបករណ៍ដោះស្រាយសារច្រើន ដែលត្រូវបានហៅដោយស្វ័យប្រវត្តិទៅតាមប្រភេទសារដែលទទួលបាន។
2.  **គែម**: ទាំងនេះកំណត់ផ្លូវដែលសារធ្វើដំណើររវាងកម្មវិធីប្រតិបត្តិ។ គែមអាចមានលក្ខខណ្ឌ ដែលអនុញ្ញាតឱ្យបញ្ជូនព័ត៌មានតាមផ្លូវថាមវន្តក្នុងក្រាហ្វលំហូរការងារ។
3.  **Workflow**: សមាសភាគនេះរៀបចំដំណើរការទាំងមូល ដោយគ្រប់គ្រងកម្មវិធីប្រតិបត្តិ គែម និងលំហូរប្រតិបត្តិការទាំងមូល។ វាធានាថាសារត្រូវបានដំណើរការតាមលំដាប់ត្រឹមត្រូវ និងបញ្ជូនព្រឹត្តិការណ៍ជាបន្តបន្ទាប់សម្រាប់ការសង្កេតតាមដាន។

*ដ្យាក្រាមបង្ហាញសមាសភាគស្នូលនៃប្រព័ន្ធ Workflow.*

រចនាសម្ព័ន្ធនេះអនុញ្ញាតឱ្យបង្កើតកម្មវិធីរឹងមាំ និងអាចពង្រីកបាន ដោយប្រើលំនាំមូលដ្ឋានដូចជា ខ្សែតាមលំដាប់ ការបំបែកលទ្ធផលចេញ/និងការបញ្ចូលលទ្ធផលចូលសម្រាប់ដំណើរការស្របគ្នា ព្រមទាំងតក្កវិជ្ជា switch-case សម្រាប់លំហូរតាមលក្ខខណ្ឌ។

## 3\. ឧទាហរណ៍ជាក់ស្តែង និងការវិភាគកូដ

ឥឡូវនេះ យើងមកសិក្សារបៀបអនុវត្តលំនាំ Workflow ផ្សេងៗដោយប្រើ Framework។ យើងនឹងពិនិត្យកូដទាំង Python និង .NET សម្រាប់ឧទាហរណ៍នីមួយៗ។

### ករណីទី 1៖ លំហូរការងារតាមលំដាប់មូលដ្ឋាន

នេះជាលំនាំសាមញ្ញបំផុត ដែលលទ្ធផលរបស់ភ្នាក់ងារមួយត្រូវបានបញ្ជូនដោយផ្ទាល់ទៅភ្នាក់ងារមួយទៀត។ សេណារីយ៉ូរបស់យើងមានសណ្ឋាគារ `FrontDesk` ដែលផ្តល់អនុសាសន៍អំពីការធ្វើដំណើរ ហើយបន្ទាប់មកត្រូវបានពិនិត្យដោយភ្នាក់ងារ `Concierge` ។

*ដ្យាក្រាមនៃលំហូរការងារ FrontDesk -\> Concierge មូលដ្ឋាន.*

#### សាវតាសេណារីយ៉ូ

អ្នកធ្វើដំណើរស្នើសុំអនុសាសន៍សម្រាប់ទីក្រុងប៉ារីស។

1.  ភ្នាក់ងារ `FrontDesk` ដែលត្រូវបានរចនាឡើងឱ្យឆ្លើយខ្លីៗ ស្នើឱ្យទៅទស្សនាសារមន្ទីរ Louvre។
2.  ភ្នាក់ងារ `Concierge` ដែលផ្តល់អាទិភាពដល់បទពិសោធន៍ពិតប្រាកដ ទទួលបានសំណើនេះ។ វាពិនិត្យអនុសាសន៍ ហើយផ្តល់មតិកែលម្អ ដោយស្នើជម្រើសដែលមានលក្ខណៈក្នុងតំបន់ច្រើនជាង និងមិនសូវពេញនិយមសម្រាប់ភ្ញៀវទេសចរ។

#### ការវិភាគការអនុវត្ត Python

ក្នុងឧទាហរណ៍ Python យើងកំណត់ និងបង្កើតភ្នាក់ងារទាំងពីរជាមុន ដែលនីមួយៗមានការណែនាំជាក់លាក់។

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

បន្ទាប់មក `WorkflowBuilder` ត្រូវបានប្រើដើម្បីបង្កើតក្រាហ្វ។ `front_desk_agent` ចាប់ផ្តើម Workflow ហើយបញ្ជូនចម្លើយរបស់វាទៅកាន់ `reviewer_agent`។ ចម្លើយរបស់អ្នកពិនិត្យគឺជាលទ្ធផលរបស់ Workflow។

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

ចុងក្រោយ Workflow ត្រូវបានប្រតិបត្តិដោយប្រើសំណើដំបូងរបស់អ្នកប្រើ។

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) ការវិភាគការអនុវត្ត

ការអនុវត្ត .NET ប្រើតក្កវិជ្ជាស្រដៀងគ្នាខ្លាំង។ ដំបូង កំណត់ថេរសម្រាប់ឈ្មោះ និងការណែនាំរបស់ភ្នាក់ងារ។

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

ភ្នាក់ងារ .NET ប្រើ Responses client ដែលគាំទ្រដោយម៉ូដែល ហើយចែករំលែកពីគម្រោង Microsoft Foundry។ `WorkflowBuilder` បញ្ជូនអនុសាសន៍របស់ front desk ទៅអ្នកពិនិត្យ។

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

បន្ទាប់មក Workflow ដំណើរការដោយប្រើសាររបស់អ្នកប្រើ ហើយលទ្ធផលត្រូវបានបញ្ជូនត្រឡប់មកជាបន្តបន្ទាប់។

### ករណីទី 2៖ លំហូរការងារតាមលំដាប់ច្រើនជំហាន

លំនាំនេះពង្រីកលំដាប់មូលដ្ឋាន ដោយបន្ថែមភ្នាក់ងារច្រើនទៀត។ វាស័ក្តិសមសម្រាប់ដំណើរការដែលត្រូវការដំណាក់កាលជាច្រើននៃការកែលម្អ ឬបម្លែង។

#### សាវតាសេណារីយ៉ូ

អ្នកប្រើស្នើសុំតម្លៃគ្រឿងសង្ហារឹម ដោយផ្អែកលើការពិពណ៌នា ឬរូបភាពនៃបន្ទប់ទទួលភ្ញៀវ។

1.  **ភ្នាក់ងារលក់**: កំណត់សម្គាល់គ្រឿងសង្ហារឹម និងបង្កើតបញ្ជី។
2.  **ភ្នាក់ងារកំណត់តម្លៃ**: យកបញ្ជីទំនិញ ហើយផ្តល់ការបំបែកតម្លៃលម្អិត រួមមានជម្រើសសន្សំសំចៃ កម្រិតមធ្យម និងថ្នាក់ខ្ពស់។
3.  **ភ្នាក់ងារសម្រង់តម្លៃ**: ទទួលបានបញ្ជីដែលមានតម្លៃ ហើយរៀបចំវាជាឯកសារសម្រង់តម្លៃផ្លូវការក្នុង Markdown។

*ដ្យាក្រាមនៃលំហូរការងារ លក់ -\> តម្លៃ -\> សម្រង់តម្លៃ.*

#### ការវិភាគការអនុវត្ត Python

កំណត់ភ្នាក់ងារបី ដោយភ្នាក់ងារនីមួយៗមានតួនាទីឯកទេស។ Workflow ត្រូវបានបង្កើតដោយប្រើ `add_edge` ដើម្បីបង្កើតខ្សែ៖ `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

ធាតុបញ្ចូលគឺជាការពិពណ៌នាបន្ទប់ជាអត្ថបទ។ ភ្នាក់ងារនីមួយៗបញ្ជូនចម្លើយរបស់ខ្លួនទៅភ្នាក់ងារបន្ទាប់។ ចម្លើយរបស់ភ្នាក់ងារសម្រង់តម្លៃគឺជាលទ្ធផលរបស់ Workflow។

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

#### .NET (C\#) ការវិភាគការអនុវត្ត

ឧទាហរណ៍ .NET ធ្វើតាមកំណែ Python។ ភ្នាក់ងារបី (`salesAgent`, `priceAgent`, `quoteAgent`) ត្រូវបានបង្កើត។ `WorkflowBuilder` ភ្ជាប់ពួកវាតាមលំដាប់។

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

សាររបស់អ្នកប្រើត្រូវបានបង្កើតដោយរួមបញ្ចូលទាំងទិន្នន័យរូបភាព (ជាបៃ) និងសំណើជាអត្ថបទ។ វិធីសាស្ត្រ `InProcessExecution.RunStreamingAsync` ចាប់ផ្ដើម Workflow ហើយលទ្ធផលចុងក្រោយត្រូវបានចាប់យកពីលំហូរទិន្នន័យ។

### ករណីទី 3៖ លំហូរការងារដំណាលគ្នា

លំនាំនេះប្រើនៅពេលអាចអនុវត្តកិច្ចការក្នុងពេលតែមួយ ដើម្បីសន្សំពេលវេលា។ វាពាក់ព័ន្ធនឹងការបំបែកទៅកាន់ភ្នាក់ងារច្រើន និងការបញ្ចូលលទ្ធផលចូលដើម្បីប្រមូលផ្តុំលទ្ធផល។

#### សាវតាសេណារីយ៉ូ

អ្នកប្រើស្នើសុំរៀបចំផែនការធ្វើដំណើរទៅ Seattle។

1.  **អ្នកបញ្ជូនចែកចាយ (ការបំបែកចេញ)**: សំណើរបស់អ្នកប្រើត្រូវបានផ្ញើទៅភ្នាក់ងារពីរក្នុងពេលតែមួយ។
2.  **ភ្នាក់ងារស្រាវជ្រាវ**: ស្រាវជ្រាវកន្លែងទាក់ទាញ អាកាសធាតុ និងចំណុចសំខាន់ៗសម្រាប់ដំណើរកម្សាន្តទៅ Seattle ក្នុងខែធ្នូ។
3.  **ភ្នាក់ងាររៀបចំផែនការ**: បង្កើតកម្មវិធីធ្វើដំណើរលម្អិតពីមួយថ្ងៃទៅមួយថ្ងៃដោយឯករាជ្យ។
4.  **អ្នកប្រមូលផ្តុំលទ្ធផល (ការបញ្ចូលចូល)**: លទ្ធផលពីអ្នកស្រាវជ្រាវ និងអ្នករៀបចំផែនការត្រូវបានប្រមូល ហើយបង្ហាញជាមួយគ្នាជាលទ្ធផលចុងក្រោយ។

*ដ្យាក្រាមនៃលំហូរការងារដំណាលគ្នារបស់អ្នកស្រាវជ្រាវ និងអ្នករៀបចំផែនការ.*

#### ការវិភាគការអនុវត្ត Python

Notebook ប្រើ `InputDispatcher` ដើម្បីផ្ញើសំណើដូចគ្នាទៅភ្នាក់ងារទាំងពីរ។ `WorkflowBuilder` បន្ទាប់មកបំបែកសារនោះទៅកាន់ភ្នាក់ងារទាំងពីរ ហើយកំណត់ពួកវាជាកម្មវិធីប្រតិបត្តិលទ្ធផល៖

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

ភ្នាក់ងារទាំងពីរទទួលបានសំណើដើមដោយឯករាជ្យពីគ្នា។ អ្នករៀបចំផែនការបង្កើតកម្មវិធីធ្វើដំណើរពីសំណើនោះ ហើយមិនអាចប្រើចម្លើយរបស់អ្នកស្រាវជ្រាវក្នុងក្រាហ្វនេះបានទេ។ បញ្ជូនព្រឹត្តិការណ៍លទ្ធផលរបស់ Workflow ជាលំហូរ ដើម្បីដាក់ស្លាកចម្លើយនីមួយៗតាម `event.executor_id`របស់វា។ លំដាប់បញ្ចប់អាចប្រែប្រួល ដូច្នេះកុំកំណត់អត្ថន័យដោយផ្អែកលើទីតាំងចម្លើយ។

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

ប្រសិនបើអ្នករៀបចំផែនការត្រូវប្រើលទ្ធផលស្រាវជ្រាវរបស់អ្នកស្រាវជ្រាវ សូមប្រើគែមតាមលំដាប់ជំនួសការបំបែកចេញ៖

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ក្រាហ្វតាមលំដាប់បញ្ជូនលទ្ធផលរបស់អ្នកស្រាវជ្រាវទៅអ្នករៀបចំផែនការ មុនពេលអ្នករៀបចំផែនការចាប់ផ្តើមដំណើរការ។ សូមមើល [ឧទាហរណ៍លំហូរការងារតាមលំដាប់](#case-2-multi-step-sequential-workflow) សម្រាប់លំនាំនេះ។

#### .NET (C\#) ការវិភាគការអនុវត្ត

ក្នុង .NET លំនាំនេះត្រូវការការកំណត់ច្បាស់លាស់ជាងមុន។ កម្មវិធីប្រតិបត្តិផ្ទាល់ខ្លួន (`ConcurrentStartExecutor` និង `ConcurrentAggregationExecutor`) ត្រូវបានបង្កើតឡើង ដើម្បីគ្រប់គ្រងតក្កវិជ្ជាបំបែកចេញ និងបញ្ចូលចូល។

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

បន្ទាប់មក `WorkflowBuilder` ប្រើ `AddFanOutEdge` និង `AddFanInBarrierEdge` ដើម្បីបង្កើតក្រាហ្វដោយប្រើកម្មវិធីប្រតិបត្តិផ្ទាល់ខ្លួន និងភ្នាក់ងារទាំងនេះ។

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ករណីទី 4៖ លំហូរការងារតាមលក្ខខណ្ឌ

លំហូរការងារតាមលក្ខខណ្ឌបន្ថែមតក្កវិជ្ជាបែងចែកផ្លូវ ដែលអនុញ្ញាតឱ្យប្រព័ន្ធដើរតាមផ្លូវផ្សេងៗ ដោយផ្អែកលើលទ្ធផលកណ្ដាល។

#### សាវតាសេណារីយ៉ូ

Workflow នេះធ្វើស្វ័យប្រវត្តិកម្មការបង្កើត និងផ្សព្វផ្សាយមេរៀនបច្ចេកទេស។

1.  **ភ្នាក់ងារអ្នកផ្សព្វផ្សាយ**: សរសេរពង្រាងមេរៀន ដោយផ្អែកលើគ្រោង និង URL ដែលបានផ្តល់។
2.  **ភ្នាក់ងារពិនិត្យមាតិកា**: ពិនិត្យពង្រាង។ វាពិនិត្យថាចំនួនពាក្យលើសពី 200 ពាក្យឬអត់។
3.  **ការបែងចែកតាមលក្ខខណ្ឌ**:
      * **ប្រសិនបើអនុម័ត (`Yes`)**: Workflow បន្តទៅកាន់ `Publisher-Agent`.
      * **ប្រសិនបើបដិសេធ (`No`)**: Workflow បញ្ឈប់ ហើយបង្ហាញមូលហេតុនៃការបដិសេធ។
4.  **ភ្នាក់ងារផ្សព្វផ្សាយ**: ប្រសិនបើពង្រាងត្រូវបានអនុម័ត ភ្នាក់ងារនេះរក្សាទុកមាតិកាទៅក្នុងឯកសារ Markdown។

#### ការវិភាគការអនុវត្ត Python

ឧទាហរណ៍នេះប្រើអនុគមន៍ផ្ទាល់ខ្លួន `select_targets`ដើម្បីអនុវត្តតក្កវិជ្ជាតាមលក្ខខណ្ឌ។ អនុគមន៍នេះត្រូវបានបញ្ជូនទៅ `add_multi_selection_edge_group` ហើយដឹកនាំ Workflow ដោយផ្អែកលើវាល `review_result` ពីលទ្ធផលរបស់អ្នកពិនិត្យ។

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

កម្មវិធីប្រតិបត្តិផ្ទាល់ខ្លួនដូចជា `to_reviewer_result` ត្រូវបានប្រើដើម្បីញែកលទ្ធផល JSON ពីភ្នាក់ងារ ហើយបម្លែងវាទៅជាវត្ថុដែលមានប្រភេទទិន្នន័យកំណត់ច្បាស់ ដែលអនុគមន៍ជ្រើសរើសអាចពិនិត្យបាន។

#### .NET (C\#) ការវិភាគការអនុវត្ត

ក្នុង .NET អ្នកព្រាងប្រើការតភ្ជាប់ Grounding with Bing Search របស់គម្រោង។ ចម្លើយដែលមានរចនាសម្ព័ន្ធរបស់អ្នកពិនិត្យក្លាយជា `ReviewResult`; លក្ខខណ្ឌគែមដែលមានប្រភេទទិន្នន័យកំណត់ច្បាស់ ជ្រើសរើសអ្នកផ្សព្វផ្សាយ Code Interpreter ឬសេចក្តីជូនដំណឹងស្នើឱ្យកែសម្រួល។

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

មានតែ `Yes` ប៉ុណ្ណោះដែលទៅដល់ `publishExecutor`; `No` ផ្ញើមូលហេតុ និងពង្រាងត្រឡប់ទៅវិញ ដើម្បីកែសម្រួល។ កម្មវិធីប្រតិបត្តិពិនិត្យបដិសេធតម្លៃផ្សេងទៀតទាំងអស់។

## សេចក្តីសន្និដ្ឋាន

Microsoft Agent Framework Workflow ផ្តល់មូលដ្ឋានគ្រឹះរឹងមាំ និងបត់បែនបានសម្រាប់ការរៀបចំប្រព័ន្ធពហុភ្នាក់ងារដ៏ស្មុគស្មាញ។ ដោយប្រើប្រាស់ស្ថាបត្យកម្មផ្អែកលើក្រាហ្វ និងសមាសភាគស្នូលរបស់វា អ្នកអភិវឌ្ឍន៍អាចរចនា និងអនុវត្តលំហូរការងារទំនើបទាំងក្នុង Python និង .NET។ មិនថាកម្មវិធីរបស់អ្នកត្រូវការដំណើរការតាមលំដាប់សាមញ្ញ ការប្រតិបត្តិស្របគ្នា ឬតក្កវិជ្ជាតាមលក្ខខណ្ឌថាមវន្តនោះទេ Framework នេះផ្តល់ឧបករណ៍សម្រាប់បង្កើតដំណោះស្រាយដែលដំណើរការដោយ AI មានអានុភាព អាចពង្រីកបាន និងមានសុវត្ថិភាពផ្នែកប្រភេទទិន្នន័យ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->