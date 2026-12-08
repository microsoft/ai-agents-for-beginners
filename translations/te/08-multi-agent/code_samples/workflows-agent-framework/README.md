# Microsoft Agent Framework Workflowతో బహుళ-ఏజెంట్ అప్లికేషన్‌ల నిర్మాణం

ఈ ట్యుటోరియల్ Microsoft Agent Frameworkను ఉపయోగించి బహుళ-ఏజెంట్ అప్లికేషన్‌లను అర్థం చేసుకోవడం, నిర్మించడం ద్వారా మీకు మార్గనిర్దేశం చేస్తుంది. బహుళ-ఏజెంట్ సిస్టమ్‌ల ప్రాథమిక భావనలను పరిశీలిస్తాము, ఫ్రేమ్‌వర్క్‌లోని Workflow కాంపోనెంట్ నిర్మాణాన్ని లోతుగా తెలుసుకుంటాము, అలాగే విభిన్న వర్క్‌ఫ్లో నమూనాల కోసం Python, .NET రెండింటిలోనూ ఆచరణాత్మక ఉదాహరణలను పరిశీలిస్తాము.

### షరతులతో కూడిన వర్క్‌ఫ్లో కోసం Microsoft Foundry ముందస్తు అవసరాలు

Lesson 8 షరతులతో కూడిన వర్క్‌ఫ్లోకు Responses API, structured output, అలాగే నమూనాలోని అంతర్నిర్మిత సాధనాలకు మద్దతిచ్చే deployment కలిగిన Foundry ప్రాజెక్ట్ అవసరం. ప్రాజెక్ట్‌కు అనుసంధానించిన చెల్లింపు **Grounding with Bing Search** వనరు కూడా అవసరం. సైన్ ఇన్ చేసిన గుర్తింపుకు ప్రాజెక్ట్‌లో **Foundry User** పాత్ర, అలాగే Bing connectionను ఉపయోగించే అనుమతి ఉండాలి. Connectionను సృష్టించడానికి లేదా మార్చడానికి **Foundry Project Manager** పాత్ర కలిగిన ప్రాజెక్ట్ నిర్వాహకుడిని అడగండి. Azure సైన్-ఇన్, connection సెటప్ కోసం [Course Setup](../../../00-course-setup/README.md)ను అనుసరించండి.

## 1\. బహుళ-ఏజెంట్ సిస్టమ్‌లను అర్థం చేసుకోవడం

AI Agent అనేది ప్రామాణిక Large Language Model (LLM) సామర్థ్యాలకు మించిన వ్యవస్థ. ఇది తన పరిసరాలను గ్రహించి, నిర్ణయాలు తీసుకుని, నిర్దిష్ట లక్ష్యాలను సాధించడానికి చర్యలు తీసుకోగలదు. బహుళ-ఏజెంట్ సిస్టమ్‌లో, ఒక ఏజెంట్ ఒంటరిగా పరిష్కరించడం కష్టమైన లేదా అసాధ్యమైన సమస్యను పరిష్కరించడానికి కలిసి పనిచేసే ఇటువంటి అనేక ఏజెంట్లు ఉంటాయి.

### సాధారణ అప్లికేషన్ సందర్భాలు

  * **సంక్లిష్ట సమస్యల పరిష్కారం**: ఒక పెద్ద పనిని (ఉదా., సంస్థవ్యాప్త కార్యక్రమాన్ని ప్లాన్ చేయడం) ప్రత్యేక ఏజెంట్లు నిర్వహించే చిన్న ఉపపనులుగా విభజించడం (ఉదా., బడ్జెట్ ఏజెంట్, లాజిస్టిక్స్ ఏజెంట్, మార్కెటింగ్ ఏజెంట్).
  * **వర్చువల్ అసిస్టెంట్‌లు**: షెడ్యూలింగ్, పరిశోధన, బుకింగ్ వంటి పనులను ఇతర ప్రత్యేక ఏజెంట్లకు అప్పగించే ప్రధాన అసిస్టెంట్ ఏజెంట్.
  * **ఆటోమేటెడ్ కంటెంట్ సృష్టి**: ఒక ఏజెంట్ కంటెంట్‌ను ముసాయిదా చేస్తే, మరొకటి దాని ఖచ్చితత్వం, శైలిని సమీక్షించి, మూడవది ప్రచురించే వర్క్‌ఫ్లో.

### బహుళ-ఏజెంట్ నమూనాలు

బహుళ-ఏజెంట్ సిస్టమ్‌లను వాటి పరస్పర చర్యలను నిర్ణయించే అనేక నమూనాల్లో ఏర్పాటు చేయవచ్చు:

  * **క్రమానుగతం**: అసెంబ్లీ లైన్‌లా, ఏజెంట్లు ముందే నిర్ణయించిన క్రమంలో పనిచేస్తారు. ఒక ఏజెంట్ అవుట్‌పుట్ తదుపరి ఏజెంట్‌కు ఇన్‌పుట్ అవుతుంది.
  * **సమాంతరం**: ఒక పని యొక్క విభిన్న భాగాలపై ఏజెంట్లు ఒకేసారి పనిచేస్తారు, చివర్లో వాటి ఫలితాలను సమీకరిస్తారు.
  * **షరతులతో కూడినది**: if-then-else స్టేట్‌మెంట్‌లా, ఒక ఏజెంట్ అవుట్‌పుట్ ఆధారంగా వర్క్‌ఫ్లో వేర్వేరు మార్గాలను అనుసరిస్తుంది.

## 2\. Microsoft Agent Framework Workflow నిర్మాణం

Agent Framework వర్క్‌ఫ్లో వ్యవస్థ అనేది అనేక ఏజెంట్ల మధ్య సంక్లిష్ట పరస్పర చర్యలను నిర్వహించడానికి రూపొందించిన అధునాతన ఆర్కెస్ట్రేషన్ ఇంజిన్. ఇది [Pregel-శైలి అమలు నమూనా](https://kowshik.github.io/JPregel/pregel_paper.pdf)ను ఉపయోగించే గ్రాఫ్-ఆధారిత నిర్మాణంపై నిర్మించబడింది; ఇందులో ప్రాసెసింగ్ "supersteps" అని పిలిచే సమకాలీకరించిన దశల్లో జరుగుతుంది.

### ప్రధాన కాంపోనెంట్‌లు

ఈ నిర్మాణంలో మూడు ప్రధాన భాగాలు ఉన్నాయి:

1.  **ఎగ్జిక్యూటర్‌లు**: ఇవి ప్రాథమిక ప్రాసెసింగ్ యూనిట్‌లు. మా ఉదాహరణల్లో, `Agent` అనేది ఒక రకమైన ఎగ్జిక్యూటర్. ప్రతి ఎగ్జిక్యూటర్‌లో అనేక మెసేజ్ హ్యాండ్లర్‌లు ఉండవచ్చు; అందుకున్న మెసేజ్ రకాన్ని బట్టి అవి స్వయంచాలకంగా ప్రారంభమవుతాయి.
2.  **ఎడ్జ్‌లు**: ఎగ్జిక్యూటర్‌ల మధ్య మెసేజ్‌లు వెళ్లే మార్గాన్ని ఇవి నిర్వచిస్తాయి. ఎడ్జ్‌లకు షరతులు ఉండవచ్చు, తద్వారా వర్క్‌ఫ్లో గ్రాఫ్‌లో సమాచారాన్ని డైనమిక్‌గా దారి మళ్లించవచ్చు.
3.  **వర్క్‌ఫ్లో**: ఈ కాంపోనెంట్ మొత్తం ప్రక్రియను ఆర్కెస్ట్రేట్ చేస్తుంది; ఎగ్జిక్యూటర్‌లు, ఎడ్జ్‌లు, అలాగే మొత్తం అమలు ప్రవాహాన్ని నిర్వహిస్తుంది. మెసేజ్‌లు సరైన క్రమంలో ప్రాసెస్ అయ్యేలా చూసి, పరిశీలన సౌలభ్యం కోసం ఈవెంట్‌లను స్ట్రీమ్ చేస్తుంది.

*వర్క్‌ఫ్లో వ్యవస్థలోని ప్రధాన కాంపోనెంట్‌లను చూపించే రేఖాచిత్రం.*

ఈ నిర్మాణం క్రమానుగత చైన్‌లు, సమాంతర ప్రాసెసింగ్ కోసం fan-out/fan-in, షరతులతో కూడిన ప్రవాహాల కోసం switch-case లాజిక్ వంటి ప్రాథమిక నమూనాలను ఉపయోగించి దృఢమైన, విస్తరించగల అప్లికేషన్‌లను నిర్మించడానికి వీలు కల్పిస్తుంది.

## 3\. ఆచరణాత్మక ఉదాహరణలు, కోడ్ విశ్లేషణ

ఇప్పుడు, ఫ్రేమ్‌వర్క్‌ను ఉపయోగించి విభిన్న వర్క్‌ఫ్లో నమూనాలను ఎలా అమలు చేయాలో పరిశీలిద్దాం. ప్రతి ఉదాహరణ కోసం Python, .NET కోడ్‌లను చూద్దాం.

### సందర్భం 1: ప్రాథమిక క్రమానుగత వర్క్‌ఫ్లో

ఇది అత్యంత సరళమైన నమూనా; ఇందులో ఒక ఏజెంట్ అవుట్‌పుట్‌ను నేరుగా మరొకదానికి పంపిస్తారు. మా సందర్భంలో, హోటల్ `FrontDesk` ఏజెంట్ ప్రయాణ సిఫార్సు చేస్తుంది, దాన్ని `Concierge` ఏజెంట్ సమీక్షిస్తుంది.

*ప్రాథమిక FrontDesk -\> Concierge వర్క్‌ఫ్లో రేఖాచిత్రం.*

#### సందర్భ నేపథ్యం

పారిస్‌లో ఏమి చూడాలని ఒక ప్రయాణికుడు సిఫార్సు అడుగుతాడు.

1.  సంక్షిప్తతకు ప్రాధాన్యతనిచ్చే `FrontDesk` ఏజెంట్, Louvre Museumను సందర్శించమని సూచిస్తుంది.
2.  ప్రామాణిక అనుభవాలకు ప్రాధాన్యతనిచ్చే `Concierge` ఏజెంట్ ఈ సూచనను అందుకుంటుంది. అది సిఫార్సును సమీక్షించి, మరింత స్థానికమైన, పర్యాటకులు తక్కువగా వెళ్లే ప్రత్యామ్నాయాన్ని సూచిస్తూ అభిప్రాయాన్ని అందిస్తుంది.

#### Python అమలు విశ్లేషణ

Python ఉదాహరణలో, ముందుగా నిర్దిష్ట సూచనలతో రెండు ఏజెంట్‌లను నిర్వచించి సృష్టిస్తాము.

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

తర్వాత, గ్రాఫ్‌ను నిర్మించడానికి `WorkflowBuilder` ఉపయోగించబడుతుంది. `front_desk_agent`ను ప్రారంభ బిందువుగా సెట్ చేసి, దాని అవుట్‌పుట్‌ను `reviewer_agent`తో అనుసంధానించడానికి ఒక ఎడ్జ్ సృష్టిస్తాము.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

చివరగా, ప్రారంభ వినియోగదారు ప్రాంప్ట్‌తో వర్క్‌ఫ్లో అమలు చేయబడుతుంది.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) అమలు విశ్లేషణ

.NET అమలు కూడా దాదాపు ఇదే తర్కాన్ని అనుసరిస్తుంది. ముందుగా, ఏజెంట్‌ల పేర్లు, సూచనల కోసం స్థిరాంకాలు నిర్వచిస్తారు.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET ఏజెంట్‌లు Microsoft Foundry ప్రాజెక్ట్‌లోని మోడల్-ఆధారిత Responses క్లయింట్‌ను పంచుకుంటాయి. `WorkflowBuilder` ఫ్రంట్ డెస్క్ సిఫార్సును సమీక్షకుడికి పంపిస్తుంది.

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

ఆ తర్వాత, వినియోగదారు సందేశంతో వర్క్‌ఫ్లోను అమలు చేసి, ఫలితాలను తిరిగి స్ట్రీమ్ చేస్తారు.

### సందర్భం 2: బహుళ-దశల క్రమానుగత వర్క్‌ఫ్లో

ఈ నమూనా మరిన్ని ఏజెంట్‌లను చేర్చేలా ప్రాథమిక క్రమాన్ని విస్తరిస్తుంది. అనేక దశల మెరుగుదల లేదా రూపాంతరం అవసరమయ్యే ప్రక్రియలకు ఇది అనువైనది.

#### సందర్భ నేపథ్యం

ఒక వినియోగదారు గదిలోని చిత్రాన్ని అందించి, ఫర్నిచర్ ధరల అంచనాను అడుగుతారు.

1.  **అమ్మకాల-ఏజెంట్**: చిత్రంలోని ఫర్నిచర్ వస్తువులను గుర్తించి, జాబితాను రూపొందిస్తుంది.
2.  **ధరల-ఏజెంట్**: వస్తువుల జాబితాను తీసుకుని, బడ్జెట్, మధ్యస్థ ధర, ప్రీమియం ఎంపికలతో సహా వివరణాత్మక ధరల విభజనను అందిస్తుంది.
3.  **ధరల అంచనా-ఏజెంట్**: ధరలు జోడించిన జాబితాను అందుకుని, దాన్ని Markdownలోని అధికారిక ధరల అంచనా పత్రంగా రూపొందిస్తుంది.

*Sales -\> Price -\> Quote వర్క్‌ఫ్లో రేఖాచిత్రం.*

#### Python అమలు విశ్లేషణ

ప్రత్యేక పాత్ర కలిగిన మూడు ఏజెంట్‌లను నిర్వచిస్తారు. చైన్‌ను సృష్టించడానికి `add_edge` ఉపయోగించి వర్క్‌ఫ్లో నిర్మించబడుతుంది: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

ఇన్‌పుట్‌లో టెక్స్ట్, చిత్రం URI రెండూ ఉండే `ChatMessage` ఉంటుంది. తుది ధరల అంచనా రూపొందే వరకు క్రమంలోని ప్రతి ఏజెంట్ అవుట్‌పుట్‌ను తదుపరి ఏజెంట్‌కు పంపించే పనిని ఫ్రేమ్‌వర్క్ నిర్వహిస్తుంది.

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

#### .NET (C\#) అమలు విశ్లేషణ

.NET ఉదాహరణ Python సంస్కరణను పోలి ఉంటుంది. మూడు ఏజెంట్‌లను (`salesAgent`, `priceAgent`, `quoteAgent`) సృష్టిస్తారు. `WorkflowBuilder` వాటిని క్రమానుగతంగా అనుసంధానిస్తుంది.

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

చిత్రం డేటా (బైట్‌ల రూపంలో), టెక్స్ట్ ప్రాంప్ట్ రెండింటితో వినియోగదారు సందేశాన్ని రూపొందిస్తారు. `InProcessExecution.RunStreamingAsync` మెథడ్ వర్క్‌ఫ్లోను ప్రారంభిస్తుంది; స్ట్రీమ్ నుంచి తుది అవుట్‌పుట్‌ను సేకరిస్తారు.

### సందర్భం 3: సమాంతర వర్క్‌ఫ్లో

సమయం ఆదా చేసేందుకు పనులను ఒకేసారి చేయగలిగినప్పుడు ఈ నమూనా ఉపయోగిస్తారు. ఇది అనేక ఏజెంట్‌లకు "fan-out" చేయడం, ఫలితాలను సమీకరించడానికి "fan-in" చేయడం కలిగి ఉంటుంది.

#### సందర్భ నేపథ్యం

సియాటిల్‌కు ఒక ప్రయాణాన్ని ప్లాన్ చేయమని వినియోగదారు అడుగుతారు.

1.  **పంపిణీదారు (Fan-Out)**: వినియోగదారు అభ్యర్థనను ఒకేసారి రెండు ఏజెంట్‌లకు పంపిస్తారు.
2.  **పరిశోధక-ఏజెంట్**: డిసెంబర్‌లో సియాటిల్ పర్యటనకు సంబంధించిన ఆకర్షణలు, వాతావరణం, ముఖ్యమైన అంశాలను పరిశోధిస్తుంది.
3.  **ప్రణాళిక-ఏజెంట్**: స్వతంత్రంగా, రోజువారీ వివరాలతో కూడిన ప్రయాణ ప్రణాళికను రూపొందిస్తుంది.
4.  **సమీకర్త (Fan-In)**: పరిశోధకుడు, ప్రణాళికకర్త ఇద్దరి అవుట్‌పుట్‌లను సేకరించి, తుది ఫలితంగా కలిపి అందిస్తారు.

*పరిశోధకుడు, ప్రణాళికకర్తల సమాంతర వర్క్‌ఫ్లో రేఖాచిత్రం.*

#### Python అమలు విశ్లేషణ

రెండు ఏజెంట్‌లకు ఒకే అభ్యర్థనను పంపడానికి నోట్‌బుక్ `InputDispatcher` ఎగ్జిక్యూటర్‌ను ఉపయోగిస్తుంది. `WorkflowBuilder` ఆ సందేశాన్ని రెండింటికీ పంపించి, రెండు ఏజెంట్‌లనూ అవుట్‌పుట్ ఎగ్జిక్యూటర్‌లుగా నిర్దేశిస్తుంది:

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

రెండు ఏజెంట్‌లూ అసలు అభ్యర్థనను స్వతంత్రంగా అందుకుంటాయి. ప్రణాళికకర్త ఆ అభ్యర్థన ఆధారంగా ప్రయాణ ప్రణాళికను రూపొందిస్తుంది; ఈ గ్రాఫ్‌లో అది పరిశోధకుడి ప్రతిస్పందనను ఉపయోగించదు. ప్రతి సమాధానానికి దాని `event.executor_id`ను జతచేయడానికి వర్క్‌ఫ్లో అవుట్‌పుట్ ఈవెంట్‌లను స్ట్రీమ్ చేయండి; పూర్తయ్యే క్రమం మారవచ్చు కాబట్టి, ప్రతిస్పందన స్థానాన్ని బట్టి అర్థం చేసుకోకండి.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

ప్రణాళికకర్త పరిశోధకుడి ఫలితాలను తప్పనిసరిగా ఉపయోగించాలంటే, fan-outకు బదులుగా క్రమానుగత ఎడ్జ్‌ను ఉపయోగించండి:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ప్రణాళికకర్త అమలు కావడానికి ముందు, క్రమానుగత గ్రాఫ్ పరిశోధకుడి అవుట్‌పుట్‌ను ప్రణాళికకర్తకు పంపిస్తుంది. ఈ నమూనా కోసం [క్రమానుగత వర్క్‌ఫ్లో ఉదాహరణ](#case-2-multi-step-sequential-workflow)ను చూడండి.

#### .NET (C\#) అమలు విశ్లేషణ

.NETలో, ఈ నమూనాకు మరింత స్పష్టమైన నిర్వచనం అవసరం. fan-out, fan-in లాజిక్‌ను నిర్వహించడానికి అనుకూల ఎగ్జిక్యూటర్‌లను (`ConcurrentStartExecutor`, `ConcurrentAggregationExecutor`) సృష్టిస్తారు.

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

ఆ తర్వాత `WorkflowBuilder` ఈ అనుకూల ఎగ్జిక్యూటర్‌లు, ఏజెంట్‌లతో గ్రాఫ్‌ను నిర్మించడానికి `AddFanOutEdge`, `AddFanInBarrierEdge`లను ఉపయోగిస్తుంది.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### సందర్భం 4: షరతులతో కూడిన వర్క్‌ఫ్లో

షరతులతో కూడిన వర్క్‌ఫ్లోలు శాఖలుగా విడిపోయే లాజిక్‌ను ప్రవేశపెడతాయి; మధ్యంతర ఫలితాలను బట్టి సిస్టమ్ వేర్వేరు మార్గాలను అనుసరించగలదు.

#### సందర్భ నేపథ్యం

ఈ వర్క్‌ఫ్లో సాంకేతిక ట్యుటోరియల్ సృష్టి, ప్రచురణను ఆటోమేట్ చేస్తుంది.

1.  **ప్రచారక-ఏజెంట్**: ఇచ్చిన రూపురేఖ, URLల ఆధారంగా ట్యుటోరియల్ ముసాయిదాను రాస్తుంది.
2.  **కంటెంట్ సమీక్షక-ఏజెంట్**: ముసాయిదాను సమీక్షిస్తుంది. పదాల సంఖ్య 200 పదాలకు మించి ఉందో లేదో తనిఖీ చేస్తుంది.
3.  **షరతులతో కూడిన శాఖ**:
      * **ఆమోదించబడితే (`Yes`)**: వర్క్‌ఫ్లో `Publisher-Agent`కు కొనసాగుతుంది.
      * **తిరస్కరించబడితే (`No`)**: వర్క్‌ఫ్లో ఆగి, తిరస్కరణకు గల కారణాన్ని అవుట్‌పుట్ చేస్తుంది.
4.  **ప్రచురణకర్త-ఏజెంట్**: ముసాయిదా ఆమోదించబడితే, ఈ ఏజెంట్ కంటెంట్‌ను Markdown ఫైల్‌లో భద్రపరుస్తుంది.

#### Python అమలు విశ్లేషణ

ఈ ఉదాహరణ షరతులతో కూడిన లాజిక్‌ను అమలు చేయడానికి `select_targets` అనే అనుకూల ఫంక్షన్‌ను ఉపయోగిస్తుంది. ఈ ఫంక్షన్‌ను `add_multi_selection_edge_group`కు పంపించి, సమీక్షకుడి అవుట్‌పుట్‌లోని `review_result` ఫీల్డ్ ఆధారంగా వర్క్‌ఫ్లోను దారి మళ్లిస్తుంది.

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

ఏజెంట్‌ల నుంచి వచ్చిన JSON అవుట్‌పుట్‌ను పార్స్ చేసి, ఎంపిక ఫంక్షన్ పరిశీలించగల గట్టిగా టైప్ చేసిన ఆబ్జెక్ట్‌లుగా మార్చడానికి `to_reviewer_result` వంటి అనుకూల ఎగ్జిక్యూటర్‌లను ఉపయోగిస్తారు.

#### .NET (C\#) అమలు విశ్లేషణ

.NETలో, ముసాయిదా రచయిత ప్రాజెక్ట్‌లోని Grounding with Bing Search connectionను ఉపయోగిస్తుంది. సమీక్షకుడి నిర్మిత ప్రతిస్పందన `ReviewResult`గా మారుతుంది; టైప్ చేసిన ఎడ్జ్ షరతులు Code Interpreter ప్రచురణకర్తను లేదా సవరణ నోటీసును ఎంచుకుంటాయి.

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

`Yes` మాత్రమే `publishExecutor`కు చేరుతుంది; `No` కారణం, ముసాయిదాను సవరణ కోసం తిరిగి పంపిస్తుంది. సమీక్ష ఎగ్జిక్యూటర్ ఇతర విలువలన్నింటినీ తిరస్కరిస్తుంది.

## ముగింపు

సంక్లిష్ట బహుళ-ఏజెంట్ సిస్టమ్‌లను ఆర్కెస్ట్రేట్ చేయడానికి Microsoft Agent Framework Workflow దృఢమైన, సౌకర్యవంతమైన పునాదిని అందిస్తుంది. దాని గ్రాఫ్-ఆధారిత నిర్మాణం, ప్రధాన కాంపోనెంట్‌లను ఉపయోగించడం ద్వారా, డెవలపర్‌లు Python, .NET రెండింటిలోనూ అధునాతన వర్క్‌ఫ్లోలను రూపొందించి అమలు చేయగలరు. మీ అప్లికేషన్‌కు సరళమైన క్రమానుగత ప్రాసెసింగ్, సమాంతర అమలు లేదా డైనమిక్ షరతులతో కూడిన లాజిక్ అవసరమైనా, శక్తివంతమైన, విస్తరించగల, టైప్-సురక్షితమైన AI-ఆధారిత పరిష్కారాలను నిర్మించడానికి ఈ ఫ్రేమ్‌వర్క్ అవసరమైన సాధనాలను అందిస్తుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->