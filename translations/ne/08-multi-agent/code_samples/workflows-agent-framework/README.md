# Microsoft Agent Framework Workflow प्रयोग गरेर बहु-एजेन्ट अनुप्रयोगहरू निर्माण गर्ने

यो ट्युटोरियलले Microsoft Agent Framework प्रयोग गरेर बहु-एजेन्ट अनुप्रयोगहरू बुझ्न र निर्माण गर्न मार्गदर्शन गर्नेछ। हामी बहु-एजेन्ट प्रणालीका मुख्य अवधारणाहरू अन्वेषण गर्नेछौँ, फ्रेमवर्कको Workflow कम्पोनेन्टको संरचनामा गहिरिएर जानेछौँ, र विभिन्न कार्यप्रवाह ढाँचाका लागि Python र .NET दुवैमा व्यावहारिक उदाहरणहरू हेर्नेछौँ।

### ससर्त कार्यप्रवाहका लागि Microsoft Foundry का पूर्वावश्यकताहरू

पाठ 8 को ससर्त कार्यप्रवाहका लागि Responses API, संरचित आउटपुट र नमुनामा निर्मित उपकरणहरूलाई समर्थन गर्ने डिप्लोयमेन्टसहितको Foundry परियोजना आवश्यक पर्छ। परियोजनासँग जोडिएको सशुल्क **Grounding with Bing Search** स्रोत पनि आवश्यक छ। साइन इन गरिएको पहिचानसँग परियोजनामा **Foundry User** भूमिका र Bing जडान प्रयोग गर्ने अनुमति हुनुपर्छ। जडान सिर्जना गर्न वा परिवर्तन गर्न **Foundry Project Manager** भएका परियोजना प्रशासकलाई अनुरोध गर्नुहोस्। Azure मा साइन इन गर्ने र जडान सेटअप गर्ने तरिकाका लागि [Course Setup](../../../00-course-setup/README.md) पालना गर्नुहोस्।

## 1\. बहु-एजेन्ट प्रणालीहरू बुझ्ने

AI Agent भनेको मानक Large Language Model (LLM) को क्षमताभन्दा पर जाने प्रणाली हो। यसले आफ्नो वातावरणलाई बुझ्न, निर्णय लिन र निश्चित लक्ष्यहरू प्राप्त गर्न कार्य गर्न सक्छ। बहु-एजेन्ट प्रणालीमा यस्ता धेरै एजेन्टहरू मिलेर त्यस्तो समस्या समाधान गर्छन्, जुन एउटै एजेन्टले एक्लै समाधान गर्न कठिन वा असम्भव हुन्छ।

### सामान्य अनुप्रयोग परिदृश्यहरू

  * **जटिल समस्या समाधान**: ठूलो कार्यलाई (जस्तै, कम्पनीभरि हुने कार्यक्रमको योजना बनाउने) साना उपकार्यहरूमा विभाजन गर्ने, जसलाई विशेषज्ञ एजेन्टहरूले सम्हाल्छन् (जस्तै, बजेट एजेन्ट, रसद एजेन्ट, मार्केटिङ एजेन्ट)।
  * **भर्चुअल सहायकहरू**: मुख्य सहायक एजेन्टले तालिका मिलाउने, अनुसन्धान गर्ने र बुकिङ गर्ने जस्ता कार्यहरू अन्य विशेषज्ञ एजेन्टहरूलाई सुम्पन्छ।
  * **स्वचालित सामग्री सिर्जना**: एउटा एजेन्टले सामग्रीको मस्यौदा तयार गर्छ, अर्कोले त्यसको शुद्धता र शैली जाँच्छ, र तेस्रोले त्यसलाई प्रकाशित गर्छ।

### बहु-एजेन्ट ढाँचाहरू

बहु-एजेन्ट प्रणालीहरूलाई उनीहरूबीचको अन्तरक्रिया निर्धारण गर्ने विभिन्न ढाँचाहरूमा व्यवस्थित गर्न सकिन्छ:

  * **क्रमिक**: एजेन्टहरूले एसेम्बली लाइनजस्तै पहिल्यै निर्धारण गरिएको क्रमअनुसार काम गर्छन्। एउटा एजेन्टको आउटपुट अर्कोको इनपुट बन्छ।
  * **समवर्ती**: एजेन्टहरूले कार्यका विभिन्न भागमा समानान्तर रूपमा काम गर्छन्, र अन्त्यमा तिनका नतिजाहरू एकत्रित गरिन्छन्।
  * **ससर्त**: कार्यप्रवाह एजेन्टको आउटपुटका आधारमा फरक बाटो लिन्छ, जुन if-then-else कथनजस्तै हुन्छ।

## 2\. Microsoft Agent Framework Workflow को संरचना

Agent Framework को कार्यप्रवाह प्रणाली धेरै एजेन्टहरूबीचका जटिल अन्तरक्रियाहरू व्यवस्थापन गर्न डिजाइन गरिएको उन्नत समन्वय इन्जिन हो। यो ग्राफमा आधारित संरचनामा निर्मित छ, जसले [Pregel-शैलीको कार्यान्वयन मोडेल](https://kowshik.github.io/JPregel/pregel_paper.pdf) प्रयोग गर्छ। यसमा प्रशोधन "सुपरस्टेपहरू" भनिने समक्रमित चरणहरूमा हुन्छ।

### मुख्य कम्पोनेन्टहरू

संरचनामा तीनवटा मुख्य भाग हुन्छन्:

1.  **एक्जिक्युटरहरू**: यी आधारभूत प्रशोधन एकाइहरू हुन्। हाम्रा उदाहरणहरूमा, `Agent` एक प्रकारको एक्जिक्युटर हो। प्रत्येक एक्जिक्युटरमा धेरै सन्देश ह्यान्डलरहरू हुन सक्छन्, जुन प्राप्त सन्देशको प्रकारका आधारमा स्वतः आह्वान गरिन्छन्।
2.  **एजहरू**: यी एक्जिक्युटरहरूबीच सन्देशहरू जाने बाटो परिभाषित गर्छन्। एजहरूमा सर्तहरू हुन सक्छन्, जसले कार्यप्रवाह ग्राफमार्फत जानकारीलाई गतिशील रूपमा मार्गनिर्देशन गर्न दिन्छ।
3.  **कार्यप्रवाह**: यो कम्पोनेन्टले एक्जिक्युटरहरू, एजहरू र समग्र कार्यान्वयन प्रवाह व्यवस्थापन गर्दै पूरै प्रक्रियाको समन्वय गर्छ। यसले सन्देशहरू सही क्रममा प्रशोधन भएको सुनिश्चित गर्छ र अवलोकनयोग्यताका लागि घटनाहरू स्ट्रिम गर्छ।

*कार्यप्रवाह प्रणालीका मुख्य कम्पोनेन्टहरू देखाउने रेखाचित्र।*

यो संरचनाले क्रमिक शृङ्खला, समानान्तर प्रशोधनका लागि फ्यान-आउट/फ्यान-इन, र ससर्त प्रवाहका लागि switch-case तर्कजस्ता आधारभूत ढाँचाहरू प्रयोग गरेर बलियो र विस्तारयोग्य अनुप्रयोगहरू निर्माण गर्न मद्दत गर्छ।

## 3\. व्यावहारिक उदाहरणहरू र कोड विश्लेषण

अब, फ्रेमवर्क प्रयोग गरेर विभिन्न कार्यप्रवाह ढाँचाहरू कसरी कार्यान्वयन गर्ने भनेर हेरौँ। प्रत्येक उदाहरणका लागि Python र .NET दुवैको कोड हेर्नेछौँ।

### उदाहरण 1: आधारभूत क्रमिक कार्यप्रवाह

यो सबैभन्दा सरल ढाँचा हो, जहाँ एउटा एजेन्टको आउटपुट सीधै अर्को एजेन्टलाई दिइन्छ। हाम्रो परिदृश्यमा, होटलको `FrontDesk` एजेन्टले यात्रासम्बन्धी सिफारिस गर्छ, जसलाई त्यसपछि `Concierge` एजेन्टले समीक्षा गर्छ।

*आधारभूत FrontDesk -\> Concierge कार्यप्रवाहको रेखाचित्र।*

#### परिदृश्यको पृष्ठभूमि

एक यात्रीले पेरिसका लागि सिफारिस माग्छ।

1.  संक्षिप्त उत्तर दिन बनाइएको `FrontDesk` एजेन्टले लुभ्र सङ्ग्रहालय घुम्न जान सुझाव दिन्छ।
2.  वास्तविक अनुभवलाई प्राथमिकता दिने `Concierge` एजेन्टले यो सुझाव प्राप्त गर्छ। उसले सिफारिसको समीक्षा गरी प्रतिक्रिया दिन्छ र स्थानीय तथा कम पर्यटकमुखी विकल्प सुझाउँछ।

#### Python कार्यान्वयनको विश्लेषण

Python उदाहरणमा, हामी पहिले दुई एजेन्टहरू परिभाषित र सिर्जना गर्छौँ, र प्रत्येकलाई विशेष निर्देशन दिन्छौँ।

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

त्यसपछि, ग्राफ निर्माण गर्न `WorkflowBuilder` प्रयोग गरिन्छ। `front_desk_agent` लाई सुरुआती बिन्दुका रूपमा सेट गरिन्छ, र यसको आउटपुटलाई `reviewer_agent` सँग जोड्न एउटा एज सिर्जना गरिन्छ।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

अन्त्यमा, प्रारम्भिक प्रयोगकर्ता प्रम्प्टसहित कार्यप्रवाह चलाइन्छ।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) कार्यान्वयनको विश्लेषण

.NET कार्यान्वयनले निकै मिल्दोजुल्दो तर्क अपनाउँछ। पहिले, एजेन्टका नाम र निर्देशनका लागि स्थिराङ्कहरू परिभाषित गरिन्छन्।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET एजेन्टहरूले Microsoft Foundry परियोजनाबाट प्राप्त एउटै मोडेल-आधारित Responses क्लाइन्ट साझा गर्छन्। `WorkflowBuilder` ले फ्रन्ट डेस्कको सिफारिस समीक्षककहाँ पठाउँछ।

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

त्यसपछि प्रयोगकर्ताको सन्देशसहित कार्यप्रवाह चलाइन्छ र नतिजाहरू स्ट्रिममार्फत फर्काइन्छन्।

### उदाहरण 2: बहु-चरणीय क्रमिक कार्यप्रवाह

यो ढाँचाले आधारभूत क्रमलाई विस्तार गरेर थप एजेन्टहरू समावेश गर्छ। धेरै चरणको परिष्करण वा रूपान्तरण आवश्यक पर्ने प्रक्रियाहरूका लागि यो उपयुक्त छ।

#### परिदृश्यको पृष्ठभूमि

एक प्रयोगकर्ताले बैठक कोठाको तस्बिर दिन्छ र फर्निचरको मूल्य प्रस्ताव माग्छ।

1.  **बिक्री-एजेन्ट**: तस्बिरमा भएका फर्निचरका सामानहरू पहिचान गर्छ र सूची बनाउँछ।
2.  **मूल्य-एजेन्ट**: सामानहरूको सूची लिएर बजेट, मध्यम मूल्य र प्रिमियम विकल्पसहित विस्तृत मूल्य विवरण दिन्छ।
3.  **मूल्यप्रस्ताव-एजेन्ट**: मूल्य तोकिएको सूची प्राप्त गरी त्यसलाई Markdown मा औपचारिक मूल्य प्रस्ताव दस्तावेजका रूपमा ढाल्छ।

*Sales -\> Price -\> Quote कार्यप्रवाहको रेखाचित्र।*

#### Python कार्यान्वयनको विश्लेषण

विशेषज्ञ भूमिका भएको तीनवटा एजेन्ट परिभाषित गरिन्छन्। शृङ्खला बनाउन `add_edge` प्रयोग गरेर कार्यप्रवाह निर्माण गरिन्छ: `sales_agent` -\> `price_agent` -\> `quote_agent`।

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

इनपुट एउटा `ChatMessage` हो, जसमा पाठ र तस्बिरको URI दुवै हुन्छन्। अन्तिम मूल्य प्रस्ताव नबन्दासम्म फ्रेमवर्कले प्रत्येक एजेन्टको आउटपुट क्रमको अर्को एजेन्टलाई दिन्छ।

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

#### .NET (C\#) कार्यान्वयनको विश्लेषण

.NET उदाहरण Python संस्करणसँग मेल खान्छ। तीनवटा एजेन्ट (`salesAgent`, `priceAgent`, `quoteAgent`) सिर्जना गरिन्छन्। `WorkflowBuilder` ले तिनीहरूलाई क्रमिक रूपमा जोड्छ।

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

प्रयोगकर्ताको सन्देश तस्बिरको डेटा (बाइटका रूपमा) र पाठ प्रम्प्ट दुवै प्रयोग गरेर तयार गरिन्छ। `InProcessExecution.RunStreamingAsync` मेथडले कार्यप्रवाह सुरु गर्छ, र अन्तिम आउटपुट स्ट्रिमबाट सङ्कलन गरिन्छ।

### उदाहरण 3: समवर्ती कार्यप्रवाह

समय बचाउन कार्यहरू एकैसाथ गर्न सकिने अवस्थामा यो ढाँचा प्रयोग गरिन्छ। यसमा धेरै एजेन्टहरूतर्फ "फ्यान-आउट" गरी नतिजाहरू एकत्रित गर्न "फ्यान-इन" गरिन्छ।

#### परिदृश्यको पृष्ठभूमि

एक प्रयोगकर्ताले सिएटल यात्राको योजना बनाउन अनुरोध गर्छ।

1.  **डिस्प्याचर (फ्यान-आउट)**: प्रयोगकर्ताको अनुरोध एकै समयमा दुई एजेन्टलाई पठाइन्छ।
2.  **अनुसन्धानकर्ता-एजेन्ट**: डिसेम्बरमा सिएटल यात्राका लागि आकर्षण, मौसम र महत्त्वपूर्ण कुराहरूबारे अनुसन्धान गर्छ।
3.  **योजना-एजेन्ट**: स्वतन्त्र रूपमा दिनअनुसारको विस्तृत यात्रा कार्यक्रम बनाउँछ।
4.  **एग्रिगेटर (फ्यान-इन)**: अनुसन्धानकर्ता र योजनाकार दुवैका आउटपुटहरू सङ्कलन गरी अन्तिम नतिजाका रूपमा सँगै प्रस्तुत गरिन्छन्।

*समवर्ती Researcher र Planner कार्यप्रवाहको रेखाचित्र।*

#### Python कार्यान्वयनको विश्लेषण

नोटबुकले एउटै अनुरोध दुवै एजेन्टलाई पठाउन `InputDispatcher` एक्जिक्युटर प्रयोग गर्छ। त्यसपछि `WorkflowBuilder` ले सन्देशलाई फ्यान-आउट गर्छ र दुवै एजेन्टलाई आउटपुट एक्जिक्युटरका रूपमा तोक्छ:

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

दुवै एजेन्टले मूल अनुरोध स्वतन्त्र रूपमा प्राप्त गर्छन्। योजनाकारले त्यही अनुरोधका आधारमा यात्रा कार्यक्रम बनाउँछ; यो ग्राफमा उसले अनुसन्धानकर्ताको प्रतिक्रिया प्रयोग गर्न सक्दैन। प्रत्येक उत्तरलाई त्यसको `event.executor_id` ले चिनाउन कार्यप्रवाहका आउटपुट घटनाहरू स्ट्रिम गर्नुहोस्। पूरा हुने क्रम फरक हुन सक्ने भएकाले प्रतिक्रियाको स्थानका आधारमा अर्थ नलगाउनुहोस्।

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

योजनाकारले अनुसन्धानकर्ताका निष्कर्ष प्रयोग गर्नुपर्ने भए, फ्यान-आउटको सट्टा क्रमिक एज प्रयोग गर्नुहोस्:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

क्रमिक ग्राफले योजनाकार चल्नुअघि अनुसन्धानकर्ताको आउटपुट योजनाकारलाई पठाउँछ। यो ढाँचाका लागि [क्रमिक कार्यप्रवाहको उदाहरण](#case-2-multi-step-sequential-workflow) हेर्नुहोस्।

#### .NET (C\#) कार्यान्वयनको विश्लेषण

.NET मा यस ढाँचाका लागि अझ स्पष्ट परिभाषा आवश्यक पर्छ। फ्यान-आउट र फ्यान-इन तर्क सम्हाल्न आफूअनुकूल एक्जिक्युटरहरू (`ConcurrentStartExecutor` र `ConcurrentAggregationExecutor`) सिर्जना गरिन्छन्।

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

त्यसपछि `WorkflowBuilder` ले यी आफूअनुकूल एक्जिक्युटर र एजेन्टहरूबाट ग्राफ निर्माण गर्न `AddFanOutEdge` र `AddFanInBarrierEdge` प्रयोग गर्छ।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### उदाहरण 4: ससर्त कार्यप्रवाह

ससर्त कार्यप्रवाहले शाखा तर्क प्रस्तुत गर्छ, जसले मध्यवर्ती नतिजाका आधारमा प्रणालीलाई फरक बाटो लिन अनुमति दिन्छ।

#### परिदृश्यको पृष्ठभूमि

यो कार्यप्रवाहले प्राविधिक ट्युटोरियल सिर्जना र प्रकाशन गर्ने काम स्वचालित बनाउँछ।

1.  **प्रचारक-एजेन्ट**: दिइएको रूपरेखा र URL का आधारमा ट्युटोरियलको मस्यौदा लेख्छ।
2.  **सामग्री-समीक्षक-एजेन्ट**: मस्यौदाको समीक्षा गर्छ। उसले शब्द सङ्ख्या 200 शब्दभन्दा बढी छ कि छैन जाँच्छ।
3.  **ससर्त शाखा**:
      * **स्वीकृत भए (`Yes`)**: कार्यप्रवाह `Publisher-Agent` तर्फ अघि बढ्छ।
      * **अस्वीकृत भए (`No`)**: कार्यप्रवाह रोकिन्छ र अस्वीकृतिको कारण आउटपुट गर्छ।
4.  **प्रकाशक-एजेन्ट**: मस्यौदा स्वीकृत भएमा, यो एजेन्टले सामग्रीलाई Markdown फाइलमा सुरक्षित गर्छ।

#### Python कार्यान्वयनको विश्लेषण

यो उदाहरणले ससर्त तर्क कार्यान्वयन गर्न आफूअनुकूल प्रकार्य `select_targets` प्रयोग गर्छ। यो प्रकार्य `add_multi_selection_edge_group` लाई दिइन्छ र समीक्षकको आउटपुटबाट प्राप्त `review_result` फिल्डका आधारमा कार्यप्रवाहलाई मार्गनिर्देशन गर्छ।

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

`to_reviewer_result` जस्ता आफूअनुकूल एक्जिक्युटरहरू एजेन्टहरूबाट प्राप्त JSON आउटपुट पार्स गर्न र छनोट प्रकार्यले जाँच्न सक्ने कडा प्रकार निर्धारण गरिएका वस्तुमा रूपान्तरण गर्न प्रयोग गरिन्छन्।

#### .NET (C\#) कार्यान्वयनको विश्लेषण

.NET मा, मस्यौदाकारले परियोजनाको Grounding with Bing Search जडान प्रयोग गर्छ। समीक्षकको संरचित प्रतिक्रियालाई `ReviewResult` बनाइन्छ; प्रकार-निर्धारित एज सर्तहरूले Code Interpreter प्रकाशक वा संशोधन सूचना चयन गर्छन्।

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

`Yes` मात्र `publishExecutor` सम्म पुग्छ; `No` ले कारण र मस्यौदा संशोधनका लागि फिर्ता पठाउँछ। समीक्षा एक्जिक्युटरले अन्य कुनै पनि मान अस्वीकार गर्छ।

## निष्कर्ष

Microsoft Agent Framework Workflow ले जटिल बहु-एजेन्ट प्रणालीहरूको समन्वय गर्न बलियो र लचिलो आधार प्रदान गर्छ। यसको ग्राफमा आधारित संरचना र मुख्य कम्पोनेन्टहरूको उपयोग गरेर विकासकर्ताहरूले Python र .NET दुवैमा परिष्कृत कार्यप्रवाहहरू डिजाइन र कार्यान्वयन गर्न सक्छन्। तपाईंको अनुप्रयोगलाई सरल क्रमिक प्रशोधन, समानान्तर कार्यान्वयन वा गतिशील ससर्त तर्क जे आवश्यक भए पनि, यो फ्रेमवर्कले शक्तिशाली, विस्तारयोग्य र प्रकार-सुरक्षित AI-आधारित समाधानहरू निर्माण गर्न आवश्यक उपकरणहरू उपलब्ध गराउँछ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->