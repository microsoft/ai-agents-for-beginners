[![Kuidas kujundada häid tehisintellekti agente](../../../translated_images/et/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klõpsake ülaloleval pildil, et vaadata selle õppetunni videot)_

# Tööriistade kasutamise disainimuster

Tööriistad on huvitavad, sest need võimaldavad tehisintellekti agentidel kasutada laiemat võimekuste valikut. Selle asemel et agendil oleks piiratud arv toiminguid, mida ta saab teha, võimaldab tööriista lisamine tal nüüd teha väga erinevaid toiminguid. Selles peatükis vaatleme tööriistade kasutamise disainimustrit, mis kirjeldab, kuidas tehisintellekti agendid saavad oma eesmärkide saavutamiseks kasutada konkreetseid tööriistu.

## Sissejuhatus

Selles õppetunnis püüame leida vastused järgmistele küsimustele:

- Mis on tööriistade kasutamise disainimuster?
- Milliste kasutusjuhtude puhul saab seda rakendada?
- Millised on/disainimustri rakendamiseks vajalikud elemendid ja ehitusplokid?
- Milliseid erikaalutlusi tuleb arvesse võtta, et tööriistade kasutamise disainimustri abil loodud tehisintellekti agendid oleksid usaldusväärsed?

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- Määratleda tööriistade kasutamise disainimustri ja selle eesmärgi.
- Tuvastada kasutusjuhud, mille puhul tööriistade kasutamise disainimuster on rakendatav.
- Mõista disainimustri rakendamiseks vajalikke põhielemente.
- Teadvustada kaalutlusi, mis aitavad selle disainimustri abil loodud tehisintellekti agentide usaldusväärsust tagada.

## Mis on tööriistade kasutamise disainimuster?

Tööriistade kasutamise **disainimuster** keskendub sellele, et anda LLM-idele võimalus konkreetsete eesmärkide saavutamiseks väliste tööriistadega suhelda. Tööriistad on kood, mida agent saab toimingute tegemiseks käivitada. Tööriist võib olla lihtne funktsioon, näiteks kalkulaator, või kolmanda osapoole teenuse API-kutse, näiteks aktsiahinna või ilmaennustuse päring. Tehisintellekti agentide puhul on tööriistad mõeldud agentide käivitatavateks vastusena **mudeli loodud funktsioonikutsetele**.

## Milliste kasutusjuhtude puhul saab seda rakendada?

Tehisintellekti agendid saavad kasutada tööriistu keerukate ülesannete täitmiseks, teabe hankimiseks või otsuste tegemiseks. Tööriistade kasutamise disainimustrit rakendatakse sageli olukordades, kus on vaja dünaamiliselt suhelda väliste süsteemidega, näiteks andmebaaside, veebiteenuste või kooditõlgendajatega. See võimekus on kasulik mitmesugustes kasutusjuhtudes, näiteks:

- **Dünaamiline teabe hankimine:** Agendid saavad ajakohaste andmete hankimiseks teha päringuid välistesse API-desse või andmebaasidesse (nt SQLite'i andmebaasist andmeanalüüsiks andmete pärimine, aktsiahindade või ilmaandmete hankimine).
- **Koodi käivitamine ja tõlgendamine:** Agendid saavad matemaatiliste probleemide lahendamiseks, aruannete koostamiseks või simulatsioonide tegemiseks koodi või skripte käivitada.
- **Töövoogude automatiseerimine:** Korduvate või mitmest etapist koosnevate töövoogude automatiseerimine, ühendades näiteks ülesannete ajastajad, e-posti teenused või andmetöötlusvood.
- **Klienditugi:** Agendid saavad kasutajate päringute lahendamiseks suhelda CRM-süsteemide, piletihaldusplatvormide või teadmistebaasidega.
- **Sisu loomine ja redigeerimine:** Agendid saavad sisu loomise ülesannete täitmisel kasutada näiteks grammatikakontrollijaid, teksti kokkuvõtjaid või sisu ohutuse hindajaid.

## Millised on/tööriistade kasutamise disainimustri rakendamiseks vajalikud elemendid ja ehitusplokid?

Need ehitusplokid võimaldavad tehisintellekti agendil täita mitmesuguseid ülesandeid. Vaatame, milliseid põhielemente on tööriistade kasutamise disainimustri rakendamiseks vaja:

- **Funktsiooni/tööriistade skeemid**: Saadaolevate tööriistade üksikasjalikud määratlused, sealhulgas funktsiooni nimi, eesmärk, nõutavad parameetrid ja eeldatavad väljundid. Need skeemid aitavad LLM-il mõista, millised tööriistad on saadaval ja kuidas koostada kehtivaid päringuid.

- **Funktsioonide täitmise loogika**: Määrab, kuidas ja millal tööriistu kasutaja kavatsuse ja vestluse konteksti põhjal käivitatakse. See võib hõlmata planeerimismooduleid, marsruutimismehhanisme või tingimuslikke vooge, mis määravad dünaamiliselt tööriistade kasutamise.

- **Sõnumite haldussüsteem**: Komponendid, mis haldavad kasutaja sisendi, LLM-i vastuste, tööriistakutsete ja tööriistade väljundite vahelist vestlusvoogu.

- **Tööriistade integreerimise raamistik**: Taristu, mis ühendab agendi mitmesuguste tööriistadega, olgu need lihtsad funktsioonid või keerukad välisteenused.

- **Tõrgete käsitlemine ja valideerimine**: Mehhanismid tööriista käivitamisel tekkivate tõrgete käsitlemiseks, parameetrite valideerimiseks ja ootamatute vastustega toimetulekuks.

- **Olekute haldus**: Jälgib vestluse konteksti, varasemat suhtlust tööriistadega ja püsivaid andmeid, et tagada järjepidevus mitme vooruga suhtluses.

Järgmisena vaatame funktsioonide/ja tööriistade kutsumist lähemalt.
 
### Funktsioonide/ja tööriistade kutsumine

Funktsioonikutse on peamine viis, kuidas võimaldame suurtel keelemudelitel (LLM-idel) tööriistadega suhelda. Sageli kasutatakse sõnu „funktsioon” ja „tööriist” samatähenduslikult, sest „funktsioonid” (korduvkasutatava koodi plokid,) on „tööriistad”, mida agendid ülesannete täitmiseks kasutavad. Funktsiooni koodi käivitamiseks peab LLM võrdlema kasutaja päringut funktsiooni kirjeldusega. Selleks saadetakse LLM-ile skeem, mis sisaldab kõigi saadaolevate funktsioonide kirjeldusi. Seejärel valib LLM ülesande jaoks sobivaima funktsiooni ning tagastab selle nime ja argumendid. Valitud funktsioon käivitatakse ja selle vastus saadetakse tagasi LLM-ile, kes kasutab saadud teavet kasutaja päringule vastamiseks.

Funktsioonikutsete rakendamiseks agentides vajavad arendajad järgmist:

1. Funktsioonikutseid toetav LLM-mudel
2. Funktsioonide kirjeldusi sisaldav skeem
3. Iga kirjeldatud funktsiooni kood

Vaatame näiteks praeguse kellaaja hankimist linnas:

1. **Funktsioonikutseid toetava LLM-i lähtestamine:**

    Kõik mudelid ei toeta funktsioonikutseid, seega on oluline kontrollida, kas teie kasutatav LLM neid toetab.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> toetab funktsioonikutseid. Alustuseks loome OpenAI kliendi ühenduse Azure OpenAI **Responses API-ga** (stabiilse `/openai/v1/` lõpp-punktiga — ilma `api_version` vajaduseta). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Funktsiooniskeemi loomine**:

    Järgmisena määratleme JSON-skeemi, mis sisaldab funktsiooni nime, funktsiooni tegevuse kirjeldust ning funktsiooni parameetrite nimesid ja kirjeldusi.
    Seejärel edastame selle skeemi varem loodud kliendile koos kasutaja päringuga, milles soovitakse teada saada San Francisco kellaaega. Oluline on märkida, et tagastatakse **tööriistakutse,** mitte **lõplik vastus** küsimusele. Nagu eespool mainitud, tagastab LLM ülesande jaoks valitud funktsiooni nime ja sellele edastatavad argumendid.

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
  
1. **Ülesande täitmiseks vajalik funktsiooni kood:**

    Nüüd, kui LLM on valinud käivitatava funktsiooni, tuleb ülesande täitmiseks vajalik kood rakendada ja käivitada.
    Saame praeguse kellaaja hankimise koodi rakendada Pythonis. Samuti peame kirjutama koodi, mis eraldab nime ja argumendid response_message lõpptulemuse saamiseks.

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

Funktsioonikutsed on enamiku, kui mitte kõigi agentide tööriistakasutuse disainide keskmes, kuid nende rakendamine nullist võib vahel olla keeruline.
Nagu õppisime [2. õppetunnis,](../../../02-explore-agentic-frameworks) pakuvad agentide raamistikud meile tööriistade kasutamise rakendamiseks valmis ehitusplokke.
 
## Tööriistade kasutamise näited agentide raamistikega

Siin on mõned näited, kuidas tööriistade kasutamise disainimustrit eri agentide raamistike abil rakendada:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> on avatud lähtekoodiga tehisintellekti raamistik tehisintellekti agentide loomiseks. See lihtsustab funktsioonikutsete kasutamist, võimaldades määratleda tööriistu Pythoni funktsioonidena, millele lisatakse `@tool` dekoor. Raamistik haldab mudeli ja teie koodi vahelist edasi-tagasi suhtlust. Samuti võimaldab see kasutada valmis tööriistu, näiteks File Searchi ja Code Interpreterit, läbi `FoundryChatClient`.

Järgmisel joonisel on kujutatud funktsioonikutsete protsess Microsoft Agent Frameworkis:

![funktsioonikutse](../../../translated_images/et/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Frameworkis määratletakse tööriistad dekooriga funktsioonidena. Saame teisendada varasema `get_current_time` funktsiooni tööriistaks, kasutades `@tool` dekoori. Raamistik serialiseerib funktsiooni ja selle parameetrid automaatselt ning loob LLM-ile saadetava skeemi.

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

#### MCP-serveri tööriistad

Tööriistad ei pea olema teie enda koodi funktsioonid. Model Context Protocoli ((MCP; käsitletud [11. õppetunnis](../11-agentic-protocols/README.md)) ) kasutav server avaldab oma tööriistad koos nende skeemidega ning raamistik saab need laadida samamoodi nagu dekooriga funktsiooni serialiseerida. `MCPStreamableHTTPTool` ühendub sellise serveriga HTTP kaudu, loeb tööriistade skeemid ja pakub neid mudelile koos kohalike tööriistadega.

Allolevas näites kasutatakse veebipäringu serverit, mida majutab <a href="https://keenable.ai" target="_blank">Keenable</a>. Selle kasutamine on tasuta ning konto ega API-võtit pole vaja (päringute arv on IP-aadressi kohta piiratud), seega vajate ainult oma mudeli mandaate. Nagu iga kaugteenuse tööriista puhul, saadetakse mudeli koostatud päringud sellele serverile.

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

Server avaldab kaks tööriista: `search_web_pages` ja `fetch_page_content`. Kui küsimus vajab ajakohast teavet, kutsub mudel `search_web_pages`välja, saab vastu pealkirjad, URL-id ja tekstikatkendid ning koostab nende põhjal vastuse. See on sama tsükkel nagu `get_current_time` ülaltoodud näites.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) on hallatav teenus, mitte teine agentide raamistik. Oluline on, kus tööriist käivitatakse: Foundry käivitab majutatud tööriistu, näiteks Code Interpreterit, samas kui teie rakendus peab käivitama kohandatud funktsioonikutse ja selle tulemuse tagastama. Vestluses saab voorude vahelist ajalugu talletada; klassikalist lõime/käivitamise API-t pole vaja.

Kujutlege Contoso müügianalüütikut. Kohalik funktsioon võiks hankida autoriseeritud müügiandmeid. Seejärel võiks majutatud tööriist neid andmeid analüüsida, käivitamata mudeli loodud koodi analüütiku tööjaamas.

![Agentiteenus tegevuses](../../../translated_images/et/agent-service-in-action.34fb465c9a84659e.webp)

Järgmises näites on sünteetiliste andmete abil eraldatud analüüsi etapp. Näide kutsub otse projekti Responses API-t ega loo püsivat agenti. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) vajab toetatud mudelit ja piirkonda ning sellega võivad kaasneda eraldi konteineritasud. See **ei ole** selle õppetunni märkmiku jaoks vajalik.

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

## Milliseid erikaalutlusi tuleb arvesse võtta, et tööriistade kasutamise disainimustri abil loodud tehisintellekti agendid oleksid usaldusväärsed?

LLM-ide dünaamiliselt genereeritud SQL-i puhul tuntakse sageli muret turvalisuse pärast, eriti SQL-süstimise või pahatahtlike toimingute, näiteks andmebaasi kustutamise või muutmise ohu pärast. Kuigi need mured on õigustatud, saab neid andmebaasi juurdepääsuõiguste nõuetekohase konfigureerimisega tõhusalt maandada. Enamiku andmebaaside puhul tähendab see andmebaasi seadistamist kirjutuskaitstuks. PostgreSQL-i või Azure SQL-i sarnaste andmebaasiteenuste puhul tuleks rakendusele määrata kirjutuskaitstud (SELECT-) roll.

Rakenduse käitamine turvalises keskkonnas suurendab kaitset veelgi. Ettevõtetes eraldatakse ja teisendatakse andmed tavaliselt operatsioonisüsteemidest kasutajasõbraliku skeemiga kirjutuskaitstud andmebaasi või andmelaosse. Nii tagatakse, et andmed on turvalised ja jõudluse ning juurdepääsetavuse huvides optimeeritud ning rakenduse juurdepääs on piiratud ja kirjutuskaitstud.

## Näidiskoodid

Viige lõpule [Foundry märkmiku seadistus](../00-course-setup/README.md#verify-your-setup). Pythoni märkmik kasutab kohalikke tööriistafunktsioone; selleks pole vaja kaugserverit ega mudeli API-võtit.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Kas teil on tööriistade kasutamise disainimustrite kohta veel küsimusi?

Liituge [Microsoft Foundry Discordi kanaliga](https://discord.com/invite/ATgtXmAS5D) , et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agente puudutavatele küsimustele.

## Lisaressursid

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service'i töötuba</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writeri mitme agendi töötuba</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworki ülevaade</a>

## Agendi suitsutestimine (Valikuline)

Pärast seda, kui olete õppinud agente juurutama [16. õppetunnis](../16-deploying-scalable-agents/README.md), saate selle õppetunni agendi `TravelToolAgent` (kas see kutsub ikka oma tööriistu ja vastab?) suitsutestida, kasutades [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Vaadake [`tests/README.md`](../tests/README.md) , kuidas seda käivitada.

## Eelmine õppetund

[Agentsete disainimustrite mõistmine](../03-agentic-design-patterns/README.md)

## Järgmine õppetund

[Agentne RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->