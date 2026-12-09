# Mencipta Ejen AI Tempatan Menggunakan Microsoft Foundry Local dan Qwen

![Mencipta Ejen AI Tempatan](../../../translated_images/ms/lesson-17-thumbnail.f86434c595a408fc.webp)

Pelajaran sebelumnya mengembangkan ejen *ke atas* ke awan. Pelajaran ini membawanya *ke bawah* ke satu mesin. Pada penghujungnya, anda akan mempunyai pembantu kejuruteraan yang berfungsi, yang menaakul, memanggil alat, membaca fail anda dan mencari dokumentasi anda — **tanpa satu pun panggilan inferens awan.**

Mengapa anda mahukan perkara itu? Tiga sebab yang kerap timbul dalam kerja kejuruteraan sebenar:

- **Privasi.** Kod dan dokumen tidak pernah meninggalkan mesin. Tiada prompt, tiada cebisan kod, tiada data pelanggan merentasi sempadan rangkaian.
- **Kos.** Inferens tempatan tiada bil setiap token. Anda boleh mengulang proses sepanjang hari dengan kos elektrik sahaja.
- **Luar talian.** Di dalam kapal terbang, kemudahan selamat atau semasa gangguan perkhidmatan, ejen masih berfungsi.

Perkaranya ialah anda menukar model awan termaju dengan **Model Bahasa Kecil (SLM)** yang berjalan pada CPU, GPU atau NPU anda. Pelajaran ini membincangkan cara membina ejen yang *bagus* dalam kekangan tersebut, dan bukannya berpura-pura kekangan itu tiada.

## Pengenalan

Pelajaran ini akan merangkumi:

- **Model Bahasa Kecil (SLM)** — apakah model ini, perkara yang dilakukannya dengan baik dan perkara yang tidak.
- **Microsoft Foundry Local** — masa jalan yang memuat turun dan menyediakan model pada peranti melalui **API serasi OpenAI**.
- **Model panggilan fungsi Qwen** — SLM yang menghasilkan panggilan alat dengan andal, yang membolehkan *ejen* tempatan (bukan sekadar sembang tempatan).
- **Alat tempatan, RAG tempatan dan MCP tempatan** — memberikan keupayaan kepada ejen tanpa awan.
- **Corak hibrid** — bila perlu mengekalkan perkara secara tempatan dan bila perlu menggunakan awan.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara untuk:

- Menjelaskan pertukaran SLM dan memilih kes penggunaan ejen tempatan yang sesuai.
- Menyediakan model Qwen secara tempatan dengan Foundry Local dan menyambung kepadanya melalui titik akhir serasi OpenAI.
- Membina ejen panggilan alat yang berjalan sepenuhnya pada stesen kerja anda.
- Menambah RAG tempatan pada dokumen anda sendiri menggunakan pangkalan data vektor tempatan (Chroma).
- Menyambungkan ejen kepada pelayan MCP tempatan dan membuat penaakulan tentang reka bentuk hibrid tempatan/awan.

## Prasyarat

Pelajaran ini mengandaikan anda telah melengkapkan pelajaran terdahulu dan selesa dengan:

- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [RAG Agen](../05-agentic-rag/README.md) (Pelajaran 5).
- [Protokol Ejen / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).

Anda juga memerlukan:

- Stesen kerja pembangun. **RAM 8 GB ialah minimum yang realistik**; 16 GB+ memberikan keselesaan. GPU atau NPU membantu tetapi tidak diwajibkan.
- **Microsoft Foundry Local** yang telah dipasang (lihat bahagian persediaan di bawah).
- Python 3.12+ dan pakej dalam repositori [`requirements.txt`](../../../requirements.txt), serta `foundry-local-sdk` (2.x), `openai` dan `chromadb` untuk pelajaran ini.

## Model Bahasa Kecil: Alat yang Tepat untuk Kerja Tempatan

Model awan termaju mempunyai beratus-ratus bilion parameter dan pusat data di belakangnya. SLM mempunyai beberapa bilion parameter dan perlu muat dalam RAM komputer riba anda. Perbezaan itu menetapkan jangkaan yang jelas.

**SLM bagus untuk:**

- Tugas berstruktur dan terbatas — pengelasan, pengekstrakan, peringkasan dokumen yang diketahui.
- **Panggilan alat** — menentukan fungsi yang perlu dipanggil dan dengan argumen apa.
- Pengulangan pantas, murah dan peribadi menggunakan data anda sendiri.

**SLM lebih lemah dalam:**

- Penaakulan berbilang langkah yang terbuka merentas konteks yang besar.
- Pengetahuan dunia yang luas (model ini telah melihat lebih sedikit perkara dan lebih banyak yang dilupakannya).

Oleh itu, strategi yang berkesan untuk ejen tempatan ialah: **biarkan SLM menyelaraskan, dan biarkan alat melakukan tugas yang berat.** Model itu tidak perlu *mengetahui* pangkalan kod anda — ia perlu tahu bila hendak memanggil `read_file` dan `search_docs`. Strategi ini memanfaatkan kekuatan SLM secara langsung.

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

**Microsoft Foundry Local** ialah masa jalan ringan yang memuat turun, mengurus dan menyediakan model sepenuhnya pada mesin anda. Ciri terpentingnya untuk kita ialah ia mendedahkan **titik akhir HTTP serasi OpenAI** — ini bermakna SDK OpenAI dan klien OpenAI Microsoft Agent Framework boleh menggunakannya dengan hanya menukar `base_url`. Segala yang anda pelajari tentang membina ejen boleh digunakan secara langsung; hanya titik akhirnya beralih dari awan ke `localhost`.

Foundry Local juga memilih binaan model yang terbaik untuk perkakasan anda secara automatik — binaan CPU, binaan CUDA/GPU atau binaan NPU — jadi anda tidak perlu mengoptimumkannya secara manual untuk setiap mesin.

### Persediaan

Pasang Foundry Local (lihat [dokumentasi](https://learn.microsoft.com/azure/foundry-local/get-started) untuk OS anda), kemudian sahkan ia berfungsi:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Setelah perkhidmatan berjalan, anda mempunyai titik akhir tempatan yang serasi dengan OpenAI (biasanya `http://localhost:PORT/v1`). Buku nota menggunakan `foundry-local-sdk` untuk memuat turun dan memuatkan model serta memulakan titik akhir itu sendiri, kemudian membaca URL daripada SDK, jadi anda tidak perlu menetapkan port secara manual.

## Panggilan Fungsi Qwen: Sebab Ia Penting

Ejen hanya dianggap ejen jika ia boleh memanggil alat. Banyak SLM boleh bersembang tetapi menghasilkan panggilan alat yang tidak boleh diharap atau tidak sah. Model **Qwen** dilatih untuk panggilan fungsi dan menghasilkan struktur panggilan alat yang terbentuk dengan baik secara konsisten — inilah yang menjadikan model sembang tempatan sebagai *ejen* tempatan.

Aliran ini ialah gelung panggilan alat standard yang sudah anda ketahui, cuma berjalan pada peranti:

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

Carian dokumentasi ialah tempat ejen tempatan menunjukkan kegunaannya. Daripada berharap SLM telah menghafal dokumentasi rangka kerja anda, anda membenamkan dokumentasi itu ke dalam **pangkalan data vektor tempatan** dan membiarkan ejen mendapatkan cebisan yang berkaitan apabila diperlukan.

Kami menggunakan **Chroma**, stor vektor terbenam yang berjalan dalam proses tanpa pelayan untuk diurus. Saluran paip ini sepenuhnya tempatan: model pembenaman tempatan → vektor tempatan → dapatan semula tempatan → SLM tempatan.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ini ialah corak RAG Agen yang sama daripada Pelajaran 5 — satu-satunya perbezaan ialah setiap komponen berjalan pada mesin anda.

## Pelayan MCP Tempatan

[MCP](../11-agentic-protocols/README.md) ialah protokol pengangkutan, bukan perkhidmatan awan. Pelayan MCP boleh berjalan sebagai proses tempatan pada `stdio`, dengan mendedahkan alat kepada ejen anda melalui protokol standard. Ini membolehkan anda menggunakan semula ekosistem pelayan MCP yang semakin berkembang — akses sistem fail, operasi git, pertanyaan pangkalan data — sepenuhnya luar talian.

Postur keselamatannya berbeza daripada awan, tetapi masih perlu diberi perhatian: pelayan MCP tempatan masih berjalan dengan keizinan pengguna anda, jadi hadkan perkara yang boleh diaksesnya (direktori projek, bukannya seluruh folder rumah anda) dan anggap outputnya sebagai input yang perlu disahkan.

## Corak Hibrid Awan dan Tempatan

Mengutamakan tempatan tidak bermakna tempatan sahaja. Sistem matang menghala berdasarkan sensitiviti dan kesukaran:

| Situasi | Tempat ia berjalan |
| --- | --- |
| Kod / data sensitif, atau luar talian | **SLM Tempatan** |
| Tugas ringkas dan terbatas | **SLM Tempatan** (murah, pantas) |
| Penaakulan berbilang langkah yang sukar pada data tidak sensitif | **Model awan** |
| Segala-galanya semasa gangguan perkhidmatan | **SLM Tempatan** (kemerosotan beransur-ansur) |

Ini mencerminkan idea **penghalaan model** daripada Pelajaran 16 — bezanya, salah satu “model” kini ialah mesin anda sendiri. Reka bentuk yang teguh akan beralih kepada model tempatan apabila awan tidak tersedia, supaya kualiti ejen merosot dan bukannya gagal sepenuhnya.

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

Buka [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) dan ikuti langkah-langkahnya. Anda akan membina **pembantu kejuruteraan tempatan** yang berjalan sepenuhnya pada stesen kerja anda dan boleh:

1. **Memanggil alat** — melalui panggilan fungsi Qwen dengan Foundry Local.
2. **Melakukan operasi fail tempatan** — menyenaraikan dan membaca fail dalam direktori projek.
3. **Menganalisis kod** — melaporkan metrik asas bagi fail sumber.
4. **Mencari dokumentasi** — RAG tempatan pada folder dokumen dengan Chroma.
5. **Menggunakan MCP** — menyambung kepada pelayan MCP tempatan (dengan pilihan untuk melangkau langkah ini jika tiada pelayan dikonfigurasikan).

Tiada inferens awan digunakan pada bila-bila masa.

### Panduan Langkah demi Langkah

Pembantu ini bersambung kepada Foundry Local melalui titik akhir serasi OpenAI, jadi kod ejen kelihatan hampir sama dengan pelajaran awan — hanya klien yang berubah:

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

Alat-alat ini ialah fungsi Python biasa yang dihadkan kepada direktori projek:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Perhatikan semakan kotak pasir — walaupun secara tempatan, alat yang membaca laluan sewenang-wenangnya boleh mendatangkan risiko. Buku nota ini memastikan setiap alat dihadkan kepada satu akar projek.

## Uji Pengetahuan

Uji pemahaman anda sebelum beralih kepada tugasan.

**1. Berikan dua sebab konkrit untuk menjalankan ejen secara tempatan dan bukannya di awan.**

<details>
<summary>Jawapan</summary>

Mana-mana dua daripada: **privasi** (kod dan data tidak pernah meninggalkan mesin), **kos** (tiada bil inferens setiap token) dan **keupayaan luar talian** (berfungsi tanpa rangkaian — di dalam kapal terbang, kemudahan selamat atau semasa gangguan perkhidmatan). Kekangan peraturan/pematuhan yang melarang penghantaran data keluar daripada peranti ialah pendorong lazim bagi sebab privasi.
</details>

**2. Apakah pembahagian tugas yang disarankan antara SLM dengan alatnya dalam ejen tempatan, dan mengapa?**

<details>
<summary>Jawapan</summary>

Biarkan SLM **menyelaraskan** (menentukan alat yang perlu dipanggil dan argumen yang perlu digunakan) dan biarkan **alat melakukan tugas yang berat** (membaca fail, mendapatkan dokumentasi, mengira hasil). SLM kuat dalam keputusan terbatas seperti pemilihan alat tetapi lebih lemah dalam pengetahuan luas dan penaakulan berbilang langkah yang panjang, maka bergantung pada alat memanfaatkan kekuatannya.
</details>

**3. Apakah yang membolehkan penggunaan semula kod ejen awan dengan Foundry Local?**

<details>
<summary>Jawapan</summary>

Foundry Local mendedahkan **titik akhir HTTP serasi OpenAI**. SDK OpenAI dan klien OpenAI Agent Framework boleh menggunakannya dengan hanya menukar `base_url` (dan menggunakan kunci API pemegang tempat tempatan). Perkara lain dalam kod ejen kekal sama.
</details>

**4. Mengapakah kita menggunakan model panggilan fungsi Qwen secara khusus dan bukannya sebarang SLM?**

<details>
<summary>Jawapan</summary>

Kerana ejen mesti menghasilkan **panggilan alat** yang andal dan terbentuk dengan baik. Banyak SLM boleh bersembang tetapi menghasilkan struktur panggilan alat yang tidak sah atau tidak konsisten. Model Qwen dilatih untuk panggilan fungsi dan menghasilkan panggilan alat yang konsisten, yang menjadikan model sembang tempatan sebagai ejen tempatan yang berfungsi.
</details>

**5. Dalam saluran paip RAG tempatan, komponen manakah yang berjalan pada mesin?**

<details>
<summary>Jawapan</summary>

Kesemuanya: model pembenaman, pangkalan data vektor (Chroma, pada cakera), langkah dapatan semula dan SLM. Dokumen dibenamkan secara tempatan, disimpan secara tempatan, didapatkan semula secara tempatan dan dimanfaatkan untuk penaakulan oleh model tempatan — tiada komponen berhubung dengan awan.
</details>

**6. Pelayan MCP tempatan berjalan pada mesin anda. Adakah ini menjadikannya selamat secara automatik? Apakah langkah berjaga-jaga yang masih perlu anda ambil?**

<details>
<summary>Jawapan</summary>

Tidak. Pelayan MCP tempatan berjalan dengan keizinan pengguna anda, jadi ia boleh mengakses apa-apa yang boleh anda akses. Hadkannya kepada perkara yang diperlukan (contohnya, satu direktori projek dan bukannya seluruh folder rumah anda) dan anggap outputnya sebagai input yang perlu disahkan sebelum mengambil tindakan.
</details>

**7. Huraikan peraturan penghalaan hibrid yang munasabah dan merangkumi model tempatan.**

<details>
<summary>Jawapan</summary>

Halakan permintaan sensitif atau luar talian kepada SLM tempatan; halakan tugas ringkas dan terbatas kepada SLM tempatan demi kelajuan dan kos; halakan penaakulan berbilang langkah yang sukar pada data tidak sensitif kepada model awan; dan beralih kepada SLM tempatan jika awan tidak tersedia supaya ejen merosot secara beransur-ansur dan bukannya gagal. Ini ialah penghalaan model (Pelajaran 16) dengan mesin tempatan sebagai salah satu model.
</details>

**8. Berapakah jumlah minimum RAM yang realistik untuk menjalankan ejen tempatan dalam pelajaran ini, dan apakah manfaat RAM yang lebih besar?**

<details>
<summary>Jawapan</summary>

Kira-kira **8 GB** ialah jumlah minimum yang realistik; 16 GB+ memberikan keselesaan. RAM yang lebih besar membolehkan anda menjalankan model yang lebih besar dan lebih berkeupayaan serta menyimpan lebih banyak konteks dalam memori. GPU atau NPU mempercepat inferens tetapi tidak diwajibkan — Foundry Local memilih binaan CPU apabila pemecut tidak tersedia.
</details>

## Tugasan

Kembangkan pembantu kejuruteraan tempatan menjadi **penyemak dokumentasi tempatan** untuk projek kecil pilihan anda (gunakan salah satu folder pelajaran dalam repositori ini jika anda mahu).

Penyerahan anda hendaklah:

1. **Mengindekskan folder dokumentasi/kod sebenar** ke dalam Chroma (sekurang-kurangnya lima fail).
2. **Tambah alat `find_todos`** yang mengimbas projek untuk mencari komen `TODO`/`FIXME` dan memulangkannya bersama fail dan nombor baris — dengan mengekalkan pemeriksaan kotak pasir yang sama seperti `read_file`.
3. **Ajukan tiga soalan kepada ejen** yang memaksanya menggabungkan alat: satu soalan RAG tulen, satu soalan yang memerlukan pembacaan fail tertentu, dan satu soalan yang memerlukan pencarian TODO.
4. **Ukur prestasinya**: catat masa bagi setiap satu daripada tiga respons dan tuliskannya dalam sel markdown. Nyatakan sama ada latensinya boleh diterima untuk aliran kerja yang anda inginkan.

Kemudian tulis perenggan ringkas tentang **perkara yang akan anda pindahkan ke awan dan perkara yang akan anda kekalkan setempat** untuk penyemak ini, serta sebabnya. Penilaian dibuat berdasarkan sama ada komponen setempat disambungkan dengan betul dan sama ada penaakulan hibrid anda kukuh — bukan berdasarkan kualiti model.

## Ringkasan

Dalam pelajaran ini, anda membina ejen yang berjalan sepenuhnya pada mesin anda sendiri:

- **SLM** mengorbankan keluasan demi privasi, kos dan operasi luar talian — dan menyerlah apabila **mengatur alat** dan bukannya menyimpan sendiri semua pengetahuan.
- **Foundry Local** menyediakan model pada peranti melalui **titik akhir yang serasi dengan OpenAI**, jadi kod ejen awan anda boleh digunakan semula dengan perubahan satu baris.
- **Model Qwen yang menyokong panggilan fungsi** menjadikan panggilan alat setempat yang boleh diharap — dan seterusnya *ejen* setempat — satu kemungkinan.
- **RAG setempat** (Chroma) dan **MCP setempat** memberikan keupayaan kepada ejen tanpa meninggalkan mesin.
- **Corak hibrid** membolehkan anda menghalakan permintaan mengikut sensitiviti dan kesukaran, dengan sistem setempat sebagai pilihan sandaran yang lancar.

Ini melengkapkan rangkaian pelaksanaan: Pelajaran 16 meningkatkan skala ejen dengan Microsoft Foundry, manakala pelajaran ini mengecilkan skalanya supaya berjalan pada satu stesen kerja. Pelajaran seterusnya membincangkan cara memastikan ejen yang telah dilaksanakan kekal selamat.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentasi Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentasi panggilan fungsi Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Pangkalan data vektor Chroma</a>

## Pelajaran Sebelumnya

[Melaksanakan Ejen Berskala](../16-deploying-scalable-agents/README.md)

## Pelajaran Seterusnya

[Melindungi Ejen AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->