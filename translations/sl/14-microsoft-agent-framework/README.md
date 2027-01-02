# Raziskovanje ogrodja Microsoft Agent Framework

![Agent Framework](../../../translated_images/sl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Uvod

V tej lekciji bomo obravnavali:

- Razumevanje ogrodja Microsoft Agent Framework: ključne funkcije in vrednost  
- Raziskovanje ključnih konceptov ogrodja Microsoft Agent Framework
- Napredni vzorci MAF: poteki dela, vmesna programska oprema in pomnilnik

## Cilji učenja

Po koncu te lekcije boste znali:

- Izdelovati produkcijsko pripravljene agente UI z ogrodjem Microsoft Agent Framework
- Uporabljati ključne funkcije ogrodja Microsoft Agent Framework za svoje primere uporabe agentske UI
- Uporabljati napredne vzorce, vključno s poteki dela, vmesno programsko opremo in opazljivostjo

## Primeri kode 

Primere kode za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) najdete v tem repozitoriju v mapah `xx-python-agent-framework` in `xx-dotnet-agent-framework` datotekah.

## Razumevanje ogrodja Microsoft Agent Framework

![Uvod v ogrodje](../../../translated_images/sl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je Microsoftovo poenoteno ogrodje za izdelavo agentov UI. Ponuja prilagodljivost za obravnavo najrazličnejših primerov uporabe agentske UI, ki jih srečamo v produkcijskih in raziskovalnih okoljih, med drugim:

- **Zaporedno orkestriranje agentov** v primerih, ko so potrebni postopni poteki dela.
- **Sočasno orkestriranje** v primerih, ko morajo agenti hkrati opravljati naloge.
- **Orkestriranje skupinskega klepeta** v primerih, ko lahko agenti sodelujejo pri eni nalogi.
- **Orkestriranje s predajo nalog** v primerih, ko si agenti predajajo nalogo, ko so podnaloge dokončane.
- **Magnetno orkestriranje** v primerih, ko nadrejeni agent ustvari in spreminja seznam nalog ter usklajuje podagente pri njihovem opravljanju.

Za uvedbo agentov UI v produkcijo MAF vključuje tudi funkcije za:

- **Opazljivost** z uporabo OpenTelemetry, ki omogoča spremljanje vsakega dejanja agenta UI, vključno s klici orodij, koraki orkestriranja, poteki sklepanja in spremljanjem zmogljivosti prek nadzornih plošč Microsoft Foundry.
- **Varnost** z izvajanjem agentov neposredno v Microsoft Foundry, ki vključuje varnostne kontrole, kot so dostop na podlagi vlog, obravnava zasebnih podatkov in vgrajena varnost vsebine.
- **Zanesljivost** saj je mogoče izvajanje niti agentov in potekov dela začasno ustaviti, nadaljevati in obnoviti po napakah, kar omogoča dolgotrajnejše procese.
- **Nadzor** s podporo za poteke dela s človekom v zanki, kjer so naloge označene kot take, ki zahtevajo človeško odobritev.

Microsoft Agent Framework se osredotoča tudi na interoperabilnost, in sicer tako, da:

- **ni vezan na ponudnika oblaka** - Agenti se lahko izvajajo v vsebnikih, lokalno in v različnih oblakih.
- **ni vezan na ponudnika** - Agente je mogoče ustvariti z želenim SDK-jem, vključno z Azure OpenAI in OpenAI
- **vključuje odprte standarde** - Agenti lahko uporabljajo protokole, kot sta Agent-to-Agent(A2A) in Model Context Protocol (MCP) za odkrivanje in uporabo drugih agentov ter orodij.
- **Vtičniki in povezovalniki** - Povezati se je mogoče s podatkovnimi storitvami in storitvami za pomnilnik, kot so Microsoft Fabric, SharePoint, Pinecone in Qdrant.

Poglejmo, kako se te funkcije uporabljajo pri nekaterih ključnih konceptih ogrodja Microsoft Agent Framework.

Kodo za Microsoft Agent Framework lahko zaženete lokalno, jo uvedete v Microsoft Foundry kot gostovanega agenta ali povežete z agentom pozivov Foundry. Pri uporabi agenta pozivov Foundry izvaja orkestriranje tega agenta; pri uvedbi gostovanega agenta pa orkestriranje upravlja vaša koda, Foundry pa skrbi za gostovanje. Oglejte si [Pregled vrst agentov Microsoft v lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) da boste izbiro ogrodja ločili od izbire izvajalnega okolja in gostovanja.

## Ključni koncepti ogrodja Microsoft Agent Framework

### Agenti

![Agent Framework](../../../translated_images/sl/agent-components.410a06daf87b4fef.webp)

**Ustvarjanje agentov**

Agente ustvarite tako, da določite storitev sklepanja (ponudnik LLM), nabor navodil, ki naj jim agent UI sledi, in dodeljeno
ter `name`.
Namestite odvisnosti za tečaj in konfigurirajte projekt Microsoft Foundry
po navodilih v [priročniku za pripravo okolja za tečaj](../00-course-setup/README.md) pred zagonom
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

Za samostojno končno točko Azure OpenAI glejte [primer Azure OpenAI iz lekcije 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework vključuje tudi dva odjemalca OpenAI. Razlikujeta se po tem, kateri
API kličeta:

• **`OpenAIChatClient`**: Uporablja API Responses, novejši API, ki ga ta tečaj uporablja za agente in orodja.

• **`OpenAIChatCompletionClient`**: Uporablja API Chat Completions, starejši API v slogu »pošlji sporočila, prejmi sporočilo«, ki ga še vedno uporabljajo številne obstoječe aplikacije.

V tem tečaju se oba odjemalca povežeta z uvedbo modela v Microsoft Foundry. Posredujete jima
vrednosti `azure_endpoint` in `credential`z uporabo `AZURE_OPENAI_ENDPOINT` ter
`AZURE_OPENAI_DEPLOYMENT` vrednosti iz [priročnika za pripravo okolja za tečaj](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Če niste prepričani, katerega izbrati, izberite `OpenAIChatClient`. Vrednost `model` je
ime uvedbe v Foundryju, zato zanjo velja
[urnik umika modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
in ne urnik OpenAI.

Za končno točko Chat Completions, združljivo z OpenAI, navedite njen osnovni URL in model.
Ta [MiniMaxov](https://platform.minimaxi.com/) primer zahteva tudi `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Za oddaljene agente, ki uporabljajo protokol A2A, glejte [primer A2A iz lekcije 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Zagon agentov**

Uporabite `agent.run()` za celoten odgovor. Če želite prejemati posodobitve sproti,
iterirajte po `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Vsak zagon agenta lahko vključuje tudi možnosti za prilagajanje parametrov, kot so `max_tokens` ki jih uporablja agent, `tools` ki jih agent lahko kliče, in celo `model` ki ga uporablja agent.

To je uporabno, kadar so za dokončanje uporabnikove naloge potrebni določeni modeli ali orodja.

**Orodja**

Orodja lahko določite pri določanju agenta:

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

in tudi pri zagonu agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Seje agentov**

Uporabite `agent.create_session()` in isto sejo posredujte vsakemu zagonu, da ohranite
stanje pogovora med posameznimi obrati. Zagon brez seje ne deli konteksta
z naslednjim zagonom.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Sejo lahko nato serializirate in shranite za poznejšo uporabo:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Vmesna programska oprema za agente**

Agenti za opravljanje uporabniških nalog sodelujejo z orodji in LLM-ji. V nekaterih primerih želimo med temi interakcijami izvajati dejanja ali jih spremljati. To omogoča vmesna programska oprema za agente, in sicer prek:

*Vmesne programske opreme za funkcije*

Ta vmesna programska oprema omogoča izvajanje dejanj med agentom in funkcijskim/orodjem, ki ga bo ta klical. Uporabna je na primer, kadar želite beležiti klice funkcij.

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

*Vmesne programske opreme za klepet*

Ta vmesna programska oprema omogoča izvajanje dejanj ali beleženje med agentom in zahtevami, poslanimi LLM-ju.

Vsebuje pomembne informacije, kot so `messages` ki se pošiljajo storitvi UI.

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

V lekciji o [pomnilniku agentov](../13-agent-memory/README.md)ste spoznali, zakaj je pomnilnik pomemben:
agentu omogoča, da si zapomni, kaj ste mu povedali, zato vam tega ni treba ponavljati.
Microsoft Agent Framework ponuja tri gradnike za pomnilnik, vsak naslednji pa
nadgrajuje prejšnjega. Ni vam treba uporabljati vseh treh hkrati. Začnite s sejami in
druge dodajte, ko jih bo vaš agent potreboval.

*Kratkoročni pomnilnik s sejami*

Seja **hrani zgodovino enega pogovora. Predstavljajte si jo kot beležko, ki jo agent** uporablja med pogovorom. Seje ste spoznali v zgornjem razdelku Seje agentov:
Zanje ni potrebna dodatna nastavitev. Agent Framework hrani sporočila v seji

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

namesto vas, pri čemer uporablja vgrajenega
ponudnika zgodovine **komponento, ki nalaga in shranjuje sporočila** (z imenom)
Ta beležka je na voljo samo, dokler se program izvaja. `InMemoryHistoryProvider`Shranjevanje pogovora za pozneje

*Če želite pogovor nadaljevati po vnovičnem zagonu aplikacije, shranite sejo in jo znova naložite.*

sejo, vključno z njeno zgodovino, pretvori v navadne podatke, ki jih lahko shranite kot JSON:
`to_dict()` Agent lahko odgovori »Lizbona«, ker obnovljena seja še vedno vsebuje prejšnja

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

sporočila. V resnični aplikaciji bi običajno za vsakega uporabnika hranili shranjeno sejo v zbirki podatkov
namesto v lokalni datoteki.
Dolgoročni pomnilnik s ponudniki konteksta

*Včasih si mora agent zapomniti dejstvo tudi med*

različnimi *pogovori, na primer* najljubši sedež
popotnika. Za to poskrbi **ponudnik konteksta** . Gre za majhen razred z
dvema kavloma, ki ju Agent Framework pokliče ob vsakem zagonu:

• **`before_run`**: Izvede se pred klicem modela. Uporabite ga za dodajanje informacij, ki naj si jih agent zapomni, na primer »Ta popotnik ima raje sedež ob oknu«.

• **`after_run`**: Izvede se po odgovoru modela. Uporabite ga za zaznavanje novih dejstev, ki jih je vredno ohraniti.

Tukaj je preprost ponudnik, ki si zapomni eno vrsto preference:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Če ga želite uporabiti, ponudnika posredujte funkciji `as_agent()` z istim `client` ki ste ga ustvarili na
začetku te lekcije:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

Drugi zagon začne novo sejo, zato ne vidi prvega pogovora. Kljub temu
agent predlaga sedež ob oknu, ker je `before_run` shranjeno preferenco dodal
svojim navodilom. Seje še naprej delujejo kot prej: Agent Framework samodejno doda svoj
vgrajeni ponudnik zgodovine, razen če navedete svojega.

Ta primer hrani preference vseh uporabnikov v pomnilniku, kar je za učenje povsem v redu.
V resnični aplikaciji bi jih shranili za vsakega uporabnika posebej v zbirko podatkov. Enako se priključijo
tudi že pripravljene storitve za pomnilnik. Izbirni paket `agent-framework-mem0` na primer (predizdajna različica
v času pisanja) ponuja `Mem0ContextProvider`, ki shranjuje spomine v
[Mem0](../13-agent-memory/README.md#mem0).

**Opazljivost agentov**

Opazljivost je pomembna za izdelavo zanesljivih sistemov agentske UI, ki jih je mogoče vzdrževati. MAF se integrira z OpenTelemetry ter zagotavlja sledenje in meritve za boljšo opazljivost.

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

### Poteki dela

MAF ponuja vnaprej določene korake za dokončanje naloge, ki vključujejo agente UI kot komponente teh korakov.

Poteke dela sestavljajo različne komponente, ki omogočajo boljši nadzor nad potekom izvajanja. Poteki dela omogočajo tudi **orkestriranje več agentov** in **ustvarjanje kontrolnih točk** za shranjevanje stanj poteka dela.

Osrednje komponente poteka dela so:

**Izvajalniki**

Izvajalniki prejmejo vhodna sporočila, opravijo dodeljene naloge in nato ustvarijo izhodno sporočilo. Tako potek dela napreduje proti dokončanju obsežnejše naloge. Izvajalniki so lahko agenti UI ali logika po meri.

**Povezave**

Povezave določajo tok sporočil v poteku dela. Lahko so:

*Neposredne povezave* - Preproste povezave ena proti ena med izvajalniki:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Pogojne povezave* - Aktivirajo se, ko je izpolnjen določen pogoj. Če na primer hotelske sobe niso na voljo, lahko izvajalnik predlaga druge možnosti.

*Povezave tipa switch-case* - Usmerjajo sporočila k različnim izvajalnikom na podlagi določenih pogojev. Če ima na primer stranka, ki načrtuje potovanje, prednostni dostop, se njene naloge obravnavajo v drugem poteku dela.

*Povezave razpršitve* - Pošljejo eno sporočilo več ciljem.

*Povezave združevanja* - Zberejo več sporočil različnih izvajalnikov in jih pošljejo enemu cilju.

**Dogodki**

Za boljšo opazljivost potekov dela MAF ponuja vgrajene dogodke izvajanja, vključno z:

- `WorkflowStartedEvent`  - Začetkom izvajanja poteka dela
- `WorkflowOutputEvent` - Ustvarjanjem izhoda v poteku dela
- `WorkflowErrorEvent` - Napako v poteku dela
- `ExecutorInvokeEvent`  - Začetkom obdelave pri izvajalniku
- `ExecutorCompleteEvent`  - Koncem obdelave pri izvajalniku
- `RequestInfoEvent` - Izdajo zahteve

## Napredni vzorci MAF

Zgornji razdelki obravnavajo ključne koncepte ogrodja Microsoft Agent Framework. Pri izdelavi kompleksnejših agentov upoštevajte naslednje napredne vzorce:

- **Sestavljanje vmesne programske opreme**: Povežite več obravnavalnikov vmesne programske opreme (beleženje, preverjanje pristnosti, omejevanje hitrosti) z uporabo vmesne programske opreme za funkcije in klepet, da natančno nadzirate vedenje agentov.
- **Ustvarjanje kontrolnih točk poteka dela**: Uporabite dogodke poteka dela in serializacijo za shranjevanje ter nadaljevanje dolgotrajnih procesov agentov.
- **Dinamično izbiranje orodij**: Združite RAG nad opisi orodij z registracijo orodij MAF, da za vsako poizvedbo ponudite samo ustrezna orodja.
- **Predaja nalog med več agenti**: Uporabite povezave poteka dela in pogojno usmerjanje za orkestriranje predaj med specializiranimi agenti.

## Gostovanje agentov LangChain / in LangGraph v Microsoft Foundry

Microsoft Agent Framework je **združljiv z drugimi ogrodji** — niste omejeni na agente, napisane z MAF. Če že imate agenta, zgrajenega z **LangChain** ali **LangGraph**, ga lahko izvajate kot **gostovanega agenta Microsoft Foundry** tako da Foundry namesto vas upravlja izvajalno okolje, seje, skaliranje, identiteto in končne točke protokola, medtem ko logika vašega agenta ostane v LangGraphu.

To naredite s paketom `langchain_azure_ai.agents.hosting` , ki izpostavi prevedeni graf LangGraph prek istih protokolov, kot jih uporabljajo gostovani agenti Foundry.

**1. Namestite dodatek za gostovanje:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatek `hosting` za gostovanje namesti knjižnice protokola Foundry: `azure-ai-agentserver-responses` (združljivo z OpenAI-jem `/responses` končno točko) in `azure-ai-agentserver-invocations` (generično `/invocations` končno točko).

**2. Izberite protokol gostovanja:**

| Protokol | Gostiteljski razred | Končna točka | Uporaba |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Želite klepet, pretakanje, zgodovino odgovorov in niti pogovorov, združljive z OpenAI – priporočena privzeta izbira za pogovorne agente. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrebujete prilagojeno obliko JSON, končno točko v slogu webhooka ali nekonverzacijsko obdelavo. |

Ker je **API Responses glavni API za razvoj agentov v Foundry**, začnite z `ResponsesHostServer` za večino agentov.

**3. Konfigurirajte spremenljivke okolja** (`az login` najprej, da se lahko `DefaultAzureCredential` avtenticira):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Ko bo agent pozneje deloval kot gostovani agent v Foundry, bo platforma samodejno nastavila `FOUNDRY_PROJECT_ENDPOINT` samodejno.

**4. Izpostavite agenta LangGraph prek protokola Responses:**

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

Zaženite ga lokalno z `python main.py`, nato pošljite zahtevo Responses na `http://localhost:8088/responses`.

**Ključno delovanje:**

- **Pogovori**: Odjemalci nadaljujejo pogovor tako, da posredujejo `previous_response_id` ali `conversation` ID. Če je vaš graf preveden s kontrolno točko LangGraph, Foundry stanje pogovora poveže s kontrolno točko (v produkciji uporabite trajno kontrolno točko; `MemorySaver` za lokalno testiranje zadostuje).
- **Človek v zanki**: Če vaš graf uporablja LangGraph `interrupt()`, `ResponsesHostServer` prikaže čakajočo prekinitev kot element Responses `function_call` / `mcp_approval_request` element, odjemalci pa nadaljujejo z ustreznim `function_call_output` / `mcp_approval_response`.
- **Namestitev v Foundry**: Ta lokalni `ResponsesHostServer` primer sam po sebi ni predloga za namestitev v Foundry. Za dejansko namestitev upoštevajte aktualna navodila za hitri začetek z [gostovanim agentom](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), izberite pot LangChain/LangGraph in uporabite vzdrževani primer [gostovanega agenta Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Za namestitev potrebujete vlogo **Upravitelj projekta Foundry** in izpolnjene dodatne zahteve projekta; pred zagotavljanjem virov preglejte predlogo.

Izvedljiva lokalna različica tega primera je na voljo v [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Za celovit vodnik po gostovanju LangGraph, vključno s protokolom Invocations, prilagojenimi shemami zahtev in odpravljanjem težav, glejte [Gostovanje agentov LangGraph kot gostovanih agentov Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Vzorčne kode 

Vzorčne kode za Microsoft Agent Framework najdete v tem repozitoriju v `xx-python-agent-framework` in `xx-dotnet-agent-framework` datotekah.

## Imate še vprašanja o Microsoft Agent Framework?

Pridružite se strežniku Discord [Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) in spoznajte druge, ki se učijo, udeležite se uradnih ur ter dobite odgovore na vprašanja o svojih agentih umetne inteligence.
## Prejšnja lekcija

[Pomnilnik za agente umetne inteligence](../13-agent-memory/README.md)

## Naslednja lekcija

[Izdelava agentov za uporabo računalnika (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->