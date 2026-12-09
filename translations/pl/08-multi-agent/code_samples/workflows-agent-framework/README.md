# Tworzenie aplikacji wieloagentowych z użyciem Workflow Microsoft Agent Framework

Ten samouczek poprowadzi Cię przez zagadnienia związane z rozumieniem i tworzeniem aplikacji wieloagentowych z użyciem Microsoft Agent Framework. Omówimy podstawowe koncepcje systemów wieloagentowych, przyjrzymy się architekturze komponentu Workflow platformy oraz przeanalizujemy praktyczne przykłady różnych wzorców przepływu pracy w językach Python i .NET.

### Wymagania wstępne Microsoft Foundry dotyczące warunkowego przepływu pracy

Warunkowy przepływ pracy z lekcji 8 wymaga projektu Foundry z wdrożeniem obsługującym interfejs Responses API, ustrukturyzowane dane wyjściowe oraz wbudowane narzędzia używane w przykładzie. Wymaga również płatnego zasobu **Grounding with Bing Search** połączonego z projektem. Zalogowana tożsamość musi mieć rolę **Foundry User** w projekcie oraz uprawnienia do korzystania z połączenia Bing. Poproś administratora projektu z rolą **Foundry Project Manager** o utworzenie lub zmianę połączenia. Postępuj zgodnie z instrukcjami w sekcji [Konfiguracja kursu](../../../00-course-setup/README.md), aby zalogować się do platformy Azure i skonfigurować połączenie.

## 1\. Poznawanie systemów wieloagentowych

Agent AI to system, który wykracza poza możliwości standardowego dużego modelu językowego (LLM). Może postrzegać swoje środowisko, podejmować decyzje i wykonywać działania, aby osiągać konkretne cele. System wieloagentowy składa się z kilku takich agentów, które współpracują, aby rozwiązać problem trudny lub niemożliwy do samodzielnego rozwiązania przez pojedynczego agenta.

### Typowe scenariusze zastosowań

  * **Rozwiązywanie złożonych problemów**: Podział dużego zadania (np. planowania wydarzenia dla całej firmy) na mniejsze podzadania, które wykonują wyspecjalizowani agenci (np. agent ds. budżetu, agent ds. logistyki, agent ds. marketingu).
  * **Wirtualni asystenci**: Główny agent-asystent deleguje zadania, takie jak planowanie harmonogramu, wyszukiwanie informacji i rezerwacje, innym wyspecjalizowanym agentom.
  * **Zautomatyzowane tworzenie treści**: Przepływ pracy, w którym jeden agent przygotowuje treść, drugi sprawdza jej dokładność i ton, a trzeci ją publikuje.

### Wzorce wieloagentowe

Systemy wieloagentowe można organizować według kilku wzorców, które określają sposób interakcji agentów:

  * **Sekwencyjny**: Agenci pracują w określonej kolejności, podobnie jak na linii montażowej. Dane wyjściowe jednego agenta stają się danymi wejściowymi następnego.
  * **Równoległy**: Agenci pracują równolegle nad różnymi częściami zadania, a ich wyniki są na końcu agregowane.
  * **Warunkowy**: Przepływ pracy podąża różnymi ścieżkami w zależności od danych wyjściowych agenta, podobnie jak w instrukcji if-then-else.

## 2\. Architektura Workflow w Microsoft Agent Framework

System przepływu pracy w Agent Framework to zaawansowany mechanizm orkiestracji zaprojektowany do zarządzania złożonymi interakcjami między wieloma agentami. Opiera się na architekturze grafowej wykorzystującej [model wykonywania w stylu Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), w którym przetwarzanie odbywa się w zsynchronizowanych etapach nazywanych „superkrokami”.

### Główne składniki

Architektura składa się z trzech głównych części:

1.  **Wykonawcy**: To podstawowe jednostki przetwarzania. W naszych przykładach `Agent` jest typem wykonawcy. Każdy wykonawca może mieć wiele programów obsługi komunikatów, które są automatycznie wywoływane w zależności od typu otrzymanej wiadomości.
2.  **Krawędzie**: Określają ścieżkę, którą wiadomości pokonują między wykonawcami. Krawędzie mogą mieć warunki, co pozwala na dynamiczne kierowanie informacji przez graf przepływu pracy.
3.  **Workflow**: Ten składnik orkiestruje cały proces, zarządzając wykonawcami, krawędziami i ogólnym przebiegiem wykonywania. Zapewnia przetwarzanie wiadomości we właściwej kolejności i strumieniowe przesyłanie zdarzeń na potrzeby obserwowalności.

*Diagram przedstawiający główne składniki systemu przepływu pracy.*

Ta struktura umożliwia tworzenie niezawodnych i skalowalnych aplikacji z wykorzystaniem podstawowych wzorców, takich jak łańcuchy sekwencyjne, rozdzielanie i łączenie przepływów na potrzeby przetwarzania równoległego oraz logika switch-case dla przepływów warunkowych.

## 3\. Praktyczne przykłady i analiza kodu

Przyjrzyjmy się teraz, jak zaimplementować różne wzorce przepływu pracy z użyciem platformy. Dla każdego przykładu omówimy kod w językach Python i .NET.

### Przypadek 1: Podstawowy sekwencyjny przepływ pracy

To najprostszy wzorzec, w którym dane wyjściowe jednego agenta są bezpośrednio przekazywane innemu. W naszym scenariuszu agent hotelowy `FrontDesk` poleca atrakcję turystyczną, a następnie jego rekomendację sprawdza agent `Concierge`.

*Diagram podstawowego przepływu pracy FrontDesk -\> Concierge.*

#### Tło scenariusza

Podróżny prosi o rekomendację w Paryżu.

1.  Agent `FrontDesk`, zaprojektowany z myślą o zwięzłości, sugeruje wizytę w Luwrze.
2.  Agent `Concierge`, który stawia na autentyczne doświadczenia, otrzymuje tę sugestię. Sprawdza rekomendację i przekazuje opinię, sugerując bardziej lokalną, mniej turystyczną alternatywę.

#### Analiza implementacji w Pythonie

W przykładzie w Pythonie najpierw definiujemy i tworzymy dwóch agentów, z których każdy ma konkretne instrukcje.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

Następnie używamy `WorkflowBuilder` do skonstruowania grafu. Ustawiamy `front_desk_agent` jako punkt początkowy i tworzymy krawędź łączącą jego dane wyjściowe z `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Na koniec uruchamiamy przepływ pracy z początkowym poleceniem użytkownika.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Analiza implementacji w .NET (C\#)

Implementacja w .NET opiera się na bardzo podobnej logice. Najpierw definiujemy stałe dla nazw i instrukcji agentów.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenci .NET współdzielą klienta Responses opartego na modelu z projektu Microsoft Foundry. `WorkflowBuilder` kieruje rekomendację recepcji do recenzenta.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

Następnie uruchamiamy przepływ pracy z wiadomością użytkownika i strumieniowo przesyłamy wyniki.

### Przypadek 2: Wieloetapowy sekwencyjny przepływ pracy

Ten wzorzec rozszerza podstawową sekwencję o kolejnych agentów. Idealnie sprawdza się w procesach wymagających wielu etapów udoskonalania lub przekształcania.

#### Tło scenariusza

Użytkownik przesyła zdjęcie salonu i prosi o wycenę mebli.

1.  **Sales-Agent**: Rozpoznaje meble na zdjęciu i tworzy ich listę.
2.  **Price-Agent**: Przygotowuje szczegółową wycenę na podstawie listy mebli, uwzględniając opcje budżetowe, ze średniej półki i premium.
3.  **Quote-Agent**: Otrzymuje wycenioną listę i formatuje ją jako formalną ofertę w Markdown.

*Diagram przepływu pracy Sales -\> Price -\> Quote.*

#### Analiza implementacji w Pythonie

Definiujemy trzech agentów, z których każdy pełni wyspecjalizowaną rolę. Konstruujemy przepływ pracy przy użyciu `add_edge`, aby utworzyć łańcuch: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Dane wejściowe to `ChatMessage` zawierający zarówno tekst, jak i URI obrazu. Platforma przekazuje dane wyjściowe każdego agenta kolejnemu w sekwencji aż do wygenerowania końcowej oferty.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### Analiza implementacji w .NET (C\#)

Przykład w .NET odzwierciedla wersję w Pythonie. Tworzymy trzech agentów (`salesAgent`, `priceAgent`, `quoteAgent`). `WorkflowBuilder` łączy ich sekwencyjnie.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

Wiadomość użytkownika jest konstruowana zarówno z danych obrazu (w postaci bajtów), jak i z tekstowego polecenia. Metoda `InProcessExecution.RunStreamingAsync` rozpoczyna przepływ pracy, a końcowe dane wyjściowe są pobierane ze strumienia.

### Przypadek 3: Równoległy przepływ pracy

Ten wzorzec stosuje się, gdy zadania można wykonywać jednocześnie, aby oszczędzić czas. Polega on na rozdzieleniu przepływu na wielu agentów i połączeniu go w celu agregacji wyników.

#### Tło scenariusza

Użytkownik prosi o zaplanowanie podróży do Seattle.

1.  **Dispatcher (rozdzielenie przepływu)**: Żądanie użytkownika jest jednocześnie wysyłane do dwóch agentów.
2.  **Researcher-Agent**: Wyszukuje informacje o atrakcjach, pogodzie i ważnych kwestiach związanych z podróżą do Seattle w grudniu.
3.  **Plan-Agent**: Niezależnie tworzy szczegółowy plan podróży na każdy dzień.
4.  **Aggregator (połączenie przepływu)**: Dane wyjściowe badacza i planisty są zbierane i przedstawiane razem jako końcowy wynik.

*Diagram równoległego przepływu pracy Researcher i Planner.*

#### Analiza implementacji w Pythonie

W notatniku użyto wykonawcy `InputDispatcher`, aby wysłać to samo żądanie do obu agentów. `WorkflowBuilder` rozdziela tę wiadomość i wskazuje obu agentów jako wykonawców wyjściowych:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

Obaj agenci niezależnie otrzymują oryginalne żądanie. Planista tworzy na jego podstawie plan podróży; w tym grafie nie może korzystać z odpowiedzi badacza. Strumieniowo przesyłaj zdarzenia wyjściowe przepływu pracy, aby oznaczyć każdą odpowiedź jej `event.executor_id`; kolejność ukończenia może się różnić, więc nie przypisuj znaczenia na podstawie pozycji odpowiedzi.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Jeśli planista ma korzystać z ustaleń badacza, zamiast rozdzielać przepływ, użyj krawędzi sekwencyjnej:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Graf sekwencyjny przekazuje dane wyjściowe badacza planiście, zanim ten rozpocznie pracę. Wzorzec opisano w [przykładzie sekwencyjnego przepływu pracy](#case-2-multi-step-sequential-workflow).

#### Analiza implementacji w .NET (C\#)

W .NET ten wzorzec wymaga bardziej jawnej definicji. Tworzy się niestandardowe wykonawcy (`ConcurrentStartExecutor` i `ConcurrentAggregationExecutor`), które obsługują logikę rozdzielania i łączenia przepływu.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

Następnie `WorkflowBuilder` używa `AddFanOutEdge` i `AddFanInBarrierEdge` do skonstruowania grafu z tymi niestandardowymi wykonawcami i agentami.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Przypadek 4: Warunkowy przepływ pracy

Warunkowe przepływy pracy wprowadzają logikę rozgałęzień, umożliwiając systemowi wybór różnych ścieżek w zależności od wyników pośrednich.

#### Tło scenariusza

Ten przepływ pracy automatyzuje tworzenie i publikowanie samouczka technicznego.

1.  **Evangelist-Agent**: Pisze wersję roboczą samouczka na podstawie podanego konspektu i adresów URL.
2.  **ContentReviewer-Agent**: Sprawdza wersję roboczą. Weryfikuje, czy liczba słów przekracza 200.
3.  **Rozgałęzienie warunkowe**:
      * **Jeśli zatwierdzono (`Yes`)**: Przepływ pracy przechodzi do `Publisher-Agent`.
      * **Jeśli odrzucono (`No`)**: Przepływ pracy zostaje zatrzymany i wyświetla przyczynę odrzucenia.
4.  **Publisher-Agent**: Jeśli wersja robocza zostanie zatwierdzona, ten agent zapisuje jej treść w pliku Markdown.

#### Analiza implementacji w Pythonie

W tym przykładzie do zaimplementowania logiki warunkowej użyto niestandardowej funkcji `select_targets`. Funkcja ta jest przekazywana do `add_multi_selection_edge_group` i kieruje przepływem pracy na podstawie pola `review_result` z danych wyjściowych recenzenta.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

Niestandardowe wykonawcy, takie jak `to_reviewer_result`, służą do analizowania danych wyjściowych agentów w formacie JSON i konwertowania ich na obiekty o silnie określonych typach, które funkcja wyboru może sprawdzać.

#### Analiza implementacji w .NET (C\#)

W .NET autor wersji roboczej korzysta z połączenia Grounding with Bing Search projektu. Ustrukturyzowana odpowiedź recenzenta staje się obiektem `ReviewResult`; warunki krawędzi z określonymi typami wybierają wydawcę korzystającego z Code Interpreter albo powiadomienie o konieczności poprawy.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

Tylko `Yes` prowadzi do `publishExecutor`; `No` przesyła przyczynę i wersję roboczą do poprawy. Wykonawca recenzujący odrzuca każdą inną wartość.

## Podsumowanie

Microsoft Agent Framework Workflow zapewnia niezawodne i elastyczne podstawy do orkiestracji złożonych systemów wieloagentowych. Wykorzystując architekturę grafową i jej główne składniki, programiści mogą projektować i implementować zaawansowane przepływy pracy zarówno w języku Python, jak i .NET. Niezależnie od tego, czy aplikacja wymaga prostego przetwarzania sekwencyjnego, wykonywania równoległego, czy dynamicznej logiki warunkowej, platforma oferuje narzędzia do tworzenia wydajnych, skalowalnych i bezpiecznych pod względem typów rozwiązań opartych na sztucznej inteligencji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->