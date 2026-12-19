# Membangun Sistem Komunikasi Agen-ke-Agen dengan MCP

> Contoh ini menggunakan MCP Python SDK 2.3.0 untuk mendemonstrasikan Streamable HTTP, pembaruan progres, permintaan input manusia, dan penyimpanan peristiwa dalam memori. Contoh ini tidak menyimpan sesi klien setelah proses dimulai ulang. Pengambilan sampel yang diprakarsai server tidak digunakan; hubungkan penyedia model secara langsung saat server membutuhkan konten yang dihasilkan model.

MCP menyediakan cara standar bagi host untuk terhubung ke alat dan data. Contoh ini berfokus pada pola SDK terkini untuk Streamable HTTP, notifikasi progres, dan permintaan input. Untuk panduan integrasi Agent Framework terkini, lihat [panduan migrasi MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

Klien mandiri menggunakan `ClientSession` untuk mendemonstrasikan callback progres dan permintaan input di tingkat protokol secara langsung. Ini berbeda dari memasukkan sesi tingkat rendah ke alat MCP Agent Framework; untuk alat MCP yang dikelola framework, gunakan `mcp.Client` siklus hidup tingkat tinggi yang dijelaskan dalam panduan migrasi.

## Kesalahpahaman tentang/Agen dan Alat

Seiring makin banyak pengembang menjajaki alat dengan perilaku agentik (berjalan dalam waktu lama, mungkin memerlukan masukan tambahan di tengah eksekusi, dll.), muncul kesalahpahaman umum bahwa MCP pada dasarnya tidak cocok karena contoh awal primitif alatnya berfokus pada pola permintaan-tanggapan sederhana.

Alat MCP dapat mendukung perilaku agen yang berjalan lama jika host dan server menerapkan fitur protokol yang relevan:

- **Streaming & Hasil Parsial**: Pembaruan progres secara real-time selama eksekusi
- **Pemutaran ulang peristiwa**: Server dapat menyediakan penyimpanan peristiwa untuk alur penyambungan ulang yang didukung; penyimpanan dalam contoh ini berada di memori dan tidak persisten.
- **Persistensi**: Sumber daya persisten dapat menyimpan status tugas saat server dimulai ulang jika didukung oleh penyimpanan persisten.
- **Interaksi multi-giliran**: Permintaan input memungkinkan server meminta masukan manusia. Untuk konten yang dihasilkan model, panggil penyedia secara langsung alih-alih memulai integrasi pengambilan sampel baru yang diprakarsai server.

Fitur-fitur ini dapat digabungkan untuk memungkinkan aplikasi agentik dan multiagen yang kompleks, semuanya diterapkan menggunakan protokol MCP.

Sebagai acuan, kita akan menyebut agen sebagai "alat" yang tersedia di server MCP. Ini mengandaikan adanya aplikasi host yang menerapkan klien MCP untuk membuat sesi dengan server MCP dan memanggil agen tersebut.

## Apa yang Membuat Alat MCP "Agentik"?

Sebelum membahas implementasi, mari kita tentukan kemampuan infrastruktur yang diperlukan untuk mendukung agen yang berjalan lama.

> Kita akan mendefinisikan agen sebagai entitas yang dapat beroperasi secara otonom dalam waktu lama, mampu menangani tugas kompleks yang mungkin memerlukan beberapa interaksi atau penyesuaian berdasarkan umpan balik real-time.

### 1. Streaming & Hasil Parsial

Pola permintaan-tanggapan tradisional tidak cocok untuk tugas yang berjalan lama. Agen perlu menyediakan:

- Pembaruan progres secara real-time
- Hasil antara

**Dukungan MCP**: Notifikasi pembaruan sumber daya memungkinkan streaming hasil parsial, tetapi perlu dirancang dengan cermat agar tidak bertentangan dengan model permintaan/tanggapan 1:1 JSON-RPC.

| Fitur                    | Kasus Penggunaan                                                                                                                                                                       | Dukungan MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Pembaruan Progres Real-time | Pengguna meminta tugas migrasi basis kode. Agen mengalirkan progres: "10% - Menganalisis dependensi... 25% - Mengonversi file TypeScript... 50% - Memperbarui impor..."          | ✅ Notifikasi progres                                                                  |
| Hasil Parsial            | Tugas "Buat buku" mengalirkan hasil parsial, misalnya 1) Garis besar alur cerita, 2) Daftar bab, 3) Setiap bab saat selesai. Host dapat memeriksa, membatalkan, atau mengalihkan proses kapan saja. | ✅ Notifikasi dapat "diperluas" untuk menyertakan hasil parsial; lihat proposal di PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Gambar 1:</strong> Diagram ini menggambarkan cara agen MCP mengalirkan pembaruan progres real-time dan hasil parsial ke aplikasi host selama tugas yang berjalan lama, sehingga pengguna dapat memantau eksekusi secara real-time.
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

### 2. Kemampuan Melanjutkan

Agen harus dapat menangani gangguan jaringan dengan baik:

- Menyambung kembali setelah (klien) terputus
- Melanjutkan dari posisi terakhir (pengiriman ulang pesan)

**Dukungan MCP**: Streamable HTTP dapat memutar ulang peristiwa yang tersimpan jika server menyediakan penyimpanan peristiwa. Penyimpanan di repositori ini `SimpleEventStore` berada di memori, sehingga isinya hilang saat server berhenti. Contoh klien SDK 2.x di sini mencakup koneksi aktif; contoh tersebut tidak menyimpan ID sesi klien atau melanjutkan proses klien setelah dimulai ulang.

| Fitur      | Kasus Penggunaan                                                                                                                                                   | Dukungan MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Pemutaran ulang peristiwa | Klien tersambung kembali saat server masih berjalan dan meminta peristiwa setelah ID peristiwa yang tersimpan. | ✅ Streamable HTTP dapat memutar ulang peristiwa jika penyimpanan peristiwa dikonfigurasi; contoh ini menggunakan penyimpanan dalam memori. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Gambar 2:</strong> Diagram ini menunjukkan pola pemutaran ulang peristiwa di sisi server. Penyimpanan dalam memori pada contoh ini tidak bertahan setelah server dimulai ulang, dan kliennya tidak menyimpan status sesi.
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

### 3. Persistensi

Agen yang berjalan lama memerlukan status persisten:

- Hasil tetap tersedia setelah server dimulai ulang
- Status dapat diambil melalui jalur terpisah
- Pelacakan progres lintas sesi

**Dukungan MCP**: MCP kini mendukung jenis nilai kembalian tautan Resource untuk pemanggilan alat. Salah satu pola yang mungkin digunakan saat ini adalah merancang alat yang membuat resource lalu langsung mengembalikan tautan resource. Alat dapat terus menangani tugas di latar belakang dan memperbarui resource tersebut. Selanjutnya, klien dapat memilih untuk melakukan polling terhadap status resource ini guna memperoleh hasil parsial atau lengkap (bergantung pada pembaruan resource yang disediakan server) atau berlangganan ke resource tersebut untuk menerima notifikasi pembaruan.

Salah satu keterbatasannya adalah polling resource atau berlangganan pembaruan dapat menghabiskan sumber daya dan berdampak pada skala. Ada proposal komunitas terbuka (termasuk #992) yang menjajaki kemungkinan menyertakan webhook atau pemicu yang dapat dipanggil server untuk memberi tahu klien/aplikasi host tentang pembaruan.

| Fitur    | Kasus Penggunaan                                                                                                                                        | Dukungan MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Persistensi | Server mengalami crash saat tugas migrasi data berlangsung. Hasil dan progres tetap tersedia setelah dimulai ulang; klien dapat memeriksa status dan melanjutkan dari resource persisten. | ✅ Tautan resource dengan penyimpanan persisten dan notifikasi status |

Saat ini, pola umum adalah merancang alat yang membuat resource lalu langsung mengembalikan tautan resource. Alat dapat menangani tugas di latar belakang, mengirim notifikasi resource yang berfungsi sebagai pembaruan progres atau menyertakan hasil parsial, serta memperbarui konten resource sesuai kebutuhan.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Gambar 3:</strong> Diagram ini menunjukkan cara agen MCP menggunakan resource persisten dan notifikasi status untuk memastikan tugas yang berjalan lama tetap tersedia setelah server dimulai ulang, sehingga klien dapat memeriksa progres dan mengambil hasil bahkan setelah terjadi kegagalan.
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

Agen sering memerlukan masukan tambahan di tengah eksekusi:

- Klarifikasi atau persetujuan manusia
- Bantuan AI untuk keputusan kompleks
- Penyesuaian parameter secara dinamis

**Dukungan MCP**: Permintaan input mendukung masukan manusia. Panduan migrasi Agent Framework tidak lagi menganjurkan integrasi pengambilan sampel MCP baru yang diprakarsai server; panggil penyedia model secara langsung dari server saat konten yang dihasilkan AI diperlukan.

| Fitur                 | Kasus Penggunaan                                                                                                                                     | Dukungan MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Interaksi Multi-Giliran | Agen pemesanan perjalanan meminta konfirmasi harga dari pengguna sebelum menyelesaikan transaksi pemesanan. | ✅ Permintaan input untuk masukan manusia |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>Gambar 4:</strong> Diagram ini menggambarkan cara server MCP dapat meminta masukan manusia di tengah eksekusi; pemanggilan model tetap menjadi tanggung jawab/penyedia aplikasi.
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

## Menerapkan Agen MCP yang Berjalan Lama - Ikhtisar Kode

Contoh ini menggunakan MCP Python SDK 2.3.0 dengan Streamable HTTP. Contoh ini mendemonstrasikan notifikasi progres dan permintaan input; server juga menyertakan penyimpanan peristiwa dalam memori untuk mengilustrasikan pemutaran ulang peristiwa. Klien interaktif tidak menyimpan ID sesi atau melanjutkan sesi setelah proses dimulai ulang.

Secara khusus, kita menerapkan server dengan dua alat agen utama:

- **Agen Perjalanan** - Menyimulasikan layanan pemesanan perjalanan dengan konfirmasi harga melalui permintaan input
- **Agen Riset** - Menyimulasikan alur kerja riset dan melaporkan bahwa sumber maupun model tidak dikueri

Kedua alat mendemonstrasikan pembaruan progres. Alat perjalanan juga meminta konfirmasi manusia melalui permintaan input. Alat riset sengaja menghindari pengambilan sampel yang diprakarsai server; server produksi sebaiknya memanggil penyedia modelnya secara langsung.

### Konsep Implementasi Utama

Bagian berikut menunjukkan implementasi agen di sisi server dan penanganan host di sisi klien untuk setiap kemampuan:

#### Streaming & Pembaruan Progres - Status Tugas Real-time

Streaming memungkinkan agen memberikan pembaruan progres secara real-time selama tugas yang berjalan lama, sehingga pengguna mengetahui status tugas dan hasil antaranya.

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

#### Permintaan Input - Meminta Masukan Pengguna

Permintaan input memungkinkan agen meminta masukan pengguna di tengah eksekusi. Ini penting untuk konfirmasi, klarifikasi, atau persetujuan selama tugas yang berjalan lama.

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

**Implementasi Klien (host menyediakan callback permintaan input):**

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

Alat riset dalam contoh ini adalah demonstrasi protokol, bukan peneliti AI: alat ini menyimulasikan progres dan secara eksplisit melaporkan bahwa sumber maupun model tidak dikueri. Saat server membutuhkan konten yang dihasilkan model, panggil penyedia yang dikonfigurasikan secara langsung. Panduan migrasi Agent Framework terkini tidak lagi menganjurkan integrasi pengambilan sampel MCP baru yang diprakarsai server.

#### Pemutaran ulang peristiwa dengan penyimpanan peristiwa

Server meneruskan sebuah `EventStore` ke `MCPServer.streamable_http_app` agar transport dapat memutar ulang peristiwa yang tersimpan. `SimpleEventStore` berada di memori dan hanya bertahan selama proses server berjalan. Klien SDK 2.x dalam contoh ini tidak menyimpan ID sesi atau melanjutkan sesi setelah proses klien dimulai ulang.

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

Aplikasi host dapat tersambung kembali dan meminta pemutaran ulang jika tetap menyimpan status transport yang diperlukan. Contoh ini sengaja tidak menerapkan persistensi status di sisi klien; aplikasi produksi sebaiknya menggunakan siklus hidup SDK terkini dan penyimpanan tugas yang persisten alih-alih menyalin pola file token lama.

### Susunan Kode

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
- **`client/client.py`** - Klien interaktif MCP SDK 2.x dengan API Streamable HTTP, progres, dan permintaan input terkini
- **`client/long_running_client.py`** - Demo notifikasi progres noninteraktif
- **`server/event_store.py`** - Implementasi penyimpanan peristiwa dalam memori dan SQLite

## Mengembangkan Komunikasi Multiagen di MCP

Implementasi di atas dapat dikembangkan menjadi sistem multiagen dengan meningkatkan kecerdasan dan cakupan aplikasi host:

- **Penguraian Tugas Cerdas**: Host menganalisis permintaan pengguna yang kompleks dan memecahnya menjadi subtugas untuk agen khusus yang berbeda
- **Koordinasi Multi-Server**: Host mempertahankan koneksi ke beberapa server MCP, yang masing-masing menyediakan kemampuan agen yang berbeda
- **Pengelolaan Status Tugas**: Host melacak progres beberapa tugas agen yang berjalan bersamaan, serta menangani dependensi dan pengurutan
- **Ketahanan & Percobaan Ulang**: Host mengelola kegagalan, menerapkan logika percobaan ulang, dan mengalihkan tugas saat agen tidak tersedia
- **Sintesis Hasil**: Host menggabungkan keluaran dari beberapa agen menjadi hasil akhir yang koheren

Host berkembang dari klien sederhana menjadi pengatur cerdas yang mengoordinasikan kemampuan agen terdistribusi dengan tetap menggunakan fondasi protokol MCP yang sama.

## Kesimpulan

Alat MCP dapat menyediakan progres dan meminta masukan pengguna tanpa mengambil alih tanggung jawab host atas penyedia model. Nyatakan status klien/dan server secara eksplisit, serta gunakan penyimpanan persisten jika tugas harus tetap tersedia setelah proses dimulai ulang.

## Memulai

Siap membangun sistem agent2agent Anda sendiri? Ikuti langkah-langkah berikut:

### 1. Jalankan Demo

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**Perintah yang tersedia dalam mode interaktif:**

- `travel_agent` - Pesan perjalanan dengan konfirmasi harga melalui permintaan input
- `research_agent` - Simulasikan alur kerja riset (sumber maupun model tidak dikueri)
- `list` - Tampilkan semua alat yang tersedia
- `help` - Tampilkan bantuan perintah terperinci
- `quit` - Keluar dari klien

Jalankan demo progres singkat di terminal lain dengan:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Penyimpanan peristiwa dalam memori akan hilang saat server berhenti. Contoh ini tidak melanjutkan sesi klien setelah proses dimulai ulang.

### 2. Jelajahi dan Kembangkan

- **Jelajahi contoh-contohnya**: Lihat [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **Bergabunglah dengan komunitas**: Ikut serta dalam diskusi MCP di GitHub
- **Bereksperimen**: Mulailah dengan alat sederhana, lalu tambahkan notifikasi progres, permintaan input, dan koordinasi multiagen

Ini menunjukkan bagaimana MCP memungkinkan perilaku agen yang cerdas sambil mempertahankan kesederhanaan berbasis alat.

Secara keseluruhan, spesifikasi protokol MCP berkembang pesat; pembaca disarankan untuk meninjau situs web dokumentasi resmi guna memperoleh pembaruan terbaru - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->