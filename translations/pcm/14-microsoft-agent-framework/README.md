# Explore Microsoft Agent Framework

![Agent Framework](../../../translated_images/pcm/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduction

Dis lesson go cover:

- Understand Microsoft Agent Framework: Important Features and Wetin E Fit Do  
- Explore Important Ideas for Microsoft Agent Framework
- Advanced MAF Patterns: Workflows, Middleware, and Memory

## Wetin You Go Learn

After you finish dis lesson, you go sabi how to:

- Build AI Agents wey ready for production wit Microsoft Agent Framework
- Use the main features of Microsoft Agent Framework for your Agentic Use Cases
- Use advanced patterns, including workflows, middleware, and observability

## Code Samples 

You fit find code samples for [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) for dis repository under `xx-python-agent-framework` and `xx-dotnet-agent-framework` files.

## Understand Microsoft Agent Framework

![Framework Intro](../../../translated_images/pcm/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) na Microsoft unified framework wey dem use build AI agents. E dey flexible to handle plenty different agentic use cases for production and research environments, including:

- **Sequential Agent orchestration** for situations wey need step-by-step workflows.
- **Concurrent orchestration** for situations wey agents need complete tasks for the same time.
- **Group chat orchestration** for situations wey agents fit work together on one task.
- **Handoff Orchestration** for situations wey agents dey hand task give one another as dem dey complete subtasks.
- **Magnetic Orchestration** for situations wey manager agent dey create and change task list, and coordinate subagents to complete the task.

To deliver AI Agents for production, MAF don also include features for:

- **Observability** wey dey use OpenTelemetry to track every action wey AI Agent do, including tool invocation, orchestration steps, reasoning flows, and performance monitoring through Microsoft Foundry dashboards.
- **Security** by hosting agents directly on Microsoft Foundry, wey get security controls like role-based access, private data handling, and built-in content safety.
- **Durability** as Agent threads and workflows fit pause, continue, and recover from errors, so dem fit run for longer time.
- **Control** as e dey support human-in-the-loop workflows wey mark tasks wey need human approval.

Microsoft Agent Framework also dey focus on working well with other systems by:

- **No Dependence on One Cloud** - Agents fit run inside containers, on-prem, and across different clouds.
- **No Dependence on One Provider** - You fit create agents wit the SDK wey you prefer, including Azure OpenAI and OpenAI
- **Use Open Standards** - Agents fit use protocols like Agent-to-Agent(A2A) and Model Context Protocol (MCP) to find and use other agents and tools.
- **Plugins and Connectors** - You fit connect to data and memory services like Microsoft Fabric, SharePoint, Pinecone, and Qdrant.

Make we see how dem dey use these features with some of the main ideas for Microsoft Agent Framework.

Run your Microsoft Agent Framework code for your own computer, deploy am to Microsoft Foundry as hosted agent, or connect am to Foundry prompt agent. If you use prompt agent, Foundry dey run the agent orchestration; if you deploy hosted agent, your code dey control the orchestration while Foundry dey manage the hosting. Read [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) to separate your framework choice from your runtime and hosting choices.

## Important Ideas for Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/pcm/agent-components.410a06daf87b4fef.webp)

**Create Agents**

You dey create agent by defining the inference service (LLM Provider), some instructions wey the AI Agent go follow, and an assigned
set of instructions for the AI Agent to follow, and an assigned `name`.
Install the course dependencies and set up your Microsoft Foundry project
using the [course setup guide](../00-course-setup/README.md) before you run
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

For standalone Azure OpenAI endpoint, read the [Lesson 2 Azure OpenAI sample](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework get two OpenAI clients too. The difference between dem na the
API wey dem dey call:

• **`OpenAIChatClient`**: E dey use Responses API, wey na the newer API wey dis course dey use for agents and tools.

• **`OpenAIChatCompletionClient`**: E dey use Chat Completions API, wey na the older API wey dey "send messages, get one message back" and plenty existing apps still dey use.

For dis course, both clients dey connect to model deployment for Microsoft Foundry. Pass
them `azure_endpoint` and `credential`, using the `AZURE_OPENAI_ENDPOINT` and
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

For Chat Completions endpoint wey dey compatible with OpenAI, specify the base URL and model.
Dis [MiniMax](https://platform.minimaxi.com/) example need am too `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

For remote agents wey dey use A2A protocol, read the [Lesson 11 A2A sample](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Run Agents**

Use `agent.run()` to get the full response. To receive updates as dem dey arrive,
iterate over `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Each agent run fit also get options to customize parameters like `max_tokens` wey the agent dey use, `tools` wey the agent fit call, and even the `model` wey the agent dey use.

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

Use `agent.create_session()` and pass the same session to each run to keep
conversation state across turns. Run wey no get session no dey share context
with later run.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

After dat, you fit serialize the session to save am for later use:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agents dey use tools and LLMs to finish user tasks. For some situations, we want to run or track things between these interactions. Agent middleware dey make us do dis through:

*Function Middleware*

Dis middleware dey let us run action between the agent and the function/tool wey e go call. For example, you fit use am to log the function call.

For the code below `next` dey decide whether to call the next middleware or the function itself.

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

Dis middleware dey let us run or log action between the agent and the requests wey dey pass between the LLM.

Dis one get important information like the `messages` wey dem dey send to the AI service.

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

For the [Agent Memory lesson](../13-agent-memory/README.md), you don see why memory matter:
e dey help agent remember wetin you tell am, so you no go need repeat yourself.
Microsoft Agent Framework get three building blocks for memory, and each one
builds on the one before am. You no need all three at once. Start with sessions and
add the other ones when your agent need dem.

*Short-term memory with sessions*

One **session** dey hold the history of one conversation. Think of am like notepad wey the agent
dey use as una dey talk. You don meet sessions for Agent Sessions section above:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

You no need set up anything extra. Agent Framework dey keep the messages for the session for
you, using built-in **history provider** (wey na component wey dey load and save messages)
wey dem dey call `InMemoryHistoryProvider`. Dis notepad go last only as long as your program dey run.

*Save conversation for later*

To continue conversation after your app restart, save the session and load am again.
`to_dict()` dey turn the session, including the history, into plain data wey you fit store as JSON:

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

The agent fit answer "Lisbon" because the restored session still get the earlier
messages. Real app go usually keep one saved session for each user inside database instead
of local file.

*Long-term memory with context providers*

Sometimes agent suppose remember one fact across *different* conversations, like one
traveler favorite seat. One **context provider** dey handle dis. Na small class wey get
two hooks wey Agent Framework dey call for every run:

• **`before_run`**: E dey run before model call. Use am to add wetin the agent suppose remember, like "This traveler prefer window seat".

• **`after_run`**: E dey run after model reply. Use am to find new facts wey worth keeping.

Na small provider be dis wey dey remember one kind of preference:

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

To use am, pass the provider to `as_agent()` with the same `client` wey you create for the
beginning of dis lesson:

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

The second run dey start new session, so e no fit see the first conversation. The
agent still dey suggest window seat because `before_run` add the saved preference
to its instructions. Sessions still dey work as before too: Agent Framework dey add its
built-in history provider automatically unless you provide your own.

Dis example dey keep preference for every user in memory, and dat one dey okay for learning.
For real app, you go save each user's own for database. Ready-made memory services dey connect
the same way. For example, the optional `agent-framework-mem0` package (wey be prerelease
when dem write dis) dey provide `Mem0ContextProvider`, wey dey store memories inside
[Mem0](../13-agent-memory/README.md#mem0).

**Agent Observability**

Observability dey important for building agentic systems wey reliable and easy to maintain. MAF dey work with OpenTelemetry to provide tracing and meters for better observability.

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

MAF get workflows wey be steps wey dem don define ahead to complete task, and dem include AI agents as components inside those steps.

Workflows get different components wey dey give better control over how things flow. Workflows dey also support **multi-agent orchestration** and **checkpointing** to save workflow states.

The main components of workflow na:

**Executors**

Executors dey receive input messages, do the tasks wey dem assign give dem, then produce output message. Dis dey move workflow forward toward completing the bigger task. Executor fit be AI agent or custom logic.

**Edges**

Dem dey use edges to define how messages dey flow for workflow. Dem fit be:

*Direct Edges* - Simple connection between one executor and one other executor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Conditional Edges* - Dem go start work after one condition happen. For example, if hotel rooms no dey available, one executor fit suggest other options.

*Switch-case Edges* - Dem dey send messages to different executors based on conditions wey dem don define. For example, if travel customer get priority access, another workflow go handle their tasks.

*Fan-out Edges* - Send one message to plenty targets.

*Fan-in Edges* - Gather plenty messages from different executors and send dem to one target.

**Events**

To make workflows easier to observe, MAF get built-in events for execution, including:

- `WorkflowStartedEvent`  - Workflow execution don start
- `WorkflowOutputEvent` - Workflow don produce output
- `WorkflowErrorEvent` - Workflow don encounter error
- `ExecutorInvokeEvent`  - Executor don start processing
- `ExecutorCompleteEvent`  - Executor don finish processing
- `RequestInfoEvent` - Dem don send request

## Advanced MAF Patterns

The sections above don cover the main ideas for Microsoft Agent Framework. As you dey build more complex agents, here be some advanced patterns to consider:

- **Middleware Composition**: Join plenty middleware handlers together (logging, auth, rate-limiting) using function and chat middleware to get fine control over agent behavior.
- **Workflow Checkpointing**: Use workflow events and serialization to save and continue long-running agent processes.
- **Dynamic Tool Selection**: Combine RAG over tool descriptions with MAF's tool registration so each query go only show relevant tools.
- **Multi-Agent Handoff**: Use workflow edges and conditional routing to coordinate handoffs between agents wey get special skills.

## Host LangChain / and LangGraph Agents for Microsoft Foundry

Microsoft Agent Framework na **wey fit work across frameworks** — you no dey limited to agents wey dem write wit MAF. If you don already build agent wit **LangChain** or **LangGraph**, you fit run am as **Microsoft Foundry hosted agent** so Foundry go manage the runtime, sessions, scaling, identity, and protocol endpoints for you, while your agent logic dey for LangGraph.

Dem dey do dis wit the `langchain_azure_ai.agents.hosting` package, wey dey expose compiled LangGraph graph through the same protocols wey Foundry hosted agents dey use.

**1. Install the hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

The `hosting` extra dey install the Foundry protocol libraries: `azure-ai-agentserver-responses` (the OpenAI-compatible `/responses` endpoint) and `azure-ai-agentserver-invocations` (the generic `/invocations` endpoint).

**2. Choose a hosting protocol:**

| Protocol | Host class | Endpoint | Use am when |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | You want OpenAI-compatible chat, streaming, response history, and conversation threading — na the recommended default for conversational agents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | You need custom JSON shape, webhook-style endpoint, or processing wey no be conversational. |

Because the **Responses API na the main API for agent-style development for Foundry**, start wit `ResponsesHostServer` for most agents.

**3. Configure environment variables** (`az login` first so `DefaultAzureCredential` fit authenticate):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

When the agent later run as hosted agent for Foundry, the platform go inject `FOUNDRY_PROJECT_ENDPOINT` automatically.

**4. Expose LangGraph agent through the Responses protocol:**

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

Run am locally wit `python main.py`, then send Responses request to `http://localhost:8088/responses`.

**Key behaviors:**

- **Conversations**: Clients dey continue conversation by passing `previous_response_id` or one `conversation` ID. If your graph use LangGraph checkpointer when dem compile am, Foundry dey tie conversation state to the checkpoint (use durable checkpointer for production; `MemorySaver` dey okay for local testing).
- **Human-in-the-loop**: If your graph use LangGraph `interrupt()`, `ResponsesHostServer` dey show the pending interrupt as Responses `function_call` / `mcp_approval_request` item, and clients dey resume wit matching `function_call_output` / `mcp_approval_response`.
- **Deploy to Foundry**: Dis local `ResponsesHostServer` example no be Foundry deployment template by itself. To do real deployment, follow the current [hosted-agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), choose the LangGraph path, and use the maintained/Foundry hosted-agent sample [. Deployment need the](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)Foundry Project Manager **role and extra project prerequisites; check the template before you provision resources.** A runnable local version of dis example dey inside

code-samples [14-langchain-hosted-agent.py/. To see the full LangGraph hosting walkthrough, including the Invocations protocol, custom request schemas, and troubleshooting, check](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)Host LangGraph agents as Foundry hosted agents [Code samples](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## You fit find code samples for Microsoft Agent Framework for dis repository under 

and `xx-python-agent-framework` files. `xx-dotnet-agent-framework` You Get More Questions About Microsoft Agent Framework?

## Join the

Microsoft Foundry Discord [to meet other learners, join office hours, and get answers to your AI Agents questions.](https://discord.com/invite/ATgtXmAS5D) Previous Lesson
## Memory for AI Agents

[Next Lesson](../13-agent-memory/README.md)

## Building Computer Use Agents

[CUA (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->