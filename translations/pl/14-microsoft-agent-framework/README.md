# Eksploracja Microsoft Agent Framework

![Agent Framework](../../../translated_images/pl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Wprowadzenie

Ta lekcja obejmie:

- Zrozumienie Microsoft Agent Framework: Kluczowe funkcje i wartość  
- Eksplorację kluczowych koncepcji Microsoft Agent Framework
- Zaawansowane wzorce MAF: Przepływy pracy, middleware i pamięć

## Cele nauki

Po zakończeniu tej lekcji będziesz umiał:

- Tworzyć AI Agentów gotowych do produkcji z użyciem Microsoft Agent Framework
- Stosować podstawowe funkcje Microsoft Agent Framework do swoich przypadków użycia agentów
- Korzystać z zaawansowanych wzorców, w tym przepływów pracy, middleware i obserwowalności

## Przykłady kodu 

Przykłady kodu dla [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) można znaleźć w tym repozytorium w plikach `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Zrozumienie Microsoft Agent Framework

![Framework Intro](../../../translated_images/pl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) to zunifikowany framework Microsoft do budowy agentów AI. Oferuje elastyczność w obsłudze szerokiej gamy przypadków użycia agentów występujących zarówno w środowiskach produkcyjnych, jak i badawczych, w tym:

- **Sekwencyjna orkiestracja agentów** w scenariuszach wymagających krok po kroku przepływów pracy.
- **Równoczesna orkiestracja** w scenariuszach, w których agenci muszą wykonywać zadania jednocześnie.
- **Orkiestracja czatu grupowego** w scenariuszach, gdzie agenci mogą współpracować nad jednym zadaniem.
- **Orkiestracja przekazania** w scenariuszach, w których agenci przekazują sobie zadanie po ukończeniu podzadań.
- **Magnetyczna orkiestracja** w scenariuszach, gdzie agent menedżer tworzy i modyfikuje listę zadań oraz koordynuje podagentów do wykonania zadania.

Aby dostarczać agentów AI w produkcji, MAF zawiera również funkcje:

- **Obserwowalności** poprzez użycie OpenTelemetry, gdzie każda akcja agenta AI, w tym wywołanie narzędzi, kroki orkiestracji, przepływy rozumowania i monitorowanie wydajności, jest dostępna poprzez pulpity Microsoft Foundry.
- **Bezpieczeństwa** przez natywne hostowanie agentów na Microsoft Foundry, które obejmuje kontrolę dostępu opartą na rolach, obsługę danych prywatnych oraz wbudowane zabezpieczenia treści.
- **Trwałości** ponieważ wątki agentów i przepływy pracy mogą być wstrzymywane, wznawiane oraz odzyskać się po błędach, co umożliwia długotrwałe procesy.
- **Kontroli** jako że obsługiwane są przepływy pracy z udziałem człowieka, gdzie zadania oznaczane są jako wymagające zatwierdzenia przez człowieka.

Microsoft Agent Framework koncentruje się także na interoperacyjności poprzez:

- **Bycie niezależnym od chmury** - Agenci mogą działać w kontenerach, lokalnie oraz na różnych chmurach.
- **Bycie niezależnym od dostawcy** - Agenci mogą być tworzeni za pomocą preferowanego SDK, w tym Azure OpenAI i OpenAI.
- **Integrację otwartych standardów** - Agenci mogą korzystać z protokołów takich jak Agent-to-Agent (A2A) i Model Context Protocol (MCP), aby odkrywać i używać innych agentów oraz narzędzi.
- **Wtyczki i konektory** - Możliwe jest łączenie się z usługami danych i pamięci, takimi jak Microsoft Fabric, SharePoint, Pinecone i Qdrant.

Sprawdźmy, jak te funkcje są stosowane do niektórych kluczowych koncepcji Microsoft Agent Framework.

Uruchamiaj swój kod Microsoft Agent Framework lokalnie, wdrażaj go jako agenta hostowanego w Microsoft Foundry lub łącz go z agentem prompt Foundry. Korzystanie z agenta prompt oznacza, że Foundry zarządza orkiestracją tego agenta; wdrożenie agenta hostowanego oznacza, że Twój kod kontroluje orkiestrację, a Foundry zarządza hostingiem. Zapoznaj się z [typami agentów Microsoft w skrócie w Lekcji 02](../02-explore-agentic-frameworks/README.md#typy-agentów-microsoft-na-pierwszy-rzut-oka), aby oddzielić wybór frameworka od wyborów dotyczących czasu wykonywania i hostingu.

## Kluczowe koncepcje Microsoft Agent Framework

### Agenci

![Agent Framework](../../../translated_images/pl/agent-components.410a06daf87b4fef.webp)

**Tworzenie agentów**

Tworzenie agenta odbywa się poprzez zdefiniowanie usługi wnioskowania (dostawcy LLM), 
zestawu instrukcji dla Agenta AI oraz przypisanego `name`.
Zainstaluj zależności kursu i skonfiguruj swój projekt Microsoft Foundry
korzystając z [przewodnika po konfiguracji kursu](../00-course-setup/README.md) przed uruchomieniem
tych przykładów.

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

Dla samodzielnego punktu końcowego Azure OpenAI zobacz [Przykład Azure OpenAI z Lekcji 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Jeśli korzystasz także z OpenAI, ustaw `OPENAI_API_KEY` w swoim środowisku. `OpenAIChatClient`
używa Responses API, a `OpenAIChatCompletionClient` korzysta z Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Dla punktu końcowego zgodnego z OpenAI Chat Completions określ jego bazowy URL i model.
Ten przykład [MiniMax](https://platform.minimaxi.com/) wymaga również `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Dla agentów zdalnych używających protokołu A2A, zobacz [Przykład A2A z Lekcji 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Uruchamianie Agentów**

Użyj `agent.run()` do uzyskania kompletnej odpowiedzi. Aby otrzymywać aktualizacje na bieżąco,
iteruj po `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Każde uruchomienie agenta może mieć też opcje pozwalające dostosować parametry, takie jak `max_tokens` używane przez agenta, `tools`, które agent może wywołać, a nawet sam `model` używany przez agenta.

Jest to przydatne w przypadkach, gdy do wykonania zadania użytkownika wymagane są konkretne modele lub narzędzia.

**Narzędzia**

Narzędzia można definiować zarówno podczas definiowania agenta:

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

jak i podczas uruchamiania agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesje Agenta**

Użyj `agent.create_session()` i przekaż tę samą sesję do każdego uruchomienia, aby utrzymać
stan konwersacji między turami. Uruchomienie bez sesji nie współdzieli kontekstu
z późniejszym uruchomieniem.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Możesz wtedy zserializować sesję, żeby przechować ją do późniejszego użycia:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agenci współdziałają z narzędziami i LLM, aby realizować zadania użytkownika. W niektórych scenariuszach chcemy wykonać lub śledzić działania pomiędzy tymi interakcjami. Middleware agenta pozwala na to przez:

*Middleware Funkcyjne*

To middleware pozwala wykonać akcję pomiędzy agentem a funkcją/narzędziem, które będzie wywoływał. Przykładem może być chęć prowadzenia logów podczas wywołania funkcji.

W poniższym kodzie `next` definiuje, czy wywołać następne middleware, czy faktyczną funkcję.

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

*Middleware Czatowe*

To middleware pozwala wykonać lub zalogować akcję pomiędzy agentem a żądaniami do LLM.

Zawiera ważne informacje, takie jak `messages` przesyłane do usługi AI.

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

**Pamięć Agenta**

Jak omówiono w lekcji `Agentic Memory`, pamięć jest istotnym elementem umożliwiającym agentowi działanie na różnych kontekstach. MAF oferuje kilka rodzajów pamięci:

*Pamięć w Ramce (In-Memory Storage)*

To pamięć przechowywana w sesjach podczas działania aplikacji.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trwałe Wiadomości*

Ta pamięć służy do przechowywania historii konwersacji pomiędzy różnymi sesjami. Definiuje się ją przy użyciu `chat_message_store_factory` :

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

*Pamięć Dynamiczna*

Ta pamięć jest dodawana do kontekstu przed uruchomieniem agentów. Można ją przechowywać w zewnętrznych usługach takich jak mem0:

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

**Obserwowalność Agenta**

Obserwowalność jest ważna dla budowy niezawodnych i łatwych w utrzymaniu systemów agentskich. MAF integruje się z OpenTelemetry, dostarczając śledzenie i mierniki dla lepszej obserwowalności.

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

### Przepływy pracy (Workflows)

MAF oferuje przepływy pracy, które są zdefiniowanymi krokami do wykonania zadania i zawierają agentów AI jako składniki tych kroków.

Przepływy pracy składają się z różnych komponentów, które umożliwiają lepszą kontrolę przepływu. Przepływy pracy także umożliwiają **orkiestrację wielu agentów** i **checkpointing** dla zapisu stanu przepływu.

Kluczowe komponenty przepływu pracy to:

**Wykonawcy (Executors)**

Wykonawcy odbierają wiadomości wejściowe, wykonują przypisane zadania, a następnie generują wiadomość wyjściową. Przesuwa to przepływ pracy do przodu w kierunku wykonania większego zadania. Wykonawcy mogą być agentami AI lub logiką niestandardową.

**Krawędzie (Edges)**

Krawędzie służą do zdefiniowania przepływu wiadomości w przepływie pracy. Mogą one być:

*Krawędzie Bezpośrednie* - Proste połączenia jeden do jednego pomiędzy wykonawcami:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Krawędzie Warunkowe* - Aktywowane po spełnieniu określonego warunku. Na przykład, gdy pokoje hotelowe są niedostępne, wykonawca może zasugerować inne opcje.

*Krawędzie Switch-case* - Kierują wiadomości do różnych wykonawców na podstawie zdefiniowanych warunków. Na przykład, jeśli klient podróży ma priorytetowy dostęp, jego zadania będą obsługiwane przez inny przepływ pracy.

*Krawędzie Fan-out* - Wysyłają jedną wiadomość do wielu celów.

*Krawędzie Fan-in* - Zbierają wiele wiadomości z różnych wykonawców i wysyłają do jednego celu.

**Zdarzenia (Events)**

Aby zapewnić lepszą obserwowalność przepływów pracy, MAF oferuje wbudowane zdarzenia dla wykonania, w tym:

- `WorkflowStartedEvent`  - Rozpoczęcie wykonania przepływu pracy
- `WorkflowOutputEvent` - Przepływ pracy generuje wynik
- `WorkflowErrorEvent` - Wystąpił błąd w przepływie pracy
- `ExecutorInvokeEvent`  - Wykonawca zaczyna przetwarzanie
- `ExecutorCompleteEvent`  -  Wykonawca kończy przetwarzanie
- `RequestInfoEvent` - Żądanie jest wysyłane

## Zaawansowane Wzorce MAF

Powyższe sekcje omawiają kluczowe koncepcje Microsoft Agent Framework. Możesz rozważyć następujące zaawansowane wzorce podczas tworzenia bardziej złożonych agentów:

- **Kompozycja Middleware**: Łącz wiele handlerów middleware (logowanie, uwierzytelnianie, ograniczanie szybkości) używając middleware funkcji i czatu dla precyzyjnej kontroli zachowania agenta.
- **Checkpointing w przepływach pracy**: Używaj zdarzeń przepływu pracy i serializacji do zapisywania i wznawiania długotrwałych procesów agentów.
- **Dynamiczny wybór narzędzi**: Łącz RAG (Retrieval-Augmented Generation) nad opisami narzędzi z rejestracją narzędzi w MAF, aby prezentować tylko istotne narzędzia dla zapytania.
- **Przekazywanie między agentami**: Używaj krawędzi przepływu i routingu warunkowego do orkiestracji przekazania między wyspecjalizowanymi agentami.

## Hosting agentów LangChain / LangGraph na Microsoft Foundry

Microsoft Agent Framework jest **wieloramowy** — nie jesteś ograniczony do agentów pisanych tylko w MAF. Jeśli masz już agenta zbudowanego w **LangChain** lub **LangGraph**, możesz uruchomić go jako **hostowanego agenta Microsoft Foundry**, aby Foundry zarządzał środowiskiem uruchomieniowym, sesjami, skalowaniem, tożsamością i punktami końcowymi protokołu, podczas gdy logika twojego agenta pozostaje w LangGraph.

Odbywa się to za pomocą pakietu `langchain_azure_ai.agents.hosting`, który udostępnia skompilowany graf LangGraph przez te same protokoły, z których korzystają hostowani agenci Foundry.

**1. Zainstaluj pakiet hostingowy:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatek `hosting` instaluje biblioteki protokołów Foundry: `azure-ai-agentserver-responses` (punkt końcowy zgodny z OpenAI `/responses`) oraz `azure-ai-agentserver-invocations` (ogólny punkt końcowy `/invocations`).

**2. Wybierz protokół hostingu:**

| Protokół | Klasa hosta | Punkt końcowy | Użycie kiedy |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Chcesz czatu zgodnego z OpenAI, streaming, historię odpowiedzi i wątki konwersacyjne — zalecany domyślny dla agentów konwersacyjnych. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrzebujesz niestandardowego formatu JSON, punktu końcowego w stylu webhooka lub przetwarzania niekonwersacyjnego. |

Ponieważ **Responses API jest głównym API dla rozwoju agentów w Foundry**, zacznij od `ResponsesHostServer` dla większości agentów.

**3. Skonfiguruj zmienne środowiskowe** (`az login` najpierw, aby `DefaultAzureCredential` mógł się uwierzytelnić):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Gdy agent później działa jako hostowany agent w Foundry, platforma automatycznie wstrzykuje `FOUNDRY_PROJECT_ENDPOINT`.

**4. Udostępnij agenta LangGraph przez protokół Responses:**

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

Uruchom go lokalnie za pomocą `python main.py`, a następnie wyślij żądanie Responses do `http://localhost:8088/responses`.

**Kluczowe zachowania:**

- **Konwersacje**: Klienci kontynuują konwersację, przekazując `previous_response_id` lub ID `conversation`. Jeśli twój graf jest skompilowany z LangGraph checkpointerem, Foundry wiąże stan konwersacji z checkpointem (użyj trwałego checkpointera na produkcji; `MemorySaver` jest wystarczający do lokalnych testów).
- **Człowiek w pętli**: Jeśli twój graf używa LangGraph `interrupt()`, `ResponsesHostServer` wyświetla oczekującą przerwę jako element `function_call` / `mcp_approval_request` w Responses, a klienci wznawiają z odpowiadającym `function_call_output` / `mcp_approval_response`.
- **Wdrażanie do Foundry**: Użyj Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (lokalnie, wymaga Dockera), następnie `azd provision` i `azd deploy`. Wdrożenie hostowanego agenta wymaga roli **Foundry Project Manager**.

Wersja działająca tego przykładu znajduje się w [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pełny przewodnik (protokół Invocations, niestandardowe schematy żądań i rozwiązywanie problemów) znajdziesz w [Hostuj agentów LangGraph jako hostowanych agentów Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Przykłady kodu 

Przykłady kodu dla Microsoft Agent Framework można znaleźć w tym repozytorium w plikach `xx-python-agent-framework` oraz `xx-dotnet-agent-framework`.

## Masz więcej pytań dotyczących Microsoft Agent Framework?

Dołącz do [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), aby spotkać innych uczących się, uczestniczyć w godzinach konsultacji i uzyskać odpowiedzi na pytania dotyczące AI Agents.
## Poprzednia lekcja

[Pamięć dla AI Agents](../13-agent-memory/README.md)

## Następna lekcja

[Tworzenie Agentów do Użytkowania Komputera (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->