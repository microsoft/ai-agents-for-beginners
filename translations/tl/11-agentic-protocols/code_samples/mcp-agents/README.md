# Pagbuo ng mga Sistema ng Komunikasyon ng Ahente-sa-Ahente gamit ang MCP

> Ginagamit ng halimbawang ito ang MCP Python SDK 2.3.0 upang ipakita ang Streamable HTTP, mga update sa progreso, paghingi ng input mula sa tao, at isang event store na nasa memorya. Hindi nito pinananatili ang mga session ng client kapag nag-restart ang proseso. Hindi ginagamit ang sampling na pinasimulan ng server; direktang kumonekta sa isang model provider kapag kailangan ng server ng content na binuo ng modelo.

Nagbibigay ang MCP ng pamantayang paraan para makakonekta ang mga host sa mga tool at data. Nakatuon ang halimbawang ito sa mga kasalukuyang pattern ng SDK para sa Streamable HTTP, mga notification sa progreso, at paghingi ng input. Para sa kasalukuyang gabay sa integrasyon ng Agent Framework, tingnan ang [gabay sa paglipat sa MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Ginagamit ng standalone client ang `ClientSession` upang direktang ipakita ang mga callback sa progreso at paghingi ng input sa antas ng protocol. Hiwalay ito sa pag-inject ng low-level session sa isang MCP tool ng Agent Framework; para sa mga MCP tool na pinamamahalaan ng framework, gamitin ang high-level na lifecycle na `mcp.Client` na inilalarawan sa gabay sa paglipat.

## Maling Pagkakaunawa sa Ahente/Tool

Habang mas maraming developer ang nagsisiyasat ng mga tool na may mga agentic na gawi (matagal tumatakbo, maaaring mangailangan ng karagdagang input habang isinasagawa, atbp.), karaniwang maling pagkaunawa na hindi angkop ang MCP, pangunahin dahil nakatuon ang mga unang halimbawa ng primitive nito para sa mga tool sa mga simpleng pattern ng request-response.

Kayang suportahan ng mga MCP tool ang matagal na tumatakbong gawi ng ahente kapag ipinatupad ng host at server ang mga kaugnay na feature ng protocol:

- **Streaming at mga Bahagyang Resulta**: Mga update sa progreso nang real-time habang isinasagawa
- **Muling pag-play ng mga event**: Maaaring magbigay ang server ng event store para sa mga sinusuportahang daloy ng muling pagkonekta; nasa memorya ang store ng halimbawang ito at hindi ito nananatili.
- **Pagpapanatili ng datos**: Kayang magpanatili ng mga persistent resource ng estado ng gawain sa mga pag-restart ng server kapag sinusuportahan ng durable storage.
- **Maraming palitan ng mensahe**: Nagbibigay-daan ang paghingi ng input sa server na humingi ng input mula sa tao. Para sa content na binuo ng modelo, direktang tumawag sa provider sa halip na magsimula ng mga bagong integrasyon ng sampling na pinasimulan ng server.

Maaaring pagsama-samahin ang mga feature na ito upang makabuo ng mga kumplikadong agentic at multi-agent na application, na lahat ay naka-deploy sa MCP protocol.

Para sa sanggunian, tatawagin nating "tool" ang ahenteng available sa isang MCP server. Ipinahihiwatig nito ang pagkakaroon ng host application na nagpapatupad ng MCP client na nagtatatag ng session sa MCP server at maaaring tumawag sa ahente.

## Ano ang Nagiging Dahilan para Maging "Agentic" ang isang MCP Tool?

Bago talakayin ang pagpapatupad, tukuyin muna natin ang mga kakayahan ng imprastraktura na kailangan upang masuportahan ang mga ahenteng matagal tumatakbo.

> Tutukuyin natin ang ahente bilang isang entidad na kayang gumana nang nagsasarili sa loob ng mahabang panahon, at kayang humawak ng mga kumplikadong gawain na maaaring mangailangan ng maraming pakikipag-ugnayan o pagbabago batay sa feedback na natatanggap nang real-time.

### 1. Streaming at mga Bahagyang Resulta

Hindi angkop ang mga tradisyonal na pattern ng request-response para sa mga gawaing matagal tumakbo. Kailangang makapagbigay ang mga ahente ng:

- Mga update sa progreso nang real-time
- Mga pansamantalang resulta

**Suporta ng MCP**: Nagbibigay-daan ang mga notification sa pag-update ng resource para mag-stream ng mga bahagyang resulta, bagama't kailangan itong planuhin nang maingat upang maiwasan ang mga salungatan sa 1:1 na modelo ng request/response ng JSON-RPC.

| Feature                    | Gamit                                                                                                                                                                       | Suporta ng MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Mga Update sa Progreso nang Real-time | Humihiling ang user ng gawain para mag-migrate ng codebase. Nag-i-stream ang ahente ng progreso: "10% - Sinusuri ang mga dependency... 25% - Kino-convert ang mga TypeScript file... 50% - Ina-update ang mga import..."          | ✅ Mga notification sa progreso                                                                  |
| Mga Bahagyang Resulta            | Nag-i-stream ng mga bahagyang resulta ang gawaing "Bumuo ng aklat", hal., 1) Balangkas ng takbo ng kuwento, 2) Listahan ng mga kabanata, 3) Bawat kabanata kapag nakumpleto. Maaaring suriin, kanselahin, o baguhin ng host ang direksyon sa anumang yugto. | ✅ Maaaring "palawakin" ang mga notification upang magsama ng mga bahagyang resulta; tingnan ang mga proposal sa PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 1:</strong> Ipinapakita ng diagram na ito kung paano nag-i-stream ang isang MCP agent ng mga update sa progreso at bahagyang resulta nang real-time papunta sa host application habang isinasagawa ang isang gawaing matagal tumakbo, upang masubaybayan ng user ang pagpapatupad nang real-time.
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

### 2. Kakayahang Magpatuloy

Kailangang maayos na makahawak ang mga ahente ng mga pagkaantala sa network:

- Muling kumonekta pagkatapos madiskonekta ang (client)
- Magpatuloy mula sa puntong pinaghintuan (muling paghahatid ng mensahe)

**Suporta ng MCP**: Kayang i-replay ng Streamable HTTP ang mga nakaimbak na event kapag nagbibigay ang server ng event store. Nasa memorya ang `SimpleEventStore` ng repositoryong ito, kaya nawawala ang laman nito kapag huminto ang server. Sumasaklaw ang mga halimbawa ng client ng SDK 2.x dito sa mga aktibong koneksyon; hindi nila pinananatili ang mga session ID ng client o ipinagpapatuloy ang proseso ng client pagkatapos mag-restart.

| Feature      | Gamit                                                                                                                                                   | Suporta ng MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Muling pag-play ng mga event | Muling kumokonekta ang isang client habang tumatakbo pa ang server at humihiling ng mga event pagkatapos ng nakaimbak na event ID. | ✅ Kayang i-replay ng Streamable HTTP ang mga event kapag may naka-configure na event store; gumagamit ang halimbawang ito ng imbakan sa memorya. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 2:</strong> Ipinapakita ng diagram na ito ang pattern ng muling pag-play ng mga event sa panig ng server. Hindi nananatili ang store sa memorya ng halimbawa kapag nag-restart ang server, at hindi pinananatili ng client nito ang estado ng session.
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

### 3. Pagpapanatili ng Datos

Nangangailangan ng persistent na estado ang mga ahenteng matagal tumatakbo:

- Nananatili ang mga resulta kahit mag-restart ang server
- Maaaring kunin ang status sa ibang paraan
- Pagsubaybay sa progreso sa iba't ibang session

**Suporta ng MCP**: Sinusuportahan na ngayon ng MCP ang uri ng return na Resource link para sa mga pagtawag sa tool. Sa kasalukuyan, isang posibleng pattern ang pagdisenyo ng tool na lumilikha ng resource at agad na nagbabalik ng resource link. Maaari pa ring ipagpatuloy ng tool ang gawain sa background at i-update ang resource. Maaari namang piliin ng client na paulit-ulit na suriin ang estado ng resource na ito upang makakuha ng mga bahagya o kumpletong resulta (batay sa mga update ng resource na ibinibigay ng server), o mag-subscribe sa resource para makatanggap ng mga notification sa update.

Isang limitasyon dito na maaaring gumamit ng mga resource ang paulit-ulit na pagsuri sa mga ito o pag-subscribe para sa mga update, na may mga epekto sa malawakang paggamit. May bukas na panukala mula sa komunidad (kabilang ang #992) na nagsisiyasat sa posibilidad ng pagsasama ng mga webhook o trigger na maaaring tawagin ng server upang abisuhan ang client/host application tungkol sa mga update.

| Feature    | Gamit                                                                                                                                        | Suporta ng MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Pagpapanatili ng datos | Nagka-crash ang server habang isinasagawa ang gawain sa paglipat ng data. Nananatili ang mga resulta at progreso pagkatapos mag-restart; maaaring tingnan ng client ang status at magpatuloy mula sa persistent resource. | ✅ Mga resource link na may persistent storage at mga notification sa status |

Sa kasalukuyan, karaniwang pattern ang pagdisenyo ng tool na lumilikha ng resource at agad na nagbabalik ng resource link. Maaari nitong ipagpatuloy ang gawain sa background, magpadala ng mga notification sa resource na nagsisilbing mga update sa progreso o naglalaman ng mga bahagyang resulta, at mag-update ng content sa resource kung kinakailangan.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 3:</strong> Ipinapakita ng diagram na ito kung paano gumagamit ang mga MCP agent ng mga persistent resource at notification sa status upang matiyak na nagpapatuloy ang mga gawaing matagal tumakbo kahit mag-restart ang server. Dahil dito, maaaring tingnan ng mga client ang progreso at kunin ang mga resulta kahit matapos ang mga pagkabigo.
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

### 4. Mga Pakikipag-ugnayang Maraming Palitan

Madalas mangailangan ng karagdagang input ang mga ahente habang isinasagawa ang gawain:

- Paglilinaw o pag-apruba ng tao
- Tulong ng AI para sa mga kumplikadong desisyon
- Dinamikong pagbabago ng mga parameter

**Suporta ng MCP**: Sinusuportahan ng paghingi ng input ang pagkuha ng input mula sa tao. Hindi na inirerekomenda ng gabay sa paglipat ng Agent Framework ang mga bagong integrasyon ng sampling na pinasimulan ng server; direktang tawagan ang model provider mula sa server kapag kailangan ng content na binuo ng AI.

| Feature                 | Gamit                                                                                                                                     | Suporta ng MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Mga Pakikipag-ugnayang Maraming Palitan | Humihingi ng kumpirmasyon sa presyo mula sa user ang travel booking agent bago kumpletuhin ang transaksiyon sa pagbu-book. | ✅ Paghingi ng input mula sa tao |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 4:</strong> Ipinapakita ng diagram na ito kung paano maaaring humingi ang MCP server ng input mula sa tao habang isinasagawa ang gawain; nananatiling responsibilidad ng application/provider ang mga pagtawag sa modelo.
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

## Pagpapatupad ng mga Ahenteng Matagal Tumakbo sa MCP - Pangkalahatang-ideya ng Code

Ginagamit ng halimbawang ito ang MCP Python SDK 2.3.0 kasama ang Streamable HTTP. Ipinapakita nito ang mga notification sa progreso at paghingi ng input; mayroon ding event store sa memorya ang server upang ipakita ang muling pag-play ng mga event. Hindi pinananatili ng interactive client ang mga session ID o nagpapatuloy pagkatapos mag-restart ng proseso.

Partikular na ipinapatupad natin ang isang server na may dalawang pangunahing tool ng ahente:

- **Travel Agent** - Ginagaya ang serbisyo ng pagbu-book ng biyahe na humihingi ng kumpirmasyon sa presyo
- **Research Agent** - Ginagaya ang daloy ng pananaliksik at nag-uulat na hindi ito nagtatanong sa mga source o modelo

Ipinapakita ng dalawang tool ang mga update sa progreso. Humihingi rin ang travel tool ng kumpirmasyon mula sa tao sa pamamagitan ng paghingi ng input. Sadyang iniiwasan ng research tool ang sampling na pinasimulan ng server; dapat direktang tawagan ng mga production server ang kanilang model provider.

### Mahahalagang Konsepto sa Pagpapatupad

Ipinapakita ng mga sumusunod na seksyon ang pagpapatupad ng ahente sa panig ng server at ang pangangasiwa ng host sa panig ng client para sa bawat kakayahan:

#### Streaming at mga Update sa Progreso - Status ng Gawain nang Real-time

Nagbibigay-daan ang streaming sa mga ahente na magbigay ng mga update sa progreso nang real-time habang isinasagawa ang mga gawaing matagal tumakbo, upang malaman ng mga user ang status ng gawain at mga pansamantalang resulta.

**Pagpapatupad sa Server (nagpapadala ang ahente ng mga notification sa progreso):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Pagpapatupad sa Client (tumatanggap ang host ng mga update sa progreso):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Paghingi ng Input - Paghiling ng Input mula sa User

Nagbibigay-daan ang paghingi ng input sa mga ahente na humingi ng input mula sa user habang isinasagawa ang gawain. Mahalaga ito para sa mga kumpirmasyon, paglilinaw, o pag-apruba habang isinasagawa ang mga gawaing matagal tumakbo.

**Pagpapatupad sa Server (humihingi ng kumpirmasyon ang ahente):**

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

**Pagpapatupad sa Client (nagbibigay ang host ng callback para sa paghingi ng input):**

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

#### Mga pagtawag sa modelo

Ang research tool sa halimbawang ito ay pagpapakita ng protocol, hindi AI researcher: ginagaya nito ang progreso at tahasang iniuulat na hindi ito nagtanong sa mga source o modelo. Kapag kailangan ng server ng content na binuo ng modelo, direktang tawagan ang naka-configure nitong provider. Hindi na inirerekomenda ng kasalukuyang gabay sa paglipat ng Agent Framework ang mga bagong integrasyon ng MCP sampling na pinasimulan ng server.

#### Muling pag-play ng mga event gamit ang event store

Ipinapasa ng server ang `EventStore` sa `MCPServer.streamable_http_app` upang mai-replay ng transport ang mga nakaimbak na event. Nasa memorya ang `SimpleEventStore` at tumatagal lamang habang tumatakbo ang proseso ng server. Hindi pinananatili ng mga client ng SDK 2.x sa halimbawang ito ang mga session ID o nagpapatuloy pagkatapos mag-restart ng proseso ng client.

**Pagpapatupad ng Event Store (pinananatili ng server ang estado ng session):**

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

Maaaring muling kumonekta ang host application at humiling ng muling pag-play kapag pinananatili nito ang kinakailangang estado ng transport. Sadyang hindi ipinapatupad ng halimbawang ito ang pagpapanatili ng estado sa panig ng client; dapat gumamit ang mga production application ng kasalukuyang lifecycle ng SDK at durable task store sa halip na kopyahin ang dating pattern ng token file.

### Pagkakaayos ng Code

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 5:</strong> Arkitektura ng sistemang ahenteng batay sa MCP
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

**Mahahalagang File:**

- **`server/server.py`** - MCP server na may kumpirmasyon sa pagbiyahe, ginagayang pananaliksik, mga update sa progreso, at opsyonal na pag-iimbak ng event
- **`client/client.py`** - Interactive na MCP SDK 2.x client na gumagamit ng kasalukuyang mga API para sa Streamable HTTP, progreso, at paghingi ng input
- **`client/long_running_client.py`** - Demo ng mga notification sa progreso na hindi interactive
- **`server/event_store.py`** - Mga implementasyon ng event store na nasa memorya at SQLite

## Pagpapalawak sa Komunikasyon ng Maramihang Ahente sa MCP

Maaaring palawakin ang implementasyon sa itaas para sa mga multi-agent system sa pamamagitan ng pagpapahusay sa katalinuhan at saklaw ng host application:

- **Matalinong Pagbubuo ng mga Subgawain**: Sinusuri ng host ang mga kumplikadong kahilingan ng user at hinahati ang mga ito sa mga subgawain para sa iba't ibang espesyalisadong ahente
- **Koordinasyon ng Maramihang Server**: Pinananatili ng host ang mga koneksyon sa maraming MCP server, na bawat isa ay naglalantad ng magkakaibang kakayahan ng ahente
- **Pamamahala sa Estado ng Gawain**: Sinusubaybayan ng host ang progreso ng maraming sabay-sabay na gawain ng ahente, at pinangangasiwaan ang mga dependency at pagkakasunod-sunod
- **Katatagan at mga Muling Pagsubok**: Pinangangasiwaan ng host ang mga pagkabigo, nagpapatupad ng lohika sa muling pagsubok, at inililipat ang mga gawain kapag hindi available ang mga ahente
- **Pagsasama-sama ng mga Resulta**: Pinagsasama ng host ang mga output mula sa maraming ahente upang makabuo ng magkakaugnay na panghuling resulta

Nagbabago ang host mula sa isang simpleng client tungo sa isang matalinong tagapag-ugnay, na nagko-coordinate ng mga ipinamahaging kakayahan ng ahente habang pinananatili ang parehong pundasyon ng MCP protocol.

## Konklusyon

Kayang maglantad ng progreso at humingi ng input ng user ang mga MCP tool nang hindi inaako ang mga responsibilidad ng host sa model provider. Gawing tahasan ang estado ng client/server, at gumamit ng durable storage kapag kailangang manatili ang isang gawain kahit mag-restart ang proseso.

## Pagsisimula

Handa ka na bang bumuo ng sarili mong agent2agent system? Sundin ang mga hakbang na ito:

### 1. Patakbuhin ang Demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Mga available na command sa interactive mode:**

- `travel_agent` - Mag-book ng biyahe na may kumpirmasyon sa presyo sa pamamagitan ng paghingi ng input
- `research_agent` - Gayahin ang daloy ng pananaliksik (walang source o modelong tinatanong)
- `list` - Ipakita ang lahat ng available na tool
- `help` - Ipakita ang detalyadong tulong sa mga command
- `quit` - Isara ang client

Patakbuhin ang maikling demo ng progreso sa ibang terminal gamit ang:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Nawawala ang event store na nasa memorya kapag huminto ang server. Hindi ipinagpapatuloy ng halimbawang ito ang client pagkatapos mag-restart ng proseso.

### 2. Siyasatin at Palawakin

- **Siyasatin ang mga halimbawa**: Tingnan ang [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Sumali sa komunidad**: Makilahok sa mga talakayan tungkol sa MCP sa GitHub
- **Mag-eksperimento**: Magsimula sa isang simpleng tool at magdagdag ng mga notification sa progreso, paghingi ng input, at koordinasyon ng maraming ahente

Ipinapakita nito kung paano pinapagana ng MCP ang matatalinong gawi ng ahente habang pinananatili ang pagiging simple na nakabatay sa mga tool.

Sa kabuuan, mabilis na umuunlad ang espesipikasyon ng protocol ng MCP; hinihikayat ang mambabasa na suriin ang opisyal na website ng dokumentasyon para sa mga pinakabagong update - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->