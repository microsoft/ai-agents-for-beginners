[![Kaip kurti gerus DI agentus](../../../translated_images/lt/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Spustelėkite aukščiau esantį paveikslėlį, kad peržiūrėtumėte šios pamokos vaizdo įrašą)_

# Įrankių naudojimo projektavimo šablonas

Įrankiai įdomūs tuo, kad suteikia DI agentams daugiau galimybių. Užuot turėjęs ribotą veiksmų, kuriuos gali atlikti, rinkinį, agentas, pridėjus įrankį, gali atlikti daug įvairių veiksmų. Šiame skyriuje apžvelgsime įrankių naudojimo projektavimo šabloną, kuriame aprašoma, kaip DI agentai gali naudoti konkrečius įrankius savo tikslams pasiekti.

## Įvadas

Šioje pamokoje atsakysime į šiuos klausimus:

- Kas yra įrankių naudojimo projektavimo šablonas?
- Kokiais atvejais jį galima taikyti?
- Kokie yra elementai/ir pagrindinės sudedamosios dalys, reikalingos šiam projektavimo šablonui įgyvendinti?
- Į ką reikia atsižvelgti naudojant įrankių naudojimo projektavimo šabloną patikimiems DI agentams kurti?

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Apibrėžti įrankių naudojimo projektavimo šabloną ir jo paskirtį.
- Nustatyti atvejus, kai galima taikyti įrankių naudojimo projektavimo šabloną.
- Suprasti pagrindinius elementus, reikalingus šiam projektavimo šablonui įgyvendinti.
- Atpažinti, į ką reikia atsižvelgti, kad pagal šį projektavimo šabloną sukurti DI agentai būtų patikimi.

## Kas yra įrankių naudojimo projektavimo šablonas?

Šis **įrankių naudojimo projektavimo šablonas** suteikia LLM galimybę sąveikauti su išoriniais įrankiais siekiant konkrečių tikslų. Įrankiai – tai kodas, kurį agentas gali vykdyti veiksmams atlikti. Įrankis gali būti paprasta funkcija, pavyzdžiui, skaičiuotuvas, arba API iškvietimas į trečiosios šalies paslaugą, pavyzdžiui, akcijų kainoms ar orų prognozei gauti. DI agentų kontekste įrankiai skirti agentams vykdyti pagal **modelio sugeneruotus funkcijų iškvietimus**.

## Kokiais atvejais jį galima taikyti?

DI agentai gali pasitelkti įrankius sudėtingoms užduotims atlikti, informacijai gauti ar sprendimams priimti. Įrankių naudojimo projektavimo šablonas dažnai taikomas tais atvejais, kai reikia dinamiškai sąveikauti su išorinėmis sistemomis, pavyzdžiui, duomenų bazėmis, žiniatinklio paslaugomis ar kodo interpretatoriais. Ši galimybė praverčia įvairiais atvejais, įskaitant:

- **Dinaminis informacijos gavimas:** Agentai gali pateikti užklausas išorinėms API arba duomenų bazėms ir gauti naujausius duomenis (pvz., pateikti užklausą SQLite duomenų bazei duomenų analizei, gauti akcijų kainas arba orų informaciją).
- **Kodo vykdymas ir interpretavimas:** Agentai gali vykdyti kodą ar scenarijus, kad spręstų matematinius uždavinius, generuotų ataskaitas arba atliktų simuliacijas.
- **Darbo eigos automatizavimas:** Pasikartojančių arba kelių etapų darbo eigų automatizavimas integruojant tokius įrankius kaip užduočių planuokliai, el. pašto paslaugos ar duomenų srautai.
- **Klientų aptarnavimas:** Agentai gali sąveikauti su CRM sistemomis, užklausų valdymo platformomis ar žinių bazėmis, kad išspręstų naudotojų klausimus.
- **Turinio kūrimas ir redagavimas:** Agentai gali pasitelkti tokius įrankius kaip gramatikos tikrintuvai, teksto santraukų kūrimo priemonės ar turinio saugos vertinimo įrankiai ir taip padėti kurti turinį.

## Kokie yra elementai/ir pagrindinės sudedamosios dalys, reikalingos įrankių naudojimo projektavimo šablonui įgyvendinti?

Šios pagrindinės sudedamosios dalys leidžia DI agentui atlikti daug įvairių užduočių. Apžvelkime pagrindinius elementus, reikalingus įrankių naudojimo projektavimo šablonui įgyvendinti:

- **Funkcijų/įrankių schemos**: Išsamūs turimų įrankių aprašai, įskaitant funkcijos pavadinimą, paskirtį, privalomus parametrus ir laukiamus rezultatus. Šios schemos leidžia LLM suprasti, kokie įrankiai yra prieinami ir kaip sudaryti tinkamas užklausas.

- **Funkcijų vykdymo logika**: Nustato, kaip ir kada iškviečiami įrankiai, atsižvelgiant į naudotojo ketinimus ir pokalbio kontekstą. Tai gali apimti planavimo modulius, maršrutizavimo mechanizmus arba sąlygines sekas, kurios dinamiškai parenka įrankio naudojimą.

- **Pranešimų apdorojimo sistema**: Komponentai, valdantys pokalbio eigą tarp naudotojo įvesties, LLM atsakymų, įrankių iškvietimų ir įrankių rezultatų.

- **Įrankių integravimo sistema**: Infrastruktūra, jungianti agentą su įvairiais įrankiais – tiek paprastomis funkcijomis, tiek sudėtingomis išorinėmis paslaugomis.

- **Klaidų apdorojimas ir tikrinimas**: Mechanizmai, skirti įrankių vykdymo klaidoms apdoroti, parametrams tikrinti ir netikėtiems atsakymams valdyti.

- **Būsenos valdymas**: Stebi pokalbio kontekstą, ankstesnes sąveikas su įrankiais ir išsaugomus duomenis, kad būtų užtikrintas nuoseklumas kelių ėjimų sąveikose.

Toliau išsamiau apžvelkime/funkcijų ir įrankių iškvietimą.
 
### Funkcijų/ir įrankių iškvietimas

Funkcijų iškvietimas yra pagrindinis būdas, kuriuo suteikiame didiesiems kalbos modeliams ((LLM)) galimybę sąveikauti su įrankiais. Dažnai matysite, kad terminai „funkcija“ ir „įrankis“ vartojami pakaitomis, nes „funkcijos“ (pakartotinai naudojamo kodo blokai) yra įrankiai, kuriuos agentai naudoja užduotims atlikti. Kad būtų galima vykdyti funkcijos kodą, LLM turi palyginti naudotojo užklausą su funkcijos aprašu. Tam LLM pateikiama schema, kurioje aprašytos visos prieinamos funkcijos. Tada LLM parenka užduočiai tinkamiausią funkciją ir pateikia jos pavadinimą bei argumentus. Pasirinkta funkcija iškviečiama, jos atsakymas grąžinamas LLM, kuris, remdamasis gauta informacija, atsako į naudotojo užklausą.

Kad galėtumėte įdiegti funkcijų iškvietimą agentuose, jums reikės:

1. LLM modelio, palaikančio funkcijų iškvietimą
2. schemos su funkcijų aprašais
3. kiekvienos aprašytos funkcijos kodo

Pateiksime pavyzdį, kaip gauti dabartinį laiką mieste:

1. **Inicijuokite funkcijų iškvietimą palaikantį LLM:**

    Ne visi modeliai palaiko funkcijų iškvietimą, todėl svarbu patikrinti, ar jūsų naudojamas LLM jį palaiko.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> palaiko funkcijų iškvietimą. Pradėkime inicijuodami OpenAI klientą, skirtą Azure OpenAI **Responses API** (stabiliuoju `/openai/v1/` galiniu tašku – nereikia `api_version` nurodyti). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Sukurkite funkcijos schemą**:

    Toliau apibrėšime JSON schemą, kurioje bus nurodytas funkcijos pavadinimas, jos atliekamos funkcijos aprašas ir funkcijos parametrų pavadinimai bei aprašai.
    Tada perduosime šią schemą anksčiau sukurtam klientui kartu su naudotojo užklausa sužinoti laiką San Fransiske. Svarbu atkreipti dėmesį, kad grąžinamas **įrankio iškvietimas** o ne **galutinis** atsakymas į klausimą. Kaip minėta anksčiau, LLM grąžina užduočiai pasirinktą funkcijos pavadinimą ir jai perduodamus argumentus.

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
  
1. **Užduočiai atlikti reikalingas funkcijos kodas:**

    LLM pasirinkus vykdytiną funkciją, reikia įdiegti ir vykdyti užduotį atliekantį kodą.
    Galime parašyti Python kodą, kuris gautų dabartinį laiką. Taip pat reikės parašyti kodą, kuris ištrauktų pavadinimą ir argumentus iš response_message ir gautų galutinį rezultatą.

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

Funkcijų iškvietimas yra daugelio, jei ne visų, agentų įrankių naudojimo projektavimo sprendimų pagrindas, tačiau kartais jį gali būti sudėtinga įdiegti nuo nulio.
Kaip sužinojome [2 pamokoje](../../../02-explore-agentic-frameworks) agentų kūrimo sistemos suteikia iš anksto paruoštų pagrindinių komponentų, padedančių įdiegti įrankių naudojimą.
 
## Įrankių naudojimo pavyzdžiai su agentų kūrimo sistemomis

Štai keletas pavyzdžių, kaip įgyvendinti įrankių naudojimo projektavimo šabloną naudojant įvairias agentų kūrimo sistemas:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> yra atvirojo kodo DI sistema, skirta DI agentams kurti. Ji supaprastina funkcijų iškvietimą – įrankius galima apibrėžti kaip Python funkcijas naudojant `@tool` dekoratorių. Sistema pasirūpina modelio ir jūsų kodo tarpusavio komunikacija. Be to, ji suteikia prieigą prie iš anksto paruoštų įrankių, tokių kaip „File Search“ ir „Code Interpreter“, per `FoundryChatClient`.

Toliau pateiktoje diagramoje pavaizduotas funkcijų iškvietimo procesas naudojant Microsoft Agent Framework:

![funkcijų iškvietimas](../../../translated_images/lt/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Framework įrankiai apibrėžiami kaip dekoratoriais pažymėtos funkcijos. Galime ankstesnę `get_current_time` funkciją, kurią jau aptarėme, paversti įrankiu naudodami `@tool` dekoratorių. Sistema automatiškai serializuos funkciją ir jos parametrus, sukurs schemą ir perduos ją LLM.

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

Įrankiai nebūtinai turi būti jūsų kode apibrėžtos funkcijos. Serveris, palaikantis „Model Context Protocol“ (MCP, aptartą [11 pamokoje](../11-agentic-protocols/README.md)) paskelbia savo įrankius kartu su jų schemomis, o sistema gali juos įkelti taip pat, kaip serializuoja dekoratoriumi pažymėtą funkciją. `MCPStreamableHTTPTool` prisijungia prie tokio serverio per HTTP, nuskaito įrankių schemas ir pateikia jas modeliui kartu su visais vietiniais įrankiais.

Toliau pateiktame pavyzdyje naudojamas žiniatinklio paieškos serveris, kurį teikia <a href="https://keenable.ai" target="_blank">Keenable</a>. Juo galima naudotis nemokamai, nereikia paskyros ar API rakto (užklausų dažnis ribojamas pagal IP adresą), todėl reikia tik jūsų modeliui skirtų prieigos duomenų. Kaip ir naudojant bet kurį nuotolinį įrankį, modelio parengtos užklausos siunčiamos šiam serveriui.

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

Serveris pateikia du įrankius: `search_web_pages` ir `fetch_page_content`. Kai klausimui reikia naujausios informacijos, modelis iškviečia `search_web_pages`, gauna pavadinimus, URL ir teksto ištraukas, o tada, remdamasis jais, parengia atsakymą – taip pat, kaip aprašyta `get_current_time` ankstesniame pavyzdyje.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) yra valdoma paslauga, o ne atskira agentų kūrimo sistema. Svarbu, kur vykdomas įrankis: Foundry vykdo joje talpinamus įrankius, pavyzdžiui, Code Interpreter, o tinkintos funkcijos iškvietimą turi vykdyti jūsų programa ir grąžinti jo rezultatą. Pokalbio istoriją galima išsaugoti tarp ėjimų; klasikinė gijos/vykdymo API nereikalinga.

Įsivaizduokite „Contoso“ pardavimų analitiką. Vietinė funkcija galėtų gauti įgaliotiesiems naudotojams prieinamus pardavimo duomenis. Tada talpinamas įrankis galėtų juos išanalizuoti nevykdydamas modelio sugeneruoto kodo analitiko darbo vietoje.

![Agentų paslauga veikia](../../../translated_images/lt/agent-service-in-action.34fb465c9a84659e.webp)

Toliau pateiktame pavyzdyje analizuojami sintetiniai duomenys. Tiesiogiai iškviečiama projekto Responses API, nesukuriant nuolatinio agento. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) reikalingas palaikomas modelis ir regionas, be to, gali būti taikomas atskiras mokestis už konteinerį. Jis **nėra** būtinas šios pamokos bloknote.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Į ką reikia atsižvelgti naudojant įrankių naudojimo projektavimo šabloną patikimiems DI agentams kurti?

Dažnas susirūpinimą keliantis aspektas, kai LLM dinamiškai generuoja SQL užklausas, yra saugumas, ypač SQL injekcijų ar kenkėjiškų veiksmų, pavyzdžiui, duomenų bazės ištrynimo arba klastojimo, rizika. Nors šie nuogąstavimai pagrįsti, tinkamai sukonfigūravus prieigos prie duomenų bazės teises juos galima veiksmingai sumažinti. Daugumoje duomenų bazių tai reiškia, kad duomenų bazė nustatoma kaip tik skaitoma. Naudojant tokias duomenų bazių paslaugas kaip PostgreSQL arba Azure SQL, programai reikėtų priskirti tik skaitomą (SELECT) vaidmenį.

Dar labiau apsaugą sustiprina programos vykdymas saugioje aplinkoje. Įmonėse duomenys paprastai išskiriami iš operacinių sistemų, transformuojami ir perkeliami į tik skaitomą duomenų bazę arba duomenų saugyklą su patogia schema. Taip užtikrinama, kad duomenys būtų saugūs, optimizuoti našumui ir pasiekiamumui, o programai būtų suteikta tik ribota, tik skaitymo prieiga.

## Pavyzdiniai kodai

Užbaikite [Foundry bloknoto sąranką](../00-course-setup/README.md#verify-your-setup). Python bloknote naudojamos vietinės įrankių funkcijos; nuotolinio įrankių serverio ar modelio API rakto nereikia.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Turite daugiau klausimų apie įrankių naudojimo projektavimo šablonus?

Prisijunkite prie [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ir bendraukite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose bei gaukite atsakymus į klausimus apie DI agentus.

## Papildomi ištekliai

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service seminaras</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">„Contoso Creative Writer“ kelių agentų seminaras</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework apžvalga</a>

## Šio agento patikrinimas (Pasirinktinai)

Išmokę diegti agentus [16 pamokoje](../16-deploying-scalable-agents/README.md), galite greitai patikrinti, ar šios pamokos agentas `TravelToolAgent` (vis dar iškviečia įrankius ir pateikia atsakymą?) naudodami [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Kaip jį paleisti, sužinosite [`tests/README.md`](../tests/README.md) .

## Ankstesnė pamoka

[Agentų projektavimo šablonų supratimas](../03-agentic-design-patterns/README.md)

## Kita pamoka

[Agentinė RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->