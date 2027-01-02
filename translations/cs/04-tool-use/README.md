[![Jak navrhovat dobré agenty AI](../../../translated_images/cs/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknutím na obrázek výše zobrazíte video této lekce)_

# Návrhový vzor používání nástrojů

Nástroje jsou zajímavé, protože agentům AI umožňují širší škálu schopností. Místo omezené sady akcí, které může agent provádět, mu přidání nástroje umožní provádět celou řadu různých akcí. V této kapitole se podíváme na návrhový vzor používání nástrojů, který popisuje, jak mohou agenti AI používat konkrétní nástroje k dosažení svých cílů.

## Úvod

V této lekci se pokusíme odpovědět na následující otázky:

- Co je návrhový vzor používání nástrojů?
- Pro jaké případy použití je vhodný?
- Jaké jsou prvky/a stavební bloky potřebné k implementaci tohoto návrhového vzoru?
- Na co je třeba myslet při používání návrhového vzoru používání nástrojů k vytváření důvěryhodných agentů AI?

## Cíle výuky

Po absolvování této lekce budete schopni:

- Definovat návrhový vzor používání nástrojů a jeho účel.
- Určit případy použití, pro které je návrhový vzor používání nástrojů vhodný.
- Porozumět klíčovým prvkům potřebným k implementaci tohoto návrhového vzoru.
- Rozpoznat, na co je třeba dbát, aby agenti AI používající tento návrhový vzor byli důvěryhodní.

## Co je návrhový vzor používání nástrojů?

Vzor návrhu **používání nástrojů** se zaměřuje na to, aby LLM mohly ke splnění konkrétních cílů pracovat s externími nástroji. Nástroje jsou kód, který může agent spustit za účelem provedení akcí. Nástrojem může být jednoduchá funkce, například kalkulačka, nebo volání rozhraní API služby třetí strany, například pro zjištění ceny akcií či předpovědi počasí. V kontextu agentů AI jsou nástroje navrženy tak, aby je agenti spouštěli v reakci na **volání funkcí generovaná modelem**.

## Pro jaké případy použití je vhodný?

Agenti AI mohou pomocí nástrojů plnit složité úkoly, získávat informace nebo se rozhodovat. Návrhový vzor používání nástrojů se často používá ve scénářích vyžadujících dynamickou interakci s externími systémy, jako jsou databáze, webové služby nebo interprety kódu. Tato schopnost je užitečná pro řadu různých případů použití, například:

- **Dynamické získávání informací:** Agenti mohou dotazovat externí rozhraní API nebo databáze a získávat tak aktuální data (např. dotazování databáze SQLite pro analýzu dat, získávání cen akcií nebo informací o počasí).
- **Spouštění a interpretace kódu:** Agenti mohou spouštět kód nebo skripty, aby řešili matematické problémy, vytvářeli sestavy nebo prováděli simulace.
- **Automatizace pracovních postupů:** Automatizace opakujících se nebo vícekrokových pracovních postupů pomocí integrace nástrojů, jako jsou plánovače úloh, e-mailové služby nebo datové kanály.
- **Zákaznická podpora:** Agenti mohou pracovat se systémy CRM, platformami pro správu požadavků nebo znalostními bázemi a řešit tak dotazy uživatelů.
- **Tvorba a úpravy obsahu:** Agenti mohou při tvorbě obsahu využívat nástroje, jako jsou kontroly gramatiky, nástroje pro shrnutí textu nebo nástroje pro vyhodnocování bezpečnosti obsahu.

## Jaké jsou prvky/a stavební bloky potřebné k implementaci návrhového vzoru používání nástrojů?

Tyto stavební bloky umožňují agentovi AI provádět širokou škálu úloh. Podívejme se na klíčové prvky potřebné k implementaci návrhového vzoru používání nástrojů:

- **Funkce/a schémata nástrojů**: Podrobné definice dostupných nástrojů, včetně názvu funkce, účelu, požadovaných parametrů a očekávaných výstupů. Tato schémata umožňují LLM zjistit, které nástroje jsou k dispozici a jak sestavit platné požadavky.

- **Logika spouštění funkcí**: Určuje, jak a kdy se nástroje volají na základě záměru uživatele a kontextu konverzace. Může zahrnovat plánovací moduly, mechanismy směrování nebo podmíněné toky, které dynamicky rozhodují o použití nástrojů.

- **Systém zpracování zpráv**: Komponenty, které řídí průběh konverzace mezi vstupy uživatele, odpověďmi LLM, voláními nástrojů a výstupy nástrojů.

- **Rámec integrace nástrojů**: Infrastruktura, která propojuje agenta s různými nástroji, ať už jde o jednoduché funkce, nebo složité externí služby.

- **Zpracování chyb a ověřování**: Mechanismy pro řešení selhání při spouštění nástrojů, ověřování parametrů a zpracování neočekávaných odpovědí.

- **Správa stavu**: Sleduje kontext konverzace, předchozí interakce s nástroji a trvalá data, aby byla zajištěna konzistence napříč vícestupňovými interakcemi.

Dále se podrobněji podíváme na/volání funkcí/nástrojů.
 
### Volání/funkcí/nástrojů

Volání funkcí je hlavním způsobem, jak velkým jazykovým modelům umožňujeme (LLM) pracovat s nástroji. Výrazy „funkce“ a „nástroj“ se často používají zaměnitelně, protože „funkce“ jsou (opakovaně použitelné bloky kódu) a právě těmto „nástrojům“ agenti zadávají úkoly. Aby bylo možné spustit kód funkce, musí LLM porovnat požadavek uživatele s popisem funkce. Za tímto účelem se LLM odešle schéma s popisy všech dostupných funkcí. LLM pak vybere funkci, která je pro daný úkol nejvhodnější, a vrátí její název a argumenty. Vybraná funkce se spustí a její odpověď se odešle zpět LLM, které tyto informace použije k odpovědi na požadavek uživatele.

Vývojáři, kteří chtějí pro agenty implementovat volání funkcí, budou potřebovat:

1. Model LLM podporující volání funkcí
2. Schéma obsahující popisy funkcí
3. Kód každé popsané funkce

Ukážeme si to na příkladu zjištění aktuálního času v určitém městě:

1. **Inicializujte LLM podporující volání funkcí:**

    Ne všechny modely podporují volání funkcí, proto je důležité ověřit, zda ho podporuje LLM, které používáte.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> podporuje volání funkcí. Začneme inicializací klienta OpenAI pro Azure OpenAI **Responses API** (stabilní `/openai/v1/` koncový bod – bez potřeby `api_version` parametru). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Vytvořte schéma funkce**:

    Dále definujeme schéma JSON obsahující název funkce, popis její činnosti a názvy a popisy jejích parametrů.
    Toto schéma pak spolu s požadavkem uživatele na zjištění času v San Franciscu předáme dříve vytvořenému klientovi. Je důležité si uvědomit, že se vrací **volání nástroje** a nikoli **konečná** odpověď na otázku. Jak už bylo uvedeno, LLM vrátí název funkce, kterou pro daný úkol vybralo, a argumenty, které se jí předají.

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
  
1. **Kód funkce potřebný k provedení úkolu:**

    Teď, když LLM vybralo funkci, kterou je třeba spustit, musíme implementovat a provést kód, který úkol vykoná.
    Kód pro zjištění aktuálního času můžeme implementovat v Pythonu. Musíme také napsat kód, který z response_message získá konečný výsledek.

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

Volání funkcí je základem většiny, ne-li všech návrhů používání nástrojů agenty. Jeho implementace od začátku ale může být někdy náročná.
Jak jsme se dozvěděli v [lekci 2](../../../02-explore-agentic-frameworks) agentní frameworky nám poskytují předpřipravené stavební bloky pro implementaci používání nástrojů.
 
## Příklady používání nástrojů s agentními frameworky

Zde je několik příkladů implementace návrhového vzoru používání nástrojů pomocí různých agentních frameworků:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> je open source framework AI pro vytváření agentů AI. Zjednodušuje používání volání funkcí tím, že umožňuje definovat nástroje jako funkce Pythonu s `@tool` dekorátorem. Framework zajišťuje obousměrnou komunikaci mezi modelem a vaším kódem. Poskytuje také přístup k předpřipraveným nástrojům, jako jsou File Search a Code Interpreter, prostřednictvím `FoundryChatClient`.

Následující diagram znázorňuje průběh volání funkcí v Microsoft Agent Framework:

![volání funkcí](../../../translated_images/cs/functioncalling-diagram.a84006fc287f6014.webp)

V Microsoft Agent Framework se nástroje definují jako funkce opatřené dekorátorem. Funkci z předchozího příkladu můžeme převést na nástroj pomocí `get_current_time` funkci z předchozího příkladu pomocí `@tool` dekorátoru. Framework funkci a její parametry automaticky serializuje a vytvoří schéma, které odešle LLM.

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

#### Nástroje ze serveru MCP

Nástroje nemusí být funkcemi ve vašem vlastním kódu. Server, který komunikuje pomocí protokolu Model Context Protocol (MCP, kterému jsme se věnovali v [lekci 11](../11-agentic-protocols/README.md)) zveřejňuje své nástroje společně s jejich schématy a framework je může načíst stejně jako serializuje funkci opatřenou dekorátorem. `MCPStreamableHTTPTool` se k takovému serveru připojí přes HTTP, načte schémata nástrojů a nabídne je modelu společně s případnými místními nástroji.

Níže uvedený příklad používá server pro vyhledávání na webu, který provozuje <a href="https://keenable.ai" target="_blank">Keenable</a>. Lze ho používat zdarma a bez účtu či klíče API (počet požadavků z jedné IP adresy je omezen), takže potřebujete pouze přihlašovací údaje ke svému modelu. Stejně jako u každého vzdáleného nástroje se dotazy vytvořené modelem odesílají na tento server.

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

Server zveřejňuje dva nástroje: `search_web_pages` a `fetch_page_content`. Když otázka vyžaduje aktuální informace, model zavolá `search_web_pages`, získá názvy, adresy URL a textové úryvky a na jejich základě vytvoří odpověď. Jde o stejný cyklus jako v `get_current_time` předchozím příkladu.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) je spravovaná služba, nikoli další agentní framework. Záleží na tom, kde nástroj běží: Foundry spouští hostované nástroje, například Code Interpreter, zatímco vlastní funkci musí spustit vaše aplikace a vrátit její výsledek. Konverzace může uchovávat historii napříč jednotlivými tahy; klasické rozhraní thread run API není potřeba./rozhraní API pro běh vláken není potřeba.

Představte si obchodního analytika ve společnosti Contoso. Místní funkce by mohla načíst schválené údaje o prodeji. Hostovaný nástroj by pak mohl tyto údaje analyzovat, aniž by spouštěl kód vytvořený modelem na pracovní stanici analytika.

![Agentní služba v akci](../../../translated_images/cs/agent-service-in-action.34fb465c9a84659e.webp)

Následující příklad izoluje krok analýzy pomocí syntetických údajů. Volá přímo rozhraní Responses API daného projektu, aniž by vytvářel trvalého agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) vyžaduje podporovaný model a oblast a může být zpoplatněn samostatným poplatkem za kontejner. Není **však** pro notebook této lekce potřeba.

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

## Na co je třeba myslet při používání návrhového vzoru používání nástrojů k vytváření důvěryhodných agentů AI?

Častou obavou při dynamickém generování SQL pomocí LLM je zabezpečení, zejména riziko injektáže SQL nebo škodlivých akcí, jako je odstranění či pozměnění databáze. Tyto obavy jsou oprávněné, lze je však účinně zmírnit správným nastavením přístupových oprávnění k databázi. U většiny databází to znamená nastavit databázi jen pro čtení. U databázových služeb, jako jsou PostgreSQL nebo Azure SQL, by aplikaci měla být přiřazena role jen pro čtení (SELECT) role.

Další ochranu zajistí spuštění aplikace v zabezpečeném prostředí. V podnikových scénářích se data obvykle extrahují z provozních systémů a transformují do databáze či datového skladu určeného pouze pro čtení, který má uživatelsky přívětivé schéma. Tento přístup zajišťuje zabezpečení dat, optimalizaci výkonu a dostupnosti i omezený přístup aplikace pouze pro čtení.

## Ukázkové kódy

Dokončete [nastavení notebooku Foundry](../00-course-setup/README.md#verify-your-setup). Notebook Pythonu používá místní funkce nástrojů; nepotřebuje vzdálený server nástrojů ani klíč API modelu.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Máte další otázky ohledně návrhových vzorů používání nástrojů?

Připojte se na [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) a setkejte se s dalšími studenty, zúčastněte se konzultačních hodin a získejte odpovědi na otázky o agentech AI.

## Další zdroje

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Workshop Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Workshop Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Přehled Microsoft Agent Framework</a>

## Ověření funkčnosti tohoto agenta (Volitelné)

Až se v [lekci 16](../16-deploying-scalable-agents/README.md)naučíte nasazovat agenty, můžete provést smoke test agenta z této lekce `TravelToolAgent` ((zda stále volá své nástroje a odpovídá?)) pomocí [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json)Viz [`tests/README.md`](../tests/README.md) pokyny ke spuštění.

## Předchozí lekce

[Porozumění agentním návrhovým vzorům](../03-agentic-design-patterns/README.md)

## Další lekce

[Agentní RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->