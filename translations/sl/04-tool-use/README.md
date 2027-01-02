[![Kako zasnovati dobre agente UI](../../../translated_images/sl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Načrtovni vzorec uporabe orodij

Orodja so zanimiva, ker agentom UI omogočajo širši nabor zmogljivosti. Namesto da bi agent lahko izvedel le omejen nabor dejanj, lahko z dodajanjem orodja zdaj izvede širok nabor dejanj. V tem poglavju si bomo ogledali načrtovni vzorec uporabe orodij, ki opisuje, kako lahko agenti UI uporabljajo določena orodja za doseganje svojih ciljev.

## Uvod

V tej lekciji bomo odgovorili na naslednja vprašanja:

- Kaj je načrtovni vzorec uporabe orodij?
- Za katere primere uporabe ga lahko uporabimo?
- Kateri so elementi/gradniki, potrebni za uveljavitev načrtovnega vzorca?
- Katere posebne vidike je treba upoštevati pri uporabi načrtovnega vzorca uporabe orodij za gradnjo zaupanja vrednih agentov UI?

## Cilji učenja

Po zaključku te lekcije boste znali:

- Opredeliti načrtovni vzorec uporabe orodij in njegov namen.
- Prepoznati primere uporabe, pri katerih je načrtovni vzorec uporabe orodij primeren.
- Razumeti ključne elemente, potrebne za uveljavitev načrtovnega vzorca.
- Prepoznati vidike, ki zagotavljajo zaupanje v agente UI, ki uporabljajo ta načrtovni vzorec.

## Kaj je načrtovni vzorec uporabe orodij?

Načrtovni vzorec **uporabe orodij** se osredotoča na to, da LLM-om omogoči interakcijo z zunanjimi orodji za doseganje določenih ciljev. Orodja so koda, ki jo lahko agent izvede za opravljanje dejanj. Orodje je lahko preprosta funkcija, na primer kalkulator, ali klic API-ja storitve drugega ponudnika, na primer za poizvedbo o ceni delnice ali vremenski napovedi. V okviru agentov UI so orodja zasnovana tako, da jih agenti izvedejo kot odziv na **klice funkcij, ki jih ustvari model**.

## Za katere primere uporabe ga lahko uporabimo?

Agenti UI lahko uporabljajo orodja za izvajanje zapletenih opravil, pridobivanje informacij ali sprejemanje odločitev. Načrtovni vzorec uporabe orodij se pogosto uporablja v primerih, ki zahtevajo dinamično interakcijo z zunanjimi sistemi, kot so podatkovne zbirke, spletne storitve ali tolmači kode. Ta zmožnost je uporabna za številne različne primere uporabe, med drugim:

- **Dinamično pridobivanje informacij:** Agenti lahko poizvedujejo po zunanjih API-jih ali podatkovnih zbirkah in pridobivajo najnovejše podatke (npr. poizvedovanje po podatkovni zbirki SQLite za analizo podatkov, pridobivanje cen delnic ali vremenskih podatkov).
- **Izvajanje in tolmačenje kode:** Agenti lahko izvajajo kodo ali skripte za reševanje matematičnih problemov, ustvarjanje poročil ali izvajanje simulacij.
- **Avtomatizacija potekov dela:** Avtomatizacija ponavljajočih se ali večstopenjskih potekov dela z integracijo orodij, kot so razporejevalniki opravil, e-poštne storitve ali podatkovni cevovodi.
- **Podpora strankam:** Agenti lahko sodelujejo s sistemi CRM, platformami za podporo ali zbirkami znanja, da rešujejo uporabniška vprašanja.
- **Ustvarjanje in urejanje vsebine:** Agenti lahko pri ustvarjanju vsebine uporabljajo orodja, kot so preverjalniki slovnice, povzemalniki besedil ali orodja za ocenjevanje varnosti vsebine.

## Kateri so elementi/gradniki, potrebni za uveljavitev načrtovnega vzorca uporabe orodij?

Ti gradniki agentu UI omogočajo izvajanje širokega nabora opravil. Oglejmo si ključne elemente, potrebne za uveljavitev načrtovnega vzorca uporabe orodij:

- **Sheme/funkcij/orodij**: Podrobne opredelitve razpoložljivih orodij, vključno z imenom funkcije, namenom, zahtevanimi parametri in pričakovanimi izhodi. Te sheme LLM-u omogočajo razumeti, katera orodja so na voljo in kako sestaviti veljavne zahteve.

- **Logika izvajanja funkcij**: Določa, kako in kdaj se orodja prikličejo glede na uporabnikov namen in kontekst pogovora. Vključuje lahko module za načrtovanje, mehanizme za usmerjanje ali pogojne poteke, ki dinamično določajo uporabo orodij.

- **Sistem za obravnavo sporočil**: Komponente, ki upravljajo potek pogovora med uporabniškimi vnosi, odgovori LLM-a, klici orodij in izhodi orodij.

- **Ogrodje za integracijo orodij**: Infrastruktura, ki agenta povezuje z različnimi orodji, ne glede na to, ali gre za preproste funkcije ali zapletene zunanje storitve.

- **Obravnava napak in preverjanje veljavnosti**: Mehanizmi za obravnavo napak pri izvajanju orodij, preverjanje veljavnosti parametrov in upravljanje nepričakovanih odgovorov.

- **Upravljanje stanja**: Spremlja kontekst pogovora, prejšnje interakcije z orodji in trajne podatke, da zagotovi doslednost v pogovorih z več izmenjavami.

Nato si podrobneje oglejmo/klicanje funkcij/orodij.
 
### Klicanje/funkcij/orodij

Klicanje funkcij je glavni način, s katerim velikim jezikovnim modelom omogočamo (LLM-om) interakcijo z orodji. Izraza »funkcija« in »orodje« se pogosto uporabljata izmenično, saj so »funkcije« (bloki kode za večkratno uporabo) »orodja«, ki jih agenti uporabljajo za izvajanje opravil. Da se koda funkcije izvede, mora LLM primerjati uporabnikovo zahtevo z opisom funkcije. Zato LLM-u pošljemo shemo z opisi vseh razpoložljivih funkcij. LLM nato izbere najprimernejšo funkcijo za opravilo ter vrne njeno ime in argumente. Izbrana funkcija se izvede, njen odgovor pa se pošlje nazaj LLM-u, ki te informacije uporabi za odgovor na uporabnikovo zahtevo.

Za uveljavitev klicanja funkcij v agentih morajo razvijalci zagotoviti:

1. model LLM, ki podpira klicanje funkcij
2. shemo z opisi funkcij
3. kodo za vsako opisano funkcijo

Za ponazoritev uporabimo primer pridobivanja trenutnega časa v mestu:

1. **Inicializirajte LLM, ki podpira klicanje funkcij:**

    Vsi modeli ne podpirajo klicanja funkcij, zato je pomembno preveriti, ali ga podpira LLM, ki ga uporabljate.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> podpira klicanje funkcij. Začnemo lahko tako, da inicializiramo odjemalca OpenAI za Azure OpenAI **API Responses** (stabilno `/openai/v1/` končno točko — brez `api_version` potrebnega). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Ustvarite shemo funkcije**:

    Nato bomo določili shemo JSON, ki vsebuje ime funkcije, opis njenega delovanja ter imena in opise njenih parametrov.
    To shemo bomo nato skupaj z uporabnikovo zahtevo za iskanje časa v San Franciscu posredovali prej ustvarjenemu odjemalcu. Pomembno je vedeti, da je rezultat **klic orodja** in ne **končni** odgovor na vprašanje. Kot smo že omenili, LLM vrne ime funkcije, ki jo je izbral za opravilo, in argumente, ki ji bodo posredovani.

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
  
1. **Koda funkcije, potrebna za izvedbo opravila:**

    Ko LLM izbere funkcijo, ki jo je treba zagnati, je treba napisati in izvesti kodo za izvedbo opravila.
    Kodo za pridobivanje trenutnega časa lahko napišemo v Pythonu. Napisati moramo tudi kodo za pridobivanje imena in argumentov iz response_message za pridobitev končnega rezultata.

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

Klicanje funkcij je osrednji del večine, če ne kar vseh načrtovnih vzorcev uporabe orodij v agentih, vendar je lahko njegova uvedba od začetka zahtevna.
Kot smo izvedeli v [2. lekciji](../../../02-explore-agentic-frameworks) nam ogrodja za agente ponujajo vnaprej pripravljene gradnike za uveljavitev uporabe orodij.
 
## Primeri uporabe orodij z ogrodji za agente

Tukaj je nekaj primerov uveljavitve načrtovnega vzorca uporabe orodij z različnimi ogrodji za agente:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> je odprtokodno ogrodje UI za gradnjo agentov UI. Poenostavi uporabo klicanja funkcij, saj omogoča opredelitev orodij kot funkcij Python z `@tool` dekoratorjem. Ogrodje upravlja izmenjavo sporočil med modelom in vašo kodo. Omogoča tudi dostop do vnaprej pripravljenih orodij, kot sta File Search in Code Interpreter, prek `FoundryChatClient`.

Naslednji diagram prikazuje postopek klicanja funkcij z ogrodjem Microsoft Agent Framework:

![klicanje funkcij](../../../translated_images/sl/functioncalling-diagram.a84006fc287f6014.webp)

V ogrodju Microsoft Agent Framework so orodja opredeljena kot funkcije z dekoratorji. Prejšnjo `get_current_time` funkcijo lahko pretvorimo v orodje z uporabo `@tool` dekoratorja. Ogrodje bo samodejno serializiralo funkcijo in njene parametre ter ustvarilo shemo, ki jo pošlje LLM-u.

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

#### Orodja iz strežnika MCP

Orodij ni treba opredeliti kot funkcije v lastni kodi. Strežnik, ki podpira protokol Model Context Protocol (MCP, predstavljen v [11. lekciji](../11-agentic-protocols/README.md)) objavi svoja orodja skupaj z njihovimi shemami, ogrodje pa jih lahko naloži enako kot serializira funkcijo z dekoratorjem. `MCPStreamableHTTPTool` se poveže s takim strežnikom prek HTTP-ja, prebere sheme orodij in jih skupaj z morebitnimi lokalnimi orodji ponudi modelu.

Spodnji primer uporablja strežnik za spletno iskanje, ki ga gosti <a href="https://keenable.ai" target="_blank">Keenable</a>. Uporaba je brezplačna in ne zahteva računa ali ključa API (število zahtev je omejeno glede na naslov IP), zato potrebujete le poverilnice za svoj model. Tako kot pri vsakem oddaljenem orodju se poizvedbe, ki jih sestavi model, pošljejo temu strežniku.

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

Strežnik objavi dve orodji, `search_web_pages` in `fetch_page_content`. Ko vprašanje zahteva najnovejše informacije, model pokliče `search_web_pages`, prejme naslove, URL-je in izseke besedila ter na njihovi podlagi sestavi odgovor; gre za enak cikel kot v `get_current_time` zgornjem primeru.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) je upravljana storitev, ne drugo ogrodje za agente. Pomembno je, kje se orodje izvaja: Foundry izvaja gostovana orodja, kot je Code Interpreter, medtem ko mora vaša aplikacija izvesti klic funkcije po meri in vrniti njegov rezultat. Pogovor lahko shrani zgodovino med posameznimi izmenjavami; klasični API/run za niti ni potreben.

Predstavljajte si prodajnega analitika v podjetju Contoso. Lokalna funkcija bi lahko pridobila dovoljene podatke o prodaji. Gostovano orodje bi nato lahko analiziralo te podatke, ne da bi izvajalo kodo, ki jo ustvari model, na analitikovi delovni postaji.

![Storitev Agentic v praksi](../../../translated_images/sl/agent-service-in-action.34fb465c9a84659e.webp)

Naslednji primer uporablja sintetične podatke in prikazuje samo korak analize. Neposredno pokliče projektni API Responses, ne da bi ustvaril trajnega agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) zahteva podprt model in regijo ter lahko povzroči dodatne stroške za vsebnik. Za to lekcijsko beležnico **ni** potreben.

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

## Katere posebne vidike je treba upoštevati pri uporabi načrtovnega vzorca uporabe orodij za gradnjo zaupanja vrednih agentov UI?

Pogosta skrb glede SQL-a, ki ga dinamično ustvarijo LLM-i, je varnost, zlasti tveganje vbrizgavanja SQL-a ali zlonamernih dejanj, kot sta brisanje ali spreminjanje podatkovne zbirke. Te skrbi so upravičene, vendar jih je mogoče učinkovito ublažiti s pravilno nastavitvijo dovoljenj za dostop do podatkovne zbirke. Pri večini podatkovnih zbirk to pomeni, da jo nastavite samo za branje. Pri storitvah podatkovnih zbirk, kot sta PostgreSQL ali Azure SQL, je treba aplikaciji dodeliti vlogo (SELECT) , ki omogoča samo branje.

Zaščito še dodatno izboljša izvajanje aplikacije v varnem okolju. V podjetjih se podatki običajno pridobijo iz operativnih sistemov in pretvorijo v podatkovno zbirko ali podatkovno skladišče, ki omogoča samo branje in ima uporabniku prijazno shemo. Tako so podatki varni in optimizirani za zmogljivost ter dostopnost, aplikacija pa ima omejen dostop, ki omogoča samo branje.

## Vzorčne kode

Dokončajte [nastavitev beležnice Foundry](../00-course-setup/README.md#verify-your-setup). Beležnica Python uporablja lokalne funkcije orodij; ne potrebuje oddaljenega strežnika orodij ali ključa API za model.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Imate še kakšno vprašanje o načrtovnih vzorcih uporabe orodij?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ter spoznajte druge udeležence, udeležite se uradnih ur in dobite odgovore na vprašanja o agentih UI.

## Dodatni viri

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Delavnica o storitvi Azure AI Agents</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Delavnica Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled ogrodja Microsoft Agent Framework</a>

## Preizkus delovanja tega agenta (Izbirno)

Ko se naučite uvajati agente v [16. lekciji](../16-deploying-scalable-agents/README.md), lahko preizkusite delovanje agenta iz te lekcije in preverite, ali še vedno kliče svoja orodja in odgovarja, `TravelToolAgent` (ali še vedno kliče svoja orodja in odgovarja?) z [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Oglejte si [`tests/README.md`](../tests/README.md) navodila za zagon.

## Prejšnja lekcija

[Razumevanje načrtovnih vzorcev za agente](../03-agentic-design-patterns/README.md)

## Naslednja lekcija

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->