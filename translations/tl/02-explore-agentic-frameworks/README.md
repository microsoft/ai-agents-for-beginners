[![Paggalugad sa mga Framework ng AI Agent](../../../translated_images/tl/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(I-click ang larawan sa itaas para panoorin ang video ng araling ito)_

# Galugarin ang mga Framework ng AI Agent

Ang mga framework ng AI agent ay mga software platform na idinisenyo upang pasimplehin ang paglikha, pag-deploy, at pamamahala ng mga AI agent. Nagbibigay ang mga framework na ito sa mga developer ng mga paunang binuong bahagi, abstraction, at tool na nagpapadali sa pagbuo ng mga kumplikadong AI system.

Tinutulungan ng mga framework na ito ang mga developer na pagtuunan ng pansin ang mga natatanging bahagi ng kanilang mga application sa pamamagitan ng pagbibigay ng mga pamantayang pamamaraan sa pagharap sa mga karaniwang hamon sa pagbuo ng AI agent. Pinahuhusay ng mga ito ang scalability, accessibility, at kahusayan sa pagbuo ng mga AI system.

## Panimula 

Tatalakayin sa araling ito ang:

- Ano ang mga Framework ng AI Agent at ano ang naipapagawa ng mga ito sa mga developer?
- Paano magagamit ng mga team ang mga ito upang mabilis na gumawa ng prototype, umulit, at pahusayin ang mga kakayahan ng kanilang agent?
- Ano ang mga pagkakaiba ng mga framework at tool na ginawa ng Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> at ng <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Maaari ko bang direktang isama ang mga dati ko nang tool sa Azure ecosystem, o kailangan ko ng mga standalone na solusyon?
- Ano ang Microsoft Foundry Agent Service at paano ito nakatutulong sa akin?
- Aling mga uri ng Microsoft agent ang angkop sa mga pangangailangan mo, at paano binabago ng Microsoft Copilot harness (preview) ang runtime?

## Mga layunin sa pagkatuto

Layunin ng araling ito na tulungan kang maunawaan ang:

- Ang papel ng mga Framework ng AI Agent sa pagbuo ng AI.
- Kung paano gamitin ang mga Framework ng AI Agent sa pagbuo ng mga matatalinong agent.
- Mga pangunahing kakayahang naibibigay ng mga Framework ng AI Agent.
- Ang mga pagkakaiba ng Microsoft Agent Framework at Microsoft Foundry Agent Service.
- Kung paano pumili ng mga uri ng Microsoft agent batay sa kung sino ang namamahala sa orchestration at runtime, at kung paano makilala ang uri ng agent mula sa Microsoft Copilot harness (preview).

## Ano ang mga Framework ng AI Agent at ano ang naipagagawa ng mga ito sa mga developer?

Makakatulong ang mga tradisyonal na AI Framework na isama ang AI sa mga app mo at pahusayin ang mga ito sa mga sumusunod na paraan:

- **Pag-personalize**: Maaaring suriin ng AI ang gawi at mga kagustuhan ng user upang magbigay ng mga isinapersonal na rekomendasyon, content, at karanasan.
Halimbawa: Gumagamit ang mga streaming service tulad ng Netflix ng AI upang magmungkahi ng mga pelikula at palabas batay sa history ng panonood, na nagpapataas ng pakikipag-ugnayan at kasiyahan ng user.
- **Pag-automate at Kahusayan**: Maaaring i-automate ng AI ang mga paulit-ulit na gawain, pasimplehin ang mga workflow, at pahusayin ang kahusayan sa pagpapatakbo.
Halimbawa: Gumagamit ang mga app ng customer service ng mga chatbot na pinapagana ng AI upang sagutin ang mga karaniwang tanong, paikliin ang oras ng pagtugon, at bigyang-daan ang mga taong ahente na asikasuhin ang mas kumplikadong isyu.
- **Pinahusay na Karanasan ng User**: Mapapahusay ng AI ang pangkalahatang karanasan ng user sa pamamagitan ng pagbibigay ng mga matatalinong feature gaya ng voice recognition, natural language processing, at predictive text.
Halimbawa: Gumagamit ang mga virtual assistant gaya ng Siri at Google Assistant ng AI upang unawain at tugunan ang mga voice command, kaya mas madaling makipag-ugnayan ang mga user sa kanilang mga device.

### Maganda pakinggan ang lahat ng iyan, hindi ba? Kung gayon, bakit natin kailangan ang AI Agent Framework?

Higit pa sa mga AI framework ang mga AI Agent framework. Dinisenyo ang mga ito upang makalikha ng mga matatalinong agent na nakikipag-ugnayan sa mga user, iba pang agent, at sa kapaligiran upang makamit ang mga partikular na layunin. Maaaring kumilos nang awtonomo ang mga agent na ito, magpasya, at umangkop sa nagbabagong mga kondisyon. Tingnan natin ang ilan sa mga pangunahing kakayahang naibibigay ng mga Framework ng AI Agent:

- **Pagtutulungan at Koordinasyon ng mga Agent**: Nagbibigay-daan sa paglikha ng maraming AI agent na maaaring magtulungan, makipag-ugnayan, at magsabay-sabay upang lutasin ang mga kumplikadong gawain.
- **Pag-automate at Pamamahala ng Gawain**: Nagbibigay ng mga mekanismo para i-automate ang mga workflow na maraming hakbang, magtalaga ng mga gawain, at dynamic na pamahalaan ang mga gawain sa mga agent.
- **Pag-unawa at Pag-angkop sa Konteksto**: Binibigyan ang mga agent ng kakayahang umunawa sa konteksto, umangkop sa nagbabagong kapaligiran, at magpasya batay sa impormasyong napapanahon.

Sa madaling sabi, mas marami kang magagawa gamit ang mga agent: mas mapauunlad ang automation at makalilikha ng mas matatalinong system na nakaaangkop at natututo mula sa kapaligiran.

## Paano mabilis na gumawa ng prototype, umulit, at pahusayin ang mga kakayahan ng agent?

Mabilis magbago ang larangang ito, ngunit may ilang bagay na karaniwan sa karamihan ng mga Framework ng AI Agent na makatutulong sa mabilis na paggawa at pag-ulit ng prototype: mga modular na bahagi, mga tool sa pakikipagtulungan, at pagkatuto nang real time. Talakayin natin ang mga ito:

- **Gumamit ng mga Modular na Bahagi**: Nag-aalok ang mga AI SDK ng mga paunang binuong bahagi gaya ng mga AI at Memory connector, pagtawag ng function gamit ang natural na wika o mga code plugin, mga prompt template, at iba pa.
- **Gamitin ang mga Tool sa Pakikipagtulungan**: Magdisenyo ng mga agent na may mga partikular na tungkulin at gawain upang masubukan at mapahusay nila ang mga workflow ng pagtutulungan.
- **Matuto nang Real Time**: Magpatupad ng mga feedback loop kung saan natututo ang mga agent mula sa mga pakikipag-ugnayan at dynamic na inaangkop ang kanilang gawi.

### Gumamit ng mga Modular na Bahagi

Nag-aalok ang mga SDK gaya ng Microsoft Agent Framework ng mga paunang binuong bahagi gaya ng mga AI connector, depinisyon ng tool, at pamamahala ng agent.

**Paano magagamit ng mga team ang mga ito**: Mabilis na mapagsasama-sama ng mga team ang mga bahaging ito upang makalikha ng gumaganang prototype nang hindi nagsisimula sa wala, kaya mabilis silang makapagsubok at makapag-ulit.

**Paano ito gumagana sa aktuwal**: Maaari kang gumamit ng paunang binuong parser upang kumuha ng impormasyon mula sa input ng user, module ng memory upang mag-imbak at kumuha ng data, at prompt generator upang makipag-ugnayan sa mga user—nang hindi kailangang buuin ang mga bahaging ito mula sa simula.

**Halimbawang code**. Tingnan natin ang isang halimbawa kung paano mo magagamit ang Microsoft Agent Framework kasama ng `FoundryChatClient` upang sumagot ang modelo sa input ng user sa pamamagitan ng pagtawag ng tool:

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

Makikita sa halimbawang ito kung paano mo magagamit ang paunang binuong parser upang kumuha ng mahahalagang impormasyon mula sa input ng user, gaya ng pinagmulan, destinasyon, at petsa sa kahilingan sa pag-book ng flight. Nagbibigay-daan ang modular na paraang ito na pagtuunan mo ng pansin ang lohika sa mas mataas na antas.

### Gamitin ang mga Tool sa Pakikipagtulungan

Pinapadali ng mga framework gaya ng Microsoft Agent Framework ang paglikha ng maraming agent na maaaring magtulungan.

**Paano magagamit ng mga team ang mga ito**: Maaaring magdisenyo ang mga team ng mga agent na may mga partikular na tungkulin at gawain upang masubukan at mapahusay nila ang mga workflow ng pagtutulungan at mapahusay ang pangkalahatang kahusayan ng system.

**Paano ito gumagana sa aktuwal**: Maaari kang bumuo ng pangkat ng mga agent kung saan may espesyalisadong tungkulin ang bawat agent, gaya ng pagkuha ng data, pagsusuri, o pagpapasya. Maaaring makipag-ugnayan at magbahagi ng impormasyon ang mga agent na ito upang makamit ang iisang layunin, gaya ng pagsagot sa tanong ng user o pagkumpleto ng gawain.

**Halimbawang code (Microsoft Agent Framework)**:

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

Ipinapakita ng naunang code kung paano ka makagagawa ng gawaing nangangailangan ng pagtutulungan ng maraming agent sa pagsusuri ng data. Gumaganap ng partikular na tungkulin ang bawat agent, at isinasagawa ang gawain sa pamamagitan ng pagsasaayos ng kanilang pagtutulungan upang makamit ang ninanais na resulta. Sa paglikha ng mga agent na may espesyalisadong tungkulin, mapahuhusay mo ang kahusayan at performance sa pagsasagawa ng gawain.

### Matuto nang Real Time

Nagbibigay ang mga advanced na framework ng mga kakayahan sa pag-unawa at pag-angkop sa konteksto nang real time.

**Paano magagamit ng mga team ang mga ito**: Maaaring magpatupad ang mga team ng mga feedback loop kung saan natututo ang mga agent mula sa mga pakikipag-ugnayan at dynamic na inaangkop ang kanilang gawi, na nagdudulot ng tuloy-tuloy na pagpapahusay at pagpapaunlad ng mga kakayahan.

**Paano ito gumagana sa aktuwal**: Maaaring suriin ng mga agent ang feedback ng user, data ng kapaligiran, at mga resulta ng gawain upang i-update ang kanilang knowledge base, isaayos ang mga algorithm sa pagpapasya, at pahusayin ang performance sa paglipas ng panahon. Dahil sa paulit-ulit na prosesong ito ng pagkatuto, nakaaangkop ang mga agent sa nagbabagong kondisyon at kagustuhan ng user, kaya napahuhusay ang pangkalahatang bisa ng system.

## Ano ang mga pagkakaiba ng Microsoft Agent Framework at Microsoft Foundry Agent Service?

Maraming paraan upang paghambingin ang mga paraang ito, ngunit tingnan natin ang ilang pangunahing pagkakaiba sa disenyo, mga kakayahan, at mga nilalayong gamit ng mga ito:

## Microsoft Agent Framework (MAF)

Nagbibigay ang Microsoft Agent Framework ng mga SDK para bumuo ng mga agent at workflow na may maraming agent. `FoundryChatClient` ikinokonekta ang iyong application sa isang model deployment sa isang Foundry project; hindi ito lumilikha o nagpa-publish ng agent na pinamamahalaan ng Foundry. Tumatakbo ang code at mga tool sa prosesong tumawag dito, at nagbibigay ang Azure identity ng access nang walang key.

**Mga Gamit**: Pagbuo ng mga AI agent na handa para sa production na gumagamit ng mga tool at workflow na maraming hakbang, at nakapagsasama sa mga enterprise system.

Narito ang ilang mahahalagang pangunahing konsepto ng Microsoft Agent Framework:

- **Mga Agent**. `FoundryChatClient` ang model client. Ang pagtawag sa `provider.as_agent()` ay lumilikha ng agent ng Agent Framework sa iyong application, na naka-configure gamit ang pangalan, mga tagubilin, at mga tool. Magagawa ng agent na:
  - **Iproseso ang mga mensahe ng user** at gumawa ng mga tugon gamit ang model deployment sa iyong Foundry project.
  - **Tumawag ng mga tool** nang awtomatiko batay sa konteksto ng pag-uusap.
  - **Ipagpatuloy ang isang pag-uusap** kapag muling ginamit ng iyong application ang parehong thread.

  Narito ang isang code snippet na nagpapakita kung paano gumawa ng agent:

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

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Mga Tool**. Sinusuportahan ng framework ang pagtukoy ng mga tool bilang mga Python function na maaaring awtomatikong tawagin ng agent. Nirerehistro ang mga tool kapag nililikha ang agent:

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

- **Koordinasyon ng Maraming Agent**. Maaari kang gumawa ng maraming agent na may magkakaibang espesyalisasyon at isaayos ang kanilang gawain:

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

- **Integrasyon ng Azure Identity**. Gumagamit ang framework ng `AzureCliCredential` (o `DefaultAzureCredential`) para sa secure na pagpapatunay nang walang key, kaya hindi na kailangang direktang pamahalaan ang mga API key.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (dating Azure AI Agent Service) ay isang pinamamahalaang platform para bumuo, mag-deploy, at magpalawak ng mga agent. Sinusuportahan nito ang mga prompt agent, prompt agent na gumagamit ng boses, at mga naka-host na agent, kasama ang mga sinusuportahang modelo at tool mula sa Microsoft Foundry.

Nagbibigay ang Foundry ng identity, scalability, at observability. Tinutukoy ng pipiliin mong uri ng agent kung Foundry ang mamamahala sa orchestration o kung sarili mong agent code ang tatakbo.

Pinatatakbo ng pangunahing Python notebook ang agent sa iyong kernel at nagpapadala ng mga kahilingan sa Responses API ng project. Para patakbuhin naman ang agent sa Foundry, gumawa ng pinamamahalaang prompt agent o i-deploy ang code ng iyong framework bilang naka-host na agent.

### Gumawa ng pinamamahalaang prompt agent

Hindi tulad ng `provider.as_agent()`, `project.agents.create_version()` nagse-save ito ng may-bersyong depinisyon sa iyong project. Ginagamit ng halimbawang ito ang configuration mula sa [Pagse-set up ng Kurso](../00-course-setup/README.md). Nagtatanong ito sa isang menu assistant ng dalawang tanong sa iisang pag-uusap, pagkatapos ay inaalis ang pag-uusap at ang bersyong ginawa nito.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Gumawa ng prompt agent gamit ang Microsoft Copilot harness (preview)

Opsyonal na runtime ang harness para sa isang **bagong prompt agent**, hindi ito isa pang uri ng agent. Patakbuhin ang [halimbawang paggawa at pagtawag sa harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) mula sa root ng repository matapos kumpletuhin ang [Pagse-set up ng Kurso](../00-course-setup/README.md). Ginagamit nito ang project endpoint at model deployment sa `.env`, gumagawa ng prompt agent na may natatanging pangalan, tinatawag ito sa pamamagitan ng Responses client na partikular sa agent, at pagkatapos ay tinatanggal ang pag-uusap at agent.

Inaatasan ng halimbawa ang harness na gumawa at magbasa ng kathang-isip na itinerary sa nakabukod nitong workspace. Pinagana bilang default ang mga built-in na tool ng workspace, ngunit nakadepende sa rehiyon ng project at patakaran ng serbisyo kung anong mga modelo at tool ang magagamit. Kailangan ng project ang **Foundry User**, at dapat suportahan ng modelo ang reasoning at pagtawag ng tool sa rehiyong sumusuporta sa harness. Maaaring magbago ang mga feature na preview, at hindi inirerekomenda ng Microsoft ang Foundry harness preview para sa production. Nangangailangan ang harness ng tahasang conversation at endpoint na partikular sa agent; huwag itong palitan ng Responses endpoint sa antas ng project o ng `previous_response_id`.

### Mag-deploy ng naka-host na agent

Pinatatakbo ng naka-host na agent ang code ng iyong framework sa Foundry. Hindi tulad ng halimbawa ng prompt agent sa itaas, isinasama at dine-deploy sa paraang ito ang code ng application at kailangan nito ang **Foundry Project Manager** na role, isang katugmang project/model, at mga kinakailangan para sa naka-host na agent gaya ng Application Insights. Sundin ang [mabilisang pagsisimula para sa naka-host na agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) at ang [halimbawa ng Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) para sa napapanahong end-to-end na workflow sa paggawa, pag-deploy, pagtawag, at paglilinis.

Ipinapakita ng umiiral na [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) kung paano maihahatid ng code ng framework ang Responses protocol nang lokal; hindi ito, sa ganang sarili nito, isang deployment sa Foundry. Tingnan ang [Lesson 16](../16-deploying-scalable-agents/README.md) para sa mga pattern sa pag-deploy sa production.

### Mga pangunahing konsepto

- **Bersyon ng agent**: ang modelo, mga tagubilin, at tool na nakaimbak sa Foundry. Kapag tinukoy ang agent ayon sa pangalan, ginagamit ng serbisyo ang depinisyong iyon sa bawat turn.
- **Pag-uusap**: ang history na nasa serbisyo at pinagsasaluhan ng dalawang tawag. Kapag muling ginamit ang ID nito, mauunawaan ng menu assistant kung ano ang tinutukoy ng “ito.”
- **Tugon**: ang resulta ng isang turn, na maaaring maglaman ng text at mga tawag sa tool. Basahin ang `output_text` para sa sagot na text.

Tingnan ang [mabilisang pagsisimula para sa Microsoft Foundry prompt agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) para sa siklo ng serbisyo at mga halimbawa sa iba pang wika.

**Mga Gamit**: Dinisenyo ang Microsoft Foundry Agent Service para sa mga enterprise application na nangangailangan ng secure, scalable, at flexible na pag-deploy ng AI agent.

## Ano ang pagkakaiba ng mga paraang ito?
 
Mukhang may pagkakapareho ang mga ito, ngunit may ilang pangunahing pagkakaiba sa disenyo, mga kakayahan, at mga nilalayong gamit ng mga ito:
 
- **Microsoft Agent Framework (MAF)**: Isa itong SDK na handa para sa production sa pagbuo ng mga AI agent. Nagbibigay ito ng pinasimpleng API para gumawa ng mga agent na may pagtawag ng tool, pamamahala ng pag-uusap, at integrasyon ng Azure identity.
- **Microsoft Foundry Agent Service**: Isa itong platform at serbisyo ng deployment para sa mga agent sa Microsoft Foundry. Nag-aalok ito ng built-in na koneksiyon sa mga serbisyo gaya ng Azure OpenAI, Azure AI Search, Bing Search, at pagpapatupad ng code.
 
Hindi pa rin makapagpasya kung alin ang pipiliin?

### Mga Gamit
 
Tingnan natin kung matutulungan ka namin sa pamamagitan ng pagtalakay sa ilang karaniwang gamit:
 
> T: Bumubuo ako ng mga AI agent application para sa production at gusto kong makapagsimula agad
>

>S: Napakagandang piliin ang Microsoft Agent Framework. Nagbibigay ito ng simple at Pythonic na API sa pamamagitan ng `FoundryChatClient` na nagbibigay-daan sa iyong tumukoy ng mga agent na may mga tool at tagubilin gamit lamang ang ilang linya ng code.

>T: Kailangan ko ng deployment na pang-enterprise na may mga integrasyon sa Azure gaya ng Search at pagpapatupad ng code
>
> A: Pinakaangkop ang Microsoft Foundry Agent Service. Isa itong serbisyo sa platform na may mga built-in na kakayahan para sa maraming modelo, Azure AI Search, Bing Search at Azure Functions. Pinapadali nitong buuin ang iyong mga agent sa Foundry Portal at i-deploy ang mga ito nang maramihan.
 
> T: Nalilito pa rin ako, bigyan mo na lang ako ng isang opsyon
>
> A: Magsimula sa Microsoft Agent Framework para buuin ang iyong mga agent, at pagkatapos ay gamitin ang Microsoft Foundry Agent Service kapag kailangan mo silang i-deploy at palakihin sa produksyon. Hinahayaan ka ng paraang ito na mabilis na ulitin at pagbutihin ang lohika ng iyong agent, habang may malinaw kang landas patungo sa enterprise deployment.
 
Ibuod natin sa talahanayan ang mahahalagang pagkakaiba:

| Framework | Pokus | Mga Pangunahing Konsepto | Mga Gamit |
| --- | --- | --- | --- |
| Microsoft Agent Framework | Pinadaling agent SDK na may pagtawag sa mga tool | Mga agent, tool, Azure Identity | Pagbuo ng mga AI agent, paggamit ng tool, mga workflow na maraming hakbang |
| Microsoft Foundry Agent Service | Mga nababagong modelo, seguridad ng enterprise, pagbuo ng code, pagtawag sa mga tool | Modularity, kolaborasyon, orkestrasyon ng proseso | Ligtas, nasusukat, at nababagong deployment ng AI agent |

## Mga uri ng Microsoft agent sa isang sulyap

Ikinakategorya ng Microsoft ang mga agent ayon sa platform, kaya maaaring tumukoy ang iisang salita sa magkakaibang pagpipilian. Magsimula sa isang tanong: **sino ang namamahala sa orkestrasyon at runtime — ang Microsoft o ikaw?** Ang orkestrasyon ay ang pagpapasya kung ano ang susunod na mangyayari: tumawag ng modelo, gumamit ng tool, o magtalaga ng gawain. Ang runtime naman ang kapaligirang nagsasagawa sa mga hakbang na iyon.

Ihiwalay ang tanong na iyan sa mga uri ng agent na nakabatay sa asal sa Lesson 01. Maaaring gumamit ng ilang magkakaibang platform ng Microsoft ang isang travel assistant na nakatuon sa layunin. Dito, pinipili mo kung paano ito bubuuin at patatakbuhin, hindi binabago ang layunin nito. Magpasya muna kung gaano kalaking bahagi ng pagpapatakbo ng agent ang kailangan mong kontrolin, saka paghambingin ang mga opsyon sa platform.

### Microsoft 365 Copilot

Kung gumagamit ang iyong mga user ng Microsoft 365 Copilot, pumili kung gagamitin ang sariling engine ng Copilot o ikokonekta ang isang agent na may sarili nitong engine. Sa parehong paraan, maaaring mailagay ang agent kung saan nagtatrabaho ang mga tao; ang mahalagang pagkakaiba ay kung sino ang kumokontrol sa mga modelo at orkestrasyon nito.

| Uri | Ano ito | Sino ang nagpapatakbo nito | Gamitin sa pagbuo ang |
| --- | --- | --- | --- |
| Declarative agent | Idinaragdag nito sa orchestrator at mga modelo ng Copilot ang iyong mga tagubilin, kaalaman, at aksyon. Minamana nito ang mga kinakailangan sa seguridad, pagsunod, at Responsible AI ng Microsoft 365. | Pinapatakbo ng Microsoft ang engine sa Microsoft 365. Hindi kailangan ng dagdag na pagho-host ng agent. | Agent Builder o Copilot Studio; kasalukuyang rekomendasyon ang Work IQ Dev Tools para sa mga sinusuportahang pro-code na sitwasyon. |
| Custom engine agent | Hinahayaan ka nitong pumili ng mga modelo, orkestrasyon, kaalaman, at kasanayan para sa mga sitwasyong masalimuot, awtonomo, o agent-sa-agent. | Tumatakbo ang pinili mong engine sa labas ng built-in na orkestrasyon ng Copilot. Kailangang i-host sa labas ng Microsoft 365 ang mga custom na solusyon; may pinamamahalaang opsyon ang Copilot Studio. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Huwag pumili batay lamang sa app kung saan lumalabas ang agent. Hindi awtomatikong nangangahulugan na declarative agent ito dahil ginagamit ito sa Teams o Outlook. Kung kailangan mo ng sarili mong mga modelo at orkestrasyon sa likod ng karanasang iyon, isaalang-alang na lang ang custom engine agent. Kapag custom engine ang ginamit mo, responsibilidad mo ring tiyaking natutugunan ng iyong solusyon ang mga kinakailangan nito sa seguridad, pagsunod, at Responsible AI.

### Microsoft Foundry Agent Service

Sa Azure, nag-aalok ang Foundry Agent Service ng katulad na pagpipilian sa pagitan ng configuration at code. Pumili ng prompt agent kapag natutugunan ng mga tagubilin, modelo, at tool ang kailangan mo. Pumili ng hosted agent kapag kailangang magbigay ng iyong application ng framework at orkestrasyon.

| Uri | Ano ito | Sino ang nagpapatakbo nito | Piliin ito kapag |
| --- | --- | --- | --- |
| Prompt agent | Isang naka-bersyong configuration ng modelo, mga tagubilin, at tool, na tinatawag sa pamamagitan ng Responses API. | Pinapatakbo ng Foundry ang orkestrasyon at runtime. | Gusto mo ng pinakamabilis na paraan nang hindi nagde-deploy ng code para sa orkestrasyon. |
| Prompt agent na may Microsoft Copilot harness (preview) | Pareho pa ring uri ng prompt agent, na may opsyonal na pinamamahalaang harness runtime. | Pinapatakbo ng Foundry ang harness at ang hiwalay na workspace nito. | Kailangan mo ng sinusuportahang gawaing may maraming hakbang gamit ang mga file, tool, o kasanayan, at katanggap-tanggap sa iyo ang mga limitasyon ng preview. |
| Prompt agent na gumagamit ng boses | Isang real-time na voice agent na nakakonekta sa pamamagitan ng Voice Live. | Pinamamahalaan ng Foundry ang orkestrasyon ng boses. | Kailangan mo ng mga pakikipag-ugnayang pasalita nang hindi nagho-host ng orkestrasyon ng boses. |
| Hosted agent | Ang iyong code at framework, gaya ng Microsoft Agent Framework o LangGraph, na tumatakbo sa isang container. | Ikaw ang may-ari ng lohika ng agent; ibinibigay naman ng Foundry ang endpoint, identity, scaling, at observability. | Kailangan mo ng sarili mong framework, state, middleware, o orkestrasyon ng maraming agent. Ito ang deployment path para sa code ng Agent Framework sa kursong ito. |

Hindi kailangang may naka-save na agent para tumawag sa Foundry. Direktang tawagan ang Responses API kung ibinibigay ng iyong application ang modelo, mga tagubilin, at tool sa bawat kahilingan. Ihiwalay ang opsyong ito sa naka-save na prompt agent: nasa iyong application ang depinisyon ng agent, hindi sa isang naka-bersyong resource ng Foundry agent.

> [!NOTE]
> Mga declarative workflow ng Foundry (preview) itinigil noong 1 Disyembre 2026. Sa halip, gumamit ng orkestrasyong nakabatay sa code gamit ang Microsoft Agent Framework. Hindi naaapektuhan ng paghinto nito ang orkestrasyong nakabatay sa code sa mga hosted agent. Tingnan ang [gabay sa paglilipat ng workflow](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — runtime ito, hindi bagong uri ng agent

Ang harness ay ang engine sa paligid ng modelo na nagpapatakbo sa paulit-ulit na proseso ng agent. Ang **Microsoft Copilot harness (preview)** ang nagpapasya sa susunod na hakbang habang tumatakbo, tumatawag ng mga tool, naglalapat ng mga kasanayan, gumagawa ng mga file sa isang sandbox, at nagtatalaga ng mga gawain sa mga subagent. Pinapatakbo ng Microsoft ang prosesong iyon at ang sandbox; ikaw naman ang nagbibigay ng kaalaman, kasanayan, at tool.

**Sa Foundry (public preview)**, na inanunsyo noong 28 Oktubre 2026, opsyonal na runtime ang harness para sa mga prompt agent. Prompt agent pa rin ang iyong resource, at tinatawag mo pa rin ito sa pamamagitan ng Responses API. Hindi ginagawang hosted agent ng pagpili sa runtime na ito ang iyong agent.

Nagdaragdag ito ng mga built-in na tool para sa file system, shell, pagkuha mula sa web, at subagent, kasama ng mga sinusuportahang MCP tool at muling magagamit na kasanayang naka-package bilang mga folder na may `SKILL.md`. Hiwalay na sandboxed workspace ang nakukuha ng bawat pag-uusap. Iugnay ang ideyang ito sa [context engineering sa Lesson 12](../12-context-engineering/README.md): nagbibigay ang mga kasanayan sa agent ng mga pamamaraang magagamit muli at ng karagdagang kontekstong kailangan nito sa gawain.

**Sa Copilot Studio (preview)**, alternatibo ang harness sa karaniwang harness. Ilarawan ang agent sa natural na wika sa halip na magsulat ng tahasang mga paksa ng pag-uusap. Pinapalitan ng mga kasanayan ang mga prompt tool, pinapalitan ng mga hook ang mga paksa, at built-in ang code interpreter. Ang memory (preview) ay nagdaragdag ng konteksto mula sa mga nakaraang pakikipag-ugnayan; tingnan ang [Lesson 13](../13-agent-memory/README.md) para sa mga batayang konsepto ng memory. Maaaring gumamit ng Copilot Credits ang pagbuo, pagsubok, pagsusuri, at paggamit sa mga agent na ito sa pamamagitan ng pagsingil batay sa paggamit.

Suriin ang mga limitasyon ng preview bago ito piliin. Sa Foundry, piliin lamang ang harness habang gumagawa ng agent; hindi mo ito mapapalitan sa isang kasalukuyang agent, at hindi sinusuportahan ang sarili mong modelo. Sa Copilot Studio, pipiliin mo rin ito sa oras ng paglikha, pero sinusuportahan ng kasalukuyang dokumentasyon ang paggawa ng agent na pinapagana ng harness mula sa agent na gumagamit ng karaniwang harness; hindi sinusuportahan ang paglipat pabalik. Huwag ipagpalagay na magkapareho ang mga opsyon sa paglilipat ng dalawang platform. Hindi inirerekomenda ng Microsoft ang preview ng Foundry harness para sa mga production workload.

### Alin ang dapat kong piliin?

> T: Nasa Teams o Outlook ang agent ko, at gusto kong Microsoft ang magpatakbo sa lahat.
>
> A: Pumili ng declarative agent na gumagamit sa engine ng Microsoft 365 Copilot.

> T: Gusto ko ng pinakamabilis na agent sa Azure na may pamamahala.
>
> A: Magsimula sa Foundry prompt agent.

> T: Kailangan ng prompt agent ko ng gawaing may maraming hakbang gamit ang mga file, tool, at kasanayan, at ayos lang sa akin ang preview.
>
> A: Isaalang-alang ang prompt agent na may Microsoft Copilot harness (preview).

> T: Kailangan ko ng sarili kong framework, state, middleware, o orkestrasyon ng maraming agent.
>
> A: Pumili ng Foundry hosted agent.

> T: Kailangan ko ng sarili kong mga modelo at orkestrasyon, pero ginagamit ng mga user ang agent sa Microsoft 365 Copilot.
>
> A: Pumili ng custom engine agent.

Pangkalahatang tuntunin: **Gusto mo bang Microsoft ang magpatakbo sa utak ng agent? Declarative o prompt agent. Kailangan mo bang ikaw ang mamahala rito? Custom engine o hosted agent.** Dito, tumutukoy ang “utak” sa orkestrasyon, hindi lamang sa pagpili ng modelo.

### Pagsusuri ng kaalaman

**1. Bagong uri ba ng agent ang Microsoft Copilot harness?**

<details>
<summary>Sagot</summary>

Hindi. Pagpili ito ng runtime; prompt agent pa rin ang isang Foundry prompt agent.
</details>

**2. Aling uri ng Foundry agent ang nagde-deploy ng code ng Microsoft Agent Framework?**

<details>
<summary>Sagot</summary>

Isang hosted agent.
</details>

**3. Aling uri ng Microsoft 365 agent ang gumagamit sa sariling orchestrator ng Copilot?**

<details>
<summary>Sagot</summary>

Isang declarative agent.
</details>

## Maaari ko bang direktang isama ang mga kasalukuyang tool sa ecosystem ng Azure, o kailangan ko ng mga standalone na solusyon?

Oo, maaari mong direktang isama ang mga kasalukuyang tool sa ecosystem ng Azure, lalo na sa Microsoft Foundry Agent Service dahil ginawa ito para gumana nang maayos kasama ng iba pang serbisyo ng Azure. Halimbawa, maaari mong isama ang Bing, Azure AI Search, at Azure Functions. Malalim din ang integrasyon nito sa Microsoft Foundry.

Nakikipag-integrate rin ang Microsoft Agent Framework sa mga serbisyo ng Azure sa pamamagitan ng `FoundryChatClient` at Azure identity, kaya maaari kang direktang tumawag sa mga serbisyo ng Azure mula sa mga tool ng iyong agent.

## Mga Halimbawang Code

Para sa Foundry notebook, kumpletuhin ang [pag-setup ng kurso at mga pagsusuri sa pag-sign in](../00-course-setup/README.md#verify-your-setup). Direktang tumatawag ng modelo ang hiwalay na Azure OpenAI notebook; hindi nito sinusuri ang access sa iyong Foundry project kahit matagumpay itong tumakbo.

- Ehersisyo sa portal: [Gumawa ng agent sa Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Gumawa at tumawag ng Foundry prompt agent gamit ang Copilot harness (preview)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Mag-deploy ng hosted Agent Framework agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## May iba ka pa bang tanong tungkol sa mga AI Agent Framework?

Sumali sa [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) para makakilala ng iba pang nag-aaral, dumalo sa oras ng konsultasyon, at masagot ang mga tanong mo tungkol sa AI Agents.

## Mga Sanggunian

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pangkalahatang-ideya ng Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Paghahambing ng mga declarative agent at custom engine agent ng Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Pangkalahatang-ideya ng Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Mga prompt agent sa Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Mag-deploy ng hosted agent</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Halimbawa ng hosted agent sa Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Gamitin ang Microsoft Copilot harness kasama ng mga prompt agent (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Anunsyo tungkol sa Microsoft Copilot harness sa Foundry (28 Oktubre 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness sa Copilot Studio (preview)</a>

## Nakaraang Aralin

[Panimula sa mga AI Agent at mga Gamit ng mga Agent](../01-intro-to-ai-agents/README.md)

## Susunod na Aralin

[Pag-unawa sa mga Pattern ng Disenyong Agentic](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->