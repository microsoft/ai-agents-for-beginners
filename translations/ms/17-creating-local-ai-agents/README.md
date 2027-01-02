# Mencipta Ejen AI Tempatan Menggunakan Microsoft Foundry Local dan Qwen

![Mencipta Ejen AI Tempatan](../../../translated_images/ms/lesson-17-thumbnail.f86434c595a408fc.webp)

Pelajaran sebelum ini menskalakan ejen *naik* ke awan. Pelajaran ini membawanya *turun* ke satu mesin. Pada akhir pelajaran, anda akan mempunyai pembantu kejuruteraan berfungsi yang menaakul, memanggil alat, membaca fail anda dan mencari dokumentasi anda — **tanpa satu pun panggilan inferens awan.**

Mengapa anda mahukan ini? Tiga sebab yang kerap timbul dalam kerja kejuruteraan sebenar:

- **Privasi.** Kod dan dokumen tidak pernah meninggalkan mesin. Tiada prompt, petikan kod atau data pelanggan yang merentasi sempadan rangkaian.
- **Kos.** Inferens tempatan tiada caj bagi setiap token. Anda boleh mengulanginya sepanjang hari dengan hanya membayar kos elektrik.
- **Luar talian.** Di dalam kapal terbang, kemudahan selamat atau semasa gangguan perkhidmatan, ejen masih berfungsi.

Namun, anda menukar model awan termaju dengan **Model Bahasa Kecil (SLM)** yang berjalan pada CPU, GPU atau NPU anda. Pelajaran ini membincangkan cara membina ejen yang *berkesan* dalam batasan tersebut, bukannya berpura-pura bahawa batasan itu tidak wujud.

## Pengenalan

Pelajaran ini akan merangkumi:

- **Model Bahasa Kecil (SLM)** — apa itu model ini, perkara yang dikuasainya dan perkara yang tidak dikuasainya.
- **Microsoft Foundry Local** — persekitaran masa jalan yang memuat turun dan menyediakan model pada peranti melalui **API yang serasi dengan OpenAI**.
- **Model Qwen untuk panggilan fungsi** — SLM yang menghasilkan panggilan alat dengan andal, membolehkan *ejen* (bukan sekadar sembang tempatan) dijalankan.
- **Alat tempatan, RAG tempatan dan MCP tempatan** — memberikan keupayaan kepada ejen tanpa awan.
- **Corak hibrid** — bila hendak kekal di persekitaran tempatan dan bila hendak menggunakan awan.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara untuk:

- Menerangkan pertukaran yang terlibat dengan SLM dan memilih kegunaan ejen tempatan yang sesuai.
- Menyediakan model Qwen secara tempatan dengan Foundry Local dan menyambungkannya melalui titik akhir yang serasi dengan OpenAI.
- Membina ejen panggilan alat yang berjalan sepenuhnya pada stesen kerja anda.
- Menambahkan RAG tempatan pada dokumen anda sendiri menggunakan pangkalan data vektor tempatan (Chroma).
- Menyambungkan ejen kepada pelayan MCP tempatan dan menaakul tentang reka bentuk hibrid tempatan/dan awan.

## Prasyarat

Pelajaran ini mengandaikan bahawa anda telah melengkapkan pelajaran terdahulu dan selesa dengan:

- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [RAG Agentik](../05-agentic-rag/README.md) (Pelajaran 5).
- [Protokol Agentik / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- Microsoft [Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).

Anda juga memerlukan:

- Stesen kerja pembangun. **RAM 8 GB ialah minimum yang realistik**; RAM 16 GB atau lebih memberikan keselesaan. GPU atau NPU membantu tetapi tidak diwajibkan.
- **Microsoft Foundry Local** dipasang (lihat bahagian persediaan di bawah).
- Python 3.12+ dan pakej dalam repositori [`requirements.txt`](../../../requirements.txt), serta `foundry-local-sdk` (2.x), `openai`, dan `chromadb` untuk pelajaran ini.

## Model Bahasa Kecil: Alat yang Tepat untuk Kerja Tempatan

Model awan termaju mempunyai ratusan bilion parameter dan disokong oleh pusat data. SLM mempunyai beberapa bilion parameter dan perlu muat dalam RAM komputer riba anda. Perbezaan ini menetapkan jangkaan yang jelas.

**SLM sesuai untuk:**

- Tugas berstruktur dan terbatas — pengelasan, pengekstrakan, peringkasan dokumen yang diketahui.
- **Panggilan alat** — menentukan fungsi yang hendak dipanggil dan hujah yang perlu diberikan.
- Pengulangan pantas, murah dan sulit menggunakan data anda sendiri.

**SLM kurang sesuai untuk:**

- Penaakulan terbuka berbilang langkah merentas konteks yang besar.
- Pengetahuan umum yang luas (model ini telah melihat lebih sedikit perkara dan lebih mudah terlupa).

Oleh itu, strategi yang berkesan untuk ejen tempatan ialah: **biarkan SLM menyelaras, dan biarkan alat melakukan kerja berat.** Model tidak perlu *mengetahui* pangkalan kod anda — model hanya perlu tahu bila hendak memanggil `read_file` dan `search_docs`. Ini benar-benar memanfaatkan kekuatan SLM.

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

**Microsoft Foundry Local** ialah persekitaran masa jalan yang ringan untuk memuat turun, mengurus dan menyediakan model sepenuhnya pada mesin anda. Ciri paling penting bagi kita ialah pendedahan **titik akhir HTTP yang serasi dengan OpenAI** — ini bermakna OpenAI SDK dan klien OpenAI Microsoft Agent Framework boleh menggunakannya hanya dengan menukar `base_url`. Semua yang anda pelajari tentang pembinaan ejen boleh digunakan terus; hanya titik akhir yang beralih daripada awan ke `localhost`.

Foundry Local juga memilih binaan model yang paling sesuai untuk perkakasan anda secara automatik — binaan CPU, binaan CUDA/GPU atau binaan NPU — jadi anda tidak perlu mengoptimumkan setiap mesin secara manual.

### Persediaan

Pasang Foundry Local (lihat [dokumentasi](https://learn.microsoft.com/azure/foundry-local/get-started) untuk OS anda), kemudian sahkan bahawa ia berfungsi:

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Setelah perkhidmatan berjalan, anda mempunyai titik akhir tempatan yang serasi dengan OpenAI (biasanya `http://localhost:PORT/v1`). Buku nota menggunakan `foundry-local-sdk` untuk memuat turun dan memuatkan model serta memulakan titik akhir itu sendiri, kemudian membaca URL daripada SDK supaya anda tidak perlu menetapkan port dalam kod secara terus.

## Panggilan Fungsi Qwen: Mengapa Ia Penting

Ejen hanya layak dipanggil ejen jika ia boleh memanggil alat. Banyak SLM boleh berbual tetapi menghasilkan panggilan alat yang tidak andal dan tidak terbentuk dengan betul. **Model** Qwen dilatih untuk panggilan fungsi dan secara konsisten menghasilkan struktur panggilan alat yang terbentuk dengan baik — inilah yang menukar model sembang tempatan menjadi *ejen*.

Alirannya ialah gelung panggilan alat standard yang sudah anda kenali, cuma dijalankan pada peranti:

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

Carian dokumentasi ialah kegunaan utama ejen tempatan. Daripada berharap SLM mengingati dokumentasi rangka kerja anda, benamkan dokumentasi itu ke dalam **pangkalan data vektor tempatan** dan biarkan ejen mendapatkan cebisan yang berkaitan apabila diperlukan.

Kami menggunakan **Chroma**, iaitu stor vektor terbenam yang berjalan dalam proses tanpa memerlukan pelayan untuk diurus. Salur paip ini sepenuhnya tempatan: model pembenaman tempatan → vektor tempatan → pengambilan semula tempatan → SLM tempatan.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Ini ialah corak RAG Agentik yang sama daripada Pelajaran 5 — cuma kali ini setiap komponen berjalan pada mesin anda.

## Pelayan MCP Tempatan

[MCP](../11-agentic-protocols/README.md) ialah pengangkutan, bukannya perkhidmatan awan. Pelayan MCP boleh berjalan sebagai proses tempatan pada `stdio`, mendedahkan alat kepada ejen anda melalui protokol standard. Ini membolehkan anda menggunakan semula ekosistem pelayan MCP yang semakin berkembang — akses sistem fail, operasi git, pertanyaan pangkalan data — sepenuhnya di luar talian.

Langkah keselamatannya berbeza daripada awan, tetapi tetap diperlukan: pelayan MCP tempatan masih berjalan dengan keizinan pengguna anda, jadi hadkan skop perkara yang boleh diaksesnya (kepada direktori projek, bukannya seluruh folder rumah anda) dan anggap outputnya sebagai input yang perlu disahkan.

## Corak Hibrid Awan dan Tempatan

Mengutamakan penggunaan tempatan tidak bermakna semuanya mesti tempatan. Sistem matang mengarahkan tugas berdasarkan tahap sensitiviti dan kesukarannya:

| Situasi | Lokasi pelaksanaan |
| --- | --- |
| Kod sensitif / data, atau ketika di luar talian | **SLM tempatan** |
| Tugas ringkas dan terbatas | **SLM tempatan** (murah, pantas) |
| Penaakulan berbilang langkah yang sukar pada data yang tidak sensitif | **Model awan** |
| Segala-galanya semasa gangguan perkhidmatan | **SLM tempatan** (penurunan prestasi terkawal) |

Ini mencerminkan gagasan **penghalaan model** daripada Pelajaran 16 — bezanya, salah satu daripada “model” itu kini ialah mesin anda sendiri. Reka bentuk yang teguh beralih kepada model tempatan apabila awan tidak tersedia, supaya kualiti ejen menurun dan bukannya gagal sepenuhnya.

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

1. **Memanggil alat** — melalui panggilan fungsi Qwen menggunakan Foundry Local.
2. **Melakukan operasi fail tempatan** — menyenaraikan dan membaca fail dalam direktori projek.
3. **Menganalisis kod** — melaporkan metrik asas pada fail sumber.
4. **Mencari dokumentasi** — RAG tempatan pada folder dokumen menggunakan Chroma.
5. **Menggunakan MCP** — menyambung kepada pelayan MCP tempatan (dengan pilihan untuk melangkau jika tiada pelayan dikonfigurasikan).

Tiada inferens awan digunakan pada bila-bila masa.

### Panduan Langkah demi Langkah

Pembantu ini menyambung kepada Foundry Local melalui titik akhir yang serasi dengan OpenAI, jadi kod ejen hampir sama dengan pelajaran awan — hanya klien yang berubah:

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

Alatnya ialah fungsi Python biasa yang skopnya dihadkan kepada direktori projek:

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Perhatikan pemeriksaan kotak pasir — walaupun secara tempatan, alat yang membaca laluan sewenang-wenangnya tetap berisiko. Buku nota ini mengehadkan setiap alat kepada satu akar projek sahaja.

## Uji Kefahaman

Uji pemahaman anda sebelum meneruskan tugasan.

**1. Berikan dua sebab konkrit untuk menjalankan ejen secara tempatan dan bukannya di awan.**

<details>
<summary>Jawapan</summary>

Mana-mana dua daripada: **privasi** (kod dan data tidak pernah meninggalkan mesin), **kos** (tiada caj inferens bagi setiap token)dan **keupayaan luar talian** (berfungsi tanpa rangkaian — di dalam kapal terbang, kemudahan selamat atau semasa gangguan perkhidmatan). Kekangan kawal selia/yang melarang penghantaran data ke luar peranti juga sering menjadi sebab privasi diperlukan.
</details>

**2. Apakah pembahagian tugas yang disyorkan antara SLM dengan alatnya dalam ejen tempatan, dan mengapa?**

<details>
<summary>Jawapan</summary>

Biarkan SLM **menyelaras** (menentukan alat yang hendak dipanggil dan hujah yang perlu diberikan) dan biarkan **alat melakukan kerja berat** (membaca fail, mendapatkan dokumentasi, mengira hasil). SLM cekap membuat keputusan terbatas seperti memilih alat tetapi lebih lemah dalam pengetahuan umum dan penaakulan berbilang langkah yang panjang, jadi penggunaan alat memanfaatkan kekuatannya.
</details>

**3. Apakah yang membolehkan kod ejen awan digunakan semula dengan Foundry Local?**

<details>
<summary>Jawapan</summary>

Foundry Local mendedahkan **titik akhir HTTP yang serasi dengan OpenAI**. OpenAI SDK dan klien OpenAI Agent Framework boleh menggunakannya dengan hanya menukar `base_url` (dan menggunakan kunci API pemegang tempat tempatan). Perkara lain dalam kod ejen kekal sama.
</details>

**4. Mengapa kita menggunakan model Qwen untuk panggilan fungsi secara khusus dan bukannya sebarang SLM?**

<details>
<summary>Jawapan</summary>

Kerana ejen mesti menghasilkan **panggilan alat**. yang andal dan terbentuk dengan baik. Banyak SLM boleh berbual tetapi menghasilkan struktur panggilan alat yang tidak terbentuk dengan betul atau tidak konsisten. Model Qwen dilatih untuk panggilan fungsi dan menghasilkan panggilan alat yang konsisten, lalu menjadikan model sembang tempatan sebagai ejen tempatan yang berfungsi.
</details>

**5. Dalam salur paip RAG tempatan, komponen manakah yang berjalan pada mesin?**

<details>
<summary>Jawapan</summary>

Kesemuanya: model pembenaman, pangkalan data vektor (Chroma, pada cakera), langkah pengambilan semula dan SLM. Dokumen dibenamkan secara tempatan, disimpan secara tempatan, diambil semula secara tempatan dan ditaakul oleh model tempatan — tiada komponen yang menggunakan awan.
</details>

**6. Pelayan MCP tempatan berjalan pada mesin anda. Adakah ini menjadikannya selamat secara automatik? Apakah langkah berjaga-jaga yang masih perlu anda ambil?**

<details>
<summary>Jawapan</summary>

Tidak. Pelayan MCP tempatan berjalan dengan keizinan pengguna anda, jadi ia boleh mengakses apa-apa yang boleh anda akses. Hadkan skopnya kepada perkara yang diperlukan (contohnya, satu direktori projek sahaja dan bukannya seluruh folder rumah anda) dan anggap outputnya sebagai input yang perlu disahkan sebelum mengambil tindakan.
</details>

**7. Huraikan peraturan penghalaan hibrid yang munasabah dan melibatkan model tempatan.**

<details>
<summary>Jawapan</summary>

Halakan permintaan sensitif atau luar talian kepada SLM tempatan; halakan tugas ringkas dan terbatas kepada SLM tempatan demi kelajuan dan penjimatan kos; halakan penaakulan berbilang langkah yang sukar pada data tidak sensitif kepada model awan; dan beralih kepada SLM tempatan jika awan tidak tersedia supaya prestasi ejen merosot secara terkawal dan bukannya gagal. Inilah penghalaan model (Pelajaran 16) dengan mesin tempatan sebagai salah satu model.
</details>

**8. Berapakah jumlah RAM minimum yang realistik untuk menjalankan ejen tempatan dalam pelajaran ini, dan apakah manfaat RAM tambahan?**

<details>
<summary>Jawapan</summary>

Kira-kira **8 GB** ialah minimum yang realistik; 16 GB atau lebih memberikan keselesaan. RAM tambahan membolehkan anda menjalankan model yang lebih besar dan lebih berkeupayaan serta menyimpan lebih banyak konteks dalam memori. GPU atau NPU mempercepat inferens tetapi tidak diwajibkan — Foundry Local memilih binaan CPU jika pemecut tidak tersedia.
</details>

## Tugasan

Kembangkan pembantu kejuruteraan tempatan menjadi **penyemak dokumentasi tempatan** untuk projek kecil pilihan anda (anda boleh menggunakan salah satu folder pelajaran dalam repositori ini jika mahu).

Hasil kerja anda hendaklah:

1. **Mengindeks folder kod/dokumentasi sebenar** ke dalam Chroma (sekurang-kurangnya lima fail).
2. **Tambah satu `find_todos` alat** yang mengimbas projek untuk `TODO`/`FIXME` komen dan mengembalikannya bersama nama fail dan nombor baris — sambil mengekalkan pemeriksaan sandbox yang sama seperti `read_file`.
3. **Tanya ejen tiga soalan** yang memaksanya menggabungkan alat: satu soalan RAG tulen, satu yang memerlukan pembacaan fail tertentu, dan satu yang memerlukan pencarian TODO.
4. **Ukur prestasinya**: catat masa bagi setiap tiga respons dan rekodkannya dalam sel markdown. Berikan ulasan sama ada kependamannya boleh diterima untuk aliran kerja yang anda inginkan.

Kemudian tulis satu perenggan ringkas tentang **perkara yang akan anda pindahkan ke awan dan perkara yang akan anda kekalkan setempat** untuk penyemak ini, serta sebabnya. Penilaian berdasarkan sama ada komponen setempat disambungkan dengan betul dan penaakulan hibrid anda kukuh — bukannya pada kualiti model.

## Ringkasan

Dalam pelajaran ini, anda membina ejen yang berjalan sepenuhnya pada mesin anda sendiri:

- **SLM** mengorbankan keluasan demi privasi, kos dan operasi luar talian — dan paling menyerlah apabila ia **mengatur alat** dan bukannya menyimpan sendiri semua pengetahuan.
- **Foundry Local** menyediakan model pada peranti melalui titik akhir yang **serasi dengan OpenAI**, supaya kod ejen awan anda boleh digunakan dengan hanya perubahan satu baris.
- **Model Qwen yang menyokong panggilan fungsi** menjadikan panggilan alat setempat boleh dipercayai — dan dengan itu menjadikan *ejen setempat* — satu kemungkinan.
- **RAG setempat** (Chroma) dan **MCP setempat** memberikan keupayaan kepada ejen tanpa meninggalkan mesin.
- **Corak hibrid** membolehkan anda menghalakan permintaan berdasarkan sensitiviti dan kesukaran, dengan setempat sebagai pilihan sandaran yang lancar.

Ini melengkapkan rangkaian pelajaran tentang penggunaan: Pelajaran 16 meningkatkan skala ejen sehingga ke Microsoft Foundry, manakala pelajaran ini mengecilkannya supaya berjalan pada satu stesen kerja. Pelajaran seterusnya membincangkan cara memastikan keselamatan ejen yang telah digunakan.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Dokumentasi Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Dokumentasi panggilan fungsi Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Pangkalan data vektor Chroma</a>

## Pelajaran Sebelumnya

[Menggunakan Ejen Boleh Skala](../16-deploying-scalable-agents/README.md)

## Pelajaran Seterusnya

[Melindungi Ejen AI](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->