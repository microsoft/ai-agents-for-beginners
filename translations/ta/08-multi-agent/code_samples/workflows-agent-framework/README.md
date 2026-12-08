# Microsoft Agent Framework பணிப்பாய்வைப் பயன்படுத்தி பல-முகவர் பயன்பாடுகளை உருவாக்குதல்

இந்தப் பயிற்சி, Microsoft Agent Framework-ஐப் பயன்படுத்தி பல-முகவர் பயன்பாடுகளைப் புரிந்துகொண்டு உருவாக்குவதற்கான வழிகாட்டியாக இருக்கும். பல-முகவர் அமைப்புகளின் முக்கியக் கருத்துகளை ஆராய்வோம், Framework-இன் Workflow கூறின் கட்டமைப்பை ஆழமாகப் பார்ப்போம், மேலும் வெவ்வேறு பணிப்பாய்வு வடிவங்களுக்கான Python மற்றும் .NET நடைமுறை எடுத்துக்காட்டுகளைப் பார்ப்போம்.

### நிபந்தனைப் பணிப்பாய்வுக்கான Microsoft Foundry முன்தேவைகள்

Lesson 8 நிபந்தனைப் பணிப்பாய்வுக்கு, Responses API, கட்டமைக்கப்பட்ட வெளியீடு, மற்றும் எடுத்துக்காட்டில் உள்ளமைக்கப்பட்ட கருவிகளை ஆதரிக்கும் deployment கொண்ட Foundry திட்டம் தேவை. திட்டத்துடன் இணைக்கப்பட்ட கட்டண **Grounding with Bing Search** வளமும் தேவை. உள்நுழைந்துள்ள அடையாளத்திற்கு, திட்டத்தில் **Foundry User** அனுமதியும் Bing இணைப்பைப் பயன்படுத்தும் அனுமதியும் தேவை. இணைப்பை உருவாக்க அல்லது மாற்ற, **Foundry Project Manager** அனுமதியுள்ள திட்ட நிர்வாகியிடம் கேளுங்கள். Azure உள்நுழைவு மற்றும் இணைப்பு அமைப்புக்கு [Course Setup](../../../00-course-setup/README.md) என்பதைப் பின்பற்றவும்.

## 1\. பல-முகவர் அமைப்புகளைப் புரிந்துகொள்ளுதல்

AI முகவர் என்பது, வழக்கமான Large Language Model (LLM)-இன் திறன்களைத் தாண்டிச் செயல்படும் ஒரு அமைப்பாகும். அது தன் சூழலை உணர்ந்து, முடிவெடுத்து, குறிப்பிட்ட இலக்குகளை அடையச் செயல்பட முடியும். பல-முகவர் அமைப்பில், தனி முகவரால் மட்டுமே கையாள்வது கடினமான அல்லது சாத்தியமற்ற ஒரு சிக்கலைத் தீர்ப்பதற்காக, இத்தகைய பல முகவர்கள் இணைந்து செயல்படுகின்றனர்.

### பொதுவான பயன்பாட்டுச் சூழல்கள்

  * **சிக்கலான சிக்கல் தீர்வு**: பெரிய பணியை (எ.கா., நிறுவனம் முழுவதற்குமான நிகழ்வைத் திட்டமிடுதல்) சிறிய துணைப் பணிகளாகப் பிரித்து, அவற்றைத் தனித்திறன் கொண்ட முகவர்களிடம் ஒப்படைத்தல் (எ.கா., பட்ஜெட் முகவர், தளவாட முகவர், சந்தைப்படுத்தல் முகவர்).
  * **மெய்நிகர் உதவியாளர்கள்**: அட்டவணை உருவாக்குதல், ஆய்வு செய்தல், முன்பதிவு செய்தல் போன்ற பணிகளைப் பிற தனித்திறன் கொண்ட முகவர்களிடம் ஒப்படைக்கும் முதன்மை உதவி முகவர்.
  * **தானியக்க உள்ளடக்க உருவாக்கம்**: ஒரு முகவர் உள்ளடக்கத்தின் வரைவைத் தயாரித்து, மற்றொன்று அதன் துல்லியத்தையும் தொனியையும் சரிபார்த்து, மூன்றாவது அதை வெளியிடும் பணிப்பாய்வு.

### பல-முகவர் வடிவங்கள்

பல-முகவர் அமைப்புகளைப் பல்வேறு வடிவங்களில் ஒழுங்கமைக்கலாம்; அவை முகவர்கள் எவ்வாறு தொடர்புகொள்கிறார்கள் என்பதைத் தீர்மானிக்கின்றன:

  * **வரிசைமுறை**: முகவர்கள் முன்கூட்டியே வரையறுக்கப்பட்ட வரிசையில், ஒரு உற்பத்தி வரிசையைப் போலச் செயல்படுகின்றனர். ஒரு முகவரின் வெளியீடு அடுத்த முகவரின் உள்ளீடாகிறது.
  * **ஒரேநேரச் செயல்பாடு**: முகவர்கள் ஒரு பணியின் வெவ்வேறு பகுதிகளில் இணையாகச் செயல்படுகின்றனர்; அவர்களின் முடிவுகள் இறுதியில் ஒன்றிணைக்கப்படுகின்றன.
  * **நிபந்தனை**: ஒரு முகவரின் வெளியீட்டின் அடிப்படையில் பணிப்பாய்வு வெவ்வேறு பாதைகளில் செல்கிறது; இது if-then-else கூற்றைப் போன்றது.

## 2\. Microsoft Agent Framework பணிப்பாய்வுக் கட்டமைப்பு

Agent Framework-இன் பணிப்பாய்வு அமைப்பு, பல முகவர்களுக்கிடையிலான சிக்கலான தொடர்புகளை நிர்வகிக்க வடிவமைக்கப்பட்ட மேம்பட்ட ஒருங்கிணைப்பு இயந்திரமாகும். இது வரைபட அடிப்படையிலான கட்டமைப்பில் உருவாக்கப்பட்டுள்ளது; அதில் "supersteps" எனப்படும் ஒத்திசைக்கப்பட்ட படிகளில் செயலாக்கம் நடைபெறும் [Pregel-style execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf) பயன்படுத்தப்படுகிறது.

### முக்கியக் கூறுகள்

இந்தக் கட்டமைப்பு மூன்று முக்கியப் பகுதிகளைக் கொண்டுள்ளது:

1.  **Executors**: இவை அடிப்படைச் செயலாக்க அலகுகளாகும். எங்கள் எடுத்துக்காட்டுகளில், `Agent` என்பது ஒரு வகை executor ஆகும். ஒவ்வொரு executor-க்கும் பல செய்திக் கையாளிகள் இருக்கலாம்; பெறப்படும் செய்தியின் வகையின் அடிப்படையில் அவை தானாகவே அழைக்கப்படும்.
2.  **Edges**: இவை executors இடையே செய்திகள் செல்லும் பாதையை வரையறுக்கின்றன. Edges-இல் நிபந்தனைகள் இருக்கலாம்; அவை பணிப்பாய்வு வரைபடத்தின் வழியாகத் தகவலை மாறும் வகையில் வழிநடத்த அனுமதிக்கின்றன.
3.  **Workflow**: இந்தக் கூறு, executors, edges மற்றும் ஒட்டுமொத்த செயலாக்க ஓட்டத்தை நிர்வகித்து, முழுச் செயல்முறையையும் ஒருங்கிணைக்கிறது. செய்திகள் சரியான வரிசையில் செயலாக்கப்படுவதை உறுதிசெய்து, கண்காணிப்புக்கான நிகழ்வுகளைத் தொடராக வழங்குகிறது.

*பணிப்பாய்வு அமைப்பின் முக்கியக் கூறுகளை விளக்கும் வரைபடம்.*

இந்தக் கட்டமைப்பு, வரிசைமுறைச் சங்கிலிகள், இணைச் செயலாக்கத்துக்கான fan-out/fan-in, நிபந்தனை ஓட்டங்களுக்கான switch-case தர்க்கம் போன்ற அடிப்படை வடிவங்களைப் பயன்படுத்தி வலுவான, விரிவாக்கக்கூடிய பயன்பாடுகளை உருவாக்க உதவுகிறது.

## 3\. நடைமுறை எடுத்துக்காட்டுகளும் குறியீட்டுப் பகுப்பாய்வும்

இப்போது, Framework-ஐப் பயன்படுத்தி வெவ்வேறு பணிப்பாய்வு வடிவங்களை எவ்வாறு செயல்படுத்துவது என்பதைப் பார்ப்போம். ஒவ்வொரு எடுத்துக்காட்டுக்கும் Python மற்றும் .NET குறியீடுகளைப் பார்ப்போம்.

### எடுத்துக்காட்டு 1: அடிப்படை வரிசைமுறைப் பணிப்பாய்வு

இது மிகவும் எளிய வடிவமாகும்; இதில் ஒரு முகவரின் வெளியீடு நேரடியாக மற்றொரு முகவருக்கு அனுப்பப்படுகிறது. எங்கள் சூழலில், பயணப் பரிந்துரை வழங்கும் ஹோட்டல் `FrontDesk` முகவரின் பரிந்துரையை, பின்னர் `Concierge` முகவர் மதிப்பாய்வு செய்கிறது.

*அடிப்படை FrontDesk -\> Concierge பணிப்பாய்வின் வரைபடம்.*

#### சூழல் பின்னணி

பாரிஸில் ஒரு பரிந்துரை வழங்குமாறு பயணி கேட்கிறார்.

1.  சுருக்கமாகப் பதிலளிக்க வடிவமைக்கப்பட்ட `FrontDesk` முகவர், Louvre Museum-க்குச் செல்லுமாறு பரிந்துரைக்கிறார்.
2.  உண்மையான அனுபவங்களுக்கு முன்னுரிமை அளிக்கும் `Concierge` முகவர், இந்தப் பரிந்துரையைப் பெறுகிறார். அது பரிந்துரையை மதிப்பாய்வு செய்து, உள்ளூர்த் தன்மை அதிகமுள்ள, சுற்றுலாப் பயணிகள் அதிகம் செல்லாத மாற்று இடத்தைப் பரிந்துரைக்கிறது.

#### Python செயலாக்கப் பகுப்பாய்வு

Python எடுத்துக்காட்டில், முதலில் ஒவ்வொன்றுக்கும் குறிப்பிட்ட வழிமுறைகளுடன் இரண்டு முகவர்களை வரையறுத்து உருவாக்குகிறோம்.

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

அடுத்து, வரைபடத்தை உருவாக்க `WorkflowBuilder` பயன்படுத்தப்படுகிறது. `front_desk_agent` தொடக்கப் புள்ளியாக அமைக்கப்பட்டு, அதன் வெளியீட்டை `reviewer_agent` உடன் இணைக்க ஓர் edge உருவாக்கப்படுகிறது.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

இறுதியாக, தொடக்கப் பயனர் prompt-ஐக் கொண்டு பணிப்பாய்வு செயல்படுத்தப்படுகிறது.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) செயலாக்கப் பகுப்பாய்வு

.NET செயலாக்கமும் இதேபோன்ற தர்க்கத்தைப் பின்பற்றுகிறது. முதலில், முகவர்களின் பெயர்கள் மற்றும் வழிமுறைகளுக்கான மாறிலிகள் வரையறுக்கப்படுகின்றன.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET முகவர்கள், Microsoft Foundry திட்டத்திலிருந்து பெறப்பட்ட மாதிரி-ஆதரவு Responses client-ஐப் பகிர்ந்துகொள்கின்றனர். `WorkflowBuilder` வரவேற்பறைப் பரிந்துரையை மதிப்பாய்வாளரிடம் அனுப்புகிறது.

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

பின்னர், பயனரின் செய்தியுடன் பணிப்பாய்வு இயக்கப்பட்டு, முடிவுகள் தொடராகத் திருப்பி அனுப்பப்படுகின்றன.

### எடுத்துக்காட்டு 2: பல-படி வரிசைமுறைப் பணிப்பாய்வு

இந்த வடிவம், அடிப்படை வரிசையில் மேலும் பல முகவர்களைச் சேர்க்கிறது. பல கட்டச் செம்மைப்படுத்தல் அல்லது மாற்றம் தேவைப்படும் செயல்முறைகளுக்கு இது சிறந்தது.

#### சூழல் பின்னணி

பயனர் ஒருவர் வரவேற்பறையின் படத்தை வழங்கி, தளபாடங்களுக்கான விலை மதிப்பீட்டைக் கேட்கிறார்.

1.  **Sales-Agent**: படத்தில் உள்ள தளபாடப் பொருட்களை அடையாளம் கண்டு, பட்டியலை உருவாக்குகிறது.
2.  **Price-Agent**: பொருட்களின் பட்டியலைப் பெற்று, குறைந்தபட்ச, நடுத்தர மற்றும் உயர்தரத் தேர்வுகள் உட்பட விரிவான விலைப் பிரிவுகளை வழங்குகிறது.
3.  **Quote-Agent**: விலை விவரங்களைக் கொண்ட பட்டியலைப் பெற்று, அதை Markdown-இல் முறையான விலைப்புள்ளி ஆவணமாக வடிவமைக்கிறது.

*Sales -\> Price -\> Quote பணிப்பாய்வின் வரைபடம்.*

#### Python செயலாக்கப் பகுப்பாய்வு

ஒவ்வொன்றும் தனித்திறன் கொண்ட பணியுடன் மூன்று முகவர்கள் வரையறுக்கப்படுகின்றனர். ஒரு சங்கிலியை உருவாக்க `add_edge` பயன்படுத்தி பணிப்பாய்வு கட்டமைக்கப்படுகிறது: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

உள்ளீடு, உரை மற்றும் பட URI இரண்டையும் கொண்ட `ChatMessage` ஆகும். இறுதி விலைப்புள்ளி உருவாகும் வரை, ஒவ்வொரு முகவரின் வெளியீட்டையும் அடுத்த முகவருக்கு Framework அனுப்புகிறது.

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

#### .NET (C\#) செயலாக்கப் பகுப்பாய்வு

.NET எடுத்துக்காட்டு, Python பதிப்பைப் போன்றே செயல்படுகிறது. மூன்று முகவர்கள் (`salesAgent`, `priceAgent`, `quoteAgent`) உருவாக்கப்படுகின்றனர். `WorkflowBuilder` அவர்களை வரிசையாக இணைக்கிறது.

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

படத் தரவு (bytes ஆக) மற்றும் உரை prompt இரண்டையும் கொண்டு பயனரின் செய்தி உருவாக்கப்படுகிறது. `InProcessExecution.RunStreamingAsync` முறை பணிப்பாய்வைத் தொடங்குகிறது; மேலும் தொடரிலிருந்து இறுதி வெளியீடு பெறப்படுகிறது.

### எடுத்துக்காட்டு 3: ஒரேநேரப் பணிப்பாய்வு

நேரத்தைச் சேமிக்கப் பணிகளை ஒரே நேரத்தில் செய்யக்கூடியபோது இந்த வடிவம் பயன்படுத்தப்படுகிறது. இதில் பல முகவர்களுக்கான "fan-out" மற்றும் முடிவுகளை ஒன்றிணைப்பதற்கான "fan-in" ஆகியவை இடம்பெறுகின்றன.

#### சூழல் பின்னணி

சியாட்டிலுக்கான பயணத்தைத் திட்டமிடுமாறு பயனர் கேட்கிறார்.

1.  **Dispatcher (Fan-Out)**: பயனரின் கோரிக்கை ஒரே நேரத்தில் இரண்டு முகவர்களுக்கு அனுப்பப்படுகிறது.
2.  **Researcher-Agent**: டிசம்பரில் சியாட்டிலுக்குச் செல்வதற்கான சுற்றுலா இடங்கள், வானிலை மற்றும் முக்கியக் கருத்துகளை ஆய்வு செய்கிறது.
3.  **Plan-Agent**: நாள்தோறும் விரிவான பயணத் திட்டத்தைத் தனித்துச் சமர்ப்பிக்கிறது.
4.  **Aggregator (Fan-In)**: ஆய்வாளர் மற்றும் திட்டமிடுபவர் ஆகிய இருவரின் வெளியீடுகளும் சேகரிக்கப்பட்டு, இறுதி முடிவாக ஒன்றாக வழங்கப்படுகின்றன.

*Researcher மற்றும் Planner ஒரேநேரப் பணிப்பாய்வின் வரைபடம்.*

#### Python செயலாக்கப் பகுப்பாய்வு

இரண்டு முகவர்களுக்கும் ஒரே கோரிக்கையை அனுப்ப notebook `InputDispatcher` executor-ஐப் பயன்படுத்துகிறது. `WorkflowBuilder` அந்தச் செய்தியைப் பல முகவர்களுக்குப் பிரித்து அனுப்பி, இரு முகவர்களையும் வெளியீட்டு executors ஆக நியமிக்கிறது:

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

இரு முகவர்களும் அசல் கோரிக்கையைத் தனித்தனியாகப் பெறுகின்றனர். திட்டமிடுபவர் அந்தக் கோரிக்கையிலிருந்து பயணத் திட்டத்தை உருவாக்குகிறார்; இந்த வரைபடத்தில் அவர் ஆய்வாளரின் பதிலைப் பயன்படுத்த முடியாது. பணிப்பாய்வின் வெளியீட்டு நிகழ்வுகளைத் தொடராகப் பெற்று, ஒவ்வொரு பதிலையும் அதன் `event.executor_id` மூலம் அடையாளப்படுத்துங்கள்; முடியும் வரிசை மாறக்கூடும், எனவே பதிலின் இடத்தை வைத்து அதற்குப் பொருள் வழங்க வேண்டாம்.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

திட்டமிடுபவர் ஆய்வாளரின் கண்டுபிடிப்புகளைப் பயன்படுத்த வேண்டுமெனில், fan-out-க்குப் பதிலாக வரிசைமுறை edge-ஐப் பயன்படுத்துங்கள்:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

வரிசைமுறை வரைபடம், திட்டமிடுபவர் செயல்படுவதற்கு முன் ஆய்வாளரின் வெளியீட்டை அவரிடம் அனுப்புகிறது. இந்த வடிவத்துக்கு [sequential workflow example](#case-2-multi-step-sequential-workflow) பார்க்கவும்.

#### .NET (C\#) செயலாக்கப் பகுப்பாய்வு

.NET-இல், இந்த வடிவத்துக்கு இன்னும் வெளிப்படையான வரையறை தேவை. fan-out மற்றும் fan-in தர்க்கத்தைக் கையாள, தனிப்பயன் executors (`ConcurrentStartExecutor` மற்றும் `ConcurrentAggregationExecutor`) உருவாக்கப்படுகின்றன.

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

பின்னர், இந்தத் தனிப்பயன் executors மற்றும் முகவர்களைக் கொண்டு வரைபடத்தை உருவாக்க `WorkflowBuilder`, `AddFanOutEdge` மற்றும் `AddFanInBarrierEdge` ஆகியவற்றைப் பயன்படுத்துகிறது.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### எடுத்துக்காட்டு 4: நிபந்தனைப் பணிப்பாய்வு

நிபந்தனைப் பணிப்பாய்வுகள் கிளைதல் தர்க்கத்தை அறிமுகப்படுத்துகின்றன; இடைநிலை முடிவுகளின் அடிப்படையில் அமைப்பு வெவ்வேறு பாதைகளில் செல்ல இது அனுமதிக்கிறது.

#### சூழல் பின்னணி

இந்தப் பணிப்பாய்வு, தொழில்நுட்பப் பயிற்சியை உருவாக்கி வெளியிடும் செயல்முறையைத் தானியக்கமாக்குகிறது.

1.  **Evangelist-Agent**: கொடுக்கப்பட்டுள்ள திட்டவடிவம் மற்றும் URL-களின் அடிப்படையில் பயிற்சியின் வரைவை எழுதுகிறது.
2.  **ContentReviewer-Agent**: வரைவைக் மதிப்பாய்வு செய்கிறது. சொற்களின் எண்ணிக்கை 200 சொற்களுக்கு மேல் உள்ளதா எனச் சரிபார்க்கிறது.
3.  **நிபந்தனைக் கிளை**:
      * **ஏற்றுக்கொள்ளப்பட்டால் (`Yes`)**: பணிப்பாய்வு `Publisher-Agent`-க்குத் தொடர்கிறது.
      * **நிராகரிக்கப்பட்டால் (`No`)**: பணிப்பாய்வு நிறுத்தப்பட்டு, நிராகரிப்புக்கான காரணம் வெளியிடப்படுகிறது.
4.  **Publisher-Agent**: வரைவு ஏற்றுக்கொள்ளப்பட்டால், இந்த முகவர் உள்ளடக்கத்தை Markdown கோப்பில் சேமிக்கிறது.

#### Python செயலாக்கப் பகுப்பாய்வு

நிபந்தனைத் தர்க்கத்தைச் செயல்படுத்த, இந்த எடுத்துக்காட்டு `select_targets` என்ற தனிப்பயன் செயல்பாட்டைப் பயன்படுத்துகிறது. இந்தச் செயல்பாடு `add_multi_selection_edge_group`-க்கு வழங்கப்பட்டு, மதிப்பாய்வாளரின் வெளியீட்டிலுள்ள `review_result` புலத்தின் அடிப்படையில் பணிப்பாய்வை வழிநடத்துகிறது.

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

`to_reviewer_result` போன்ற தனிப்பயன் executors, முகவர்களின் JSON வெளியீட்டைப் பகுத்து, தேர்வுச் செயல்பாடு ஆய்வு செய்யக்கூடிய வலுவான வகையமைப்பு கொண்ட பொருள்களாக மாற்றப் பயன்படுகின்றன.

#### .NET (C\#) செயலாக்கப் பகுப்பாய்வு

.NET-இல், வரைவு எழுத்தாளர் திட்டத்தின் Grounding with Bing Search இணைப்பைப் பயன்படுத்துகிறார். மதிப்பாய்வாளரின் கட்டமைக்கப்பட்ட பதில் `ReviewResult` ஆகிறது; வகை-குறிப்பிட்ட edge நிபந்தனைகள் Code Interpreter publisher அல்லது திருத்த அறிவிப்பைத் தேர்ந்தெடுக்கின்றன.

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

`Yes` மட்டுமே `publishExecutor`-ஐ அடைகிறது; `No` காரணத்தையும் வரைவையும் திருத்தத்திற்காகத் திருப்பி அனுப்புகிறது. மதிப்பாய்வு executor வேறு எந்த மதிப்பையும் நிராகரிக்கிறது.

## முடிவுரை

சிக்கலான பல-முகவர் அமைப்புகளை ஒருங்கிணைக்க Microsoft Agent Framework Workflow வலுவான, நெகிழ்வான அடித்தளத்தை வழங்குகிறது. அதன் வரைபட அடிப்படையிலான கட்டமைப்பையும் முக்கியக் கூறுகளையும் பயன்படுத்தி, உருவாக்குநர்கள் Python மற்றும் .NET இரண்டிலும் மேம்பட்ட பணிப்பாய்வுகளை வடிவமைத்து செயல்படுத்தலாம். உங்கள் பயன்பாட்டுக்கு எளிய வரிசைமுறைச் செயலாக்கம், இணைச் செயல்பாடு அல்லது மாறும் நிபந்தனைத் தர்க்கம் தேவைப்பட்டாலும், வலுவான, விரிவாக்கக்கூடிய, வகைப் பாதுகாப்புள்ள AI-இயங்கும் தீர்வுகளை உருவாக்குவதற்கான கருவிகளை Framework வழங்குகிறது.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->