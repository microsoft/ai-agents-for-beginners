# Microsoft Agent Framework Workflow के साथ मल्टी-एजेंट एप्लिकेशन बनाना

यह ट्यूटोरियल आपको Microsoft Agent Framework का उपयोग करके मल्टी-एजेंट एप्लिकेशन समझने और बनाने में मार्गदर्शन देगा। हम मल्टी-एजेंट सिस्टम की मूल अवधारणाओं को जानेंगे, फ़्रेमवर्क के Workflow घटक की संरचना में गहराई से उतरेंगे, और Python तथा .NET में विभिन्न वर्कफ़्लो पैटर्न के व्यावहारिक उदाहरण देखेंगे।

### कंडीशनल वर्कफ़्लो के लिए Microsoft Foundry की पूर्वापेक्षाएँ

पाठ 8 के कंडीशनल वर्कफ़्लो के लिए ऐसे परिनियोजन वाला Foundry प्रोजेक्ट आवश्यक है जो Responses API, संरचित आउटपुट और नमूने के अंतर्निहित टूल का समर्थन करता हो। इसके लिए एक सशुल्क **Bing Search के साथ ग्राउंडिंग** संसाधन भी आवश्यक है, जो प्रोजेक्ट से जुड़ा हो। साइन-इन की गई पहचान को प्रोजेक्ट पर **Foundry User** की भूमिका और Bing कनेक्शन का उपयोग करने की अनुमति चाहिए। कनेक्शन बनाने या बदलने के लिए, प्रोजेक्ट व्यवस्थापक से **Foundry Project Manager** की भूमिका के साथ कहें। Azure में साइन-इन करने और कनेक्शन सेट करने के लिए [पाठ्यक्रम सेटअप](../../../00-course-setup/README.md) देखें।

## 1\. मल्टी-एजेंट सिस्टम को समझना

AI एजेंट एक ऐसी प्रणाली है जो मानक बड़े भाषा मॉडल (LLM)की क्षमताओं से आगे जाती है। यह अपने परिवेश को समझ सकती है, निर्णय ले सकती है और विशिष्ट लक्ष्य हासिल करने के लिए कार्रवाई कर सकती है। मल्टी-एजेंट सिस्टम में ऐसे कई एजेंट किसी समस्या को हल करने के लिए सहयोग करते हैं, जिसे अकेले एक एजेंट के लिए हल करना कठिन या असंभव हो सकता है।

### सामान्य अनुप्रयोग परिदृश्य

  * **जटिल समस्या समाधान**: किसी बड़े कार्य को छोटे उप-कार्यों में बाँटना (जैसे, पूरे कंपनी के कार्यक्रम की योजना बनाना) जिन्हें विशेष एजेंट संभालते हैं (जैसे, बजट एजेंट, लॉजिस्टिक्स एजेंट, मार्केटिंग एजेंट).
  * **वर्चुअल सहायक**: एक मुख्य सहायक एजेंट, शेड्यूलिंग, शोध और बुकिंग जैसे कार्य अन्य विशेष एजेंटों को सौंपता है।
  * **स्वचालित सामग्री निर्माण**: ऐसा वर्कफ़्लो जिसमें एक एजेंट सामग्री का प्रारूप तैयार करता है, दूसरा उसकी सटीकता और लहजे की समीक्षा करता है, और तीसरा उसे प्रकाशित करता है।

### मल्टी-एजेंट पैटर्न

मल्टी-एजेंट सिस्टम को कई पैटर्न में व्यवस्थित किया जा सकता है, जो यह निर्धारित करते हैं कि वे आपस में कैसे संवाद करते हैं:

  * **क्रमिक**: एजेंट पहले से तय क्रम में काम करते हैं, जैसे असेंबली लाइन। एक एजेंट का आउटपुट अगले एजेंट का इनपुट बन जाता है।
  * **समवर्ती**: एजेंट किसी कार्य के अलग-अलग हिस्सों पर समानांतर रूप से काम करते हैं और अंत में उनके परिणाम एकत्र किए जाते हैं।
  * **सशर्त**: वर्कफ़्लो किसी एजेंट के आउटपुट के आधार पर अलग-अलग रास्तों पर आगे बढ़ता है, ठीक if-then-else कथन की तरह।

## 2\. Microsoft Agent Framework Workflow की संरचना

Agent Framework का वर्कफ़्लो सिस्टम एक उन्नत ऑर्केस्ट्रेशन इंजन है, जिसे कई एजेंटों के बीच जटिल अंतःक्रियाओं को प्रबंधित करने के लिए बनाया गया है। इसकी आधारशिला ग्राफ़-आधारित संरचना है, जो एक [Pregel-शैली के निष्पादन मॉडल](https://kowshik.github.io/JPregel/pregel_paper.pdf)का उपयोग करती है, जहाँ प्रोसेसिंग समकालिक चरणों में होती है जिन्हें सुपरस्टेप कहा जाता है।

### मुख्य घटक

इस संरचना के तीन मुख्य भाग हैं:

1.  **एक्ज़ीक्यूटर**: ये मूलभूत प्रोसेसिंग इकाइयाँ हैं। हमारे उदाहरणों में, एक `Agent` एक्ज़ीक्यूटर का एक प्रकार है। प्रत्येक एक्ज़ीक्यूटर में कई संदेश हैंडलर हो सकते हैं, जिन्हें प्राप्त संदेश के प्रकार के आधार पर स्वचालित रूप से लागू किया जाता है।
2.  **एज**: ये एक्ज़ीक्यूटरों के बीच संदेशों के जाने का रास्ता तय करते हैं। एज में शर्तें हो सकती हैं, जिससे वर्कफ़्लो ग्राफ़ के माध्यम से जानकारी को गतिशील रूप से भेजा जा सकता है।
3.  **वर्कफ़्लो**: यह घटक एक्ज़ीक्यूटर, एज और निष्पादन के समग्र प्रवाह को प्रबंधित करके पूरी प्रक्रिया का ऑर्केस्ट्रेशन करता है। यह सुनिश्चित करता है कि संदेश सही क्रम में प्रोसेस हों और दृश्यता के लिए इवेंट स्ट्रीम किए जाएँ।

*वर्कफ़्लो सिस्टम के मुख्य घटकों को दर्शाने वाला आरेख.*

यह संरचना क्रमिक श्रृंखलाओं, फ़ैन-आउट/समानांतर प्रोसेसिंग के लिए फ़ैन-इन और सशर्त प्रवाहों के लिए स्विच-केस लॉजिक जैसे मूलभूत पैटर्न का उपयोग करके मज़बूत और विस्तार योग्य एप्लिकेशन बनाने की सुविधा देती है।

## 3\. व्यावहारिक उदाहरण और कोड विश्लेषण

अब, आइए देखें कि फ़्रेमवर्क का उपयोग करके विभिन्न वर्कफ़्लो पैटर्न कैसे लागू किए जाते हैं। हम हर उदाहरण के लिए Python और .NET, दोनों का कोड देखेंगे।

### उदाहरण 1: बुनियादी क्रमिक वर्कफ़्लो

यह सबसे सरल पैटर्न है, जिसमें एक एजेंट का आउटपुट सीधे दूसरे एजेंट को दिया जाता है। हमारे परिदृश्य में एक होटल का `FrontDesk` एजेंट यात्रा की सिफ़ारिश करता है, जिसकी बाद में एक `Concierge` एजेंट समीक्षा करता है।

*बुनियादी FrontDesk -\> Concierge वर्कफ़्लो का आरेख.*

#### परिदृश्य की पृष्ठभूमि

एक यात्री पेरिस में घूमने की जगह सुझाने के लिए कहता है।

1.  यह `FrontDesk` एजेंट, जिसे संक्षिप्त उत्तर देने के लिए बनाया गया है, Louvre Museum घूमने का सुझाव देता है।
2.  यह `Concierge` एजेंट, जो प्रामाणिक अनुभवों को प्राथमिकता देता है, यह सुझाव प्राप्त करता है। वह सिफ़ारिश की समीक्षा करता है और कम पर्यटक-केंद्रित, अधिक स्थानीय विकल्प सुझाते हुए प्रतिक्रिया देता है।

#### Python कार्यान्वयन का विश्लेषण

Python उदाहरण में, हम पहले दोनों एजेंटों को परिभाषित और बनाते हैं, जिनमें से प्रत्येक के लिए विशिष्ट निर्देश होते हैं।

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

इसके बाद, `WorkflowBuilder` का उपयोग ग्राफ़ बनाने के लिए किया जाता है। `front_desk_agent` वर्कफ़्लो शुरू करता है और उसकी प्रतिक्रिया `reviewer_agent`को भेजता है। समीक्षक की प्रतिक्रिया वर्कफ़्लो का आउटपुट होती है।

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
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

.NET कार्यान्वयन का तर्क काफ़ी हद तक समान है। पहले, एजेंटों के नाम और निर्देशों के लिए कॉन्स्टेंट परिभाषित किए जाते हैं।

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET एजेंट Microsoft Foundry प्रोजेक्ट के मॉडल-आधारित Responses क्लाइंट को साझा करते हैं। `WorkflowBuilder` फ़्रंट डेस्क की सिफ़ारिश को समीक्षक तक भेजता है।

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

इसके बाद उपयोगकर्ता के संदेश के साथ वर्कफ़्लो चलाया जाता है और परिणाम स्ट्रीम करके वापस दिए जाते हैं।

### उदाहरण 2: बहु-चरणीय क्रमिक वर्कफ़्लो

यह पैटर्न बुनियादी क्रम में और एजेंट जोड़ता है। यह उन प्रक्रियाओं के लिए उपयुक्त है जिनमें सुधार या रूपांतरण के कई चरणों की आवश्यकता होती है।

#### परिदृश्य की पृष्ठभूमि

एक उपयोगकर्ता बैठक कक्ष के विवरण या छवि के आधार पर फ़र्नीचर का मूल्य-प्रस्ताव माँगता है।

1.  **Sales-Agent**: फ़र्नीचर की वस्तुओं की पहचान करता है और उनकी सूची बनाता है।
2.  **Price-Agent**: वस्तुओं की सूची लेकर बजट, मध्यम श्रेणी और प्रीमियम विकल्पों सहित विस्तृत मूल्य-विभाजन देता है।
3.  **Quote-Agent**: कीमतों वाली सूची प्राप्त करता है और उसे Markdown में औपचारिक मूल्य-प्रस्ताव दस्तावेज़ के रूप में व्यवस्थित करता है।

*Sales -\> Price -\> Quote वर्कफ़्लो का आरेख.*

#### Python कार्यान्वयन का विश्लेषण

तीन एजेंट परिभाषित किए जाते हैं, जिनमें से प्रत्येक की भूमिका विशेष होती है। वर्कफ़्लो बनाने के लिए `add_edge` का उपयोग करके एक श्रृंखला बनाई जाती है: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

इनपुट कमरे का पाठ्य विवरण है। प्रत्येक एजेंट अपनी प्रतिक्रिया अगले एजेंट को भेजता है। Quote एजेंट की प्रतिक्रिया वर्कफ़्लो का आउटपुट होती है।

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

#### .NET (C\#) कार्यान्वयन का विश्लेषण

.NET उदाहरण, Python संस्करण जैसा ही है। तीन एजेंट (`salesAgent`, `priceAgent`, `quoteAgent`) बनाए जाते हैं। `WorkflowBuilder` उन्हें क्रमिक रूप से जोड़ता है।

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

उपयोगकर्ता का संदेश छवि डेटा (को बाइट्स के रूप में) और पाठ प्रॉम्प्ट, दोनों के साथ बनाया जाता है। `InProcessExecution.RunStreamingAsync` विधि वर्कफ़्लो शुरू करती है और अंतिम आउटपुट स्ट्रीम से लिया जाता है।

### उदाहरण 3: समवर्ती वर्कफ़्लो

इस पैटर्न का उपयोग तब किया जाता है जब समय बचाने के लिए कार्य एक साथ किए जा सकते हैं। इसमें कई एजेंटों को कार्य भेजना यानी फ़ैन-आउट, और परिणामों को एकत्र करना यानी फ़ैन-इन शामिल है।

#### परिदृश्य की पृष्ठभूमि

एक उपयोगकर्ता Seattle की यात्रा की योजना बनाने के लिए कहता है।

1.  **Dispatcher (फ़ैन-आउट)**: उपयोगकर्ता का अनुरोध एक ही समय में दो एजेंटों को भेजा जाता है।
2.  **Researcher-Agent**: December में Seattle यात्रा के लिए आकर्षणों, मौसम और महत्वपूर्ण बातों पर शोध करता है।
3.  **Plan-Agent**: स्वतंत्र रूप से दिन-प्रतिदिन की विस्तृत यात्रा-योजना बनाता है।
4.  **Aggregator (फ़ैन-इन)**: शोधकर्ता और योजनाकार, दोनों के आउटपुट एकत्र करके अंतिम परिणाम के रूप में साथ प्रस्तुत किए जाते हैं।

*समवर्ती Researcher और Planner वर्कफ़्लो का आरेख.*

#### Python कार्यान्वयन का विश्लेषण

नोटबुक एक `InputDispatcher` एक्ज़ीक्यूटर का उपयोग करके दोनों एजेंटों को एक ही अनुरोध भेजती है। `WorkflowBuilder` फिर उस संदेश को दोनों एजेंटों तक फैलाता है और उन्हें आउटपुट एक्ज़ीक्यूटर के रूप में निर्धारित करता है:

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

दोनों एजेंट मूल अनुरोध स्वतंत्र रूप से प्राप्त करते हैं। Planner उस अनुरोध से यात्रा-योजना बनाता है; इस ग्राफ़ में वह Researcher की प्रतिक्रिया का उपयोग नहीं कर सकता। वर्कफ़्लो के आउटपुट इवेंट स्ट्रीम करके प्रत्येक उत्तर को उसके `event.executor_id`के साथ लेबल करें; पूरा होने का क्रम बदल सकता है, इसलिए प्रतिक्रिया की स्थिति के आधार पर अर्थ न निकालें।

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

यदि Planner को Researcher के निष्कर्षों का उपयोग करना हो, तो फ़ैन-आउट के बजाय क्रमिक एज का उपयोग करें:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

क्रमिक ग्राफ़, Planner के चलने से पहले Researcher का आउटपुट उसे भेजता है। इस पैटर्न के लिए [क्रमिक वर्कफ़्लो का उदाहरण](#case-2-multi-step-sequential-workflow) देखें।

#### .NET (C\#) कार्यान्वयन का विश्लेषण

.NET में, इस पैटर्न को अधिक स्पष्ट रूप से परिभाषित करना आवश्यक है। कस्टम एक्ज़ीक्यूटर (`ConcurrentStartExecutor` और `ConcurrentAggregationExecutor`) फ़ैन-आउट तथा फ़ैन-इन लॉजिक को संभालने के लिए बनाए जाते हैं।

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

इसके बाद `WorkflowBuilder` का उपयोग करके `AddFanOutEdge` और `AddFanInBarrierEdge` इन कस्टम एक्ज़ीक्यूटर तथा एजेंटों के साथ ग्राफ़ बनाया जाता है।

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### उदाहरण 4: सशर्त वर्कफ़्लो

सशर्त वर्कफ़्लो शाखित लॉजिक प्रस्तुत करते हैं, जिससे सिस्टम मध्यवर्ती परिणामों के आधार पर अलग-अलग रास्ते अपना सकता है।

#### परिदृश्य की पृष्ठभूमि

यह वर्कफ़्लो तकनीकी ट्यूटोरियल बनाने और प्रकाशित करने की प्रक्रिया को स्वचालित करता है।

1.  **Evangelist-Agent**: दिए गए रूपरेखा और URL के आधार पर ट्यूटोरियल का प्रारूप लिखता है।
2.  **ContentReviewer-Agent**: प्रारूप की समीक्षा करता है। यह जाँचता है कि शब्दों की संख्या 200 से अधिक है या नहीं।
3.  **सशर्त शाखा**:
      * **स्वीकृत होने पर (`Yes`)**: वर्कफ़्लो आगे बढ़कर `Publisher-Agent`.
      * **अस्वीकृत होने पर (`No`)**: वर्कफ़्लो रुक जाता है और अस्वीकृति का कारण आउटपुट करता है।
4.  **Publisher-Agent**: यदि प्रारूप स्वीकृत हो जाता है, तो यह एजेंट सामग्री को Markdown फ़ाइल में सहेजता है।

#### Python कार्यान्वयन का विश्लेषण

यह उदाहरण एक कस्टम फ़ंक्शन, `select_targets`का उपयोग सशर्त लॉजिक लागू करने के लिए करता है। यह फ़ंक्शन `add_multi_selection_edge_group` को दिया जाता है और वर्कफ़्लो को `review_result` फ़ील्ड के आधार पर निर्देशित करता है, जो समीक्षक के आउटपुट से आता है।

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

कस्टम एक्ज़ीक्यूटर, जैसे `to_reviewer_result` का उपयोग एजेंटों के JSON आउटपुट को पार्स करके मज़बूत टाइप वाले ऑब्जेक्ट में बदलने के लिए किया जाता है, जिनकी चयन फ़ंक्शन जाँच कर सकता है।

#### .NET (C\#) कार्यान्वयन का विश्लेषण

.NET में, प्रारूप-लेखक प्रोजेक्ट के Grounding with Bing Search कनेक्शन का उपयोग करता है। समीक्षक की संरचित प्रतिक्रिया `ReviewResult`बन जाती है; टाइप वाली एज शर्तें Code Interpreter प्रकाशक या संशोधन सूचना का चयन करती हैं।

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

केवल `Yes` तक पहुँचता है `publishExecutor`; `No` संशोधन के लिए कारण और प्रारूप वापस भेजता है। समीक्षा एक्ज़ीक्यूटर किसी भी अन्य मान को अस्वीकार करता है।

## निष्कर्ष

Microsoft Agent Framework Workflow जटिल, मल्टी-एजेंट सिस्टम के ऑर्केस्ट्रेशन के लिए एक मज़बूत और लचीला आधार प्रदान करता है। इसकी ग्राफ़-आधारित संरचना और मुख्य घटकों का लाभ उठाकर, डेवलपर Python और .NET, दोनों में परिष्कृत वर्कफ़्लो डिज़ाइन और कार्यान्वित कर सकते हैं। आपके एप्लिकेशन को सरल क्रमिक प्रोसेसिंग, समानांतर निष्पादन या गतिशील सशर्त लॉजिक की आवश्यकता हो—यह फ़्रेमवर्क शक्तिशाली, विस्तार योग्य और टाइप-सुरक्षित AI-संचालित समाधान बनाने के लिए आवश्यक टूल प्रदान करता है।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->