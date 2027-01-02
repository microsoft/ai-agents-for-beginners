# Raziskovanje ogrodja Microsoft Agent Framework

![Ogrodje Agent Framework](../../../translated_images/sl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Uvod

V tej lekciji bomo obravnavali:

- Razumevanje ogrodja Microsoft Agent Framework: ključne funkcije in vrednost  
- Raziskovanje ključnih konceptov ogrodja Microsoft Agent Framework
- Napredni vzorci MAF: poteki dela, vmesna programska oprema in pomnilnik

## Cilji učenja

Po koncu te lekcije boste znali:

- Z ogrodjem Microsoft Agent Framework ustvarjati agente umetne inteligence, pripravljene za produkcijsko okolje
- Uporabljati temeljne funkcije ogrodja Microsoft Agent Framework za svoje primere uporabe agentske umetne inteligence
- Uporabljati napredne vzorce, vključno s poteki dela, vmesno programsko opremo in opazljivostjo

## Vzorci kode 

Vzorci kode za [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) so v tem skladišču v datotekah `xx-python-agent-framework` in `xx-dotnet-agent-framework`.

## Razumevanje ogrodja Microsoft Agent Framework

![Uvod v ogrodje](../../../translated_images/sl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) je Microsoftovo poenoteno ogrodje za izdelavo agentov umetne inteligence. Ponuja prilagodljivost za obravnavo raznovrstnih primerov uporabe agentske umetne inteligence, ki jih srečujemo v produkcijskih in raziskovalnih okoljih, vključno z:

- **Orkestracijo zaporednih agentov** v primerih, ko so potrebni postopki, ki potekajo korak za korakom.
- **Sočasno orkestracijo** v primerih, ko morajo agenti naloge dokončati hkrati.
- **Orkestracijo skupinskega klepeta** v primerih, ko lahko agenti sodelujejo pri isti nalogi.
- **Orkestracijo s predajo** v primerih, ko si agenti predajajo nalogo, ko so posamezne podnaloge dokončane.
- **Magnetno orkestracijo** v primerih, ko upravljalni agent ustvari in spreminja seznam nalog ter usklajuje podagente pri dokončanju naloge.

Za uvajanje agentov umetne inteligence v produkcijsko okolje MAF vključuje tudi funkcije za:

- **Opazljivost** z uporabo OpenTelemetry, pri čemer Microsoftove nadzorne plošče Foundry spremljajo vsako dejanje agenta umetne inteligence, vključno s priklici orodij, koraki orkestracije, tokovi sklepanja in zmogljivostjo.
- **Varnost** z izvajanjem agentov neposredno v okolju Microsoft Foundry, ki vključuje varnostne mehanizme, kot so dostop na podlagi vlog, obravnava zasebnih podatkov in vgrajena varnost vsebine.
- **Zanesljivost**: niti agentov in poteke dela je mogoče začasno ustaviti, nadaljevati in obnoviti po napakah, kar omogoča daljše izvajanje procesov.
- **Nadzor**: podprti so poteki dela s človekom v zanki, pri katerih so naloge označene kot take, ki zahtevajo človeško odobritev.

Microsoft Agent Framework se osredotoča tudi na interoperabilnost, in sicer:

- **Neodvisnost od oblaka** – agenti se lahko izvajajo v vsebnikih, lokalno in v različnih oblakih.
- **Neodvisnost od ponudnika** – agente je mogoče ustvariti z želenim SDK-jem, vključno z Azure OpenAI in OpenAI.
- **Vključevanje odprtih standardov** – agenti lahko uporabljajo protokole, kot sta Agent-to-Agent(A2A) in Model Context Protocol (MCP), za odkrivanje in uporabo drugih agentov in orodij.
- **Vtičniki in povezovalniki** – povezati jih je mogoče s podatkovnimi storitvami in storitvami pomnilnika, kot so Microsoft Fabric, SharePoint, Pinecone in Qdrant.

Oglejmo si, kako se te funkcije uporabljajo pri nekaterih temeljnih konceptih ogrodja Microsoft Agent Framework.

Kodo ogrodja Microsoft Agent Framework zaženite lokalno, jo uvedite v Microsoft Foundry kot gostovanega agenta ali pa jo povežite z agentom Foundry prompt. Pri uporabi agenta prompt Foundry izvaja orkestracijo tega agenta; pri uvedbi gostovanega agenta pa orkestracijo upravlja vaša koda, Foundry pa poskrbi za gostovanje. Oglejte si [Pregled Microsoftovih vrst agentov v lekciji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), da ločite izbiro ogrodja od izbire izvajalnega okolja in gostovanja.

## Ključni koncepti ogrodja Microsoft Agent Framework

### Agenti

![Ogrodje Agent Framework](../../../translated_images/sl/agent-components.410a06daf87b4fef.webp)

**Ustvarjanje agentov**

Agent se ustvari tako, da določite storitev sklepanja (ponudnika LLM),
nabor navodil, ki naj jim agent umetne inteligence sledi, in dodeljeni `name`.
Pred zagonom teh primerov namestite odvisnosti tečaja in konfigurirajte projekt Microsoft Foundry
v skladu z [navodili za nastavitev tečaja](../00-course-setup/README.md).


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

Za samostojno končno točko Azure OpenAI si oglejte [primer Azure OpenAI iz lekcije 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework vključuje tudi dva odjemalca OpenAI. Razlikujeta se po tem, kateri
API kličeta:

• **`OpenAIChatClient`**: uporablja Responses API, novejši API, ki ga ta tečaj uporablja za agente in orodja.

• **`OpenAIChatCompletionClient`**: uporablja Chat Completions API, starejši API po načelu »pošlji sporočila, prejmi sporočilo«, ki ga še vedno uporabljajo številne obstoječe aplikacije.

V tem tečaju se oba odjemalca povežeta z uvedbo modela v Microsoft Foundry. Posredujte jima
`azure_endpoint` in `credential` z uporabo vrednosti `AZURE_OPENAI_ENDPOINT` in
`AZURE_OPENAI_DEPLOYMENT` iz [navodil za nastavitev tečaja](../00-course-setup/README.md):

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

Če niste prepričani, katero izbrati, izberite `OpenAIChatClient`. Vrednost `model` je
ime vaše uvedbe Foundry, zato zanjo velja
[urnik umika modelov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule),
ne pa urnik podjetja OpenAI.

Za končno točko Chat Completions, združljivo z OpenAI, določite njen osnovni URL in model.
Ta primer [MiniMax](https://platform.minimaxi.com/) zahteva tudi `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Za oddaljene agente, ki uporabljajo protokol A2A, si oglejte [primer A2A iz lekcije 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Zagon agentov**

Za celoten odgovor uporabite `agent.run()`. Če želite prejemati posodobitve sproti,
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

Vsak zagon agenta lahko vključuje tudi možnosti za prilagajanje parametrov, kot je `max_tokens`, ki ga agent uporablja, `tools`, ki jih agent lahko kliče, in celo samega `model`, uporabljenega za agenta.

To je uporabno v primerih, ko so za dokončanje uporabnikove naloge potrebni določeni modeli ali orodja.

**Orodja**

Orodja je mogoče določiti pri opredelitvi agenta:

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

pa tudi ob zagonu agenta:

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

**Vmesna programska oprema agenta**

Agenti za dokončanje uporabnikovih nalog uporabljajo orodja in LLM-je. V nekaterih primerih želimo izvajati dejanja ali jih spremljati med temi interakcijami. Vmesna programska oprema agentov nam to omogoča z:

*Vmesno programsko opremo funkcij*

Ta vmesna programska oprema omogoča izvajanje dejanja med agentom in funkcijo/orodjem, ki ga bo poklical. Uporabna je na primer, kadar želite beležiti klice funkcij.

V spodnji kodi `next` določa, ali naj se pokliče naslednja vmesna programska oprema ali dejanska funkcija.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Vmesno programsko opremo klepeta*

Ta vmesna programska oprema omogoča izvajanje dejanja ali beleženje med agentom in zahtevami, poslanimi LLM-ju.

Vsebuje pomembne informacije, kot je `messages`, ki se pošilja storitvi umetne inteligence.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Pomnilnik agenta**

V [lekciji o pomnilniku agentov](../13-agent-memory/README.md) ste spoznali, zakaj je pomnilnik pomemben:
agentu omogoča, da si zapomni, kaj ste mu povedali, zato vam tega ni treba ponavljati.
Microsoft Agent Framework ponuja tri gradnike za pomnilnik, pri čemer vsak
nadgrajuje prejšnjega. Ni vam treba uporabiti vseh treh hkrati. Začnite s sejami in
dodajte druge možnosti, ko jih vaš agent potrebuje.

*Kratkoročni pomnilnik s sejami*

**Seja** hrani zgodovino enega pogovora. Predstavljajte si jo kot beležnico, ki jo agent
uporablja med pogovorom z vami. Seje ste spoznali zgoraj, v razdelku Seje agentov:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Ničesar dodatnega vam ni treba nastaviti. Agent Framework namesto vas hrani sporočila v seji
z vgrajenim **ponudnikom zgodovine** (komponento, ki nalaga in shranjuje sporočila),
imenovanim `InMemoryHistoryProvider`. Ta beležnica obstaja samo toliko časa, kolikor se izvaja vaš program.

*Shranjevanje pogovora za pozneje*

Če želite pogovor nadaljevati po ponovnem zagonu aplikacije, shranite sejo in jo znova naložite.
`to_dict()` pretvori sejo, vključno z njeno zgodovino, v navadne podatke, ki jih lahko shranite kot JSON:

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

Agent lahko odgovori »Lizbona«, ker obnovljena seja še vedno vsebuje prejšnja
sporočila. V resnični aplikaciji bi običajno hranili shranjeno sejo vsakega uporabnika v zbirki podatkov,
ne pa v lokalni datoteki.

*Dolgoročni pomnilnik s ponudniki konteksta*

Včasih naj bi si agent zapomnil dejstvo tudi med *različnimi* pogovori, na primer
popotnikov najljubši sedež. Za to poskrbi **ponudnik konteksta**. To je majhen razred z
dvema kavloma, ki ju Agent Framework pokliče ob vsakem zagonu:

• **`before_run`**: izvede se pred klicem modela. Uporabite ga za dodajanje informacij, ki naj si jih agent zapomni, na primer »Ta popotnik ima raje sedež ob oknu«.

• **`after_run`**: izvede se po odgovoru modela. Uporabite ga za zaznavanje novih dejstev, ki jih je vredno ohraniti.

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

Če ga želite uporabiti, posredujte ponudnika v `as_agent()` skupaj z istim `client`, ki ste ga ustvarili na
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

Drugi zagon začne novo sejo, zato ne more videti prvega pogovora. Agent
kljub temu predlaga sedež ob oknu, ker je `before_run` dodal shranjeno preferenco
med navodila. Tudi seje še naprej delujejo kot prej: Agent Framework samodejno doda svoj
vgrajeni ponudnik zgodovine, razen če podate svojega.

V tem primeru se preference vseh uporabnikov hranijo v pomnilniku, kar je za učenje povsem ustrezno.
V resnični aplikaciji bi jih shranili v zbirko podatkov za vsakega uporabnika posebej. Na enak način lahko
priključite tudi že pripravljene storitve za pomnilnik. Izbirni paket `agent-framework-mem0` (v času pisanja
še v predizdajni različici) na primer ponuja `Mem0ContextProvider`, ki shranjuje spomine v
[Mem0](../13-agent-memory/README.md#mem0).

**Opazljivost agentov**

Opazljivost je pomembna za izdelavo zanesljivih in vzdrževanih sistemov agentske umetne inteligence. MAF se integrira z OpenTelemetry, ki omogoča sledenje in merjenje za boljšo opazljivost.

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

MAF ponuja vnaprej določene korake za dokončanje naloge, ki lahko vključujejo agente umetne inteligence kot komponente teh korakov.

Poteki dela so sestavljeni iz različnih komponent, ki omogočajo boljši nadzor poteka. Omogočajo tudi **orkestracijo več agentov** in **shranjevanje kontrolnih točk** za shranjevanje stanj poteka dela.

Temeljne komponente poteka dela so:

**Izvajalniki**

Izvajalniki prejmejo vhodna sporočila, opravijo dodeljene naloge in nato ustvarijo izhodno sporočilo. Tako potek dela napreduje proti dokončanju večje naloge. Izvajalniki so lahko agenti umetne inteligence ali logika po meri.

**Povezave**

Povezave določajo tok sporočil v poteku dela. Lahko so:

*Neposredne povezave* – preproste povezave ena proti ena med izvajalniki:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Pogojne povezave* – aktivirajo se, ko je izpolnjen določen pogoj. Če na primer hotelske sobe niso na voljo, lahko izvajalnik predlaga druge možnosti.

*Povezave switch-case* – sporočila usmerjajo k različnim izvajalnikom na podlagi določenih pogojev. Če ima na primer potnik prednostni dostop, se njegove naloge obravnavajo v drugem poteku dela.

*Povezave fan-out* – eno sporočilo pošljejo več ciljem.

*Povezave fan-in* – zberejo več sporočil različnih izvajalnikov in jih pošljejo enemu cilju.

**Dogodki**

Preverite `event.type` pri vsakem `WorkflowEvent`, da vidite, kaj se je zgodilo:

- `started` – izvajanje poteka dela se začne
- `output` – potek dela ustvari izhod v `event.data`
- `failed` – potek dela se konča z napako
- `executor_invoked` – izvajalnik začne obdelavo
- `executor_completed` – izvajalnik konča obdelavo
- `request_info` – izvajalnik zahteva vhodne podatke. Za pošiljanje odgovora uporabite `event.request_id`.

## Napredni vzorci MAF

Zgornji razdelki obravnavajo ključne koncepte ogrodja Microsoft Agent Framework. Pri izdelavi zahtevnejših agentov upoštevajte naslednje napredne vzorce:

- **Sestavljanje vmesne programske opreme**: za natančen nadzor nad vedenjem agentov povežite več upravljavcev vmesne programske opreme (beleženje, preverjanje pristnosti, omejevanje hitrosti) z uporabo vmesne programske opreme funkcij in klepeta.
- **Shranjevanje kontrolnih točk poteka dela**: uporabite dogodke poteka dela in serializacijo za shranjevanje in nadaljevanje dolgotrajnih procesov agentov.
- **Dinamična izbira orodij**: združite RAG nad opisi orodij z registracijo orodij v MAF, da za vsako poizvedbo ponudite samo ustrezna orodja.
- **Predaja med več agenti**: uporabite povezave poteka dela in pogojno usmerjanje za orkestracijo predaj med specializiranimi agenti.

## Gostovanje agentov LangChain / LangGraph v Microsoft Foundry

Microsoft Agent Framework je **interoperabilen z ogrodji** — niste omejeni na agente, napisane z MAF. Če že imate agenta, izdelanega z **LangChain** ali **LangGraph**, ga lahko zaženete kot **gostovani agent Microsoft Foundry**, tako da Foundry namesto vas upravlja izvajalno okolje, seje, skaliranje, identiteto in končne točke protokola, medtem ko logika vašega agenta ostane v LangGraphu.

To omogoča paket `langchain_azure_ai.agents.hosting`, ki izpostavi prevedeni graf LangGraph prek istih protokolov, kot jih uporabljajo gostovani agenti Foundry.

**1. Namestite dodatek za gostovanje:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatek `hosting` namesti knjižnice protokolov Foundry: `azure-ai-agentserver-responses` (končno točko `/responses`, združljivo z OpenAI) in `azure-ai-agentserver-invocations` (generično končno točko `/invocations`).

**2. Izberite protokol gostovanja:**

| Protokol | Razred gostitelja | Končna točka | Uporabite, kadar |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Želite klepet, združljiv z OpenAI, pretakanje, zgodovino odgovorov in povezovanje pogovorov — priporočena privzeta izbira za pogovorne agente. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrebujete obliko JSON po meri, končno točko v slogu spletnega kavlja ali ne-konverzacijsko obdelavo. |

Ker je **API Responses primarni API za razvoj agentov v Foundryju**, pri večini agentov začnite z `ResponsesHostServer`.

**3. Konfigurirajte spremenljivke okolja** (`az login` najprej, da se bo `DefaultAzureCredential` lahko avtenticiral):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Ko bo agent pozneje deloval kot gostovani agent v Foundryju, bo platforma samodejno dodala `FOUNDRY_PROJECT_ENDPOINT`.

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

Zaženite ga lokalno z `python main.py`, nato pa pošljite zahtevo Responses na `http://localhost:8088/responses`.

**Ključna vedenja:**

- **Pogovori**: Odjemalci nadaljujejo pogovor tako, da posredujejo `previous_response_id` ali ID `conversation`. Če je vaš graf preveden z odjemalnikom kontrolnih točk LangGraph, Foundry poveže stanje pogovora s kontrolno točko (v produkciji uporabite trajen odjemalnik kontrolnih točk; `MemorySaver` je primeren za lokalno testiranje).
- **Človek v zanki**: Če vaš graf uporablja LangGraph `interrupt()`, `ResponsesHostServer` prikaže čakajočo prekinitev kot element Responses `function_call` / `mcp_approval_request`, odjemalci pa nadaljujejo z ustreznim `function_call_output` / `mcp_approval_response`.
- **Namestitev v Foundry**: Ta lokalni primer `ResponsesHostServer` sam po sebi ni predloga za namestitev v Foundry. Za dejansko namestitev upoštevajte trenutni [hitri začetek za gostovane agente](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), izberite pot LangChain/LangGraph in uporabite vzdrževani [vzorec gostovanega agenta Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Za namestitev potrebujete vlogo **Foundry Project Manager** in dodatne predpogoje za projekt; pred zagotavljanjem virov preglejte predlogo.

Različica tega primera, ki jo je mogoče zagnati lokalno, je na voljo v datoteki [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Celoten vodič za gostovanje LangGrapha, vključno s protokolom Invocations, shemami zahtev po meri in odpravljanjem težav, si oglejte v članku [Gostovanje agentov LangGraph kot gostovanih agentov Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Vzorci kode 

Vzorci kode za Microsoft Agent Framework so v tem skladišču v datotekah `xx-python-agent-framework` in `xx-dotnet-agent-framework`.

## Imate še vprašanja o Microsoft Agent Framework?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kjer se lahko srečate z drugimi učenci, udeležite uradnih ur in dobite odgovore na vprašanja o svojih agentih UI.
## Prejšnja lekcija

[Pomnilnik za agente UI](../13-agent-memory/README.md)

## Naslednja lekcija

[Izdelava agentov za uporabo računalnika (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->