# Raziščemo Microsoft Agent Framework

![Agent Framework](../../../translated_images/sl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Uvod

Ta lekcija zajema:

- Razumevanje Microsoft Agent Framework: Ključne značilnosti in vrednost  
- Raziščite ključne koncepte Microsoft Agent Framework
- Napredni MAF vzorci: delovni tokovi, vmesna programska oprema in pomnenje

## Cilji učenja

Po zaključku te lekcije boste znali:

- Graditi produkcijsko pripravljene AI agente z uporabo Microsoft Agent Framework
- Uporabljati osrednje značilnosti Microsoft Agent Framework za vaše agentne primere uporabe
- Uporabljati napredne vzorce vključno z delovnimi tokovi, vmesno programsko opremo in opazovanjem

## Primeri kode 

Primeri kode za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) so na voljo v tem repozitoriju v datotekah `xx-python-agent-framework` in `xx-dotnet-agent-framework`.

## Razumevanje Microsoft Agent Framework

![Framework Intro](../../../translated_images/sl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je Microsoftov združeni okvir za izdelavo AI agentov. Ponuja prilagodljivost za obravnavo široke palete agentnih primerov uporabe, ki jih zasledimo tako v produkcijskih kot raziskovalnih okoljih, vključno z:

- **Zaporedni orkestraciji agentov** v scenarijih, kjer so potrebni postopni delovni tokovi.
- **Sodobni orkestraciji** v scenarijih, kjer agenti morajo opraviti naloge istočasno.
- **Orkestraciji skupinskega klepeta** v scenarijih, kjer agenti lahko sodelujejo skupaj pri eni nalogi.
- **Orkestraciji prenosa nalog** v scenarijih, kjer agenti prenašajo nalogo drug drugemu, ko so podnaloge dokončane.
- **Magnetni orkestraciji** v scenarijih, kjer upravljajoči agent ustvarja in spreminja seznam nalog ter uravnava koordinacijo podagentov za dokončanje naloge.

Za izvajanje AI agentov v produkciji MAF vključuje tudi funkcije za:

- **Opazovanje** s pomočjo OpenTelemetry, kjer je vsako dejanje AI agenta, vključno z zagonom orodij, koraki orkestracije, poteki razmišljanja in spremljanjem uspešnosti prek Microsoft Foundry nadzornih plošč.
- **Varnost** z gostovanjem agentov neposredno na Microsoft Foundry, ki vključuje varnostne kontrole, kot so dostop na podlagi vlog, upravljanje zasebnih podatkov in vgrajena varnost vsebine.
- **Vzdržljivost** saj se lahko agentni niti in delovni tokovi ustavijo, nadaljujejo in obnovijo po napakah, kar omogoča daljši čas izvajanja procesov.
- **Nadzor** saj so podprti delovni tokovi z vključevanjem človeka, kjer so naloge označene kot zahtevajo človeško odobritev.

Microsoft Agent Framework je tudi osredotočen na medsebojno združljivost z:

- **Neodvisnost od oblaka** - Agentje lahko delujejo v vsebnikih, lokalno in prek različnih oblakov.
- **Neodvisnost od ponudnika** - Agentje lahko ustvarite z vašim priljubljenim SDK, vključno z Azure OpenAI in OpenAI
- **Integracijo odprtih standardov** - Agentje lahko uporabijo protokole, kot sta Agent-to-Agent (A2A) in Model Context Protocol (MCP), za odkrivanje in uporabo drugih agentov in orodij.
- **Vtičniki in povezovalniki** - Povezave so možne s storitvami za podatke in pomnenje, kot so Microsoft Fabric, SharePoint, Pinecone in Qdrant.

Poglejmo, kako se te funkcije uporabljajo pri nekaterih ključnih konceptih Microsoft Agent Framework.

Zaženite svojo Microsoft Agent Framework kodo lokalno, jo razporedite v Microsoft Foundry kot gostovanega agenta ali jo povežite z agentom ukaznega poziva Foundry. Uporaba agenta ukaznega poziva pomeni, da Foundry upravlja orkestracijo tega agenta; razporeditev gostovanega agenta pomeni, da vaša koda upravlja orkestracijo, medtem ko Foundry upravlja gostovanje. Preglejte [vrste Microsoft agentov na hitro v Lekciji 02](../02-explore-agentic-frameworks/README.md#pregled-microsoftovih-vrst-agentov) za razlikovanje vaše izbire okvira od izbire izvajanja in gostovanja.

## Ključni koncepti Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/sl/agent-components.410a06daf87b4fef.webp)

**Ustvarjanje agentov**

Ustvarjanje agenta poteka z določanjem storitve sklepanja (LLM ponudnik),
niza navodil, ki jim mora AI agent slediti, in dodeljenega `name`.
Namestite odvisnosti tečaja in konfigurirajte svoj Microsoft Foundry projekt
z uporabo [vodnika za nastavitev tečaja](../00-course-setup/README.md) pred zagonom
teh primerov.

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

Za samostojno Azure OpenAI končno točko glejte [Primer Lekcije 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Če uporabljate tudi OpenAI, nastavite `OPENAI_API_KEY` v vašem okolju. `OpenAIChatClient`
uporablja Responses API in `OpenAIChatCompletionClient` uporablja Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Za OpenAI-kompatibilno končno točko Chat Completions določite osnovni URL in model.
Ta [MiniMax](https://platform.minimaxi.com/) primer prav tako zahteva `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Za oddaljene agente, ki uporabljajo A2A protokol, glejte [Primer Lekcije 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Zagon agentov**

Uporabite `agent.run()` za popoln odgovor. Za prejemanje posodobitev sproti,
iterirajte čez `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Vsak zagon agenta ima tudi možnosti prilagoditve parametrov, kot so `max_tokens`, ki jih agent uporablja, `tools`, ki jih agent lahko kliče, in celo sam `model`, ki se uporablja za agenta.

To je koristno v primerih, ko so za dokončanje uporabnikove naloge potrebni specifični modeli ali orodja.

**Orodja**

Orodja je mogoče določiti tako pri definiranju agenta:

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

kot tudi pri zagonu agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Seje agenta**

Uporabite `agent.create_session()` in za vsak zagon posredujte isto sejo, da ohranite
stanje pogovora med krogi. Zagon brez seje ne deli konteksta
z naslednjim zagonom.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Nato lahko sejo serializirate in jo shranite za kasnejšo uporabo:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Vmesna programska oprema agenta**

Agenti med opravljanjem uporabnikovih nalog sodelujejo z orodji in LLM-ji. V določenih scenarijih želimo izvajati ali slediti interakcijam med temi. Vmesna programska oprema agentov nam to omogoča z:

*Funkcijska vmesna programska oprema*

Ta vmesna programska oprema nam omogoča, da izvedemo dejanje med agentom in funkcijo/orodjem, ki ga bo klical. Primer uporabe je, ko želite beležiti klic funkcije.

V spodnji kodi `next` določa, ali naj se pokliče naslednja vmesna programska oprema ali dejanska funkcija.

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

*Vmesna programska oprema za klepet*

Ta vmesna programska oprema nam omogoča izvajanje ali beleženje dejanja med agentom in zahtevami med LLM-jem.

Vsebuje pomembne informacije, kot so `messages`, ki se pošiljajo AI storitvi.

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

**Pomnilnik agenta**

Kot je bilo razkrito v lekciji `Agentic Memory`, je pomnilnik pomemben element za omogočanje agenta, da deluje skozi različne kontekste. MAF ponuja več različnih vrst pomnilnika:

*Pomnilnik v spominu*

To je pomnilnik, shranjen v sejah med izvajanjem aplikacije.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trajni zapisi*

Ta pomnilnik se uporablja za shranjevanje zgodovine pogovorov čez različne seje. Določen je z uporabo `chat_message_store_factory` :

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

*Dinamični pomnilnik*

Ta pomnilnik se doda v kontekst, preden se agenti zaženjo. Ti pomnilniki se lahko shranjujejo v zunanjih storitvah, kot je mem0:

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

**Opazovanje agenta**

Opazovanje je pomembno za gradnjo zanesljivih in vzdržljivih agentnih sistemov. MAF se integrira z OpenTelemetry za zagotavljanje sledenja in merilnikov za boljše opazovanje.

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

### Delovni tokovi

MAF ponuja delovne tokove, ki so preddefinirani koraki za dokončanje naloge in vključujejo AI agente kot komponente v teh korakih.

Delovni tokovi so sestavljeni iz različnih komponent, ki omogočajo boljši nadzor nad tokom. Omogočajo tudi **večagentno orkestracijo** in **shranjevanje kontrolnih točk** za shranjevanje stanj delovnega toka.

Glavne komponente delovnega toka so:

**Izvrševalci**

Izvrševalci prejmejo vhodna sporočila, opravijo svoje dodeljene naloge in nato proizvedejo izhodno sporočilo. To premika delovni tok naprej k dokončanju večje naloge. Izvrševalci so lahko AI agenti ali prilagojena logika.

**Povezave (robovi)**

Povezave se uporabljajo za definiranje toka sporočil v delovnem toku. Lahko so:

*Neposredne povezave* - preproste en-na-en povezave med izvrševalci:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Pogojne povezave* - Aktivirajo se, ko je izpolnjen določen pogoj. Na primer, ko sobe v hotelu niso na voljo, lahko izvrševalec predlaga druge možnosti.

*Preklopne povezave* - Usmerjajo sporočila različnim izvrševalcem na podlagi določenih pogojev. Na primer, če ima potnik prioriteto dostopa, bodo njegove naloge obravnavane skozi drug delovni tok.

*Fan-out povezave* - Pošljejo eno sporočilo več ciljem hkrati.

*Fan-in povezave* - Zberejo več sporočil iz različnih izvrševalcev in jih pošljejo enemu cilju.

**Dogodki**

Za boljšo opaznost delovnih tokov MAF ponuja vgrajene dogodke za izvajanje vključno z:

- `WorkflowStartedEvent`  - Začetek izvajanja delovnega toka
- `WorkflowOutputEvent` - Delovni tok proizvaja izhod
- `WorkflowErrorEvent` - Delovni tok naleti na napako
- `ExecutorInvokeEvent`  - Izvrševalec začne obdelavo
- `ExecutorCompleteEvent`  - Izvrševalec zaključi obdelavo
- `RequestInfoEvent` - Izvede se zahteva

## Napredni MAF vzorci

Prejšnji razdelek obravnava ključne koncepte Microsoft Agent Framework. Ko gradite bolj zapletene agente, upoštevajte naslednje napredne vzorce:

- **Sestavljanje vmesne programske opreme**: Povežite več rokovalcev vmesne programske opreme (beleženje, avtorizacija, omejevanje hitrosti) z uporabo funkcijske in klepetalne vmesne programske opreme za natančen nadzor vedenja agenta.
- **Shranjevanje kontrolnih točk delovnih tokov**: Uporabite delovne tokove dogodkov in serializacijo za shranjevanje in nadaljevanje dolgoročnih procesov agentov.
- **Dinamična izbira orodij**: Združite RAG preko opisov orodij z registracijo orodij v MAF za predstavitev samo relevantnih orodij po poizvedbi.
- **Prenos nalog med več agenti**: Uporabite delovne tokove robov in pogojno usmerjanje za orkestriranje prenosa med specializiranimi agencijami.

## Gostovanje LangChain / LangGraph agentov na Microsoft Foundry

Microsoft Agent Framework je **združljiv z različnimi okviri** - niste omejeni le na agente napisane z MAF. Če že imate agenta zgrajenega z **LangChain** ali **LangGraph**, ga lahko zaženete kot **gostovanega agenta Microsoft Foundry**, tako da Foundry upravlja izvajanje, seje, skaliranje, identiteto in protokolne končne točke, medtem ko logika vašega agenta ostane v LangGraph.

To se doseže s paketom `langchain_azure_ai.agents.hosting`, ki omogoča preveden LangGraph graf preko istih protokolov, ki jih uporabljajo Foundry gostovani agenti.

**1. Namestite gostiteljski dodatek:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatek `hosting` namesti knjižnice Foundry protokolov: `azure-ai-agentserver-responses` (OpenAI-kompatibilna končna točka `/responses`) in `azure-ai-agentserver-invocations` (generična končna točka `/invocations`).

**2. Izberite gostiteljski protokol:**

| Protokol | Razred gostitelja | Končna točka | Uporaba |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Želite OpenAI-kompatibilen klepet, pretakanje, zgodovino odgovorov in nitke pogovore — priporočena privzeta izbira za pogovorne agente. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrebujete prilagojeno JSON obliko, webhook slog končne točke ali ne-pogovorno obdelavo. |

Ker je **Responses API primarni API za razvoj agentov v Foundry**, začnite z `ResponsesHostServer` za večino agentov.

**3. Konfigurirajte okoljske spremenljivke** (`az login` najprej, da se lahko `DefaultAzureCredential` avtenticira):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Ko agent teče kot gostovani agent v Foundry, platforma samodejno wicipira `FOUNDRY_PROJECT_ENDPOINT`.

**4. Odprite LangGraph agenta preko Responses protokola:**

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

Zaženite ga lokalno z `python main.py`, nato pošljite Responses zahtevek na `http://localhost:8088/responses`.

**Ključna vedenja:**

- **Pogovori**: Stranke nadaljujejo pogovor z posredovanjem `previous_response_id` ali `conversation` ID-ja. Če je vaš graf preveden z LangGraph checkpointerjem, Foundry poveže stanje pogovora na kontrolno točko (v produkciji uporabite vzdržljiv checkpointer; `MemorySaver` je primeren za lokalno testiranje).
- **Človek v zanki**: Če vaš graf uporablja LangGraph `interrupt()`, `ResponsesHostServer` prikaže čakajoče prekinitev kot Responses `function_call` / `mcp_approval_request` element, in stranke nadaljujejo z ustreznim `function_call_output` / `mcp_approval_response`.
- **Razporeditev v Foundry**: Uporabite Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokalno, zahteva Docker), nato `azd provision` in `azd deploy`. Razporeditev gostovanih agentov zahteva vlogo **Foundry Project Manager**.

Za zagonljiv primer poglejte [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Za celotno predstavitev (protokol Invocations, prilagojene sheme zahtevkov in odpravljanje težav) glejte [Gostite LangGraph agente kot Foundry gostovane agente](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Primeri kode 

Vzorce kode za Microsoft Agent Framework najdete v tem repozitoriju pod datotekama `xx-python-agent-framework` in `xx-dotnet-agent-framework`.

## Imate več vprašanj o Microsoft Agent Framework?

Pridružite se [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), da se srečate z drugimi učenci, udeležite ur za pomoč in dobite odgovore na vprašanja o AI agentih.
## Prejšnja lekcija

[Memorija za AI agente](../13-agent-memory/README.md)

## Naslednja lekcija

[Izdelava agentov za uporabo računalnika (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->