[![Kaip sukurti gerus dirbtinio intelekto agentus](../../../translated_images/lt/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Spustelėkite paveikslėlį aukščiau, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Įrankių naudojimo dizaino šablonas

Įrankiai yra įdomūs, nes jie leidžia DI agentams turėti platesnį gebėjimų spektrą. Vietoj to, kad agentas turėtų ribotą veiksmų rinkinį, pridėjus įrankį, agentas dabar gali atlikti įvairius veiksmus. Šiame skyriuje aptarsime Įrankių naudojimo dizaino šabloną, kuris aprašo, kaip DI agentai gali naudoti konkrečius įrankius savo tikslams pasiekti.

## Įvadas

Šioje pamokoje sieksime atsakyti į šiuos klausimus:

- Kas yra įrankių naudojimo dizaino šablonas?
- Kokios yra taikymo sritys?
- Kokie yra elementai/statybiniai blokai, reikalingi šiam dizaino šablonui įgyvendinti?
- Kokie ypatumai svarbūs naudojant Įrankių naudojimo dizaino šabloną, kad būtų sukurti patikimi DI agentai?

## Mokymosi tikslai

Baigę šią pamoką, gebėsite:

- Apibrėžti Įrankių naudojimo dizaino šabloną ir jo paskirtį.
- Nustatyti atvejus, kuriose srityse tinka taikyti Įrankių naudojimo dizaino šabloną.
- Suprasti pagrindinius elementus, reikalingus dizaino šablono įgyvendinimui.
- Atpažinti svarbius aspektus, užtikrinančius patikimumą naudojant šį dizaino šabloną DI agentuose.

## Kas yra Įrankių naudojimo dizaino šablonas?

**Įrankių naudojimo dizaino šablonas** orientuotas į tai, kad LLM galėtų sąveikauti su išoriniais įrankiais tam, kad pasiektų konkrečius tikslus. Įrankiai yra kodas, kurį agentas gali vykdyti, kad atliktų veiksmus. Įrankis gali būti paprasta funkcija, pavyzdžiui, skaičiuoklė, arba API iškvietimas į trečiosios šalies paslaugą, pvz., akcijų kainų paieškai ar orų prognozei. DI agentų kontekste įrankiai sukurti taip, kad agentai galėtų juos vykdyti kaip atsakymą į **modeliu sugeneruotus funkcijų kvietimus**.

## Kokiems atvejams šis dizaino šablonas gali būti taikomas?

DI agentai gali pasitelkti įrankius sudėtingoms užduotims atlikti, informacijai gauti arba sprendimams priimti. Įrankių naudojimo dizaino šablonas dažnai naudojamas scenarijuose, kuriuose reikia dinamiškai sąveikauti su išorinėmis sistemomis, tokiomis kaip duomenų bazės, žiniatinklio paslaugos ar kodo interpretuokliai. Šis gebėjimas naudingas daugeliui atvejų, įskaitant:

- **Dinaminis informacijos gavimas:** Agentai gali užklausti išorines API ar duomenų bazes, kad gautų naujausius duomenis (pvz., klausimai SQLite duomenų bazei analizei, akcijų kainų ar orų informacijos gavimui).
- **Kodo vykdymas ir interpretacija:** Agentai gali vykdyti kodą ar scenarijus matematinių problemų sprendimui, ataskaitų generavimui ar simuliacijoms.
- **Darbo eigų automatizavimas:** Pasikartojančių ar kelių žingsnių darbo srautų automatizavimas integruojant įrankius, tokius kaip užduočių planuokliai, el. pašto paslaugos ar duomenų vamzdynai.
- **Klientų aptarnavimas:** Agentai gali sąveikauti su CRM sistemomis, bilietų platformomis ar žinių bazėmis, kad spręstų vartotojų užklausas.
- **Turinio generavimas ir redagavimas:** Agentai gali naudoti įrankius, tokius kaip gramatikos tikrinimo, teksto santraukų ar turinio saugumo vertintojai, kad padėtų kuriant turinį.

## Kokie yra elementai/statybiniai blokai, reikalingi įrankių naudojimo dizaino šablonui įgyvendinti?

Šie statybiniai blokai leidžia DI agentui atlikti įvairias užduotis. Pažvelkime į pagrindinius elementus, reikalingus Įrankių naudojimo dizaino šablonui įgyvendinti:

- **Funkcijų/įrankių schemos**: Išsamūs galimų įrankių aprašymai, įskaitant funkcijos pavadinimą, paskirtį, reikalingus parametrus ir laukiamus rezultatus. Šios schemos leidžia LLM suprasti, kokie įrankiai yra prieinami ir kaip sudaryti galiojančias užklausas.

- **Funkcijos vykdymo logika**: Nustato, kaip ir kada įrankiai kviečiami, atsižvelgiant į vartotojo ketinimą ir pokalbio kontekstą. Tai gali apimti planavimo modulius, maršruto nustatymo mechanizmus ar sąlyginį srautų valdymą, kurie dinamiškai nustato įrankių naudojimą.

- **Pranešimų tvarkymo sistema**: Komponentai, valdantys pokalbio eigą tarp vartotojo įvesties, LLM atsakymų, įrankių kvietimų ir įrankių rezultatų.

- **Įrankių integracijos sistema**: Infrastruktūra, jungianti agentą su įvairiais įrankiais, nesvarbu, ar tai paprastos funkcijos, ar sudėtingos išorinės paslaugos.

- **Klaidų valdymas ir patikra**: Mechanizmai, kurie tvarko klaidas įrankių vykdyme, tikrina parametrus ir valdo netikėtas atsakymų situacijas.

- **Būsenos valdymas**: Sekamas pokalbio kontekstas, ankstesni įrankių sąveikos ir nuolatiniai duomenys, užtikrinantys nuoseklumą daugiažingsniuose pokalbiuose.

Dabar pažvelkime išsamiau į funkcijų/įrankių kvietimą.
 
### Funkcijų/įrankių kvietimas

Funkcijų kvietimas yra pagrindinis būdas, kuriuo leidžiame Didžiųjų kalbos modelių (LLM) sąveikauti su įrankiais. Dažnai „Funkcija“ ir „Įrankis“ vartojami kaip sinonimai, nes „funkcijos“ (pakartotinai naudojamo kodo blokai) yra tie „įrankiai“, kuriuos agentai naudoja užduotims atlikti. Tam, kad būtų iškviestas funkcijos kodas, LLM turi palyginti vartotojo užklausą su funkcijos aprašymu. Tam LLM siunčiama schema, kurioje yra visų galimų funkcijų aprašymai. LLM tada pasirenka tinkamiausią funkciją užduočiai ir grąžina jos pavadinimą bei argumentus. Pasirinkta funkcija iškviečiama, jos atsakymas siunčiamas atgal LLM, kuris naudoja tas žinias atsakydamas į vartotojo užklausą.

Kūrėjams, norintiems įgyvendinti funkcijų kvietimą agentams, reikės:

1. LLM modelio, palaikančio funkcijų kvietimą
2. Schemos su funkcijų aprašymais
3. Kodo kiekvienai aprašytai funkcijai

Pažvelkime į pavyzdį, kaip gauti esamą laiką mieste:

1. **Inicijuokite LLM, palaikantį funkcijų kvietimą:**

    Ne visi modeliai palaiko funkcijų kvietimą, todėl svarbu patikrinti, ar jūsų naudojamas LLM tai daro. <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> palaiko funkcijų kvietimą. Galime pradėti nuo OpenAI kliento paleidimo aplinkoje Azure OpenAI **Responses API** (stabilus `/openai/v1/` galinis taškas – `api_version` nereikia).

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Sukurkite funkcijos schemą**:

    Toliau apibrėšime JSON schemą, kuriame bus funkcijos pavadinimas, aprašymas, ką funkcija atlieka, bei funkcijos parametrų pavadinimai ir aprašymai.
    Tada perduosime šią schemą anksčiau sukurtam klientui kartu su vartotojo užklausa gauti laiką San Franciske. Svarbu pažymėti, kad grąžinamas ne galutinis atsakymas, o **įrankio kvietimas**. Kaip minėta anksčiau, LLM grąžina funkcijos, skirtos užduočiai, pavadinimą ir argumentus, kurie bus perduodami.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Funkcijos kodas, reikalingas užduočiai atlikti:**

    Dabar, kai LLM pasirinko funkciją, kurios reikia paleisti, reikia įgyvendinti ir vykdyti kodo bloką, kuris atlieka užduotį.
    Galime įgyvendinti laiką gaviančią funkciją Python kalba. Taip pat reikės parašyti kodą, kuris ištrauktų pavadinimą ir argumentus iš atsakymo pranešimo, kad gautume galutinį rezultatą.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Funkcijų kvietimas yra daugumos, jei ne visų, agentų įrankių naudojimo dizaino pagrindas, tačiau jį įgyvendinti nuo nulio kartais gali būti sudėtinga.
Kaip sužinojome [2 pamokoje](../../../02-explore-agentic-frameworks), agentiniai karkasai suteikia mums paruoštus statybinius blokus įrankių naudojimui įgyvendinti.
 
## Įrankių naudojimo pavyzdžiai su agentiniais karkasais

Štai keli pavyzdžiai, kaip galite įgyvendinti Įrankių naudojimo dizaino šabloną, naudodami skirtingus agentinius karkasus:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agent Framework</a> yra atvirojo kodo DI karkasas DI agentams kurti. Jis supaprastina funkcijų kvietimo naudojimą, leidžiant apibrėžti įrankius kaip Python funkcijas su `@tool` dekoratoriumi. Karkasas valdo komunikaciją tarp modelio ir jūsų kodo. Taip pat suteikia prieigą prie paruoštų įrankių, tokių kaip failų paieška ir kodo interpretuoklis per `FoundryChatClient`.

Žemiau pateiktas schema iliustruoja funkcijų kvietimo procesą su Microsoft Agent Framework:

![function calling](../../../translated_images/lt/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework įrankiai yra apibrėžti kaip dekoruotos funkcijos. Galime paversti anksčiau matytą `get_current_time` funkciją į įrankį, naudojant `@tool` dekoratorių. Karkasas automatiškai serializuos funkciją ir jos parametrus, kurdamas schemą, kuri bus nusiųsta LLM.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Įrankiai iš MCP serverio

Įrankiai nebūtinai turi būti funkcijos jūsų koduose. Serveris, palaikantis Model Context Protocol (MCP, aptartas [11 pamokoje](../11-agentic-protocols/README.md)), skelbia savo įrankius kartu su jų schemomis, o karkasas juos gali įkelti taip pat, kaip serializuoja dekoruotą funkciją. `MCPStreamableHTTPTool` jungiasi prie tokio serverio per HTTP, skaito įrankių schemas ir pateikia jas modeliui kartu su bet kokiais vietiniais įrankiais.

Toliau pateiktame pavyzdyje naudojamas <a href="https://keenable.ai" target="_blank">Keenable</a> teikiamas žiniatinklio paieškos serveris. Jis nemokamas ir nereikia paskyros ar API raktų (užklausos ribojamos pagal IP), todėl jums reikia tik savo modelio kredencialų. Kaip ir bet kokiam nuotoliniam įrankiui, užklausos, kurias rašo modelis, siunčiamos į tą serverį.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Serveris skelbia du įrankius, `search_web_pages` ir `fetch_page_content`. Kai reikia dabartinės informacijos, modelis kviečia `search_web_pages`, gauna atgal pavadinimus, URL ir tekstų fragmentus, ir iš jų rašo atsakymą – tas pats ciklas, kaip anksčiau matytame `get_current_time` pavyzdyje.
  
### Microsoft Foundry Agent Service

<a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> yra naujesnis agentinis karkasas, sukurtas padėti kūrėjams saugiai kurti, diegti ir plėsti kokybiškus, praplėstinius DI agentus, nereikalaujant valdyti pagrindinių skaičiavimo ir saugojimo išteklių. Jis ypač naudingas įmonių programoms, nes yra visiškai valdomas servisas su įmonių lygio saugumu.

Palyginti su tiesioginiu LLM API naudojimu, Microsoft Foundry Agent Service suteikia keletą privalumų:

- Automatinis įrankių kvietimas – nereikia atskirai analizuoti įrankio kvietimo, jį vykdyti ir tvarkyti atsakymą; visa tai atliekama serverio pusėje
- Saugiai valdomi duomenys – vietoj savo pokalbio būsenos valdymo galite pasikliauti pokalbių temomis, kuriose saugoma visa reikalinga informacija
- Prieš paruošti įrankiai – Įrankiai, leidžiantys sąveikauti su duomenų šaltiniais, tokiais kaip Bing, Azure AI Search ir Azure Functions.

Microsoft Foundry Agent Service įrankius galima suskirstyti į dvi kategorijas:

1. Žinių įrankiai:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/bing-grounding?tabs=python&pivots=overview" target="_blank">Pagrindimas su Bing Search</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/file-search?tabs=python&pivots=overview" target="_blank">Failų paieška</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-ai-search?tabs=azurecli%2Cpython&pivots=overview-azure-ai-search" target="_blank">Azure AI Search</a>

2. Veiksmų įrankiai:
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/function-calling?tabs=python&pivots=overview" target="_blank">Funkcijų kvietimas</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/code-interpreter?tabs=python&pivots=overview" target="_blank">Kodo interpretuoklis</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/openapi-spec?tabs=python&pivots=overview" target="_blank">Įrankiai, apibrėžti OpenAPI</a>
    - <a href="https://learn.microsoft.com/azure/ai-services/agents/how-to/tools/azure-functions?pivots=overview" target="_blank">Azure Functions</a>

Agentų servisas leidžia naudoti šiuos įrankius kartu kaip `toolset`. Taip pat naudojami `threads`, kurie seka konkretaus pokalbio žinučių istoriją.

Įsivaizduokite, kad esate pardavimų agentas kompanijoje Contoso. Norite sukurti pokalbių agentą, kuris galėtų atsakyti į klausimus apie jūsų pardavimų duomenis.

Šis paveikslėlis iliustruoja, kaip galėtumėte naudoti Microsoft Foundry Agent Service savo pardavimų duomenų analizei:

![Agentų servisas veiksme](../../../translated_images/lt/agent-service-in-action.34fb465c9a84659e.webp)

Norėdami naudoti bet kurį iš šių įrankių su servisu, galime sukurti klientą ir apibrėžti įrankį arba įrankių rinkinį. Praktiniam įgyvendinimui galime naudoti šį Python kodą. LLM galės pažvelgti į įrankių rinkinį ir nuspręsti, ar naudoti vartotojo sukurtą funkciją `fetch_sales_data_using_sqlite_query`, ar iš anksto paruoštą Kodo interpretuoklį, atsižvelgiant į vartotojo užklausą.

```python 
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from fetch_sales_data_functions import fetch_sales_data_using_sqlite_query # fetch_sales_data_using_sqlite_query function which can be found in a fetch_sales_data_functions.py file.
from azure.ai.projects.models import ToolSet, FunctionTool, CodeInterpreterTool

project_client = AIProjectClient.from_connection_string(
    credential=DefaultAzureCredential(),
    conn_str=os.environ["PROJECT_CONNECTION_STRING"],
)

# Initialize toolset
toolset = ToolSet()

# Initialize function calling agent with the fetch_sales_data_using_sqlite_query function and adding it to the toolset
fetch_data_function = FunctionTool(fetch_sales_data_using_sqlite_query)
toolset.add(fetch_data_function)

# Initialize Code Interpreter tool and adding it to the toolset. 
code_interpreter = CodeInterpreterTool()
toolset.add(code_interpreter)

agent = project_client.agents.create_agent(
    model="gpt-5-mini", name="my-agent", instructions="You are helpful agent", 
    toolset=toolset
)
```

## Kokie ypatumai svarbūs naudojant Įrankių naudojimo dizaino šabloną, kad būtų sukurti patikimi DI agentai?

Dažnas rūpestis dėl LLM dinamiškai generuojamo SQL yra saugumas, ypač SQL injekcijos ar kenkėjiškų veiksmų, tokių kaip duomenų bazės naikinimas ar klastojimas, rizika. Nors šie rūpesčiai yra pateisinami, juos galima veiksmingai sumažinti tinkamai sukonfigūravus duomenų bazės prieigos teises. Daugumai duomenų bazių tai reiškia konfigūraciją kaip tik skaitymui. Tokios duomenų bazių paslaugos kaip PostgreSQL ar Azure SQL aplikacijai turėtų būti priskirta tik skaitymo (SELECT) rolė.

Programėlės paleidimas saugioje aplinkoje dar labiau sustiprina apsaugą. Įmonių scenarijuose duomenys dažniausiai išskiriami ir transformuojami iš operacinių sistemų į tik skaitomą duomenų bazę ar duomenų sandėlį su draugiška schema. Šis metodas užtikrina, kad duomenys yra saugūs, optimizuoti našumui ir prieinamumui, o programėlė turi ribotą, tik skaitymui skirtą prieigą.

## Pavyzdiniai kodai

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Turite daugiau klausimų apie Įrankių naudojimo dizaino šablonus?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kad susitikti su kitais besimokančiais, dalyvauti konsultacijose ir gauti atsakymus į klausimus apie DI agentus.

## Papildomi ištekliai

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agentų paslaugų dirbtuvės</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Kūrybinio Rašytojo Daugiaprogramių Dirbtuvės</a>
- <a href="https://learn.microsoft.com/azure/ai-services/agents/overview" target="_blank">Microsoft Agentų Sistema Apžvalga</a>

## Šio agento greitas testavimas (pasirinktinai)

Išmokę diegti agentus [16 pamokoje](../16-deploying-scalable-agents/README.md), galite greitai patikrinti šios pamokos `TravelToolAgent` (ar jis vis dar naudoja savo įrankius ir atsako?) naudodami [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Žr. [`tests/README.md`](../tests/README.md), kaip jį vykdyti.

## Ankstesnė pamoka

[Agentinių Dizaino Šablonų Suvokimas](../03-agentic-design-patterns/README.md)

## Sekanti pamoka

[Agentinė RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->