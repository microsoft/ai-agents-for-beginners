# Menggunakan Ejen Berskala dengan Microsoft Foundry

![Menggunakan Ejen Berskala](../../../translated_images/ms/lesson-16-thumbnail.d78cace536bc5d50.webp)

Setakat ini dalam kursus, anda telah membina ejen yang berjalan pada komputer riba anda, dalam buku nota, dipacu oleh `az login` dan segelintir pemboleh ubah persekitaran. Itulah cara yang tepat untuk belajar. Namun, bukan begitu cara menjalankan ejen yang diharapkan oleh ribuan pelanggan pada pukul 3 pagi.

Pelajaran ini membincangkan jurang antara “ia berfungsi pada komputer saya” dengan “ia berfungsi dengan andal dan berpatutan dalam persekitaran produksi.” Kita merapatkan jurang itu dengan menggunakan **Microsoft Foundry** dan **Microsoft Foundry Agent Service**, dan kita melakukannya dengan membina ejen sokongan pelanggan sebenar yang mempunyai alat, dapatan semula, memori, penilaian dan pemantauan.

## Pengenalan

Pelajaran ini akan merangkumi:

- Perbezaan antara **ejen prototaip** dengan **ejen yang digunakan**, serta sebab peralihan itu kebanyakannya melibatkan segala-galanya *di sekeliling* model.
- **Corak penggunaan** untuk ejen: dihoskan pada klien, dihoskan pada perkhidmatan (Ejen Dihoskan), dan diatur melalui aliran kerja.
- Kitar hayat **ejen** pada Microsoft Foundry — cipta, versi, gunakan, nilai, pantau, tamatkan.
- **Strategi penskalaan**: penghalaan model, caching, keserentakan dan reka bentuk tanpa keadaan.
- **Kebolehcerapan** dengan OpenTelemetry dan penjejakan Foundry.
- **Pengoptimuman kos** melalui pemilihan model, penghalaan dan pintu penilaian.
- **Pertimbangan perusahaan**: tadbir urus, kelulusan manusia dan menjalankan pelayan MCP dengan selamat dalam persekitaran produksi.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara untuk:

- Memilih corak penggunaan yang sesuai bagi beban kerja ejen tertentu.
- Menggunakan ejen pada Microsoft Foundry Agent Service supaya ejen itu mempunyai versi, ditadbir dan boleh diperhatikan.
- Melengkapkan instrumentasi ejen untuk penjejakan dan menyediakan saluran paip penilaian yang berjalan sebelum setiap keluaran.
- Menggunakan penghalaan model dan caching untuk mengawal kependaman dan kos pada skala besar.
- Menambah pintu kelulusan manusia untuk tindakan berisiko tinggi dan mengintegrasikan pelayan MCP dengan cara yang selamat untuk produksi.

## Prasyarat

Pelajaran ini mengandaikan anda telah melengkapkan pelajaran terdahulu dan biasa dengan:

- Membina ejen dengan [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Pelajaran 14).
- [Penggunaan Alat](../04-tool-use/README.md) (Pelajaran 4) dan [RAG Agentik](../05-agentic-rag/README.md) (Pelajaran 5).
- [Memori Ejen](../13-agent-memory/README.md) (Pelajaran 13) dan [Protokol Agentik / MCP](../11-agentic-protocols/README.md) (Pelajaran 11).
- [Kebolehcerapan dan Penilaian](../10-ai-agents-production/README.md) (Pelajaran 10) — pelajaran ini dibina secara langsung berdasarkan perkara tersebut.

Anda juga memerlukan:

- Langganan **Azure** dan **projek Microsoft Foundry** dengan sekurang-kurangnya satu model sembang yang telah digunakan.
- Azure **CLI** telah dilog masuk ke direktori projek, dengan peranan **Foundry User** pada projek. Ikuti [semakan persediaan dan log masuk kursus](../00-course-setup/README.md#verify-your-setup).
- Python 3.12+ dan pakej dalam repositori [`requirements.txt`](../../../requirements.txt).

Satu penggunaan dan data dasar dalam memori sudah memadai untuk keseluruhan buku nota. Untuk mencuba dua peringkat penghalaan, tetapkan `AZURE_AI_SMALL_MODEL` dan `AZURE_AI_LARGE_MODEL` kepada nama penggunaan sebenar dalam projek yang sama, contohnya `gpt-6-luna` untuk peringkat kecil dan `gpt-5-mini` untuk peringkat besar. Semak [jadual penamatan model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) sebelum membuat pilihan. Untuk Azure AI Search pilihan, berikan kedua-dua `AZURE_SEARCH_SERVICE_ENDPOINT` dan kunci pertanyaan baca sahaja dalam `AZURE_SEARCH_API_KEY`. Indeks sedia ada (`contoso-policies`, atau `AZURE_SEARCH_INDEX_NAME`) mesti mengandungi teks dasar yang boleh dicari dan memulangkannya dalam medan `content` . Buku nota membuat pertanyaan pada indeks; ia tidak mencipta atau mengisinya.

## Daripada Prototaip kepada Produksi: Perkara yang Sebenarnya Berubah

Ejen prototaip dan ejen produksi berkongsi gelung teras yang sama — menaakul, memanggil alat, memberi respons. Yang berubah ialah segala-galanya di sekeliling gelung itu. Model mungkin hanya 20% daripada ejen produksi; 80% selebihnya ialah rangka operasi.

| Perkara yang diberi perhatian | Prototaip | Produksi |
| --- | --- | --- |
| **Pengehosan** | Berjalan dalam buku nota anda | Berjalan sebagai perkhidmatan dihoskan, mempunyai versi dan dilancarkan |
| **Identiti** | Token `az login` anda | Identiti terurus dengan RBAC berskop |
| **Keadaan** | Dalam memori, hilang apabila dimulakan semula | Disimpan secara luaran (stor thread, perkhidmatan memori) |
| **Kegagalan** | Anda melihat surih tindanan | Percubaan semula, sandaran, baris gilir surat mati, makluman |
| **Kos** | “Hanya beberapa sen” | Dijejak bagi setiap permintaan, dihalakan, dicache, diperuntukkan bajet |
| **Kualiti** | Anda menilai output secara visual | Dinilai secara automatik sebelum setiap keluaran |
| **Kepercayaan** | Anda meluluskan setiap tindakan | Dasar + penglibatan manusia untuk tindakan berisiko |

Ingat jadual ini. Setiap bahagian di bawah berkaitan dengan salah satu baris ini.

## Corak Penggunaan Ejen

Terdapat tiga corak yang akan anda gunakan, selalunya secara gabungan.

Sebelum memilih persekitaran masa jalan produksi, bandingkan [jenis ejen Microsoft secara ringkas dalam Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance). Pilih ejen prompt Foundry apabila model, arahan dan alat sudah mencukupi, atau ejen dihoskan apabila anda memerlukan rangka kerja, keadaan, middleware atau orkestrasi berbilang ejen anda sendiri. Ejen prompt dengan harness Microsoft Copilot (pratonton) menambah pengendalian fail, alat dan kemahiran berbilang langkah terurus, tetapi Microsoft tidak mengesyorkan pratonton ini untuk beban kerja produksi. Harness ialah pilihan masa jalan untuk ejen prompt, bukannya jenis ejen yang berasingan.

### 1. Ejen Dihoskan pada Klien

Objek ejen berada dalam *proses* aplikasi anda. Kod anda memanggil penyedia model secara langsung; gelung penaakulan berjalan dalam perkhidmatan anda. Inilah yang dilakukan oleh setiap pelajaran terdahulu.

- **Gunakannya apabila** anda memerlukan kawalan penuh terhadap gelung, middleware tersuai, atau anda membenamkan ejen dalam bahagian belakang sedia ada.
- **Timbang tara**: anda sendiri mengurus penskalaan, keadaan dan daya tahan.

### 2. Ejen Dihoskan (Foundry Agent Service)

Pakejkan kod ejen dan rangka kerja anda sendiri dalam bekas. Kod anda mengurus gelung penaakulan dan orkestrasi; Foundry menjalankan bekas serta menyediakan titik akhir, identiti, penskalaan dan kebolehcerapan. Ini berbeza daripada ejen prompt, yang orkestrasi turut diurus oleh Foundry.

- **Gunakannya apabila** anda memerlukan rangka kerja, keadaan, middleware atau orkestrasi berbilang ejen anda sendiri dengan pengehosan terurus Foundry.
- **Timbang tara**: anda masih menyelenggara logik dan kebergantungan ejen, walaupun Foundry mengurus pengehosan.

### 3. Aliran Kerja Ejen

Berbilang ejen (dan alat) digabungkan dalam graf dengan aliran kawalan yang jelas — langkah berjujukan, percabangan, nod kelulusan manusia dan titik semak tahan lama yang boleh dijeda dan disambung semula. Ini ialah keupayaan **Workflows** Microsoft Agent Framework yang digunakan pada skala penggunaan.

- **Gunakannya apabila** satu tugasan merangkumi beberapa ejen khusus atau memerlukan langkah kelulusan di pertengahan.
- **Timbang tara**: lebih banyak komponen yang perlu diurus; memerlukan kebolehcerapan pada peringkat orkestrasi.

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

Menggunakan ejen bukanlah tindakan sekali sahaja `push`. Ia ialah satu gelung, dan kelihatan seperti kitaran keluaran perisian kerana itulah sebenarnya.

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

Idea utama yang diteruskan daripada [Pelajaran 10](../10-ai-agents-production/README.md): **penilaian luar talian ialah pintu kawalan, bukan perkara sampingan.** Versi ejen baharu tidak akan dikeluarkan melainkan melepasi ambang penilaian anda. Kebolehcerapan dalam talian kemudian menyalurkan kegagalan dunia sebenar kembali ke set ujian luar talian anda. Itulah keseluruhan gelungnya.

## Strategi Penskalaan

Penskalaan ejen berbeza daripada penskalaan API web tanpa keadaan, kerana setiap permintaan boleh mencetuskan beberapa panggilan model dan alat yang mahal. Empat teknik menanggung sebahagian besar beban.

**Pengendalian permintaan tanpa keadaan.** Jangan simpan keadaan bagi setiap pengguna dalam memori proses anda. Simpan thread perbualan dalam stor thread Foundry atau perkhidmatan memori supaya mana-mana tika boleh mengendalikan mana-mana permintaan. Inilah yang membolehkan anda membuat penskalaan mendatar — tambah tika, tanpa sesi melekat.

**Penghalaan model.** Bukan setiap permintaan memerlukan model anda yang paling berkeupayaan (dan paling mahal) . Halakan permintaan mudah — pengelasan niat, jawapan fakta ringkas — kepada model kecil yang pantas, dan gunakan model besar hanya untuk penaakulan sebenar. Foundry **Model Router** boleh melakukannya untuk anda, atau anda boleh melaksanakan pengelas ringan sendiri. Anda akan membina versi DIY dalam makmal.

**Caching respons.** Banyak pertanyaan sokongan hampir serupa (“bagaimana cara menetapkan semula kata laluan saya?”). Cache jawapan kepada soalan lazim dan berikannya tanpa memanggil model langsung. Kadar cache hit yang sederhana pun dapat mengurangkan kos dan kependaman dengan ketara.

**Keserentakan dan kawalan aliran balik.** Penyedia model mempunyai had kadar. Hadkan keserentakan anda, gunakan percubaan semula dengan jeda eksponen dan kendalikan kegagalan dengan baik (respons beratur “kami sedang menguruskannya” lebih baik daripada ralat 500).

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

Anda tidak boleh mengendalikan perkara yang tidak dapat anda lihat. Seperti yang dibincangkan dalam Pelajaran 10, Microsoft Agent Framework mengeluarkan **OpenTelemetry** secara natif — setiap panggilan model, penggunaan alat dan langkah orkestrasi menjadi satu span. Dalam produksi, anda mengeksport span tersebut ke Microsoft Foundry (atau mana-mana bahagian belakang yang serasi dengan OTel) supaya anda boleh:

- Menjejaki aduan pelanggan dari hujung ke hujung merentas setiap panggilan model dan alat.
- Memantau kependaman p50/p95 dan kos setiap permintaan dari semasa ke semasa.
- Memberi amaran tentang lonjakan kadar ralat dan anomali kos sebelum pengguna anda (atau pasukan kewangan anda) menyedarinya.

```python
from agent_framework.observability import get_tracer

tracer = get_tracer()

with tracer.start_as_current_span("support_request") as span:
    span.set_attribute("customer.tier", "enterprise")
    span.set_attribute("routed.model", "gpt-6-luna")
    # agent execution is traced automatically inside this span
```

Atribut seperti `customer.tier` dan `routed.model` menukarkan timbunan surih kepada soalan yang boleh dijawab (“adakah pelanggan perusahaan terlalu kerap dihalakan kepada model kecil?”).

## Pengoptimuman Kos

Kos ejen dalam produksi didominasi oleh token. Tiga pengungkit, mengikut kesan:

1. **Pilih saiz model yang sesuai.** Model kecil yang melepasi pintu penilaian anda hampir selalu lebih murah daripada model besar yang turut melepasi pintu itu. Gunakan penilaian untuk *membuktikan* bahawa model kecil sudah memadai, bukannya memilih model terbesar sebagai langkah berjaga-jaga.
2. **Halakan mengikut kerumitan.** Seperti di atas — bayar harga model besar hanya untuk permintaan yang memerlukan penaakulan model besar.
3. **Gunakan caching secara meluas.** Panggilan model paling murah ialah panggilan yang tidak dibuat.

Pintu penilaian dan kawalan kos ialah disiplin yang sama dilihat dari dua sudut: penilaian memberitahu anda *paras minimum kualiti*, manakala penghalaan dan caching memastikan kos anda sedekat mungkin dengan *kos* paras minimum itu.

## Pertimbangan Penggunaan Perusahaan

**Tadbir urus.** Ejen Dihoskan mewarisi RBAC Foundry, keselamatan kandungan dan pengelogan audit. Berikan setiap ejen identiti terurus dengan keistimewaan minimum yang diperlukan — akses baca sahaja kepada pangkalan pengetahuan, akses berskop kepada API tiket, dan tidak lebih daripada itu.

**Penglibatan manusia.** Sesetengah tindakan terlalu besar kesannya untuk diautomasikan sepenuhnya — mengeluarkan bayaran balik, memadam akaun, merujuk kepada pasukan undang-undang. Microsoft Agent Framework menyokong alat yang **memerlukan kelulusan** : ejen mencadangkan tindakan, pelaksanaan dijeda, manusia meluluskan atau menolak, kemudian aliran kerja disambung semula. Anda telah melihat primitif ini dalam [Pelajaran 6](../06-building-trustworthy-agents/README.md); di sini anda menggunakannya.

**MCP dalam produksi.** [MCP](../11-agentic-protocols/README.md) membolehkan ejen anda menggunakan alat luaran melalui antara muka standard. Dalam produksi, anggap setiap pelayan MCP sebagai sempadan yang tidak dipercayai: tetapkan versi pelayan, jalankannya dengan identiti berskop, sahkan outputnya dan jangan sekali-kali dedahkan rahsia kepadanya. Pelayan MCP ialah kebergantungan, dan kebergantungan perlu ditampal, diaudit serta dihadkan kadarnya.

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

Tiga rajah itu — pembangunan, penggunaan, masa jalan — ialah ejen yang sama pada tiga peringkat hayatnya. Makmal seterusnya membimbing anda membinanya.

## Makmal Amali: Ejen Sokongan Pelanggan Sedia untuk Produksi

Buka [`code_samples/16-python-agent-framework.ipynb`](./code_samples/16-python-agent-framework.ipynb) dan ikuti langkahnya dari awal hingga akhir. Anda akan membina **ejen sokongan pelanggan Contoso** dengan setiap keperluan produksi disediakan:

1. **Panggilan alat** — semak status pesanan dan buka tiket sokongan.
2. **RAG** — jawab soalan dasar daripada pangkalan pengetahuan (Azure AI Search, dengan sandaran dalam memori supaya buku nota berjalan tanpa sumber Search).
3. **Memori** — ingat pelanggan sepanjang giliran perbualan.
4. **Penghalaan model** — pengelas kerumitan menghalakan setiap permintaan kepada model kecil atau besar.
5. **Caching respons** — soalan berulang dijawab daripada cache.
6. **Kelulusan manusia** — setiap bayaran balik dijeda untuk mendapatkan keputusan, dan bayaran balik melebihi ambang dihantar kepada seseorang untuk diluluskan.
7. **Saluran paip penilaian** — set ujian luar talian yang kecil memberikan skor kepada ejen dan bertindak sebagai pintu kawalan keluaran.
8. **Kebolehcerapan** — penjejakan OpenTelemetry bagi setiap permintaan.

### Panduan Langkah demi Langkah

Buku nota disusun supaya setiap keperluan produksi menjadi bahagian kendiri yang boleh dijalankan. Intinya ialah pengendali permintaan yang menggabungkan penghalaan dan caching:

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

Beginilah rupa pintu penilaian yang melindungi sesuatu keluaran:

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

Baca setiap baris — buku nota memastikan primitifnya sengaja ringkas supaya tiada apa-apa yang tersembunyi di sebalik panggilan rangka kerja.

## Mengesahkan Ejen yang Digunakan dengan Ujian Asap

Pintu penilaian di atas menjalankan *luar talian* terhadap objek ejen anda. Setelah ejen digunakan sebagai Ejen Dihoskan, anda memerlukan satu lagi semakan yang lebih murah: **adakah titik akhir yang digunakan itu benar-benar memberikan respons?**

Penggunaan yang "berjaya" hanya membuktikan bahawa satah kawalan menerima takrif tersebut — ia tidak membuktikan bahawa ejen memberikan respons. Kebergantungan yang tiada, penghalaan model yang salah atau sambungan yang tamat tempoh boleh menyebabkan penggunaan kelihatan berjaya tetapi tidak memberikan apa-apa respons. Satu **ujian asap** mengesannya dalam beberapa saat, pada setiap penggunaan, tanpa kos penilaian penuh.

Repositori ini menyediakan saluran paip ujian asap sedia guna yang dibina menggunakan [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub Action:

- **Catalog** — [`tests/lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) mengandungi gesaan dan penegasan untuk ejen sokongan Contoso (jawapan dasar berasaskan sumber, carian pesanan, kekal pada topik dan kesinambungan urutan perbualan berbilang giliran). Katalog untuk ejen dalam pelajaran lain turut disertakan — lihat [`tests/README.md`](../tests/README.md).
- **Workflow** — [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml) log masuk dengan Azure OIDC dan menghantar setiap gesaan melalui POST ke titik akhir Responses ejen, lalu menggagalkan tugas jika mana-mana penegasan tidak dipenuhi.

```yaml
- name: Smoke-test hosted agent
  uses: JFolberth/ai-smoketest@v1
  with:
    project_endpoint: ${{ inputs.project_endpoint }}
    agent_name: ContosoSupportAgent
    tests_file: tests/lesson-16-smoke-tests.json
```

Jalankannya daripada tab **Actions** setelah ejen anda digunakan, dengan memberikan titik akhir projek Foundry dan nama ejen. Identiti bersekutu memanggil titik akhir tanpa mengubah suai ejen: berikan peranan **Foundry Agent Consumer** kepada ejen, atau kepada projek untuk menguji berbilang ejen. Anggap lapisan-lapisan ini sebagai piramid: ujian asap menyemak (bolehkah dicapai dan memberikan respons?) dijalankan pada setiap penggunaan, penilaian luar talian menyemak (adakah ia cukup baik untuk dilancarkan?) dijalankan sebelum promosi, dan penilaian dalam talian menyemak (bagaimanakah prestasinya dalam penggunaan sebenar?) dijalankan secara berterusan.

## Semakan Pengetahuan

Uji pemahaman anda sebelum beralih kepada tugasan.

**1. Secara anggaran, berapa banyak bahagian ejen pengeluaran ialah "model", dan apakah yang membentuk selebihnya?**

<details>
<summary>Jawapan</summary>

Model hanya sebahagian kecil daripada sistem — sering dianggarkan sekitar 20%. Selebihnya ialah rangka kerja operasi: pengehosan dan pengversian, identiti dan RBAC, keadaan luaran, pengendalian kegagalan, penjejakan kos, penilaian dan kawalan manusia dalam gelung. Peralihan ke pengeluaran kebanyakannya melibatkan pembinaan segala-galanya *di sekeliling* gelung penaakulan.
</details>

**2. Bilakah anda patut memilih Ejen Dihoskan berbanding ejen yang dihoskan oleh klien?**

<details>
<summary>Jawapan</summary>

Pilih ejen dihoskan apabila anda mahu mengekalkan rangka kerja dan gelung penaakulan anda sendiri, sementara Foundry mengurus pengehosan kontena, titik akhir, penskalaan, identiti dan kebolehcerapan. Anda masih menyelenggara kod dan kebergantungan anda. Pilih ejen yang dihoskan oleh klien apabila kod itu perlu kekal dalam proses aplikasi anda sendiri; pilih ejen gesaan apabila anda mahu Foundry turut mengurus orkestrasi.
</details>

**3. Mengapakah ejen berskala perlu tidak menyimpan keadaan dalam memori prosesnya sendiri?**

<details>
<summary>Jawapan</summary>

Supaya mana-mana tika boleh mengendalikan mana-mana permintaan, sekali gus membolehkan penskalaan mendatar tanpa sesi melekit. Keadaan perbualan setiap pengguna disimpan di luar proses dalam stor utas atau perkhidmatan memori. Jika keadaan disimpan dalam memori proses, anda akan kehilangannya apabila proses dimulakan semula dan tidak dapat mengagihkan beban dengan bebas.
</details>

**4. Apakah masalah yang diselesaikan oleh penghalaan model, dan bagaimanakah kaitannya dengan penilaian?**

<details>
<summary>Jawapan</summary>

Penghalaan menghantar permintaan mudah kepada model kecil yang murah dan pantas, serta menyimpan model besar untuk penaakulan sebenar, sekali gus mengawal kependaman dan kos. Kaitannya dengan penilaian ialah penilaian yang *membuktikan* model kecil itu cukup baik untuk kelas permintaan tertentu — penghalaan tanpa penilaian hanyalah tekaan.
</details>

**5. Apakah itu "pintu penilaian" dan di manakah kedudukannya dalam kitar hayat?**

<details>
<summary>Jawapan</summary>

Pintu penilaian menjalankan set ujian luar talian terhadap versi ejen baharu dan menyekat penggunaan melainkan kadar lulus melepasi ambang. Kedudukannya antara "versi" dengan "guna" dalam kitar hayat, menjadikan kualiti prasyarat untuk keluaran dan bukannya sesuatu yang diperiksa selepas pelancaran.
</details>

**6. Mengapakah pelayan MCP harus dianggap sebagai sempadan yang tidak dipercayai dalam pengeluaran?**

<details>
<summary>Jawapan</summary>

Kerana pelayan itu ialah kebergantungan luaran yang dipanggil oleh ejen anda. Anda patut menetapkan versinya, menjalankannya dengan identiti berskop, mengesahkan outputnya, mengehadkan kadarnya dan tidak sekali-kali mendedahkan rahsia kepadanya — disiplin yang sama seperti yang anda gunakan untuk mana-mana kebergantungan pihak ketiga. Outputnya menjadi input kepada penaakulan ejen anda, jadi kepercayaan tanpa pengesahan merupakan risiko keselamatan.
</details>

**7. Apakah satu perubahan yang biasanya paling besar kesannya terhadap kos ejen pengeluaran, dan mengapa?**

<details>
<summary>Jawapan</summary>

Memilih saiz model yang sesuai — menggunakan model terkecil yang masih melepasi pintu penilaian anda. Kos didominasi oleh token, dan model lebih kecil yang memenuhi piawaian kualiti hampir sentiasa lebih murah daripada model lebih besar. Pengecachean dan penghalaan mengurangkan kos lagi, tetapi memilih model asas yang tepat memberikan kesan tertib pertama yang paling besar.
</details>

**8. Apakah peranan atribut span seperti `customer.tier` dan `routed.model` dalam kebolehcerapan?**

<details>
<summary>Jawapan</summary>

Atribut tersebut menukarkan jejak mentah kepada soalan perniagaan yang boleh dijawab. Tanpa atribut, anda hanya mempunyai paparan penuh span; dengannya, anda boleh bertanya, "adakah pelanggan perusahaan terlalu kerap dihalakan kepada model kecil?" atau "model manakah yang mengendalikan permintaan kami yang paling perlahan?" Atribut membolehkan anda menghiris telemetri mengikut dimensi yang penting untuk operasi anda.
</details>

## Tugasan

Ambil ejen sokongan pelanggan daripada makmal dan perkukuhkannya untuk senario tertentu: **ejen sokongan pengebilan langganan untuk syarikat SaaS.**

Penyerahan anda hendaklah:

1. **Gantikan alat** dengan alat yang berkaitan dengan pengebilan: `get_subscription_status`, `get_invoice`, dan `issue_credit` (kredit melebihi $50 memerlukan kelulusan manusia).
2. **Tambahkan tiga dokumen RAG** yang merangkumi dasar bayaran balik, kitaran pengebilan dan dasar pembatalan syarikat.
3. **Luaskan set penilaian** kepada sekurang-kurangnya lapan kes, termasuk sekurang-kurangnya dua kes yang *sepatutnya* mencetuskan laluan kelulusan manusia, dan sahkan bahawa pintu penilaian anda meluluskan atau menggagalkan penilaian dengan betul.
4. **Tambahkan satu laporan kos**: selepas menjalankan sepuluh pertanyaan bercampur melalui ejen; paparkan bilangan yang dihantar kepada model kecil, bilangan yang dihantar kepada model besar dan bilangan yang disediakan daripada cache.

Tulis satu perenggan ringkas (dalam sel Markdown) yang menerangkan peraturan penghalaan model yang anda pilih dan cara anda akan mengesahkannya menggunakan trafik sebenar. Tiada satu jawapan yang betul — penilaian dibuat berdasarkan sama ada aspek pengeluaran disepadukan dengan baik.

## Ringkasan

Dalam pelajaran ini, anda membawa ejen daripada prototaip kepada pengeluaran dengan Microsoft Foundry:

- Peralihan ke pengeluaran kebanyakannya melibatkan **rangka kerja operasi** di sekeliling model — pengehosan, identiti, keadaan, pengendalian kegagalan, kos, kualiti dan kepercayaan.
- Anda mempelajari tiga **corak penggunaan** — dihoskan oleh klien, Ejen Dihoskan dan Aliran Kerja Ejen — serta situasi yang sesuai untuk setiap satunya.
- Anda menelusuri **kitar hayat ejen**, yang melibatkan penilaian luar talian **sebagai pintu keluaran** dan kebolehcerapan dalam talian yang menyalurkan kegagalan kembali ke dalam set ujian.
- Anda menggunakan **strategi penskalaan** — reka bentuk tanpa keadaan, penghalaan model, pengecachean dan konkurensi terkawal — serta mengaitkannya dengan **pengoptimuman kos**.
- Anda mengintegrasikan **kawalan perusahaan**: seperti RBAC, kelulusan manusia dalam gelung dan integrasi MCP yang selamat untuk pengeluaran.
- Anda membina **ejen sokongan pelanggan sedia untuk pengeluaran** yang menggabungkan semua aspek ini dalam kod yang boleh dijalankan.

Pelajaran seterusnya menempuh perjalanan yang bertentangan: bukannya menskalakan ejen ke awan, anda akan membawanya *turun* ke satu mesin pembangun dan menjalankannya sepenuhnya secara setempat.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Dokumentasi Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank">Gambaran keseluruhan Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/azure/foundry/openai/how-to/model-router" target="_blank">Model Router dalam Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/search/search-what-is-azure-search" target="_blank">Azure AI Search</a>
- <a href="https://opentelemetry.io/" target="_blank">OpenTelemetry</a>
- <a href="https://github.com/marketplace/actions/ai-smoke-test" target="_blank">AI Smoke Test GitHub Action</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>

## Bersedia untuk dilancarkan?

Anda telah melihat rangka kerja operasi di sekeliling ejen pengeluaran: corak penggunaan, pintu penilaian, kebolehcerapan, kawalan kos dan perlindungan perusahaan. Pelajaran 17 dan 18 meneruskan kursus ini dengan ejen setempat dan keselamatan ejen. Untuk perjalanan pengeluaran berasingan dari hujung ke hujung yang menggabungkan amalan ini dalam satu ejen, terokai:

**[Membina Ejen AI dari Sifar hingga Pengeluaran](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** direka untuk diikuti mengikut turutan, dengan menggunakan satu contoh: **ejen Pengenalan Pembangun**. Contoh itu dibimbing melalui keseluruhan kitar hayat:

- **Reka bentuk**, kemudian **bina** menggunakan Microsoft Agent Framework.
- **Nilai** dalam Microsoft Foundry, menggunakan gagasan pintu keluaran yang sama seperti dalam pelajaran ini.
- **Gunakan** sebagai ejen dihoskan dan sediakannya untuk pengeluaran: tadbir urus, memori, koleksi alat melalui MCP dan A2A.

Kursus ini menghubungkan aspek pengeluaran yang dibincangkan di sini melalui keseluruhan kitar hayat satu ejen.

## Pelajaran Sebelumnya

[Membina Ejen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

## Pelajaran Seterusnya

[Mencipta Ejen AI Setempat](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->