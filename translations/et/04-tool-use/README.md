[![Kuidas kujundada häid tehisintellekti agente](../../../translated_images/et/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

# Tööriistakasutuse disainimuster

Tööriistad on huvitavad, sest need annavad tehisintellekti agentidele laiema võimekuse. Selle asemel, et agendil oleks vaid piiratud hulk toiminguid, mida ta teha saab, võimaldab tööriista lisamine tal nüüd teha mitmesuguseid toiminguid. Selles peatükis vaatleme tööriistakasutuse disainimustrit, mis kirjeldab, kuidas tehisintellekti agendid saavad oma eesmärkide saavutamiseks konkreetseid tööriistu kasutada.

## Sissejuhatus

Selles õppetunnis otsime vastuseid järgmistele küsimustele:

- Mis on tööriistakasutuse disainimuster?
- Millistel juhtudel saab seda rakendada?
- Millised on vajalikud/disainimustri rakendamise elemendid ja ehitusplokid?
- Milliseid erikaalutlusi tuleb arvestada usaldusväärsete tehisintellekti agentide loomisel tööriistakasutuse disainimustri abil?

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- määratleda tööriistakasutuse disainimustri ja selle eesmärgi;
- tuvastada kasutusjuhtumeid, mille puhul tööriistakasutuse disainimuster sobib;
- mõista disainimustri rakendamiseks vajalikke põhielemente;
- tunda ära kaalutlused, mis aitavad tagada selle disainimustri abil loodud tehisintellekti agentide usaldusväärsuse.

## Mis on tööriistakasutuse disainimuster?

See **tööriistakasutuse disainimuster** keskendub sellele, et anda LLM-idele võimalus suhelda konkreetsete eesmärkide saavutamiseks väliste tööriistadega. Tööriistad on kood, mida agent saab toimingute tegemiseks käivitada. Tööriist võib olla lihtne funktsioon, näiteks kalkulaator, või API-kutse kolmanda osapoole teenusele, näiteks aktsiahindade päringule või ilmaprognoosile. Tehisintellekti agentide kontekstis on tööriistad mõeldud käivitamiseks agentide poolt vastuseks **mudeli loodud funktsioonikutsetele**.

## Millistel juhtudel saab seda rakendada?

Tehisintellekti agendid saavad kasutada tööriistu keerukate ülesannete täitmiseks, teabe hankimiseks või otsuste tegemiseks. Tööriistakasutuse disainimustrit kasutatakse sageli olukordades, kus on vaja dünaamiliselt suhelda väliste süsteemidega, näiteks andmebaaside, veebiteenuste või kooditõlgendajatega. See võimalus on kasulik mitmesugustel juhtudel, sealhulgas:

- **Dünaamiline teabe hankimine:** Agendid saavad ajakohaste andmete hankimiseks päringuid teha välistele API-dele või andmebaasidele (nt SQLite’i andmebaasist analüüsiandmete pärimine, aktsiahindade või ilmateabe hankimine).
- **Koodi käivitamine ja tõlgendamine:** Agendid saavad matemaatikaülesannete lahendamiseks, aruannete koostamiseks või simulatsioonide tegemiseks käivitada koodi või skripte.
- **Töövoogude automatiseerimine:** Korduvate või mitmest etapist koosnevate töövoogude automatiseerimine, integreerides näiteks ülesannete ajastajaid, meiliteenuseid või andmetorusid.
- **Klienditugi:** Agendid saavad kasutajate päringute lahendamiseks suhelda CRM-süsteemide, piletiplatvormide või teadmistebaasidega.
- **Sisu loomine ja redigeerimine:** Agendid saavad sisu loomisel kasutada selliseid tööriistu nagu grammatika kontrollijad, teksti kokkuvõtjad või sisuohutuse hindajad.

## Millised on tööriistakasutuse disainimustri rakendamiseks vajalikud/elemendid ja ehitusplokid?

Need ehitusplokid võimaldavad tehisintellekti agendil täita mitmesuguseid ülesandeid. Vaatame, milliseid põhielemente on tööriistakasutuse disainimustri rakendamiseks vaja:

- **Funktsioonide/tööriistade skeemid**: Saadaolevate tööriistade üksikasjalikud määratlused, sealhulgas funktsiooni nimi, eesmärk, nõutavad parameetrid ja eeldatavad väljundid. Need skeemid aitavad LLM-il mõista, millised tööriistad on saadaval ja kuidas koostada kehtivaid päringuid.

- **Funktsioonide käivitamise loogika**: Määrab kasutaja kavatsuse ja vestluse konteksti põhjal, kuidas ja millal tööriistu kasutatakse. See võib hõlmata planeerimismooduleid, suunamismehhanisme või tingimuslikke vooge, mis määravad tööriistade kasutamise dünaamiliselt.

- **Sõnumite käsitlemise süsteem**: Komponendid, mis haldavad vestluse kulgu kasutaja sisendite, LLM-i vastuste, tööriistakutsete ja tööriistade väljundite vahel.

- **Tööriistade integreerimise raamistik**: Taristu, mis ühendab agendi eri tööriistadega, olgu need siis lihtsad funktsioonid või keerukad välisteenused.

- **Tõrgete käsitlemine ja valideerimine**: Mehhanismid tööriistade käivitamisel tekkivate tõrgete käsitlemiseks, parameetrite valideerimiseks ja ootamatute vastustega toimetulekuks.

- **Olekute haldus**: Jälgib vestluse konteksti, varasemaid tööriistatoiminguid ja püsivaid andmeid, et tagada mitme vooruga suhtluse järjepidevus.

Järgmisena vaatame funktsiooni/ja tööriistakutsete kasutamist lähemalt.
 
### Funktsioonide/ja tööriistade kutsumine

Funktsioonide kutsumine on peamine viis, kuidas võimaldame suurtel keelemudelitel (LLM-idel) tööriistadega suhelda. Sageli kasutatakse termineid „funktsioon“ ja „tööriist“ vaheldumisi, sest „funktsioonid“ on (korduvkasutatava koodi plokid,) mida agendid kasutavad ülesannete täitmiseks tööriistadena. Funktsiooni koodi käivitamiseks peab LLM võrdlema kasutaja päringut funktsiooni kirjeldusega. Selleks saadetakse LLM-ile skeem, mis sisaldab kõigi saadaolevate funktsioonide kirjeldusi. Seejärel valib LLM ülesande jaoks sobivaima funktsiooni ning tagastab selle nime ja argumendid. Valitud funktsioon käivitatakse ja selle vastus saadetakse tagasi LLM-ile, kes kasutab seda teavet kasutaja päringule vastamiseks.

Funktsioonide kutsumise rakendamiseks agentides vajavad arendajad järgmist:

1. funktsioonide kutsumist toetavat LLM-mudelit
2. funktsioonide kirjeldusi sisaldavat skeemi
3. iga kirjeldatud funktsiooni koodi

Selgitame seda näiteks, kus tuleb leida linnas praegune kellaaeg:

1. **Funktsioonide kutsumist toetava LLM-i lähtestamine:**

    Kõik mudelid ei toeta funktsioonide kutsumist, seega on oluline kontrollida, kas teie kasutatav LLM seda toetab.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> toetab funktsioonide kutsumist. Alustuseks saame luua OpenAI kliendi, mis kasutab Azure OpenAI **Responses API-t** (stabiilse `/openai/v1/` lõpp-punktiga – lisaseadet `api_version` pole vaja). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Funktsiooniskeemi loomine**:

    Järgmisena määratleme JSON-skeemi, mis sisaldab funktsiooni nime, selle tegevuse kirjeldust ning funktsiooni parameetrite nimesid ja kirjeldusi.
    Seejärel edastame selle skeemi varem loodud kliendile koos kasutaja päringuga San Francisco kellaaja leidmiseks. Oluline on märkida, et tagastatakse **tööriistakutse,** mitte **lõplik** vastus küsimusele. Nagu varem mainitud, tagastab LLM ülesande jaoks valitud funktsiooni nime ja sellele edastatavad argumendid.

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
    Saame rakendada Pythoni koodi, et leida praegune kellaaeg. Samuti peame kirjutama koodi, mis eraldab nimest ja argumentidest response_message response_message’i, et saada lõpptulemus.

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

Funktsioonide kutsumine on enamiku, kui mitte kõigi, agentide tööriistakasutuse disainilahenduste keskmes, kuid selle nullist rakendamine võib mõnikord olla keeruline.
Nagu õppisime [2. õppetunnis,](../../../02-explore-agentic-frameworks) pakuvad agendiraamistikud meile tööriistakasutuse rakendamiseks valmis ehitusplokke.
 
## Tööriistakasutuse näited agendiraamistikega

Siin on mõned näited, kuidas tööriistakasutuse disainimustrit eri agendiraamistike abil rakendada:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> on avatud lähtekoodiga tehisintellekti raamistik tehisintellekti agentide loomiseks. See lihtsustab funktsioonide kutsumist, võimaldades määratleda tööriistu Pythoni funktsioonidena, millel on `@tool` dekooraator. Raamistik haldab mudeli ja teie koodi vahelist edasi-tagasi suhtlust. Samuti võimaldab see kasutada valmiskujul tööriistu, näiteks File Searchi ja Code Interpreterit, kasutades `FoundryChatClient`.

Järgmisel diagrammil on kujutatud funktsioonide kutsumise protsess Microsoft Agent Frameworkis:

![funktsioonide kutsumine](../../../translated_images/et/functioncalling-diagram.a84006fc287f6014.webp)

Microsoft Agent Frameworkis määratletakse tööriistad dekooraatoriga märgistatud funktsioonidena. Saame teisendada varem käsitletud `get_current_time` funktsiooni tööriistaks, kasutades `@tool` dekooraatorit. Raamistik järjestab funktsiooni ja selle parameetrid automaatselt, luues LLM-ile saadetava skeemi.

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

Tööriistad ei pea olema teie enda koodis määratletud funktsioonid. Model Context Protocoli ((MCP, käsitletud [11. õppetunnis](../11-agentic-protocols/README.md)) ) kõnelev server avaldab oma tööriistad koos nende skeemidega ning raamistik saab need laadida samamoodi nagu dekooraatoriga märgistatud funktsiooni järjestada. `MCPStreamableHTTPTool` loob sellise serveriga ühenduse HTTP kaudu, loeb tööriistade skeemid ja pakub neid mudelile koos kohalike tööriistadega.

Järgmises näites kasutatakse veebipõhise otsingu serverit, mida majutab <a href="https://keenable.ai" target="_blank">Keenable</a>. Seda saab tasuta kasutada ilma konto või API-võtmeta (päringute arv IP-aadressi kohta on piiratud), seega vajate ainult oma mudeli kasutamiseks vajalikke mandaate. Nagu kõigi kaugjuhtimisega tööriistade puhul, saadetakse mudeli koostatud päringud sellele serverile.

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

Server avaldab kaks tööriista: `search_web_pages` ja `fetch_page_content`. Kui küsimusele vastamiseks on vaja ajakohast teavet, kutsub mudel välja `search_web_pages`, saab vastuseks pealkirjad, URL-id ja tekstikatked ning koostab nende põhjal vastuse – samamoodi nagu `get_current_time` ülaltoodud näites.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) on hallatav teenus, mitte teine agendiraamistik. Oluline on see, kus tööriist käivitatakse: Foundry käivitab majutatud tööriistu, näiteks Code Interpreterit, samas kui teie rakendus peab käivitama kohandatud funktsioonikutse ja selle tulemuse tagastama. Vestluses saab voorude vahel ajalugu talletada; klassikalist thread/run API-t pole vaja.

Kujutage ette Contoso müügianalüütikut. Kohalik funktsioon võiks hankida volitatud müügiandmed. Seejärel võiks majutatud tööriist neid analüüsida, ilma et mudeli loodud kood käivitataks analüütiku tööjaamas.

![Agentteenus tegevuses](../../../translated_images/et/agent-service-in-action.34fb465c9a84659e.webp)

Järgmine näide eraldab analüüsimisetapi, kasutades sünteetilisi andmeid. See kutsub otse projekti Responses API-t, loomata püsivat agenti. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) vajab toetatud mudelit ja piirkonda ning võib kaasa tuua eraldi konteineri tasu. See **pole** õppetunni märkmiku jaoks vajalik.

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

## Milliseid erikaalutlusi tuleb arvestada usaldusväärsete tehisintellekti agentide loomisel tööriistakasutuse disainimustri abil?

LLM-ide dünaamiliselt genereeritud SQL-i puhul tekitab sageli muret turvalisus, eriti SQL-süstimise või pahatahtlike toimingute oht, näiteks andmebaasi kustutamine või selle rikkumine. Kuigi need mured on põhjendatud, saab neid tõhusalt leevendada andmebaasi juurdepääsuõiguste nõuetekohase seadistamisega. Enamiku andmebaaside puhul tähendab see andmebaasi seadistamist kirjutuskaitstuks. Andmebaasiteenuste, näiteks PostgreSQL-i või Azure SQL-i puhul tuleks rakendusele määrata kirjutuskaitstud (SELECT-) roll.

Rakenduse käitamine turvalises keskkonnas suurendab kaitset veelgi. Ettevõtetes eraldatakse ja teisendatakse andmed tavaliselt operatsioonisüsteemidest kirjutuskaitstud andmebaasi või andmelaosse, mille skeem on kasutajasõbralik. Selline lähenemine tagab andmete turvalisuse ning optimeerituse jõudluse ja juurdepääsetavuse jaoks, samuti selle, et rakendusel on piiratud kirjutuskaitstud juurdepääs.

## Näidiskoodid

Tehke lõpule [Foundry märkmiku häälestus](../00-course-setup/README.md#verify-your-setup). Pythoni märkmik kasutab kohalikke tööriistafunktsioone; see ei vaja kaugserverit ega mudeli API-võtit.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Kas teil on tööriistakasutuse disainimustrite kohta veel küsimusi?

Liituge [Microsoft Foundry Discordi kanaliga,](https://discord.com/invite/ATgtXmAS5D) et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastuseid oma tehisintellekti agentide küsimustele.

## Lisamaterjalid

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Azure AI Agents Service’i töötuba</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Contoso Creative Writeri mitme agendi töötuba</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Frameworki ülevaade</a>

## Selle agendi suitsutestimine (Valikuline)

Pärast agentide juurutamise õppimist [16. õppetunnis](../16-deploying-scalable-agents/README.md)saate selle õppetunni agendiga teha suitsutesti: `TravelToolAgent` (kas see kutsub endiselt tööriistu ja vastab?) kasutades [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Juhised selle käivitamiseks leiate [`tests/README.md`](../tests/README.md) siit.

## Eelmine õppetund

[Agentsete disainimustrite mõistmine](../03-agentic-design-patterns/README.md)

## Järgmine õppetund

[Agentne RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->