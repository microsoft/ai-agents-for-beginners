# Membina Aplikasi Berbilang Ejen dengan Microsoft Agent Framework Workflow

Tutorial ini akan membimbing anda memahami dan membina aplikasi berbilang ejen menggunakan Microsoft Agent Framework. Kita akan meneroka konsep teras sistem berbilang ejen, mendalami seni bina komponen Workflow rangka kerja ini, dan meneliti contoh praktikal dalam Python dan .NET untuk pelbagai corak aliran kerja.

### Prasyarat Microsoft Foundry untuk aliran kerja bersyarat

Aliran kerja bersyarat Lesson 8 memerlukan projek Foundry dengan deployment yang menyokong Responses API, output berstruktur dan alat terbina dalam sampel. Aliran kerja ini juga memerlukan **Grounding with Bing Search** berbayar yang disambungkan kepada projek. Identiti yang telah log masuk memerlukan peranan **Foundry User** pada projek dan kebenaran untuk menggunakan sambungan Bing. Minta pentadbir projek yang mempunyai peranan **Foundry Project Manager** mencipta atau mengubah sambungan tersebut. Ikuti [Persediaan Kursus](../../../00-course-setup/README.md) untuk log masuk Azure dan persediaan sambungan.

## 1\. Memahami Sistem Berbilang Ejen

Ejen AI ialah sistem yang melangkaui keupayaan Model Bahasa Besar standard (LLM). Ejen AI boleh melihat persekitarannya, membuat keputusan dan mengambil tindakan untuk mencapai matlamat tertentu. Sistem berbilang ejen melibatkan beberapa ejen ini yang bekerjasama untuk menyelesaikan masalah yang sukar atau mustahil ditangani oleh satu ejen sahaja.

### Senario Aplikasi Lazim

  * **Penyelesaian Masalah Kompleks**: Memecahkan tugas besar (cth., merancang acara seluruh syarikat) kepada subtugas yang lebih kecil dan dikendalikan oleh ejen khusus (cth., ejen belanjawan, ejen logistik, ejen pemasaran).
  * **Pembantu Maya**: Ejen pembantu utama yang mewakilkan tugas seperti penjadualan, penyelidikan dan tempahan kepada ejen khusus yang lain.
  * **Penciptaan Kandungan Automatik**: Aliran kerja yang mana satu ejen menggubal kandungan, ejen lain menyemak ketepatan dan nada, dan ejen ketiga menerbitkannya.

### Corak Berbilang Ejen

Sistem berbilang ejen boleh disusun mengikut beberapa corak, yang menentukan cara ejen berinteraksi:

  * **Berjujukan**: Ejen bekerja mengikut urutan yang telah ditetapkan, seperti barisan pemasangan. Output satu ejen menjadi input untuk ejen seterusnya.
  * **Serentak**: Ejen bekerja secara selari pada bahagian tugas yang berbeza, dan hasilnya digabungkan pada akhirnya.
  * **Bersyarat**: Aliran kerja mengikut laluan yang berbeza berdasarkan output ejen, serupa dengan pernyataan if-then-else.

## 2\. Seni Bina Workflow Microsoft Agent Framework

Sistem aliran kerja Agent Framework ialah enjin orkestrasi lanjutan yang direka untuk mengurus interaksi kompleks antara berbilang ejen. Sistem ini dibina berasaskan seni bina graf yang menggunakan [model pelaksanaan gaya Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), yang memproses dalam langkah terselaras yang dipanggil “superstep”.

### Komponen Teras

Seni bina ini terdiri daripada tiga bahagian utama:

1.  **Pelaksana**: Inilah unit pemprosesan asas. Dalam contoh kita, satu `Agent` ialah sejenis pelaksana. Setiap pelaksana boleh mempunyai berbilang pengendali mesej yang dipanggil secara automatik berdasarkan jenis mesej yang diterima.
2.  **Pinggir**: Pinggir menentukan laluan yang diikuti oleh mesej antara pelaksana. Pinggir boleh mempunyai syarat, yang membolehkan maklumat dihalakan secara dinamik melalui graf aliran kerja.
3.  **Workflow**: Komponen ini mengatur keseluruhan proses dengan mengurus pelaksana, pinggir dan aliran pelaksanaan secara keseluruhan. Komponen ini memastikan mesej diproses mengikut urutan yang betul dan menstrim peristiwa untuk kebolehcerapan.

*Rajah yang menggambarkan komponen teras sistem aliran kerja.*

Struktur ini membolehkan aplikasi yang teguh dan boleh diskalakan dibina menggunakan corak asas seperti rantaian berjujukan, fan-out/fan-in untuk pemprosesan selari dan logik switch-case untuk aliran bersyarat.

## 3\. Contoh Praktikal dan Analisis Kod

Sekarang, mari kita terokai cara melaksanakan pelbagai corak aliran kerja menggunakan rangka kerja ini. Kita akan melihat kod Python dan .NET bagi setiap contoh.

### Kes 1: Aliran Kerja Berjujukan Asas

Ini ialah corak yang paling ringkas, apabila output satu ejen diserahkan terus kepada ejen lain. Senario kita melibatkan ejen hotel `FrontDesk` yang memberikan cadangan perjalanan, kemudian disemak oleh ejen `Concierge` .

*Rajah aliran kerja FrontDesk -\> Concierge asas.*

#### Latar Belakang Senario

Seorang pengembara meminta cadangan tempat untuk dikunjungi di Paris.

1.  Ejen `FrontDesk` yang direka untuk memberikan jawapan ringkas, mencadangkan lawatan ke Muzium Louvre.
2.  Ejen `Concierge` yang mengutamakan pengalaman autentik menerima cadangan ini. Ejen tersebut menyemak cadangan itu dan memberikan maklum balas dengan mencadangkan pilihan yang lebih tempatan dan kurang berorientasikan pelancong.

#### Analisis Pelaksanaan Python

Dalam contoh Python, mula-mula kita mentakrifkan dan mencipta dua ejen, setiap satunya dengan arahan khusus.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

Seterusnya, `WorkflowBuilder` digunakan untuk membina graf. Komponen `front_desk_agent` memulakan aliran kerja dan menyerahkan responsnya kepada `reviewer_agent`. Respons penyemak ialah output aliran kerja.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Akhir sekali, aliran kerja dilaksanakan dengan gesaan awal pengguna.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analisis Pelaksanaan

Pelaksanaan .NET mengikut logik yang hampir sama. Mula-mula, pemalar ditakrifkan untuk nama dan arahan ejen.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Ejen .NET berkongsi klien Responses yang disokong model daripada projek Microsoft Foundry. `WorkflowBuilder` menghalakan cadangan daripada kaunter hadapan kepada penyemak.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

Aliran kerja kemudian dijalankan dengan mesej pengguna, dan hasilnya distrim kembali.

### Kes 2: Aliran Kerja Berjujukan Berbilang Langkah

Corak ini memperluas urutan asas dengan menyertakan lebih banyak ejen. Corak ini sesuai untuk proses yang memerlukan berbilang peringkat penambahbaikan atau transformasi.

#### Latar Belakang Senario

Pengguna meminta sebut harga perabot berdasarkan penerangan atau imej ruang tamu.

1.  **Ejen Jualan**: Mengenal pasti item perabot dan menghasilkan senarai.
2.  **Ejen Harga**: Mengambil senarai item dan memberikan pecahan harga terperinci, termasuk pilihan bajet, kelas pertengahan dan premium.
3.  **Ejen Sebut Harga**: Menerima senarai yang telah ditentukan harganya dan memformatkannya sebagai dokumen sebut harga rasmi dalam Markdown.

*Rajah aliran kerja Jualan -\> Harga -\> Sebut Harga.*

#### Analisis Pelaksanaan Python

Tiga ejen ditakrifkan, setiap satunya dengan peranan khusus. Aliran kerja dibina menggunakan `add_edge` untuk menghasilkan rantaian: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

Inputnya ialah penerangan teks tentang bilik tersebut. Setiap ejen menyerahkan responsnya kepada ejen seterusnya. Respons ejen sebut harga ialah output aliran kerja.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) Analisis Pelaksanaan

Contoh .NET menyamai versi Python. Tiga ejen (`salesAgent`, `priceAgent`, `quoteAgent`) dicipta. Komponen `WorkflowBuilder` menghubungkan ejen-ejen tersebut secara berjujukan.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

Mesej pengguna dibina dengan data imej (sebagai bait) dan gesaan teks. Kaedah `InProcessExecution.RunStreamingAsync` memulakan aliran kerja, dan output akhir diperoleh daripada strim.

### Kes 3: Aliran Kerja Serentak

Corak ini digunakan apabila tugas boleh dilaksanakan serentak untuk menjimatkan masa. Corak ini melibatkan “fan-out” kepada berbilang ejen dan “fan-in” untuk menggabungkan hasilnya.

#### Latar Belakang Senario

Pengguna meminta rancangan perjalanan ke Seattle.

1.  **Pengagih (Fan-Out)**: Permintaan pengguna dihantar kepada dua ejen pada masa yang sama.
2.  **Ejen Penyelidik**: Menyelidik tarikan, cuaca dan pertimbangan utama untuk perjalanan ke Seattle pada bulan Disember.
3.  **Ejen Perancang**: Secara kendiri menyediakan jadual perjalanan terperinci mengikut hari.
4.  **Pengagregat (Fan-In)**: Output daripada penyelidik dan perancang dikumpulkan dan dipaparkan bersama sebagai hasil akhir.

*Rajah aliran kerja serentak Penyelidik dan Perancang.*

#### Analisis Pelaksanaan Python

Notebook ini menggunakan `InputDispatcher` pelaksana untuk menghantar permintaan yang sama kepada kedua-dua ejen. `WorkflowBuilder` kemudian mengagihkan mesej itu kepada kedua-dua ejen dan menetapkan kedua-duanya sebagai pelaksana output:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

Kedua-dua ejen menerima permintaan asal secara berasingan. Perancang menyediakan jadual perjalanan berdasarkan permintaan itu; dalam graf ini, perancang tidak boleh menggunakan respons penyelidik. Strimkan peristiwa output aliran kerja untuk melabelkan setiap jawapan dengan `event.executor_id`; urutan penyelesaian boleh berbeza-beza, jadi jangan anggap kedudukan respons membawa maksud tertentu.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Jika perancang perlu menggunakan dapatan penyelidik, gunakan pinggir berjujukan dan bukannya fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Graf berjujukan menyerahkan output penyelidik kepada perancang sebelum perancang dijalankan. Lihat [contoh aliran kerja berjujukan](#case-2-multi-step-sequential-workflow) untuk corak tersebut.

#### .NET (C\#) Analisis Pelaksanaan

Dalam .NET, corak ini memerlukan takrifan yang lebih jelas. Pelaksana tersuai (`ConcurrentStartExecutor` dan `ConcurrentAggregationExecutor`) dicipta untuk mengendalikan logik fan-out dan fan-in.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

Komponen `WorkflowBuilder` kemudian menggunakan `AddFanOutEdge` dan `AddFanInBarrierEdge` untuk membina graf dengan pelaksana tersuai ini dan ejen-ejen tersebut.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Kes 4: Aliran Kerja Bersyarat

Aliran kerja bersyarat memperkenalkan logik percabangan, yang membolehkan sistem mengambil laluan berbeza berdasarkan hasil perantaraan.

#### Latar Belakang Senario

Aliran kerja ini mengautomatikkan penciptaan dan penerbitan tutorial teknikal.

1.  **Ejen Penerang**: Menulis draf tutorial berdasarkan rangka dan URL yang diberikan.
2.  **Ejen Penyemak Kandungan**: Menyemak draf. Ejen ini memeriksa sama ada jumlah perkataan melebihi 200 patah perkataan.
3.  **Cabang Bersyarat**:
      * **Jika Diluluskan (`Yes`)**: Aliran kerja diteruskan kepada `Publisher-Agent`.
      * **Jika Ditolak (`No`)**: Aliran kerja berhenti dan mengeluarkan sebab penolakan.
4.  **Ejen Penerbit**: Jika draf diluluskan, ejen ini menyimpan kandungan ke fail Markdown.

#### Analisis Pelaksanaan Python

Contoh ini menggunakan fungsi tersuai, `select_targets`, untuk melaksanakan logik bersyarat. Fungsi ini dihantar kepada `add_multi_selection_edge_group` dan mengarahkan aliran kerja berdasarkan medan `review_result` daripada output penyemak.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

Pelaksana tersuai seperti `to_reviewer_result` digunakan untuk menghuraikan output JSON daripada ejen dan menukarkannya kepada objek bertip kuat yang boleh diperiksa oleh fungsi pemilihan.

#### .NET (C\#) Analisis Pelaksanaan

Dalam .NET, penggubal menggunakan sambungan Grounding with Bing Search projek. Respons berstruktur penyemak menjadi `ReviewResult`; syarat pinggir bertip memilih penerbit Code Interpreter atau notis semakan semula.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

Hanya `Yes` mencapai `publishExecutor`; `No` menghantar sebab dan draf kembali untuk semakan semula. Pelaksana penyemak menolak sebarang nilai lain.

## Kesimpulan

Microsoft Agent Framework Workflow menyediakan asas yang teguh dan fleksibel untuk mengatur sistem berbilang ejen yang kompleks. Dengan memanfaatkan seni bina berasaskan graf dan komponen terasnya, pembangun boleh mereka bentuk dan melaksanakan aliran kerja yang canggih dalam Python dan .NET. Sama ada aplikasi anda memerlukan pemprosesan berjujukan yang ringkas, pelaksanaan selari atau logik bersyarat dinamik, rangka kerja ini menawarkan alat untuk membina penyelesaian berkuasa AI yang berkuasa, boleh diskalakan dan selamat dari segi jenis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->