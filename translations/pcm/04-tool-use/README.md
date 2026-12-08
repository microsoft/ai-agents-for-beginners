[![How to Design Good AI Agents](../../../translated_images/pcm/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Click di image wey dey up to watch video of dis lesson)_

# Tool Use Design Pattern

Tools dey interesting because dem dey give AI agents more things wey dem fit do. Instead of agent get only small number of actions wey e fit perform, when you add tool, agent fit perform plenty different actions. For dis chapter, we go look Tool Use Design Pattern, wey dey explain how AI agents fit use particular tools to achieve wetin dem want.

## Introduction

For dis lesson, we wan answer dis questions:

- Wetin be Tool Use Design Pattern?
- Wetin be di different ways we fit use am?
- Wetin be di elements/building blocks we need to implement dis design pattern?
- Wetin be di special things to consider when we use Tool Use Design Pattern to build AI agents wey people fit trust?

## Learning Goals

After you finish dis lesson, you go fit:

- Explain wetin Tool Use Design Pattern be and wetin e dey do.
- Identify situations wey Tool Use Design Pattern fit work for.
- Understand di main elements wey we need to implement dis design pattern.
- Recognize wetin to consider to make sure say people fit trust AI agents wey use dis design pattern.

## Wetin be Tool Use Design Pattern?

Di **Tool Use Design Pattern** dey focus on giving LLMs di ability to interact with external tools to achieve particular goals. Tools na code wey agent fit run to perform actions. Tool fit be simple function like calculator, or API call to third-party service like stock price lookup or weather forecast. For AI agents, tools dey designed so agents fit run dem in response to **model-generated function calls**.

## Wetin be di different ways we fit use am?

AI Agents fit use tools to complete complex tasks, retrieve information, or make decisions. Dem dey often use tool use design pattern for situations wey need dynamic interaction with external systems, like databases, web services, or code interpreters. Dis ability dey useful for plenty different things, including:

- **Dynamic Information Retrieval:** Agents fit query external APIs or databases to collect up-to-date data (for example, querying SQLite database for data analysis, collecting stock prices or weather information).
- **Code Execution and Interpretation:** Agents fit run code or scripts to solve maths problems, generate reports, or perform simulations.
- **Workflow Automation:** Automating work wey dey repeat or get plenty steps by connecting tools like task schedulers, email services, or data pipelines.
- **Customer Support:** Agents fit interact with CRM systems, ticketing platforms, or knowledge bases to answer user questions.
- **Content Generation and Editing:** Agents fit use tools like grammar checkers, text summarizers, or content safety evaluators to help create content.

## Wetin be di elements/building blocks we need to implement Tool Use Design Pattern?

Dis building blocks dey help AI agent perform plenty different tasks. Make we look di main elements we need to implement Tool Use Design Pattern:

- **Function/Tool Schemas**: Detailed definitions of di tools wey dey available, including function name, wetin e dey do, parameters wey e need, and wetin e go return. Dis schemas dey help LLM understand di tools wey dey available and how to make valid requests.

- **Function Execution Logic**: E dey control how and when tools go run, based on wetin user wan do and di conversation context. Dis fit include planner modules, routing mechanisms, or conditional flows wey decide when to use tools.

- **Message Handling System**: Parts wey dey manage di conversation flow between user inputs, LLM responses, tool calls, and tool outputs.

- **Tool Integration Framework**: Infrastructure wey dey connect agent to different tools, whether dem be simple functions or complex external services.

- **Error Handling & Validation**: Methods to handle problems when tools dey run, check say parameters dey correct, and manage unexpected responses.

- **State Management**: E dey track conversation context, previous tool interactions, and data wey dey persist to make sure say things remain consistent throughout conversations with many turns.

Next, make we look Function/Tool Calling well-well.
 
### Function/Tool Calling

Function calling na di main way wey we dey give Large Language Models (LLMs) to interact with tools. Many times you go see dem use 'Function' and 'Tool' like say dem mean di same thing because 'functions' (blocks of code wey fit dey used again) na di 'tools' wey agents dey use to do tasks. For function code to run, LLM gats compare wetin user request with di function description. To do dis, dem dey send schema wey get descriptions of all available functions to LLM. LLM go then choose di function wey fit di task pass and return e name and arguments. Dem go run di function wey dem choose, send e response back to LLM, and LLM go use di information to answer wetin user request.

For developers to implement function calling for agents, una go need:

1. LLM model wey dey support function calling
2. Schema wey get function descriptions
3. Code for each function wey dem describe

Make we use example of getting di current time for one city to show how e work:

1. **Set up LLM wey dey support function calling:**

    No be all models dey support function calling, so e important to check say di LLM wey you dey use support am.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> dey support function calling. We fit start by setting up OpenAI client to connect with Azure OpenAI **Responses API** (di stable `/openai/v1/` endpoint — no `api_version` needed). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Create Function Schema**:

    Next, we go define JSON schema wey get di function name, description of wetin di function dey do, and di names and descriptions of di function parameters.
    We go then take dis schema and pass am to di client wey we create before, together with user request to find di time for San Francisco. Wetin important to note be say **tool call** na wetin e return, **no be** di final answer to di question. As we don talk before, LLM dey return di name of di function wey e choose for di task, and di arguments wey dem go pass give am.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Di function code wey dem need to do di task:**

    Now wey LLM don choose di function wey dem need to run, dem gats implement and run di code wey go do di task.
    We fit implement di code to get di current time using Python. We go also need write code to collect di name and arguments from di response_message to get di final result.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Function Calling dey at di heart of most, if no be all, agent tool use designs, but to implement am from scratch fit sometimes hard.
As we learn for [Lesson 2](../../../02-explore-agentic-frameworks) agentic frameworks dey give us ready-made building blocks to implement tool use.
 
## Tool Use Examples with Agentic Frameworks

Na dis some examples of how you fit implement Tool Use Design Pattern using different agentic frameworks:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> na open-source AI framework for building AI agents. E dey make function calling easier because e allow you define tools as Python functions with di `@tool` decorator. Di framework dey handle di back-and-forth communication between di model and your code. E dey also give access to tools wey dem don build already, like File Search and Code Interpreter, through `FoundryChatClient`.

Di diagram wey follow dey show how function calling dey work with Microsoft Agent Framework:

![function calling](../../../translated_images/pcm/functioncalling-diagram.a84006fc287f6014.webp)

For Microsoft Agent Framework, dem dey define tools as functions wey dem decorate. We fit turn di `get_current_time` function wey we see before into tool by using di `@tool` decorator. Di framework go automatically serialize di function and e parameters, and create di schema to send to LLM.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Tools from MCP server

Tools no gats be functions for your own code. Server wey dey use Model Context Protocol (MCP, wey dem cover for [Lesson 11](../11-agentic-protocols/README.md)) dey publish e tools together with their schemas, and di framework fit load dem di same way e dey serialize function wey dem decorate. `MCPStreamableHTTPTool` dey connect to dat kind server through HTTP, read di tool schemas, and show dem to di model together with any local tools.

Di example wey dey below dey use di web search server wey <a href="https://keenable.ai" target="_blank">Keenable</a>host. You fit use am free without account or API key (dem dey limit requests for each IP), so di only credentials you need na di ones for your model. Like any remote tool, di queries wey model write dey go to dat server.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Di server dey publish two tools, `search_web_pages` and `fetch_page_content`. When question need current information, model dey call `search_web_pages`, collect titles, URLs and small text sections, then write e answer from dem. Na di same process wey dey happen for di `get_current_time` example wey dey above.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) na managed service, e no be second agent framework. E matter where tool dey run: Foundry dey run hosted tools like Code Interpreter, but your application gats run custom function call and return e result. Conversation fit store di history between turns; dem no need di classic thread/run API.

Imagine sales analyst for Contoso. Local function fit collect sales figures wey dem don approve. Hosted tool fit then analyze those figures without running code wey model generate for di analyst workstation.

![Agentic Service in Action](../../../translated_images/pcm/agent-service-in-action.34fb465c9a84659e.webp)

Di example wey follow dey focus only on di analysis step, using figures wey dem create for practice. E dey call di project Responses API directly, without creating agent wey go persist. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) need model and region wey dey support am, and e fit cost extra for container. E **no** be something we need for di lesson notebook.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Wetin be di special things to consider when we use Tool Use Design Pattern to build AI agents wey people fit trust?

One common worry about SQL wey LLM generate as e dey work na security, especially di risk of SQL injection or harmful actions, like dropping or tampering with di database. Even though dis worries make sense, we fit reduce dem well by setting database access permissions properly. For most databases, dis mean setting di database to read-only. For database services like PostgreSQL or Azure SQL, dem suppose give di app read-only (SELECT) role.

Running di app for secure environment dey add more protection. For enterprise situations, dem dey usually extract and transform data from operational systems into read-only database or data warehouse wey get schema wey easy to use. Dis method dey make sure say di data secure and set up for good performance and easy access, and say di app get restricted, read-only access.

## Sample Codes

Complete di [Foundry notebook setup](../00-course-setup/README.md#verify-your-setup). Di Python notebook dey use local tool functions; e no need remote tool server or model API key.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## You Get More Questions About Tool Use Design Patterns?

Join di [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours and get answers to your AI Agents questions.

## Additional Resources

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework overview</a>

## Smoke-Testing Dis Agent (Optional)

After you learn how to deploy agents for [Lesson 16](../16-deploying-scalable-agents/README.md), you fit smoke-test dis lesson `TravelToolAgent` (e still dey call e tools and answer?) using [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). See [`tests/README.md`](../tests/README.md) to learn how to run am.

## Previous Lesson

[Understanding Agentic Design Patterns](../03-agentic-design-patterns/README.md)

## Next Lesson

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->