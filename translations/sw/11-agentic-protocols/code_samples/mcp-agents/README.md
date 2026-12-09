# Kujenga Mifumo ya Mawasiliano ya Wakala-kwa-Wakala kwa kutumia MCP

> Mfano huu unatumia MCP Python SDK 2.3.0 kuonyesha Streamable HTTP, masasisho ya maendeleo, uombaji wa taarifa kutoka kwa binadamu, na hifadhi ya matukio iliyo kwenye kumbukumbu. Haihifadhi vipindi vya mteja baada ya michakato kuwashwa upya. Sampuli iliyoanzishwa na seva haitumiki; unganisha mtoa huduma wa modeli moja kwa moja wakati seva inahitaji maudhui yanayozalishwa na modeli.

MCP hutoa njia sanifu kwa wapangishi kuunganishwa na zana na data. Sampuli hii inalenga mifumo ya sasa ya SDK ya Streamable HTTP, arifa za maendeleo, na uombaji wa taarifa. Kwa mwongozo wa sasa wa ujumuishaji wa Agent Framework, tazama [mwongozo wa uhamishaji wa MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Mteja huru anatumia `ClientSession` kuonyesha moja kwa moja miito ya mrejesho ya maendeleo na uombaji wa taarifa katika kiwango cha itifaki. Hii ni tofauti na kuingiza kipindi cha kiwango cha chini kwenye zana ya MCP ya Agent Framework; kwa zana za MCP zinazosimamiwa na mfumo, tumia mzunguko wa maisha wa kiwango cha juu wa `mcp.Client` ulioelezwa kwenye mwongozo wa uhamishaji.

## Dhana Potofu Kuhusu Wakala/Zana

Kadiri watengenezaji wengi zaidi wanavyochunguza zana zenye tabia za kiwakala (huendeshwa kwa muda mrefu, huenda zikahitaji ingizo la ziada wakati wa utekelezaji, n.k.), dhana potofu ya kawaida ni kwamba MCP haifai, hasa kwa sababu mifano ya awali ya kipengele cha zana zake ililenga mifumo rahisi ya ombi-jibu.

Zana za MCP zinaweza kusaidia tabia za wakala zinazotekelezwa kwa muda mrefu ikiwa mpangishi na seva zitatekeleza vipengele husika vya itifaki:

- **Utiririshaji na Matokeo ya Sehemu**: Masasisho ya maendeleo ya wakati halisi wakati wa utekelezaji
- **Uchezaji upya wa matukio**: Seva inaweza kutoa hifadhi ya matukio kwa mtiririko wa uunganishaji upya unaotumika; hifadhi ya sampuli hii iko kwenye kumbukumbu na si ya kudumu.
- **Uendelevu**: Rasilimali za kudumu zinaweza kuhifadhi hali ya kazi katika kuwashwa upya kwa seva zinapotegemezwa na hifadhi ya kudumu.
- **Mizunguko mingi ya mazungumzo**: Uombaji wa taarifa huruhusu seva kuomba ingizo kutoka kwa binadamu. Kwa maudhui yanayozalishwa na modeli, ita mtoa huduma moja kwa moja badala ya kuanzisha miunganisho mipya ya sampuli iliyoanzishwa na seva.

Vipengele hivi vinaweza kuunganishwa ili kuwezesha programu changamano za kiwakala na za mawakala wengi, zote zikitumwa kwenye itifaki ya MCP.

Kwa marejeleo, tutauita wakala "zana" inayopatikana kwenye seva ya MCP. Hii inamaanisha kuwepo kwa programu pangishi inayotekeleza mteja wa MCP, ambayo huanzisha kipindi na seva ya MCP na inaweza kuiita wakala.

## Ni Nini Hufanya Zana ya MCP Iwe ya "Kiwakala"?

Kabla ya kuingia kwenye utekelezaji, hebu tubainishe uwezo wa miundombinu unaohitajika ili kusaidia mawakala wanaotekelezwa kwa muda mrefu.

> Tutafafanua wakala kama huluki inayoweza kufanya kazi kwa uhuru kwa muda mrefu, na inayoweza kushughulikia kazi changamano zinazoweza kuhitaji mwingiliano au marekebisho mengi kulingana na mrejesho wa wakati halisi.

### 1. Utiririshaji na Matokeo ya Sehemu

Mifumo ya kawaida ya ombi-jibu haifai kwa kazi zinazotekelezwa kwa muda mrefu. Mawakala wanahitaji kutoa:

- Masasisho ya maendeleo ya wakati halisi
- Matokeo ya kati

**Usaidizi wa MCP**: Arifa za masasisho ya rasilimali huwezesha kutiririsha matokeo ya sehemu, ingawa hili linahitaji usanifu makini ili kuepuka migongano na muundo wa ombi/jibu wa JSON-RPC wa 1:1.

| Kipengele                    | Matumizi                                                                                                                                                                       | Usaidizi wa MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Masasisho ya Maendeleo ya Wakati Halisi | Mtumiaji anaomba kazi ya kuhamisha codebase. Wakala hutiririsha maendeleo: "10% - Inachanganua vitegemezi... 25% - Inabadilisha faili za TypeScript... 50% - Inasasisha uingizaji..."          | ✅ Arifa za maendeleo                                                                  |
| Matokeo ya Sehemu            | Kazi ya "Tengeneza kitabu" hutiririsha matokeo ya sehemu, k.m., 1) Muhtasari wa mtiririko wa hadithi, 2) Orodha ya sura, 3) Kila sura inapokamilika. Mpangishi anaweza kukagua, kughairi, au kuelekeza upya katika hatua yoyote. | ✅ Arifa zinaweza "kuongezwa" ili kujumuisha matokeo ya sehemu; tazama mapendekezo kwenye PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Mchoro 1:</strong> Mchoro huu unaonyesha jinsi wakala wa MCP hutiririsha masasisho ya maendeleo ya wakati halisi na matokeo ya sehemu kwa programu pangishi wakati wa kazi inayotekelezwa kwa muda mrefu, na kumwezesha mtumiaji kufuatilia utekelezaji kwa wakati halisi.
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

### 2. Uwezo wa Kuendelea

Mawakala lazima washughulikie kukatizwa kwa mtandao kwa njia thabiti:

- Kuunganisha upya baada ya kukatika kwa muunganisho wa (mteja)
- Kuendelea pale walipoishia (utoaji upya wa ujumbe)

**Usaidizi wa MCP**: Streamable HTTP inaweza kucheza upya matukio yaliyohifadhiwa ikiwa seva itatoa hifadhi ya matukio. `SimpleEventStore` ya hazina hii iko kwenye kumbukumbu, kwa hivyo yaliyomo hupotea seva inaposimama. Mifano ya wateja ya SDK 2.x hapa inashughulikia miunganisho inayotumika; haihifadhi vitambulisho vya vipindi vya mteja wala kuendelea na mchakato wa mteja baada ya kuwashwa upya.

| Kipengele      | Matumizi                                                                                                                                                   | Usaidizi wa MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Uchezaji upya wa matukio | Mteja huunganisha upya wakati seva bado inaendesha na kuomba matukio baada ya kitambulisho cha tukio kilichohifadhiwa. | ✅ Streamable HTTP inaweza kucheza upya matukio hifadhi ya matukio inapowekwa; sampuli hii hutumia hifadhi ya kumbukumbu. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Mchoro 2:</strong> Mchoro huu unaonyesha muundo wa uchezaji upya wa matukio upande wa seva. Hifadhi ya kumbukumbu ya sampuli haihifadhi data baada ya seva kuwashwa upya, na mteja wake hauhifadhi hali ya kipindi.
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

### 3. Uendelevu

Mawakala wanaotekelezwa kwa muda mrefu wanahitaji hali ya kudumu:

- Matokeo hudumu seva inapowashwa upya
- Hali inaweza kupatikana nje ya mkondo wa kawaida
- Ufuatiliaji wa maendeleo katika vipindi mbalimbali

**Usaidizi wa MCP**: Sasa MCP inasaidia aina ya marejesho ya kiungo cha Rasilimali kwa miito ya zana. Kwa sasa, muundo unaowezekana ni kubuni zana inayounda rasilimali na kurudisha kiungo cha rasilimali mara moja. Zana inaweza kuendelea kushughulikia kazi hiyo chinichini na kusasisha rasilimali. Kisha, mteja anaweza kuchagua kupiga kura ili kuangalia hali ya rasilimali hii na kupata matokeo ya sehemu au kamili (kutegemea masasisho ya rasilimali yanayotolewa na seva), au kujisajili kupokea arifa za masasisho ya rasilimali.

Kizuizi kimoja hapa ni kwamba kupiga kura kwa rasilimali au kujisajili kupokea masasisho kunaweza kutumia rasilimali nyingi, hasa kwa kiwango kikubwa. Kuna pendekezo la wazi la jumuiya (linalojumuisha #992) linalochunguza uwezekano wa kujumuisha webhook au vichochezi ambavyo seva inaweza kuita ili kuarifu mteja/programu pangishi kuhusu masasisho.

| Kipengele    | Matumizi                                                                                                                                        | Usaidizi wa MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Uendelevu | Seva inaanguka wakati wa kazi ya kuhamisha data. Matokeo na maendeleo hudumu baada ya kuwasha upya, mteja anaweza kuangalia hali na kuendelea kutoka kwenye rasilimali ya kudumu. | ✅ Viungo vya rasilimali vyenye hifadhi ya kudumu na arifa za hali |

Kwa sasa, muundo wa kawaida ni kubuni zana inayounda rasilimali na kurudisha kiungo cha rasilimali mara moja. Zana inaweza kushughulikia kazi hiyo chinichini, kutuma arifa za rasilimali zinazotumika kama masasisho ya maendeleo au kujumuisha matokeo ya sehemu, na kusasisha maudhui kwenye rasilimali inapohitajika.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Mchoro 3:</strong> Mchoro huu unaonyesha jinsi mawakala wa MCP hutumia rasilimali za kudumu na arifa za hali kuhakikisha kuwa kazi zinazotekelezwa kwa muda mrefu hudumu baada ya seva kuwashwa upya, na kuwaruhusu wateja kuangalia maendeleo na kupata matokeo hata baada ya hitilafu.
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

### 4. Mwingiliano wa Mizunguko Mingi

Mara nyingi mawakala huhitaji ingizo la ziada wakati wa utekelezaji:

- Ufafanuzi au idhini kutoka kwa binadamu
- Usaidizi wa AI kwa maamuzi changamano
- Marekebisho ya vigezo kwa nguvu

**Usaidizi wa MCP**: Uombaji wa taarifa unasaidia kupata ingizo kutoka kwa binadamu. Mwongozo wa uhamishaji wa Agent Framework unapendekeza kutoanzisha miunganisho mipya ya sampuli ya MCP iliyoanzishwa na seva; ita mtoa huduma wa modeli moja kwa moja kutoka kwa seva wakati maudhui yanayozalishwa na AI yanapohitajika.

| Kipengele                 | Matumizi                                                                                                                                     | Usaidizi wa MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Mwingiliano wa Mizunguko Mingi | Wakala wa kuweka nafasi za safari huomba mtumiaji athibitishe bei kabla ya kukamilisha shughuli ya kuweka nafasi. | ✅ Uombaji wa taarifa kwa ingizo kutoka kwa binadamu |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Mchoro 4:</strong> Mchoro huu unaonyesha jinsi seva ya MCP inavyoweza kuomba ingizo kutoka kwa binadamu wakati wa utekelezaji; miito ya modeli inabaki kuwa jukumu la programu/mtoa huduma.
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

## Utekelezaji wa Mawakala Wanaotekelezwa kwa Muda Mrefu kwenye MCP - Muhtasari wa Msimbo

Sampuli hii hutumia MCP Python SDK 2.3.0 pamoja na Streamable HTTP. Inaonyesha arifa za maendeleo na uombaji wa taarifa; seva pia inajumuisha hifadhi ya matukio iliyo kwenye kumbukumbu ili kuonyesha uchezaji upya wa matukio. Mteja shirikishi hauhifadhi vitambulisho vya vipindi wala kuendelea baada ya mchakato kuwashwa upya.

Hasa, tunatekeleza seva yenye zana mbili kuu za wakala:

- **Wakala wa Usafiri** - Huiga huduma ya kuweka nafasi za safari yenye uthibitishaji wa bei kupitia uombaji wa taarifa
- **Wakala wa Utafiti** - Huiga mtiririko wa kazi ya utafiti na kuripoti kuwa hauulizi vyanzo au modeli

Zana zote mbili zinaonyesha masasisho ya maendeleo. Zana ya usafiri pia huomba uthibitisho kutoka kwa binadamu kupitia uombaji wa taarifa. Zana ya utafiti huepuka kwa makusudi sampuli iliyoanzishwa na seva; seva za uzalishaji zinapaswa kuita mtoa huduma wao wa modeli moja kwa moja.

### Dhana Muhimu za Utekelezaji

Sehemu zifuatazo zinaonyesha utekelezaji wa wakala upande wa seva na ushughulikiaji wa mpangishi upande wa mteja kwa kila uwezo:

#### Utiririshaji na Masasisho ya Maendeleo - Hali ya Kazi ya Wakati Halisi

Utiririshaji huwawezesha mawakala kutoa masasisho ya maendeleo ya wakati halisi wakati wa kazi zinazotekelezwa kwa muda mrefu, na kuwafahamisha watumiaji kuhusu hali ya kazi na matokeo ya kati.

**Utekelezaji wa Seva (wakala hutuma arifa za maendeleo):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Utekelezaji wa Mteja (mpangishi hupokea masasisho ya maendeleo):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Uombaji wa Taarifa - Kuomba Ingizo la Mtumiaji

Uombaji wa taarifa huwawezesha mawakala kuomba ingizo la mtumiaji wakati wa utekelezaji. Hili ni muhimu kwa uthibitisho, ufafanuzi au idhini wakati wa kazi zinazotekelezwa kwa muda mrefu.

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

**Utekelezaji wa Mteja (mpangishi hutoa mrejesho wa uombaji wa taarifa):**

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

Zana ya utafiti katika sampuli hii ni onyesho la itifaki, si mtafiti wa AI: huiga maendeleo na kuripoti wazi kuwa haikuuliza vyanzo au modeli. Seva inapohitaji maudhui yanayozalishwa na modeli, ita mtoa huduma wake aliyesanidiwa moja kwa moja. Mwongozo wa sasa wa uhamishaji wa Agent Framework unapendekeza kutoanzisha miunganisho mipya ya sampuli ya MCP iliyoanzishwa na seva.

#### Uchezaji upya wa matukio kwa kutumia hifadhi ya matukio

Seva hupitisha `EventStore` kwa `MCPServer.streamable_http_app` ili usafirishaji uweze kucheza upya matukio yaliyohifadhiwa. `SimpleEventStore` iko kwenye kumbukumbu na hudumu kwa kipindi cha mchakato wa seva pekee. Wateja wa SDK 2.x katika sampuli hii hawahifadhi vitambulisho vya vipindi wala kuendelea baada ya mchakato wa mteja kuwashwa upya.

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

Programu pangishi inaweza kuunganisha upya na kuomba uchezaji upya ikiwa itahifadhi hali ya usafirishaji inayohitajika. Sampuli hii haitekelezi kwa makusudi uhifadhi wa hali upande wa mteja; programu za uzalishaji zinapaswa kutumia mzunguko wa sasa wa maisha wa SDK na hifadhi ya kudumu ya kazi badala ya kunakili muundo wa zamani wa faili ya tokeni.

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

- **`server/server.py`** - Seva ya MCP yenye uthibitisho wa usafiri, utafiti ulioigwa, masasisho ya maendeleo, na hifadhi ya hiari ya matukio
- **`client/client.py`** - Mteja shirikishi wa MCP SDK 2.x mwenye API za sasa za Streamable HTTP, maendeleo na uombaji wa taarifa
- **`client/long_running_client.py`** - Onyesho lisilo shirikishi la arifa za maendeleo
- **`server/event_store.py`** - Utekelezaji wa hifadhi ya matukio ya kumbukumbu na SQLite

## Kupanua hadi Mawasiliano ya Mawakala Wengi kwenye MCP

Utekelezaji ulio hapo juu unaweza kupanuliwa hadi mifumo ya mawakala wengi kwa kuimarisha akili na wigo wa programu pangishi:

- **Mgawanyo Akili wa Kazi**: Mpangishi huchanganua maombi changamano ya mtumiaji na kuyagawanya katika kazi ndogo kwa mawakala maalumu tofauti
- **Uratibu wa Seva Nyingi**: Mpangishi hudumisha miunganisho kwa seva nyingi za MCP, kila moja ikifichua uwezo tofauti wa mawakala
- **Usimamizi wa Hali ya Kazi**: Mpangishi hufuatilia maendeleo katika kazi nyingi za wakala zinazoendeshwa sambamba, na kushughulikia vitegemezi na mpangilio
- **Ustahimilivu na Majaribio Upya**: Mpangishi hudhibiti hitilafu, hutekeleza mantiki ya kujaribu tena, na kuelekeza upya kazi mawakala wanapokosekana
- **Uchanganuzi wa Matokeo**: Mpangishi huunganisha matokeo kutoka kwa mawakala wengi kuwa matokeo ya mwisho yaliyo thabiti

Mpangishi hubadilika kutoka kwa mteja rahisi na kuwa mratibu mahiri, akiratibu uwezo wa mawakala wanaosambazwa huku akidumisha msingi uleule wa itifaki ya MCP.

## Hitimisho

Zana za MCP zinaweza kufichua maendeleo na kuomba ingizo la mtumiaji bila kuchukua majukumu ya mpangishi kuhusu mtoa huduma wa modeli. Weka hali ya mteja/seva wazi, na utumie hifadhi ya kudumu wakati kazi inapaswa kuendelea baada ya michakato kuwashwa upya.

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

- `travel_agent` - Weka nafasi ya safari kwa uthibitisho wa bei kupitia uombaji wa taarifa
- `research_agent` - Iga mtiririko wa kazi ya utafiti (hakuna vyanzo au modeli vinavyoulizwa)
- `list` - Onyesha zana zote zinazopatikana
- `help` - Onyesha usaidizi wa kina wa amri
- `quit` - Ondoka kwenye mteja

Endesha onyesho fupi la maendeleo kwenye kituo kingine kwa:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Hifadhi ya matukio iliyo kwenye kumbukumbu hupotea seva inaposimama. Sampuli hii haiendelei na mteja baada ya mchakato kuwashwa upya.

### 2. Chunguza na Panua

- **Chunguza mifano**: Tazama [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Jiunge na jumuiya**: Shiriki katika mijadala ya MCP kwenye GitHub
- **Fanya majaribio**: Anza na zana rahisi na uongeze arifa za maendeleo, uombaji wa taarifa, na uratibu wa mawakala wengi

Hii inaonyesha jinsi MCP inavyowezesha tabia za mawakala wenye akili huku ikidumisha urahisi unaotegemea zana.

Kwa ujumla, vipimo vya itifaki ya MCP vinabadilika kwa kasi; msomaji anahimizwa kupitia tovuti rasmi ya nyaraka ili kupata masasisho ya hivi karibuni zaidi - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->