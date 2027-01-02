# Membuat Agen AI Lokal Menggunakan Microsoft Foundry Local dan Qwen

![Membuat Agen AI Lokal](../../../translated_images/id/lesson-17-thumbnail.f86434c595a408fc.webp)

Pelajaran sebelumnya menskalakan agen *naik* ke cloud. Pelajaran ini membawanya *turun* ke satu mesin. Di akhir pelajaran, Anda akan memiliki asisten rekayasa yang berfungsi, mampu bernalar, memanggil alat, membaca file Anda, dan menelusuri dokumentasi Anda — **tanpa satu pun panggilan inferensi cloud.**

Mengapa Anda menginginkan hal itu? Tiga alasan yang sering muncul dalam pekerjaan rekayasa nyata:

- **Privasi.** Kode dan dokumen tidak pernah meninggalkan mesin. Tidak ada prompt, cuplikan, atau data pelanggan yang melintasi batas jaringan.
- **Biaya.** Inferensi lokal tidak dikenai biaya per token. Anda dapat terus melakukan iterasi sepanjang hari hanya dengan biaya listrik.
- **Luring.** Di pesawat, fasilitas aman, atau saat terjadi gangguan, agen tetap berfungsi.

Komprominya adalah Anda menukar model cloud terdepan dengan **Model Bahasa Kecil (SLM)** yang berjalan di CPU, GPU, atau NPU Anda. Pelajaran ini membahas cara membangun agen yang *andal* dalam batasan tersebut, bukan berpura-pura bahwa batasan itu tidak ada.

## Pendahuluan

Pelajaran ini akan membahas:

- **Model Bahasa Kecil (SLM)** — apa itu, keunggulannya, serta hal-hal yang kurang dikuasainya.
- **Microsoft Foundry Local** — runtime yang mengunduh dan menyajikan model langsung di perangkat melalui **API yang kompatibel dengan OpenAI**.
- **Model Qwen dengan pemanggilan fungsi** — SLM yang andal menghasilkan pemanggilan alat, sehingga memungkinkan *agen* (bukan sekadar obrolan lokal) lokal.
- **Alat lokal, RAG lokal, dan MCP lokal** — memberi kemampuan kepada agen tanpa cloud.
- **Pola hibrida** — kapan semuanya tetap lokal dan kapan menggunakan cloud.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Menjelaskan kompromi SLM dan memilih kasus penggunaan agen lokal yang sesuai.
- Menyajikan model Qwen secara lokal dengan Foundry Local dan menghubungkannya melalui endpoint yang kompatibel dengan OpenAI.
- Membangun agen pemanggil alat yang berjalan sepenuhnya di komputer kerja Anda.
- Menambahkan RAG lokal pada dokumen Anda sendiri menggunakan basis data vektor lokal (Chroma).
- Menghubungkan agen ke server MCP lokal dan mempertimbangkan rancangan lokal/dan cloud.

## Prasyarat

Pelajaran ini mengasumsikan Anda telah menyelesaikan pelajaran sebelumnya dan memahami:

- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [RAG Agentik](../05-agentic-rag/README.md) (Pelajaran 5).
- [Protokol Agentik / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- Microsoft Agent Framework [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).

Anda juga memerlukan:

- Komputer kerja untuk pengembangan. **RAM 8 GB adalah batas minimum yang realistis**; RAM 16 GB atau lebih memadai. GPU atau NPU akan membantu, tetapi tidak wajib.
- **Microsoft Foundry Local** terpasang (lihat bagian penyiapan di bawah).
- Python 3.12+ dan paket-paket di repositori [`requirements.txt`](../../../requirements.txt), serta `foundry-local-sdk` (2.x), `openai`, dan `chromadb` untuk pelajaran ini.

## Model Bahasa Kecil: Alat yang Tepat untuk Pekerjaan Lokal

Model cloud terdepan memiliki ratusan miliar parameter dan didukung pusat data. SLM memiliki beberapa miliar parameter dan harus muat dalam RAM laptop Anda. Perbedaan itu menetapkan ekspektasi yang jelas.

**SLM unggul dalam:**

- Tugas terstruktur dan terbatas — klasifikasi, ekstraksi, peringkasan dokumen yang diketahui.
- **Pemanggilan alat** — menentukan fungsi yang akan dipanggil beserta argumennya.
- Iterasi cepat, murah, dan privat pada data Anda sendiri.

**SLM kurang unggul dalam:**

- Penalaran terbuka bertahap yang melibatkan konteks besar.
- Pengetahuan umum yang luas (cakupan yang pernah dipelajari lebih sedikit dan lebih mudah terlupakan).

Karena itu, strategi yang paling efektif untuk agen lokal adalah: **biarkan SLM mengoordinasikan, dan biarkan alat menangani pekerjaan berat.** Model tidak perlu *mengetahui* basis kode Anda — model hanya perlu tahu kapan harus memanggil `read_file` dan `search_docs`. Hal ini sangat sesuai dengan keunggulan SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** adalah runtime ringan yang mengunduh, mengelola, dan menyajikan model sepenuhnya di mesin Anda. Fitur terpentingnya bagi kita adalah runtime ini menyediakan **endpoint HTTP yang kompatibel dengan OpenAI** — artinya OpenAI SDK dan klien OpenAI milik Microsoft Agent Framework dapat menggunakannya hanya dengan mengubah `base_url`. Semua yang telah Anda pelajari tentang membangun agen dapat langsung diterapkan; hanya endpoint-nya yang berpindah dari cloud ke `localhost`.

Foundry Local juga secara otomatis memilih versi model yang paling sesuai dengan perangkat keras Anda — versi CPU, CUDA/GPU, atau NPU — jadi Anda tidak perlu mengoptimalkannya secara manual untuk setiap mesin.

### Penyiapan

Instal Foundry Local (lihat [dokumentasi](https://learn.microsoft.com/azure/foundry-local/get-started) untuk OS Anda), lalu pastikan semuanya berfungsi:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Setelah layanan berjalan, Anda memiliki endpoint lokal yang kompatibel dengan OpenAI (biasanya `http://localhost:PORT/v1`). Notebook ini menggunakan `foundry-local-sdk` untuk mengunduh dan memuat model serta memulai endpoint itu sendiri, lalu membaca URL dari SDK, sehingga Anda tidak perlu menetapkan port secara langsung.

## Pemanggilan Fungsi Qwen: Mengapa Penting

Agen hanya bisa disebut agen jika mampu memanggil alat. Banyak SLM dapat mengobrol, tetapi menghasilkan pemanggilan alat yang tidak andal atau formatnya keliru. **Model** Qwen dilatih untuk pemanggilan fungsi dan secara konsisten menghasilkan struktur pemanggilan alat dengan format yang benar — inilah yang mengubah model obrolan lokal menjadi *agen*.

Alurnya adalah siklus pemanggilan alat standar yang sudah Anda kenal, hanya saja berjalan di perangkat:

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## RAG Lokal

Pencarian dokumentasi adalah salah satu hal yang membuat agen lokal sangat berguna. Daripada berharap SLM telah menghafal dokumentasi kerangka kerja Anda, sematkan dokumentasi itu ke dalam **basis data vektor lokal** dan biarkan agen mengambil bagian yang relevan sesuai kebutuhan.

Kita menggunakan **Chroma**, penyimpanan vektor tertanam yang berjalan dalam proses tanpa server yang perlu dikelola. Seluruh alurnya lokal: model penyematan lokal → vektor lokal → pengambilan lokal → SLM lokal.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ini adalah pola RAG Agentik yang sama dari Pelajaran 5 — bedanya hanya semua komponennya berjalan di mesin Anda.

## Server MCP Lokal

[MCP](../11-agentic-protocols/README.md) adalah protokol transportasi, bukan layanan cloud. Server MCP dapat berjalan sebagai proses lokal di `stdio`, menyediakan alat bagi agen Anda melalui protokol standar. Dengan begitu, Anda dapat menggunakan kembali ekosistem server MCP yang terus berkembang — akses sistem berkas, operasi git, kueri basis data — sepenuhnya luring.

Postur keamanannya berbeda dari cloud, tetapi bukan berarti tidak ada: server MCP lokal tetap berjalan dengan izin pengguna Anda, jadi batasi cakupan hal-hal yang dapat diaksesnya (direktori proyek, bukan seluruh folder beranda Anda) dan perlakukan keluarannya sebagai masukan yang perlu divalidasi.

## Pola Hibrida Cloud dan Lokal

Mengutamakan lokal bukan berarti hanya menggunakan lokal. Sistem yang matang menentukan rute berdasarkan sensitivitas dan tingkat kesulitan:

| Situasi | Lokasi berjalan |
| --- | --- |
| Kode sensitif / data, atau kondisi luring | **SLM lokal** |
| Tugas sederhana dan terbatas | **SLM lokal** (murah, cepat) |
| Penalaran sulit bertahap pada data yang tidak sensitif | **Model cloud** |
| Semua hal, saat terjadi gangguan | **SLM lokal** (degradasi yang lancar) |

Ini mencerminkan gagasan **perutean model** dari Pelajaran 16 — hanya saja kini salah satu "model" adalah mesin Anda sendiri. Rancangan yang tangguh beralih ke lokal saat cloud tidak tersedia, sehingga kualitas agen menurun alih-alih gagal sepenuhnya.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Praktik Langsung: Asisten Rekayasa Lokal

Buka [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) dan ikuti langkah-langkahnya. Anda akan membangun **asisten rekayasa lokal** yang berjalan sepenuhnya di komputer kerja Anda dan dapat:

1. **Memanggil alat** — melalui pemanggilan fungsi Qwen menggunakan Foundry Local.
2. **Melakukan operasi file lokal** — mencantumkan dan membaca file di direktori proyek.
3. **Menganalisis kode** — melaporkan metrik dasar pada file sumber.
4. **Menelusuri dokumentasi** — RAG lokal pada folder dokumentasi menggunakan Chroma.
5. **Menggunakan MCP** — terhubung ke server MCP lokal (dengan melewati langkah ini secara aman jika tidak ada server yang dikonfigurasi).

Tidak ada inferensi cloud yang digunakan sama sekali.

### Panduan Langkah demi Langkah

Asisten terhubung ke Foundry Local melalui endpoint yang kompatibel dengan OpenAI, sehingga kode agennya hampir sama dengan pelajaran cloud — hanya kliennya yang berubah:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Alat-alatnya adalah fungsi Python biasa yang dibatasi pada direktori proyek:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Perhatikan pemeriksaan sandbox — bahkan secara lokal, alat yang membaca sembarang jalur merupakan risiko. Notebook ini membatasi setiap alat pada satu akar proyek.

## Uji Pemahaman

Uji pemahaman Anda sebelum melanjutkan ke tugas.

**1. Sebutkan dua alasan konkret untuk menjalankan agen secara lokal alih-alih di cloud.**

<details>
<summary>Jawaban</summary>

Dua dari berikut ini: **privasi** (kode dan data tidak pernah meninggalkan mesin), **biaya** (tidak ada tagihan inferensi per token)dan **kemampuan luring** (berfungsi tanpa jaringan — di pesawat, fasilitas aman, atau saat terjadi gangguan). Batasan kepatuhan/peraturan yang melarang pengiriman data ke luar perangkat merupakan alasan umum terkait privasi.
</details>

**2. Bagaimana pembagian tugas yang disarankan antara SLM dan alat-alatnya dalam agen lokal, dan mengapa?**

<details>
<summary>Jawaban</summary>

Biarkan SLM **mengoordinasikan** (menentukan alat yang akan dipanggil beserta argumennya) dan biarkan **alat menangani pekerjaan berat** (membaca file, mengambil dokumentasi, menghitung hasil). SLM unggul dalam keputusan terbatas seperti pemilihan alat, tetapi kurang unggul dalam pengetahuan luas dan penalaran panjang bertahap, jadi mengandalkan alat memanfaatkan keunggulannya.
</details>

**3. Apa yang memungkinkan kode agen cloud digunakan kembali dengan Foundry Local?**

<details>
<summary>Jawaban</summary>

Foundry Local menyediakan **endpoint HTTP yang kompatibel dengan OpenAI**. OpenAI SDK dan klien OpenAI milik Agent Framework dapat menggunakannya dengan hanya mengubah `base_url` (dan menggunakan kunci API lokal sebagai placeholder). Bagian lain dari kode agen tetap sama.
</details>

**4. Mengapa kita secara khusus menggunakan model Qwen dengan pemanggilan fungsi, bukan sembarang SLM?**

<details>
<summary>Jawaban</summary>

Karena agen harus menghasilkan **pemanggilan alat**. yang andal dan formatnya benar. Banyak SLM dapat mengobrol, tetapi menghasilkan struktur pemanggilan alat dengan format keliru atau tidak konsisten. Model Qwen dilatih untuk pemanggilan fungsi dan menghasilkan pemanggilan alat yang konsisten, sehingga model obrolan lokal dapat menjadi agen lokal yang berfungsi.
</details>

**5. Dalam alur RAG lokal, komponen mana saja yang berjalan di mesin?**

<details>
<summary>Jawaban</summary>

Semuanya: model penyematan, basis data vektor (Chroma, di disk), langkah pengambilan, dan SLM. Dokumen disematkan, disimpan, dan diambil secara lokal, lalu diproses oleh model lokal — tidak ada komponen yang terhubung ke cloud.
</details>

**6. Server MCP lokal berjalan di mesin Anda. Apakah itu otomatis membuatnya aman? Tindakan pencegahan apa yang tetap perlu Anda lakukan?**

<details>
<summary>Jawaban</summary>

Tidak. Server MCP lokal berjalan dengan izin pengguna Anda, jadi server itu dapat mengakses apa pun yang dapat Anda akses. Batasi cakupannya hanya pada hal yang diperlukan (misalnya, satu direktori proyek alih-alih seluruh folder beranda Anda) dan perlakukan keluarannya sebagai masukan yang perlu divalidasi sebelum ditindaklanjuti.
</details>

**7. Jelaskan aturan perutean hibrida yang masuk akal dan melibatkan model lokal.**

<details>
<summary>Jawaban</summary>

Arahkan permintaan sensitif atau luring ke SLM lokal; arahkan tugas sederhana dan terbatas ke SLM lokal demi kecepatan dan biaya; arahkan penalaran sulit bertahap pada data yang tidak sensitif ke model cloud; dan beralihlah ke SLM lokal jika cloud tidak tersedia agar kualitas agen menurun dengan lancar, bukan gagal. Ini adalah perutean model (Pelajaran 16) dengan mesin lokal sebagai salah satu modelnya.
</details>

**8. Berapa kapasitas RAM minimum yang realistis untuk menjalankan agen lokal dalam pelajaran ini, dan apa manfaat RAM yang lebih besar?**

<details>
<summary>Jawaban</summary>

Sekitar **8 GB** adalah batas minimum yang realistis; 16 GB atau lebih memadai. RAM yang lebih besar memungkinkan Anda menjalankan model yang lebih besar dan lebih mumpuni serta menyimpan lebih banyak konteks di memori. GPU atau NPU mempercepat inferensi, tetapi tidak wajib — Foundry Local memilih versi CPU saat akselerator tidak tersedia.
</details>

## Tugas

Kembangkan asisten rekayasa lokal menjadi **peninjau dokumentasi lokal** untuk proyek kecil pilihan Anda (gunakan salah satu folder pelajaran di repo ini jika Anda mau).

Tugas Anda harus mencakup:

1. **Indeks folder dokumentasi nyata/folder kode** ke dalam Chroma (setidaknya lima file).
2. **Tambahkan sebuah `find_todos` alat** yang memindai proyek untuk mencari `TODO`/`FIXME` komentar dan mengembalikannya beserta nama file dan nomor baris — dengan tetap menggunakan pemeriksaan sandbox yang sama seperti `read_file`.
3. **Ajukan tiga pertanyaan kepada agen** yang mengharuskannya menggabungkan penggunaan beberapa alat: satu pertanyaan RAG murni, satu yang mengharuskannya membaca file tertentu, dan satu yang mengharuskannya mencari TODO.
4. **Ukur kinerjanya**: catat waktu untuk setiap dari ketiga respons tersebut di sel Markdown. Berikan komentar apakah latensinya dapat diterima untuk alur kerja yang Anda inginkan.

Kemudian tulis paragraf singkat tentang **apa yang akan Anda pindahkan ke cloud dan apa yang akan tetap Anda jalankan secara lokal** untuk peninjau ini, serta alasannya. Penilaian didasarkan pada apakah komponen lokal terhubung dengan benar dan apakah penalaran hibrida Anda masuk akal — bukan pada kualitas model.

## Ringkasan

Dalam pelajaran ini, Anda membuat agen yang berjalan sepenuhnya di komputer Anda sendiri:

- **SLM** mengorbankan keluasan demi privasi, biaya, dan kemampuan beroperasi secara luring — serta unggul saat **mengorkestrasi alat** alih-alih menyimpan semua pengetahuan itu sendiri.
- **Foundry Local** menyediakan model di perangkat melalui **endpoint yang kompatibel dengan OpenAI**, sehingga kode agen cloud Anda dapat digunakan dengan hanya mengubah satu baris.
- **Model Qwen dengan pemanggilan fungsi** memungkinkan pemanggilan alat lokal yang andal — dan karenanya memungkinkan *agen* lokal.
- **RAG lokal** (Chroma) dan **MCP lokal** memberi agen kemampuan tanpa data meninggalkan komputer.
- **Pola hibrida** memungkinkan perutean berdasarkan sensitivitas dan tingkat kesulitan, dengan sistem lokal sebagai opsi cadangan yang tetap berfungsi.

Dengan ini, rangkaian pelajaran tentang penerapan selesai: Pelajaran 16 meningkatkan skala agen hingga ke Microsoft Foundry, sedangkan pelajaran ini memperkecil skalanya hingga dapat berjalan di satu workstation. Pelajaran berikutnya membahas cara menjaga keamanan agen yang telah diterapkan.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentasi Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentasi pemanggilan fungsi Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Basis data vektor Chroma</a>

## Pelajaran Sebelumnya

[Menerapkan Agen yang Dapat Diskalakan](../16-deploying-scalable-agents/README.md)

## Pelajaran Berikutnya

[Mengamankan Agen AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->