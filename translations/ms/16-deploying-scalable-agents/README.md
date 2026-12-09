# Menggunakan Microsoft Foundry untuk Melaksanakan Ejen Berskala

![Melaksanakan Ejen Berskala](../../../translated_images/ms/lesson-16-thumbnail.d78cace536bc5d50.webp)

Setakat ini dalam kursus ini, anda telah membina ejen yang berjalan pada komputer riba anda, dalam buku nota, dipacu oleh `az login` dan segelintir pemboleh ubah persekitaran. Itulah cara yang tepat untuk belajar. Namun, itulah bukan cara yang tepat untuk menjalankan ejen yang diharapkan oleh ribuan pelanggan pada pukul 3 pagi.

Pelajaran ini membincangkan jurang antara "ia berfungsi pada komputer saya" dengan "ia berfungsi, dengan andal dan berpatutan, dalam persekitaran pengeluaran." Kita merapatkan jurang itu dengan menggunakan **Microsoft Foundry** dan **Microsoft Foundry Agent Service**, dan melakukannya dengan membina ejen sokongan pelanggan sebenar yang mempunyai alat, pengambilan semula, memori, penilaian dan pemantauan.

## Pengenalan

Pelajaran ini akan merangkumi:

- Perbezaan antara **ejen prototaip** dengan **ejen yang telah digunakan**, dan sebab peralihan itu kebanyakannya berkaitan dengan segala-galanya *di sekitar* model.
- **Corak penggunaan** untuk ejen: dihoskan oleh klien, dihoskan oleh perkhidmatan (Hosted Agents) dan diatur cara oleh aliran kerja.
- **Kitar hayat ejen** pada Microsoft Foundry — cipta, versikan, gunakan, nilai, perhatikan, tamatkan.
- **Strategi penskalaan**: penghalaan model, caching, keserentakan dan reka bentuk tanpa keadaan.
- **Kebolehcerapan** dengan OpenTelemetry dan penjejakan Foundry.
- **Pengoptimuman kos** melalui pemilihan model, penghalaan dan gerbang penilaian.
- **Pertimbangan perusahaan**: tadbir urus, kelulusan manusia dan menjalankan pelayan MCP dengan selamat dalam persekitaran pengeluaran.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara untuk:

- Memilih corak penggunaan yang tepat untuk beban kerja ejen tertentu.
- Menggunakan ejen kepada Microsoft Foundry Agent Service supaya ejen itu mempunyai versi, ditadbir urus dan boleh diperhatikan.
- Melengkapkan ejen dengan instrumentasi untuk penjejakan dan menyediakan saluran paip penilaian yang dijalankan sebelum setiap keluaran.
- Menggunakan penghalaan model dan caching untuk mengawal kependaman dan kos pada skala besar.
- Menambahkan gerbang kelulusan manusia untuk tindakan berisiko tinggi dan mengintegrasikan pelayan MCP dengan cara yang selamat untuk pengeluaran.

## Prasyarat

Pelajaran ini mengandaikan anda telah melengkapkan pelajaran terdahulu dan selesa dengan:

- Membina ejen dengan [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).
- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [RAG Agentik](../05-agentic-rag/README.md) (Pelajaran 5).
- [Memori Ejen](../13-agent-memory/README.md) (Pelajaran 13) dan [Protokol Agentik / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Kebolehcerapan dan Penilaian](../10-ai-agents-production/README.md) (Pelajaran 10) — pelajaran ini dibina secara langsung berasaskannya.

Anda juga memerlukan:

- **Langganan Azure** dan **projek Microsoft Foundry** dengan sekurang-kurangnya satu model sembang yang telah digunakan.
- **Azure CLI** yang telah log masuk ke direktori projek, dengan peranan **Foundry User** pada projek tersebut. Ikuti [persediaan kursus dan semakan log masuk](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ dan pakej dalam repositori [`requirements.txt`](../../../requirements.txt).

Satu penggunaan dan data dasar dalam memori sudah memadai untuk keseluruhan buku nota. Untuk mencuba dua peringkat penghalaan, tetapkan `AZURE_AI_SMALL_MODEL` dan `AZURE_AI_LARGE_MODEL` kepada nama penggunaan sebenar dalam projek yang sama. Untuk Azure AI Search pilihan, sediakan kedua-dua `AZURE_SEARCH_SERVICE_ENDPOINT` dan kunci pertanyaan baca sahaja dalam `AZURE_SEARCH_API_KEY`. Indeks sedia ada (`contoso-policies` atau `AZURE_SEARCH_INDEX_NAME`) mesti mengandungi teks dasar yang boleh dicari dan mengembalikannya dalam medan `content` yang boleh diperoleh semula. Buku nota ini membuat pertanyaan kepada indeks; ia tidak mencipta atau mengisinya.

## Daripada Prototaip kepada Pengeluaran: Perkara yang Sebenarnya Berubah

Ejen prototaip dan ejen pengeluaran berkongsi gelung teras yang sama — membuat penaakulan, memanggil alat, memberikan respons. Perubahannya ialah segala-galanya yang melingkungi gelung itu. Model mungkin hanya 20% daripada ejen pengeluaran; 80% selebihnya ialah rangka operasi.

| Perkara | Prototaip | Pengeluaran |
| --- | --- | --- |
| **Pengehosan** | Berjalan dalam buku nota anda | Berjalan sebagai perkhidmatan yang dihoskan, mempunyai versi dan dilancarkan |
| **Identiti** | Token `az login` anda | Identiti terurus dengan RBAC berskop |
| **Keadaan** | Dalam memori, hilang selepas dimulakan semula | Disimpan secara luaran (storan thread, perkhidmatan memori) |
| **Kegagalan** | Anda melihat surihan tindanan | Percubaan semula, sandaran, baris gilir mesej gagal dihantar, amaran |
| **Kos** | "Hanya beberapa sen" | Dijejak bagi setiap permintaan, dihalakan, dicache, dianggarkan |
| **Kualiti** | Anda menilai output dengan mata sendiri | Dinilai secara automatik sebelum setiap keluaran |
| **Kepercayaan** | Anda meluluskan setiap tindakan | Dasar + penglibatan manusia untuk tindakan berisiko |

Ingat jadual ini. Setiap bahagian di bawah berkaitan dengan salah satu baris ini.

## Corak Penggunaan Ejen

Terdapat tiga corak yang akan anda gunakan, sering kali secara gabungan.

Sebelum memilih masa jalan pengeluaran, bandingkan [jenis ejen Microsoft secara ringkas dalam Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pilih ejen prompt Foundry apabila model, arahan dan alat sudah mencukupi, atau ejen yang dihoskan apabila anda memerlukan rangka kerja, keadaan, perisian tengah atau pengaturan berbilang ejen anda sendiri. Ejen prompt dengan harness Microsoft Copilot (pratonton) menambahkan kerja fail, alat dan kemahiran berbilang langkah yang terurus, tetapi Microsoft tidak mengesyorkan pratonton ini untuk beban kerja pengeluaran. Harness ialah pilihan masa jalan untuk ejen prompt, bukannya jenis ejen yang berasingan.

### 1. Ejen Dihoskan oleh Klien

Objek ejen berada dalam proses aplikasi *anda*. Kod anda memanggil penyedia model secara langsung; gelung penaakulan berjalan dalam perkhidmatan anda. Inilah yang dilakukan oleh setiap pelajaran terdahulu.

- **Gunakannya apabila** anda memerlukan kawalan penuh terhadap gelung, perisian tengah tersuai atau anda membenamkan ejen dalam bahagian belakang sedia ada.
- **Tolak ansur**: anda sendiri bertanggungjawab terhadap penskalaan, keadaan dan daya tahan.

### 2. Ejen Dihoskan (Foundry Agent Service)

Bungkus kod dan rangka kerja ejen anda sendiri dalam bekas. Kod anda mengawal gelung penaakulan dan pengaturan; Foundry menjalankan bekas itu dan menyediakan titik akhir, identiti, penskalaan serta kebolehcerapan. Ini berbeza daripada ejen prompt, yang turut mempunyai pengaturan yang dikawal oleh Foundry.

- **Gunakannya apabila** anda memerlukan rangka kerja, keadaan, perisian tengah atau pengaturan berbilang ejen anda sendiri dengan pengehosan terurus Foundry.
- **Tolak ansur**: anda masih mengekalkan logik ejen dan kebergantungan anda, walaupun Foundry mengurus pengehosan.

### 3. Aliran Kerja Ejen

Berbilang ejen (dan alat) digabungkan menjadi graf dengan aliran kawalan yang jelas — langkah berjujukan, percabangan, nod kelulusan manusia dan titik semakan tahan lama yang boleh dijeda dan disambung semula. Ini ialah keupayaan **Aliran Kerja** Microsoft Agent Framework yang digunakan pada skala penggunaan.

- **Gunakannya apabila** satu tugasan merangkumi beberapa ejen khusus atau memerlukan langkah kelulusan di tengah-tengah proses.
- **Tolak ansur**: lebih banyak komponen bergerak; memerlukan kebolehcerapan pada peringkat pengaturan.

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

## Kitar Hayat Ejen pada Microsoft Foundry

Menggunakan ejen bukanlah `push` sekali sahaja. Ia satu kitaran, dan kelihatan seperti kitaran keluaran perisian kerana itulah sebenarnya.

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

Idea utama, yang dibawa daripada [Pelajaran 10](../10-ai-agents-production/README.md): **penilaian luar talian ialah gerbang, bukannya renungan kemudian.** Versi ejen baharu tidak akan dikeluarkan melainkan melepasi ambang penilaian anda. Kebolehcerapan dalam talian kemudiannya menyalurkan kegagalan dunia sebenar kembali ke set ujian luar talian anda. Itulah keseluruhan kitarannya.

## Strategi Penskalaan

Penskalaan ejen berbeza daripada penskalaan API web tanpa keadaan, kerana setiap permintaan boleh mencetuskan berbilang panggilan model dan alat yang mahal. Empat teknik menampung sebahagian besar beban.

**Pengendalian permintaan tanpa keadaan.** Jangan simpan keadaan setiap pengguna dalam memori proses anda. Simpan thread perbualan dalam stor thread Foundry atau perkhidmatan memori supaya mana-mana tika boleh mengendalikan mana-mana permintaan. Inilah yang membolehkan anda membuat penskalaan mendatar — tambah tika tanpa sesi lekit.

**Penghalaan model.** Bukan setiap permintaan memerlukan model anda yang paling berkebolehan (dan paling mahal). Halakan permintaan mudah — pengelasan niat, jawapan fakta ringkas — kepada model kecil yang pantas, dan simpan model besar untuk penaakulan sebenar. **Model Router** Foundry boleh melakukannya untuk anda, atau anda boleh melaksanakan pengelas ringkas sendiri. Anda akan membina versi DIY dalam makmal.

**Caching respons.** Banyak pertanyaan sokongan hampir serupa ("bagaimanakah saya menetapkan semula kata laluan saya?"). Cache jawapan kepada soalan lazim dan berikannya tanpa menggunakan model langsung. Kadar cache hit yang sederhana pun dapat mengurangkan kos dan kependaman dengan ketara.

**Keserentakan dan kawalan tekanan balik.** Penyedia model mempunyai had kadar. Hadkan keserentakan anda, gunakan percubaan semula dengan sela masa eksponen dan kendalikan kegagalan dengan baik (respons dalam baris gilir "kami sedang menguruskannya" lebih baik daripada ralat 500).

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

## Kebolehcerapan dalam Pengeluaran

Anda tidak boleh mengendalikan perkara yang tidak dapat anda lihat. Seperti yang dibincangkan dalam Pelajaran 10, Microsoft Agent Framework mengeluarkan surihan **OpenTelemetry** secara natif — setiap panggilan model, pemanggilan alat dan langkah pengaturan menjadi satu span. Dalam persekitaran pengeluaran, anda mengeksport span tersebut ke Microsoft Foundry (atau mana-mana bahagian belakang yang serasi dengan OTel) supaya anda boleh:

- Menjejak aduan seorang pelanggan dari hujung ke hujung merentas setiap panggilan model dan alat.
- Memantau kependaman p50/p95 dan kos setiap permintaan dari masa ke masa.
- Memberi amaran tentang lonjakan kadar ralat dan anomali kos sebelum pengguna (atau pasukan kewangan) anda menyedarinya.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-5-nano")
    # agent execution is traced automatically inside this span
```

Atribut seperti `customer.tier` dan `routed.model` menukarkan longgokan surihan kepada soalan yang boleh dijawab ("adakah pelanggan perusahaan terlalu kerap dihalakan kepada model kecil?").

## Pengoptimuman Kos

Kos dalam ejen pengeluaran didominasi oleh token. Tiga tuil, mengikut turutan impak:

1. **Pilih saiz model yang sesuai.** Model kecil yang melepasi gerbang penilaian anda hampir sentiasa lebih murah daripada model besar yang turut melepasi gerbang itu. Gunakan penilaian untuk *membuktikan* bahawa model kecil sudah memadai, bukannya secara lalai memilih model terbesar kerana berhati-hati.
2. **Halakan mengikut kerumitan.** Seperti di atas — bayar harga model besar hanya untuk permintaan yang memerlukan penaakulan model besar.
3. **Gunakan caching secara meluas.** Panggilan model yang paling murah ialah panggilan yang tidak pernah dibuat.

Gerbang penilaian dan kawalan kos ialah disiplin yang sama dari dua sudut: penilaian menentukan *lantai kualiti*, manakala penghalaan dan caching memastikan kos anda serapat mungkin dengan *lantai* itu.

## Pertimbangan Penggunaan Perusahaan

**Tadbir urus.** Hosted Agents mewarisi RBAC, keselamatan kandungan dan pengelogan audit Foundry. Berikan setiap ejen identiti terurus dengan keistimewaan minimum yang diperlukan — akses baca sahaja kepada pangkalan pengetahuan, akses berskop kepada API sistem tiket dan tidak lebih daripada itu.

**Penglibatan manusia.** Sesetengah tindakan terlalu besar akibatnya untuk diautomasikan sepenuhnya — mengeluarkan bayaran balik, memadam akaun, merujuk kepada pasukan undang-undang. Microsoft Agent Framework menyokong alat **yang memerlukan kelulusan**: ejen mencadangkan tindakan, pelaksanaan dijeda, manusia meluluskan atau menolak, kemudian aliran kerja disambung semula. Anda telah melihat asasnya dalam [Pelajaran 6](../06-building-trustworthy-agents/README.md); di sini anda menggunakannya.

**MCP dalam pengeluaran.** [MCP](../11-agentic-protocols/README.md) membolehkan ejen anda menggunakan alat luaran melalui antara muka piawai. Dalam persekitaran pengeluaran, anggap setiap pelayan MCP sebagai sempadan yang tidak dipercayai: tetapkan versi pelayan, jalankannya dengan identiti berskop, sahkan outputnya dan jangan dedahkan rahsia kepadanya. Pelayan MCP ialah satu kebergantungan, dan kebergantungan perlu ditampal, diaudit dan dihadkan kadarnya.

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

Ketiga-tiga rajah itu — pembangunan, penggunaan, masa jalan — menunjukkan ejen yang sama pada tiga peringkat kehidupannya. Makmal yang berikut akan membimbing anda membinanya.

## Makmal Amali: Ejen Sokongan Pelanggan Sedia untuk Pengeluaran

Buka [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) dan ikuti langkah-langkahnya dari awal hingga akhir. Anda akan memasang **ejen sokongan pelanggan Contoso** dengan setiap pertimbangan pengeluaran disediakan:

1. **Panggilan alat** — mencari status pesanan dan membuka tiket sokongan.
2. **RAG** — menjawab soalan dasar daripada pangkalan pengetahuan (Azure AI Search, dengan pilihan sandaran dalam memori supaya buku nota boleh dijalankan tanpa sumber Search).
3. **Memori** — mengingati pelanggan merentas giliran perbualan.
4. **Penghalaan model** — pengelas kerumitan menghalakan setiap permintaan kepada model kecil atau besar.
5. **Caching respons** — soalan berulang diberikan daripada cache.
6. **Kelulusan manusia** — bayaran balik yang melebihi ambang dijeda untuk mendapatkan kelulusan manusia.
7. **Saluran paip penilaian** — set ujian luar talian yang kecil memberikan skor kepada ejen dan berfungsi sebagai gerbang keluaran.
8. **Kebolehcerapan** — penjejakan OpenTelemetry di sekitar setiap permintaan.

### Panduan Langkah Demi Langkah

Buku nota ini disusun supaya setiap pertimbangan pengeluaran menjadi bahagian kendiri yang boleh dijalankan. Intinya ialah pengendali permintaan dengan penghalaan dan caching:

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

Beginilah rupa gerbang penilaian yang melindungi keluaran:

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

Baca setiap baris — buku nota ini mengekalkan asas-asasnya agar kecil dengan sengaja supaya tiada apa-apa yang tersembunyi di sebalik panggilan rangka kerja.

## Mengesahkan Ejen yang Telah Digunakan dengan Ujian Asap

Gerbang penilaian di atas dijalankan *luar talian* terhadap objek ejen anda. Setelah ejen digunakan sebagai Hosted Agent, anda memerlukan satu lagi pemeriksaan yang lebih murah: **adakah titik akhir yang digunakan itu benar-benar memberikan respons?**

Melaksanakan deployment dengan "berjaya" hanya membuktikan satah kawalan menerima definisi itu — ia tidak membuktikan ejen bertindak balas. Kebergantungan yang hilang, penghalaan model yang tidak betul atau sambungan yang telah tamat tempoh boleh menyebabkan deployment berstatus hijau tetapi tidak memberikan apa-apa respons. **Ujian asap** mengesan masalah itu dalam beberapa saat, pada setiap deployment, tanpa kos penilaian penuh.

Repositori ini menyediakan saluran paip ujian asap sedia guna yang dibina berdasarkan GitHub Action [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test):

- **Katalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) mengandungi prompt dan pernyataan untuk ejen sokongan Contoso (jawapan dasar berasaskan sumber, carian pesanan, kekal mengikut topik dan kesinambungan perbualan berbilang giliran). Katalog untuk ejen pelajaran lain turut tersedia bersamanya — lihat [`tests/README.md`](../tests/README.md).
- **Aliran kerja** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) log masuk dengan Azure OIDC dan menghantar setiap prompt melalui POST ke titik akhir Responses ejen, lalu menggagalkan kerja jika mana-mana pernyataan tidak dipenuhi.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Jalankannya daripada tab **Actions** selepas ejen anda di-deploy, dengan membekalkan titik akhir projek Foundry dan nama ejen anda. Identiti bersekutu memanggil titik akhir tanpa mengubah suai ejen: berikan identiti itu peranan **Foundry Agent Consumer** pada ejen tersebut, atau pada projek untuk menguji beberapa ejen. Anggap lapisan-lapisan ini sebagai piramid: ujian asap (bolehkah dicapai dan bertindak balas?) dijalankan pada setiap deployment, penilaian luar talian (adakah kualitinya cukup baik untuk dilancarkan?) dijalankan sebelum promosi, dan penilaian dalam talian (bagaimanakah prestasinya dalam keadaan sebenar?) dijalankan secara berterusan.

## Ujian Pengetahuan

Uji pemahaman anda sebelum beralih kepada tugasan.

**1. Secara kasar, berapa banyak daripada ejen produksi ialah "model," dan apakah selebihnya?**

<details>
<summary>Jawapan</summary>

Model ialah sebahagian kecil daripada sistem — sering dianggarkan sekitar 20%. Selebihnya ialah rangka operasi: pengehosan dan pemversian, identiti dan RBAC, keadaan luaran, pengendalian kegagalan, penjejakan kos, penilaian dan kawalan gelung manusia. Peralihan kepada produksi kebanyakannya melibatkan pembinaan segala-galanya *di sekeliling* gelung penaakulan.
</details>

**2. Bilakah anda akan memilih Hosted Agent berbanding ejen yang dihoskan oleh klien?**

<details>
<summary>Jawapan</summary>

Pilih ejen yang dihoskan apabila anda mahu terus menggunakan rangka kerja dan gelung penaakulan anda sendiri, sementara Foundry mengurus pengehosan kontena, titik akhir, penskalaan, identiti dan kebolehcerapan. Anda masih menyelenggara kod dan kebergantungan anda. Pilih ejen yang dihoskan oleh klien apabila kod itu perlu kekal dalam proses aplikasi anda sendiri; pilih ejen prompt apabila anda mahu Foundry turut mengurus orkestrasi.
</details>

**3. Mengapakah ejen yang boleh diskalakan mesti tidak menyimpan keadaan dalam memori prosesnya sendiri?**

<details>
<summary>Jawapan</summary>

Supaya mana-mana tika boleh mengendalikan mana-mana permintaan, yang membolehkan penskalaan mendatar tanpa sesi melekit. Keadaan perbualan bagi setiap pengguna disimpan secara luaran dalam stor thread atau perkhidmatan memori. Jika keadaan disimpan dalam memori proses, anda akan kehilangannya apabila proses dimulakan semula dan tidak dapat mengagihkan beban dengan bebas.
</details>

**4. Apakah masalah yang diselesaikan oleh penghalaan model, dan bagaimanakah kaitannya dengan penilaian?**

<details>
<summary>Jawapan</summary>

Penghalaan menghantar permintaan mudah kepada model kecil, murah dan pantas, serta menyimpan model besar untuk penaakulan sebenar, sekali gus mengawal kependaman dan kos. Hal ini berkaitan dengan penilaian kerana penilaianlah yang *membuktikan* model kecil cukup baik untuk sesuatu kategori permintaan — penghalaan tanpa penilaian hanyalah tekaan.
</details>

**5. Apakah itu "gerbang penilaian" dan di manakah kedudukannya dalam kitar hayat?**

<details>
<summary>Jawapan</summary>

Gerbang penilaian menjalankan set ujian luar talian terhadap versi ejen baharu dan menyekat deployment melainkan kadar lulus melepasi ambang. Kedudukannya antara "versi" dengan "deploy" dalam kitar hayat, menjadikan kualiti prasyarat untuk keluaran dan bukannya sesuatu yang diperiksa selepas pelancaran.
</details>

**6. Mengapakah pelayan MCP perlu dianggap sebagai sempadan yang tidak dipercayai dalam produksi?**

<details>
<summary>Jawapan</summary>

Kerana pelayan itu ialah kebergantungan luaran yang dipanggil oleh ejen anda. Anda patut menetapkan versinya, menjalankannya dengan identiti berskop, mengesahkan outputnya, mengehadkan kadarnya dan tidak sekali-kali mendedahkan rahsia kepadanya — disiplin yang sama seperti yang anda gunakan untuk sebarang kebergantungan pihak ketiga. Outputnya mengalir ke dalam penaakulan ejen anda, jadi kepercayaan tanpa pengesahan ialah risiko keselamatan.
</details>

**7. Perubahan tunggal manakah yang biasanya memberi kesan terbesar terhadap kos ejen produksi, dan mengapa?**

<details>
<summary>Jawapan</summary>

Menentukan saiz model yang sesuai — menggunakan model terkecil yang masih melepasi gerbang penilaian anda. Kos didominasi oleh token, dan model yang lebih kecil serta memenuhi tahap kualiti hampir sentiasa lebih murah daripada model yang lebih besar. Pengcachingan dan penghalaan seterusnya mengurangkan kos, tetapi memilih model asas yang tepat memberikan kesan awal yang paling besar.
</details>

**8. Apakah peranan atribut rentang seperti `customer.tier` dan `routed.model` dalam kebolehcerapan?**

<details>
<summary>Jawapan</summary>

Atribut tersebut mengubah jejak mentah menjadi soalan perniagaan yang boleh dijawab. Tanpa atribut, anda hanya melihat longgokan rentang; dengannya, anda boleh bertanya "adakah pelanggan perusahaan terlalu kerap dihalakan kepada model kecil?" atau "model manakah yang mengendalikan permintaan paling perlahan?" Atribut membolehkan anda menghiris telemetri mengikut dimensi yang penting bagi operasi anda.
</details>

## Tugasan

Ambil ejen sokongan pelanggan daripada makmal dan kukuhkannya untuk senario tertentu: **ejen sokongan pengebilan langganan bagi syarikat SaaS.**

Penyerahan anda hendaklah:

1. **Gantikan alat** dengan alat yang berkaitan dengan pengebilan: `get_subscription_status`, `get_invoice` dan `issue_credit` (kredit melebihi $50 memerlukan kelulusan manusia).
2. **Tambahkan tiga dokumen RAG** yang merangkumi dasar bayaran balik, kitaran pengebilan dan dasar pembatalan syarikat.
3. **Panjangkan set penilaian** kepada sekurang-kurangnya lapan kes, termasuk sekurang-kurangnya dua kes yang *sepatutnya* mencetuskan laluan kelulusan manusia, dan sahkan bahawa gerbang penilaian anda lulus atau gagal dengan betul.
4. **Tambahkan satu laporan kos**: selepas menjalankan sepuluh pertanyaan bercampur melalui ejen, paparkan bilangan yang dihantar kepada model kecil, bilangan yang dihantar kepada model besar dan bilangan yang disediakan daripada cache.

Tulis perenggan pendek (dalam sel markdown) yang menerangkan peraturan penghalaan model yang anda pilih dan cara anda akan mengesahkannya dengan trafik sebenar. Tiada satu jawapan yang betul — penilaian dibuat berdasarkan sama ada anda menghubungkan pertimbangan produksi secara koheren.

## Ringkasan

Dalam pelajaran ini, anda membawa ejen daripada prototaip ke produksi dengan Microsoft Foundry:

- Peralihan kepada produksi kebanyakannya berkaitan dengan **rangka operasi** di sekeliling model — pengehosan, identiti, keadaan, pengendalian kegagalan, kos, kualiti dan kepercayaan.
- Anda mempelajari tiga **corak deployment** — ejen yang dihoskan oleh klien, Hosted Agents dan Agent Workflows — serta bila setiap satunya sesuai.
- Anda menelusuri **kitar hayat ejen**, yang menjadikan **penilaian luar talian sebagai gerbang keluaran**, sementara kebolehcerapan dalam talian menyalurkan kegagalan kembali ke dalam set ujian.
- Anda menggunakan **strategi penskalaan** — reka bentuk tanpa keadaan, penghalaan model, pengcachingan dan keserentakan terkawal — serta menghubungkannya dengan **pengoptimuman kos**.
- Anda menerapkan **kawalan perusahaan**: RBAC, kelulusan gelung manusia dan penyepaduan MCP yang selamat untuk produksi.
- Anda membina **ejen sokongan pelanggan sedia produksi** yang menyatukan setiap pertimbangan ini dalam kod yang boleh dijalankan.

Pelajaran seterusnya mengambil perjalanan yang bertentangan: daripada menskalakan ejen ke awan, anda akan membawanya *turun* ke satu mesin pembangun dan menjalankannya sepenuhnya secara setempat.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Gambaran keseluruhan Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router dalam Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">GitHub Action AI Smoke Test</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Pelajaran Sebelumnya

[Membina Ejen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

## Pelajaran Seterusnya

[Mencipta Ejen AI Setempat](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->