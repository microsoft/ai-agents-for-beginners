# Microsoft Agent Frameworkiga tutvumine

![Agent Framework](../../../translated_images/et/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Microsoft Agent Frameworki mõistmine: põhifunktsioonid ja väärtus  
- Microsoft Agent Frameworki põhimõistetega tutvumine
- MAF-i täiustatud mustrid: töövood, vahekihtvara ja mälu

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

- luua Microsoft Agent Frameworki abil tootmiskeskkonnaks valmis tehisintellekti agente
- rakendada Microsoft Agent Frameworki põhifunktsioone oma agentsete kasutusjuhtude lahendamisel
- kasutada täiustatud mustreid, sealhulgas töövooge, vahekihtvara ja jälgitavust

## Koodinäited 

Koodinäited [Microsoft Agent Frameworki (MAF-i)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) leiate sellest hoidlast `xx-python-agent-framework` ja `xx-dotnet-agent-framework` failid.

## Microsoft Agent Frameworki mõistmine

![Raamistiku tutvustus](../../../translated_images/et/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) on Microsofti ühtne raamistik tehisintellekti agentide loomiseks. See pakub paindlikkust mitmesuguste agentsete kasutusjuhtude lahendamiseks nii tootmiskeskkondades kui ka teadustöös, sealhulgas:

- **Järjestikune agentide orkestreerimine** olukordades, kus on vaja sammhaaval töövooge.
- **Samaaegne orkestreerimine** olukordades, kus agendid peavad ülesandeid täitma samal ajal.
- **Grupivestluse orkestreerimine** olukordades, kus agendid saavad ühe ülesande kallal koostööd teha.
- **Üleandmise orkestreerimine** olukordades, kus agendid annavad ülesande üksteisele üle, kui alamülesanded on täidetud.
- **Magnetiline orkestreerimine** olukordades, kus haldusagent loob ja muudab ülesannete loendit ning koordineerib alamagentide tööd ülesande täitmiseks.

Tehisintellekti agentide tootmiskeskkonda viimiseks sisaldab MAF ka järgmisi funktsioone:

- **Jälgitavus** OpenTelemetry kasutamise kaudu, mis võimaldab jälgida kõiki tehisintellekti agendi toiminguid, sealhulgas tööriistade väljakutseid, orkestreerimisetappe ja arutluskäike, ning jälgida jõudlust Microsoft Foundry armatuurlaudade kaudu.
- **Turvalisus** agentide Microsoft Foundrys loomulikul viisil majutamise kaudu; see hõlmab turbekontrolle, nagu rollipõhine juurdepääs, privaatsete andmete käsitlemine ja sisseehitatud sisuturve.
- **Töökindlus** agendiseansse ja töövooge saab peatada, jätkata ning tõrgetest taastada, mis võimaldab pikema kestusega protsesse.
- **Juhtimine** toetatud on inimese osalusega töövood, kus ülesanded märgitakse inimese heakskiitu vajavaks.

Microsoft Agent Framework keskendub ka koostalitlusvõimele, võimaldades järgmist:

- **Pilvepakkujast sõltumatus** - Agendid saavad töötada konteinerites, kohapealsetes keskkondades ja eri pilvedes.
- **Teenusepakkujast sõltumatus** - Agente saab luua eelistatud SDK abil, sealhulgas Azure OpenAI ja OpenAI kaudu.
- **Avatud standardite integreerimine** - Agendid saavad kasutada protokolle, näiteks Agent-to-Agent(A2A) ja Model Context Protocol (MCP) teiste agentide ja tööriistade leidmiseks ning kasutamiseks.
- **Pistikprogrammid ja konnektorid** - Ühendusi saab luua andme- ja mäluteenustega, näiteks Microsoft Fabricu, SharePointi, Pinecone'i ja Qdrantiga.

Vaatame, kuidas neid funktsioone rakendatakse Microsoft Agent Frameworki mõningate põhimõistete juures.

Käivita Microsoft Agent Frameworki kood kohalikult, juuruta see Microsoft Foundrys majutatud agendina või ühenda Foundry prompt-agendiga. Prompt-agendi kasutamisel käitab Foundry selle agendi orkestreerimist; majutatud agendi juurutamisel juhib orkestreerimist sinu kood, samal ajal kui Foundry haldab majutust. Vaata [Microsofti agenditüüpide kiiret ülevaadet 2. õppetunnis](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) et eristada raamistiku valikut käitus- ja majutusvalikutest.

## Microsoft Agent Frameworki põhimõisted

### Agendid

![Agent Framework](../../../translated_images/et/agent-components.410a06daf87b4fef.webp)

**Agentide loomine**

Agendi loomiseks tuleb määratleda järeldusteenus (LLM-i pakkuja),
tehisintellekti agendile järgitavate juhiste kogum ja määratud `name`.
Paigalda kursuse sõltuvused ja konfigureeri oma Microsoft Foundry projekt
kasutades [kursuse seadistusjuhendit](../00-course-setup/README.md) enne
nende näidete käivitamist.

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

Eraldiseisva Azure OpenAI lõpp-punkti kohta vaata [2. õppetunni Azure OpenAI näidet](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework sisaldab ka kahte OpenAI klienti. Nende erinevus seisneb selles, millist
API-t nad kasutavad:

• **`OpenAIChatClient`**: Kasutab Responses API-t, uuemat API-t, mida see kursus kasutab agentide ja tööriistade jaoks.

• **`OpenAIChatCompletionClient`**: Kasutab Chat Completions API-t, vanemat API-t stiilis „saada sõnumid, saa sõnum vastu”, mida kasutavad endiselt paljud olemasolevad rakendused.

Selles kursuses ühenduvad mõlemad kliendid Microsoft Foundry mudelijuurutusega. Edasta neile
need `azure_endpoint` ja `credential`, kasutades `AZURE_OPENAI_ENDPOINT` ja
`AZURE_OPENAI_DEPLOYMENT` väärtusi, mille leiad [kursuse seadistusjuhendist](../00-course-setup/README.md):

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

Kui sa pole kindel, kumba valida, kasuta `OpenAIChatClient`. Väärtus `model` on sinu Foundry juurutuse
nimi, seega järgib see
[Foundry mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
mitte OpenAI oma.

OpenAI-ga ühilduva Chat Completionsi lõpp-punkti jaoks määra selle baasaadress ja mudel.
See [MiniMaxi](https://platform.minimaxi.com/) näide nõuab ka `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A-protokolli kasutavate kaugagentide kohta vaata [11. õppetunni A2A näidet](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agentide käitamine**

Kasuta `agent.run()` täieliku vastuse saamiseks. Uuenduste saabumisel kättesaamiseks
korda läbi `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Iga agendi käitamise valikutega saab kohandada ka selliseid parameetreid nagu `max_tokens` agendi kasutatav `tools` agendi kutsutavad tööriistad ja isegi `model` agendi enda jaoks kasutatav

See on kasulik olukordades, kus kasutaja ülesande täitmiseks on vaja kindlaid mudeleid või tööriistu.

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

kui ka agendi käitamisel:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agendiseansid**

Kasuta `agent.create_session()` ja edasta sama seanss igale käitamisele, et säilitada
vestluse olek käikude vahel. Seansita käitamine ei jaga konteksti
hilisema käitamisega.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Seejärel saad seansi hilisemaks kasutamiseks serialiseerida:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agendi vahekihtvara**

Agendid suhtlevad kasutaja ülesannete täitmiseks tööriistade ja LLM-idega. Teatud olukordades soovime nende tegevuste vahel midagi käivitada või jälgida. Agendi vahekihtvara võimaldab seda järgmiselt:

*Funktsioonide vahekihtvara*

See vahekihtvara võimaldab käivitada toimingu agendi ja tema kutsutava funktsiooni/tööriista vahel. Näiteks saab seda kasutada funktsioonikutse logimiseks.

Allolevas koodis `next` määratakse, kas kutsuda järgmine vahekihtvara või tegelik funktsioon.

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

*Vestluse vahekihtvara*

See vahekihtvara võimaldab käivitada või logida toimingu agendi ja LLM-ile saadetavate päringute vahel.

See sisaldab olulist teavet, näiteks `messages` mida tehisintellekti teenusele saadetakse.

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

**Agendi mälu**

Õppetunnis [Agendi mälu](../13-agent-memory/README.md)nägid, miks mälu on oluline:
see võimaldab agendil sinu öeldut meeles pidada, nii et sa ei pea ennast kordama.
Microsoft Agent Framework pakub mälu jaoks kolme ehitusplokki ja igaüks neist
põhineb eelmisel. Sa ei pea kõiki kolme korraga kasutama. Alusta seanssidest ja
lisa ülejäänud siis, kui su agent neid vajab.

*Lühiajaline mälu seanssidega*

Üks **seanss** salvestab ühe vestluse ajaloo. Mõtle sellest kui märkmikust, mida agent
vestluse ajal kasutab. Seanssidega tutvusid ülal jaotises „Agendiseansid”:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Midagi pole vaja täiendavalt seadistada. Agent Framework hoiab sõnumeid seansis sinu eest,
kasutades sisseehitatud **ajaloo pakkujat** (ehk komponenti, mis laadib ja salvestab sõnumeid,)
nimega `InMemoryHistoryProvider`. See märkmik säilib ainult programmi käitamise ajal.

*Vestluse hilisemaks salvestamine*

Vestluse jätkamiseks pärast rakenduse taaskäivitamist salvesta seanss ja laadi see uuesti.
`to_dict()` teisendab seansi koos selle ajalooga lihtandmeteks, mida saad JSON-ina salvestada:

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

Agent saab vastata „Lissabon”, sest taastatud seansis on varasemad sõnumid alles.
Tavaliselt salvestaks päris rakendus iga kasutaja jaoks seansi andmebaasi, mitte kohalikku
faili.

*Pikaajaline mälu konteksti pakkujatega*

Mõnikord peaks agent mõne fakti meeles pidama ka *eri* vestluste vältel, näiteks
reisija eelistatud istekohta. Seda haldab **konteksti pakkuja** . See on väike klass, millel on
kaks konksu, mida Agent Framework igal käitamisel kutsub:

• **`before_run`**: Käivitub enne mudeli väljakutset. Kasuta seda selle lisamiseks, mida agent peaks meeles pidama, näiteks „See reisija eelistab aknaalust kohta”.

• **`after_run`**: Käivitub pärast mudeli vastust. Kasuta seda uute meelespidamist väärivate faktide tuvastamiseks.

Siin on lihtne pakkuja, mis jätab meelde üht tüüpi eelistuse:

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

Selle kasutamiseks edasta pakkuja `as_agent()` sama `client` abil, mille lõid selle õppetunni
alguses:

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

Teine käitamine algab uue seansiga, mistõttu ei saa see esimest vestlust näha. Agent
soovitab siiski aknaalust kohta, sest `before_run` lisab salvestatud eelistuse
oma juhiste hulka. Seansid toimivad endiselt nagu varemgi: Agent Framework lisab
sisseehitatud ajaloo pakkuja automaatselt, kui sa enda oma ei määra.

See näide hoiab kõigi kasutajate eelistusi mälus, mis sobib õppimiseks.
Päris rakenduses salvestaksid need iga kasutaja jaoks eraldi andmebaasi. Valmismäluteenused ühenduvad
samamoodi. Näiteks valikuline `agent-framework-mem0` pakett (eelversioon,
mis oli kirjutamise ajal saadaval,) pakub `Mem0ContextProvider`, mis salvestab mälestused teenusesse
[Mem0](../13-agent-memory/README.md#mem0).

**Agendi jälgitavus**

Jälgitavus on oluline töökindlate ja hooldatavate agentsete süsteemide loomisel. MAF integreerub OpenTelemetryga, et pakkuda parema jälgitavuse tagamiseks jälgi ja mõõdikuid.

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

MAF pakub töövooge ehk ette määratletud samme ülesande täitmiseks, mille komponentidena kasutatakse tehisintellekti agente.

Töövood koosnevad eri komponentidest, mis võimaldavad töövoogu paremini juhtida. Töövood võimaldavad ka **mitme agendi orkestreerimist** ja **kontrollpunkte** töövoo olekute salvestamiseks.

Töövoo põhikomponendid on järgmised:

**Täiturid**

Täiturid võtavad vastu sisendsõnumeid, täidavad neile määratud ülesandeid ja väljastavad seejärel sõnumi. Nii liigub töövoog suurema ülesande täitmise suunas edasi. Täiturid võivad olla tehisintellekti agendid või kohandatud loogika.

**Servad**

Servi kasutatakse töövoos sõnumite liikumise määramiseks. Need võivad olla järgmised:

*Otseühendusega servad* - Lihtsad üks-ühele ühendused täiturite vahel:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Tingimuslikud servad* - Aktiveeruvad pärast teatud tingimuse täitumist. Näiteks kui hotellitoad on täis, võib täitur soovitada muid võimalusi.

*Valiklausega servad* - Suunavad sõnumid määratletud tingimuste alusel eri täituritele. Näiteks võidakse reisikliendi ülesanded suunata teise töövoogu, kui tal on eelisjuurdepääs.

*Hargnevad servad* - Saadavad ühe sõnumi mitmele sihtmärgile.

*Koondavad servad* - Koguvad eri täituritelt mitu sõnumit ja saadavad need ühele sihtmärgile.

**Sündmused**

Kontrolli `event.type` iga `WorkflowEvent` juures, mis juhtus:

- `started` - Töövoo käivitamine algab
- `output` - Töövoog väljastab tulemuse `event.data`
- `failed` - Töövoog lõpeb tõrkega
- `executor_invoked` - Täitur alustab töötlemist
- `executor_completed` - Täitur lõpetab töötlemise
- `request_info` - Täitur küsib sisendit. Kasuta vastuse saatmiseks `event.request_id` .

## MAF-i täiustatud mustrid

Eelnevad jaotised käsitlesid Microsoft Agent Frameworki põhimõisteid. Keerukamate agentide loomisel tasub kaaluda järgmisi täiustatud mustreid:

- **Vahekihtvara ühendamine**: Ühenda mitu vahekihtvara töötlejat ahelaks (logimine, autentimine ja päringupiirangud) kasutades funktsioonide ja vestluse vahekihtvara agendi käitumise täpseks juhtimiseks.
- **Töövoo kontrollpunktid**: Kasuta töövoosündmusi ja serialiseerimist pikaajaliste agendiprotsesside salvestamiseks ja jätkamiseks.
- **Dünaamiline tööriistavalik**: Ühenda tööriistakirjeldustel põhinev RAG MAF-i tööriistade registreerimisega, et esitada iga päringu jaoks ainult asjakohased tööriistad.
- **Mitme agendi üleandmine**: Kasuta töövoo servi ja tingimuslikku suunamist spetsialiseeritud agentide vaheliste üleandmiste orkestreerimiseks.

## LangChaini majutamine / LangGraphi agentide majutamine Microsoft Foundrys

Microsoft Agent Framework on **raamistikega koostalitlusvõimeline** — te ei ole piiratud MAF-iga loodud agentidega. Kui teil on juba **LangChaini** või **LangGraphiga** loodud agent, saate seda käitada **Microsoft Foundry hostitud agendina**, nii et Foundry haldab teie eest käituskeskkonda, seansse, skaleerimist, identiteeti ja protokolli lõpp-punkte, samal ajal kui agendi loogika jääb LangGraphi.

Seda võimaldab pakett `langchain_azure_ai.agents.hosting`, mis teeb kompileeritud LangGraphi graafi kättesaadavaks samade protokollide kaudu, mida kasutavad Foundry hostitud agendid.

**1. Installige majutuse lisapakett:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Lisapakett `hosting` installib Foundry protokolliteegid: `azure-ai-agentserver-responses` (OpenAI-ga ühilduva `/responses` lõpp-punkti) ja `azure-ai-agentserver-invocations` (üldise `/invocations` lõpp-punkti).

**2. Valige majutusprotokoll:**

| Protokoll | Hostiklass | Lõpp-punkt | Kasutage siis, kui |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Soovite OpenAI-ga ühilduvat vestlust, voogedastust, vastuste ajalugu ja vestluste sidumist — see on vestlusagentide jaoks soovitatav vaikevalik. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Vajate kohandatud JSON-kuju, veebikonksulaadset lõpp-punkti või mittevestluslikku töötlemist. |

Kuna **Responses API on Foundry agentide arendamise peamine API**, alustage enamiku agentide puhul valikuga `ResponsesHostServer`.

**3. Seadistage keskkonnamuutujad** (kõigepealt `az login`, et `DefaultAzureCredential` saaks autentida):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kui agenti hiljem Foundrys hostitud agendina käitatakse, lisab platvorm `FOUNDRY_PROJECT_ENDPOINT` automaatselt.

**4. Tehke LangGraphi agent Responses-protokolli kaudu kättesaadavaks:**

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

Käivitage see kohalikult käsuga `python main.py` ja saatke seejärel päring Responses-protokolli kaudu aadressile `http://localhost:8088/responses`.

**Põhikäitumine:**

- **Vestlused**: Kliendid jätkavad vestlust, edastades `previous_response_id` või ID `conversation`. Kui teie graaf on kompileeritud LangGraphi kontrollpunktide halduriga, seostab Foundry vestluse oleku kontrollpunktiga (kasutage tootmiskeskkonnas püsivat kontrollpunktide haldurit; `MemorySaver` sobib kohalikuks testimiseks).
- **Inimene ahelas**: Kui teie graaf kasutab LangGraphi `interrupt()`-i, kuvab `ResponsesHostServer` ootel katkestuse Responses-i üksusena `function_call` / `mcp_approval_request` ja kliendid jätkavad tööd vastava `function_call_output` / `mcp_approval_response` abil.
- **Foundrysse juurutamine**: See kohalik näide `ResponsesHostServer` ei ole iseenesest Foundry juurutusmall. Tegelikuks juurutamiseks järgige praegust [hostitud agendi kiirkäivituse juhendit](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), valige selle LangChaini/LangGraphi juhis ja kasutage hallatavat [Foundry hostitud agendi näidet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Juurutamiseks on vaja **Foundry Project Manageri** rolli ja täiendavaid projekti eeltingimusi; vaadake mall enne ressursside ettevalmistamist üle.

Selle näite käivitatav kohalik versioon asub failis [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Täieliku LangGraphi majutuse juhendi, sealhulgas Invocations-protokolli, kohandatud päringuskeemide ja tõrkeotsingu kohta vaadake juhendit [LangGraphi agentide majutamine Foundry hostitud agentidena](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Koodinäited 

Microsoft Agent Frameworki koodinäited leiate sellest hoidlast failidest `xx-python-agent-framework` ja `xx-dotnet-agent-framework`.

## Kas teil on Microsoft Agent Frameworki kohta veel küsimusi?

Liituge [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D), et kohtuda teiste õppijatega, osaleda konsultatsiooniaegadel ja saada vastuseid oma tehisintellekti agentidega seotud küsimustele.
## Eelmine õppetund

[Tehisintellekti agentide mälu](../13-agent-memory/README.md)

## Järgmine õppetund

[Arvuti kasutamise agentide loomine (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->