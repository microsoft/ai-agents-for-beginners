# Poznaj Microsoft Agent Framework

![Agent Framework](../../../translated_images/pl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Wprowadzenie

W tej lekcji omówimy:

- Microsoft Agent Framework: kluczowe funkcje i korzyści  
- Kluczowe pojęcia Microsoft Agent Framework
- Zaawansowane wzorce MAF: przepływy pracy, oprogramowanie pośredniczące i pamięć

## Cele nauki

Po ukończeniu tej lekcji dowiesz się, jak:

- Tworzyć gotowych do wdrożenia agentów AI za pomocą Microsoft Agent Framework
- Stosować podstawowe funkcje Microsoft Agent Framework w swoich zastosowaniach agentowych
- Korzystać z zaawansowanych wzorców, takich jak przepływy pracy, oprogramowanie pośredniczące i obserwowalność

## Przykłady kodu 

Przykłady kodu dla [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) znajdują się w tym repozytorium w plikach `xx-python-agent-framework` oraz `xx-dotnet-agent-framework` .

## Microsoft Agent Framework — omówienie

![Wprowadzenie do Agent Framework](../../../translated_images/pl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) to ujednolicony framework firmy Microsoft do tworzenia agentów AI. Zapewnia elastyczność niezbędną do obsługi szerokiego wachlarza zastosowań agentowych spotykanych zarówno w środowiskach produkcyjnych, jak i badawczych, w tym:

- **Sekwencyjna orkiestracja agentów** w scenariuszach wymagających przepływów pracy realizowanych krok po kroku.
- **Orkiestracja współbieżna** w scenariuszach, w których agenci muszą wykonywać zadania równocześnie.
- **Orkiestracja czatu grupowego** w scenariuszach, w których agenci mogą współpracować nad jednym zadaniem.
- **Orkiestracja przekazywania zadań** w scenariuszach, w których agenci przekazują sobie zadanie po ukończeniu podzadań.
- **Orkiestracja magnetyczna** w scenariuszach, w których agent zarządzający tworzy i modyfikuje listę zadań oraz koordynuje pracę agentów podrzędnych, aby je wykonać.

Aby umożliwić wdrażanie agentów AI w środowisku produkcyjnym, MAF zawiera również funkcje zapewniające:

- **Obserwowalność** dzięki zastosowaniu OpenTelemetry, które umożliwia monitorowanie każdego działania agenta AI, w tym wywołań narzędzi, etapów orkiestracji, przebiegu wnioskowania oraz wydajności za pomocą pulpitów Microsoft Foundry.
- **Bezpieczeństwo** dzięki natywnemu hostowaniu agentów w Microsoft Foundry, które oferuje mechanizmy kontroli bezpieczeństwa, takie jak dostęp oparty na rolach, obsługa danych prywatnych i wbudowana ochrona treści.
- **Trwałość** ponieważ wątki agentów i przepływy pracy można wstrzymywać, wznawiać i odzyskiwać po błędach, co umożliwia realizowanie długotrwałych procesów.
- **Kontrola** ponieważ obsługiwane są przepływy pracy z udziałem człowieka, w których zadania mogą wymagać ludzkiego zatwierdzenia.

Microsoft Agent Framework kładzie również nacisk na interoperacyjność poprzez:

- **Niezależność od chmury** - Agenci mogą działać w kontenerach, lokalnie i w różnych chmurach.
- **Niezależność od dostawcy** - Agentów można tworzyć za pomocą preferowanego zestawu SDK, w tym Azure OpenAI i OpenAI
- **Integrację otwartych standardów** - Agenci mogą korzystać z protokołów takich jak Agent-to-Agent(A2A) i Model Context Protocol (MCP) aby odkrywać i wykorzystywać inne agenty oraz narzędzia.
- **Wtyczki i łączniki** - Można nawiązywać połączenia z usługami danych i pamięci, takimi jak Microsoft Fabric, SharePoint, Pinecone i Qdrant.

Przyjrzyjmy się, jak te funkcje są wykorzystywane w kluczowych pojęciach Microsoft Agent Framework.

Uruchamiaj kod Microsoft Agent Framework lokalnie, wdrażaj go w Microsoft Foundry jako hostowanego agenta lub łącz go z agentem promptowym Foundry. W przypadku agenta promptowego Foundry odpowiada za jego orkiestrację; wdrożenie hostowanego agenta oznacza, że orkiestracją zarządza Twój kod, a Foundry obsługuje hosting. Zobacz [Przegląd typów agentów Microsoft w lekcji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) aby oddzielić wybór frameworka od decyzji dotyczących środowiska uruchomieniowego i hostingu.

## Kluczowe pojęcia Microsoft Agent Framework

### Agenci

![Agent Framework](../../../translated_images/pl/agent-components.410a06daf87b4fef.webp)

**Tworzenie agentów**

Agenta tworzy się przez zdefiniowanie usługi wnioskowania (dostawcy LLM), zestawu instrukcji dla agenta AI oraz przypisanego
zbioru instrukcji, których ma przestrzegać agent AI, oraz przypisanego `name`.
Zainstaluj zależności kursu i skonfiguruj projekt Microsoft Foundry
korzystając z [przewodnika konfiguracji kursu](../00-course-setup/README.md) przed uruchomieniem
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

Agent Framework zawiera również dwóch klientów OpenAI. Różnią się tym, które
API wywołują:

• **`OpenAIChatClient`**: Używa interfejsu Responses API — nowszego API wykorzystywanego w tym kursie do obsługi agentów i narzędzi.

• **`OpenAIChatCompletionClient`**: Używa interfejsu Chat Completions API — starszego API typu „wyślij wiadomości, odbierz odpowiedź”, z którego wciąż korzysta wiele istniejących aplikacji.

W tym kursie oba klienty łączą się z wdrożeniem modelu w Microsoft Foundry. Przekaż im
wartości `azure_endpoint` oraz `credential`, korzystając z `AZURE_OPENAI_ENDPOINT` i
`AZURE_OPENAI_DEPLOYMENT` wartości podanych w [przewodniku konfiguracji kursu](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Jeśli nie masz pewności, który wybrać, wybierz `OpenAIChatClient`. Wartość `model` to
nazwa wdrożenia w Foundry, więc obowiązuje ją harmonogram wycofywania modeli
[Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
, a nie OpenAI.

W przypadku zgodnego z OpenAI punktu końcowego Chat Completions podaj jego podstawowy adres URL i model.
Ten [MiniMax](https://platform.minimaxi.com/) przykład wymaga również `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Informacje o zdalnych agentach korzystających z protokołu A2A znajdziesz w [przykładzie A2A z lekcji 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Uruchamianie agentów**

Użyj `agent.run()` aby uzyskać pełną odpowiedź. Aby otrzymywać aktualizacje w miarę ich pojawiania się,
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

Każde uruchomienie agenta może też mieć opcje dostosowujące parametry, takie jak `max_tokens` używany przez agenta, `tools` którego agent może wywoływać, a nawet `model` sam agent.

Jest to przydatne, gdy do wykonania zadania użytkownika wymagane są określone modele lub narzędzia.

**Narzędzia**

Narzędzia można definiować podczas tworzenia agenta:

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

Użyj `agent.create_session()` i przekazuj tę samą sesję do każdego uruchomienia, aby zachować
stan konwersacji między kolejnymi turami. Uruchomienie bez sesji nie współdzieli kontekstu
z kolejnym uruchomieniem.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Sesję można następnie zserializować, aby zachować ją do późniejszego wykorzystania:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Oprogramowanie pośredniczące agentów**

Agenci korzystają z narzędzi i LLM-ów, aby realizować zadania użytkowników. W niektórych scenariuszach chcemy wykonywać działania lub śledzić przebieg interakcji pomiędzy nimi. Oprogramowanie pośredniczące agentów umożliwia to za pomocą:

*Oprogramowania pośredniczącego funkcji*

To oprogramowanie pośredniczące umożliwia wykonanie działania pomiędzy agentem a wywoływanym przez niego narzędziem/funkcji. Można go użyć na przykład do rejestrowania wywołań funkcji.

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

*Oprogramowania pośredniczącego czatu*

To oprogramowanie pośredniczące umożliwia wykonanie działania lub rejestrowanie interakcji pomiędzy agentem a żądaniami kierowanymi do LLM-a.

Zawiera ważne informacje, takie jak `messages` przekazywane do usługi AI.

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

**Pamięć agenta**

W lekcji [Pamięć agenta](../13-agent-memory/README.md)dowiedziałeś się, dlaczego pamięć jest ważna:
pozwala agentowi pamiętać, co mu przekazano, więc nie trzeba się powtarzać.
Microsoft Agent Framework udostępnia trzy elementy składowe pamięci, z których każdy
bazuje na poprzednim. Nie musisz od razu używać wszystkich trzech. Zacznij od sesji i
dodaj pozostałe elementy, gdy agent będzie ich potrzebować.

*Pamięć krótkotrwała z sesjami*

Sesja **sesja** przechowuje historię jednej rozmowy. Można ją traktować jak notatnik, który agent
prowadzi podczas rozmowy. Sesje zostały omówione powyżej, w sekcji Sesje agentów:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Nie trzeba niczego dodatkowo konfigurować. Agent Framework przechowuje wiadomości w sesji
za pomocą wbudowanego **dostawcy historii** (czyli komponentu, który wczytuje i zapisuje wiadomości,)
o nazwie `InMemoryHistoryProvider`. Ten notatnik istnieje tylko tak długo, jak działa program.

*Zapisywanie rozmowy do późniejszego wykorzystania*

Aby kontynuować rozmowę po ponownym uruchomieniu aplikacji, zapisz sesję, a następnie ponownie ją wczytaj.
`to_dict()` zamienia sesję, wraz z jej historią, na zwykłe dane, które można zapisać w formacie JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

Agent może odpowiedzieć „Lizbona”, ponieważ przywrócona sesja nadal zawiera wcześniejsze
wiadomości. W prawdziwej aplikacji zwykle przechowywano by w bazie danych osobną zapisaną sesję dla każdego użytkownika,
a nie w pliku lokalnym.

*Pamięć długotrwała za pomocą dostawców kontekstu*

Czasami agent powinien pamiętać informacje między *różnymi* rozmowami, na przykład
ulubione miejsce podróżnego. Obsługuje to **dostawca kontekstu** . To niewielka klasa z
dwoma punktami zaczepienia wywoływanymi przez Agent Framework przy każdym uruchomieniu:

• **`before_run`**: Działa przed wywołaniem modelu. Służy do dodawania informacji, które agent powinien zapamiętać, na przykład „Ten podróżny woli miejsce przy oknie”.

• **`after_run`**: Działa po odpowiedzi modelu. Służy do wykrywania nowych informacji, które warto zachować.

Oto prosty dostawca zapamiętujący jeden rodzaj preferencji:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Aby go użyć, przekaż dostawcę do `as_agent()` z tym samym `client` utworzonym na
początku tej lekcji:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

Drugie uruchomienie rozpoczyna nową sesję, więc agent nie widzi pierwszej rozmowy. Mimo to
agent nadal proponuje miejsce przy oknie, ponieważ `before_run` dodał zapisaną preferencję
do swoich instrukcji. Sesje działają jak wcześniej: Agent Framework automatycznie dodaje
wbudowanego dostawcę historii, chyba że podasz własnego.

W tym przykładzie preferencje są przechowywane w pamięci dla wszystkich użytkowników, co wystarcza do nauki.
W prawdziwej aplikacji zapisywano by je w bazie danych osobno dla każdego użytkownika. Gotowe usługi pamięci można podłączać
w ten sam sposób. Na przykład opcjonalny pakiet `agent-framework-mem0` pakiet (w wersji przedpremierowej
w chwili pisania tego tekstu) udostępnia `Mem0ContextProvider`, który przechowuje wspomnienia w
[Mem0](../13-agent-memory/README.md#mem0).

**Obserwowalność agentów**

Obserwowalność jest ważna przy tworzeniu niezawodnych i łatwych w utrzymaniu systemów agentowych. MAF integruje się z OpenTelemetry, zapewniając śledzenie i metryki, które poprawiają obserwowalność.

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

MAF udostępnia przepływy pracy składające się ze zdefiniowanych wcześniej kroków realizujących zadanie, w których jednym z komponentów może być agent AI.

Przepływy pracy składają się z różnych komponentów zapewniających lepszą kontrolę przepływu. Umożliwiają również **orkiestrację wielu agentów** oraz **tworzenie punktów kontrolnych** w celu zapisywania stanu przepływu pracy.

Podstawowe komponenty przepływu pracy to:

**Wykonawcy**

Wykonawcy odbierają komunikaty wejściowe, wykonują przypisane zadania, a następnie tworzą komunikat wyjściowy. Dzięki temu przepływ pracy posuwa się naprzód, realizując większe zadanie. Wykonawcami mogą być agenci AI lub niestandardowa logika.

**Krawędzie**

Krawędzie służą do definiowania przepływu komunikatów w przepływie pracy. Mogą to być:

*Krawędzie bezpośrednie* - Proste połączenia jeden do jednego między wykonawcami:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Krawędzie warunkowe* - Aktywowane po spełnieniu określonego warunku. Na przykład, gdy pokoje hotelowe są niedostępne, wykonawca może zaproponować inne możliwości.

*Krawędzie typu switch-case* - Kierują komunikaty do różnych wykonawców na podstawie zdefiniowanych warunków. Na przykład klient biura podróży z priorytetowym dostępem może być obsługiwany w ramach innego przepływu pracy.

*Krawędzie rozgałęziające* - Wysyłają jeden komunikat do wielu odbiorców.

*Krawędzie scalające* - Zbierają wiele komunikatów od różnych wykonawców i wysyłają je do jednego odbiorcy.

**Zdarzenia**

Aby zapewnić lepszą obserwowalność przepływów pracy, MAF udostępnia wbudowane zdarzenia związane z ich wykonywaniem, w tym:

- `WorkflowStartedEvent`  - Rozpoczyna się wykonywanie przepływu pracy
- `WorkflowOutputEvent` - Przepływ pracy generuje wynik
- `WorkflowErrorEvent` - Występuje błąd przepływu pracy
- `ExecutorInvokeEvent`  - Wykonawca rozpoczyna przetwarzanie
- `ExecutorCompleteEvent`  - Wykonawca kończy przetwarzanie
- `RequestInfoEvent` - Wysyłane jest żądanie

## Zaawansowane wzorce MAF

Powyższe sekcje omawiają kluczowe pojęcia Microsoft Agent Framework. Podczas tworzenia bardziej złożonych agentów warto rozważyć następujące zaawansowane wzorce:

- **Kompozycja oprogramowania pośredniczącego**: Łączenie wielu programów obsługi oprogramowania pośredniczącego (rejestrowania, uwierzytelniania i ograniczania liczby żądań) z użyciem oprogramowania pośredniczącego funkcji i czatu zapewnia precyzyjną kontrolę nad zachowaniem agenta.
- **Tworzenie punktów kontrolnych przepływu pracy**: Używaj zdarzeń przepływu pracy i serializacji, aby zapisywać i wznawiać długotrwałe procesy agentów.
- **Dynamiczny wybór narzędzi**: Połącz RAG oparty na opisach narzędzi z rejestracją narzędzi MAF, aby dla każdego zapytania udostępniać tylko odpowiednie narzędzia.
- **Przekazywanie zadań między agentami**: Używaj krawędzi przepływu pracy i routingu warunkowego do orkiestracji przekazywania zadań między wyspecjalizowanymi agentami.

## Hostowanie agentów LangChain / i LangGraph w Microsoft Foundry

Microsoft Agent Framework jest **interoperacyjny między frameworkami** — nie jesteś ograniczony do agentów napisanych przy użyciu MAF. Jeśli masz już agenta zbudowanego za pomocą **LangChain** lub **LangGraph**, możesz uruchomić go jako **agenta hostowanego w Microsoft Foundry** dzięki czemu Foundry zarządza środowiskiem uruchomieniowym, sesjami, skalowaniem, tożsamością i punktami końcowymi protokołów, a logika agenta pozostaje w LangGraph.

Odbywa się to za pomocą `langchain_azure_ai.agents.hosting` pakietu, który udostępnia skompilowany graf LangGraph za pośrednictwem tych samych protokołów, z których korzystają agenci hostowani w Foundry.

**1. Zainstaluj dodatek do hostingu:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatek `hosting` instaluje biblioteki protokołów Foundry: `azure-ai-agentserver-responses` (zgodny z OpenAI punkt końcowy `/responses` punkt końcowy) oraz `azure-ai-agentserver-invocations` (ogólny punkt `/invocations` punkt końcowy).

**2. Wybierz protokół hostingu:**

| Protokół | Klasa hosta | Punkt końcowy | Zastosowanie |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Potrzebujesz zgodnego z OpenAI czatu, przesyłania strumieniowego, historii odpowiedzi i obsługi wątków konwersacji — to zalecana opcja domyślna dla agentów konwersacyjnych. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrzebujesz niestandardowego formatu JSON, punktu końcowego w stylu webhooka lub przetwarzania niekonwersacyjnego. |

Ponieważ **Responses API jest podstawowym interfejsem API do tworzenia agentów w Foundry**, zacznij od `ResponsesHostServer` w przypadku większości agentów.

**3. Skonfiguruj zmienne środowiskowe** (`az login` najpierw, aby `DefaultAzureCredential` umożliwić uwierzytelnianie):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Gdy agent będzie później działać jako agent hostowany w Foundry, platforma automatycznie wstrzyknie `FOUNDRY_PROJECT_ENDPOINT` automatycznie.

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

**Najważniejsze zasady działania:**

- **Konwersacje**: Klienci kontynuują konwersację, przekazując `previous_response_id` lub identyfikator `conversation` ID. Jeśli graf został skompilowany z użyciem mechanizmu punktów kontrolnych LangGraph, Foundry wiąże stan konwersacji z punktem kontrolnym (w środowisku produkcyjnym użyj trwałego mechanizmu punktów kontrolnych; `MemorySaver` wystarczy do lokalnych testów).
- **Udział człowieka w pętli**: Jeśli graf korzysta z `interrupt()`, `ResponsesHostServer` udostępnia oczekujące przerwanie jako element Responses `function_call` / `mcp_approval_request` element, a klienci wznawiają działanie, przekazując pasujący `function_call_output` / `mcp_approval_response`.
- **Wdrażanie w Foundry**: Ten lokalny `ResponsesHostServer` przykład sam w sobie nie jest szablonem wdrożeniowym Foundry. Aby przeprowadzić rzeczywiste wdrożenie, skorzystaj z aktualnego [przewodnika szybkiego startu dotyczącego agentów hostowanych](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), wybierz ścieżkę LangChain/LangGraph [przykład agenta hostowanego w Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Wdrożenie wymaga roli **Foundry Project Manager** oraz spełnienia dodatkowych wymagań wstępnych dotyczących projektu; przed utworzeniem zasobów zapoznaj się z szablonem.

Wersja tego przykładu, którą można uruchomić lokalnie, znajduje się w [przykładach kodu/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pełny przewodnik po hostowaniu LangGraph, obejmujący protokół Invocations, niestandardowe schematy żądań i rozwiązywanie problemów, znajdziesz w artykule [Hostowanie agentów LangGraph jako agentów hostowanych w Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Przykłady kodu 

Przykłady kodu dotyczące Microsoft Agent Framework znajdziesz w tym repozytorium w katalogu `xx-python-agent-framework` oraz w `xx-dotnet-agent-framework` plikach.

## Masz więcej pytań dotyczących Microsoft Agent Framework?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) aby spotkać innych uczących się, wziąć udział w dyżurach konsultacyjnych i uzyskać odpowiedzi na pytania dotyczące agentów AI.
## Poprzednia lekcja

[Pamięć agentów AI](../13-agent-memory/README.md)

## Następna lekcja

[Tworzenie agentów obsługujących komputer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->