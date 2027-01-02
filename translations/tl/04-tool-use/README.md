[![Paano Magdisenyo ng Mahuhusay na AI Agent](../../../translated_images/tl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(I-click ang larawan sa itaas para panoorin ang video ng araling ito)_

# Padron ng Disenyo sa Paggamit ng Tool

Kawili-wili ang mga tool dahil nagbibigay ang mga ito sa mga AI agent ng mas malawak na kakayahan. Sa halip na limitado lang sa iilang pagkilos ang kayang gawin ng agent, maaari itong magsagawa ng maraming uri ng pagkilos kapag dinagdagan ng tool. Sa kabanatang ito, titingnan natin ang Padron ng Disenyo sa Paggamit ng Tool, na naglalarawan kung paano makakagamit ng mga partikular na tool ang mga AI agent para makamit ang kanilang mga layunin.

## Panimula

Sa araling ito, sasagutin natin ang mga sumusunod na tanong:

- Ano ang padron ng disenyo sa paggamit ng tool?
- Ano ang mga sitwasyong magagamit ito?
- Ano ang mga elemento/at bloke ng pagbuo na kailangan para maipatupad ang padron ng disenyo?
- Ano ang mga natatanging konsiderasyon sa paggamit ng Padron ng Disenyo sa Paggamit ng Tool para makabuo ng mga mapagkakatiwalaang AI agent?

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, magagawa mong:

- Ipaliwanag ang Padron ng Disenyo sa Paggamit ng Tool at ang layunin nito.
- Tukuyin ang mga sitwasyong angkop gamitin ang Padron ng Disenyo sa Paggamit ng Tool.
- Unawain ang mahahalagang elementong kailangan para maipatupad ang padron ng disenyo.
- Kilalanin ang mga konsiderasyong tumutulong matiyak ang pagiging mapagkakatiwalaan ng mga AI agent na gumagamit ng padron ng disenyong ito.

## Ano ang Padron ng Disenyo sa Paggamit ng Tool?

Nakatuon ang **Padron ng Disenyo sa Paggamit ng Tool** sa pagbibigay sa mga LLM ng kakayahang makipag-ugnayan sa mga panlabas na tool para makamit ang mga partikular na layunin. Ang mga tool ay code na maaaring patakbuhin ng isang agent upang magsagawa ng mga pagkilos. Maaaring isang simpleng function ang tool, gaya ng calculator, o isang API call sa serbisyo ng ikatlong partido, gaya ng paghahanap ng presyo ng stock o pagtataya ng lagay ng panahon. Sa konteksto ng mga AI agent, idinisenyo ang mga tool upang patakbuhin ng mga agent bilang tugon sa **mga function call na binuo ng modelo**.

## Ano ang mga sitwasyong magagamit ito?

Maaaring gumamit ang mga AI Agent ng mga tool para matapos ang mga masalimuot na gawain, kumuha ng impormasyon, o magpasya. Madalas gamitin ang padron ng disenyo sa paggamit ng tool sa mga sitwasyong nangangailangan ng pabago-bagong pakikipag-ugnayan sa mga panlabas na system, gaya ng mga database, web service, o interpreter ng code. Kapaki-pakinabang ang kakayahang ito sa maraming uri ng sitwasyon, kabilang ang:

- **Dinamikong Pagkuha ng Impormasyon:** Maaaring mag-query ang mga agent sa mga panlabas na API o database para kumuha ng napapanahong data (hal., pag-query sa SQLite database para sa pagsusuri ng data, pagkuha ng mga presyo ng stock o impormasyon tungkol sa lagay ng panahon).
- **Pagpapatakbo at Pagpapakahulugan ng Code:** Maaaring magpatakbo ng code o script ang mga agent para lutasin ang mga problemang matematikal, gumawa ng mga ulat, o magsagawa ng mga simulation.
- **Pag-automate ng Workflow:** Pag-automate ng mga paulit-ulit o maraming-hakbang na workflow sa pamamagitan ng pagsasama ng mga tool gaya ng mga task scheduler, serbisyo ng email, o data pipeline.
- **Suporta sa Customer:** Maaaring makipag-ugnayan ang mga agent sa mga CRM system, platform ng ticketing, o knowledge base para lutasin ang mga tanong ng user.
- **Pagbuo at Pag-edit ng Nilalaman:** Maaaring gumamit ang mga agent ng mga tool gaya ng mga pangsuri ng grammar, pangbuod ng teksto, o tagasuri ng kaligtasan ng nilalaman para tumulong sa mga gawain sa paglikha ng nilalaman.

## Ano ang mga elemento/at bloke ng pagbuo na kailangan para maipatupad ang padron ng disenyo sa paggamit ng tool?

Nagbibigay-daan ang mga bloke ng pagbuong ito sa AI agent na magsagawa ng maraming uri ng gawain. Tingnan natin ang mahahalagang elementong kailangan para maipatupad ang Padron ng Disenyo sa Paggamit ng Tool:

- **Mga Function/Schema ng Tool**: Mga detalyadong depinisyon ng mga available na tool, kabilang ang pangalan ng function, layunin, mga kinakailangang parameter, at inaasahang output. Tinutulungan ng mga schema na ito ang LLM na maunawaan kung anong mga tool ang available at kung paano bumuo ng mga wastong request.

- **Lohika ng Pagpapatakbo ng Function**: Namamahala kung paano at kailan tinatawag ang mga tool batay sa layunin ng user at konteksto ng pag-uusap. Maaaring kabilang dito ang mga module ng pagpaplano, mekanismo ng pagruruta, o mga kondisyunal na daloy na nagtatakda kung kailan gagamit ng tool.

- **Sistema ng Pangangasiwa ng Mensahe**: Mga component na namamahala sa daloy ng pag-uusap sa pagitan ng mga input ng user, tugon ng LLM, mga tool call, at output ng tool.

- **Framework ng Integrasyon ng Tool**: Imprastrakturang nag-uugnay sa agent sa iba't ibang tool, simple mang function ang mga ito o masalimuot na panlabas na serbisyo.

- **Pangangasiwa ng Error at Pagpapatunay**: Mga mekanismong humahawak sa mga pagkabigo sa pagpapatakbo ng tool, nagpapatunay sa mga parameter, at namamahala sa mga hindi inaasahang tugon.

- **Pamamahala ng Estado**: Sinusubaybayan ang konteksto ng pag-uusap, mga naunang pakikipag-ugnayan sa tool, at permanenteng data upang matiyak ang pagkakapare-pareho sa maraming palitan ng mensahe.

Susunod, tingnan natin ang/pagtawag sa Function/Tool nang mas detalyado.
 
### Pagtawag sa Function/Tool/Pagtawag sa Function/Tool

Ang pagtawag sa function ang pangunahing paraan para bigyang-kakayahan ang mga Large Language Model (LLM) na makipag-ugnayan sa mga tool. Madalas mong makikita na salit-salitang ginagamit ang 'Function' at 'Tool' dahil ang mga 'function' (mga bloke ng code na magagamit muli) ang mga 'tool' na ginagamit ng mga agent para magsagawa ng mga gawain. Para mapatakbo ang code ng isang function, kailangang ihambing ng LLM ang kahilingan ng user sa paglalarawan ng function. Para magawa ito, ipinapadala sa LLM ang isang schema na naglalaman ng mga paglalarawan ng lahat ng available na function. Pagkatapos, pipiliin ng LLM ang pinakangangkop na function para sa gawain at ibabalik ang pangalan at mga argumento nito. Tatawagin ang napiling function, ipapadala ang tugon nito pabalik sa LLM, at gagamitin ng LLM ang impormasyon para sagutin ang kahilingan ng user.

Para maipatupad ng mga developer ang pagtawag sa function para sa mga agent, kakailanganin ninyo ang:

1. Isang LLM model na sumusuporta sa pagtawag sa function
2. Isang schema na naglalaman ng mga paglalarawan ng function
3. Ang code para sa bawat inilalarawang function

Gamitin natin ang halimbawa ng pagkuha sa kasalukuyang oras sa isang lungsod para ipakita kung paano ito gumagana:

1. **Magpasimula ng LLM na sumusuporta sa pagtawag sa function:**

    Hindi lahat ng modelo ay sumusuporta sa pagtawag sa function, kaya mahalagang tiyaking sinusuportahan ito ng LLM na ginagamit mo.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> ay sumusuporta sa pagtawag sa function. Maaari tayong magsimula sa pamamagitan ng pagsisimula sa OpenAI client gamit ang Azure OpenAI **Responses API** (ang stable `/openai/v1/` endpoint — hindi `api_version` kailangan). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Gumawa ng Function Schema**:

    Susunod, tutukuyin natin ang isang JSON schema na naglalaman ng pangalan ng function, paglalarawan sa ginagawa nito, at mga pangalan at paglalarawan ng mga parameter ng function.
    Pagkatapos, ipapasa natin ang schema na ito sa client na ginawa kanina, kasama ang kahilingan ng user na alamin ang oras sa San Francisco. Mahalagang tandaan na ang ibinabalik ay **tool call** at **hindi** ang pinal na sagot sa tanong. Gaya ng nabanggit kanina, ibinabalik ng LLM ang pangalan ng function na pinili nito para sa gawain at ang mga argumentong ipapasa rito.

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
  
1. **Ang code ng function na kailangan para maisagawa ang gawain:**

    Ngayong napili na ng LLM kung aling function ang kailangang patakbuhin, kailangang ipatupad at patakbuhin ang code na magsasagawa ng gawain.
    Maaari nating ipatupad sa Python ang code para kunin ang kasalukuyang oras. Kakailanganin din nating isulat ang code para kunin ang pangalan at mga argumento mula sa response_message upang makuha ang pinal na resulta.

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

Sentral sa karamihan, kung hindi man sa lahat, ng disenyo ng paggamit ng tool ng agent ang pagtawag sa function, ngunit kung minsan ay mahirap itong ipatupad mula sa simula.
Gaya ng natutuhan natin sa [Aralin 2](../../../02-explore-agentic-frameworks) nagbibigay sa atin ang mga agentic framework ng mga paunang binuong bloke ng pagbuo para maipatupad ang paggamit ng tool.
 
## Mga Halimbawa ng Paggamit ng Tool sa mga Agentic Framework

Narito ang ilang halimbawa kung paano mo maipapatupad ang Padron ng Disenyo sa Paggamit ng Tool gamit ang iba't ibang agentic framework:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> ay isang open-source AI framework para sa pagbuo ng mga AI agent. Pinapasimple nito ang paggamit ng pagtawag sa function sa pamamagitan ng pagpapahintulot sa iyong magtakda ng mga tool bilang mga Python function na may `@tool` decorator. Pinangangasiwaan ng framework ang palitan ng komunikasyon sa pagitan ng modelo at ng iyong code. Nagbibigay din ito ng access sa mga paunang binuong tool gaya ng File Search at Code Interpreter sa pamamagitan ng `FoundryChatClient`.

Ipinapakita ng sumusunod na diagram ang proseso ng pagtawag sa function gamit ang Microsoft Agent Framework:

![pagtawag sa function](../../../translated_images/tl/functioncalling-diagram.a84006fc287f6014.webp)

Sa Microsoft Agent Framework, itinatakda ang mga tool bilang mga function na nilagyan ng decorator. Maaari nating gawing tool ang `get_current_time` function na nakita natin kanina sa pamamagitan ng paggamit sa `@tool` decorator. Awtomatikong ise-serialize ng framework ang function at ang mga parameter nito, at gagawa ito ng schema na ipapadala sa LLM.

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

#### Mga Tool mula sa MCP server

Hindi kailangang mga function sa sarili mong code ang mga tool. Ang server na gumagamit ng Model Context Protocol (MCP, na tinalakay sa [Aralin 11](../11-agentic-protocols/README.md)) ay naglalathala ng mga tool nito kasama ng mga schema ng mga ito, at maaaring i-load ng framework ang mga ito sa paraang katulad ng pagse-serialize nito sa isang function na nilagyan ng decorator. `MCPStreamableHTTPTool` kumokonekta sa ganitong server sa pamamagitan ng HTTP, binabasa ang mga schema ng tool, at iniaalok ang mga ito sa modelo kasama ng anumang lokal na tool.

Ginagamit ng halimbawa sa ibaba ang web search server na pinangangasiwaan ng <a href="https://keenable.ai" target="_blank">Keenable</a>. Libre itong gamitin nang walang account o API key (may limitasyon sa dalas ng mga request batay sa IP), kaya ang mga kredensyal lang na kakailanganin mo ay ang para sa modelo mo. Gaya ng anumang remote tool, ipinapadala sa server na iyon ang mga query na binubuo ng modelo.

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

Naglalathala ang server ng dalawang tool, `search_web_pages` at `fetch_page_content`. Kapag nangangailangan ang isang tanong ng napapanahong impormasyon, tinatawag ng modelo ang `search_web_pages`, ibinabalik nito ang mga pamagat, URL at sipi ng teksto, at mula sa mga ito binubuo ng modelo ang sagot nito. Ito rin ang siklo sa `get_current_time` halimbawa sa itaas.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ay isang pinamamahalaang serbisyo, hindi pangalawang agent framework. Mahalaga kung saan tumatakbo ang isang tool: pinapatakbo ng Foundry ang mga naka-host na tool gaya ng Code Interpreter, samantalang kailangang patakbuhin ng iyong application ang custom function call at ibalik ang resulta nito. Maaaring mag-imbak ang isang pag-uusap ng kasaysayan sa maraming palitan ng mensahe; hindi kailangan ang klasikong thread/run API.

Isipin ang isang sales analyst sa Contoso. Maaaring kumuha ang isang lokal na function ng mga awtorisadong bilang ng benta. Pagkatapos, maaaring suriin ng isang naka-host na tool ang mga bilang na iyon nang hindi nagpapatakbo ng code na binuo ng modelo sa workstation ng analyst.

![Agentic Service sa Aktuwal na Paggamit](../../../translated_images/tl/agent-service-in-action.34fb465c9a84659e.webp)

Ipinapakita ng sumusunod na halimbawa ang hakbang ng pagsusuri gamit ang sintetikong bilang. Direktang tinatawag nito ang Responses API ng proyekto nang hindi gumagawa ng permanenteng agent. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) nangangailangan ng sinusuportahang modelo at rehiyon, at maaaring magkaroon ng hiwalay na singil para sa container. Hindi ito **kinakailangan** para sa notebook ng aralin.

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

## Ano ang mga natatanging konsiderasyon sa paggamit ng Padron ng Disenyo sa Paggamit ng Tool para makabuo ng mga mapagkakatiwalaang AI agent?

Karaniwang ikinababahala sa SQL na dinamiko itong binubuo ng mga LLM ang seguridad, lalo na ang panganib ng SQL injection o mga mapaminsalang pagkilos, gaya ng pagbura o pakikialam sa database. Bagama't may batayan ang mga alalahaning ito, mabisang maiiwasan ang mga ito sa pamamagitan ng wastong pag-configure ng mga pahintulot sa pag-access sa database. Para sa karamihan ng database, nangangahulugan ito ng pag-configure dito bilang read-only. Para sa mga serbisyo ng database gaya ng PostgreSQL o Azure SQL, dapat bigyan ang app ng read-only na (SELECT) role.

Lalo pang pinatitibay ang proteksiyon kapag pinapatakbo ang app sa isang ligtas na kapaligiran. Sa mga sitwasyong pang-enterprise, karaniwang kinukuha at binabago ang data mula sa mga sistemang pang-operasyon, at inililipat ito sa isang read-only na database o data warehouse na may madaling gamiting schema. Tinitiyak ng paraang ito na ligtas ang data, na-optimize para sa pagganap at pagiging madaling ma-access, at limitado sa read-only na access ang app.

## Mga Halimbawang Code

Kumpletuhin ang pag-setup ng [Foundry notebook](../00-course-setup/README.md#verify-your-setup). Gumagamit ang Python notebook ng mga lokal na tool function; hindi nito kailangan ng remote tool server o model API key.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## May Iba Pang Tanong tungkol sa mga Padron ng Disenyo sa Paggamit ng Tool?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para makakilala ng iba pang nag-aaral, dumalo sa oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa mga AI Agent.

## Mga Karagdagang Mapagkukunan

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop ng Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop ng Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pangkalahatang-ideya ng Microsoft Agent Framework</a>

## Smoke Test sa Agent na Ito (Opsyonal)

Pagkatapos mong matutuhan kung paano mag-deploy ng mga agent sa [Aralin 16](../16-deploying-scalable-agents/README.md), maaari kang magsagawa ng smoke test sa araling ito para malaman kung `TravelToolAgent` (tinatawag pa rin nito ang mga tool nito at sumasagot?) gamit ang [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Tingnan ang [`tests/README.md`](../tests/README.md) para malaman kung paano ito patakbuhin.

## Nakaraang Aralin

[Pag-unawa sa mga Agentic Design Pattern](../03-agentic-design-patterns/README.md)

## Susunod na Aralin

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->