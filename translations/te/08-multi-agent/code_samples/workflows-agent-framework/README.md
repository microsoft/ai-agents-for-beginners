# Microsoft Agent Framework Workflowతో బహుళ-ఏజెంట్ అప్లికేషన్‌ల నిర్మాణం

ఈ ట్యుటోరియల్ Microsoft Agent Frameworkను ఉపయోగించి బహుళ-ఏజెంట్ అప్లికేషన్‌లను అర్థం చేసుకోవడం, నిర్మించడం గురించి మీకు మార్గనిర్దేశం చేస్తుంది. బహుళ-ఏజెంట్ సిస్టమ్‌ల ప్రధాన భావనలను పరిశీలించి, ఫ్రేమ్‌వర్క్‌లోని Workflow కాంపోనెంట్ నిర్మాణాన్ని తెలుసుకుని, విభిన్న వర్క్‌ఫ్లో నమూనాల కోసం Python మరియు .NET రెండింటిలోనూ ఆచరణాత్మక ఉదాహరణలను పరిశీలిస్తాము.

### షరతులతో కూడిన వర్క్‌ఫ్లో కోసం Microsoft Foundry ముందస్తు అవసరాలు

పాఠం 8లోని షరతులతో కూడిన వర్క్‌ఫ్లోకు Responses API, structured output, అలాగే నమూనాలో అంతర్నిర్మితమైన సాధనాలకు మద్దతిచ్చే deployment ఉన్న Foundry ప్రాజెక్ట్ అవసరం. దీనికి చెల్లింపు కలిగిన **Grounding with Bing Search** వనరు కూడా ప్రాజెక్ట్‌కు అనుసంధానమై ఉండాలి. సైన్ ఇన్ చేసిన గుర్తింపుకు ప్రాజెక్ట్‌లో **Foundry User** అనుమతి, అలాగే Bing కనెక్షన్‌ను ఉపయోగించే అనుమతి అవసరం. కనెక్షన్‌ను సృష్టించడానికి లేదా మార్చడానికి **Foundry Project Manager** అనుమతి ఉన్న ప్రాజెక్ట్ నిర్వాహకుడిని సంప్రదించండి. Azure సైన్-ఇన్ మరియు కనెక్షన్ సెటప్ కోసం [కోర్సు సెటప్](../../../00-course-setup/README.md) ను అనుసరించండి.

## 1\. బహుళ-ఏజెంట్ సిస్టమ్‌లను అర్థం చేసుకోవడం

AI Agent అనేది సాధారణ Large Language Model సామర్థ్యాలను మించిన వ్యవస్థ (LLM). ఇది తన పరిసరాలను గ్రహించి, నిర్ణయాలు తీసుకుని, నిర్దిష్ట లక్ష్యాలను సాధించడానికి చర్యలు చేపట్టగలదు. బహుళ-ఏజెంట్ సిస్టమ్‌లో, ఒక్క ఏజెంట్ ఒంటరిగా పరిష్కరించడానికి కష్టమైన లేదా అసాధ్యమైన సమస్యను పరిష్కరించేందుకు అనేక ఏజెంట్లు కలిసి పనిచేస్తాయి.

### సాధారణ అప్లికేషన్ సందర్భాలు

  * **సంక్లిష్ట సమస్యల పరిష్కారం**: ఒక పెద్ద పనిని చిన్న ఉపపనులుగా విభజించడం (ఉదా., సంస్థవ్యాప్త కార్యక్రమాన్ని ప్లాన్ చేయడం) వాటిని ప్రత్యేక నైపుణ్యాలున్న ఏజెంట్లు నిర్వహిస్తారు (ఉదా., బడ్జెట్ ఏజెంట్, లాజిస్టిక్స్ ఏజెంట్, మార్కెటింగ్ ఏజెంట్).
  * **వర్చువల్ సహాయకులు**: షెడ్యూలింగ్, పరిశోధన, బుకింగ్ వంటి పనులను ఇతర ప్రత్యేక ఏజెంట్లకు అప్పగించే ప్రధాన సహాయక ఏజెంట్.
  * **స్వయంచాలక కంటెంట్ సృష్టి**: ఒక ఏజెంట్ కంటెంట్ ముసాయిదా రాస్తుంది, మరొకటి దాని ఖచ్చితత్వం మరియు శైలిని సమీక్షిస్తుంది, మూడవది దాన్ని ప్రచురిస్తుంది.

### బహుళ-ఏజెంట్ నమూనాలు

బహుళ-ఏజెంట్ సిస్టమ్‌లను వాటి పరస్పర చర్యలను నిర్ణయించే అనేక నమూనాల్లో అమర్చవచ్చు:

  * **క్రమానుగత**: ఏజెంట్లు అసెంబ్లీ లైన్‌లా ముందే నిర్ణయించిన క్రమంలో పనిచేస్తాయి. ఒక ఏజెంట్ ఫలితం తర్వాతి ఏజెంట్‌కు ఇన్‌పుట్ అవుతుంది.
  * **సమాంతర**: ఏజెంట్లు ఒక పని యొక్క వేర్వేరు భాగాలపై సమాంతరంగా పనిచేస్తాయి; చివరలో వాటి ఫలితాలు సమీకరించబడతాయి.
  * **షరతులతో కూడిన**: ఏజెంట్ ఫలితాన్ని బట్టి వర్క్‌ఫ్లో వేర్వేరు మార్గాలను అనుసరిస్తుంది; ఇది if-then-else ప్రకటనను పోలి ఉంటుంది.

## 2\. Microsoft Agent Framework Workflow నిర్మాణం

Agent Framework యొక్క వర్క్‌ఫ్లో వ్యవస్థ అనేది బహుళ ఏజెంట్ల మధ్య సంక్లిష్ట పరస్పర చర్యలను నిర్వహించడానికి రూపొందించిన అధునాతన orchestration engine. ఇది [Pregel-శైలి అమలు నమూనాను](https://kowshik.github.io/JPregel/pregel_paper.pdf)ఉపయోగించే గ్రాఫ్-ఆధారిత నిర్మాణంపై రూపొందించబడింది; ఇందులో "supersteps" అని పిలిచే సమకాలీకరించిన దశల్లో ప్రాసెసింగ్ జరుగుతుంది.

### ప్రధాన భాగాలు

ఈ నిర్మాణంలో మూడు ప్రధాన భాగాలు ఉన్నాయి:

1.  **ఎగ్జిక్యూటర్లు**: ఇవే ప్రాథమిక ప్రాసెసింగ్ యూనిట్లు. మా ఉదాహరణల్లో, ఒక `Agent` అనేది ఒక రకమైన ఎగ్జిక్యూటర్. అందుకున్న సందేశం రకాన్ని బట్టి స్వయంచాలకంగా పిలవబడే బహుళ సందేశ హ్యాండ్లర్‌లు ప్రతి ఎగ్జిక్యూటర్‌లో ఉండవచ్చు.
2.  **ఎడ్జ్‌లు**: ఎగ్జిక్యూటర్ల మధ్య సందేశాలు వెళ్లే మార్గాన్ని ఇవి నిర్వచిస్తాయి. ఎడ్జ్‌లకు షరతులు ఉండవచ్చు; దాంతో వర్క్‌ఫ్లో గ్రాఫ్‌లో సమాచారాన్ని డైనమిక్‌గా మళ్లించవచ్చు.
3.  **వర్క్‌ఫ్లో**: ఈ భాగం ఎగ్జిక్యూటర్లు, ఎడ్జ్‌లు మరియు మొత్తం అమలు ప్రవాహాన్ని నిర్వహిస్తూ, ప్రక్రియ మొత్తాన్ని సమన్వయం చేస్తుంది. సందేశాలు సరైన క్రమంలో ప్రాసెస్ అయ్యేలా చూసి, పరిశీలన కోసం ఈవెంట్‌లను ప్రసారం చేస్తుంది.

*వర్క్‌ఫ్లో వ్యవస్థలోని ప్రధాన భాగాలను చూపించే రేఖాచిత్రం.*

ఈ నిర్మాణం క్రమానుగత గొలుసులు, ఫ్యాన్-అవుట్/సమాంతర ప్రాసెసింగ్ కోసం ఫ్యాన్-ఇన్, అలాగే షరతులతో కూడిన ప్రవాహాల కోసం switch-case లాజిక్ వంటి ప్రాథమిక నమూనాలను ఉపయోగించి దృఢమైన, విస్తరించగల అప్లికేషన్‌లను నిర్మించడానికి వీలు కల్పిస్తుంది.

## 3\. ఆచరణాత్మక ఉదాహరణలు మరియు కోడ్ విశ్లేషణ

ఇప్పుడు, ఫ్రేమ్‌వర్క్‌ను ఉపయోగించి విభిన్న వర్క్‌ఫ్లో నమూనాలను ఎలా అమలు చేయాలో పరిశీలిద్దాం. ప్రతి ఉదాహరణ కోసం Python మరియు .NET కోడ్‌లను చూద్దాం.

### ఉదాహరణ 1: ప్రాథమిక క్రమానుగత వర్క్‌ఫ్లో

ఇది అత్యంత సరళమైన నమూనా; ఇందులో ఒక ఏజెంట్ ఫలితం నేరుగా మరొక ఏజెంట్‌కు పంపబడుతుంది. మా సందర్భంలో, హోటల్ `FrontDesk` ఏజెంట్ ప్రయాణ సిఫార్సు చేస్తుంది; ఆ సిఫార్సును తర్వాత `Concierge` ఏజెంట్ సమీక్షిస్తుంది.

*ప్రాథమిక FrontDesk -\> Concierge వర్క్‌ఫ్లో రేఖాచిత్రం.*

#### సందర్భ వివరణ

పారిస్‌లో ఏదైనా ప్రదేశాన్ని సిఫార్సు చేయమని ఒక ప్రయాణికుడు అడుగుతాడు.

1.  సంక్షిప్తంగా సమాధానమిచ్చేలా రూపొందించిన `FrontDesk` ఏజెంట్, Louvre Museumను సందర్శించమని సూచిస్తుంది.
2.  నిజమైన స్థానిక అనుభవాలకు ప్రాధాన్యతనిచ్చే `Concierge` ఏజెంట్ ఈ సూచనను అందుకుంటుంది. అది సిఫార్సును సమీక్షించి, మరింత స్థానికమైన, పర్యాటకులు తక్కువగా వెళ్లే ప్రత్యామ్నాయాన్ని సూచిస్తూ అభిప్రాయాన్ని అందిస్తుంది.

#### Python అమలు విశ్లేషణ

Python ఉదాహరణలో, ముందుగా రెండు ఏజెంట్లను నిర్వచించి సృష్టిస్తాము; ఒక్కోదానికి నిర్దిష్ట సూచనలు ఉంటాయి.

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

తర్వాత, గ్రాఫ్‌ను నిర్మించడానికి `WorkflowBuilder` ను ఉపయోగిస్తారు. `front_desk_agent` వర్క్‌ఫ్లోను ప్రారంభించి, దాని ప్రతిస్పందనను `reviewer_agent`కు పంపుతుంది. సమీక్షకుడి ప్రతిస్పందనే వర్క్‌ఫ్లో ఫలితం.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

చివరగా, ప్రారంభ వినియోగదారు ప్రాంప్ట్‌తో వర్క్‌ఫ్లోను అమలు చేస్తారు.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) అమలు విశ్లేషణ

.NET అమలు కూడా దాదాపు ఇదే తర్కాన్ని అనుసరిస్తుంది. ముందుగా, ఏజెంట్ల పేర్లు మరియు సూచనల కోసం స్థిరాంకాలను నిర్వచిస్తారు.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET ఏజెంట్లు Microsoft Foundry ప్రాజెక్ట్‌ నుంచి మోడల్ ఆధారిత Responses clientను పంచుకుంటాయి. `WorkflowBuilder` front desk సిఫార్సును సమీక్షకుడికి మళ్లిస్తుంది.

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

ఆ తర్వాత వినియోగదారు సందేశంతో వర్క్‌ఫ్లోను అమలు చేసి, ఫలితాలను తిరిగి ప్రసారం చేస్తారు.

### ఉదాహరణ 2: బహుళ-దశల క్రమానుగత వర్క్‌ఫ్లో

ఈ నమూనా ప్రాథమిక క్రమానుగత ప్రక్రియలో మరిన్ని ఏజెంట్లను చేర్చుతుంది. అనేక దశల మెరుగుదల లేదా మార్పు అవసరమైన ప్రక్రియలకు ఇది అనువైనది.

#### సందర్భ వివరణ

ఒక గదిలోని ఫర్నిచర్ వివరణ లేదా చిత్రాన్ని ఆధారంగా చేసుకుని వినియోగదారు ధర అంచనా అడుగుతాడు.

1.  **Sales-Agent**: ఫర్నిచర్ వస్తువులను గుర్తించి, జాబితాను రూపొందిస్తుంది.
2.  **Price-Agent**: వస్తువుల జాబితాను తీసుకుని, తక్కువ బడ్జెట్, మధ్యస్థ ధర, ప్రీమియం ఎంపికలతో సహా వివరణాత్మక ధరల విభజనను అందిస్తుంది.
3.  **Quote-Agent**: ధరలతో కూడిన జాబితాను స్వీకరించి, Markdownలో అధికారిక ధర కోట్ పత్రంగా రూపొందిస్తుంది.

*Sales -\> Price -\> Quote వర్క్‌ఫ్లో రేఖాచిత్రం.*

#### Python అమలు విశ్లేషణ

ప్రత్యేక పాత్ర కలిగిన మూడు ఏజెంట్లను నిర్వచిస్తారు. గొలుసును సృష్టించడానికి వర్క్‌ఫ్లోను `add_edge` ఉపయోగించి నిర్మిస్తారు: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

ఇన్‌పుట్ గది యొక్క వచన వివరణ. ప్రతి ఏజెంట్ తన ప్రతిస్పందనను తదుపరి ఏజెంట్‌కు పంపుతుంది. Quote ఏజెంట్ ప్రతిస్పందనే వర్క్‌ఫ్లో ఫలితం.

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

#### .NET (C\#) అమలు విశ్లేషణ

.NET ఉదాహరణ Python సంస్కరణను పోలి ఉంటుంది. మూడు ఏజెంట్లు (`salesAgent`, `priceAgent`, `quoteAgent`) సృష్టించబడతాయి. `WorkflowBuilder` వాటిని క్రమానుగతంగా అనుసంధానిస్తుంది.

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

వినియోగదారు సందేశం చిత్ర డేటాతో (బైట్‌ల రూపంలో) మరియు వచన ప్రాంప్ట్‌తో రూపొందించబడుతుంది. `InProcessExecution.RunStreamingAsync` మెథడ్ వర్క్‌ఫ్లోను ప్రారంభిస్తుంది; చివరి ఫలితం ప్రసారంలో నుంచి సేకరించబడుతుంది.

### ఉదాహరణ 3: సమాంతర వర్క్‌ఫ్లో

సమయం ఆదా చేయడానికి పనులను ఒకేసారి నిర్వహించగలిగినప్పుడు ఈ నమూనాను ఉపయోగిస్తారు. ఇందులో బహుళ ఏజెంట్లకు "ఫ్యాన్-అవుట్" చేసి, ఫలితాలను సమీకరించడానికి "ఫ్యాన్-ఇన్" చేస్తారు.

#### సందర్భ వివరణ

సియాటిల్ ప్రయాణాన్ని ప్లాన్ చేయమని వినియోగదారుడు అడుగుతాడు.

1.  **డిస్పాచర్ (ఫ్యాన్-అవుట్)**: వినియోగదారి అభ్యర్థనను ఒకేసారి రెండు ఏజెంట్లకు పంపుతారు.
2.  **Researcher-Agent**: డిసెంబరులో సియాటిల్ పర్యటన కోసం ఆకర్షణలు, వాతావరణం, ముఖ్యమైన అంశాలపై పరిశోధిస్తుంది.
3.  **Plan-Agent**: రోజువారీగా వివరించిన ప్రయాణ ప్రణాళికను స్వతంత్రంగా రూపొందిస్తుంది.
4.  **సమీకర్త (ఫ్యాన్-ఇన్)**: పరిశోధకుడు మరియు ప్రణాళికకర్త ఇద్దరి ఫలితాలను సేకరించి, తుది ఫలితంగా కలిపి అందిస్తారు.

*సమాంతర Researcher మరియు Planner వర్క్‌ఫ్లో రేఖాచిత్రం.*

#### Python అమలు విశ్లేషణ

నోట్‌బుక్ ఒక `InputDispatcher` ఎగ్జిక్యూటర్‌ను ఉపయోగించి, అదే అభ్యర్థనను రెండు ఏజెంట్లకూ పంపుతుంది. `WorkflowBuilder` తర్వాత ఆ సందేశాన్ని ఫ్యాన్-అవుట్ చేసి, రెండు ఏజెంట్లనూ అవుట్‌పుట్ ఎగ్జిక్యూటర్లుగా నిర్దేశిస్తుంది:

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

రెండు ఏజెంట్లూ అసలు అభ్యర్థనను స్వతంత్రంగా అందుకుంటాయి. ఆ అభ్యర్థన ఆధారంగా ప్రణాళికకర్త ప్రయాణ ప్రణాళికను రూపొందిస్తుంది; ఈ గ్రాఫ్‌లో అది పరిశోధకుడి ప్రతిస్పందనను ఉపయోగించలేను. ప్రతి సమాధానానికి దాని `event.executor_id`ను జోడించడానికి వర్క్‌ఫ్లో అవుట్‌పుట్ ఈవెంట్‌లను ప్రసారం చేయండి; పూర్తయ్యే క్రమం మారవచ్చు కాబట్టి ప్రతిస్పందన స్థానాన్ని బట్టి అర్థం చేసుకోకండి.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

ప్రణాళికకర్త పరిశోధకుడి కనుగొన్న విషయాలను ఉపయోగించాల్సి ఉంటే, ఫ్యాన్-అవుట్‌కు బదులుగా క్రమానుగత ఎడ్జ్‌ను ఉపయోగించండి:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

క్రమానుగత గ్రాఫ్, ప్రణాళికకర్త పనిచేయడానికి ముందు పరిశోధకుడి ఫలితాన్ని దానికి పంపుతుంది. ఈ నమూనా కోసం [క్రమానుగత వర్క్‌ఫ్లో ఉదాహరణను](#case-2-multi-step-sequential-workflow) చూడండి.

#### .NET (C\#) అమలు విశ్లేషణ

.NETలో, ఈ నమూనాకు మరింత స్పష్టమైన నిర్వచనం అవసరం. ఫ్యాన్-అవుట్ మరియు ఫ్యాన్-ఇన్ లాజిక్‌ను నిర్వహించడానికి కస్టమ్ ఎగ్జిక్యూటర్లు (`ConcurrentStartExecutor` మరియు `ConcurrentAggregationExecutor`) సృష్టించబడతాయి.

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

ఆ తర్వాత `WorkflowBuilder` ను, అలాగే `AddFanOutEdge` ను `AddFanInBarrierEdge` ఉపయోగించి, ఈ కస్టమ్ ఎగ్జిక్యూటర్లు మరియు ఏజెంట్లతో గ్రాఫ్‌ను నిర్మిస్తుంది.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ఉదాహరణ 4: షరతులతో కూడిన వర్క్‌ఫ్లో

షరతులతో కూడిన వర్క్‌ఫ్లోలు శాఖలుగా విభజించే తర్కాన్ని పరిచయం చేస్తాయి; మధ్యంతర ఫలితాలను బట్టి వ్యవస్థ వేర్వేరు మార్గాలను అనుసరించడానికి వీలు కల్పిస్తాయి.

#### సందర్భ వివరణ

ఈ వర్క్‌ఫ్లో సాంకేతిక ట్యుటోరియల్‌ను రూపొందించి ప్రచురించే ప్రక్రియను స్వయంచాలకం చేస్తుంది.

1.  **Evangelist-Agent**: ఇచ్చిన అవుట్‌లైన్ మరియు URLల ఆధారంగా ట్యుటోరియల్ ముసాయిదాను రాస్తుంది.
2.  **ContentReviewer-Agent**: ముసాయిదాను సమీక్షిస్తుంది. పదాల సంఖ్య 200 పదాలకు మించిందో లేదో తనిఖీ చేస్తుంది.
3.  **షరతులతో కూడిన శాఖ**:
      * **ఆమోదమైతే (`Yes`)**: వర్క్‌ఫ్లో `Publisher-Agent`.
      * **తిరస్కరణైతే (`No`)**: వర్క్‌ఫ్లో ఆగి, తిరస్కరణ కారణాన్ని అవుట్‌పుట్‌గా ఇస్తుంది.
4.  **Publisher-Agent**: ముసాయిదా ఆమోదమైతే, ఈ ఏజెంట్ కంటెంట్‌ను Markdown ఫైల్‌లో భద్రపరుస్తుంది.

#### Python అమలు విశ్లేషణ

ఈ ఉదాహరణ షరతులతో కూడిన తర్కాన్ని అమలు చేయడానికి కస్టమ్ ఫంక్షన్‌ను `select_targets`ఉపయోగిస్తుంది. ఈ ఫంక్షన్‌ను `add_multi_selection_edge_group` కు అందించి, సమీక్షకుడి అవుట్‌పుట్‌లోని `review_result` ఫీల్డ్ ఆధారంగా వర్క్‌ఫ్లోను మళ్లిస్తుంది.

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

వంటి కస్టమ్ ఎగ్జిక్యూటర్లను `to_reviewer_result` ఏజెంట్ల JSON అవుట్‌పుట్‌ను పార్స్ చేసి, ఎంపిక ఫంక్షన్ పరిశీలించగల గట్టిగా టైప్ చేసిన ఆబ్జెక్టులుగా మార్చడానికి ఉపయోగిస్తారు.

#### .NET (C\#) అమలు విశ్లేషణ

.NETలో, ముసాయిదా రచయిత ప్రాజెక్ట్‌లోని Grounding with Bing Search కనెక్షన్‌ను ఉపయోగిస్తుంది. సమీక్షకుడి నిర్మిత ప్రతిస్పందన ఒక `ReviewResult`గా మారుతుంది; టైప్ చేసిన ఎడ్జ్ షరతులు Code Interpreter ప్రచురణకర్తను లేదా సవరణ నోటీసును ఎంచుకుంటాయి.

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

ఈ విలువ మాత్రమే `Yes` ను చేరుతుంది `publishExecutor`; `No` సవరణ కోసం కారణాన్ని, ముసాయిదాను తిరిగి పంపుతుంది. సమీక్ష ఎగ్జిక్యూటర్ ఇతర విలువలను తిరస్కరిస్తుంది.

## ముగింపు

Microsoft Agent Framework Workflow సంక్లిష్టమైన బహుళ-ఏజెంట్ సిస్టమ్‌లను సమన్వయం చేయడానికి దృఢమైన, అనువైన పునాదిని అందిస్తుంది. దీని గ్రాఫ్-ఆధారిత నిర్మాణం మరియు ప్రధాన భాగాలను ఉపయోగించి, డెవలపర్‌లు Python, .NET రెండింటిలోనూ అధునాతన వర్క్‌ఫ్లోలను రూపకల్పన చేసి అమలు చేయవచ్చు. మీ అప్లికేషన్‌కు సరళమైన క్రమానుగత ప్రాసెసింగ్, సమాంతర అమలు లేదా డైనమిక్ షరతులతో కూడిన తర్కం అవసరమైనా, శక్తివంతమైన, విస్తరించగల, టైప్-సురక్షిత AI ఆధారిత పరిష్కారాలను నిర్మించడానికి ఈ ఫ్రేమ్‌వర్క్ సాధనాలను అందిస్తుంది.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->