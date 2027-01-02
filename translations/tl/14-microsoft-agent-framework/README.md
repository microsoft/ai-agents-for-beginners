# Paggalugad sa Microsoft Agent Framework

![Agent Framework](../../../translated_images/tl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Panimula

Tatalakayin sa araling ito ang:

- Pag-unawa sa Microsoft Agent Framework: Mga Pangunahing Feature at Benepisyo  
- Paggalugad sa Mga Pangunahing Konsepto ng Microsoft Agent Framework
- Mga Advanced na Pattern ng MAF: Mga Workflow, Middleware, at Memory

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo kung paano:

- Bumuo ng mga AI Agent na Handa para sa Produksyon gamit ang Microsoft Agent Framework
- Ilapat ang mga pangunahing feature ng Microsoft Agent Framework sa iyong mga gamit ng Agentic
- Gumamit ng mga advanced na pattern kabilang ang mga workflow, middleware, at observability

## Mga Sample ng Code 

Makikita ang mga sample ng code para sa [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) sa repositoryong ito sa ilalim ng `xx-python-agent-framework` at `xx-dotnet-agent-framework` mga file.

## Pag-unawa sa Microsoft Agent Framework

![Panimula sa Framework](../../../translated_images/tl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ang pinag-isang framework ng Microsoft para sa pagbuo ng mga AI agent. Nagbibigay ito ng kakayahang umangkop upang matugunan ang iba't ibang gamit ng agent sa mga kapaligiran ng produksyon at pananaliksik, kabilang ang:

- **Sunud-sunod na orkestrasyon ng agent** sa mga sitwasyong kailangan ang mga workflow na isinasagawa nang paisa-isang hakbang.
- **Sabay-sabay na orkestrasyon** sa mga sitwasyong kailangang magsagawa ng mga gawain nang sabay-sabay ang mga agent.
- **Orkestrasyon ng group chat** sa mga sitwasyong maaaring magtulungan ang mga agent sa iisang gawain.
- **Orkestrasyon ng pagpapasa** sa mga sitwasyong ipinapasa ng mga agent ang gawain sa isa't isa kapag natatapos ang mga subtask.
- **Magnetic na orkestrasyon** sa mga sitwasyong gumagawa at nagbabago ng listahan ng gawain ang isang manager agent at nag-uugnay sa mga subagent upang makumpleto ang gawain.

Para maihatid ang mga AI Agent sa produksyon, mayroon ding mga feature ang MAF para sa:

- **Observability** sa pamamagitan ng paggamit ng OpenTelemetry, kung saan sinusubaybayan ang bawat pagkilos ng AI Agent, kabilang ang paggamit ng tool, mga hakbang sa orkestrasyon, mga daloy ng pangangatwiran, at pagsubaybay sa performance sa pamamagitan ng mga dashboard ng Microsoft Foundry.
- **Seguridad** sa pamamagitan ng pagho-host ng mga agent nang native sa Microsoft Foundry, na may kasamang mga kontrol sa seguridad gaya ng access na batay sa tungkulin, pribadong pangangasiwa ng data, at built-in na kaligtasan ng content.
- **Pagpapatuloy** dahil maaaring huminto, magpatuloy, at makabawi mula sa mga error ang mga thread at workflow ng Agent, na nagbibigay-daan sa mas matagal na pagpapatakbo ng proseso.
- **Kontrol** dahil sinusuportahan ang mga workflow na may taong kasangkot, kung saan minamarkahan ang mga gawaing nangangailangan ng pag-apruba ng tao.

Nakatuon din ang Microsoft Agent Framework sa interoperability sa pamamagitan ng:

- **Paggamit sa iba't ibang cloud** - Maaaring tumakbo ang mga agent sa mga container, on-premises, at sa iba't ibang cloud.
- **Paggamit sa iba't ibang provider** - Maaaring gumawa ng mga agent gamit ang SDK na gusto mo, kabilang ang Azure OpenAI at OpenAI
- **Pagsasama ng mga bukas na pamantayan** - Maaaring gumamit ang mga agent ng mga protocol gaya ng Agent-to-Agent(A2A) at Model Context Protocol (MCP) upang tumuklas at gumamit ng iba pang agent at tool.
- **Mga Plugin at Connector** - Maaaring kumonekta sa mga serbisyo ng data at memory gaya ng Microsoft Fabric, SharePoint, Pinecone, at Qdrant.

Tingnan natin kung paano ginagamit ang mga feature na ito sa ilan sa mga pangunahing konsepto ng Microsoft Agent Framework.

Patakbuhin nang lokal ang iyong code ng Microsoft Agent Framework, i-deploy ito sa Microsoft Foundry bilang naka-host na agent, o ikonekta ito sa isang Foundry prompt agent. Kapag prompt agent ang ginamit, Foundry ang nagpapatakbo ng orkestrasyon ng agent na iyon; kapag naka-host na agent ang dineploy, ang iyong code ang namamahala sa orkestrasyon habang Foundry ang namamahala sa pagho-host. Suriin ang [Mga uri ng Microsoft agent sa isang sulyap sa Aralin 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) upang maihiwalay ang pagpili ng framework sa pagpili ng runtime at pagho-host.

## Mga Pangunahing Konsepto ng Microsoft Agent Framework

### Mga Agent

![Agent Framework](../../../translated_images/tl/agent-components.410a06daf87b4fef.webp)

**Paglikha ng mga Agent**

Ginagawa ang agent sa pamamagitan ng pagtukoy sa serbisyo ng inference (Provider ng LLM), isang
hanay ng mga tagubiling susundin ng AI Agent, at isang itinalagang `name`.
I-install ang mga dependency ng kurso at i-configure ang iyong proyekto sa Microsoft Foundry
gamit ang [gabay sa pag-setup ng kurso](../00-course-setup/README.md) bago patakbuhin
ang mga halimbawang ito.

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

Para sa standalone na Azure OpenAI endpoint, tingnan ang [sample ng Azure OpenAI sa Aralin 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

May kasama ring dalawang OpenAI client ang Agent Framework. Ang pagkakaiba ng mga ito ay kung aling
API ang tinatawagan nila:

• **`OpenAIChatClient`**: Gumagamit ng Responses API, ang mas bagong API na ginagamit ng kursong ito para sa mga agent at tool.

• **`OpenAIChatCompletionClient`**: Gumagamit ng Chat Completions API, ang mas lumang API na “magpadala ng mga mensahe at tumanggap ng mensahe bilang tugon” na ginagamit pa rin ng maraming umiiral na app.

Sa kursong ito, kumokonekta ang parehong client sa isang model deployment sa Microsoft Foundry. Ipinapasa mo sa
mga ito ang `azure_endpoint` at `credential`, gamit ang `AZURE_OPENAI_ENDPOINT` at
`AZURE_OPENAI_DEPLOYMENT` mga value mula sa [gabay sa pag-setup ng kurso](../00-course-setup/README.md):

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

Kung hindi ka sigurado kung alin ang pipiliin, piliin ang `OpenAIChatClient`. Ang `model` value ay ang
pangalan ng iyong Foundry deployment, kaya sinusunod nito ang
[iskedyul ng pagreretiro ng modelo ng Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
sa halip na iskedyul ng OpenAI.

Para sa endpoint ng Chat Completions na tugma sa OpenAI, tukuyin ang base URL at modelo nito.
Nangangailangan din ng [MiniMax](https://platform.minimaxi.com/) ang halimbawang ito `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Para sa mga remote agent na gumagamit ng A2A protocol, tingnan ang [sample ng A2A sa Aralin 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Pagpapatakbo ng mga Agent**

Gamitin ang `agent.run()` para sa kumpletong tugon. Para makatanggap ng mga update habang dumarating ang mga ito,
ulitin ang bawat `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Maaari ring magkaroon ng mga opsyon ang bawat pagpapatakbo ng agent para i-customize ang mga parameter gaya ng `max_tokens` ginagamit ng agent, `tools` na maaaring tawagin ng agent na iyon, at maging ang `model` mismo na ginagamit ng agent.

Kapaki-pakinabang ito sa mga sitwasyong kailangan ang mga partikular na modelo o tool para makumpleto ang gawain ng user.

**Mga Tool**

Maaaring tukuyin ang mga tool kapag itinatakda ang agent:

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

at gayundin kapag pinapatakbo ang agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Mga Session ng Agent**

Gamitin ang `agent.create_session()` at ipasa ang parehong session sa bawat pagpapatakbo para mapanatili ang
kalagayan ng pag-uusap sa magkakasunod na turn. Hindi naibabahagi ng pagpapatakbong walang session ang konteksto
sa susunod na pagpapatakbo.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Pagkatapos, maaari mong i-serialize ang session para maiimbak at magamit sa ibang pagkakataon:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware ng Agent**

Nakikipag-ugnayan ang mga agent sa mga tool at LLM para makumpleto ang mga gawain ng user. Sa ilang sitwasyon, gusto nating magsagawa o sumubaybay ng mga pagkilos sa pagitan ng mga interaksiyong ito. Nagbibigay-daan ang middleware ng agent na gawin ito sa pamamagitan ng:

*Function Middleware*

Nagbibigay-daan ang middleware na ito na magsagawa ng pagkilos sa pagitan ng agent at function/tool na tatawagin nito. Halimbawa, maaari itong gamitin kung gusto mong magtala ng impormasyon tungkol sa pagtawag sa function.

Sa code sa ibaba `next` tinutukoy kung tatawagin ang susunod na middleware o ang aktuwal na function.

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

*Chat Middleware*

Nagbibigay-daan ang middleware na ito na magsagawa o magtala ng pagkilos sa pagitan ng agent at ng mga kahilingang ipinapadala sa LLM.

Naglalaman ito ng mahahalagang impormasyon gaya ng `messages` na ipinapadala sa serbisyo ng AI.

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

**Memory ng Agent**

Sa aralin tungkol sa [Memory ng Agent](../13-agent-memory/README.md), nakita mo kung bakit mahalaga ang memory:
tinutulungan nitong matandaan ng agent ang sinabi mo rito, kaya hindi mo na kailangang ulitin ang sarili mo.
Nagbibigay ang Microsoft Agent Framework ng tatlong pundasyong bahagi para sa memory, at bawat isa ay
nakabatay sa nauna rito. Hindi mo kailangang gamitin ang tatlo nang sabay-sabay. Magsimula sa mga session at
idagdag ang iba kapag kinailangan na ng agent mo.

*Panandaliang memory gamit ang mga session*

Ang isang **session** ay naglalaman ng kasaysayan ng iisang pag-uusap. Isipin ito bilang notepad na
ginagamit ng agent habang nag-uusap kayo. Natalakay na ang mga session sa seksyong Mga Session ng Agent sa itaas:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Wala nang kailangang dagdag na i-setup. Iniimbak ng Agent Framework ang mga mensahe sa session para
sa iyo gamit ang built-in na **provider ng kasaysayan** (isang component na naglo-load at nagse-save ng mga mensahe)
na tinatawag na `InMemoryHistoryProvider`. Tumatagal lang ang notepad na ito habang tumatakbo ang iyong program.

*Pagse-save ng pag-uusap para magamit sa ibang pagkakataon*

Para maipagpatuloy ang pag-uusap pagkatapos mag-restart ang app mo, i-save ang session at i-load itong muli.
`to_dict()` ginagawang simpleng data ang session, kasama ang kasaysayan nito, na maaari mong iimbak bilang JSON:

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

Makakasagot ang agent ng “Lisbon” dahil napanatili sa naibalik na session ang mga naunang
mensahe. Karaniwang nagtatago ang isang aktuwal na app ng naka-save na session para sa bawat user sa isang database sa halip
na sa lokal na file.

*Pangmatagalang memory gamit ang mga provider ng konteksto*

Kung minsan, dapat matandaan ng agent ang isang katotohanan sa iba't ibang *magkakaibang* pag-uusap, gaya ng
paboritong upuan ng isang manlalakbay. Isang **provider ng konteksto** ang nangangasiwa rito. Isa itong maliit na klase na may
dalawang hook na tinatawag ng Agent Framework sa bawat pagpapatakbo:

• **`before_run`**: Tumatakbo bago tawagin ang modelo. Gamitin ito para idagdag ang dapat tandaan ng agent, gaya ng “Mas gusto ng manlalakbay na ito ang upuang malapit sa bintana.”

• **`after_run`**: Tumatakbo pagkatapos tumugon ang modelo. Gamitin ito para matukoy ang mga bagong katotohanang dapat tandaan.

Narito ang isang maliit na provider na nakaaalala ng isang uri ng kagustuhan:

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

Para magamit ito, ipasa ang provider sa `as_agent()` kasama ang parehong `client` na ginawa mo sa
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
iminumungkahi pa rin ng agent ang upuang malapit sa bintana dahil `before_run` idinagdag ng
ang naka-save na kagustuhan sa mga tagubilin nito. Patuloy ding gagana ang mga session gaya ng dati: awtomatikong idinaragdag ng Agent Framework ang
built-in nitong provider ng kasaysayan maliban kung sarili mong provider ang ibibigay mo.

Sa halimbawang ito, pinananatili sa memory ang mga kagustuhan ng bawat user, na ayos lang para sa pag-aaral.
Sa aktuwal na app, ise-save mo ang mga ito para sa bawat user sa isang database. Isinasaksak sa parehong paraan ang mga handa nang serbisyo ng memory.
Halimbawa, ang opsyonal na `agent-framework-mem0` package (na bersiyong paunang labas
sa panahon ng pagsulat nito) ay nagbibigay ng `Mem0ContextProvider`, na nag-iimbak ng mga memory sa
[Mem0](../13-agent-memory/README.md#mem0).

**Observability ng Agent**

Mahalaga ang observability sa pagbuo ng mga maaasahan at madaling panatilihing sistemang agentic. Isinasama ng MAF ang OpenTelemetry upang magbigay ng tracing at mga meter para sa mas mahusay na observability.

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

Nagbibigay ang MAF ng mga workflow na may paunang itinakdang mga hakbang para makumpleto ang isang gawain, at isinasama rito ang mga AI agent bilang mga component sa mga hakbang na iyon.

Binubuo ang mga workflow ng iba't ibang component na nagbibigay ng mas mahusay na kontrol sa daloy. Nagbibigay-daan din ang mga workflow sa **orkestrasyon ng maraming agent** at **checkpointing** para i-save ang mga estado ng workflow.

Ang mga pangunahing component ng workflow ay:

**Mga Executor**

Tumatanggap ng mga input message ang mga executor, isinasagawa ang mga nakatalagang gawain, at pagkatapos ay gumagawa ng output message. Sa ganitong paraan, umuusad ang workflow tungo sa pagkumpleto ng mas malaking gawain. Maaaring AI agent o custom na lohika ang mga executor.

**Mga Edge**

Ginagamit ang mga edge para tukuyin ang daloy ng mga mensahe sa isang workflow. Maaaring kabilang dito ang:

*Mga Direktang Edge* - Mga simpleng koneksiyong isa-sa-isa sa pagitan ng mga executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Mga Kondisyonal na Edge* - Ina-activate kapag natugunan ang isang partikular na kundisyon. Halimbawa, kapag walang bakanteng kuwarto sa hotel, maaaring magmungkahi ang isang executor ng iba pang opsyon.

*Mga Switch-case Edge* - Niruruta ang mga mensahe sa iba't ibang executor batay sa mga itinakdang kundisyon. Halimbawa, kung may priyoridad na access ang customer sa paglalakbay, maaaring pangasiwaan ang mga gawain niya sa pamamagitan ng ibang workflow.

*Mga Fan-out Edge* - Nagpapadala ng isang mensahe sa maraming target.

*Mga Fan-in Edge* - Nangangalap ng maraming mensahe mula sa iba't ibang executor at ipinapadala ang mga ito sa iisang target.

**Mga Event**

Tingnan ang `event.type` sa bawat `WorkflowEvent` para malaman kung ano ang nangyari:

- `started` - Nagsisimula ang pagpapatakbo ng workflow
- `output` - Gumagawa ng output ang workflow sa `event.data`
- `failed` - Nagtatapos ang workflow dahil sa isang error
- `executor_invoked` - Nagsisimulang magproseso ang isang executor
- `executor_completed` - Tinatapos ng isang executor ang pagproseso
- `request_info` - Humihiling ng input ang isang executor. Gamitin ang `event.request_id` para ipadala ang sagot.

## Mga Advanced na Pattern ng MAF

Sinasaklaw ng mga seksyon sa itaas ang mahahalagang konsepto ng Microsoft Agent Framework. Habang bumubuo ka ng mas komplikadong mga agent, narito ang ilang advanced na pattern na dapat isaalang-alang:

- **Pagsasama-sama ng Middleware**: Pagsamahin ang maraming middleware handler (pagtatala ng log, pagpapatunay, paglilimita ng rate) gamit ang function at chat middleware para sa mas detalyadong pagkontrol sa gawi ng agent.
- **Checkpointing ng Workflow**: Gumamit ng mga workflow event at serialization para i-save at ipagpatuloy ang mga prosesong agent na matagal patakbuhin.
- **Dinamikong Pagpili ng Tool**: Pagsamahin ang RAG sa mga paglalarawan ng tool at pagpaparehistro ng tool ng MAF upang ipakita lamang ang mga kaugnay na tool para sa bawat query.
- **Pagpapasa sa Ibang Agent**: Gumamit ng mga workflow edge at kondisyunal na pagruruta para iugnay ang pagpapasa ng gawain sa pagitan ng mga espesyalisadong agent.

## Pagho-host ng mga LangChain / at LangGraph Agent sa Microsoft Foundry

**Interoperable sa mga framework** ang Microsoft Agent Framework — hindi ka limitado sa mga agent na ginawa gamit ang MAF. Kung mayroon ka nang agent na ginawa gamit ang **LangChain** o **LangGraph**, maaari mo itong patakbuhin bilang **Microsoft Foundry hosted agent** para pamahalaan ng Foundry ang runtime, mga session, scaling, pagkakakilanlan, at mga protocol endpoint para sa iyo, habang nananatili sa LangGraph ang lohika ng iyong agent.

Ginagawa ito gamit ang paketeng `langchain_azure_ai.agents.hosting`, na naglalantad ng na-compile na LangGraph graph sa pamamagitan ng mga protocol ding ginagamit ng mga Foundry hosted agent.

**1. I-install ang hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Ini-install ng extra na `hosting` ang mga library ng Foundry protocol: `azure-ai-agentserver-responses` (ang endpoint na tugma sa OpenAI na `/responses`) at `azure-ai-agentserver-invocations` (ang pangkalahatang endpoint na `/invocations`).

**2. Pumili ng hosting protocol:**

| Protocol | Host class | Endpoint | Gamitin kapag |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Gusto mo ng chat na tugma sa OpenAI, streaming, history ng mga tugon, at pag-uugnay ng mga pag-uusap — ang inirerekomendang default para sa mga conversational agent. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Kailangan mo ng custom na hugis ng JSON, endpoint na gaya ng webhook, o pagproseso na hindi conversational. |

Dahil ang **Responses API ang pangunahing API para sa pagbuo ng mga agent sa Foundry**, magsimula sa `ResponsesHostServer` para sa karamihan ng mga agent.

**3. I-configure ang mga environment variable** (`az login` muna para makapag-authenticate ang `DefaultAzureCredential`):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kapag tumakbo na ang agent bilang hosted agent sa Foundry, awtomatikong inilalagay ng platform ang `FOUNDRY_PROJECT_ENDPOINT`.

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

Patakbuhin ito nang lokal gamit ang `python main.py`, pagkatapos ay magpadala ng kahilingan sa Responses sa `http://localhost:8088/responses`.

**Mahahalagang gawi:**

- **Mga pag-uusap**: Ipinagpapatuloy ng mga client ang isang pag-uusap sa pamamagitan ng pagpasa ng `previous_response_id` o isang ID na `conversation`. Kung na-compile ang iyong graph gamit ang LangGraph checkpointer, iniuugnay ng Foundry ang estado ng pag-uusap sa checkpoint (gumamit ng durable checkpointer sa production; ayos na ang `MemorySaver` para sa lokal na pagsubok).
- **Human-in-the-loop**: Kung gumagamit ang iyong graph ng LangGraph `interrupt()`, inilalantad ng `ResponsesHostServer` ang nakabinbing interrupt bilang item na `function_call` / `mcp_approval_request` ng Responses, at nagpapatuloy ang mga client gamit ang katugmang `function_call_output` / `mcp_approval_response`.
- **I-deploy sa Foundry**: Ang lokal na halimbawang `ResponsesHostServer` na ito ay hindi, sa ganang sarili nito, isang template ng deployment sa Foundry. Para sa aktuwal na deployment, sundin ang kasalukuyang [mabilisang pagsisimula para sa hosted agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), piliin ang landas ng LangChain/LangGraph nito, at gamitin ang pinananatiling [sample ng Foundry hosted agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Nangangailangan ang deployment ng papel na **Foundry Project Manager** at ng mga karagdagang kinakailangan para sa proyekto; suriin ang template bago maglaan ng mga resource.

Makikita ang lokal na bersiyong maaaring patakbuhin ng halimbawang ito sa [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Para sa kumpletong gabay sa pagho-host ng LangGraph, kasama ang Invocations protocol, mga custom na schema ng kahilingan, at pag-troubleshoot, tingnan ang [I-host ang mga LangGraph agent bilang mga Foundry hosted agent](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Mga Sample ng Code 

Matatagpuan ang mga sample ng code para sa Microsoft Agent Framework sa repositoryong ito sa ilalim ng mga file na `xx-python-agent-framework` at `xx-dotnet-agent-framework`.

## May Iba Ka Pa Bang Tanong Tungkol sa Microsoft Agent Framework?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para makipagkilala sa iba pang nag-aaral, dumalo sa mga oras ng konsultasyon, at masagot ang iyong mga tanong tungkol sa AI Agents.
## Nakaraang Aralin

[Memory para sa mga AI Agent](../13-agent-memory/README.md)

## Susunod na Aralin

[Pagbuo ng mga Agent na Gumagamit ng Computer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->