# Menggunakan Microsoft Foundry untuk Menyebarkan Ejen Berskala

![Menyebarkan Ejen Berskala](../../../translated_images/ms/lesson-16-thumbnail.d78cace536bc5d50.webp)

Setakat ini dalam kursus ini, anda telah membina ejen yang berjalan pada komputer riba anda, di dalam buku nota, dipacu oleh `az login` dan beberapa pemboleh ubah persekitaran. Itulah cara yang tepat untuk belajar. Namun, bukan begitu cara menjalankan ejen yang diharapkan oleh ribuan pelanggan pada pukul 3 pagi.

Pelajaran ini membincangkan jurang antara “ia berfungsi pada mesin saya” dengan “ia berfungsi dengan andal dan berpatutan dalam persekitaran produksi.” Kita merapatkan jurang itu dengan menggunakan **Microsoft Foundry** dan **Microsoft Foundry Agent Service**, dan kita melakukannya dengan membina ejen sokongan pelanggan sebenar yang mempunyai alat, pengambilan semula, memori, penilaian dan pemantauan.

## Pengenalan

Pelajaran ini akan membincangkan:

- Perbezaan antara **ejen prototaip** dengan **ejen yang disebarkan**, dan sebab peralihan itu kebanyakannya melibatkan segala-galanya *di sekeliling* model.
- **Corak penyebaran** untuk ejen: dihoskan oleh klien, dihoskan oleh perkhidmatan (Ejen Terhos), dan diatur cara oleh aliran kerja.
- Kitar hayat **ejen** di Microsoft Foundry — cipta, versikan, sebarkan, nilai, perhatikan dan tamatkan.
- **Strategi penskalaan**: penghalaan model, caching, konkurensi dan reka bentuk tanpa keadaan.
- **Kebolehcerapan** dengan OpenTelemetry dan penjejakan Foundry.
- **Pengoptimuman kos** melalui pemilihan model, penghalaan dan pagar penilaian.
- **Pertimbangan perusahaan**: tadbir urus, kelulusan manusia dan menjalankan pelayan MCP dengan selamat dalam persekitaran produksi.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara untuk:

- Memilih corak penyebaran yang sesuai bagi beban kerja ejen tertentu.
- Menyebarkan ejen ke Microsoft Foundry Agent Service supaya ejen itu mempunyai versi, ditadbir urus dan boleh diperhatikan.
- Melengkapkan ejen dengan penjejakan dan menyambungkan saluran paip penilaian yang dijalankan sebelum setiap keluaran.
- Menggunakan penghalaan model dan caching untuk mengawal kependaman dan kos pada skala besar.
- Menambah pagar kelulusan manusia untuk tindakan berisiko tinggi dan mengintegrasikan pelayan MCP dengan cara yang selamat untuk produksi.

## Prasyarat

Pelajaran ini mengandaikan bahawa anda telah melengkapkan pelajaran terdahulu dan selesa dengan:

- Membina ejen menggunakan [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).
- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [RAG Agentik](../05-agentic-rag/README.md) (Pelajaran 5).
- [Memori Ejen](../13-agent-memory/README.md) (Pelajaran 13) dan [Protokol Agentik / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Kebolehcerapan dan Penilaian](../10-ai-agents-production/README.md) (Pelajaran 10) — pelajaran ini dibina secara langsung berasaskannya.

Anda juga memerlukan:

- Langganan **Azure** dan **projek Microsoft Foundry** yang mempunyai sekurang-kurangnya satu model sembang yang telah disebarkan.
- Azure **CLI** yang telah dilog masuk ke direktori projek, dengan peranan **Foundry User** pada projek tersebut. Ikuti [semakan persediaan kursus dan log masuk](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ dan pakej dalam repositori [`requirements.txt`](../../../requirements.txt).

Satu penyebaran dan data dasar dalam memori sudah memadai untuk seluruh buku nota. Untuk mencuba dua peringkat penghalaan, tetapkan `AZURE_AI_SMALL_MODEL` dan `AZURE_AI_LARGE_MODEL` kepada nama penyebaran sebenar dalam projek yang sama. Untuk Azure AI Search pilihan, berikan kedua-dua `AZURE_SEARCH_SERVICE_ENDPOINT` dan kunci pertanyaan baca sahaja dalam `AZURE_SEARCH_API_KEY`. Indeks sedia ada (`contoso-policies`, atau `AZURE_SEARCH_INDEX_NAME`) mesti mengandungi teks dasar yang boleh dicari dan memulangkannya dalam medan yang boleh diperoleh semula `content` . Buku nota membuat pertanyaan pada indeks; ia tidak mencipta atau mengisinya.

## Daripada Prototaip kepada Produksi: Apakah yang Sebenarnya Berubah

Ejen prototaip dan ejen produksi berkongsi gelung teras yang sama — menaakul, memanggil alat, membalas. Yang berubah ialah segala-galanya yang mengelilingi gelung itu. Model mungkin hanya 20% daripada ejen produksi; baki 80% ialah rangka operasi.

| Aspek | Prototaip | Produksi |
| --- | --- | --- |
| **Pengehosan** | Berjalan dalam buku nota anda | Berjalan sebagai perkhidmatan terhos, mempunyai versi dan dilancarkan secara berperingkat |
| **Identiti** | Anda menggunakan `az login` token | Identiti terurus dengan RBAC berskop |
| **Keadaan** | Dalam memori, hilang apabila dimulakan semula | Disimpan secara luaran (storan thread, perkhidmatan memori) |
| **Kegagalan** | Anda melihat surih tindanan | Percubaan semula, sandaran, baris gilir surat mati, amaran |
| **Kos** | “Hanya beberapa sen” | Dijejak bagi setiap permintaan, dihalakan, dicache dan dihadkan belanjawannya |
| **Kualiti** | Anda menilai output dengan mata sendiri | Dinilai secara automatik sebelum setiap keluaran |
| **Kepercayaan** | Anda meluluskan setiap tindakan | Dasar + penglibatan manusia untuk tindakan berisiko |

Ingat jadual ini. Setiap bahagian di bawah berkaitan dengan salah satu baris ini.

## Corak Penyebaran Ejen

Terdapat tiga corak yang akan anda gunakan, dan sering kali secara gabungan.

Sebelum memilih persekitaran masa jalan produksi, bandingkan [jenis ejen Microsoft secara sepintas lalu dalam Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pilih ejen prompt Foundry apabila model, arahan dan alat sudah memadai, atau ejen terhos apabila anda memerlukan rangka kerja, keadaan, perisian tengah atau orkestrasi berbilang ejen anda sendiri. Ejen prompt dengan harness Microsoft Copilot (pratonton) menambah keupayaan fail, alat dan kemahiran berbilang langkah terurus, tetapi Microsoft tidak mengesyorkan pratonton ini untuk beban kerja produksi. Harness ialah pilihan masa jalan bagi ejen prompt, bukannya jenis ejen yang berasingan.

### 1. Ejen Dihoskan oleh Klien

Objek ejen berada di dalam proses aplikasi *anda* . Kod anda memanggil penyedia model secara langsung; gelung penaakulan berjalan dalam perkhidmatan anda. Inilah yang dilakukan oleh setiap pelajaran terdahulu.

- **Gunakannya apabila** anda memerlukan kawalan penuh terhadap gelung, perisian tengah tersuai atau anda membenamkan ejen dalam bahagian belakang sedia ada.
- **Pertukarannya**: anda mengurus penskalaan, keadaan dan daya tahan sendiri.

### 2. Ejen Terhos (Foundry Agent Service)

Pakejkan kod dan rangka kerja ejen anda sendiri dalam kontena. Kod anda mengurus gelung penaakulan dan orkestrasi; Foundry menjalankan kontena serta menyediakan titik akhir, identiti, penskalaan dan kebolehcerapan. Ini berbeza daripada ejen prompt, yang orkestrasi turut diurus oleh Foundry.

- **Gunakannya apabila** anda memerlukan rangka kerja, keadaan, perisian tengah atau orkestrasi berbilang ejen anda sendiri dengan pengehosan terurus Foundry.
- **Pertukarannya**: anda masih menyelenggara logik dan kebergantungan ejen anda, walaupun Foundry mengurus pengehosan.

### 3. Aliran Kerja Ejen

Berbilang ejen (dan alat) digabungkan dalam graf dengan aliran kawalan yang jelas — langkah berjujukan, percabangan, nod kelulusan manusia dan titik semakan berterusan yang boleh dijeda dan disambung semula. Ini ialah keupayaan Microsoft Agent Framework **Workflows** yang digunakan pada skala penyebaran.

- **Gunakannya apabila** satu tugasan merangkumi beberapa ejen khusus atau memerlukan langkah kelulusan di pertengahan.
- **Pertukarannya**: lebih banyak komponen; memerlukan kebolehcerapan pada peringkat orkestrasi.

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

Menyebarkan ejen bukanlah tindakan sekali sahaja `push`. Ia satu gelung, dan rupanya hampir sama dengan kitaran keluaran perisian kerana itulah sebenarnya.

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

Idea utamanya, yang diteruskan daripada [Pelajaran 10](../10-ai-agents-production/README.md): **penilaian luar talian ialah pagar, bukannya perkara yang difikirkan kemudian.** Versi ejen baharu tidak akan dikeluarkan melainkan ia melepasi ambang penilaian anda. Kebolehcerapan dalam talian kemudian menyalurkan kegagalan dunia sebenar kembali ke set ujian luar talian anda. Itulah keseluruhan gelungnya.

## Strategi Penskalaan

Penskalaan ejen berbeza daripada penskalaan API web tanpa keadaan kerana setiap permintaan boleh mencetuskan berbilang panggilan model dan alat yang mahal. Empat teknik ini menanggung sebahagian besar beban.

**Pengendalian permintaan tanpa keadaan.** Jangan simpan keadaan setiap pengguna dalam memori proses anda. Simpan thread perbualan dalam stor thread Foundry atau perkhidmatan memori supaya mana-mana tika boleh mengendalikan mana-mana permintaan. Inilah yang membolehkan anda membuat penskalaan mendatar — tambah tika tanpa sesi melekat.

**Penghalaan model.** Bukan setiap permintaan memerlukan model anda yang paling berkeupayaan (dan paling mahal) . Halakan permintaan mudah — pengelasan niat, jawapan fakta ringkas — kepada model kecil yang pantas, dan gunakan model besar hanya untuk penaakulan sebenar. Foundry **Model Router** boleh melakukannya untuk anda, atau anda boleh melaksanakan pengelas ringan sendiri. Anda akan membina versi DIY dalam latihan makmal.

**Caching respons.** Banyak pertanyaan sokongan hampir serupa (“bagaimanakah cara menetapkan semula kata laluan saya?”). Cache jawapan kepada soalan lazim dan paparkannya tanpa memanggil model langsung. Walaupun kadar cache hit sederhana dapat mengurangkan kos dan kependaman dengan ketara.

**Konkurensi dan kawalan tekanan balik.** Penyedia model mempunyai had kadar. Hadkan konkurensi anda, gunakan percubaan semula dengan jeda eksponen dan tangani kegagalan dengan baik (respons “permintaan anda sedang diproses” dalam baris gilir lebih baik daripada ralat 500).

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

## Kebolehcerapan dalam Produksi

Anda tidak boleh mengendalikan perkara yang tidak dapat anda lihat. Seperti yang dibincangkan dalam Pelajaran 10, Microsoft Agent Framework mengeluarkan **OpenTelemetry** jejak secara natif — setiap panggilan model, penggunaan alat dan langkah orkestrasi menjadi rentang. Dalam produksi, anda mengeksport rentang tersebut ke Microsoft Foundry (atau mana-mana bahagian belakang yang serasi dengan OTel) supaya anda boleh:

- Menjejaki aduan seorang pelanggan dari hujung ke hujung merentas setiap panggilan model dan alat.
- Memantau kependaman p50/p95 dan kos setiap permintaan dari semasa ke semasa.
- Memberi amaran tentang lonjakan kadar ralat dan anomali kos sebelum pengguna anda (atau pasukan kewangan anda) menyedarinya.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribut seperti `customer.tier` dan `routed.model` membolehkan anda mendapatkan jawapan daripada timbunan jejak (“adakah pelanggan perusahaan terlalu kerap dihalakan kepada model kecil?”).

## Pengoptimuman Kos

Kos ejen produksi didominasi oleh token. Tiga tuil, mengikut urutan impak:

1. **Pilih saiz model yang sesuai.** Model kecil yang melepasi pagar penilaian anda hampir sentiasa lebih murah berbanding model besar yang turut melepasi pagar itu. Gunakan penilaian untuk *membuktikan* bahawa model kecil itu cukup baik, bukannya memilih model terbesar secara lalai kerana terlalu berhati-hati.
2. **Halakan mengikut kerumitan.** Seperti di atas — bayar harga model besar hanya untuk permintaan yang memerlukan penaakulan model besar.
3. **Gunakan caching secara agresif.** Panggilan model yang paling murah ialah panggilan yang tidak pernah dibuat.

Pagar penilaian dan kawalan kos ialah disiplin yang sama, dilihat dari dua sudut: penilaian memberitahu anda *tahap kualiti minimum*, manakala penghalaan dan caching memastikan kos anda sehampir mungkin dengan *tahap* itu.

## Pertimbangan Penyebaran Perusahaan

**Tadbir urus.** Ejen Terhos mewarisi RBAC, keselamatan kandungan dan pengelogan audit Foundry. Berikan setiap ejen identiti terurus dengan keistimewaan minimum yang diperlukan — akses baca sahaja kepada pangkalan pengetahuan, akses berskop kepada API sistem tiket, dan tiada yang lain.

**Penglibatan manusia.** Sesetengah tindakan terlalu penting untuk diautomasikan sepenuhnya — mengeluarkan bayaran balik, memadam akaun, menaikkan kes kepada pasukan undang-undang. Microsoft Agent Framework menyokong **approval-required** alat: ejen mencadangkan tindakan, pelaksanaan dijeda, manusia meluluskan atau menolak, kemudian aliran kerja disambung semula. Anda telah melihat asasnya dalam [Pelajaran 6](../06-building-trustworthy-agents/README.md); di sini anda menyebarkannya.

**MCP dalam produksi.** [MCP](../11-agentic-protocols/README.md) membolehkan ejen anda menggunakan alat luaran melalui antara muka standard. Dalam produksi, anggap setiap pelayan MCP sebagai sempadan yang tidak dipercayai: tetapkan versi pelayan, jalankannya dengan identiti berskop, sahkan outputnya dan jangan sekali-kali mendedahkan rahsia kepadanya. Pelayan MCP ialah kebergantungan, dan kebergantungan perlu ditampal, diaudit dan dihadkan kadarnya.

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

Ketiga-tiga rajah itu — pembangunan, penyebaran, masa jalan — menunjukkan ejen yang sama pada tiga peringkat kehidupannya. Latihan makmal yang berikut akan membimbing anda membinanya.

## Latihan Makmal Amali: Ejen Sokongan Pelanggan Sedia untuk Produksi

Buka [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) dan ikuti langkah-langkahnya dari awal hingga akhir. Anda akan memasang **ejen sokongan pelanggan Contoso** dengan setiap aspek produksi disediakan:

1. **Panggilan alat** — mencari status pesanan dan membuka tiket sokongan.
2. **RAG** — menjawab soalan dasar daripada pangkalan pengetahuan (Azure AI Search, dengan sandaran dalam memori supaya buku nota boleh berjalan tanpa sumber Search).
3. **Memori** — mengingati pelanggan merentas giliran perbualan.
4. **Penghalaan model** — pengelas kerumitan menghalakan setiap permintaan kepada model kecil atau besar.
5. **Caching respons** — soalan berulang dijawab daripada cache.
6. **Kelulusan manusia** — bayaran balik melebihi ambang dijeda untuk mendapatkan kelulusan manusia.
7. **Saluran paip penilaian** — set ujian luar talian yang kecil memberikan skor kepada ejen dan bertindak sebagai pagar keluaran.
8. **Kebolehcerapan** — penjejakan OpenTelemetry di sekeliling setiap permintaan.

### Panduan Langkah demi Langkah

Buku nota disusun supaya setiap aspek produksi menjadi bahagian tersendiri yang boleh dijalankan. Intinya ialah pengendali permintaan yang menggabungkan penghalaan dan caching:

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

Beginilah rupa pagar penilaian yang mengawal keluaran:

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

Baca setiap baris — buku nota sengaja memastikan asas-asasnya ringkas supaya tiada apa-apa yang tersembunyi di sebalik panggilan rangka kerja.

## Mengesahkan Ejen yang Disebarkan dengan Ujian Asap

Pagar penilaian di atas dijalankan *di luar talian* terhadap objek ejen anda. Setelah ejen disebarkan sebagai Ejen Terhos, anda memerlukan satu lagi semakan yang lebih murah: **adakah titik akhir yang disebarkan itu benar-benar memberikan respons?**

Melaksanakan deployment “dengan jayanya” hanya membuktikan bahawa satah kawalan menerima definisi itu — ia tidak membuktikan bahawa ejen memberikan respons. Kebergantungan yang tiada, penghalaan model yang salah atau sambungan yang telah tamat tempoh boleh menyebabkan deployment kelihatan berjaya tetapi tidak mengembalikan apa-apa. Satu **ujian asap** dapat mengesan masalah itu dalam beberapa saat, pada setiap deployment, tanpa kos penilaian penuh.

Repositori ini menyediakan saluran paip ujian asap sedia guna yang dibina berasaskan [Ujian Asap AI](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) mengandungi gesaan dan pengesahan untuk ejen sokongan Contoso (jawapan dasar yang berasaskan sumber, carian pesanan, kekal pada topik dan kesinambungan perbualan berbilang giliran). Katalog untuk ejen pelajaran lain tersedia bersebelahan dengannya — lihat [`tests/README.md`](../tests/README.md).
- **Aliran kerja** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) log masuk menggunakan Azure OIDC dan menghantar setiap gesaan melalui POST ke titik akhir Responses ejen, lalu menggagalkan tugas jika mana-mana pengesahan tidak dipenuhi.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Jalankannya daripada tab **Tindakan** sebaik sahaja ejen anda di-deploy, dengan memberikan titik akhir projek Foundry dan nama ejen. Identiti bersekutu memanggil titik akhir itu tanpa mengubah suai ejen: berikan peranan **Pengguna Ejen Foundry** pada ejen, atau pada projek untuk menguji berbilang ejen. Anggap lapisan-lapisan ini sebagai sebuah piramid: ujian asap (bolehkah dicapai dan memberikan respons?) dijalankan pada setiap deployment, penilaian luar talian (adakah cukup baik untuk dilancarkan?) dijalankan sebelum promosi, manakala penilaian dalam talian (bagaimanakah prestasinya di dunia sebenar?) dijalankan secara berterusan.

## Ujian Pengetahuan

Uji pemahaman anda sebelum beralih kepada tugasan.

**1. Secara kasar, berapa banyak daripada ejen produksi ialah “model”, dan apakah yang membentuk selebihnya?**

<details>
<summary>Jawapan</summary>

Model ialah sebahagian kecil daripada keseluruhan sistem — sering dianggarkan sekitar 20%. Selebihnya ialah rangka kerja operasi: pengehosan dan kawalan versi, identiti dan RBAC, keadaan yang diasingkan secara luaran, pengendalian kegagalan, penjejakan kos, penilaian dan kawalan dengan penglibatan manusia. Peralihan kepada produksi kebanyakannya melibatkan pembinaan segala-galanya *di sekeliling* gelung penaakulan.
</details>

**2. Bilakah anda patut memilih Hosted Agent berbanding ejen yang dihoskan oleh klien?**

<details>
<summary>Jawapan</summary>

Pilih Hosted Agent apabila anda mahu mengekalkan rangka kerja dan gelung penaakulan anda sendiri, sementara Foundry mengurus pengehosan kontena, titik akhir, penskalaan, identiti dan kebolehcerapan. Anda masih menyelenggara kod dan kebergantungan anda. Pilih ejen yang dihoskan oleh klien apabila kod itu perlu kekal dalam proses aplikasi anda sendiri; pilih ejen prompt apabila anda mahu Foundry turut mengurus orkestrasi.
</details>

**3. Mengapakah ejen yang boleh diskalakan perlu tidak menyimpan keadaan dalam memori prosesnya sendiri?**

<details>
<summary>Jawapan</summary>

Supaya mana-mana tika boleh mengendalikan mana-mana permintaan, sekali gus membolehkan penskalaan mendatar tanpa sesi lekat. Keadaan perbualan bagi setiap pengguna diasingkan secara luaran ke stor thread atau perkhidmatan memori. Jika keadaan disimpan dalam memori proses, anda akan kehilangannya apabila proses dimulakan semula dan tidak dapat mengagihkan beban dengan bebas.
</details>

**4. Apakah masalah yang diselesaikan oleh penghalaan model, dan apakah kaitannya dengan penilaian?**

<details>
<summary>Jawapan</summary>

Penghalaan menghantar permintaan ringkas kepada model kecil yang murah dan pantas, serta menyimpan model besar untuk penaakulan sebenar; ini mengawal kedua-dua kependaman dan kos. Kaitannya dengan penilaian ialah penilaian yang *membuktikan* model kecil itu cukup baik untuk sesuatu kategori permintaan — penghalaan tanpa penilaian hanyalah tekaan.
</details>

**5. Apakah itu “pintu penilaian” dan di manakah kedudukannya dalam kitar hayat?**

<details>
<summary>Jawapan</summary>

Pintu penilaian menjalankan set ujian luar talian terhadap versi ejen baharu dan menyekat deployment melainkan kadar lulus melepasi ambang. Kedudukannya ialah antara “versi” dengan “deployment” dalam kitar hayat, menjadikan kualiti prasyarat untuk keluaran dan bukannya sesuatu yang diperiksa selepas pelancaran.
</details>

**6. Mengapakah pelayan MCP patut dianggap sebagai sempadan yang tidak dipercayai dalam produksi?**

<details>
<summary>Jawapan</summary>

Kerana pelayan itu ialah kebergantungan luaran yang dihubungi oleh ejen anda. Anda patut menetapkan versinya, menjalankannya dengan identiti berskop terhad, mengesahkan outputnya, mengehadkan kadar permintaannya dan tidak sekali-kali mendedahkan rahsia kepadanya — disiplin yang sama seperti yang anda amalkan terhadap mana-mana kebergantungan pihak ketiga. Outputnya mengalir ke dalam penaakulan ejen anda, jadi kepercayaan tanpa pengesahan ialah risiko keselamatan.
</details>

**7. Apakah satu perubahan yang biasanya memberikan kesan terbesar terhadap kos ejen produksi, dan mengapa?**

<details>
<summary>Jawapan</summary>

Memilih saiz model yang sesuai — menggunakan model terkecil yang masih lulus pintu penilaian anda. Kos didominasi oleh token, dan model yang lebih kecil tetapi memenuhi tahap kualiti hampir selalu lebih murah daripada model yang lebih besar. Pencachean dan penghalaan seterusnya mengurangkan kos, tetapi pemilihan model asas yang tepat memberikan kesan peringkat pertama yang terbesar.
</details>

**8. Apakah peranan atribut span seperti `customer.tier` dan `routed.model` dalam kebolehcerapan?**

<details>
<summary>Jawapan</summary>

Atribut tersebut menukarkan jejak mentah kepada soalan perniagaan yang boleh dijawab. Tanpa atribut, anda hanya melihat deretan span; dengannya, anda boleh bertanya “adakah pelanggan perusahaan terlalu kerap dihalakan kepada model kecil?” atau “model manakah yang mengendalikan permintaan kami yang paling lambat?” Atribut membolehkan anda menghiris telemetri mengikut dimensi yang penting untuk operasi anda.
</details>

## Tugasan

Ambil ejen sokongan pelanggan daripada makmal dan kukuhkannya untuk senario khusus: **ejen sokongan pengebilan langganan untuk syarikat SaaS.**

Hantaran anda hendaklah:

1. **Gantikan alat** dengan alat yang berkaitan dengan pengebilan: `get_subscription_status`, `get_invoice`, dan `issue_credit` (kredit melebihi $50 memerlukan kelulusan manusia).
2. **Tambahkan tiga dokumen RAG** yang merangkumi dasar bayaran balik, kitaran pengebilan dan dasar pembatalan syarikat.
3. **Kembangkan set penilaian** kepada sekurang-kurangnya lapan kes, termasuk sekurang-kurangnya dua kes yang *sepatutnya* mencetuskan laluan kelulusan manusia, dan sahkan bahawa pintu penilaian anda lulus atau gagal dengan betul.
4. **Tambahkan satu laporan kos**: selepas menjalankan sepuluh pertanyaan campuran melalui ejen, cetak bilangan pertanyaan yang dihantar kepada model kecil, model besar dan bilangan yang disediakan daripada cache.

Tulis satu perenggan ringkas (dalam sel markdown) yang menerangkan peraturan penghalaan model yang anda pilih dan cara anda akan mengesahkannya menggunakan trafik sebenar. Tiada satu jawapan yang betul — penilaian adalah berdasarkan sama ada kebimbangan produksi disepadukan dengan koheren.

## Ringkasan

Dalam pelajaran ini, anda membawa ejen daripada prototaip kepada produksi dengan Microsoft Foundry:

- Peralihan kepada produksi kebanyakannya berkaitan dengan **rangka kerja operasi** di sekeliling model — pengehosan, identiti, keadaan, pengendalian kegagalan, kos, kualiti dan kepercayaan.
- Anda mempelajari tiga **corak deployment** — dihoskan oleh klien, Hosted Agents dan Agent Workflows — serta bila setiap satunya sesuai.
- Anda menelusuri **kitar hayat ejen**, yang merangkumi penilaian luar talian **sebagai pintu kelulusan keluaran** dan kebolehcerapan dalam talian yang memasukkan semula kegagalan ke dalam set ujian.
- Anda menggunakan **strategi penskalaan** — reka bentuk tanpa keadaan, penghalaan model, pencachean dan keserentakan terkawal — serta mengaitkannya dengan **pengoptimuman kos**.
- Anda menerapkan **kawalan perusahaan**: RBAC, kelulusan dengan penglibatan manusia dan penyepaduan MCP yang selamat untuk produksi.
- Anda membina **ejen sokongan pelanggan sedia produksi** yang menggabungkan semua perkara ini dalam kod yang boleh dijalankan.

Pelajaran seterusnya membawa anda ke arah yang bertentangan: bukannya menskalakan ejen ke awan, anda akan membawanya *turun* ke satu mesin pembangun dan menjalankannya sepenuhnya secara setempat.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Gambaran keseluruhan Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router dalam Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action Ujian Asap AI</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Bersedia untuk dilancarkan?

Anda telah melihat rangka kerja operasi di sekeliling ejen produksi: corak deployment, pintu penilaian, kebolehcerapan, kawalan kos dan perlindungan perusahaan. Pelajaran 17 dan 18 meneruskan kursus ini dengan ejen setempat dan keselamatan ejen. Untuk perjalanan produksi menyeluruh yang berasingan, yang menggabungkan amalan ini pada satu ejen, terokai:

**[Membina Ejen AI dari Sifar hingga Produksi](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** direka untuk diikuti mengikut turutan dengan menggunakan satu contoh: ejen **Penerimaan Masuk Pembangun**. Kursus ini membawa ejen tersebut melalui keseluruhan kitar hayat:

- **Reka bentuk**, kemudian **bina** dengan Microsoft Agent Framework.
- **Nilai** dalam Microsoft Foundry, menggunakan idea pintu kelulusan keluaran yang sama seperti dalam pelajaran ini.
- **Deploy** sebagai ejen terhos dan sediakannya untuk produksi: tadbir urus, memori, kotak alat melalui MCP dan A2A.

Kursus ini menghubungkan kebimbangan produksi yang dibincangkan di sini melalui keseluruhan kitar hayat satu ejen.

## Pelajaran Sebelumnya

[Membina Ejen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

## Pelajaran Seterusnya

[Mencipta Ejen AI Setempat](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->