# Microsoft Agent Framework Workflow वापरून मल्टी-एजंट ॲप्लिकेशन्स तयार करणे

हे ट्युटोरियल Microsoft Agent Framework वापरून मल्टी-एजंट ॲप्लिकेशन्स समजून घेण्यासाठी आणि तयार करण्यासाठी तुम्हाला मार्गदर्शन करेल. आपण मल्टी-एजंट सिस्टिम्सच्या मुख्य संकल्पना जाणून घेऊ, फ्रेमवर्कच्या Workflow घटकाच्या आर्किटेक्चरचा सखोल अभ्यास करू आणि विविध workflow पॅटर्नसाठी Python आणि .NET मधील व्यावहारिक उदाहरणे पाहू.

### सशर्त workflow साठी Microsoft Foundry पूर्वतयारी

Lesson 8 च्या सशर्त workflow साठी Responses API, structured output आणि नमुन्यातील अंगभूत टूल्सना समर्थन देणारी deployment असलेला Foundry प्रोजेक्ट आवश्यक आहे. तसेच प्रोजेक्टशी जोडलेला सशुल्क **Grounding with Bing Search** संसाधनही आवश्यक आहे. साइन इन केलेल्या ओळखीला प्रोजेक्टवर **Foundry User** भूमिका आणि Bing कनेक्शन वापरण्याची परवानगी असणे आवश्यक आहे. कनेक्शन तयार करण्यासाठी किंवा बदलण्यासाठी **Foundry Project Manager** असलेल्या प्रोजेक्ट प्रशासकाला विचारा. Azure साइन-इन आणि कनेक्शन सेटअपसाठी [Course Setup](../../../00-course-setup/README.md) चे अनुसरण करा.

## 1\. मल्टी-एजंट सिस्टिम्स समजून घेणे

AI Agent ही अशी सिस्टिम आहे जी मानक Large Language Model (LLM) च्या क्षमतांपलीकडे जाते. ती आपल्या वातावरणाचे आकलन करू शकते, निर्णय घेऊ शकते आणि विशिष्ट उद्दिष्टे साध्य करण्यासाठी कृती करू शकते. मल्टी-एजंट सिस्टिममध्ये असे अनेक एजंट एखादी समस्या सोडवण्यासाठी एकत्र काम करतात, जी समस्या एका एजंटला एकट्याने हाताळणे कठीण किंवा अशक्य असते.

### सामान्य ॲप्लिकेशन परिस्थिती

  * **गुंतागुंतीच्या समस्या सोडवणे**: मोठे काम (उदा., संपूर्ण कंपनीसाठी कार्यक्रमाचे नियोजन) विशेष एजंट्सकडून हाताळल्या जाणाऱ्या लहान उपकामांमध्ये विभागणे (उदा., बजेट एजंट, लॉजिस्टिक्स एजंट, मार्केटिंग एजंट).
  * **व्हर्च्युअल असिस्टंट्स**: मुख्य असिस्टंट एजंटकडून वेळापत्रक ठरवणे, संशोधन आणि बुकिंग यांसारखी कामे इतर विशेष एजंट्सकडे सोपवणे.
  * **स्वयंचलित सामग्री निर्मिती**: एका एजंटकडून सामग्रीचा मसुदा तयार केला जातो, दुसरा अचूकता आणि शैलीसाठी त्याचे पुनरावलोकन करतो आणि तिसरा तो प्रकाशित करतो, असा workflow.

### मल्टी-एजंट पॅटर्न्स

मल्टी-एजंट सिस्टिम्सची मांडणी अनेक पॅटर्न्समध्ये करता येते; हे पॅटर्न्स एजंट्स एकमेकांशी कसा संवाद साधतात हे ठरवतात:

  * **क्रमिक**: एजंट्स पूर्वनिश्चित क्रमाने काम करतात, जसे असेंब्ली लाइनमध्ये. एका एजंटचे आउटपुट पुढील एजंटसाठी इनपुट बनते.
  * **समांतर**: एजंट्स एखाद्या कामाच्या वेगवेगळ्या भागांवर एकाच वेळी काम करतात आणि शेवटी त्यांचे निष्कर्ष एकत्र केले जातात.
  * **सशर्त**: एजंटच्या आउटपुटनुसार workflow वेगवेगळे मार्ग अनुसरतो; हे if-then-else विधानासारखे असते.

## 2\. Microsoft Agent Framework Workflow आर्किटेक्चर

Agent Framework ची workflow सिस्टिम हे अनेक एजंट्समधील गुंतागुंतीचे परस्परसंवाद हाताळण्यासाठी तयार केलेले प्रगत ऑर्केस्ट्रेशन इंजिन आहे. हे ग्राफ-आधारित आर्किटेक्चरवर बनवले आहे, जे [Pregel-शैलीचे execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf) वापरते. यात प्रक्रिया "supersteps" नावाच्या समकालिक टप्प्यांमध्ये होते.

### मुख्य घटक

या आर्किटेक्चरचे तीन मुख्य भाग आहेत:

1.  **Executors**: ही मूलभूत प्रक्रिया एकके आहेत. आपल्या उदाहरणांमध्ये, `Agent` हा executor चा एक प्रकार आहे. प्रत्येक executor मध्ये अनेक message handlers असू शकतात; प्राप्त झालेल्या संदेशाच्या प्रकारानुसार ते आपोआप सुरू होतात.
2.  **Edges**: हे executors दरम्यान संदेश कोणत्या मार्गाने जातील हे ठरवतात. Edges मध्ये अटी असू शकतात, ज्यामुळे workflow ग्राफमधून माहितीचे डायनॅमिक रूटिंग करता येते.
3.  **Workflow**: हा घटक संपूर्ण प्रक्रिया ऑर्केस्ट्रेट करतो आणि executors, edges तसेच एकूण execution flow व्यवस्थापित करतो. संदेश योग्य क्रमाने प्रक्रिया होतील याची खात्री करतो आणि निरीक्षणक्षमतेसाठी इव्हेंट्स स्ट्रीम करतो.

*workflow सिस्टिमच्या मुख्य घटकांचे चित्र.*

या रचनेमुळे क्रमिक साखळ्या, समांतर प्रक्रियेसाठी fan-out/fan-in आणि सशर्त प्रवाहांसाठी switch-case लॉजिक यांसारखे मूलभूत पॅटर्न्स वापरून मजबूत आणि विस्तारक्षम ॲप्लिकेशन्स तयार करता येतात.

## 3\. व्यावहारिक उदाहरणे आणि कोडचे विश्लेषण

आता, फ्रेमवर्क वापरून वेगवेगळे workflow पॅटर्न्स कसे कार्यान्वित करायचे ते पाहू. प्रत्येक उदाहरणासाठी Python आणि .NET या दोन्ही भाषांतील कोड पाहू.

### उदाहरण 1: मूलभूत क्रमिक workflow

हा सर्वात सोपा पॅटर्न आहे, ज्यात एका एजंटचे आउटपुट थेट दुसऱ्या एजंटकडे पाठवले जाते. आपल्या परिस्थितीत, हॉटेलमधील `FrontDesk` एजंट प्रवासाची शिफारस करतो आणि नंतर `Concierge` एजंट तिचे पुनरावलोकन करतो.

*मूलभूत FrontDesk -\> Concierge workflow चे चित्र.*

#### परिस्थितीची पार्श्वभूमी

एक प्रवासी पॅरिसमधील ठिकाणाची शिफारस मागतो.

1.  थोडक्यात उत्तर देण्यासाठी तयार केलेला `FrontDesk` एजंट, Louvre Museum ला भेट देण्याची सूचना करतो.
2.  अस्सल अनुभवांना प्राधान्य देणारा `Concierge` एजंट ही सूचना प्राप्त करतो. तो शिफारशीचे पुनरावलोकन करून अभिप्राय देतो आणि अधिक स्थानिक, कमी पर्यटकप्रिय पर्याय सुचवतो.

#### Python अंमलबजावणीचे विश्लेषण

Python उदाहरणात, आपण प्रथम दोन्ही एजंट्सची व्याख्या करून ते तयार करतो; प्रत्येकासाठी विशिष्ट सूचना दिलेल्या असतात.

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

पुढे, ग्राफ तयार करण्यासाठी `WorkflowBuilder` वापरले जाते. `front_desk_agent` हा प्रारंभबिंदू म्हणून सेट केला जातो आणि त्याचे आउटपुट `reviewer_agent` शी जोडण्यासाठी edge तयार केला जातो.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

शेवटी, सुरुवातीच्या वापरकर्ता प्रॉम्प्टसह workflow कार्यान्वित केला जातो.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) अंमलबजावणीचे विश्लेषण

.NET अंमलबजावणीमध्येही जवळपास अशीच लॉजिक वापरली आहे. प्रथम, एजंट्सची नावे आणि सूचनांसाठी constants परिभाषित केले जातात.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET एजंट्स Microsoft Foundry प्रोजेक्टमधील मॉडेल-आधारित Responses क्लायंट सामायिक करतात. `WorkflowBuilder` फ्रंट डेस्कची शिफारस पुनरावलोकनकर्त्याकडे पाठवते.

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

त्यानंतर वापरकर्त्याच्या संदेशासह workflow चालवला जातो आणि परिणाम स्ट्रीम करून परत पाठवले जातात.

### उदाहरण 2: अनेक टप्प्यांचा क्रमिक workflow

या पॅटर्नमध्ये मूलभूत क्रमामध्ये आणखी एजंट्स समाविष्ट केले जातात. अनेक टप्प्यांत सुधारणा किंवा रूपांतरण आवश्यक असलेल्या प्रक्रियांसाठी हा आदर्श आहे.

#### परिस्थितीची पार्श्वभूमी

वापरकर्ता दिवाणखान्याचे छायाचित्र देतो आणि फर्निचरचा कोट मागतो.

1.  **Sales-Agent**: छायाचित्रातील फर्निचरच्या वस्तू ओळखतो आणि त्यांची यादी तयार करतो.
2.  **Price-Agent**: वस्तूंची यादी घेऊन बजेट, मध्यम श्रेणी आणि प्रीमियम पर्यायांसह तपशीलवार किंमत विभागणी देतो.
3.  **Quote-Agent**: किंमतींसह यादी प्राप्त करून ती Markdown मध्ये औपचारिक कोट दस्तऐवजाच्या स्वरूपात मांडतो.

*Sales -\> Price -\> Quote workflow चे चित्र.*

#### Python अंमलबजावणीचे विश्लेषण

प्रत्येकी विशिष्ट भूमिका असलेले तीन एजंट्स परिभाषित केले आहेत. साखळी तयार करण्यासाठी `add_edge` वापरून workflow तयार केला आहे: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

इनपुट हे `ChatMessage` आहे, ज्यात मजकूर आणि प्रतिमेचा URI दोन्ही समाविष्ट आहेत. अंतिम कोट तयार होईपर्यंत प्रत्येक एजंटचे आउटपुट क्रमाने पुढील एजंटकडे पाठवण्याचे काम फ्रेमवर्क करते.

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

#### .NET (C\#) अंमलबजावणीचे विश्लेषण

.NET उदाहरण Python आवृत्तीप्रमाणेच आहे. तीन एजंट्स (`salesAgent`, `priceAgent`, `quoteAgent`) तयार केले आहेत. `WorkflowBuilder` त्यांना क्रमाने जोडते.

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

वापरकर्त्याचा संदेश प्रतिमेचा डेटा (bytes स्वरूपात) आणि मजकूर प्रॉम्प्ट या दोन्हींसह तयार केला जातो. `InProcessExecution.RunStreamingAsync` पद्धत workflow सुरू करते आणि स्ट्रीममधून अंतिम आउटपुट मिळवले जाते.

### उदाहरण 3: समांतर workflow

वेळ वाचवण्यासाठी कामे एकाच वेळी करता येतात तेव्हा हा पॅटर्न वापरला जातो. यात अनेक एजंट्सकडे "fan-out" करून त्यांचे निष्कर्ष एकत्र करण्यासाठी "fan-in" केले जाते.

#### परिस्थितीची पार्श्वभूमी

वापरकर्ता सिएटलच्या सहलीचे नियोजन करण्यास सांगतो.

1.  **Dispatcher (Fan-Out)**: वापरकर्त्याची विनंती एकाच वेळी दोन एजंट्सकडे पाठवली जाते.
2.  **Researcher-Agent**: डिसेंबरमध्ये सिएटलला जाणाऱ्या सहलीसाठी आकर्षणे, हवामान आणि महत्त्वाच्या बाबींचे संशोधन करतो.
3.  **Plan-Agent**: स्वतंत्रपणे दिवसागणिक तपशीलवार प्रवास कार्यक्रम तयार करतो.
4.  **Aggregator (Fan-In)**: संशोधक आणि नियोजक या दोघांचे आउटपुट एकत्र गोळा करून अंतिम परिणाम म्हणून सादर केले जातात.

*समांतर Researcher आणि Planner workflow चे चित्र.*

#### Python अंमलबजावणीचे विश्लेषण

नोटबुक दोन्ही एजंट्सना तीच विनंती पाठवण्यासाठी `InputDispatcher` executor वापरते. `WorkflowBuilder` नंतर तो संदेश दोन्हींकडे पाठवते आणि दोन्ही एजंट्सना आउटपुट executors म्हणून नियुक्त करते:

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

दोन्ही एजंट्सना मूळ विनंती स्वतंत्रपणे मिळते. नियोजक त्या विनंतीवरून प्रवास कार्यक्रम तयार करतो; या ग्राफमध्ये तो संशोधकाचे उत्तर वापरू शकत नाही. प्रत्येक उत्तराला त्याच्या `event.executor_id` ने ओळख देण्यासाठी workflow चे आउटपुट इव्हेंट्स स्ट्रीम करा; पूर्ण होण्याचा क्रम बदलू शकतो, म्हणून उत्तराच्या स्थानावरून अर्थ लावू नका.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

नियोजकाने संशोधकाचे निष्कर्ष वापरणे आवश्यक असल्यास, fan-out ऐवजी क्रमिक edge वापरा:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

क्रमिक ग्राफमध्ये नियोजक सुरू होण्यापूर्वी संशोधकाचे आउटपुट त्याच्याकडे पाठवले जाते. या पॅटर्नसाठी [क्रमिक workflow चे उदाहरण](#case-2-multi-step-sequential-workflow) पहा.

#### .NET (C\#) अंमलबजावणीचे विश्लेषण

.NET मध्ये, या पॅटर्नसाठी अधिक स्पष्ट व्याख्या आवश्यक आहे. fan-out आणि fan-in लॉजिक हाताळण्यासाठी सानुकूल executors (`ConcurrentStartExecutor` आणि `ConcurrentAggregationExecutor`) तयार केले जातात.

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

त्यानंतर `WorkflowBuilder` हे सानुकूल executors आणि एजंट्स वापरून ग्राफ तयार करण्यासाठी `AddFanOutEdge` आणि `AddFanInBarrierEdge` वापरते.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### उदाहरण 4: सशर्त workflow

सशर्त workflows मध्ये शाखा-निवड लॉजिक असते, ज्यामुळे मधल्या टप्प्यांतील परिणामांनुसार सिस्टिमला वेगवेगळे मार्ग घेता येतात.

#### परिस्थितीची पार्श्वभूमी

हा workflow तांत्रिक ट्युटोरियलची निर्मिती आणि प्रकाशन स्वयंचलित करतो.

1.  **Evangelist-Agent**: दिलेल्या आराखड्यावर आणि URLs वर आधारित ट्युटोरियलचा मसुदा लिहितो.
2.  **ContentReviewer-Agent**: मसुद्याचे पुनरावलोकन करतो. शब्दसंख्या 200 शब्दांपेक्षा जास्त आहे का ते तपासतो.
3.  **Conditional Branch**:
      * **मंजूर असल्यास (`Yes`)**: workflow `Publisher-Agent` कडे पुढे जातो.
      * **नाकारल्यास (`No`)**: workflow थांबतो आणि नकाराचे कारण आउटपुट करतो.
4.  **Publisher-Agent**: मसुदा मंजूर झाल्यास, हा एजंट सामग्री Markdown फाइलमध्ये जतन करतो.

#### Python अंमलबजावणीचे विश्लेषण

या उदाहरणात सशर्त लॉजिक कार्यान्वित करण्यासाठी `select_targets` हे सानुकूल फंक्शन वापरले आहे. हे फंक्शन `add_multi_selection_edge_group` कडे पाठवले जाते आणि पुनरावलोकनकर्त्याच्या आउटपुटमधील `review_result` फील्डनुसार workflow निर्देशित करते.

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

`to_reviewer_result` सारखे सानुकूल executors एजंट्सकडून आलेले JSON आउटपुट पार्स करून निवड फंक्शन तपासू शकेल अशा strongly-typed ऑब्जेक्ट्समध्ये रूपांतरित करण्यासाठी वापरले जातात.

#### .NET (C\#) अंमलबजावणीचे विश्लेषण

.NET मध्ये, मसुदा लेखक प्रोजेक्टच्या Grounding with Bing Search कनेक्शनचा वापर करतो. पुनरावलोकनकर्त्याचा structured response `ReviewResult` बनतो; typed edge conditions Code Interpreter publisher किंवा revision notice निवडतात.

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

फक्त `Yes` हे `publishExecutor` पर्यंत पोहोचते; `No` कारण आणि मसुदा दुरुस्तीसाठी परत पाठवते. पुनरावलोकन executor इतर कोणतेही मूल्य नाकारतो.

## निष्कर्ष

Microsoft Agent Framework Workflow गुंतागुंतीच्या मल्टी-एजंट सिस्टिम्सचे ऑर्केस्ट्रेशन करण्यासाठी मजबूत आणि लवचिक पाया पुरवते. त्याच्या ग्राफ-आधारित आर्किटेक्चरचा आणि मुख्य घटकांचा वापर करून, विकासक Python आणि .NET या दोन्हींमध्ये प्रगत workflows तयार आणि कार्यान्वित करू शकतात. तुमच्या ॲप्लिकेशनला साधी क्रमिक प्रक्रिया, समांतर execution किंवा डायनॅमिक सशर्त लॉजिक आवश्यक असो, शक्तिशाली, विस्तारक्षम आणि type-safe AI-आधारित उपाय तयार करण्यासाठी हे फ्रेमवर्क साधने पुरवते.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->