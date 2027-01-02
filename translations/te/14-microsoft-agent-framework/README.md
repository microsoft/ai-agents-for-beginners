# Microsoft Agent Framework‌ను అన్వేషించడం

![Agent Framework](../../../translated_images/te/lesson-14-thumbnail.90df0065b9d234ee.webp)

### పరిచయం

ఈ పాఠంలో చర్చించేవి:

- Microsoft Agent Framework‌ను అర్థం చేసుకోవడం: ముఖ్య లక్షణాలు మరియు ప్రయోజనాలు  
- Microsoft Agent Framework‌లోని ముఖ్య భావనలను అన్వేషించడం
- అధునాతన MAF నమూనాలు: వర్క్‌ఫ్లోలు, మిడిల్‌వేర్ మరియు మెమరీ

## అభ్యసన లక్ష్యాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు వీటిని చేయగలరు:

- Microsoft Agent Framework‌ను ఉపయోగించి ఉత్పత్తి-సిద్ధమైన AI ఏజెంట్‌లను రూపొందించడం
- మీ Agentic వినియోగ సందర్భాలకు Microsoft Agent Framework‌లోని ప్రధాన లక్షణాలను వర్తింపజేయడం
- వర్క్‌ఫ్లోలు, మిడిల్‌వేర్ మరియు పరిశీలనీయతతో సహా అధునాతన నమూనాలను ఉపయోగించడం

## కోడ్ నమూనాలు 

కోడ్ నమూనాలు [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ను ఈ రిపాజిటరీలో కనుగొనవచ్చు; అవి `xx-python-agent-framework` మరియు `xx-dotnet-agent-framework` ఫైళ్లలో ఉన్నాయి.

## Microsoft Agent Framework‌ను అర్థం చేసుకోవడం

![Framework పరిచయం](../../../translated_images/te/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ఏజెంట్‌లను రూపొందించడానికి Microsoft అందించే ఏకీకృత ఫ్రేమ్‌వర్క్. ఉత్పత్తి మరియు పరిశోధనా పరిసరాల్లో కనిపించే విభిన్న ఏజెంటిక్ వినియోగ సందర్భాలకు అనుగుణంగా పని చేసే సౌలభ్యాన్ని ఇది అందిస్తుంది. వాటిలో ఇవి ఉన్నాయి:

- **క్రమానుగత ఏజెంట్ ఆర్కెస్ట్రేషన్** దశలవారీ వర్క్‌ఫ్లోలు అవసరమైన సందర్భాల్లో.
- **సమాంతర ఆర్కెస్ట్రేషన్** ఏజెంట్‌లు ఒకేసారి పనులను పూర్తి చేయాల్సిన సందర్భాల్లో.
- **గ్రూప్ చాట్ ఆర్కెస్ట్రేషన్** ఒక పనిపై ఏజెంట్‌లు కలిసి పనిచేయగల సందర్భాల్లో.
- **హ్యాండ్ఆఫ్ ఆర్కెస్ట్రేషన్** ఉపపనులు పూర్తయ్యే కొద్దీ ఏజెంట్‌లు పనిని ఒకరి నుంచి మరొకరికి అప్పగించే సందర్భాల్లో.
- **మాగ్నెటిక్ ఆర్కెస్ట్రేషన్** మేనేజర్ ఏజెంట్ పనుల జాబితాను రూపొందించి, సవరించి, పనిని పూర్తి చేయడానికి ఉపఏజెంట్‌ల సమన్వయాన్ని నిర్వహించే సందర్భాల్లో.

ఉత్పత్తి పరిసరాల్లో AI ఏజెంట్‌లను అందించడానికి, MAF ఈ లక్షణాలను కూడా కలిగి ఉంది:

- **పరిశీలనీయత** OpenTelemetry వినియోగం ద్వారా ఇది సాధ్యమవుతుంది. AI ఏజెంట్ చేసే ప్రతి చర్యను—సాధనాల వినియోగం, ఆర్కెస్ట్రేషన్ దశలు, తర్క ప్రక్రియలు, Microsoft Foundry డాష్‌బోర్డ్‌ల ద్వారా పనితీరు పర్యవేక్షణతో సహా—ఇది గమనిస్తుంది.
- **భద్రత** Microsoft Foundryలో ఏజెంట్‌లను స్థానికంగా హోస్ట్ చేయడం ద్వారా; ఇందులో పాత్ర-ఆధారిత యాక్సెస్, ప్రైవేట్ డేటా నిర్వహణ, అంతర్నిర్మిత కంటెంట్ భద్రత వంటి నియంత్రణలు ఉంటాయి.
- **స్థిరత్వం** Agent threadలు మరియు వర్క్‌ఫ్లోలు నిలిపివేయబడటం, మళ్లీ ప్రారంభించడం, లోపాల నుంచి కోలుకోవడం చేయగలవు; దీనివల్ల ఎక్కువసేపు నడిచే ప్రక్రియలకు వీలవుతుంది.
- **నియంత్రణ** మానవ జోక్యంతో కూడిన వర్క్‌ఫ్లోలకు మద్దతు ఉంది; ఇందులో పనులకు మానవ ఆమోదం అవసరమని గుర్తించవచ్చు.

Microsoft Agent Framework పరస్పర కార్యాచరణపై కూడా దృష్టి సారిస్తుంది:

- **క్లౌడ్-నిరపేక్షంగా ఉండటం** - ఏజెంట్‌లు కంటైనర్‌లలో, ఆన్-ప్రెమైస్‌లో, అలాగే పలు వేర్వేరు క్లౌడ్‌లలో నడుస్తాయి.
- **ప్రొవైడర్-నిరపేక్షంగా ఉండటం** - Azure OpenAI, OpenAIతో సహా మీకు నచ్చిన SDK ద్వారా ఏజెంట్‌లను రూపొందించవచ్చు
- **ఓపెన్ ప్రమాణాలను సమగ్రపరచడం** - ఏజెంట్‌లు Agent-to-Agent వంటి ప్రోటోకాల్‌లను(A2A) మరియు Model Context Protocol (MCP) ఉపయోగించి ఇతర ఏజెంట్‌లు, సాధనాలను కనుగొని వినియోగించవచ్చు.
- **ప్లగిన్‌లు మరియు కనెక్టర్‌లు** - Microsoft Fabric, SharePoint, Pinecone, Qdrant వంటి డేటా మరియు మెమరీ సేవలకు కనెక్షన్‌లను ఏర్పాటు చేయవచ్చు.

Microsoft Agent Framework‌లోని కొన్ని ప్రధాన భావనలకు ఈ లక్షణాలు ఎలా వర్తిస్తాయో చూద్దాం.

మీ Microsoft Agent Framework కోడ్‌ను స్థానికంగా అమలు చేయండి, హోస్ట్ చేసిన ఏజెంట్‌గా Microsoft Foundryలో అమలు చేయండి లేదా Foundry prompt agent‌కు కనెక్ట్ చేయండి. Prompt agent‌ను ఉపయోగిస్తే, దాని ఆర్కెస్ట్రేషన్‌ను Foundry నిర్వహిస్తుంది; హోస్ట్ చేసిన ఏజెంట్‌ను అమలు చేస్తే, Foundry హోస్టింగ్‌ను నిర్వహిస్తుండగా ఆర్కెస్ట్రేషన్ మీ కోడ్ నిర్వహిస్తుంది. సమీక్షించండి [పాఠం 02లో Microsoft ఏజెంట్ రకాల సంక్షిప్త పరిచయం](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) మీ ఫ్రేమ్‌వర్క్ ఎంపికను మీ రన్‌టైమ్, హోస్టింగ్ ఎంపికల నుంచి వేరుగా పరిగణించడానికి.

## Microsoft Agent Framework‌లోని ముఖ్య భావనలు

### ఏజెంట్‌లు

![Agent Framework](../../../translated_images/te/agent-components.410a06daf87b4fef.webp)

**ఏజెంట్‌లను సృష్టించడం**

ఇన్ఫరెన్స్ సేవను నిర్వచించడం ద్వారా ఏజెంట్‌ను సృష్టిస్తారు (LLM ప్రొవైడర్), AI ఏజెంట్ అనుసరించాల్సిన
సూచనల సమితి, అలాగే కేటాయించిన `name`.
కోర్సు డిపెండెన్సీలను ఇన్‌స్టాల్ చేసి, మీ Microsoft Foundry ప్రాజెక్ట్‌ను కాన్ఫిగర్ చేయండి
ను ఉపయోగించి [కోర్సు సెటప్ గైడ్](../00-course-setup/README.md) అమలు చేయడానికి ముందు
ఈ ఉదాహరణలను.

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

స్వతంత్ర Azure OpenAI ఎండ్‌పాయింట్ కోసం, చూడండి [పాఠం 2లోని Azure OpenAI నమూనా](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Frameworkలో రెండు OpenAI క్లయింట్‌లు కూడా ఉన్నాయి. వాటి మధ్య తేడా ఏమిటంటే, అవి ఏ
APIని పిలుస్తాయనేది:

• **`OpenAIChatClient`**: ఈ కోర్సు ఏజెంట్‌లు, సాధనాల కోసం ఉపయోగించే కొత్త Responses APIని ఉపయోగిస్తుంది.

• **`OpenAIChatCompletionClient`**: ఇప్పటికీ అనేక పాత యాప్‌లు ఉపయోగించే, “సందేశాలు పంపి, ప్రతిస్పందన పొందే” పాత Chat Completions APIని ఉపయోగిస్తుంది.

ఈ కోర్సులో, రెండు క్లయింట్‌లూ Microsoft Foundryలోని మోడల్ డిప్లాయ్‌మెంట్‌కు కనెక్ట్ అవుతాయి. వాటికి పంపండి
వాటిని `azure_endpoint` మరియు `credential`, వీటిని ఉపయోగించి `AZURE_OPENAI_ENDPOINT` మరియు
`AZURE_OPENAI_DEPLOYMENT` కోర్సు సెటప్ గైడ్‌లోని [విలువలను](../00-course-setup/README.md):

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
పేరు; కాబట్టి అది
[Foundry మోడల్ రిటైర్మెంట్ షెడ్యూల్](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ను అనుసరిస్తుంది; OpenAI షెడ్యూల్‌ను కాదు.

OpenAI-అనుకూల Chat Completions ఎండ్‌పాయింట్ కోసం, దాని బేస్ URL మరియు మోడల్‌ను పేర్కొనండి.
ఈ [MiniMax](https://platform.minimaxi.com/) ఉదాహరణకు ఇది కూడా అవసరం `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A ప్రోటోకాల్‌ను ఉపయోగించే రిమోట్ ఏజెంట్‌ల కోసం, చూడండి [పాఠం 11లోని A2A నమూనా](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ఏజెంట్‌లను అమలు చేయడం**

ఉపయోగించండి `agent.run()` పూర్తి ప్రతిస్పందన కోసం. అవి వచ్చినప్పుడే అప్‌డేట్‌లను స్వీకరించాలంటే,
వాటిపై లూప్ చేయండి `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ఏజెంట్ రన్‌లో, ఇలాంటి పారామీటర్‌లను అనుకూలీకరించే ఎంపికలు కూడా ఉండవచ్చు: `max_tokens` ఏజెంట్ ఉపయోగించే `tools` ఆ ఏజెంట్ పిలవగల సాధనాలు, అలాగే ఏజెంట్ కోసం ఉపయోగించే `model` మోడల్ కూడా.

వినియోగదారు పనిని పూర్తి చేయడానికి నిర్దిష్ట మోడల్‌లు లేదా సాధనాలు అవసరమైనప్పుడు ఇది ఉపయోగకరంగా ఉంటుంది.

**సాధనాలు**

ఏజెంట్‌ను నిర్వచించేటప్పుడే సాధనాలను నిర్వచించవచ్చు:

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

అలాగే ఏజెంట్‌ను అమలు చేసేటప్పుడు కూడా:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**ఏజెంట్ సెషన్‌లు**

ఉపయోగించండి `agent.create_session()` మరియు ప్రతి రన్‌కు అదే సెషన్‌ను పంపి,
వేర్వేరు టర్న్‌ల మధ్య సంభాషణ స్థితిని నిలుపుకోండి. సెషన్ లేకుండా చేసే రన్ సందర్భాన్ని పంచుకోదు
తదుపరి రన్‌తో.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ఆ తర్వాత, సెషన్‌ను సీరియలైజ్ చేసి భవిష్యత్ వినియోగం కోసం భద్రపరచవచ్చు:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ఏజెంట్ మిడిల్‌వేర్**

వినియోగదారుల పనులను పూర్తి చేయడానికి ఏజెంట్‌లు సాధనాలు, LLMలతో పరస్పర చర్య చేస్తాయి. కొన్ని సందర్భాల్లో ఈ పరస్పర చర్యల మధ్యలో ఏదైనా అమలు చేయాలని లేదా ట్రాక్ చేయాలని మనం కోరుకుంటాం. ఏజెంట్ మిడిల్‌వేర్ ద్వారా ఇలా చేయవచ్చు:

*ఫంక్షన్ మిడిల్‌వేర్*

ఏజెంట్ మరియు అది పిలిచే ఫంక్షన్/సాధనం మధ్యలో ఒక చర్యను అమలు చేయడానికి ఈ మిడిల్‌వేర్ అనుమతిస్తుంది. ఉదాహరణకు, ఫంక్షన్ కాల్‌ను లాగ్ చేయాలనుకున్నప్పుడు దీన్ని ఉపయోగించవచ్చు.

క్రింది కోడ్‌లో `next` తదుపరి మిడిల్‌వేర్‌ను పిలవాలా లేదా అసలు ఫంక్షన్‌ను పిలవాలా అనేది నిర్వచిస్తుంది.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*చాట్ మిడిల్‌వేర్*

ఏజెంట్ మరియు LLMకు పంపే అభ్యర్థనల మధ్యలో ఒక చర్యను అమలు చేయడానికి లేదా లాగ్ చేయడానికి ఈ మిడిల్‌వేర్ అనుమతిస్తుంది.

ఇందులో పంపబడుతున్న `messages` వంటి ముఖ్యమైన సమాచారం ఉంటుంది.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**ఏజెంట్ మెమరీ**

లోని [Agent Memory పాఠంలో](../13-agent-memory/README.md)మెమరీ ఎందుకు ముఖ్యమో మీరు చూశారు:
మీరు చెప్పిన విషయాలను ఏజెంట్ గుర్తుంచుకుంటుంది; కాబట్టి వాటిని మళ్లీ మళ్లీ చెప్పాల్సిన అవసరం ఉండదు.
Microsoft Agent Framework మెమరీ కోసం మూడు ప్రాథమిక భాగాలను అందిస్తుంది; ప్రతి భాగం
ముందున్న దానిపై ఆధారపడుతుంది. ఈ మూడింటినీ ఒకేసారి ఉపయోగించాల్సిన అవసరం లేదు. సెషన్‌లతో ప్రారంభించి,
మీ ఏజెంట్‌కు అవసరమైనప్పుడు మిగతావాటిని జోడించండి.

*సెషన్‌లతో స్వల్పకాలిక మెమరీ*

ఒక **సెషన్** ఒక సంభాషణ చరిత్రను నిల్వ చేస్తుంది. మీరు మాట్లాడుతున్నప్పుడు ఏజెంట్ దగ్గర
ఉండే నోట్‌ప్యాడ్‌లా భావించండి. పైన ఉన్న Agent Sessions విభాగంలో సెషన్‌లను చూశారు:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

అదనంగా ఏదీ సెటప్ చేయాల్సిన అవసరం లేదు. Agent Framework సెషన్‌లో సందేశాలను మీ
కోసం అంతర్నిర్మిత **చరిత్ర ప్రొవైడర్‌ను** (ఉపయోగించి ఉంచుతుంది; ఇది సందేశాలను లోడ్ చేసి భద్రపరిచే)
అనే భాగం. `InMemoryHistoryProvider`మీ ప్రోగ్రామ్ నడుస్తున్నంతసేపే ఈ నోట్‌ప్యాడ్ ఉంటుంది.

*సంభాషణను తర్వాతి కోసం భద్రపరచడం*

మీ యాప్ మళ్లీ ప్రారంభమైన తర్వాత కూడా సంభాషణను కొనసాగించాలంటే, సెషన్‌ను భద్రపరచి మళ్లీ లోడ్ చేయండి.
`to_dict()` సెషన్‌ను—దాని చరిత్రతో సహా—JSONగా భద్రపరచగల సాధారణ డేటాగా మారుస్తుంది:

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

పునరుద్ధరించిన సెషన్‌లో మునుపటి
సందేశాలు ఇంకా ఉండటం వల్ల ఏజెంట్ “లిస్బన్” అని సమాధానం ఇవ్వగలదు. నిజమైన యాప్‌లో, సాధారణంగా స్థానిక ఫైల్‌లో కాకుండా, డేటాబేస్‌లో ప్రతి వినియోగదారుకు ఒక సెషన్‌ను భద్రపరుస్తారు.
స్థానిక ఫైల్‌లో కాకుండా.

*సందర్భ ప్రొవైడర్‌లతో దీర్ఘకాలిక మెమరీ*

కొన్నిసార్లు ఒక ఏజెంట్ ఒక వాస్తవాన్ని *వేర్వేరు* సంభాషణల మధ్య కూడా గుర్తుంచుకోవాలి; ఉదాహరణకు
ప్రయాణికుడికి ఇష్టమైన సీటు. దీన్ని **సందర్భ ప్రొవైడర్** నిర్వహిస్తుంది. ఇది Agent Framework ప్రతి రన్‌లో పిలిచే
రెండు హుక్‌లతో కూడిన చిన్న క్లాస్:

• **`before_run`**: మోడల్‌ను పిలిచే ముందు నడుస్తుంది. “ఈ ప్రయాణికుడికి కిటికీ పక్క సీటు ఇష్టం” వంటి ఏజెంట్ గుర్తుంచుకోవాల్సిన విషయాలను జోడించడానికి దీన్ని ఉపయోగించండి.

• **`after_run`**: మోడల్ సమాధానం ఇచ్చిన తర్వాత నడుస్తుంది. భద్రపరచదగిన కొత్త వాస్తవాలను గుర్తించడానికి దీన్ని ఉపయోగించండి.

ఒక రకమైన అభిరుచిని గుర్తుంచుకునే చిన్న ప్రొవైడర్ ఇదిగో:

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

దీన్ని ఉపయోగించడానికి, ప్రొవైడర్‌ను దీనికి పంపండి `as_agent()` మీరు సృష్టించిన అదే `client` ఈ పాఠం ప్రారంభంలో
:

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

రెండో రన్ కొత్త సెషన్‌తో ప్రారంభమవుతుంది; అందువల్ల మొదటి సంభాషణను చూడలేదు. అయినా
ఏజెంట్ కిటికీ పక్క సీటును సూచిస్తుంది, ఎందుకంటే `before_run` భద్రపరిచిన అభిరుచిని దాని సూచనలకు జోడించింది
ఇది. సెషన్‌లు కూడా మునుపటిలాగే పనిచేస్తాయి: మీరే వేరే ప్రొవైడర్ ఇవ్వకపోతే, Agent Framework తన
అంతర్నిర్మిత చరిత్ర ప్రొవైడర్‌ను స్వయంచాలకంగా జోడిస్తుంది.

ఈ ఉదాహరణలో ప్రతి వినియోగదారుకూ అభిరుచులను మెమరీలో ఉంచుతుంది; నేర్చుకోవడానికి ఇది సరిపోతుంది.
నిజమైన యాప్‌లో, వాటిని డేటాబేస్‌లో ప్రతి వినియోగదారుకు విడిగా భద్రపరుస్తారు. సిద్ధంగా ఉన్న మెమరీ సేవలను కూడా ఇదే విధంగా అనుసంధానించవచ్చు. ఉదాహరణకు, ఐచ్ఛికమైన
ప్యాకేజీ `agent-framework-mem0` —రచన సమయానికి ప్రీ-రిలీజ్‌లో ఉన్నది— (ప్రీ-రిలీజ్
రచన సమయానికి) అందిస్తుంది `Mem0ContextProvider`, ఇది మెమరీలను ఇక్కడ భద్రపరుస్తుంది
[Mem0](../13-agent-memory/README.md#mem0).

**ఏజెంట్ పరిశీలనీయత**

నమ్మదగిన, నిర్వహణకు అనువైన ఏజెంటిక్ వ్యవస్థలను నిర్మించడానికి పరిశీలనీయత ముఖ్యం. మెరుగైన పరిశీలనీయత కోసం ట్రేసింగ్, మెట్రిక్‌లను అందించేందుకు MAF OpenTelemetryతో అనుసంధానమవుతుంది.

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

MAF ఒక పనిని పూర్తి చేయడానికి ముందే నిర్వచించిన దశలను అందిస్తుంది; ఆ దశల్లో AI ఏజెంట్‌లను భాగాలుగా చేర్చవచ్చు.

వర్క్‌ఫ్లోలు మెరుగైన నియంత్రణ ప్రవాహాన్ని అందించే విభిన్న భాగాలతో రూపొందుతాయి. వర్క్‌ఫ్లోలు వీటికి కూడా వీలు కల్పిస్తాయి: **బహుళ-ఏజెంట్ ఆర్కెస్ట్రేషన్** మరియు **చెక్‌పాయింటింగ్** వర్క్‌ఫ్లో స్థితులను భద్రపరచడానికి.

వర్క్‌ఫ్లోలోని ప్రధాన భాగాలు:

**ఎగ్జిక్యూటర్‌లు**

ఎగ్జిక్యూటర్‌లు ఇన్‌పుట్ సందేశాలను స్వీకరించి, తమకు కేటాయించిన పనులను నిర్వహించి, ఆపై అవుట్‌పుట్ సందేశాన్ని ఉత్పత్తి చేస్తాయి. ఇది పెద్ద పనిని పూర్తి చేసే దిశగా వర్క్‌ఫ్లోను ముందుకు నడిపిస్తుంది. ఎగ్జిక్యూటర్‌లు AI ఏజెంట్‌లు కావచ్చు లేదా అనుకూల లాజిక్ కావచ్చు.

**ఎడ్జ్‌లు**

వర్క్‌ఫ్లోలో సందేశాల ప్రవాహాన్ని నిర్వచించడానికి ఎడ్జ్‌లను ఉపయోగిస్తారు. అవి ఈ రకాలుగా ఉండవచ్చు:

*ప్రత్యక్ష ఎడ్జ్‌లు* - ఎగ్జిక్యూటర్‌ల మధ్య సరళమైన, ఒకరికి-ఒకటి కనెక్షన్‌లు:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*షరతులతో కూడిన ఎడ్జ్‌లు* - ఒక నిర్దిష్ట షరతు నెరవేరిన తర్వాత సక్రియమవుతాయి. ఉదాహరణకు, హోటల్ గదులు అందుబాటులో లేనప్పుడు, ఒక ఎగ్జిక్యూటర్ ఇతర ఎంపికలను సూచించవచ్చు.

*Switch-case ఎడ్జ్‌లు* - నిర్వచించిన షరతుల ఆధారంగా సందేశాలను వేర్వేరు ఎగ్జిక్యూటర్‌లకు మళ్లిస్తాయి. ఉదాహరణకు, ప్రయాణికుడికి ప్రాధాన్య యాక్సెస్ ఉంటే, వారి పనులను వేరే వర్క్‌ఫ్లో ద్వారా నిర్వహించవచ్చు.

*ఫ్యాన్-అవుట్ ఎడ్జ్‌లు* - ఒక సందేశాన్ని అనేక లక్ష్యాలకు పంపుతాయి.

*ఫ్యాన్-ఇన్ ఎడ్జ్‌లు* - వేర్వేరు ఎగ్జిక్యూటర్‌ల నుంచి వచ్చిన అనేక సందేశాలను సేకరించి, ఒక లక్ష్యానికి పంపుతాయి.

**ఈవెంట్‌లు**

ప్రతి `event.type` లో `WorkflowEvent` ఏం జరిగిందో తెలుసుకోవడానికి చూడండి:

- `started` - వర్క్‌ఫ్లో అమలు ప్రారంభమవుతుంది
- `output` - వర్క్‌ఫ్లో అవుట్‌పుట్‌ను ఉత్పత్తి చేస్తుంది `event.data`
- `failed` - వర్క్‌ఫ్లో లోపంతో ముగుస్తుంది
- `executor_invoked` - ఎగ్జిక్యూటర్ ప్రాసెసింగ్ ప్రారంభిస్తుంది
- `executor_completed` - ఎగ్జిక్యూటర్ ప్రాసెసింగ్‌ను పూర్తి చేస్తుంది
- `request_info` - ఎగ్జిక్యూటర్ ఇన్‌పుట్‌ను కోరుతుంది. సమాధానాన్ని పంపడానికి `event.request_id` ఉపయోగించండి.

## అధునాతన MAF నమూనాలు

పై విభాగాల్లో Microsoft Agent Framework‌లోని ముఖ్య భావనలు వివరించబడ్డాయి. మరింత సంక్లిష్టమైన ఏజెంట్‌లను రూపొందించేటప్పుడు, ఈ అధునాతన నమూనాలను పరిగణించండి:

- **మిడిల్‌వేర్ సమ్మేళనం**: అనేక మిడిల్‌వేర్ హ్యాండ్లర్‌లను గొలుసులా కలపండి (లాగింగ్, ధృవీకరణ, రేట్ పరిమితి) ఏజెంట్ ప్రవర్తనపై సూక్ష్మ నియంత్రణ కోసం ఫంక్షన్, చాట్ మిడిల్‌వేర్‌లను ఉపయోగించండి.
- **వర్క్‌ఫ్లో చెక్‌పాయింటింగ్**: ఎక్కువసేపు నడిచే ఏజెంట్ ప్రక్రియలను భద్రపరచి, మళ్లీ ప్రారంభించడానికి వర్క్‌ఫ్లో ఈవెంట్‌లు, సీరియలైజేషన్‌ను ఉపయోగించండి.
- **డైనమిక్ సాధనాల ఎంపిక**: ప్రతి ప్రశ్నకు సంబంధిత సాధనాలను మాత్రమే చూపించడానికి, సాధనాల వివరణలపై RAGను MAF సాధనాల రిజిస్ట్రేషన్‌తో కలపండి.
- **బహుళ-ఏజెంట్ హ్యాండ్ఆఫ్**: ప్రత్యేక నైపుణ్యం ఉన్న ఏజెంట్‌ల మధ్య పనుల అప్పగింతలను నిర్వహించడానికి వర్క్‌ఫ్లో ఎడ్జ్‌లు, షరతులతో కూడిన రూటింగ్‌ను ఉపయోగించండి.

## LangChain ఏజెంట్‌లను హోస్ట్ చేయడం / Microsoft Foundryలో LangGraph ఏజెంట్‌లను హోస్ట్ చేయడం

Microsoft Agent Framework అనేది **ఫ్రేమ్‌వర్క్‌ల మధ్య పరస్పర అనుకూలమైనది** — MAFతో రూపొందించిన ఏజెంట్లకే మీరు పరిమితం కాదు. ఇప్పటికే దీనితో నిర్మించిన ఏజెంట్ ఉంటే **LangChain** లేదా **LangGraph**, దాన్ని ఒక **Microsoft Foundry hosted agent** గా అమలు చేయవచ్చు; అప్పుడు Foundry మీ కోసం రన్‌టైమ్, సెషన్‌లు, స్కేలింగ్, గుర్తింపు, ప్రోటోకాల్ ఎండ్‌పాయింట్‌లను నిర్వహిస్తుంది; మీ ఏజెంట్ లాజిక్ మాత్రం LangGraphలోనే ఉంటుంది.

ఇది `langchain_azure_ai.agents.hosting` ప్యాకేజీతో సాధ్యమవుతుంది. ఈ ప్యాకేజీ, Foundry హోస్ట్ చేసిన ఏజెంట్లు ఉపయోగించే అదే ప్రోటోకాల్‌ల ద్వారా కంపైల్ చేసిన LangGraph గ్రాఫ్‌ను అందిస్తుంది.

**1. హోస్టింగ్ ఎక్స్‌ట్రాను ఇన్‌స్టాల్ చేయండి:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ఈ `hosting` ఎక్స్‌ట్రా Foundry ప్రోటోకాల్ లైబ్రరీలను ఇన్‌స్టాల్ చేస్తుంది: `azure-ai-agentserver-responses` (OpenAI-అనుకూలమైన `/responses` ఎండ్‌పాయింట్) మరియు `azure-ai-agentserver-invocations` (సాధారణ `/invocations` ఎండ్‌పాయింట్).

**2. హోస్టింగ్ ప్రోటోకాల్‌ను ఎంచుకోండి:**

| ప్రోటోకాల్ | హోస్ట్ క్లాస్ | ఎండ్‌పాయింట్ | ఎప్పుడు ఉపయోగించాలి |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | మీకు OpenAI-అనుకూలమైన చాట్, స్ట్రీమింగ్, ప్రతిస్పందనల చరిత్ర, సంభాషణ థ్రెడింగ్ కావాలంటే — సంభాషణాత్మక ఏజెంట్లకు సిఫార్సు చేయబడిన డిఫాల్ట్ ఇది. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | మీకు అనుకూల JSON నిర్మాణం, వెబ్‌హుక్-శైలి ఎండ్‌పాయింట్ లేదా సంభాషణేతర ప్రాసెసింగ్ అవసరమైతే. |

ఎందుకంటే **Foundryలో ఏజెంట్-శైలి అభివృద్ధికి Responses API ప్రధాన API**, తో ప్రారంభించండి `ResponsesHostServer` చాలా ఏజెంట్ల కోసం.

**3. ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను కాన్ఫిగర్ చేయండి** (`az login` ముందుగా, తద్వారా `DefaultAzureCredential` ప్రామాణీకరించగలదు):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

తర్వాత ఏజెంట్ Foundryలో హోస్ట్ చేసిన ఏజెంట్‌గా అమలైనప్పుడు, ప్లాట్‌ఫారమ్ `FOUNDRY_PROJECT_ENDPOINT` స్వయంచాలకంగా ఇంజెక్ట్ చేస్తుంది.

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

దీన్ని స్థానికంగా అమలు చేయడానికి `python main.py`ని ఉపయోగించండి; ఆపై దీనికి Responses అభ్యర్థనను పంపండి `http://localhost:8088/responses`.

**ముఖ్యమైన ప్రవర్తనలు:**

- **సంభాషణలు**: క్లయింట్లు పంపడం ద్వారా సంభాషణను కొనసాగిస్తారు `previous_response_id` లేదా ఒక `conversation` ID. మీ గ్రాఫ్ LangGraph చెక్‌పాయింటర్‌తో కంపైల్ చేయబడితే, Foundry సంభాషణ స్థితిని చెక్‌పాయింట్‌కు అనుసంధానిస్తుంది (ఉత్పత్తి వినియోగంలో శాశ్వత చెక్‌పాయింటర్‌ను ఉపయోగించండి; `MemorySaver` స్థానిక పరీక్షకు సరిపోతుంది).
- **మానవ జోక్యంతో కూడిన ప్రక్రియ**: మీ గ్రాఫ్ LangGraphను ఉపయోగిస్తే `interrupt()`, `ResponsesHostServer` పెండింగ్‌లో ఉన్న అంతరాయాన్ని Responses `function_call` / `mcp_approval_request` ఐటమ్‌గా చూపిస్తుంది; క్లయింట్లు సరిపోలే దానితో తిరిగి ప్రారంభిస్తారు `function_call_output` / `mcp_approval_response`.
- **Foundryకు డిప్లాయ్ చేయండి**: ఈ స్థానిక `ResponsesHostServer` ఉదాహరణ ఒక్కటే Foundry డిప్లాయ్‌మెంట్ టెంప్లేట్ కాదు. నిజమైన డిప్లాయ్‌మెంట్ కోసం, ప్రస్తుత [హోస్ట్ చేసిన ఏజెంట్ త్వరితప్రారంభ మార్గదర్శిని](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)ని ఎంచుకుని, దానిలోని LangChain/LangGraph మార్గాన్ని ఎంచుకోండి; నిర్వహించబడుతున్న [Foundry హోస్ట్ చేసిన ఏజెంట్ నమూనా](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ను ఉపయోగించండి. డిప్లాయ్‌మెంట్‌కు **Foundry Project Manager** పాత్రతో పాటు అదనపు ప్రాజెక్ట్ అవసరాలు కూడా తప్పనిసరి; వనరులను కేటాయించే ముందు టెంప్లేట్‌ను సమీక్షించండి.

ఈ ఉదాహరణ యొక్క స్థానికంగా అమలు చేయగల సంస్కరణ ఇక్కడ ఉంది: [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Invocations ప్రోటోకాల్, అనుకూల అభ్యర్థన స్కీమాలు, సమస్య పరిష్కారంతో సహా LangGraph హోస్టింగ్ గురించి పూర్తి మార్గదర్శిని కోసం, చూడండి [LangGraph ఏజెంట్లను Foundry హోస్ట్ చేసిన ఏజెంట్లుగా హోస్ట్ చేయడం](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## కోడ్ నమూనాలు 

Microsoft Agent Framework కోసం కోడ్ నమూనాలను ఈ రిపాజిటరీలో కనుగొనవచ్చు; అవి `xx-python-agent-framework` మరియు `xx-dotnet-agent-framework` ఫైళ్ల కింద ఉన్నాయి.

## Microsoft Agent Framework గురించి మరిన్ని ప్రశ్నలు ఉన్నాయా?

చేరండి [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ఇతర అభ్యాసకులను కలవడానికి, కార్యాలయ సమయాల్లో పాల్గొనడానికి, మీ AI ఏజెంట్ల ప్రశ్నలకు సమాధానాలు పొందడానికి.
## మునుపటి పాఠం

[AI ఏజెంట్ల కోసం మెమరీ](../13-agent-memory/README.md)

## తదుపరి పాఠం

[కంప్యూటర్ వినియోగ ఏజెంట్లను నిర్మించడం (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->