# Microsoft Agent Frameworki uurimine

![Agent Framework](../../../translated_images/et/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Sissejuhatus

Selles õppetükis käsitleme:

- Microsoft Agent Frameworki mõistmine: Põhifunktsioonid ja väärtus  
- Microsoft Agent Frameworki põhikontseptsioonide uurimine
- Täiustatud MAF-mustrite: töövood, vahendustarkvara ja mälu

## Õpieesmärgid

Pärast selle õppetüki lõpetamist oskad sa:

- Luua tootmiskõlblikke tehisintellekti agente Microsoft Agent Frameworkiga
- Rakendada Microsoft Agent Frameworki põhifunktsioone oma agentide kasutusjuhtudel
- Kasutada täiustatud mustreid, sealhulgas töövooge, vahendustarkvara ja jälgitavust

## Koodi näited 

Koodi näited [Microsoft Agent Frameworki (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) kohta on leitavad selles hoidlas failides `xx-python-agent-framework` ja `xx-dotnet-agent-framework`.

## Microsoft Agent Frameworki mõistmine

![Raamistiku tutvustus](../../../translated_images/et/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) on Microsofti ühtne raamistik AI-agentide loomiseks. See pakub paindlikkust lahendada laia valikut agentide kasutusjuhtumeid nii tootmis- kui uurimiskeskkondades, sealhulgas:

- **Järjestikune agendi orkestreerimine** olukordades, kus on vaja samm-sammult töövooge.
- **Paralleelne orkestreerimine** olukordades, kus agendid peavad ülesandeid samaaegselt täitma.
- **Rühmakõnede orkestreerimine** olukordades, kus agendid saavad koos ühe ülesande kallal koostööd teha.
- **Üleandmise orkestreerimine** olukordades, kus agendid annavad ülesandeid üksteisele alamülesannete valmimisel.
- **Magnetiline orkestreerimine** olukordades, kus juhtagent loob ja muudab ülesannete nimekirja ning korraldab subagentide koordineerimist ülesande täitmiseks.

AI-agentide tootmises kasutamiseks on MAF-l lisaks järgmised funktsioonid:

- **Jälgitavus** OpenTelemetry abil, kus igat AI-agendi tegevust, sealhulgas tööriistakutsed, orkestreerimise sammud, loogikavoogud ja jõudluse jälgimine Microsoft Foundry armatuurlaudade kaudu, saab jälgida.
- **Turvalisus** majutades agendid natiivse lahendusena Microsoft Foundrys, mis sisaldab turvakontrolle nagu rollipõhine ligipääs, privaatandmete käitlemine ja sisuturvalisuse võimalused.
- **Vastupidavus** kuna agendi lõime ja töövooge saab peatada, jätkata ja vigadest taastuda, mis võimaldab pikemaajalisi protsesse.
- **Juhtimine** humanaalses silmuses töövoo toetamine, kus ülesandeid märgitakse inimese kinnitust vajavateks.

Microsoft Agent Framework keskendub ka ühilduvusele, pakkudes:

- **Pilveteenigupuudumatust** – agendid saavad töötada konteinerites, kohapeal ja mitmes pilves.
- **Teenusepakkuja vabadust** – agendid võivad olla loodud teie eelistatud SDK abil, sealhulgas Azure OpenAI ja OpenAI.
- **Ava standardite integreerimist** – agendid saavad kasutada protokolle nagu Agent-to-Agent (A2A) ja Model Context Protocol (MCP, mudelikonteksti protokoll) teiste agentide ja tööriistade leidmiseks ja kasutamiseks.
- **Pluginaid ja ühendureid** – ühendused andme- ja mälu teenustega nagu Microsoft Fabric, SharePoint, Pinecone ja Qdrant on võimalikud.

Vaatame, kuidas neid funktsioone rakendatakse Microsoft Agent Frameworki põhikontseptsioonides.

Käivitage oma Microsoft Agent Frameworki kood lokaalselt, juurutage see Microsoft Foundrys majutatava agendina või ühendage see Foundry prompt-agendiga. Prompt-agendi kasutamine tähendab, et Foundry käitab selle agendi orkestreerimist; majutatava agendi juurutamine tähendab, et teie kood haldab orkestreerimist, samal ajal kui Foundry juhib hostimist. Vaadake [Microsoft agentide tüübid ülevaatlikult 2. õppetüki juures](../02-explore-agentic-frameworks/README.md#microsofti-agentide-tüübid-ülevaatlikult), et eristada raamistikuvõimalust oma käitamis- ja hostimisvalikutest.

## Microsoft Agent Frameworki põhikontseptsioonid

### Agendid

![Agentide raamistik](../../../translated_images/et/agent-components.410a06daf87b4fef.webp)

**Agentide loomine**

Agendi loomine toimub, määratledes inference teenuse (LLM pakkuja), 
juhised AI Agendi jaoks ja määratud `name`.
Paigalda kursuse sõltuvused ja korda oma Microsoft Foundry projekt
kasutades [kursuse seadistusjuhendit](../00-course-setup/README.md) enne nende näidete 
jooksutamist.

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

Iseseisva Azure OpenAI lõpp-punkti jaoks vaata [Õppetund 2 Azure OpenAI näide](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Kui kasutad ka OpenAI-t, määra oma keskkonnas `OPENAI_API_KEY`. `OpenAIChatClient`
kasutab Responses API-t ja `OpenAIChatCompletionClient` kasutab Chat Completions API-t.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-ühilduva Chat Completions lõpp-punkti jaoks määra selle baas-URL ja mudel.
See [MiniMax](https://platform.minimaxi.com/) näide nõuab ka `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Kaugete agentide jaoks, kasutades A2A protokolli, vaata [Õppetund 11 A2A näide](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agentide käivitamine**

Kasuta `agent.run()` täieliku vastuse saamiseks. Värskenduste saamiseks jooksvalt,
itereeri üle `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Iga agendi jooksutuse jaoks on võimalik seada ka parameetreid nagu `max_tokens`, mida agent kasutab, `tools` mida agent saab kutsuda, ja isegi `model` endagi, mida agent kasutab.

See on kasulik juhtudel, kui kasutaja ülesande täitmiseks on vaja konkreetseid mudeleid või tööriistu.

**Tööriistad**

Tööriistu saab määratleda nii agendi määratlemise ajal:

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

Kasuta `agent.create_session()` ja saada iga käivitamisega sama seanss, et säilitada
vestluse olek korduste vahel. Käivitamine ilma seansita ei jaga konteksti
hilisema käivitamisega.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Saad seejärel seansi seriaalida, et seda hiljem kasutada:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agendi vahendustarkvara**

Agendid suhtlevad kasutaja ülesannete täitmiseks tööriistade ja LLMidega. Teatud olukordades tahame nendevahelist suhtlust täita või jälgida. Agendi vahendustarkvara võimaldab meil seda teha järgmiste kaudu:

*Funktsiooni vahendustarkvara*

See vahendustarkvara võimaldab meil täita toimingu agendi ja funktsiooni/tööriista vahel, mida ta kutsub. Näide kasutusjuhtumist on siis, kui soovid funktsiooni kutsumise kohta logi pidada.

Allolevas koodis määratleb `next`, kas kutsutakse järgmine vahendustarkvara või tegelik funktsioon.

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

*Vestluse vahendustarkvara*

See vahendustarkvara võimaldab meil täita või logida toimingut agendi ja LLMi juurde esitatud päringute vahel.

See sisaldab olulist teavet, nagu näiteks `messages`, mis saadetakse tehisintellekti teenusele.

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

Nagu on kajastatud õppetükis `Agentic Memory`, on mälu oluline element, et agent saaks töötada erinevate kontekstide ulatuses. MAF pakub mitut erinevat tüüpi mälu:

*Mälusalvestus*

See on sessioonides rakenduse tööaja jooksul hoitav mälu.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Püsivad sõnumid*

Seda mälu kasutatakse vestluse ajaloo salvestamiseks erinevate sessioonide vahel. See on määratletud kasutades `chat_message_store_factory` :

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

See mälu lisatakse konteksti enne agentide käivitamist. Neid mälusid saab salvestada välistes teenustes nagu mem0:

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

Jälgitavus on oluline usaldusväärsete ja hooldatavate agentide süsteemide loomisel. MAF integreerub OpenTelemetryga, et pakkuda jälgimist ja mõõtureid parema jälgitavuse jaoks.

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

MAF pakub töövooge, mis on eeldefineeritud sammud ülesande täitmiseks ja sisaldavad tehisintellekti agente nendes sammudes.

Töövood koosnevad erinevatest komponentidest, mis võimaldavad paremat juhtimisvoogu. Töövood võimaldavad ka **mitme agendi orkestreerimist** ja **kontrollpunktide seadistamist**, et salvestada töövoo olekuid.

Töövoo põhikomponendid on:

**Täideviijad**

Täideviijad võtavad vastu sisendsõnumeid, täidavad oma määratud ülesanded ja seejärel genereerivad väljundsõnumi. See viib töövoo edasi suurema ülesande täitmise poole. Täideviijad võivad olla kas tehisintellekti agendid või kohandatud loogika.

**Servad**

Servasid kasutatakse sõnumite voo määratlemiseks töövoos. Need võivad olla:

*Otseteed* – Lihtsad ühe-ühele ühendused täideviijate vahel:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Tingimuslikud servad* – Aktiveeritakse pärast teatud tingimuse täitumist. Näiteks, kui hotellitube pole saadaval, võib täideviija soovitada teisi võimalusi.

*Lüliti-juhtumi servad* - suuna sõnumeid erinevatele täitjatele määratletud tingimuste alusel. Näiteks kui reisiklientidel on prioriteetne juurdepääs ja nende ülesandeid töödeldakse läbi teise töövoo.

*Fan-out servad* - saada üks sõnum mitmele sihtmärgile.

*Fan-in servad* - kogu mitmest täitjast mitu sõnumit ja saada need ühele sihtmärgile.

**Sündmused**

Parema töövoogude jälgitavuse tagamiseks pakub MAF sisseehitatud täitmise sündmusi, sealhulgas:

- `WorkflowStartedEvent`  - töövoo täitmine algab
- `WorkflowOutputEvent` - töövoog genereerib väljundi
- `WorkflowErrorEvent` - töövoo ajal esineb viga
- `ExecutorInvokeEvent`  - täitja alustab töötlemist
- `ExecutorCompleteEvent`  - täitja lõpetab töötlemise
- `RequestInfoEvent` - esitatakse päring

## Täiustatud MAF mustrid

Ülaltoodud osad käsitlevad Microsoft Agent Frameworki põhikontseptsioone. Komplekssemate agentide loomisel kaaluge järgmisi täiustatud mustreid:

- **Vahendustarkvara koostamine**: ühendage mitu vahendustarkvara käitlejat (logimine, autentimine, kiirusepiirang) funktsioonide ja vestluse vahendustarkvara abil, et saada peenhäälestatud kontroll agendi käitumise üle.
- **Töövoo kontrollpunktid**: kasutage töövoo sündmusi ja serialiseerimist, et salvestada ja jätkata pikaajalisi agendi protsesse.
- **Dünaamiline tööriistade valik**: ühendage RAG tööriistade kirjeldustega koos MAF-i tööriistade registreerimisega, et esitada päringu kohta ainult asjakohased tööriistad.
- **Mitme agendi üleandmine**: kasutage töövoo servi ja tingimuslikku marsruutimist, et koordineerida spetsialiseerunud agentide vahel üleandmisi.

## LangChain / LangGraph agentide hostimine Microsoft Foundry'st

Microsoft Agent Framework on **raamistikuülene** — sa ei ole piiratud ainult MAF-iga kirjutatud agentidega. Kui sul on juba agent, mis on loodud **LangChain** või **LangGraph** abil, saad seda käitada kui **Microsoft Foundry majutatavat agenti**, nii et Foundry haldab sinu eest runtime’i, sessioone, skaleerimist, identiteeti ja protokollipunkte, samal ajal kui sinu agendi loogika jääb LangGraphi.

Seda tehakse `langchain_azure_ai.agents.hosting` paketiga, mis eksponeerib kompileeritud LangGraphi graafi üle samade protokollide, mida kasutavad Foundry majutatavad agendid.

**1. Paigalda hostimiseks vajalik lisa:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Paketiga `hosting` paigaldatakse Foundry protokolliteegid: `azure-ai-agentserver-responses` (OpenAI-ga ühilduv `/responses` lõpp-punkt) ja `azure-ai-agentserver-invocations` (generiline `/invocations` lõpp-punkt).

**2. Vali hostimisprotokoll:**

| Protokoll | Host klass | Lõpp-punkt | Kasutamise olukord |
|----------|-----------|----------|----------|
| **Vastused** | `ResponsesHostServer` | `/responses` | Vajad OpenAI-ga ühilduvat vestlust, voogesitust, vastuste ajalugu ja vestluse juhtimist — soovitatav vaikimisi valik vestlusagentide jaoks. |
| **Kutsed** | `InvocationsHostServer` | `/invocations` | Vajad kohandatud JSON-struktuuri, webhook-stiilis lõpp-punkti või mittevestluslikku töötlemist. |

Kuna **Responses API on Foundry peamine API agentstiilis arenduseks**, alusta enamik agentide puhul `ResponsesHostServer`-ga.

**3. Sea keskkonnamuutujad** (`az login` esmalt, et `DefaultAzureCredential` saaks autentida):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kui agent töötab hiljem hostitud agendina Foundrys, süstib platvorm automaatselt `FOUNDRY_PROJECT_ENDPOINT`.

**4. Paljasta LangGraphi agent üle Responses protokolli:**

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

Käivita see lokaalselt koos `python main.py`, seejärel saada Responses päring aadressile `http://localhost:8088/responses`.

**Põhikäitumised:**

- **Vestlused**: Kliendid jätkavad vestlust, edastades `previous_response_id` või `conversation` ID. Kui sinu graafik on kompileeritud LangGraphi kontrollpunktijälgijaga, seob Foundry vestluse oleku kontrollpunktiga (kasuta tootmises vastupidavat kontrollpunktijälgijat; lokaalseks testimiseks sobib `MemorySaver`).
- **Inimene-tsüklis**: Kui sinu graafik kasutab LangGraph `interrupt()`, kuvab `ResponsesHostServer` ootel katkestuse kui Responses `function_call` / `mcp_approval_request` üksuse ja kliendid jätkavad sobiva `function_call_output` / `mcp_approval_response` abil.
- **Deploy Foundrysse**: Kasuta Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokaalne, nõuab Dockerit), seejärel `azd provision` ja `azd deploy`. Hostitud agendi deploy nõuab **Foundry projektihalduri** rolli.

Selle näite töökorras versioon asub failis [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Täieliku juhendi (Kutsude protokoll, kohandatud päringute skeemid ja tõrkeotsing) leiate lehelt [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Koodi näited 

Microsoft Agent Frameworki koodi näited on leitavad sellest hoidlast failides `xx-python-agent-framework` ja `xx-dotnet-agent-framework`.

## Kas teil on Microsoft Agent Frameworki kohta veel küsimusi?

Liituge [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D), et kohtuda teiste õppijatega, osaleda konsultatsioonides ja saada vastuseid oma AI agentide küsimustele.
## Eelmise õppetunni

[Mälu AI agentidele](../13-agent-memory/README.md)

## Järgmine õppetund

[Arendades arvutikasutusagente (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->