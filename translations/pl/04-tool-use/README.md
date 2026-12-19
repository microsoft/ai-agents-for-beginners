[![Jak projektować dobre agentowe systemy AI](../../../translated_images/pl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknij powyższy obraz, aby obejrzeć wideo z tej lekcji)_

# Wzorzec projektowy wykorzystania narzędzi

Narzędzia są interesujące, ponieważ pozwalają agentom AI korzystać z szerszego zakresu możliwości. Zamiast ograniczonego zestawu działań, które agent może wykonać, dodanie narzędzia umożliwia mu podejmowanie wielu różnych działań. W tym rozdziale przyjrzymy się wzorcowi projektowemu wykorzystania narzędzi, który opisuje, jak agenci AI mogą używać określonych narzędzi do osiągania swoich celów.

## Wprowadzenie

W tej lekcji odpowiemy na następujące pytania:

- Czym jest wzorzec projektowy wykorzystania narzędzi?
- W jakich zastosowaniach można go wykorzystać?
- Jakie elementy/składowe są potrzebne do wdrożenia tego wzorca projektowego?
- Jakie szczególne kwestie należy uwzględnić, stosując wzorzec projektowy wykorzystania narzędzi do tworzenia godnych zaufania agentów AI?

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Zdefiniować wzorzec projektowy wykorzystania narzędzi i określić jego przeznaczenie.
- Wskazać zastosowania, w których można wykorzystać wzorzec projektowy wykorzystania narzędzi.
- Zrozumieć kluczowe elementy potrzebne do wdrożenia tego wzorca projektowego.
- Rozpoznać kwestie, które należy uwzględnić, aby zapewnić wiarygodność agentów AI korzystających z tego wzorca projektowego.

## Czym jest wzorzec projektowy wykorzystania narzędzi?

Wzorzec **wykorzystania narzędzi** koncentruje się na umożliwieniu modelom LLM interakcji z narzędziami zewnętrznymi w celu osiągnięcia określonych celów. Narzędzia to kod, który agent może wykonać, aby podjąć określone działania. Narzędziem może być prosta funkcja, taka jak kalkulator, lub wywołanie interfejsu API usługi zewnętrznej, na przykład w celu sprawdzenia cen akcji lub prognozy pogody. W kontekście agentów AI narzędzia są przeznaczone do uruchamiania przez agentów w odpowiedzi na **wywołania funkcji wygenerowane przez model**.

## W jakich zastosowaniach można go wykorzystać?

Agenci AI mogą korzystać z narzędzi, aby wykonywać złożone zadania, pobierać informacje lub podejmować decyzje. Wzorzec projektowy wykorzystania narzędzi jest często stosowany w sytuacjach wymagających dynamicznej interakcji z systemami zewnętrznymi, takimi jak bazy danych, usługi internetowe czy interpretery kodu. Ta możliwość przydaje się w wielu zastosowaniach, między innymi:

- **Dynamiczne pobieranie informacji:** Agenci mogą wysyłać zapytania do zewnętrznych interfejsów API lub baz danych, aby pobierać aktualne dane (np. wykonywanie zapytań do bazy danych SQLite na potrzeby analizy danych, pobieranie cen akcji lub informacji o pogodzie).
- **Wykonywanie i interpretowanie kodu:** Agenci mogą wykonywać kod lub skrypty, aby rozwiązywać problemy matematyczne, generować raporty lub przeprowadzać symulacje.
- **Automatyzacja przepływu pracy:** Automatyzacja powtarzalnych lub wieloetapowych przepływów pracy przez integrację narzędzi, takich jak harmonogramy zadań, usługi poczty e-mail czy potoki danych.
- **Obsługa klienta:** Agenci mogą korzystać z systemów CRM, platform obsługi zgłoszeń lub baz wiedzy, aby rozwiązywać problemy użytkowników.
- **Generowanie i edycja treści:** Agenci mogą korzystać z narzędzi, takich jak korektory gramatyczne, narzędzia do streszczania tekstów czy oceny bezpieczeństwa treści, aby wspomagać tworzenie treści.

## Jakie elementy/składają się na wzorzec projektowy wykorzystania narzędzi?

Te elementy składowe pozwalają agentowi AI wykonywać wiele różnych zadań. Przyjrzyjmy się kluczowym elementom potrzebnym do wdrożenia wzorca projektowego wykorzystania narzędzi:

- **Schematy/funkcji i narzędzi**: Szczegółowe definicje dostępnych narzędzi, obejmujące nazwę funkcji, jej przeznaczenie, wymagane parametry i oczekiwane dane wyjściowe. Schematy te pozwalają modelowi LLM zrozumieć, jakie narzędzia są dostępne i jak tworzyć prawidłowe żądania.

- **Logika wykonywania funkcji**: Określa, jak i kiedy wywoływane są narzędzia na podstawie intencji użytkownika i kontekstu rozmowy. Może obejmować moduły planowania, mechanizmy routingu lub przepływy warunkowe, które dynamicznie decydują o użyciu narzędzi.

- **System obsługi komunikatów**: Komponenty zarządzające przebiegiem rozmowy między danymi wejściowymi użytkownika, odpowiedziami modelu LLM, wywołaniami narzędzi i wynikami ich działania.

- **Struktura integracji narzędzi**: Infrastruktura łącząca agenta z różnymi narzędziami, zarówno prostymi funkcjami, jak i złożonymi usługami zewnętrznymi.

- **Obsługa błędów i walidacja**: Mechanizmy obsługujące niepowodzenia podczas wykonywania narzędzi, walidujące parametry i zarządzające nieoczekiwanymi odpowiedziami.

- **Zarządzanie stanem**: Śledzi kontekst rozmowy, wcześniejsze interakcje z narzędziami i trwałe dane, aby zapewnić spójność w rozmowach wieloetapowych.

Następnie przyjrzyjmy się/szczegółowo wywoływaniu funkcji i narzędzi.
 
### Wywoływanie/funkcji i narzędzi

Wywoływanie funkcji to podstawowy sposób umożliwiający dużym modelom językowym (modelom LLM) interakcję z narzędziami. Często spotkasz się z zamiennym używaniem określeń „Function” i „Tool”, ponieważ „funkcje” (bloki wielokrotnego użytku kodu) to „narzędzia”, których agenci używają do wykonywania zadań. Aby można było uruchomić kod funkcji, model LLM musi porównać żądanie użytkownika z opisem funkcji. W tym celu do modelu LLM wysyłany jest schemat zawierający opisy wszystkich dostępnych funkcji. Następnie model LLM wybiera funkcję najlepiej pasującą do zadania i zwraca jej nazwę oraz argumenty. Wybrana funkcja zostaje uruchomiona, a jej odpowiedź jest przesyłana z powrotem do modelu LLM, który wykorzystuje te informacje, aby odpowiedzieć na żądanie użytkownika.

Aby zaimplementować wywoływanie funkcji w agentach, programiści będą potrzebować:

1. Modelu LLM obsługującego wywoływanie funkcji
2. Schemat zawierający opisy funkcji
3. Kodu każdej opisanej funkcji

Prześledźmy przykład pobierania aktualnej godziny w wybranym mieście:

1. **Zainicjuj model LLM obsługujący wywoływanie funkcji:**

    Nie wszystkie modele obsługują wywoływanie funkcji, dlatego należy sprawdzić, czy używany model LLM ma taką możliwość.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> obsługuje wywoływanie funkcji. Możemy zacząć od zainicjowania klienta OpenAI dla usługi Azure OpenAI **Responses API** (stabilny `/openai/v1/` punkt końcowy — nie jest wymagany `api_version` żaden dodatkowy element). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Utwórz schemat funkcji**:

    Następnie zdefiniujemy schemat JSON zawierający nazwę funkcji, opis jej działania oraz nazwy i opisy parametrów funkcji.
    Następnie przekażemy ten schemat wcześniej utworzonemu klientowi wraz z żądaniem użytkownika o podanie godziny w San Francisco. Należy pamiętać, że zwracany jest **wynik wywołania narzędzia** a **nie** ostateczna odpowiedź na pytanie. Jak wspomniano wcześniej, model LLM zwraca nazwę wybranej funkcji oraz przekazywane do niej argumenty.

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
  
1. **Kod funkcji potrzebny do wykonania zadania:**

    Gdy model LLM wybierze funkcję do uruchomienia, należy zaimplementować i wykonać kod realizujący zadanie.
    Możemy zaimplementować kod w Pythonie, który pobierze aktualną godzinę. Trzeba też napisać kod wyodrębniający nazwę i argumenty z response_message w celu uzyskania ostatecznego wyniku.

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

Wywoływanie funkcji jest podstawą większości, jeśli nie wszystkich, rozwiązań agentowych wykorzystujących narzędzia, jednak samodzielne wdrożenie tej funkcjonalności może czasem stanowić wyzwanie.
Jak dowiedzieliśmy się w [lekcji 2](../../../02-explore-agentic-frameworks) platformy dla systemów agentowych udostępniają gotowe elementy składowe, które ułatwiają wdrażanie obsługi narzędzi.
 
## Przykłady wykorzystania narzędzi z platformami dla systemów agentowych

Oto przykłady wdrażania wzorca projektowego wykorzystania narzędzi przy użyciu różnych platform dla systemów agentowych:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> to platforma AI typu open source do tworzenia agentów AI. Upraszcza wywoływanie funkcji, umożliwiając definiowanie narzędzi jako funkcji języka Python z `@tool` dekoratorem. Platforma obsługuje wymianę komunikatów między modelem a kodem. Zapewnia też dostęp do gotowych narzędzi, takich jak File Search i Code Interpreter, za pośrednictwem `FoundryChatClient`.

Poniższy diagram ilustruje proces wywoływania funkcji w Microsoft Agent Framework:

![wywoływanie funkcji](../../../translated_images/pl/functioncalling-diagram.a84006fc287f6014.webp)

W Microsoft Agent Framework narzędzia definiuje się jako funkcje z dekoratorami. Możemy przekształcić `get_current_time` funkcję, którą widzieliśmy wcześniej, w narzędzie, używając `@tool` dekoratora. Platforma automatycznie zserializuje funkcję i jej parametry, tworząc schemat do przekazania modelowi LLM.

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

#### Narzędzia z serwera MCP

Narzędzia nie muszą być funkcjami zdefiniowanymi we własnym kodzie. Serwer obsługujący protokół Model Context Protocol (MCP, omówiony w [lekcji 11](../11-agentic-protocols/README.md)) udostępnia swoje narzędzia wraz z ich schematami, a platforma może je wczytać w taki sam sposób, w jaki serializuje funkcję z dekoratorem. `MCPStreamableHTTPTool` łączy się z takim serwerem przez HTTP, odczytuje schematy narzędzi i udostępnia je modelowi wraz z narzędziami lokalnymi.

Poniższy przykład korzysta z serwera wyszukiwania w sieci hostowanego przez <a href="https://keenable.ai" target="_blank">Keenable</a>. Można z niego korzystać bezpłatnie, bez konta ani klucza API (liczba żądań na adres IP jest ograniczona), więc jedyne dane uwierzytelniające, których potrzebujesz, dotyczą Twojego modelu. Podobnie jak w przypadku każdego zdalnego narzędzia, zapytania generowane przez model są wysyłane do tego serwera.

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

Serwer udostępnia dwa narzędzia: `search_web_pages` oraz `fetch_page_content`. Gdy pytanie wymaga aktualnych informacji, model wywołuje `search_web_pages`, otrzymuje tytuły, adresy URL i fragmenty tekstu, a następnie na ich podstawie formułuje odpowiedź — w ramach tej samej pętli co w `get_current_time` powyższym przykładzie.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) to zarządzana usługa, a nie druga platforma dla systemów agentowych. To, gdzie działa narzędzie, ma znaczenie: Foundry uruchamia hostowane narzędzia, takie jak Code Interpreter, natomiast aplikacja musi wykonać niestandardowe wywołanie funkcji i zwrócić jego wynik. Konwersacja może przechowywać historię kolejnych tur; klasyczny interfejs API/run wątku nie jest potrzebny.

Wyobraź sobie analityka sprzedaży w firmie Contoso. Funkcja lokalna mogłaby pobierać autoryzowane dane o sprzedaży. Następnie hostowane narzędzie mogłoby analizować te dane bez uruchamiania kodu wygenerowanego przez model na stacji roboczej analityka.

![Usługa agentowa w działaniu](../../../translated_images/pl/agent-service-in-action.34fb465c9a84659e.webp)

Poniższy przykład pokazuje sam etap analizy z użyciem danych syntetycznych. Bezpośrednio wywołuje Responses API projektu, nie tworząc trwałego agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) wymaga obsługiwanego modelu i regionu oraz może wiązać się z osobną opłatą za kontener. Nie jest **wymagany** w notatniku z tej lekcji.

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

## Jakie szczególne kwestie należy uwzględnić, stosując wzorzec projektowy wykorzystania narzędzi do tworzenia godnych zaufania agentów AI?

Częstym problemem związanym z kodem SQL generowanym dynamicznie przez modele LLM jest bezpieczeństwo, a w szczególności ryzyko wstrzyknięcia SQL lub złośliwych działań, takich jak usunięcie bazy danych lub manipulowanie jej zawartością. Obawy te są uzasadnione, ale można skutecznie im zaradzić, odpowiednio konfigurując uprawnienia dostępu do bazy danych. W przypadku większości baz danych oznacza to skonfigurowanie ich w trybie tylko do odczytu. W usługach baz danych, takich jak PostgreSQL lub Azure SQL, aplikacji należy przypisać rolę tylko do odczytu (SELECT) .

Uruchamianie aplikacji w bezpiecznym środowisku dodatkowo zwiększa ochronę. W środowiskach korporacyjnych dane są zwykle pobierane z systemów operacyjnych i przekształcane do postaci bazy danych lub hurtowni danych tylko do odczytu, z przyjaznym dla użytkownika schematem. Takie podejście zapewnia bezpieczeństwo danych, optymalizuje wydajność i dostępność oraz ogranicza aplikacji dostęp do danych wyłącznie do odczytu.

## Przykładowy kod

Wykonaj [konfigurację notesu Foundry](../00-course-setup/README.md#verify-your-setup). Notatnik w języku Python korzysta z lokalnych funkcji narzędzi; nie wymaga zdalnego serwera narzędzi ani klucza API modelu.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Masz więcej pytań o wzorce projektowe wykorzystania narzędzi?

Dołącz do [serwera Microsoft Foundry na Discordzie](https://discord.com/invite/ATgtXmAS5D) , aby poznać innych uczestników kursu, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe zasoby

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Warsztaty dotyczące usługi Azure AI Agents</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Warsztaty dotyczące wieloagentowego narzędzia Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Omówienie Microsoft Agent Framework</a>

## Test dymny tego agenta (Opcjonalnie)

Po zapoznaniu się z wdrażaniem agentów w [lekcji 16](../16-deploying-scalable-agents/README.md), możesz przeprowadzić test dymny agenta z tej lekcji: sprawdzić, `TravelToolAgent` (czy nadal wywołuje swoje narzędzia i odpowiada?) za pomocą [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Informacje [`tests/README.md`](../tests/README.md) o tym, jak go uruchomić, znajdziesz tutaj.

## Poprzednia lekcja

[Poznawanie agentowych wzorców projektowych](../03-agentic-design-patterns/README.md)

## Następna lekcja

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->