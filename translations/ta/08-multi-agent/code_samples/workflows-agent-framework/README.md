# Microsoft Agent Framework Workflow மூலம் பல-ஏஜென்ட் பயன்பாடுகளை உருவாக்குதல்

Microsoft Agent Framework-ஐப் பயன்படுத்தி பல-ஏஜென்ட் பயன்பாடுகளைப் புரிந்துகொண்டு உருவாக்குவதற்கு இந்தப் பயிற்சி உங்களுக்கு வழிகாட்டும். பல-ஏஜென்ட் அமைப்புகளின் அடிப்படைக் கருத்துகளை ஆராய்ந்து, Framework-இன் Workflow கூறின் கட்டமைப்பைப் பார்ப்பதுடன், வெவ்வேறு workflow வடிவங்களுக்கான Python மற்றும் .NET நடைமுறை எடுத்துக்காட்டுகளையும் காண்போம்.

### நிபந்தனை workflow-க்கான Microsoft Foundry முன்தேவைகள்

பாடம் 8-இன் நிபந்தனை workflow-க்கு, Responses API, கட்டமைக்கப்பட்ட வெளியீடு மற்றும் எடுத்துக்காட்டில் உள்ளமைக்கப்பட்ட கருவிகளை ஆதரிக்கும் deployment கொண்ட Foundry project தேவை. மேலும், கட்டணத்துடன் கூடிய **Grounding with Bing Search** வளமும் project-உடன் இணைக்கப்பட்டிருக்க வேண்டும். உள்நுழைந்த அடையாளத்துக்கு project-இல் **Foundry User** அனுமதியும் Bing இணைப்பைப் பயன்படுத்துவதற்கான அனுமதியும் தேவை. இணைப்பை உருவாக்க அல்லது மாற்ற, **Foundry Project Manager** பங்கைக் கொண்ட project நிர்வாகியிடம் கேளுங்கள். Azure-இல் உள்நுழைவதற்கும் இணைப்பை அமைப்பதற்கும் [பாடநெறி அமைப்பு](../../../00-course-setup/README.md) என்பதைப் பின்பற்றவும்.

## 1\. பல-ஏஜென்ட் அமைப்புகளைப் புரிந்துகொள்ளுதல்

AI ஏஜென்ட் என்பது வழக்கமான பெரிய மொழி மாதிரியின் திறன்களைத் தாண்டிச் செயல்படும் ஓர் அமைப்பு (LLM)ஆகும். இது தனது சூழலை உணர்ந்து, முடிவெடுத்து, குறிப்பிட்ட இலக்குகளை அடையச் செயல்பட முடியும். பல-ஏஜென்ட் அமைப்பில், தனி ஏஜென்டால் மட்டும் கையாளக் கடினமான அல்லது சாத்தியமற்ற சிக்கலைத் தீர்க்கப் பல ஏஜென்ட்கள் இணைந்து செயல்படுகின்றன.

### பொதுவான பயன்பாட்டுச் சூழல்கள்

  * **சிக்கலான சிக்கல்களைத் தீர்த்தல்**: ஒரு பெரிய பணியைப் (எ.கா., நிறுவனம் முழுவதற்குமான நிகழ்வைத் திட்டமிடுதல்) போன்ற சிறிய துணைப் பணிகளாகப் பிரித்து, சிறப்புப் பெற்ற ஏஜென்ட்களிடம் ஒப்படைத்தல் (எ.கா., பட்ஜெட் ஏஜென்ட், தளவாட ஏஜென்ட், சந்தைப்படுத்தல் ஏஜென்ட்).
  * **மெய்நிகர் உதவியாளர்கள்**: அட்டவணையிடுதல், ஆராய்ச்சி செய்தல், முன்பதிவு செய்தல் போன்ற பணிகளை மற்ற சிறப்புப் பெற்ற ஏஜென்ட்களிடம் ஒப்படைக்கும் முதன்மை உதவி ஏஜென்ட்.
  * **தானியக்க உள்ளடக்க உருவாக்கம்**: ஒரு ஏஜென்ட் உள்ளடக்கத்தை வரைந்து, மற்றொன்று அதன் துல்லியத்தையும் தொனியையும் சரிபார்த்து, மூன்றாவது அதை வெளியிடும் workflow.

### பல-ஏஜென்ட் வடிவங்கள்

பல-ஏஜென்ட் அமைப்புகளை அவை ஒன்றுடன் ஒன்று தொடர்புகொள்ளும் முறையைத் தீர்மானிக்கும் பல்வேறு வடிவங்களில் ஒழுங்கமைக்கலாம்:

  * **தொடர்முறை**: சட்டசபை வரிசையைப் போல, ஏஜென்ட்கள் முன்குறிக்கப்பட்ட வரிசையில் செயல்படுகின்றன. ஓர் ஏஜென்டின் வெளியீடு அடுத்த ஏஜென்டின் உள்ளீடாகிறது.
  * **ஒரேநேரச் செயலாக்கம்**: ஒரு பணியின் வெவ்வேறு பகுதிகளில் ஏஜென்ட்கள் இணையாகச் செயல்படுகின்றன; அவற்றின் முடிவுகள் இறுதியில் ஒருங்கிணைக்கப்படுகின்றன.
  * **நிபந்தனை**: ஓர் ஏஜென்டின் வெளியீட்டைப் பொறுத்து workflow வெவ்வேறு பாதைகளைப் பின்பற்றுகிறது; இது if-then-else கூற்றைப் போன்றது.

## 2\. Microsoft Agent Framework Workflow கட்டமைப்பு

Agent Framework-இன் workflow அமைப்பு, பல ஏஜென்ட்களுக்கு இடையிலான சிக்கலான தொடர்புகளைக் கையாள வடிவமைக்கப்பட்ட மேம்பட்ட ஒருங்கிணைப்பு இயந்திரமாகும். இது [Pregel-பாணி செயலாக்க மாதிரியைப்](https://kowshik.github.io/JPregel/pregel_paper.pdf)பயன்படுத்தும் வரைபட அடிப்படையிலான கட்டமைப்பில் உருவாக்கப்பட்டுள்ளது; இதில் செயலாக்கம் “supersteps” எனப்படும் ஒத்திசைக்கப்பட்ட படிகளில் நடைபெறுகிறது.

### முக்கியக் கூறுகள்

இந்தக் கட்டமைப்பு மூன்று முக்கியப் பகுதிகளைக் கொண்டது:

1.  **செயலாக்கிகள்**: இவை அடிப்படைச் செயலாக்க அலகுகள். எங்கள் எடுத்துக்காட்டுகளில், ஒரு `Agent` என்பது ஒரு வகை செயலாக்கி. ஒவ்வொரு செயலாக்கியிலும் பல செய்திக் கையாளிகள் இருக்கலாம்; பெறப்படும் செய்தியின் வகையைப் பொறுத்து அவை தானாக அழைக்கப்படும்.
2.  **விளிம்புகள்**: செயலாக்கிகளுக்கு இடையே செய்திகள் செல்லும் பாதையை இவை வரையறுக்கின்றன. விளிம்புகளுக்கு நிபந்தனைகள் அமைக்கலாம்; இதனால் workflow வரைபடத்தில் தகவல்களை மாறும் வகையில் வழிமாற்றலாம்.
3.  **Workflow**: செயலாக்கிகள், விளிம்புகள் மற்றும் ஒட்டுமொத்தச் செயலாக்க ஓட்டத்தைக் கையாள்ந்து, முழுச் செயல்முறையையும் இந்தக் கூறு ஒருங்கிணைக்கிறது. செய்திகள் சரியான வரிசையில் செயலாக்கப்படுவதை இது உறுதிசெய்து, கண்காணிப்புக்கான நிகழ்வுகளைத் தொடரோட்டமாக வழங்குகிறது.

*workflow அமைப்பின் முக்கியக் கூறுகளை விளக்கும் வரைபடம்.*

இந்தக் கட்டமைப்பைப் பயன்படுத்தி, தொடர்முறைச் சங்கிலிகள், fan-out/இணைச் செயலாக்கத்திற்கான fan-in, நிபந்தனை ஓட்டங்களுக்கான switch-case தர்க்கம் போன்ற அடிப்படை வடிவங்களைக் கொண்டு உறுதியான, அளவிடக்கூடிய பயன்பாடுகளை உருவாக்கலாம்.

## 3\. நடைமுறை எடுத்துக்காட்டுகளும் குறியீட்டுப் பகுப்பாய்வும்

இப்போது Framework-ஐப் பயன்படுத்தி வெவ்வேறு workflow வடிவங்களை எவ்வாறு செயல்படுத்துவது என்று பார்ப்போம். ஒவ்வொரு எடுத்துக்காட்டுக்கும் Python மற்றும் .NET குறியீடுகளைப் பார்ப்போம்.

### வழக்கு 1: அடிப்படைத் தொடர்முறை workflow

இதுவே மிக எளிய வடிவம்; இதில் ஓர் ஏஜென்டின் வெளியீடு நேரடியாக மற்றொரு ஏஜென்டுக்கு அனுப்பப்படுகிறது. எங்கள் சூழலில், ஒரு ஹோட்டல் `FrontDesk` பயணப் பரிந்துரையை வழங்கும் ஏஜென்டின் பரிந்துரையை, பின்னர் ஒரு `Concierge` ஏஜென்ட் மதிப்பாய்வு செய்கிறது.

*அடிப்படை FrontDesk -\> Concierge workflow-இன் வரைபடம்.*

#### சூழல் பின்னணி

பாரிஸில் பரிந்துரை ஒன்றைக் கேட்கிறார் ஒரு பயணி.

1.  சுருக்கமாகப் பதிலளிக்க வடிவமைக்கப்பட்ட `FrontDesk` ஏஜென்ட், லூவர் அருங்காட்சியகத்திற்குச் செல்லுமாறு பரிந்துரைக்கிறது.
2.  உண்மையான அனுபவங்களுக்கு முன்னுரிமை அளிக்கும் `Concierge` ஏஜென்ட் இந்தப் பரிந்துரையைப் பெறுகிறது. அது பரிந்துரையை மதிப்பாய்வு செய்து, உள்ளூர் அனுபவத்தை வழங்கும், சுற்றுலாப் பயணிகள் அதிகம் செல்லாத மாற்றை முன்மொழிந்து கருத்துத் தெரிவிக்கிறது.

#### Python செயலாக்கப் பகுப்பாய்வு

Python எடுத்துக்காட்டில், ஒவ்வொன்றுக்கும் குறிப்பிட்ட வழிமுறைகளுடன் இரண்டு ஏஜென்ட்களை முதலில் வரையறுத்து உருவாக்குகிறோம்.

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

அடுத்து, `WorkflowBuilder` வரைபடத்தை உருவாக்கப் பயன்படுத்தப்படுகிறது. பின்னர், `front_desk_agent` workflow-ஐத் தொடங்கி, அதன் பதிலை `reviewer_agent`க்கு அனுப்புகிறது. மதிப்பாய்வாளரின் பதிலே workflow-இன் வெளியீடாகும்.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

இறுதியாக, தொடக்கப் பயனர் அறிவுறுத்தலுடன் workflow செயல்படுத்தப்படுகிறது.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) செயலாக்கப் பகுப்பாய்வு

.NET செயலாக்கமும் இதேபோன்ற தர்க்கத்தைப் பின்பற்றுகிறது. முதலில், ஏஜென்ட்களின் பெயர்கள் மற்றும் வழிமுறைகளுக்கான மாறிலிகள் வரையறுக்கப்படுகின்றன.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET ஏஜென்ட்கள் Microsoft Foundry project-இலிருந்து பெறப்படும், மாதிரி ஆதரவு கொண்ட Responses client-ஐப் பகிர்ந்து பயன்படுத்துகின்றன. `WorkflowBuilder` முன்பகுதி மேசையின் பரிந்துரையை மதிப்பாய்வாளருக்கு அனுப்புகிறது.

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

பின்னர் பயனரின் செய்தியுடன் workflow இயக்கப்பட்டு, முடிவுகள் தொடரோட்டமாகத் திருப்பி அனுப்பப்படுகின்றன.

### வழக்கு 2: பல-படி தொடர்முறை workflow

இந்த வடிவம் அடிப்படைத் தொடர்முறையில் மேலும் ஏஜென்ட்களைச் சேர்க்கிறது. பல கட்டச் செம்மைப்படுத்தல் அல்லது மாற்றம் தேவைப்படும் செயல்முறைகளுக்கு இது மிகவும் பொருத்தமானது.

#### சூழல் பின்னணி

வாழ்க்கை அறையின் விளக்கம் அல்லது படத்தை அடிப்படையாகக் கொண்டு, தளவாடங்களுக்கான விலை மதிப்பீட்டைக் கேட்கிறார் ஒரு பயனர்.

1.  **விற்பனை-ஏஜென்ட்**: தளவாடப் பொருட்களை அடையாளம் கண்டு, பட்டியலை உருவாக்குகிறது.
2.  **விலை-ஏஜென்ட்**: பொருட்களின் பட்டியலைப் பெற்று, சிக்கனமான, இடைநிலை மற்றும் உயர்தரத் தெரிவுகள் உட்பட விரிவான விலைப் பிரிவை வழங்குகிறது.
3.  **விலைப்புள்ளி-ஏஜென்ட்**: விலை குறிப்பிடப்பட்ட பட்டியலைப் பெற்று, Markdown-இல் முறையான விலைப்புள்ளி ஆவணமாக வடிவமைக்கிறது.

*Sales -\> Price -\> Quote workflow-இன் வரைபடம்.*

#### Python செயலாக்கப் பகுப்பாய்வு

சிறப்புப் பங்குகளைக் கொண்ட மூன்று ஏஜென்ட்கள் வரையறுக்கப்படுகின்றன. தொடரை உருவாக்க workflow, `add_edge` ஐப் பயன்படுத்துகிறது: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

உள்ளீடாக அறையின் உரை விளக்கம் வழங்கப்படுகிறது. ஒவ்வொரு ஏஜென்டும் தனது பதிலை அடுத்த ஏஜென்டுக்கு அனுப்புகிறது. விலைப்புள்ளி ஏஜென்டின் பதிலே workflow-இன் வெளியீடாகும்.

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

#### .NET (C\#) செயலாக்கப் பகுப்பாய்வு

.NET எடுத்துக்காட்டு Python பதிப்பைப் போன்றதே. மூன்று ஏஜென்ட்கள் (`salesAgent`, `priceAgent`, `quoteAgent`) உருவாக்கப்படுகின்றன. அவற்றைத் தொடர்முறையாக `WorkflowBuilder` இணைக்கிறது.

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

பயனரின் செய்தி, படத் தரவு (பைட்டுகளாக) மற்றும் உரை அறிவுறுத்தல் ஆகிய இரண்டையும் கொண்டு உருவாக்கப்படுகிறது. workflow-ஐத் தொடங்கும் `InProcessExecution.RunStreamingAsync` முறை, இறுதி வெளியீட்டைத் தொடரோட்டத்திலிருந்து பெறுகிறது.

### வழக்கு 3: ஒரேநேர workflow

நேரத்தைச் சேமிக்கப் பணிகளை ஒரே நேரத்தில் செய்யக்கூடியபோது இந்த வடிவம் பயன்படுத்தப்படுகிறது. பல ஏஜென்ட்களுக்கு “fan-out” செய்து, முடிவுகளை ஒருங்கிணைக்க “fan-in” செய்வது இதில் அடங்கும்.

#### சூழல் பின்னணி

சியாட்டிலுக்கான பயணத்தைத் திட்டமிடுமாறு பயனர் ஒருவர் கேட்கிறார்.

1.  **பகிர்வி (Fan-Out)**: பயனரின் கோரிக்கை இரண்டு ஏஜென்ட்களுக்கு ஒரே நேரத்தில் அனுப்பப்படுகிறது.
2.  **ஆராய்ச்சியாளர்-ஏஜென்ட்**: டிசம்பரில் சியாட்டிலுக்குப் பயணிக்கும்போது கவனிக்க வேண்டிய இடங்கள், வானிலை மற்றும் முக்கிய அம்சங்களை ஆராய்கிறது.
3.  **திட்டமிடல்-ஏஜென்ட்**: நாள்தோறும் விரிவான பயணத் திட்டத்தைத் தனித்துச் உருவாக்குகிறது.
4.  **ஒருங்கிணைப்பி (Fan-In)**: ஆராய்ச்சியாளர் மற்றும் திட்டமிடுபவர் ஆகிய இருவரின் வெளியீடுகளும் சேகரிக்கப்பட்டு, இறுதி முடிவாக ஒன்றாக வழங்கப்படுகின்றன.

*ஒரேநேர Researcher மற்றும் Planner workflow-இன் வரைபடம்.*

#### Python செயலாக்கப் பகுப்பாய்வு

இந்த நோட்புக் ஒரு `InputDispatcher` செயலாக்கியைப் பயன்படுத்தி அதே கோரிக்கையை இரண்டு ஏஜென்ட்களுக்கும் அனுப்புகிறது. `WorkflowBuilder` அந்தச் செய்தியைப் பல வழிகளாகப் பிரித்து, இரண்டு ஏஜென்ட்களையும் வெளியீட்டுச் செயலாக்கிகளாகக் குறிப்பிடுகிறது:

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

இரு ஏஜென்ட்களும் அசல் கோரிக்கையைத் தனித்தனியாகப் பெறுகின்றன. திட்டமிடுபவர் அந்தக் கோரிக்கையிலிருந்து பயணத் திட்டத்தை உருவாக்குகிறார்; இந்த வரைபடத்தில் அவரால் ஆராய்ச்சியாளரின் பதிலைப் பயன்படுத்த முடியாது. ஒவ்வொரு பதிலையும் அதன் `event.executor_id`உடன் குறிக்க, workflow-இன் வெளியீட்டு நிகழ்வுகளைத் தொடரோட்டமாகப் பெறுங்கள்; முடியும் வரிசை மாறக்கூடும் என்பதால், பதிலின் இடத்தை வைத்து அதன் பொருளைத் தீர்மானிக்க வேண்டாம்.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

திட்டமிடுபவர் ஆராய்ச்சியாளரின் கண்டறிதல்களைப் பயன்படுத்த வேண்டுமெனில், fan-out-க்குப் பதிலாக தொடர்முறை விளிம்பைப் பயன்படுத்துங்கள்:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

திட்டமிடுபவர் செயல்படுவதற்கு முன், தொடர்முறை வரைபடம் ஆராய்ச்சியாளரின் வெளியீட்டைத் திட்டமிடுபவருக்கு அனுப்புகிறது. இந்த வடிவத்திற்கான [தொடர்முறை workflow எடுத்துக்காட்டைப்](#case-2-multi-step-sequential-workflow) பார்க்கவும்.

#### .NET (C\#) செயலாக்கப் பகுப்பாய்வு

.NET-இல், இந்த வடிவத்துக்கு இன்னும் வெளிப்படையான வரையறை தேவை. தனிப்பயன் செயலாக்கிகள் (`ConcurrentStartExecutor` மற்றும் `ConcurrentAggregationExecutor`) fan-out, fan-in தர்க்கத்தைக் கையாள உருவாக்கப்படுகின்றன.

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

பின்னர் `WorkflowBuilder` ஐயும் `AddFanOutEdge` ஐயும் பயன்படுத்தி, `AddFanInBarrierEdge` இந்தத் தனிப்பயன் செயலாக்கிகளையும் ஏஜென்ட்களையும் கொண்ட வரைபடத்தை உருவாக்குகிறது.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### வழக்கு 4: நிபந்தனை workflow

இடைநிலை முடிவுகளின் அடிப்படையில் அமைப்பு வெவ்வேறு பாதைகளைத் தேர்ந்தெடுக்க அனுமதிக்கும் கிளைத் தர்க்கத்தை நிபந்தனை workflow-கள் அறிமுகப்படுத்துகின்றன.

#### சூழல் பின்னணி

தொழில்நுட்பப் பயிற்சியை உருவாக்கி வெளியிடுவதை இந்த workflow தானியக்கமாக்குகிறது.

1.  **பரப்புரையாளர்-ஏஜென்ட்**: வழங்கப்பட்ட திட்டவரைவு மற்றும் URL-களின் அடிப்படையில் பயிற்சியின் வரைவை எழுதுகிறது.
2.  **உள்ளடக்க மதிப்பாய்வாளர்-ஏஜென்ட்**: வரைவை மதிப்பாய்வு செய்கிறது. சொற்களின் எண்ணிக்கை 200-ஐ விட அதிகமாக உள்ளதா எனச் சரிபார்க்கிறது.
3.  **நிபந்தனைக் கிளை**:
      * **அங்கீகரிக்கப்பட்டால் (`Yes`)**: workflow இதற்குத் தொடர்கிறது `Publisher-Agent`.
      * **நிராகரிக்கப்பட்டால் (`No`)**: workflow நின்று, நிராகரிப்புக்கான காரணத்தை வெளியிடுகிறது.
4.  **வெளியீட்டாளர்-ஏஜென்ட்**: வரைவு அங்கீகரிக்கப்பட்டால், இந்த ஏஜென்ட் உள்ளடக்கத்தை Markdown கோப்பில் சேமிக்கிறது.

#### Python செயலாக்கப் பகுப்பாய்வு

இந்த எடுத்துக்காட்டு, நிபந்தனைத் தர்க்கத்தைச் செயல்படுத்தத் தனிப்பயன் செயல்பாடு ஒன்றைப் `select_targets`பயன்படுத்துகிறது; இந்தச் செயல்பாடு `add_multi_selection_edge_group` க்கு அனுப்பப்பட்டு, மதிப்பாய்வாளரின் வெளியீட்டிலுள்ள `review_result` புலத்தின் அடிப்படையில் workflow-ஐ வழிநடத்துகிறது.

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

போன்ற தனிப்பயன் செயலாக்கிகள், `to_reviewer_result` ஏஜென்ட்களிடமிருந்து வரும் JSON வெளியீட்டைப் பாகுபடுத்தி, தேர்வுச் செயல்பாடு ஆய்வு செய்யக்கூடிய வலுவான வகை கொண்ட பொருள்களாக மாற்றப் பயன்படுகின்றன.

#### .NET (C\#) செயலாக்கப் பகுப்பாய்வு

.NET-இல், வரைவு எழுதும் ஏஜென்ட் project-இன் Grounding with Bing Search இணைப்பைப் பயன்படுத்துகிறது. மதிப்பாய்வாளரின் கட்டமைக்கப்பட்ட பதில் `ReviewResult`ஆகிறது; வகைசார் விளிம்பு நிபந்தனைகள் Code Interpreter வெளியீட்டாளரையோ திருத்த அறிவிப்பையோ தேர்ந்தெடுக்கின்றன.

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

இதற்கு மட்டும் `Yes` செல்கிறது; `publishExecutor`; `No` காரணத்தையும் வரைவையும் திருத்தத்திற்காகத் திருப்பி அனுப்புகிறது. மதிப்பாய்வுச் செயலாக்கி மற்ற எல்லா மதிப்புகளையும் நிராகரிக்கிறது.

## முடிவுரை

சிக்கலான பல-ஏஜென்ட் அமைப்புகளை ஒருங்கிணைக்க Microsoft Agent Framework Workflow உறுதியான, நெகிழ்வான அடித்தளத்தை வழங்குகிறது. அதன் வரைபட அடிப்படையிலான கட்டமைப்பையும் முக்கியக் கூறுகளையும் பயன்படுத்தி, Python மற்றும் .NET இரண்டிலும் மேம்பட்ட workflow-களை உருவாக்கலாம். உங்கள் பயன்பாட்டுக்கு எளிய தொடர்முறைச் செயலாக்கம், இணைச் செயலாக்கம் அல்லது மாறும் நிபந்தனைத் தர்க்கம் தேவைப்பட்டாலும், வலிமையான, அளவிடக்கூடிய, வகைப் பாதுகாப்புள்ள AI தீர்வுகளை உருவாக்குவதற்கான கருவிகளை இந்த Framework வழங்குகிறது.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->