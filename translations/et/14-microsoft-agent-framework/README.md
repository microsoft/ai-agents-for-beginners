# Microsoft Agent Frameworkiga tutvumine

![Agent Framework](../../../translated_images/et/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Microsoft Agent Frameworki mõistmine: põhifunktsioonid ja väärtus  
- Microsoft Agent Frameworki põhimõistetega tutvumine
- MAF-i täiustatud mustrid: töövood, vahevara ja mälu

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

- luua Microsoft Agent Frameworki abil tootmiskõlblikke tehisintellekti agente
- rakendada Microsoft Agent Frameworki põhifunktsioone oma agentsete kasutusjuhtude puhul
- kasutada täiustatud mustreid, sealhulgas töövooge, vahevara ja jälgitavust

## Koodinäited 

Koodinäited [Microsoft Agent Frameworki (MAF-i)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) leiad sellest hoidlast failidest `xx-python-agent-framework` ja `xx-dotnet-agent-framework` .

## Microsoft Agent Frameworki mõistmine

![Frameworki tutvustus](../../../translated_images/et/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) on Microsofti ühtne raamistik tehisintellekti agentide loomiseks. See pakub paindlikkust, et lahendada väga erinevaid agentseid kasutusjuhtusid nii tootmis- kui ka teaduskeskkondades, sealhulgas järgmisi:

- **Agentide järjestikune orkestreerimine** juhtudel, kus on vaja samm-sammulisi töövooge.
- **Samaaegne orkestreerimine** juhtudel, kus agendid peavad ülesandeid täitma samal ajal.
- **Grupivestluse orkestreerimine** juhtudel, kus agendid saavad ühe ülesande kallal koostööd teha.
- **Üleandmise orkestreerimine** juhtudel, kus agendid annavad ülesande üksteisele üle, kui alamülesanded on täidetud.
- **Magnetiline orkestreerimine** juhtudel, kus halduragent loob ja muudab ülesannete loendit ning koordineerib alamagentide tööd ülesande täitmiseks.

Tehisintellekti agentide tootmiskeskkonnas kasutamiseks sisaldab MAF ka järgmisi funktsioone:

- **Jälgitavus** OpenTelemetry abil, mille kaudu jälgitakse tehisintellekti agendi iga tegevust, sealhulgas tööriistade väljakutseid, orkestreerimise etappe ja arutluskäike, ning jõudlust Microsoft Foundry juhtpaneelide kaudu.
- **Turvalisus** agentide natiivse majutamisega Microsoft Foundrys, mis hõlmab turvakontrolle, nagu rollipõhine juurdepääs, privaatsete andmete käsitlemine ja sisseehitatud sisuturvalisus.
- **Töökindlus** kuna agendilõimi ja töövooge saab peatada, jätkata ja vigadest taastada, mis võimaldab pikema kestusega protsesse.
- **Juhtimine** kuna toetatud on inimese kaasamisega töövood, kus ülesanded märgitakse inimkinnitust vajavaks.

Microsoft Agent Framework keskendub ka koostalitlusvõimele, võimaldades järgmist:

- **Pilveagnostilisus** - Agendid saavad töötada konteinerites, kohapeal ja mitmes eri pilves.
- **Teenusepakkujaagnostilisus** - Agente saab luua eelistatud SDK abil, sealhulgas Azure OpenAI ja OpenAI kaudu.
- **Avatud standardite lõimimine** - Agendid saavad kasutada protokolle, nagu Agent-to-Agent(A2A) ja Model Context Protocol (MCP) teiste agentide ja tööriistade leidmiseks ning kasutamiseks.
- **Pistikprogrammid ja konnektorid** - Ühenduse saab luua andme- ja mäluteenustega, nagu Microsoft Fabric, SharePoint, Pinecone ja Qdrant.

Vaatame, kuidas neid funktsioone rakendatakse mõne Microsoft Agent Frameworki põhimõiste puhul.

Käivita Microsoft Agent Frameworki kood kohalikult, juuruta see Microsoft Foundrys majutatud agendina või ühenda see Foundry prompt-agendiga. Prompt-agendi kasutamisel käitab Foundry selle agendi orkestreerimist; majutatud agendi juurutamisel juhib orkestreerimist sinu kood, samal ajal kui Foundry haldab majutamist. Vaata [õppetunni 02 ülevaadet Microsofti agenditüüpidest](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) et eristada raamistiku valikut käituskeskkonna ja majutamise valikutest.

## Microsoft Agent Frameworki põhimõisted

### Agendid

![Agent Framework](../../../translated_images/et/agent-components.410a06daf87b4fef.webp)

**Agentide loomine**

Agendi loomisel määratletakse järeldusteenus (LLM-i pakkuja),
tehisintellekti agendi järgitavate juhiste kogum ning määratakse `name`.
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

Agent Framework sisaldab ka kaht OpenAI klienti. Need erinevad selle poolest, millist
API-t nad kasutavad:

• **`OpenAIChatClient`**: Kasutab Responses API-t, uuemat API-t, mida see kursus kasutab agentide ja tööriistade jaoks.

• **`OpenAIChatCompletionClient`**: Kasutab Chat Completions API-t, vanemat API-t stiilis „saada sõnumid, saa sõnum tagasi“, mida paljud olemasolevad rakendused endiselt kasutavad.

Sellel kursusel ühenduvad mõlemad kliendid Microsoft Foundry mudelijuurutusega. Edasta
neile `azure_endpoint` ja `credential`, kasutades `AZURE_OPENAI_ENDPOINT` ja
`AZURE_OPENAI_DEPLOYMENT` väärtusi, mis pärinevad [kursuse seadistusjuhendist](../00-course-setup/README.md):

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

Kui sa pole kindel, kumba valida, vali `OpenAIChatClient`. `model` väärtus on sinu Foundry juurutuse
nimi, seega kehtib sellele
[Foundry mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
mitte OpenAI oma.

OpenAI-ga ühilduva Chat Completionsi lõpp-punkti jaoks määra selle baasaadress ja mudel.
See [MiniMaxi](https://platform.minimaxi.com/) näide nõuab samuti `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A-protokolli kasutavate kaugagentide kohta vaata [11. õppetunni A2A näidet](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agentide käitamine**

Kasuta `agent.run()` täieliku vastuse saamiseks. Saabuvate uuenduste vastuvõtmiseks
käi läbi `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Iga agendi käitamise jaoks saab määrata ka suvandeid, et kohandada selliseid parameetreid nagu `max_tokens` agendi kasutatav `tools` agendi kutsutavad tööriistad ja isegi `model` agendi enda kasutatav mudel.

See on kasulik juhul, kui kasutaja ülesande täitmiseks on vaja kindlaid mudeleid või tööriistu.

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

Kasuta `agent.create_session()` ja edasta igale käitamisele sama seanss, et säilitada
vestluse olek voorude vahel. Seansita käitamine ei jaga konteksti
järgmise käitamisega.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Seejärel saad seansi serialiseerida, et see hilisemaks kasutamiseks salvestada:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agendi vahevara**

Agendid suhtlevad kasutaja ülesannete täitmiseks tööriistade ja LLM-idega. Teatud juhtudel soovime nende suhtluste vahele tegevusi lisada või neid jälgida. Agendi vahevara võimaldab seda teha järgmiselt:

*Funktsioonide vahevara*

See vahevara võimaldab teha toimingu agendi ja funktsiooni/tööriista vahel, mida agent kutsub. Näiteks võib seda kasutada funktsioonikutsete logimiseks.

Allolevas koodis `next` määrab, kas kutsuda järgmine vahevara või tegelik funktsioon.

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

See vahevara võimaldab teha toimingu või logida seda agendi ja LLM-ile saadetavate päringute vahel.

See sisaldab olulist teavet, näiteks `messages` teavet, mis saadetakse tehisintellekti teenusele.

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

Õppetunnis [Agendi mälu](../13-agent-memory/README.md)said teada, miks mälu oluline on:
see võimaldab agendil meeles pidada, mida talle ütlesid, nii et sa ei pea end kordama.
Microsoft Agent Framework pakub mälu jaoks kolme ehitusplokki ning iga järgmine
põhineb eelmisel. Sa ei pea kõiki kolme korraga kasutama. Alusta seanssidest ja
lisa teised siis, kui sinu agent neid vajab.

*Lühiajaline mälu seanssidega*

Üks **seanss** sisaldab ühe vestluse ajalugu. Mõtle sellest kui märkmikust, mida agent
vestluse ajal kasutab. Seanssidega tutvusid eespool jaotises „Agendiseansid“:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Midagi lisaks seadistada pole vaja. Agent Framework hoiab sõnumeid seansis sinu eest
sisseehitatud **ajaloo pakkuja** (abil, mis laadib ja salvestab sõnumeid)
nimega `InMemoryHistoryProvider`. See märkmik kestab ainult seni, kuni sinu programm töötab.

*Vestluse hilisemaks salvestamine*

Vestluse jätkamiseks pärast rakenduse taaskäivitamist salvesta seanss ja laadi see uuesti.
`to_dict()` teisendab seansi koos ajalooga lihtandmeteks, mida saad JSON-ina salvestada:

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

Agent saab vastata „Lissabon“, sest taastatud seansis on varasemad
sõnumid endiselt alles. Päris rakendus salvestaks tavaliselt iga kasutaja seansi eraldi andmebaasi, mitte kohalikku faili.
andmebaasi, mitte kohalikku faili.

*Pikaajaline mälu kontekstipakkujatega*

Mõnikord peaks agent fakti mäletama ka *eri* vestluste vältel, näiteks
reisija lemmikkohta. Sellega tegeleb **kontekstipakkuja** . See on väike klass, millel on
kaks haaki, mida Agent Framework kutsub iga käitamise ajal:

• **`before_run`**: Käivitub enne mudeli kutsumist. Kasuta seda, et lisada teave, mida agent peaks meeles pidama, näiteks „See reisija eelistab aknaalust kohta“.

• **`after_run`**: Käivitub pärast mudeli vastust. Kasuta seda uute talletamist väärivate faktide leidmiseks.

Siin on väike pakkuja, mis jätab meelde üht tüüpi eelistuse:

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

Selle kasutamiseks edasta pakkuja `as_agent()` koos sama `client` objektiga, mille lõid
selle õppetunni alguses:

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

Teine käitamine algab uue seansiga, seega ei näe see esimest vestlust. Agent
soovitab siiski aknaalust kohta, sest `before_run` lisas salvestatud eelistuse
oma juhistesse. Seansid toimivad ka edaspidi nagu varem: Agent Framework lisab automaatselt sisseehitatud ajaloo pakkuja, kui sa ei määra enda oma.
kui sa ei määra enda oma.

See näide hoiab kõigi kasutajate eelistusi mälus, mis sobib õppimiseks.
Päris rakenduses salvestaksid need kasutajapõhiselt andmebaasi. Valmis mäluteenused ühendatakse
samamoodi. Näiteks valikuline `agent-framework-mem0` pakett (eelväljalase
selle kirjutamise ajal) pakub `Mem0ContextProvider`, mis salvestab mälestused teenusesse
[Mem0](../13-agent-memory/README.md#mem0).

**Agendi jälgitavus**

Jälgitavus on usaldusväärsete ja hooldatavate agentsete süsteemide loomisel oluline. MAF integreerub OpenTelemetryga, et pakkuda jälgi ja mõõdikuid ning parandada jälgitavust.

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

MAF pakub eelmääratletud töövooge ülesande täitmiseks; nende etappide osadena kasutatakse tehisintellekti agente.

Töövood koosnevad eri komponentidest, mis võimaldavad juhtvoogu paremini hallata. Töövood võimaldavad ka **mitme agendi orkestreerimist** ja **kontrollpunktide loomist** töövoo olekute salvestamiseks.

Töövoo põhikomponendid on järgmised:

**Täitjad**

Täitjad võtavad vastu sisendsõnumeid, täidavad neile määratud ülesandeid ja väljastavad seejärel väljundsõnumi. Nii liigub töövoog edasi suurema ülesande täitmise suunas. Täitjad võivad olla tehisintellekti agendid või kohandatud loogika.

**Servad**

Servade abil määratakse sõnumite liikumine töövoos. Need võivad olla järgmised:

*Otseservad* - Lihtsad üks-ühele ühendused täitjate vahel:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Tingimuslikud servad* - Aktiveeruvad pärast teatud tingimuse täitumist. Näiteks kui hotellitoad pole saadaval, võib täitja soovitada muid võimalusi.

*Valiku-servad* - Suunavad sõnumid määratud tingimuste alusel eri täitjatele. Näiteks kui reisijal on prioriteetne juurdepääs, võib tema ülesanded suunata teise töövoogu.

*Hargnemisservad* - Saadavad ühe sõnumi mitmele sihtmärgile.

*Koondservad* - Koguvad mitmelt täitjalt sõnumeid ja saadavad need ühele sihtmärgile.

**Sündmused**

Töövoogude parema jälgitavuse tagamiseks pakub MAF täitmise ajal sisseehitatud sündmusi, sealhulgas järgmisi:

- `WorkflowStartedEvent`  - Töövoo käivitamine algab
- `WorkflowOutputEvent` - Töövoog väljastab tulemuse
- `WorkflowErrorEvent` - Töövoos tekib tõrge
- `ExecutorInvokeEvent`  - Täitja alustab töötlemist
- `ExecutorCompleteEvent`  - Täitja lõpetab töötlemise
- `RequestInfoEvent` - Päring saadetakse

## MAF-i täiustatud mustrid

Eespool käsitlesime Microsoft Agent Frameworki põhimõisteid. Keerukamate agentide loomisel tasub kaaluda järgmisi täiustatud mustreid:

- **Vahevara koostamine**: Ahelda mitu vahevara töötlejat (logimine, autentimine ja päringusageduse piiramine) kasutades funktsioonide ja vestluse vahevara, et agendi käitumist täpsemalt juhtida.
- **Töövoo kontrollpunktide loomine**: Kasuta töövoo sündmusi ja serialiseerimist, et salvestada ja jätkata pika kestusega agendiprotsesse.
- **Dünaamiline tööriistavalik**: Ühenda tööriistakirjelduste põhjal tehtav RAG MAF-i tööriistade registreerimisega, et kuvada iga päringu jaoks ainult asjakohased tööriistad.
- **Mitme agendi üleandmine**: Kasuta töövoo servi ja tingimuslikku suunamist, et orkestreerida spetsialiseeritud agentide vahelisi üleandmisi.

## LangChaini majutamine / LangGraphi agentide majutamine Microsoft Foundrys

Microsoft Agent Framework on **raamistikega ühilduv** — sa ei pea piirduma MAF-iga loodud agentidega. Kui sul on juba agent, mis on loodud **LangChain** või **LangGraph**, saad selle käitada kui **Microsoft Foundry hostitud agenti** nii et Foundry haldab sinu eest käituskeskkonda, seansse, skaleerimist, identiteeti ja protokolli lõpp-punkte, samal ajal kui sinu agendi loogika jääb LangGraphi.

Selleks kasutatakse `langchain_azure_ai.agents.hosting` paketti, mis võimaldab kasutada kompileeritud LangGraphi graafi samade protokollide kaudu, mida kasutavad Foundry hostitud agendid.

**1. Paigalda hostimise lisapakett:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Paketi `hosting` lisapakett paigaldab Foundry protokolliteegid: `azure-ai-agentserver-responses` (OpenAI-ga ühilduva `/responses` lõpp-punkti) ja `azure-ai-agentserver-invocations` (üldise `/invocations` lõpp-punkti).

**2. Vali hostimisprotokoll:**

| Protokoll | Hostiklass | Lõpp-punkt | Kasutusjuht |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Kui soovid OpenAI-ga ühilduvat vestlust, voogedastust, vastuste ajalugu ja vestluse lõimestamist — soovitatav vaikevalik vestlusagentide jaoks. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Kui vajad kohandatud JSON-struktuuri, webhooki-laadset lõpp-punkti või mittevestluslikku andmetöötlust. |

Kuna **Responses API on Foundry peamine API agendipõhiseks arenduseks**, alusta enamiku agentide puhul `ResponsesHostServer` -ga.

**3. Seadista keskkonnamuutujad** (`az login` kõigepealt, et `DefaultAzureCredential` saaks autentida):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kui agent töötab hiljem Foundrys hostitud agendina, lisab platvorm `FOUNDRY_PROJECT_ENDPOINT` automaatselt.

**4. Avalda LangGraphi agent Responses-protokolli kaudu:**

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

Käivita see kohalikult käsuga `python main.py`, seejärel saada Responses-päring aadressile `http://localhost:8088/responses`.

**Olulised käitumisviisid:**

- **Vestlused**: Kliendid saavad vestlust jätkata, edastades `previous_response_id` või `conversation` ID. Kui sinu graaf on kompileeritud LangGraphi kontrollpunktide salvestajaga, seob Foundry vestluse oleku kontrollpunktiga (kasuta tootmiskeskkonnas püsivat kontrollpunktide salvestajat; `MemorySaver` sobib kohalikuks testimiseks).
- **Inimese sekkumine töövoogu**: Kui sinu graaf kasutab LangGraphi `interrupt()`, `ResponsesHostServer` esitab ootel katkestuse Responses-i `function_call` / `mcp_approval_request` üksusena ja kliendid jätkavad tööd vastava `function_call_output` / `mcp_approval_response`.
- **Juuruta Foundrysse**: See kohalik `ResponsesHostServer` näide ei ole iseenesest Foundry juurutusmall. Tegelikuks juurutuseks järgi ajakohast [hostitud agendi kiirjuhendit](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), vali sealt LangChaini/LangGraphi juhis ja kasuta hooldatavat [Foundry hostitud agendi näidet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Juurutamiseks on vaja **Foundry projektihalduri** rolli ja täiendavaid projekti eeltingimusi; vaata mall enne ressursside loomist üle.

Selle näite käivitatav kohalik versioon asub kataloogis [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Täielikku LangGraphi hostimise juhendit, sealhulgas Invocations-protokolli, kohandatud päringuskeeme ja tõrkeotsingut, vaata siit: [LangGraphi agentide hostimine Foundry hostitud agentidena](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Koodinäited 

Microsoft Agent Frameworki koodinäited leiad sellest hoidlast kataloogist `xx-python-agent-framework` ja `xx-dotnet-agent-framework` failidest.

## Kas sul on Microsoft Agent Frameworki kohta veel küsimusi?

Liitu serveriga [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agentide kohta käivatele küsimustele.
## Eelmine õppetund

[Tehisintellekti agentide mälu](../13-agent-memory/README.md)

## Järgmine õppetund

[Arvuti kasutamise agentide loomine (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->