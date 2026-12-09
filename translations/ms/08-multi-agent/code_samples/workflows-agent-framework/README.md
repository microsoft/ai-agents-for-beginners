# Membina Aplikasi Berbilang Ejen dengan Aliran Kerja Microsoft Agent Framework

Tutorial ini akan membimbing anda memahami dan membina aplikasi berbilang ejen menggunakan Microsoft Agent Framework. Kita akan meneroka konsep teras sistem berbilang ejen, mendalami seni bina komponen Workflow rangka kerja ini, dan menelusuri contoh praktikal dalam Python dan .NET untuk pelbagai corak aliran kerja.

### Prasyarat Microsoft Foundry untuk aliran kerja bersyarat

Aliran kerja bersyarat Lesson 8 memerlukan projek Foundry dengan penggunaan yang menyokong Responses API, output berstruktur dan alat terbina dalam sampel. Aliran kerja ini juga memerlukan sumber **Grounding with Bing Search** berbayar yang disambungkan kepada projek. Identiti yang telah log masuk memerlukan peranan **Foundry User** pada projek dan kebenaran untuk menggunakan sambungan Bing. Minta pentadbir projek yang mempunyai peranan **Foundry Project Manager** untuk mencipta atau mengubah sambungan tersebut. Ikuti [Persediaan Kursus](../../../00-course-setup/README.md) untuk log masuk Azure dan menyediakan sambungan.

## 1\. Memahami Sistem Berbilang Ejen

Ejen AI ialah sistem yang melangkaui keupayaan Model Bahasa Besar (LLM) standard. Ejen ini boleh melihat persekitarannya, membuat keputusan dan mengambil tindakan untuk mencapai matlamat tertentu. Sistem berbilang ejen melibatkan beberapa ejen yang bekerjasama untuk menyelesaikan masalah yang sukar atau mustahil dikendalikan oleh satu ejen sahaja.

### Senario Aplikasi Lazim

  * **Penyelesaian Masalah Kompleks**: Memecahkan tugasan besar (cth., merancang acara seluruh syarikat) kepada subtugasan yang lebih kecil, dikendalikan oleh ejen khusus (cth., ejen belanjawan, ejen logistik, ejen pemasaran).
  * **Pembantu Maya**: Ejen pembantu utama yang mewakilkan tugasan seperti penjadualan, penyelidikan dan tempahan kepada ejen khusus yang lain.
  * **Penciptaan Kandungan Automatik**: Aliran kerja yang membolehkan satu ejen merangka kandungan, ejen lain menyemaknya dari segi ketepatan dan nada, dan ejen ketiga menerbitkannya.

### Corak Berbilang Ejen

Sistem berbilang ejen boleh disusun mengikut beberapa corak yang menentukan cara ejen berinteraksi:

  * **Berjujukan**: Ejen bekerja mengikut susunan yang telah ditetapkan, seperti barisan pemasangan. Output daripada satu ejen menjadi input untuk ejen seterusnya.
  * **Serentak**: Ejen bekerja secara selari pada bahagian tugasan yang berlainan, dan hasilnya digabungkan pada akhirnya.
  * **Bersyarat**: Aliran kerja mengikuti laluan yang berbeza berdasarkan output ejen, serupa dengan pernyataan if-then-else.

## 2\. Seni Bina Aliran Kerja Microsoft Agent Framework

Sistem aliran kerja Agent Framework ialah enjin orkestrasi lanjutan yang direka untuk mengurus interaksi kompleks antara berbilang ejen. Sistem ini dibina pada seni bina berasaskan graf yang menggunakan [model pelaksanaan gaya Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), yang memproses maklumat dalam langkah terselaras yang dipanggil "superstep".

### Komponen Teras

Seni bina ini terdiri daripada tiga bahagian utama:

1.  **Pelaksana**: Ini ialah unit pemprosesan asas. Dalam contoh kita, `Agent` ialah sejenis pelaksana. Setiap pelaksana boleh mempunyai berbilang pengendali mesej yang dipanggil secara automatik berdasarkan jenis mesej yang diterima.
2.  **Sisi**: Ini menentukan laluan yang dilalui oleh mesej antara pelaksana. Sisi boleh mempunyai syarat, yang membolehkan penghalaan maklumat secara dinamik melalui graf aliran kerja.
3.  **Aliran Kerja**: Komponen ini mengorkestrakan keseluruhan proses dengan mengurus pelaksana, sisi dan aliran pelaksanaan secara keseluruhan. Komponen ini memastikan mesej diproses mengikut susunan yang betul dan menstrimkan peristiwa untuk pemerhatian.

*Rajah yang menggambarkan komponen teras sistem aliran kerja.*

Struktur ini membolehkan pembinaan aplikasi yang teguh dan boleh diskalakan menggunakan corak asas seperti rantaian berjujukan, fan-out/fan-in untuk pemprosesan selari, dan logik switch-case untuk aliran bersyarat.

## 3\. Contoh Praktikal dan Analisis Kod

Sekarang, mari kita terokai cara melaksanakan pelbagai corak aliran kerja menggunakan rangka kerja ini. Kita akan melihat kod Python dan .NET untuk setiap contoh.

### Kes 1: Aliran Kerja Berjujukan Asas

Ini ialah corak paling mudah, yang menghantar output satu ejen secara langsung kepada ejen yang lain. Senario kita melibatkan ejen `FrontDesk` hotel yang memberikan cadangan perjalanan, kemudian cadangan itu disemak oleh ejen `Concierge`.

*Rajah aliran kerja FrontDesk -\> Concierge asas.*

#### Latar Belakang Senario

Seorang pengembara meminta cadangan di Paris.

1.  Ejen `FrontDesk`, yang direka untuk memberikan jawapan ringkas, mencadangkan lawatan ke Muzium Louvre.
2.  Ejen `Concierge`, yang mengutamakan pengalaman autentik, menerima cadangan ini. Ejen tersebut menyemak cadangan itu dan memberikan maklum balas dengan mencadangkan pilihan yang lebih setempat dan kurang berorientasikan pelancong.

#### Analisis Pelaksanaan Python

Dalam contoh Python, kita mula-mula mentakrifkan dan mencipta dua ejen, masing-masing dengan arahan khusus.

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

Seterusnya, `WorkflowBuilder` digunakan untuk membina graf. `front_desk_agent` ditetapkan sebagai titik permulaan, dan satu sisi dicipta untuk menyambungkan outputnya kepada `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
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

#### Analisis Pelaksanaan .NET (C\#)

Pelaksanaan .NET mengikuti logik yang hampir sama. Mula-mula, pemalar ditakrifkan untuk nama dan arahan ejen.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Ejen .NET berkongsi klien Responses yang disokong model daripada projek Microsoft Foundry. `WorkflowBuilder` menghalakan cadangan kaunter hadapan kepada penyemak.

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

Aliran kerja kemudiannya dijalankan dengan mesej pengguna, dan hasilnya distrimkan kembali.

### Kes 2: Aliran Kerja Berjujukan Berbilang Langkah

Corak ini mengembangkan urutan asas dengan menyertakan lebih banyak ejen. Corak ini sesuai untuk proses yang memerlukan berbilang peringkat pemurnian atau transformasi.

#### Latar Belakang Senario

Seorang pengguna memberikan imej ruang tamu dan meminta sebut harga perabot.

1.  **Sales-Agent**: Mengenal pasti item perabot dalam imej dan membuat senarai.
2.  **Price-Agent**: Mengambil senarai item dan memberikan pecahan harga terperinci, termasuk pilihan bajet, julat sederhana dan premium.
3.  **Quote-Agent**: Menerima senarai berharga dan memformatkannya sebagai dokumen sebut harga rasmi dalam Markdown.

*Rajah aliran kerja Sales -\> Price -\> Quote.*

#### Analisis Pelaksanaan Python

Tiga ejen ditakrifkan, masing-masing dengan peranan khusus. Aliran kerja dibina menggunakan `add_edge` untuk mencipta rantaian: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Input ialah `ChatMessage` yang merangkumi teks dan URI imej. Rangka kerja ini mengendalikan penghantaran output setiap ejen kepada ejen seterusnya dalam urutan sehingga sebut harga akhir dijana.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### Analisis Pelaksanaan .NET (C\#)

Contoh .NET mencerminkan versi Python. Tiga ejen (`salesAgent`, `priceAgent`, `quoteAgent`) dicipta. `WorkflowBuilder` menghubungkan mereka secara berjujukan.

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

Corak ini digunakan apabila tugasan boleh dilaksanakan serentak untuk menjimatkan masa. Corak ini melibatkan "fan-out" kepada berbilang ejen dan "fan-in" untuk menggabungkan hasilnya.

#### Latar Belakang Senario

Seorang pengguna meminta rancangan perjalanan ke Seattle.

1.  **Dispatcher (Fan-Out)**: Permintaan pengguna dihantar kepada dua ejen pada masa yang sama.
2.  **Researcher-Agent**: Menyelidik tarikan, cuaca dan pertimbangan utama untuk perjalanan ke Seattle pada bulan Disember.
3.  **Plan-Agent**: Secara berasingan menyediakan jadual perjalanan terperinci dari hari ke hari.
4.  **Aggregator (Fan-In)**: Output daripada penyelidik dan perancang dikumpulkan dan dipersembahkan bersama sebagai hasil akhir.

*Rajah aliran kerja serentak Researcher dan Planner.*

#### Analisis Pelaksanaan Python

Buku nota ini menggunakan pelaksana `InputDispatcher` untuk menghantar permintaan yang sama kepada kedua-dua ejen. `WorkflowBuilder` kemudian menyebarkan mesej itu kepada kedua-duanya dan menetapkan kedua-dua ejen sebagai pelaksana output:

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

Kedua-dua ejen menerima permintaan asal secara berasingan. Perancang menyediakan jadual perjalanan daripada permintaan itu; perancang tidak boleh menggunakan respons penyelidik dalam graf ini. Strimkan peristiwa output aliran kerja untuk melabelkan setiap jawapan dengan `event.executor_id`; susunan selesai boleh berubah-ubah, jadi jangan membuat andaian berdasarkan kedudukan respons.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Jika perancang perlu menggunakan dapatan penyelidik, gunakan sisi berjujukan dan bukannya fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Graf berjujukan menghantar output penyelidik kepada perancang sebelum perancang dijalankan. Lihat [contoh aliran kerja berjujukan](#case-2-multi-step-sequential-workflow) untuk corak ini.

#### Analisis Pelaksanaan .NET (C\#)

Dalam .NET, corak ini memerlukan takrifan yang lebih eksplisit. Pelaksana tersuai (`ConcurrentStartExecutor` dan `ConcurrentAggregationExecutor`) dicipta untuk mengendalikan logik fan-out dan fan-in.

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

`WorkflowBuilder` kemudian menggunakan `AddFanOutEdge` dan `AddFanInBarrierEdge` untuk membina graf dengan pelaksana tersuai ini dan ejen-ejen tersebut.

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

Aliran kerja ini mengautomasikan penciptaan dan penerbitan tutorial teknikal.

1.  **Evangelist-Agent**: Menulis draf tutorial berdasarkan rangka dan URL yang diberikan.
2.  **ContentReviewer-Agent**: Menyemak draf. Ejen ini memeriksa sama ada jumlah perkataan melebihi 200 patah perkataan.
3.  **Cabang Bersyarat**:
      * **Jika Diluluskan (`Yes`)**: Aliran kerja diteruskan ke `Publisher-Agent`.
      * **Jika Ditolak (`No`)**: Aliran kerja berhenti dan mengeluarkan sebab penolakan.
4.  **Publisher-Agent**: Jika draf diluluskan, ejen ini menyimpan kandungan ke dalam fail Markdown.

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
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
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

Pelaksana tersuai seperti `to_reviewer_result` digunakan untuk menghurai output JSON daripada ejen dan menukarkannya kepada objek bertip kuat yang boleh diperiksa oleh fungsi pemilihan.

#### Analisis Pelaksanaan .NET (C\#)

Dalam .NET, penggubal menggunakan sambungan Grounding with Bing Search projek. Respons berstruktur penyemak menjadi `ReviewResult`; syarat sisi bertip memilih penerbit Code Interpreter atau notis semakan semula.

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

Hanya `Yes` mencapai `publishExecutor`; `No` menghantar sebab dan draf kembali untuk disemak semula. Pelaksana semakan menolak sebarang nilai lain.

## Kesimpulan

Microsoft Agent Framework Workflow menyediakan asas yang teguh dan fleksibel untuk mengorkestrakan sistem berbilang ejen yang kompleks. Dengan memanfaatkan seni bina berasaskan graf dan komponen terasnya, pembangun boleh mereka bentuk dan melaksanakan aliran kerja canggih dalam Python dan .NET. Sama ada aplikasi anda memerlukan pemprosesan berjujukan yang ringkas, pelaksanaan selari atau logik bersyarat yang dinamik, rangka kerja ini menyediakan alat untuk membina penyelesaian berkuasa AI yang mantap, boleh diskalakan dan selamat dari segi jenis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->