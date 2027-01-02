# Exploring Microsoft Agent Framework

![Agent Framework](../../../translated_images/pcm/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduction

Dis lesson go cover:

- Understanding Microsoft Agent Framework: Key Features and Value  
- Exploring the Key Concepts of Microsoft Agent Framework
- Advanced MAF Patterns: Workflows, Middleware, and Memory

## Learning Goals

After you finish dis lesson, you go know how to:

- Build AI Agents wey ready for production using Microsoft Agent Framework
- Use the core features of Microsoft Agent Framework for your Agentic use cases
- Use advanced patterns wey include workflows, middleware, and observability

## Code Samples 

You fit find code samples for [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) for dis repository under `xx-python-agent-framework` and `xx-dotnet-agent-framework` files.

## Understanding Microsoft Agent Framework

![Framework Intro](../../../translated_images/pcm/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) na Microsoft unified framework wey dem dey use build AI agents. E get flexibility to handle plenty different agentic use cases wey people dey see for both production and research environments, wey include:

- **Sequential Agent orchestration** for situations wey need workflows wey dey go step by step.
- **Concurrent orchestration** for situations wey agents need finish tasks at the same time.
- **Group chat orchestration** for situations wey agents fit work together on one task.
- **Handoff Orchestration** for situations wey agents dey hand over task to one another as dem dey finish subtasks.
- **Magnetic Orchestration** for situations wey manager agent dey create and change task list, then coordinate subagents to finish the task.

To deliver AI Agents for production, MAF don also include features for:

- **Observability** through OpenTelemetry, wey make every action of the AI Agent visible, including tool invocation, orchestration steps, reasoning flows, and performance monitoring through Microsoft Foundry dashboards.
- **Security** by hosting agents directly on Microsoft Foundry, wey include security controls like role-based access, private data handling, and built-in content safety.
- **Durability** because Agent threads and workflows fit pause, resume, and recover from errors, wey make longer-running processes possible.
- **Control** because e support human-in-the-loop workflows wey dey mark tasks as needing human approval.

Microsoft Agent Framework dey also focus on interoperability by:

- **Being Cloud-agnostic** - Agents fit run for containers, on-prem, and across different clouds.
- **Being Provider-agnostic** - You fit create agents through the SDK wey you prefer, including Azure OpenAI and OpenAI
- **Integrating Open Standards** - Agents fit use protocols like Agent-to-Agent(A2A) and Model Context Protocol (MCP) to discover and use other agents and tools.
- **Plugins and Connectors** - You fit connect to data and memory services like Microsoft Fabric, SharePoint, Pinecone and Qdrant.

Make we see how dem dey use these features with some of the core concepts of Microsoft Agent Framework.

Run your Microsoft Agent Framework code locally, deploy am to Microsoft Foundry as hosted agent, or connect am to Foundry prompt agent. If you use prompt agent, Foundry dey run that agent's orchestration; if you deploy hosted agent, your code dey control the orchestration while Foundry dey manage the hosting. Check [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) to understand the difference between your framework choice and your runtime and hosting choices.

## Key Concepts of Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/pcm/agent-components.410a06daf87b4fef.webp)

**Creating Agents**

To create agent, you go define the inference service (LLM Provider), one
set of instructions wey the AI Agent go follow, and one assigned `name`.
Install the course dependencies and set up your Microsoft Foundry project
with the [course setup guide](../00-course-setup/README.md) before you run
these examples.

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

If you wan use standalone Azure OpenAI endpoint, see the [Lesson 2 Azure OpenAI sample](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework get two OpenAI clients too. The difference between dem na the
API wey each one dey call:

• **`OpenAIChatClient`**: E dey use Responses API, the newer API wey dis course dey use for agents and tools.

• **`OpenAIChatCompletionClient`**: E dey use Chat Completions API, the older API wey dey "send messages, get one message back", wey plenty apps wey dey already exist still dey use.

For dis course, both clients dey connect to model deployment for Microsoft Foundry. You go give
dem `azure_endpoint` and `credential`, using the `AZURE_OPENAI_ENDPOINT` and
`AZURE_OPENAI_DEPLOYMENT` values from the [course setup guide](../00-course-setup/README.md):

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

If you no sure which one to choose, choose `OpenAIChatClient`. The `model` value na the
name of your Foundry deployment, so e dey follow the
[Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
instead of OpenAI own.

For OpenAI-compatible Chat Completions endpoint, specify the base URL and model.
Dis [MiniMax](https://platform.minimaxi.com/) example need `MINIMAX_API_KEY` too.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

For remote agents wey dey use A2A protocol, see the [Lesson 11 A2A sample](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Running Agents**

Use `agent.run()` to get complete response. To receive updates as dem dey come,
go through `agent.run(..., stream=True)` one by one.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Each agent run fit get options to customize things like `max_tokens` wey the agent dey use, `tools` wey the agent fit call, and even the `model` wey the agent dey use.

Dis one dey useful when you need specific models or tools to finish user task.

**Tools**

You fit define tools when you dey define the agent:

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

and when you dey run the agent too:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agent Sessions**

Use `agent.create_session()` and pass the same session to every run so e go keep
conversation state across turns. If you run am without session, e no go share context
with later run.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

You fit serialize the session after that to store am for later use:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agents dey interact with tools and LLMs to finish user tasks. For some situations, we wan run or track something between these interactions. Agent middleware dey allow us to do am through:

*Function Middleware*

Dis middleware dey allow us run action between the agent and function/tool wey e go call. For example, you fit use am if you wan log something about the function call.

For the code below, `next` dey define whether the next middleware or the actual function suppose run.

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

Dis middleware dey allow us run or log action between the agent and the requests between am and the LLM.

E get important information like the `messages` wey dem dey send to the AI service.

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

**Agent Memory**

For the [Agent Memory lesson](../13-agent-memory/README.md), you see why memory dey important:
e dey make agent remember wetin you tell am, so you no go need repeat yourself.
Microsoft Agent Framework give you three building blocks for memory, and each one
dey build on top the one before am. You no need use all three at once. Start with sessions and
add the others when your agent need dem.

*Short-term memory with sessions*

**Session** dey hold the history of one conversation. Think of am like notepad wey the agent
dey use as you dey talk. You don see sessions for the Agent Sessions section above:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

You no need set up anything extra. Agent Framework dey keep the messages for the session
for you, using built-in **history provider** (one component wey dey load and save messages)
wey dem call `InMemoryHistoryProvider`. Dis notepad dey last only while your program dey run.

*Saving a conversation for later*

To continue conversation after your app restart, save the session and load am again.
`to_dict()` dey turn the session, including its history, to plain data wey you fit store as JSON:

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

The agent fit answer "Lisbon" because the session wey you restore still get the earlier
messages. Real app go usually keep one saved session per user for database instead
of local file.

*Long-term memory with context providers*

Sometimes agent suppose remember one fact across *different* conversations, like
traveler favorite seat. **Context provider** dey handle dis one. Na small class wey get
two hooks wey Agent Framework dey call for every run:

• **`before_run`**: E dey run before the model get called. Use am to add wetin the agent suppose remember, like "This traveler prefers a window seat".

• **`after_run`**: E dey run after the model reply. Use am to find new facts wey worth keeping.

See small provider wey dey remember one kind of preference:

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

To use am, pass the provider to `as_agent()` with the same `client` wey you create for
the beginning of dis lesson:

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

The second run dey start fresh session, so e no fit see the first conversation. The
agent still dey suggest window seat, because `before_run` add the saved preference
to its instructions. Sessions still dey work like before too: Agent Framework dey add its
built-in history provider automatically unless you provide your own.

Dis example dey keep preferences for memory for every user, and e dey okay for learning.
For real app, you go save dem per user for database. Ready-made memory services dey plug
in the same way. For example, optional `agent-framework-mem0` package (wey still dey prerelease
as at the time wey dem write dis) dey provide `Mem0ContextProvider`, wey dey store memories for
[Mem0](../13-agent-memory/README.md#mem0).

**Agent Observability**

Observability dey important if you wan build agentic systems wey reliable and easy to maintain. MAF dey integrate with OpenTelemetry to provide tracing and meters so observability go better.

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

### Workflows

MAF get workflows wey be steps wey dem define ahead of time to finish task, and dem dey include AI agents as components for those steps.

Workflows get different components wey dey give better control over how things flow. Workflows dey also support **multi-agent orchestration** and **checkpointing** to save workflow states.

The main components of workflow na:

**Executors**

Executors dey receive input messages, do the tasks wey dem assign to dem, then produce output message. Dis dey move the workflow forward toward finishing the bigger task. Executors fit be AI agent or custom logic.

**Edges**

Dem dey use edges to define how messages dey flow for workflow. Dem fit be:

*Direct Edges* - Simple one-to-one connections between executors:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Conditional Edges* - Dem dey activate after one condition happen. For example, if hotel rooms no dey available, executor fit suggest other options.

*Switch-case Edges* - Dem dey route messages to different executors based on conditions wey dem define. For example, if travel customer get priority access, dem go handle their tasks through another workflow.

*Fan-out Edges* - Send one message to plenty targets.

*Fan-in Edges* - Collect plenty messages from different executors and send dem to one target.

**Events**

Check `event.type` for every `WorkflowEvent` to see wetin happen:

- `started` - Workflow execution dey start
- `output` - The workflow dey produce output for `event.data`
- `failed` - The workflow dey stop because error happen
- `executor_invoked` - Executor dey start to process
- `executor_completed` - Executor don finish processing
- `request_info` - Executor dey request input. Use `event.request_id` to send the answer.

## Advanced MAF Patterns

The sections above don cover the key concepts of Microsoft Agent Framework. As you dey build more complex agents, here be some advanced patterns wey you fit consider:

- **Middleware Composition**: Link plenty middleware handlers (logging, auth, rate-limiting) with function and chat middleware to get fine-grained control over agent behavior.
- **Workflow Checkpointing**: Use workflow events and serialization to save and continue long-running agent processes.
- **Dynamic Tool Selection**: Combine RAG over tool descriptions with MAF's tool registration to show only tools wey matter for each query.
- **Multi-Agent Handoff**: Use workflow edges and conditional routing to manage handoffs between agents wey specialize for different work.

## Hosting LangChain / LangGraph Agents on Microsoft Foundry

Microsoft Agent Framework na **framework-interoperable** — no be only agents wey dem write with MAF you fit use. If you don already build agent with **LangChain** or **LangGraph**, you fit run am as **Microsoft Foundry hosted agent** make Foundry manage runtime, sessions, scaling, identity, and protocol endpoints for you, while your agent logic dey inside LangGraph.

Dem dey do dis with di `langchain_azure_ai.agents.hosting` package, wey dey show compiled LangGraph graph through di same protocols wey Foundry hosted agents dey use.

**1. Install di hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Di `hosting` extra dey install Foundry protocol libraries: `azure-ai-agentserver-responses` (di OpenAI-compatible `/responses` endpoint) and `azure-ai-agentserver-invocations` (di general `/invocations` endpoint).

**2. Choose hosting protocol:**

| Protocol | Host class | Endpoint | Use am wen? |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | If you want OpenAI-compatible chat, streaming, response history, and conversation threading — na dis one we recommend by default for conversational agents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | If you need custom JSON shape, webhook-style endpoint, or processing wey no be conversational. |

Because **Responses API na di main API for agent-style development for Foundry**, start with `ResponsesHostServer` for most agents.

**3. Set environment variables** (`az login` first so `DefaultAzureCredential` go fit authenticate):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Wen di agent come dey run as hosted agent for Foundry, di platform go put `FOUNDRY_PROJECT_ENDPOINT` by itself.

**4. Make LangGraph agent available through di Responses protocol:**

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

Run am locally with `python main.py`, den send Responses request to `http://localhost:8088/responses`.

**Main things e dey do:**

- **Conversations**: Clients dey continue conversation by passing `previous_response_id` or `conversation` ID. If you compile your graph with LangGraph checkpointer, Foundry dey connect conversation state to di checkpoint (use durable checkpointer for production; `MemorySaver` dey okay for local testing).
- **Human-in-the-loop**: If your graph dey use LangGraph `interrupt()`, `ResponsesHostServer` dey show di pending interrupt as Responses `function_call` / `mcp_approval_request` item, and clients dey resume with matching `function_call_output` / `mcp_approval_response`.
- **Deploy to Foundry**: Dis local `ResponsesHostServer` example no be Foundry deployment template by itself. To do real deployment, follow di current [hosted-agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), choose di LangChain/LangGraph path, and use di maintained [Foundry hosted-agent sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Deployment need di **Foundry Project Manager** role and extra project requirements; check di template before you provision resources.

You fit run local version of dis example from [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). For full walkthrough on how to host LangGraph agents, including di Invocations protocol, custom request schemas, and troubleshooting, see [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Code Samples 

You fit find code samples for Microsoft Agent Framework for dis repository under `xx-python-agent-framework` and `xx-dotnet-agent-framework` files.

## You Get More Questions About Microsoft Agent Framework?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) make you meet other learners, join office hours and get answers to your AI Agents questions.
## Lesson Wey Come Before

[Memory for AI Agents](../13-agent-memory/README.md)

## Next Lesson

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->