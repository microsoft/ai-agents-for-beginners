# Microsoft Agent Framework‌ను అన్వేషించడం

![Agent Framework](../../../translated_images/te/lesson-14-thumbnail.90df0065b9d234ee.webp)

### పరిచయం

ఈ పాఠంలో ఇవి తెలుసుకుంటారు:

- Microsoft Agent Framework: ముఖ్య లక్షణాలు మరియు ప్రయోజనాలు  
- Microsoft Agent Framework‌లోని కీలక భావనలను అన్వేషించడం
- అధునాతన MAF నమూనాలు: వర్క్‌ఫ్లోలు, మిడిల్‌వేర్ మరియు మెమరీ

## అభ్యసన లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు వీటిని చేయగలరు:

- Microsoft Agent Framework‌ను ఉపయోగించి ఉత్పత్తి-సిద్ధమైన AI ఏజెంట్‌లను రూపొందించడం
- మీ Agentic వినియోగ సందర్భాలకు Microsoft Agent Framework‌లోని ప్రధాన లక్షణాలను వర్తింపజేయడం
- వర్క్‌ఫ్లోలు, మిడిల్‌వేర్ మరియు పరిశీలనీయత వంటి అధునాతన నమూనాలను ఉపయోగించడం

## కోడ్ నమూనాలు 

కోడ్ నమూనాలు [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ఈ రిపాజిటరీలో `xx-python-agent-framework` మరియు `xx-dotnet-agent-framework` ఫైళ్ల కింద కనిపిస్తాయి.

## Microsoft Agent Framework‌ను అర్థం చేసుకోవడం

![Framework పరిచయం](../../../translated_images/te/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ఏజెంట్‌లను రూపొందించడానికి Microsoft అందించే ఏకీకృత ఫ్రేమ్‌వర్క్. ఉత్పత్తి మరియు పరిశోధన పరిసరాల్లో కనిపించే విభిన్న agentic వినియోగ సందర్భాలకు ఇది అనువైన పరిష్కారాలను అందిస్తుంది. ఉదాహరణకు:

- **క్రమానుగత ఏజెంట్ ఆర్కెస్ట్రేషన్** దశలవారీ వర్క్‌ఫ్లోలు అవసరమైన సందర్భాల్లో.
- **సమాంతర ఆర్కెస్ట్రేషన్** ఏజెంట్‌లు ఒకే సమయంలో పనులను పూర్తి చేయాల్సిన సందర్భాల్లో.
- **గ్రూప్ చాట్ ఆర్కెస్ట్రేషన్** ఏజెంట్‌లు ఒక పనిపై కలిసి పనిచేయగల సందర్భాల్లో.
- **హ్యాండ్ఆఫ్ ఆర్కెస్ట్రేషన్** ఉపపనులు పూర్తయ్యే కొద్దీ ఏజెంట్‌లు పనిని ఒకరి నుంచి మరొకరికి అప్పగించే సందర్భాల్లో.
- **మాగ్నెటిక్ ఆర్కెస్ట్రేషన్** మేనేజర్ ఏజెంట్ ఒక పనుల జాబితాను రూపొందించి సవరించడంతోపాటు, పనిని పూర్తి చేయడానికి ఉపఏజెంట్‌ల సమన్వయాన్ని నిర్వహించే సందర్భాల్లో.

ఉత్పత్తి పరిసరాల్లో AI ఏజెంట్‌లను అందించడానికి MAF ఈ క్రింది లక్షణాలను కూడా కలిగి ఉంది:

- **పరిశీలనీయత** OpenTelemetryను ఉపయోగించడం ద్వారా, AI ఏజెంట్ చేసే ప్రతి చర్యను—టూల్ వినియోగం, ఆర్కెస్ట్రేషన్ దశలు, రీజనింగ్ ప్రవాహాలు సహా—ట్రేస్ చేయవచ్చు; Microsoft Foundry డాష్‌బోర్డ్‌ల ద్వారా పనితీరును పర్యవేక్షించవచ్చు.
- **భద్రత** ఏజెంట్‌లను Microsoft Foundryలో నేరుగా హోస్ట్ చేయడం ద్వారా ఇది సాధ్యమవుతుంది. ఇందులో పాత్ర-ఆధారిత యాక్సెస్, ప్రైవేట్ డేటా నిర్వహణ, అంతర్నిర్మిత కంటెంట్ భద్రత వంటి నియంత్రణలు ఉంటాయి.
- **పునరుద్ధరణ సామర్థ్యం** Agent threadలు, వర్క్‌ఫ్లోలు నిలిపివేయబడవచ్చు, తిరిగి ప్రారంభించబడవచ్చు, లోపాల నుంచి కోలుకోవచ్చు; దీనివల్ల దీర్ఘకాలం నడిచే ప్రక్రియలు సాధ్యమవుతాయి.
- **నియంత్రణ** మానవ ఆమోదం అవసరమైన పనులను గుర్తించే విధంగా, మానవుల భాగస్వామ్యంతో సాగే వర్క్‌ఫ్లోలకు మద్దతు ఉంది.

Microsoft Agent Framework పరస్పర అనుకూలతపైనా దృష్టి సారిస్తుంది:

- **క్లౌడ్-నిరపేక్షంగా ఉండటం** - ఏజెంట్‌లు కంటైనర్‌లలో, ఆన్-ప్రెమైస్‌లో, అలాగే విభిన్న క్లౌడ్‌లలో నడుస్తాయి.
- **ప్రొవైడర్-నిరపేక్షంగా ఉండటం** - Azure OpenAI, OpenAI సహా మీకు నచ్చిన SDK ద్వారా ఏజెంట్‌లను సృష్టించవచ్చు.
- **ఓపెన్ ప్రమాణాలను సమగ్రపరచడం** - ఏజెంట్‌లు Agent-to-Agent వంటి ప్రోటోకాల్‌లను(A2A) మరియు Model Context Protocol వంటి ప్రోటోకాల్‌లను (MCP) ఇతర ఏజెంట్‌లు, టూల్‌లను కనుగొని ఉపయోగించడానికి వినియోగించవచ్చు.
- **ప్లగిన్‌లు మరియు కనెక్టర్‌లు** Microsoft Fabric, SharePoint, Pinecone, Qdrant వంటి డేటా మరియు మెమరీ సేవలకు కనెక్షన్‌లను ఏర్పాటు చేయవచ్చు.

Microsoft Agent Framework‌లోని కొన్ని ప్రధాన భావనలకు ఈ లక్షణాలు ఎలా వర్తిస్తాయో చూద్దాం.

మీ Microsoft Agent Framework కోడ్‌ను స్థానికంగా నడపండి, Microsoft Foundryలో హోస్ట్ చేసిన ఏజెంట్‌గా అమలు చేయండి లేదా Foundry prompt agent‌కు కనెక్ట్ చేయండి. Prompt agent‌ను ఉపయోగిస్తే Foundry ఆ ఏజెంట్ ఆర్కెస్ట్రేషన్‌ను నడుపుతుంది; హోస్ట్ చేసిన ఏజెంట్‌ను అమలు చేస్తే, Foundry హోస్టింగ్‌ను నిర్వహిస్తుండగా ఆర్కెస్ట్రేషన్ మీ కోడ్ ఆధీనంలో ఉంటుంది. వీటిని సమీక్షించండి: [పాఠం 02లో Microsoft ఏజెంట్ రకాల సంక్షిప్త అవలోకనం](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) మీ ఫ్రేమ్‌వర్క్ ఎంపికను మీ రన్‌టైమ్, హోస్టింగ్ ఎంపికల నుంచి వేరుగా పరిగణించడానికి.

## Microsoft Agent Framework‌లోని కీలక భావనలు

### ఏజెంట్‌లు

![Agent Framework](../../../translated_images/te/agent-components.410a06daf87b4fef.webp)

**ఏజెంట్‌లను సృష్టించడం**

ఇన్‌ఫరెన్స్ సేవను నిర్వచించడం ద్వారా ఏజెంట్‌ను సృష్టిస్తారు (LLM ప్రొవైడర్), AI ఏజెంట్ అనుసరించాల్సిన సూచనల
సమూహం, అలాగే కేటాయించిన `name`.
కోర్సు డిపెండెన్సీలను ఇన్‌స్టాల్ చేసి, మీ Microsoft Foundry ప్రాజెక్ట్‌ను కాన్ఫిగర్ చేయండి
దీని ద్వారా [కోర్సు సెటప్ మార్గదర్శిని](../00-course-setup/README.md) వీటిని అమలు చేయడానికి
ఈ ఉదాహరణలు.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

స్వతంత్ర Azure OpenAI ఎండ్‌పాయింట్ కోసం, చూడండి: [పాఠం 2 Azure OpenAI నమూనా](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Frameworkలో రెండు OpenAI క్లయింట్‌లు కూడా ఉన్నాయి. వాటి మధ్య తేడా అవి పిలిచే
APIలో ఉంటుంది:

• **`OpenAIChatClient`**: Responses APIని ఉపయోగిస్తుంది; ఏజెంట్‌లు, టూల్‌ల కోసం ఈ కోర్సు ఉపయోగించే కొత్త API ఇది.

• **`OpenAIChatCompletionClient`**: Chat Completions APIని ఉపయోగిస్తుంది; “సందేశాలు పంపి, ప్రతిస్పందన పొందే” పాత API ఇది. ఇప్పటికే ఉన్న అనేక యాప్‌లు ఇప్పటికీ దీన్నే ఉపయోగిస్తాయి.

ఈ కోర్సులో, రెండు క్లయింట్‌లూ Microsoft Foundryలోని మోడల్ డిప్లాయ్‌మెంట్‌కు కనెక్ట్ అవుతాయి. వీటికి అందించండి:
వాటికి `azure_endpoint` మరియు `credential`, వీటిని ఉపయోగించి `AZURE_OPENAI_ENDPOINT` మరియు
`AZURE_OPENAI_DEPLOYMENT` కోర్సు సెటప్ మార్గదర్శినిలోని విలువలు [కోర్సు సెటప్ మార్గదర్శిని](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

ఏది ఎంచుకోవాలో తెలియకపోతే, దీన్ని ఎంచుకోండి `OpenAIChatClient`. `model` విలువ మీ Foundry డిప్లాయ్‌మెంట్
పేరు, కాబట్టి అది OpenAIది కాకుండా
[Foundry మోడల్ రిటైర్మెంట్ షెడ్యూల్‌ను](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
అనుసరిస్తుంది.

OpenAI-అనుకూల Chat Completions ఎండ్‌పాయింట్ కోసం, దాని base URL, మోడల్‌ను పేర్కొనండి.
ఈ [MiniMax](https://platform.minimaxi.com/) ఉదాహరణకు ఇది కూడా అవసరం `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A ప్రోటోకాల్‌ను ఉపయోగించే రిమోట్ ఏజెంట్‌ల కోసం, చూడండి: [పాఠం 11 A2A నమూనా](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ఏజెంట్‌లను నడపడం**

ఉపయోగించండి `agent.run()` పూర్తి ప్రతిస్పందన కోసం. నవీకరణలు వచ్చినప్పుడే అందుకోవడానికి,
పైగా పునరావృతం చేయండి `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ప్రతి ఏజెంట్ రన్‌లో, ఈ వంటి పారామీటర్‌లను అనుకూలీకరించే ఎంపికలు కూడా ఉండవచ్చు: `max_tokens` ఏజెంట్ ఉపయోగించే `tools` ఆ ఏజెంట్ పిలవగల టూల్‌లు, అలాగే ఏజెంట్ కోసం ఉపయోగించే `model` మోడల్

వినియోగదారు పనిని పూర్తి చేయడానికి నిర్దిష్ట మోడల్‌లు లేదా టూల్‌లు అవసరమైనప్పుడు ఇది ఉపయోగకరంగా ఉంటుంది.

**టూల్‌లు**

ఏజెంట్‌ను నిర్వచించేటప్పుడే టూల్‌లను నిర్వచించవచ్చు:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

అలాగే ఏజెంట్‌ను నడిపేటప్పుడూ నిర్వచించవచ్చు:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**ఏజెంట్ సెషన్‌లు**

ఉపయోగించండి `agent.create_session()` ప్రతి రన్‌కు అదే సెషన్‌ను అందించి
వివిధ టర్న్‌లలో సంభాషణ స్థితిని కొనసాగించండి. సెషన్ లేని రన్ సందర్భాన్ని పంచుకోదు
తర్వాతి రన్‌తో.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ఆ తర్వాత, సెషన్‌ను తర్వాత ఉపయోగించేందుకు సీరియలైజ్ చేసి నిల్వ చేయవచ్చు:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ఏజెంట్ మిడిల్‌వేర్**

వినియోగదారుల పనులను పూర్తి చేయడానికి ఏజెంట్‌లు టూల్‌లు, LLMలతో పరస్పర చర్య చేస్తాయి. కొన్ని సందర్భాల్లో, ఈ పరస్పర చర్యల మధ్యలో చర్యలను అమలు చేయడం లేదా ట్రాక్ చేయడం మనకు అవసరం. ఏజెంట్ మిడిల్‌వేర్ ద్వారా ఇలా చేయవచ్చు:

*ఫంక్షన్ మిడిల్‌వేర్*

ఈ మిడిల్‌వేర్, ఏజెంట్ పిలవబోయే ఫంక్షన్ టూల్‌కు మరియు ఏజెంట్‌కు మధ్యలో ఒక చర్యను అమలు చేయడానికి వీలు కల్పిస్తుంది./ఉదాహరణకు, ఫంక్షన్ కాల్‌ను లాగ్ చేయాలనుకున్నప్పుడు దీన్ని ఉపయోగించవచ్చు.

కింది కోడ్‌లో `next` తర్వాతి మిడిల్‌వేర్‌ను లేదా అసలు ఫంక్షన్‌ను పిలవాలో నిర్ణయిస్తుంది.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*చాట్ మిడిల్‌వేర్*

ఈ మిడిల్‌వేర్, ఏజెంట్‌కు మరియు LLMకు పంపే అభ్యర్థనలకు మధ్యలో చర్యను అమలు చేయడానికి లేదా లాగ్ చేయడానికి వీలు కల్పిస్తుంది.

ఇందులో `messages` AI సేవకు పంపబడే సమాచారం వంటి ముఖ్యమైన వివరాలు ఉంటాయి.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**ఏజెంట్ మెమరీ**

లోని [ఏజెంట్ మెమరీ పాఠంలో](../13-agent-memory/README.md)మెమరీ ఎందుకు ముఖ్యమో మీరు చూశారు:
మీరు చెప్పిన విషయాలను ఏజెంట్ గుర్తుంచుకుంటుంది కాబట్టి, మీరు వాటిని మళ్లీ మళ్లీ చెప్పాల్సిన అవసరం ఉండదు.
Microsoft Agent Framework మెమరీ కోసం మూడు ప్రాథమిక భాగాలను అందిస్తుంది; ప్రతి ఒక్కటీ
ముందున్న దానిపై ఆధారపడి ఉంటుంది. ఈ మూడింటినీ ఒకేసారి ఉపయోగించాల్సిన అవసరం లేదు. సెషన్‌లతో ప్రారంభించి,
మీ ఏజెంట్‌కు అవసరమైనప్పుడు మిగతా వాటిని జోడించండి.

*సెషన్‌లతో స్వల్పకాలిక మెమరీ*

ఒక **సెషన్** ఒక సంభాషణ చరిత్రను నిల్వ చేస్తుంది. మీరు మాట్లాడుతున్నప్పుడు ఏజెంట్ దగ్గర
ఉండే నోట్‌ప్యాడ్‌లా దీన్ని భావించండి. పైన ఉన్న ఏజెంట్ సెషన్‌ల విభాగంలో సెషన్‌లను చూశారు:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

అదనంగా ఏమీ సెటప్ చేయాల్సిన అవసరం లేదు. Agent Framework సందేశాలను సెషన్‌లో
అంతర్నిర్మిత **చరిత్ర ప్రొవైడర్‌ను** (ఉపయోగించి)
నిల్వ చేస్తుంది. దాని పేరు `InMemoryHistoryProvider`. ఈ నోట్‌ప్యాడ్ మీ ప్రోగ్రామ్ నడుస్తున్నంతసేపే ఉంటుంది.

*సంభాషణను తర్వాతి కోసం భద్రపరచడం*

మీ యాప్ మళ్లీ ప్రారంభమైన తర్వాత సంభాషణను కొనసాగించాలంటే, సెషన్‌ను భద్రపరచి మళ్లీ లోడ్ చేయండి.
`to_dict()` చరిత్రతో సహా సెషన్‌ను JSONగా నిల్వ చేయగల సాధారణ డేటాగా మారుస్తుంది:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

పునరుద్ధరించిన సెషన్‌లో మునుపటి సందేశాలు ఇంకా ఉండటంతో, ఏజెంట్ “Lisbon” అని సమాధానం ఇవ్వగలదు.
నిజమైన యాప్‌లో, సాధారణంగా స్థానిక ఫైల్‌లో కాకుండా డేటాబేస్‌లో ప్రతి వినియోగదారుకు ఒక సెషన్‌ను
భద్రపరుస్తారు.

*సందర్భ ప్రొవైడర్‌లతో దీర్ఘకాలిక మెమరీ*

కొన్నిసార్లు, ఒక వాస్తవాన్ని వేర్వేరు *సంభాషణల* మధ్య కూడా ఏజెంట్ గుర్తుంచుకోవాలి; ఉదాహరణకు,
ప్రయాణికుడికి ఇష్టమైన సీటు. ఒక **సందర్భ ప్రొవైడర్** దీన్ని నిర్వహిస్తుంది. ఇది Agent Framework ప్రతి రన్‌లో పిలిచే
రెండు హుక్‌లతో కూడిన చిన్న క్లాస్:

• **`before_run`**: మోడల్‌ను పిలవడానికి ముందు నడుస్తుంది. “ఈ ప్రయాణికుడికి కిటికీ పక్కన సీటు ఇష్టం” వంటి ఏజెంట్ గుర్తుంచుకోవాల్సిన విషయాలను జోడించడానికి దీన్ని ఉపయోగించండి.

• **`after_run`**: మోడల్ సమాధానం ఇచ్చిన తర్వాత నడుస్తుంది. నిల్వ చేయదగిన కొత్త వాస్తవాలను గుర్తించడానికి దీన్ని ఉపయోగించండి.

ఒక రకమైన అభిరుచిని గుర్తుంచుకునే చిన్న ప్రొవైడర్ ఇక్కడ ఉంది:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

దీన్ని ఉపయోగించడానికి, ప్రొవైడర్‌ను దీనికి అందించండి: `as_agent()` అదే `client` ఈ పాఠం
ప్రారంభంలో మీరు సృష్టించిన

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

రెండో రన్ కొత్త సెషన్‌తో ప్రారంభమవుతుంది కాబట్టి, మొదటి సంభాషణను చూడలేదు. అయినప్పటికీ,
ఏజెంట్ కిటికీ పక్కన సీటును సూచిస్తుంది; ఎందుకంటే `before_run` నిల్వ చేసిన అభిరుచిని దాని సూచనలకు జోడించింది
. సెషన్‌లు మునుపటిలాగే పనిచేస్తాయి: మీరు మీ స్వంత ప్రొవైడర్‌ను అందించనంతవరకు, Agent Framework తన
అంతర్నిర్మిత చరిత్ర ప్రొవైడర్‌ను స్వయంచాలకంగా జోడిస్తుంది.

ఈ ఉదాహరణలో వినియోగదారులందరి అభిరుచులను మెమరీలో ఉంచుతుంది; నేర్చుకోవడానికి ఇది సరిపోతుంది.
నిజమైన యాప్‌లో, వాటిని డేటాబేస్‌లో ఒక్కో వినియోగదారుకు విడిగా భద్రపరుస్తారు. సిద్ధంగా ఉన్న మెమరీ సేవలనూ ఇదే విధంగా ప్లగ్ చేయవచ్చు.
ఉదాహరణకు, ఐచ్ఛికమైన `agent-framework-mem0` ప్యాకేజీ (ముందస్తు విడుదల
ఈ రచన సమయానికి) అందిస్తుంది `Mem0ContextProvider`, ఇది మెమరీలను ఇక్కడ నిల్వ చేస్తుంది:
[Mem0](../13-agent-memory/README.md#mem0).

**ఏజెంట్ పరిశీలనీయత**

నమ్మదగిన, నిర్వహించదగిన agentic వ్యవస్థలను నిర్మించడానికి పరిశీలనీయత ముఖ్యం. మెరుగైన పరిశీలనీయత కోసం MAF, ట్రేసింగ్ మరియు మీటర్‌లను అందించడానికి OpenTelemetryతో అనుసంధానమవుతుంది.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### వర్క్‌ఫ్లోలు

ఒక పనిని పూర్తి చేయడానికి ముందే నిర్వచించిన దశలతో కూడిన వర్క్‌ఫ్లోలను MAF అందిస్తుంది. ఆ దశల్లో భాగాలుగా AI ఏజెంట్‌లను కూడా చేర్చవచ్చు.

మెరుగైన నియంత్రణ ప్రవాహాన్ని అందించే విభిన్న భాగాలతో వర్క్‌ఫ్లోలు రూపొందుతాయి. వర్క్‌ఫ్లోలు వీటినీ సాధ్యం చేస్తాయి: **బహుళ-ఏజెంట్ ఆర్కెస్ట్రేషన్** మరియు **చెక్‌పాయింటింగ్** వర్క్‌ఫ్లో స్థితులను భద్రపరచడానికి.

వర్క్‌ఫ్లోలోని ప్రధాన భాగాలు:

**ఎగ్జిక్యూటర్‌లు**

ఎగ్జిక్యూటర్‌లు ఇన్‌పుట్ సందేశాలను స్వీకరించి, తమకు కేటాయించిన పనులను చేసి, ఆపై అవుట్‌పుట్ సందేశాన్ని రూపొందిస్తాయి. దీంతో పెద్ద పనిని పూర్తి చేసే దిశగా వర్క్‌ఫ్లో ముందుకు సాగుతుంది. ఎగ్జిక్యూటర్‌లు AI ఏజెంట్‌లు కావచ్చు లేదా అనుకూల లాజిక్ కావచ్చు.

**ఎడ్జ్‌లు**

వర్క్‌ఫ్లోలో సందేశాల ప్రవాహాన్ని నిర్వచించడానికి ఎడ్జ్‌లను ఉపయోగిస్తారు. అవి ఈ రకాలుగా ఉండవచ్చు:

*నేరుగా కలిపే ఎడ్జ్‌లు* - ఎగ్జిక్యూటర్‌ల మధ్య సరళమైన ఒకటి-నుంచి-ఒకటి కనెక్షన్‌లు:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*షరతులతో కూడిన ఎడ్జ్‌లు* - నిర్దిష్ట షరతు నెరవేరిన తర్వాత సక్రియమవుతాయి. ఉదాహరణకు, హోటల్ గదులు అందుబాటులో లేకపోతే, ఒక ఎగ్జిక్యూటర్ ఇతర ఎంపికలను సూచించవచ్చు.

*Switch-case ఎడ్జ్‌లు* - నిర్వచించిన షరతుల ఆధారంగా సందేశాలను వేర్వేరు ఎగ్జిక్యూటర్‌లకు పంపుతాయి. ఉదాహరణకు, ప్రయాణికుడికి ప్రాధాన్య యాక్సెస్ ఉంటే, వారి పనులను మరో వర్క్‌ఫ్లో ద్వారా నిర్వహించవచ్చు.

*Fan-out ఎడ్జ్‌లు* - ఒక సందేశాన్ని అనేక లక్ష్యాలకు పంపుతాయి.

*Fan-in ఎడ్జ్‌లు* - వేర్వేరు ఎగ్జిక్యూటర్‌ల నుంచి వచ్చిన అనేక సందేశాలను సేకరించి, ఒక లక్ష్యానికి పంపుతాయి.

**ఈవెంట్‌లు**

వర్క్‌ఫ్లోల పరిశీలనీయతను మెరుగుపరచడానికి, అమలు సమయంలో ఈవెంట్‌లను MAF అంతర్నిర్మితంగా అందిస్తుంది:

- `WorkflowStartedEvent`  - వర్క్‌ఫ్లో అమలు ప్రారంభమవుతుంది
- `WorkflowOutputEvent` - వర్క్‌ఫ్లో అవుట్‌పుట్‌ను ఉత్పత్తి చేస్తుంది
- `WorkflowErrorEvent` - వర్క్‌ఫ్లోలో లోపం ఎదురవుతుంది
- `ExecutorInvokeEvent`  - ఎగ్జిక్యూటర్ ప్రాసెసింగ్ ప్రారంభిస్తుంది
- `ExecutorCompleteEvent`  - ఎగ్జిక్యూటర్ ప్రాసెసింగ్ పూర్తి చేస్తుంది
- `RequestInfoEvent` - అభ్యర్థన పంపబడుతుంది

## అధునాతన MAF నమూనాలు

పై విభాగాల్లో Microsoft Agent Framework‌లోని కీలక భావనలు ఉన్నాయి. మరింత సంక్లిష్టమైన ఏజెంట్‌లను రూపొందించేటప్పుడు, ఈ అధునాతన నమూనాలను పరిగణించండి:

- **మిడిల్‌వేర్ కూర్పు**: అనేక మిడిల్‌వేర్ హ్యాండ్లర్‌లను గొలుసుగా అనుసంధానించండి (లాగింగ్, ఆథెంటికేషన్, రేట్-లిమిటింగ్) ఏజెంట్ ప్రవర్తనపై సూక్ష్మ నియంత్రణ కోసం ఫంక్షన్, చాట్ మిడిల్‌వేర్‌లను ఉపయోగించి.
- **వర్క్‌ఫ్లో చెక్‌పాయింటింగ్**: దీర్ఘకాలం నడిచే ఏజెంట్ ప్రక్రియలను భద్రపరచి, తిరిగి ప్రారంభించడానికి వర్క్‌ఫ్లో ఈవెంట్‌లు, సీరియలైజేషన్‌ను ఉపయోగించండి.
- **డైనమిక్ టూల్ ఎంపిక**: ప్రతి ప్రశ్నకు సంబంధిత టూల్‌లను మాత్రమే చూపించడానికి, టూల్ వివరణలపై RAGను MAF టూల్ రిజిస్ట్రేషన్‌తో కలపండి.
- **బహుళ-ఏజెంట్ హ్యాండ్ఆఫ్**: ప్రత్యేక నైపుణ్యం గల ఏజెంట్‌ల మధ్య హ్యాండ్ఆఫ్‌లను నిర్వహించడానికి వర్క్‌ఫ్లో ఎడ్జ్‌లు, షరతులతో కూడిన రూటింగ్‌ను ఉపయోగించండి.

## LangChainను హోస్ట్ చేయడం / Microsoft Foundryలో LangGraph ఏజెంట్‌లు

Microsoft Agent Framework అనేది **ఫ్రేమ్‌వర్క్‌ల మధ్య పరస్పర అనుకూలమైనది** — MAFతో రూపొందించిన ఏజెంట్లకే మీరు పరిమితం కావడం లేదు. ఇప్పటికే మీరు రూపొందించిన ఏజెంట్ **LangChain** లేదా **LangGraph**, దాన్ని **Microsoft Foundry హోస్ట్ చేసిన ఏజెంట్** గా అమలు చేయవచ్చు. అప్పుడు Foundry మీ కోసం రన్‌టైమ్, సెషన్‌లు, స్కేలింగ్, గుర్తింపు మరియు ప్రోటోకాల్ ఎండ్‌పాయింట్‌లను నిర్వహిస్తుంది; మీ ఏజెంట్ లాజిక్ మాత్రం LangGraphలోనే ఉంటుంది.

ఇది `langchain_azure_ai.agents.hosting` ప్యాకేజీ ద్వారా సాధ్యమవుతుంది. ఇది కంపైల్ చేసిన LangGraph గ్రాఫ్‌ను Foundry హోస్ట్ చేసిన ఏజెంట్లు ఉపయోగించే అదే ప్రోటోకాల్‌ల ద్వారా అందుబాటులో ఉంచుతుంది.

**1. హోస్టింగ్ ఎక్స్‌ట్రాను ఇన్‌స్టాల్ చేయండి:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ఈ `hosting` ఎక్స్‌ట్రా Foundry ప్రోటోకాల్ లైబ్రరీలను ఇన్‌స్టాల్ చేస్తుంది: `azure-ai-agentserver-responses` (OpenAIకి అనుకూలమైన `/responses` ఎండ్‌పాయింట్) మరియు `azure-ai-agentserver-invocations` (సాధారణ `/invocations` ఎండ్‌పాయింట్).

**2. హోస్టింగ్ ప్రోటోకాల్‌ను ఎంచుకోండి:**

| ప్రోటోకాల్ | హోస్ట్ క్లాస్ | ఎండ్‌పాయింట్ | ఎప్పుడు ఉపయోగించాలి |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAIకి అనుకూలమైన చాట్, స్ట్రీమింగ్, ప్రతిస్పందనల చరిత్ర మరియు సంభాషణ థ్రెడింగ్ కావాలనుకుంటే — సంభాషణాత్మక ఏజెంట్లకు ఇది సిఫార్సు చేయబడిన డిఫాల్ట్ ఎంపిక. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | మీకు అనుకూల JSON ఆకృతి, వెబ్‌హుక్ తరహా ఎండ్‌పాయింట్ లేదా సంభాషణేతర ప్రాసెసింగ్ అవసరమైనప్పుడు. |

ఎందుకంటే **Responses API అనేది Foundryలో ఏజెంట్-శైలి అభివృద్ధికి ప్రాథమిక API**, చాలా ఏజెంట్ల కోసం `ResponsesHostServer` తో ప్రారంభించండి.

**3. పర్యావరణ వేరియబుళ్లను కాన్ఫిగర్ చేయండి** (`az login` ముందుగా `DefaultAzureCredential` ప్రామాణీకరించగలదు):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

తర్వాత ఏజెంట్ Foundryలో హోస్ట్ చేసిన ఏజెంట్‌గా నడిచినప్పుడు, ప్లాట్‌ఫారమ్ `FOUNDRY_PROJECT_ENDPOINT` ను స్వయంచాలకంగా చొప్పిస్తుంది.

**4. Responses ప్రోటోకాల్ ద్వారా LangGraph ఏజెంట్‌ను అందుబాటులో ఉంచండి:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

దీన్ని స్థానికంగా `python main.py`తో నడిపి, ఆపై `http://localhost:8088/responses`.

**ముఖ్యమైన ప్రవర్తనలు:**

- **సంభాషణలు**: క్లయింట్లు `previous_response_id` లేదా ఒక `conversation` IDను పంపడం ద్వారా సంభాషణను కొనసాగిస్తారు. మీ గ్రాఫ్ LangGraph చెక్‌పాయింటర్‌తో కంపైల్ చేయబడితే, Foundry సంభాషణ స్థితిని చెక్‌పాయింట్‌కు అనుసంధానిస్తుంది (ప్రొడక్షన్‌లో శాశ్వత చెక్‌పాయింటర్‌ను ఉపయోగించండి; `MemorySaver` స్థానిక పరీక్షకు సరిపోతుంది).
- **మానవ జోక్యంతో కూడిన ప్రక్రియ**: మీ గ్రాఫ్ LangGraph `interrupt()`, `ResponsesHostServer` ను ఉపయోగిస్తే, పెండింగ్‌లో ఉన్న అంతరాయాన్ని Responses `function_call` / `mcp_approval_request` ఐటమ్‌గా అందిస్తుంది; సరిపోలే `function_call_output` / `mcp_approval_response`.
- **Foundryలో అమలు చేయండి**: ఈ స్థానిక `ResponsesHostServer` ఉదాహరణ ఒక్కటే Foundry అమలు టెంప్లేట్ కాదు. నిజమైన అమలు కోసం, ప్రస్తుత [హోస్ట్ చేసిన ఏజెంట్ త్వరితప్రారంభ మార్గదర్శిని](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)ను అనుసరించి, దాని LangChain/LangGraph మార్గాన్ని ఎంచుకుని, నిర్వహణలో ఉన్న [Foundry హోస్ట్ చేసిన ఏజెంట్ నమూనా](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ను ఉపయోగించండి. అమలుకు **Foundry Project Manager** పాత్రతో పాటు ప్రాజెక్ట్‌కు సంబంధించిన అదనపు ముందస్తు అవసరాలు ఉంటాయి; వనరులను సృష్టించే ముందు టెంప్లేట్‌ను పరిశీలించండి.

ఈ ఉదాహరణకు అమలు చేయగల స్థానిక సంస్కరణ [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)లో ఉంది. Invocations ప్రోటోకాల్, అనుకూల అభ్యర్థన స్కీమాలు మరియు సమస్య పరిష్కారంతో సహా LangGraph హోస్టింగ్‌పై పూర్తి మార్గదర్శిని కోసం, [LangGraph ఏజెంట్లను Foundry హోస్ట్ చేసిన ఏజెంట్లుగా హోస్ట్ చేయండి](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## కోడ్ నమూనాలు 

Microsoft Agent Framework కోసం కోడ్ నమూనాలు ఈ రిపాజిటరీలోని `xx-python-agent-framework` మరియు `xx-dotnet-agent-framework` ఫైళ్లలో లభిస్తాయి.

## Microsoft Agent Framework గురించి మరిన్ని ప్రశ్నలు ఉన్నాయా?

ఇతర అభ్యాసకులను కలవడానికి, ఆఫీస్ అవర్స్‌లో పాల్గొనడానికి, మీ AI ఏజెంట్ల ప్రశ్నలకు సమాధానాలు పొందడానికి [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) లో చేరండి.
## మునుపటి పాఠం

[AI ఏజెంట్ల కోసం మెమరీ](../13-agent-memory/README.md)

## తదుపరి పాఠం

[కంప్యూటర్ వినియోగ ఏజెంట్ల నిర్మాణం (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->