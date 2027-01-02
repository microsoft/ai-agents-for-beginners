# Agenttien välisen viestinnän rakentaminen MCP:n avulla

> Tässä esimerkissä käytetään MCP Python SDK 2.3.0:aa Streamable HTTP:n, edistymispäivitysten, ihmisen antaman lisätiedon pyytämisen ja muistissa olevan tapahtumavaraston havainnollistamiseen. Asiakasistuntoja ei säilytetä prosessin uudelleenkäynnistysten yli. Palvelimen käynnistämää näytteenottoa ei käytetä; yhdistä suoraan mallipalveluntarjoajaan, kun palvelin tarvitsee mallin luomaa sisältöä.

MCP tarjoaa vakiotavan, jolla isännät voivat yhdistää työkaluihin ja dataan. Tässä esimerkissä keskitytään SDK:n nykyisiin käytäntöihin Streamable HTTP:n, edistymisilmoitusten ja lisätietojen pyytämisen osalta. Katso Agent Frameworkin nykyiset integrointiohjeet [MCP SDK 2.x:n siirtymisoppaasta](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Erillinen asiakas käyttää `ClientSession` -toimintoa protokollatason edistymis- ja lisätietopyyntöjen takaisinkutsujen suoraan havainnollistamiseen. Tämä on eri asia kuin matalan tason istunnon välittäminen Agent Frameworkin MCP-työkalulle. Kehyksen hallinnoimissa MCP-työkaluissa käytä korkean tason `mcp.Client` elinkaarta, joka kuvataan siirtymisoppaassa.

## Agentti/-työkalua koskeva väärinkäsitys

Kun yhä useammat kehittäjät tutkivat agenttimaista toimintaa sisältäviä työkaluja (jotka toimivat pitkään, saattavat tarvita lisätietoja kesken suorituksen jne.), yleinen väärinkäsitys on, ettei MCP sovellu tähän, koska sen työkalualkeisosan varhaiset esimerkit keskittyivät yksinkertaisiin pyyntö–vastaus-malleihin.

MCP-työkalut voivat tukea pitkäkestoista agenttimaista toimintaa, kun isäntä ja palvelin toteuttavat tarvittavat protokollaominaisuudet:

- **Suoratoisto ja osittaiset tulokset**: Suorituksen aikaiset reaaliaikaiset edistymispäivitykset
- **Tapahtumien toisto**: Palvelin voi tarjota tapahtumavaraston tuetuille yhteydenpalautusmenettelyille; tämän esimerkin varasto on muistissa, eikä se ole pysyvä.
- **Pysyvyys**: Pysyvät resurssit voivat säilyttää tehtävän tilan palvelimen uudelleenkäynnistysten yli, kun niiden taustalla on pysyvä tallennustila.
- **Useita vuorovaikutuskierroksia**: Lisätietojen pyytäminen antaa palvelimelle mahdollisuuden pyytää käyttäjältä tietoja. Mallin luomaa sisältöä varten kutsu palveluntarjoajaa suoraan sen sijaan, että ottaisit käyttöön uusia palvelimen käynnistämiä näytteenottointegraatioita.

Näitä ominaisuuksia voidaan yhdistellä monimutkaisten agenttimaisten ja monen agentin sovellusten toteuttamiseksi, ja ne kaikki voidaan ottaa käyttöön MCP-protokollan päällä.

Tässä tekstissä agentilla tarkoitetaan työkalua, joka on käytettävissä MCP-palvelimella. Tämä edellyttää isäntäsovellusta, joka toteuttaa MCP-asiakkaan, muodostaa istunnon MCP-palvelimen kanssa ja voi kutsua agenttia.

## Mikä tekee MCP-työkalusta ”agenttimaisen”?

Ennen toteutukseen siirtymistä määrittelemme, millaisia infrastruktuurin ominaisuuksia pitkäkestoisten agenttien tukemiseen tarvitaan.

> Määrittelemme agentin itsenäisesti pitkiä aikoja toimivaksi kokonaisuudeksi, joka pystyy käsittelemään monimutkaisia tehtäviä, jotka saattavat vaatia useita vuorovaikutuksia tai mukautuksia reaaliaikaisen palautteen perusteella.

### 1. Suoratoisto ja osittaiset tulokset

Perinteiset pyyntö–vastaus-mallit eivät sovellu pitkäkestoisiin tehtäviin. Agenttien on pystyttävä tarjoamaan:

- Reaaliaikaiset edistymispäivitykset
- Välitulokset

**MCP-tuki**: Resurssien päivitysilmoitukset mahdollistavat osittaisten tulosten suoratoiston, mutta tämä on suunniteltava huolellisesti, jotta vältetään ristiriidat JSON-RPC:n 1:1-pyyntö/–vastausmallin kanssa.

| Ominaisuus                    | Käyttötapaus                                                                                                                                                                       | MCP-tuki                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Reaaliaikaiset edistymispäivitykset | Käyttäjä pyytää koodikannan siirtämistä. Agentti suoratoistaa edistymistä: ”10 % – Analysoidaan riippuvuuksia... 25 % – Muunnetaan TypeScript-tiedostoja... 50 % – Päivitetään tuonteja...”          | ✅ Edistymisilmoitukset                                                                  |
| Osittaiset tulokset            | ”Kirjan luominen” -tehtävä suoratoistaa osittaisia tuloksia, esimerkiksi 1) juonikaaren luonnos, 2) lukujen luettelo, 3) kukin luku valmistuessaan. Isäntä voi tarkastella, peruuttaa tai ohjata tehtävää missä tahansa vaiheessa. | ✅ Ilmoituksia voidaan ”laajentaa” niin, että ne sisältävät osittaisia tuloksia; katso PR-ehdotukset 383 ja 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Kuva 1:</strong> Tämä kaavio havainnollistaa, kuinka MCP-agentti suoratoistaa reaaliaikaisia edistymispäivityksiä ja osittaisia tuloksia isäntäsovellukselle pitkäkestoisen tehtävän aikana, jolloin käyttäjä voi seurata suoritusta reaaliajassa.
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

### 2. Jatkaminen keskeytyksen jälkeen

Agenttien on selvittävä verkkoyhteyden keskeytyksistä hallitusti:

- Muodosta yhteys uudelleen (asiakkaan) yhteyden katkeamisen jälkeen
- Jatka siitä, mihin jäätiin (viestien uudelleenlähetys)

**MCP-tuki**: Streamable HTTP voi toistaa tallennettuja tapahtumia, jos palvelin tarjoaa tapahtumavaraston. Tämän repositorion `SimpleEventStore` on muistissa, joten sen sisältö katoaa palvelimen pysähtyessä. Tässä esitellyt SDK 2.x -asiakasesimerkit kattavat aktiiviset yhteydet; ne eivät säilytä asiakkaan istuntotunnisteita eivätkä jatka asiakasprosessia uudelleenkäynnistyksen jälkeen.

| Ominaisuus      | Käyttötapaus                                                                                                                                                   | MCP-tuki                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Tapahtumien toisto | Asiakas muodostaa yhteyden uudelleen palvelimen ollessa edelleen käynnissä ja pyytää tapahtumia tallennetun tapahtumatunnisteen jälkeiseltä ajalta. | ✅ Streamable HTTP voi toistaa tapahtumia, kun tapahtumavarasto on määritetty; tässä esimerkissä käytetään muistissa olevaa tallennustilaa. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Kuva 2:</strong> Tämä kaavio esittää palvelimen puolella tapahtuvan tapahtumien toiston. Esimerkin muistissa oleva varasto ei säily palvelimen uudelleenkäynnistyksen yli, eikä asiakas säilytä istunnon tilaa.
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
- Tilaa voidaan tarkastella sivukanavan kautta
- Edistymisen seuranta istuntojen yli

**MCP-tuki**: MCP tukee nyt työkalukutsujen palautustyyppinä resurssilinkkiä. Yksi mahdollinen toimintamalli on suunnitella työkalu, joka luo resurssin ja palauttaa heti resurssilinkin. Työkalu voi jatkaa tehtävän käsittelyä taustalla ja päivittää resurssia. Asiakas voi puolestaan halutessaan kysellä resurssin tilaa saadakseen osittaisia tai täydellisiä tuloksia (palvelimen tarjoamien resurssipäivitysten perusteella) tai tilata resurssin päivitysilmoitukset.

Yksi rajoitus on, että resurssien kyselemiseen tai päivitysten tilaamiseen voi kulua resursseja, millä on vaikutuksia mittakaavan kasvaessa. Yhteisössä on avoin ehdotus (johon sisältyy #992) mahdollisuuden selvittäminen siihen, että palvelin voisi ilmoittaa päivityksistä asiakkaalle kutsumillaan webhookeilla tai käynnistimillä/isäntäsovellukselle.

| Ominaisuus    | Käyttötapaus                                                                                                                                        | MCP-tuki                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Pysyvyys | Palvelin kaatuu datan siirtotehtävän aikana. Tulokset ja edistyminen säilyvät uudelleenkäynnistyksen yli, ja asiakas voi tarkistaa tilan ja jatkaa pysyvän resurssin avulla. | ✅ Resurssilinkit, pysyvä tallennustila ja tilailmoitukset |

Yleinen toimintamalli on suunnitella työkalu, joka luo resurssin ja palauttaa heti resurssilinkin. Työkalu voi käsitellä tehtävää taustalla, lähettää edistymispäivityksinä toimivia resurssi-ilmoituksia tai osittaisia tuloksia sekä päivittää resurssin sisältöä tarpeen mukaan.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Kuva 3:</strong> Tämä kaavio havainnollistaa, kuinka MCP-agentit käyttävät pysyviä resursseja ja tilailmoituksia varmistaakseen, että pitkäkestoiset tehtävät säilyvät palvelimen uudelleenkäynnistysten yli. Näin asiakkaat voivat tarkistaa edistymisen ja hakea tuloksia myös virhetilanteiden jälkeen.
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

### 4. Usean vuorovaikutuskierroksen käsittely

Agentit tarvitsevat usein lisätietoja kesken suorituksen:

- Käyttäjän tarkennus tai hyväksyntä
- Tekoälyavusteinen tuki monimutkaisiin päätöksiin
- Parametrien dynaaminen säätäminen

**MCP-tuki**: Lisätietojen pyytäminen mahdollistaa käyttäjän antaman syötteen. Agent Frameworkin siirtymisopas ei enää suosittele uusien palvelimen käynnistämien näytteenottointegraatioiden käyttöönottoa; kutsu mallipalveluntarjoajaa suoraan palvelimelta, kun tarvitaan tekoälyn luomaa sisältöä.

| Ominaisuus                 | Käyttötapaus                                                                                                                                     | MCP-tuki                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Usean vuorovaikutuskierroksen käsittely | Matkanvarausagentti pyytää käyttäjältä hinnan vahvistusta ennen varaustapahtuman viimeistelyä. | ✅ Lisätietojen pyytäminen käyttäjältä |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Kuva 4:</strong> Tämä kaavio kuvaa, kuinka MCP-palvelin voi pyytää käyttäjältä tietoja kesken suorituksen; mallikutsujen tekeminen on sovelluksen/palveluntarjoajan vastuulla.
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

## Pitkäkestoisten agenttien toteuttaminen MCP:llä – koodin yleiskatsaus

Tässä esimerkissä käytetään MCP Python SDK 2.3.0:aa ja Streamable HTTP:tä. Se havainnollistaa edistymisilmoituksia ja lisätietojen pyytämistä; palvelimessa on myös muistissa oleva tapahtumavarasto tapahtumien toiston esittelyä varten. Vuorovaikutteinen asiakas ei säilytä istuntotunnisteita eikä jatka toimintaa prosessin uudelleenkäynnistyksen jälkeen.

Toteutamme erityisesti palvelimen, jossa on kaksi ensisijaista agenttityökalua:

- **Matka-agentti** - Simuloi matkanvarauspalvelua, joka pyytää hinnan vahvistusta lisätietojen pyytämisen avulla
- **Tutkimusagentti** - Simuloi tutkimuksen työnkulkua ja ilmoittaa, ettei se hae tietoja lähteistä tai mallilta

Molemmat työkalut havainnollistavat edistymispäivityksiä. Matkatyökalu pyytää lisäksi käyttäjän vahvistusta lisätietojen pyytämisen avulla. Tutkimustyökalu ei tarkoituksella käytä palvelimen käynnistämää näytteenottoa; tuotantopalvelinten tulee kutsua suoraan mallipalveluntarjoajaansa.

### Toteutuksen keskeiset käsitteet

Seuraavissa osioissa esitellään agentin toteutus palvelimen puolella sekä isännän käsittely asiakkaan puolella kunkin ominaisuuden osalta:

#### Suoratoisto ja edistymispäivitykset – tehtävän tilan reaaliaikainen seuranta

Suoratoiston avulla agentit voivat tarjota reaaliaikaisia edistymispäivityksiä pitkäkestoisten tehtävien aikana, jolloin käyttäjät pysyvät ajan tasalla tehtävän tilasta ja välituloksista.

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

#### Lisätietojen pyytäminen – käyttäjän syötteen pyytäminen

Lisätietojen pyytäminen antaa agenteille mahdollisuuden pyytää käyttäjältä tietoja kesken suorituksen. Tämä on tärkeää vahvistusten, tarkennusten ja hyväksyntöjen saamiseksi pitkäkestoisten tehtävien aikana.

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

**Asiakkaan toteutus (isäntä tarjoaa lisätietopyynnön takaisinkutsun):**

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

Tämän esimerkin tutkimustyökalu on protokollademo, ei tekoälyä käyttävä tutkija: se simuloi edistymistä ja ilmoittaa selvästi, ettei se hakenut tietoja lähteistä tai mallilta. Kun palvelin tarvitsee mallin luomaa sisältöä, kutsu sen määritettyä palveluntarjoajaa suoraan. Nykyinen Agent Frameworkin siirtymisopas ei enää suosittele uusien palvelimen käynnistämien MCP-näytteenottointegraatioiden käyttöönottoa.

#### Tapahtumien toisto tapahtumavaraston avulla

Palvelin välittää `EventStore` kuljetukselle `MCPServer.streamable_http_app` jotta `SimpleEventStore` se voi toistaa tallennetut tapahtumat.

**Tapahtumavaraston toteutus (palvelin säilyttää istunnon tilan):**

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

Isäntäsovellus voi muodostaa yhteyden uudelleen ja pyytää tapahtumien toistoa, jos sillä on hallussaan tarvittava kuljetustila. Tässä esimerkissä ei tarkoituksella toteuteta asiakkaan tilan pysyvää tallennusta; tuotantosovelluksissa tulee käyttää SDK:n nykyistä elinkaarta ja pysyvää tehtävävarastoa sen sijaan, että kopioitaisiin vanha tunnistetiedostomalli.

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
- **`client/client.py`** - Vuorovaikutteinen MCP SDK 2.x -asiakas, joka käyttää nykyisiä Streamable HTTP-, edistymis- ja lisätietopyyntörajapintoja
- **`client/long_running_client.py`** - Vuorovaikutukseton edistymisilmoitusten demo
- **`server/event_store.py`** - Muistissa olevat ja SQLite-pohjaiset tapahtumavarastototeutukset

## MCP:n laajentaminen usean agentin viestintään

Yllä olevaa toteutusta voidaan laajentaa usean agentin järjestelmiin kehittämällä isäntäsovelluksen älykkyyttä ja laajuutta:

- **Älykäs tehtävien jakaminen osatehtäviin**: Isäntä analysoi monimutkaiset käyttäjäpyynnöt ja jakaa ne osatehtäviin eri erikoistuneille agenteille
- **Usean palvelimen koordinointi**: Isäntä ylläpitää yhteyksiä useisiin MCP-palvelimiin, joista kukin tarjoaa erilaisia agenttitoimintoja
- **Tehtävän tilan hallinta**: Isäntä seuraa useiden samanaikaisten agenttitehtävien edistymistä sekä hallitsee riippuvuuksia ja suoritusjärjestystä
- **Vikasietoisuus ja uudelleenyritykset**: Isäntä hallitsee virhetilanteita, toteuttaa uudelleenyrityslogiikan ja ohjaa tehtävät uudelleen, kun agentit eivät ole käytettävissä
- **Tulosten synteesi**: Isäntä yhdistää useiden agenttien tuotokset yhtenäisiksi lopputuloksiksi

Isäntä kehittyy yksinkertaisesta asiakkaasta älykkääksi orkestroijaksi, joka koordinoi hajautettuja agenttitoimintoja ja säilyttää samalla MCP-protokollan perustan.

## Yhteenveto

MCP-työkalut voivat ilmoittaa edistymisestä ja pyytää käyttäjältä tietoja ottamatta vastuulleen isännän mallipalveluntarjoajaa koskevia tehtäviä. Pidä asiakkaan ja/palvelimen tila selkeästi määriteltynä ja käytä pysyvää tallennustilaa, kun tehtävän on säilyttävä prosessin uudelleenkäynnistysten yli.

## Aloittaminen

Haluatko rakentaa oman agenttienvälisen järjestelmän? Seuraa näitä ohjeita:

### 1. Suorita demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Vuorovaikutteisen tilan käytettävissä olevat komennot:**

- `travel_agent` - Varaa matka ja vahvista hinta lisätietojen pyytämisen avulla
- `research_agent` - Simuloi tutkimuksen työnkulkua (lähteitä tai mallia ei kysellä)
- `list` - Näytä kaikki käytettävissä olevat työkalut
- `help` - Näytä komentojen yksityiskohtaiset ohjeet
- `quit` - Poistu asiakkaasta

Suorita lyhyt edistymisdemo toisessa pääteikkunassa komennolla:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Muistissa oleva tapahtumavarasto katoaa, kun palvelin pysähtyy. Esimerkki ei jatka asiakkaan toimintaa prosessin uudelleenkäynnistyksen jälkeen.

### 2. Tutki ja laajenna

- **Tutustu esimerkkeihin**: Katso tämä [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Liity yhteisöön**: Osallistu MCP-keskusteluihin GitHubissa
- **Kokeile**: Aloita yksinkertaisesta työkalusta ja lisää edistymisilmoituksia, lisätietojen pyytämistä ja usean agentin koordinointia

Tämä havainnollistaa, kuinka MCP mahdollistaa älykkään agenttitoiminnan säilyttäen samalla työkalupohjaisen yksinkertaisuuden.

Kaiken kaikkiaan MCP-protokollan määritys kehittyy nopeasti; lukijaa kehotetaan tutustumaan viralliseen dokumentaatiosivustoon saadakseen uusimmat päivitykset - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->