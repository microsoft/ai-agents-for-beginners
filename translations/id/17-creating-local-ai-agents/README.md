# Membuat Agen AI Lokal Menggunakan Microsoft Foundry Local dan Qwen

![Membuat Agen AI Lokal](../../../translated_images/id/lesson-17-thumbnail.f86434c595a408fc.webp)

Pelajaran sebelumnya mengembangkan agen ke *cloud*. Pelajaran ini membawa mereka *ke bawah* ke dalam satu mesin. Pada akhir pelajaran ini Anda akan memiliki asisten rekayasa yang berfungsi yang dapat bernalar, memanggil alat, membaca file Anda, dan mencari dokumentasi Anda — **tanpa satu pun panggilan inferensi cloud.**

Mengapa Anda menginginkannya? Tiga alasan yang sering muncul dalam pekerjaan rekayasa yang nyata:

- **Privasi.** Kode dan dokumen tidak pernah meninggalkan mesin. Tidak ada prompt, tidak ada potongan kode, tidak ada data pelanggan yang melintasi batas jaringan.
- **Biaya.** Inferensi lokal tidak memiliki biaya per-token. Anda dapat melakukan iterasi sepanjang hari dengan harga listrik.
- **Offline.** Di pesawat, di fasilitas yang aman, atau selama pemadaman, agen tetap bekerja.

Tantangannya adalah Anda menukar model cloud terdepan dengan **Model Bahasa Kecil (SLM)** yang berjalan di CPU, GPU, atau NPU Anda. Pelajaran ini tentang membangun agen yang *baik* dalam batasan tersebut daripada berpura-pura batasannya tidak ada.

## Pendahuluan

Pelajaran ini akan mencakup:

- **Model Bahasa Kecil (SLMs)** — apa mereka, di mana mereka unggul, dan di mana mereka tidak.
- **Microsoft Foundry Local** — runtime yang mengunduh dan melayani model di perangkat melalui **API kompatibel OpenAI**.
- **Model pemanggilan fungsi Qwen** — SLM yang secara andal menghasilkan panggilan alat, yang memungkinkan agen lokal (*bukan hanya chat lokal*).
- **Alat lokal, RAG lokal, dan MCP lokal** — memberi kemampuan agen tanpa cloud.
- **Pola hibrid** — kapan mempertahankan lokal dan kapan menggunakan cloud.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan tahu bagaimana:

- Menjelaskan trade-off SLM dan memilih kasus penggunaan agen lokal yang tepat.
- Menyajikan model Qwen secara lokal dengan Foundry Local dan terhubung melalui endpoint kompatibel OpenAI.
- Membangun agen pemanggil alat yang berjalan sepenuhnya di workstation Anda.
- Menambahkan RAG lokal di atas dokumen Anda sendiri menggunakan basis data vektor lokal (Chroma).
- Menghubungkan agen ke server MCP lokal dan bernalar tentang desain hibrid lokal/cloud.

## Prasyarat

Pelajaran ini mengasumsikan Anda telah menyelesaikan pelajaran sebelumnya dan nyaman dengan:

- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [Agentic RAG](../05-agentic-rag/README.md) (Pelajaran 5).
- [Protokol Agentic / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).

Anda juga memerlukan:

- Sebuah workstation pengembang. **8 GB RAM adalah minimum yang realistis**; 16 GB+ nyaman. GPU atau NPU membantu tetapi tidak wajib.
- **Microsoft Foundry Local** terpasang (lihat bagian setup di bawah).
- Python 3.12+ dan paket di repositori [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai`, dan `chromadb` untuk pelajaran ini.

## Model Bahasa Kecil: Alat yang Tepat untuk Kerja Lokal

Model cloud terdepan memiliki ratusan miliar parameter dan pusat data besar. SLM memiliki beberapa miliar parameter dan harus muat di RAM laptop Anda. Perbedaan ini menetapkan ekspektasi yang jelas.

**SLM unggul dalam:**

- Tugas terstruktur dan terbatas — klasifikasi, ekstraksi, ringkasan dokumen yang diketahui.
- **Pemanggilan alat** — memutuskan fungsi mana yang dipanggil dan dengan argumen apa.
- Iterasi cepat, murah, dan privat pada data Anda sendiri.

**SLM kurang baik dalam:**

- Penalaran multi-langkah terbuka di konteks yang besar.
- Pengetahuan dunia luas (mereka melihat lebih sedikit, dan lebih banyak lupa).

Strategi yang menang untuk agen lokal adalah: **biarkan SLM mengatur, dan biarkan alat melakukan pekerjaan berat.** Model tidak perlu *mengetahui* kode Anda — ia perlu tahu kapan memanggil `read_file` dan `search_docs`. Ini sesuai dengan kekuatan SLM.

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

**Microsoft Foundry Local** adalah runtime ringan yang mengunduh, mengelola, dan melayani model sepenuhnya di mesin Anda. Fitur terpenting bagi kami adalah menyediakan **endpoint HTTP kompatibel OpenAI** — yang berarti SDK OpenAI dan klien OpenAI Microsoft Agent Framework bekerja dengannya hanya dengan mengubah `base_url`. Semua yang Anda pelajari tentang membangun agen langsung dapat diterapkan; hanya endpoint yang berpindah dari cloud ke `localhost`.

Foundry Local juga secara otomatis memilih build model terbaik untuk perangkat keras Anda — build CPU, build CUDA/GPU, atau build NPU — sehingga Anda tidak perlu mengoptimalkan per mesin secara manual.

### Setup

Pasang Foundry Local (lihat [dokumentasi](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) untuk OS Anda), lalu pastikan bekerja:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Setelah layanan berjalan Anda memiliki endpoint lokal kompatibel OpenAI (biasanya `http://localhost:PORT/v1`). Notebook menggunakan `foundry-local-sdk` untuk mengunduh dan memuat model serta memulai endpoint, lalu membaca URL dari SDK agar Anda tidak perlu mengkodekan port secara keras.

## Pemanggilan Fungsi Qwen: Mengapa Penting

Agen hanya agen jika dapat memanggil alat. Banyak SLM bisa chat tapi menghasilkan panggilan alat yang tidak andal dan tidak sesuai. Model **Qwen** dilatih untuk pemanggilan fungsi dan secara konsisten menghasilkan struktur panggilan alat yang baik — yang mengubah model chat lokal menjadi *agen* lokal.

Alurnya adalah loop pemanggilan alat standar yang sudah Anda kenal, hanya berjalan di perangkat:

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

Pencarian dokumentasi adalah tempat agen lokal mendapatkan manfaatnya. Alih-alih berharap SLM menghafal dokumen kerangka kerja Anda, Anda menyematkan dokumen tersebut ke dalam **basis data vektor lokal** dan membiarkan agen mengambil bagian relevan sesuai permintaan.

Kami menggunakan **Chroma**, penyimpanan vektor tertanam yang berjalan dalam proses tanpa server untuk dikelola. Pipelin seluruhnya lokal: model embedding lokal → vektor lokal → pengambilan lokal → SLM lokal.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ini adalah pola Agentic RAG yang sama dari Pelajaran 5 — satu-satunya perubahan adalah setiap komponen berjalan di mesin Anda.

## Server MCP Lokal

[MCP](../11-agentic-protocols/README.md) adalah transportasi, bukan layanan cloud. Server MCP dapat berjalan sebagai proses lokal di `stdio`, mengekspos alat ke agen Anda melalui protokol standar. Ini memungkinkan Anda menggunakan kembali ekosistem server MCP yang berkembang — akses sistem berkas, operasi git, kueri basis data — sepenuhnya offline.

Postur keamanan berbeda dari cloud, tetapi tidak hilang: server MCP lokal masih berjalan dengan izin pengguna Anda, jadi batasi apa yang dapat diakses (direktori proyek, bukan seluruh folder rumah Anda) dan perlakukan hasilnya sebagai input untuk divalidasi.

## Pola Hibrid Cloud-dan-Lokal

Lokal-pertama tidak berarti lokal-saja. Sistem matang mengarahkan berdasarkan sensitivitas dan kesulitan:

| Situasi | Tempat menjalankan |
| --- | --- |
| Kode/data sensitif, atau offline | **SLM Lokal** |
| Tugas sederhana dan terbatas | **SLM Lokal** (murah, cepat) |
| Penalaran multi-hop sulit pada data tidak sensitif | **Model Cloud** |
| Semua hal, saat pemadaman | **SLM Lokal** (degradasi mulus) |

Ini mencerminkan ide **model routing** dari Pelajaran 16 — kecuali salah satu "model" sekarang adalah mesin Anda sendiri. Desain yang kokoh kembali ke lokal saat cloud tidak tersedia, sehingga agen menurunkan kualitas daripada gagal total.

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

## Lab Praktik: Asisten Rekayasa Lokal

Buka [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) dan kerjakan. Anda akan membangun **asisten rekayasa lokal** yang berjalan sepenuhnya di workstation Anda dan dapat:

1. **Memanggil alat** — melalui pemanggilan fungsi Qwen lewat Foundry Local.
2. **Melakukan operasi file lokal** — daftarkan dan baca file dalam direktori proyek.
3. **Menganalisis kode** — laporkan metrik dasar pada file sumber.
4. **Mencari dokumentasi** — RAG lokal atas folder docs dengan Chroma.
5. **Menggunakan MCP** — terhubung ke server MCP lokal (dengan lewati halus jika tidak dikonfigurasi).

Tidak ada inferensi cloud yang digunakan di titik mana pun.

### Panduan Langkah demi Langkah

Asisten terhubung ke Foundry Local melalui endpoint kompatibel OpenAI, sehingga kode agen hampir sama persis dengan pelajaran cloud — hanya klien yang berubah:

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

Alatnya adalah fungsi Python biasa yang dibatasi pada direktori proyek:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Perhatikan pemeriksaan sandbox — bahkan secara lokal, alat yang membaca path sembarangan adalah risiko. Notebook menjaga setiap alat dibatasi pada satu root proyek.

## Pemeriksaan Pengetahuan

Uji pemahaman Anda sebelum melanjutkan ke tugas.

**1. Sebutkan dua alasan konkret untuk menjalankan agen secara lokal daripada di cloud.**

<details>
<summary>Jawaban</summary>

Dua dari: **privasi** (kode dan data tidak pernah meninggalkan mesin), **biaya** (tidak ada tagihan inferensi per-token), dan **kemampuan offline** (berfungsi tanpa jaringan — di pesawat, di fasilitas aman, atau saat pemadaman). Pembatasan regulasi/kepatuhan yang melarang pengiriman data keluar perangkat sering menjadi alasan privasi.
</details>

**2. Bagaimana pembagian kerja yang direkomendasikan antara SLM dan alatnya di agen lokal, dan mengapa?**

<details>
<summary>Jawaban</summary>

Biarkan SLM **mengatur** (memutuskan alat mana yang dipanggil dan dengan argumen apa) dan biarkan **alat melakukan pekerjaan berat** (membaca file, mengambil dokumen, menghitung hasil). SLM kuat dalam keputusan terbatas seperti pemilihan alat, tapi lemah dalam pengetahuan luas dan penalaran multi-langkah panjang, jadi mengandalkan alat sesuai kekuatannya.
</details>

**3. Apa yang memungkinkan penggunaan kembali kode agen cloud dengan Foundry Local?**

<details>
<summary>Jawaban</summary>

Foundry Local menyediakan **endpoint HTTP kompatibel OpenAI**. SDK OpenAI dan klien OpenAI Agent Framework bekerja dengannya hanya dengan mengubah `base_url` (menggunakan kunci API placeholder lokal). Semua kode agen tetap sama.
</details>

**4. Mengapa kita khusus menggunakan model pemanggilan fungsi Qwen bukan sembarang SLM?**

<details>
<summary>Jawaban</summary>

Karena agen harus menghasilkan **panggilan alat** yang andal dan terstruktur dengan baik. Banyak SLM bisa chat tapi menghasilkan struktur pemanggilan alat yang tidak teratur atau tidak konsisten. Model Qwen dilatih untuk pemanggilan fungsi dan menghasilkan panggilan alat konsisten, yang membuat model chat lokal menjadi agen lokal yang berfungsi.
</details>

**5. Dalam pipelinne RAG lokal, komponen mana yang berjalan di mesin?**

<details>
<summary>Jawaban</summary>

Semua: model embedding, basis data vektor (Chroma, di disk), langkah pengambilan, dan SLM. Dokumen disematkan secara lokal, disimpan secara lokal, diambil secara lokal, dan dianalisis oleh model lokal — tidak ada komponen yang mengakses cloud.
</details>

**6. Server MCP lokal berjalan di mesin Anda. Apakah itu berarti otomatis aman? Tindakan pencegahan apa yang tetap harus Anda lakukan?**

<details>
<summary>Jawaban</summary>

Tidak. Server MCP lokal berjalan dengan izin pengguna Anda, jadi bisa mengakses apa pun yang Anda bisa akses. Batasi hanya pada yang diperlukan (misalnya, satu direktori proyek bukan seluruh folder rumah) dan perlakukan outputnya sebagai input yang harus divalidasi sebelum diproses.
</details>

**7. Jelaskan aturan routing hibrid yang masuk akal yang mencakup model lokal.**

<details>
<summary>Jawaban</summary>

Arahkan permintaan sensitif atau offline ke SLM lokal; arahkan tugas terbatas dan sederhana ke SLM lokal untuk kecepatan dan biaya; arahkan penalaran multi-hop sulit pada data tidak sensitif ke model cloud; dan kembali ke SLM lokal jika cloud tidak tersedia sehingga agen menurunkan kualitas secara halus bukan gagal total. Ini adalah model routing (Pelajaran 16) dengan mesin lokal sebagai salah satu model.
</details>

**8. Berapa angka RAM minimum realistis untuk menjalankan agen lokal dalam pelajaran ini, dan apa keuntungan lebih banyak RAM?**

<details>
<summary>Jawaban</summary>

Sekitar **8 GB** adalah minimum realistis; 16 GB+ nyaman. RAM lebih banyak memungkinkan Anda menjalankan model yang lebih besar dan mampu serta menyimpan lebih banyak konteks dalam memori. GPU atau NPU mempercepat inferensi tetapi tidak wajib — Foundry Local memilih build CPU saat akselerator tidak tersedia.
</details>

## Tugas

Perluas asisten rekayasa lokal menjadi **peninjau dokumentasi lokal** untuk proyek kecil pilihan Anda (gunakan salah satu folder pelajaran repo ini jika Anda mau).

Tugas Anda harus:

1. **Mengindeks folder dokumen/kode nyata** ke dalam Chroma (minimal lima file).
2. **Tambahkan alat `find_todos`** yang memindai proyek untuk komentar `TODO`/`FIXME` dan mengembalikannya dengan file dan nomor baris — menjaga pemeriksaan sandbox yang sama seperti `read_file`.
3. **Ajukan tiga pertanyaan kepada agen** yang memaksanya untuk menggabungkan alat: satu pertanyaan murni RAG, satu yang membutuhkan pembacaan file tertentu, dan satu yang membutuhkan pencarian TODO.
4. **Ukur:** catat waktu masing-masing dari tiga respons dan tulis di sel markdown. Komentari apakah latensinya dapat diterima untuk alur kerja yang Anda maksudkan.

Kemudian tulis paragraf singkat tentang **apa yang akan Anda pindahkan ke cloud dan apa yang akan Anda simpan lokal** untuk pengulas ini, dan mengapa. Anda dinilai berdasarkan apakah komponen lokal terhubung dengan benar dan apakah penalaran hibrida Anda masuk akal — bukan pada kualitas model.

## Ringkasan

Dalam pelajaran ini Anda membangun agen yang berjalan sepenuhnya di mesin Anda sendiri:

- **SLMs** menukar keluasan dengan privasi, biaya, dan operasi offline — dan unggul ketika mereka **mengorkestrasi alat** daripada membawa semua pengetahuan sendiri.
- **Foundry Local** menyediakan model di perangkat di balik **endpoint kompatibel OpenAI**, jadi kode agen cloud Anda berpindah dengan perubahan satu baris.
- **Model pemanggilan fungsi Qwen** memungkinkan panggilan alat lokal yang andal — dan dengan demikian *agen* lokal — menjadi mungkin.
- **RAG lokal** (Chroma) dan **MCP lokal** memberi agen kemampuan tanpa meninggalkan mesin.
- **Pola hibrida** memungkinkan Anda mengarahkan berdasarkan sensitivitas dan kesulitan, dengan lokal sebagai fallback yang mulus.

Ini menyelesaikan lengkungan penerapan: Pelajaran 16 meningkatkan agen ke Microsoft Foundry, dan pelajaran ini menurunkan mereka ke satu workstation. Pelajaran berikutnya membahas menjaga agen yang diterapkan tetap aman.

## Sumber Daya Tambahan

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Dokumentasi Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentasi pemanggilan fungsi Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Basis data vektor Chroma</a>

## Pelajaran Sebelumnya

[Menerapkan Agen yang Skalabel](../16-deploying-scalable-agents/README.md)

## Pelajaran Berikutnya

[Mengamankan Agen AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->