# Tworzenie systemów komunikacji agent-agent za pomocą MCP

> Ten przykład korzysta z MCP Python SDK 2.3.0, aby zademonstrować Streamable HTTP, aktualizacje postępu, elicitation z udziałem człowieka oraz magazyn zdarzeń przechowywany w pamięci. Nie zachowuje sesji klienta po ponownym uruchomieniu procesu. Nie używa się próbkowania inicjowanego przez serwer; gdy serwer potrzebuje treści wygenerowanej przez model, należy połączyć się bezpośrednio z dostawcą modelu.

MCP zapewnia standardowy sposób łączenia hostów z narzędziami i danymi. Ten przykład koncentruje się na aktualnych wzorcach SDK dotyczących Streamable HTTP, powiadomień o postępie i elicitation. Aktualne wskazówki dotyczące integracji z Agent Framework znajdziesz w [przewodniku migracji MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Samodzielny klient używa `ClientSession`, aby bezpośrednio zademonstrować wywołania zwrotne postępu i elicitation na poziomie protokołu. Jest to odrębne od przekazywania niskopoziomowej sesji do narzędzia MCP Agent Framework; w przypadku narzędzi MCP zarządzanych przez framework użyj wysokopoziomowego cyklu życia `mcp.Client` opisanego w przewodniku migracji.

## Nieporozumienie dotyczące agentów i narzędzi

Wraz z rosnącym zainteresowaniem narzędziami o zachowaniach agentowych (działającymi przez długi czas, mogącymi wymagać dodatkowych danych wejściowych w trakcie wykonywania itp.) powszechnym nieporozumieniem jest przekonanie, że MCP nie nadaje się do tego głównie dlatego, że wczesne przykłady prymitywu narzędzi skupiały się na prostych wzorcach żądanie-odpowiedź.

Narzędzia MCP mogą obsługiwać długotrwałe zachowania agentowe, gdy host i serwer implementują odpowiednie funkcje protokołu:

- **Przesyłanie strumieniowe i wyniki częściowe**: aktualizacje postępu w czasie rzeczywistym podczas wykonywania
- **Odtwarzanie zdarzeń**: serwer może udostępniać magazyn zdarzeń dla obsługiwanych przepływów ponownego łączenia; magazyn w tym przykładzie znajduje się w pamięci i nie jest trwały.
- **Trwałość**: trwałe zasoby mogą przechowywać stan zadania po ponownym uruchomieniu serwera, jeśli są oparte na trwałym magazynie danych.
- **Wiele tur**: Elicitation pozwala serwerowi poprosić człowieka o dane wejściowe. W przypadku treści generowanych przez model należy wywołać dostawcę bezpośrednio, zamiast rozpoczynać nowe integracje próbkowania inicjowanego przez serwer.

Te funkcje można łączyć, aby tworzyć złożone aplikacje agentowe i wieloagentowe, wdrażane w całości w oparciu o protokół MCP.

Na potrzeby tego dokumentu będziemy nazywać agentem „narzędzie” dostępne na serwerze MCP. Oznacza to istnienie aplikacji hosta, która implementuje klienta MCP nawiązującego sesję z serwerem MCP i może wywoływać agenta.

## Co sprawia, że narzędzie MCP jest „agentowe”?

Zanim przejdziemy do implementacji, ustalmy, jakie możliwości infrastruktury są potrzebne do obsługi długotrwałych agentów.

> Zdefiniujemy agenta jako jednostkę, która może działać autonomicznie przez dłuższy czas i obsługiwać złożone zadania, mogące wymagać wielu interakcji lub dostosowań na podstawie informacji zwrotnych w czasie rzeczywistym.

### 1. Przesyłanie strumieniowe i wyniki częściowe

Tradycyjne wzorce żądanie-odpowiedź nie sprawdzają się w przypadku długotrwałych zadań. Agenci muszą udostępniać:

- Aktualizacje postępu w czasie rzeczywistym
- Wyniki pośrednie

**Obsługa w MCP**: Powiadomienia o aktualizacjach zasobów umożliwiają przesyłanie strumieniowe wyników częściowych, choć wymaga to starannego zaprojektowania, aby uniknąć konfliktów z modelem żądanie/odpowiedź 1:1 w JSON-RPC.

| Funkcja                    | Przypadek użycia                                                                                                                                                               | Obsługa w MCP                                                                              |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Aktualizacje postępu w czasie rzeczywistym | Użytkownik zleca migrację bazy kodu. Agent przesyła postęp: „10% – Analizowanie zależności... 25% – Konwertowanie plików TypeScript... 50% – Aktualizowanie importów...”          | ✅ Powiadomienia o postępie                                                                  |
| Wyniki częściowe            | Zadanie „Wygeneruj książkę” przesyła wyniki częściowe, np. 1) Zarys fabuły, 2) Listę rozdziałów, 3) Każdy ukończony rozdział. Host może sprawdzić, anulować lub przekierować zadanie na dowolnym etapie. | ✅ Powiadomienia można „rozszerzyć” o wyniki częściowe; zobacz propozycje w PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rysunek 1:</strong> Diagram przedstawia, jak agent MCP przesyła do aplikacji hosta aktualizacje postępu w czasie rzeczywistym i wyniki częściowe podczas długotrwałego zadania, umożliwiając użytkownikowi monitorowanie jego wykonania na bieżąco.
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

Agenci muszą sprawnie radzić sobie z przerwami w sieci:

- Ponowne połączenie po rozłączeniu klienta
- Kontynuowanie od miejsca, w którym przerwano (ponowne dostarczenie wiadomości)

**Obsługa w MCP**: Streamable HTTP może odtwarzać zapisane zdarzenia, jeśli serwer udostępnia magazyn zdarzeń. W tym repozytorium `SimpleEventStore` znajduje się w pamięci, więc jego zawartość zostaje utracona po zatrzymaniu serwera. Przykłady klientów SDK 2.x przedstawione tutaj obejmują aktywne połączenia; nie zachowują identyfikatorów sesji klienta ani nie wznawiają procesu klienta po ponownym uruchomieniu.

| Funkcja      | Przypadek użycia                                                                                                                                              | Obsługa w MCP                                                                |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Odtwarzanie zdarzeń | Klient ponownie łączy się, gdy serwer nadal działa, i żąda zdarzeń po zapisanym identyfikatorze zdarzenia. | ✅ Streamable HTTP może odtwarzać zdarzenia po skonfigurowaniu magazynu zdarzeń; w tym przykładzie używany jest magazyn w pamięci. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rysunek 2:</strong> Diagram przedstawia wzorzec odtwarzania zdarzeń po stronie serwera. Magazyn w pamięci użyty w przykładzie nie przetrwa ponownego uruchomienia serwera, a klient nie zachowuje stanu sesji.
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

Długotrwale działający agenci potrzebują trwałego stanu:

- Wyniki przetrwają ponowne uruchomienie serwera
- Stan można pobrać poza bieżącym przepływem
- Śledzenie postępu w różnych sesjach

**Obsługa w MCP**: MCP obsługuje obecnie typ zwracany Resource link dla wywołań narzędzi. Jednym z możliwych obecnie wzorców jest zaprojektowanie narzędzia, które tworzy zasób i natychmiast zwraca łącze do niego. Narzędzie może kontynuować realizację zadania w tle i aktualizować zasób. Klient może następnie zdecydować, czy odpytywać stan tego zasobu, aby uzyskać częściowe lub pełne wyniki (w zależności od aktualizacji zasobu udostępnianych przez serwer), czy też subskrybować zasób i otrzymywać powiadomienia o aktualizacjach.

Jednym z ograniczeń jest to, że odpytywanie zasobów lub subskrybowanie aktualizacji może zużywać zasoby, co ma znaczenie przy dużej skali. Istnieje otwarta propozycja społeczności (w tym #992), która bada możliwość uwzględnienia elementów webhook lub wyzwalaczy, za pomocą których serwer mógłby powiadamiać klienta/aplikację hosta o aktualizacjach.

| Funkcja    | Przypadek użycia                                                                                                                                   | Obsługa w MCP                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Trwałość | Serwer ulega awarii podczas migracji danych. Wyniki i postęp przetrwają ponowne uruchomienie, a klient może sprawdzić stan i kontynuować pracę na podstawie trwałego zasobu. | ✅ Łącza do zasobów z trwałym magazynem danych i powiadomieniami o stanie |

Obecnie często stosowanym wzorcem jest zaprojektowanie narzędzia, które tworzy zasób i natychmiast zwraca łącze do niego. Narzędzie może realizować zadanie w tle, wysyłać powiadomienia o zasobie służące jako aktualizacje postępu lub zawierające wyniki częściowe, a także w razie potrzeby aktualizować zawartość zasobu.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rysunek 3:</strong> Diagram pokazuje, jak agenci MCP korzystają z trwałych zasobów i powiadomień o stanie, aby zagwarantować, że długotrwałe zadania przetrwają ponowne uruchomienie serwera, umożliwiając klientom sprawdzanie postępu i pobieranie wyników nawet po awarii.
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

### 4. Interakcje wieloturowe

Agenci często potrzebują dodatkowych danych wejściowych w trakcie wykonywania:

- Wyjaśnień lub zatwierdzenia przez człowieka
- Pomocy AI przy złożonych decyzjach
- Dynamicznego dostosowania parametrów

**Obsługa w MCP**: Elicitation umożliwia uzyskanie danych wejściowych od człowieka. Przewodnik migracji Agent Framework odradza dodawanie nowych integracji próbkowania MCP inicjowanego przez serwer; gdy potrzebna jest treść wygenerowana przez AI, należy wywołać dostawcę modelu bezpośrednio z serwera.

| Funkcja                 | Przypadek użycia                                                                                                                               | Obsługa w MCP                                           |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interakcje wieloturowe | Agent rezerwacji podróży prosi użytkownika o potwierdzenie ceny przed zakończeniem transakcji rezerwacji. | ✅ Elicitation umożliwiające uzyskanie danych wejściowych od człowieka |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rysunek 4:</strong> Diagram przedstawia, jak serwer MCP może poprosić człowieka o dane wejściowe w trakcie wykonywania; wywołania modelu pozostają obowiązkiem aplikacji/dostawcy.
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

## Implementowanie długotrwale działających agentów w MCP — omówienie kodu

Ten przykład korzysta z MCP Python SDK 2.3.0 i Streamable HTTP. Demonstruje powiadomienia o postępie i elicitation; serwer zawiera również magazyn zdarzeń przechowywany w pamięci, aby zilustrować odtwarzanie zdarzeń. Interaktywny klient nie zachowuje identyfikatorów sesji ani nie wznawia działania po ponownym uruchomieniu procesu.

W szczególności implementujemy serwer z dwoma głównymi narzędziami agentowymi:

- **Agent podróży** — symuluje usługę rezerwacji podróży z potwierdzaniem ceny za pomocą elicitation
- **Agent badawczy** — symuluje przepływ pracy związany z badaniami i zgłasza, że nie odpytuje źródeł ani modelu

Oba narzędzia demonstrują aktualizacje postępu. Narzędzie podróżne prosi również o potwierdzenie przez człowieka za pomocą elicitation. Narzędzie badawcze celowo unika próbkowania inicjowanego przez serwer; serwery produkcyjne powinny bezpośrednio wywoływać dostawcę modelu.

### Kluczowe pojęcia implementacyjne

Poniższe sekcje przedstawiają implementację agentów po stronie serwera oraz obsługę hosta po stronie klienta dla każdej z funkcji:

#### Przesyłanie strumieniowe i aktualizacje postępu — stan zadania w czasie rzeczywistym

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

#### Elicitation — proszenie o dane wejściowe użytkownika

Elicitation umożliwia agentom proszenie użytkownika o dane wejściowe w trakcie wykonywania. Jest to niezbędne w przypadku potwierdzeń, wyjaśnień lub zatwierdzeń podczas długotrwałych zadań.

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

#### Wywołania modelu

Narzędzie badawcze w tym przykładzie to demonstracja protokołu, a nie badacz AI: symuluje postęp i wyraźnie informuje, że nie odpytuje źródeł ani modelu. Gdy serwer potrzebuje treści wygenerowanej przez model, powinien bezpośrednio wywołać skonfigurowanego dostawcę. Aktualny przewodnik migracji Agent Framework odradza dodawanie nowych integracji próbkowania MCP inicjowanego przez serwer.

#### Odtwarzanie zdarzeń z użyciem magazynu zdarzeń

Serwer przekazuje `EventStore` do `MCPServer.streamable_http_app`, aby transport mógł odtwarzać zapisane zdarzenia. `SimpleEventStore` znajduje się w pamięci i działa tylko przez czas życia procesu serwera. Klienci SDK 2.x w tym przykładzie nie zachowują identyfikatorów sesji ani nie wznawiają działania po ponownym uruchomieniu procesu klienta.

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

Aplikacja hosta może ponownie się połączyć i zażądać odtworzenia, jeśli zachowała wymagany stan transportu. Ten przykład celowo nie implementuje trwałego zapisywania stanu po stronie klienta; aplikacje produkcyjne powinny korzystać z aktualnego cyklu życia SDK i trwałego magazynu zadań, zamiast kopiować przestarzały wzorzec z plikiem tokenu.

### Organizacja kodu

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

- **`server/server.py`** — serwer MCP z potwierdzaniem rezerwacji podróży, symulowanymi badaniami, aktualizacjami postępu i opcjonalnym magazynem zdarzeń
- **`client/client.py`** — interaktywny klient MCP SDK 2.x korzystający z aktualnych interfejsów API Streamable HTTP, postępu i elicitation
- **`client/long_running_client.py`** — nieinteraktywna demonstracja powiadomień o postępie
- **`server/event_store.py`** — implementacje magazynu zdarzeń w pamięci i SQLite

## Rozszerzanie komunikacji wieloagentowej w MCP

Powyższą implementację można rozszerzyć do systemów wieloagentowych przez zwiększenie inteligencji i zakresu działania aplikacji hosta:

- **Inteligentny podział zadań**: host analizuje złożone żądania użytkownika i dzieli je na podzadania dla różnych wyspecjalizowanych agentów
- **Koordynacja wielu serwerów**: host utrzymuje połączenia z wieloma serwerami MCP, z których każdy udostępnia inne możliwości agentów
- **Zarządzanie stanem zadań**: host śledzi postęp wielu równoczesnych zadań agentów, obsługując zależności i kolejność wykonywania
- **Odporność i ponawianie prób**: host zarządza awariami, implementuje logikę ponawiania prób i przekierowuje zadania, gdy agenci stają się niedostępni
- **Synteza wyników**: host łączy wyniki wielu agentów w spójne rezultaty końcowe

Host ewoluuje z prostego klienta w inteligentny orkiestrator, koordynujący rozproszone możliwości agentów przy zachowaniu tych samych podstaw protokołu MCP.

## Podsumowanie

Narzędzia MCP mogą udostępniać postęp i prosić użytkownika o dane wejściowe, nie przejmując przy tym obowiązków hosta związanych z dostawcą modelu. Należy jawnie zarządzać stanem klienta i serwera oraz używać trwałego magazynu danych, gdy zadanie musi przetrwać ponowne uruchomienie procesu.

## Pierwsze kroki

Chcesz zbudować własny system agent2agent? Wykonaj następujące kroki:

### 1. Uruchom demonstrację

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Dostępne polecenia w trybie interaktywnym:**

- `travel_agent` — rezerwacja podróży z potwierdzeniem ceny za pomocą elicitation
- `research_agent` — symulacja przepływu pracy badawczej (nie są odpytywane źródła ani model)
- `list` — wyświetlenie wszystkich dostępnych narzędzi
- `help` — wyświetlenie szczegółowej pomocy dotyczącej poleceń
- `quit` — zakończenie pracy klienta

Uruchom krótką demonstrację postępu w innym terminalu za pomocą:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Magazyn zdarzeń przechowywany w pamięci zostaje utracony po zatrzymaniu serwera. Przykład nie wznawia działania klienta po ponownym uruchomieniu procesu.

### 2. Poznaj przykład i rozbuduj go

- **Poznaj przykłady**: sprawdź ten [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Dołącz do społeczności**: uczestnicz w dyskusjach o MCP na GitHubie
- **Eksperymentuj**: zacznij od prostego narzędzia i dodaj powiadomienia o postępie, elicitation oraz koordynację wielu agentów

To pokazuje, jak MCP umożliwia inteligentne zachowania agentów, zachowując jednocześnie prostotę opartą na narzędziach.

Ogólnie rzecz biorąc, specyfikacja protokołu MCP szybko ewoluuje; zachęcamy czytelnika do zapoznania się z oficjalną witryną dokumentacji, aby uzyskać najnowsze aktualizacje - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->