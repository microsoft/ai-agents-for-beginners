[![Kako zasnovati dobre agente UI](../../../translated_images/sl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Vzorec zasnove uporabe orodij

Orodja so zanimiva, ker agentom UI omogočajo širši nabor zmožnosti. Namesto da bi bil agent omejen na določena dejanja, lahko z dodajanjem orodja izvaja širok nabor dejanj. V tem poglavju si bomo ogledali vzorec zasnove uporabe orodij, ki opisuje, kako lahko agenti UI uporabljajo določena orodja za doseganje svojih ciljev.

## Uvod

V tej lekciji bomo odgovorili na naslednja vprašanja:

- Kaj je vzorec zasnove uporabe orodij?
- V katerih primerih uporabe ga lahko uporabimo?
- Kateri elementi/gradniki so potrebni za izvedbo vzorca zasnove?
- Na kaj moramo biti posebej pozorni pri uporabi vzorca zasnove uporabe orodij za razvoj zaupanja vrednih agentov UI?

## Učni cilji

Po zaključku te lekcije boste znali:

- Opredeliti vzorec zasnove uporabe orodij in njegov namen.
- Prepoznati primere, v katerih je mogoče uporabiti vzorec zasnove uporabe orodij.
- Razumeti ključne elemente, potrebne za izvedbo vzorca zasnove.
- Prepoznati dejavnike, ki zagotavljajo zanesljivost agentov UI, ki uporabljajo ta vzorec zasnove.

## Kaj je vzorec zasnove uporabe orodij?

Vzorec **zasnove uporabe orodij** se osredotoča na to, da velikim jezikovnim modelom omogoči interakcijo z zunanjimi orodji za doseganje določenih ciljev. Orodja so koda, ki jo lahko agent izvede za opravljanje dejanj. Orodje je lahko preprosta funkcija, kot je kalkulator, ali klic API-ja storitve tretje osebe, kot sta poizvedba po cenah delnic ali vremenska napoved. V kontekstu agentov UI so orodja zasnovana tako, da jih agenti izvajajo kot odziv na **funkcijske klice, ki jih ustvari model**.

## V katerih primerih uporabe ga lahko uporabimo?

Agenti UI lahko uporabljajo orodja za izvajanje zahtevnih nalog, pridobivanje informacij ali sprejemanje odločitev. Vzorec zasnove uporabe orodij se pogosto uporablja v scenarijih, ki zahtevajo dinamično interakcijo z zunanjimi sistemi, kot so podatkovne zbirke, spletne storitve ali tolmači kode. Ta zmožnost je uporabna v številnih primerih, med drugim za:

- **Dinamično pridobivanje informacij:** Agenti lahko poizvedujejo po zunanjih API-jih ali podatkovnih zbirkah za pridobivanje aktualnih podatkov (npr. poizvedovanje po podatkovni zbirki SQLite za analizo podatkov, pridobivanje cen delnic ali vremenskih informacij).
- **Izvajanje in interpretacija kode:** Agenti lahko izvajajo kodo ali skripte za reševanje matematičnih problemov, ustvarjanje poročil ali izvajanje simulacij.
- **Avtomatizacija delovnih tokov:** Avtomatizacija ponavljajočih se ali večstopenjskih delovnih tokov z integracijo orodij, kot so razporejevalniki opravil, e-poštne storitve ali podatkovni cevovodi.
- **Podpora strankam:** Agenti lahko sodelujejo s sistemi CRM, platformami za zahtevke ali zbirkami znanja za reševanje vprašanj uporabnikov.
- **Ustvarjanje in urejanje vsebin:** Agenti lahko za pomoč pri ustvarjanju vsebin uporabljajo orodja, kot so preverjevalniki slovnice, orodja za povzemanje besedila ali ocenjevalniki varnosti vsebin.

## Kateri elementi/gradniki so potrebni za izvedbo vzorca zasnove uporabe orodij?

Ti gradniki agentu UI omogočajo izvajanje širokega nabora nalog. Oglejmo si ključne elemente, potrebne za izvedbo vzorca zasnove uporabe orodij:

- **Sheme funkcij/orodij**: Podrobne opredelitve razpoložljivih orodij, vključno z imenom funkcije, namenom, zahtevanimi parametri in pričakovanimi izhodi. Te sheme velikemu jezikovnemu modelu omogočajo razumeti, katera orodja so na voljo in kako sestaviti veljavne zahteve.

- **Logika izvajanja funkcij**: Določa, kako in kdaj se orodja kličejo glede na uporabnikov namen in kontekst pogovora. To lahko vključuje module za načrtovanje, mehanizme usmerjanja ali pogojne tokove, ki dinamično določajo uporabo orodij.

- **Sistem za obravnavo sporočil**: Komponente, ki upravljajo potek pogovora med uporabniškimi vnosi, odgovori velikega jezikovnega modela, klici orodij in njihovimi izhodi.

- **Ogrodje za integracijo orodij**: Infrastruktura, ki agenta povezuje z različnimi orodji, ne glede na to, ali gre za preproste funkcije ali kompleksne zunanje storitve.

- **Obravnava napak in preverjanje veljavnosti**: Mehanizmi za obravnavo napak pri izvajanju orodij, preverjanje veljavnosti parametrov in obravnavo nepričakovanih odgovorov.

- **Upravljanje stanja**: Spremlja kontekst pogovora, pretekle interakcije z orodji in trajne podatke, da zagotovi skladnost pri večzaporednih izmenjavah.

Nato si podrobneje oglejmo klicanje funkcij/orodij.
 
### Klicanje funkcij/orodij

Klicanje funkcij je glavni način, s katerim velikim jezikovnim modelom (LLM) omogočamo interakcijo z orodji. Izraza »funkcija« in »orodje« se pogosto uporabljata izmenično, ker so »funkcije« (bloki kode za večkratno uporabo) »orodja«, ki jih agenti uporabljajo za izvajanje nalog. Da se lahko koda funkcije pokliče, mora LLM primerjati uporabnikovo zahtevo z opisom funkcije. V ta namen se modelu pošlje shema z opisi vseh razpoložljivih funkcij. LLM nato izbere najprimernejšo funkcijo za nalogo ter vrne njeno ime in argumente. Izbrana funkcija se pokliče, njen odgovor pa se pošlje nazaj modelu, ki te informacije uporabi za odgovor na uporabnikovo zahtevo.

Razvijalci za izvedbo klicanja funkcij pri agentih potrebujejo:

1. Model LLM, ki podpira klicanje funkcij
2. Shemo z opisi funkcij
3. Kodo za vsako opisano funkcijo

Za ponazoritev uporabimo primer pridobivanja trenutnega časa v mestu:

1. **Inicializirajte LLM, ki podpira klicanje funkcij:**

    Vsi modeli ne podpirajo klicanja funkcij, zato je pomembno preveriti, ali ga vaš LLM podpira.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> podpira klicanje funkcij. Začnemo lahko z inicializacijo odjemalca OpenAI za Azure OpenAI **Responses API** (stabilna končna točka `/openai/v1/` — brez potrebe po `api_version` za predogled). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Ustvarite shemo funkcije**:

    Nato bomo opredelili shemo JSON, ki vsebuje ime funkcije, opis njenega delovanja ter imena in opise njenih parametrov.
    To shemo bomo nato skupaj z uporabnikovo zahtevo za ugotavljanje časa v San Franciscu posredovali prej ustvarjenemu odjemalcu. Pomembno je opozoriti, da se vrne **klic orodja** in **ne** končni odgovor na vprašanje. Kot je bilo že omenjeno, LLM vrne ime funkcije, ki jo je izbral za nalogo, in argumente, ki ji bodo posredovani.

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
  
1. **Koda funkcije, potrebna za izvedbo naloge:**

    Zdaj, ko je LLM izbral funkcijo, ki jo je treba zagnati, je treba implementirati in izvesti kodo za izvedbo naloge.
    Kodo za pridobitev trenutnega časa lahko implementiramo v Pythonu. Za pridobitev končnega rezultata bomo morali napisati tudi kodo za izluščenje imena in argumentov iz response_message sporočila.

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

Klicanje funkcij je v središču večine, če ne vseh zasnov uporabe orodij pri agentih, vendar je lahko njegova izvedba od začetka včasih zahtevna.
Kot smo spoznali v [2. lekciji](../../../02-explore-agentic-frameworks) nam agentska ogrodja zagotavljajo vnaprej pripravljene gradnike za implementacijo uporabe orodij.
 
## Primeri uporabe orodij z agentskimi ogrodji

Tukaj je nekaj primerov, kako lahko implementirate vzorec zasnove uporabe orodij z različnimi agentskimi ogrodji:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> je odprtokodno ogrodje UI za razvoj agentov UI. Postopek klicanja funkcij poenostavi tako, da omogoča opredelitev orodij kot funkcij Python z dekoratorjem `@tool` . Ogrodje skrbi za dvosmerno komunikacijo med modelom in vašo kodo. Omogoča tudi dostop do vnaprej pripravljenih orodij, kot sta File Search in Code Interpreter, prek `FoundryChatClient`.

Naslednji diagram prikazuje postopek klicanja funkcij z ogrodjem Microsoft Agent Framework:

![klicanje funkcij](../../../translated_images/sl/functioncalling-diagram.a84006fc287f6014.webp)

V ogrodju Microsoft Agent Framework so orodja opredeljena kot funkcije z dekoratorji. Funkcijo `get_current_time` iz prejšnjega primera lahko pretvorimo v orodje z uporabo dekoratorja `@tool` . Ogrodje bo funkcijo in njene parametre samodejno serializiralo ter ustvarilo shemo, ki jo bo poslalo modelu LLM.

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

Orodja niso nujno funkcije v vaši lastni kodi. Strežnik, ki uporablja Model Context Protocol (MCP, obravnavan v [11. lekciji](../11-agentic-protocols/README.md)) objavi svoja orodja skupaj z njihovimi shemami, ogrodje pa jih lahko naloži na enak način, kot serializira funkcijo z dekoratorjem. `MCPStreamableHTTPTool` se s takim strežnikom poveže prek HTTP, prebere sheme orodij in jih poleg lokalnih orodij ponudi modelu.

Spodnji primer uporablja strežnik za spletno iskanje, ki ga gosti <a href="https://keenable.ai" target="_blank">Keenable</a>. Uporaba je brezplačna in ne zahteva računa ali ključa API (število zahtev je omejeno glede na IP), zato potrebujete le poverilnice za svoj model. Kot pri vsakem oddaljenem orodju se poizvedbe, ki jih ustvari model, pošljejo temu strežniku.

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

Strežnik objavlja dve orodji, `search_web_pages` in `fetch_page_content`. Kadar vprašanje zahteva aktualne informacije, model pokliče `search_web_pages`, prejme naslove, URL-je in odlomke besedila ter na njihovi podlagi napiše odgovor. To je enak cikel kot v zgornjem primeru `get_current_time` .
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) je upravljana storitev, ne pa drugo agentsko ogrodje. Pomembno je, kje se orodje izvaja: Foundry izvaja gostovana orodja, kot je Code Interpreter, medtem ko mora vaša aplikacija izvesti klic funkcije po meri in vrniti rezultat. Pogovor lahko hrani zgodovino med izmenjavami; klasični API thread/run ni potreben.

Predstavljajte si prodajnega analitika v podjetju Contoso. Lokalna funkcija bi lahko pridobila odobrene podatke o prodaji. Gostovano orodje bi jih nato lahko analiziralo, ne da bi se koda, ki jo ustvari model, izvajala na analitikovi delovni postaji.

![Agentska storitev v akciji](../../../translated_images/sl/agent-service-in-action.34fb465c9a84659e.webp)

Naslednji primer izolirano prikaže korak analize z uporabo sintetičnih podatkov. Neposredno kliče projektni Responses API, ne da bi ustvaril trajnega agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) zahteva podprt model in regijo ter lahko povzroči dodaten strošek za vsebnik. Za zvezek te lekcije **ni** potreben.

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

## Na kaj moramo biti posebej pozorni pri uporabi vzorca zasnove uporabe orodij za razvoj zaupanja vrednih agentov UI?

Pogost pomislek pri SQL, ki ga dinamično ustvarijo veliki jezikovni modeli, je varnost, zlasti tveganje vrivanja SQL ali zlonamernih dejanj, kot sta brisanje ali spreminjanje podatkovne zbirke. Ti pomisleki so upravičeni, vendar jih je mogoče učinkovito zmanjšati s pravilno nastavitvijo dovoljenj za dostop do podatkovne zbirke. Pri večini zbirk to pomeni nastavitev dostopa samo za branje. Pri storitvah podatkovnih zbirk, kot sta PostgreSQL ali Azure SQL, je treba aplikaciji dodeliti vlogo samo za branje (SELECT) .

Izvajanje aplikacije v varnem okolju dodatno izboljša zaščito. V podjetniških okoljih se podatki običajno izluščijo in preoblikujejo iz operativnih sistemov v podatkovno zbirko samo za branje ali podatkovno skladišče z uporabniku prijazno shemo. Ta pristop zagotavlja, da so podatki varni in optimizirani za zmogljivost in dostopnost, aplikacija pa ima omejen dostop samo za branje.

## Primeri kode

Dokončajte [nastavitev zvezka Foundry](../00-course-setup/README.md#verify-your-setup). Zvezek Python uporablja lokalne funkcije orodij; ne potrebuje oddaljenega strežnika orodij ali ključa API za model.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Imate še vprašanja o vzorcih zasnove uporabe orodij?

Pridružite se skupnosti [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) , kjer lahko spoznate druge udeležence, se udeležite ur za vprašanja in dobite odgovore na vprašanja o agentih UI.

## Dodatni viri

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Delavnica Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Delavnica Contoso Creative Writer za več agentov</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Pregled ogrodja Microsoft Agent Framework</a>

## Osnovni preizkus tega agenta (Izbirno)

Ko se v [16. lekciji](../16-deploying-scalable-agents/README.md)naučite nameščati agente, lahko opravite osnovni preizkus sredstva `TravelToolAgent` (ali še vedno kliče svoja orodja in odgovarja?) iz te lekcije z orodjem [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Glejte [`tests/README.md`](../tests/README.md) za navodila za zagon.

## Prejšnja lekcija

[Razumevanje vzorcev agentske zasnove](../03-agentic-design-patterns/README.md)

## Naslednja lekcija

[Agentski RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->