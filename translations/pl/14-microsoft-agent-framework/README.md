# Poznajemy Microsoft Agent Framework

![Agent Framework](../../../translated_images/pl/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Wprowadzenie

W tej lekcji omówimy:

- Poznanie Microsoft Agent Framework: kluczowe funkcje i wartość  
- Poznanie kluczowych pojęć Microsoft Agent Framework
- Zaawansowane wzorce MAF: przepływy pracy, oprogramowanie pośredniczące i pamięć

## Cele nauki

Po ukończeniu tej lekcji dowiesz się, jak:

- Tworzyć gotowych do wdrożenia produkcyjnego agentów AI za pomocą Microsoft Agent Framework
- Stosować podstawowe funkcje Microsoft Agent Framework w swoich zastosowaniach agentowych
- Korzystać z zaawansowanych wzorców, w tym przepływów pracy, oprogramowania pośredniczącego i obserwowalności

## Przykłady kodu 

Przykłady kodu dla [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) można znaleźć w tym repozytorium w plikach `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Poznajemy Microsoft Agent Framework

![Framework Intro](../../../translated_images/pl/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) to ujednolicony framework firmy Microsoft do tworzenia agentów AI. Oferuje elastyczność pozwalającą obsługiwać szeroki zakres zastosowań agentowych spotykanych zarówno w środowiskach produkcyjnych, jak i badawczych, w tym:

- **Sekwencyjna orkiestracja agentów** w scenariuszach wymagających przepływów pracy realizowanych krok po kroku.
- **Równoległa orkiestracja** w scenariuszach, w których agenci muszą wykonywać zadania jednocześnie.
- **Orkiestracja czatu grupowego** w scenariuszach, w których agenci mogą wspólnie pracować nad jednym zadaniem.
- **Orkiestracja przekazywania zadań** w scenariuszach, w których agenci przekazują sobie zadanie po ukończeniu podzadań.
- **Orkiestracja magnetyczna** w scenariuszach, w których agent zarządzający tworzy i modyfikuje listę zadań oraz koordynuje pracę podagentów, aby je ukończyć.

Aby umożliwić wdrażanie agentów AI w środowisku produkcyjnym, MAF zawiera również funkcje zapewniające:

- **Obserwowalność** dzięki wykorzystaniu OpenTelemetry, które umożliwia monitorowanie każdej czynności agenta AI, w tym wywołań narzędzi, kroków orkiestracji, przebiegu rozumowania i wydajności za pomocą pulpitów nawigacyjnych Microsoft Foundry.
- **Bezpieczeństwo** dzięki natywnemu hostowaniu agentów w Microsoft Foundry, które obejmuje mechanizmy kontroli bezpieczeństwa, takie jak dostęp oparty na rolach, obsługa danych prywatnych i wbudowana ochrona treści.
- **Trwałość**, ponieważ wątki agentów i przepływy pracy można wstrzymywać, wznawiać i odzyskiwać po błędach, co umożliwia uruchamianie długotrwałych procesów.
- **Kontrolę**, ponieważ obsługiwane są przepływy pracy z udziałem człowieka, w których zadania są oznaczane jako wymagające ludzkiej akceptacji.

Microsoft Agent Framework stawia również na współdziałanie poprzez:

- **Niezależność od chmury** — agenci mogą działać w kontenerach, lokalnie i w wielu różnych chmurach.
- **Niezależność od dostawcy** — agentów można tworzyć przy użyciu preferowanego zestawu SDK, w tym Azure OpenAI i OpenAI
- **Integrację otwartych standardów** — agenci mogą korzystać z protokołów, takich jak Agent-to-Agent(A2A) i Model Context Protocol (MCP), aby odkrywać i wykorzystywać innych agentów oraz narzędzia.
- **Wtyczki i łączniki** — można nawiązywać połączenia z usługami danych i pamięci, takimi jak Microsoft Fabric, SharePoint, Pinecone i Qdrant.

Przyjrzyjmy się, jak te funkcje są stosowane w niektórych podstawowych koncepcjach Microsoft Agent Framework.

Uruchamiaj kod Microsoft Agent Framework lokalnie, wdrażaj go w Microsoft Foundry jako hostowanego agenta lub łącz go z agentem promptów Foundry. W przypadku agenta promptów Foundry zarządza orkiestracją tego agenta; wdrożenie hostowanego agenta oznacza, że orkiestracją zarządza Twój kod, a Foundry odpowiada za hosting. Zapoznaj się z [omówieniem typów agentów Microsoft w lekcji 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), aby odróżnić wybór frameworka od wyboru środowiska uruchomieniowego i hostingu.

## Kluczowe pojęcia Microsoft Agent Framework

### Agenci

![Agent Framework](../../../translated_images/pl/agent-components.410a06daf87b4fef.webp)

**Tworzenie agentów**

Tworzenie agenta polega na zdefiniowaniu usługi wnioskowania (dostawcy LLM),
zestawu instrukcji, których ma przestrzegać agent AI, oraz przypisanego `name`.
Przed uruchomieniem tych przykładów zainstaluj zależności kursu i skonfiguruj projekt Microsoft Foundry
zgodnie z [instrukcją konfiguracji kursu](../00-course-setup/README.md).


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

W przypadku samodzielnego punktu końcowego Azure OpenAI zobacz [przykład Azure OpenAI z lekcji 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework zawiera również dwa klienty OpenAI. Różnią się tym, które
API wywołują:

• **`OpenAIChatClient`**: korzysta z Responses API, nowszego interfejsu API używanego w tym kursie do obsługi agentów i narzędzi.

• **`OpenAIChatCompletionClient`**: korzysta z Chat Completions API, starszego interfejsu API typu „wyślij wiadomości, otrzymaj wiadomość”, nadal używanego przez wiele istniejących aplikacji.

W tym kursie oba klienty łączą się z wdrożeniem modelu w Microsoft Foundry. Przekazujesz im
`azure_endpoint` i `credential`, korzystając z wartości `AZURE_OPENAI_ENDPOINT` i
`AZURE_OPENAI_DEPLOYMENT` z [instrukcji konfiguracji kursu](../00-course-setup/README.md):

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

Jeśli nie wiesz, który wybrać, wybierz `OpenAIChatClient`. Wartość `model` to
nazwa wdrożenia w Foundry, dlatego podlega ona
[harmonogramowi wycofywania modeli Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule),
a nie harmonogramowi OpenAI.

W przypadku punktu końcowego Chat Completions zgodnego z OpenAI podaj jego podstawowy adres URL i model.
Ten przykład [MiniMax](https://platform.minimaxi.com/) wymaga również `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Informacje o zdalnych agentach korzystających z protokołu A2A znajdziesz w [przykładzie A2A z lekcji 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Uruchamianie agentów**

Użyj `agent.run()`, aby otrzymać pełną odpowiedź. Aby otrzymywać aktualizacje
w miarę ich pojawiania się, iteruj po `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Każde uruchomienie agenta może również mieć opcje dostosowywania parametrów, takich jak `max_tokens` używany przez agenta, `tools`, które agent może wywoływać, a nawet samo `model` używane przez agenta.

Jest to przydatne w sytuacjach, gdy do wykonania zadania użytkownika wymagane są określone modele lub narzędzia.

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

a także podczas uruchamiania agenta:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesje agentów**

Użyj `agent.create_session()` i przekazuj tę samą sesję do każdego uruchomienia, aby zachować
stan konwersacji między kolejnymi turami. Uruchomienie bez sesji nie udostępnia kontekstu
późniejszemu uruchomieniu.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Możesz następnie serializować sesję, aby zapisać ją do późniejszego wykorzystania:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Oprogramowanie pośredniczące agenta**

Agenci korzystają z narzędzi i LLM-ów, aby wykonywać zadania użytkowników. W niektórych scenariuszach chcemy wykonywać działania lub śledzić przebieg tych interakcji. Oprogramowanie pośredniczące agenta umożliwia to za pomocą:

*Oprogramowanie pośredniczące funkcji*

To oprogramowanie pośredniczące pozwala nam wykonać działanie między agentem a funkcją/narzędziem, które ma zostać wywołane. Może się przydać na przykład wtedy, gdy chcemy rejestrować wywołania funkcji.

W poniższym kodzie `next` określa, czy należy wywołać kolejne oprogramowanie pośredniczące, czy właściwą funkcję.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Oprogramowanie pośredniczące czatu*

To oprogramowanie pośredniczące pozwala nam wykonywać działania lub rejestrować je między agentem a żądaniami kierowanymi do LLM.

Zawiera ono ważne informacje, takie jak `messages` wysyłane do usługi AI.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Pamięć agenta**

W [lekcji poświęconej pamięci agentów](../13-agent-memory/README.md) dowiesz się, dlaczego pamięć jest ważna:
pozwala agentowi pamiętać, co mu powiedziano, dzięki czemu nie trzeba się powtarzać.
Microsoft Agent Framework udostępnia trzy podstawowe elementy pamięci, z których każdy
opiera się na poprzednim. Nie musisz używać wszystkich trzech naraz. Zacznij od sesji i
dodaj pozostałe elementy, gdy agent będzie ich potrzebować.

*Pamięć krótkotrwała z użyciem sesji*

**Sesja** przechowuje historię jednej konwersacji. Możesz myśleć o niej jak o notatniku,
w którym agent zapisuje informacje podczas rozmowy. Sesje zostały omówione w sekcji Sesje agentów powyżej:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Nie trzeba niczego dodatkowo konfigurować. Agent Framework przechowuje wiadomości w sesji
za Ciebie, korzystając z wbudowanego **dostawcy historii** (komponentu, który wczytuje i zapisuje wiadomości)
o nazwie `InMemoryHistoryProvider`. Ten notatnik jest dostępny tylko podczas działania programu.

*Zapisywanie konwersacji na później*

Aby kontynuować konwersację po ponownym uruchomieniu aplikacji, zapisz sesję i wczytaj ją ponownie.
`to_dict()` zamienia sesję wraz z jej historią na zwykłe dane, które można przechowywać w formacie JSON:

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
wiadomości. W prawdziwej aplikacji zazwyczaj przechowuje się osobną zapisaną sesję dla każdego użytkownika w bazie danych,
a nie w pliku lokalnym.

*Pamięć długotrwała z użyciem dostawców kontekstu*

Czasami agent powinien pamiętać informacje między *różnymi* konwersacjami, na przykład
ulubione miejsce podróżnego. Obsługuje to **dostawca kontekstu**. To niewielka klasa z
dwoma punktami zaczepienia, które Agent Framework wywołuje przy każdym uruchomieniu:

• **`before_run`**: uruchamiany przed wywołaniem modelu. Użyj go, aby dodać informacje, które agent powinien zapamiętać, na przykład „Ten podróżny woli miejsce przy oknie”.

• **`after_run`**: uruchamiany po odpowiedzi modelu. Użyj go, aby wykrywać nowe informacje warte zapamiętania.

Oto niewielki dostawca, który zapamiętuje jeden rodzaj preferencji:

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

Aby go użyć, przekaż dostawcę do `as_agent()` wraz z tym samym `client`, które utworzono na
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

Drugie uruchomienie rozpoczyna nową sesję, więc agent nie widzi pierwszej konwersacji. Mimo to
nadal sugeruje miejsce przy oknie, ponieważ `before_run` dodał zapisaną preferencję
do instrukcji agenta. Sesje działają też tak jak wcześniej: Agent Framework automatycznie dodaje
wbudowanego dostawcę historii, chyba że podasz własnego.

W tym przykładzie preferencje są przechowywane w pamięci dla wszystkich użytkowników, co jest wystarczające do nauki.
W prawdziwej aplikacji zapisywano by je osobno dla każdego użytkownika w bazie danych. Gotowe usługi pamięci można
podłączać w ten sam sposób. Na przykład opcjonalny pakiet `agent-framework-mem0` (w wersji przedpremierowej
w chwili pisania tego tekstu) udostępnia `Mem0ContextProvider`, który przechowuje wspomnienia w
[Mem0](../13-agent-memory/README.md#mem0).

**Obserwowalność agentów**

Obserwowalność jest ważna przy tworzeniu niezawodnych i łatwych w utrzymaniu systemów agentowych. MAF integruje się z OpenTelemetry, aby zapewnić śledzenie i metryki zwiększające obserwowalność.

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

MAF oferuje przepływy pracy składające się ze zdefiniowanych wcześniej kroków realizacji zadania, w których agenci AI mogą pełnić rolę komponentów.

Przepływy pracy składają się z różnych komponentów umożliwiających lepszą kontrolę przepływu. Umożliwiają również **orkiestrację wielu agentów** i **tworzenie punktów kontrolnych** do zapisywania stanu przepływu pracy.

Podstawowe komponenty przepływu pracy to:

**Moduły wykonawcze**

Moduły wykonawcze odbierają wiadomości wejściowe, wykonują przypisane im zadania, a następnie generują wiadomość wyjściową. W ten sposób przepływ pracy postępuje w kierunku realizacji większego zadania. Modułami wykonawczymi mogą być agenci AI lub niestandardowa logika.

**Krawędzie**

Krawędzie służą do definiowania przepływu wiadomości w ramach przepływu pracy. Mogą to być:

*Krawędzie bezpośrednie* — proste połączenia jeden do jednego między modułami wykonawczymi:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Krawędzie warunkowe* — aktywowane po spełnieniu określonego warunku. Na przykład, gdy pokoje hotelowe są niedostępne, moduł wykonawczy może zasugerować inne opcje.

*Krawędzie typu switch-case* — kierują wiadomości do różnych modułów wykonawczych na podstawie zdefiniowanych warunków. Na przykład, jeśli podróżny ma dostęp priorytetowy, jego zadania będą obsługiwane przez inny przepływ pracy.

*Krawędzie rozgałęziające* — wysyłają jedną wiadomość do wielu odbiorców.

*Krawędzie scalające* — zbierają wiele wiadomości od różnych modułów wykonawczych i wysyłają je do jednego odbiorcy.

**Zdarzenia**

Sprawdź `event.type` w każdym `WorkflowEvent`, aby zobaczyć, co się wydarzyło:

- `started` — rozpoczyna się wykonywanie przepływu pracy
- `output` — przepływ pracy generuje dane wyjściowe w `event.data`
- `failed` — przepływ pracy kończy się błędem
- `executor_invoked` — moduł wykonawczy rozpoczyna przetwarzanie
- `executor_completed` — moduł wykonawczy kończy przetwarzanie
- `request_info` — moduł wykonawczy żąda danych wejściowych. Użyj `event.request_id`, aby wysłać odpowiedź.

## Zaawansowane wzorce MAF

Powyższe sekcje omawiają kluczowe pojęcia Microsoft Agent Framework. Podczas tworzenia bardziej złożonych agentów warto rozważyć następujące zaawansowane wzorce:

- **Komponowanie oprogramowania pośredniczącego**: łącz wiele procedur obsługi oprogramowania pośredniczącego (rejestrowanie, uwierzytelnianie, ograniczanie liczby żądań) za pomocą oprogramowania pośredniczącego funkcji i czatu, aby precyzyjnie kontrolować zachowanie agenta.
- **Tworzenie punktów kontrolnych przepływu pracy**: używaj zdarzeń przepływu pracy i serializacji, aby zapisywać i wznawiać długotrwałe procesy agentów.
- **Dynamiczny wybór narzędzi**: połącz RAG oparty na opisach narzędzi z rejestracją narzędzi MAF, aby przedstawiać tylko narzędzia odpowiednie dla danego zapytania.
- **Przekazywanie zadań między agentami**: używaj krawędzi przepływu pracy i routingu warunkowego, aby koordynować przekazywanie zadań między wyspecjalizowanymi agentami.

## Hostowanie agentów LangChain / LangGraph w Microsoft Foundry

Microsoft Agent Framework jest **interoperacyjny między frameworkami** — nie ogranicza Cię do agentów napisanych w MAF. Jeśli masz już agenta utworzonego za pomocą **LangChain** lub **LangGraph**, możesz uruchomić go jako **agenta hostowanego w Microsoft Foundry**, aby Foundry zarządzało środowiskiem uruchomieniowym, sesjami, skalowaniem, tożsamością i punktami końcowymi protokołów, podczas gdy logika Twojego agenta pozostanie w LangGraph.

Odbywa się to za pomocą pakietu `langchain_azure_ai.agents.hosting`, który udostępnia skompilowany graf LangGraph za pośrednictwem tych samych protokołów, których używają agenci hostowani w Foundry.

**1. Zainstaluj dodatek do hostowania:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Dodatek `hosting` instaluje biblioteki protokołów Foundry: `azure-ai-agentserver-responses` (zgodny z OpenAI punkt końcowy `/responses`) oraz `azure-ai-agentserver-invocations` (ogólny punkt końcowy `/invocations`).

**2. Wybierz protokół hostowania:**

| Protokół | Klasa hosta | Punkt końcowy | Użyj, gdy |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Potrzebujesz zgodnego z OpenAI czatu, przesyłania strumieniowego, historii odpowiedzi i obsługi wątków konwersacji — to zalecane ustawienie domyślne dla agentów konwersacyjnych. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Potrzebujesz niestandardowej struktury JSON, punktu końcowego w stylu webhooka lub przetwarzania niekonwersacyjnego. |

Ponieważ **Responses API jest podstawowym interfejsem API do tworzenia agentów w Foundry**, w przypadku większości agentów zacznij od `ResponsesHostServer`.

**3. Skonfiguruj zmienne środowiskowe** (najpierw `az login`, aby `DefaultAzureCredential` mogło uwierzytelnić żądanie):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Gdy agent będzie później uruchamiany jako agent hostowany w Foundry, platforma automatycznie wstrzyknie `FOUNDRY_PROJECT_ENDPOINT`.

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

**Najważniejsze informacje:**

- **Konwersacje**: Klienci mogą kontynuować konwersację, przekazując `previous_response_id` lub identyfikator `conversation`. Jeśli Twój graf jest skompilowany z mechanizmem punktów kontrolnych LangGraph, Foundry przypisuje stan konwersacji do punktu kontrolnego (w środowisku produkcyjnym używaj trwałego mechanizmu punktów kontrolnych; `MemorySaver` sprawdzi się w lokalnych testach).
- **Udział człowieka w procesie**: Jeśli Twój graf używa LangGraph `interrupt()`, `ResponsesHostServer` udostępnia oczekujące przerwanie jako element Responses `function_call` / `mcp_approval_request`, a klienci wznawiają działanie za pomocą pasujących `function_call_output` / `mcp_approval_response`.
- **Wdrażanie w Foundry**: Ten lokalny przykład `ResponsesHostServer` sam w sobie nie jest szablonem wdrożenia w Foundry. Aby przeprowadzić rzeczywiste wdrożenie, postępuj zgodnie z aktualnym [przewodnikiem szybkiego startu dla agentów hostowanych](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), wybierz ścieżkę LangChain/LangGraph i skorzystaj z utrzymywanego [przykładu agenta hostowanego w Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Wdrożenie wymaga roli **Menedżera projektu Foundry** oraz spełnienia dodatkowych wymagań wstępnych projektu; przed udostępnieniem zasobów zapoznaj się z szablonem.

Wersja tego przykładu gotowa do uruchomienia lokalnie znajduje się w pliku [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Pełny przewodnik po hostowaniu LangGraph, obejmujący protokół Invocations, niestandardowe schematy żądań i rozwiązywanie problemów, znajdziesz w artykule [Hostowanie agentów LangGraph jako agentów hostowanych w Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Przykłady kodu 

Przykłady kodu dla Microsoft Agent Framework można znaleźć w tym repozytorium w plikach `xx-python-agent-framework` i `xx-dotnet-agent-framework`.

## Masz więcej pytań dotyczących Microsoft Agent Framework?

Dołącz do [serwera Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D), aby poznać innych uczących się, wziąć udział w dyżurach i uzyskać odpowiedzi na pytania dotyczące agentów AI.
## Poprzednia lekcja

[Pamięć agentów AI](../13-agent-memory/README.md)

## Następna lekcja

[Tworzenie agentów obsługujących komputer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->