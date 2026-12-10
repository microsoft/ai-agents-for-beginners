[![Jak projektować dobrych agentów AI](../../../translated_images/pl/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Kliknij obraz powyżej, aby obejrzeć nagranie tej lekcji)_

# Wzorzec projektowy użycia narzędzi

Narzędzia są interesujące, ponieważ pozwalają agentom AI korzystać ze znacznie szerszego zakresu możliwości. Zamiast ograniczonego zestawu działań, które agent może wykonać, po dodaniu narzędzia agent może wykonywać wiele różnych działań. W tym rozdziale omówimy wzorzec projektowy użycia narzędzi, który opisuje, jak agenci AI mogą używać konkretnych narzędzi do osiągania swoich celów.

## Wprowadzenie

W tej lekcji odpowiemy na następujące pytania:

- Czym jest wzorzec projektowy użycia narzędzi?
- W jakich przypadkach można go zastosować?
- Jakie są elementy/— podstawowe składniki potrzebne do wdrożenia tego wzorca projektowego?
- O czym należy pamiętać, stosując wzorzec projektowy użycia narzędzi do tworzenia godnych zaufania agentów AI?

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Zdefiniować wzorzec projektowy użycia narzędzi i wyjaśnić jego cel.
- Wskazać przypadki, w których można zastosować wzorzec projektowy użycia narzędzi.
- Zrozumieć kluczowe elementy potrzebne do wdrożenia tego wzorca projektowego.
- Rozpoznać kwestie, które należy wziąć pod uwagę, aby agenci AI korzystający z tego wzorca projektowego byli godni zaufania.

## Czym jest wzorzec projektowy użycia narzędzi?

Wzorzec **projektowy użycia narzędzi** koncentruje się na umożliwieniu LLM-om korzystania z zewnętrznych narzędzi w celu osiągania konkretnych celów. Narzędzia to kod, który agent może wykonać, aby przeprowadzić określone działania. Narzędziem może być prosta funkcja, na przykład kalkulator, albo wywołanie API usługi zewnętrznej, na przykład służącej do sprawdzania cen akcji lub prognozy pogody. W kontekście agentów AI narzędzia są przeznaczone do uruchamiania przez agentów w odpowiedzi na **wywołania funkcji wygenerowane przez model**.

## W jakich przypadkach można go zastosować?

Agenci AI mogą korzystać z narzędzi, aby wykonywać złożone zadania, pobierać informacje lub podejmować decyzje. Wzorzec projektowy użycia narzędzi jest często stosowany w sytuacjach wymagających dynamicznej interakcji z systemami zewnętrznymi, takimi jak bazy danych, usługi internetowe lub interpretery kodu. Możliwość ta przydaje się w wielu różnych przypadkach, między innymi:

- **Dynamiczne pobieranie informacji:** Agenci mogą odpytywać zewnętrzne interfejsy API lub bazy danych, aby pobierać aktualne dane (np. odpytywanie bazy danych SQLite na potrzeby analizy danych, pobieranie cen akcji lub informacji o pogodzie).
- **Wykonywanie i interpretowanie kodu:** Agenci mogą wykonywać kod lub skrypty, aby rozwiązywać problemy matematyczne, generować raporty lub przeprowadzać symulacje.
- **Automatyzacja przepływów pracy:** Automatyzowanie powtarzalnych lub wieloetapowych przepływów pracy przez integrację narzędzi, takich jak harmonogramy zadań, usługi poczty e-mail czy potoki danych.
- **Obsługa klienta:** Agenci mogą korzystać z systemów CRM, platform obsługi zgłoszeń lub baz wiedzy, aby rozwiązywać problemy użytkowników.
- **Tworzenie i edycja treści:** Agenci mogą korzystać z narzędzi, takich jak korektory gramatyczne, narzędzia do streszczania tekstu czy narzędzia do oceny bezpieczeństwa treści, aby wspomagać tworzenie treści.

## Jakie są elementy/— podstawowe składniki potrzebne do wdrożenia wzorca projektowego użycia narzędzi?

Te podstawowe składniki pozwalają agentowi AI wykonywać wiele różnych zadań. Przyjrzyjmy się kluczowym elementom potrzebnym do wdrożenia wzorca projektowego użycia narzędzi:

- **Schematy funkcji/narzędzi**: Szczegółowe definicje dostępnych narzędzi, obejmujące nazwę funkcji, jej przeznaczenie, wymagane parametry i oczekiwane wyniki. Schematy te pozwalają LLM-owi zrozumieć, jakie narzędzia są dostępne i jak tworzyć prawidłowe żądania.

- **Logika wykonywania funkcji**: Określa, jak i kiedy wywoływane są narzędzia na podstawie intencji użytkownika i kontekstu rozmowy. Może obejmować moduły planowania, mechanizmy routingu lub przepływy warunkowe, które dynamicznie decydują o użyciu narzędzi.

- **System obsługi wiadomości**: Komponenty zarządzające przebiegiem rozmowy między danymi wejściowymi użytkownika, odpowiedziami LLM-a, wywołaniami narzędzi i wynikami ich działania.

- **Platforma integracji narzędzi**: Infrastruktura łącząca agenta z różnymi narzędziami, zarówno prostymi funkcjami, jak i złożonymi usługami zewnętrznymi.

- **Obsługa błędów i walidacja**: Mechanizmy obsługi błędów podczas wykonywania narzędzi, walidowania parametrów i zarządzania nieoczekiwanymi odpowiedziami.

- **Zarządzanie stanem**: Śledzi kontekst rozmowy, wcześniejsze interakcje z narzędziami i trwałe dane, aby zapewnić spójność w rozmowach wieloetapowych.

Następnie przyjrzyjmy się wywoływaniu/funkcji i narzędzi.
 
### Wywoływanie/funkcji i narzędzi

Wywoływanie funkcji to podstawowy sposób umożliwiający dużym modelom językowym (LLM-om) korzystanie z narzędzi. Często można spotkać zamienne użycie określeń „funkcja” i „narzędzie”, ponieważ „funkcje” — (bloki wielokrotnego użytku z kodem —) to „narzędzia”, których agenci używają do wykonywania zadań. Aby można było uruchomić kod funkcji, LLM musi porównać żądanie użytkownika z opisem funkcji. W tym celu do LLM-a wysyłany jest schemat zawierający opisy wszystkich dostępnych funkcji. Następnie LLM wybiera funkcję najlepiej dopasowaną do zadania i zwraca jej nazwę oraz argumenty. Wybrana funkcja zostaje uruchomiona, a jej odpowiedź jest przekazywana z powrotem do LLM-a, który wykorzystuje te informacje do odpowiedzi na żądanie użytkownika.

Aby zaimplementować wywoływanie funkcji w agentach, programiści potrzebują:

1. Modelu LLM obsługującego wywoływanie funkcji
2. Schemat zawierający opisy funkcji
3. Kodu każdej opisanej funkcji

Przyjrzyjmy się przykładowi pobierania aktualnej godziny w mieście:

1. **Zainicjuj LLM obsługujący wywoływanie funkcji:**

    Nie wszystkie modele obsługują wywoływanie funkcji, dlatego ważne jest, aby sprawdzić, czy używany LLM je obsługuje.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> obsługuje wywoływanie funkcji. Możemy zacząć od zainicjowania klienta OpenAI dla Azure OpenAI **Responses API** (stabilnego `/openai/v1/` punktu końcowego — nie jest `api_version` wymagany). 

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
    Następnie przekażemy ten schemat utworzonemu wcześniej klientowi wraz z żądaniem użytkownika o podanie godziny w San Francisco. Należy pamiętać, że zwracane jest **wywołanie narzędzia** a **nie** ostateczna odpowiedź na pytanie. Jak wspomniano wcześniej, LLM zwraca nazwę wybranej funkcji i argumenty, które zostaną jej przekazane.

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

    Teraz, gdy LLM wybrał funkcję do uruchomienia, należy zaimplementować i wykonać kod realizujący zadanie.
    Możemy zaimplementować w Pythonie kod pobierający aktualną godzinę. Musimy też napisać kod, który wyodrębni nazwę i argumenty z response_message aby uzyskać ostateczny wynik.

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

Wywoływanie funkcji stanowi podstawę większości, jeśli nie wszystkich, rozwiązań wykorzystujących narzędzia przez agentów, jednak samodzielne zaimplementowanie go może czasami sprawiać trudności.
Jak dowiedzieliśmy się na [lekcji 2](../../../02-explore-agentic-frameworks) frameworki agentowe udostępniają gotowe podstawowe składniki do implementacji użycia narzędzi.
 
## Przykłady użycia narzędzi z frameworkami agentowymi

Oto przykłady implementacji wzorca projektowego użycia narzędzi z wykorzystaniem różnych frameworków agentowych:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> to framework AI typu open source do tworzenia agentów AI. Upraszcza wywoływanie funkcji, umożliwiając definiowanie narzędzi jako funkcji Pythona z użyciem `@tool` dekoratora. Framework obsługuje wymianę komunikatów między modelem a kodem. Zapewnia także dostęp do gotowych narzędzi, takich jak File Search i Code Interpreter, za pośrednictwem `FoundryChatClient`.

Poniższy diagram przedstawia proces wywoływania funkcji w Microsoft Agent Framework:

![wywoływanie funkcji](../../../translated_images/pl/functioncalling-diagram.a84006fc287f6014.webp)

W Microsoft Agent Framework narzędzia definiuje się jako funkcje z dekoratorami. Możemy przekształcić `get_current_time` funkcję, którą widzieliśmy wcześniej, w narzędzie, używając `@tool` dekoratora. Framework automatycznie serializuje funkcję i jej parametry, tworząc schemat do wysłania do LLM-a.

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

Narzędzia nie muszą być funkcjami w Twoim własnym kodzie. Serwer obsługujący Model Context Protocol (MCP, omawiany na [lekcji 11](../11-agentic-protocols/README.md)) udostępnia swoje narzędzia wraz z ich schematami, a framework może je wczytać w taki sam sposób, w jaki serializuje funkcję z dekoratorem. `MCPStreamableHTTPTool` łączy się z takim serwerem przez HTTP, odczytuje schematy narzędzi i udostępnia je modelowi obok narzędzi lokalnych.

Poniższy przykład korzysta z serwera wyszukiwania w internecie hostowanego przez <a href="https://keenable.ai" target="_blank">Keenable</a>. Jest on bezpłatny i nie wymaga konta ani klucza API (liczba żądań z jednego adresu IP jest ograniczona), więc jedyne dane uwierzytelniające, których potrzebujesz, dotyczą Twojego modelu. Podobnie jak w przypadku każdego zdalnego narzędzia, zapytania tworzone przez model są wysyłane na ten serwer.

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

Serwer udostępnia dwa narzędzia: `search_web_pages` oraz `fetch_page_content`. Gdy pytanie wymaga aktualnych informacji, model wywołuje `search_web_pages`, otrzymuje tytuły, adresy URL i fragmenty tekstu, a następnie formułuje na ich podstawie odpowiedź — tak samo jak w `get_current_time` powyższym przykładzie.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) to zarządzana usługa, a nie drugi framework agentowy. Istotne jest to, gdzie działa narzędzie: Foundry wykonuje narzędzia hostowane, takie jak Code Interpreter, natomiast aplikacja musi wykonać wywołanie funkcji niestandardowej i zwrócić jego wynik. Konwersacja może przechowywać historię kolejnych tur; klasyczne API/run wątków nie jest potrzebne.

Wyobraź sobie analityka sprzedaży w firmie Contoso. Funkcja lokalna mogłaby pobrać autoryzowane dane sprzedażowe. Następnie narzędzie hostowane mogłoby je przeanalizować bez uruchamiania kodu wygenerowanego przez model na komputerze analityka.

![Agent Service w działaniu](../../../translated_images/pl/agent-service-in-action.34fb465c9a84659e.webp)

Poniższy przykład pokazuje osobno etap analizy, korzystając z danych syntetycznych. Wywołuje bezpośrednio Responses API projektu, bez tworzenia trwałego agenta. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) wymaga obsługiwanego modelu i regionu oraz może wiązać się z osobną opłatą za kontener. Nie jest **wymagany** w notatniku tej lekcji.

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

## O czym należy pamiętać, stosując wzorzec projektowy użycia narzędzi do tworzenia godnych zaufania agentów AI?

Częstą obawą dotyczącą zapytań SQL generowanych dynamicznie przez LLM-y jest bezpieczeństwo, w szczególności ryzyko wstrzyknięcia SQL lub złośliwych działań, takich jak usunięcie bazy danych albo manipulowanie jej zawartością. Obawy te są uzasadnione, ale można skutecznie im zaradzić, odpowiednio konfigurując uprawnienia dostępu do bazy danych. W przypadku większości baz danych oznacza to skonfigurowanie ich jako tylko do odczytu. W przypadku usług bazodanowych, takich jak PostgreSQL lub Azure SQL, aplikacji należy przypisać rolę tylko do odczytu (SELECT) .

Uruchomienie aplikacji w bezpiecznym środowisku dodatkowo zwiększa ochronę. W środowiskach korporacyjnych dane są zwykle wyodrębniane z systemów operacyjnych i przekształcane na potrzeby bazy danych lub hurtowni danych tylko do odczytu, wyposażonej w przyjazny dla użytkownika schemat. Dzięki temu dane są bezpieczne i zoptymalizowane pod kątem wydajności oraz dostępności, a aplikacja ma ograniczony dostęp tylko do odczytu.

## Przykładowy kod

Dokończ [konfigurację notatnika Foundry](../00-course-setup/README.md#verify-your-setup). Notatnik Pythona korzysta z lokalnych funkcji narzędziowych; nie wymaga zdalnego serwera narzędzi ani klucza API modelu.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Masz więcej pytań dotyczących wzorców projektowych użycia narzędzi?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) , aby poznać innych uczestników kursu, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.

## Dodatkowe materiały

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Warsztaty Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Warsztaty Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Omówienie Microsoft Agent Framework</a>

## Testy dymne tego agenta (Opcjonalnie)

Po zapoznaniu się z wdrażaniem agentów na [lekcji 16](../16-deploying-scalable-agents/README.md)możesz przeprowadzić test dymny agenta z tej lekcji: sprawdzić, `TravelToolAgent` (czy nadal wywołuje swoje narzędzia i odpowiada?) za pomocą [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Zobacz [`tests/README.md`](../tests/README.md) , jak go uruchomić.

## Poprzednia lekcja

[Poznawanie agentowych wzorców projektowych](../03-agentic-design-patterns/README.md)

## Następna lekcja

[Agentowy RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->