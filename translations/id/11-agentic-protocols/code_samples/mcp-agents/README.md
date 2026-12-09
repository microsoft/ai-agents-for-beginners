# Membangun Sistem Komunikasi Agen-ke-Agen dengan MCP

> Contoh ini menggunakan MCP Python SDK 2.3.0 untuk mendemonstrasikan Streamable HTTP, pembaruan progres, elisitasi manusia, dan penyimpanan peristiwa dalam memori. Contoh ini tidak mempertahankan sesi klien saat proses dimulai ulang. Sampling yang diprakarsai server tidak digunakan; hubungkan penyedia model secara langsung saat server memerlukan konten yang dihasilkan model.

MCP menyediakan cara standar bagi host untuk terhubung ke alat dan data. Contoh ini berfokus pada pola SDK terkini untuk Streamable HTTP, notifikasi progres, dan elisitasi. Untuk panduan integrasi Agent Framework terkini, lihat [panduan migrasi MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Klien mandiri menggunakan `ClientSession` untuk mendemonstrasikan callback progres dan elisitasi tingkat protokol secara langsung. Ini terpisah dari penyuntikan sesi tingkat rendah ke alat MCP Agent Framework; untuk alat MCP yang dikelola framework, gunakan siklus hidup `mcp.Client` tingkat tinggi yang dijelaskan dalam panduan migrasi.

## Kesalahpahaman tentang Agen/Alat

Seiring makin banyak pengembang menjelajahi alat dengan perilaku agentik (berjalan dalam waktu lama, mungkin memerlukan masukan tambahan saat sedang berjalan, dll.), kesalahpahaman umum adalah bahwa MCP pada dasarnya tidak cocok karena contoh awal primitif alatnya berfokus pada pola permintaan-respons sederhana.

Alat MCP dapat mendukung perilaku agen yang berjalan lama ketika host dan server menerapkan fitur protokol yang relevan:

- **Streaming & Hasil Parsial**: Pembaruan progres waktu nyata selama eksekusi
- **Pemutaran ulang peristiwa**: Server dapat menyediakan penyimpanan peristiwa untuk alur penyambungan ulang yang didukung; penyimpanan dalam contoh ini berada di memori dan tidak persisten.
- **Durabilitas**: Sumber daya persisten dapat menyimpan status tugas selama server dimulai ulang jika didukung penyimpanan durable.
- **Multi-giliran**: Elisitasi memungkinkan server meminta masukan manusia. Untuk konten yang dihasilkan model, panggil penyedia secara langsung alih-alih memulai integrasi sampling baru yang diprakarsai server.

Fitur-fitur ini dapat dirangkai untuk memungkinkan aplikasi agentik dan multi-agen yang kompleks, semuanya diterapkan di atas protokol MCP.

Sebagai acuan, kita akan menyebut agen sebagai "alat" yang tersedia di server MCP. Ini mengandaikan adanya aplikasi host yang menerapkan klien MCP, yang membuat sesi dengan server MCP dan dapat memanggil agen tersebut.

## Apa yang Membuat Alat MCP Bersifat "Agentik"?

Sebelum membahas implementasi, mari kita tetapkan kapabilitas infrastruktur yang diperlukan untuk mendukung agen yang berjalan lama.

> Kita akan mendefinisikan agen sebagai entitas yang dapat beroperasi secara mandiri dalam jangka waktu panjang, mampu menangani tugas kompleks yang mungkin memerlukan beberapa interaksi atau penyesuaian berdasarkan umpan balik waktu nyata.

### 1. Streaming & Hasil Parsial

Pola permintaan-respons tradisional tidak cocok untuk tugas yang berjalan lama. Agen perlu menyediakan:

- Pembaruan progres waktu nyata
- Hasil sementara

**Dukungan MCP**: Notifikasi pembaruan sumber daya memungkinkan streaming hasil parsial, meskipun hal ini memerlukan perancangan yang cermat untuk menghindari konflik dengan model permintaan/respons 1:1 JSON-RPC.

| Fitur                    | Kasus Penggunaan                                                                                                                                                                  | Dukungan MCP                                                                               |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Pembaruan Progres Waktu Nyata | Pengguna meminta tugas migrasi codebase. Agen mengalirkan progres: "10% - Menganalisis dependensi... 25% - Mengonversi file TypeScript... 50% - Memperbarui impor..."          | ✅ Notifikasi progres                                                                  |
| Hasil Parsial            | Tugas "Buat sebuah buku" mengalirkan hasil parsial, misalnya, 1) Garis besar alur cerita, 2) Daftar bab, 3) Setiap bab setelah selesai. Host dapat memeriksa, membatalkan, atau mengarahkan ulang pada tahap apa pun. | ✅ Notifikasi dapat "diperluas" untuk menyertakan hasil parsial; lihat proposal di PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Gambar 1:</strong> Diagram ini mengilustrasikan bagaimana agen MCP mengalirkan pembaruan progres waktu nyata dan hasil parsial ke aplikasi host selama tugas yang berjalan lama, sehingga pengguna dapat memantau eksekusi secara waktu nyata.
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

### 2. Dapat Dilanjutkan

Agen harus menangani gangguan jaringan dengan baik:

- Menyambung kembali setelah terputusnya koneksi (klien)
- Melanjutkan dari titik terakhir (pengiriman ulang pesan)

**Dukungan MCP**: Streamable HTTP dapat memutar ulang peristiwa yang tersimpan saat server menyediakan penyimpanan peristiwa. `SimpleEventStore` dalam repositori ini berada di memori, sehingga isinya hilang saat server berhenti. Contoh klien SDK 2.x di sini mencakup koneksi aktif; contoh-contoh tersebut tidak mempertahankan ID sesi klien atau melanjutkan proses klien setelah dimulai ulang.

| Fitur      | Kasus Penggunaan                                                                                                                                                  | Dukungan MCP                                                               |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Pemutaran ulang peristiwa | Klien menyambung kembali saat server masih berjalan dan meminta peristiwa setelah ID peristiwa yang tersimpan. | ✅ Streamable HTTP dapat memutar ulang peristiwa saat penyimpanan peristiwa dikonfigurasi; contoh ini menggunakan penyimpanan dalam memori. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Gambar 2:</strong> Diagram ini menunjukkan pola pemutaran ulang peristiwa di sisi server. Penyimpanan dalam memori pada contoh ini tidak bertahan saat server dimulai ulang, dan kliennya tidak mempertahankan status sesi.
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

### 3. Durabilitas

Agen yang berjalan lama memerlukan status persisten:

- Hasil tetap ada setelah server dimulai ulang
- Status dapat diambil melalui jalur terpisah
- Pelacakan progres di berbagai sesi

**Dukungan MCP**: MCP kini mendukung jenis nilai kembalian tautan Resource untuk pemanggilan alat. Saat ini, salah satu pola yang mungkin adalah merancang alat yang membuat resource dan langsung mengembalikan tautan resource. Alat tersebut dapat terus menangani tugas di latar belakang dan memperbarui resource. Selanjutnya, klien dapat memilih untuk melakukan polling status resource ini guna memperoleh hasil parsial atau lengkap (bergantung pada pembaruan resource yang disediakan server), atau berlangganan resource untuk menerima notifikasi pembaruan.

Salah satu keterbatasan di sini adalah polling resource atau berlangganan pembaruan dapat menghabiskan sumber daya dan berdampak pada skala. Ada proposal komunitas terbuka (termasuk #992) yang menjajaki kemungkinan menyertakan webhook atau pemicu yang dapat dipanggil server untuk memberi tahu klien/aplikasi host tentang pembaruan.

| Fitur    | Kasus Penggunaan                                                                                                                                     | Dukungan MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Durabilitas | Server mengalami crash selama tugas migrasi data. Hasil dan progres tetap ada setelah server dimulai ulang, klien dapat memeriksa status dan melanjutkan dari resource persisten. | ✅ Tautan resource dengan penyimpanan persisten dan notifikasi status |

Saat ini, pola yang umum adalah merancang alat yang membuat resource dan langsung mengembalikan tautan resource. Alat tersebut dapat menangani tugas di latar belakang, mengirimkan notifikasi resource yang berfungsi sebagai pembaruan progres atau menyertakan hasil parsial, serta memperbarui konten dalam resource sesuai kebutuhan.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Gambar 3:</strong> Diagram ini menunjukkan bagaimana agen MCP menggunakan resource persisten dan notifikasi status untuk memastikan tugas yang berjalan lama tetap ada setelah server dimulai ulang, sehingga klien dapat memeriksa progres dan mengambil hasil bahkan setelah terjadi kegagalan.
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

### 4. Interaksi Multi-Giliran

Agen sering kali memerlukan masukan tambahan saat sedang berjalan:

- Klarifikasi atau persetujuan manusia
- Bantuan AI untuk keputusan kompleks
- Penyesuaian parameter dinamis

**Dukungan MCP**: Elisitasi mendukung masukan manusia. Panduan migrasi Agent Framework tidak menganjurkan integrasi sampling baru yang diprakarsai server; panggil penyedia model secara langsung dari server saat konten yang dihasilkan AI diperlukan.

| Fitur                 | Kasus Penggunaan                                                                                                                                    | Dukungan MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interaksi Multi-Giliran | Agen pemesanan perjalanan meminta konfirmasi harga dari pengguna sebelum menyelesaikan transaksi pemesanan. | ✅ Elisitasi untuk masukan manusia |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Gambar 4:</strong> Diagram ini menggambarkan bagaimana server MCP dapat meminta masukan manusia saat eksekusi berlangsung; pemanggilan model tetap menjadi tanggung jawab aplikasi/penyedia.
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

## Menerapkan Agen yang Berjalan Lama di MCP - Ikhtisar Kode

Contoh ini menggunakan MCP Python SDK 2.3.0 dengan Streamable HTTP. Contoh ini mendemonstrasikan notifikasi progres dan elisitasi; server juga menyertakan penyimpanan peristiwa dalam memori untuk mengilustrasikan pemutaran ulang peristiwa. Klien interaktif tidak mempertahankan ID sesi atau melanjutkan setelah proses dimulai ulang.

Secara khusus, kami menerapkan server dengan dua alat agen utama:

- **Agen Perjalanan** - Menyimulasikan layanan pemesanan perjalanan dengan konfirmasi harga melalui elisitasi
- **Agen Riset** - Menyimulasikan alur kerja riset dan melaporkan bahwa sumber maupun model tidak dikueri

Kedua alat mendemonstrasikan pembaruan progres. Alat perjalanan juga meminta konfirmasi manusia melalui elisitasi. Alat riset sengaja menghindari sampling yang diprakarsai server; server produksi sebaiknya memanggil penyedia modelnya secara langsung.

### Konsep Implementasi Utama

Bagian berikut menunjukkan implementasi agen di sisi server dan penanganan host di sisi klien untuk setiap kapabilitas:

#### Streaming & Pembaruan Progres - Status Tugas Waktu Nyata

Streaming memungkinkan agen memberikan pembaruan progres waktu nyata selama tugas yang berjalan lama, sehingga pengguna tetap mendapatkan informasi tentang status tugas dan hasil sementara.

**Implementasi Server (agen mengirim notifikasi progres):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Implementasi Klien (host menerima pembaruan progres):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elisitasi - Meminta Masukan Pengguna

Elisitasi memungkinkan agen meminta masukan pengguna saat eksekusi berlangsung. Ini penting untuk konfirmasi, klarifikasi, atau persetujuan selama tugas yang berjalan lama.

**Implementasi Server (agen meminta konfirmasi):**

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

**Implementasi Klien (host menyediakan callback elisitasi):**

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

#### Pemanggilan model

Alat riset dalam contoh ini adalah demo protokol, bukan peneliti AI: alat ini menyimulasikan progres dan secara eksplisit melaporkan bahwa sumber maupun model tidak dikueri. Saat server memerlukan konten yang dihasilkan model, panggil penyedia yang dikonfigurasikan secara langsung. Panduan migrasi Agent Framework terkini tidak menganjurkan integrasi sampling MCP baru yang diprakarsai server.

#### Pemutaran ulang peristiwa dengan penyimpanan peristiwa

Server meneruskan `EventStore` ke `MCPServer.streamable_http_app` agar transport dapat memutar ulang peristiwa yang tersimpan. `SimpleEventStore` berada di memori dan hanya bertahan selama proses server berjalan. Klien SDK 2.x dalam contoh ini tidak mempertahankan ID sesi atau melanjutkan setelah proses klien dimulai ulang.

**Implementasi Penyimpanan Peristiwa (server menyimpan status sesi):**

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

Aplikasi host dapat menyambung kembali dan meminta pemutaran ulang jika menyimpan status transport yang diperlukan. Contoh ini sengaja tidak menerapkan persistensi status di sisi klien; aplikasi produksi sebaiknya menggunakan siklus hidup SDK terkini dan penyimpanan tugas durable alih-alih menyalin pola file token lama.

### Organisasi Kode

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Gambar 5:</strong> Arsitektur sistem agen berbasis MCP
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

**File Utama:**

- **`server/server.py`** - Server MCP dengan konfirmasi perjalanan, simulasi riset, pembaruan progres, dan penyimpanan peristiwa opsional
- **`client/client.py`** - Klien interaktif MCP SDK 2.x dengan API Streamable HTTP, progres, dan elisitasi terkini
- **`client/long_running_client.py`** - Demo notifikasi progres noninteraktif
- **`server/event_store.py`** - Implementasi penyimpanan peristiwa dalam memori dan SQLite

## Memperluas ke Komunikasi Multi-Agen di MCP

Implementasi di atas dapat diperluas ke sistem multi-agen dengan meningkatkan kecerdasan dan cakupan aplikasi host:

- **Dekomposisi Tugas Cerdas**: Host menganalisis permintaan pengguna yang kompleks dan memecahnya menjadi subtugas untuk berbagai agen khusus
- **Koordinasi Multi-Server**: Host mempertahankan koneksi ke beberapa server MCP, yang masing-masing mengekspos kapabilitas agen yang berbeda
- **Manajemen Status Tugas**: Host melacak progres di berbagai tugas agen yang berjalan serentak, serta menangani dependensi dan pengurutan
- **Ketahanan & Percobaan Ulang**: Host mengelola kegagalan, menerapkan logika percobaan ulang, dan mengalihkan tugas saat agen tidak tersedia
- **Sintesis Hasil**: Host menggabungkan keluaran dari beberapa agen menjadi hasil akhir yang koheren

Host berkembang dari klien sederhana menjadi orkestrator cerdas, mengoordinasikan kapabilitas agen terdistribusi sekaligus mempertahankan fondasi protokol MCP yang sama.

## Kesimpulan

Alat MCP dapat mengekspos progres dan meminta masukan pengguna tanpa mengambil alih tanggung jawab host atas penyedia model. Tetapkan status klien/server secara eksplisit, dan gunakan penyimpanan durable saat tugas harus tetap ada setelah proses dimulai ulang.

## Memulai

Siap membangun sistem agen-ke-agen Anda sendiri? Ikuti langkah-langkah berikut:

### 1. Jalankan Demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Perintah yang tersedia dalam mode interaktif:**

- `travel_agent` - Pesan perjalanan dengan konfirmasi harga melalui elisitasi
- `research_agent` - Simulasikan alur kerja riset (sumber maupun model tidak dikueri)
- `list` - Tampilkan semua alat yang tersedia
- `help` - Tampilkan bantuan perintah terperinci
- `quit` - Keluar dari klien

Jalankan demo progres singkat di terminal lain dengan:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Penyimpanan peristiwa dalam memori akan hilang saat server berhenti. Contoh ini tidak melanjutkan klien setelah proses dimulai ulang.

### 2. Jelajahi dan Kembangkan

- **Jelajahi contoh-contohnya**: Lihat [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents) ini
- **Bergabung dengan komunitas**: Ikut serta dalam diskusi MCP di GitHub
- **Bereksperimen**: Mulai dengan alat sederhana, lalu tambahkan notifikasi progres, elisitasi, dan koordinasi multi-agen

Ini menunjukkan bagaimana MCP memungkinkan perilaku agen cerdas sambil mempertahankan kesederhanaan berbasis alat.

Secara keseluruhan, spesifikasi protokol MCP berkembang pesat; pembaca disarankan untuk meninjau situs web dokumentasi resmi guna mendapatkan pembaruan terbaru - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->