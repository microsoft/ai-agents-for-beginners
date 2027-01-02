# Tworzenie aplikacji wieloagentowych za pomocą Microsoft Agent Framework Workflow

Ten samouczek przeprowadzi Cię przez proces poznawania i tworzenia aplikacji wieloagentowych przy użyciu Microsoft Agent Framework. Omówimy podstawowe pojęcia związane z systemami wieloagentowymi, przyjrzymy się architekturze komponentu Workflow tego frameworka i przeanalizujemy praktyczne przykłady różnych wzorców przepływu pracy w Pythonie i .NET.

### Wymagania wstępne usługi Microsoft Foundry dla warunkowego przepływu pracy

Warunkowy przepływ pracy z lekcji 8 wymaga projektu Foundry z wdrożeniem obsługującym interfejs Responses API, ustrukturyzowane dane wyjściowe i wbudowane narzędzia używane w przykładzie. Wymaga również płatnego zasobu **Uziemianie za pomocą usługi Bing Search** połączonego z projektem. Zalogowana tożsamość musi mieć rolę **Foundry User** w projekcie oraz uprawnienia do korzystania z połączenia Bing. Poproś administratora projektu z rolą **Foundry Project Manager** o utworzenie lub zmianę połączenia. Postępuj zgodnie z instrukcjami w sekcji [Konfiguracja kursu](../../../00-course-setup/README.md) dotyczącymi logowania do platformy Azure i konfiguracji połączenia.

## 1\. Poznawanie systemów wieloagentowych

Agent AI to system, który wykracza poza możliwości standardowego dużego modelu językowego (LLM). Potrafi postrzegać swoje otoczenie, podejmować decyzje i działać, aby osiągać określone cele. System wieloagentowy składa się z kilku takich agentów współpracujących przy rozwiązywaniu problemu, z którym pojedynczy agent miałby trudności lub którego nie byłby w stanie rozwiązać samodzielnie.

### Typowe scenariusze zastosowań

  * **Rozwiązywanie złożonych problemów**: Podział dużego zadania (np. zaplanowania wydarzenia dla całej firmy) na mniejsze podzadania obsługiwane przez wyspecjalizowanych agentów (np. agenta ds. budżetu, agenta ds. logistyki i agenta ds. marketingu).
  * **Wirtualni asystenci**: Główny agent asystenta deleguje zadania, takie jak planowanie, wyszukiwanie informacji i rezerwacje, do innych wyspecjalizowanych agentów.
  * **Automatyczne tworzenie treści**: Przepływ pracy, w którym jeden agent tworzy wstępną wersję treści, drugi sprawdza jej dokładność i ton, a trzeci ją publikuje.

### Wzorce wieloagentowe

Systemy wieloagentowe można organizować według kilku wzorców określających sposób ich interakcji:

  * **Sekwencyjny**: Agenci działają w z góry określonej kolejności, podobnie jak na linii montażowej. Dane wyjściowe jednego agenta stają się danymi wejściowymi następnego.
  * **Równoległy**: Agenci pracują równolegle nad różnymi częściami zadania, a ich wyniki są łączone na końcu.
  * **Warunkowy**: Przepływ pracy przebiega różnymi ścieżkami zależnie od danych wyjściowych agenta, podobnie jak w instrukcji if-then-else.

## 2\. Architektura Microsoft Agent Framework Workflow

System przepływów pracy Agent Framework to zaawansowany mechanizm orkiestracji, zaprojektowany do zarządzania złożonymi interakcjami między wieloma agentami. Opiera się na architekturze grafowej, która wykorzystuje [model wykonywania w stylu Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), w którym przetwarzanie odbywa się w zsynchronizowanych krokach zwanych „superkrokami”.

### Główne składniki

Architektura składa się z trzech głównych elementów:

1.  **Wykonawcy**: To podstawowe jednostki przetwarzania. W naszych przykładach `Agent` jest rodzajem wykonawcy. Każdy wykonawca może mieć wiele obsługiwaczy komunikatów, które są automatycznie wywoływane w zależności od typu odebranego komunikatu.
2.  **Krawędzie**: Określają trasę, którą komunikaty przemieszczają się między wykonawcami. Krawędzie mogą mieć warunki, umożliwiając dynamiczne kierowanie informacji w grafie przepływu pracy.
3.  **Przepływ pracy**: Ten składnik orkiestruje cały proces, zarządzając wykonawcami, krawędziami i ogólnym przebiegiem wykonywania. Zapewnia przetwarzanie komunikatów we właściwej kolejności i strumieniowe przesyłanie zdarzeń na potrzeby obserwowalności.

*Diagram przedstawiający główne składniki systemu przepływu pracy.*

Ta struktura umożliwia tworzenie niezawodnych i skalowalnych aplikacji z wykorzystaniem podstawowych wzorców, takich jak łańcuchy sekwencyjne, rozdzielanie zadań/i agregowanie wyników w celu równoległego przetwarzania oraz logika switch-case dla przepływów warunkowych.

## 3\. Przykłady praktyczne i analiza kodu

Przyjrzyjmy się teraz implementacji różnych wzorców przepływu pracy za pomocą tego frameworka. Dla każdego przykładu omówimy kod w Pythonie i .NET.

### Przypadek 1: Podstawowy sekwencyjny przepływ pracy

To najprostszy wzorzec, w którym dane wyjściowe jednego agenta są bezpośrednio przekazywane innemu. W naszym scenariuszu agent hotelowy `FrontDesk` przygotowuje rekomendację podróży, którą następnie ocenia agent `Concierge` .

*Diagram podstawowego przepływu pracy Recepcja –\> konsjerż.*

#### Opis scenariusza

Podróżny prosi o rekomendację w Paryżu.

1.  Agent `FrontDesk` , zaprojektowany z myślą o zwięzłości, sugeruje wizytę w Luwrze.
2.  Agent `Concierge` , który stawia na autentyczne doświadczenia, otrzymuje tę sugestię. Ocenia rekomendację i przekazuje opinię, proponując bardziej lokalną, mniej turystyczną alternatywę.

#### Analiza implementacji w Pythonie

W przykładzie w Pythonie najpierw definiujemy i tworzymy dwóch agentów, przypisując każdemu konkretne instrukcje.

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

Następnie `WorkflowBuilder` służy do zbudowania grafu. Element `front_desk_agent` uruchamia przepływ pracy i przekazuje odpowiedź do `reviewer_agent`. Odpowiedź recenzenta jest wynikiem przepływu pracy.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Na koniec przepływ pracy jest wykonywany z początkowym poleceniem użytkownika.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analiza implementacji

Implementacja w .NET opiera się na bardzo podobnej logice. Najpierw definiowane są stałe zawierające nazwy agentów i instrukcje dla nich.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agenci w .NET współdzielą klienta Responses opartego na modelu z projektu Microsoft Foundry. `WorkflowBuilder` kieruje rekomendację recepcji do recenzenta.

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

Następnie przepływ pracy jest uruchamiany z komunikatem użytkownika, a wyniki są strumieniowo przesyłane z powrotem.

### Przypadek 2: Wieloetapowy sekwencyjny przepływ pracy

Ten wzorzec rozszerza podstawową sekwencję o kolejnych agentów. Doskonale sprawdza się w procesach wymagających wielu etapów udoskonalania lub przekształcania.

#### Opis scenariusza

Użytkownik prosi o wycenę mebli na podstawie opisu lub zdjęcia salonu.

1.  **Agent sprzedaży**: Rozpoznaje elementy wyposażenia i tworzy ich listę.
2.  **Agent ds. cen**: Na podstawie listy elementów przygotowuje szczegółowe zestawienie cen, uwzględniające warianty budżetowe, ze średniej półki i premium.
3.  **Agent ds. wycen**: Otrzymuje wycenioną listę i formatuje ją jako formalny dokument z ofertą w języku Markdown.

*Diagram przepływu pracy Sprzedaż –\> Ceny –\> Wycena.*

#### Analiza implementacji w Pythonie

Zdefiniowano trzech agentów, z których każdy pełni wyspecjalizowaną rolę. Przepływ pracy jest konstruowany przy użyciu `add_edge` w celu utworzenia łańcucha: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

Dane wejściowe to tekstowy opis pomieszczenia. Każdy agent przekazuje swoją odpowiedź kolejnemu. Odpowiedź agenta ds. wycen jest wynikiem przepływu pracy.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Analiza implementacji

Przykład w .NET odzwierciedla wersję w Pythonie. Tworzone są trzy agenty (`salesAgent`, `priceAgent`, `quoteAgent`) . Element `WorkflowBuilder` łączy je sekwencyjnie.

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

Komunikat użytkownika jest konstruowany z danych obrazu (w postaci bajtów) oraz tekstowego polecenia. Metoda `InProcessExecution.RunStreamingAsync` inicjuje przepływ pracy, a końcowe dane wyjściowe są przechwytywane ze strumienia.

### Przypadek 3: Równoległy przepływ pracy

Ten wzorzec stosuje się, gdy zadania można wykonywać jednocześnie, aby zaoszczędzić czas. Polega on na rozdzieleniu zadań między wielu agentów („fan-out”) i połączeniu wyników („fan-in”).

#### Opis scenariusza

Użytkownik prosi o zaplanowanie podróży do Seattle.

1.  **Dyspozytor (Rozdzielanie zadań)**: Żądanie użytkownika jest wysyłane jednocześnie do dwóch agentów.
2.  **Agent badawczy**: Wyszukuje informacje o atrakcjach, pogodzie i najważniejszych kwestiach związanych z podróżą do Seattle w grudniu.
3.  **Agent planujący**: Samodzielnie tworzy szczegółowy plan podróży na każdy dzień.
4.  **Agregator (Łączenie wyników)**: Dane wyjściowe agenta badawczego i agenta planującego są zbierane i przedstawiane razem jako wynik końcowy.

*Diagram równoległego przepływu pracy agentów badawczego i planującego.*

#### Analiza implementacji w Pythonie

W notatniku użyto `InputDispatcher` do wysłania tego samego żądania do obu agentów. `WorkflowBuilder` następnie rozsyła ten komunikat i wyznacza obu agentów jako wykonawców wyjściowych:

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

Obaj agenci niezależnie otrzymują oryginalne żądanie. Agent planujący tworzy na jego podstawie plan podróży; w tym grafie nie może korzystać z odpowiedzi agenta badawczego. Strumieniuj zdarzenia wyjściowe przepływu pracy, aby oznaczyć każdą odpowiedź jej `event.executor_id`, ponieważ kolejność zakończenia może się różnić, więc nie przypisuj znaczenia na podstawie pozycji odpowiedzi.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Jeśli agent planujący ma korzystać z ustaleń agenta badawczego, zamiast rozdzielania zadań użyj krawędzi sekwencyjnej:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Graf sekwencyjny przekazuje dane wyjściowe agenta badawczego agentowi planującemu, zanim ten rozpocznie działanie. Wzorzec opisano w [przykładzie sekwencyjnego przepływu pracy](#case-2-multi-step-sequential-workflow) .

#### .NET (C\#) Analiza implementacji

W .NET ten wzorzec wymaga bardziej jawnej definicji. Tworzone są niestandardowe wykonawcy (`ConcurrentStartExecutor` i `ConcurrentAggregationExecutor`) do obsługi logiki rozdzielania i łączenia zadań.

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

Element `WorkflowBuilder` wykorzystuje następnie `AddFanOutEdge` i `AddFanInBarrierEdge` do skonstruowania grafu z tymi niestandardowymi wykonawcami i agentami.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Przypadek 4: Warunkowy przepływ pracy

Warunkowe przepływy pracy wprowadzają logikę rozgałęzień, która pozwala systemowi wybierać różne ścieżki na podstawie wyników pośrednich.

#### Opis scenariusza

Ten przepływ pracy automatyzuje tworzenie i publikowanie samouczka technicznego.

1.  **Agent ewangelizujący**: Tworzy wersję roboczą samouczka na podstawie podanego konspektu i adresów URL.
2.  **Agent recenzujący treść**: Ocenia wersję roboczą. Sprawdza, czy ma ona ponad 200 słów.
3.  **Rozgałęzienie warunkowe**:
      * **Jeśli zatwierdzono (`Yes`)**: Przepływ pracy przechodzi do `Publisher-Agent`.
      * **Jeśli odrzucono (`No`)**: Przepływ pracy zostaje zatrzymany, a jego wynikiem jest powód odrzucenia.
4.  **Agent publikujący**: Jeśli wersja robocza zostanie zatwierdzona, ten agent zapisuje treść w pliku Markdown.

#### Analiza implementacji w Pythonie

W tym przykładzie użyto funkcji niestandardowej `select_targets`, która implementuje logikę warunkową. Funkcja ta jest przekazywana do `add_multi_selection_edge_group` i kieruje przepływem pracy na podstawie pola `review_result` z danych wyjściowych recenzenta.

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
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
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

Niestandardowe wykonawcy, takie jak `to_reviewer_result` , służą do analizowania danych wyjściowych agentów w formacie JSON i konwertowania ich na obiekty o silnie określonych typach, które funkcja wyboru może sprawdzać.

#### .NET (C\#) Analiza implementacji

W .NET autor wersji roboczej korzysta z połączenia Grounding with Bing Search w projekcie. Ustrukturyzowana odpowiedź recenzenta staje się elementem typu `ReviewResult`; warunki krawędzi o określonych typach wybierają publikację za pomocą Code Interpreter lub powiadomienie o konieczności wprowadzenia poprawek.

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

Tylko `Yes` prowadzi do `publishExecutor`; `No` przekazuje powód i wersję roboczą do poprawy. Wykonawca recenzujący odrzuca każdą inną wartość.

## Podsumowanie

Microsoft Agent Framework Workflow zapewnia solidne i elastyczne podstawy do orkiestracji złożonych systemów wieloagentowych. Dzięki wykorzystaniu architektury grafowej i jej głównych składników programiści mogą projektować i implementować zaawansowane przepływy pracy zarówno w Pythonie, jak i w .NET. Niezależnie od tego, czy aplikacja wymaga prostego przetwarzania sekwencyjnego, wykonywania równoległego czy dynamicznej logiki warunkowej, framework oferuje narzędzia do tworzenia wydajnych, skalowalnych i bezpiecznych pod względem typów rozwiązań opartych na AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->