# Poznajemy Microsoft Agent Framework

![Agent Framework](../../../translated_images/pl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Wprowadzenie

Ta lekcja obejmuje:

- Poznanie Microsoft Agent Framework: najważniejsze funkcje i korzyści  
- Poznanie kluczowych koncepcji Microsoft Agent Framework
- Zaawansowane wzorce MAF: przepływy pracy, oprogramowanie pośredniczące i pamięć

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć, jak:

- Tworzyć gotowych do wdrożenia agentów AI za pomocą Microsoft Agent Framework
- Stosować podstawowe funkcje Microsoft Agent Framework w swoich przypadkach użycia agentów
- Korzystać z zaawansowanych wzorców, w tym przepływów pracy, oprogramowania pośredniczącego i obserwowalności

## Przykłady kodu 

Przykłady kodu dla [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) znajdują się w tym repozytorium w plikach `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Poznajemy Microsoft Agent Framework

![Wprowadzenie do platformy](../../../translated_images/pl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) to ujednolicona platforma firmy Microsoft do tworzenia agentów AI. Zapewnia elastyczność pozwalającą obsługiwać szeroki zakres przypadków użycia agentów, spotykanych zarówno w środowiskach produkcyjnych, jak i badawczych, w tym:

- **Orkiestrację sekwencyjną agentów** w scenariuszach wymagających przepływów pracy realizowanych krok po kroku.
- **Orkiestrację współbieżną** w scenariuszach, w których agenci muszą wykonywać zadania jednocześnie.
- **Orkiestrację czatu grupowego** w scenariuszach, w których agenci mogą wspólnie współpracować nad jednym zadaniem.
- **Orkiestrację przekazywania zadań** w scenariuszach, w których agenci przekazują sobie zadanie po ukończeniu podzadań.
- **Orkiestrację magnetyczną** w scenariuszach, w których agent zarządzający tworzy i modyfikuje listę zadań oraz koordynuje pracę podagentów, aby je wykonać.

Aby wdrażać agentów AI w środowisku produkcyjnym, MAF oferuje również funkcje związane z:

- **Obserwowalnością** dzięki wykorzystaniu OpenTelemetry, które umożliwia śledzenie każdej czynności agenta AI, w tym wywołań narzędzi, kroków orkiestracji, przebiegów rozumowania oraz monitorowanie wydajności za pomocą pulpitów nawigacyjnych Microsoft Foundry.
- **Bezpieczeństwem** dzięki natywnemu hostowaniu agentów w Microsoft Foundry, które obejmuje mechanizmy kontroli bezpieczeństwa, takie jak dostęp oparty na rolach, obsługa danych prywatnych i wbudowane zabezpieczenia treści.
- **Trwałością** — wątki agentów i przepływy pracy można wstrzymywać, wznawiać i odzyskiwać po błędach, co umożliwia dłużej działające procesy.
- **Kontrolą** — obsługiwane są przepływy pracy z udziałem człowieka, w których zadania oznacza się jako wymagające zatwierdzenia przez człowieka.

Microsoft Agent Framework stawia również na interoperacyjność dzięki:

- **Niezależności od chmury** — agenci mogą działać w kontenerach, lokalnie oraz w różnych chmurach.
- **Niezależności od dostawcy** — agentów można tworzyć za pomocą wybranego zestawu SDK, w tym Azure OpenAI i OpenAI
- **Integracji otwartych standardów** — agenci mogą korzystać z protokołów, takich jak Agent-to-Agent(A2A) i Model Context Protocol (MCP), aby odnajdywać i wykorzystywać innych agentów oraz narzędzia.
- **Wtyczek i łączników** — można nawiązywać połączenia z usługami danych i pamięci, takimi jak Microsoft Fabric, SharePoint, Pinecone i Qdrant.

Przyjrzyjmy się, jak te funkcje wykorzystuje się w wybranych podstawowych koncepcjach Microsoft Agent Framework.

Uruchom kod Microsoft Agent Framework lokalnie, wdróż go w Microsoft Foundry jako hostowanego agenta albo połącz z agentem promptów Foundry. Użycie agenta promptów oznacza, że Foundry zarządza orkiestracją tego agenta; wdrożenie hostowanego agenta oznacza, że orkiestracją zarządza Twój kod, a Foundry odpowiada za hosting. Zapoznaj się z artykułem [Typy agentów Microsoft — przegląd w lekcji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), aby oddzielić wybór platformy od wyboru środowiska uruchomieniowego i hostingu.

## Kluczowe koncepcje Microsoft Agent Framework

### Agenci

![Agent Framework](../../../translated_images/pl/agent-components.410a06daf87b4fef.webp)

**Tworzenie agentów**

Agenta tworzy się, definiując usługę wnioskowania (dostawcę LLM),
zestaw instrukcji, których agent AI ma przestrzegać, oraz przypisując mu `name`.
Zainstaluj zależności kursu i skonfiguruj projekt Microsoft Foundry
zgodnie z [przewodnikiem konfiguracji kursu](../00-course-setup/README.md) przed uruchomieniem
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

Informacje o samodzielnym punkcie końcowym Azure OpenAI znajdziesz w [przykładzie Azure OpenAI z lekcji 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Jeśli korzystasz również z OpenAI, ustaw w swoim środowisku zmienną `OPENAI_API_KEY`. `OpenAIChatClient`
używa interfejsu API Responses, a `OpenAIChatCompletionClient` używa interfejsu API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

W przypadku punktu końcowego Chat Completions zgodnego z OpenAI podaj jego podstawowy adres URL i model.
Ten przykład z [MiniMax](https://platform.minimaxi.com/) wymaga również `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Informacje o zdalnych agentach korzystających z protokołu A2A znajdziesz w [przykładzie A2A z lekcji 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Uruchamianie agentów**

Użyj `agent.run()`, aby otrzymać kompletną odpowiedź. Aby otrzymywać aktualizacje na bieżąco,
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

Każde uruchomienie agenta może też przyjmować opcje dostosowujące parametry, takie jak `max_tokens` używany przez agenta, `tools`, które agent może wywoływać, a nawet samo `model` używane przez agenta.

Przydaje się to w sytuacjach, gdy do wykonania zadania użytkownika wymagane są określone modele lub narzędzia.

**Narzędzia**

Narzędzia można definiować podczas definiowania agenta:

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

a także podczas jego uruchamiania:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesje agentów**

Użyj `agent.create_session()` i przekazuj tę samą sesję przy każdym uruchomieniu, aby zachować
stan konwersacji między kolejnymi turami. Uruchomienie bez sesji nie współdzieli kontekstu
z późniejszym uruchomieniem.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Możesz następnie serializować sesję, aby zapisać ją do późniejszego użycia:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Oprogramowanie pośredniczące agentów**

Agenci korzystają z narzędzi i LLM-ów, aby wykonywać zadania użytkowników. W niektórych sytuacjach chcemy w tym procesie wykonywać czynności lub je śledzić. Oprogramowanie pośredniczące agentów umożliwia to za pomocą:

*Oprogramowanie pośredniczące funkcji*

To oprogramowanie pośredniczące pozwala wykonać działanie między agentem a wywoływaną przez niego funkcją/narzędziem. Można go użyć na przykład wtedy, gdy chcemy rejestrować wywołania funkcji.

W poniższym kodzie `next` określa, czy należy wywołać kolejne oprogramowanie pośredniczące, czy właściwą funkcję.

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

*Oprogramowanie pośredniczące czatu*

To oprogramowanie pośredniczące pozwala wykonać działanie lub rejestrować je między agentem a żądaniami kierowanymi do LLM.

Zawiera ono ważne informacje, takie jak `messages` wysyłane do usługi AI.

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

**Pamięć agentów**

Jak omówiono w lekcji `Agentic Memory`, pamięć jest ważnym elementem umożliwiającym agentowi działanie w różnych kontekstach. MAF oferuje kilka różnych rodzajów pamięci:

*Pamięć przechowywana w pamięci operacyjnej*

Są to dane pamięci przechowywane w sesjach podczas działania aplikacji.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Trwałe wiadomości*

Ten rodzaj pamięci służy do przechowywania historii konwersacji między różnymi sesjami. Definiuje się go za pomocą `chat_message_store_factory`:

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

*Pamięć dynamiczna*

Ten rodzaj pamięci jest dodawany do kontekstu przed uruchomieniem agentów. Dane pamięci można przechowywać w usługach zewnętrznych, takich jak mem0:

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

**Obserwowalność agentów**

Obserwowalność jest ważna przy tworzeniu niezawodnych i łatwych w utrzymaniu systemów agentowych. MAF integruje się z OpenTelemetry, aby zapewnić śledzenie i pomiary na potrzeby lepszej obserwowalności.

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

### Przepływy pracy

MAF oferuje przepływy pracy składające się z predefiniowanych kroków służących do wykonania zadania, w których agenci AI pełnią rolę komponentów.

Przepływy pracy składają się z różnych komponentów, które zapewniają lepszą kontrolę nad przepływem. Umożliwiają też **orkiestrację wielu agentów** i **tworzenie punktów kontrolnych** w celu zapisywania stanów przepływu pracy.

Podstawowe komponenty przepływu pracy to:

**Wykonawcy**

Wykonawcy odbierają wiadomości wejściowe, wykonują przypisane im zadania, a następnie generują wiadomość wyjściową. W ten sposób przepływ pracy przechodzi do kolejnych etapów realizacji większego zadania. Wykonawcami mogą być agenci AI lub niestandardowa logika.

**Krawędzie**

Krawędzie służą do definiowania przepływu wiadomości w ramach przepływu pracy. Mogą to być:

*Krawędzie bezpośrednie* — proste połączenia jeden do jednego między wykonawcami:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Krawędzie warunkowe* — aktywowane po spełnieniu określonego warunku. Na przykład gdy pokoje w hotelu są niedostępne, wykonawca może zaproponować inne możliwości.

*Krawędzie typu switch-case* — kierują wiadomości do różnych wykonawców na podstawie zdefiniowanych warunków. Na przykład klient biura podróży z priorytetowym dostępem może być obsługiwany w ramach innego przepływu pracy.

*Krawędzie typu fan-out* — wysyłają jedną wiadomość do wielu odbiorców.

*Krawędzie typu fan-in* — zbierają wiele wiadomości od różnych wykonawców i wysyłają je do jednego odbiorcy.

**Zdarzenia**

Aby poprawić obserwowalność przepływów pracy, MAF oferuje wbudowane zdarzenia wykonania, w tym:

- `WorkflowStartedEvent`  — rozpoczyna się wykonywanie przepływu pracy
- `WorkflowOutputEvent` — przepływ pracy generuje dane wyjściowe
- `WorkflowErrorEvent` — w przepływie pracy występuje błąd
- `ExecutorInvokeEvent`  — wykonawca rozpoczyna przetwarzanie
- `ExecutorCompleteEvent`  —  wykonawca kończy przetwarzanie
- `RequestInfoEvent` — wysyłane jest żądanie

## Zaawansowane wzorce MAF

Powyższe sekcje omawiają kluczowe koncepcje Microsoft Agent Framework. Podczas tworzenia bardziej złożonych agentów warto rozważyć następujące zaawansowane wzorce:

- **Łączenie oprogramowania pośredniczącego**: łącz wiele procedur obsługi oprogramowania pośredniczącego (rejestrowanie, uwierzytelnianie, ograniczanie częstotliwości żądań), korzystając z oprogramowania pośredniczącego funkcji i czatu, aby precyzyjniej kontrolować zachowanie agenta.
- **Punkty kontrolne przepływu pracy**: używaj zdarzeń przepływu pracy i serializacji, aby zapisywać i wznawiać długotrwałe procesy agentów.
- **Dynamiczny wybór narzędzi**: połącz mechanizm RAG oparty na opisach narzędzi z rejestracją narzędzi MAF, aby dla każdego zapytania udostępniać tylko odpowiednie narzędzia.
- **Przekazywanie zadań między agentami**: używaj krawędzi przepływu pracy i warunkowego kierowania, aby koordynować przekazywanie zadań między wyspecjalizowanymi agentami.

## Hostowanie agentów LangChain / LangGraph w Microsoft Foundry

Microsoft Agent Framework jest **interoperacyjny na poziomie platform** — nie musisz ograniczać się do agentów napisanych przy użyciu MAF. Jeśli masz już agenta utworzonego za pomocą **LangChain** lub **LangGraph**, możesz uruchomić go jako **hostowanego agenta Microsoft Foundry**, dzięki czemu Foundry będzie zarządzać środowiskiem uruchomieniowym, sesjami, skalowaniem, tożsamością i punktami końcowymi protokołów, a logika agenta pozostanie w LangGraph.

Można to zrobić za pomocą pakietu `langchain_azure_ai.agents.hosting`, który udostępnia skompilowany graf LangGraph za pośrednictwem tych samych protokołów, z których korzystają hostowani agenci Foundry.

**1. Zainstaluj dodatek hostingowy:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatek `hosting` instaluje biblioteki protokołów Foundry: `azure-ai-agentserver-responses` (zgodny z OpenAI punkt końcowy `/responses`) oraz `azure-ai-agentserver-invocations` (ogólny punkt końcowy `/invocations`).

**2. Wybierz protokół hostingu:**

| Protokół | Klasa hosta | Punkt końcowy | Użyj, gdy |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Potrzebujesz czatu zgodnego z OpenAI, przesyłania strumieniowego, historii odpowiedzi i obsługi wątków konwersacji — to zalecana opcja domyślna dla agentów konwersacyjnych. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrzebujesz niestandardowej struktury JSON, punktu końcowego działającego jak webhook lub przetwarzania niekonwersacyjnego. |

Ponieważ **interfejs API Responses jest podstawowym interfejsem API do tworzenia agentów w Foundry**, w przypadku większości agentów zacznij od `ResponsesHostServer`.

**3. Skonfiguruj zmienne środowiskowe** (najpierw `az login`, aby `DefaultAzureCredential` mogło się uwierzytelnić):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Gdy agent będzie później działał jako hostowany agent w Foundry, platforma automatycznie wstrzyknie `FOUNDRY_PROJECT_ENDPOINT`.

**4. Udostępnij agenta LangGraph za pośrednictwem protokołu Responses:**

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

**Najważniejsze działanie:**

- **Konwersacje**: klienci mogą kontynuować konwersację, przekazując `previous_response_id` lub identyfikator `conversation`. Jeśli graf został skompilowany z mechanizmem punktów kontrolnych LangGraph, Foundry zapisuje stan konwersacji w punkcie kontrolnym (w środowisku produkcyjnym używaj trwałego mechanizmu punktów kontrolnych; `MemorySaver` sprawdzi się w testach lokalnych).
- **Udział człowieka w procesie**: jeśli graf korzysta z `interrupt()` LangGraph, `ResponsesHostServer` udostępnia oczekujące przerwanie jako element Responses `function_call` / `mcp_approval_request`, a klienci wznawiają działanie za pomocą odpowiadającego mu `function_call_output` / `mcp_approval_response`.
- **Wdrażanie w Foundry**: ten lokalny przykład `ResponsesHostServer` sam w sobie nie jest szablonem wdrożenia w Foundry. Aby przeprowadzić rzeczywiste wdrożenie, postępuj zgodnie z aktualnym [przewodnikiem szybkiego startu dla hostowanych agentów](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), wybierz w nim ścieżkę LangChain/LangGraph i skorzystaj z utrzymywanego [przykładu hostowanego agenta Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Wdrożenie wymaga roli **Menedżera projektu Foundry** oraz spełnienia dodatkowych wymagań wstępnych projektu; przed aprowizacją zasobów zapoznaj się z szablonem.

Działającą lokalnie wersję tego przykładu znajdziesz w pliku [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pełny przewodnik po hostowaniu w LangGraph, obejmujący protokół Invocations, niestandardowe schematy żądań i rozwiązywanie problemów, znajdziesz w artykule [Hostuj agentów LangGraph jako hostowanych agentów Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Przykłady kodu 

Przykłady kodu dla Microsoft Agent Framework znajdziesz w tym repozytorium w plikach `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Masz więcej pytań o Microsoft Agent Framework?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby poznać innych uczących się, wziąć udział w godzinach konsultacji i uzyskać odpowiedzi na pytania dotyczące agentów AI.
## Poprzednia lekcja

[Pamięć agentów AI](../13-agent-memory/README.md)

## Następna lekcja

[Tworzenie agentów do obsługi komputera (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->