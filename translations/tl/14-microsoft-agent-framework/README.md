# Paggalugad sa Microsoft Agent Framework

![Agent Framework](../../../translated_images/tl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Panimula

Sasaklawin sa araling ito ang:

- Pag-unawa sa Microsoft Agent Framework: Mga Pangunahing Tampok at Benepisyo  
- Paggalugad sa Mahahalagang Konsepto ng Microsoft Agent Framework
- Mga Advanced na Pattern ng MAF: Mga Workflow, Middleware, at Memory

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Bumuo ng mga AI Agent na Handa para sa Produksyon gamit ang Microsoft Agent Framework
- Ilapat ang mga pangunahing tampok ng Microsoft Agent Framework sa iyong mga sitwasyong nangangailangan ng mga agent
- Gumamit ng mga advanced na pattern, kabilang ang mga workflow, middleware, at observability

## Mga Halimbawa ng Code 

Ang mga halimbawa ng code para sa [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ay matatagpuan sa repositoryong ito sa ilalim ng `xx-python-agent-framework` at `xx-dotnet-agent-framework` mga file.

## Pag-unawa sa Microsoft Agent Framework

![Panimula sa Framework](../../../translated_images/tl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ay pinag-isang framework ng Microsoft para sa pagbuo ng mga AI agent. Nagbibigay ito ng kakayahang umangkop upang matugunan ang iba't ibang sitwasyong nangangailangan ng mga agent na nakikita sa mga kapaligiran ng produksyon at pananaliksik, kabilang ang:

- **Sunud-sunod na orkestrasyon ng agent** sa mga sitwasyong nangangailangan ng mga workflow na hakbang-hakbang.
- **Sabay-sabay na orkestrasyon** sa mga sitwasyong kailangang magsagawa ng mga gawain nang sabay-sabay ang mga agent.
- **Orkestrasyon sa pamamagitan ng group chat** sa mga sitwasyong maaaring magtulungan ang mga agent sa iisang gawain.
- **Orkestrasyon ng paglilipat ng gawain** sa mga sitwasyong ipinapasa ng mga agent ang gawain sa isa't isa habang natatapos ang mga subtask.
- **Magnetic na orkestrasyon** sa mga sitwasyong gumagawa at nagbabago ng listahan ng gawain ang isang manager agent at pinangangasiwaan nito ang koordinasyon ng mga subagent upang matapos ang gawain.

Para makapaghatid ng mga AI Agent sa produksyon, may kasama ring mga tampok ang MAF para sa:

- **Observability** sa pamamagitan ng paggamit ng OpenTelemetry, kung saan nasusubaybayan sa mga dashboard ng Microsoft Foundry ang bawat pagkilos ng AI Agent, kabilang ang pagtawag ng tool, mga hakbang sa orkestrasyon, mga daloy ng pangangatwiran, at pagsubaybay sa performance.
- **Seguridad** sa pamamagitan ng katutubong pagho-host ng mga agent sa Microsoft Foundry, na may mga kontrol sa seguridad gaya ng access batay sa tungkulin, paghawak ng pribadong data, at built-in na kaligtasan ng nilalaman.
- **Pagiging matatag** dahil maaaring huminto, magpatuloy, at makabawi mula sa mga error ang mga thread at workflow ng agent, na nagbibigay-daan sa mas matagal na proseso.
- **Kontrol** dahil sinusuportahan ang mga workflow na may pakikilahok ng tao, kung saan minamarkahan ang mga gawaing nangangailangan ng pag-apruba ng tao.

Nakatuon din ang Microsoft Agent Framework sa interoperability sa pamamagitan ng:

- **Hindi pagdepende sa cloud provider** - Maaaring tumakbo ang mga agent sa mga container, on-premises, at sa iba't ibang cloud.
- **Hindi pagdepende sa provider** - Maaaring gumawa ng mga agent gamit ang SDK na gusto mo, kabilang ang Azure OpenAI at OpenAI
- **Pagsasama ng mga Bukas na Pamantayan** - Maaaring gumamit ang mga agent ng mga protocol gaya ng Agent-to-Agent(A2A) at Model Context Protocol (MCP) upang tumuklas at gumamit ng iba pang agent at tool.
- **Mga Plugin at Connector** - Maaaring kumonekta sa mga serbisyo ng data at memory gaya ng Microsoft Fabric, SharePoint, Pinecone, at Qdrant.

Tingnan natin kung paano ginagamit ang mga tampok na ito sa ilang pangunahing konsepto ng Microsoft Agent Framework.

Patakbuhin nang lokal ang iyong code ng Microsoft Agent Framework, i-deploy ito sa Microsoft Foundry bilang naka-host na agent, o ikonekta ito sa Foundry prompt agent. Kapag prompt agent ang ginamit, pinapatakbo ng Foundry ang orkestrasyon ng agent na iyon; kapag naka-host na agent naman ang dineploy, ang iyong code ang namamahala sa orkestrasyon habang pinangangasiwaan ng Foundry ang pagho-host. Suriin ang [Pangkalahatang-ideya ng mga uri ng Microsoft agent sa Aralin 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) upang maihiwalay ang pagpili ng framework sa mga pagpili mo sa runtime at pagho-host.

## Mahahalagang Konsepto ng Microsoft Agent Framework

### Mga Agent

![Agent Framework](../../../translated_images/tl/agent-components.410a06daf87b4fef.webp)

**Paglikha ng mga Agent**

Ginagawa ang agent sa pamamagitan ng pagtukoy sa inference service (LLM provider), isang
hanay ng mga tagubiling susundin ng AI Agent, at isang nakatalagang `name`.
I-install ang mga dependency ng kurso at i-configure ang iyong proyekto sa Microsoft Foundry
gamit ang [gabay sa pagse-set up ng kurso](../00-course-setup/README.md) bago patakbuhin ang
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

Para sa standalone na Azure OpenAI endpoint, tingnan ang [halimbawa ng Azure OpenAI sa Aralin 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

May kasama ring dalawang OpenAI client ang Agent Framework. Ang pagkakaiba nila ay kung aling
API ang tinatawag nila:

• **`OpenAIChatClient`**: Gumagamit ng Responses API, ang mas bagong API na ginagamit ng kursong ito para sa mga agent at tool.

• **`OpenAIChatCompletionClient`**: Gumagamit ng Chat Completions API, ang mas lumang API na “magpadala ng mga mensahe, tumanggap ng mensahe” na ginagamit pa rin ng maraming umiiral na app.

Sa kursong ito, kumokonekta ang parehong client sa isang model deployment sa Microsoft Foundry. Ipinapasa mo sa
mga ito ang `azure_endpoint` at `credential`, gamit ang `AZURE_OPENAI_ENDPOINT` at
`AZURE_OPENAI_DEPLOYMENT` mga value mula sa [gabay sa pagse-set up ng kurso](../00-course-setup/README.md):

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

Kung hindi ka sigurado kung alin ang pipiliin, piliin ang `OpenAIChatClient`. Ang value na `model` ay ang
pangalan ng iyong Foundry deployment, kaya sinusunod nito ang
[iskedyul ng pagreretiro ng mga modelo ng Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
sa halip na iskedyul ng OpenAI.

Para sa endpoint na katugma ng OpenAI Chat Completions, tukuyin ang base URL at modelo nito.
Nangangailangan din ng [MiniMax](https://platform.minimaxi.com/) ang halimbawang ito. `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para sa mga remote agent na gumagamit ng A2A protocol, tingnan ang [halimbawa ng A2A sa Aralin 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Pagpapatakbo ng mga Agent**

Gamitin ang `agent.run()` para sa kumpletong tugon. Para makatanggap ng mga update habang dumarating ang mga ito,
ulit-ulitin ang `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Maaari ring magkaroon ng mga opsyon ang bawat pagpapatakbo ng agent para i-customize ang mga parameter, gaya ng `max_tokens` ginagamit ng agent, `tools` na maaaring tawagin ng agent, at maging ang `model` mismong ginagamit ng agent.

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

**Mga Session ng Agent**

Gamitin ang `agent.create_session()` at ipasa ang parehong session sa bawat pagpapatakbo upang mapanatili ang
estado ng pag-uusap sa mga sunod-sunod na turn. Hindi nagbabahagi ng konteksto ang pagpapatakbong walang session
sa susunod na pagpapatakbo.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Pagkatapos, maaari mong i-serialize ang session upang itago ito para magamit sa hinaharap:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware ng Agent**

Nakikipag-ugnayan ang mga agent sa mga tool at LLM para kumpletuhin ang mga gawain ng user. Sa ilang sitwasyon, gusto nating magsagawa o sumubaybay ng mga aksyon sa pagitan ng mga interaksiyong ito. Nagbibigay-daan dito ang middleware ng agent sa pamamagitan ng:

*Function Middleware*

Nagbibigay-daan ang middleware na ito na magsagawa ng aksyon sa pagitan ng agent at isang function/tool na tatawagin nito. Halimbawa, maaari itong gamitin kung gusto mong magtala ng mga detalye tungkol sa pagtawag sa function.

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

Nagbibigay-daan ang middleware na ito na magsagawa o magtala ng aksyon sa pagitan ng agent at ng mga kahilingang ipinadadala sa LLM.

Naglalaman ito ng mahahalagang impormasyon gaya ng `messages` na ipinadadala sa AI service.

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

**Memory ng Agent**

Sa [aralin tungkol sa memory ng agent](../13-agent-memory/README.md), nakita mo kung bakit mahalaga ang memory:
natatandaan ng agent ang sinabi mo rito, kaya hindi mo na kailangang ulitin ang sarili mo.
Nagbibigay ang Microsoft Agent Framework ng tatlong pangunahing sangkap para sa memory, at bawat isa ay
nakabatay sa nauna rito. Hindi mo kailangang gamitin agad ang tatlo. Magsimula sa mga session at
idagdag ang iba kapag kailangan na ng agent mo ang mga ito.

*Panandaliang memory gamit ang mga session*

Ang isang **session** ang nagtataglay ng kasaysayan ng iisang pag-uusap. Isipin ito bilang notepad na
ginagamit ng agent habang nag-uusap kayo. Natalakay na ang mga session sa seksyong Mga Session ng Agent sa itaas:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Wala nang kailangang idagdag sa pagse-set up. Iniingatan ng Agent Framework ang mga mensahe sa session para sa
iyo, gamit ang built-in na **history provider** (isang component na naglo-load at nagse-save ng mga mensahe)
na tinatawag na `InMemoryHistoryProvider`. Tumatagal lang ang notepad na ito habang tumatakbo ang programa mo.

*Pag-save ng pag-uusap para magamit sa ibang pagkakataon*

Para ipagpatuloy ang pag-uusap pagkatapos mag-restart ang app mo, i-save ang session at i-load itong muli.
`to_dict()` ginagawang payak na data ang session, kasama ang kasaysayan nito, na maaari mong itago bilang JSON:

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

Maaaring sumagot ang agent ng “Lisbon” dahil taglay pa rin ng naibalik na session ang mga naunang
mensahe. Karaniwang nag-iimbak ang totoong app ng isang naka-save na session bawat user sa database sa halip
na sa lokal na file.

*Pangmatagalang memory gamit ang mga context provider*

Kung minsan, dapat matandaan ng agent ang isang bagay sa iba't ibang *magkakaibang* pag-uusap, gaya ng
paboritong upuan ng isang manlalakbay. Isang **context provider** ang namamahala rito. Isa itong maliit na klase na may
dalawang hook na tinatawag ng Agent Framework sa bawat pagpapatakbo:

• **`before_run`**: Tumatakbo bago tawagin ang modelo. Gamitin ito para idagdag ang dapat tandaan ng agent, gaya ng “Mas gusto ng manlalakbay na ito ang upuang katabi ng bintana.”

• **`after_run`**: Tumatakbo pagkatapos sumagot ng modelo. Gamitin ito para tumukoy ng mga bagong impormasyong sulit tandaan.

Narito ang isang simpleng provider na nakaaalala ng isang uri ng kagustuhan:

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

Para gamitin ito, ipasa ang provider sa `as_agent()` kasama ang parehong `client` na ginawa mo sa
simula ng araling ito:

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

Nagsisimula ang ikalawang pagpapatakbo sa isang bagong session, kaya hindi nito nakikita ang unang pag-uusap. Gayunman,
iminumungkahi pa rin ng agent ang upuang katabi ng bintana dahil `before_run` idinagdag nito ang naka-save na kagustuhan
sa mga tagubilin nito. Patuloy ding gumagana ang mga session gaya ng dati: awtomatikong idinaragdag ng Agent Framework ang
built-in nitong history provider maliban kung sarili mong provider ang ibibigay mo.

Iniingatan ng halimbawang ito ang mga kagustuhan para sa lahat ng user sa memory, na ayos lang sa pag-aaral.
Sa totoong app, ise-save mo ang mga ito kada user sa isang database. Gumagana rin sa gayon ding paraan ang mga handa nang memory service. Halimbawa, ang opsyonal na
package `agent-framework-mem0` na package (isang prerelease
sa panahong isinusulat ito) ay nagbibigay ng `Mem0ContextProvider`, na nag-iimbak ng mga memory sa
[Mem0](../13-agent-memory/README.md#mem0).

**Observability ng Agent**

Mahalaga ang observability sa pagbuo ng maaasahan at madaling panatilihing mga sistemang gumagamit ng mga agent. Sumasama ang MAF sa OpenTelemetry upang magbigay ng tracing at mga sukatan para sa mas mahusay na observability.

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

Nag-aalok ang MAF ng mga paunang itinakdang hakbang sa workflow para makumpleto ang isang gawain, at kabilang dito ang mga AI agent bilang mga component ng mga hakbang na iyon.

Binubuo ang mga workflow ng iba't ibang component na nagbibigay ng mas mahusay na kontrol sa daloy. Nagbibigay-daan din ang mga workflow sa **orkestrasyon ng maraming agent** at **paglalagay ng checkpoint** upang mai-save ang mga estado ng workflow.

Ang mga pangunahing component ng workflow ay:

**Mga Executor**

Tumatanggap ang mga executor ng mga input na mensahe, isinasagawa ang mga nakatalagang gawain, at pagkatapos ay gumagawa ng output na mensahe. Isinusulong nito ang workflow tungo sa pagkumpleto ng mas malaking gawain. Maaaring AI agent o custom logic ang mga executor.

**Mga Edge**

Ginagamit ang mga edge upang tukuyin ang daloy ng mga mensahe sa isang workflow. Kabilang dito ang:

*Mga Direktang Edge* - Mga simpleng koneksiyong one-to-one sa pagitan ng mga executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Mga Conditional Edge* - Ina-activate kapag natugunan ang isang partikular na kondisyon. Halimbawa, kapag walang bakanteng kuwarto sa hotel, maaaring magmungkahi ng ibang opsyon ang isang executor.

*Mga Switch-case Edge* - Niruruta ang mga mensahe sa iba't ibang executor batay sa mga itinakdang kondisyon. Halimbawa, kung may priority access ang isang customer na bumibiyahe, maaaring pangasiwaan ang kanilang mga gawain sa pamamagitan ng ibang workflow.

*Mga Fan-out Edge* - Nagpapadala ng iisang mensahe sa maraming target.

*Mga Fan-in Edge* - Nangangalap ng maraming mensahe mula sa iba't ibang executor at ipinapadala ang mga ito sa iisang target.

**Mga Event**

Para mapahusay ang observability ng mga workflow, nag-aalok ang MAF ng mga built-in na event para sa pagsasagawa, kabilang ang:

- `WorkflowStartedEvent`  - Nagsisimula ang pagsasagawa ng workflow
- `WorkflowOutputEvent` - Gumagawa ng output ang workflow
- `WorkflowErrorEvent` - Nagkakaroon ng error ang workflow
- `ExecutorInvokeEvent`  - Nagsisimulang magproseso ang executor
- `ExecutorCompleteEvent`  - Tinatapos ng executor ang pagproseso
- `RequestInfoEvent` - Nagpapadala ng kahilingan

## Mga Advanced na Pattern ng MAF

Sinasaklaw ng mga seksyon sa itaas ang mahahalagang konsepto ng Microsoft Agent Framework. Habang bumubuo ka ng mas kumplikadong mga agent, narito ang ilang advanced na pattern na dapat isaalang-alang:

- **Pagbubuo ng Middleware**: Pagsamahin ang maraming middleware handler (pagtatala, pagpapatotoo, paglilimita ng rate) gamit ang function at chat middleware para sa mas pinong kontrol sa gawi ng agent.
- **Paglalagay ng Checkpoint sa Workflow**: Gamitin ang mga event at serialization ng workflow para i-save at ipagpatuloy ang matagal na proseso ng agent.
- **Dinamikong Pagpili ng Tool**: Pagsamahin ang RAG sa mga paglalarawan ng tool at ang pagpaparehistro ng tool ng MAF upang ipakita lamang ang mga kaugnay na tool para sa bawat query.
- **Paglilipat ng Gawain sa Ibang Agent**: Gamitin ang mga edge ng workflow at kondisyunal na pagruruta para isaayos ang paglilipat ng gawain sa pagitan ng mga espesyalisadong agent.

## Pagho-host ng mga Agent ng LangChain / at LangGraph sa Microsoft Foundry

Ang Microsoft Agent Framework ay **interoperable sa mga framework** — hindi ka limitado sa mga agent na isinulat gamit ang MAF. Kung mayroon ka nang agent na binuo gamit ang **LangChain** o **LangGraph**, maaari mo itong patakbuhin bilang isang **naka-host na agent ng Microsoft Foundry** upang ang Foundry ang mamahala sa runtime, mga session, pag-scale, pagkakakilanlan, at mga endpoint ng protocol para sa iyo, habang nananatili sa LangGraph ang lohika ng iyong agent.

Ginagawa ito gamit ang `langchain_azure_ai.agents.hosting` pakete

**1. I-install ang hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Ang `hosting` extra ay nag-i-install ng mga library ng protocol ng Foundry: `azure-ai-agentserver-responses` (ang OpenAI-compatible na `/responses` endpoint) at `azure-ai-agentserver-invocations` (ang generic na `/invocations` endpoint).

**2. Pumili ng protocol para sa pagho-host:**

| Protocol | Klase ng host | Endpoint | Gamitin kapag |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Gusto mo ng OpenAI-compatible na chat, streaming, kasaysayan ng mga tugon, at pag-uugnay ng mga pag-uusap — ang inirerekomendang default para sa mga conversational agent. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Kailangan mo ng custom na JSON na istruktura, endpoint na gaya ng webhook, o pagproseso na hindi pang-usapan. |

Dahil ang **Responses API ang pangunahing API para sa pagbuo ng mga agent sa Foundry**, magsimula sa `ResponsesHostServer` para sa karamihan ng mga agent.

**3. I-configure ang mga variable ng environment** (`az login` muna upang `DefaultAzureCredential` makapag-authenticate):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kapag tumakbo na ang agent bilang naka-host na agent sa Foundry, ini-inject ng platform ang `FOUNDRY_PROJECT_ENDPOINT` nang awtomatiko.

**4. Ilantad ang isang LangGraph agent gamit ang Responses protocol:**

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

Patakbuhin ito nang lokal gamit ang `python main.py`, pagkatapos ay magpadala ng kahilingan sa Responses sa `http://localhost:8088/responses`.

**Mahahalagang gawi:**

- **Mga pag-uusap**: Maipagpapatuloy ng mga kliyente ang isang pag-uusap sa pamamagitan ng pagpasa ng `previous_response_id` o ng isang `conversation` ID. Kung na-compile ang iyong graph gamit ang LangGraph checkpointer, itinatali ng Foundry ang estado ng pag-uusap sa checkpoint (gumamit ng durable checkpointer sa production; `MemorySaver` ay sapat para sa lokal na pagsubok).
- **Human-in-the-loop**: Kung gumagamit ang iyong graph ng LangGraph `interrupt()`, `ResponsesHostServer` inilalantad ang nakabinbing interrupt bilang isang Responses `function_call` / `mcp_approval_request` item, at nagpapatuloy ang mga kliyente gamit ang katugmang `function_call_output` / `mcp_approval_response`.
- **I-deploy sa Foundry**: Ang lokal na `ResponsesHostServer` halimbawang ito ay hindi, sa ganang sarili, isang template ng deployment sa Foundry. Para sa aktuwal na deployment, sundin ang kasalukuyang [gabay sa mabilisang pagsisimula para sa naka-host na agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), piliin ang landas na LangChain/LangGraph, at gamitin ang pinananatiling [sample ng naka-host na agent ng Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Kailangan sa deployment ang **Foundry Project Manager** na role at mga karagdagang paunang kailangan ng proyekto; suriin ang template bago maglaan ng mga resource.

Makikita ang bersyong ito ng halimbawa na maaaring patakbuhin nang lokal sa [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para sa kumpletong walkthrough sa pagho-host ng LangGraph, kasama ang Invocations protocol, mga custom na request schema, at pag-troubleshoot, tingnan ang [I-host ang mga LangGraph agent bilang mga naka-host na agent ng Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Mga Halimbawa ng Code 

Makikita ang mga halimbawa ng code para sa Microsoft Agent Framework sa repositoryong ito sa ilalim ng `xx-python-agent-framework` at `xx-dotnet-agent-framework` mga file.

## May iba ka pa bang tanong tungkol sa Microsoft Agent Framework?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makilala ang iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang iyong mga tanong tungkol sa AI Agents.
## Nakaraang Aralin

[Memorya para sa mga AI Agent](../13-agent-memory/README.md)

## Susunod na Aralin

[Pagbuo ng mga Agent para sa Paggamit ng Computer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->