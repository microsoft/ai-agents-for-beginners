[![Paano Magdisenyo ng Magagandang AI Agents](../../../translated_images/tl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(I-click ang larawan sa itaas upang panoorin ang video ng araling ito)_

# Tool Use Design Pattern

Ang mga tools ay kawili-wili dahil pinapayagan nila ang mga AI agent na magkaroon ng mas malawak na hanay ng mga kakayahan. Sa halip na ang agent ay may limitadong hanay ng mga aksyon na maaari nitong gawin, sa pagdaragdag ng tool, ang agent ay maaaring gumawa ng malawak na hanay ng mga aksyon. Sa kabanatang ito, titingnan natin ang Tool Use Design Pattern, na naglalarawan kung paano maaaring gamitin ng mga AI agent ang mga tiyak na tool upang makamit ang kanilang mga layunin.

## Panimula

Sa araling ito, nais nating sagutin ang mga sumusunod na tanong:

- Ano ang tool use design pattern?
- Ano ang mga kaso ng paggamit na maaari itong ilapat?
- Ano ang mga elemento/mga bloke ng pagtatayo na kailangan upang ipatupad ang design pattern?
- Ano ang mga espesyal na konsiderasyon sa paggamit ng Tool Use Design Pattern para makabuo ng mapagkakatiwalaang AI agents?

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- I-define ang Tool Use Design Pattern at ang layunin nito.
- Tukuyin ang mga kaso ng paggamit kung saan ang Tool Use Design Pattern ay naaangkop.
- Unawain ang mga mahahalagang elemento na kinakailangan upang ipatupad ang design pattern.
- Kilalanin ang mga konsiderasyon para sa pagtiyak ng mapagkakatiwalaang AI agents gamit ang design pattern na ito.

## Ano ang Tool Use Design Pattern?

Nakatuon ang **Tool Use Design Pattern** sa pagbibigay sa mga LLM ng kakayahang makipag-ugnayan sa mga panlabas na tool upang makamit ang mga tiyak na layunin. Ang mga tool ay mga code na maaaring isaaktibo ng isang agent upang magsagawa ng mga aksyon. Ang isang tool ay maaaring simpleng function tulad ng calculator, o isang API call sa isang third-party na serbisyo tulad ng stock price lookup o weather forecast. Sa konteksto ng AI agents, ang mga tools ay idinisenyo upang isaaktibo ng mga agents bilang tugon sa **model-generated function calls**.

## Ano ang mga kaso ng paggamit na maaari itong ilapat?

Maaaring gamitin ng mga AI Agents ang mga tools upang matapos ang mga komplikadong gawain, kumuha ng impormasyon, o gumawa ng mga desisyon. Ang tool use design pattern ay karaniwang ginagamit sa mga sitwasyon na nangangailangan ng dynamic na interaksyon sa mga panlabas na sistema, tulad ng mga database, web services, o mga code interpreter. Kapaki-pakinabang ang kakayahang ito para sa iba't ibang kaso ng paggamit kabilang ang:

- **Dynamic Information Retrieval:** Maaaring mag-query ang mga agent ng mga external APIs o database upang kumuha ng napapanahong datos (hal., pag-query ng SQLite database para sa data analysis, pagkuha ng mga presyo ng stock o impormasyon ng panahon).
- **Code Execution and Interpretation:** Maaaring magsagawa ng code o script ang mga agent upang lutasin ang mga matematikal na problema, gumawa ng mga ulat, o magsagawa ng mga simulation.
- **Workflow Automation:** Pag-automate ng paulit-ulit o multi-step na mga workflow sa pamamagitan ng pag-integrate ng mga tools tulad ng task schedulers, email services, o data pipelines.
- **Customer Support:** Maaaring makipag-ugnayan ang mga agent sa mga CRM system, mga ticketing platform, o mga knowledge base upang malutas ang mga tanong ng user.
- **Content Generation and Editing:** Maaaring gamitin ng mga agent ang mga tools tulad ng grammar checkers, text summarizers, o content safety evaluators upang tumulong sa mga gawain sa paggawa ng nilalaman.

## Ano ang mga elemento/mga bloke ng pagtatayo na kailangan upang ipatupad ang tool use design pattern?

Pinapayagan ng mga bloke ng pagtatayong ito ang AI agent na magsagawa ng malawak na hanay ng mga gawain. Tingnan natin ang mga mahahalagang elemento na kailangan upang ipatupad ang Tool Use Design Pattern:

- **Function/Tool Schemas**: Detalyadong depinisyon ng mga magagamit na tool, kabilang ang pangalan ng function, layunin, kinakailangang mga parametro, at inaasahang mga output. Pinapayagan ng mga schema na ito ang LLM na maunawaan kung anong mga tool ang magagamit at paano bumuo ng wastong mga kahilingan.

- **Function Execution Logic**: Namamahala kung paano at kailan tinatawag ang mga tool batay sa intensyon ng user at konteksto ng pag-uusap. Maaaring kabilang dito ang mga planner module, routing mechanism, o mga kondisyunal na daloy na nagtatakda ng paggamit ng tool nang dinamik.

- **Message Handling System**: Mga bahagi na namamahala sa daloy ng pag-uusap sa pagitan ng mga input ng user, mga tugon ng LLM, tawag sa tool, at output ng tool.

- **Tool Integration Framework**: Impraestruktura na nakakonekta ang agent sa iba't ibang tool, maging ito man ay simpleng mga function o mga komplikadong panlabas na serbisyo.

- **Error Handling & Validation**: Mga mekanismo upang hawakan ang mga pagkabigo sa pagpapatakbo ng tool, i-validate ang mga parametro, at pamahalaan ang mga hindi inaasahang tugon.

- **State Management**: Nagtatala ng konteksto ng pag-uusap, mga naunang interaksyon sa tool, at persistenteng datos upang matiyak ang pagkakapare-pareho sa mga multi-turn na interaksyon.

Susunod, tingnan natin ang Function/Tool Calling nang mas detalyado.
 
### Function/Tool Calling

Ang function calling ang pangunahing paraan kung paano natin pinapayagan ang Large Language Models (LLMs) na makipag-ugnayan sa mga tool. Madalas mong makita ang 'Function' at 'Tool' na ginagamit nang kapalit dahil ang 'functions' (mga bloke ng reusable na code) ay mga 'tool' na ginagamit ng mga agent upang isagawa ang mga gawain. Upang ma-invoke ang code ng isang function, kailangang ihambing ng LLM ang kahilingan ng user sa deskripsyon ng mga function. Para gawin ito, isang schema na naglalaman ng mga deskripsyon ng lahat ng mga magagamit na function ang ipinapadala sa LLM. Piliin ng LLM ang pinakaangkop na function para sa gawain at ibabalik ang pangalan nito at mga argumento. Ini-invoke ang piniling function, ang tugon nito ay ipinapasa pabalik sa LLM, na ginagamit ang impormasyon upang tugunan ang kahilingan ng user.

Para sa mga developer na nais magpatupad ng function calling para sa mga agent, kailangan mo:

1. Isang LLM model na sumusuporta sa function calling
2. Isang schema na naglalaman ng mga deskripsyon ng function
3. Ang code para sa bawat function na inilalarawan

Gamitin natin ang halimbawa ng pagkuha ng kasalukuyang oras sa isang lungsod upang magpaliwanag:

1. **I-initialize ang isang LLM na sumusuporta sa function calling:**

    Hindi lahat ng mga modelo ay sumusuporta sa function calling, kaya mahalagang tiyakin na ang LLM na iyong ginagamit ay ganito.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ay sumusuporta sa function calling. Maaari tayong magsimula sa pamamagitan ng pag-initialize ng OpenAI client gamit ang Azure OpenAI **Responses API** (ang stable `/openai/v1/` endpoint — walang `api_version` na kailangan). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Gumawa ng Function Schema**:

    Susunod ay magde-define tayo ng JSON schema na naglalaman ng pangalan ng function, deskripsyon kung ano ang ginagawa ng function, at mga pangalan at deskripsyon ng mga parametro ng function.
    Ipasa natin ang schema na ito sa client na na-create na natin, kasama ang kahilingan ng user upang malaman ang oras sa San Francisco. Ang mahalagang tandaan ay na ang **tool call** ang ibinabalik, **hindi** ang panghuling sagot sa tanong. Tulad ng nabanggit kanina, ibinabalik ng LLM ang pangalan ng function na pinili nito para sa gawain, at mga argumentong ipapasa dito.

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
  
1. **Ang code ng function na kinakailangan upang isagawa ang gawain:**

    Ngayon na napili na ng LLM kung aling function ang tatakbo, kailangan ipatupad at isaaktibo ang code na gagawa ng gawain.
    Maaari nating ipatupad ang code upang makuha ang kasalukuyang oras gamit ang Python. Kakailanganin din nating isulat ang code upang kunin ang pangalan at argumento mula sa response_message upang makuha ang panghuling resulta.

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

Ang Function Calling ay nasa puso ng karamihan, kung hindi lahat, ng agent tool use design, ngunit ang pag-implementa nito mula sa simula ay minsan mahirap.
Tulad ng natutunan natin sa [Lesson 2](../../../02-explore-agentic-frameworks), nagbibigay ang agentic frameworks ng pre-built na mga bloke ng pagtatayo upang ipatupad ang tool use.
 
## Mga Halimbawa ng Tool Use gamit ang Agentic Frameworks

Narito ang ilang mga halimbawa kung paano mo maipapatupad ang Tool Use Design Pattern gamit ang iba't ibang agentic frameworks:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework</a> ay isang open-source na AI framework para sa pagbuo ng mga AI agent. Pinapasimple nito ang proseso ng paggamit ng function calling sa pamamagitan ng pagpapahintulot na i-define ang mga tool bilang mga function sa Python gamit ang `@tool` decorator. Pinangangasiwaan ng framework ang pakikipag-ugnayan sa pagitan ng model at ng iyong code. Nagbibigay din ito ng access sa mga pre-built na tool tulad ng File Search at Code Interpreter sa pamamagitan ng `FoundryChatClient`.

Ipinapakita ng sumusunod na diagram ang proseso ng function calling gamit ang Microsoft Agent Framework:

![function calling](../../../translated_images/tl/functioncalling-diagram.a84006fc287f6014.webp)

Sa Microsoft Agent Framework, ang mga tool ay dine-define bilang mga decorated function. Maaari nating gawing tool ang `get_current_time` function na nakita natin kanina sa pamamagitan ng paggamit ng `@tool` decorator. Awtomatikong isi-serialize ng framework ang function at ang mga parametro nito, na lumilikha ng schema na ipapadala sa LLM.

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

#### Mga Tool mula sa isang MCP server

Hindi kailangang mga function mula sa sariling code lang ang mga tools. Ang isang server na sumusunod sa Model Context Protocol (MCP, tinalakay sa [Lesson 11](../11-agentic-protocols/README.md)) ay naglalathala ng mga tool nito kasama ang mga schema, at maaaring i-load ng framework ang mga ito sa parehong paraan ng pag-serialize sa isang decorated function. Ang `MCPStreamableHTTPTool` ay kumokonekta sa ganitong server sa pamamagitan ng HTTP, binabasa ang mga schema ng tool, at iniaalok ang mga ito sa model kasama ng mga lokal na tool.

Ang halimbawa sa ibaba ay gumagamit ng web search server na pinagsisilbihan ng <a href="https://keenable.ai" target="_blank">Keenable</a>. Libre itong gamitin nang walang account o API key (may limitasyon ang mga request para sa bawat IP), kaya ang tanging kredensyal na kailangan mo ay para sa iyong modelo. Tulad ng anumang remote tool, ang mga query na sinusulat ng model ay ipinapadala sa server na iyon.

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

Ipinapublish ng server ang dalawang tool, `search_web_pages` at `fetch_page_content`. Kapag nangangailangan ng kasalukuyang impormasyon ang isang tanong, tinatawag ng model ang `search_web_pages`, nakakakuha ng mga pamagat, URL, at mga snippet ng teksto, at sinusulat ang sagot mula rito, katulad ng proseso sa `get_current_time` na halimbawa sa itaas.
  
### Microsoft Foundry Agent Service

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ay isang mas bagong agentic framework na disenyo upang bigyang kapangyarihan ang mga developer na ligtas na makabuo, makapag-deploy, at makapag-scale ng mataas na kalidad, at napapalawak na AI agents nang hindi kailangan pamahalaan ang ilalim ng compute at storage resources. Partikular itong kapaki-pakinabang para sa enterprise applications dahil ito ay isang ganap na managed service na may enterprise grade security.

Kung ikukumpara sa pag-develop gamit ang direktang LLM API, nag-aalok ang Microsoft Foundry Agent Service ng ilang mga kalamangan, kabilang ang:

- Awtomatikong pagtawag ng tool – hindi na kailangang i-parse ang tool call, i-invoke ang tool, at hawakan ang tugon; lahat ng ito ay ginagawa na ngayon sa server side
- Ligtas na pinamamahalaang data – sa halip na pamahalaan ang sarili mong conversation state, maaari kang umasa sa mga thread para itago ang lahat ng impormasyong kailangan mo
- Mga tool na handa na gamitin – Mga tool na maaari mong gamitin para makipag-ugnayan sa mga source ng data, tulad ng Bing, Azure AI Search, at Azure Functions.

Ang mga tool na magagamit sa Microsoft Foundry Agent Service ay maaaring hatiin sa dalawang kategorya:

1. Mga Knowledge Tools:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/bing-grounding?tabs=python&pivots=overview" target="_blank">Grounding sa Bing Search</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/file-search?tabs=python&pivots=overview" target="_blank">File Search</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-ai-search?tabs=azurecli%2Cpython&pivots=overview-azure-ai-search" target="_blank">Azure AI Search</a>

2. Mga Action Tools:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/function-calling?tabs=python&pivots=overview" target="_blank">Function Calling</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/code-interpreter?tabs=python&pivots=overview" target="_blank">Code Interpreter</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/openapi-spec?tabs=python&pivots=overview" target="_blank">OpenAPI defined tools</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-functions?pivots=overview" target="_blank">Azure Functions</a>

Pinapayagan tayo ng Agent Service na magamit ang mga tool na ito nang sabay bilang isang `toolset`. Ginagamit din nito ang `threads` na nagtatala ng kasaysayan ng mga mensahe mula sa isang partikular na pag-uusap.

Isipin mo na ikaw ay isang sales agent sa isang kumpanyang tinatawag na Contoso. Gusto mong bumuo ng isang conversational agent na makakasagot ng mga tanong tungkol sa iyong sales data.

Ipinapakita ng sumusunod na larawan kung paano mo maaaring gamitin ang Microsoft Foundry Agent Service upang suriin ang iyong sales data:

![Agentic Service In Action](../../../translated_images/tl/agent-service-in-action.34fb465c9a84659e.webp)

Upang gamitin ang alinman sa mga tool na ito sa serbisyo, maaari tayong gumawa ng client at mag-defina ng tool o toolset. Upang ipatupad ito nang praktikal, maaari nating gamitin ang sumusunod na Python code. Makakakita ang LLM sa toolset at magpapasya kung gagamitin ang user created function, `fetch_sales_data_using_sqlite_query`, o ang pre-built na Code Interpreter depende sa kahilingan ng user.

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

## Ano ang mga espesyal na konsiderasyon sa paggamit ng Tool Use Design Pattern upang bumuo ng mapagkakatiwalaang AI agents?

Isang karaniwang pangamba tungkol sa SQL na dinamiko na nilikha ng mga LLM ay ang seguridad, partikular ang panganib ng SQL injection o nakapipinsalang mga aksyon, tulad ng pagbura o pagmamanipula ng database. Bagaman makatwiran ang mga pangambang ito, maaari itong epektibong mapigilan sa pamamagitan ng tamang pag-configure ng mga pahintulot sa pag-access ng database. Para sa karamihan ng mga database, nangangahulugan ito ng pag-configure ng database bilang read-only. Para sa mga database service tulad ng PostgreSQL o Azure SQL, dapat mabigyan ang app ng read-only (SELECT) na papel.

Ang pagpapatakbo ng app sa isang secure na kapaligiran ay lalo pang nagpapahusay ng proteksyon. Sa mga enterprise na senaryo, karaniwang tina-transform at ini-extract ang datos mula sa mga operational na sistema papunta sa isang read-only database o data warehouse na may madaling schema. Tinitiyak ng pamamaraang ito na ang datos ay ligtas, optimized para sa performance at accessibility, at na ang app ay may limitadong access na pawang read-only.

## Mga Sample na Code

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## May Karagdagang Mga Tanong Tungkol sa Tool Use Design Patterns?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makilala ang iba pang mga nag-aaral, dumalo sa office hours, at masagot ang iyong mga tanong tungkol sa AI Agents.

## Karagdagang Mga Sanggunian

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework Overview</a>

## Pagsusubok ng Agent na Ito (Opsyonal)

Pagkatapos mong matutunan kung paano mag-deploy ng mga agent sa [Lesson 16](../16-deploying-scalable-agents/README.md), maaari mong subukan ang aralin na ito na `TravelToolAgent` (tumatawag pa ba ito sa mga tool nito at sumasagot?) gamit ang [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Tingnan ang [`tests/README.md`](../tests/README.md) para sa paraan ng pagpapatakbo nito.

## Nakaraang Aralin

[Pag-unawa sa Agentic Design Patterns](../03-agentic-design-patterns/README.md)

## Susunod na Aralin

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->