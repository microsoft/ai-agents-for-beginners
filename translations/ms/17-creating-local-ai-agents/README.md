# Mewujudkan Ejen AI Tempatan Menggunakan Microsoft Foundry Local dan Qwen

![Mewujudkan Ejen AI Tempatan](../../../translated_images/ms/lesson-17-thumbnail.f86434c595a408fc.webp)

Pelajaran sebelum ini meningkatkan ejen *ke atas* ke awan. Yang ini membawanya *turun* ke mesin tunggal. Pada akhir pelajaran anda akan mempunyai pembantu kejuruteraan yang berfungsi yang berfikir, memanggil alat, membaca fail anda, dan mencari dokumentasi anda — **tanpa satu panggilan inferens awan pun.**

Kenapa anda mahu begitu? Tiga sebab yang sering muncul dalam kerja kejuruteraan sebenar:

- **Privasi.** Kod dan dokumen tidak pernah meninggalkan mesin. Tiada arahan, tiada petikan, tiada data pelanggan melintasi sempadan rangkaian.
- **Kos.** Inferens tempatan tiada bil per token. Anda boleh mengulangi sepanjang hari dengan harga elektrik sahaja.
- **Luar talian.** Dalam kapal terbang, di kemudahan selamat, atau semasa gangguan, ejen masih berfungsi.

Penangkapan adalah anda menukar model awan frontier untuk **Model Bahasa Kecil (SLM)** yang dijalankan pada CPU, GPU, atau NPU anda. Pelajaran ini berkisar tentang membina ejen yang *baik* dalam kekangan itu dan bukannya berpura-pura kekangan itu tiada.

## Pengenalan

Pelajaran ini akan merangkumi:

- **Model Bahasa Kecil (SLM)** — apa mereka, di mana mereka hebat, dan di mana mereka tidak.
- **Microsoft Foundry Local** — suatu runtime yang memuat turun dan menyajikan model di peranti melalui **API yang serasi OpenAI**.
- **Model panggil fungsi Qwen** — SLM yang menghasilkan panggilan alat dengan boleh dipercayai, yang menjadikan *ejen* tempatan (bukan hanya sembang tempatan) mungkin.
- **Alat tempatan, RAG tempatan, dan MCP tempatan** — memberi keupayaan kepada ejen tanpa awan.
- **Corak hibrid** — bila hendak kekal tempatan dan bila hendak capai ke awan.

## Matlamat Pembelajaran

Setelah menamatkan pelajaran ini, anda akan tahu bagaimana untuk:

- Menerangkan pertukaran SLM dan memilih kes penggunaan ejen tempatan yang sesuai.
- Menyajikan model Qwen secara tempatan dengan Foundry Local dan menyambung ke situ melalui titik akhir serasi OpenAI.
- Membina ejen panggil alat yang beroperasi sepenuhnya di stesen kerja anda.
- Menambah RAG tempatan ke atas dokumen anda sendiri menggunakan pangkalan data vektor tempatan (Chroma).
- Menyambungkan ejen kepada server MCP tempatan dan berfikir tentang reka bentuk hibrid tempatan/awan.

## Prasyarat

Pelajaran ini mengandaikan anda telah menamatkan pelajaran sebelum ini dan selesa dengan:

- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [Agentic RAG](../05-agentic-rag/README.md) (Pelajaran 5).
- [Protokol Agentic / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Rangka Kerja Ejen Microsoft](../14-microsoft-agent-framework/README.md) (Pelajaran 14).

Anda juga memerlukan:

- Stesen kerja pembangun. **8 GB RAM adalah minimum yang realistik**; 16 GB+ lebih selesa. GPU atau NPU membantu tetapi tidak diwajibkan.
- **Microsoft Foundry Local** dipasang (lihat bahagian penyediaan di bawah).
- Python 3.12+ dan pakej dalam repositori [`requirements.txt`](../../../requirements.txt), juga `foundry-local-sdk` (2.x), `openai`, dan `chromadb` untuk pelajaran ini.

## Model Bahasa Kecil: Alat Sesuai untuk Kerja Tempatan

Model awan frontier mempunyai ratusan bilion parameter dan pusat data di belakangnya. SLM mempunyai beberapa bilion parameter dan perlu muat dalam RAM komputer riba anda. Perbezaan itu menetapkan jangkaan yang jelas.

**SLM bagus untuk:**

- Tugasan terstruktur dan terhad — pengkelasan, ekstraksi, ringkasan dokumen yang diketahui.
- **Panggilan alat** — memutuskan fungsi mana yang dipanggil dan dengan hujah apa.
- Iterasi pantas, murah, dan privasi atas data anda sendiri.

**SLM kurang baik untuk:**

- Penalaran terbuka dan berbilang lompatan merentasi konteks besar.
- Pengetahuan dunia yang luas (mereka melihat lebih sedikit, dan lupa lebih banyak).

Strategi kemenangan untuk ejen tempatan adalah: **biarkan SLM mengatur, dan biarkan alat melakukan kerja berat.** Model tidak perlu *tahu* kod anda — ia perlu tahu bila untuk memanggil `read_file` dan `search_docs`. Ini langsung memainkan kekuatan SLM.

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

**Microsoft Foundry Local** ialah runtime ringan yang memuat turun, mengurus, dan menyajikan model sepenuhnya pada mesin anda. Ciri paling penting bagi kami ialah ia mendedahkan **titik akhir HTTP yang serasi OpenAI** — yang bermaksud SDK OpenAI dan klien OpenAI Framework Ejen Microsoft berfungsi dengannya dengan hanya menukar `base_url`. Semua yang anda pelajari tentang membina ejen terus digunakan; hanya titik akhir berpindah dari awan ke `localhost`.

Foundry Local juga memilih binaan model terbaik untuk perkakasan anda secara automatik — binaan CPU, binaan CUDA/GPU, atau binaan NPU — jadi anda tidak perlu mengoptimum secara manual per mesin.

### Penyediaan

Pasang Foundry Local (lihat [dokumentasi](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) untuk OS anda), kemudian sahkan ia berfungsi:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Setelah perkhidmatan berjalan, anda mempunyai titik akhir tempatan yang serasi OpenAI (biasanya `http://localhost:PORT/v1`). Buku nota menggunakan `foundry-local-sdk` untuk memuat turun dan memuat model serta memulakan titik akhir itu sendiri, kemudian membaca URL dari SDK, supaya anda tidak perlu mengkod-kan port secara keras.

## Panggilan Fungsi Qwen: Kenapa Ia Penting

Ejen hanya agen jika ia boleh memanggil alat. Banyak SLM boleh berbual tapi menghasilkan panggilan alat yang tidak boleh dipercayai dan cacat. Model **Qwen** dilatih untuk panggilan fungsi dan mengeluarkan struktur panggilan alat yang berstruktur dengan konsisten — yang menjadikan model sembang tempatan menjadi *ejen* tempatan.

Aliran itu adalah gelung panggilan alat standard yang anda sudah tahu, hanya dijalankan di peranti:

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

## RAG Tempatan

Carian dokumentasi adalah tempat ejen tempatan membuktikan kegunaan mereka. Daripada berharap SLM menghafal dokumen rangka kerja anda, anda menyemat (embed) dokumen itu ke dalam **pangkalan data vektor tempatan** dan membiarkan ejen mengambil bahagian relevan atas permintaan.

Kami menggunakan **Chroma**, stor vektor terpaut yang dijalankan dalam proses tanpa pelayan untuk diuruskan. Saluran itu sepenuhnya tempatan: model embed tempatan → vektor tempatan → pencarian tempatan → SLM tempatan.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ini adalah corak Agentic RAG yang sama dari Pelajaran 5 — satu-satunya perubahan ialah setiap komponen dijalankan pada mesin anda.

## Server MCP Tempatan

[MCP](../11-agentic-protocols/README.md) adalah pengangkutan, bukan perkhidmatan awan. Server MCP boleh dijalankan sebagai proses tempatan pada `stdio`, mendedahkan alat kepada ejen anda melalui protokol standard. Ini membolehkan anda menggunakan kembali ekosistem server MCP yang semakin berkembang — akses sistem fail, operasi git, pertanyaan pangkalan data — sepenuhnya luar talian.

Sikap keselamatan berbeza dengan awan, tapi tidak tiada: server MCP tempatan masih berjalan dengan kebenaran pengguna anda, jadi hadkan apa yang ia boleh sentuh (direktori projek, bukan keseluruhan folder rumah anda) dan anggap hasil keluarannya sebagai input untuk disahkan.

## Corak Hibrid Awan-dan-Tempatan

Tempatan dahulu tidak bermakna hanya tempatan. Sistem matang menghala berdasarkan sensitiviti dan kesukaran:

| Situasi | Di mana ia berjalan |
| --- | --- |
| Kod/data sensitif, atau luar talian | **SLM Tempatan** |
| Tugasan mudah dan terhad | **SLM Tempatan** (murah, pantas) |
| Penalaran berbilang lompatan sukar atas data tidak sensitif | **Model Awan** |
| Segalanya, semasa gangguan | **SLM Tempatan** (penurunan berkualiti yang teratur) |

Ini mencerminkan idea **penghalaan model** dari Pelajaran 16 — kecuali salah satu "model" kini adalah mesin anda sendiri. Reka bentuk kukuh fallback ke tempatan apabila awan tidak tersedia, supaya ejen merosot kualiti dan bukan terus gagal.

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

## Makmal Amali: Pembantu Kejuruteraan Tempatan

Buka [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) dan ikuti. Anda akan membina **pembantu kejuruteraan tempatan** yang berjalan sepenuhnya di stesen kerja anda dan boleh:

1. **Memanggil alat** — melalui panggilan fungsi Qwen melalui Foundry Local.
2. **Melakukan operasi fail tempatan** — menyenaraikan dan membaca fail dalam direktori projek.
3. **Menganalisa kod** — melaporkan metrik asas pada fail sumber.
4. **Mencari dokumentasi** — RAG tempatan atas folder dokumen dengan Chroma.
5. **Menggunakan MCP** — sambung ke server MCP tempatan (dengan langkau teratur jika tiada dikonfigurasi).

Tiada inferens awan digunakan pada bila-bila masa.

### Panduan

Pembantu menyambung ke Foundry Local melalui titik akhir serasi OpenAI, jadi kod ejen kelihatan hampir sama seperti pelajaran awan — hanya pelanggan bertukar:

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

Alat adalah fungsi Python biasa yang dibatasi kepada direktori projek:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Perhatikan pemeriksaan sandbox — walaupun secara tempatan, alat yang membaca laluan sebarang adalah risiko. Buku nota memastikan setiap alat terbatas kepada satu akar projek.

## Ujian Pengetahuan

Uji pemahaman anda sebelum beralih ke tugasan.

**1. Berikan dua sebab konkrit untuk menjalankan ejen secara tempatan dan bukan di awan.**

<details>
<summary>Jawapan</summary>

Mana-mana dua daripada: **privasi** (kod dan data tidak pernah meninggalkan mesin), **kos** (tiada bil inferens per token), dan **keupayaan luar talian** (berfungsi tanpa rangkaian — dalam kapal terbang, di kemudahan selamat, atau semasa gangguan). Kekangan peraturan/pematuhan yang melarang penghantaran data keluar peranti adalah pendorong biasa alasan privasi.
</details>

**2. Apakah pembahagian kerja yang disyorkan antara SLM dan alatnya dalam ejen tempatan, dan kenapa?**

<details>
<summary>Jawapan</summary>

Biarkan SLM **mengatur** (memutuskan alat mana hendak dipanggil dan dengan hujah apa) dan biarkan **alat melakukan kerja berat** (membaca fail, mengambil dokumen, mengira hasil). SLM kuat dalam keputusan terhad seperti pemilihan alat tetapi lemah dalam pengetahuan luas dan penalaran berbilang lompatan panjang, jadi bergantung pada alat memainkan kekuatan mereka.
</details>

**3. Apakah yang membolehkan kod ejen awan digunakan semula dengan Foundry Local?**

<details>
<summary>Jawapan</summary>

Foundry Local mendedahkan **titik akhir HTTP yang serasi OpenAI**. SDK OpenAI dan klien OpenAI Framework Ejen berfungsi dengannya dengan menukar hanya `base_url` (dan menggunakan kunci API tempatan). Semua yang lain dalam kod ejen kekal sama.
</details>

**4. Kenapa kita khusus menggunakan model panggil fungsi Qwen dan bukan mana-mana SLM?**

<details>
<summary>Jawapan</summary>

Kerana ejen mesti menghasilkan panggilan **alat** yang boleh dipercayai dan berstruktur baik. Banyak SLM boleh berbual tetapi menghasilkan struktur panggilan alat yang cacat atau tidak konsisten. Model Qwen dilatih untuk panggilan fungsi dan menghasilkan panggilan alat yang konsisten, yang menjadikan model sembang tempatan menjadi ejen tempatan yang berfungsi.
</details>

**5. Dalam saluran RAG tempatan, komponen mana yang berjalan pada mesin?**

<details>
<summary>Jawapan</summary>

Semua: model embed, pangkalan data vektor (Chroma, di cakera), langkah pencarian, dan SLM. Dokumen disemat secara tempatan, disimpan secara tempatan, diambil secara tempatan, dan dirasional oleh model tempatan — tiada komponen yang menyentuh awan.
</details>

**6. Server MCP tempatan berjalan pada mesin anda. Adakah ia secara automatik selamat? Apakah langkah berjaga-jaga yang harus anda ambil?**

<details>
<summary>Jawapan</summary>

Tidak. Server MCP tempatan berjalan dengan kebenaran pengguna anda, jadi ia boleh menyentuh apa sahaja yang anda boleh. Hadkan ia kepada apa yang diperlukan (contohnya, direktori projek tunggal bukan keseluruhan folder rumah anda) dan anggap hasil keluarannya sebagai input yang perlu disahkan sebelum bertindak.
</details>

**7. Terangkan peraturan penghalaan hibrid yang masuk akal yang termasuk model tempatan.**

<details>
<summary>Jawapan</summary>

Hantar permintaan sensitif atau luar talian ke SLM tempatan; hantar tugasan mudah terhad ke SLM tempatan untuk kelajuan dan kos; hantar penalaran berbilang lompatan sukar atas data tidak sensitif ke model awan; dan fallback ke SLM tempatan jika awan tidak tersedia supaya ejen menurun dengan teratur dan bukan gagal terus. Ini penghalaan model (Pelajaran 16) dengan mesin tempatan sebagai salah satu model.
</details>

**8. Apakah jumlah minimum RAM yang realistik untuk menjalankan ejen tempatan dalam pelajaran ini, dan apa faedah memiliki RAM yang lebih banyak?**

<details>
<summary>Jawapan</summary>

Sekitar **8 GB** adalah minimum yang realistik; 16 GB+ selesa. RAM lebih banyak membolehkan anda menjalankan model lebih besar dan lebih mampan serta mengekalkan lebih banyak konteks dalam memori. GPU atau NPU mempercepat inferens tetapi tidak diwajibkan — Foundry Local memilih binaan CPU apabila tiada pemecut tersedia.
</details>

## Tugasan

Luaskan pembantu kejuruteraan tempatan menjadi **penilai dokumentasi tempatan** untuk projek kecil pilihan anda (gunakan salah satu folder pelajaran dalam repo ini jika mahu).

Penyerahan anda harus:

1. **Indeks folder dokumen/kod sebenar** ke dalam Chroma (paling tidak lima fail).
2. **Tambah alat `find_todos`** yang mengimbas projek untuk komen `TODO`/`FIXME` dan mengembalikannya dengan fail dan nombor baris — mengekalkan pemeriksaan sandbox yang sama seperti `read_file`.
3. **Tanya agen tiga soalan** yang memaksanya untuk menggabungkan alat: satu soalan RAG tulen, satu yang memerlukan membaca fail tertentu, dan satu yang memerlukan mencari TODO.
4. **Ukur ia**: masa setiap satu daripada tiga respons dan catatkannya dalam sel markdown. Beri komen sama ada kelewatan itu boleh diterima untuk aliran kerja yang anda rancangkan.

Kemudian tulis perenggan ringkas tentang **apa yang anda akan pindahkan ke awan dan apa yang akan anda simpan secara tempatan** untuk penilai ini, dan mengapa. Anda dinilai berdasarkan sama ada komponen tempatan disambungkan dengan betul dan sama ada penalaran hibrid anda kukuh — bukan berdasarkan kualiti model.

## Ringkasan

Dalam pelajaran ini anda membina agen yang berjalan sepenuhnya pada mesin anda sendiri:

- **SLM** menukar keluasan untuk privasi, kos, dan operasi luar talian — dan bersinar apabila mereka **mengatur alat** dan bukannya membawa semua pengetahuan sendiri.
- **Foundry Local** menyediakan model pada peranti di belakang **endpoint yang serasi dengan OpenAI**, jadi kod agen awan anda boleh dipindah dengan satu baris perubahan.
- **Model pemanggilan fungsi Qwen** menjadikan pemanggilan alat tempatan yang boleh dipercayai — dan oleh itu *agen* tempatan — boleh dilakukan.
- **RAG Tempatan** (Chroma) dan **MCP tempatan** memberikan agen keupayaan tanpa meninggalkan mesin.
- **Corak hibrid** membolehkan anda menghala mengikut sensitiviti dan kesukaran, dengan tempatan sebagai sandaran yang baik.

Ini melengkapkan lengkung pelaksanaan: Pelajaran 16 mengembangkan agen ke Microsoft Foundry, dan pelajaran ini mengecilkannya ke satu stesen kerja. Pelajaran seterusnya membincangkan memastikan agen yang dilaksanakan selamat.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Dokumentasi Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Rangka Kerja Agen Microsoft</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentasi pemanggilan fungsi Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Pangkalan data vektor Chroma</a>

## Pelajaran Sebelumnya

[Menyebarkan Agen Boleh Skala](../16-deploying-scalable-agents/README.md)

## Pelajaran Seterusnya

[Mengamankan Agen AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->