# Agenttien välisten viestintäjärjestelmien rakentaminen MCP:n avulla

> Tässä esimerkissä käytetään MCP Python SDK:n versiota 2.3.0 Streamable HTTP:n, edistymispäivitysten, ihmisen antaman syötteen pyytämisen ja muistissa olevan tapahtumavaraston esittelyyn. Asiakasistuntoja ei säilytetä prosessin uudelleenkäynnistysten yli. Palvelimen käynnistämää näytteenottoa ei käytetä; yhdistä mallipalveluntarjoaja suoraan, kun palvelin tarvitsee mallin tuottamaa sisältöä.

MCP tarjoaa vakiotavan, jolla isännät voivat muodostaa yhteyden työkaluihin ja tietoihin. Tässä esimerkissä keskitytään SDK:n nykyisiin käytäntöihin Streamable HTTP:n, edistymisilmoitusten ja ihmisen antaman syötteen pyytämisen osalta. Katso nykyiset Agent Framework -integrointiohjeet [MCP SDK 2.x -siirtymisoppaasta](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Itsenäinen asiakas käyttää `ClientSession`-ominaisuutta protokollatason edistymisen ja ihmisen antaman syötteen pyytämisen takaisinkutsujen suorassa esittelyssä. Tämä on erillään matalan tason istunnon välittämisestä Agent Frameworkin MCP-työkalulle; kehysympäristön hallinnoimille MCP-työkaluille käytä siirtymisoppaassa kuvattua korkean tason `mcp.Client`-elinkaarta.

## Väärinkäsitys agenteista ja työkaluista

Kun yhä useammat kehittäjät tutustuvat agenttimaisia toimintoja sisältäviin työkaluihin (ne toimivat pitkiä aikoja, saattavat tarvita lisäsyötettä suorituksen aikana jne.), yleinen väärinkäsitys on, ettei MCP sovellu tähän lähinnä siksi, että työkalujen primitiivin varhaiset esimerkit keskittyivät yksinkertaisiin pyyntö-vastaus-malleihin.

MCP-työkalut voivat tukea pitkäkestoista agenttimaista toimintaa, kun isäntä ja palvelin toteuttavat asiaankuuluvat protokollaominaisuudet:

- **Suoratoisto ja osittaiset tulokset**: Reaaliaikaiset edistymispäivitykset suorituksen aikana
- **Tapahtumien toisto**: Palvelin voi tarjota tapahtumavaraston tuetuille yhteyden uudelleenmuodostustilanteille; tämän esimerkin varasto on muistissa, eikä se ole pysyvä.
- **Pysyvyys**: Pysyvät resurssit voivat säilyttää tehtävän tilan palvelimen uudelleenkäynnistysten yli, kun niiden taustalla on pysyvä tallennustila.
- **Monivaiheisuus**: Ihmisen antaman syötteen pyytämisen avulla palvelin voi pyytää ihmiseltä syötettä. Mallin tuottamaa sisältöä varten kutsu palveluntarjoajaa suoraan sen sijaan, että aloittaisit uusia palvelimen käynnistämiä näytteenottointegraatioita.

Näitä ominaisuuksia voidaan yhdistellä monimutkaisten agenttimaisten ja moniagenttisovellusten toteuttamiseksi, ja ne kaikki voidaan ottaa käyttöön MCP-protokollassa.

Käytämme tässä oppaassa agentista nimitystä ”työkalu”, joka on käytettävissä MCP-palvelimella. Tämä edellyttää isäntäsovellusta, joka toteuttaa MCP-asiakkaan, muodostaa istunnon MCP-palvelimen kanssa ja voi kutsua agenttia.

## Mikä tekee MCP-työkalusta ”agenttimaisen”?

Ennen toteutuksen käsittelyä selvitetään, mitä infrastruktuurin ominaisuuksia tarvitaan pitkäkestoisten agenttien tukemiseen.

> Määrittelemme agentin toimijaksi, joka voi toimia itsenäisesti pitkän aikaa ja käsitellä monimutkaisia tehtäviä, jotka saattavat edellyttää useita vuorovaikutuksia tai muutoksia reaaliaikaisen palautteen perusteella.

### 1. Suoratoisto ja osittaiset tulokset

Perinteiset pyyntö-vastaus-mallit eivät sovellu pitkäkestoisiin tehtäviin. Agenttien on voitava tarjota:

- Reaaliaikaiset edistymispäivitykset
- Välitulokset

**MCP-tuki**: Resurssien päivitysilmoitukset mahdollistavat osittaisten tulosten suoratoiston, mutta tämä edellyttää huolellista suunnittelua, jotta vältetään ristiriidat JSON-RPC:n 1:1-pyyntö/vastaus-mallin kanssa.

| Ominaisuus                 | Käyttötapaus                                                                                                                                                                       | MCP-tuki                                                                                 |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Reaaliaikaiset edistymispäivitykset | Käyttäjä pyytää koodikannan siirtotehtävää. Agentti välittää edistymisen: ”10 % – Riippuvuuksien analysointi... 25 % – TypeScript-tiedostojen muuntaminen... 50 % – Tuontien päivittäminen...” | ✅ Edistymisilmoitukset                                                                  |
| Osittaiset tulokset            | ”Luo kirja” -tehtävä välittää osittaisia tuloksia, esim. 1) juonen rungon, 2) lukuluettelon, 3) kunkin luvun sen valmistuttua. Isäntä voi tarkastella, peruuttaa tai ohjata työtä missä tahansa vaiheessa. | ✅ Ilmoituksia voidaan ”laajentaa” sisältämään osittaisia tuloksia; katso PR-ehdotukset 383 ja 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Kuva 1:</strong> Kaavio havainnollistaa, kuinka MCP-agentti välittää reaaliaikaisia edistymispäivityksiä ja osittaisia tuloksia isäntäsovellukselle pitkäkestoisen tehtävän aikana, jolloin käyttäjä voi seurata suoritusta reaaliajassa.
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

### 2. Jatkaminen

Agenttien on kyettävä käsittelemään verkkokatkokset hallitusti:

- Yhteyden muodostaminen uudelleen asiakkaan yhteyden katkeamisen jälkeen
- Jatkaminen siitä, mihin työ jäi (viestin uudelleenlähetys)

**MCP-tuki**: Streamable HTTP voi toistaa tallennettuja tapahtumia, kun palvelin tarjoaa tapahtumavaraston. Tämän arkiston `SimpleEventStore` on muistissa, joten sen sisältö katoaa palvelimen pysähtyessä. Tässä esitellyt SDK 2.x -asiakasesimerkit kattavat aktiiviset yhteydet; ne eivät säilytä asiakkaan istuntotunnuksia tai jatka asiakkaan prosessia uudelleenkäynnistyksen jälkeen.

| Ominaisuus      | Käyttötapaus                                                                                                                                                   | MCP-tuki                                                                 |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Tapahtumien toisto | Asiakas muodostaa yhteyden uudelleen palvelimen ollessa yhä käynnissä ja pyytää tapahtumia tallennetun tapahtumatunnuksen jälkeiseltä ajalta. | ✅ Streamable HTTP voi toistaa tapahtumia, kun tapahtumavarasto on määritetty; tässä esimerkissä käytetään muistissa olevaa tallennustilaa. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Kuva 2:</strong> Kaavio näyttää palvelinpuolen tapahtumien toistomallin. Esimerkin muistissa oleva varasto ei säily palvelimen uudelleenkäynnistyksen yli, eikä asiakas säilytä istuntotilaa.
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

### 3. Pysyvyys

Pitkäkestoiset agentit tarvitsevat pysyvän tilan:

- Tulokset säilyvät palvelimen uudelleenkäynnistysten yli
- Tila voidaan noutaa sivukanavan kautta
- Edistymisen seuranta istuntojen välillä

**MCP-tuki**: MCP tukee nyt työkalukutsujen palautustyyppinä resurssilinkkiä. Nykyisin yksi mahdollinen malli on suunnitella työkalu, joka luo resurssin ja palauttaa heti resurssilinkin. Työkalu voi jatkaa tehtävän suorittamista taustalla ja päivittää resurssia. Asiakas voi puolestaan valita, että se kyselee resurssin tilaa osittaisten tai täydellisten tulosten saamiseksi (palvelimen tarjoamien resurssipäivitysten mukaan), tai tilata resurssin päivitysilmoitukset.

Yksi rajoitus on, että resurssien kyselemiseen tai päivitysten tilaamiseen voi kulua resursseja, mikä voi vaikuttaa toimintaan suuressa mittakaavassa. Yhteisössä on avoin ehdotus (mukaan lukien #992), jossa selvitetään mahdollisuutta lisätä webhookeja tai käynnistimiä, joiden avulla palvelin voi ilmoittaa päivityksistä asiakas-/isäntäsovellukselle.

| Ominaisuus    | Käyttötapaus                                                                                                                                        | MCP-tuki                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Pysyvyys | Palvelin kaatuu tiedonsiirtotehtävän aikana. Tulokset ja edistyminen säilyvät uudelleenkäynnistyksen yli, ja asiakas voi tarkistaa tilan ja jatkaa pysyvästä resurssista. | ✅ Resurssilinkit, pysyvä tallennustila ja tilailmoitukset |

Nykyisin yleinen malli on suunnitella työkalu, joka luo resurssin ja palauttaa heti resurssilinkin. Työkalu voi käsitellä tehtävää taustalla, lähettää resurssi-ilmoituksia edistymispäivityksinä tai osittaisina tuloksina ja päivittää resurssin sisältöä tarpeen mukaan.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Kuva 3:</strong> Kaavio havainnollistaa, kuinka MCP-agentit käyttävät pysyviä resursseja ja tilailmoituksia varmistaakseen, että pitkäkestoiset tehtävät säilyvät palvelimen uudelleenkäynnistysten yli. Näin asiakkaat voivat tarkistaa edistymisen ja noutaa tuloksia myös virhetilanteiden jälkeen.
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

### 4. Monivaiheiset vuorovaikutukset

Agentit tarvitsevat usein lisäsyötettä kesken suorituksen:

- Ihmisen antama täsmennys tai hyväksyntä
- Tekoälyn apu monimutkaisissa päätöksissä
- Parametrien dynaaminen säätäminen

**MCP-tuki**: Ihmisen antaman syötteen pyytäminen mahdollistaa ihmiseltä saatavan syötteen. Agent Frameworkin siirtymisopas ei suosittele uusien palvelimen käynnistämien näytteenottointegraatioiden käyttöönottoa; kutsu mallipalveluntarjoajaa suoraan palvelimelta, kun tarvitaan tekoälyn tuottamaa sisältöä.

| Ominaisuus                 | Käyttötapaus                                                                                                                                     | MCP-tuki                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Monivaiheiset vuorovaikutukset | Matkavarausagentti pyytää käyttäjältä hinnan vahvistusta ennen varauksen viimeistelyä. | ✅ Ihmisen antaman syötteen pyytäminen |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Kuva 4:</strong> Kaavio esittää, kuinka MCP-palvelin voi pyytää ihmiseltä syötettä kesken suorituksen; mallikutsut ovat edelleen sovelluksen/palveluntarjoajan vastuulla.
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

## Pitkäkestoisten agenttien toteuttaminen MCP:ssä – koodin yleiskatsaus

Tässä esimerkissä käytetään MCP Python SDK:n versiota 2.3.0 ja Streamable HTTP:tä. Esimerkissä havainnollistetaan edistymisilmoituksia ja ihmisen antaman syötteen pyytämistä; palvelimessa on myös muistissa oleva tapahtumavarasto tapahtumien toiston esittelyä varten. Vuorovaikutteinen asiakas ei säilytä istuntotunnuksia eikä jatka toimintaa prosessin uudelleenkäynnistyksen jälkeen.

Toteutamme erityisesti palvelimen, jossa on kaksi ensisijaista agenttityökalua:

- **Matka-agentti** - Simuloi matkanvarauspalvelua, joka pyytää hinnan vahvistamista
- **Tutkimusagentti** - Simuloi tutkimustyönkulkua ja ilmoittaa, ettei se hae tietoja lähteistä tai kysy mallilta

Molemmat työkalut havainnollistavat edistymispäivityksiä. Matkatyökalu pyytää lisäksi ihmisen vahvistusta syötteen pyytämistoiminnolla. Tutkimustyökalu välttää tarkoituksella palvelimen käynnistämää näytteenottoa; tuotantopalvelinten tulisi kutsua mallipalveluntarjoajaansa suoraan.

### Keskeiset toteutusperiaatteet

Seuraavissa osioissa esitellään palvelinpuolen agenttitoteutus ja asiakaspuolen isännän käsittely kunkin ominaisuuden osalta:

#### Suoratoisto ja edistymispäivitykset – tehtävän tilan seuranta reaaliajassa

Suoratoiston avulla agentit voivat lähettää reaaliaikaisia edistymispäivityksiä pitkäkestoisten tehtävien aikana, jolloin käyttäjät pysyvät ajan tasalla tehtävän tilasta ja välituloksista.

**Palvelimen toteutus (agentti lähettää edistymisilmoituksia):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Asiakkaan toteutus (isäntä vastaanottaa edistymispäivityksiä):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Ihmisen antaman syötteen pyytäminen – käyttäjän syötteen pyytäminen

Syötteen pyytämisen avulla agentit voivat pyytää käyttäjän syötettä kesken suorituksen. Tämä on olennaista vahvistusten, täsmennysten tai hyväksyntöjen saamiseksi pitkäkestoisten tehtävien aikana.

**Palvelimen toteutus (agentti pyytää vahvistusta):**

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

**Asiakkaan toteutus (isäntä tarjoaa syötteen pyytämisen takaisinkutsun):**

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

#### Mallikutsut

Tämän esimerkin tutkimustyökalu on protokollademo, ei tekoälytutkija: se simuloi edistymistä ja ilmoittaa selvästi, ettei se hakenut tietoja lähteistä tai kysynyt mallilta. Kun palvelin tarvitsee mallin tuottamaa sisältöä, kutsu sen määritettyä palveluntarjoajaa suoraan. Nykyinen Agent Frameworkin siirtymisopas ei suosittele uusien palvelimen käynnistämien MCP-näytteenottointegraatioiden käyttöönottoa.

#### Tapahtumien toisto tapahtumavaraston avulla

Palvelin välittää `EventStore`-olion `MCPServer.streamable_http_app`-oliolle, jotta siirtotapa voi toistaa tallennetut tapahtumat. `SimpleEventStore` on muistissa, ja se säilyy vain palvelinprosessin elinkaaren ajan. Tämän esimerkin SDK 2.x -asiakkaat eivät säilytä istuntotunnuksia eivätkä jatka toimintaa asiakasprosessin uudelleenkäynnistyksen jälkeen.

**Tapahtumavaraston toteutus (palvelin ylläpitää istuntotilaa):**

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

Isäntäsovellus voi muodostaa yhteyden uudelleen ja pyytää tapahtumien toistoa, kun sillä on tarvittava siirtotilan tieto tallessa. Tässä esimerkissä ei tarkoituksella toteuteta asiakaspuolen tilan pysyvää tallennusta; tuotantosovellusten tulisi käyttää nykyistä SDK:n elinkaarta ja pysyvää tehtävävarastoa vanhan token-tiedostomallin kopioimisen sijaan.

### Koodin rakenne

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Kuva 5:</strong> MCP-pohjaisen agenttijärjestelmän arkkitehtuuri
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

**Keskeiset tiedostot:**

- **`server/server.py`** - MCP-palvelin, jossa on matkan vahvistus, simuloitu tutkimus, edistymispäivitykset ja valinnainen tapahtumien tallennus
- **`client/client.py`** - Vuorovaikutteinen MCP SDK 2.x -asiakas, jossa käytetään nykyisiä Streamable HTTP-, edistymis- ja syötteenpyyntörajapintoja
- **`client/long_running_client.py`** - Ei-vuorovaikutteinen edistymisilmoitusten demo
- **`server/event_store.py`** - Muistissa olevat ja SQLite-pohjaiset tapahtumavarastototeutukset

## MCP-pohjaisen moniagenttiviestinnän laajentaminen

Yllä olevaa toteutusta voidaan laajentaa moniagenttijärjestelmiksi lisäämällä isäntäsovelluksen älykkyyttä ja laajentamalla sen toiminta-alaa:

- **Älykäs tehtävien jakaminen osatehtäviksi**: Isäntä analysoi monimutkaiset käyttäjäpyynnöt ja jakaa ne osatehtäviksi eri erikoistuneille agenteille
- **Usean palvelimen koordinointi**: Isäntä ylläpitää yhteyksiä useisiin MCP-palvelimiin, joista kukin tarjoaa erilaisia agenttitoimintoja
- **Tehtävien tilan hallinta**: Isäntä seuraa useiden samanaikaisten agenttitehtävien edistymistä ja käsittelee niiden riippuvuuksia ja järjestystä
- **Vikasietoisuus ja uudelleenyritykset**: Isäntä hallitsee virhetilanteita, toteuttaa uudelleenyrityslogiikan ja reitittää tehtävät uudelleen, kun agentit eivät ole käytettävissä
- **Tulosten yhdistäminen**: Isäntä yhdistää useiden agenttien tulokset yhtenäisiksi lopputuloksiksi

Isännästä kehittyy yksinkertaisen asiakkaan sijaan älykäs orkestroija, joka koordinoi hajautettuja agenttitoimintoja ja säilyttää samalla saman MCP-protokollaperustan.

## Yhteenveto

MCP-työkalut voivat tarjota edistymistietoja ja pyytää käyttäjältä syötettä ottamatta vastuulleen isännän mallipalveluntarjoajaan liittyviä tehtäviä. Pidä asiakkaan ja palvelimen tila selkeästi määriteltynä ja käytä pysyvää tallennustilaa, kun tehtävän on säilyttävä prosessin uudelleenkäynnistysten yli.

## Aloittaminen

Oletko valmis rakentamaan oman agenttien välisen järjestelmäsi? Toimi näin:

### 1. Suorita demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Vuorovaikutteisen tilan käytettävissä olevat komennot:**

- `travel_agent` - Varaa matka ja vahvista hinta syötteen pyytämisen avulla
- `research_agent` - Simuloi tutkimustyönkulkua (lähteistä ei haeta tietoja eikä mallilta kysytä)
- `list` - Näytä kaikki käytettävissä olevat työkalut
- `help` - Näytä komentojen yksityiskohtainen ohje
- `quit` - Poistu asiakkaasta

Suorita lyhyt edistymisdemo toisessa pääteikkunassa komennolla:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Muistissa oleva tapahtumavarasto katoaa, kun palvelin pysähtyy. Esimerkki ei jatka asiakkaan toimintaa prosessin uudelleenkäynnistyksen jälkeen.

### 2. Tutki ja laajenna

- **Tutustu esimerkkeihin**: Katso tämä [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Liity yhteisöön**: Osallistu MCP-keskusteluihin GitHubissa
- **Kokeile**: Aloita yksinkertaisella työkalulla ja lisää edistymisilmoituksia, syötteen pyytämistä ja moniagenttikoordinointia

Tämä havainnollistaa, miten MCP mahdollistaa älykkäät agenttitoiminnot säilyttäen samalla työkalupohjaisen yksinkertaisuuden.

Kaiken kaikkiaan MCP-protokollamääritys kehittyy nopeasti; lukijaa kehotetaan tutustumaan viralliseen dokumentaatiosivustoon uusimpien päivitysten saamiseksi - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->