# Kujenga Mifumo ya Mawasiliano ya Wakala-kwa-Wakala kwa MCP

> Mfano huu unatumia MCP Python SDK 2.3.0 kuonyesha Streamable HTTP, masasisho ya maendeleo, uombaji wa taarifa kutoka kwa binadamu, na hifadhi ya matukio iliyo kwenye kumbukumbu. Huhifadhi vipindi vya mteja baada ya michakato kuwashwa upya. Uteuzi wa sampuli unaoanzishwa na seva hautumiki; unganisha mtoa huduma wa modeli moja kwa moja seva inapohitaji maudhui yaliyotengenezwa na modeli.

MCP hutoa njia sanifu kwa wapangishaji kuunganishwa na zana na data. Mfano huu unazingatia miundo ya sasa ya SDK ya Streamable HTTP, arifa za maendeleo, na uombaji wa taarifa. Kwa mwongozo wa sasa wa ujumuishaji wa Agent Framework, tazama [mwongozo wa uhamishaji wa MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Mteja wa kujitegemea hutumia `ClientSession` kuonyesha moja kwa moja miito ya mrejesho ya maendeleo na uombaji wa taarifa katika kiwango cha itifaki. Hii ni tofauti na kuingiza kipindi cha kiwango cha chini kwenye zana ya MCP ya Agent Framework; kwa zana za MCP zinazosimamiwa na mfumo, tumia `mcp.Client` mzunguko wa maisha wa kiwango cha juu ulioelezwa kwenye mwongozo wa uhamishaji.

## Wakala/Dhana Potofu kuhusu Zana

Kadiri wasanidi wengi wanavyochunguza zana zenye tabia za kiwakala (zinazoendeshwa kwa muda mrefu, zinaweza kuhitaji ingizo la ziada zinapoendelea kutekelezwa, n.k.), dhana potofu ya kawaida ni kwamba MCP haifai hasa kwa sababu mifano ya awali ya kipengele chake cha zana ililenga miundo rahisi ya ombi na jibu.

Zana za MCP zinaweza kusaidia tabia ya kiwakala inayodumu kwa muda mrefu ikiwa mpangishaji na seva zitatekeleza vipengele husika vya itifaki:

- **Utiririshaji na Matokeo ya Sehemu**: Masasisho ya maendeleo ya wakati halisi wakati wa utekelezaji
- **Uchezaji upya wa matukio**: Seva inaweza kutoa hifadhi ya matukio kwa mitiririko ya kuunganisha tena inayotumika; hifadhi ya mfano huu iko kwenye kumbukumbu na si ya kudumu.
- **Uendelevu wa Data**: Rasilimali zinazoendelea zinaweza kuhifadhi hali ya kazi wakati wa kuwashwa upya kwa seva zinapotumia hifadhi ya kudumu.
- **Muingiliano wa Zamu Nyingi**: Uombaji wa taarifa huwezesha seva kuomba ingizo kutoka kwa binadamu. Kwa maudhui yaliyotengenezwa na modeli, piga simu kwa mtoa huduma moja kwa moja badala ya kuanzisha miunganisho mipya ya uteuzi wa sampuli kutoka kwa seva.

Vipengele hivi vinaweza kuunganishwa ili kuwezesha programu changamano za kiwakala na za mawakala wengi, zote zikitumia itifaki ya MCP.

Kwa marejeo, tutamfafanua wakala kama "zana" inayopatikana kwenye seva ya MCP. Hii inamaanisha kuwepo kwa programu ya mpangishaji inayotekeleza mteja wa MCP, huanzisha kipindi na seva ya MCP, na inaweza kumwita wakala.

## Ni Nini Hufanya Zana ya MCP Iwe ya "Kiwakala"?

Kabla ya kuingia kwenye utekelezaji, hebu tuweke bayana uwezo wa miundombinu unaohitajika kusaidia mawakala wanaofanya kazi kwa muda mrefu.

> Tutamfafanua wakala kama huluki inayoweza kufanya kazi kwa uhuru kwa muda mrefu, na inayoweza kushughulikia kazi changamano ambazo zinaweza kuhitaji mwingiliano mwingi au marekebisho kulingana na mrejesho wa wakati halisi.

### 1. Utiririshaji na Matokeo ya Sehemu

Miundo ya kawaida ya ombi na jibu haifanyi kazi kwa kazi zinazochukua muda mrefu. Mawakala wanahitaji kutoa:

- Masasisho ya maendeleo ya wakati halisi
- Matokeo ya kati

**Usaidizi wa MCP**: Arifa za masasisho ya rasilimali huwezesha kutiririsha matokeo ya sehemu, ingawa hili linahitaji usanifu makini ili kuepuka migongano na modeli ya ombi 1:1 ya JSON-RPC/na jibu.

| Kipengele                    | Matumizi                                                                                                                                                                       | Usaidizi wa MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Masasisho ya Maendeleo ya Wakati Halisi | Mtumiaji anaomba kazi ya kuhamisha msimbo. Wakala hutiririsha maendeleo: "10% - Inachanganua vitegemezi... 25% - Inabadilisha faili za TypeScript... 50% - Inasasisha uingizaji..."          | ✅ Arifa za maendeleo                                                                  |
| Matokeo ya Sehemu            | Kazi ya "Tengeneza kitabu" hutiririsha matokeo ya sehemu, kwa mfano: 1) Muhtasari wa mkondo wa hadithi, 2) Orodha ya sura, 3) Kila sura inapokamilika. Mpangishaji anaweza kukagua, kughairi, au kuelekeza upya katika hatua yoyote. | ✅ Arifa zinaweza "kupanuliwa" ili kujumuisha matokeo ya sehemu; tazama mapendekezo kwenye PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Mchoro 1:</strong> Mchoro huu unaonyesha jinsi wakala wa MCP anavyotiririsha masasisho ya maendeleo ya wakati halisi na matokeo ya sehemu kwenye programu ya mpangishaji wakati wa kazi ya muda mrefu, na kumwezesha mtumiaji kufuatilia utekelezaji kwa wakati halisi.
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

### 2. Uwezo wa Kuendelea Baada ya Kukatika

Mawakala lazima waweze kushughulikia kukatika kwa mtandao kwa ustadi:

- Kuunganisha tena baada ya (mteja) kukatikakatika
- Kuendelea kutoka walipoishia (ujumbe kuwasilishwa tena)

**Usaidizi wa MCP**: Streamable HTTP inaweza kucheza tena matukio yaliyohifadhiwa seva inapotoa hifadhi ya matukio. Hifadhi ya hazina hii `SimpleEventStore` iko kwenye kumbukumbu, kwa hiyo maudhui yake hupotea seva inapositishwa. Mifano ya wateja wa SDK 2.x hapa inashughulikia miunganisho inayotumika; haihifadhi vitambulisho vya vipindi vya mteja wala kuendeleza mchakato wa mteja baada ya kuwashwa upya.

| Kipengele      | Matumizi                                                                                                                                                   | Usaidizi wa MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Uchezaji upya wa matukio | Mteja huunganisha tena wakati seva bado inaendesha na kuomba matukio baada ya kitambulisho cha tukio kilichohifadhiwa. | ✅ Streamable HTTP inaweza kucheza tena matukio hifadhi ya matukio inapowekwa; mfano huu unatumia hifadhi iliyo kwenye kumbukumbu. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Mchoro 2:</strong> Mchoro huu unaonyesha muundo wa uchezaji upya wa matukio upande wa seva. Hifadhi iliyo kwenye kumbukumbu ya mfano huu haiendelei seva inapowashwa upya, na mteja wake hauhifadhi hali ya kipindi.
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

### 3. Uendelevu wa Data

Mawakala wanaofanya kazi kwa muda mrefu wanahitaji hali inayodumu:

- Matokeo yanabaki baada ya seva kuwashwa upya
- Hali inaweza kurejeshwa nje ya mkondo wa kawaida
- Ufuatiliaji wa maendeleo katika vipindi mbalimbali

**Usaidizi wa MCP**: MCP sasa inasaidia aina ya urejeshaji ya kiungo cha Resource kwa miito ya zana. Kwa sasa, muundo mmoja unaowezekana ni kutengeneza zana inayounda rasilimali na mara moja kurejesha kiungo cha rasilimali. Zana inaweza kuendelea kushughulikia kazi hiyo chinichini na kusasisha rasilimali. Kisha mteja anaweza kuchagua kuulizia hali ya rasilimali hii mara kwa mara ili kupata matokeo ya sehemu au kamili (kulingana na masasisho ya rasilimali yanayotolewa na seva) au kujisajili kupokea arifa za masasisho ya rasilimali.

Kizuizi kimoja hapa ni kwamba kuulizia rasilimali mara kwa mara au kujisajili kupokea masasisho kunaweza kutumia rasilimali, na hivyo kuwa na athari kadiri mfumo unavyopanuka. Kuna pendekezo la wazi kutoka kwa jumuiya (linalojumuisha #992) kuchunguza uwezekano wa kujumuisha webhooks au vichochezi ambavyo seva inaweza kutumia kuitaarifu/programu ya mpangishaji wa mteja kuhusu masasisho.

| Kipengele    | Matumizi                                                                                                                                        | Usaidizi wa MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Uendelevu wa Data | Seva inaanguka wakati wa kazi ya kuhamisha data. Matokeo na maendeleo hubaki baada ya kuwashwa upya; mteja anaweza kuangalia hali na kuendelea kutoka kwenye rasilimali endelevu. | ✅ Viungo vya rasilimali vyenye hifadhi endelevu na arifa za hali |

Kwa sasa, muundo wa kawaida ni kutengeneza zana inayounda rasilimali na mara moja kurejesha kiungo cha rasilimali. Zana inaweza kushughulikia kazi hiyo chinichini, kutoa arifa za rasilimali zinazotumika kama masasisho ya maendeleo au kujumuisha matokeo ya sehemu, na kusasisha maudhui ya rasilimali inapohitajika.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Mchoro 3:</strong> Mchoro huu unaonyesha jinsi mawakala wa MCP wanavyotumia rasilimali endelevu na arifa za hali ili kuhakikisha kuwa kazi za muda mrefu zinaendelea hata seva inapowashwa upya, na kuwawezesha wateja kuangalia maendeleo na kupata matokeo hata baada ya hitilafu.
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

### 4. Miingiliano ya Zamu Nyingi

Mawakala mara nyingi huhitaji ingizo la ziada wanapoendelea kutekeleza kazi:

- Ufafanuzi au idhini kutoka kwa binadamu
- Usaidizi wa AI kwa maamuzi changamano
- Marekebisho ya vigezo yanayobadilika

**Usaidizi wa MCP**: Uombaji wa taarifa huwezesha kupata ingizo kutoka kwa binadamu. Mwongozo wa uhamishaji wa Agent Framework unakataza kuanzisha miunganisho mipya ya uteuzi wa sampuli wa MCP kutoka kwa seva; piga simu kwa mtoa huduma wa modeli moja kwa moja kutoka kwenye seva panapohitajika maudhui yaliyotengenezwa na AI.

| Kipengele                 | Matumizi                                                                                                                                     | Usaidizi wa MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Muingiliano wa Zamu Nyingi | Wakala wa kuweka nafasi za safari huomba mtumiaji athibitishe bei kabla ya kukamilisha muamala wa kuweka nafasi. | ✅ Uombaji wa taarifa kwa ingizo la binadamu |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Mchoro 4:</strong> Mchoro huu unaonyesha jinsi seva ya MCP inavyoweza kuomba ingizo kutoka kwa binadamu wakati wa utekelezaji; miito ya modeli inabaki kuwa jukumu la/mtoa huduma wa programu.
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

## Utekelezaji wa Mawakala wa Muda Mrefu kwenye MCP - Muhtasari wa Msimbo

Mfano huu unatumia MCP Python SDK 2.3.0 pamoja na Streamable HTTP. Unaonyesha arifa za maendeleo na uombaji wa taarifa; seva pia inajumuisha hifadhi ya matukio iliyo kwenye kumbukumbu ili kuonyesha uchezaji upya wa matukio. Mteja shirikishi hauhifadhi vitambulisho vya vipindi wala kuendelea baada ya mchakato kuwashwa upya.

Hasa, tunatekeleza seva yenye zana mbili kuu za mawakala:

- **Wakala wa Safari** - Huiga huduma ya kuweka nafasi za safari yenye uthibitishaji wa bei kupitia uombaji wa taarifa
- **Wakala wa Utafiti** - Huiga mchakato wa utafiti na kuripoti kuwa hauulizi vyanzo wala modeli

Zana zote mbili zinaonyesha masasisho ya maendeleo. Zana ya safari pia huomba uthibitisho wa binadamu kupitia uombaji wa taarifa. Zana ya utafiti huepuka kimakusudi uteuzi wa sampuli unaoanzishwa na seva; seva za uzalishaji zinapaswa kupiga simu moja kwa moja kwa mtoa huduma wa modeli.

### Dhana Muhimu za Utekelezaji

Sehemu zifuatazo zinaonyesha utekelezaji wa wakala upande wa seva na ushughulikiaji wa mpangishaji upande wa mteja kwa kila uwezo:

#### Utiririshaji na Masasisho ya Maendeleo - Hali ya Kazi ya Wakati Halisi

Utiririshaji huwezesha mawakala kutoa masasisho ya maendeleo ya wakati halisi wakati wa kazi za muda mrefu, na kuwafahamisha watumiaji kuhusu hali ya kazi na matokeo ya kati.

**Utekelezaji wa Seva (wakala hutuma arifa za maendeleo):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Utekelezaji wa Mteja (mpangishaji hupokea masasisho ya maendeleo):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Uombaji wa Taarifa - Kuomba Ingizo la Mtumiaji

Uombaji wa taarifa huwezesha mawakala kuomba ingizo la mtumiaji wakati wa utekelezaji. Hili ni muhimu kwa uthibitishaji, ufafanuzi, au idhini wakati wa kazi za muda mrefu.

**Utekelezaji wa Seva (wakala huomba uthibitisho):**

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

**Utekelezaji wa Mteja (mpangishaji hutoa mrejesho wa uombaji wa taarifa):**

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

#### Miito ya modeli

Zana ya utafiti katika mfano huu ni onyesho la itifaki, si mtafiti wa AI: huiga maendeleo na kuripoti wazi kuwa haikuuliza vyanzo wala modeli. Seva inapohitaji maudhui yaliyotengenezwa na modeli, piga simu moja kwa moja kwa mtoa huduma wake aliyesanidiwa. Mwongozo wa sasa wa uhamishaji wa Agent Framework unakataza kuanzisha miunganisho mipya ya uteuzi wa sampuli ya MCP kutoka kwa seva.

#### Uchezaji upya wa matukio kwa kutumia hifadhi ya matukio

Seva hupitisha `EventStore` kwa `MCPServer.streamable_http_app` ili usafirishaji uweze kucheza tena matukio yaliyohifadhiwa. `SimpleEventStore` iko kwenye kumbukumbu na hudumu kwa muda ambao mchakato wa seva unaendelea tu. Wateja wa SDK 2.x katika mfano huu hawahifadhi vitambulisho vya vipindi wala kuendelea baada ya mchakato wa mteja kuwashwa upya.

**Utekelezaji wa Hifadhi ya Matukio (seva huhifadhi hali ya kipindi):**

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

Programu ya mpangishaji inaweza kuunganisha tena na kuomba uchezaji upya inapohifadhi hali ya usafirishaji inayohitajika. Mfano huu haujumuishi kimakusudi uhifadhi wa hali upande wa mteja; programu za uzalishaji zinapaswa kutumia mzunguko wa sasa wa maisha wa SDK na hifadhi ya kazi ya kudumu badala ya kunakili muundo wa zamani wa faili za tokeni.

### Mpangilio wa Msimbo

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Mchoro 5:</strong> Usanifu wa mfumo wa wakala unaotumia MCP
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

**Faili Muhimu:**

- **`server/server.py`** - Seva ya MCP yenye uthibitishaji wa safari, utafiti ulioigwa, masasisho ya maendeleo, na hifadhi ya matukio ya hiari
- **`client/client.py`** - Mteja shirikishi wa MCP SDK 2.x wenye API za sasa za Streamable HTTP, maendeleo na uombaji wa taarifa
- **`client/long_running_client.py`** - Onyesho lisilo shirikishi la arifa za maendeleo
- **`server/event_store.py`** - Utekelezaji wa hifadhi ya matukio ya kumbukumbu na SQLite

## Kupanua hadi Mawasiliano ya Mawakala Wengi kwenye MCP

Utekelezaji ulio hapo juu unaweza kupanuliwa hadi mifumo ya mawakala wengi kwa kuboresha akili na wigo wa programu ya mpangishaji:

- **Ugawaji Mahiri wa Kazi**: Mpangishaji huchanganua maombi changamano ya mtumiaji na kuyagawa kuwa kazi ndogo kwa mawakala tofauti waliobobea
- **Uratibu wa Seva Nyingi**: Mpangishaji hudumisha miunganisho na seva nyingi za MCP, kila moja ikitoa uwezo tofauti wa mawakala
- **Usimamizi wa Hali ya Kazi**: Mpangishaji hufuatilia maendeleo katika kazi nyingi za mawakala zinazoendeshwa kwa wakati mmoja, na kushughulikia vitegemezi na mpangilio wa utekelezaji
- **Ustahimilivu na Majaribio Tena**: Mpangishaji hudhibiti hitilafu, hutekeleza mantiki ya kujaribu tena, na kuelekeza upya kazi mawakala wanapokosa kupatikana
- **Uunganishaji wa Matokeo**: Mpangishaji huunganisha matokeo kutoka kwa mawakala wengi kuwa matokeo ya mwisho yenye mshikamano

Mpangishaji hubadilika kutoka mteja rahisi kuwa mratibu mahiri, akiratibu uwezo wa mawakala waliosambazwa huku akidumisha msingi uleule wa itifaki ya MCP.

## Hitimisho

Zana za MCP zinaweza kuonyesha maendeleo na kuomba ingizo la mtumiaji bila kuchukua majukumu ya mpangishaji kuhusu watoa huduma wa modeli. Weka hali ya mteja/na seva wazi, na utumie hifadhi endelevu pale kazi inapohitaji kuendelea baada ya michakato kuwashwa upya.

## Kuanza

Uko tayari kujenga mfumo wako wa agent2agent? Fuata hatua hizi:

### 1. Endesha Onyesho

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Amri zinazopatikana katika hali shirikishi:**

- `travel_agent` - Weka nafasi ya safari kwa uthibitishaji wa bei kupitia uombaji wa taarifa
- `research_agent` - Iga mchakato wa utafiti (hakuna vyanzo wala modeli vinavyoulizwa)
- `list` - Onyesha zana zote zinazopatikana
- `help` - Onyesha msaada wa kina wa amri
- `quit` - Ondoka kwenye mteja

Endesha onyesho fupi la maendeleo kwenye dirisha jingine la terminal ukitumia:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Hifadhi ya matukio iliyo kwenye kumbukumbu hupotea seva inapositishwa. Mfano huu hauendelezi mteja baada ya mchakato kuwashwa upya.

### 2. Chunguza na Panua

- **Chunguza mifano**: Angalia [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Jiunge na jumuiya**: Shiriki katika mijadala ya MCP kwenye GitHub
- **Fanya majaribio**: Anza na zana rahisi, kisha ongeza arifa za maendeleo, uombaji wa taarifa, na uratibu wa mawakala wengi

Hii inaonyesha jinsi MCP inavyowezesha tabia za mawakala wenye akili huku ikidumisha urahisi wa kutumia zana.

Kwa ujumla, maelezo ya itifaki ya MCP yanabadilika kwa kasi; msomaji anahimizwa kutembelea tovuti rasmi ya nyaraka ili kupata masasisho ya hivi karibuni - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->