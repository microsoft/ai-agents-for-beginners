# Microsoft Agent Framework Workflow वापरून मल्टी-एजंट अनुप्रयोग तयार करणे

या ट्युटोरियलमध्ये Microsoft Agent Framework वापरून मल्टी-एजंट अनुप्रयोग समजून घेण्यास आणि तयार करण्यास मार्गदर्शन केले जाईल. आपण मल्टी-एजंट प्रणालींच्या मूलभूत संकल्पना जाणून घेऊ, फ्रेमवर्कच्या Workflow घटकाच्या आर्किटेक्चरचा सखोल अभ्यास करू आणि वेगवेगळ्या workflow पद्धतींसाठी Python आणि .NET मधील व्यावहारिक उदाहरणे पाहू.

### कंडिशनल workflow साठी Microsoft Foundry च्या पूर्वअटी

Lesson 8 च्या कंडिशनल workflow साठी Responses API, structured output आणि नमुन्यातील अंगभूत साधनांना समर्थन देणारी deployment असलेला Foundry प्रोजेक्ट आवश्यक आहे. यासाठी सशुल्क **Bing Search द्वारे Grounding** प्रोजेक्टशी जोडलेला resource देखील आवश्यक आहे. साइन इन केलेल्या ओळखीला प्रोजेक्टवर **Foundry User** भूमिका आणि Bing कनेक्शन वापरण्याची परवानगी आवश्यक आहे. प्रोजेक्ट प्रशासकाला **Foundry Project Manager** कनेक्शन तयार करण्यास किंवा बदलण्यास सांगा. Azure मध्ये साइन इन आणि कनेक्शन सेटअपसाठी [कोर्स सेटअप](../../../00-course-setup/README.md) पाहा.

## 1\. मल्टी-एजंट प्रणाली समजून घेणे

AI Agent ही अशी प्रणाली आहे जी सामान्य Large Language Model च्या क्षमतांपलीकडे जाते (LLM). ती आपल्या पर्यावरणाचे आकलन करू शकते, निर्णय घेऊ शकते आणि विशिष्ट उद्दिष्टे साध्य करण्यासाठी कृती करू शकते. मल्टी-एजंट प्रणालीमध्ये अनेक एजंट एकत्र काम करून अशी समस्या सोडवतात जी एकट्या एजंटसाठी हाताळणे कठीण किंवा अशक्य असेल.

### सामान्य अनुप्रयोग परिस्थिती

  * **जटिल समस्या सोडवणे**: मोठे कार्य लहान उपकार्यांमध्ये विभागणे (उदा., कंपनीव्यापी कार्यक्रमाचे नियोजन) आणि ती उपकार्ये विशेषीकृत एजंटकडून हाताळणे (उदा., बजेट एजंट, लॉजिस्टिक्स एजंट, मार्केटिंग एजंट).
  * **आभासी सहाय्यक**: मुख्य सहाय्यक एजंट वेळापत्रक ठरवणे, संशोधन आणि बुकिंग यांसारखी कामे इतर विशेषीकृत एजंटना सोपवतो.
  * **स्वयंचलित सामग्री निर्मिती**: एका एजंटकडून सामग्रीचा मसुदा तयार केला जातो, दुसरा अचूकता आणि शैली तपासतो आणि तिसरा ती प्रकाशित करतो असा workflow.

### मल्टी-एजंट पद्धती

मल्टी-एजंट प्रणालींची रचना विविध पद्धतींनी करता येते; या पद्धती त्यांच्यातील परस्परसंवाद ठरवतात:

  * **क्रमिक**: एजंट पूर्वनिश्चित क्रमाने काम करतात, जणू असेंब्ली लाइन. एका एजंटचे आउटपुट पुढच्या एजंटचे इनपुट बनते.
  * **समांतर**: एजंट कार्याच्या वेगवेगळ्या भागांवर समांतर काम करतात आणि शेवटी त्यांचे परिणाम एकत्र केले जातात.
  * **कंडिशनल**: एजंटच्या आउटपुटनुसार workflow वेगवेगळे मार्ग अनुसरतो; हे if-then-else विधानासारखे असते.

## 2\. Microsoft Agent Framework Workflow आर्किटेक्चर

Agent Framework ची workflow प्रणाली हे एक प्रगत orchestration इंजिन आहे, जे अनेक एजंटमधील जटिल परस्परसंवाद व्यवस्थापित करण्यासाठी तयार केले आहे. ही प्रणाली ग्राफ-आधारित आर्किटेक्चरवर बांधलेली आहे आणि त्यात [Pregel-शैलीतील अंमलबजावणी मॉडेल](https://kowshik.github.io/JPregel/pregel_paper.pdf)वापरले जाते; यामध्ये प्रक्रिया "superstep" नावाच्या समक्रमित टप्प्यांमध्ये होते.

### मुख्य घटक

या आर्किटेक्चरमध्ये तीन मुख्य भाग आहेत:

1.  **Executors**: ही मूलभूत प्रक्रिया एकके आहेत. आमच्या उदाहरणांमध्ये, एक `Agent` हा executor चा एक प्रकार आहे. प्रत्येक executor मध्ये अनेक message handler असू शकतात; मिळालेल्या संदेशाच्या प्रकारानुसार ते आपोआप चालवले जातात.
2.  **Edges**: हे executor मधील संदेशांचा मार्ग ठरवतात. Edges मध्ये अटी असू शकतात, ज्यामुळे workflow ग्राफमधून माहितीचे गतिशील रूटिंग करता येते.
3.  **Workflow**: हा घटक executors, edges आणि एकूण अंमलबजावणीचा प्रवाह व्यवस्थापित करून संपूर्ण प्रक्रिया orchestrate करतो. संदेश योग्य क्रमाने प्रक्रिया केले जातील याची खात्री करतो आणि निरीक्षणासाठी इव्हेंट्स स्ट्रीम करतो.

*workflow प्रणालीच्या मुख्य घटकांचे चित्र.*

या रचनेमुळे क्रमिक साखळ्या, fan-out/समांतर प्रक्रियेसाठी fan-in आणि कंडिशनल प्रवाहांसाठी switch-case लॉजिक यांसारख्या मूलभूत पद्धती वापरून मजबूत आणि विस्तारक्षम अनुप्रयोग तयार करता येतात.

## 3\. व्यावहारिक उदाहरणे आणि कोडचे विश्लेषण

आता, फ्रेमवर्क वापरून वेगवेगळ्या workflow पद्धती कशा राबवायच्या ते पाहू. प्रत्येक उदाहरणासाठी Python आणि .NET मधील कोड पाहू.

### प्रकरण 1: मूलभूत क्रमिक workflow

ही सर्वात सोपी पद्धत आहे; यात एका एजंटचे आउटपुट थेट दुसऱ्या एजंटकडे दिले जाते. आमच्या उदाहरणात एक हॉटेल `FrontDesk` एजंट प्रवासाची शिफारस करतो आणि त्यानंतर तिचे पुनरावलोकन एका `Concierge` एजंटकडून केले जाते.

*मूलभूत FrontDesk -\> Concierge workflow चे चित्र.*

#### परिस्थितीची पार्श्वभूमी

प्रवासी पॅरिसमध्ये फिरण्यासाठी एखाद्या ठिकाणाची शिफारस मागतो.

1.  हा `FrontDesk` एजंट थोडक्यात उत्तर देण्यासाठी तयार केलेला आहे आणि Louvre Museum ला भेट देण्याची सूचना करतो.
2.  हा `Concierge` एजंट अस्सल अनुभवांना प्राधान्य देतो आणि ही सूचना स्वीकारतो. तो शिफारशीचे पुनरावलोकन करून अधिक स्थानिक आणि कमी पर्यटकप्रिय पर्याय सुचवतो.

#### Python अंमलबजावणीचे विश्लेषण

Python उदाहरणात, प्रथम आपण प्रत्येकासाठी विशिष्ट सूचना देऊन दोन एजंट परिभाषित करतो आणि तयार करतो.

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

पुढे, `WorkflowBuilder` ग्राफ तयार करण्यासाठी वापरला जातो. तो `front_desk_agent` workflow सुरू करतो आणि त्याचा प्रतिसाद `reviewer_agent`कडे पाठवतो. पुनरावलोकनकर्त्याचा प्रतिसाद हे workflow चे आउटपुट असते.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

शेवटी, सुरुवातीच्या वापरकर्ता प्रॉम्प्टसह workflow चालवला जातो.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) अंमलबजावणीचे विश्लेषण

.NET अंमलबजावणीची कार्यपद्धती जवळजवळ सारखीच आहे. प्रथम, एजंटची नावे आणि सूचनांसाठी constants परिभाषित केले जातात.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET एजंट Microsoft Foundry प्रोजेक्टमधील मॉडेल-आधारित Responses क्लायंट सामायिक करतात. `WorkflowBuilder` फ्रंट डेस्कची शिफारस पुनरावलोकनकर्त्याकडे पाठवतो.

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

त्यानंतर वापरकर्त्याच्या संदेशासह workflow चालवला जातो आणि परिणाम परत स्ट्रीम केले जातात.

### प्रकरण 2: बहु-टप्प्यांचा क्रमिक workflow

ही पद्धत मूलभूत क्रमात अधिक एजंट समाविष्ट करते. अनेक टप्प्यांत सुधारणा किंवा रूपांतरण आवश्यक असलेल्या प्रक्रियांसाठी ती आदर्श आहे.

#### परिस्थितीची पार्श्वभूमी

वापरकर्ता दिवाणखान्याच्या वर्णनावरून किंवा चित्रावरून फर्निचरचा कोट मागतो.

1.  **Sales-Agent**: फर्निचरच्या वस्तू ओळखतो आणि त्यांची यादी तयार करतो.
2.  **Price-Agent**: वस्तूंची यादी घेऊन बजेट, मध्यम श्रेणी आणि प्रीमियम पर्यायांसह किंमतींचा तपशीलवार तक्ता देतो.
3.  **Quote-Agent**: किंमत दिलेली यादी स्वीकारतो आणि Markdown मध्ये औपचारिक कोट दस्तऐवज तयार करतो.

*Sales -\> Price -\> Quote workflow चे चित्र.*

#### Python अंमलबजावणीचे विश्लेषण

प्रत्येकाची विशेष भूमिका असलेले तीन एजंट परिभाषित केले आहेत. workflow तयार करण्यासाठी `add_edge` वापरून साखळी बनवली जाते: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

इनपुट म्हणजे खोलीचे मजकूररूप वर्णन. प्रत्येक एजंट आपला प्रतिसाद पुढील एजंटकडे पाठवतो. Quote एजंटचा प्रतिसाद हे workflow चे आउटपुट असते.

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

#### .NET (C\#) अंमलबजावणीचे विश्लेषण

.NET उदाहरण Python आवृत्तीप्रमाणेच आहे. तीन एजंट (`salesAgent`, `priceAgent`, `quoteAgent`) तयार केले जातात. त्यांना `WorkflowBuilder` क्रमाने जोडतो.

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

वापरकर्त्याचा संदेश चित्राच्या डेटासह (बाइट्सच्या स्वरूपात) आणि मजकूर प्रॉम्प्टसह तयार केला जातो. workflow सुरू करण्यासाठी `InProcessExecution.RunStreamingAsync` पद्धत वापरली जाते आणि स्ट्रीममधून अंतिम आउटपुट घेतले जाते.

### प्रकरण 3: समांतर workflow

वेळ वाचवण्यासाठी कार्ये एकाच वेळी करता येत असतील तेव्हा ही पद्धत वापरली जाते. यात अनेक एजंटकडे "fan-out" करून त्यांचे परिणाम एकत्र करण्यासाठी "fan-in" केले जाते.

#### परिस्थितीची पार्श्वभूमी

वापरकर्ता सिएटलच्या सहलीचे नियोजन करण्यास सांगतो.

1.  **Dispatcher (Fan-Out)**: वापरकर्त्याची विनंती एकाच वेळी दोन एजंटना पाठवली जाते.
2.  **Researcher-Agent**: डिसेंबरमध्ये सिएटलच्या सहलीसाठी आकर्षणे, हवामान आणि महत्त्वाच्या बाबींचे संशोधन करतो.
3.  **Plan-Agent**: स्वतंत्रपणे दिवसागणिक तपशीलवार प्रवासाचा कार्यक्रम तयार करतो.
4.  **Aggregator (Fan-In)**: संशोधक आणि नियोजक या दोघांचे आउटपुट गोळा करून अंतिम परिणाम म्हणून एकत्र सादर केले जातात.

*समांतर Researcher आणि Planner workflow चे चित्र.*

#### Python अंमलबजावणीचे विश्लेषण

नोटबुकमध्ये एक `InputDispatcher` executor वापरून तीच विनंती दोन्ही एजंटना पाठवली जाते. `WorkflowBuilder` त्यानंतर तो संदेश दोन्ही एजंटकडे fan-out करतो आणि त्या दोघांना आउटपुट executors म्हणून निर्दिष्ट करतो:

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

दोन्ही एजंटना मूळ विनंती स्वतंत्रपणे मिळते. नियोजक त्या विनंतीवरून प्रवासाचा कार्यक्रम तयार करतो; या ग्राफमध्ये तो संशोधकाचा प्रतिसाद वापरू शकत नाही. प्रत्येक उत्तराला त्याच्या `event.executor_id`ने लेबल देण्यासाठी workflow मधील आउटपुट इव्हेंट्स स्ट्रीम करा; पूर्ण होण्याचा क्रम बदलू शकतो, त्यामुळे प्रतिसादाच्या स्थानावरून अर्थ लावू नका.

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

क्रमिक ग्राफमध्ये नियोजक चालण्यापूर्वी संशोधकाचे आउटपुट नियोजकाकडे पाठवले जाते. या पद्धतीसाठी [क्रमिक workflow चे उदाहरण](#case-2-multi-step-sequential-workflow) पाहा.

#### .NET (C\#) अंमलबजावणीचे विश्लेषण

.NET मध्ये या पद्धतीसाठी अधिक स्पष्ट व्याख्या आवश्यक आहे. कस्टम executors (`ConcurrentStartExecutor` आणि `ConcurrentAggregationExecutor`) fan-out आणि fan-in लॉजिक हाताळण्यासाठी तयार केले जातात.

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

त्यानंतर `WorkflowBuilder` वापरून `AddFanOutEdge` आणि `AddFanInBarrierEdge` या कस्टम executors आणि एजंटसह ग्राफ तयार करतो.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### प्रकरण 4: कंडिशनल workflow

कंडिशनल workflow मध्ये branching लॉजिक असते, ज्यामुळे मधल्या टप्प्यातील परिणामांनुसार प्रणाली वेगवेगळे मार्ग निवडू शकते.

#### परिस्थितीची पार्श्वभूमी

हा workflow तांत्रिक ट्युटोरियलची निर्मिती आणि प्रकाशन स्वयंचलित करतो.

1.  **Evangelist-Agent**: दिलेल्या रूपरेषा आणि URL च्या आधारे ट्युटोरियलचा मसुदा लिहितो.
2.  **ContentReviewer-Agent**: मसुद्याचे पुनरावलोकन करतो. शब्दसंख्या 200 शब्दांपेक्षा जास्त आहे का ते तपासतो.
3.  **कंडिशनल शाखा**:
      * **मंजूर असल्यास (`Yes`)**: workflow पुढे `Publisher-Agent`.
      * **नाकारल्यास (`No`)**: workflow थांबतो आणि नकाराचे कारण आउटपुटमध्ये देतो.
4.  **Publisher-Agent**: मसुदा मंजूर झाल्यास, हा एजंट सामग्री Markdown फाइलमध्ये जतन करतो.

#### Python अंमलबजावणीचे विश्लेषण

या उदाहरणात कस्टम फंक्शन `select_targets`वापरून कंडिशनल लॉजिक राबवले आहे. हे फंक्शन `add_multi_selection_edge_group` कडे दिले जाते आणि workflow ला `review_result` पुनरावलोकनकर्त्याच्या आउटपुटमधील फील्डनुसार मार्गदर्शन करते.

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

यांसारखे कस्टम executors `to_reviewer_result` एजंटकडून आलेले JSON आउटपुट पार्स करून ते ठाम प्रकार असलेल्या ऑब्जेक्टमध्ये रूपांतरित करण्यासाठी वापरले जातात; निवड फंक्शन या ऑब्जेक्टची तपासणी करू शकते.

#### .NET (C\#) अंमलबजावणीचे विश्लेषण

.NET मध्ये, मसुदा लेखक Microsoft Foundry प्रोजेक्टमधील Grounding with Bing Search कनेक्शन वापरतो. पुनरावलोकनकर्त्याचा structured प्रतिसाद `ReviewResult`बनतो; typed edge अटी Code Interpreter publisher किंवा सुधारणा सूचनेची निवड करतात.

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

फक्त `Yes` पर्यंत पोहोचतो `publishExecutor`; `No` सुधारणेसाठी कारण आणि मसुदा परत पाठवतो. पुनरावलोकन executor इतर कोणतेही मूल्य नाकारतो.

## निष्कर्ष

Microsoft Agent Framework Workflow जटिल मल्टी-एजंट प्रणालींचे orchestration करण्यासाठी एक मजबूत आणि लवचिक पाया देते. त्याच्या ग्राफ-आधारित आर्किटेक्चरचा आणि मुख्य घटकांचा उपयोग करून विकसक Python आणि .NET या दोन्हींमध्ये अत्याधुनिक workflow ची रचना आणि अंमलबजावणी करू शकतात. तुमच्या अनुप्रयोगाला साधी क्रमिक प्रक्रिया, समांतर अंमलबजावणी किंवा गतिशील कंडिशनल लॉजिक आवश्यक असो, शक्तिशाली, विस्तारक्षम आणि type-safe AI-आधारित उपाय तयार करण्यासाठी हे फ्रेमवर्क साधने उपलब्ध करून देते.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->