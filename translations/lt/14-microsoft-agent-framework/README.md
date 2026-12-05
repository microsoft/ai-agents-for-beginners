# Microsoft Agent Framework tyrinėjimas

![Agent Framework](../../../translated_images/lt/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Įvadas

Ši pamoka apims:

- Supratimas apie Microsoft Agent Framework: pagrindinės funkcijos ir vertė  
- Microsoft Agent Framework pagrindinių koncepcijų tyrinėjimas
- Pažangūs MAF modeliai: darbo eiga, tarpinė programinė įranga ir atmintis

## Mokymosi tikslai

Baigus šią pamoką, jūs mokėsite:

- Kurti gamybai pasirengusius DI agentus naudojant Microsoft Agent Framework
- Taikyti pagrindines Microsoft Agent Framework funkcijas savo agentams skirtuose naudojimo atvejuose
- Naudoti pažangius modelius, įskaitant darbo eigas, tarpinę programinę įrangą ir stebėjimą

## Kodo pavyzdžiai 

Kodo pavyzdžiai [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) yra šioje saugykloje, failuose `xx-python-agent-framework` ir `xx-dotnet-agent-framework`.

## Suprasti Microsoft Agent Framework

![Framework Intro](../../../translated_images/lt/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) yra „Microsoft“ vieningas karkasas AI agentams kurti. Jis suteikia lankstumą spręsti įvairius agentinius atvejus, pasitaikančius tiek gamyboje, tiek moksliniuose tyrimuose, įskaitant:

- **Sekvencinė agentų orkestracija** scenarijuose, kur reikalingi žingsnis po žingsnio darbo srautai.
- **Konkuruojanti orkestracija** scenarijuose, kai agentai turi atlikti užduotis tuo pačiu metu.
- **Grupinės pokalbių orkestracija** scenarijuose, kai agentai gali bendradarbiauti prie vienos užduoties.
- **Užduoties perdavimo orkestracija** scenarijuose, kai agentai perduoda užduotį kitiems, kai užduotys baigiamos.
- **Magnetinė orkestracija** scenarijuose, kai valdymo agentas sukuria ir keičia užduočių sąrašą bei koordinuoja subagentų darbą užduočiai įvykdyti.

Norint pristatyti AI agentus gamyboje, MAF taip pat turi funkcijas:

- **Stebėjimui** naudojant OpenTelemetry, kur fiksuojama kiekviena AI agente veikla, įskaitant įrankių kvietimus, orkestracijos žingsnius, mąstymo srautus ir našumo stebėjimą per Microsoft Foundry valdymo skydus.
- **Saugumui** talpinant agentus natūraliai Microsoft Foundry, kuriame yra saugumo valdymas, pavyzdžiui, vaidmenimis pagrįstas prieigos valdymas, privati duomenų tvarka ir integruotas turinio saugumas.
- **Patvarumui**, kai agento gijos ir darbo srautai gali pristabdyti, tęsti ir atsigauti po klaidų, kas leidžia ilgai trunkančius procesus.
- **Kontrolei**, kai palaikomi žmogaus įsitraukimo darbo srautai, kur užduotys pažymimos kaip reikalaujančios žmogaus patvirtinimo.

Microsoft Agent Framework taip pat siekia būti suderinamas per:

- **Debesų neutralumą** – agentai gali veikti konteineriuose, vietoje ir keliuose skirtinguose debesyse.
- **Tiekėjų neutralumą** – agentai gali būti kuriami naudojant jūsų pageidaujamą SDK, įskaitant Azure OpenAI ir OpenAI.
- **Atvirų standartų integraciją** – agentai gali naudoti protokolus, tokius kaip Agent-to-Agent (A2A) ir Model Context Protocol (MCP), siekiant rasti ir naudoti kitus agentus ir įrankius.
- **Priedus ir jungtį** – galima jungtis prie duomenų ir atminties paslaugų, tokių kaip Microsoft Fabric, SharePoint, Pinecone ir Qdrant.

Pažiūrėkime, kaip šios funkcijos pritaikomos kai kuriems pagrindiniams Microsoft Agent Framework konceptams.

Vykdykite savo Microsoft Agent Framework kodą vietoje, dislokuokite jį Microsoft Foundry kaip talpinamą agentą arba prisijunkite prie Foundry įspėjamojo agento. Naudojant įspėjamąjį agentą, Foundry valdo to agento orkestraciją; dislokuojant talpinamą agentą, orkestracija yra jūsų kode, o Foundry rūpinasi talpinimu. Peržiūrėkite [Microsoft agentų tipų apžvalgą 2 pamokoje](../02-explore-agentic-frameworks/README.md#microsoft-agentų-tipai-apžvalgoje), kad atskirtumėte savo karkaso pasirinkimą nuo vykdymo ir talpinimo pasirinkimų.

## Pagrindinės Microsoft Agent Framework sąvokos

### Agentai

![Agent Framework](../../../translated_images/lt/agent-components.410a06daf87b4fef.webp)

**Agentų kūrimas**

Agentų kūrimas atliekamas apibrėžiant spėjimo paslaugą (LLM tiekėją), 
instrukcijų rinkinį, kuriuo vadovaujasi DI agentas, ir priskirtą `name`.
Įdiekite kurso priklausomybes ir sukonfigūruokite savo Microsoft Foundry projektą
naudodamiesi [kurso diegimo vadovu](../00-course-setup/README.md) prieš paleisdami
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

Vienam Azure OpenAI galiniam taškui, žr. [2 pamokos Azure OpenAI pavyzdį](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Jei taip pat naudojate OpenAI, nustatykite `OPENAI_API_KEY` savo aplinkoje. `OpenAIChatClient`
naudoja Atsakymų API, o `OpenAIChatCompletionClient` naudoja Pokalbių baigtinių taškų API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Nurodykite OpenAI suderinamo Pokalbių baigtinio taško pagrindinį URL ir modelį.
Šis [MiniMax](https://platform.minimaxi.com/) pavyzdys taip pat reikalauja `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Nuotoliniams agentams, naudojantiems A2A protokolą, žr. [11 pamokos A2A pavyzdį](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agentų paleidimas**

Naudokite `agent.run()` visiškam atsakymui gauti. Kad gautumėte atnaujinimus, kai jie atkeliauja,
kartokite `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Kiekvienam agento paleidimui taip pat galima nustatyti parinktis, kad pritaikytumėte parametrus, tokius kaip `max_tokens`, kuriuos agentas naudoja, `tools`, kuriuos agentas gali iškviesti, ir net pačią `model`, kurią agentas naudoja.

Tai naudinga atvejais, kai užduočiai atlikti reikia specifinių modelių arba įrankių.

**Įrankiai**

Įrankiai gali būti apibrėžti tiek kuriant agentą:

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

tiek paleidžiant agentą:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agentų sesijos**

Naudokite `agent.create_session()` ir perduokite tą pačią sesiją kiekvienam paleidimui, kad išlaikytumėte
pokalbio būseną tarp etapų. Paleidimas be sesijos nesidalina kontekstu
su vėlesniu paleidimu.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Tuomet galite serializuoti sesiją, kad ją išsaugotumėte vėlesniam naudojimui:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agentų tarpinė programinė įranga**

Agentai bendradarbiauja su įrankiais ir LLM, kad atliktų vartotojo užduotis. Kai kuriais atvejais norime vykdyti arba fiksuoti veiksmus tarp jų sąveikų. Agentų tarpinė programinė įranga leidžia tai padaryti per:

*Funkcinė tarpinė programinė įranga*

Ši tarpinė programinė įranga leidžia vykdyti veiksmą tarp agento ir funkcijos/įrankio, kurį jis kvies. Šios eilutės pavyzdys – kai norima fiksuoti kvietimo funkcijai informaciją.

Žemiau esančiame kode `next` nurodo, ar šaukti kitą tarpinę programinę įrangą, ar pačią funkciją.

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

*Pokalbių tarpinė programinė įranga*

Ši tarpinė programinė įranga leidžia vykdyti arba fiksuoti veiksmą tarp agento ir užklausų į LLM.

Čia yra svarbi informacija, pavyzdžiui, `messages`, siunčiama DI paslaugai.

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

Kaip aptarta `Agentic Memory` pamokoje, atmintis yra svarbus elementas, leidžiantis agentui veikti su skirtingais kontekstais. MAF siūlo keletą atminties tipų:

*Laikina atmintis*

Tai atmintis, saugoma sesijose programos veikimo metu.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Nuolatiniai pranešimai*

Ši atmintis naudojama saugant pokalbio istoriją per skirtingas sesijas. Ji apibrėžiama naudojant `chat_message_store_factory`:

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

*Dinaminė atmintis*

Ši atmintis pridedama prie konteksto prieš paleidžiant agentus. Šias atmintis galima laikyti išorinėse paslaugose, pavyzdžiui, mem0:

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

**Agentų stebėsena**

Stebėsena svarbi kuriant patikimas ir prižiūrimas agentų sistemas. MAF integruojasi su OpenTelemetry, kad teiktų sekimą ir skaitiklius geresnei stebėsenai.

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

### Darbo eiga

MAF siūlo darbo eigas, kurios yra iš anksto apibrėžti veiksmų žingsniai užduočiai atlikti, ir įtraukiami DI agentai kaip šių veiksmų komponentai.

Darbo eiga susideda iš skirtingų komponentų, leidžiančių geresnę kontrolę. Darbo eigos taip pat palaiko **daugiagentų orkestravimą** ir **taškų apsaugą**, kad būtų galima išsaugoti darbo eigos būsenas.

Pagrindiniai darbo eigos komponentai yra:

**Vykdytojai**

Vykdytojai gauna įėjimo pranešimus, atlieka jiems skirtas užduotis ir pateikia išėjimo pranešimą. Tai judina darbo eigą pirmyn, link didesnės užduoties pabaigos. Vykdytojas gali būti DI agentas arba pasirinktinė logika.

**Kraštai**

Kraštai naudojami apibrėžti pranešimų srautą darbo eigoje. Jie gali būti:

*Tiesioginiai kraštai* – paprasti vienas prie vieno ryšiai tarp vykdytojų:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Sąlyginiai kraštai* – aktyvuojami, kai įvykdoma tam tikra sąlyga. Pavyzdžiui, kai viešbučių kambariai yra neprieinami, vykdytojas gali pasiūlyti kitus variantus.

*Perjungimo atvejo kraštai* – nukreipia pranešimus skirtingiems vykdytojams pagal apibrėžtas sąlygas. Pavyzdžiui, jei keliautojas turi prioritetinę prieigą, jo užduotys bus valdomos per kitą darbo eigą.

*Išsklaidymo kraštai* – siunčia vieną pranešimą keliems tikslams.

*Sujungimo kraštai* – renka kelis pranešimus iš skirtingų vykdytojų ir siunčia į vieną tikslą.

**Įvykiai**

Siekiant geresnės darbo eigų stebėsenos, MAF siūlo įtaisytus vykdymo įvykius, įskaitant:

- `WorkflowStartedEvent`  - Prasideda darbo eigos vykdymas
- `WorkflowOutputEvent` - Darbo eiga pateikia rezultatą
- `WorkflowErrorEvent` - Darbo eiga susiduria su klaida
- `ExecutorInvokeEvent`  - Vykdytojas pradeda apdorojimą
- `ExecutorCompleteEvent`  -  Vykdytojas baigia apdorojimą
- `RequestInfoEvent` - Išduodamas užklausimas

## Pažangūs MAF modeliai

Aukščiau pateiktos skiltys apima pagrindines Microsoft Agent Framework sąvokas. Kuriant sudėtingesnius agentus, verta apsvarstyti šiuos pažangius modelius:

- **Tarpinės programinės įrangos komponavimas**: susiekite kelis tarpinės programinės įrangos tvarkyklius (registravimas, autentifikacija, greičio ribojimas), naudodami funkcijų ir pokalbių tarpinę programinę įrangą, kad tiksliai kontroliuotumėte agento elgesį.
- **Darbo eigos taškų apsauga**: naudokite darbo eigos įvykius ir serializaciją, kad išsaugotumėte ir pratęstumėte ilgai trunkančius agentų procesus.
- **Dinaminis įrankių pasirinkimas**: derinkite RAG pagal įrankių aprašymus su MAF įrankių registracija, kad pateiktumėte tik aktualius įrankius užklausai.
- **Daugiagentų perdavimas**: naudokite darbo eigos kraštus ir sąlyginius maršrutus orkestruoti specializuotų agentų perdavimą.

## LangChain / LangGraph agentų talpinimas Microsoft Foundry aplinkoje

Microsoft Agent Framework yra **framework-tarpoperatyvus** – nesate apriboti agentais, parašytais tik MAF. Jei jau turite agentą, sukurtą su **LangChain** ar **LangGraph**, galite jį paleisti kaip **Microsoft Foundry talpinamą agentą** – Foundry valdys vykdymą, sesijas, skalę, tapatybę ir protokolo galinius taškus jūsų vardu, kol jūsų agento loginė dalis liks LangGraph.

Tai atliekama su `langchain_azure_ai.agents.hosting` paketu, kuris pateikia kompiliuotą LangGraph grafiką per tas pačias protokolų sąsajas, kurias naudoja Foundry talpinami agentai.

**1. Įdiekite talpinimo papildinį:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` papildinys įdiegia Foundry protokolo bibliotekas: `azure-ai-agentserver-responses` (OpenAI suderinamą `/responses` baigtinį tašką) ir `azure-ai-agentserver-invocations` (bendrą `/invocations` baigtinį tašką).

**2. Pasirinkite talpinimo protokolą:**

| Protokolas | Talpinimo klasė | Baigtinis taškas | Naudojimo atvejis |
|----------|-----------|----------|----------|
| **Atsakymai** | `ResponsesHostServer` | `/responses` | Norite OpenAI suderinamo pokalbio, srautinio duomenų perdavimo, atsakymų istorijos ir pokalbio sriegių – rekomenduojamas numatytasis variantas pokalbių agentams. |
| **Kviesimai** | `InvocationsHostServer` | `/invocations` | Reikia nestandartinio JSON formato, webhook stiliaus galinio taško arba ne pokalbių apdorojimo. |

Kadangi **Atsakymų API yra pagrindinė agentų kūrimo sąsaja Foundry**, daugumai agentų pradėkite nuo `ResponsesHostServer`.

**3. Konfigūruokite aplinkos kintamuosius** (pirmiausia `az login`, kad `DefaultAzureCredential` galėtų autentifikuotis):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Kai agentas vėliau bus paleistas kaip talpinamas Foundry agentas, platforma automatiškai įterps `FOUNDRY_PROJECT_ENDPOINT`.

**4. Pateikite LangGraph agentą per Atsakymų protokolą:**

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

Paleiskite lokaliai su `python main.py`, tada siųskite Atsakymų užklausą adresu `http://localhost:8088/responses`.

**Pagrindinis elgesys:**

- **Pokalbiai**: klientai tęsia pokalbį perduodami `previous_response_id` arba `conversation` ID. Jei jūsų grafikas yra kompiliuotas su LangGraph tikrinimo sistema, Foundry susieja pokalbio būseną su tašku (naudokite patikimą tikrinimo sistemą gamyboje; `MemorySaver` tinka vietiniam testavimui).
- **Žmogus procese**: jei jūsų grafike naudojamas LangGraph `interrupt()`, `ResponsesHostServer` pateikia laukiančio pertraukimo įrašą kaip Atsakymų `function_call` / `mcp_approval_request` elementą, o klientai tęsia su atitinkančiu `function_call_output` / `mcp_approval_response`.
- **Diegimas Foundry**: Naudokite Azure Developer CLI – `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (vietinis, reikalauja Docker), tada `azd provision` ir `azd deploy`. Talpinamo agento diegimui reikia rolės **Foundry Project Manager**.

Šio pavyzdžio vykdoma versija yra [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pilnai peržiūrai (Kviesimų protokolas, nestandartinės užklausų schemos ir trikčių šalinimas) žr. [Talpinkite LangGraph agentus kaip Foundry talpinamus agentus](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Kodo pavyzdžiai 

„Microsoft Agent Framework“ kodo pavyzdžius rasite šiame saugykloje failuose `xx-python-agent-framework` ir `xx-dotnet-agent-framework`.

## Turite daugiau klausimų apie „Microsoft Agent Framework“?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kad susitikti su kitais besimokančiais, dalyvauti konsultacijose ir gauti atsakymus į savo AI agentų klausimus.
## Ankstesnė pamoka

[Atmintis AI agentams](../13-agent-memory/README.md)

## Kitoji pamoka

[Kuriant kompiuterio naudojimo agentus (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->