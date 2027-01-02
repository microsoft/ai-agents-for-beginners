# Susipažinkime su „Microsoft Agent Framework“

![Agent Framework](../../../translated_images/lt/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Įvadas

Šioje pamokoje aptarsime:

- „Microsoft Agent Framework“: pagrindinės funkcijos ir privalumai  
- Pagrindinės „Microsoft Agent Framework“ sąvokos
- Pažangūs MAF šablonai: darbo eigos, tarpinė programinė įranga ir atmintis

## Mokymosi tikslai

Baigę šią pamoką, gebėsite:

- Kurti gamybai paruoštus DI agentus naudojant „Microsoft Agent Framework“
- Taikyti pagrindines „Microsoft Agent Framework“ funkcijas savo agentų naudojimo atvejams
- Naudoti pažangius šablonus, įskaitant darbo eigas, tarpinę programinę įrangą ir stebimumą

## Kodo pavyzdžiai 

Kodo pavyzdžius, skirtus [„Microsoft Agent Framework“ (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) rasite šioje saugykloje, aplanke `xx-python-agent-framework` ir `xx-dotnet-agent-framework` failus.

## „Microsoft Agent Framework“ supratimas

![„Agent Framework“ įvadas](../../../translated_images/lt/framework-intro.077af16617cf130c.webp)

[„Microsoft Agent Framework“ (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) yra „Microsoft“ vieninga sistema, skirta DI agentams kurti. Ji pakankamai lanksti, kad tiktų įvairiems agentų naudojimo atvejams gamybos ir mokslinių tyrimų aplinkose, įskaitant:

- **Nuoseklus agentų orkestravimas** kai reikia nuoseklių, žingsnis po žingsnio vykdomų darbo eigų.
- **Lygiagretus orkestravimas** kai agentams reikia vienu metu atlikti užduotis.
- **Grupinio pokalbio orkestravimas** kai agentai gali bendradarbiauti atlikdami vieną užduotį.
- **Perdavimo orkestravimas** kai agentai perduoda užduotį vieni kitiems, užbaigdami dalines užduotis.
- **Dinaminis orkestravimas** kai valdančiojo agento sudaromas ir keičiamas užduočių sąrašas, o jis koordinuoja pavaldžiuosius agentus, kad šie atliktų užduotį.

Kad DI agentus būtų galima naudoti gamyboje, MAF taip pat siūlo šias funkcijas:

- **Stebimumas** naudojant „OpenTelemetry“, kuriuo stebimas kiekvienas DI agento veiksmas, įskaitant įrankių iškvietimus, orkestravimo veiksmus, samprotavimo eigas ir našumą „Microsoft Foundry“ ataskaitų srityse.
- **Saugumas** priglobiant agentus tiesiogiai „Microsoft Foundry“, kuriame numatytos saugos priemonės, tokios kaip vaidmenimis pagrįsta prieiga, privačių duomenų tvarkymas ir integruota turinio sauga.
- **Patikimumas** agentų gijos ir darbo eigos gali būti pristabdytos, tęsiamos ir atkuriamos po klaidų, todėl procesai gali veikti ilgiau.
- **Valdymas** palaikomos darbo eigos, kuriose dalyvauja žmogus, o užduotys gali būti pažymėtos kaip reikalaujančios žmogaus patvirtinimo.

„Microsoft Agent Framework“ taip pat siekia užtikrinti sąveikumą:

- **Nepriklausomumas nuo debesijos paslaugų teikėjo** – agentai gali veikti konteineriuose, vietinėje aplinkoje ir įvairiose debesijos platformose.
- **Nepriklausomumas nuo paslaugų teikėjo** – agentus galima kurti naudojant pageidaujamą SDK, įskaitant „Azure OpenAI“ ir „OpenAI“.
- **Atvirųjų standartų integravimas** – agentai gali naudoti tokius protokolus kaip Agent-to-Agent(A2A) ir Model Context Protocol (MCP) kitiems agentams ir įrankiams aptikti bei naudoti.
- **Papildiniai ir jungtys** – galima užmegzti ryšius su duomenų ir atminties tarnybomis, tokiomis kaip „Microsoft Fabric“, „SharePoint“, „Pinecone“ ir „Qdrant“.

Pažvelkime, kaip šios funkcijos taikomos kai kurioms pagrindinėms „Microsoft Agent Framework“ sąvokoms.

„Microsoft Agent Framework“ kodą galite vykdyti vietoje, įdiegti „Microsoft Foundry“ kaip priglobtą agentą arba prijungti prie „Foundry“ raginimo agento. Naudojant raginimo agentą, „Foundry“ vykdo to agento orkestravimą; įdiegus priglobtą agentą, orkestravimą valdo jūsų kodas, o „Foundry“ rūpinasi priegloba. Peržiūrėkite [„Microsoft“ agentų tipų apžvalgą 02 pamokoje](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) kad atskirtumėte pasirinktos sistemos klausimą nuo vykdymo aplinkos ir prieglobos pasirinkimų.

## Pagrindinės „Microsoft Agent Framework“ sąvokos

### Agentai

![„Agent Framework“](../../../translated_images/lt/agent-components.410a06daf87b4fef.webp)

**Agentų kūrimas**

Kuriant agentą apibrėžiama išvadų teikimo tarnyba (LLM teikėjas),
DI agentui skirtų instrukcijų rinkinys ir priskiriamas `name`.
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

Jei naudojate atskirą „Azure OpenAI“ galinį punktą, žr. [„Azure OpenAI“ pavyzdį 2 pamokoje](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

„Agent Framework“ taip pat turi du „OpenAI“ klientus. Jie skiriasi tuo, kurį
API iškviečia:

• **`OpenAIChatClient`**: Naudoja „Responses“ API – naujesnę API, kurią šiame kurse naudojame agentams ir įrankiams.

• **`OpenAIChatCompletionClient`**: Naudoja „Chat Completions“ API – senesnę API, kuriai siunčiami pranešimai ir gaunamas atsakymas; ją vis dar naudoja daugelis esamų programų.

Šiame kurse abu klientai jungiasi prie „Microsoft Foundry“ modelio diegimo. Jiems perduokite
juos `azure_endpoint` ir `credential`, naudodami `AZURE_OPENAI_ENDPOINT` ir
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

Su „OpenAI“ suderinamam „Chat Completions“ galiniam punktui nurodykite bazinį URL ir modelį.
Šiam [„MiniMax“](https://platform.minimaxi.com/) pavyzdžiui taip pat reikia `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Apie nuotolinius agentus, naudojančius A2A protokolą, skaitykite [A2A pavyzdyje 11 pamokoje](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agentų vykdymas**

Naudokite `agent.run()` kad gautumėte visą atsakymą. Jei norite gauti naujinius jiems pasirodant,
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

Kiekvieno agento vykdymo parinktimis taip pat galima tinkinti tokius parametrus kaip `max_tokens` agento naudojamas `tools` įrankiai, kuriuos agentui leidžiama iškviesti, ir net pats agento naudojamas `model` .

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

Agentai sąveikauja su įrankiais ir LLM, kad atliktų naudotojų užduotis. Tam tikrais atvejais norime įsiterpti į šias sąveikas arba jas stebėti. Agentų tarpinė programinė įranga tai leidžia:

*Funkcijų tarpinė programinė įranga*

Ši tarpinė programinė įranga leidžia atlikti veiksmą tarp agento ir jo iškviečiamos funkcijos/įrankio. Pavyzdžiui, ją galima naudoti funkcijos iškvietimui registruoti.

Toliau pateiktame kode `next` nurodoma, ar iškviesti kitą tarpinės programinės įrangos komponentą, ar pačią funkciją.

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

*Pokalbio tarpinė programinė įranga*

Ši tarpinė programinė įranga leidžia atlikti veiksmą arba jį registruoti tarp agento ir LLM siunčiamų užklausų.

Joje pateikiama svarbi informacija, pavyzdžiui, `messages` siunčiama DI tarnybai.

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

**Agentų atmintis**

Pamokoje apie [agentų atmintį](../13-agent-memory/README.md)sužinojote, kodėl atmintis svarbi:
ji leidžia agentui prisiminti, ką jam pasakėte, todėl nereikia kartotis.
„Microsoft Agent Framework“ siūlo tris atminties kūrimo elementus, kurių kiekvienas
papildo ankstesnįjį. Nereikia naudoti visų trijų iš karto. Pradėkite nuo sesijų ir
pridėkite kitus elementus, kai jų prireiks agentui.

*Trumpalaikė atmintis naudojant sesijas*

Viena **sesija** saugo vieno pokalbio istoriją. Galvokite apie ją kaip apie užrašų knygelę, kurią agentas
naudoja pokalbio metu. Apie sesijas sužinojote pirmiau pateiktame skyriuje „Agentų sesijos“:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Nereikia nieko papildomai nustatyti. „Agent Framework“ saugo pranešimus sesijoje
už jus, naudodamas integruotą **istorijos teikėją** (komponentą, kuris įkelia ir išsaugo pranešimus,)
vadinamą `InMemoryHistoryProvider`. Ši užrašų knygelė saugoma tik tol, kol veikia jūsų programa.

*Pokalbio išsaugojimas vėlesniam laikui*

Norėdami tęsti pokalbį iš naujo paleidę programą, išsaugokite sesiją ir vėl ją įkelkite.
`to_dict()` paverčia sesiją, įskaitant jos istoriją, paprastais duomenimis, kuriuos galima išsaugoti kaip JSON:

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

Agentas gali atsakyti „Lisabona“, nes atkurtoje sesijoje vis dar yra ankstesni
pranešimai. Tikroje programoje kiekvieno naudotojo sesija paprastai būtų saugoma duomenų bazėje,
o ne vietiniame faile.

*Ilgalaikė atmintis naudojant konteksto teikėjus*

Kartais agentas turėtų prisiminti faktą per *skirtingus* pokalbius, pavyzdžiui,
keliautojo mėgstamą sėdimąją vietą. Tai tvarko **konteksto teikėjas** . Tai nedidelė klasė, turinti
du veiksmus, kuriuos „Agent Framework“ iškviečia kiekvieno vykdymo metu:

• **`before_run`**: Vykdomas prieš iškviečiant modelį. Naudokite jį informacijai, kurią agentas turėtų prisiminti, pridėti, pavyzdžiui, „Šis keliautojas pageidauja vietos prie lango“.

• **`after_run`**: Vykdomas modeliui atsakius. Naudokite jį naujiems, įsimintiniems faktams aptikti.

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

Norėdami jį naudoti, perduokite teikėją `as_agent()` su tuo pačiu `client` kurį sukūrėte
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

Antroji užklausa pradedama nauja sesija, todėl ji nemato pirmojo pokalbio. Vis dėlto
agentas vis dar siūlo vietą prie lango, nes `before_run` pridėjo išsaugotą pageidavimą
prie instrukcijų. Sesijos taip pat veikia kaip anksčiau: „Agent Framework“ automatiškai prideda
integruotą istorijos teikėją, nebent nurodote savąjį.

Šiame pavyzdyje kiekvieno naudotojo pageidavimai saugomi atmintyje – mokymuisi to pakanka.
Tikroje programoje juos saugotumėte duomenų bazėje, atskirai kiekvienam naudotojui. Paruoštos atminties tarnybos prijungiamos
taip pat. Pavyzdžiui, pasirenkamas `agent-framework-mem0` paketas (išankstinio leidimo versija
šio teksto rašymo metu) pateikia `Mem0ContextProvider`, kuri saugo atmintį
[„Mem0“](../13-agent-memory/README.md#mem0).

**Agentų stebimumas**

Stebimumas svarbus kuriant patikimas ir lengvai prižiūrimas agentines sistemas. MAF integruojamas su „OpenTelemetry“, kad būtų galima rinkti sekimo duomenis ir metrikas bei geriau stebėti sistemą.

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

### Darbo eigos

MAF siūlo iš anksto apibrėžtų veiksmų darbo eigas užduotims atlikti, įtraukiant DI agentus kaip tų veiksmų komponentus.

Darbo eigas sudaro įvairūs komponentai, suteikiantys daugiau srauto valdymo galimybių. Darbo eigos taip pat leidžia vykdyti **kelių agentų orkestravimą** ir **kontrolinių taškų kūrimą** darbo eigos būsenoms išsaugoti.

Pagrindiniai darbo eigos komponentai:

**Vykdytojai**

Vykdytojai gauna įvesties pranešimus, atlieka jiems priskirtas užduotis ir sukuria išvesties pranešimą. Taip darbo eiga juda pirmyn, siekiant atlikti visą užduotį. Vykdytojai gali būti DI agentai arba pasirinktinė logika.

**Briaunos**

Briaunos apibrėžia pranešimų srautą darbo eigoje. Jos gali būti:

*Tiesioginės briaunos* – paprasti vienas su vienu ryšiai tarp vykdytojų:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Sąlyginės briaunos* – suaktyvinamos įvykdžius tam tikrą sąlygą. Pavyzdžiui, jei viešbutyje nėra laisvų kambarių, vykdytojas gali pasiūlyti kitų variantų.

*„Switch-case“ briaunos* – nukreipia pranešimus skirtingiems vykdytojams pagal apibrėžtas sąlygas. Pavyzdžiui, jei keliautojas turi prioritetinę prieigą, jo užduotys gali būti tvarkomos naudojant kitą darbo eigą.

*Išsišakojančios briaunos* – siunčia vieną pranešimą keliems gavėjams.

*Sujungiančios briaunos* – surenka kelis pranešimus iš skirtingų vykdytojų ir siunčia juos vienam gavėjui.

**Įvykiai**

Tikrinkite `event.type` kiekviename `WorkflowEvent` ir sužinokite, kas įvyko:

- `started` – darbo eigos vykdymas pradedamas
- `output` – darbo eiga pateikia išvestį `event.data`
- `failed` – darbo eiga baigiama su klaida
- `executor_invoked` – vykdytojas pradeda apdorojimą
- `executor_completed` – vykdytojas baigia apdorojimą
- `request_info` – vykdytojas prašo įvesties. Naudokite `event.request_id` atsakymui išsiųsti.

## Pažangūs MAF šablonai

Ankstesniuose skyriuose aptartos pagrindinės „Microsoft Agent Framework“ sąvokos. Kurdami sudėtingesnius agentus, apsvarstykite šiuos pažangius šablonus:

- **Tarpinės programinės įrangos komponavimas**: Sujunkite kelias tarpinės programinės įrangos procedūras (registravimą, autentifikavimą, užklausų dažnio ribojimą) naudodami funkcijų ir pokalbio tarpinę programinę įrangą, kad galėtumėte tiksliai valdyti agento elgseną.
- **Darbo eigos kontrolinių taškų kūrimas**: Naudokite darbo eigos įvykius ir serializavimą, kad išsaugotumėte ir tęstumėte ilgai vykdomus agentų procesus.
- **Dinaminis įrankių pasirinkimas**: Derinkite RAG paiešką pagal įrankių aprašus su MAF įrankių registracija, kad kiekvienai užklausai pateiktumėte tik aktualius įrankius.
- **Kelių agentų užduočių perdavimas**: Naudokite darbo eigos briaunas ir sąlyginį maršrutizavimą, kad koordinuotumėte užduočių perdavimą tarp specializuotų agentų.

## „LangChain“ agentų / ir „LangGraph“ agentų priegloba „Microsoft Foundry“ aplinkoje

Microsoft Agent Framework yra **sąveikus su kitomis sistemomis** — nesate apriboti MAF parašytais agentais. Jei jau turite agentą, sukurtą naudojant **LangChain** arba **LangGraph**, galite jį paleisti kaip **Microsoft Foundry priglobtą agentą**, kad Foundry valdytų vykdymo aplinką, sesijas, mastelio keitimą, tapatybę ir protokolų galinius taškus, o jūsų agento logika liktų LangGraph.

Tai atliekama naudojant paketą `langchain_azure_ai.agents.hosting`, kuris suteikia galimybę naudoti sukompiliuotą LangGraph grafą per tuos pačius protokolus, kuriuos naudoja Foundry priglobti agentai.

**1. Įdiekite prieglobos papildomą komponentą:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Papildomas komponentas `hosting` įdiegia Foundry protokolų bibliotekas: `azure-ai-agentserver-responses` (su OpenAI suderinamą galinį tašką `/responses`) ir `azure-ai-agentserver-invocations` (bendrosios paskirties galinį tašką `/invocations`).

**2. Pasirinkite prieglobos protokolą:**

| Protokolas | Pagrindinio kompiuterio klasė | Galinis taškas | Naudokite, kai |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Reikia su OpenAI suderinamo pokalbio, srautinio perdavimo, atsakymų istorijos ir pokalbio gijų — tai rekomenduojamas numatytasis pasirinkimas pokalbių agentams. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Reikia tinkintos JSON struktūros, į saityno iškvietimus panašaus galinio taško arba ne pokalbio apdorojimo. |

Kadangi **Responses API yra pagrindinė agentų kūrimo API platformoje Foundry**, daugumai agentų pradėkite nuo `ResponsesHostServer`.

**3. Nustatykite aplinkos kintamuosius** (pirmiausia `az login`, kad `DefaultAzureCredential` galėtų autentifikuotis):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kai agentas vėliau bus paleistas kaip Foundry priglobtas agentas, platforma automatiškai įterps `FOUNDRY_PROJECT_ENDPOINT`.

**4. Atverkite LangGraph agentą per Responses protokolą:**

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

Paleiskite jį lokaliai naudodami `python main.py`, tada siųskite Responses užklausą į `http://localhost:8088/responses`.

**Pagrindinės ypatybės:**

- **Pokalbiai**: Klientai tęsia pokalbį perduodami `previous_response_id` arba `conversation` ID. Jei jūsų grafas sukompiliuotas naudojant LangGraph kontrolinį taškų mechanizmą, Foundry susieja pokalbio būseną su kontroliniu tašku (produkcijoje naudokite patvarų kontrolinių taškų mechanizmą; `MemorySaver` tinka vietiniam testavimui).
- **Žmogaus įtraukimas į ciklą**: Jei jūsų grafas naudoja LangGraph `interrupt()`, `ResponsesHostServer` pateikia laukiantį pertrūkį kaip Responses `function_call` / `mcp_approval_request` elementą, o klientai tęsia darbą pateikdami atitinkamą `function_call_output` / `mcp_approval_response`.
- **Diegimas į Foundry**: Šis vietinis `ResponsesHostServer` pavyzdys pats savaime nėra Foundry diegimo šablonas. Norėdami atlikti tikrąjį diegimą, vadovaukitės naujausia [priglobto agento greitojo darbo pradžios instrukcija](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), pasirinkite jo LangChain/LangGraph kelią ir naudokite prižiūrimą [Foundry priglobto agento pavyzdį](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Diegimui reikalingas **Foundry Project Manager** vaidmuo ir papildomos projekto sąlygos; prieš parengdami išteklius peržiūrėkite šabloną.

Šio pavyzdžio paleidžiama vietinė versija pateikta faile [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Išsamų LangGraph prieglobos vadovą, įskaitant Invocations protokolą, tinkintas užklausų schemas ir trikčių šalinimą, rasite čia: [LangGraph agentų priegloba kaip Foundry priglobtų agentų](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodo pavyzdžiai 

Microsoft Agent Framework kodo pavyzdžių šiame saugyklos kataloge galima rasti failuose `xx-python-agent-framework` ir `xx-dotnet-agent-framework`.

## Turite daugiau klausimų apie Microsoft Agent Framework?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kur galėsite susitikti su kitais besimokančiaisiais, dalyvauti konsultacijų valandose ir gauti atsakymus į klausimus apie DI agentus.
## Ankstesnė pamoka

[DI agentų atmintis](../13-agent-memory/README.md)

## Kita pamoka

[Kompiuterio valdymo agentų kūrimas (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->