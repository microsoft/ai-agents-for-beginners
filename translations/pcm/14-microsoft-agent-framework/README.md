# Exploring Microsoft Agent Framework

![Agent Framework](../../../translated_images/pcm/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduction

Dis lesson go cover:

- How to understand Microsoft Agent Framework: Important features and wetin e worth  
- Exploring di important concepts of Microsoft Agent Framework
- Advanced MAF patterns: Workflows, middleware, and memory

## Wetin You Go Learn

After you don finish dis lesson, you go sabi how to:

- Build AI Agents wey ready for production with Microsoft Agent Framework
- Use di main features of Microsoft Agent Framework for your Agentic use cases
- Use advanced patterns, including workflows, middleware, and observability

## Code Samples 

You fit find code samples for [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) for dis repository under `xx-python-agent-framework` and `xx-dotnet-agent-framework` files.

## How to Understand Microsoft Agent Framework

![Framework Intro](../../../translated_images/pcm/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) na Microsoft unified framework wey dem dey use build AI agents. E get flexibility to handle plenty different agentic use cases wey dey production and research environments, including:

- **Sequential Agent orchestration** for situations wey need workflows wey dey go step by step.
- **Concurrent orchestration** for situations wey agents need finish tasks at di same time.
- **Group chat orchestration** for situations wey agents fit work together on one task.
- **Handoff Orchestration** for situations wey agents dey hand over task to one another as dem dey finish di smaller tasks.
- **Magnetic Orchestration** for situations wey manager agent dey create and change task list, and coordinate subagents to finish di task.

To deliver AI Agents for Production, MAF don also include features for:

- **Observability** through OpenTelemetry, wey dey track every action wey AI Agent do, including tool invocation, orchestration steps, reasoning flows, and performance monitoring through Microsoft Foundry dashboards.
- **Security** by hosting agents directly on Microsoft Foundry, wey get security controls like role-based access, private data handling, and built-in content safety.
- **Durability** because Agent threads and workflows fit pause, continue, and recover from errors, wey dey make longer processes fit run.
- **Control** because e dey support human-in-the-loop workflows wey dey mark tasks as needing human approval.

Microsoft Agent Framework dey also focus on interoperability by:

- **Being Cloud-agnostic** - Agents fit run for containers, on-prem, and across different clouds.
- **Being Provider-agnostic** - You fit create agents through di SDK wey you prefer, including Azure OpenAI and OpenAI
- **Integrating Open Standards** - Agents fit use protocols like Agent-to-Agent(A2A) and Model Context Protocol (MCP) to discover and use other agents and tools.
- **Plugins and Connectors** - You fit connect to data and memory services like Microsoft Fabric, SharePoint, Pinecone, and Qdrant.

Make we see how dem dey use dese features for some main concepts of Microsoft Agent Framework.

Run your Microsoft Agent Framework code for your own machine, deploy am to Microsoft Foundry as hosted agent, or connect am to Foundry prompt agent. If you use prompt agent, Foundry dey run the agent orchestration; if you deploy hosted agent, na your code dey control orchestration while Foundry dey manage hosting. Check [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) to separate your framework choice from your runtime and hosting choices.

## Important Concepts of Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/pcm/agent-components.410a06daf87b4fef.webp)

**Creating Agents**

Dem dey create agent by defining di inference service (LLM Provider), one
set of instructions wey di AI Agent go follow, and one `name` wey dem assign.
Install di course dependencies and set up your Microsoft Foundry project
with di [course setup guide](../00-course-setup/README.md) before you run
dese examples.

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

For standalone Azure OpenAI endpoint, see di [Lesson 2 Azure OpenAI sample](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
If you also use OpenAI, set `OPENAI_API_KEY` for your environment. `OpenAIChatClient`
dey use Responses API and `OpenAIChatCompletionClient` dey use Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

For OpenAI-compatible Chat Completions endpoint, specify its base URL and model.
Dis [MiniMax](https://platform.minimaxi.com/) example also need `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

For remote agents wey dey use A2A protocol, see di [Lesson 11 A2A sample](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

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

Each agent run fit also get options to customize parameters like `max_tokens` wey di agent dey use, `tools` wey dat agent fit call, and even di `model` wey di agent dey use.

Dis dey useful for situations wey need specific models or tools to finish user task.

**Tools**

You fit define tools when you dey define di agent:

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

and you fit also define dem when you dey run di agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agent Sessions**

Use `agent.create_session()` and pass di same session to each run so e go keep
conversation state between turns. If run no get session, e no go share context
with later run.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

You fit then serialize di session and store am to use am later:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agents dey interact with tools and LLMs to finish user tasks. For some situations, we wan run or track wetin dey happen between dese interactions. Agent middleware dey help us do dis through:

*Function Middleware*

Dis middleware dey let us run action between di agent and function/tool wey e go call. One example na when you wan log something about di function call.

For di code below `next` dey decide whether to call di next middleware or di actual function.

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

Dis middleware dey let us run or log action between di agent and requests between di LLM.

E get important information like di `messages` wey dem dey send to di AI service.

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

As di `Agentic Memory` lesson talk about, memory na important part of helping agent work across different contexts. MAF get several different types of memory:

*In-Memory Storage*

Dis na memory wey dem store in sessions while di application dey run.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistent Messages*

Dem dey use dis memory to store conversation history across different sessions. Dem dey define am with `chat_message_store_factory` :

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

Dem dey add dis memory to di context before agents run. Dem fit store dis memory for external services like mem0:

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

Observability dey important for building agentic systems wey dey reliable and easy to maintain. MAF dey integrate with OpenTelemetry to provide tracing and meters for better observability.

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

MAF get workflows wey be steps dem don define ahead to finish task, and dem include AI agents as parts of those steps.

Different components dey make up workflows to give better control flow. Workflows dey also support **multi-agent orchestration** and **checkpointing** to save workflow states.

Di main components of workflow na:

**Executors**

Executors dey receive input messages, do di tasks wey dem assign to dem, and then produce output message. Dis dey move di workflow forward toward finishing di bigger task. Executor fit be AI agent or custom logic.

**Edges**

Dem dey use edges to define how messages dey flow for workflow. Dem fit be:

*Direct Edges* - Simple one-to-one connections between executors:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Conditional Edges* - Dem dey activate am after e meet certain condition. For example, if hotel rooms no dey available, executor fit suggest other options.

*Switch-case Edges* - Dem dey route messages to different executors based on conditions wey dem define. For example, if travel customer get priority access, dem go handle their tasks through another workflow.

*Fan-out Edges* - Send one message to plenty targets.

*Fan-in Edges* - Collect plenty messages from different executors and send dem to one target.

**Events**

To give better observability into workflows, MAF get built-in events for execution, including:

- `WorkflowStartedEvent`  - Workflow execution don start
- `WorkflowOutputEvent` - Workflow don produce output
- `WorkflowErrorEvent` - Workflow get error
- `ExecutorInvokeEvent`  - Executor don start processing
- `ExecutorCompleteEvent`  -  Executor don finish processing
- `RequestInfoEvent` - Dem don send request

## Advanced MAF Patterns

Di sections above don cover di important concepts of Microsoft Agent Framework. As you dey build more complex agents, here be some advanced patterns wey you fit consider:

- **Middleware Composition**: Link plenty middleware handlers together (logging, auth, rate-limiting) with function and chat middleware so you fit control agent behavior well well.
- **Workflow Checkpointing**: Use workflow events and serialization to save and continue long-running agent processes.
- **Dynamic Tool Selection**: Combine RAG over tool descriptions with MAF's tool registration so you fit show only tools wey relate to each query.
- **Multi-Agent Handoff**: Use workflow edges and conditional routing to coordinate handoffs between specialized agents.

## Hosting LangChain / LangGraph Agents on Microsoft Foundry

Microsoft Agent Framework dey **work with different frameworks** — you no dey limited to agents wey dem write with MAF. If you don already build agent with **LangChain** or **LangGraph**, you fit run am as **Microsoft Foundry hosted agent** so Foundry go manage runtime, sessions, scaling, identity, and protocol endpoints for you, while your agent logic stay for LangGraph.

Dem dey do dis with di `langchain_azure_ai.agents.hosting` package, wey dey expose compiled LangGraph graph through di same protocols wey Foundry hosted agents dey use.

**1. Install di hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Di `hosting` extra dey install Foundry protocol libraries: `azure-ai-agentserver-responses` (di OpenAI-compatible `/responses` endpoint) and `azure-ai-agentserver-invocations` (di general-purpose `/invocations` endpoint).

**2. Choose hosting protocol:**

| Protocol | Host class | Endpoint | Use when |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | You wan OpenAI-compatible chat, streaming, response history, and conversation threading — di recommended default for conversational agents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | You need custom JSON shape, webhook-style endpoint, or processing wey no dey conversational. |

Because **Responses API na di main API for agent-style development in Foundry**, start with `ResponsesHostServer` for most agents.

**3. Set environment variables** (`az login` first so `DefaultAzureCredential` fit authenticate):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

When di agent later run as hosted agent in Foundry, di platform go add `FOUNDRY_PROJECT_ENDPOINT` automatically.

**4. Make LangGraph agent available through Responses protocol:**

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

Run am locally with `python main.py`, then send Responses request to `http://localhost:8088/responses`.

**Important behaviors:**

- **Conversations**: Clients dey continue conversation by passing `previous_response_id` or `conversation` ID. If you compile your graph with LangGraph checkpointer, Foundry dey connect conversation state to di checkpoint (use durable checkpointer for production; `MemorySaver` dey okay for local testing).
- **Human-in-the-loop**: If your graph dey use LangGraph `interrupt()`, `ResponsesHostServer` dey show di pending interrupt as Responses `function_call` / `mcp_approval_request` item, and clients dey continue with matching `function_call_output` / `mcp_approval_response`.
- **Deploy to Foundry**: Dis local `ResponsesHostServer` example no be Foundry deployment template by itself. To do real deployment, follow di latest [hosted-agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), choose its LangChain/LangGraph path, and use di maintained [Foundry hosted-agent sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Deployment need **Foundry Project Manager** role and extra project requirements; check di template before you create resources.

One version wey you fit run for your local environment dey for [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). To see the full walkthrough on how to host LangGraph, including the Invocations protocol, custom request schemas, and how to troubleshoot problems, see [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Code Samples

You fit find code samples for Microsoft Agent Framework for this repository under `xx-python-agent-framework` and `xx-dotnet-agent-framework` files.

## You Get More Questions About Microsoft Agent Framework?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) make you meet other learners, attend office hours and get answers to your questions about AI Agents.
## Previous Lesson

[Memory for AI Agents](../13-agent-memory/README.md)

## Next Lesson

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->