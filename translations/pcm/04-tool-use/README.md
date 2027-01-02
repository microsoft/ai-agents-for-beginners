[![How to Design Good AI Agents](../../../translated_images/pcm/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Click image wey dey up here to watch video of dis lesson)_

# Tool Use Design Pattern

Tools dey interesting bikos dem allow AI agents to get more kinds of ability. Instead make agent get only small number of actions wey e fit do, when you add tool, agent fit do plenty different actions. For dis chapter, we go look at Tool Use Design Pattern, wey explain how AI agents fit use specific tools to reach dia goals.

## Introduction

For dis lesson, we wan answer dese questions:

- Wetin be tool use design pattern?
- Wetin be the different ways we fit use am?
- Wetin be the elements/and building blocks wey we need to implement the design pattern?
- Wetin be the special things to consider when we dey use Tool Use Design Pattern to build AI agents wey people fit trust?

## Learning Goals

After you complete dis lesson, you go fit:

- Define Tool Use Design Pattern and wetin e dey do.
- Identify the situations wey Tool Use Design Pattern fit work for.
- Understand the main elements wey we need to implement the design pattern.
- Recognize the things wey we need to consider to make sure say people fit trust AI agents wey dey use dis design pattern.

## Wetin be Tool Use Design Pattern?

The **Tool Use Design Pattern** dey focus on giving LLMs the ability to interact with external tools to reach specific goals. Tools na code wey agent fit run to do things. Tool fit be simple function like calculator, or API call to third-party service like stock price lookup or weather forecast. For AI agents, dem design tools to run when agents receive **function calls wey model generate**.

## Wetin be the different ways we fit use am?

AI Agents fit use tools to complete complex tasks, find information, or make decisions. People dey often use tool use design pattern for situations wey need dynamic interaction with external systems, like databases, web services, or code interpreters. Dis ability dey useful for plenty different situations, including:

- **Finding Up-to-Date Information:** Agents fit ask external APIs or databases to get fresh data (for example, asking SQLite database for data analysis, getting stock prices or weather information).
- **Running and Interpreting Code:** Agents fit run code or scripts to solve math problems, create reports, or do simulations.
- **Automating Workflows:** Automating things wey people dey repeat or workflows wey get many steps by connecting tools like task schedulers, email services, or data pipelines.
- **Customer Support:** Agents fit interact with CRM systems, ticketing platforms, or knowledge bases to solve users’ questions.
- **Creating and Editing Content:** Agents fit use tools like grammar checkers, text summarizers, or content safety evaluators to help with content creation tasks.

## Wetin be the elements/and building blocks wey we need to implement tool use design pattern?

Dis building blocks allow AI agent to do plenty different tasks. Make we look at the main elements we need to implement Tool Use Design Pattern:

- **Function/Tool Schemas**: Detailed descriptions of the tools wey dey available, including function name, wetin e dey do, the parameters wey e need, and the outputs wey we expect. Dis schemas help LLM understand the tools wey dey available and how to create valid requests.

- **Function Execution Logic**: E control how and when tools dey run based on wetin user wan do and the conversation context. E fit include planner modules, routing mechanisms, or conditional flows wey decide when to use tools.

- **Message Handling System**: Components wey manage the conversation flow between user inputs, LLM responses, tool calls, and tool outputs.

- **Tool Integration Framework**: Infrastructure wey connect agent to different tools, whether dem be simple functions or complex external services.

- **Error Handling & Validation**: Ways to handle problems when tools dey run, check parameters, and manage unexpected responses.

- **State Management**: E dey track conversation context, previous interactions with tools, and saved data to make sure say things remain consistent across conversations wey get many turns.

Next, make we look at Function/Tool Calling well-well.
 
### Function/Tool Calling

Function calling na the main way wey we dey enable Large Language Models (LLMs) to interact with tools. You go often see people use 'Function' and 'Tool' as if dem mean the same thing because 'functions' (blocks of code wey people fit use again) na the 'tools' wey agents dey use to do tasks. For function code to run, LLM need compare wetin user request with the function description. To do dis, dem send schema wey get descriptions of all available functions to the LLM. The LLM go choose the function wey fit the task pass and return the function name and arguments. Dem go run the function wey dem choose, send the response back to the LLM, and the LLM go use the information to answer wetin user ask.

For developers to implement function calling for agents, una go need:

1. An LLM model wey support function calling
2. A schema wey get function descriptions
3. The code for each function wey dem describe

Make we use the example of getting the current time for one city to explain:

1. **Set up LLM wey support function calling:**

    No be every model dey support function calling, so e important make you check say the LLM wey you dey use support am.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> dey support function calling. We fit start by setting up OpenAI client to connect to Azure OpenAI **Responses API** (the stable `/openai/v1/` endpoint — no `api_version` needed). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Create Function Schema**:

    Next, we go define JSON schema wey get the function name, description of wetin the function dey do, and the names and descriptions of the function parameters.
    Then we go take dis schema and pass am to the client wey we create before, together with the user request to find the time for San Francisco. The important thing to note na say a **tool call** na wetin the system return, **no be** the final answer to the question. As we mention before, the LLM dey return the name of the function wey e choose for the task, and the arguments wey dem go pass to am.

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
  
1. **The function code wey dem need to do the task:**

    Now wey the LLM don choose the function wey e need to run, we need to implement and run the code wey go do the task.
    We fit implement the code to get the current time with Python. We go also need to write code to extract the name and arguments from the response_message to get the final result.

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

Function Calling dey central to most, if no be all, agent tool use designs, but sometimes e fit hard to implement am from scratch.
As we learn for [Lesson 2](../../../02-explore-agentic-frameworks) agentic frameworks dey give us ready-made building blocks to implement tool use.
 
## Examples of Tool Use with Agentic Frameworks

Here be some examples of how you fit implement Tool Use Design Pattern with different agentic frameworks:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> na open-source AI framework for building AI agents. E make function calling easier by allowing you to define tools as Python functions with the `@tool` decorator. The framework dey manage the back-and-forth communication between the model and your code. E also give access to ready-made tools like File Search and Code Interpreter through `FoundryChatClient`.

The diagram wey dey below show how function calling dey work with Microsoft Agent Framework:

![function calling](../../../translated_images/pcm/functioncalling-diagram.a84006fc287f6014.webp)

For Microsoft Agent Framework, dem define tools as functions wey dem decorate. We fit turn the `get_current_time` function wey we see before into tool by using the `@tool` decorator. The framework go automatically serialize the function and its parameters, then create the schema to send to the LLM.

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

Tools no need to be functions inside your own code. Server wey dey use Model Context Protocol (MCP, wey we cover for [Lesson 11](../11-agentic-protocols/README.md)) dey publish its tools together with dia schemas, and the framework fit load dem the same way e serialize decorated function. `MCPStreamableHTTPTool` dey connect to dis kind server over HTTP, read the tool schemas, and show dem to the model together with any local tools.

The example below dey use web search server wey <a href="https://keenable.ai" target="_blank">Keenable</a>host. You fit use am free without account or API key (requests get rate limit based on IP), so the only credentials wey you need na the ones for your model. Like any remote tool, dem dey send the queries wey model write to dat server.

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

The server dey publish two tools, `search_web_pages` and `fetch_page_content`. When question need current information, the model dey call `search_web_pages`, get titles, URLs and short text excerpts, then write its answer from dem, the same process as the `get_current_time` example above.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) na managed service, no be another agent framework. E matter where tool dey run: Foundry dey run hosted tools like Code Interpreter, but your application must run custom function call and return the result. Conversation fit save the history across turns; the classic thread/run API no dey needed.

Imagine one sales analyst for Contoso. Local function fit get sales figures wey dem allow am to access. Then one hosted tool fit analyze those figures without running code wey model generate for the analyst workstation.

![Agentic Service as E Dey Work](../../../translated_images/pcm/agent-service-in-action.34fb465c9a84659e.webp)

The example wey dey below isolate the analysis step using made-up figures. E dey call the project's Responses API directly, without creating persistent agent. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) need model and region wey e support, and e fit cost extra for container. E **no be** something wey the lesson notebook need.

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

## Wetin be the special things to consider when we dey use Tool Use Design Pattern to build AI agents wey people fit trust?

One common worry about SQL wey LLM dey generate dynamically na security, especially the risk of SQL injection or harmful actions, like dropping or tampering with database. Although these worries make sense, we fit reduce dem well if we set database access permissions properly. For most databases, dis mean say we go configure database to be read-only. For database services like PostgreSQL or Azure SQL, the app suppose get read-only (SELECT) role.

If we run the app inside secure environment, e go add more protection. For businesses, dem dey usually extract and transform data from operational systems into read-only database or data warehouse wey get easy-to-use schema. Dis method make sure say the data dey secure and set up for good performance and easy access, and say the app get limited read-only access.

## Sample Codes

Complete the [Foundry notebook setup](../00-course-setup/README.md#verify-your-setup). The Python notebook dey use local tool functions; e no need remote tool server or model API key.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## You Get More Questions About Tool Use Design Patterns?

Join [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours and get answers to your AI Agents questions.

## More Resources

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework overview</a>

## Smoke-Test Dis Agent (Optional)

After you learn how to deploy agents for [Lesson 16](../16-deploying-scalable-agents/README.md), you fit smoke-test the agent for dis lesson to see if e `TravelToolAgent` (still dey call its tools and answer?) with [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Check [`tests/README.md`](../tests/README.md) to see how to run am.

## Previous Lesson

[Understanding Agentic Design Patterns](../03-agentic-design-patterns/README.md)

## Next Lesson

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->