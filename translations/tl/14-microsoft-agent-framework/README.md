# Pagsisiyasat sa Microsoft Agent Framework

![Agent Framework](../../../translated_images/tl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Panimula

Tatalakayin sa araling ito:

- Pag-unawa sa Microsoft Agent Framework: Mga Pangunahing Tampok at Halaga  
- Pagsisiyasat sa Mga Pangunahing Konsepto ng Microsoft Agent Framework
- Mga Advanced na Pattern ng MAF: Mga Workflow, Middleware, at Memorya

## Mga Layunin sa Pagkatuto

Pagkatapos matapos ang araling ito, malalaman mong paano:

- Gumawa ng Production Ready AI Agents gamit ang Microsoft Agent Framework
- Ipatupad ang mga pangunahing tampok ng Microsoft Agent Framework sa iyong mga Agentic Use Cases
- Gamitin ang mga advanced na pattern kabilang ang mga workflow, middleware, at obserbabilidad

## Mga Halimbawa ng Code 

Ang mga halimbawa ng code para sa [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ay matatagpuan sa repository na ito sa ilalim ng mga file na `xx-python-agent-framework` at `xx-dotnet-agent-framework`.

## Pag-unawa sa Microsoft Agent Framework

![Framework Intro](../../../translated_images/tl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ay pinagsamang balangkas ng Microsoft para sa pagbuo ng mga AI agent. Nagbibigay ito ng kakayahang tugunan ang malawak na hanay ng mga gamit ng ahente na nakikita sa parehong mga kapaligiran ng produksyon at pananaliksik kabilang ang:

- **Sunud-sunod na pag-oorganisa ng Ahente** sa mga sitwasyon kung saan kailangan ang mga hakbang-hakbang na workflow.
- **Sabay-sabay na pag-oorganisa** sa mga sitwasyon kung saan kailangang tapusin ng mga ahente ang mga gawain nang sabay-sabay.
- **Pag-oorganisa ng grupo sa chat** sa mga sitwasyon kung saan maaaring magtulungan ang mga ahente sa iisang gawain.
- **Pag-oorganisa ng paglipat ng gawain** sa mga sitwasyon kung saan ipinapasa ng mga ahente ang gawain sa isa't isa habang natatapos ang mga sub-gawain.
- **Magnetic Orchestration** sa mga sitwasyon kung saan ang isang manager na ahente ay lumilikha at nagpapabago ng listahan ng gawain at humahawak ng koordinasyon ng mga subahente upang matapos ang gawain.

Upang maipadala ang mga AI Agent sa Produksyon, mayroon ding mga tampok ang MAF para sa:

- **Observability** sa pamamagitan ng paggamit ng OpenTelemetry kung saan bawat aksyon ng AI Agent kabilang ang pagtawag ng kasangkapan, mga hakbang ng orkestrasyon, mga daloy ng pangangatwiran at pagmamanman ng pagganap sa pamamagitan ng mga dashboard ng Microsoft Foundry.
- **Seguridad** sa pamamagitan ng pag-host ng mga ahente nang natively sa Microsoft Foundry na may kasamang mga kontrol sa seguridad tulad ng role-based access, paghawak ng pribadong data at built-in na kaligtasan ng nilalaman.
- **Tibay** dahil ang mga pinagtulungang thread at workflow ng Ahente ay maaaring huminto, magpatuloy, at makabawi mula sa mga error na nagbibigay-daan sa mas mahabang oras ng proseso.
- **Kontrol** dahil suportado ang mga workflow na may tao sa loop kung saan ang mga gawain ay minarkahan bilang nangangailangan ng aprubasyon mula sa tao.

Nakatuon din ang Microsoft Agent Framework sa pagiging interoperable sa pamamagitan ng:

- ** pagiging Cloud-agnostic** - Maaaring tumakbo ang mga ahente sa mga containers, on-prem at sa iba’t ibang cloud.
- ** pagiging Provider-agnostic** - Maaaring malikha ang mga ahente gamit ang iyong paboritong SDK kabilang ang Azure OpenAI at OpenAI
- **Pagsasama ng Open Standards** - Maaaring gamitin ng mga ahente ang mga protocol tulad ng Agent-to-Agent (A2A) at Model Context Protocol (MCP) upang tuklasin at gamitin ang iba pang mga ahente at kasangkapan.
- **Mga Plugin at Connector** - Maaaring gumawa ng mga koneksyon sa mga serbisyo ng data at memorya tulad ng Microsoft Fabric, SharePoint, Pinecone at Qdrant.

Tingnan natin kung paano inaaplay ang mga tampok na ito sa ilan sa mga pangunahing konsepto ng Microsoft Agent Framework.

Patakbuhin ang iyong Microsoft Agent Framework code nang lokal, i-deploy ito sa Microsoft Foundry bilang isang hosted agent, o ikonekta ito sa isang Foundry prompt agent. Ang paggamit ng prompt agent ay nangangahulugan na pinapatakbo ng Foundry ang orchestrasyon ng ahenteng iyon; ang pag-deploy ng hosted agent ay nangangahulugan na ang iyong code ang may hawak ng orchestrasyon habang pinamamahalaan ng Foundry ang hosting. Suriin ang [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#mga-uri-ng-microsoft-agent-sa-isang-tingin) upang paghiwalayin ang pagpili ng iyong framework mula sa iyong pagpipilian sa runtime at hosting.

## Mga Pangunahing Konsepto ng Microsoft Agent Framework

### Mga Ahente

![Agent Framework](../../../translated_images/tl/agent-components.410a06daf87b4fef.webp)

**Paglikha ng Mga Ahente**

Ang paglikha ng ahente ay ginagawa sa pamamagitan ng pagtukoy ng inference service (LLM Provider), isang
set ng mga tagubilin para sundan ng AI Agent, at isang itinalagang `name`.
I-install ang mga dependency ng kurso at i-configure ang iyong proyekto sa Microsoft Foundry
gamit ang [course setup guide](../00-course-setup/README.md) bago patakbuhin
ang mga halimbawa na ito.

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

Para sa isang standalone na Azure OpenAI endpoint, tingnan ang [Lesson 2 Azure OpenAI sample](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Kung gagamit ka rin ng OpenAI, itakda ang `OPENAI_API_KEY` sa iyong environment. `OpenAIChatClient`
gumagamit ng Responses API at `OpenAIChatCompletionClient` ay gumagamit ng Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Para sa isang OpenAI-compatible Chat Completions endpoint, tukuyin ang base URL at modelo nito.
Ang halimbawa ng [MiniMax](https://platform.minimaxi.com/) ay nangangailangan din ng `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para sa mga remote agent na gumagamit ng A2A protocol, tingnan ang [Lesson 11 A2A sample](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Pagpapatakbo ng mga Agent**

Gamitin ang `agent.run()` para sa isang kumpletong tugon. Upang makatanggap ng mga update habang dumarating,
mag-iterate sa `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Ang bawat pagpapatakbo ng agent ay maaari ring magkaroon ng mga opsyon upang i-customize ang mga parameter gaya ng `max_tokens` na ginagamit ng agent, `tools` na maaring tawagan ng agent, at pati na rin mismo ang `model` na ginagamit para sa agent.

Ito ay kapaki-pakinabang sa mga kaso kung saan kinakailangan ang mga partikular na modelo o tool para matapos ang gawain ng gumagamit.

**Mga Tool**

Maaaring tukuyin ang mga tool kapwa sa pagtukoy ng agent:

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

at pati na rin kapag pinapatakbo ang agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Mga Session ng Agent**

Gamitin ang `agent.create_session()` at ipasa ang parehong session sa bawat pagpapatakbo upang mapanatili
ang estado ng pag-uusap sa mga turn. Ang pagpapatakbo na walang session ay hindi nagbabahagi ng konteksto
sa mga susunod na pagpapatakbo.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Maaari mong i-serialize ang session upang itago ito para sa hinaharap na paggamit:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware ng Agent**

Nakikipag-ugnayan ang mga agent sa mga tool at LLM upang tapusin ang mga gawain ng gumagamit. Sa ilang mga sitwasyon, gusto nating magpatupad o mag-track sa pagitan ng mga interaksyong ito. Pinapayagan tayo ng agent middleware na gawin ito sa pamamagitan ng:

*Function Middleware*

Pinapayagan tayo ng middleware na ito na magsagawa ng isang aksyon sa pagitan ng agent at ng function/tool na tatawagin nito. Isang halimbawa ng paggamit nito ay kung nais mong mag-log ng function call.

Sa code sa ibaba, ang `next` ay nagtutukoy kung ang susunod na middleware o ang aktwal na function ang tatawagin.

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

Pinapayagan tayo ng middleware na ito na magsagawa o mag-log ng aksyon sa pagitan ng agent at ng mga kahilingan sa pagitan ng LLM.

Naglalaman ito ng mahalagang impormasyon tulad ng `messages` na ipinapadala sa AI service.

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

**Memorya ng Agent**

Tulad ng tinalakay sa `Agentic Memory` na aralin, mahalaga ang memorya upang payagan ang agent na gumana sa iba't ibang konteksto. Nag-aalok ang MAF ng ilang iba't ibang uri ng mga memorya:

*In-Memory Storage*

Ito ay ang memoryang itinago sa mga session habang tumatakbo ang aplikasyon.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistent Messages*

Ang memoryang ito ay ginagamit kapag iniimbak ang kasaysayan ng pag-uusap sa iba't ibang session. Ito ay tinutukoy gamit ang `chat_message_store_factory` :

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

*Dynamic Memory*

Ang memoryang ito ay idinadagdag sa konteksto bago patakbuhin ang mga agent. Ang mga memoryang ito ay maaaring itago sa mga panlabas na serbisyo tulad ng mem0:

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

**Observability ng Agent**

Mahalaga ang observability sa paggawa ng mapagkakatiwalaan at madaling panatilihing agentic system. Nakikipag-integrate ang MAF sa OpenTelemetry upang magbigay ng tracing at meters para sa mas magandang observability.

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

Nag-aalok ang MAF ng mga workflow na mga paunang-define na hakbang para matapos ang isang gawain at kasama ang mga AI agent bilang bahagi ng mga hakbang na iyon.

Binubuo ang mga workflow ng iba't ibang bahagi na nagpapahintulot sa mas mahusay na daloy ng kontrol. Pinapagana rin ng mga workflow ang **multi-agent orchestration** at **checkpointing** upang mai-save ang mga estado ng workflow.

Ang mga pangunahing bahagi ng isang workflow ay:

**Executors**

Tumanggap ang mga executor ng mga input na mensahe, isinasagawa ang kanilang mga itinalagang gawain, at pagkatapos ay gumagawa ng output na mensahe. Ito ang nagtutulak sa workflow patungo sa pagtatapos ng mas malaking gawain. Maaaring AI agent o custom na lohika ang mga executor.

**Edges**

Ginagamit ang mga edge upang tukuyin ang daloy ng mga mensahe sa isang workflow. Maaari itong mga:

*Direct Edges* - Simpleng one-to-one na koneksyon sa pagitan ng mga executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Conditional Edges* - Naka-activate pagkatapos matugunan ang isang partikular na kondisyon. Halimbawa, kapag wala nang available na mga kuwarto sa hotel, maaaring magmungkahi ang executor ng ibang mga opsyon.

*Switch-case Edges* - Ipinapadala ang mga mensahe sa iba't ibang executor base sa mga itinakdang kondisyon. Halimbawa, kung ang isang customer sa paglalakbay ay may priority access, ang kanilang mga gawain ay hahawakan sa pamamagitan ng ibang workflow.

*Fan-out Edges* - Magpadala ng isang mensahe sa maraming target.

*Fan-in Edges* - Kolektahin ang maraming mensahe mula sa iba't ibang executor at ipadala sa isang target.

**Events**

Upang makapagbigay ng mas mahusay na obserbasyon sa mga workflow, nag-aalok ang MAF ng mga built-in na events para sa pagsasagawa kabilang ang:

- `WorkflowStartedEvent`  - Nagsisimula ang pagsasagawa ng workflow
- `WorkflowOutputEvent` - Gumagawa ang workflow ng output
- `WorkflowErrorEvent` - Nakakaranas ng error ang workflow
- `ExecutorInvokeEvent`  - Nagsisimula ang executor sa pagproseso
- `ExecutorCompleteEvent`  - Natatapos ang executor sa pagproseso
- `RequestInfoEvent` - Isang kahilingan ang ipinapadala

## Advanced MAF Patterns

Tinalakay sa mga naunang seksyon ang mga pangunahing konsepto ng Microsoft Agent Framework. Habang gumagawa ka ng mas kumplikadong mga agent, narito ang ilang mga advanced pattern na dapat isaalang-alang:

- **Middleware Composition**: Pagsamahin ang maraming middleware handler (logging, auth, rate-limiting) gamit ang function at chat middleware para sa mas masinsinang kontrol sa pag-uugali ng agent.
- **Workflow Checkpointing**: Gamitin ang mga workflow event at serialization upang i-save at ipagpatuloy ang mga pangmatagalang proseso ng agent.
- **Dynamic Tool Selection**: Pagsamahin ang RAG sa mga deskripsyon ng tool kasama ang pagpaparehistro ng tool ng MAF para ipakita lamang ang mga kaugnay na tool bawat query.
- **Multi-Agent Handoff**: Gamitin ang mga edge ng workflow at conditional routing upang ayusin ang mga paglipat sa pagitan ng mga espesyalistang agent.

## Hosting LangChain / LangGraph Agents on Microsoft Foundry

Ang Microsoft Agent Framework ay **framework-interoperable** — hindi ka limitado sa mga agent na isinulat gamit ang MAF. Kung mayroon ka nang agent na ginawa gamit ang **LangChain** o **LangGraph**, maaari mo itong patakbuhin bilang isang **Microsoft Foundry hosted agent** upang pamahalaan ng Foundry ang runtime, sessions, scaling, identity, at mga protocol endpoint para sa iyo, habang ang iyong lohika ng agent ay nananatili sa LangGraph.

Ginagawa ito gamit ang `langchain_azure_ai.agents.hosting` package, na naglalantad ng isang compiled na LangGraph graph sa parehong mga protocol na ginagamit ng mga Foundry hosted agents.

**1. I-install ang hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Ang `hosting` extra ay nag-i-install ng mga Foundry protocol library: `azure-ai-agentserver-responses` (ang OpenAI-compatible na `/responses` endpoint) at `azure-ai-agentserver-invocations` (ang generic na `/invocations` endpoint).

**2. Pumili ng hosting protocol:**

| Protocol | Host class | Endpoint | Gamitin kung kailan |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Nais mo ng OpenAI-compatible chat, streaming, kasaysayan ng tugon, at pag-thread ng pag-uusap — ang inirerekomendang default para sa mga conversational agent. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Kailangan mo ng custom na hugis ng JSON, isang webhook-style na endpoint, o non-conversational na pagproseso. |

Dahil ang **Responses API ang pangunahing API para sa agent-style development sa Foundry**, magsimula sa `ResponsesHostServer` para sa karamihan ng mga agent.

**3. I-configure ang mga environment variable** (`az login` muna para makapag-authenticate ang `DefaultAzureCredential`):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kapag tumatakbo na ang agent bilang hosted agent sa Foundry, awtomatikong ini-inject ng platform ang `FOUNDRY_PROJECT_ENDPOINT`.

**4. I-expose ang LangGraph agent sa pamamagitan ng Responses protocol:**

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

Patakbuhin ito nang lokal gamit ang `python main.py`, pagkatapos magpadala ng Responses request sa `http://localhost:8088/responses`.

**Pangunahing pag-uugali:**

- **Conversations**: Pinagpapatuloy ng mga kliyente ang isang usapan sa pamamagitan ng pagpasa ng `previous_response_id` o isang `conversation` ID. Kung ang iyong graph ay naka-compile gamit ang LangGraph checkpointer, tinatantiya ng Foundry ang estado ng pag-uusap sa checkpoint (gumamit ng matibay na checkpointer sa produksyon; okay ang `MemorySaver` para sa lokal na testing).
- **Human-in-the-loop**: Kung ang iyong graph ay gumagamit ng LangGraph `interrupt()`, ipinapakita ng `ResponsesHostServer` ang nakabinbing interrupt bilang isang Responses `function_call` / `mcp_approval_request` item, at ipinagpapatuloy ng mga kliyente gamit ang tumutugmang `function_call_output` / `mcp_approval_response`.
- **Deploy sa Foundry**: Gamitin ang Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokal, kailangan ang Docker), pagkatapos ay `azd provision` at `azd deploy`. Ang deployment ng hosted-agent ay nangangailangan ng **Foundry Project Manager** na papel.

Ang maipapatakbong bersyon ng halimbawang ito ay nasa [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para sa buong walkthrough (Invocations protocol, custom na mga schema ng request, at pag-aayos ng problema), tingnan ang [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Mga Halimbawa ng Code 

Ang mga halimbawa ng code para sa Microsoft Agent Framework ay matatagpuan sa repositoryong ito sa ilalim ng mga file na `xx-python-agent-framework` at `xx-dotnet-agent-framework`.

## May Iba Ka Pa Bang Mga Tanong Tungkol sa Microsoft Agent Framework?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makipagkita sa iba pang mga nag-aaral, dumalo sa office hours at masagot ang iyong mga tanong tungkol sa AI Agents.
## Nakaraang Aralin

[Memory for AI Agents](../13-agent-memory/README.md)

## Susunod na Aralin

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->