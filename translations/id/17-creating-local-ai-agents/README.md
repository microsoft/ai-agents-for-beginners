# Membuat Agen AI Lokal Menggunakan Microsoft Foundry Local dan Qwen

![Membuat Agen AI Lokal](../../../translated_images/id/lesson-17-thumbnail.f86434c595a408fc.webp)

Pelajaran sebelumnya mengembangkan agen ke *atas* menuju cloud. Pelajaran ini membawanya *turun* ke satu mesin. Di akhir pelajaran, Anda akan memiliki asisten rekayasa yang berfungsi, mampu bernalar, memanggil alat, membaca file Anda, dan menelusuri dokumentasi Anda — **tanpa satu pun panggilan inferensi cloud.**

Mengapa Anda menginginkan itu? Tiga alasan yang terus muncul dalam pekerjaan rekayasa nyata:

- **Privasi.** Kode dan dokumen tidak pernah meninggalkan mesin. Tidak ada prompt, cuplikan, atau data pelanggan yang melintasi batas jaringan.
- **Biaya.** Inferensi lokal tidak dikenai biaya per token. Anda dapat terus melakukan iterasi sepanjang hari dengan biaya listrik.
- **Offline.** Di pesawat, fasilitas aman, atau saat terjadi gangguan, agen tetap berfungsi.

Konsekuensinya adalah Anda menukar model cloud terdepan dengan **Small Language Model (SLM)** yang berjalan di CPU, GPU, atau NPU Anda. Pelajaran ini membahas cara membangun agen yang *baik* dengan batasan tersebut, bukan berpura-pura bahwa batasan itu tidak ada.

## Pendahuluan

Pelajaran ini akan membahas:

- **Small Language Models (SLM)** — apa itu, keunggulannya, dan keterbatasannya.
- **Microsoft Foundry Local** — runtime yang mengunduh dan menyajikan model di perangkat melalui **API yang kompatibel dengan OpenAI**.
- **Model Qwen untuk pemanggilan fungsi** — SLM yang secara andal menghasilkan panggilan alat, sehingga *agen* lokal (bukan sekadar obrolan lokal) dapat dibuat.
- **Alat lokal, RAG lokal, dan MCP lokal** — memberi agen kemampuan tanpa cloud.
- **Pola hibrida** — kapan harus tetap lokal dan kapan menggunakan cloud.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Menjelaskan kompromi SLM dan memilih kasus penggunaan agen lokal yang sesuai.
- Menyajikan model Qwen secara lokal dengan Foundry Local dan menghubungkannya melalui endpoint yang kompatibel dengan OpenAI.
- Membangun agen pemanggil alat yang berjalan sepenuhnya di workstation Anda.
- Menambahkan RAG lokal pada dokumen Anda sendiri menggunakan basis data vektor lokal (Chroma).
- Menghubungkan agen ke server MCP lokal dan mempertimbangkan desain hibrida lokal/cloud.

## Prasyarat

Pelajaran ini mengasumsikan bahwa Anda telah menyelesaikan pelajaran sebelumnya dan memahami:

- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [RAG Agentik](../05-agentic-rag/README.md) (Pelajaran 5).
- [Protokol Agentik / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).

Anda juga memerlukan:

- Workstation pengembang. **RAM 8 GB adalah minimum yang realistis**; 16 GB+ sudah memadai. GPU atau NPU akan membantu, tetapi tidak wajib.
- **Microsoft Foundry Local** yang sudah terpasang (lihat bagian penyiapan di bawah).
- Python 3.12+ dan paket-paket di repositori [`requirements.txt`](../../../requirements.txt), serta `foundry-local-sdk` (2.x), `openai`, dan `chromadb` untuk pelajaran ini.

## Small Language Models: Alat yang Tepat untuk Pekerjaan Lokal

Model cloud terdepan memiliki ratusan miliar parameter dan pusat data di belakangnya. SLM memiliki beberapa miliar parameter dan harus muat di RAM laptop Anda. Perbedaan itu menetapkan ekspektasi yang jelas.

**SLM unggul dalam:**

- Tugas terstruktur dengan cakupan terbatas — klasifikasi, ekstraksi, peringkasan dokumen yang sudah diketahui.
- **Pemanggilan alat** — menentukan fungsi mana yang harus dipanggil dan dengan argumen apa.
- Iterasi yang cepat, murah, dan privat pada data Anda sendiri.

**SLM lebih lemah dalam:**

- Penalaran terbuka bertahap lintas konteks besar.
- Pengetahuan dunia yang luas (cakupan yang dipelajari lebih sedikit dan lebih banyak yang terlupakan).

Karena itu, strategi terbaik untuk agen lokal adalah: **biarkan SLM mengorkestrasi, dan biarkan alat menangani pekerjaan berat.** Model tidak perlu *mengetahui* basis kode Anda — model hanya perlu tahu kapan harus memanggil `read_file` dan `search_docs`. Pendekatan ini memanfaatkan keunggulan SLM secara langsung.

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

**Microsoft Foundry Local** adalah runtime ringan yang mengunduh, mengelola, dan menyajikan model sepenuhnya di mesin Anda. Fitur terpentingnya bagi kita adalah menyediakan **endpoint HTTP yang kompatibel dengan OpenAI** — artinya OpenAI SDK dan klien OpenAI Microsoft Agent Framework dapat menggunakannya hanya dengan mengubah `base_url`. Semua yang Anda pelajari tentang membangun agen dapat langsung diterapkan; yang berpindah hanyalah endpoint dari cloud ke `localhost`.

Foundry Local juga otomatis memilih versi model terbaik untuk perangkat keras Anda — versi CPU, CUDA/GPU, atau NPU — sehingga Anda tidak perlu mengoptimalkan secara manual untuk setiap mesin.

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

Setelah layanan berjalan, Anda memiliki endpoint lokal yang kompatibel dengan OpenAI (biasanya `http://localhost:PORT/v1`). Notebook menggunakan `foundry-local-sdk` untuk mengunduh dan memuat model serta memulai endpoint itu sendiri, lalu membaca URL dari SDK, sehingga Anda tidak perlu menetapkan port secara langsung di kode.

## Pemanggilan Fungsi Qwen: Mengapa Ini Penting

Agen baru bisa disebut agen jika dapat memanggil alat. Banyak SLM dapat mengobrol, tetapi menghasilkan panggilan alat yang tidak andal dan tidak terstruktur dengan baik. Model **Qwen** dilatih untuk pemanggilan fungsi dan secara konsisten menghasilkan struktur panggilan alat yang terbentuk dengan baik — inilah yang mengubah model obrolan lokal menjadi *agen* lokal.

Alurnya adalah siklus pemanggilan alat standar yang sudah Anda ketahui, hanya saja berjalan di perangkat:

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

Pencarian dokumentasi adalah tempat agen lokal menunjukkan manfaatnya. Alih-alih berharap SLM menghafal dokumentasi framework Anda, sematkan dokumentasi tersebut ke dalam **basis data vektor lokal** dan biarkan agen mengambil bagian yang relevan sesuai kebutuhan.

Kita menggunakan **Chroma**, penyimpanan vektor tertanam yang berjalan dalam proses tanpa perlu mengelola server. Seluruh alur berjalan secara lokal: model embedding lokal → vektor lokal → pengambilan lokal → SLM lokal.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ini adalah pola RAG Agentik yang sama dari Pelajaran 5 — perbedaannya hanya setiap komponen berjalan di mesin Anda.

## Server MCP Lokal

[MCP](../11-agentic-protocols/README.md) adalah protokol transportasi, bukan layanan cloud. Server MCP dapat berjalan sebagai proses lokal di `stdio`, menyediakan alat bagi agen Anda melalui protokol standar. Ini memungkinkan Anda menggunakan kembali ekosistem server MCP yang terus berkembang — akses sistem berkas, operasi git, kueri basis data — sepenuhnya secara offline.

Postur keamanannya berbeda dengan cloud, tetapi bukan berarti tanpa risiko: server MCP lokal tetap berjalan dengan izin pengguna Anda, jadi batasi apa saja yang dapat diaksesnya (direktori proyek, bukan seluruh folder home Anda) dan perlakukan keluarannya sebagai masukan yang perlu divalidasi.

## Pola Hibrida Cloud dan Lokal

Mengutamakan lokal tidak berarti hanya lokal. Sistem yang matang mengarahkan permintaan berdasarkan sensitivitas dan tingkat kesulitannya:

| Situasi | Tempat dijalankan |
| --- | --- |
| Kode/data sensitif, atau saat offline | **SLM lokal** |
| Tugas sederhana dengan cakupan terbatas | **SLM lokal** (murah, cepat) |
| Penalaran sulit bertahap pada data non-sensitif | **Model cloud** |
| Apa pun, saat terjadi gangguan | **SLM lokal** (degradasi yang anggun) |

Ini mencerminkan gagasan **perutean model** dari Pelajaran 16 — hanya saja salah satu "model" kini adalah mesin Anda sendiri. Desain yang tangguh beralih ke lokal saat cloud tidak tersedia, sehingga kualitas agen menurun alih-alih gagal sepenuhnya.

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

Buka [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) dan ikuti langkah-langkahnya. Anda akan membangun **asisten rekayasa lokal** yang berjalan sepenuhnya di workstation Anda dan dapat:

1. **Memanggil alat** — melalui pemanggilan fungsi Qwen dengan Foundry Local.
2. **Melakukan operasi file lokal** — mencantumkan dan membaca file di direktori proyek.
3. **Menganalisis kode** — melaporkan metrik dasar pada file sumber.
4. **Menelusuri dokumentasi** — RAG lokal pada folder dokumentasi dengan Chroma.
5. **Menggunakan MCP** — terhubung ke server MCP lokal (dengan opsi melewati langkah ini secara aman jika belum dikonfigurasi).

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

Alat-alatnya adalah fungsi Python biasa yang cakupannya dibatasi pada direktori proyek:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Perhatikan pemeriksaan sandbox — bahkan secara lokal, alat yang membaca sembarang jalur dapat menimbulkan risiko. Notebook membatasi cakupan setiap alat pada satu root proyek.

## Uji Pemahaman

Uji pemahaman Anda sebelum melanjutkan ke tugas.

**1. Sebutkan dua alasan konkret untuk menjalankan agen secara lokal, bukan di cloud.**

<details>
<summary>Jawaban</summary>

Pilih dua dari: **privasi** (kode dan data tidak pernah meninggalkan mesin), **biaya** (tidak ada tagihan inferensi per token), dan **kemampuan offline** (tetap berfungsi tanpa jaringan — di pesawat, fasilitas aman, atau saat terjadi gangguan). Batasan peraturan/kepatuhan yang melarang pengiriman data ke luar perangkat merupakan alasan umum terkait privasi.
</details>

**2. Bagaimana pembagian tugas yang disarankan antara SLM dan alat-alatnya dalam agen lokal, dan mengapa?**

<details>
<summary>Jawaban</summary>

Biarkan SLM **mengorkestrasi** (menentukan alat mana yang dipanggil dan dengan argumen apa) dan biarkan **alat menangani pekerjaan berat** (membaca file, mengambil dokumentasi, menghitung hasil). SLM unggul dalam keputusan dengan cakupan terbatas seperti pemilihan alat, tetapi lebih lemah dalam pengetahuan luas dan penalaran panjang bertahap, jadi mengandalkan alat akan memanfaatkan keunggulannya.
</details>

**3. Apa yang memungkinkan kode agen cloud digunakan kembali dengan Foundry Local?**

<details>
<summary>Jawaban</summary>

Foundry Local menyediakan **endpoint HTTP yang kompatibel dengan OpenAI**. OpenAI SDK dan klien OpenAI Agent Framework dapat menggunakannya hanya dengan mengubah `base_url` (dan menggunakan kunci API placeholder lokal). Semua bagian lain dari kode agen tetap sama.
</details>

**4. Mengapa kita secara khusus menggunakan model Qwen untuk pemanggilan fungsi, bukan sembarang SLM?**

<details>
<summary>Jawaban</summary>

Karena agen harus menghasilkan **panggilan alat** yang andal dan terstruktur dengan baik. Banyak SLM dapat mengobrol, tetapi menghasilkan struktur panggilan alat yang tidak terstruktur dengan baik atau tidak konsisten. Model Qwen dilatih untuk pemanggilan fungsi dan menghasilkan panggilan alat yang konsisten, sehingga model obrolan lokal dapat menjadi agen lokal yang berfungsi.
</details>

**5. Dalam alur RAG lokal, komponen mana saja yang berjalan di mesin?**

<details>
<summary>Jawaban</summary>

Semuanya: model embedding, basis data vektor (Chroma, di disk), langkah pengambilan, dan SLM. Dokumen disematkan secara lokal, disimpan secara lokal, diambil secara lokal, dan dianalisis oleh model lokal — tidak ada komponen yang berinteraksi dengan cloud.
</details>

**6. Server MCP lokal berjalan di mesin Anda. Apakah itu otomatis membuatnya aman? Tindakan pencegahan apa yang tetap harus Anda lakukan?**

<details>
<summary>Jawaban</summary>

Tidak. Server MCP lokal berjalan dengan izin pengguna Anda, sehingga dapat mengakses apa pun yang dapat Anda akses. Batasi cakupannya sesuai kebutuhan (misalnya, satu direktori proyek, bukan seluruh folder home Anda) dan perlakukan keluarannya sebagai masukan yang harus divalidasi sebelum ditindaklanjuti.
</details>

**7. Jelaskan aturan perutean hibrida yang masuk akal dan mencakup model lokal.**

<details>
<summary>Jawaban</summary>

Arahkan permintaan sensitif atau offline ke SLM lokal; arahkan tugas sederhana dengan cakupan terbatas ke SLM lokal demi kecepatan dan biaya; arahkan penalaran sulit bertahap pada data non-sensitif ke model cloud; dan beralihlah ke SLM lokal jika cloud tidak tersedia agar kualitas agen menurun secara bertahap, bukan gagal. Ini adalah perutean model (Pelajaran 16) dengan mesin lokal sebagai salah satu modelnya.
</details>

**8. Berapa jumlah RAM minimum yang realistis untuk menjalankan agen lokal dalam pelajaran ini, dan apa manfaat RAM yang lebih besar?**

<details>
<summary>Jawaban</summary>

Sekitar **8 GB** adalah minimum yang realistis; 16 GB+ sudah memadai. RAM lebih besar memungkinkan Anda menjalankan model yang lebih besar dan lebih mumpuni serta menyimpan lebih banyak konteks di memori. GPU atau NPU mempercepat inferensi, tetapi tidak wajib — Foundry Local memilih versi CPU jika akselerator tidak tersedia.
</details>

## Tugas

Kembangkan asisten rekayasa lokal menjadi **peninjau dokumentasi lokal** untuk proyek kecil pilihan Anda (gunakan salah satu folder pelajaran di repo ini jika mau).

Tugas yang Anda kumpulkan harus:

1. **Mengindeks folder dokumentasi/kode sungguhan** ke Chroma (setidaknya lima file).
2. **Tambahkan alat `find_todos`** yang memindai proyek untuk mencari komentar `TODO`/`FIXME` dan mengembalikannya beserta file dan nomor baris — dengan tetap menggunakan pemeriksaan sandbox yang sama seperti `read_file`.
3. **Ajukan tiga pertanyaan kepada agen** yang mengharuskannya menggabungkan alat: satu pertanyaan RAG murni, satu pertanyaan yang mengharuskannya membaca file tertentu, dan satu pertanyaan yang mengharuskannya mencari TODO.
4. **Ukur hasilnya**: catat waktu untuk setiap respons dari ketiga pertanyaan tersebut dalam sel markdown. Berikan komentar apakah latensinya dapat diterima untuk alur kerja yang Anda inginkan.

Lalu tulislah paragraf singkat tentang **apa yang akan Anda pindahkan ke cloud dan apa yang akan tetap Anda jalankan secara lokal** untuk peninjau ini, beserta alasannya. Penilaian didasarkan pada apakah komponen lokal terhubung dengan benar dan apakah penalaran hibrida Anda masuk akal — bukan pada kualitas model.

## Ringkasan

Dalam pelajaran ini, Anda membuat agen yang berjalan sepenuhnya di mesin Anda sendiri:

- **SLM** mengorbankan keluasan demi privasi, biaya, dan pengoperasian luring — serta unggul saat **mengorkestrasi alat**, alih-alih menampung semua pengetahuan itu sendiri.
- **Foundry Local** menjalankan model di perangkat melalui **endpoint yang kompatibel dengan OpenAI**, sehingga kode agen cloud Anda dapat digunakan dengan satu perubahan baris.
- **Model pemanggil fungsi Qwen** memungkinkan pemanggilan alat lokal yang andal — dan karenanya memungkinkan *agen* lokal.
- **RAG lokal** (Chroma) dan **MCP lokal** memberi agen kemampuan tanpa meninggalkan mesin.
- **Pola hibrida** memungkinkan Anda mengarahkan permintaan berdasarkan sensitivitas dan tingkat kesulitan, dengan opsi lokal sebagai fallback yang praktis.

Ini menuntaskan rangkaian penerapan: Pelajaran 16 meningkatkan skala agen hingga Microsoft Foundry, dan pelajaran ini mengecilkan skalanya hingga berjalan di satu stasiun kerja. Pelajaran berikutnya membahas cara menjaga keamanan agen yang telah diterapkan.

## Sumber Daya Tambahan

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