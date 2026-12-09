# Menerapkan Agen yang Dapat Diskalakan dengan Microsoft Foundry

![Menerapkan Agen yang Dapat Diskalakan](../../../translated_images/id/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hingga saat ini dalam kursus, Anda telah membuat agen yang berjalan di laptop, di dalam notebook, yang digerakkan oleh `az login` dan beberapa variabel lingkungan. Itulah cara yang tepat untuk belajar. Namun, itu bukan cara yang tepat untuk menjalankan agen yang diandalkan ribuan pelanggan pada pukul 3 pagi.

Pelajaran ini membahas kesenjangan antara "berfungsi di mesin saya" dan "berfungsi secara andal dan terjangkau dalam produksi." Kita menutup kesenjangan itu menggunakan **Microsoft Foundry** dan **Microsoft Foundry Agent Service**, dengan membangun agen dukungan pelanggan nyata yang memiliki alat, pengambilan informasi, memori, evaluasi, dan pemantauan.

## Pendahuluan

Pelajaran ini akan membahas:

- Perbedaan antara **agen prototipe** dan **agen yang diterapkan**, serta alasan transisi tersebut terutama berkaitan dengan segala hal *di sekitar* model.
- **Pola penerapan** untuk agen: dihosting klien, dihosting layanan (Hosted Agents), dan diorkestrasi alur kerja.
- **Siklus hidup agen** di Microsoft Foundry — buat, beri versi, terapkan, evaluasi, amati, hentikan.
- **Strategi penskalaan**: perutean model, penyimpanan dalam cache, konkurensi, dan desain tanpa status.
- **Observabilitas** dengan OpenTelemetry dan pelacakan Foundry.
- **Optimalisasi biaya** melalui pemilihan model, perutean, dan gerbang evaluasi.
- **Pertimbangan perusahaan**: tata kelola, persetujuan manusia, dan menjalankan server MCP dengan aman dalam produksi.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Memilih pola penerapan yang tepat untuk beban kerja agen tertentu.
- Menerapkan agen ke Microsoft Foundry Agent Service agar memiliki versi, tata kelola, dan dapat diamati.
- Menginstrumentasikan agen untuk pelacakan dan menyiapkan alur evaluasi yang dijalankan sebelum setiap rilis.
- Menerapkan perutean model dan penyimpanan dalam cache untuk mengendalikan latensi dan biaya dalam skala besar.
- Menambahkan gerbang persetujuan manusia untuk tindakan berisiko tinggi dan mengintegrasikan server MCP dengan cara yang aman untuk produksi.

## Prasyarat

Pelajaran ini mengasumsikan Anda telah menyelesaikan pelajaran sebelumnya dan memahami:

- Membuat agen dengan [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).
- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [RAG Agentik](../05-agentic-rag/README.md) (Pelajaran 5).
- [Memori Agen](../13-agent-memory/README.md) (Pelajaran 13) dan [Protokol Agentik / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Observabilitas dan Evaluasi](../10-ai-agents-production/README.md) (Pelajaran 10) — pelajaran ini dibangun langsung di atasnya.

Anda juga memerlukan:

- **Langganan Azure** dan **proyek Microsoft Foundry** dengan setidaknya satu model obrolan yang telah diterapkan.
- **Azure CLI** yang telah masuk ke direktori proyek, dengan peran **Foundry User** pada proyek tersebut. Ikuti [penyiapan kursus dan pemeriksaan masuk](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ dan paket-paket di repositori [`requirements.txt`](../../../requirements.txt).

Satu deployment dan data kebijakan dalam memori sudah cukup untuk seluruh notebook. Untuk mencoba dua tingkat perutean, atur `AZURE_AI_SMALL_MODEL` dan `AZURE_AI_LARGE_MODEL` ke nama deployment yang sebenarnya dalam proyek yang sama. Untuk Azure AI Search opsional, berikan `AZURE_SEARCH_SERVICE_ENDPOINT` dan kunci kueri hanya-baca di `AZURE_SEARCH_API_KEY`. Indeks yang sudah ada (`contoso-policies`, atau `AZURE_SEARCH_INDEX_NAME`) harus berisi teks kebijakan yang dapat dicari dan mengembalikannya dalam bidang `content` yang dapat diambil. Notebook akan mengueri indeks; notebook tidak membuat atau mengisinya.

## Dari Prototipe ke Produksi: Apa yang Sebenarnya Berubah

Agen prototipe dan agen produksi memiliki loop inti yang sama — bernalar, memanggil alat, merespons. Yang berubah adalah segala sesuatu yang membungkus loop tersebut. Model mungkin hanya menyumbang 20% dari agen produksi; 80% sisanya adalah kerangka operasional.

| Kekhawatiran | Prototipe | Produksi |
| --- | --- | --- |
| **Hosting** | Berjalan di notebook Anda | Berjalan sebagai layanan yang dihosting, diberi versi dan diluncurkan |
| **Identitas** | Token `az login` Anda | Identitas terkelola dengan RBAC terbatas |
| **Status** | Dalam memori, hilang saat dimulai ulang | Dieksternalisasi (penyimpanan thread, layanan memori) |
| **Kegagalan** | Anda melihat traceback | Percobaan ulang, fallback, antrean pesan gagal, peringatan |
| **Biaya** | "Hanya beberapa sen" | Dilacak per permintaan, diarahkan, disimpan dalam cache, dianggarkan |
| **Kualitas** | Anda memeriksa hasilnya secara sekilas | Dievaluasi secara otomatis sebelum setiap rilis |
| **Kepercayaan** | Anda menyetujui setiap tindakan | Kebijakan + keterlibatan manusia untuk tindakan berisiko |

Ingat tabel ini. Setiap bagian di bawah berhubungan dengan salah satu baris ini.

## Pola Penerapan Agen

Ada tiga pola yang akan Anda gunakan, sering kali secara kombinasi.

Sebelum memilih runtime produksi, bandingkan [jenis agen Microsoft secara sekilas di Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pilih agen prompt Foundry jika model, instruksi, dan alat sudah memadai, atau hosted agent jika Anda memerlukan framework, status, middleware, atau orkestrasi multiagen sendiri. Agen prompt dengan harness Microsoft Copilot (pratinjau) menambahkan pengelolaan pekerjaan file, alat, dan keahlian multi-langkah, tetapi Microsoft tidak merekomendasikan pratinjau ini untuk beban kerja produksi. Harness adalah pilihan runtime untuk agen prompt, bukan jenis agen terpisah.

### 1. Agen yang Dihosting Klien

Objek agen berada di dalam proses aplikasi *Anda*. Kode Anda memanggil penyedia model secara langsung; loop penalaran berjalan di layanan Anda. Inilah yang dilakukan setiap pelajaran sebelumnya.

- **Gunakan jika** Anda memerlukan kendali penuh atas loop, middleware khusus, atau ingin menyematkan agen di dalam backend yang sudah ada.
- **Kompromi**: Anda sendiri yang menangani penskalaan, status, dan ketahanan.

### 2. Hosted Agents (Foundry Agent Service)

Kemas kode dan framework agen Anda sendiri dalam sebuah kontainer. Kode Anda mengelola loop penalaran dan orkestrasi; Foundry menjalankan kontainer dan menyediakan endpoint, identitas, penskalaan, serta observabilitas. Ini berbeda dari agen prompt, yang orkestrasinya juga dikelola oleh Foundry.

- **Gunakan jika** Anda memerlukan framework, status, middleware, atau orkestrasi multiagen sendiri dengan hosting yang dikelola Foundry.
- **Kompromi**: Anda tetap memelihara logika agen dan dependensinya, meskipun Foundry mengelola hosting.

### 3. Alur Kerja Agen

Beberapa agen (dan alat) dirangkai menjadi sebuah graf dengan alur kendali eksplisit — langkah berurutan, percabangan, simpul persetujuan manusia, dan checkpoint persisten yang dapat dijeda dan dilanjutkan. Ini adalah kemampuan **Workflows** Microsoft Agent Framework yang diterapkan dalam skala penerapan.

- **Gunakan jika** satu tugas mencakup beberapa agen khusus atau memerlukan langkah persetujuan di tengah proses.
- **Kompromi**: lebih banyak komponen yang harus dikelola; memerlukan observabilitas tingkat orkestrasi.

```mermaid
flowchart TB
    subgraph P1[Client-Hosted]
        A1[Your App Process] --> M1[Model Provider]
    end
    subgraph P2[Hosted Agent]
        A2[Thin Client] --> F2[Foundry Agent Service]
        F2 --> M2[Your Container: Agent Loop + Model and Tool Calls]
    end
    subgraph P3[Agent Workflow]
        A3[Orchestrator] --> S1[Triage Agent]
        S1 --> S2[Resolver Agent]
        S2 --> H[Human Approval Node]
        H --> S3[Action Agent]
    end
```

## Siklus Hidup Agen di Microsoft Foundry

Menerapkan agen bukanlah `push` sekali jalan. Ini adalah sebuah siklus, dan sangat mirip dengan siklus rilis perangkat lunak karena memang itulah prosesnya.

```mermaid
flowchart LR
    Create[Create / Author] --> Version[Version]
    Version --> Evaluate[Evaluate offline]
    Evaluate -->|passes gate| Deploy[Deploy hosted]
    Evaluate -->|fails gate| Create
    Deploy --> Observe[Observe online]
    Observe --> Improve[Collect failures]
    Improve --> Create
    Deploy --> Retire[Retire old version]
```

Gagasan utamanya, yang dilanjutkan dari [Pelajaran 10](../10-ai-agents-production/README.md): **evaluasi offline adalah gerbang, bukan hal yang dipikirkan belakangan.** Versi agen baru tidak dirilis kecuali memenuhi ambang evaluasi Anda. Observabilitas online kemudian memasukkan kegagalan dunia nyata kembali ke set pengujian offline Anda. Itulah keseluruhan siklusnya.

## Strategi Penskalaan

Penskalaan agen berbeda dari penskalaan API web tanpa status, karena setiap permintaan dapat memicu beberapa panggilan model dan alat yang mahal. Empat teknik berikut menangani sebagian besar beban.

**Penanganan permintaan tanpa status.** Jangan menyimpan status per pengguna di memori proses Anda. Simpan thread percakapan di penyimpanan thread Foundry atau layanan memori agar instans mana pun dapat menangani permintaan apa pun. Inilah yang memungkinkan Anda melakukan penskalaan horizontal — tambahkan instans, tanpa sesi yang melekat.

**Perutean model.** Tidak semua permintaan membutuhkan model Anda yang paling mumpuni (dan paling mahal). Arahkan permintaan sederhana — klasifikasi maksud, jawaban faktual singkat — ke model kecil yang cepat, dan gunakan model besar hanya untuk penalaran yang benar-benar diperlukan. **Model Router** Foundry dapat melakukannya untuk Anda, atau Anda dapat menerapkan pengklasifikasi ringan sendiri. Anda akan membuat versi DIY di lab.

**Penyimpanan respons dalam cache.** Banyak kueri dukungan hampir sama ("bagaimana cara mengatur ulang kata sandi saya?"). Simpan jawaban atas pertanyaan umum dalam cache dan berikan jawaban tersebut tanpa memanggil model sama sekali. Bahkan tingkat cache hit yang sederhana dapat mengurangi biaya dan latensi secara berarti.

**Konkurensi dan tekanan balik.** Penyedia model memiliki batas laju. Batasi konkurensi, gunakan percobaan ulang dengan jeda eksponensial, dan tangani kegagalan dengan baik (respons "kami sedang menanganinya" yang masuk antrean lebih baik daripada 500).

```mermaid
flowchart LR
    Q[User query] --> C{Cache hit?}
    C -->|yes| R[Return cached answer]
    C -->|no| Router{Complexity?}
    Router -->|simple| SLM[Small model]
    Router -->|complex| LLM[Large model]
    SLM --> Out[Response]
    LLM --> Out
    Out --> Store[Cache + trace]
```

## Observabilitas dalam Produksi

Anda tidak dapat mengoperasikan sesuatu yang tidak dapat Anda lihat. Seperti yang dibahas di Pelajaran 10, Microsoft Agent Framework menghasilkan jejak **OpenTelemetry** secara native — setiap panggilan model, pemanggilan alat, dan langkah orkestrasi menjadi sebuah span. Dalam produksi, Anda mengekspor span tersebut ke Microsoft Foundry (atau backend apa pun yang kompatibel dengan OTel) agar dapat:

- Melacak satu keluhan pelanggan secara menyeluruh melalui setiap panggilan model dan alat.
- Memantau latensi p50/p95 dan biaya per permintaan dari waktu ke waktu.
- Memberi peringatan saat terjadi lonjakan tingkat kesalahan dan anomali biaya sebelum diketahui pengguna (atau tim keuangan) Anda.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribut seperti `customer.tier` dan `routed.model` mengubah tumpukan jejak menjadi pertanyaan yang dapat dijawab ("apakah pelanggan perusahaan terlalu sering diarahkan ke model kecil?").

## Optimalisasi Biaya

Biaya agen produksi didominasi oleh token. Tiga tuas, menurut dampaknya:

1. **Sesuaikan ukuran model.** Model kecil yang lolos gerbang evaluasi Anda hampir selalu lebih murah daripada model besar yang juga lolos. Gunakan evaluasi untuk *membuktikan* bahwa model kecil sudah cukup baik alih-alih memilih model terbesar secara default karena kehati-hatian.
2. **Lakukan perutean berdasarkan kompleksitas.** Seperti di atas — bayar harga model besar hanya untuk permintaan yang membutuhkan penalaran model besar.
3. **Gunakan cache secara agresif.** Panggilan model termurah adalah panggilan yang tidak pernah Anda lakukan.

Gerbang evaluasi dan pengendalian biaya adalah disiplin yang sama dilihat dari dua sudut: evaluasi memberi tahu Anda *batas bawah kualitas*, sedangkan perutean dan penyimpanan dalam cache menjaga *biaya* Anda sedekat mungkin dengan batas tersebut.

## Pertimbangan Penerapan Perusahaan

**Tata kelola.** Hosted Agents mewarisi RBAC, keamanan konten, dan pencatatan audit Foundry. Berikan setiap agen identitas terkelola dengan hak akses minimum yang dibutuhkannya — akses hanya-baca ke basis pengetahuan, akses terbatas ke API tiket, dan tidak lebih dari itu.

**Keterlibatan manusia.** Beberapa tindakan terlalu berdampak untuk sepenuhnya diotomatiskan — mengeluarkan pengembalian dana, menghapus akun, mengeskalasi ke tim hukum. Microsoft Agent Framework mendukung alat **yang memerlukan persetujuan**: agen mengusulkan tindakan, eksekusi dijeda, manusia menyetujui atau menolak, lalu alur kerja dilanjutkan. Anda telah melihat mekanismenya di [Pelajaran 6](../06-building-trustworthy-agents/README.md); di sini Anda menerapkannya.

**MCP dalam produksi.** [MCP](../11-agentic-protocols/README.md) memungkinkan agen Anda menggunakan alat eksternal melalui antarmuka standar. Dalam produksi, perlakukan setiap server MCP sebagai batas yang tidak tepercaya: tetapkan versi server, jalankan dengan identitas terbatas, validasi hasilnya, dan jangan pernah membuka rahasia untuknya. Server MCP adalah dependensi, dan dependensi perlu diperbarui, diaudit, serta dibatasi lajunya.

```mermaid
flowchart TB
    subgraph Dev[Development Architecture]
        D1[Notebook] --> D2[Agent Framework]
        D2 --> D3[Model Provider]
        D2 --> D4[Local tools]
    end
    subgraph Deploy[Deployment Architecture]
        E1[CI pipeline] --> E2[Evaluation gate]
        E2 -->|pass| E3[Foundry Agent Service]
        E3 --> E4[Versioned hosted agent]
    end
    subgraph Run[Runtime Architecture]
        F1[Client app] --> F2[Hosted agent]
        F2 --> F3[Model Router]
        F2 --> F4[Azure AI Search RAG]
        F2 --> F5[Memory service]
        F2 --> F6[MCP tools]
        F2 --> F7[OTel -> Foundry tracing]
        F2 --> F8[Human approval]
    end
```

Ketiga diagram tersebut — pengembangan, penerapan, runtime — menunjukkan agen yang sama pada tiga tahap kehidupannya. Lab berikut akan memandu Anda membuatnya.

## Lab Langsung: Agen Dukungan Pelanggan Siap Produksi

Buka [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) dan kerjakan dari awal hingga akhir. Anda akan merakit **agen dukungan pelanggan Contoso** dengan setiap aspek produksi yang telah terhubung:

1. **Pemanggilan alat** — mencari status pesanan dan membuka tiket dukungan.
2. **RAG** — menjawab pertanyaan kebijakan dari basis pengetahuan (Azure AI Search, dengan fallback dalam memori agar notebook dapat berjalan tanpa sumber daya Search).
3. **Memori** — mengingat pelanggan di sepanjang giliran percakapan.
4. **Perutean model** — pengklasifikasi kompleksitas mengarahkan setiap permintaan ke model kecil atau besar.
5. **Penyimpanan respons dalam cache** — pertanyaan berulang dijawab dari cache.
6. **Persetujuan manusia** — pengembalian dana di atas ambang batas akan dijeda untuk mendapatkan persetujuan manusia.
7. **Alur evaluasi** — set pengujian offline kecil menilai agen dan berfungsi sebagai gerbang rilis.
8. **Observabilitas** — pelacakan OpenTelemetry di sekitar setiap permintaan.

### Panduan

Notebook diatur sedemikian rupa sehingga setiap aspek produksi merupakan bagian mandiri yang dapat dijalankan. Intinya adalah penangan permintaan yang menggabungkan perutean dan penyimpanan dalam cache:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-5-nano" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Berikut tampilan gerbang evaluasi yang melindungi rilis:

```python
async def evaluation_gate(agent, test_cases, threshold: float = 0.8) -> bool:
    passed = 0
    for case in test_cases:
        result = await agent.run(case["input"])
        if score_response(result.text, case["expected"]) >= 0.8:
            passed += 1
    pass_rate = passed / len(test_cases)
    print(f"Evaluation pass rate: {pass_rate:.0%} (gate: {threshold:.0%})")
    return pass_rate >= threshold  # only deploy if the gate passes
```

Baca setiap baris — notebook sengaja menjaga mekanisme dasar tetap sederhana agar tidak ada yang tersembunyi di balik pemanggilan framework.

## Memvalidasi Agen yang Diterapkan dengan Uji Smoke

Gerbang evaluasi di atas berjalan *secara offline* terhadap objek agen Anda. Setelah agen diterapkan sebagai Hosted Agent, Anda memerlukan satu pemeriksaan lagi yang bahkan lebih murah: **apakah endpoint yang diterapkan benar-benar memberikan respons?**

Men-deploy dengan "sukses" hanya membuktikan bahwa control plane menerima definisi — bukan membuktikan bahwa agen merespons. Dependensi yang hilang, perutean model yang keliru, atau koneksi yang kedaluwarsa dapat membuat deployment tampak berhasil tetapi tidak mengembalikan apa pun. **Uji asap** mendeteksi masalah tersebut dalam hitungan detik, pada setiap deployment, tanpa biaya evaluasi penuh.

Repositori ini menyediakan pipeline uji asap siap pakai yang dibangun menggunakan GitHub Action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) berisi prompt dan pernyataan untuk agen dukungan Contoso (jawaban kebijakan yang berlandaskan sumber, pencarian pesanan, tetap sesuai topik, dan kesinambungan utas dalam beberapa giliran). Katalog untuk agen pelajaran lainnya tersedia di sampingnya — lihat [`tests/README.md`](../tests/README.md).
- **Alur kerja** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) masuk dengan Azure OIDC dan mengirim POST setiap prompt ke endpoint Responses agen, lalu menggagalkan pekerjaan jika ada pernyataan yang tidak terpenuhi.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Jalankan dari tab **Actions** setelah agen Anda di-deploy, dengan memberikan endpoint proyek Foundry dan nama agen. Identitas terfederasi memanggil endpoint tanpa mengubah agen: berikan peran **Foundry Agent Consumer** pada agen, atau pada proyek untuk menguji beberapa agen. Bayangkan lapisan-lapisan ini sebagai piramida: uji asap (dapat dijangkau dan merespons?) dijalankan pada setiap deployment, evaluasi offline (cukup baik untuk dirilis?) dijalankan sebelum promosi, dan evaluasi online (bagaimana kinerjanya di lingkungan nyata?) berjalan terus-menerus.

## Uji Pemahaman

Uji pemahaman Anda sebelum mengerjakan tugas.

**1. Kira-kira seberapa besar porsi "model" dalam agen produksi, dan apa sisanya?**

<details>
<summary>Jawaban</summary>

Model hanya sebagian kecil dari sistem — sering disebut sekitar 20%. Sisanya adalah kerangka operasional: hosting dan pembuatan versi, identitas dan RBAC, status yang dieksternalisasi, penanganan kegagalan, pelacakan biaya, evaluasi, dan kontrol human-in-the-loop. Beralih ke produksi pada dasarnya berarti membangun segala sesuatu *di sekitar* loop penalaran.
</details>

**2. Kapan Anda akan memilih Hosted Agent dibandingkan agen yang di-host oleh klien?**

<details>
<summary>Jawaban</summary>

Pilih Hosted Agent ketika Anda ingin tetap menggunakan framework dan loop penalaran sendiri, sementara Foundry mengelola hosting kontainer, endpoint, penskalaan, identitas, dan observabilitas. Anda tetap memelihara kode dan dependensi. Pilih agen yang di-host oleh klien ketika kode tersebut harus tetap berada dalam proses aplikasi Anda sendiri; pilih agen prompt ketika Anda juga ingin Foundry mengelola orkestrasi.
</details>

**3. Mengapa agen yang dapat diskalakan harus bersifat stateless dalam memori prosesnya sendiri?**

<details>
<summary>Jawaban</summary>

Agar instans mana pun dapat menangani permintaan apa pun, sehingga memungkinkan penskalaan horizontal tanpa sesi yang melekat. Status percakapan per pengguna dieksternalisasi ke penyimpanan thread atau layanan memori. Jika status berada di memori proses, Anda akan kehilangannya saat proses dimulai ulang dan tidak dapat mendistribusikan beban secara bebas.
</details>

**4. Masalah apa yang diatasi oleh perutean model, dan bagaimana kaitannya dengan evaluasi?**

<details>
<summary>Jawaban</summary>

Perutean mengirim permintaan sederhana ke model kecil yang murah dan cepat, serta mencadangkan model besar untuk penalaran yang memang diperlukan, sehingga mengendalikan latensi dan biaya. Hal ini berkaitan dengan evaluasi karena evaluasilah yang *membuktikan* bahwa model kecil cukup baik untuk jenis permintaan tertentu — perutean tanpa evaluasi hanyalah menebak.
</details>

**5. Apa itu "gerbang evaluasi" dan di mana posisinya dalam siklus hidup?**

<details>
<summary>Jawaban</summary>

Gerbang evaluasi menjalankan kumpulan pengujian offline terhadap versi agen baru dan memblokir deployment kecuali tingkat kelulusannya melampaui ambang batas. Letaknya di antara "versi" dan "deploy" dalam siklus hidup, sehingga menjadikan kualitas sebagai prasyarat rilis, bukan sesuatu yang diperiksa setelah peluncuran.
</details>

**6. Mengapa server MCP harus diperlakukan sebagai batas yang tidak tepercaya di lingkungan produksi?**

<details>
<summary>Jawaban</summary>

Karena server tersebut adalah dependensi eksternal yang dipanggil oleh agen Anda. Anda harus mengunci versinya, menjalankannya dengan identitas yang cakupannya terbatas, memvalidasi keluarannya, membatasi lajunya, dan tidak pernah mengekspos rahasia kepadanya — disiplin yang sama seperti saat menangani dependensi pihak ketiga lainnya. Keluarannya menjadi bagian dari penalaran agen Anda, sehingga kepercayaan yang tidak divalidasi merupakan risiko keamanan.
</details>

**7. Perubahan tunggal apa yang biasanya berdampak paling besar pada biaya agen produksi, dan mengapa?**

<details>
<summary>Jawaban</summary>

Memilih ukuran model yang tepat — menggunakan model terkecil yang tetap lulus gerbang evaluasi Anda. Biaya didominasi oleh token, dan model yang lebih kecil yang memenuhi standar kualitas hampir selalu lebih murah daripada model yang lebih besar. Caching dan perutean selanjutnya mengurangi biaya, tetapi memilih model dasar yang tepat memberikan dampak awal terbesar.
</details>

**8. Apa peran atribut span seperti `customer.tier` dan `routed.model` dalam observabilitas?**

<details>
<summary>Jawaban</summary>

Atribut tersebut mengubah trace mentah menjadi pertanyaan bisnis yang dapat dijawab. Tanpa atribut, Anda hanya memiliki deretan span; dengan atribut, Anda dapat bertanya "apakah pelanggan perusahaan terlalu sering diarahkan ke model kecil?" atau "model mana yang menangani permintaan kami yang paling lambat?" Atribut memungkinkan Anda memilah telemetri berdasarkan dimensi yang penting bagi operasi Anda.
</details>

## Tugas

Ambil agen dukungan pelanggan dari lab dan perkuat untuk skenario tertentu: **agen dukungan penagihan langganan untuk perusahaan SaaS.**

Kiriman Anda harus:

1. **Ganti alat-alatnya** dengan alat yang relevan untuk penagihan: `get_subscription_status`, `get_invoice`, dan `issue_credit` (kredit di atas $50 memerlukan persetujuan manusia).
2. **Tambahkan tiga dokumen RAG** yang membahas kebijakan pengembalian dana, siklus penagihan, dan kebijakan pembatalan perusahaan.
3. **Perluas set evaluasi** hingga setidaknya delapan kasus, termasuk setidaknya dua kasus yang *seharusnya* memicu jalur persetujuan manusia, dan pastikan gerbang evaluasi Anda lulus atau gagal dengan benar.
4. **Tambahkan satu laporan biaya**: setelah menjalankan sepuluh kueri campuran melalui agen, tampilkan jumlah kueri yang diarahkan ke model kecil, jumlah yang diarahkan ke model besar, dan jumlah yang dilayani dari cache.

Tulis paragraf singkat (dalam sel markdown) yang menjelaskan aturan perutean model yang Anda pilih dan bagaimana Anda akan memvalidasinya menggunakan lalu lintas nyata. Tidak ada satu jawaban yang benar — penilaian didasarkan pada apakah pertimbangan produksi saling terhubung secara koheren.

## Ringkasan

Dalam pelajaran ini, Anda memindahkan agen dari prototipe ke produksi dengan Microsoft Foundry:

- Peralihan ke produksi pada dasarnya berkaitan dengan **kerangka operasional** di sekitar model — hosting, identitas, status, penanganan kegagalan, biaya, kualitas, dan kepercayaan.
- Anda mempelajari tiga **pola deployment** — di-host oleh klien, Hosted Agents, dan Agent Workflows — serta kapan masing-masing sesuai.
- Anda menelusuri **siklus hidup agen**, ketika **evaluasi offline berperan sebagai gerbang rilis** dan observabilitas online memasukkan kembali kegagalan ke dalam set pengujian.
- Anda menerapkan **strategi penskalaan** — desain stateless, perutean model, caching, dan konkurensi terbatas — serta menghubungkannya dengan **optimalisasi biaya**.
- Anda menerapkan **kontrol perusahaan**: RBAC, persetujuan human-in-the-loop, dan integrasi MCP yang aman untuk produksi.
- Anda membangun **agen dukungan pelanggan siap produksi** yang menyatukan semua pertimbangan tersebut dalam kode yang dapat dijalankan.

Pelajaran berikutnya menempuh perjalanan yang berlawanan: alih-alih meningkatkan skala agen ke cloud, Anda akan membawanya *turun* ke satu mesin pengembang dan menjalankannya sepenuhnya secara lokal.

## Sumber Daya Tambahan

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Ikhtisar Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router di Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Pelajaran Sebelumnya

[Membangun Agen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

## Pelajaran Berikutnya

[Membuat Agen AI Lokal](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->