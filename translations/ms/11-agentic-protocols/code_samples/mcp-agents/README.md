# Membina Sistem Komunikasi Ejen-ke-Ejen dengan MCP

> Contoh ini menggunakan MCP Python SDK 2.3.0 untuk menunjukkan Streamable HTTP, kemas kini kemajuan, elisitasi manusia dan stor peristiwa dalam memori. Contoh ini tidak mengekalkan sesi klien merentas mula semula proses. Pensampelan yang dimulakan pelayan tidak digunakan; sambungkan penyedia model secara langsung apabila pelayan memerlukan kandungan yang dijana model.

MCP menyediakan cara standard untuk hos menyambung kepada alat dan data. Contoh ini memfokuskan corak SDK semasa untuk Streamable HTTP, pemberitahuan kemajuan dan elisitasi. Untuk panduan integrasi Agent Framework semasa, lihat [panduan migrasi MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Klien kendiri menggunakan `ClientSession` untuk menunjukkan kemajuan pada peringkat protokol dan panggil balik elisitasi secara langsung. Ini berbeza daripada menyuntik sesi aras rendah ke dalam alat MCP Agent Framework; untuk alat MCP yang diurus rangka kerja, gunakan kitar hayat `mcp.Client` aras tinggi yang diterangkan dalam panduan migrasi.

## Salah Faham tentang Ejen/Alat

Apabila semakin ramai pembangun meneroka alat dengan tingkah laku agentik (berjalan untuk tempoh yang lama, mungkin memerlukan input tambahan semasa pelaksanaan, dsb.), salah faham yang lazim ialah MCP tidak sesuai terutamanya kerana contoh awal primitif alatnya tertumpu pada corak permintaan-respons yang ringkas.

Alat MCP boleh menyokong tingkah laku ejen yang berjalan lama apabila hos dan pelayan melaksanakan ciri protokol yang berkaitan:

- **Penstriman & Hasil Separa**: Kemas kini kemajuan masa nyata semasa pelaksanaan
- **Main semula peristiwa**: Pelayan boleh menyediakan stor peristiwa untuk aliran sambung semula yang disokong; stor contoh ini berada dalam memori dan tidak tahan lama.
- **Ketahanan**: Sumber berterusan boleh menyimpan keadaan tugasan merentas mula semula pelayan apabila disokong oleh storan tahan lama.
- **Pelbagai giliran**: Elisitasi membolehkan pelayan meminta input manusia. Untuk kandungan yang dijana model, panggil penyedia secara langsung dan bukannya memulakan integrasi pensampelan baharu yang dimulakan pelayan.

Ciri-ciri ini boleh digabungkan untuk membolehkan aplikasi agentik dan berbilang ejen yang kompleks, semuanya digunakan pada protokol MCP.

Sebagai rujukan, kita akan merujuk kepada ejen sebagai "alat" yang tersedia pada pelayan MCP. Ini bermakna adanya aplikasi hos yang melaksanakan klien MCP yang mewujudkan sesi dengan pelayan MCP dan boleh memanggil ejen tersebut.

## Apakah yang Menjadikan Alat MCP "Agentik"?

Sebelum mendalami pelaksanaan, mari kita tetapkan keupayaan infrastruktur yang diperlukan untuk menyokong ejen yang berjalan lama.

> Kita akan mentakrifkan ejen sebagai entiti yang boleh beroperasi secara autonomi untuk tempoh yang panjang, berupaya mengendalikan tugasan kompleks yang mungkin memerlukan pelbagai interaksi atau pelarasan berdasarkan maklum balas masa nyata.

### 1. Penstriman & Hasil Separa

Corak permintaan-respons tradisional tidak sesuai untuk tugasan yang berjalan lama. Ejen perlu menyediakan:

- Kemas kini kemajuan masa nyata
- Hasil perantaraan

**Sokongan MCP**: Pemberitahuan kemas kini sumber membolehkan penstriman hasil separa, namun ini memerlukan reka bentuk yang teliti untuk mengelakkan konflik dengan model permintaan/respons 1:1 JSON-RPC.

| Ciri                    | Kes Penggunaan                                                                                                                                                                       | Sokongan MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Kemas Kini Kemajuan Masa Nyata | Pengguna meminta tugasan migrasi asas kod. Ejen menstrim kemajuan: "10% - Menganalisis kebergantungan... 25% - Menukar fail TypeScript... 50% - Mengemas kini import..."          | ✅ Pemberitahuan kemajuan                                                                  |
| Hasil Separa            | Tugasan "Jana buku" menstrim hasil separa, cth., 1) Rangka alur cerita, 2) Senarai bab, 3) Setiap bab setelah selesai. Hos boleh memeriksa, membatalkan atau mengubah hala pada bila-bila peringkat. | ✅ Pemberitahuan boleh "diperluas" untuk merangkumi hasil separa; lihat cadangan pada PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rajah 1:</strong> Rajah ini menggambarkan cara ejen MCP menstrim kemas kini kemajuan masa nyata dan hasil separa kepada aplikasi hos semasa tugasan yang berjalan lama, membolehkan pengguna memantau pelaksanaan dalam masa nyata.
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

### 2. Kebolehsambungan Semula

Ejen mesti mengendalikan gangguan rangkaian dengan baik:

- Sambung semula selepas terputus sambungan (klien)
- Sambung dari tempat ia berhenti (penghantaran semula mesej)

**Sokongan MCP**: Streamable HTTP boleh memainkan semula peristiwa yang disimpan apabila pelayan menyediakan stor peristiwa. `SimpleEventStore` repositori ini berada dalam memori, jadi kandungannya hilang apabila pelayan berhenti. Contoh klien SDK 2.x di sini meliputi sambungan aktif; contoh-contoh ini tidak mengekalkan ID sesi klien atau menyambung semula proses klien selepas mula semula.

| Ciri      | Kes Penggunaan                                                                                                                                                   | Sokongan MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Main semula peristiwa | Klien menyambung semula semasa pelayan masih berjalan dan meminta peristiwa selepas ID peristiwa yang disimpan. | ✅ Streamable HTTP boleh memainkan semula peristiwa apabila stor peristiwa dikonfigurasi; contoh ini menggunakan storan dalam memori. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rajah 2:</strong> Rajah ini menunjukkan corak main semula peristiwa pada bahagian pelayan. Stor dalam memori contoh ini tidak bertahan selepas pelayan dimulakan semula, dan kliennya tidak mengekalkan keadaan sesi.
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

### 3. Ketahanan

Ejen yang berjalan lama memerlukan keadaan berterusan:

- Hasil kekal selepas pelayan dimulakan semula
- Status boleh diperoleh di luar jalur
- Penjejakan kemajuan merentas sesi

**Sokongan MCP**: MCP kini menyokong jenis pulangan pautan Sumber untuk panggilan alat. Pada masa ini, salah satu corak yang boleh digunakan ialah mereka bentuk alat yang mencipta sumber dan serta-merta memulangkan pautan sumber. Alat itu boleh meneruskan tugasan di latar belakang dan mengemas kini sumber tersebut. Klien seterusnya boleh memilih untuk mengundi keadaan sumber ini bagi mendapatkan hasil separa atau penuh (berdasarkan kemas kini sumber yang disediakan pelayan) atau melanggan sumber itu untuk menerima pemberitahuan kemas kini.

Satu batasan di sini ialah pengundian sumber atau langganan kemas kini boleh menggunakan sumber dengan implikasi apabila digunakan pada skala besar. Terdapat cadangan komuniti terbuka (termasuk #992) yang meneroka kemungkinan menyertakan webhook atau pencetus yang boleh dipanggil oleh pelayan untuk memaklumkan aplikasi klien/hos tentang kemas kini.

| Ciri    | Kes Penggunaan                                                                                                                                        | Sokongan MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Ketahanan | Pelayan ranap semasa tugasan migrasi data. Hasil dan kemajuan kekal selepas mula semula, klien boleh menyemak status dan menyambung dari sumber berterusan. | ✅ Pautan sumber dengan storan berterusan dan pemberitahuan status |

Pada masa ini, corak yang lazim ialah mereka bentuk alat yang mencipta sumber dan serta-merta memulangkan pautan sumber. Alat itu boleh mengendalikan tugasan di latar belakang, mengeluarkan pemberitahuan sumber yang berfungsi sebagai kemas kini kemajuan atau merangkumi hasil separa, dan mengemas kini kandungan dalam sumber mengikut keperluan.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rajah 3:</strong> Rajah ini menunjukkan cara ejen MCP menggunakan sumber berterusan dan pemberitahuan status untuk memastikan tugasan yang berjalan lama kekal selepas pelayan dimulakan semula, sekali gus membolehkan klien menyemak kemajuan dan mendapatkan hasil walaupun selepas kegagalan.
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

### 4. Interaksi Pelbagai Giliran

Ejen selalunya memerlukan input tambahan semasa pelaksanaan:

- Penjelasan atau kelulusan manusia
- Bantuan AI untuk keputusan yang kompleks
- Pelarasan parameter dinamik

**Sokongan MCP**: Elisitasi menyokong input manusia. Panduan migrasi Agent Framework tidak menggalakkan integrasi pensampelan baharu yang dimulakan pelayan; panggil penyedia model secara langsung daripada pelayan apabila kandungan yang dijana AI diperlukan.

| Ciri                 | Kes Penggunaan                                                                                                                                     | Sokongan MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interaksi Pelbagai Giliran | Ejen tempahan perjalanan meminta pengesahan harga daripada pengguna sebelum melengkapkan transaksi tempahan. | ✅ Elisitasi untuk input manusia |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rajah 4:</strong> Rajah ini menggambarkan cara pelayan MCP boleh meminta input manusia semasa pelaksanaan; panggilan model kekal sebagai tanggungjawab aplikasi/penyedia.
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

## Melaksanakan Ejen Berjalan Lama pada MCP - Gambaran Keseluruhan Kod

Contoh ini menggunakan MCP Python SDK 2.3.0 dengan Streamable HTTP. Contoh ini menunjukkan pemberitahuan kemajuan dan elisitasi; pelayan turut menyertakan stor peristiwa dalam memori untuk menunjukkan main semula peristiwa. Klien interaktif tidak mengekalkan ID sesi atau menyambung semula selepas proses dimulakan semula.

Secara khusus, kami melaksanakan pelayan dengan dua alat ejen utama:

- **Ejen Perjalanan** - Mensimulasikan perkhidmatan tempahan perjalanan dengan pengesahan harga melalui elisitasi
- **Ejen Penyelidikan** - Mensimulasikan aliran kerja penyelidikan dan melaporkan bahawa ia tidak membuat pertanyaan kepada sumber atau model

Kedua-dua alat menunjukkan kemas kini kemajuan. Alat perjalanan turut meminta pengesahan manusia melalui elisitasi. Alat penyelidikan sengaja mengelakkan pensampelan yang dimulakan pelayan; pelayan produksi sepatutnya memanggil penyedia modelnya secara langsung.

### Konsep Pelaksanaan Utama

Bahagian berikut menunjukkan pelaksanaan ejen pada bahagian pelayan dan pengendalian hos pada bahagian klien bagi setiap keupayaan:

#### Penstriman & Kemas Kini Kemajuan - Status Tugasan Masa Nyata

Penstriman membolehkan ejen menyediakan kemas kini kemajuan masa nyata semasa tugasan yang berjalan lama, memastikan pengguna mendapat maklumat tentang status tugasan dan hasil perantaraan.

**Pelaksanaan Pelayan (ejen menghantar pemberitahuan kemajuan):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Pelaksanaan Klien (hos menerima kemas kini kemajuan):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elisitasi - Meminta Input Pengguna

Elisitasi membolehkan ejen meminta input pengguna semasa pelaksanaan. Ciri ini penting untuk pengesahan, penjelasan atau kelulusan semasa tugasan yang berjalan lama.

**Pelaksanaan Pelayan (ejen meminta pengesahan):**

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

**Pelaksanaan Klien (hos menyediakan panggil balik elisitasi):**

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

#### Panggilan model

Alat penyelidikan dalam contoh ini ialah demo protokol, bukannya penyelidik AI: alat ini mensimulasikan kemajuan dan menyatakan dengan jelas bahawa ia tidak membuat pertanyaan kepada sumber atau model. Apabila pelayan memerlukan kandungan yang dijana model, panggil penyedia yang dikonfigurasikan secara langsung. Panduan migrasi Agent Framework semasa tidak menggalakkan integrasi pensampelan MCP baharu yang dimulakan pelayan.

#### Main semula peristiwa dengan stor peristiwa

Pelayan menghantar `EventStore` kepada `MCPServer.streamable_http_app` supaya pengangkutan boleh memainkan semula peristiwa yang disimpan. `SimpleEventStore` berada dalam memori dan hanya kekal sepanjang hayat proses pelayan. Klien SDK 2.x dalam contoh ini tidak mengekalkan ID sesi atau menyambung semula selepas proses klien dimulakan semula.

**Pelaksanaan Stor Peristiwa (pelayan menyimpan keadaan sesi):**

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

Aplikasi hos boleh menyambung semula dan meminta main semula apabila ia mengekalkan keadaan pengangkutan yang diperlukan. Contoh ini sengaja tidak melaksanakan pengekalan keadaan pada bahagian klien; aplikasi produksi sepatutnya menggunakan kitar hayat SDK semasa dan stor tugasan tahan lama dan bukannya menyalin corak fail token legasi.

### Penyusunan Kod

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Rajah 5:</strong> Seni bina sistem ejen berasaskan MCP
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

**Fail Utama:**

- **`server/server.py`** - Pelayan MCP dengan pengesahan perjalanan, penyelidikan simulasi, kemas kini kemajuan dan storan peristiwa pilihan
- **`client/client.py`** - Klien MCP SDK 2.x interaktif dengan API Streamable HTTP, kemajuan dan elisitasi semasa
- **`client/long_running_client.py`** - Demo pemberitahuan kemajuan bukan interaktif
- **`server/event_store.py`** - Pelaksanaan stor peristiwa dalam memori dan SQLite

## Melanjutkan kepada Komunikasi Berbilang Ejen pada MCP

Pelaksanaan di atas boleh dilanjutkan kepada sistem berbilang ejen dengan meningkatkan kecerdasan dan skop aplikasi hos:

- **Penguraian Tugasan Pintar**: Hos menganalisis permintaan pengguna yang kompleks dan memecahkannya kepada subtugasan untuk ejen khusus yang berbeza
- **Penyelarasan Berbilang Pelayan**: Hos mengekalkan sambungan kepada berbilang pelayan MCP, setiap satunya mendedahkan keupayaan ejen yang berbeza
- **Pengurusan Keadaan Tugasan**: Hos menjejaki kemajuan merentas berbilang tugasan ejen serentak, sambil mengendalikan kebergantungan dan penjujukan
- **Ketahanan & Percubaan Semula**: Hos mengurus kegagalan, melaksanakan logik percubaan semula dan menghalakan semula tugasan apabila ejen tidak tersedia
- **Sintesis Hasil**: Hos menggabungkan output daripada berbilang ejen menjadi hasil akhir yang koheren

Hos berkembang daripada klien ringkas menjadi pengorkestra pintar, menyelaraskan keupayaan ejen teragih sambil mengekalkan asas protokol MCP yang sama.

## Kesimpulan

Alat MCP boleh mendedahkan kemajuan dan meminta input pengguna tanpa mengambil alih tanggungjawab penyedia model hos. Nyatakan keadaan klien/pelayan dengan jelas dan gunakan storan tahan lama apabila tugasan perlu kekal selepas proses dimulakan semula.

## Bermula

Bersedia untuk membina sistem agent2agent anda sendiri? Ikuti langkah berikut:

### 1. Jalankan Demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Perintah yang tersedia dalam mod interaktif:**

- `travel_agent` - Tempah perjalanan dengan pengesahan harga melalui elisitasi
- `research_agent` - Simulasikan aliran kerja penyelidikan (tiada sumber atau model yang dirujuk)
- `list` - Tunjukkan semua alat yang tersedia
- `help` - Tunjukkan bantuan arahan terperinci
- `quit` - Keluar daripada klien

Jalankan demo kemajuan ringkas di terminal lain dengan:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Stor peristiwa dalam memori akan hilang apabila pelayan berhenti. Contoh ini tidak menyambung semula klien selepas proses dimulakan semula.

### 2. Terokai dan Lanjutkan

- **Terokai contoh**: Lihat [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents) ini
- **Sertai komuniti**: Sertai perbincangan MCP di GitHub
- **Buat percubaan**: Mulakan dengan alat ringkas dan tambahkan pemberitahuan kemajuan, elisitasi dan penyelarasan berbilang ejen

Ini menunjukkan bagaimana MCP membolehkan tingkah laku ejen pintar sambil mengekalkan kesederhanaan berasaskan alat.

Secara keseluruhan, spesifikasi protokol MCP berkembang dengan pesat; pembaca digalakkan untuk menyemak laman web dokumentasi rasmi bagi kemas kini terkini - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->