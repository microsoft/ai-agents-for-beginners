# Menerapkan Agen yang Dapat Diskalakan dengan Microsoft Foundry

![Menerapkan Agen yang Dapat Diskalakan](../../../translated_images/id/lesson-16-thumbnail.d78cace536bc5d50.webp)

Hingga sejauh ini dalam kursus, Anda telah membangun agen yang berjalan di laptop, di dalam notebook, dan dikendalikan oleh `az login` serta beberapa variabel lingkungan. Itulah cara yang tepat untuk belajar. Namun, bukan cara yang tepat untuk menjalankan agen yang diandalkan ribuan pelanggan pada pukul 3 pagi.

Pelajaran ini membahas kesenjangan antara "berfungsi di komputer saya" dan "berfungsi dengan andal dan terjangkau di lingkungan produksi." Kita menjembatani kesenjangan itu menggunakan **Microsoft Foundry** dan **Microsoft Foundry Agent Service**, dengan membangun agen dukungan pelanggan sungguhan yang memiliki alat, pengambilan informasi, memori, evaluasi, dan pemantauan.

## Pendahuluan

Pelajaran ini akan membahas:

- Perbedaan antara **agen prototipe** dan **agen yang di-deploy**, serta alasan bahwa transisi ini terutama berkaitan dengan segala hal *di sekitar* model.
- **Pola deployment** untuk agen: di-host di klien, di-host di layanan (Hosted Agents), dan diorkestrasi oleh alur kerja.
- Siklus hidup **agen** di Microsoft Foundry — membuat, memberi versi, men-deploy, mengevaluasi, mengamati, dan menghentikan.
- **Strategi penskalaan**: perutean model, caching, konkurensi, dan desain tanpa status.
- **Observabilitas** dengan OpenTelemetry dan pelacakan Foundry.
- **Pengoptimalan biaya** melalui pemilihan model, perutean, dan gerbang evaluasi.
- **Pertimbangan perusahaan**: tata kelola, persetujuan manusia, dan menjalankan server MCP dengan aman di lingkungan produksi.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Memilih pola deployment yang tepat untuk beban kerja agen tertentu.
- Men-deploy agen ke Microsoft Foundry Agent Service agar memiliki versi, dikelola, dan dapat diamati.
- Menginstrumentasikan agen untuk pelacakan dan menghubungkan alur evaluasi yang dijalankan sebelum setiap rilis.
- Menerapkan perutean model dan caching untuk mengendalikan latensi dan biaya dalam skala besar.
- Menambahkan gerbang persetujuan manusia untuk tindakan berisiko tinggi dan mengintegrasikan server MCP dengan cara yang aman untuk produksi.

## Prasyarat

Pelajaran ini mengasumsikan Anda telah menyelesaikan pelajaran sebelumnya dan memahami:

- Membangun agen dengan [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).
- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [RAG Agentik](../05-agentic-rag/README.md) (Pelajaran 5).
- [Memori Agen](../13-agent-memory/README.md) (Pelajaran 13) dan [Protokol Agentik / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Observabilitas dan Evaluasi](../10-ai-agents-production/README.md) (Pelajaran 10) — pelajaran ini dibangun langsung di atasnya.

Anda juga memerlukan:

- Langganan **Azure** dan sebuah **proyek Microsoft Foundry** dengan setidaknya satu model obrolan yang di-deploy.
- Azure **CLI** yang telah masuk ke direktori proyek, dengan peran **Foundry User** pada proyek tersebut. Ikuti [pemeriksaan penyiapan dan masuk kursus](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ dan paket-paket di repositori [`requirements.txt`](../../../requirements.txt).

Satu deployment dan data kebijakan dalam memori sudah cukup untuk seluruh notebook. Untuk mencoba dua tingkat perutean, tetapkan `AZURE_AI_SMALL_MODEL` dan `AZURE_AI_LARGE_MODEL` ke nama deployment sebenarnya di proyek yang sama, misalnya `gpt-6-luna` untuk tingkat kecil dan `gpt-5-mini` untuk tingkat besar. Periksa [jadwal penghentian model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) sebelum memilih. Untuk Azure AI Search opsional, berikan keduanya: `AZURE_SEARCH_SERVICE_ENDPOINT` serta kunci kueri hanya-baca di `AZURE_SEARCH_API_KEY`. Indeks yang ada (`contoso-policies`, atau `AZURE_SEARCH_INDEX_NAME`) harus berisi teks kebijakan yang dapat dicari dan mengembalikannya dalam `content` bidang yang dapat diambil. Notebook mengueri indeks; notebook tidak membuat atau mengisinya.

## Dari Prototipe ke Produksi: Apa yang Sebenarnya Berubah

Agen prototipe dan agen produksi memiliki loop inti yang sama — bernalar, memanggil alat, merespons. Yang berubah adalah segala sesuatu yang membungkus loop tersebut. Model mungkin hanya 20% dari agen produksi; 80% sisanya adalah kerangka operasional.

| Aspek | Prototipe | Produksi |
| --- | --- | --- |
| **Hosting** | Berjalan di notebook Anda | Berjalan sebagai layanan yang di-host, memiliki versi dan diluncurkan secara bertahap |
| **Identitas** | Token `az login` Anda | Identitas terkelola dengan RBAC terbatas |
| **Status** | Dalam memori, hilang saat dimulai ulang | Disimpan secara eksternal (penyimpanan thread, layanan memori) |
| **Kegagalan** | Anda melihat traceback | Percobaan ulang, fallback, antrean pesan gagal, peringatan |
| **Biaya** | "Hanya beberapa sen" | Dilacak per permintaan, diarahkan, di-cache, dianggarkan |
| **Kualitas** | Anda memeriksa hasilnya sekilas | Dievaluasi secara otomatis sebelum setiap rilis |
| **Kepercayaan** | Anda menyetujui setiap tindakan | Kebijakan + keterlibatan manusia untuk tindakan berisiko |

Ingatlah tabel ini. Setiap bagian di bawah berkaitan dengan salah satu baris ini.

## Pola Deployment Agen

Ada tiga pola yang akan Anda gunakan, sering kali secara kombinasi.

Sebelum memilih runtime produksi, bandingkan [jenis agen Microsoft secara sekilas di Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pilih agen prompt Foundry jika model, instruksi, dan alat sudah memadai, atau hosted agent jika Anda memerlukan framework, status, middleware, atau orkestrasi multiagen sendiri. Agen prompt dengan harness Microsoft Copilot (pratinjau) menambahkan pengelolaan berkas, alat, dan keterampilan multi-langkah, tetapi Microsoft tidak merekomendasikan pratinjau ini untuk beban kerja produksi. Harness adalah pilihan runtime untuk agen prompt, bukan jenis agen yang terpisah.

### 1. Agen yang Di-host di Klien

Objek agen berada di dalam proses aplikasi *Anda* . Kode Anda memanggil penyedia model secara langsung; loop penalaran berjalan di layanan Anda. Inilah yang dilakukan setiap pelajaran sebelumnya.

- **Gunakan jika** Anda memerlukan kendali penuh atas loop, middleware kustom, atau ingin menyematkan agen di dalam backend yang sudah ada.
- **Kompromi**: Anda sendiri yang bertanggung jawab atas penskalaan, status, dan ketahanan.

### 2. Hosted Agents (Foundry Agent Service)

Kemas kode dan framework agen Anda sendiri di dalam kontainer. Kode Anda mengelola loop penalaran dan orkestrasi; Foundry menjalankan kontainer serta menyediakan endpoint, identitas, penskalaan, dan observabilitas. Ini berbeda dari agen prompt, yang orkestrasinya juga dikelola Foundry.

- **Gunakan jika** Anda memerlukan framework, status, middleware, atau orkestrasi multiagen sendiri dengan hosting yang dikelola Foundry.
- **Kompromi**: Anda tetap memelihara logika dan dependensi agen, meskipun Foundry mengelola hosting.

### 3. Alur Kerja Agen

Beberapa agen (dan alat) disusun menjadi grafik dengan alur kendali yang eksplisit — langkah berurutan, percabangan, simpul persetujuan manusia, dan checkpoint persisten yang dapat dijeda dan dilanjutkan. Ini adalah kemampuan Microsoft Agent Framework **Workflows** yang diterapkan pada skala deployment.

- **Gunakan jika** satu tugas mencakup beberapa agen khusus atau memerlukan langkah persetujuan di tengah proses.
- **Kompromi**: lebih banyak komponen yang bergerak; memerlukan observabilitas tingkat orkestrasi.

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

Men-deploy agen bukanlah tindakan satu kali `push`. Ini adalah sebuah siklus, dan sangat mirip dengan siklus rilis perangkat lunak karena memang itulah yang terjadi.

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

Gagasan utamanya, yang diteruskan dari [Pelajaran 10](../10-ai-agents-production/README.md): **adalah evaluasi offline merupakan gerbang, bukan sesuatu yang dipikirkan belakangan.** Versi agen baru tidak dirilis kecuali berhasil melewati ambang evaluasi Anda. Observabilitas online kemudian memasukkan kegagalan di dunia nyata kembali ke kumpulan pengujian offline. Itulah keseluruhan siklusnya.

## Strategi Penskalaan

Penskalaan agen berbeda dari penskalaan API web tanpa status karena setiap permintaan dapat memicu beberapa panggilan model dan alat yang mahal. Empat teknik berikut menangani sebagian besar bebannya.

**Penanganan permintaan tanpa status.** Jangan simpan status per pengguna dalam memori proses Anda. Simpan thread percakapan di penyimpanan thread Foundry atau layanan memori agar instans mana pun dapat menangani permintaan apa pun. Inilah yang memungkinkan Anda melakukan penskalaan horizontal — menambah instans tanpa sesi yang melekat.

**Perutean model.** Tidak setiap permintaan memerlukan model Anda yang paling mumpuni (dan paling mahal) . Arahkan permintaan sederhana — klasifikasi maksud, jawaban faktual singkat — ke model kecil dan cepat, serta gunakan model besar hanya untuk penalaran yang benar-benar memerlukannya. Foundry **Model Router** dapat melakukannya untuk Anda, atau Anda dapat menerapkan pengklasifikasi ringan sendiri. Anda akan membangun versi buatan sendiri di lab.

**Caching respons.** Banyak pertanyaan dukungan hampir sama ("bagaimana cara mengatur ulang kata sandi saya?"). Cache jawaban untuk pertanyaan umum dan berikan tanpa memanggil model sama sekali. Bahkan tingkat cache hit yang moderat dapat mengurangi biaya dan latensi secara berarti.

**Konkurensi dan pengendalian arus balik.** Penyedia model memiliki batas laju. Batasi konkurensi, gunakan percobaan ulang dengan jeda eksponensial, dan tangani kegagalan dengan baik (respons "permintaan Anda sedang kami tangani" yang diantrekan lebih baik daripada kesalahan 500).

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

## Observabilitas di Lingkungan Produksi

Anda tidak dapat mengoperasikan sesuatu yang tidak dapat Anda lihat. Seperti dibahas di Pelajaran 10, Microsoft Agent Framework secara bawaan menghasilkan **OpenTelemetry** trace — setiap panggilan model, pemanggilan alat, dan langkah orkestrasi menjadi span. Di lingkungan produksi, Anda mengekspor span tersebut ke Microsoft Foundry (atau backend apa pun yang kompatibel dengan OTel) agar Anda dapat:

- Melacak satu keluhan pelanggan dari awal hingga akhir, mencakup setiap panggilan model dan alat.
- Memantau latensi p50/p95 dan biaya per permintaan dari waktu ke waktu.
- Memberi peringatan tentang lonjakan tingkat kesalahan dan anomali biaya sebelum pengguna (atau tim keuangan Anda) menyadarinya.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atribut seperti `customer.tier` dan `routed.model` mengubah kumpulan trace yang membingungkan menjadi pertanyaan yang dapat dijawab ("apakah pelanggan perusahaan terlalu sering diarahkan ke model kecil?").

## Pengoptimalan Biaya

Biaya agen produksi didominasi oleh token. Tiga tuas utama, menurut urutan dampaknya:

1. **Pilih ukuran model yang tepat.** Model kecil yang lolos gerbang evaluasi hampir selalu lebih murah daripada model besar yang juga lolos. Gunakan evaluasi untuk *membuktikan* bahwa model kecil sudah cukup baik, alih-alih memilih model terbesar sebagai pilihan bawaan karena berhati-hati.
2. **Rutekan berdasarkan kompleksitas.** Seperti di atas — bayar harga model besar hanya untuk permintaan yang memerlukan penalaran model besar.
3. **Terapkan caching secara agresif.** Pemanggilan model termurah adalah yang tidak pernah Anda lakukan.

Gerbang evaluasi dan pengendalian biaya adalah disiplin yang sama, dilihat dari dua sudut: evaluasi memberi tahu Anda *batas minimum kualitas*, sedangkan perutean dan caching menjaga biaya Anda sedekat mungkin dengan *batas minimum* tersebut.

## Pertimbangan Deployment Perusahaan

**Tata kelola.** Hosted Agents mewarisi RBAC, keamanan konten, dan pencatatan audit Foundry. Berikan setiap agen identitas terkelola dengan hak akses minimum yang dibutuhkan — akses hanya-baca ke basis pengetahuan, akses terbatas ke API sistem tiket, dan tidak lebih dari itu.

**Keterlibatan manusia.** Beberapa tindakan terlalu berdampak untuk sepenuhnya diotomatisasi — memberikan pengembalian dana, menghapus akun, mengeskalasi ke tim hukum. Microsoft Agent Framework mendukung alat yang **memerlukan persetujuan** : agen mengusulkan tindakan, eksekusi dijeda, manusia menyetujui atau menolak, lalu alur kerja dilanjutkan. Anda telah melihat mekanismenya di [Pelajaran 6](../06-building-trustworthy-agents/README.md); di sini Anda men-deploy-nya.

**MCP di lingkungan produksi.** [MCP](../11-agentic-protocols/README.md) memungkinkan agen Anda menggunakan alat eksternal melalui antarmuka standar. Di lingkungan produksi, perlakukan setiap server MCP sebagai batas yang tidak tepercaya: kunci versi server, jalankan dengan identitas terbatas, validasi keluarannya, dan jangan pernah mengekspos rahasia kepadanya. Server MCP adalah dependensi, dan dependensi perlu ditambal, diaudit, serta dibatasi laju penggunaannya.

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

Ketiga diagram itu — pengembangan, deployment, runtime — menunjukkan agen yang sama pada tiga tahap kehidupannya. Lab berikut akan memandu Anda membangunnya.

## Lab Praktik: Agen Dukungan Pelanggan Siap Produksi

Buka [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) dan kerjakan dari awal hingga akhir. Anda akan merakit **agen dukungan pelanggan Contoso** dengan setiap kebutuhan produksi sudah terhubung:

1. **Pemanggilan alat** — memeriksa status pesanan dan membuka tiket dukungan.
2. **RAG** — menjawab pertanyaan kebijakan dari basis pengetahuan (Azure AI Search, dengan fallback dalam memori agar notebook dapat dijalankan tanpa sumber daya Search).
3. **Memori** — mengingat pelanggan selama percakapan berlangsung.
4. **Perutean model** — pengklasifikasi kompleksitas mengarahkan setiap permintaan ke model kecil atau besar.
5. **Caching respons** — pertanyaan berulang dijawab dari cache.
6. **Persetujuan manusia** — setiap pengembalian dana dijeda untuk menunggu keputusan, dan pengembalian dana di atas ambang batas memerlukan persetujuan seseorang.
7. **Alur evaluasi** — kumpulan pengujian offline kecil memberi skor pada agen dan bertindak sebagai gerbang rilis.
8. **Observabilitas** — pelacakan OpenTelemetry di sekitar setiap permintaan.

### Panduan

Notebook disusun sehingga setiap kebutuhan produksi menjadi bagian mandiri yang dapat dijalankan. Intinya adalah penangan permintaan yang menggabungkan perutean dan caching:

```python
async def handle_support_request(query: str, customer_id: str) -> str:
    # 1. Serve from cache when we can.
    cached = response_cache.get(normalize(query))
    if cached:
        return cached

    # 2. Route by complexity to control cost.
    model = "gpt-6-luna" if is_simple(query) else "gpt-5-mini"

    # 3. Run the agent inside a trace span for observability.
    with tracer.start_as_current_span("support_request") as span:
        span.set_attribute("routed.model", model)
        span.set_attribute("customer.id", customer_id)
        response = await support_agent.run(query, model=model)

    # 4. Cache and return.
    response_cache.set(normalize(query), response.text)
    return response.text
```

Gerbang evaluasi yang melindungi rilis terlihat seperti ini:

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

Baca setiap baris — notebook sengaja menjaga mekanisme dasarnya tetap sederhana agar tidak ada yang tersembunyi di balik pemanggilan framework.

## Memvalidasi Agen yang Telah Dideploy dengan Pengujian Smoke

Gerbang evaluasi di atas berjalan *secara offline* terhadap objek agen Anda. Setelah agen dideploy sebagai Hosted Agent, Anda memerlukan satu pemeriksaan lagi yang bahkan lebih murah: **apakah endpoint yang telah dideploy benar-benar merespons?**

Deployment yang "berhasil" hanya membuktikan bahwa control plane menerima definisinya — bukan bahwa agen merespons. Dependensi yang hilang, perutean model yang keliru, atau koneksi yang kedaluwarsa dapat membuat deployment tampak berhasil, tetapi tidak mengembalikan apa pun. Sebuah **pengujian smoke** mendeteksi masalah itu dalam hitungan detik, pada setiap deployment, tanpa biaya evaluasi penuh.

Repositori ini menyediakan pipeline pengujian smoke siap pakai yang dibuat dengan [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) berisi prompt dan asersi untuk agen dukungan Contoso (jawaban kebijakan yang berlandaskan sumber, pencarian pesanan, tetap sesuai topik, dan kesinambungan percakapan multi-giliran). Katalog untuk agen pelajaran lainnya tersedia di sebelahnya — lihat [`tests/README.md`](../tests/README.md).
- **Alur kerja** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) masuk dengan Azure OIDC dan mengirim POST setiap prompt ke endpoint Responses agen, lalu menggagalkan tugas jika ada asersi yang tidak terpenuhi.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Jalankan dari tab **Tindakan** setelah agen Anda dideploy, dengan memberikan endpoint proyek Foundry dan nama agen. Identitas federasi memanggil endpoint tanpa mengubah agen: berikan peran **Foundry Agent Consumer** pada agen, atau pada proyek untuk menguji beberapa agen. Bayangkan lapisan-lapisan ini sebagai piramida: pengujian smoke memeriksa (dapat dijangkau dan merespons?) dijalankan pada setiap deployment, evaluasi offline memeriksa (cukup baik untuk dirilis?) dijalankan sebelum promosi, dan evaluasi online memeriksa (bagaimana kinerjanya dalam penggunaan nyata?) dijalankan terus-menerus.

## Uji Pemahaman

Uji pemahaman Anda sebelum mengerjakan tugas.

**1. Kira-kira seberapa besar bagian "model" dalam agen produksi, dan apa saja sisanya?**

<details>
<summary>Jawaban</summary>

Model hanyalah sebagian kecil dari sistem — sering disebut sekitar 20%. Sisanya adalah kerangka operasional: hosting dan pembuatan versi, identitas dan RBAC, status eksternal, penanganan kegagalan, pelacakan biaya, evaluasi, serta kontrol dengan keterlibatan manusia. Beralih ke produksi sebagian besar berarti membangun semua hal *di sekitar* siklus penalaran.
</details>

**2. Kapan Anda sebaiknya memilih Hosted Agent daripada agen yang dihosting klien?**

<details>
<summary>Jawaban</summary>

Pilih Hosted Agent jika Anda ingin tetap menggunakan kerangka kerja dan siklus penalaran sendiri, sementara Foundry mengelola hosting kontainer, endpoint, penskalaan, identitas, dan observabilitas. Anda tetap memelihara kode dan dependensi. Pilih agen yang dihosting klien jika kode tersebut harus tetap berada dalam proses aplikasi Anda sendiri; pilih agen prompt jika Anda ingin Foundry juga mengelola orkestrasi.
</details>

**3. Mengapa agen yang dapat diskalakan harus bersifat stateless dalam memori prosesnya sendiri?**

<details>
<summary>Jawaban</summary>

Agar instans mana pun dapat menangani permintaan apa pun, sehingga penskalaan horizontal dapat dilakukan tanpa sesi yang melekat pada instans tertentu. Status percakapan per pengguna disimpan secara eksternal di penyimpanan thread atau layanan memori. Jika status berada di memori proses, status itu akan hilang saat proses dimulai ulang dan beban tidak dapat didistribusikan secara bebas.
</details>

**4. Masalah apa yang diatasi oleh perutean model, dan apa kaitannya dengan evaluasi?**

<details>
<summary>Jawaban</summary>

Perutean mengirim permintaan sederhana ke model kecil, murah, dan cepat, serta mencadangkan model besar untuk penalaran yang benar-benar dibutuhkan, sehingga latensi dan biaya dapat dikendalikan. Kaitannya dengan evaluasi adalah bahwa evaluasi *membuktikan* model kecil cukup baik untuk kelas permintaan tertentu — perutean tanpa evaluasi hanyalah tebakan.
</details>

**5. Apa itu "gerbang evaluasi" dan di mana letaknya dalam siklus hidup?**

<details>
<summary>Jawaban</summary>

Gerbang evaluasi menjalankan kumpulan pengujian offline terhadap versi agen baru dan memblokir deployment kecuali tingkat kelulusannya melampaui ambang batas. Gerbang ini berada di antara "versi" dan "deployment" dalam siklus hidup, sehingga kualitas menjadi prasyarat rilis, bukan sesuatu yang baru diperiksa setelah peluncuran.
</details>

**6. Mengapa server MCP harus diperlakukan sebagai batas yang tidak tepercaya di lingkungan produksi?**

<details>
<summary>Jawaban</summary>

Karena server tersebut adalah dependensi eksternal yang dipanggil oleh agen Anda. Versinya harus dikunci, dijalankan dengan identitas yang cakupannya terbatas, keluarannya divalidasi, laju permintaannya dibatasi, dan rahasia tidak boleh dibagikan kepadanya — sama seperti disiplin yang diterapkan pada dependensi pihak ketiga mana pun. Keluarannya masuk ke penalaran agen, sehingga kepercayaan tanpa validasi merupakan risiko keamanan.
</details>

**7. Perubahan tunggal apa yang biasanya berdampak paling besar terhadap biaya agen produksi, dan mengapa?**

<details>
<summary>Jawaban</summary>

Menyesuaikan ukuran model — menggunakan model terkecil yang tetap lolos gerbang evaluasi Anda. Biaya didominasi oleh token, dan model yang lebih kecil tetapi memenuhi ambang kualitas hampir selalu lebih murah daripada model yang lebih besar. Caching dan perutean selanjutnya mengurangi biaya, tetapi memilih model dasar yang tepat memberikan dampak awal terbesar.
</details>

**8. Apa peran atribut rentang seperti `customer.tier` dan `routed.model` dalam observabilitas?**

<details>
<summary>Jawaban</summary>

Atribut tersebut mengubah trace mentah menjadi pertanyaan bisnis yang dapat dijawab. Tanpa atribut, Anda hanya melihat deretan rentang; dengan atribut, Anda dapat bertanya "apakah pelanggan perusahaan terlalu sering diarahkan ke model kecil?" atau "model mana yang menangani permintaan paling lambat?" Atribut memungkinkan Anda mengelompokkan telemetri berdasarkan dimensi yang penting bagi operasi Anda.
</details>

## Tugas

Ambil agen dukungan pelanggan dari lab dan perkuat untuk skenario tertentu: **agen dukungan penagihan langganan untuk perusahaan SaaS.**

Hasil kerja Anda harus:

1. **Ganti alat-alatnya** dengan alat yang relevan untuk penagihan: `get_subscription_status`, `get_invoice`, dan `issue_credit` (kredit di atas $50 memerlukan persetujuan manusia).
2. **Tambahkan tiga dokumen RAG** yang mencakup kebijakan pengembalian dana, siklus penagihan, dan kebijakan pembatalan perusahaan.
3. **Perluas kumpulan evaluasi** menjadi sedikitnya delapan kasus, termasuk sedikitnya dua kasus yang *seharusnya* memicu alur persetujuan manusia, lalu pastikan gerbang evaluasi Anda meluluskan atau menggagalkannya dengan benar.
4. **Tambahkan satu laporan biaya**: setelah menjalankan sepuluh kueri campuran melalui agen, tampilkan jumlah kueri yang diarahkan ke model kecil, model besar, dan yang dilayani dari cache.

Tulis paragraf singkat (dalam sel markdown) yang menjelaskan aturan perutean model yang Anda pilih dan cara memvalidasinya dengan lalu lintas nyata. Tidak ada satu jawaban yang benar — penilaian didasarkan pada apakah berbagai pertimbangan produksi dirangkai secara koheren.

## Ringkasan

Dalam pelajaran ini, Anda membawa agen dari prototipe ke produksi dengan Microsoft Foundry:

- Lompatan ke produksi sebagian besar berkaitan dengan **kerangka operasional** di sekitar model — hosting, identitas, status, penanganan kegagalan, biaya, kualitas, dan kepercayaan.
- Anda mempelajari tiga **pola deployment** — dihosting klien, Hosted Agents, dan Agent Workflows — serta kapan masing-masing sesuai digunakan.
- Anda menelusuri **siklus hidup agen**, yang di dalamnya evaluasi offline **berperan sebagai gerbang rilis** dan observabilitas online memasukkan kembali kegagalan ke kumpulan pengujian.
- Anda menerapkan **strategi penskalaan** — desain stateless, perutean model, caching, dan konkurensi terbatas — serta mengaitkannya dengan **optimalisasi biaya**.
- Anda menerapkan **kontrol perusahaan**: RBAC, persetujuan dengan keterlibatan manusia, dan integrasi MCP yang aman untuk produksi.
- Anda membangun **agen dukungan pelanggan siap produksi** yang menyatukan semua pertimbangan ini dalam kode yang dapat dijalankan.

Pelajaran berikutnya menempuh perjalanan sebaliknya: alih-alih meningkatkan skala agen ke cloud, Anda akan membawanya *turun* ke satu mesin pengembang dan menjalankannya sepenuhnya secara lokal.

## Sumber Daya Tambahan

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Ikhtisar Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router di Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Siap diluncurkan?

Anda telah mempelajari kerangka operasional di sekitar agen produksi: pola deployment, gerbang evaluasi, observabilitas, kontrol biaya, dan perlindungan perusahaan. Pelajaran 17 dan 18 melanjutkan kursus ini dengan agen lokal dan keamanan agen. Untuk mempelajari perjalanan produksi menyeluruh terpisah yang menyatukan praktik-praktik ini pada satu agen, lihat:

**[Membangun Agen AI dari Nol hingga Siap Produksi](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** dirancang untuk diikuti secara berurutan dengan menggunakan satu contoh: **agen orientasi pengembang**. Agen tersebut dibawa melalui seluruh siklus hidup:

- **Rancang**, lalu **bangun** dengan Microsoft Agent Framework.
- **Evaluasi** di Microsoft Foundry, menggunakan gagasan gerbang rilis yang sama seperti dalam pelajaran ini.
- **Deploy** sebagai agen yang dihosting dan siapkan untuk produksi: tata kelola, memori, perangkat melalui MCP, dan A2A.

Kursus ini menghubungkan berbagai pertimbangan produksi yang dibahas di sini melalui seluruh siklus hidup satu agen.

## Pelajaran Sebelumnya

[Membangun Agen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

## Pelajaran Berikutnya

[Membuat Agen AI Lokal](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->