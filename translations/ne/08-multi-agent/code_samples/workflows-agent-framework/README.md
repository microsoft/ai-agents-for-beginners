# Microsoft Agent Framework Workflow प्रयोग गरेर बहु-एजेन्ट अनुप्रयोगहरू निर्माण

यो ट्युटोरियलले Microsoft Agent Framework प्रयोग गरेर बहु-एजेन्ट अनुप्रयोगहरू बुझ्न र निर्माण गर्न मार्गदर्शन गर्नेछ। हामी बहु-एजेन्ट प्रणालीका मूल अवधारणाहरू अन्वेषण गर्नेछौँ, फ्रेमवर्कको Workflow कम्पोनेन्टको संरचनाबारे जान्नेछौँ, र विभिन्न workflow ढाँचाका व्यावहारिक उदाहरणहरू Python र .NET दुवैमा हेर्नेछौँ।

### ससर्त workflow का लागि Microsoft Foundry का पूर्वआवश्यकताहरू

Lesson 8 को ससर्त workflow का लागि Responses API, संरचित आउटपुट र नमुनामा समावेश गरिएका उपकरणहरू समर्थन गर्ने deployment भएको Foundry project आवश्यक छ। यसका साथै, यसलाई भुक्तानी गरिएको **Bing Search सँग Grounding** स्रोत पनि project मा जडान गरिएको हुनुपर्छ। साइन इन गरिएको पहिचानसँग project मा **Foundry User** भूमिका र Bing कनेक्सन प्रयोग गर्ने अनुमति हुनुपर्छ। कनेक्सन सिर्जना गर्न वा परिवर्तन गर्न **Foundry Project Manager** भएका project प्रशासकलाई अनुरोध गर्नुहोस्। Azure मा साइन इन गर्न र कनेक्सन सेटअप गर्न [पाठ्यक्रम सेटअप](../../../00-course-setup/README.md) अनुसरण गर्नुहोस्।

## 1\. बहु-एजेन्ट प्रणालीहरू बुझ्ने

AI Agent भनेको मानक Large Language Model को क्षमताभन्दा बढी काम गर्न सक्ने प्रणाली हो (LLM)। यसले आफ्नो वातावरण बुझ्न, निर्णय गर्न र निश्चित लक्ष्य हासिल गर्न कार्य गर्न सक्छ। बहु-एजेन्ट प्रणालीमा धेरै एजेन्टहरू मिलेर यस्तो समस्या समाधान गर्छन् जुन एक्लो एजेन्टका लागि समाधान गर्न कठिन वा असम्भव हुन सक्छ।

### सामान्य अनुप्रयोग परिदृश्यहरू

  * **जटिल समस्या समाधान**: ठूलो कार्यलाई (जस्तै, कम्पनीव्यापी कार्यक्रमको योजना बनाउने) विशेषज्ञ एजेन्टहरूले सम्हाल्ने साना उपकार्यहरूमा विभाजन गर्ने (जस्तै, बजेट एजेन्ट, व्यवस्थापन एजेन्ट, मार्केटिङ एजेन्ट).
  * **भर्चुअल सहायकहरू**: मुख्य सहायक एजेन्टले समयतालिका बनाउने, अनुसन्धान गर्ने र बुकिङ गर्ने जस्ता काम अन्य विशेषज्ञ एजेन्टहरूलाई सुम्पन्छ।
  * **स्वचालित सामग्री सिर्जना**: एउटा एजेन्टले सामग्रीको मस्यौदा तयार गर्छ, अर्कोले त्यसको शुद्धता र शैली समीक्षा गर्छ, र तेस्रोले प्रकाशित गर्छ।

### बहु-एजेन्ट ढाँचाहरू

बहु-एजेन्ट प्रणालीहरूलाई विभिन्न ढाँचामा व्यवस्थित गर्न सकिन्छ, जसले तिनीहरूबीचको अन्तरक्रिया निर्धारण गर्छ:

  * **क्रमिक**: एजेन्टहरूले उत्पादन लाइनजस्तै पूर्वनिर्धारित क्रममा काम गर्छन्। एउटा एजेन्टको आउटपुट अर्को एजेन्टको इनपुट बन्छ।
  * **समवर्ती**: एजेन्टहरूले कार्यका विभिन्न भागमा समानान्तर रूपमा काम गर्छन् र अन्त्यमा तिनका नतिजाहरू एकत्रित गरिन्छन्।
  * **ससर्त**: एजेन्टको आउटपुटका आधारमा workflow ले फरक बाटो पछ्याउँछ, जुन if-then-else कथनजस्तै हो।

## 2\. Microsoft Agent Framework Workflow को संरचना

Agent Framework को workflow प्रणाली धेरै एजेन्टहरूबीचका जटिल अन्तरक्रियाहरू व्यवस्थापन गर्न बनाइएको उन्नत orchestration इन्जिन हो। यो [Pregel-शैलीको कार्यान्वयन मोडेल](https://kowshik.github.io/JPregel/pregel_paper.pdf)प्रयोग गर्ने ग्राफमा आधारित संरचनामा निर्मित छ, जहाँ प्रशोधन “superstep” भनिने समक्रमित चरणहरूमा हुन्छ।

### मुख्य कम्पोनेन्टहरू

यस संरचनामा तीन मुख्य भाग छन्:

1.  **एक्जिक्युटरहरू**: यी आधारभूत प्रशोधन एकाइहरू हुन्। हाम्रा उदाहरणहरूमा, `Agent` एक प्रकारको एक्जिक्युटर हो। प्रत्येक एक्जिक्युटरमा धेरै सन्देश ह्यान्डलर हुन सक्छन्, जुन प्राप्त सन्देशको प्रकारका आधारमा स्वचालित रूपमा आह्वान हुन्छन्।
2.  **एजहरू**: यिनले एक्जिक्युटरहरूबीच सन्देश जाने बाटो निर्धारण गर्छन्। एजहरूमा सर्तहरू राख्न सकिन्छ, जसले workflow ग्राफभित्र जानकारीलाई गतिशील रूपमा निर्देशित गर्न अनुमति दिन्छ।
3.  **Workflow**: यो कम्पोनेन्टले एक्जिक्युटर, एज र समग्र कार्यान्वयन प्रवाह व्यवस्थापन गर्दै सम्पूर्ण प्रक्रियाको orchestration गर्छ। यसले सन्देशहरू सही क्रममा प्रशोधन भएको सुनिश्चित गर्छ र अवलोकनयोग्यताका लागि घटनाहरू प्रवाह गर्छ।

*workflow प्रणालीका मुख्य कम्पोनेन्टहरू देखाउने चित्र.*

यो संरचनाले क्रमिक शृङ्खला, fan-out/समानान्तर प्रशोधनका लागि fan-in, र ससर्त प्रवाहका लागि switch-case logic जस्ता आधारभूत ढाँचाहरू प्रयोग गरेर बलियो र विस्तारयोग्य अनुप्रयोगहरू निर्माण गर्न अनुमति दिन्छ।

## 3\. व्यावहारिक उदाहरणहरू र कोड विश्लेषण

अब फ्रेमवर्क प्रयोग गरेर विभिन्न workflow ढाँचाहरू कसरी कार्यान्वयन गर्ने भनेर हेरौँ। प्रत्येक उदाहरणका लागि Python र .NET दुवैको कोड हेर्नेछौँ।

### उदाहरण १: आधारभूत क्रमिक Workflow

यो सबैभन्दा सरल ढाँचा हो, जहाँ एउटा एजेन्टको आउटपुट सीधै अर्को एजेन्टलाई दिइन्छ। हाम्रो परिदृश्यमा एउटा होटल `FrontDesk` एजेन्टले यात्रा सिफारिस गर्छ, त्यसपछि त्यसको समीक्षा अर्को `Concierge` एजेन्टले गर्छ।

*आधारभूत FrontDesk -\> Concierge workflow को चित्र.*

#### परिदृश्यको पृष्ठभूमि

एक यात्रुले पेरिसका लागि सिफारिस माग्छ।

1.  संक्षिप्त जवाफ दिन बनाइएको `FrontDesk` एजेन्टले Louvre Museum घुम्न सुझाव दिन्छ।
2.  प्रामाणिक अनुभवलाई प्राथमिकता दिने `Concierge` एजेन्टले यो सुझाव पाउँछ। यसले सिफारिसको समीक्षा गरी बढी स्थानीय र कम पर्यटकमुखी विकल्प सुझाउँदै प्रतिक्रिया दिन्छ।

#### Python कार्यान्वयनको विश्लेषण

Python उदाहरणमा, हामी पहिले दुई एजेन्ट परिभाषित गरी सिर्जना गर्छौँ, र प्रत्येकलाई निश्चित निर्देशन दिन्छौँ।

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

त्यसपछि `WorkflowBuilder` ग्राफ निर्माण गर्न प्रयोग गरिन्छ। `front_desk_agent` ले workflow सुरु गरी यसको प्रतिक्रिया `reviewer_agent`मा पठाउँछ। समीक्षकको प्रतिक्रिया नै workflow को आउटपुट हुन्छ।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

अन्त्यमा, प्रारम्भिक प्रयोगकर्ता प्रम्प्टसहित workflow कार्यान्वयन गरिन्छ।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) कार्यान्वयनको विश्लेषण

.NET कार्यान्वयनको तर्क पनि निकै मिल्दोजुल्दो छ। पहिले एजेन्टका नाम र निर्देशनहरूका लागि स्थिर मानहरू परिभाषित गरिन्छ।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET एजेन्टहरूले Microsoft Foundry project बाट साझा model-backed Responses client प्रयोग गर्छन्। `WorkflowBuilder` ले फ्रन्ट डेस्कको सिफारिस समीक्षककहाँ पठाउँछ।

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

त्यसपछि प्रयोगकर्ताको सन्देशसहित workflow चलाइन्छ र नतिजाहरू stream गरेर फर्काइन्छ।

### उदाहरण २: बहु-चरणीय क्रमिक Workflow

यो ढाँचाले थप एजेन्टहरू समावेश गरेर आधारभूत क्रमलाई विस्तार गर्छ। धेरै चरणमा परिष्करण वा रूपान्तरण आवश्यक पर्ने प्रक्रियाका लागि यो उपयुक्त छ।

#### परिदृश्यको पृष्ठभूमि

एक प्रयोगकर्ताले बैठक कोठाको विवरण वा तस्बिरका आधारमा फर्निचरको मूल्य प्रस्ताव माग्छ।

1.  **Sales-Agent**: फर्निचरका सामानहरू पहिचान गरी सूची बनाउँछ।
2.  **Price-Agent**: सामानहरूको सूची लिएर बजेट, मध्यम मूल्य र प्रिमियम विकल्पसहित विस्तृत मूल्य विवरण दिन्छ।
3.  **Quote-Agent**: मूल्यसहितको सूची लिएर Markdown मा औपचारिक मूल्य प्रस्ताव कागजातको स्वरूप दिन्छ।

*Sales -\> Price -\> Quote workflow को चित्र.*

#### Python कार्यान्वयनको विश्लेषण

तीन एजेन्ट परिभाषित गरिएका छन्, र प्रत्येकको विशेष भूमिका छ। शृङ्खला बनाउन workflow निर्माण गर्दा `add_edge` प्रयोग गरिन्छ: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

इनपुट कोठाको पाठ्य विवरण हो। प्रत्येक एजेन्टले आफ्नो प्रतिक्रिया अर्को एजेन्टलाई दिन्छ। Quote एजेन्टको प्रतिक्रिया workflow को आउटपुट हुन्छ।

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

#### .NET (C\#) कार्यान्वयनको विश्लेषण

.NET उदाहरण Python संस्करणसँग मेल खान्छ। तीन एजेन्ट (`salesAgent`, `priceAgent`, `quoteAgent`) सिर्जना गरिन्छ। `WorkflowBuilder` ले तिनीहरूलाई क्रमशः जोड्छ।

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

प्रयोगकर्ताको सन्देश तस्बिरको डेटा (बाइटका रूपमा) र पाठ प्रम्प्ट दुवै समावेश गरेर बनाइन्छ। `InProcessExecution.RunStreamingAsync` विधिले workflow सुरु गर्छ र अन्तिम आउटपुट stream बाट लिइन्छ।

### उदाहरण ३: समवर्ती Workflow

समय बचाउन कार्यहरू एकैसाथ गर्न सकिने अवस्थामा यो ढाँचा प्रयोग गरिन्छ। यसमा धेरै एजेन्टतर्फ “fan-out” गरेर नतिजाहरू एकत्रित गर्न “fan-in” गरिन्छ।

#### परिदृश्यको पृष्ठभूमि

एक प्रयोगकर्ताले सियाटलको यात्राको योजना बनाउन अनुरोध गर्छ।

1.  **डिस्प्याचर (Fan-Out)**: प्रयोगकर्ताको अनुरोध एकै समयमा दुई एजेन्टलाई पठाइन्छ।
2.  **Researcher-Agent**: डिसेम्बरमा सियाटल यात्राका लागि आकर्षण, मौसम र ध्यान दिनुपर्ने मुख्य कुराहरूको अनुसन्धान गर्छ।
3.  **Plan-Agent**: स्वतन्त्र रूपमा दिनैपिच्छेको विस्तृत यात्रा कार्यक्रम बनाउँछ।
4.  **एग्रिगेटर (Fan-In)**: अनुसन्धानकर्ता र योजनाकार दुवैका आउटपुट सङ्कलन गरी अन्तिम नतिजाका रूपमा सँगै प्रस्तुत गरिन्छ।

*समवर्ती Researcher र Planner workflow को चित्र.*

#### Python कार्यान्वयनको विश्लेषण

नोटबुकले एउटा `InputDispatcher` एक्जिक्युटर प्रयोग गरेर एउटै अनुरोध दुवै एजेन्टलाई पठाउँछ। `WorkflowBuilder` त्यसपछि यसले त्यो सन्देश दुवैतर्फ पठाउँछ र दुवै एजेन्टलाई आउटपुट एक्जिक्युटरका रूपमा तोक्छ:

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

दुवै एजेन्टले मूल अनुरोध स्वतन्त्र रूपमा पाउँछन्। योजनाकारले त्यही अनुरोधबाट यात्रा कार्यक्रम बनाउँछ; यस ग्राफमा यसले अनुसन्धानकर्ताको प्रतिक्रिया प्रयोग गर्न सक्दैन। प्रत्येक उत्तरलाई त्यसको `event.executor_id`लेबल दिन workflow का आउटपुट घटनाहरू stream गर्नुहोस्; पूरा हुने क्रम फरक हुन सक्छ, त्यसैले प्रतिक्रियाको स्थानका आधारमा अर्थ नलगाउनुहोस्।

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

योजनाकारले अनुसन्धानकर्ताका निष्कर्ष प्रयोग गर्नुपर्ने भए fan-out को सट्टा क्रमिक एज प्रयोग गर्नुहोस्:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

क्रमिक ग्राफले योजनाकार चल्नुअघि अनुसन्धानकर्ताको आउटपुट योजनाकारलाई पठाउँछ। यस ढाँचाका लागि [क्रमिक workflow को उदाहरण](#case-2-multi-step-sequential-workflow) हेर्नुहोस्।

#### .NET (C\#) कार्यान्वयनको विश्लेषण

.NET मा यस ढाँचाका लागि अझ स्पष्ट परिभाषा आवश्यक हुन्छ। fan-out र fan-in को तर्क सम्हाल्न अनुकूलित एक्जिक्युटरहरू (`ConcurrentStartExecutor` र `ConcurrentAggregationExecutor`) सिर्जना गरिन्छन्।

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

त्यसपछि `WorkflowBuilder` प्रयोग गरेर `AddFanOutEdge` र `AddFanInBarrierEdge` ले यी अनुकूलित एक्जिक्युटर र एजेन्टहरू भएको ग्राफ निर्माण गर्छ।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### उदाहरण ४: ससर्त Workflow

ससर्त workflow मा शाखा तर्क समावेश हुन्छ, जसले मध्यवर्ती नतिजाका आधारमा प्रणालीलाई फरक बाटो लिन अनुमति दिन्छ।

#### परिदृश्यको पृष्ठभूमि

यो workflow ले प्राविधिक ट्युटोरियल सिर्जना र प्रकाशन गर्ने प्रक्रिया स्वचालित बनाउँछ।

1.  **Evangelist-Agent**: दिइएको रूपरेखा र URL का आधारमा ट्युटोरियलको मस्यौदा लेख्छ।
2.  **ContentReviewer-Agent**: मस्यौदाको समीक्षा गर्छ। यसले शब्द सङ्ख्या २०० शब्दभन्दा बढी छ कि छैन जाँच्छ।
3.  **ससर्त शाखा**:
      * **स्वीकृत भएमा (`Yes`)**: workflow अघि बढेर `Publisher-Agent`.
      * **अस्वीकृत भएमा (`No`)**: workflow रोकिन्छ र अस्वीकृतिको कारण आउटपुट गर्छ।
4.  **Publisher-Agent**: मस्यौदा स्वीकृत भएमा, यो एजेन्टले सामग्रीलाई Markdown फाइलमा सुरक्षित गर्छ।

#### Python कार्यान्वयनको विश्लेषण

यस उदाहरणले अनुकूलित प्रकार्य `select_targets`प्रयोग गरेर ससर्त तर्क कार्यान्वयन गर्छ। यो प्रकार्य `add_multi_selection_edge_group` लाई दिइन्छ र समीक्षकको आउटपुटको `review_result` फिल्डका आधारमा workflow निर्देशित गर्छ।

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

जस्ता अनुकूलित एक्जिक्युटरहरू `to_reviewer_result` एजेन्टहरूबाट आएको JSON आउटपुट विश्लेषण गरी छनोट प्रकार्यले जाँच्न सक्ने बलियो प्रकार भएका वस्तुहरूमा रूपान्तरण गर्न प्रयोग गरिन्छ।

#### .NET (C\#) कार्यान्वयनको विश्लेषण

.NET मा मस्यौदाकारले project को Grounding with Bing Search कनेक्सन प्रयोग गर्छ। समीक्षकको संरचित प्रतिक्रियालाई `ReviewResult`मा रूपान्तरण गरिन्छ; प्रकारयुक्त एज सर्तहरूले Code Interpreter प्रकाशक वा संशोधन सूचना छान्छन्।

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

केवल `Yes` मा पुग्छ `publishExecutor`; `No` ले कारण र मस्यौदा संशोधनका लागि फिर्ता पठाउँछ। समीक्षा एक्जिक्युटरले अन्य कुनै पनि मान अस्वीकार गर्छ।

## निष्कर्ष

Microsoft Agent Framework Workflow ले जटिल बहु-एजेन्ट प्रणालीहरूको orchestration गर्न बलियो र लचिलो आधार प्रदान गर्छ। यसको ग्राफमा आधारित संरचना र मुख्य कम्पोनेन्टहरूको उपयोग गरेर विकासकर्ताहरूले Python र .NET दुवैमा परिष्कृत workflow डिजाइन र कार्यान्वयन गर्न सक्छन्। तपाईंको अनुप्रयोगलाई सरल क्रमिक प्रशोधन, समानान्तर कार्यान्वयन वा गतिशील ससर्त तर्क जे आवश्यक भए पनि, यो फ्रेमवर्कले शक्तिशाली, विस्तारयोग्य र प्रकार-सुरक्षित AI-सञ्चालित समाधानहरू निर्माण गर्ने उपकरणहरू उपलब्ध गराउँछ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->