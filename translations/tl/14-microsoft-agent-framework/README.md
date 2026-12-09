# Paggalugad sa Microsoft Agent Framework

![Agent Framework](../../../translated_images/tl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Panimula

Tatalakayin sa araling ito ang:

- Pag-unawa sa Microsoft Agent Framework: Mga Pangunahing Feature at Benepisyo  
- Paggalugad sa Mahahalagang Konsepto ng Microsoft Agent Framework
- Mga Advanced na Pattern ng MAF: Mga Workflow, Middleware, at Memory

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Bumuo ng mga AI Agent na Handa para sa Produksyon gamit ang Microsoft Agent Framework
- Ilapat ang mga pangunahing feature ng Microsoft Agent Framework sa iyong mga Agentic Use Case
- Gumamit ng mga advanced na pattern, kabilang ang mga workflow, middleware, at observability

## Mga Halimbawa ng Code 

Makikita ang mga halimbawa ng code para sa [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) sa repository na ito sa ilalim ng `xx-python-agent-framework` at `xx-dotnet-agent-framework` na mga file.

## Pag-unawa sa Microsoft Agent Framework

![Panimula sa Framework](../../../translated_images/tl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ay pinag-isang framework ng Microsoft para sa pagbuo ng mga AI agent. Nagbibigay ito ng kakayahang umangkop upang tugunan ang iba't ibang agentic use case na nakikita sa mga kapaligiran ng produksyon at pananaliksik, kabilang ang:

- **Orkestrasyon ng sunod-sunod na Agent** sa mga sitwasyong kailangan ang mga workflow na sunod-sunod na hakbang.
- **Sabay-sabay na orkestrasyon** sa mga sitwasyong kailangang kumumpleto ng mga gawain ang mga agent nang sabay-sabay.
- **Orkestrasyon ng group chat** sa mga sitwasyong maaaring magtulungan ang mga agent sa iisang gawain.
- **Orkestrasyon ng pagpapasa** sa mga sitwasyong ipinapasa ng mga agent ang gawain sa isa't isa habang natatapos ang mga subtask.
- **Magnetic na orkestrasyon** sa mga sitwasyong gumagawa at nagbabago ng listahan ng gawain ang isang manager agent at nag-uugnay sa mga subagent upang matapos ang gawain.

Para makapaghatid ng mga AI Agent sa produksyon, isinama rin sa MAF ang mga feature para sa:

- **Observability** sa pamamagitan ng OpenTelemetry, kung saan nasusubaybayan ang bawat pagkilos ng AI Agent, kabilang ang pagtawag sa tool, mga hakbang ng orkestrasyon, daloy ng pangangatwiran, at pagsubaybay sa performance sa pamamagitan ng mga dashboard ng Microsoft Foundry.
- **Seguridad** sa pamamagitan ng katutubong pagho-host ng mga agent sa Microsoft Foundry, na may mga kontrol sa seguridad gaya ng access na batay sa tungkulin, paghawak ng pribadong data, at built-in na kaligtasan ng content.
- **Pagpapatuloy** dahil maaaring huminto, magpatuloy, at makabawi mula sa mga error ang mga Agent thread at workflow, kaya nagagawa ang mas mahahabang proseso.
- **Kontrol** dahil sinusuportahan ang mga workflow na may human-in-the-loop, kung saan minamarkahan ang mga gawaing nangangailangan ng pag-apruba ng tao.

Nakatuon din ang Microsoft Agent Framework sa interoperability sa pamamagitan ng:

- **Hindi pag-asa sa iisang cloud** - Maaaring tumakbo ang mga Agent sa mga container, on-prem, at sa iba't ibang cloud.
- **Hindi pag-asa sa iisang provider** - Maaaring gumawa ng mga Agent gamit ang SDK na gusto mo, kabilang ang Azure OpenAI at OpenAI
- **Pagsasama ng mga Open Standard** - Maaaring gumamit ang mga Agent ng mga protocol gaya ng Agent-to-Agent(A2A) at Model Context Protocol (MCP) upang tumuklas at gumamit ng iba pang agent at tool.
- **Mga Plugin at Connector** - Maaaring kumonekta sa mga serbisyo ng data at memory gaya ng Microsoft Fabric, SharePoint, Pinecone, at Qdrant.

Tingnan natin kung paano ginagamit ang mga feature na ito sa ilan sa mahahalagang konsepto ng Microsoft Agent Framework.

Patakbuhin ang iyong Microsoft Agent Framework code nang lokal, i-deploy ito sa Microsoft Foundry bilang hosted agent, o ikonekta ito sa isang Foundry prompt agent. Kapag prompt agent ang ginamit, si Foundry ang nagpapatakbo ng orkestrasyon ng agent na iyon; kapag nag-deploy ka ng hosted agent, ang code mo ang namamahala sa orkestrasyon habang si Foundry naman ang namamahala sa pagho-host. Suriin ang [Mga uri ng Microsoft agent sa isang sulyap sa Aralin 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) upang ihiwalay ang pagpili ng framework sa mga pagpili sa runtime at pagho-host.

## Mahahalagang Konsepto ng Microsoft Agent Framework

### Mga Agent

![Agent Framework](../../../translated_images/tl/agent-components.410a06daf87b4fef.webp)

**Paglikha ng mga Agent**

Ginagawa ang agent sa pamamagitan ng pagtukoy sa inference service (Provider ng LLM), isang
hanay ng mga tagubiling susundin ng AI Agent, at isang itinalagang `name`.
I-install ang mga dependency ng kurso at i-configure ang iyong proyekto sa Microsoft Foundry
gamit ang [gabay sa pag-setup ng kurso](../00-course-setup/README.md) bago patakbuhin ang
mga halimbawang ito.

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

Para sa standalone na Azure OpenAI endpoint, tingnan ang [Halimbawa ng Azure OpenAI sa Aralin 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Kung gumagamit ka rin ng OpenAI, itakda ang `OPENAI_API_KEY` sa iyong environment. `OpenAIChatClient`
gumagamit ng Responses API at `OpenAIChatCompletionClient` gumagamit ng Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Para sa endpoint ng Chat Completions na tugma sa OpenAI, tukuyin ang base URL at modelo nito.
Nangangailangan din ang halimbawang ito ng [MiniMax](https://platform.minimaxi.com/) na halimbawa `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para sa mga remote agent na gumagamit ng A2A protocol, tingnan ang [Halimbawa ng A2A sa Aralin 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Pagpapatakbo ng mga Agent**

Gamitin ang `agent.run()` para sa kumpletong tugon. Para makatanggap ng mga update habang dumarating ang mga ito,
ulitin sa bawat `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Maaari ding magkaroon ng mga opsyon sa bawat pagpapatakbo ng agent upang i-customize ang mga parameter gaya ng `max_tokens` ginagamit ng agent, `tools` na maaaring tawagin ng agent na iyon, at maging ang `model` mismo na ginagamit para sa agent.

Kapaki-pakinabang ito kapag kailangan ang mga partikular na modelo o tool para makumpleto ang gawain ng user.

**Mga Tool**

Maaaring tukuyin ang mga tool habang itinatakda ang agent:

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

at habang pinapatakbo rin ang agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Mga Agent Session**

Gamitin ang `agent.create_session()` at ipasa ang parehong session sa bawat pagpapatakbo upang mapanatili ang
estado ng pag-uusap sa bawat palitan. Hindi nagbabahagi ng konteksto ang pagpapatakbong walang session
sa susunod na pagpapatakbo.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Pagkatapos, maaari mong i-serialize ang session para maiimbak ito at magamit sa ibang pagkakataon:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Nakikipag-ugnayan ang mga Agent sa mga tool at LLM upang makumpleto ang mga gawain ng user. Sa ilang sitwasyon, gusto nating magsagawa o sumubaybay sa mga interaksiyong nagaganap sa pagitan ng mga ito. Nagagawa natin ito gamit ang agent middleware sa pamamagitan ng:

*Function Middleware*

Nagbibigay-daan ang middleware na ito na magsagawa ng pagkilos sa pagitan ng agent at ng function/tool na tatawagin nito. Halimbawa, maaari itong gamitin kung gusto mong mag-log ng mga tawag sa function.

Sa code sa ibaba `next` tinutukoy kung tatawagin ang susunod na middleware o ang mismong function.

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

*Chat Middleware*

Nagbibigay-daan ang middleware na ito na magsagawa o mag-log ng pagkilos sa pagitan ng agent at ng mga kahilingang ipinapadala sa LLM.

Naglalaman ito ng mahahalagang impormasyon gaya ng `messages` na ipinapadala sa serbisyo ng AI.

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

**Agent Memory**

Gaya ng tinalakay sa `Agentic Memory` aralin, mahalaga ang memory upang makapagpatakbo ang agent sa iba't ibang konteksto. Nag-aalok ang MAF ng ilang iba't ibang uri ng memory:

*Imbakan sa Memorya*

Ito ang memory na iniimbak sa mga session habang tumatakbo ang application.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mga Persistent na Mensahe*

Ginagamit ang memory na ito sa pag-iimbak ng kasaysayan ng pag-uusap sa iba't ibang session. Tinutukoy ito gamit ang `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Dynamic na Memory*

Idinaragdag ang memory na ito sa konteksto bago patakbuhin ang mga agent. Maaaring itago ang mga memory na ito sa mga panlabas na serbisyo gaya ng mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Agent Observability**

Mahalaga ang observability sa pagbuo ng maaasahan at madaling panatilihing mga agentic system. Isinasama ng MAF ang OpenTelemetry upang magbigay ng tracing at mga meter para sa mas mahusay na observability.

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

### Mga Workflow

Nag-aalok ang MAF ng mga workflow na may paunang itinakdang mga hakbang para makumpleto ang isang gawain at may mga AI agent bilang bahagi ng mga hakbang na iyon.

Binubuo ang mga workflow ng iba't ibang component na nagbibigay ng mas mahusay na kontrol sa daloy. Nagbibigay-daan din ang mga workflow sa **orkestrasyon ng maraming agent** at **checkpointing** upang mai-save ang mga estado ng workflow.

Ang mahahalagang component ng isang workflow ay:

**Mga Executor**

Tumatanggap ng mga input message ang mga Executor, isinasagawa ang mga nakatalagang gawain, at pagkatapos ay gumagawa ng output message. Itinutulak nito ang workflow na umusad tungo sa pagkumpleto ng mas malaking gawain. Maaaring AI agent o custom logic ang mga Executor.

**Mga Edge**

Ginagamit ang mga Edge upang tukuyin ang daloy ng mga mensahe sa isang workflow. Maaaring kabilang dito ang:

*Mga Direct Edge* - Mga simpleng koneksiyong one-to-one sa pagitan ng mga executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Mga Conditional Edge* - Ina-activate kapag natugunan ang isang kundisyon. Halimbawa, kapag walang bakanteng kuwarto sa hotel, maaaring magmungkahi ng ibang opsyon ang isang executor.

*Mga Switch-case Edge* - Niruruta ang mga mensahe sa iba't ibang executor batay sa mga tinukoy na kundisyon. Halimbawa, kung may priyoridad na access ang isang customer sa paglalakbay, maaaring pangasiwaan ang mga gawain niya sa pamamagitan ng ibang workflow.

*Mga Fan-out Edge* - Nagpapadala ng isang mensahe sa maraming target.

*Mga Fan-in Edge* - Nangongolekta ng maraming mensahe mula sa iba't ibang executor at ipinapadala ang mga ito sa iisang target.

**Mga Event**

Para mapahusay ang observability ng mga workflow, nag-aalok ang MAF ng mga built-in na event para sa pagpapatupad, kabilang ang:

- `WorkflowStartedEvent`  - Nagsisimula ang pagpapatupad ng workflow
- `WorkflowOutputEvent` - Naglalabas ng output ang workflow
- `WorkflowErrorEvent` - Nagkakaroon ng error ang workflow
- `ExecutorInvokeEvent`  - Nagsisimulang magproseso ang executor
- `ExecutorCompleteEvent`  -  Tinatapos ng executor ang pagproseso
- `RequestInfoEvent` - Nagpapadala ng kahilingan

## Mga Advanced na Pattern ng MAF

Tinalakay sa mga seksyon sa itaas ang mahahalagang konsepto ng Microsoft Agent Framework. Habang bumubuo ka ng mas komplikadong mga agent, narito ang ilang advanced na pattern na dapat isaalang-alang:

- **Komposisyon ng Middleware**: Pagdugtungin ang maraming middleware handler (para sa pag-log, pagpapatotoo, at paglilimita ng rate) gamit ang function at chat middleware upang magkaroon ng detalyadong kontrol sa gawi ng agent.
- **Checkpointing ng Workflow**: Gumamit ng mga workflow event at serialization upang mag-save at magpatuloy ng mga prosesong matagal patakbuhin ng agent.
- **Dynamic na Pagpili ng Tool**: Pagsamahin ang RAG sa mga paglalarawan ng tool at pagpaparehistro ng tool sa MAF upang maipakita lamang ang mga kaugnay na tool para sa bawat query.
- **Pagpapasa sa Pagitan ng Maraming Agent**: Gumamit ng mga workflow edge at conditional routing upang isaayos ang pagpapasa ng gawain sa pagitan ng mga espesyalisadong agent.

## Pagho-host ng mga LangChain / at LangGraph Agent sa Microsoft Foundry

Ang Microsoft Agent Framework ay **magkakatugma sa iba't ibang framework** — hindi ka limitado sa mga agent na ginawa gamit ang MAF. Kung nakagawa ka na ng agent gamit ang **LangChain** o **LangGraph**, maaari mo itong patakbuhin bilang isang **hosted agent ng Microsoft Foundry** upang si Foundry ang mamahala para sa iyo sa runtime, mga session, scaling, identity, at mga protocol endpoint, habang nananatili sa LangGraph ang logic ng iyong agent.

Ginagawa ito gamit ang package na `langchain_azure_ai.agents.hosting` na naglalantad ng isang na-compile na LangGraph graph sa pamamagitan ng parehong protocol na ginagamit ng mga hosted agent ng Foundry.

**1. I-install ang hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Ini-install ng `hosting` extra ang mga library ng Foundry protocol: `azure-ai-agentserver-responses` (ang OpenAI-compatible na `/responses` endpoint) at ang `azure-ai-agentserver-invocations` (generic na `/invocations` endpoint.).

**2. Pumili ng hosting protocol:**

| Protocol | Host class | Endpoint | Gamitin kapag |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Gusto mo ng chat na tugma sa OpenAI, streaming, kasaysayan ng tugon, at pag-thread ng pag-uusap — ang inirerekomendang default para sa mga agent na nakikipag-usap. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Kailangan mo ng custom na JSON shape, endpoint na tulad ng webhook, o pagproseso na hindi pang-usap. |

Dahil ang **Responses API ang pangunahing API para sa pagbuo ng mga agent sa Foundry**, magsimula sa `ResponsesHostServer` para sa karamihan ng mga agent.

**3. I-configure ang mga variable ng environment** (`az login` muna upang `DefaultAzureCredential` makapagpatotoo ang):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kapag tumakbo na ang agent bilang hosted agent sa Foundry, awtomatikong inilalagay ng platform ang `FOUNDRY_PROJECT_ENDPOINT` .

**4. Ilantad ang isang LangGraph agent sa pamamagitan ng Responses protocol:**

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

Patakbuhin ito nang lokal gamit ang `python main.py`, pagkatapos ay magpadala ng Responses request sa `http://localhost:8088/responses`.

**Mahahalagang gawi:**

- **Mga Pag-uusap**: Maipagpapatuloy ng mga client ang isang pag-uusap sa pamamagitan ng pagpasa ng `previous_response_id` o isang `conversation` ID. Kung kino-compile ang iyong graph gamit ang LangGraph checkpointer, itinatali ni Foundry ang estado ng pag-uusap sa checkpoint (gumamit ng durable na checkpointer sa produksyon; `MemorySaver` sapat na ang para sa lokal na pagsubok).
- **Human-in-the-loop**: Kung gumagamit ang iyong graph ng LangGraph `interrupt()`, `ResponsesHostServer` ipinapakita ang nakabinbing interrupt bilang Responses `function_call` / `mcp_approval_request` item, at nagpapatuloy ang mga client gamit ang katugmang `function_call_output` / `mcp_approval_response`.
- **I-deploy sa Foundry**: Ang lokal na `ResponsesHostServer` halimbawang ito ay hindi, sa sarili nito, template ng deployment para sa Foundry. Para sa aktuwal na deployment, sundin ang kasalukuyang [mabilisang gabay para sa hosted agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), piliin ang Landas ng LangChain/LangGraph, at gamitin ang pinananatiling napapanahon na [halimbawa ng Foundry hosted agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Nangangailangan ang deployment ng tungkuling **Foundry Project Manager** at mga karagdagang kinakailangan ng proyekto; suriin ang template bago maglaan ng mga resource.

Makikita ang isang lokal na bersyong maaaring patakbuhin ng halimbawang ito sa [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para sa kumpletong walkthrough ng pagho-host ng LangGraph, kabilang ang protocol na Invocations, mga custom na schema ng kahilingan, at pag-troubleshoot, tingnan ang [I-host ang mga ahente ng LangGraph bilang mga naka-host na ahente ng Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Mga Halimbawa ng Code 

Makikita ang mga halimbawa ng code para sa Microsoft Agent Framework sa repositoryong ito sa ilalim ng mga file na `xx-python-agent-framework` at `xx-dotnet-agent-framework`.

## May Iba Pa ba Kayong mga Tanong Tungkol sa Microsoft Agent Framework?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makilala ang iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang mga tanong ninyo tungkol sa mga AI Agent.
## Nakaraang Aralin

[Memorya para sa mga AI Agent](../13-agent-memory/README.md)

## Susunod na Aralin

[Pagbuo ng mga Agent na Gumagamit ng Computer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->