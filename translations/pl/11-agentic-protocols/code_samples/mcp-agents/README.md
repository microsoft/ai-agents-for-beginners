# Budowanie systemów komunikacji agent–agent z MCP

> Ten przykład korzysta z MCP Python SDK 2.3.0, aby zademonstrować Streamable HTTP, aktualizacje postępu, elicitation z udziałem człowieka oraz magazyn zdarzeń przechowywany w pamięci. Nie zachowuje sesji klienta po ponownym uruchomieniu procesu. Nie korzysta z próbkowania inicjowanego przez serwer; gdy serwer potrzebuje treści wygenerowanej przez model, należy bezpośrednio połączyć się z dostawcą modelu.

MCP zapewnia standardowy sposób łączenia hostów z narzędziami i danymi. Ten przykład koncentruje się na aktualnych wzorcach SDK dotyczących Streamable HTTP, powiadomień o postępie i elicitation. Aktualne wskazówki dotyczące integracji z Agent Framework znajdziesz w [przewodniku migracji MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samodzielny klient korzysta z `ClientSession` aby bezpośrednio zademonstrować wywołania zwrotne dotyczące postępu i elicitation na poziomie protokołu. Różni się to od wstrzykiwania niskopoziomowej sesji do narzędzia MCP Agent Framework; w przypadku narzędzi MCP zarządzanych przez framework użyj wysokopoziomowego `mcp.Client` cyklu życia opisanego w przewodniku migracji.

## Błędne przekonanie o/agencie i narzędziu

Gdy coraz więcej programistów poznaje narzędzia o zachowaniach agentowych (działające przez długi czas, wymagające dodatkowych danych wejściowych w trakcie działania itp.), często błędnie uznaje się, że MCP nie nadaje się do takich zastosowań, głównie dlatego, że wczesne przykłady prymitywu narzędzi koncentrowały się na prostych wzorcach żądanie–odpowiedź.

Narzędzia MCP mogą obsługiwać długotrwałe działanie agentów, jeśli host i serwer implementują odpowiednie funkcje protokołu:

- **Przesyłanie strumieniowe i wyniki częściowe**: Aktualizacje postępu w czasie rzeczywistym podczas wykonywania
- **Odtwarzanie zdarzeń**: Serwer może udostępnić magazyn zdarzeń na potrzeby obsługiwanych scenariuszy ponownego łączenia; magazyn w tym przykładzie działa w pamięci i nie jest trwały.
- **Trwałość**: Zasoby trwałe mogą przechowywać stan zadania po ponownym uruchomieniu serwera, jeśli korzystają z trwałej pamięci masowej.
- **Interakcje wieloetapowe**: Elicitation pozwala serwerowi poprosić człowieka o dane wejściowe. Aby uzyskać treść wygenerowaną przez model, należy bezpośrednio wywołać dostawcę zamiast uruchamiać nowe integracje próbkowania inicjowanego przez serwer.

Można łączyć te funkcje, aby tworzyć złożone aplikacje agentowe i wieloagentowe, wdrażane w całości z użyciem protokołu MCP.

Na potrzeby tego omówienia będziemy nazywać agentem „narzędzie” dostępne na serwerze MCP. Zakłada to istnienie aplikacji hosta, która implementuje klienta MCP, nawiązuje sesję z serwerem MCP i może wywoływać agenta.

## Co sprawia, że narzędzie MCP jest „agentowe”?

Zanim przejdziemy do implementacji, ustalmy, jakie funkcje infrastruktury są potrzebne do obsługi agentów działających przez długi czas.

> Agenta zdefiniujemy jako jednostkę, która może działać autonomicznie przez dłuższy czas i obsługiwać złożone zadania, mogące wymagać wielu interakcji lub dostosowań na podstawie informacji zwrotnych w czasie rzeczywistym.

### 1. Przesyłanie strumieniowe i wyniki częściowe

Tradycyjne wzorce żądanie–odpowiedź nie sprawdzają się przy długotrwałych zadaniach. Agenci muszą udostępniać:

- Aktualizacje postępu w czasie rzeczywistym
- Wyniki pośrednie

**Obsługa w MCP**: Powiadomienia o aktualizacjach zasobów umożliwiają strumieniowe przesyłanie wyników częściowych, ale wymaga to starannego zaprojektowania, aby uniknąć konfliktu z modelem żądanie/–odpowiedź 1:1 w JSON-RPC.

| Funkcja                    | Przypadek użycia                                                                                                                                                                       | Obsługa w MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Aktualizacje postępu w czasie rzeczywistym | Użytkownik zleca migrację bazy kodu. Agent strumieniowo przesyła postęp: „10% — analizowanie zależności... 25% — konwertowanie plików TypeScript... 50% — aktualizowanie importów...”          | ✅ Powiadomienia o postępie                                                                  |
| Wyniki częściowe            | Zadanie „Wygeneruj książkę” strumieniowo udostępnia wyniki częściowe, np. 1) Zarys fabuły, 2) Lista rozdziałów, 3) Każdy ukończony rozdział. Host może sprawdzać postęp, anulować zadanie lub zmienić jego kierunek na dowolnym etapie. | ✅ Powiadomienia można „rozszerzyć”, aby obejmowały wyniki częściowe — zobacz propozycje w PR 383 i 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rysunek 1:</strong> Diagram ilustruje, jak agent MCP przesyła strumieniowo aktualizacje postępu w czasie rzeczywistym i wyniki częściowe do aplikacji hosta podczas długotrwałego zadania, umożliwiając użytkownikowi śledzenie jego przebiegu na bieżąco.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Start long task
    Host->>Server: Call agent_tool()

    loop Progress Updates
        Server-->>Host: Progress + partial results
        Host-->>User: Stream updates
    end

    Server-->>Host: ✅ Final result
    Host-->>User: Complete
```

### 2. Możliwość wznowienia

Agenci muszą prawidłowo obsługiwać przerwy w połączeniu sieciowym:

- Ponowne połączenie po (rozłączeniu) klienta
- Kontynuowanie od miejsca przerwania (ponowne dostarczenie wiadomości)

**Obsługa w MCP**: Streamable HTTP może odtworzyć zapisane zdarzenia, jeśli serwer udostępnia magazyn zdarzeń. Magazyn w tym repozytorium `SimpleEventStore` działa w pamięci, więc jego zawartość ginie po zatrzymaniu serwera. Przykłady klientów SDK 2.x zawarte tutaj dotyczą aktywnych połączeń; nie zachowują identyfikatorów sesji klienta ani nie wznawiają pracy procesu klienta po ponownym uruchomieniu.

| Funkcja      | Przypadek użycia                                                                                                                                                   | Obsługa w MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Odtwarzanie zdarzeń | Klient ponownie łączy się, gdy serwer nadal działa, i żąda zdarzeń po określonym zapisanym identyfikatorze zdarzenia. | ✅ Streamable HTTP może odtwarzać zdarzenia, jeśli skonfigurowano magazyn zdarzeń; ten przykład korzysta z pamięci tymczasowej. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rysunek 2:</strong> Diagram przedstawia wzorzec odtwarzania zdarzeń po stronie serwera. Magazyn działający w pamięci w tym przykładzie nie przetrwa ponownego uruchomienia serwera, a klient nie zachowuje stanu sesji.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant Store as Event Store

    User->>Host: Start task
    Host->>Server: Call tool [session: abc123]
    Server->>Store: Save events

    Note over Host,Server: 💥 Connection lost

    Host->>Server: Reconnect [session: abc123]
    Store-->>Server: Replay events
    Server-->>Host: Catch up + continue
    Host-->>User: ✅ Complete
```

### 3. Trwałość

Agenci działający przez długi czas potrzebują trwałego stanu:

- Wyniki przetrwają ponowne uruchomienie serwera
- Stan można pobrać poza bieżącym połączeniem
- Śledzenie postępu między sesjami

**Obsługa w MCP**: MCP obsługuje teraz typ zwracany Resource link dla wywołań narzędzi. Możliwym wzorcem jest zaprojektowanie narzędzia, które tworzy zasób i od razu zwraca do niego odnośnik. Narzędzie może nadal realizować zadanie w tle i aktualizować zasób. Klient może z kolei odpytywać stan tego zasobu, aby uzyskać wyniki częściowe lub pełne (w zależności od aktualizacji zasobu udostępnianych przez serwer) albo subskrybować zasób, aby otrzymywać powiadomienia o aktualizacjach.

Jednym z ograniczeń jest to, że odpytywanie zasobów lub subskrybowanie aktualizacji może zużywać zasoby, co ma znaczenie przy dużej skali. Istnieje otwarta propozycja społeczności (w tym #992) dotycząca możliwości dodania webhooków lub wyzwalaczy, za pomocą których serwer może powiadamiać klienta/— aplikację hosta — o aktualizacjach.

| Funkcja    | Przypadek użycia                                                                                                                                        | Obsługa w MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trwałość | Serwer ulega awarii podczas migracji danych. Wyniki i postęp przetrwają ponowne uruchomienie, a klient może sprawdzić stan i kontynuować pracę na podstawie trwałego zasobu. | ✅ Odnośniki do zasobów z trwałą pamięcią masową i powiadomieniami o stanie |

Obecnie często stosowany wzorzec polega na zaprojektowaniu narzędzia, które tworzy zasób i od razu zwraca do niego odnośnik. Narzędzie może realizować zadanie w tle, wysyłać powiadomienia o zasobie, które służą jako aktualizacje postępu lub zawierają wyniki częściowe, oraz w razie potrzeby aktualizować zawartość zasobu.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rysunek 3:</strong> Diagram pokazuje, jak agenci MCP korzystają z trwałych zasobów i powiadomień o stanie, aby długotrwałe zadania przetrwały ponowne uruchomienie serwera, umożliwiając klientom sprawdzanie postępu i pobieranie wyników nawet po awarii.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant DB as Persistent Storage

    User->>Host: Start task
    Host->>Server: Call tool
    Server->>DB: Create resource + updates
    Server-->>Host: 🔗 Resource link

    Note over Server: 💥 Server restart

    User->>Host: Check status
    Host->>Server: Get resource
    Server->>DB: Load state
    Server-->>Host: Current progress
    Server->>DB: Complete + notify
    Host-->>User: ✅ Complete
```

### 4. Interakcje wieloetapowe

Agenci często potrzebują dodatkowych danych wejściowych w trakcie działania:

- Doprecyzowania lub zatwierdzenia przez człowieka
- Pomocy AI przy złożonych decyzjach
- Dynamicznego dostosowania parametrów

**Obsługa w MCP**: Elicitation umożliwia uzyskanie danych wejściowych od człowieka. Przewodnik migracji Agent Framework odradza dodawanie nowych integracji próbkowania inicjowanego przez serwer; gdy potrzebna jest treść wygenerowana przez AI, serwer powinien bezpośrednio wywołać dostawcę modelu.

| Funkcja                 | Przypadek użycia                                                                                                                                     | Obsługa w MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interakcje wieloetapowe | Agent rezerwujący podróże prosi użytkownika o potwierdzenie ceny przed sfinalizowaniem rezerwacji. | ✅ Elicitation w celu uzyskania danych od człowieka |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rysunek 4:</strong> Diagram przedstawia, jak serwer MCP może poprosić człowieka o dane wejściowe w trakcie działania; wywoływanie modeli pozostaje obowiązkiem dostawcy/po stronie aplikacji.
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Book flight
    Host->>Server: Call travel_agent

    Server->>Host: Elicitation: "Confirm $500?"
    Note over Host: Elicitation callback (if available)
    Host->>User: 💰 Confirm price?
    User->>Host: "Yes"
    Host->>Server: Confirmed

    Server->>Host: ✅ Flight booked
```

## Implementowanie długotrwałych agentów w MCP — omówienie kodu

Ten przykład korzysta z MCP Python SDK 2.3.0 i Streamable HTTP. Demonstruje powiadomienia o postępie i elicitation; serwer zawiera również magazyn zdarzeń działający w pamięci, aby zilustrować odtwarzanie zdarzeń. Interaktywny klient nie zachowuje identyfikatorów sesji ani nie wznawia pracy po ponownym uruchomieniu procesu.

W szczególności implementujemy serwer z dwoma głównymi narzędziami agentowymi:

- **Agent podróży** — symuluje usługę rezerwacji podróży z potwierdzeniem ceny za pomocą elicitation
- **Agent badawczy** — symuluje przepływ pracy badawczej i informuje, że nie odpytuje źródeł ani modelu

Oba narzędzia demonstrują aktualizacje postępu. Narzędzie podróży prosi również o potwierdzenie użytkownika za pomocą elicitation. Narzędzie badawcze celowo nie korzysta z próbkowania inicjowanego przez serwer; w środowisku produkcyjnym serwery powinny bezpośrednio wywoływać dostawcę modelu.

### Kluczowe koncepcje implementacji

Poniższe sekcje przedstawiają implementację agenta po stronie serwera oraz obsługę hosta po stronie klienta dla każdej funkcji:

#### Przesyłanie strumieniowe i aktualizacje postępu — bieżący stan zadania

Przesyłanie strumieniowe umożliwia agentom przekazywanie aktualizacji postępu w czasie rzeczywistym podczas długotrwałych zadań, dzięki czemu użytkownicy są na bieżąco informowani o stanie zadania i wynikach pośrednich.

**Implementacja serwera (agent wysyła powiadomienia o postępie):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementacja klienta (host odbiera aktualizacje postępu):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elicitation — prośba o dane wejściowe od użytkownika

Elicitation umożliwia agentom proszenie o dane wejściowe użytkownika w trakcie działania. Jest to niezbędne przy potwierdzeniach, doprecyzowaniach i zatwierdzeniach podczas długotrwałych zadań.

**Implementacja serwera (agent prosi o potwierdzenie):**

```python
# From server/server.py - Travel agent requesting price confirmation
elicit_result = await ctx.elicit(
    message=f"Please confirm the estimated price of $1200 for your trip to {destination}",
    schema=PriceConfirmationSchema,
)

if elicit_result.action == "accept":
    # Continue with booking
    logger.info("User confirmed price: %s", elicit_result.data)
elif elicit_result.action == "decline":
    # Cancel the booking
    booking_cancelled = True
```

**Implementacja klienta (host udostępnia wywołanie zwrotne elicitation):**

```python
# From client/client.py - Client handling elicitation requests
async def elicitation_callback(context, params):
    console.print(f"💬 Server is asking for confirmation:")
    console.print(f"   {params.message}")

    response = console.input("Do you accept? (y/n): ").strip().lower()

    if response in ['y', 'yes']:
        return types.ElicitResult(
            action="accept",
            content={"confirm": True, "notes": "Confirmed by user"}
        )
    else:
        return types.ElicitResult(action="decline")

# Register the callback when creating the session
async with ClientSession(
    read_stream, write_stream,
    elicitation_callback=elicitation_callback
) as session:
```

#### Wywołania modeli

Narzędzie badawcze w tym przykładzie demonstruje protokół — nie jest badaczem AI: symuluje postęp i wyraźnie informuje, że nie odpytuje źródeł ani modelu. Gdy serwer potrzebuje treści wygenerowanej przez model, powinien bezpośrednio wywołać skonfigurowanego dostawcę. Aktualny przewodnik migracji Agent Framework odradza dodawanie nowych integracji próbkowania MCP inicjowanego przez serwer.

#### Odtwarzanie zdarzeń z magazynu zdarzeń

Serwer przekazuje `EventStore` do `MCPServer.streamable_http_app` aby transport mógł odtworzyć zapisane zdarzenia. `SimpleEventStore` działa w pamięci i istnieje tylko tak długo, jak działa proces serwera. Klienci SDK 2.x w tym przykładzie nie zachowują identyfikatorów sesji ani nie wznawiają pracy po ponownym uruchomieniu procesu klienta.

**Implementacja magazynu zdarzeń (serwer przechowuje stan sesji):**

```python
# From server/event_store.py - Simple in-memory event store
class SimpleEventStore(EventStore):
    def __init__(self):
        self._events: list[tuple[StreamId, EventId, JSONRPCMessage]] = []
        self._event_id_counter = 0

    async def store_event(self, stream_id: StreamId, message: JSONRPCMessage) -> EventId:
        """Store an event and return its ID."""
        self._event_id_counter += 1
        event_id = str(self._event_id_counter)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: EventId, send_callback: EventCallback) -> StreamId | None:
        """Replay events after the specified ID for resumption."""
        start_index = None
        stream_id = None
        for index, (event_stream_id, event_id, _) in enumerate(self._events):
            if event_id == last_event_id:
                start_index = index + 1
                stream_id = event_stream_id
                break

        if start_index is None:
            return None

        # Replay only later events from the session's original stream.
        for event_stream_id, event_id, message in self._events[start_index:]:
            if event_stream_id != stream_id:
                continue
            await send_callback(EventMessage(message, event_id))

        return stream_id

# From server/server.py - Passing the event store to MCPServer
def create_server_app(event_store: EventStore | None = None) -> Starlette:
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=security_settings,
    )

# Usage: Initialize with event store
event_store = SimpleEventStore()
app = create_server_app(event_store)
```

Aplikacja hosta może ponownie się połączyć i zażądać odtworzenia zdarzeń, jeśli zachowała wymagany stan transportu. Ten przykład celowo nie implementuje trwałego przechowywania stanu po stronie klienta; w aplikacjach produkcyjnych należy używać aktualnego cyklu życia SDK i trwałego magazynu zadań zamiast kopiować przestarzały wzorzec z plikiem tokenu.

### Struktura kodu

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rysunek 5:</strong> Architektura systemu agentowego opartego na MCP
</div>

```mermaid
graph LR
    User([User]) -->|"Task"| Host["Host<br/>(MCP Client)"]
    Host -->|list tools| Server[MCP Server]
    Server -->|Exposes| AgentsTools[Agents as Tools]
    AgentsTools -->|Task| AgentA[Travel Agent]
    AgentsTools -->|Task| AgentB[Research Agent]

    Host -->|Monitors| StateUpdates[Progress & State Updates]
    Server -->|Publishes| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**Kluczowe pliki:**

- **`server/server.py`** — serwer MCP z potwierdzaniem rezerwacji podróży, symulowanym badaniem, aktualizacjami postępu i opcjonalnym magazynem zdarzeń
- **`client/client.py`** — interaktywny klient MCP SDK 2.x korzystający z aktualnych API Streamable HTTP, postępu i elicitation
- **`client/long_running_client.py`** — demonstracja powiadomień o postępie bez interakcji
- **`server/event_store.py`** — implementacje magazynu zdarzeń w pamięci i SQLite

## Rozszerzanie komunikacji wieloagentowej w MCP

Powyższą implementację można rozszerzyć do systemów wieloagentowych, zwiększając możliwości hosta i rozszerzając zakres jego działania:

- **Inteligentny podział zadań**: Host analizuje złożone żądania użytkownika i dzieli je na podzadania przeznaczone dla różnych wyspecjalizowanych agentów
- **Koordynacja wielu serwerów**: Host utrzymuje połączenia z wieloma serwerami MCP, z których każdy udostępnia inne możliwości agentów
- **Zarządzanie stanem zadań**: Host śledzi postęp wielu równoczesnych zadań agentów, obsługując zależności i kolejność wykonywania
- **Odporność i ponawianie prób**: Host zarządza awariami, implementuje logikę ponawiania prób i przekierowuje zadania, gdy agenci stają się niedostępni
- **Synteza wyników**: Host łączy wyniki wielu agentów w spójne rezultaty końcowe

Host przekształca się z prostego klienta w inteligentnego orkiestratora, który koordynuje rozproszone możliwości agentów, zachowując tę samą podstawę protokołu MCP.

## Podsumowanie

Narzędzia MCP mogą udostępniać postęp i prosić o dane wejściowe użytkownika, nie przejmując odpowiedzialności hosta za dostawcę modelu. Stan klienta/i serwera powinien być jawny; jeśli zadanie ma przetrwać ponowne uruchomienie procesu, należy użyć trwałej pamięci masowej.

## Pierwsze kroki

Chcesz zbudować własny system agent–agent? Wykonaj następujące kroki:

### 1. Uruchom demonstrację

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Dostępne polecenia w trybie interaktywnym:**

- `travel_agent` — rezerwacja podróży z potwierdzeniem ceny za pomocą elicitation
- `research_agent` — symulacja przepływu pracy badawczej (nie są odpytwane źródła ani model)
- `list` — wyświetlenie wszystkich dostępnych narzędzi
- `help` — wyświetlenie szczegółowej pomocy dotyczącej poleceń
- `quit` — zakończenie pracy klienta

Uruchom krótką demonstrację postępu w drugim terminalu za pomocą:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Magazyn zdarzeń działający w pamięci ginie po zatrzymaniu serwera. Przykład nie wznawia pracy klienta po ponownym uruchomieniu procesu.

### 2. Poznaj i rozszerz

- **Poznaj przykłady**: Sprawdź [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Dołącz do społeczności**: Weź udział w dyskusjach o MCP na GitHubie
- **Eksperymentuj**: Zacznij od prostego narzędzia i dodaj powiadomienia o postępie, elicitation oraz koordynację wielu agentów

Pokazuje to, jak MCP umożliwia inteligentne zachowania agentów, zachowując jednocześnie prostotę opartą na narzędziach.

Ogólnie rzecz biorąc, specyfikacja protokołu MCP szybko ewoluuje; czytelnikom zaleca się sprawdzenie oficjalnej strony dokumentacji, aby zapoznać się z najnowszymi aktualizacjami - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->