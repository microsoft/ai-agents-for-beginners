[![Paano Magdisenyo ng Mahuhusay na AI Agent](../../../translated_images/tl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(I-click ang larawan sa itaas upang panoorin ang video ng araling ito)_

# Disenyo ng Paggamit ng Tool

Interesante ang mga tool dahil binibigyan nila ang mga AI agent ng mas malawak na kakayahan. Sa halip na magkaroon lamang ng limitadong mga aksyon ang isang agent, maaari itong magsagawa ng iba't ibang aksyon sa pamamagitan ng pagdaragdag ng tool. Sa kabanatang ito, tatalakayin natin ang Disenyo ng Paggamit ng Tool, na naglalarawan kung paano makakagamit ang mga AI agent ng mga partikular na tool upang makamit ang kanilang mga layunin.

## Panimula

Sa araling ito, sasagutin natin ang mga sumusunod na tanong:

- Ano ang disenyo ng paggamit ng tool?
- Sa anong mga sitwasyon ito maaaring gamitin?
- Ano ang mga elemento/pangunahing bahagi na kailangan upang ipatupad ang disenyong ito?
- Ano ang mga espesyal na dapat isaalang-alang sa paggamit ng Disenyo ng Paggamit ng Tool upang bumuo ng mga mapagkakatiwalaang AI agent?

## Mga Layunin sa Pagkatuto

Pagkatapos ng araling ito, magagawa mong:

- Tukuyin ang Disenyo ng Paggamit ng Tool at ang layunin nito.
- Tukuyin ang mga sitwasyon kung saan maaaring gamitin ang Disenyo ng Paggamit ng Tool.
- Maunawaan ang mahahalagang elementong kailangan upang ipatupad ang disenyong ito.
- Kilalanin ang mga dapat isaalang-alang upang matiyak na mapagkakatiwalaan ang mga AI agent na gumagamit ng disenyong ito.

## Ano ang Disenyo ng Paggamit ng Tool?

Ang **Disenyo ng Paggamit ng Tool** ay nakatuon sa pagbibigay sa mga LLM ng kakayahang makipag-ugnayan sa mga panlabas na tool upang makamit ang mga partikular na layunin. Ang mga tool ay code na maaaring patakbuhin ng isang agent upang magsagawa ng mga aksyon. Ang isang tool ay maaaring simpleng function tulad ng calculator, o API call sa isang third-party na serbisyo tulad ng paghahanap ng presyo ng stock o pagtataya ng panahon. Sa konteksto ng mga AI agent, idinisenyo ang mga tool na patakbuhin ng mga agent bilang tugon sa **mga function call na ginawa ng modelo**.

## Sa anong mga sitwasyon ito maaaring gamitin?

Maaaring gumamit ng mga tool ang mga AI agent upang tapusin ang mga komplikadong gawain, kumuha ng impormasyon, o gumawa ng mga desisyon. Madalas gamitin ang disenyo ng paggamit ng tool sa mga sitwasyong nangangailangan ng dinamikong pakikipag-ugnayan sa mga panlabas na system, tulad ng mga database, web service, o code interpreter. Kapaki-pakinabang ang kakayahang ito sa iba't ibang sitwasyon, kabilang ang:

- **Dinamikong Pagkuha ng Impormasyon:** Maaaring mag-query ang mga agent sa mga panlabas na API o database upang kumuha ng napapanahong data (hal., pag-query sa isang SQLite database para sa pagsusuri ng data, pagkuha ng mga presyo ng stock o impormasyon tungkol sa panahon).
- **Pagpapatakbo at Interpretasyon ng Code:** Maaaring magpatakbo ang mga agent ng code o script upang lutasin ang mga problemang matematikal, gumawa ng mga ulat, o magsagawa ng mga simulation.
- **Pag-automate ng Workflow:** Pag-automate ng paulit-ulit o maraming hakbang na workflow sa pamamagitan ng pagsasama ng mga tool tulad ng task scheduler, email service, o data pipeline.
- **Suporta sa Customer:** Maaaring makipag-ugnayan ang mga agent sa mga CRM system, ticketing platform, o knowledge base upang lutasin ang mga katanungan ng user.
- **Paglikha at Pag-edit ng Nilalaman:** Maaaring gumamit ang mga agent ng mga tool tulad ng grammar checker, text summarizer, o content safety evaluator upang tumulong sa mga gawain sa paglikha ng nilalaman.

## Ano ang mga elemento/pangunahing bahagi na kailangan upang ipatupad ang disenyo ng paggamit ng tool?

Binibigyang-daan ng mga pangunahing bahaging ito ang AI agent na magsagawa ng iba't ibang gawain. Tingnan natin ang mahahalagang elementong kailangan upang ipatupad ang Disenyo ng Paggamit ng Tool:

- **Function/Mga Schema ng Tool**: Mga detalyadong depinisyon ng mga available na tool, kabilang ang pangalan ng function, layunin, mga kinakailangang parameter, at mga inaasahang output. Tinutulungan ng mga schema na ito ang LLM na maunawaan kung anong mga tool ang available at kung paano bumuo ng mga wastong request.

- **Lohika ng Pagpapatakbo ng Function**: Nagtatakda kung paano at kailan tatawagin ang mga tool batay sa layunin ng user at konteksto ng pag-uusap. Maaaring kabilang dito ang mga planner module, mekanismo ng routing, o conditional flow na dinamikong nagtatakda ng paggamit ng tool.

- **System sa Paghawak ng Mensahe**: Mga bahaging namamahala sa daloy ng pag-uusap sa pagitan ng mga input ng user, tugon ng LLM, tool call, at output ng tool.

- **Framework para sa Integrasyon ng Tool**: Imprastrukturang nag-uugnay sa agent sa iba't ibang tool, simple mang mga function o komplikadong panlabas na serbisyo ang mga ito.

- **Paghawak ng Error at Pagpapatunay**: Mga mekanismo para harapin ang mga pagkabigo sa pagpapatakbo ng tool, patunayan ang mga parameter, at pamahalaan ang mga hindi inaasahang tugon.

- **Pamamahala ng State**: Sinusubaybayan ang konteksto ng pag-uusap, mga nakaraang pakikipag-ugnayan sa tool, at persistent na data upang matiyak ang pagkakapare-pareho sa mga pakikipag-ugnayang maraming turn.

Susunod, tingnan natin nang mas detalyado ang pagtawag ng function/tool.
 
### Pagtawag ng Function/Tool

Ang pagtawag ng function ang pangunahing paraan upang bigyang-daan ang mga Large Language Model (LLM) na makipag-ugnayan sa mga tool. Madalas mong makikitang ginagamit nang salitan ang 'Function' at 'Tool' dahil ang mga 'function' (mga bloke ng code na maaaring gamitin muli) ay ang mga 'tool' na ginagamit ng mga agent upang magsagawa ng mga gawain. Upang matawag ang code ng isang function, dapat ihambing ng LLM ang request ng user sa paglalarawan ng function. Para magawa ito, ipinapadala sa LLM ang isang schema na naglalaman ng mga paglalarawan ng lahat ng available na function. Pagkatapos, pinipili ng LLM ang pinakaangkop na function para sa gawain at ibinabalik ang pangalan at mga argument nito. Tinatawag ang napiling function, at ipinapadala ang tugon nito pabalik sa LLM, na gumagamit ng impormasyon upang tumugon sa request ng user.

Upang maipatupad ng mga developer ang pagtawag ng function para sa mga agent, kakailanganin ang:

1. Isang LLM model na sumusuporta sa pagtawag ng function
2. Isang schema na naglalaman ng mga paglalarawan ng function
3. Ang code para sa bawat inilarawang function

Gamitin natin bilang halimbawa ang pagkuha ng kasalukuyang oras sa isang lungsod:

1. **Mag-initialize ng LLM na sumusuporta sa pagtawag ng function:**

    Hindi lahat ng modelo ay sumusuporta sa pagtawag ng function, kaya mahalagang suriin kung sinusuportahan ito ng LLM na ginagamit mo.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ay sumusuporta sa pagtawag ng function. Maaari tayong magsimula sa pamamagitan ng pag-initialize ng OpenAI client na nakaturo sa Azure OpenAI **Responses API** (ang stable na `/openai/v1/` endpoint — hindi kailangan ng `api_version` para rito). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Gumawa ng Function Schema**:

    Susunod, magtatakda tayo ng JSON schema na naglalaman ng pangalan ng function, paglalarawan ng ginagawa nito, at mga pangalan at paglalarawan ng mga parameter nito.
    Pagkatapos, ipapasa natin ang schema na ito sa client na ginawa kanina, kasama ang request ng user na alamin ang oras sa San Francisco. Mahalagang tandaan na isang **tool call** ang ibinabalik, **hindi** ang pinal na sagot sa tanong. Gaya ng nabanggit kanina, ibinabalik ng LLM ang pangalan ng function na pinili nito para sa gawain, at ang mga argument na ipapasa rito.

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
  
1. **Ang function code na kailangan upang isagawa ang gawain:**

    Ngayong napili na ng LLM kung aling function ang kailangang patakbuhin, kailangang ipatupad at patakbuhin ang code na magsasagawa ng gawain.
    Maaari nating ipatupad ang code para kunin ang kasalukuyang oras gamit ang Python. Kailangan din nating isulat ang code para kunin ang pangalan at mga argument mula sa response_message upang makuha ang pinal na resulta.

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

Ang Pagtawag ng Function ang sentro ng karamihan, kung hindi man lahat, ng disenyo ng paggamit ng tool ng agent, ngunit maaaring maging mahirap ang pagpapatupad nito mula sa simula.
Gaya ng natutuhan natin sa [Aralin 2](../../../02-explore-agentic-frameworks) binibigyan tayo ng mga agentic framework ng mga handa nang pangunahing bahagi upang ipatupad ang paggamit ng tool.
 
## Mga Halimbawa ng Paggamit ng Tool gamit ang mga Agentic Framework

Narito ang ilang halimbawa kung paano mo maipapatupad ang Disenyo ng Paggamit ng Tool gamit ang iba't ibang agentic framework:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> ay isang open-source na AI framework para sa pagbuo ng mga AI agent. Pinapasimple nito ang paggamit ng pagtawag ng function sa pamamagitan ng pagpapahintulot na magtakda ng mga tool bilang Python function gamit ang `@tool` decorator. Ang framework ang humahawak sa pabalik-balik na komunikasyon sa pagitan ng modelo at ng iyong code. Nagbibigay din ito ng access sa mga handa nang tool tulad ng File Search at Code Interpreter sa pamamagitan ng `FoundryChatClient`.

Inilalarawan ng sumusunod na diagram ang proseso ng pagtawag ng function gamit ang Microsoft Agent Framework:

![pagtawag ng function](../../../translated_images/tl/functioncalling-diagram.a84006fc287f6014.webp)

Sa Microsoft Agent Framework, ang mga tool ay itinatakda bilang mga function na may decorator. Maaari nating gawing tool ang `get_current_time` function na nakita natin kanina gamit ang `@tool` decorator. Awtomatikong ise-serialize ng framework ang function at mga parameter nito, at gagawa ng schema na ipapadala sa LLM.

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

#### Mga tool mula sa isang MCP server

Hindi kailangang mga function sa sarili mong code ang mga tool. Ang isang server na gumagamit ng Model Context Protocol (MCP, na tinatalakay sa [Aralin 11](../11-agentic-protocols/README.md)) ay naglalathala ng mga tool nito kasama ang mga schema ng mga ito, at maaaring i-load ng framework ang mga ito sa parehong paraan ng pagse-serialize nito ng function na may decorator. `MCPStreamableHTTPTool` ay kumokonekta sa naturang server sa pamamagitan ng HTTP, binabasa ang mga schema ng tool, at iniaalok ang mga ito sa modelo kasama ng anumang lokal na tool.

Ginagamit ng halimbawa sa ibaba ang web search server na hino-host ng <a href="https://keenable.ai" target="_blank">Keenable</a>. Libre itong gamitin nang walang account o API key (may limitasyon sa bilang ng request bawat IP), kaya ang kailangan mo lamang na mga credential ay para sa iyong modelo. Tulad ng anumang remote na tool, ipinapadala sa server na iyon ang mga query na isinulat ng modelo.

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

Naglalathala ang server ng dalawang tool, `search_web_pages` at `fetch_page_content`. Kapag nangangailangan ng napapanahong impormasyon ang isang tanong, tinatawag ng modelo ang `search_web_pages`, kumukuha ng mga pamagat, URL at sipi ng teksto, at isinusulat ang sagot mula sa mga ito, gamit ang parehong proseso sa `get_current_time` halimbawa sa itaas.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ay isang managed service, hindi pangalawang agent framework. Mahalaga kung saan tumatakbo ang isang tool: pinapatakbo ng Foundry ang mga hosted na tool tulad ng Code Interpreter, samantalang kailangang patakbuhin ng iyong application ang custom function call at ibalik ang resulta nito. Maaaring itago ng isang pag-uusap ang kasaysayan sa bawat turn; hindi kailangan ang klasikong thread/run API.

Isipin ang isang sales analyst sa Contoso. Maaaring kumuha ng mga awtorisadong bilang ng benta ang isang lokal na function. Pagkatapos, maaaring suriin ng isang hosted na tool ang mga bilang na iyon nang hindi pinapatakbo ang code na ginawa ng modelo sa workstation ng analyst.

![Agentic Service na Gumagana](../../../translated_images/tl/agent-service-in-action.34fb465c9a84659e.webp)

Inihihiwalay ng sumusunod na halimbawa ang hakbang ng pagsusuri gamit ang mga sintetikong bilang. Direkta nitong tinatawag ang Responses API ng proyekto, nang hindi gumagawa ng persistent na agent. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) ay nangangailangan ng sinusuportahang modelo at rehiyon at maaaring magkaroon ng hiwalay na singil sa container. Ito ay **hindi** kinakailangan para sa notebook ng aralin.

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

## Ano ang mga espesyal na dapat isaalang-alang sa paggamit ng Disenyo ng Paggamit ng Tool upang bumuo ng mga mapagkakatiwalaang AI agent?

Karaniwang alalahanin sa SQL na dinamikong ginagawa ng mga LLM ang seguridad, lalo na ang panganib ng SQL injection o malisyosong aksyon, tulad ng pagbura o pakikialam sa database. Bagama't makatwiran ang mga alalahaning ito, mabisang mababawasan ang mga ito sa pamamagitan ng wastong pag-configure ng mga pahintulot sa access sa database. Para sa karamihan ng mga database, kabilang dito ang pag-configure sa database bilang read-only. Para sa mga database service tulad ng PostgreSQL o Azure SQL, dapat bigyan ang app ng read-only na (SELECT) role.

Lalo pang pinapalakas ng pagpapatakbo ng app sa isang ligtas na kapaligiran ang proteksyon. Sa mga enterprise na sitwasyon, karaniwang kinukuha at binabago ang data mula sa mga operational system tungo sa isang read-only na database o data warehouse na may madaling gamitin na schema. Tinitiyak ng paraang ito na ligtas ang data, na-optimize para sa performance at accessibility, at may limitado at read-only na access ang app.

## Mga Halimbawang Code

Kumpletuhin ang [pag-set up ng Foundry notebook](../00-course-setup/README.md#verify-your-setup). Gumagamit ang Python notebook ng mga lokal na tool function; hindi ito nangangailangan ng remote tool server o model API key.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## May Iba Pang Tanong tungkol sa mga Disenyo ng Paggamit ng Tool?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makakilala ng ibang mga nag-aaral, dumalo sa office hours at masagot ang iyong mga tanong tungkol sa AI Agents.

## Mga Karagdagang Mapagkukunan

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service Workshop</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writer Multi-Agent Workshop</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pangkalahatang-ideya ng Microsoft Agent Framework</a>

## Smoke Test para sa Agent na Ito (Opsyonal)

Pagkatapos mong matutunang mag-deploy ng mga agent sa [Aralin 16](../16-deploying-scalable-agents/README.md), maaari mong subukan sa pamamagitan ng smoke test ang `TravelToolAgent` (tinatawag pa rin ba nito ang mga tool nito at sumasagot?) gamit ang [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Tingnan ang [`tests/README.md`](../tests/README.md) para sa paraan ng pagpapatakbo nito.

## Nakaraang Aralin

[Pag-unawa sa mga Agentic Design Pattern](../03-agentic-design-patterns/README.md)

## Susunod na Aralin

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->