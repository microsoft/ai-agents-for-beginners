# Microsoft Agent Frameworki uurimine

![Agent Framework](../../../translated_images/et/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Microsoft Agent Frameworki mõistmine: põhifunktsioonid ja väärtus  
- Microsoft Agent Frameworki põhikontseptsioonide uurimine
- MAF-i täiustatud mustrid: töövood, vahevara ja mälu

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- Luua Microsoft Agent Frameworki abil tootmiskõlblikke tehisintellekti agente
- Rakendada Microsoft Agent Frameworki põhifunktsioone oma agendipõhistes kasutusjuhtudes
- Kasutada täiustatud mustreid, sealhulgas töövooge, vahevara ja jälgitavust

## Koodinäited 

[Microsoft Agent Frameworki (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) koodinäited leiate sellest repositooriumist failidest `xx-python-agent-framework` ja `xx-dotnet-agent-framework`.

## Microsoft Agent Frameworki mõistmine

![Framework Intro](../../../translated_images/et/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) on Microsofti ühtne raamistik tehisintellekti agentide loomiseks. See pakub paindlikkust, et tulla toime paljude erinevate agendipõhiste kasutusjuhtudega nii tootmis- kui ka teaduskeskkondades, sealhulgas:

- **Järjestikune agentide orkestreerimine** olukordades, kus on vaja sammhaaval toimivaid töövooge.
- **Paralleelne orkestreerimine** olukordades, kus agendid peavad ülesandeid täitma samal ajal.
- **Rühmavestluse orkestreerimine** olukordades, kus agendid saavad ühe ülesande kallal koostööd teha.
- **Üleandmise orkestreerimine** olukordades, kus agendid annavad ülesande üksteisele üle, kui alamülesanded on täidetud.
- **Magnetiline orkestreerimine** olukordades, kus haldusagent loob ja muudab ülesannete loendit ning koordineerib alamagentide tegevust ülesande täitmiseks.

Tehisintellekti agentide tootmiskeskkonda viimiseks sisaldab MAF ka järgmisi funktsioone:

- **Jälgitavus** OpenTelemetry abil, mis võimaldab jälgida tehisintellekti agendi kõiki tegevusi, sealhulgas tööriistade väljakutseid, orkestreerimise samme ja arutluskäike, ning jälgida jõudlust Microsoft Foundry armatuurlaudade kaudu.
- **Turvalisus**, mida tagab agentide natiivne majutamine Microsoft Foundrys; see hõlmab turbekontrolle, näiteks rollipõhist juurdepääsu, privaatsete andmete käsitlemist ja sisseehitatud sisuohutust.
- **Töökindlus**, sest agendilõime ja töövooge saab peatada, jätkata ja tõrgetest taastada, mis võimaldab pikema kestusega protsesse.
- **Juhtimine**, sest toetatud on inimese kaasamisega töövood, kus ülesanded märgitakse inimese heakskiitu vajavateks.

Microsoft Agent Framework keskendub ka koostalitlusvõimele järgmiselt:

- **Pilvest sõltumatu olemine** – agendid saavad töötada konteinerites, kohapeal ja mitmes eri pilves.
- **Teenusepakkujast sõltumatu olemine** – agente saab luua eelistatud SDK abil, sealhulgas Azure OpenAI ja OpenAI kaudu
- **Avatud standardite integreerimine** – agendid saavad teiste agentide ja tööriistade avastamiseks ning kasutamiseks kasutada protokolle, näiteks Agent-to-Agent(A2A) ja Model Context Protocol (MCP).
- **Pistikprogrammid ja konnektorid** – ühendusi saab luua andme- ja mäluteenustega, näiteks Microsoft Fabrici, SharePointi, Pinecone'i ja Qdrantiga.

Vaatame, kuidas neid funktsioone rakendatakse mõnes Microsoft Agent Frameworki põhikontseptsioonis.

Käivitage Microsoft Agent Frameworki kood kohapeal, juurutage see Microsoft Foundrys majutatud agendina või ühendage see Foundry viibaagendiga. Viibaagendi kasutamine tähendab, et Foundry käitab selle agendi orkestreerimist; majutatud agendi juurutamine tähendab, et teie kood juhib orkestreerimist, samal ajal kui Foundry haldab majutamist. Lugege teemat [Microsofti agenditüübid lühidalt 02. õppetunnis](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), et eristada raamistiku valikut käituskeskkonna ja majutusvalikutest.

## Microsoft Agent Frameworki põhikontseptsioonid

### Agendid

![Agent Framework](../../../translated_images/et/agent-components.410a06daf87b4fef.webp)

**Agentide loomine**

Agendi loomisel määratakse järeldusteenus (LLM-i pakkuja), tehisintellekti agendile järgitavate juhiste
komplekt ja talle määratud `name`.
Enne nende näidete käivitamist installige kursuse sõltuvused ja konfigureerige
oma Microsoft Foundry projekt, kasutades [kursuse häälestusjuhendit](../00-course-setup/README.md).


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

Eraldiseisva Azure OpenAI lõpp-punkti kohta leiate teavet [2. õppetunni Azure OpenAI näitest](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Kui kasutate ka OpenAI-d, määrake keskkonnas `OPENAI_API_KEY`. `OpenAIChatClient`
kasutab Responses API-t ja `OpenAIChatCompletionClient` Chat Completions API-t.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-ga ühilduva Chat Completionsi lõpp-punkti jaoks määrake selle baas-URL ja mudel.
See [MiniMaxi](https://platform.minimaxi.com/) näide nõuab ka `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A-protokolli kasutavate kaugagentide kohta leiate teavet [11. õppetunni A2A näitest](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agentide käivitamine**

Täieliku vastuse saamiseks kasutage `agent.run()`. Uuenduste vastuvõtmiseks nende saabumisel
itereerige läbi `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Igal agendikäivitusel võib olla ka valikuid parameetrite kohandamiseks, näiteks agendi kasutatav `max_tokens`, agendi poolt väljakutsutavad `tools` ja isegi agendi enda kasutatav `model`.

See on kasulik olukordades, kus kasutaja ülesande täitmiseks on vaja konkreetseid mudeleid või tööriistu.

**Tööriistad**

Tööriistu saab määratleda nii agendi määratlemisel:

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

kui ka agendi käivitamisel:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agendi seansid**

Vestluse oleku säilitamiseks voorude vahel kasutage `agent.create_session()` ja edastage
sama seanss igale käivitusele. Ilma seansita käivitus ei jaga konteksti
hilisema käivitusega.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Seejärel saate seansi hilisemaks kasutamiseks serialiseerida:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agendi vahevara**

Agendid kasutavad kasutaja ülesannete täitmiseks tööriistu ja LLM-e. Teatud olukordades soovime nende toimingute vahel tegevusi käivitada või jälgida. Agendi vahevara võimaldab meil seda teha järgmiselt:

*Funktsioonide vahevara*

See vahevara võimaldab meil käivitada toimingu agendi ja funktsiooni/tööriista vahel, mida agent välja kutsub. Näiteks võib seda kasutada funktsioonikutse logimiseks.

Allolevas koodis määrab `next`, kas välja tuleks kutsuda järgmine vahevara või tegelik funktsioon.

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

*Vestluse vahevara*

See vahevara võimaldab meil käivitada või logida toimingut agendi ja LLM-ile saadetavate päringute vahel.

See sisaldab olulist teavet, näiteks tehisintellekti teenusele saadetavat `messages`.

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

**Agendi mälu**

Nagu käsitleti `Agentic Memory` õppetunnis, on mälu oluline selleks, et agent saaks tegutseda eri kontekstides. MAF pakub mitut erinevat tüüpi mälu:

*Mälusisene salvestus*

See on mälu, mis salvestatakse seanssides rakenduse käitamise ajal.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Püsivad sõnumid*

Seda mälu kasutatakse vestlusajaloo säilitamiseks eri seansside vahel. See määratakse `chat_message_store_factory` abil:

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

*Dünaamiline mälu*

See mälu lisatakse konteksti enne agentide käivitamist. Selliseid mälestusi saab salvestada välisteenustesse, näiteks mem0-sse:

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

**Agendi jälgitavus**

Jälgitavus on usaldusväärsete ja hooldatavate agendipõhiste süsteemide loomisel oluline. MAF integreerub OpenTelemetryga, et pakkuda parema jälgitavuse tagamiseks jälitust ja mõõdikuid.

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

### Töövood

MAF pakub töövooge, mis koosnevad ülesande täitmiseks eelnevalt määratletud sammudest ning sisaldavad nende sammude osana tehisintellekti agente.

Töövood koosnevad eri komponentidest, mis võimaldavad juhtvoogu paremini hallata. Töövood võimaldavad ka **mitme agendi orkestreerimist** ja **kontrollpunktide loomist** töövoo olekute salvestamiseks.

Töövoo põhikomponendid on järgmised:

**Täiturid**

Täiturid võtavad vastu sisendsõnumeid, täidavad neile määratud ülesandeid ja väljastavad seejärel väljundsõnumi. Nii liigub töövoog suurema ülesande lõpuleviimise suunas. Täiturid võivad olla tehisintellekti agendid või kohandatud loogika.

**Servad**

Servi kasutatakse sõnumite voo määratlemiseks töövoos. Need võivad olla järgmised:

*Otseühendusega servad* – lihtsad üks-ühele ühendused täiturite vahel:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Tingimuslikud servad* – aktiveeritakse pärast teatud tingimuse täitmist. Näiteks kui hotellitoad pole saadaval, võib täitur soovitada muid valikuid.

*Switch-case-servad* – suunavad sõnumid määratletud tingimuste alusel eri täituritele. Näiteks kui reisijal on eelisjuurdepääs, käsitletakse tema ülesandeid teise töövoo kaudu.

*Hajutavad servad* – saadavad ühe sõnumi mitmele sihtmärgile.

*Koondavad servad* – koguvad eri täituritelt mitu sõnumit ja saadavad need ühele sihtmärgile.

**Sündmused**

Töövoogude paremaks jälgitavuseks pakub MAF täitmise jälgimiseks sisseehitatud sündmusi, sealhulgas:

- `WorkflowStartedEvent`  – töövoo täitmine algab
- `WorkflowOutputEvent` – töövoog väljastab tulemuse
- `WorkflowErrorEvent` – töövoos tekib tõrge
- `ExecutorInvokeEvent`  – täitur alustab töötlemist
- `ExecutorCompleteEvent`  –  täitur lõpetab töötlemise
- `RequestInfoEvent` – saadetakse päring

## MAF-i täiustatud mustrid

Ülaltoodud jaotistes käsitleti Microsoft Agent Frameworki põhikontseptsioone. Keerukamate agentide loomisel tasub kaaluda järgmisi täiustatud mustreid:

- **Vahevara kombineerimine**: ühendage mitu vahevarakäsitlejat (logimine, autentimine, päringusageduse piiramine), kasutades funktsioonide ja vestluse vahevara, et agendi käitumist täpsemalt juhtida.
- **Töövoo kontrollpunktid**: kasutage töövoo sündmusi ja serialiseerimist pikaajaliste agendiprotsesside salvestamiseks ja jätkamiseks.
- **Dünaamiline tööriistavalik**: ühendage tööriistade kirjelduste põhjal teostatav RAG MAF-i tööriistade registreerimisega, et esitada iga päringu jaoks ainult asjakohased tööriistad.
- **Mitme agendi vahel üleandmine**: kasutage töövoo servi ja tingimuslikku suunamist, et korraldada ülesannete üleandmist spetsialiseeritud agentide vahel.

## LangChaini / LangGraphi agentide majutamine Microsoft Foundrys

Microsoft Agent Framework on **raamistikega koostalitlusvõimeline** – te ei pea piirduma MAF-iga kirjutatud agentidega. Kui teil on juba **LangChaini** või **LangGraphiga** loodud agent, saate seda käitada **Microsoft Foundry majutatud agendina**, nii et Foundry haldab teie eest käituskeskkonda, seansse, skaleerimist, identiteeti ja protokolli lõpp-punkte, samal ajal kui agendi loogika jääb LangGraphi.

Selleks kasutatakse paketti `langchain_azure_ai.agents.hosting`, mis avaldab kompileeritud LangGraphi graafi samade protokollide kaudu, mida kasutavad Foundry majutatud agendid.

**1. Installige majutamise lisapakett:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Lisapakett `hosting` installib Foundry protokolliteegid: `azure-ai-agentserver-responses` (OpenAI-ga ühilduv `/responses` lõpp-punkt) ja `azure-ai-agentserver-invocations` (üldotstarbeline `/invocations` lõpp-punkt).

**2. Valige majutusprotokoll:**

| Protokoll | Hostiklass | Lõpp-punkt | Kasutage, kui |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Soovite OpenAI-ga ühilduvat vestlust, voogedastust, vastuste ajalugu ja vestluslõimede tuge – see on vestlusagentide soovitatav vaikevalik. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Vajate kohandatud JSON-struktuuri, veebihaagi tüüpi lõpp-punkti või vestlusvälist töötlust. |

Kuna **Responses API on Foundrys agendipõhise arenduse peamine API**, alustage enamiku agentide puhul paketiga `ResponsesHostServer`.

**3. Seadistage keskkonnamuutujad** (`az login` kõigepealt, et `DefaultAzureCredential` saaks autentida):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kui agent käivitatakse hiljem Foundrys majutatud agendina, lisab platvorm `FOUNDRY_PROJECT_ENDPOINT` automaatselt.

**4. Avaldage LangGraphi agent Responses-protokolli kaudu:**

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

Käivitage see kohapeal käsuga `python main.py`, seejärel saatke Responses-päring aadressile `http://localhost:8088/responses`.

**Põhikäitumine:**

- **Vestlused**: Kliendid jätkavad vestlust, edastades `previous_response_id` või `conversation` ID. Kui graaf on kompileeritud LangGraphi kontrollpunktide halduriga, seob Foundry vestluse oleku kontrollpunktiga (kasutage tootmiskeskkonnas püsivat kontrollpunktide haldurit; `MemorySaver` sobib kohapealseks testimiseks).
- **Inimese kaasamine töövoogu**: Kui graaf kasutab LangGraphi `interrupt()`, esitab `ResponsesHostServer` ootel katkestuse Responses-üksusena `function_call` / `mcp_approval_request` ning kliendid jätkavad, edastades vastava `function_call_output` / `mcp_approval_response`.
- **Juurutamine Foundrysse**: See kohapealne `ResponsesHostServer` näide ei ole iseenesest Foundry juurutusmall. Tegelikuks juurutamiseks järgige praegust [majutatud agendi kiirjuhendit](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), valige selle LangChaini/LangGraphi rada ja kasutage hooldatud [Foundry majutatud agendi näidet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Juurutamiseks on vaja **Foundry Project Manageri** rolli ja projektile kehtivate täiendavate eeltingimuste täitmist; vaadake mall enne ressursside loomist üle.

Selle näite käivitatava kohaliku versiooni leiate failist [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). LangGraphi majutamise täieliku juhendi, sealhulgas Invocationsi protokolli, kohandatud päringuskeemide ja tõrkeotsingu kohta leiate lisateavet artiklist [LangGraphi agentide majutamine Foundry majutatud agentidena](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Koodinäited 

Microsoft Agent Frameworki koodinäited leiate sellest hoidlast failide `xx-python-agent-framework` ja `xx-dotnet-agent-framework` alt.

## Kas teil on Microsoft Agent Frameworki kohta veel küsimusi?

Liituge [Microsoft Foundry Discordi](https://discord.com/invite/ATgtXmAS5D) serveriga, et kohtuda teiste õppijatega, osaleda vastuvõtuaegadel ja saada vastused oma tehisintellekti agentidega seotud küsimustele.
## Eelmine õppetund

[Tehisintellekti agentide mälu](../13-agent-memory/README.md)

## Järgmine õppetund

[Arvutiga suhtlevate agentide loomine (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->