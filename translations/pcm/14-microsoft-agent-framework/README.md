# Exploring Microsoft Agent Framework

![Agent Framework](../../../translated_images/pcm/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Introduction

Dis lesson go cover:

- Understanding Microsoft Agent Framework: Key Features and Value  
- Exploring the Key Concepts of Microsoft Agent Framework
- Advanced MAF Patterns: Workflows, Middleware, and Memory

## Learning Goals

After you finish dis lesson, you go sabi how to:

- Build Production Ready AI Agents using Microsoft Agent Framework
- Apply the core features of Microsoft Agent Framework to your Agentic Use Cases
- Use advanced patterns including workflows, middleware, and observability

## Code Samples 

Code samples for [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) dey for dis repository under `xx-python-agent-framework` and `xx-dotnet-agent-framework` files.

## Understanding Microsoft Agent Framework

![Framework Intro](../../../translated_images/pcm/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) na Microsoft unified framework wey dem use build AI agents. E get flexibility to handle all kain agentic use cases wey you fit see for production and research environments including:

- **Sequential Agent orchestration** for di kind scenario wey you need step by step workflows.
- **Concurrent orchestration** for di kain scenario wey agents need finish tasks for di same time.
- **Group chat orchestration** for di kain scenario wey agents fit join hand do one task together.
- **Handoff Orchestration** for di kain scenario wey agents dey pass task to one another as dem dey finish subtasks.
- **Magnetic Orchestration** for di kain scenario wey one manager agent dey create and change task list and dey coordinate subagents to finish di work.

To deliver AI Agents for Production, MAF also get features for:

- **Observability** with OpenTelemetry where dem fit track every action of AI Agent including tool use, orchestration steps, reasoning flows and performance monitoring through Microsoft Foundry dashboards.
- **Security** by hosting agents natively on Microsoft Foundry wey get security controls like role-based access, private data handling and content safety inside.
- **Durability** as Agent threads and workflows fit pause, resume and recover from errors which fit make process last longer.
- **Control** as human in the loop workflows dey to support tings wey need human approval.

Microsoft Agent Framework still dey focused to make am interoperable by:

- **Being Cloud-agnostic** - Agents fit run for containers, on-prem and different clouds.
- **Being Provider-agnostic** - Agents fit get created by your preferred SDK including Azure OpenAI and OpenAI
- **Integrating Open Standards** - Agents fit use protocols like Agent-to-Agent(A2A) and Model Context Protocol (MCP) to find and use other agents and tools.
- **Plugins and Connectors** - Connections fit join data and memory services like Microsoft Fabric, SharePoint, Pinecone and Qdrant.

Make we check how dem dey apply these features for some core concepts of Microsoft Agent Framework.

Run your Microsoft Agent Framework code local, deploy am to Microsoft Foundry as hosted agent, or connect am to Foundry prompt agent. Using prompt agent mean Foundry dey run that agent orchestration; deploying hosted agent mean your code na im own orchestration but Foundry dey manage hosting. Check [Microsoft agent types at a glance in Lesson 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) to separate your framework choice from your runtime and hosting choices.

## Key Concepts of Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/pcm/agent-components.410a06daf87b4fef.webp)

**Creating Agents**

To create agent, you go define the inference service (LLM Provider), a
set of instructions wey the AI Agent go follow, and assign `name`.
Install di course dependencies and setup your Microsoft Foundry project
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

For standalone Azure OpenAI endpoint, check [Lesson 2 Azure OpenAI sample](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
If you dey use OpenAI too, set `OPENAI_API_KEY` for your environment. `OpenAIChatClient`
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

For OpenAI-compatible Chat Completions endpoint, specify the base URL and model.
Dis [MiniMax](https://platform.minimaxi.com/) example go also need `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

For remote agents wey use A2A protocol, check [Lesson 11 A2A sample](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Running Agents**

Use `agent.run()` if you want complete response. To get updates as dem dey come,
you fit loop over `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Each time agent run fit get options to customize parameters like `max_tokens` wey agent go use, `tools` wey agent go fit call, and even the `model` wey agent go use.

Dis dey useful if special models or tools dey needed to finish user task.

**Tools**

Tools fit dey defined both when you dey define the agent:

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

and also when you dey run the agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agent Sessions**

Use `agent.create_session()` and pass the same session to each run to keep
conversation state across turns. Run without session no go share context
with later run.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

You fit then serialize the session to store am for later use:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agents dey interact with tools and LLMs to complete user tasks. For some scenario, we want execute or track wetin dey happen inside these interactions. Agent middleware help us do am through:

*Function Middleware*

Dis middleware allow us to execute action between agent and function/tool wey e go call. Example na if you want log wetin happen for the function call.

For the code below, `next` dey define if next middleware or actual function wan run.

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

Dis middleware allow us to execute or log action between agent and requests between the LLM .

E get important info like `messages` wey dey send go AI service.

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

As we cover for `Agentic Memory` lesson, memory na important part for making agent fit work well across different contexts. MAF get different types of memories:

*In-Memory Storage*

Na memory wey dey store for sessions during application runtime.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistent Messages*

Dis memory dey use to save conversation history across different sessions. E dey defined using `chat_message_store_factory` :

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

Dis memory dey add am to context before agents run. These memories fit dey store for external services like mem0:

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

Observability dey important to build reliable and maintainable agentic systems. MAF dey integrate with OpenTelemetry to provide tracing and meters for better observability.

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

MAF get workflows wey be pre-defined steps to complete task and include AI agents as parts for those steps.

Workflows get different parts wey allow better control flow. Workflows also enable **multi-agent orchestration** and **checkpointing** to save workflow states.

The main parts of workflow na:

**Executors**

Executors dey receive input messages, do their assigned tasks, then produce output message. E go move workflow forward to finish bigger task. Executors fit be either AI agent or custom logic.

**Edges**

Edges dey define message flow for workflow. These fit be:

*Direct Edges* - Simple one-to-one connections between executors:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Conditional Edges* - E dey activate after certain condition don meet. For example, if hotel room no dey available, executor fit suggest other options.

*Switch-case Edges* - E go route messages go different executors based on conditions. Example, if travel customer get priority access, their tasks fit run on another workflow.

*Fan-out Edges* - Send one message to plenty targets.

*Fan-in Edges* - Gather many messages from different executors and send to one target.

**Events**

To provide better observability into workflows, MAF get built-in events for execution including:

- `WorkflowStartedEvent`  - Workflow execution don start
- `WorkflowOutputEvent` - Workflow produce output
- `WorkflowErrorEvent` - Workflow encounter error
- `ExecutorInvokeEvent`  - Executor start processing
- `ExecutorCompleteEvent`  -  Executor finish processing
- `RequestInfoEvent` - Request don issue

## Advanced MAF Patterns

The sections above cover key concepts of Microsoft Agent Framework. As you dey build complex agents, here some advanced patterns make you consider:

- **Middleware Composition**: Chain many middleware handlers (logging, auth, rate-limiting) using function and chat middleware for detailed control over agent behaviour.
- **Workflow Checkpointing**: Use workflow events and serialization to save and resume long-running agent processes.
- **Dynamic Tool Selection**: Combine RAG over tool descriptions with MAF's tool registration to show only relevant tools per query.
- **Multi-Agent Handoff**: Use workflow edges and conditional routing to manage handoffs between specialized agents.

## Hosting LangChain / LangGraph Agents on Microsoft Foundry

Microsoft Agent Framework na **framework-interoperable** — you no limited to agents wey you write with MAF. If you don build agent with **LangChain** or **LangGraph**, you fit run am as **Microsoft Foundry hosted agent** so Foundry go manage runtime, sessions, scaling, identity, and protocol endpoints, while your agent logic still dey for LangGraph.

Dis na wetin `langchain_azure_ai.agents.hosting` package dey do, e dey expose compiled LangGraph graph over same protocols wey Foundry hosted agents dey use.

**1. Install the hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

The `hosting` extra dey install Foundry protocol libraries: `azure-ai-agentserver-responses` (OpenAI-compatible `/responses` endpoint) and `azure-ai-agentserver-invocations` (generic `/invocations` endpoint).

**2. Choose a hosting protocol:**

| Protocol | Host class | Endpoint | Use when |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | You want OpenAI-compatible chat, streaming, response history, and conversation threading — recommended default for conversational agents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | You need custom JSON shape, webhook-style endpoint, or non-conversational processing. |

Because **Responses API na primary API for agent-style development in Foundry**, start with `ResponsesHostServer` for most agents.

**3. Configure environment variables** (`az login` first to enable `DefaultAzureCredential` authentication):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

When agent run as hosted agent in Foundry later, platform go inject `FOUNDRY_PROJECT_ENDPOINT` automatically.

**4. Expose LangGraph agent over Responses protocol:**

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

Run am local with `python main.py`, then send Responses request to `http://localhost:8088/responses`.

**Key behaviors:**

- **Conversations**: Clients continue conversation by passing `previous_response_id` or `conversation` ID. If your graph dey compiled with LangGraph checkpointer, Foundry go key conversation state to checkpoint (use durable checkpointer for production; `MemorySaver` good for local testing).
- **Human-in-the-loop**: If your graph use LangGraph `interrupt()`, `ResponsesHostServer` dey surface pending interrupt as Responses `function_call` / `mcp_approval_request` item, and clients go resume with matching `function_call_output` / `mcp_approval_response`.
- **Deploy to Foundry**: Use Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (local, need Docker), then `azd provision` and `azd deploy`. Hosted-agent deployment need **Foundry Project Manager** role.

Runnable version of dis example dey for [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). For full walkthrough (Invocations protocol, custom request schemas, troubleshooting), check [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Code Samples 

Code samples for Microsoft Agent Framework fit find for dis repository under `xx-python-agent-framework` and `xx-dotnet-agent-framework` files.

## You Get More Questions About Microsoft Agent Framework?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet oda learners dem, attend office hours and get your AI Agents questions answer.
## Previous Lesson

[Memory for AI Agents](../13-agent-memory/README.md)

## Next Lesson

[Building Computer Use Agents (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->