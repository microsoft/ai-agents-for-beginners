# Pagbuo ng mga Sistema ng Komunikasyon ng Agent-sa-Agent gamit ang MCP

> Ginagamit ng halimbawang ito ang MCP Python SDK 2.3.0 upang ipakita ang Streamable HTTP, mga update sa progreso, elicitation na may pakikilahok ng tao, at isang in-memory na event store. Hindi nito pinananatili ang mga session ng client kapag nag-restart ang proseso. Hindi ginagamit ang sampling na sinisimulan ng server; direktang kumonekta sa isang model provider kapag kailangan ng server ng content na ginawa ng modelo.

Nagbibigay ang MCP ng pamantayang paraan para makakonekta ang mga host sa mga tool at data. Nakatuon ang halimbawang ito sa mga kasalukuyang pattern ng SDK para sa Streamable HTTP, mga notification ng progreso, at elicitation. Para sa kasalukuyang gabay sa integrasyon sa Agent Framework, tingnan ang [gabay sa paglipat ng MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Ginagamit ng standalone client ang `ClientSession` upang direktang ipakita ang mga callback ng progreso at elicitation sa antas ng protocol. Hiwalay ito sa pag-inject ng low-level session sa isang MCP tool ng Agent Framework; para sa mga MCP tool na pinamamahalaan ng framework, gamitin ang high-level na `mcp.Client` life cycle na inilalarawan sa gabay sa paglipat.

## Ang Maling Palagay tungkol sa/Agent at Tool

Habang mas maraming developer ang nag-e-explore ng mga tool na may mga agentic na gawi (tumatakbo nang matagal, maaaring mangailangan ng karagdagang input habang isinasagawa, atbp.), karaniwang maling palagay na hindi angkop ang MCP, pangunahin dahil nakatuon ang mga naunang halimbawa ng primitive na tool nito sa mga simpleng pattern na request-response.

Kayang suportahan ng mga MCP tool ang matagalang gawi ng agent kapag ipinatupad ng host at server ang mga kaugnay na feature ng protocol:

- **Streaming at Bahagyang Resulta**: Mga real-time na update sa progreso habang isinasagawa
- **Pagre-replay ng mga event**: Maaaring magbigay ang server ng event store para sa mga sinusuportahang daloy ng muling pagkonekta; in-memory ang store ng halimbawang ito at hindi ito nananatili.
- **Pagpapanatili**: Kayang panatilihin ng mga resource ang estado ng gawain sa kabila ng mga pag-restart ng server kapag gumagamit ang mga ito ng matibay na storage.
- **Maraming Pag-uusap**: Sa pamamagitan ng elicitation, maaaring humingi ang server ng input mula sa tao. Para sa content na ginawa ng modelo, direktang tumawag sa provider sa halip na magsimula ng mga bagong integrasyon ng sampling na sinisimulan ng server.

Maaaring pagsamahin ang mga feature na ito upang paganahin ang mga kumplikadong agentic at multi-agent na application na pawang naka-deploy sa MCP protocol.

Bilang sanggunian, tatawagin natin ang isang agent na “tool” na available sa isang MCP server. Ipinahihiwatig nito ang pagkakaroon ng host application na nagpapatupad ng MCP client na nagtatatag ng session sa MCP server at nakakatawag sa agent.

## Ano ang Nagiging “Agentic” sa isang MCP Tool?

Bago talakayin ang implementasyon, tukuyin muna natin ang mga kakayahan ng imprastraktura na kailangan upang masuportahan ang mga matagalang agent.

> Ituturing nating agent ang isang entidad na kayang gumana nang nagsasarili sa mahabang panahon, at kayang humawak ng mga kumplikadong gawain na maaaring mangailangan ng maraming pakikipag-ugnayan o pagbabago batay sa real-time na feedback.

### 1. Streaming at Bahagyang Resulta

Hindi angkop ang mga tradisyonal na pattern na request-response para sa mga matagalang gawain. Kailangang makapagbigay ang mga agent ng:

- Mga real-time na update sa progreso
- Mga pansamantalang resulta

**Suporta ng MCP**: Nagbibigay-daan ang mga notification ng resource update sa pag-stream ng mga bahagyang resulta, bagama't nangangailangan ito ng maingat na disenyo upang maiwasan ang mga salungatan sa 1:1 na modelo ng request/at response ng JSON-RPC.

| Feature                    | Gamit                                                                                                                                                                       | Suporta ng MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Mga Real-time na Update sa Progreso | Humihiling ang user ng gawain para ilipat ang codebase. Ini-stream ng agent ang progreso: “10% - Sinusuri ang mga dependency... 25% - Kino-convert ang mga TypeScript file... 50% - Ina-update ang mga import...”          | ✅ Mga notification ng progreso                                                                  |
| Mga Bahagyang Resulta            | Ini-stream ng gawaing “Bumuo ng aklat” ang mga bahagyang resulta, halimbawa, 1) Balangkas ng daloy ng kuwento, 2) Listahan ng mga kabanata, 3) Bawat kabanata kapag nakumpleto. Maaaring siyasatin, kanselahin, o baguhin ng host ang direksiyon sa anumang yugto. | ✅ Maaaring “palawakin” ang mga notification upang magsama ng mga bahagyang resulta; tingnan ang mga panukala sa PR 383 at 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 1:</strong> Ipinapakita ng diagram na ito kung paano ini-stream ng isang MCP agent ang mga real-time na update sa progreso at bahagyang resulta papunta sa host application habang isinasagawa ang isang matagalang gawain, kaya nasusubaybayan ng user ang pagpapatupad nang real time.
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

Dapat maayos na makayanan ng mga agent ang mga pagkaantala sa network:

- Muling kumonekta pagkatapos ng (pagkakadiskonekta ng) client
- Magpatuloy mula sa kung saan huminto (muling paghahatid ng mensahe)

**Suporta ng MCP**: Maaaring i-replay ng Streamable HTTP ang mga nakaimbak na event kapag nagbibigay ang server ng event store. Ang `SimpleEventStore` ng repositoryong ito ay in-memory, kaya nawawala ang laman nito kapag huminto ang server. Sumasaklaw ang mga halimbawa ng client ng SDK 2.x rito sa mga aktibong koneksyon; hindi nila pinananatili ang mga session ID ng client o ipinagpapatuloy ang proseso ng client pagkatapos mag-restart.

| Feature      | Gamit                                                                                                                                                   | Suporta ng MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Pagre-replay ng mga event | Muling kumokonekta ang client habang tumatakbo pa ang server at humihiling ng mga event pagkatapos ng nakaimbak na event ID. | ✅ Maaaring mag-replay ng mga event ang Streamable HTTP kapag naka-configure ang isang event store; in-memory na storage ang ginagamit ng halimbawang ito. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 2:</strong> Ipinapakita ng diagram na ito ang pattern ng pagre-replay ng mga event sa panig ng server. Hindi nananatili ang in-memory na store ng halimbawa pagkatapos mag-restart ang server, at hindi pinananatili ng client nito ang estado ng session.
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

### 3. Pagpapanatili

Nangangailangan ng tuloy-tuloy na estado ang mga matagalang agent:

- Nananatili ang mga resulta pagkatapos mag-restart ang server
- Maaaring kunin ang status sa labas ng banda
- Pagsubaybay sa progreso sa iba’t ibang session

**Suporta ng MCP**: Sinusuportahan na ngayon ng MCP ang uri ng pagbabalik na Resource link para sa mga tawag sa tool. Sa kasalukuyan, isang posibleng pattern ang pagdisenyo ng tool na lumilikha ng resource at agad na nagbabalik ng link ng resource. Maaari pa ring asikasuhin ng tool ang gawain sa background at i-update ang resource. Maaari namang piliin ng client na i-poll ang estado ng resource na ito upang makuha ang bahagya o buong resulta (batay sa mga resource update na ibinibigay ng server) o mag-subscribe sa resource para sa mga notification ng update.

Isang limitasyon nito na maaaring gumamit ng mga resource ang pag-poll sa mga resource o pag-subscribe sa mga update, na may mga epekto kapag malawakan na ang paggamit. May bukas na panukala mula sa komunidad (na kabilang ang #992) pagsisiyasat sa posibilidad na magsama ng mga webhook o trigger na matatawag ng server upang abisuhan ang client/host application tungkol sa mga update.

| Feature    | Gamit                                                                                                                                        | Suporta ng MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Pagpapanatili | Nag-crash ang server habang inililipat ang data. Nananatili ang mga resulta at progreso pagkatapos ng pag-restart; maaaring tingnan ng client ang status at magpatuloy mula sa persistent resource. | ✅ Mga link ng resource na may persistent storage at mga notification ng status |

Sa kasalukuyan, karaniwang pattern ang pagdisenyo ng tool na lumilikha ng resource at agad na nagbabalik ng link ng resource. Maaaring asikasuhin ng tool ang gawain sa background, magpadala ng mga notification ng resource bilang mga update sa progreso o may kasamang bahagyang resulta, at i-update ang content sa resource kung kinakailangan.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 3:</strong> Ipinakikita ng diagram na ito kung paano gumagamit ang mga MCP agent ng mga persistent resource at notification ng status upang matiyak na nananatili ang mga matagalang gawain pagkatapos mag-restart ang server, kaya nasusuri ng mga client ang progreso at nakukuha ang mga resulta kahit pagkatapos ng mga pagkabigo.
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

### 4. Mga Pakikipag-ugnayang Maraming Yugto

Madalas na nangangailangan ng karagdagang input ang mga agent habang isinasagawa ang gawain:

- Paglilinaw o pag-apruba mula sa tao
- Tulong ng AI para sa mga kumplikadong desisyon
- Dinamikong pagbabago ng parameter

**Suporta ng MCP**: Sinusuportahan ng elicitation ang input mula sa tao. Hindi na inirerekomenda ng gabay sa paglipat ng Agent Framework ang mga bagong integrasyon ng sampling na sinisimulan ng server; direktang tawagan ang model provider mula sa server kapag kailangan ng content na ginawa ng AI.

| Feature                 | Gamit                                                                                                                                     | Suporta ng MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Mga Pakikipag-ugnayang Maraming Yugto | Humihingi ng kumpirmasyon sa presyo sa user ang isang travel booking agent bago kumpletuhin ang transaksiyon sa booking. | ✅ Elicitation para sa input mula sa tao |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 4:</strong> Inilalarawan ng diagram na ito kung paano maaaring humingi ang isang MCP server ng input mula sa tao habang isinasagawa ang gawain; nananatiling responsibilidad ng application provider ang mga tawag sa/modelo.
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

## Pagpapatupad ng mga Matagalang Agent sa MCP - Pangkalahatang-ideya ng Code

Ginagamit ng halimbawang ito ang MCP Python SDK 2.3.0 at Streamable HTTP. Ipinakikita nito ang mga notification ng progreso at elicitation; may kasama rin ang server na in-memory na event store upang ipakita ang pagre-replay ng mga event. Hindi pinananatili ng interactive client ang mga session ID o ipinagpapatuloy ang session pagkatapos mag-restart ng proseso.

Partikular na nagpapatupad tayo ng server na may dalawang pangunahing tool ng agent:

- **Travel Agent** - Ginagaya ang isang serbisyo ng travel booking na may kumpirmasyon ng presyo sa pamamagitan ng elicitation
- **Research Agent** - Ginagaya ang isang daloy ng pananaliksik at nag-uulat na hindi ito kumukuha ng impormasyon mula sa mga source o modelo

Ipinakikita ng dalawang tool ang mga update sa progreso. Humihingi rin ang travel tool ng kumpirmasyon ng tao sa pamamagitan ng elicitation. Sadyang hindi gumagamit ng sampling na sinisimulan ng server ang research tool; dapat direktang tawagan ng mga server sa produksyon ang kanilang model provider.

### Mahahalagang Konsepto sa Implementasyon

Ipinakikita ng mga sumusunod na seksyon ang implementasyon ng agent sa panig ng server at ang pangangasiwa ng host sa panig ng client para sa bawat kakayahan:

#### Streaming at mga Update sa Progreso - Real-time na Status ng Gawain

Nagbibigay-daan ang streaming sa mga agent na magbigay ng mga real-time na update sa progreso habang isinasagawa ang mga matagalang gawain, upang malaman ng mga user ang status ng gawain at ang mga pansamantalang resulta.

**Implementasyon ng Server (nagpapadala ang agent ng mga notification ng progreso):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementasyon ng Client (tumatanggap ang host ng mga update sa progreso):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elicitation - Paghingi ng Input ng User

Nagbibigay-daan ang elicitation sa mga agent na humingi ng input ng user habang isinasagawa ang gawain. Mahalaga ito para sa mga kumpirmasyon, paglilinaw, o pag-apruba habang tumatakbo ang mga matagalang gawain.

**Implementasyon ng Server (humihingi ng kumpirmasyon ang agent):**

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

**Implementasyon ng Client (nagbibigay ang host ng callback para sa elicitation):**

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

#### Mga tawag sa modelo

Isang demonstrasyon ng protocol ang research tool sa halimbawang ito, hindi isang AI researcher: ginagaya nito ang progreso at tahasang iniuulat na hindi ito kumonsulta sa mga source o modelo. Kapag nangangailangan ang server ng content na ginawa ng modelo, direktang tawagan ang naka-configure nitong provider. Hindi na inirerekomenda ng kasalukuyang gabay sa paglipat ng Agent Framework ang mga bagong integrasyon ng MCP sampling na sinisimulan ng server.

#### Pagre-replay ng mga event gamit ang event store

Ipinapasa ng server ang isang `EventStore` sa `MCPServer.streamable_http_app` upang ma-replay ng transport ang mga nakaimbak na event. `SimpleEventStore` ay in-memory at tumatagal lamang habang tumatakbo ang proseso ng server. Hindi pinananatili ng mga SDK 2.x client sa halimbawang ito ang mga session ID o ipinagpapatuloy ang session pagkatapos mag-restart ng proseso ng client.

**Implementasyon ng Event Store (pinananatili ng server ang estado ng session):**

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

Maaaring muling kumonekta ang host application at humiling ng replay kapag napapanatili nito ang kinakailangang estado ng transport. Sadyang hindi nagpapatupad ang halimbawang ito ng pagpapanatili ng estado sa panig ng client; dapat gamitin ng mga application sa produksyon ang kasalukuyang life cycle ng SDK at isang matibay na task store sa halip na kopyahin ang lumang pattern ng token-file.

### Organisasyon ng Code

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Larawan 5:</strong> Arkitektura ng sistemang agent na nakabatay sa MCP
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

- **`server/server.py`** - MCP server na may kumpirmasyon para sa travel, ginayang pananaliksik, mga update sa progreso, at opsyonal na pag-iimbak ng mga event
- **`client/client.py`** - Interactive na MCP SDK 2.x client na gumagamit ng kasalukuyang mga API ng Streamable HTTP, progreso, at elicitation
- **`client/long_running_client.py`** - Hindi interactive na demonstrasyon ng notification ng progreso
- **`server/event_store.py`** - Mga implementasyon ng in-memory at SQLite event store

## Pagpapalawak sa Komunikasyong Multi-Agent sa MCP

Maaaring palawakin ang implementasyon sa itaas upang maging mga multi-agent na sistema sa pamamagitan ng pagpapahusay sa katalinuhan at saklaw ng host application:

- **Matalinong Paghahati-hati ng Gawain**: Sinusuri ng host ang mga kumplikadong kahilingan ng user at hinahati ang mga ito sa mga subtask para sa iba’t ibang espesyalisadong agent
- **Koordinasyon ng Maramihang Server**: Pinananatili ng host ang mga koneksyon sa maraming MCP server, na bawat isa ay naglalantad ng magkakaibang kakayahan ng agent
- **Pamamahala sa Estado ng Gawain**: Sinusubaybayan ng host ang progreso sa maraming sabay-sabay na gawain ng agent, at pinangangasiwaan ang mga dependency at pagkakasunod-sunod
- **Katatagan at Muling Pagsubok**: Pinangangasiwaan ng host ang mga pagkabigo, nagpapatupad ng lohika para sa muling pagsubok, at inililipat ang mga gawain kapag hindi available ang mga agent
- **Pagsasama-sama ng mga Resulta**: Pinagsasama ng host ang mga output mula sa maraming agent upang makabuo ng magkakaugnay na pinal na resulta

Nagiging matalinong tagapag-ugnay ang host sa halip na simpleng client, na nag-uugnay sa mga ipinamahaging kakayahan ng agent habang pinananatili ang parehong pundasyon ng MCP protocol.

## Konklusyon

Maaaring maglantad ang mga MCP tool ng progreso at humingi ng input ng user nang hindi inaako ang mga responsibilidad ng host sa model provider. Gawing malinaw ang estado ng client/at server, at gumamit ng matibay na storage kapag kailangang manatili ang gawain pagkatapos mag-restart ng proseso.

## Pagsisimula

Handa ka na bang bumuo ng sarili mong agent2agent system? Sundin ang mga hakbang na ito:

### 1. Patakbuhin ang Demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Mga available na command sa interactive na mode:**

- `travel_agent` - Mag-book ng biyahe at magkumpirma ng presyo sa pamamagitan ng elicitation
- `research_agent` - Gumaya ng daloy ng pananaliksik (hindi kumukuha ng impormasyon mula sa mga source o modelo)
- `list` - Ipakita ang lahat ng available na tool
- `help` - Ipakita ang detalyadong tulong para sa mga command
- `quit` - Lumabas sa client

Patakbuhin ang maikling demo ng progreso sa ibang terminal gamit ang:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Nawawala ang in-memory na event store kapag huminto ang server. Hindi ipinagpapatuloy ng halimbawang ito ang client pagkatapos mag-restart ng proseso.

### 2. Mag-explore at Magpalawak

- **Tingnan ang mga halimbawa**: Tingnan ang [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Sumali sa komunidad**: Makilahok sa mga talakayan tungkol sa MCP sa GitHub
- **Mag-eksperimento**: Magsimula sa isang simpleng tool at magdagdag ng mga notification ng progreso, elicitation, at koordinasyon ng maraming agent

Ipinapakita nito kung paano nagbibigay-daan ang MCP sa matatalinong gawi ng ahente habang pinananatili ang pagiging simple ng mga tool.

Sa kabuuan, mabilis na umuunlad ang espesipikasyon ng protocol ng MCP; hinihikayat ang mambabasa na tingnan ang opisyal na website ng dokumentasyon para sa mga pinakabagong update - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->