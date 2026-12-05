[![Pagsusuri sa AI Agent Frameworks](../../../translated_images/tl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(I-click ang larawan sa itaas upang makita ang video ng araling ito)_

# Tuklasin ang AI Agent Frameworks

Ang mga AI agent frameworks ay mga software platform na dinisenyo para gawing mas madali ang paglikha, pag-deploy, at pamamahala ng AI agents. Nagbibigay ang mga framework na ito sa mga developer ng mga pre-built na bahagi, mga abstraksyon, at mga kasangkapan na nagpapabilis sa pagbuo ng mga komplikadong AI system.

Tinutulungan ng mga framework na ito ang mga developer na magpokus sa natatanging mga aspeto ng kanilang mga aplikasyon sa pamamagitan ng pagbibigay ng mga standardized na pamamaraan sa mga karaniwang hamon sa pagbuo ng AI agent. Pinapalawak nila ang scalability, accessibility, at kahusayan sa paggawa ng mga AI system.

## Panimula 

Tatalakayin sa araling ito:

- Ano ang AI Agent Frameworks at ano ang kayang makamit ng mga developer gamit ito?
- Paano magagamit ng mga koponan ang mga ito para mabilis makagawa ng prototype, mag-iterate, at mapabuti ang kakayahan ng kanilang agent?
- Ano ang mga pagkakaiba ng mga framework at kasangkapan na ginawa ng Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> at ang <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Maaari ko bang direktang i-integrate ang aking kasalukuyang mga Azure ecosystem tools, o kailangan ko ba ng mga standalone solution?
- Ano ang Microsoft Foundry Agent Service at paano ito nakakatulong sa akin?
- Aling mga uri ng Microsoft agent ang angkop sa iyong pangangailangan, at paano binabago ng Microsoft Copilot harness (preview) ang runtime?

## Mga Layunin ng Pagkatuto

Layunin ng araling ito na tulungan kang maunawaan:

- Ang papel ng AI Agent Frameworks sa pagbuo ng AI.
- Paano gamitin ang AI Agent Frameworks upang bumuo ng mga intelligent na agent.
- Mga pangunahing kakayahang pinapagana ng AI Agent Frameworks.
- Ang mga pagkakaiba ng Microsoft Agent Framework at Microsoft Foundry Agent Service.
- Paano pumili ng uri ng Microsoft agent batay sa may-ari ng orchestration at runtime, at pagkakaiba ng agent type mula sa Microsoft Copilot harness (preview).

## Ano ang AI Agent Frameworks at ano ang maaaring gawin ng mga developer gamit ito?

Makakatulong ang mga tradisyunal na AI Frameworks na i-integrate ang AI sa iyong mga app at gawing mas mahusay ang mga ito sa mga sumusunod na paraan:

- **Personalization**: Maaaring suriin ng AI ang ugali at mga kagustuhan ng gumagamit para magbigay ng personalisadong rekomendasyon, nilalaman, at karanasan.
Halimbawa: Gumagamit ang mga streaming service tulad ng Netflix ng AI para magmungkahi ng mga pelikula at palabas base sa kasaysayan ng panonood, na nagpapataas ng pakikipag-ugnayan at kasiyahan ng gumagamit.
- **Automation at Kahusayan**: Kayang i-automate ng AI ang paulit-ulit na gawain, pasimplehin ang workflow, at pagandahin ang operational efficiency.
Halimbawa: Ginagamit ng mga customer service app ang AI-powered chatbots para sagutin ang mga karaniwang tanong, pinapaikli ang oras ng pagtugon at pinapalaya ang mga human agent para sa mas kumplikadong isyu.
- **Pinahusay na Karanasan ng Gumagamit**: Maaaring pagandahin ng AI ang kabuuang karanasan ng gumagamit sa pamamagitan ng pagbibigay ng mga matatalinong tampok tulad ng voice recognition, natural language processing, at predictive text.
Halimbawa: Ginagamit ng mga virtual assistant tulad ng Siri at Google Assistant ang AI upang maunawaan at tumugon sa mga utos sa boses, na nagpapadali sa pakikipag-ugnayan ng mga gumagamit sa kanilang mga device.

### Mukhang maganda iyon, bakit kailangan pa natin ang AI Agent Framework?

Ang AI Agent frameworks ay higit pa sa mga AI framework lamang. Dinisenyo ang mga ito para suportahan ang paglikha ng mga intelligent na agent na maaaring makipag-ugnayan sa mga gumagamit, iba pang agent, at sa kapaligiran upang makamit ang tiyak na mga layunin. Maaaring ipakita ng mga agent na ito ang autonomous na pag-uugali, gumawa ng mga desisyon, at mag-adapt sa nagbabagong kalagayan. Narito ang ilang mga pangunahing kakayahang pinapagana ng AI Agent Frameworks:

- **Pagtutulungan at Pagkokoordina ng Agent**: Nagbibigay-daan sa paglikha ng maraming AI agent na maaaring magtrabaho nang magkakasama, makipag-ugnayan, at magkokoordina upang malutas ang mga kumplikadong gawain.
- **Automation at Pamamahala ng Gawain**: Nagbibigay ng mga mekanismo para sa pag-automate ng multi-step workflows, pagtatalaga ng gawain, at dinamikong pamamahala ng gawain sa mga agent.
- **Pag-unawa sa Konteksto at Adaptasyon**: Nilalagyan ang mga agent ng kakayahang intindihin ang konteksto, mag-adapt sa nagbabagong kapaligiran, at gumawa ng mga desisyon base sa real-time na impormasyon.

Sa kabuuan, pinapayagan ka ng mga agent na gawin ang higit pa, iangat ang automation sa susunod na antas, at lumikha ng mas matatalinong sistema na kayang mag-adapt at matuto mula sa kanilang kapaligiran.

## Paano mabilis na gumawa ng prototype, mag-iterate, at mapabuti ang kakayahan ng agent?

Mabilis ang paggalaw ng landscape na ito, ngunit may mga bagay na karaniwan sa karamihan ng AI Agent Frameworks na makakatulong sa mabilis na paggawa ng prototype at pag-iterate, tulad ng modular components, collaborative tools, at real-time learning. Tignan natin ito:

- **Gamitin ang Modular Components**: Nag-aalok ang AI SDKs ng pre-built na mga bahagi tulad ng AI at memory connectors, pagtawag sa function gamit ang natural language o code plugins, mga prompt template, at iba pa.
- **Gamitin ang Collaborative Tools**: Disenyuhin ang mga agent na may mga tiyak na papel at gawain, na nagpapahintulot sa kanila na subukan at pagandahin ang collaborative workflows.
- **Matuto sa Real-Time**: Magpatupad ng feedback loops kung saan natututo ang mga agent mula sa interaksyon at inaayos ang kanilang pag-uugali nang dinamiko.

### Gamitin ang Modular Components

Ang mga SDK tulad ng Microsoft Agent Framework ay nag-aalok ng mga pre-built na bahagi tulad ng AI connectors, tool definitions, at pamamahala ng agent.

**Paano magagamit ng mga koponan ito**: Mabilis makabubuo ang mga koponan ng prototype gamit ang mga bahagi na ito nang hindi nagsisimula sa zero, na nagbibigay-daan para sa mabilis na eksperimento at iteration.

**Paano ito gumagana sa praktika**: Maaari mong gamitin ang pre-built na parser upang kuhanin ang impormasyon mula sa input ng user, memory module para mag-imbak at kumuha ng data, at prompt generator para makipag-ugnayan sa mga user, lahat nang hindi kailangang bumuo ng mga bahaging ito mula simula.

**Halimbawa ng code**. Tignan natin ang halimbawa kung paano gamitin ang Microsoft Agent Framework kasama ang `FoundryChatClient` upang tumugon ang modelo sa input ng user gamit ang tool calling:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Makikita mo sa halimbawa kung paano magagamit ang pre-built parser upang kuhanin ang mahahalagang impormasyon mula sa input ng user, tulad ng pinagmulan, destinasyon, at petsa ng flight booking request. Pinapayagan ka ng modular na paglapit na ito na magpokus sa high-level na lohika.

### Gamitin ang Collaborative Tools

Pinadadali ng mga framework tulad ng Microsoft Agent Framework ang paglikha ng maramihang agent na maaaring magtrabaho nang magkakasama.

**Paano magagamit ng mga koponan ito**: Maaaring magdisenyo ang mga koponan ng mga agent na may partikular na mga papel at gawain, na nagpapahintulot sa kanilang subukan at pagandahin ang collaborative workflows at pinabuting kahusayan ng sistema.

**Paano ito gumagana sa praktika**: Maaari kang gumawa ng isang koponan ng mga agent kung saan ang bawat isa ay may espesyal na tungkulin, tulad ng data retrieval, analysis, o paggawa ng desisyon. Nagtutulungan ang mga agent na ito sa komunikasyon at pagbabahagi ng impormasyon upang makamit ang isang karaniwang layunin, tulad ng pagsagot sa query ng user o pagsasakatuparan ng isang gawain.

**Halimbawa ng code (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Makikita mo sa nakaraang code kung paano ka lumikha ng isang gawain na kinabibilangan ng maraming agent na nagtutulungan upang suriin ang data. Gumagawa ang bawat agent ng espesipikong tungkulin, at isinasaayos ang gawain sa pamamagitan ng koordinasyon ng mga agent upang makamit ang nais na resulta. Sa pamamagitan ng paggawa ng dedikadong mga agent na may espesyal na papel, mapapabuti mo ang kahusayan at performance ng gawain.

### Matuto sa Real-Time

Nagbibigay ang mga advanced na framework ng kakayahan para sa real-time na pag-unawa sa konteksto at adaptasyon.

**Paano magagamit ng mga koponan ito**: Maaaring magpatupad ang mga koponan ng feedback loops kung saan natututo ang mga agent mula sa mga interaksyon at inaayos ang kanilang pag-uugali nang dinamiko, na nagreresulta sa tuloy-tuloy na pagpapabuti at pag-aayos ng mga kakayahan.

**Paano ito gumagana sa praktika**: Maaaring suriin ng mga agent ang feedback ng user, data ng kapaligiran, at resulta ng mga gawain para i-update ang kanilang knowledge base, i-adjust ang decision-making algorithms, at pagbutihin ang performance sa paglipas ng panahon. Pinapayagan ng iterative learning process na ito ang mga agent na mag-adapt sa nagbabagong kalagayan at kagustuhan ng user, na nagpapahusay sa kabuuang bisa ng sistema.

## Ano ang mga pagkakaiba ng Microsoft Agent Framework at Microsoft Foundry Agent Service?

Maraming paraan upang ihambing ang mga pamamaraang ito, ngunit tignan natin ang ilang mga pangunahing pagkakaiba sa kanilang disenyo, kakayahan, at target na paggamit:

## Microsoft Agent Framework (MAF)

Nagbibigay ang Microsoft Agent Framework ng isang streamlined SDK para sa paggawa ng AI agent gamit ang `FoundryChatClient`. Pinapayagan nito ang mga developer na gumawa ng mga agent na gumagamit ng Azure OpenAI models na may built-in tool calling, pamamahala ng pag-uusap, at seguridad sa enterprise level gamit ang Azure identity.

**Mga Gamit**: Pagbuo ng production-ready na AI agent na may paggamit ng tool, multi-step workflows, at enterprise integration scenarios.

Narito ang ilang mahahalagang konsepto ng Microsoft Agent Framework:

- **Mga Agent**. Ang isang agent ay nililikha gamit ang `FoundryChatClient` at na-configure gamit ang pangalan, mga tagubilin, at mga kasangkapan. Maaaring:
  - **Proseso ang mga mensahe ng user** at gumawa ng mga tugon gamit ang Azure OpenAI models.
  - **Tumawag ng mga kasangkapan** nang awtomatiko base sa konteksto ng pag-uusap.
  - **Panatilihin ang estado ng pag-uusap** sa maraming interaksyon.

  Narito ang isang snippet ng code kung paano gumawa ng isang agent:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Mga Kasangkapan**. Sinusuportahan ng framework ang pagde-define ng mga kasangkapan bilang mga Python function na maaaring awtomatikong tawagin ng agent. Naka-register ang mga kasangkapan kapag nililikha ang agent:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Koordinasyon ng Maraming Agent**. Maaari kang gumawa ng maraming agent na may iba't ibang espesyalisasyon at i-coordinate ang kanilang trabaho:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Integrasyon ng Azure Identity**. Ginagamit ng framework ang `AzureCliCredential` (o `DefaultAzureCredential`) para sa secure, keyless authentication, na inaalis ang pangangailangan ng direktang pamamahala ng API keys.

## Microsoft Foundry Agent Service

Ang Microsoft Foundry Agent Service (dating Azure AI Agent Service) ay isang managed platform para sa paggawa, pag-deploy, at pagsasaka ng mga agent. Sinusuportahan nito ang prompt agents, voice-based prompt agents, at hosted agents, gamit ang mga modelo at kasangkapan mula sa Microsoft Foundry.

Nagbibigay ang Foundry ng identidad, scaling, at observability. Ang pagpili ng uri ng agent ay tumutukoy kung ang Foundry ang magpapatakbo ng orchestration o ikaw ang nagpapatakbo ng iyong sariling agent code.

Ginagamit ng kursong ito ang Microsoft Agent Framework kasama ang Foundry Agent Service V2. I-deploy ang iyong framework code bilang hosted agent kapag nais mo ang hosting na pinamamahalaan ng Foundry.

Ang preview status ay depende sa kakayahan. Ang Microsoft Copilot harness (preview) ay isang opsyonal na runtime, hindi ang status ng buong serbisyo.

Ang mga SDK snippet at mga thread/run konsepto sa ibaba ay nagpapakita ng lumang Agent Service API, hindi ang V2 Responses API stack ng kursong ito. Gamitin ang naka-link na [kasalukuyang prompt-agent documentation](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) para sa modelong iyon. Gumagawa ang lumang halimbawa ng isang agent gamit ang tool na tinukoy ng user:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Mga Pangunahing Konsepto

May mga sumusunod na pangunahing konsepto ang Microsoft Foundry Agent Service:

- **Agent**. Nag-iintegrate ang Microsoft Foundry Agent Service sa Microsoft Foundry. Sa loob ng Microsoft Foundry, ang AI Agent ay gumagana bilang isang "smart" microservice na maaaring gamitin para sagutin ang mga tanong (RAG), magsagawa ng mga aksyon, o ganap na i-automate ang mga workflow. Nakakamit ito sa pamamagitan ng pagsasama ng kapangyarihan ng generative AI model sa mga kasangkapan na nagpapahintulot dito na ma-access at makipag-interact sa mga totoong mapagkukunan ng data. Narito ang isang halimbawa ng isang agent:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Sa halimbawang ito, isang agent ang nilikha gamit ang modelong `gpt-5-mini`, pangalang `my-agent`, at mga tagubilin `You are helpful agent`. Nilagyan ang agent ng mga kasangkapan at resources para magsagawa ng mga gawain sa code interpretation.

- **Thread at mga mensahe**. Ang thread ay isa pang mahalagang konsepto. Kinakatawan nito ang isang pag-uusap o interaksyon sa pagitan ng agent at user. Maaaring gamitin ang mga thread upang subaybayan ang progreso ng pag-uusap, mag-imbak ng impormasyon sa konteksto, at pamahalaan ang estado ng interaksyon. Narito ang isang halimbawa ng thread:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    Sa code na iyon, isang thread ang nilikha. Pagkatapos nito, isang mensahe ang ipinadala sa thread. Sa pagtawag ng `create_and_process_run`, hinihiling sa agent na magsagawa ng trabaho sa thread. Sa huli, kinukuha at nirerecord ang mga mensahe upang makita ang tugon ng agent. Ipinapakita ng mga mensahe ang progreso ng pag-uusap sa pagitan ng user at agent. Mahalaga ring maintindihan na maaaring iba-iba ang uri ng mga mensahe gaya ng teksto, larawan, o file, bilang resulta ng trabaho ng mga agent, halimbawa ay larawan o tugon sa teksto. Bilang developer, maaari mong gamitin ang impormasyong ito upang higit pang iproseso ang tugon o ipakita ito sa user.

- **Nag-iintegrate sa Microsoft Agent Framework**. Gumagana nang maayos ang Microsoft Foundry Agent Service kasama ang Microsoft Agent Framework, ibig sabihin maaari kang gumawa ng mga agent gamit ang `FoundryChatClient` at i-deploy ito sa pamamagitan ng Agent Service para sa production scenarios.

**Mga Gamit**: Dinisenyo ang Microsoft Foundry Agent Service para sa mga enterprise application na nangangailangan ng secure, scalable, at flexible na AI agent deployment.

## Ano ang pagkakaiba ng mga pamamaraang ito?
 
Mukhang may pagkakapareho, ngunit may mga pangunahing pagkakaiba sa disenyo, kakayahan, at mga target na gamit:
 
- **Microsoft Agent Framework (MAF)**: Isang production-ready SDK para sa paggawa ng AI agent. Nagbibigay ito ng streamlined API para sa paglikha ng mga agent na may tool calling, pamamahala ng pag-uusap, at integrasyong Azure identity.
- **Microsoft Foundry Agent Service**: Isang platform at deployment service sa Microsoft Foundry para sa mga agent. Nagbibigay ito ng built-in connectivity sa mga serbisyo tulad ng Azure OpenAI, Azure AI Search, Bing Search, at pagpapatupad ng code.
 
Hindi ka pa sigurado kung alin ang pipiliin?

### Mga Gamit
 
Tingnan natin kung makakatulong kami sa pamamagitan ng pagtalakay sa ilang mga karaniwang use case:
 
> Q: Gumagawa ako ng production AI agent application at gusto kong magsimula agad
>

>A: Ang Microsoft Agent Framework ay isang magandang pagpipilian. Nagbibigay ito ng simple, Pythonic na API gamit ang `FoundryChatClient` na nagpapahintulot sa iyo na magdefine ng mga agent na may mga kasangkapan at tagubilin sa ilang linya lang ng code.

>Q: Kailangan ko ng enterprise-grade deployment na may Azure integrations tulad ng Search at pagpapatupad ng code
>
> A: Ang Microsoft Foundry Agent Service ang pinakaangkop. Isang platform service ito na may built-in na kakayahan para sa maraming modelo, Azure AI Search, Bing Search, at Azure Functions. Pinapadali nito ang paggawa ng mga agent mo sa Foundry Portal at pag-deploy sa malawakang sukat.
 
> Q: Nalilito pa rin ako, bigyan mo na lang ako ng isang opsyon
>
> A: Magsimula sa Microsoft Agent Framework para gumawa ng mga agent, at gamitin ang Microsoft Foundry Agent Service kapag kailangan mo nang i-deploy at i-scale ito sa production. Pinapayagan ka ng pamamaraang ito na mabilis na mag-iterate sa iyong agent logic habang may malinaw na landas patungo sa enterprise deployment.
 
Ibuod natin ang mga pangunahing pagkakaiba sa isang talahanayan:

| Framework | Pokus | Pangunahing Konsepto | Mga Gamit |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Pinadaling SDK ng agent na may tool calling | Agents, Mga Kasangkapan, Azure Identity | Paggawa ng AI agents, paggamit ng tool, multi-step workflows |
| Microsoft Foundry Agent Service | Flexible na mga modelo, seguridad ng enterprise, Pagbuo ng Code, Tool calling | Modularity, Pakikipagtulungan, Process Orchestration | Ligtas, scalable, at flexible na deployment ng AI agent |

## Mga uri ng Microsoft agent sa isang tingin

Ikinaklasipika ng Microsoft ang mga agent ayon sa platform, kaya ang parehong salita ay maaaring maglarawan ng iba't ibang mga pagpipilian. Magsimula sa isang tanong: **sino ang nagmamay-ari ng orchestration at runtime — Microsoft o ikaw?** Ang orchestration ay nangangahulugang pagpapasya kung ano ang susunod na gagawin: tumawag ng modelo, gumamit ng kasangkapan, o magtalaga ng gawain. Ang runtime ay ang kapaligiran na nagsasagawa ng mga hakbang na iyon.

Panatilihing hiwalay ang tanong na iyon mula sa mga behavior-based na uri ng agent sa Lesson 01. Ang isang goal-based travel assistant ay maaaring gumamit ng iba't ibang Microsoft platform. Dito, pumipili ka kung paano ito itatayo at patakbuhin, hindi binabago ang layunin nito. Unang magdesisyon kung gaano kalaki ang bahagi ng pagpapatupad ng agent ang nais mong kontrolin, pagkatapos ay ihambing ang mga opsyon ng platform.

### Microsoft 365 Copilot

Kung ang iyong mga gumagamit ay nagtatrabaho sa Microsoft 365 Copilot, pumili sa pagitan ng pagpapalawak ng sarili nitong engine ng Copilot at pagkonekta ng agent na may sariling engine. Parehong maaaring ilagay ang agent kung saan nagtatrabaho ang mga tao; ang mahalagang pagkakaiba ay sino ang kumokontrol sa mga modelo at orchestration nito.

| Uri | Ano ito | Sino ang nagpapatakbo nito | Itayo gamit ang |
| --- | --- | --- | --- |
| Declarative agent | Nagdaragdag ng iyong mga tagubilin, kaalaman, at aksyon sa orchestrator at mga modelo ng Copilot. Namamana ang seguridad ng Microsoft 365, pagsunod, at mga kinakailangan sa Responsible AI. | Microsoft ang nagpapatakbo ng engine sa Microsoft 365. Walang karagdagang hosting ng agent. | Agent Builder o Copilot Studio; Work IQ Dev Tools ang kasalukuyang rekomendasyon para sa sinusuportahang pro-code na mga senaryo. |
| Custom engine agent | Pinapayagan kang pumili ng mga modelo, orchestration, kaalaman, at kasanayan para sa komplikado, autonomous, o agent-to-agent na mga senaryo. | Ang iyong napiling engine ang nagpapatakbo sa labas ng built-in na orchestration ng Copilot. Ang mga custom na solusyon ay nangangailangan ng hosting sa labas ng Microsoft 365; nagbibigay ang Copilot Studio ng managed na opsyon. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Huwag pumili base lamang sa app kung saan lumilitaw ang agent. Ang karanasan sa Teams o Outlook ay hindi awtomatikong nangangahulugang isang declarative agent. Kung kailangan mo ang sarili mong mga modelo at orchestration sa likod ng karanasang iyon, isaalang-alang ang isang custom engine agent sa halip. Sa isang custom engine, ikaw rin ang responsable sa pagtitiyak na ang iyong solusyon ay nakakatugon sa mga kinakailangan sa seguridad, pagsunod, at Responsible AI.

### Microsoft Foundry Agent Service

Sa Azure, nag-aalok ang Foundry Agent Service ng kahalintulad na pagpipilian sa pagitan ng configuration at code. Piliin ang prompt agent kapag ang mga tagubilin, modelo, at mga tool ang naglalarawan kung ano ang kailangan mo. Piliin ang hosted agent kapag ang iyong aplikasyon ang kailangang magbigay ng framework at orchestration.

| Uri | Ano ito | Sino ang nagpapatakbo nito | Piliin ito kung |
| --- | --- | --- | --- |
| Prompt agent | Isang versioned na configuration ng modelo, mga tagubilin, at mga kasangkapan, tinatawag sa pamamagitan ng Responses API. | Pinapatakbo ng Foundry ang orchestration at runtime. | Gusto mo ng pinakamabilis na paraan nang hindi nagdedeploy ng orchestration code. |
| Voice-based prompt agent | Isang real-time voice agent na konektado sa pamamagitan ng Voice Live. | Pinangangasiwaan ng Foundry ang voice orchestration. | Kailangan mo ng mga spoken interactions nang hindi nagho-host ng voice orchestration. |
| Hosted agent | Ang iyong code at framework, tulad ng Microsoft Agent Framework o LangGraph, na tumatakbo sa isang container. | Ikaw ang nagmamay-ari ng logic ng agent; nagbibigay ang Foundry ng endpoint, identity, scaling, at observability. | Kailangan mo ng sarili mong framework, estado, middleware, o multi-agent orchestration. Ito ang deployment path para sa code ng Agent Framework ng kurso. |

Ang pagtawag sa Foundry ay hindi nangangailangan ng naka-save na agent. Tawagan ang Responses API nang direkta kung ang iyong aplikasyon ang nagbibigay ng modelo, mga tagubilin, at mga tool sa bawat request. Panatilihing hiwalay ang opsyong ito mula sa naka-save na prompt agent: ang kahulugan ng agent ay nasa iyong aplikasyon sa halip na sa isang versioned Foundry agent resource.

> [!NOTE]
> Ang Foundry declarative workflows (preview) ay na-retire noong 1 December 2026. Gamitin ang code-based orchestration gamit ang Microsoft Agent Framework sa halip. Ang pagretiro na ito ay hindi nakaapekto sa code-based orchestration sa hosted agents. Tingnan ang [workflow migration guidance](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — isang runtime, hindi bagong uri ng agent

Ang harness ay ang engine sa paligid ng modelo na nagpapatakbo ng agent loop. Ang **Microsoft Copilot harness (preview)** ang nagpapasya ng susunod na hakbang sa runtime, tumatawag ng mga tool, nag-aapply ng mga kasanayan, nagtratrabaho sa mga file sa isang sandbox, at nagtatalaga ng mga gawain sa mga subagent. Pinapatakbo ng Microsoft ang loop at sandbox; ikaw ang nagbibigay ng kaalaman, kasanayan, at mga tool.

**Sa Foundry (public preview)**, inanunsyo noong 28 October 2026, ang harness ay isang opsyonal na runtime para sa mga prompt agent. Nananatiling prompt agent ang iyong resource, at tinatawag mo pa rin ito sa pamamagitan ng Responses API. Ang pagpili ng runtime na ito ay hindi nagiging hosted agent ang iyong agent.

Nagdaragdag ito ng built-in na file-system, shell, web-fetch, at subagent tools, katabi ng mga sinusuportahang MCP tools at reusable skills na naka-package bilang mga folder gamit ang `SKILL.md`. Ang bawat pag-uusap ay nakakakuha ng hiwalay na sandboxed workspace. Ikonekta ang ideyang ito sa [context engineering sa Lesson 12](../12-context-engineering/README.md): nagbibigay ang mga kasanayan sa agent ng mga reusable na pamamaraan at sumusuportang konteksto para sa kanyang gawain.

**Sa Copilot Studio (preview)**, ang harness ay isang alternatibo sa standard harness. Ilarawan ang agent sa natural na wika sa halip na gumawa ng mga explicit na paksa ng pag-uusap. Pinapalitan ng mga kasanayan ang prompt tools, pinapalitan ng hooks ang mga paksa, at built-in ang code interpreter. Ang Memory (preview) ay nagdaragdag ng konteksto mula sa mga naunang interaksyon; tingnan ang [Lesson 13](../13-agent-memory/README.md) para sa mga batayang konsepto ng memorya. Ang paggawa, pagsubok, pagsusuri, at paggamit ng mga agent na ito ay maaaring kumain ng Copilot Credits sa pamamagitan ng usage-based billing.

Suriin ang mga hangganan ng preview bago piliin ito. Sa Foundry, piliin lang ang harness kapag nililikha ang agent; hindi mo pwedeng palitan ang umiiral na agent, at hindi sinusuportahan ang bring-your-own-model. Sa Copilot Studio, pumipili ka rin sa paglikha, ngunit sinusuportahan ng kasalukuyang dokumentasyon ang paglikha ng harness-powered na agent mula sa standard harness na agent; hindi sinusuportahan ang pagbalik. Huwag ipagpalagay na magkapareho ang mga opsyon sa migrasyon ng dalawang platform. Hindi inirerekomenda ng Microsoft ang Foundry harness preview para sa mga production workload.

### Alin ang dapat kong piliin?

> Q: Ang aking agent ay nasa Teams o Outlook, at gusto kong Microsoft ang magpatakbo ng lahat.
>
> A: Pumili ng declarative agent gamit ang engine ng Microsoft 365 Copilot.

> Q: Gusto ko ng pinakamabilis na pinamamahalaang agent sa Azure.
>
> A: Magsimula sa Foundry prompt agent.

> Q: Ang aking prompt agent ay kailangan ng multi-step na trabaho sa file, tool, at kasanayan, at ayos lang ang preview.
>
> A: Isaalang-alang ang prompt agent na may Microsoft Copilot harness (preview).

> Q: Kailangan ko ng sarili kong framework, estado, middleware, o multi-agent orchestration.
>
> A: Pumili ng Foundry hosted agent.

> Q: Kailangan ko ng sarili kong mga modelo at orchestration, pero nakakatagpo ang mga gumagamit ng agent sa Microsoft 365 Copilot.
>
> A: Pumili ng custom engine agent.

Panuntunan: **Gusto mo bang patakbuhin ng Microsoft ang utak? Declarative o prompt agent. Kailangan mong kontrolin ang utak? Custom engine o hosted agent.** Dito, ang "utak" ay nangangahulugang orchestration, hindi lang pagpili ng modelo.

### Knowledge check

**1. Ang Microsoft Copilot harness ba ay bagong uri ng agent?**

<details>
<summary>Sagot</summary>

Hindi. Isang runtime choice ito; nananatiling prompt agent ang Foundry prompt agent.
</details>

**2. Alin sa mga uri ng Foundry agent ang nagde-deploy ng Microsoft Agent Framework code?**

<details>
<summary>Sagot</summary>

Isang hosted agent.
</details>

**3. Alin sa mga uri ng Microsoft 365 agent ang gumagamit ng sariling orchestrator ng Copilot?**

<details>
<summary>Sagot</summary>

Isang declarative agent.
</details>

## Maaari ko bang direktang isama ang aking mga kasangkapan sa Azure ecosystem, o kailangan ko ba ng hiwalay na solusyon?

Ang sagot ay oo, maaari mong direktang isama ang iyong mga kasalukuyang kasangkapan sa Azure ecosystem lalo na sa Microsoft Foundry Agent Service dahil ito ay ginawa upang magtrabaho nang maayos sa iba pang mga Azure services. Maaari mong isama ang Bing, Azure AI Search, at Azure Functions, halimbawa. Mayroon ding malalim na integrasyon sa Microsoft Foundry.

Nakikipag-integrate din ang Microsoft Agent Framework sa mga Azure services sa pamamagitan ng `FoundryChatClient` at Azure identity, na nagpapahintulot sa iyong tumawag ng Azure services direkta mula sa iyong mga tool ng agent.

## Mga Sample na Code

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Mayroon ka bang Karagdagang Mga Tanong tungkol sa AI Agent Frameworks?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) upang makipagkita sa ibang mga nag-aaral, dumalo sa office hours, at masagot ang iyong mga tanong tungkol sa AI Agents.

## Mga Sanggunian

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pangkalahatang-ideya ng Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Paghahambing ng Microsoft 365 Copilot declarative at custom engine agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Pangkalahatang-ideya ng Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agents sa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Gamitin ang Microsoft Copilot harness sa mga prompt agent (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anunsyo ng Microsoft Copilot harness sa Foundry (28 October 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness sa Copilot Studio (preview)</a>

## Nakaraang Aralin

[Pagpapakilala sa AI Agents at Mga Use Case ng Agent](../01-intro-to-ai-agents/README.md)

## Susunod na Aralin

[Pag-unawa sa Agentic Design Patterns](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->