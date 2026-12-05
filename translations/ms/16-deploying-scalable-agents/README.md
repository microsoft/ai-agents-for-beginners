# Menyebarkan Ejen yang Boleh Skala dengan Microsoft Foundry

![Menyebarkan Ejen yang Boleh Skala](../../../translated_images/ms/lesson-16-thumbnail.d78cace536bc5d50.webp)

Sehingga ke titik ini dalam kursus, anda telah membina ejen yang berjalan pada komputer riba anda, di dalam buku nota, dikendalikan oleh `az login` dan beberapa pembolehubah persekitaran. Itulah cara yang tepat untuk belajar. Ia bukan cara yang betul untuk menjalankan ejen yang bergantung pada ribuan pelanggan pada jam 3 pagi.

Pelajaran ini mengenai jurang antara "ia berfungsi pada mesin saya" dan "ia berfungsi, dengan boleh dipercayai dan mampu milik, dalam pengeluaran." Kami menutup jurang itu menggunakan **Microsoft Foundry** dan **Perkhidmatan Ejen Microsoft Foundry**, dan kami melakukannya dengan membina ejen sokongan pelanggan sebenar yang mempunyai alat, pengambilan, memori, penilaian, dan pemantauan.

## Pengenalan

Pelajaran ini akan merangkumi:

- Perbezaan antara **ejen prototaip** dan **ejen yang disebarkan**, dan mengapa peralihan kebanyakannya mengenai segala-galanya *sekeliling* model.
- **Corak penyebaran** untuk ejen: dihoskan oleh pelanggan, dihoskan oleh perkhidmatan (Ejen Dihoskan), dan diatur alir kerja.
- **Kitar hayat ejen** di Microsoft Foundry — cipta, versi, sebarkan, nilaikan, perhatikan, bersara.
- **Strategi penskalaan**: penghalaan model, penimbunan, serentak, dan reka bentuk tanpa keadaan.
- **Kebolehlihatan** dengan OpenTelemetry dan penjejakan Foundry.
- **Pengoptimuman kos** melalui pemilihan model, penghalaan, dan pintu pagar penilaian.
- **Pertimbangan perusahaan**: tadbir urus, kelulusan manusia, dan menjalankan pelayan MCP dengan selamat dalam pengeluaran.

## Matlamat Pembelajaran

Selepas tamat pelajaran ini, anda akan tahu bagaimana untuk:

- Memilih corak penyebaran yang betul untuk beban kerja ejen tertentu.
- Menyebarkan ejen ke Perkhidmatan Ejen Microsoft Foundry supaya ia berversi, ditadbir, dan boleh diperhatikan.
- Menginstrumentasikan ejen untuk penjejakan dan menyambungkan saluran penilaian yang berjalan sebelum setiap keluaran.
- Menggunakan penghalaan model dan penimbunan untuk mengawal keselatan dan kos pada skala.
- Menambah pintu pagar kelulusan manusia untuk tindakan risiko tinggi dan mengintegrasikan pelayan MCP dengan cara yang selamat untuk pengeluaran.

## Prasyarat

Pelajaran ini menganggap anda telah menamatkan pelajaran-pelajaran sebelum ini dan selesa dengan:

- Membina ejen dengan [Rangka Kerja Ejen Microsoft](../14-microsoft-agent-framework/README.md) (Pelajaran 14).
- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [Agentic RAG](../05-agentic-rag/README.md) (Pelajaran 5).
- [Memori Ejen](../13-agent-memory/README.md) (Pelajaran 13) dan [Protokol Ejen/MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Kebolehlihatan dan Penilaian](../10-ai-agents-production/README.md) (Pelajaran 10) — pelajaran ini terus membina daripadanya.

Anda juga memerlukan:

- **Langganan Azure** dan **projek Microsoft Foundry** dengan sekurang-kurangnya satu model sembang yang disebarkan.
- **Azure CLI** yang diautentikasi (`az login`).
- Python 3.12+ dan pakej dalam repositori [`requirements.txt`](../../../requirements.txt).

## Dari Prototip ke Pengeluaran: Apa yang Sebenarnya Berubah

Ejen prototaip dan ejen pengeluaran berkongsi gelung teras yang sama — berfikir, panggil alat, respon. Apa yang berubah adalah segala-galanya yang dibungkus sekeliling gelung itu. Model mungkin 20% daripada ejen pengeluaran; 80% lagi adalah rangka operasi.

| Perkara | Prototip | Pengeluaran |
| --- | --- | --- |
| **Penghosan** | Berjalan dalam buku nota anda | Berjalan sebagai perkhidmatan dihoskan, berversi dan disebarkan secara berperingkat |
| **Identiti** | Token `az login` anda | Identiti terurus dengan RBAC yang dipagari |
| **Keadaan** | Dalam ingatan, hilang apabila dimulakan semula | Dikeluarkan (penyimpan utas, perkhidmatan memori) |
| **Kegagalan** | Anda melihat jejak balik | Cuba semula, fallback, dead-letter, amaran |
| **Kos** | "Beberapa sen" | Direkod bagi setiap permintaan, dihala, ditimbun, dibajet |
| **Kualiti** | Anda menilai hasilnya | Dinilai secara automatik sebelum setiap keluaran |
| **Kepercayaan** | Anda meluluskan setiap tindakan | Polisi + manusia dalam gelung untuk tindakan berisiko |

Ingat jadual ini. Setiap bahagian di bawah memaut pada salah satu baris ini.

## Corak Penyebaran Ejen

Ada tiga corak yang akan anda gunakan, sering dalam gabungan.

Sebelum memilih masa jalan pengeluaran, bandingkan [jenis ejen Microsoft secara ringkas dalam Pelajaran 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pilih ejen Foundry prompt apabila model, arahan, dan alat mencukupi, atau ejen dihoskan apabila anda memerlukan rangka kerja sendiri, keadaan, middleware, atau pengurusan multi-ejen. Ejen prompt dengan peranti Microsoft Copilot (pratonton) menambah kerja fail, alat, dan kemahiran pelbagai langkah yang diurus, tetapi Microsoft tidak mengesyorkan pratonton ini untuk beban kerja pengeluaran. Peranti ialah pilihan masa jalan untuk ejen prompt, bukan jenis ejen yang berasingan.

### 1. Ejen Di Hoskan Pelanggan

Objek ejen hidup dalam proses aplikasi *anda*. Kod anda memanggil penyedia model secara langsung; gelung pemikiran berjalan dalam perkhidmatan anda. Inilah yang dilakukan setiap pelajaran sebelum ini.

- **Gunakan apabila** anda memerlukan kawalan penuh ke atas gelung, middleware tersuai, atau anda menyematkan ejen di dalam backend sedia ada.
- **Tebusan**: anda mengurus sendiri penskalaan, keadaan, dan ketahanan.

### 2. Ejen Dihoskan (Perkhidmatan Ejen Foundry)

Pakejkan kod dan rangka kerja ejen anda dalam bekas. Kod anda memiliki gelung pemikiran dan pengaturcaraan; Foundry menjalankan bekas dan menyediakan titik hujung, identiti, penskalaan, dan kebolehlihatan. Ini berbeza daripada ejen prompt, di mana Foundry juga mengurus pengaturcaraan.

- **Gunakan apabila** anda memerlukan rangka kerja, keadaan, middleware sendiri, atau pengaturcaraan multi-ejen dengan penghosan diurus oleh Foundry.
- **Tebusan**: anda masih mengurus logik dan kebergantungan ejen anda, walaupun Foundry mengurus penghosan.

### 3. Alir Kerja Ejen

Pelbagai ejen (dan alat) digabungkan menjadi graf dengan aliran kawalan yang jelas — langkah berurutan, cabang, nod kelulusan manusia, dan pemeriksaan tahan lama yang boleh berhenti dan sambung semula. Ini ialah keupayaan **Alir Kerja** Rangka Kerja Ejen Microsoft yang digunakan pada skala penyebaran.

- **Gunakan apabila** satu tugas merangkumi beberapa ejen khusus atau memerlukan langkah kelulusan di tengah.
- **Tebusan**: lebih banyak bahagian bergerak; memerlukan kebolehlihatan peringkat pengaturcaraan.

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

## Kitar Hayat Ejen di Microsoft Foundry

Menyebarkan ejen bukanlah satu kali `push`. Ia adalah gelung, dan ia kelihatan banyak seperti kitaran keluaran perisian kerana itulah yang sebenarnya.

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

Idea utama, yang dibawa dari [Pelajaran 10](../10-ai-agents-production/README.md): **penilaian luar talian adalah pintu pagar, bukan fikir selepas itu.** Versi ejen baru tidak dihantar melainkan ia melepasi ambang penilaian anda. Kebolehlihatan dalam talian kemudian memberi maklum balas kegagalan dunia sebenar ke set ujian luar talian anda. Itulah keseluruhan gelung.

## Strategi Penskalaan

Penskalaan ejen berbeza daripada penskalaan API web tanpa keadaan, kerana setiap permintaan boleh mencetuskan pelbagai panggilan model dan alat yang mahal. Empat teknik membawa kebanyakan beban.

**Pengendalian permintaan tanpa keadaan.** Jangan simpan keadaan per pengguna dalam memori proses anda. Simpan utas perbualan dalam penyimpan utas Foundry atau perkhidmatan memori supaya mana-mana instans boleh mengendalikan mana-mana permintaan. Ini membolehkan anda skala secara melintang — tambah instans, tiada sesi melekit.

**Penghalaan model.** Tidak semua permintaan memerlukan model paling berkuasa (dan paling mahal) anda. Arahkan permintaan mudah — pengelasan niat, jawapan fakta ringkas — ke model kecil, pantas, dan simpan model besar untuk pemikiran sebenar. **Penghala Model** Foundry boleh melakukan ini untuk anda, atau anda boleh melaksanakan pengelasan ringan sendiri. Anda akan membina versi DIY dalam makmal.

**Penimbunan respons.** Banyak pertanyaan sokongan hampir sama ("bagaimana saya reset kata laluan saya?"). Simpan jawapan kepada soalan biasa dan sajikan tanpa perlu menggunakan model. Walaupun kadar kena cache sederhana mengurangkan kos dan keselatan dengan ketara.

**Kesungguhan dan tekanan balik.** Penyedia model mempunyai had kadar. Hadkan kesungguhan anda, guna cubaan semula dengan backoff eksponen, dan gagal dengan baik (respons beratur "kami sedang mengurus" lebih baik daripada 500).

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

## Kebolehlihatan dalam Pengeluaran

Anda tidak boleh mengendalikan apa yang anda tidak boleh lihat. Seperti yang dibincangkan dalam Pelajaran 10, Rangka Kerja Ejen Microsoft mengeluarkan jejak **OpenTelemetry** secara asli — setiap panggilan model, panggilan alat, dan langkah pengaturcaraan menjadi satu rentang. Dalam pengeluaran anda mengeksport rentang itu ke Microsoft Foundry (atau mana-mana backend yang serasi OTel) supaya anda boleh:

- Jejak satu aduan pelanggan dari awal hingga akhir merentasi setiap panggilan model dan alat.
- Menonton kelewatan p50/p95 dan kos per permintaan dari masa ke masa.
- Memberi amaran tentang lonjakan kadar ralat dan anomali kos sebelum pengguna anda (atau pasukan kewangan anda) sedar.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribut seperti `customer.tier` dan `routed.model` adalah yang mengubah dinding jejak menjadi soalan yang boleh dijawab ("adakah pelanggan perusahaan terlalu kerap diarahkan ke model kecil?").

## Pengoptimuman Kos

Kos dalam ejen pengeluaran didominasi oleh token. Tiga tuil, mengikut urutan kesan:

1. **Saiz model yang betul.** Model kecil yang melepasi pintu pagar penilaian anda hampir selalu lebih murah daripada model besar yang juga lulus. Gunakan penilaian untuk *membuktikan* model kecil memadai dan bukan secara automatik memilih model terbesar atas dasar kewaspadaan.
2. **Hala oleh kerumitan.** Seperti di atas — bayar harga model besar hanya untuk permintaan yang memerlukan pemikiran model besar.
3. **Timbun dengan agresif.** Panggilan model yang paling murah ialah yang anda tidak pernah buat.

Pintu pagar penilaian dan kawalan kos adalah disiplin yang sama dilihat dari dua sudut: penilaian memberitahu anda *lantai kualiti*, penghalaan dan penimbunan mengekalkan anda sedekat mungkin dengan *kos* lantai itu.

## Pertimbangan Penyebaran Perusahaan

**Tadbir urus.** Ejen Dihoskan mewarisi RBAC Foundry, keselamatan kandungan, dan log audit. Berikan setiap ejen identiti terurus dengan hak akses paling rendah yang diperlukan — akses baca sahaja ke pangkalan pengetahuan, akses berperingkat ke API tiket, tiada yang lebih.

**Manusia dalam gelung.** Sesetengah tindakan terlalu penting untuk diotomatik sepenuhnya — mengeluarkan wang kembali, memadam akaun, meningkatkan kepada pasukan undang-undang. Rangka Kerja Ejen Microsoft menyokong alat yang memerlukan **kelulusan**: ejen mencadangkan tindakan, pelaksanaan berhenti, manusia meluluskan atau menolak, dan alir kerja bersambung. Anda telah melihat primitif ini dalam [Pelajaran 6](../06-building-trustworthy-agents/README.md); di sini anda menyebarkannya.

**MCP dalam pengeluaran.** [MCP](../11-agentic-protocols/README.md) membenarkan ejen anda menggunakan alat luaran melalui antara muka standard. Dalam pengeluaran, anggap setiap pelayan MCP sebagai batasan tidak dipercayai: pin versi pelayan, jalankan dengan identiti berperingkat, sahkan hasilnya, dan jangan pernah dedahkan rahsia kepadanya. Pelayan MCP adalah kebergantungan, dan kebergantungan perlu dikemas kini, diaudit, dan dihadkan kadar.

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

Ketiga-tiga rajah itu — pembangunan, penyebaran, masa jalan — ialah ejen yang sama pada tiga peringkat kehidupannya. Makmal berikut akan membimbing anda membinanya.

## Makmal Amali: Ejen Sokongan Pelanggan Bersedia Pengeluaran

Buka [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) dan kerjakan dari awal hingga akhir. Anda akan mengumpul **ejen sokongan pelanggan Contoso** dengan setiap kebimbangan pengeluaran disambungkan:

1. **Panggilan alat** — lihat status pesanan dan buka tiket sokongan.
2. **RAG** — jawab soalan polisi dari pangkalan pengetahuan (Azure AI Search, dengan fallback dalam ingatan supaya buku nota berjalan tanpa sumber Search).
3. **Memori** — ingat pelanggan merentasi giliran perbualan.
4. **Penghalaan model** — pengelasan kerumitan mengarahkan setiap permintaan ke model kecil atau besar.
5. **Penimbunan respons** — soalan berulang disampaikan dari cache.
6. **Kelulusan manusia** — bayaran balik di atas ambang berhenti untuk pengesahan manusia.
7. **Saluran penilaian** — set ujian kecil luar talian menilai ejen dan menjadi pintu keluaran.
8. **Kebolehlihatan** — pengesanan OpenTelemetry di sekeliling setiap permintaan.

### Panduan

Buku nota disusun supaya setiap kebimbangan pengeluaran ialah bahagian berdikari yang boleh dijalankan. Intinya adalah pengendali permintaan penghalaan-dan-penimbunan:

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

Pintu pagar penilaian yang menjaga keluaran kelihatan seperti ini:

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

Baca setiap baris — buku nota mengekalkan primitif secara sengaja kecil supaya tiada yang tersembunyi di sebalik panggilan rangka kerja.

## Mengesahkan Ejen yang Disebarkan dengan Ujian Asap

Pintu pagar penilaian di atas berjalan *luar talian* terhadap objek ejen anda. Setelah ejen disebarkan sebagai Ejen Dihoskan, anda memerlukan satu lagi pemeriksaan yang lebih murah: **adakah titik hujung yang disebarkan benar-benar menjawab?**

Menyebarkan "berjaya" hanya membuktikan pesawat kawalan menerima definisi — ia tidak membuktikan ejen itu memberi respons. Kebergantungan yang hilang, penghalaan model yang salah, atau sambungan yang tamat boleh meninggalkan penyebaran hijau yang tidak memberikan apa-apa. **Ujian asap** menangkap itu dalam beberapa saat, pada setiap penyebaran, tanpa kos penilaian penuh.

Repositori ini dihantar dengan saluran ujian asap sedia guna yang dibina pada Tindakan GitHub [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) mengandungi arahan dan pernyataan untuk ejen sokongan Contoso (jawapan polisi berasaskan fakta, pencarian pesanan, kekal pada topik, dan kesinambungan benang pelbagai pusingan). Katalog untuk ejen pelajaran lain diletakkan bersebelahan — lihat [`tests/README.md`](../tests/README.md).
- **Aliran Kerja** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) log masuk dengan Azure OIDC dan POST setiap arahan ke endpoint Respons ejen, menggagal tugas jika terdapat mana-mana pernyataan yang tidak dipenuhi.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Jalankan dari tab **Tindakan** sebaik sahaja ejen anda dikerahkan, berikan endpoint projek Foundry dan nama ejen anda. Identiti persekutuan memerlukan peranan **Pengguna Azure AI** pada skop projek Foundry. Anggap lapisan-lapisan ini seperti piramid: ujian asap (boleh dicapai dan memberi respons?) dijalankan setiap kali dikerahkan, penilaian luar talian (cukup baik untuk dihantar?) dijalankan sebelum peningkatan, dan penilaian dalam talian (bagaimana prestasinya di dunia sebenar?) dijalankan secara berterusan.

## Pemeriksaan Pengetahuan

Uji pemahaman anda sebelum beralih ke tugasan.

**1. Berapakah anggaran bahagian "model" dalam ejen pengeluaran, dan apa selebihnya?**

<details>
<summary>Jawapan</summary>

Model adalah sebahagian kecil dari sistem — sering disebut sekitar 20%. Selebihnya adalah rangka operasi: hosting dan penganotan versi, identiti dan RBAC, keadaan yang diasingkan, pengendalian kegagalan, penjejakan kos, penilaian, dan kawalan manusia-dalam-gelendong. Peralihan ke pengeluaran kebanyakannya tentang membina segala-galanya *sekitar* gelung penalaran.
</details>

**2. Bilakah anda akan memilih Ejen Hosted berbanding ejen yang dihoskan klien?**

<details>
<summary>Jawapan</summary>

Pilih ejen hosted apabila anda ingin mengekalkan rangka kerja dan gelung penalaran sendiri sementara Foundry mengurus hosting bekas, endpoint, penskalaan, identiti, dan pemerhatian. Anda masih mengawal kod dan kebergantungan anda. Pilih yang dihoskan klien apabila kod tersebut perlu kekal dalam proses aplikasi anda; pilih ejen arahan apabila anda mahukan Foundry juga memiliki orkestrasi.
</details>

**3. Mengapa ejen yang boleh diskala mesti tidak mempunyai keadaan dalam memori prosesnya sendiri?**

<details>
<summary>Jawapan</summary>

Supaya mana-mana instans boleh mengendalikan mana-mana permintaan, yang membolehkan penskalaan mendatar tanpa sesi melekit. Keadaan perbualan setiap pengguna diasingkan ke stor benang atau perkhidmatan memori. Jika keadaan tinggal dalam memori proses, anda akan kehilangannya apabila dimulakan semula dan tidak boleh mengedar beban dengan bebas.
</details>

**4. Masalah apakah yang diselesaikan oleh penghalaan model, dan bagaimana kaitannya dengan penilaian?**

<details>
<summary>Jawapan</summary>

Penghalaan menghantar permintaan mudah ke model yang kecil, murah, dan pantas dan menempah model besar untuk penalaran sebenar, mengawal kedua-dua latensi dan kos. Ia berkaitan dengan penilaian kerana penilaian adalah apa yang *membuktikan* model kecil itu cukup baik untuk kelas permintaan — penghalaan tanpa penilaian adalah meneka.
</details>

**5. Apakah itu "pintu gerbang penilaian" dan di manakah ia terletak dalam kitaran hayat?**

<details>
<summary>Jawapan</summary>

Pintu gerbang penilaian menjalankan set ujian luar talian terhadap versi ejen baharu dan menghalang penerapan kecuali kadar lulus melepasi ambang. Ia terletak di antara "versi" dan "penerapan" dalam kitaran hayat, menjadikan kualiti sebagai prasyarat untuk pelepasan daripada sesuatu yang diperiksa selepas penghantaran.
</details>

**6. Mengapa pelayan MCP harus dianggap sebagai sempadan yang tidak dipercayai dalam pengeluaran?**

<details>
<summary>Jawapan</summary>

Kerana ia adalah kebergantungan luaran yang dipanggil oleh ejen anda. Anda harus menetapkan versinya, menjalankannya dengan identiti terhad, mengesahkan hasilnya, menghadkan kadar, dan tidak pernah dedahkan rahsia kepadanya — disiplin yang sama yang anda gunakan untuk mana-mana kebergantungan pihak ketiga. Hasilnya mengalir ke dalam penalaran ejen anda, jadi kepercayaan tanpa pengesahan adalah risiko keselamatan.
</details>

**7. Perubahan tunggal apakah yang biasanya mempunyai impak terbesar terhadap kos ejen pengeluaran, dan mengapa?**

<details>
<summary>Jawapan</summary>

Menyesuaikan saiz model — menggunakan model terkecil yang masih melepasi pintu gerbang penilaian anda. Kos didominasi oleh token, dan model yang lebih kecil yang memenuhi tahap kualiti hampir selalu lebih murah daripada yang lebih besar. Penyimpanan cache dan penghalaan kemudian mengurangkan kos lagi, tetapi memilih model asas yang betul adalah kesan utama peringkat pertama.
</details>

**8. Apakah peranan atribut rentangan seperti `customer.tier` dan `routed.model` dalam pemerhatian?**

<details>
<summary>Jawapan</summary>

Mereka mengubah jejak mentah menjadi soalan perniagaan yang boleh dijawab. Tanpa atribut, anda mempunyai dinding rentangan; dengan atribut, anda boleh bertanya "adakah pelanggan perusahaan dihantar ke model kecil terlalu kerap?" atau "model manakah yang mengendalikan permintaan kami yang paling lambat?" Atribut adalah cara anda memotong telemetri mengikut dimensi yang penting untuk operasi anda.
</details>

## Tugasan

Ambil ejen sokongan pelanggan dari makmal dan kuatkan untuk senario khusus: **ejen sokongan pengebilan langganan untuk syarikat SaaS.**

Penyerahan anda harus:

1. **Gantikan alat-alat** dengan yang relevan untuk pengebilan: `get_subscription_status`, `get_invoice`, dan `issue_credit` (kredit melebihi $50 memerlukan kelulusan manusia).
2. **Tambah tiga dokumen RAG** yang meliputi polisi bayaran balik syarikat, kitaran pengebilan, dan polisi pembatalan.
3. **Perluaskan set penilaian** kepada sekurang-kurangnya lapan kes, termasuk sekurang-kurangnya dua yang *sepatutnya* mencetuskan laluan kelulusan manusia, dan sahkan pintu gerbang penilaian anda lulus atau gagal dengan betul.
4. **Tambah satu laporan kos**: selepas menjalankan sepuluh pertanyaan campuran melalui ejen, cetak berapa banyak pergi ke model kecil, berapa banyak ke model besar, dan berapa banyak dilayani dari cache.

Tulis perenggan pendek (dalam sel markdown) yang menerangkan peraturan penghalaan model yang anda pilih dan bagaimana anda akan mengesahkannya dengan trafik sebenar. Tiada jawapan tunggal yang betul — anda dinilai berdasarkan sama ada kebimbangan pengeluaran dipasangkan secara koheren.

## Ringkasan

Dalam pelajaran ini anda mengalihkan ejen dari prototaip ke pengeluaran dengan Microsoft Foundry:

- Langkah ke pengeluaran kebanyakannya tentang **rangka operasi** di sekitar model — hosting, identiti, keadaan, pengendalian kegagalan, kos, kualiti, dan kepercayaan.
- Anda mempelajari tiga **corak penerapan** — dihoskan klien, Ejen Hosted, dan Aliran Kerja Ejen — dan bila setiap satunya sesuai.
- Anda menelusuri **kitaran hayat ejen**, di mana **penilaian luar talian bertindak sebagai pintu gerbang pelepasan** dan pemerhatian dalam talian memberi maklum balas kegagalan ke dalam set ujian.
- Anda menerapkan **strategi penskalaan** — reka bentuk tanpa keadaan, penghalaan model, penyimpanan cache, dan persaingan terhad — serta menghubungkannya dengan **pengoptimuman kos**.
- Anda menghubungkan **kawalan perusahaan**: RBAC, kelulusan manusia-dalam-gelendong, dan integrasi MCP yang selamat untuk pengeluaran.
- Anda membina **ejen sokongan pelanggan siap pengeluaran** yang menggabungkan semua kebimbangan ini dalam kod yang boleh dijalankan.

Pelajaran seterusnya mengambil perjalanan berlawanan: daripada menambah skala ejen ke awan, anda akan membawanya *turun* ke mesin pembangun tunggal dan menjalankannya sepenuhnya secara tempatan.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/agents/overview" target="_blank">Gambaran Keseluruhan Perkhidmatan Ejen Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Rangka Kerja Ejen Microsoft</a>
- <a href="https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/model-router" target="_blank">Penghala Model dalam Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">Tindakan GitHub Ujian Asap AI</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Protokol Konteks Model (MCP)</a>

## Pelajaran Sebelumnya

[Membina Ejen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

## Pelajaran Seterusnya

[Mewujudkan Ejen AI Setempat](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->