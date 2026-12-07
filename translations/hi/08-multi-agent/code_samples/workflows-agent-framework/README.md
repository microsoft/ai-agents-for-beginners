# Microsoft Agent Framework Workflow के साथ मल्टी-एजेंट एप्लिकेशन बनाना

यह ट्यूटोरियल आपको Microsoft Agent Framework का उपयोग करके मल्टी-एजेंट एप्लिकेशन को समझने और बनाने का तरीका बताएगा। हम मल्टी-एजेंट सिस्टम की मुख्य अवधारणाओं का अन्वेषण करेंगे, फ्रेमवर्क के Workflow घटक की आर्किटेक्चर को विस्तार से समझेंगे, और विभिन्न वर्कफ़्लो पैटर्न के लिए Python और .NET दोनों में व्यावहारिक उदाहरणों पर चर्चा करेंगे।

### कंडीशनल वर्कफ़्लो के लिए Microsoft Foundry की पूर्वापेक्षाएँ

Lesson 8 के कंडीशनल वर्कफ़्लो के लिए ऐसे डिप्लॉयमेंट वाला Foundry प्रोजेक्ट आवश्यक है जो Responses API, संरचित आउटपुट और सैंपल के बिल्ट-इन टूल का समर्थन करता हो। इसके लिए प्रोजेक्ट से कनेक्ट किया गया सशुल्क **Grounding with Bing Search** संसाधन भी आवश्यक है। साइन-इन की गई पहचान के पास प्रोजेक्ट पर **Foundry User** की भूमिका और Bing कनेक्शन का उपयोग करने की अनुमति होनी चाहिए। कनेक्शन बनाने या बदलने के लिए **Foundry Project Manager** की भूमिका वाले प्रोजेक्ट व्यवस्थापक से कहें। Azure में साइन-इन और कनेक्शन सेटअप के लिए [Course Setup](../../../00-course-setup/README.md) का पालन करें।

## 1\. मल्टी-एजेंट सिस्टम को समझना

AI Agent एक ऐसा सिस्टम है जिसकी क्षमताएँ किसी सामान्य Large Language Model (LLM) से आगे जाती हैं। यह अपने परिवेश को समझ सकता है, निर्णय ले सकता है और विशिष्ट लक्ष्य हासिल करने के लिए कार्रवाई कर सकता है। मल्टी-एजेंट सिस्टम में ऐसे कई एजेंट किसी ऐसी समस्या को हल करने के लिए मिलकर काम करते हैं, जिसे अकेले किसी एक एजेंट के लिए संभालना कठिन या असंभव होगा।

### सामान्य एप्लिकेशन परिदृश्य

  * **जटिल समस्या समाधान**: किसी बड़े कार्य (उदाहरण के लिए, कंपनी-व्यापी कार्यक्रम की योजना बनाना) को छोटे उप-कार्यों में बाँटना, जिन्हें विशिष्ट एजेंट संभालते हैं (उदाहरण के लिए, बजट एजेंट, लॉजिस्टिक्स एजेंट, मार्केटिंग एजेंट)।
  * **वर्चुअल असिस्टेंट**: एक मुख्य असिस्टेंट एजेंट, शेड्यूलिंग, शोध और बुकिंग जैसे कार्य अन्य विशिष्ट एजेंटों को सौंपता है।
  * **स्वचालित सामग्री निर्माण**: ऐसा वर्कफ़्लो जिसमें एक एजेंट सामग्री का प्रारूप तैयार करता है, दूसरा उसकी सटीकता और लहजे की समीक्षा करता है, और तीसरा उसे प्रकाशित करता है।

### मल्टी-एजेंट पैटर्न

मल्टी-एजेंट सिस्टम को कई पैटर्न में व्यवस्थित किया जा सकता है, जो यह तय करते हैं कि वे आपस में कैसे काम करते हैं:

  * **क्रमिक**: एजेंट पहले से तय क्रम में काम करते हैं, जैसे असेंबली लाइन। एक एजेंट का आउटपुट अगले एजेंट का इनपुट बन जाता है।
  * **समवर्ती**: एजेंट किसी कार्य के अलग-अलग हिस्सों पर समानांतर रूप से काम करते हैं और अंत में उनके परिणामों को एकत्रित किया जाता है।
  * **कंडीशनल**: वर्कफ़्लो किसी एजेंट के आउटपुट के आधार पर अलग-अलग पथ अपनाता है, ठीक if-then-else कथन की तरह।

## 2\. Microsoft Agent Framework Workflow आर्किटेक्चर

Agent Framework का वर्कफ़्लो सिस्टम एक उन्नत ऑर्केस्ट्रेशन इंजन है, जिसे कई एजेंटों के बीच जटिल इंटरैक्शन प्रबंधित करने के लिए बनाया गया है। यह ग्राफ़-आधारित आर्किटेक्चर पर आधारित है, जो [Pregel-style execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf) का उपयोग करता है, जहाँ प्रोसेसिंग "सुपरस्टेप्स" कहलाने वाले सिंक्रनाइज़ किए गए चरणों में होती है।

### मुख्य घटक

आर्किटेक्चर तीन मुख्य भागों से बना है:

1.  **एक्ज़ीक्यूटर**: ये मूलभूत प्रोसेसिंग इकाइयाँ हैं। हमारे उदाहरणों में, `Agent` एक प्रकार का एक्ज़ीक्यूटर है। प्रत्येक एक्ज़ीक्यूटर में कई संदेश हैंडलर हो सकते हैं, जो प्राप्त संदेश के प्रकार के आधार पर अपने आप सक्रिय होते हैं।
2.  **एज**: ये एक्ज़ीक्यूटरों के बीच संदेशों के मार्ग को परिभाषित करते हैं। एज में शर्तें हो सकती हैं, जिससे वर्कफ़्लो ग्राफ़ में जानकारी को गतिशील रूप से रूट किया जा सकता है।
3.  **वर्कफ़्लो**: यह घटक पूरी प्रक्रिया का ऑर्केस्ट्रेशन करता है और एक्ज़ीक्यूटरों, एजों तथा निष्पादन के समग्र प्रवाह को प्रबंधित करता है। यह सुनिश्चित करता है कि संदेशों को सही क्रम में प्रोसेस किया जाए और निगरानी के लिए इवेंट स्ट्रीम किए जाएँ।

*वर्कफ़्लो सिस्टम के मुख्य घटकों को दर्शाने वाला आरेख।*

यह संरचना क्रमिक चेन, समानांतर प्रोसेसिंग के लिए fan-out/fan-in और कंडीशनल प्रवाह के लिए switch-case लॉजिक जैसे मूलभूत पैटर्न का उपयोग करके मज़बूत और स्केलेबल एप्लिकेशन बनाने की सुविधा देती है।

## 3\. व्यावहारिक उदाहरण और कोड विश्लेषण

अब, आइए देखें कि फ्रेमवर्क का उपयोग करके अलग-अलग वर्कफ़्लो पैटर्न कैसे लागू किए जाते हैं। हम हर उदाहरण के लिए Python और .NET दोनों के कोड देखेंगे।

### उदाहरण 1: बुनियादी क्रमिक वर्कफ़्लो

यह सबसे सरल पैटर्न है, जिसमें एक एजेंट का आउटपुट सीधे दूसरे एजेंट को दिया जाता है। हमारे परिदृश्य में, होटल का `FrontDesk` एजेंट यात्रा की सिफ़ारिश करता है, जिसकी समीक्षा फिर `Concierge` एजेंट करता है।

*बुनियादी FrontDesk -\> Concierge वर्कफ़्लो का आरेख।*

#### परिदृश्य की पृष्ठभूमि

एक यात्री पेरिस में घूमने की जगह सुझाने के लिए कहता है।

1.  `FrontDesk` एजेंट, जिसे संक्षिप्त जवाब देने के लिए बनाया गया है, Louvre Museum जाने का सुझाव देता है।
2.  `Concierge` एजेंट, जो प्रामाणिक अनुभवों को प्राथमिकता देता है, इस सुझाव को प्राप्त करता है। वह सिफ़ारिश की समीक्षा करता है और प्रतिक्रिया देते हुए, किसी अधिक स्थानीय और कम पर्यटक-केंद्रित विकल्प का सुझाव देता है।

#### Python कार्यान्वयन का विश्लेषण

Python उदाहरण में, हम पहले दोनों एजेंटों को परिभाषित और निर्मित करते हैं, और हर एक को विशिष्ट निर्देश देते हैं।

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

इसके बाद, ग्राफ़ बनाने के लिए `WorkflowBuilder` का उपयोग किया जाता है। `front_desk_agent` को शुरुआती बिंदु के रूप में सेट किया जाता है और उसके आउटपुट को `reviewer_agent` से जोड़ने के लिए एक एज बनाया जाता है।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

अंत में, शुरुआती उपयोगकर्ता प्रॉम्प्ट के साथ वर्कफ़्लो निष्पादित किया जाता है।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) कार्यान्वयन का विश्लेषण

.NET कार्यान्वयन का लॉजिक भी बहुत मिलता-जुलता है। पहले, एजेंटों के नाम और निर्देशों के लिए कॉन्स्टेंट परिभाषित किए जाते हैं।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET एजेंट Microsoft Foundry प्रोजेक्ट का मॉडल-आधारित Responses क्लाइंट साझा करते हैं। `WorkflowBuilder` फ्रंट डेस्क की सिफ़ारिश को समीक्षक तक पहुँचाता है।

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

इसके बाद, उपयोगकर्ता के संदेश के साथ वर्कफ़्लो चलाया जाता है और परिणाम स्ट्रीम करके वापस भेजे जाते हैं।

### उदाहरण 2: बहु-चरणीय क्रमिक वर्कफ़्लो

यह पैटर्न बुनियादी क्रम में और एजेंट जोड़ता है। यह उन प्रक्रियाओं के लिए आदर्श है जिनमें परिष्करण या रूपांतरण के कई चरणों की आवश्यकता होती है।

#### परिदृश्य की पृष्ठभूमि

एक उपयोगकर्ता लिविंग रूम की तस्वीर देता है और फ़र्नीचर का कोटेशन माँगता है।

1.  **Sales-Agent**: तस्वीर में फ़र्नीचर की चीज़ों की पहचान करता है और उनकी सूची बनाता है।
2.  **Price-Agent**: चीज़ों की सूची लेकर, बजट, मध्यम और प्रीमियम विकल्पों सहित विस्तृत मूल्य-विवरण देता है।
3.  **Quote-Agent**: मूल्य वाली सूची प्राप्त करके उसे Markdown में औपचारिक कोटेशन दस्तावेज़ के रूप में व्यवस्थित करता है।

*Sales -\> Price -\> Quote वर्कफ़्लो का आरेख।*

#### Python कार्यान्वयन का विश्लेषण

तीन एजेंट परिभाषित किए गए हैं और हर एक की भूमिका विशिष्ट है। चेन बनाने के लिए `add_edge` का उपयोग करके वर्कफ़्लो बनाया जाता है: `sales_agent` -\> `price_agent` -\> `quote_agent`।

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

इनपुट एक `ChatMessage` है, जिसमें टेक्स्ट और इमेज URI दोनों शामिल हैं। फ्रेमवर्क हर एजेंट का आउटपुट क्रम में अगले एजेंट को देता है, जब तक अंतिम कोटेशन तैयार न हो जाए।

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

#### .NET (C\#) कार्यान्वयन का विश्लेषण

.NET उदाहरण Python संस्करण जैसा ही है। तीन एजेंट (`salesAgent`, `priceAgent`, `quoteAgent`) बनाए जाते हैं। `WorkflowBuilder` उन्हें क्रमिक रूप से जोड़ता है।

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

उपयोगकर्ता का संदेश इमेज डेटा (बाइट्स के रूप में) और टेक्स्ट प्रॉम्प्ट, दोनों के साथ बनाया जाता है। `InProcessExecution.RunStreamingAsync` विधि वर्कफ़्लो शुरू करती है और स्ट्रीम से अंतिम आउटपुट प्राप्त किया जाता है।

### उदाहरण 3: समवर्ती वर्कफ़्लो

इस पैटर्न का उपयोग तब किया जाता है जब समय बचाने के लिए कार्य एक साथ किए जा सकते हों। इसमें कई एजेंटों तक "fan-out" और परिणामों को एकत्रित करने के लिए "fan-in" शामिल है।

#### परिदृश्य की पृष्ठभूमि

एक उपयोगकर्ता सिएटल की यात्रा की योजना बनाने के लिए कहता है।

1.  **डिस्पैचर (Fan-Out)**: उपयोगकर्ता का अनुरोध एक ही समय पर दो एजेंटों को भेजा जाता है।
2.  **Researcher-Agent**: दिसंबर में सिएटल यात्रा के आकर्षणों, मौसम और प्रमुख बातों पर शोध करता है।
3.  **Plan-Agent**: स्वतंत्र रूप से दिन-प्रतिदिन की विस्तृत यात्रा-योजना बनाता है।
4.  **एग्रीगेटर (Fan-In)**: रिसर्चर और प्लानर, दोनों के आउटपुट एकत्रित करके अंतिम परिणाम के रूप में साथ प्रस्तुत किए जाते हैं।

*समवर्ती Researcher और Planner वर्कफ़्लो का आरेख।*

#### Python कार्यान्वयन का विश्लेषण

नोटबुक एक `InputDispatcher` एक्ज़ीक्यूटर का उपयोग करके दोनों एजेंटों को एक ही अनुरोध भेजती है। `WorkflowBuilder` फिर उस संदेश को कई एजेंटों तक भेजता है और दोनों एजेंटों को आउटपुट एक्ज़ीक्यूटर के रूप में निर्धारित करता है:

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

दोनों एजेंट मूल अनुरोध स्वतंत्र रूप से प्राप्त करते हैं। प्लानर उस अनुरोध से यात्रा-योजना बनाता है; इस ग्राफ़ में वह रिसर्चर के जवाब का उपयोग नहीं कर सकता। हर उत्तर को उसके `event.executor_id` से जोड़ने के लिए वर्कफ़्लो के आउटपुट इवेंट स्ट्रीम करें; पूरा होने का क्रम अलग-अलग हो सकता है, इसलिए जवाब की स्थिति के आधार पर उसका अर्थ न निकालें।

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

अगर प्लानर को रिसर्चर के निष्कर्षों का उपयोग करना आवश्यक हो, तो fan-out की जगह क्रमिक एज का उपयोग करें:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

क्रमिक ग्राफ़ में, प्लानर के चलने से पहले रिसर्चर का आउटपुट प्लानर को दिया जाता है। इस पैटर्न के लिए [क्रमिक वर्कफ़्लो का उदाहरण](#case-2-multi-step-sequential-workflow) देखें।

#### .NET (C\#) कार्यान्वयन का विश्लेषण

.NET में इस पैटर्न के लिए अधिक स्पष्ट परिभाषा की आवश्यकता होती है। fan-out और fan-in लॉजिक संभालने के लिए कस्टम एक्ज़ीक्यूटर (`ConcurrentStartExecutor` और `ConcurrentAggregationExecutor`) बनाए जाते हैं।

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

इसके बाद `WorkflowBuilder` इन कस्टम एक्ज़ीक्यूटर और एजेंटों के साथ ग्राफ़ बनाने के लिए `AddFanOutEdge` और `AddFanInBarrierEdge` का उपयोग करता है।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### उदाहरण 4: कंडीशनल वर्कफ़्लो

कंडीशनल वर्कफ़्लो में शाखा-निर्धारण लॉजिक शामिल होता है, जिससे सिस्टम मध्यवर्ती परिणामों के आधार पर अलग-अलग पथ अपना सकता है।

#### परिदृश्य की पृष्ठभूमि

यह वर्कफ़्लो किसी तकनीकी ट्यूटोरियल को बनाने और प्रकाशित करने की प्रक्रिया को स्वचालित करता है।

1.  **Evangelist-Agent**: दिए गए आउटलाइन और URL के आधार पर ट्यूटोरियल का प्रारूप लिखता है।
2.  **ContentReviewer-Agent**: प्रारूप की समीक्षा करता है। यह जाँचता है कि शब्दों की संख्या 200 से अधिक है या नहीं।
3.  **कंडीशनल शाखा**:
      * **अगर स्वीकृत (`Yes`)**: वर्कफ़्लो `Publisher-Agent` तक आगे बढ़ता है।
      * **अगर अस्वीकृत (`No`)**: वर्कफ़्लो रुक जाता है और अस्वीकृति का कारण आउटपुट करता है।
4.  **Publisher-Agent**: प्रारूप स्वीकृत होने पर यह एजेंट सामग्री को Markdown फ़ाइल में सहेजता है।

#### Python कार्यान्वयन का विश्लेषण

यह उदाहरण कंडीशनल लॉजिक लागू करने के लिए `select_targets` नामक कस्टम फ़ंक्शन का उपयोग करता है। यह फ़ंक्शन `add_multi_selection_edge_group` को दिया जाता है और समीक्षक के आउटपुट के `review_result` फ़ील्ड के आधार पर वर्कफ़्लो को निर्देशित करता है।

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

`to_reviewer_result` जैसे कस्टम एक्ज़ीक्यूटर का उपयोग एजेंटों के JSON आउटपुट को पार्स करके उन्हें मज़बूत प्रकार वाले ऑब्जेक्ट में बदलने के लिए किया जाता है, जिनकी जाँच चयन फ़ंक्शन कर सकता है।

#### .NET (C\#) कार्यान्वयन का विश्लेषण

.NET में ड्राफ्टर प्रोजेक्ट के Grounding with Bing Search कनेक्शन का उपयोग करता है। समीक्षक का संरचित जवाब `ReviewResult` बन जाता है; टाइप किए गए एज कंडीशन Code Interpreter पब्लिशर या संशोधन सूचना का चयन करते हैं।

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

केवल `Yes` ही `publishExecutor` तक पहुँचता है; `No` संशोधन के लिए कारण और प्रारूप वापस भेजता है। समीक्षा एक्ज़ीक्यूटर किसी भी अन्य मान को अस्वीकार कर देता है।

## निष्कर्ष

Microsoft Agent Framework Workflow जटिल, मल्टी-एजेंट सिस्टम के ऑर्केस्ट्रेशन के लिए एक मज़बूत और लचीला आधार प्रदान करता है। इसकी ग्राफ़-आधारित आर्किटेक्चर और मुख्य घटकों का लाभ उठाकर, डेवलपर Python और .NET दोनों में परिष्कृत वर्कफ़्लो डिज़ाइन और लागू कर सकते हैं। आपके एप्लिकेशन को सरल क्रमिक प्रोसेसिंग, समानांतर निष्पादन या गतिशील कंडीशनल लॉजिक की आवश्यकता हो, यह फ्रेमवर्क शक्तिशाली, स्केलेबल और टाइप-सुरक्षित AI-संचालित समाधान बनाने के लिए टूल प्रदान करता है।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->