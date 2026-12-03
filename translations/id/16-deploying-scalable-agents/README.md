# Menerapkan Agen Skala Besar dengan Microsoft Foundry

![Menerapkan Agen Skala Besar](../../../translated_images/id/lesson-16-thumbnail.d78cace536bc5d50.webp)

Sampai titik ini dalam kursus, Anda telah membangun agen yang berjalan di laptop Anda, di dalam notebook, digerakkan oleh `az login` dan beberapa variabel lingkungan. Itulah cara yang tepat untuk belajar. Namun, itu bukan cara yang tepat untuk menjalankan agen yang ribuan pelanggan andalkan pada pukul 3 pagi.

Pelajaran ini tentang kesenjangan antara "berfungsi di mesin saya" dan "berfungsi, dengan andal dan terjangkau, di produksi." Kita menutup kesenjangan itu menggunakan **Microsoft Foundry** dan **Microsoft Foundry Agent Service**, dan kita melakukannya dengan membangun agen dukungan pelanggan nyata yang memiliki alat, pengambilan, memori, evaluasi, dan pemantauan.

## Pendahuluan

Pelajaran ini akan membahas:

- Perbedaan antara **agen prototipe** dan **agen yang diterapkan**, dan mengapa transisi ini sebagian besar tentang segala sesuatu *di sekitar* model.
- **Pola penerapan** untuk agen: di-host oleh klien, di-host layanan (Hosted Agents), dan diorkestrasikan alur kerja.
- **Siklus hidup agen** di Microsoft Foundry — buat, versi, terapkan, evaluasi, amati, hentikan.
- **Strategi penskalaan**: pengalihan model, caching, konkurensi, dan desain tanpa status.
- **Observabilitas** dengan OpenTelemetry dan pelacakan Foundry.
- **Optimasi biaya** melalui pemilihan model, pengalihan, dan gerbang evaluasi.
- **Pertimbangan enterprise**: tata kelola, persetujuan manusia, dan menjalankan server MCP dengan aman di produksi.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Memilih pola penerapan yang tepat untuk beban kerja agen tertentu.
- Menerapkan agen ke Microsoft Foundry Agent Service sehingga versi, tata kelola, dan observabilitas terjaga.
- Menginstrumentasikan agen untuk pelacakan dan menghubungkan pipeline evaluasi yang berjalan sebelum setiap rilis.
- Menerapkan pengalihan model dan caching untuk menjaga latensi dan biaya terkendali dalam skala besar.
- Menambahkan gerbang persetujuan manusia untuk tindakan berisiko tinggi dan mengintegrasikan server MCP dengan cara yang aman di produksi.

## Prasyarat

Pelajaran ini mengasumsikan Anda telah menyelesaikan pelajaran sebelumnya dan nyaman dengan:

- Membangun agen dengan [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).
- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [Agentic RAG](../05-agentic-rag/README.md) (Pelajaran 5).
- [Memori Agen](../13-agent-memory/README.md) (Pelajaran 13) dan [Protokol Agentik / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Observabilitas dan Evaluasi](../10-ai-agents-production/README.md) (Pelajaran 10) — pelajaran ini membangun langsung dari itu.

Anda juga akan membutuhkan:

- **Langganan Azure** dan **proyek Microsoft Foundry** dengan setidaknya satu model chat yang telah diterapkan.
- **Azure CLI** yang sudah diautentikasi (`az login`).
- Python 3.12+ dan paket di repositori [`requirements.txt`](../../../requirements.txt).

## Dari Prototipe ke Produksi: Apa yang Sebenarnya Berubah

Agen prototipe dan agen produksi berbagi loop inti yang sama — berpikir, memanggil alat, merespons. Yang berubah adalah segala sesuatu yang membungkus loop itu. Model mungkin sekitar 20% dari agen produksi; sisanya 80% adalah kerangka operasional.

| Perhatian | Prototipe | Produksi |
| --- | --- | --- |
| **Hosting** | Berjalan di notebook Anda | Berjalan sebagai layanan hosting, dengan versi dan rollout |
| **Identitas** | Token `az login` Anda | Identitas terkelola dengan RBAC yang terbatas |
| **Status** | Dalam memori, hilang saat restart | Diexternalisasi (thread store, layanan memori) |
| **Gagal** | Anda melihat traceback | Percobaan ulang, fallback, dead-letter, peringatan |
| **Biaya** | "Hanya beberapa sen" | Dilacak per permintaan, dialihkan, dicache, dianggarkan |
| **Kualitas** | Anda menilai keluaran secara manual | Dievaluasi secara otomatis sebelum setiap rilis |
| **Kepercayaan** | Anda menyetujui setiap tindakan | Kebijakan + human-in-the-loop untuk tindakan berisiko |

Ingatlah tabel ini. Setiap bagian di bawah ini sesuai dengan salah satu baris tersebut.

## Pola Penerapan Agen

Ada tiga pola yang akan Anda gunakan, sering kali secara kombinasi.

Sebelum memilih runtime produksi, bandingkan [tipe agen Microsoft secara sekilas di Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pilih agen prompt Foundry ketika model, instruksi, dan alat sudah cukup, atau agen hosting ketika Anda membutuhkan framework sendiri, status, middleware, atau orkestrasi multi-agen. Agen prompt dengan harness Microsoft Copilot (pratinjau) menambahkan pekerjaan berjenjang dikelola file, alat, dan keterampilan, tetapi Microsoft tidak merekomendasikan pratinjau ini untuk beban kerja produksi. Harness adalah pilihan runtime untuk agen prompt, bukan tipe agen terpisah.

### 1. Agen di-host oleh Klien

Objek agen hidup di dalam proses aplikasi *Anda*. Kode Anda memanggil penyedia model secara langsung; loop penalaran berjalan di layanan Anda. Inilah yang dilakukan setiap pelajaran sebelumnya.

- **Gunakan ketika** Anda memerlukan kendali penuh atas loop, middleware kustom, atau Anda menyematkan agen di backend yang sudah ada.
- **Tukar tukar**: Anda bertanggung jawab atas penskalaan, status, dan ketahanan sendiri.

### 2. Agen Hosting (Foundry Agent Service)

Kemasi kode dan framework agen Anda dalam wadah. Kode Anda menguasai loop penalaran dan orkestrasi; Foundry menjalankan wadah dan menyediakan endpoint, identitas, penskalaan, dan observabelitas. Ini berbeda dari agen prompt, di mana orkestrasi juga dimiliki Foundry.

- **Gunakan ketika** Anda memerlukan framework, status, middleware, atau orkestrasi multi-agen dengan hosting yang dikelola Foundry.
- **Tukar tukar**: Anda tetap memelihara logika dan dependensi agen Anda, meskipun Foundry mengelola hosting.

### 3. Alur Kerja Agen

Beberapa agen (dan alat) disusun menjadi grafik dengan alur kontrol eksplisit — langkah berurutan, percabangan, node persetujuan manusia, dan checkpoint tahan lama yang bisa berhenti dan dilanjutkan. Ini adalah kapabilitas **Workflows** Microsoft Agent Framework yang diterapkan dalam skala penerapan.

- **Gunakan ketika** satu tugas melibatkan beberapa agen khusus atau memerlukan langkah persetujuan di tengah.
- **Tukar tukar**: lebih banyak komponen bergerak; memerlukan observabilitas tingkat orkestrasi.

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

Menerapkan agen bukanlah satu kali `push`. Ini adalah sebuah loop, dan tampaknya sangat mirip dengan siklus rilis perangkat lunak karena memang itulah itu.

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

Ide utamanya, yang dibawa dari [Pelajaran 10](../10-ai-agents-production/README.md): **evaluasi offline adalah gerbang, bukan pemikiran belakangan.** Versi agen baru tidak dikirim kecuali lolos ambang evaluasi Anda. Observabilitas online kemudian memasukkan kegagalan dunia nyata kembali ke set pengujian offline Anda. Itu adalah keseluruhan loop.

## Strategi Penskalaan

Menskala agen berbeda dari menskala API web tanpa status, karena setiap permintaan dapat memicu beberapa panggilan model dan alat yang mahal. Empat teknik membawa sebagian besar beban.

**Penanganan permintaan tanpa status.** Jangan menyimpan status per pengguna dalam memori proses Anda. Simpan percakapan di Foundry thread store atau layanan memori agar setiap instance bisa menangani permintaan apa pun. Ini memungkinkan penskalaan horizontal — tambah instance, tanpa sesi lengket.

**Pengalihan model.** Tidak setiap permintaan memerlukan model paling kuat (dan paling mahal) Anda. Alihkan permintaan sederhana — klasifikasi niat, jawaban fakta pendek — ke model kecil dan cepat, dan cadangkan model besar untuk penalaran sejati. **Model Router** Foundry dapat melakukan ini untuk Anda, atau Anda dapat membuat pengklasifikasi ringan sendiri. Anda akan membangun versi DIY di lab.

**Caching respons.** Banyak kueri dukungan adalah duplikat hampir sama ("bagaimana cara mengatur ulang kata sandi saya?"). Cache jawaban untuk pertanyaan umum dan layani tanpa memanggil model sama sekali. Bahkan tingkat keberhasilan cache yang sederhana secara signifikan mengurangi biaya dan latensi.

**Konkurensi dan tekanan balik.** Penyedia model memiliki batasan kecepatan. Batasi konkurensi Anda, gunakan percobaan ulang dengan backoff eksponensial, dan gagal dengan anggun (jawaban antrean "kami sedang mengerjakan" lebih baik daripada 500).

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

## Observabilitas di Produksi

Anda tidak bisa mengoperasikan apa yang tidak bisa Anda lihat. Seperti yang dibahas di Pelajaran 10, Microsoft Agent Framework memancarkan jejak **OpenTelemetry** secara native — setiap panggilan model, invoke alat, dan langkah orkestrasi menjadi span. Di produksi Anda mengekspor span tersebut ke Microsoft Foundry (atau backend yang kompatibel dengan OTel) sehingga Anda bisa:

- Melacak keluhan pelanggan secara menyeluruh di setiap panggilan model dan alat.
- Mengawasi latensi p50/p95 dan biaya per permintaan dari waktu ke waktu.
- Memberi peringatan pada lonjakan tingkat kesalahan dan anomali biaya sebelum pengguna Anda (atau tim keuangan Anda) menyadarinya.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribut seperti `customer.tier` dan `routed.model` adalah yang mengubah tembok jejak menjadi pertanyaan yang bisa dijawab ("apakah pelanggan enterprise dialihkan terlalu sering ke model kecil?").

## Optimasi Biaya

Biaya pada agen produksi didominasi oleh token. Tiga tuas, dalam urutan dampak:

1. **Ukuran model yang tepat.** Model kecil yang lolos gerbang evaluasi Anda hampir selalu lebih murah daripada model besar yang juga lolos. Gunakan evaluasi untuk *membuktikan* model kecil sudah cukup baik daripada default ke model terbesar sebagai langkah kehati-hatian.
2. **Pengalihan berdasarkan kompleksitas.** Seperti di atas — bayar harga model besar hanya untuk permintaan yang membutuhkan penalaran model besar.
3. **Cache secara agresif.** Panggilan model termurah adalah yang tidak pernah Anda lakukan.

Gerbang evaluasi dan kontrol biaya adalah disiplin yang sama dilihat dari dua sudut: evaluasi memberi tahu Anda *lantai kualitas*, pengalihan dan caching menjaga Anda sedekat mungkin dengan *biaya* lantai itu.

## Pertimbangan Penerapan Enterprise

**Tata Kelola.** Hosted Agents mewarisi RBAC Foundry, keselamatan konten, dan pencatatan audit. Berikan setiap agen identitas terkelola dengan hak istimewa paling sedikit yang dibutuhkan — akses baca saja ke basis pengetahuan, akses terbatas ke API ticketing, tidak lebih dari itu.

**Human-in-the-loop.** Beberapa tindakan terlalu penting untuk otomatisasi langsung — mengeluarkan pengembalian dana, menghapus akun, mengeskalasi ke tim hukum. Microsoft Agent Framework mendukung alat yang **membutuhkan persetujuan**: agen mengajukan tindakan, eksekusi berhenti, manusia menyetujui atau menolak, dan alur kerja dilanjutkan. Anda sudah melihat primitif ini di [Pelajaran 6](../06-building-trustworthy-agents/README.md); di sini Anda menerapkannya.

**MCP di produksi.** [MCP](../11-agentic-protocols/README.md) memungkinkan agen Anda menggunakan alat eksternal melalui antarmuka standar. Di produksi, perlakukan setiap server MCP sebagai batas tidak tepercaya: tetapkan versi server, jalankan dengan identitas terbatas, validasi keluaran, dan jangan pernah mengungkapkan rahasia kepadanya. Server MCP adalah ketergantungan, dan ketergantungan diperbaiki, diaudit, dan dibatasi tarifnya.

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

Ketiga diagram itu — pengembangan, penerapan, runtime — adalah agen yang sama di tiga tahap hidupnya. Lab berikut akan memandu Anda membangunnya.

## Lab Praktik: Agen Dukungan Pelanggan Siap Produksi

Buka [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) dan kerjakan secara menyeluruh. Anda akan merakit **agen dukungan pelanggan Contoso** dengan setiap perhatian produksi yang disambungkan:

1. **Panggilan alat** — cek status pesanan dan buka tiket dukungan.
2. **RAG** — jawab pertanyaan kebijakan dari basis pengetahuan (Azure AI Search, dengan fallback in-memory supaya notebook berjalan tanpa sumber daya Search).
3. **Memori** — mengingat pelanggan selama percakapan.
4. **Pengalihan model** — pengklasifikasi kompleksitas mengarahkan setiap permintaan ke model kecil atau besar.
5. **Caching respons** — pertanyaan berulang dilayani dari cache.
6. **Persetujuan manusia** — pengembalian dana di atas ambang tertentu berhenti menunggu tanda tangan manusia.
7. **Pipeline evaluasi** — set uji offline kecil menilai agen dan berfungsi sebagai gerbang rilis.
8. **Observabilitas** — pelacakan OpenTelemetry di sekitar setiap permintaan.

### Penjelasan

Notebook diatur sehingga setiap perhatian produksi adalah bagian yang berdiri sendiri dan dapat dijalankan. Intinya adalah request handler routing-plus-caching:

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

Gerbang evaluasi yang menjaga rilis tampak seperti ini:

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

Baca setiap baris — notebook sengaja menjaga primitif tetap kecil agar tidak ada yang tersembunyi di balik panggilan framework.

## Memvalidasi Agen yang Diterapkan dengan Smoke Test

Gerbang evaluasi di atas berjalan *offline* terhadap objek agen Anda. Setelah agen diterapkan sebagai Hosted Agent, Anda perlu satu pemeriksaan lagi yang lebih murah: **apakah endpoint yang diterapkan benar-benar merespons?**

Menerapkan "berhasil" hanya membuktikan bahwa kontrol plane menerima definisi — itu tidak membuktikan agen merespons. Ketergantungan hilang, pengalihan model rusak, atau koneksi kadaluwarsa dapat menghasilkan deployment hijau yang tidak mengembalikan apa-apa. **Smoke test** menangkap itu dalam hitungan detik, di setiap penerapan, tanpa biaya evaluasi penuh.

Repositori ini menyediakan pipeline smoke-test siap pakai yang dibangun di atas [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) berisi prompt dan pernyataan untuk agen dukungan Contoso (jawaban kebijakan berbasis bukti, pencarian pesanan, tetap pada topik, dan kontinuitas utas multi-putar). Katalog untuk agen pelajaran lain juga ada berdampingan — lihat [`tests/README.md`](../tests/README.md).
- **Alur Kerja** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) masuk dengan Azure OIDC dan mengirim POST setiap prompt ke endpoint Respons agen, gagal dalam pekerjaan jika ada pernyataan yang tidak terpenuhi.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Jalankan dari tab **Actions** sekali agen Anda dideploy, dengan memasukkan endpoint proyek Foundry dan nama agen Anda. Identitas federasi memerlukan peran **Azure AI User** pada lingkup proyek Foundry. Pikirkan lapisan-lapisan sebagai piramida: tes awal (dapat dijangkau dan merespons?) berjalan setiap deploy, evaluasi offline (cukup baik untuk dikirim?) berjalan sebelum promosi, dan evaluasi online (bagaimana performanya di dunia nyata?) berjalan terus menerus.

## Pemeriksaan Pengetahuan

Uji pemahaman Anda sebelum beralih ke tugas.

**1. Sekitar berapa besar bagian "model" dalam agen produksi, dan apa sisanya?**

<details>
<summary>Jawaban</summary>

Model adalah bagian minoritas dari sistem — sering kali disebut sekitar 20%. Sisanya adalah kerangka kerja operasional: hosting dan pengelolaan versi, identitas dan RBAC, status yang diperluas ke luar, penanganan kegagalan, pelacakan biaya, evaluasi, dan kontrol human-in-the-loop. Pindah ke produksi terutama tentang membangun segala sesuatu *di sekitar* siklus reasoning.
</details>

**2. Kapan Anda memilih Hosted Agent dibanding agen yang dihosting klien?**

<details>
<summary>Jawaban</summary>

Pilih agen hosted ketika Anda ingin mempertahankan framework dan siklus reasoning sendiri sementara Foundry mengelola hosting container, endpoint, penskalaan, identitas, dan observabilitas. Anda tetap mengelola kode dan dependensi Anda. Pilih yang dihosting klien ketika kode itu harus tetap dalam proses aplikasi Anda sendiri; pilih agen prompt ketika Anda ingin Foundry juga mengelola orkestrasi.
</details>

**3. Mengapa agen yang dapat diskalakan harus tidak memiliki status dalam memori prosesnya sendiri?**

<details>
<summary>Jawaban</summary>

Agar setiap instance dapat menangani permintaan apa pun, yang memungkinkan penskalaan horizontal tanpa sesi lengket. Status percakapan per pengguna diperluas ke penyimpanan utas atau layanan memori. Jika status tinggal di memori proses, Anda akan kehilangan status pada restart dan tidak dapat mendistribusikan beban dengan bebas.
</details>

**4. Masalah apa yang diselesaikan routing model, dan bagaimana kaitannya dengan evaluasi?**

<details>
<summary>Jawaban</summary>

Routing mengirim permintaan sederhana ke model kecil, murah, dan cepat dan mencadangkan model besar untuk reasoning yang sesungguhnya, mengendalikan latensi dan biaya. Ini berkaitan dengan evaluasi karena evaluasi *membuktikan* model kecil tersebut cukup baik untuk kelas permintaan — routing tanpa evaluasi adalah menebak-nebak.
</details>

**5. Apa itu "evaluation gate" dan di mana posisinya dalam siklus hidup?**

<details>
<summary>Jawaban</summary>

Evaluation gate menjalankan tes offline terhadap versi agen baru dan memblokir deployment kecuali tingkat kelulusan melewati ambang batas. Ini berada di antara "versi" dan "deploy" dalam siklus hidup, menjadikan kualitas sebagai prasyarat rilis daripada sesuatu yang Anda cek setelah pengiriman.
</details>

**6. Mengapa server MCP harus dianggap sebagai batas yang tidak dipercaya dalam produksi?**

<details>
<summary>Jawaban</summary>

Karena itu adalah ketergantungan eksternal yang dipanggil agen Anda. Anda harus mematok versinya, menjalankannya dengan identitas terbatas, memvalidasi outputnya, membatasi kecepatan, dan jangan pernah membuka rahasia kepadanya — disiplin yang sama yang Anda terapkan pada ketergantungan pihak ketiga mana pun. Outputnya mengalir ke reasoning agen Anda, jadi kepercayaan tanpa validasi adalah risiko keamanan.
</details>

**7. Perubahan tunggal mana yang biasanya memiliki dampak terbesar pada biaya agen produksi, dan mengapa?**

<details>
<summary>Jawaban</summary>

Menyesuaikan ukuran model — menggunakan model terkecil yang masih lolos evaluation gate Anda. Biaya didominasi oleh token, dan model yang lebih kecil yang memenuhi standar kualitas hampir selalu lebih murah daripada yang lebih besar. Caching dan routing kemudian mengurangi biaya lebih lanjut, tetapi memilih model dasar yang tepat memiliki efek orde pertama terbesar.
</details>

**8. Peran apa yang dimainkan atribut span seperti `customer.tier` dan `routed.model` dalam observabilitas?**

<details>
<summary>Jawaban</summary>

Mereka mengubah jejak mentah menjadi pertanyaan bisnis yang dapat dijawab. Tanpa atribut Anda memiliki dinding span; dengan atribut Anda bisa bertanya "apakah pelanggan enterprise terlalu sering diarahkan ke model kecil?" atau "model mana yang menangani permintaan paling lambat?" Atribut adalah cara Anda memotong telemetri menurut dimensi yang penting untuk operasi Anda.
</details>

## Tugas

Ambil agen dukungan pelanggan dari lab dan perkuat untuk skenario spesifik: **agen dukungan penagihan langganan untuk perusahaan SaaS.**

Pengiriman Anda harus:

1. **Ganti alat** dengan yang relevan untuk penagihan: `get_subscription_status`, `get_invoice`, dan `issue_credit` (kredit di atas $50 memerlukan persetujuan manusia).
2. **Tambahkan tiga dokumen RAG** yang mencakup kebijakan pengembalian dana perusahaan, siklus penagihan, dan kebijakan pembatalan.
3. **Perluas set evaluasi** menjadi setidaknya delapan kasus, termasuk setidaknya dua yang *harus* memicu jalur persetujuan manusia, dan konfirmasi evaluation gate Anda benar-benar lolos atau gagal sesuai.
4. **Tambahkan satu laporan biaya**: setelah menjalankan sepuluh kueri campuran melalui agen, cetak berapa banyak yang menuju model kecil, berapa banyak ke model besar, dan berapa banyak yang dilayani dari cache.

Tulislah paragraf singkat (dalam sel markdown) menjelaskan aturan routing model yang Anda pilih dan bagaimana Anda memvalidasinya dengan lalu lintas nyata. Tidak ada jawaban tunggal yang benar — Anda dinilai berdasarkan apakah kekhawatiran produksi terhubung secara koheren.

## Ringkasan

Dalam pelajaran ini Anda memindahkan agen dari prototipe ke produksi dengan Microsoft Foundry:

- Lonjakan ke produksi terutama tentang **kerangka operasional** di sekitar model — hosting, identitas, status, penanganan kegagalan, biaya, kualitas, dan kepercayaan.
- Anda belajar tiga **pola deployment** — client-hosted, Hosted Agents, dan Agent Workflows — serta kapan masing-masing cocok.
- Anda berjalan melalui **siklus hidup agen**, di mana evaluasi offline **berfungsi sebagai gerbang rilis** dan observabilitas online memberi umpan balik ke kegagalan di set tes.
- Anda menerapkan **strategi penskalaan** — desain tanpa status, routing model, caching, dan konkurensi terbatas — dan menghubungkannya ke **optimasi biaya**.
- Anda menghubungkan **kontrol enterprise**: RBAC, persetujuan human-in-the-loop, dan integrasi MCP yang aman untuk produksi.
- Anda membangun **agen dukungan pelanggan siap produksi** yang mengikat setiap kekhawatiran ini menjadi kode yang dapat dijalankan.

Pelajaran berikutnya mengambil perjalanan sebaliknya: alih-alih menskalakan agen ke cloud, Anda akan membawa mereka *turun* ke satu mesin pengembang dan menjalankannya sepenuhnya secara lokal.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Ikhtisar Layanan Agen Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Model Router di Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Pelajaran Sebelumnya

[Membangun Agen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

## Pelajaran Selanjutnya

[Membuat Agen AI Lokal](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->