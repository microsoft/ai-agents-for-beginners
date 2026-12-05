[![How to Design Good AI Agents](../../../translated_images/pcm/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klik di pikin wey dey up fo see video wey dey explain dis lesson)_

# Tool Use Design Pattern

Tools dey interesting because dem allow AI agents get wide range of tins dem fit do. Instead say di agent get small small action wey e fit do, if you add tool, di agent fit do plenty different action. For dis chapter, we go look Tool Use Design Pattern, wey dey explain how AI agents fit use special tools to take reach dia goals.

## Introduction

For dis lesson, we wan answer dis questions:

- Wetin be di tool use design pattern?
- Di use cases wey e fit apply for dem?
- Wetin be di elements/building blocks wey dem need to implement di design pattern?
- Wetin be di special tins we need consider to use di Tool Use Design Pattern build AI agents wey people fit trust?

## Learning Goals

After you finish dis lesson, you go fit:

- Talk wetin Tool Use Design Pattern be and wetin e dey do.
- Find use cases wey Tool Use Design Pattern fit work for.
- Understand di main tins we need to take implement di design pattern.
- Know di tins to consider to make sure AI agents wey dey use dis design pattern dey trustworthy.

## Wetin be di Tool Use Design Pattern?

Di **Tool Use Design Pattern** na to give LLMs power to interact wit outside tools to achieve particular goals. Tools na code agents fit run to perform action. Tool fit be simple function like calculator, or API call go third-party service like stock price check or weather forecast. For AI agents, tools designed make agents fit run dem to respond to **model-generated function calls**.

## Wetin be di use cases e fit work for?

AI Agents fit use tools to finish complex work, find information, or make decisions. Di tool use design pattern dey used for situation wey need dynamic interaction wit outside systems like database, web services, or code interpreters. Dis power good for plenty different use cases like:

- **Dynamic Information Retrieval:** Agents fit ask external APIs or databases to fetch latest data (e.g., ask SQLite database for data analysis, check stock prices or weather information).
- **Code Execution and Interpretation:** Agents fit run code or scripts to solve maths problems, create reports, or do simulations.
- **Workflow Automation:** To automate repetitive or multi-step workflow by joining tools like task schedulers, email services, or data pipelines.
- **Customer Support:** Agents fit interact wit CRM systems, ticketing platforms, or knowledge bases to answer user questions.
- **Content Generation and Editing:** Agents fit use tools like grammar checkers, text summarizers, or content safety checkers to help with content creation work.

## Wetin be di elements/building blocks wey needed to implement di tool use design pattern?

Dis building blocks go allow AI agent do plenty different tasks. Make we look di main tins we need take implement di Tool Use Design Pattern:

- **Function/Tool Schemas**: Detailed definitions of tools wey dey available, including function name, wetin e dey do, wetin e need, and wetin e go return. Dis schemas help LLM sabi which tools dey and how to make correct requests.

- **Function Execution Logic**: Controls how and wen tools go run based on user intent and chat context. Dis fit include planner modules, routing ways, or conditional flows wey decide tool usage on-di-fly.

- **Message Handling System**: Parts wey manage chat waka between user input, LLM responses, tool calls, and tool outputs.

- **Tool Integration Framework**: System wey join agent to different tools, whether na simple functions or complex external services.

- **Error Handling & Validation**: Ways to handle wahala for tool running, check parameters, and manage unexpected responses.

- **State Management**: Tracks chat context, past tool use, and data wey need to stay so everything fit dey consistent as chat continue.

Next, make we look Function/Tool Calling well well.
 
### Function/Tool Calling

Function calling na di main way wey we make Large Language Models (LLMs) fit interact wit tools. You go often see 'Function' and 'Tool' mean di same because 'functions' (blocks of reusable code) na di 'tools' wey agents dey use to do things. To run function's code, LLM must match user's request to function description. To do dis, we send schema wey get all function descriptions go LLM. LLM then pick correct function for task and return function name and arguments. Di selected function go run, response go send back to LLM, wey go use dis info give answer to user.

For developers to implement function calling for agents, you go need:

1. LLM model wey support function calling
2. Schema wey get function descriptions
3. Code for each function we describe

Make we use example of getting current time for city to show:

1. **Start LLM wey support function calling:**

    No be all models dey support function calling, so e good to check if di LLM wey you dey use dey do am.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> support function calling. We fit start by opening OpenAI client for Azure OpenAI **Responses API** (di stable `/openai/v1/` endpoint — no `api_version` needed). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Create Function Schema**:

    Next, we go define JSON schema wey get function name, wetin function dey do, plus all parameters name and description.
    Then we go pass dis schema to di client we make before, plus user request to find time for San Francisco. Wetin important be say **tool call** na wetin we return, **no** be final answer to question. Like we talk before, LLM go return function name wey e pick, plus arguments wey go pass to am.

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
  
1. **Di function code wey go do di task:**

    Now we know which function LLM select, we go write di code wey go run the task.
    We fit write di code for Python to get current time. We also need write code to extract function name and arguments from response_message to get final result.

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

Function Calling na main tin for most agent tool use design, but to make am from ground up fit get as e be sometimes.
As we learn for [Lesson 2](../../../02-explore-agentic-frameworks) agentic frameworks dey provide pre-made building blocks to implement tool use.
 
## Tool Use Examples wit Agentic Frameworks

Here be some examples on how you fit implement Tool Use Design Pattern by using different agentic frameworks:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework</a> na open-source AI framework for building AI agents. E make function calling easy by allowing you define tools as Python functions with `@tool` decorator. Di framework dey handle conversation waka between model and your code. E also get pre-built tools like File Search and Code Interpreter through `FoundryChatClient`.

Di diagram below show how function calling di waka with Microsoft Agent Framework:

![function calling](../../../translated_images/pcm/functioncalling-diagram.a84006fc287f6014.webp)

For Microsoft Agent Framework, tools na decorated functions. We fit change di `get_current_time` function we see before into tool by using `@tool` decorator. Di framework go automatically serialize di function and parameters, make schema to send go LLM.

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

Tools no need be only functions for your code. Server wey dey talk Model Context Protocol (MCP, as we talk for [Lesson 11](../11-agentic-protocols/README.md)) dey publish tools and schemas, and framework fit load dem like e dey serialize decorated function. `MCPStreamableHTTPTool` go connect to dis kind server via HTTP, read tool schemas, and offer dem to model alongside local tools.

Example below use web search server wey <a href="https://keenable.ai" target="_blank">Keenable</a> host. E free to use, no need account or API key (dem dey limit requests per IP), so di only credential you need be di one for your model. Like any remote tool, di queries model write go send to dat server.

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

Di server dey publish two tools, `search_web_pages` and `fetch_page_content`. If question need current info, model go call `search_web_pages`, come get titles, URLs plus text snippets, then write answer from dat, na di same loop as di `get_current_time` example wey dey above.
  
### Microsoft Foundry Agent Service

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> na new agentic framework wey design to make devs fit build, deploy, and scale high-quality, extensible AI agents without needing manage underlying compute and storage resources. E good wella for enterprise apps because na fully managed service wey get enterprise level security.

When you compare am with to develop wit LLM API directly, Microsoft Foundry Agent Service get some plus points, like:

- Automatic tool calling – no need to decode tool call, run tool, and handle response; all dis happen for server-side now
- Securely managed data – instead of you maintain your conversation state, you fit trust threads to store all info you need
- Tools ready to use – Tools fit make you interact wit data source dem, like Bing, Azure AI Search, and Azure Functions.

Tools for Microsoft Foundry Agent Service fit divide into two kinds:

1. Knowledge Tools:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/bing-grounding?tabs=python&pivots=overview" target="_blank">Grounding with Bing Search</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/file-search?tabs=python&pivots=overview" target="_blank">File Search</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-ai-search?tabs=azurecli%2Cpython&pivots=overview-azure-ai-search" target="_blank">Azure AI Search</a>

2. Action Tools:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/function-calling?tabs=python&pivots=overview" target="_blank">Function Calling</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/code-interpreter?tabs=python&pivots=overview" target="_blank">Code Interpreter</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/openapi-spec?tabs=python&pivots=overview" target="_blank">OpenAPI defined tools</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-functions?pivots=overview" target="_blank">Azure Functions</a>

Agent Service allow us to use all dis tools as one `toolset`. E still use `threads` wey dey keep track of message history from one particular conversation.

Imagine say you be sales agent for company wey dem dey call Contoso. You want build conversational agent wey fit answer question about your sales data.

Picture below show how you fit use Microsoft Foundry Agent Service analyze your sales data:

![Agentic Service In Action](../../../translated_images/pcm/agent-service-in-action.34fb465c9a84659e.webp)

To use any of dis tools wit di service, we fit create client and define tool or toolset. To do dis for real, we fit use di Python code below. Di LLM go fit look toolset and decide if e go use user created function, `fetch_sales_data_using_sqlite_query`, or pre-build Code Interpreter based on user request.

```python 
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from fetch_sales_data_functions import fetch_sales_data_using_sqlite_query # fetch_sales_data_using_sqlite_query function which can be found in a fetch_sales_data_functions.py file.
from azure.ai.projects.models import ToolSet, FunctionTool, CodeInterpreterTool

project_client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(),
    conn_str=os.environ["PROJECT_CONNECTION_STRING"],
)

# Initialize toolset
toolset = ToolSet()

# Initialize function calling agent with the fetch_sales_data_using_sqlite_query function and adding it to the toolset
fetch_data_function = FunctionTool(fetch_sales_data_using_sqlite_query)
toolset.add(fetch_data_function)

# Initialize Code Interpreter tool and adding it to the toolset. 
code_interpreter = CodeInterpreterTool()
toolset.add(code_interpreter)

agent = project_client.agents.create_agent(
    model="gpt-5-mini", name="my-agent", instructions="You are helpful agent", 
    toolset=toolset
)
```

## Wetin be di special tins to consider wen you dey use Tool Use Design Pattern build AI agents wey people go fit trust?

One common wahala with SQL wey LLMs dey generate dynamically na security, especially di risk of SQL injection or bad actions like dropping or tampering with database. Dis concerns legit but you fit manage dem well by properly setting database access permissions. For most databases, e mean say you go set database as read-only. For database services like PostgreSQL or Azure SQL, app suppose get read-only (SELECT) role.

Running app for secure environment go add extra protection. For enterprise, data dem dey pull and transform from operational systems go read-only database or data warehouse wey get user-friendly schema. Dis method make sure data secure, optimized for performance and access, plus app get restricted read-only access.

## Sample Codes

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## You get more questions about Tool Use Design Patterns?

Join [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) make you meet other learners, attend office hours and get help for your AI Agents questions.

## Additional Resources

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework Overview</a>

## Smoke-Testing Dis Agent (Optional)

After you don learn how to deploy agents for [Lesson 16](../16-deploying-scalable-agents/README.md), you fit smoke-test dis lesson's `TravelToolAgent` (e still dey call im tools and answer?) with [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). See [`tests/README.md`](../tests/README.md) for how to run am.

## Previous Lesson

[Understanding Agentic Design Patterns](../03-agentic-design-patterns/README.md)

## Next Lesson

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->