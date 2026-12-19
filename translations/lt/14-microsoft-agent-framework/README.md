# Susipažinimas su „Microsoft Agent Framework“

![Agent Framework](../../../translated_images/lt/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Įvadas

Šioje pamokoje aptarsime:

- „Microsoft Agent Framework“ supratimas: pagrindinės funkcijos ir nauda  
- Pagrindinių „Microsoft Agent Framework“ sąvokų nagrinėjimas
- Pažangūs MAF šablonai: darbo sekos, tarpinė programinė įranga ir atmintis

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip:

- Kurti gamybinėms aplinkoms paruoštus DI agentus naudojant „Microsoft Agent Framework“
- Taikyti pagrindines „Microsoft Agent Framework“ funkcijas savo agentiniams naudojimo atvejams
- Naudoti pažangius šablonus, įskaitant darbo sekas, tarpinę programinę įrangą ir stebimumą

## Kodo pavyzdžiai 

Kodo pavyzdžius, skirtus [„Microsoft Agent Framework“ (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) rasite šioje saugykloje, aplankuose `xx-python-agent-framework` ir `xx-dotnet-agent-framework` failuose.

## „Microsoft Agent Framework“ supratimas

![Įvadas į „Agent Framework“](../../../translated_images/lt/framework-intro.077af16617cf130c.webp)

[„Microsoft Agent Framework“ (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) yra vieninga „Microsoft“ sistema DI agentams kurti. Ji pakankamai lanksti, kad būtų galima spręsti įvairius agentų naudojimo atvejus gamybinėje aplinkoje ir moksliniuose tyrimuose, įskaitant:

- **Nuoseklų agentų orkestravimą** tais atvejais, kai reikalingos nuoseklios darbo sekos.
- **Lygiagretų orkestravimą** tais atvejais, kai agentams reikia užduotis atlikti vienu metu.
- **Grupinio pokalbio orkestravimą** tais atvejais, kai agentai gali kartu bendradarbiauti atlikdami vieną užduotį.
- **Užduočių perdavimo orkestravimą** tais atvejais, kai agentai perduoda užduotį vienas kitam, kai užbaigiamos atskiros užduoties dalys.
- **Dinaminį orkestravimą** tais atvejais, kai agentas-vadovas sudaro ir keičia užduočių sąrašą bei koordinuoja poagentų darbą, kad užduotis būtų atlikta.

Be to, kad DI agentus būtų galima naudoti gamybinėje aplinkoje, MAF taip pat suteikia šias funkcijas:

- **Stebimumas** naudojant „OpenTelemetry“, kuris leidžia stebėti kiekvieną DI agento veiksmą, įskaitant įrankių iškvietimus, orkestravimo žingsnius, samprotavimo eigą ir našumą „Microsoft Foundry“ ataskaitų srityse.
- **Sauga** priglobiant agentus tiesiogiai „Microsoft Foundry“, kurioje yra saugos valdiklių, pavyzdžiui, prieiga pagal vaidmenis, privačių duomenų tvarkymas ir integruota turinio sauga.
- **Patikimumas** nes agentų gijos ir darbo sekos gali būti pristabdytos, tęsiamos ir atkuriamos po klaidų, todėl procesai gali veikti ilgiau.
- **Valdymas** nes palaikomos darbo sekos, kuriose dalyvauja žmogus ir užduotims gali būti nustatytas reikalavimas gauti žmogaus patvirtinimą.

„Microsoft Agent Framework“ taip pat siekia užtikrinti sąveikumą:

- **Nepriklausomybė nuo debesijos paslaugų teikėjo** – agentai gali veikti konteineriuose, vietinėje aplinkoje ir įvairiose debesijos platformose.
- **Nepriklausomybė nuo paslaugų teikėjo** – agentus galima kurti naudojant pageidaujamą SDK, įskaitant „Azure OpenAI“ ir „OpenAI“
- **Atvirųjų standartų integravimas** – agentai gali naudoti tokius protokolus kaip „Agent-to-Agent“(A2A) ir „Model Context Protocol“ (MCP) kitiems agentams ir įrankiams rasti bei naudoti.
- **Papildiniai ir jungtys** – galima prisijungti prie duomenų ir atminties paslaugų, tokių kaip „Microsoft Fabric“, „SharePoint“, „Pinecone“ ir „Qdrant“.

Pažvelkime, kaip šios funkcijos taikomos kai kurioms pagrindinėms „Microsoft Agent Framework“ sąvokoms.

„Microsoft Agent Framework“ kodą galite vykdyti vietoje, įdiegti į „Microsoft Foundry“ kaip priglobtą agentą arba prijungti prie „Foundry“ raginimo agento. Naudojant raginimo agentą, „Foundry“ vykdo to agento orkestravimą; įdiegus priglobtą agentą, orkestravimą valdo jūsų kodas, o „Foundry“ rūpinasi priegloba. Peržiūrėkite [„Microsoft“ agentų tipų apžvalgą 02 pamokoje](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) kad galėtumėte atskirti sistemos pasirinkimą nuo vykdymo aplinkos ir prieglobos pasirinkimų.

## Pagrindinės „Microsoft Agent Framework“ sąvokos

### Agentai

![Agent Framework](../../../translated_images/lt/agent-components.410a06daf87b4fef.webp)

**Agentų kūrimas**

Agentas kuriamas apibrėžiant išvadų generavimo paslaugą (LLM teikėją),
instrukcijų, kurių DI agentas turi laikytis, rinkinį ir priskirtą `name`.
Įdiekite kurso priklausomybes ir sukonfigūruokite „Microsoft Foundry“ projektą
naudodamiesi [kurso sąrankos vadovu](../00-course-setup/README.md) prieš paleisdami
šiuos pavyzdžius.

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

Jei naudojate atskirą „Azure OpenAI“ galinį punktą, žr. [2 pamokos „Azure OpenAI“ pavyzdį](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

„Agent Framework“ taip pat turi du „OpenAI“ klientus. Jie skiriasi tuo, kurią
API iškviečia:

• **`OpenAIChatClient`**: Naudoja „Responses“ API – naujesnę API, kurią šiame kurse naudosime agentams ir įrankiams.

• **`OpenAIChatCompletionClient`**: Naudoja „Chat Completions“ API – senesnę API, veikiančią principu „siųskite pranešimus, gaukite atsakymą“, kurią vis dar naudoja daugelis esamų programų.

Šiame kurse abu klientai jungiasi prie modelio diegimo „Microsoft Foundry“. Nurodykite
juos `azure_endpoint` ir `credential`naudodami `AZURE_OPENAI_ENDPOINT` ir
`AZURE_OPENAI_DEPLOYMENT` reikšmes iš [kurso sąrankos vadovo](../00-course-setup/README.md):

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

Jei nežinote, kurį pasirinkti, rinkitės `OpenAIChatClient`. `model` reikšmė yra jūsų „Foundry“ diegimo
pavadinimas, todėl jai taikomas
[„Foundry“ modelių naudojimo nutraukimo grafikas](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
, o ne „OpenAI“ grafikas.

Su „OpenAI“ suderinamam „Chat Completions“ galiniam punktui nurodykite pagrindinį URL ir modelį.
Šiam [„MiniMax“](https://platform.minimaxi.com/) pavyzdžiui taip pat reikia `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Informacijos apie nuotolinius agentus, naudojančius A2A protokolą, rasite [11 pamokos A2A pavyzdyje](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agentų vykdymas**

Naudokite `agent.run()` visam atsakymui gauti. Jei norite gauti atnaujinimus jiems pasirodant,
iteruokite per `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Kiekvieno agento vykdymo parinktimis taip pat galima tinkinti tokius parametrus kaip `max_tokens` agento naudojamas `tools` įrankiai, kuriuos agentas gali iškviesti, ir netgi pats `model` agentui naudojamas

Tai naudinga tais atvejais, kai naudotojo užduočiai atlikti reikia konkrečių modelių ar įrankių.

**Įrankiai**

Įrankius galima apibrėžti kuriant agentą:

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

taip pat ir vykdant agentą:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentų sesijos**

Naudokite `agent.create_session()` ir perduokite tą pačią sesiją kiekvienam vykdymui, kad išsaugotumėte
pokalbio būseną tarp ėjimų. Vykdymas be sesijos nesidalija kontekstu
su vėlesniu vykdymu.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Tada galite serializuoti sesiją ir išsaugoti ją vėlesniam naudojimui:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agentų tarpinė programinė įranga**

Agentai sąveikauja su įrankiais ir LLM, kad atliktų naudotojų užduotis. Kai kuriais atvejais norime įsiterpti į šią sąveiką arba ją stebėti. Agentų tarpinė programinė įranga leidžia tai daryti naudojant:

*Funkcijų tarpinę programinę įrangą*

Ši tarpinė programinė įranga leidžia atlikti veiksmą tarp agento ir jo iškviečiamos funkcijos/įrankio. Pavyzdžiui, ją galima naudoti norint registruoti funkcijos iškvietimą.

Toliau pateiktame kode `next` nustatoma, ar iškviesti kitą tarpinės programinės įrangos komponentą, ar pačią funkciją.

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

*Pokalbių tarpinę programinę įrangą*

Ši tarpinė programinė įranga leidžia atlikti veiksmą arba jį registruoti tarp agento ir LLM siunčiamų užklausų.

Čia pateikiama svarbi informacija, pavyzdžiui, `messages` duomenys, siunčiami DI paslaugai.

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

**Agentų atmintis**

Pamokoje [„Agentų atmintis“](../13-agent-memory/README.md)sužinojote, kodėl atmintis svarbi:
ji leidžia agentui prisiminti, ką jam pasakėte, todėl jums nereikia kartotis.
„Microsoft Agent Framework“ suteikia tris atminties kūrimo blokus, kurių kiekvienas
paremtas ankstesniu. Nebūtina naudoti visų trijų iš karto. Pradėkite nuo sesijų ir
pridėkite kitus, kai jų prireiks jūsų agentui.

*Trumpalaikė atmintis naudojant sesijas*

„ **sesija** saugo vieno pokalbio istoriją. Įsivaizduokite ją kaip užrašinę, kurią agentas
pildo jums kalbantis. Su sesijomis susipažinote aukščiau esančiame skyriuje „Agentų sesijos“:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Nereikia nieko papildomai konfigūruoti. „Agent Framework“ saugo pranešimus sesijoje,
naudodama integruotą **istorijos teikėją** (– komponentą, kuris įkelia ir išsaugo pranešimus,)
vadinamą `InMemoryHistoryProvider`. Ši užrašinė galioja tik tol, kol veikia jūsų programa.

*Pokalbio išsaugojimas vėlesniam laikui*

Norėdami tęsti pokalbį iš naujo paleidę programą, išsaugokite sesiją ir vėl ją įkelkite.
`to_dict()` paverčia sesiją, įskaitant jos istoriją, paprastais duomenimis, kuriuos galite išsaugoti kaip JSON:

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

Agentas gali atsakyti „Lisabona“, nes atkurtoje sesijoje tebėra ankstesni
pranešimai. Tikroje programoje paprastai kiekvienam naudotojui skirta sesija būtų saugoma duomenų bazėje, o ne
vietiniame faile.

*Ilgalaikė atmintis naudojant konteksto teikėjus*

Kartais agentas turėtų prisiminti faktą ir per *skirtingus* pokalbius, pavyzdžiui,
keliautojo mėgstamą vietą. Tai tvarko **konteksto teikėjas** . Tai nedidelė klasė, turinti
du veikimo metodus, kuriuos „Agent Framework“ iškviečia kiekvieno vykdymo metu:

• **`before_run`**: Vykdomas prieš iškviečiant modelį. Naudokite jį informacijai, kurią agentas turėtų prisiminti, pridėti, pavyzdžiui, „Šis keliautojas renkasi vietą prie lango“.

• **`after_run`**: Vykdomas po modelio atsakymo. Naudokite jį naujiems įsimintiniems faktams aptikti.

Štai paprastas teikėjas, įsimenantis vienos rūšies pageidavimą:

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

Norėdami jį naudoti, perduokite teikėją `as_agent()` kartu su tuo pačiu `client` elementu, kurį sukūrėte
šios pamokos pradžioje:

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

Antrasis vykdymas prasideda nauja sesija, todėl nemato pirmojo pokalbio. Vis dėlto
agentas vis dar siūlo vietą prie lango, nes `before_run` išsaugotas pageidavimas buvo pridėtas
prie jo instrukcijų. Sesijos taip pat veikia kaip anksčiau: „Agent Framework“ automatiškai prideda
integruotą istorijos teikėją, nebent nurodysite savo.

Šiame pavyzdyje visų naudotojų pageidavimai saugomi atmintyje – mokymuisi to pakanka.
Tikroje programoje juos saugotumėte kiekvienam naudotojui atskirai, duomenų bazėje. Paruoštos atminties paslaugos prijungiamos
taip pat. Pavyzdžiui, pasirenkamas `agent-framework-mem0` paketas (rašymo metu buvęs išankstinio leidimo
būsenos) teikia `Mem0ContextProvider`, kuri saugo atmintį sistemoje
[„Mem0“](../13-agent-memory/README.md#mem0).

**Agentų stebimumas**

Stebimumas yra svarbus kuriant patikimas ir prižiūrimas agentines sistemas. MAF integruojama su „OpenTelemetry“, kad būtų galima rinkti sekimo duomenis ir metrikas bei geriau stebėti sistemą.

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

### Darbo sekos

MAF suteikia iš anksto apibrėžtas darbo sekas, kurias sudaro užduočiai atlikti skirti žingsniai ir juose naudojami DI agentai.

Darbo sekas sudaro įvairūs komponentai, leidžiantys geriau valdyti valdymo srautą. Darbo sekos taip pat leidžia **orkestruoti kelis agentus** ir **kurti kontrolinius taškus** darbo sekų būsenoms išsaugoti.

Pagrindiniai darbo sekos komponentai:

**Vykdytojai**

Vykdytojai gauna įvesties pranešimus, atlieka jiems priskirtas užduotis ir pateikia išvesties pranešimą. Taip darbo seka juda pirmyn, siekiant įvykdyti didesnę užduotį. Vykdytojas gali būti DI agentas arba pasirinktinė logika.

**Briaunos**

Briaunos apibrėžia pranešimų srautą darbo sekoje. Jos gali būti:

*Tiesioginės briaunos* – paprastos vieno su vienu jungtys tarp vykdytojų:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Sąlyginės briaunos* – suaktyvinamos įvykdžius tam tikrą sąlygą. Pavyzdžiui, jei viešbutyje nėra laisvų kambarių, vykdytojas gali pasiūlyti kitų variantų.

*„Switch-case“ briaunos* – pagal apibrėžtas sąlygas nukreipia pranešimus skirtingiems vykdytojams. Pavyzdžiui, jei keliautojas turi prioritetinę prieigą, jo užduotys gali būti vykdomos kitoje darbo sekoje.

*Išsišakojančios briaunos* – siunčia vieną pranešimą keliems gavėjams.

*Susijungiančios briaunos* – surenka kelis pranešimus iš skirtingų vykdytojų ir siunčia juos vienam gavėjui.

**Įvykiai**

Kad darbo sekos būtų geriau stebimos, MAF siūlo vykdymo metu fiksuojamus integruotus įvykius, įskaitant:

- `WorkflowStartedEvent`  – pradedamas darbo sekos vykdymas
- `WorkflowOutputEvent` – darbo seka pateikia išvestį
- `WorkflowErrorEvent` – darbo sekoje įvyksta klaida
- `ExecutorInvokeEvent`  – vykdytojas pradeda apdorojimą
- `ExecutorCompleteEvent`  – vykdytojas baigia apdorojimą
- `RequestInfoEvent` – pateikiama užklausa

## Pažangūs MAF šablonai

Ankstesniuose skyriuose aptarėme pagrindines „Microsoft Agent Framework“ sąvokas. Kurdami sudėtingesnius agentus, apsvarstykite šiuos pažangius šablonus:

- **Tarpinės programinės įrangos komponavimas**: Sujunkite kelis tarpinės programinės įrangos apdorojimo komponentus (registravimui, autentifikavimui ir užklausų dažnio ribojimui) naudodami funkcijų ir pokalbių tarpinę programinę įrangą, kad galėtumėte tiksliai valdyti agento veikimą.
- **Darbo sekų kontroliniai taškai**: Naudokite darbo sekų įvykius ir serializavimą, kad išsaugotumėte ir tęstumėte ilgai vykstančius agentų procesus.
- **Dinaminis įrankių pasirinkimas**: Derinkite RAG paiešką įrankių aprašuose su MAF įrankių registravimu, kad kiekvienai užklausai pateiktumėte tik aktualius įrankius.
- **Kelių agentų užduočių perdavimas**: Naudokite darbo sekų briaunas ir sąlyginį maršrutizavimą, kad orkestruotumėte užduočių perdavimą specializuotiems agentams.

## „LangChain“ agentų priegloba / „LangGraph“ agentų priegloba „Microsoft Foundry“

Microsoft Agent Framework yra **suderinama su kitais karkasais** — neprivalote apsiriboti agentais, sukurtais naudojant MAF. Jei jau turite agentą, sukurtą naudojant **LangChain** arba **LangGraph**, galite jį paleisti kaip **Foundry priglobiamą agentą** kad Foundry už jus valdytų vykdymo aplinką, sesijas, mastelio keitimą, tapatybę ir protokolų galinius punktus, o jūsų agento logika liktų LangGraph.

Tai atliekama naudojant `langchain_azure_ai.agents.hosting` paketą, kuris suteikia galimybę pasiekti sukompiliuotą LangGraph grafą per tuos pačius protokolus, kuriuos naudoja Foundry priglobti agentai.

**1. Įdiekite prieglobos papildinį:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Šis `hosting` papildinys įdiegia Foundry protokolo bibliotekas: `azure-ai-agentserver-responses` (su OpenAI suderinamą `/responses` galinį punktą) ir `azure-ai-agentserver-invocations` (bendrąjį `/invocations` galinį punktą).

**2. Pasirinkite prieglobos protokolą:**

| Protokolas | Prieglobos klasė | Galinis punktas | Kada naudoti |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Jei norite naudoti su OpenAI suderinamą pokalbių funkciją, srautinį perdavimą, atsakymų istoriją ir pokalbių gijas — tai rekomenduojamas numatytasis pasirinkimas pokalbių agentams. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Jei reikia tinkintos JSON struktūros, žiniatinklio kabliuko tipo galinio punkto arba ne pokalbių apdorojimo. |

Kadangi **Responses API yra pagrindinė API, skirta agentų kūrimui Foundry**, daugumai agentų pradėkite nuo `ResponsesHostServer` .

**3. Konfigūruokite aplinkos kintamuosius** (`az login` pirmiausia, kad `DefaultAzureCredential` galėtų autentifikuotis):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kai vėliau agentas veiks kaip Foundry priglobiamas agentas, platforma automatiškai įterps `FOUNDRY_PROJECT_ENDPOINT` .

**4. Pasiekite LangGraph agentą per Responses protokolą:**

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

Paleiskite jį lokaliai naudodami `python main.py`, tada nusiųskite Responses užklausą į `http://localhost:8088/responses`.

**Pagrindinės veikimo ypatybės:**

- **Pokalbiai**: Klientai tęsia pokalbį perduodami `previous_response_id` arba `conversation` ID. Jei jūsų grafas sukompiliuotas naudojant LangGraph kontrolinio taško saugyklą, Foundry susieja pokalbio būseną su kontrolinio taško (produkcinėje aplinkoje naudokite patvarią kontrolinio taško saugyklą; `MemorySaver` tinka vietiniam testavimui).
- **Žmogaus įtraukimas į ciklą**: Jei jūsų grafas naudoja LangGraph `interrupt()`, `ResponsesHostServer` pateikia laukiantį pertraukimą kaip Responses `function_call` / `mcp_approval_request` elementą, o klientai tęsia darbą pateikdami atitinkamą `function_call_output` / `mcp_approval_response`.
- **Diegimas į Foundry**: Šis vietinis `ResponsesHostServer` pavyzdys pats savaime nėra Foundry diegimo šablonas. Norėdami atlikti tikrąjį diegimą, vadovaukitės naujausiomis instrukcijomis, pateiktomis [priglobto agento greitojo parengimo vadove](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), pasirinkite jo LangChain/LangGraph kelią ir naudokite prižiūrimą [Foundry priglobto agento pavyzdį](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Diegimui reikalingas **Foundry Project Manager** vaidmuo ir papildomos projekto išankstinės sąlygos; prieš parengdami išteklius peržiūrėkite šabloną.

Šio pavyzdžio paleidžiamą vietinę versiją rasite [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Išsamų LangGraph prieglobos vadovą, kuriame aptariamas ir Invocations protokolas, tinkintos užklausų schemos bei trikčių šalinimas, rasite čia: [LangGraph agentų priegloba kaip Foundry priglobtų agentų](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodo pavyzdžiai 

Microsoft Agent Framework kodo pavyzdžių rasite šioje saugykloje, kataloge `xx-python-agent-framework` ir `xx-dotnet-agent-framework` failuose.

## Turite daugiau klausimų apie Microsoft Agent Framework?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ir susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose bei gaukite atsakymus į klausimus apie DI agentus.
## Ankstesnė pamoka

[DI agentų atmintis](../13-agent-memory/README.md)

## Kita pamoka

[Kompiuterio naudojimo agentų kūrimas (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->