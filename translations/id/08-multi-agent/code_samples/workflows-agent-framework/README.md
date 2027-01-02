# Membangun Aplikasi Multi-Agen dengan Microsoft Agent Framework Workflow

Tutorial ini akan memandu Anda memahami dan membangun aplikasi multi-agen menggunakan Microsoft Agent Framework. Kita akan mempelajari konsep inti sistem multi-agen, mendalami arsitektur komponen Workflow pada framework, dan membahas contoh praktis di Python dan .NET untuk berbagai pola alur kerja.

### Prasyarat Microsoft Foundry untuk alur kerja kondisional

Alur kerja kondisional Pelajaran 8 memerlukan proyek Foundry dengan deployment yang mendukung Responses API, output terstruktur, dan alat bawaan dalam sampel. Alur kerja ini juga memerlukan sumber daya berbayar **Grounding with Bing Search** yang terhubung ke proyek. Identitas yang telah masuk memerlukan peran **Foundry User** pada proyek dan izin untuk menggunakan koneksi Bing. Minta administrator proyek yang memiliki peran **Foundry Project Manager** untuk membuat atau mengubah koneksi. Ikuti [Penyiapan Kursus](../../../00-course-setup/README.md) untuk masuk ke Azure dan menyiapkan koneksi.

## 1\. Memahami Sistem Multi-Agen

Agen AI adalah sistem yang melampaui kemampuan Model Bahasa Besar standar (LLM). Sistem ini dapat memahami lingkungannya, mengambil keputusan, dan bertindak untuk mencapai tujuan tertentu. Sistem multi-agen melibatkan beberapa agen yang berkolaborasi untuk memecahkan masalah yang sulit atau mustahil ditangani sendiri oleh satu agen.

### Skenario Aplikasi Umum

  * **Pemecahan Masalah Kompleks**: Memecah tugas besar (misalnya, merencanakan acara tingkat perusahaan) menjadi subtugas yang lebih kecil dan ditangani oleh agen khusus (misalnya, agen anggaran, agen logistik, agen pemasaran).
  * **Asisten Virtual**: Agen asisten utama mendelegasikan tugas seperti penjadwalan, riset, dan pemesanan kepada agen khusus lainnya.
  * **Pembuatan Konten Otomatis**: Alur kerja ketika satu agen menyusun konten, agen lain meninjau keakuratan dan nadanya, lalu agen ketiga menerbitkannya.

### Pola Multi-Agen

Sistem multi-agen dapat diatur dalam beberapa pola yang menentukan cara agen-agen tersebut berinteraksi:

  * **Berurutan**: Agen bekerja dalam urutan yang telah ditentukan, seperti jalur perakitan. Output dari satu agen menjadi input bagi agen berikutnya.
  * **Serentak**: Agen bekerja secara paralel pada bagian tugas yang berbeda, lalu hasilnya digabungkan pada akhir proses.
  * **Kondisional**: Alur kerja mengikuti jalur yang berbeda berdasarkan output agen, serupa dengan pernyataan if-then-else.

## 2\. Arsitektur Workflow Microsoft Agent Framework

Sistem workflow Agent Framework adalah mesin orkestrasi canggih yang dirancang untuk mengelola interaksi kompleks di antara beberapa agen. Sistem ini dibangun dengan arsitektur berbasis graf yang menggunakan [model eksekusi bergaya Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), dengan pemrosesan yang berlangsung dalam langkah-langkah tersinkronisasi yang disebut "superstep".

### Komponen Inti

Arsitekturnya terdiri dari tiga bagian utama:

1.  **Executor**: Ini adalah unit pemrosesan dasar. Dalam contoh kita, sebuah `Agent` merupakan jenis executor. Setiap executor dapat memiliki beberapa penangan pesan yang otomatis dipanggil berdasarkan jenis pesan yang diterima.
2.  **Edge**: Komponen ini menentukan jalur yang dilalui pesan di antara executor. Edge dapat memiliki kondisi, sehingga informasi dapat diarahkan secara dinamis melalui graf alur kerja.
3.  **Workflow**: Komponen ini mengorkestrasi seluruh proses, mengelola executor, edge, dan keseluruhan alur eksekusi. Komponen ini memastikan pesan diproses dalam urutan yang benar dan mengalirkan peristiwa agar proses dapat diamati.

*Diagram yang menggambarkan komponen inti sistem workflow.*

Struktur ini memungkinkan pembangunan aplikasi yang andal dan dapat diskalakan dengan pola dasar seperti rantai berurutan, fan-out/fan-in untuk pemrosesan paralel, dan logika switch-case untuk alur kondisional.

## 3\. Contoh Praktis dan Analisis Kode

Sekarang, mari kita pelajari cara menerapkan berbagai pola alur kerja menggunakan framework ini. Kita akan melihat kode Python dan .NET untuk setiap contoh.

### Kasus 1: Alur Kerja Berurutan Dasar

Ini adalah pola paling sederhana, ketika output satu agen diteruskan langsung ke agen lain. Dalam skenario kita, sebuah hotel `FrontDesk` membuat rekomendasi perjalanan, yang kemudian ditinjau oleh agen `Concierge` .

*Diagram alur kerja FrontDesk -\> Concierge dasar.*

#### Latar Belakang Skenario

Seorang wisatawan meminta rekomendasi di Paris.

1.  Agen `FrontDesk` tersebut, yang dirancang agar ringkas, menyarankan untuk mengunjungi Museum Louvre.
2.  Agen `Concierge` tersebut, yang mengutamakan pengalaman autentik, menerima saran ini. Agen ini meninjau rekomendasi tersebut dan memberikan masukan dengan menyarankan alternatif yang lebih lokal dan tidak terlalu berorientasi pada wisatawan.

#### Analisis Implementasi Python

Dalam contoh Python, pertama-tama kita mendefinisikan dan membuat kedua agen, masing-masing dengan instruksi khusus.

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

Selanjutnya, `WorkflowBuilder` digunakan untuk menyusun graf. Komponen `front_desk_agent` memulai alur kerja dan meneruskan responsnya ke `reviewer_agent`. Respons peninjau menjadi output alur kerja.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Terakhir, alur kerja dijalankan dengan prompt awal dari pengguna.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Analisis Implementasi

Implementasi .NET mengikuti logika yang sangat mirip. Pertama, konstanta ditetapkan untuk nama dan instruksi agen.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agen .NET berbagi klien Responses yang didukung model dari proyek Microsoft Foundry. `WorkflowBuilder` mengarahkan rekomendasi dari resepsionis kepada peninjau.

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

Alur kerja kemudian dijalankan dengan pesan pengguna, dan hasilnya dialirkan kembali.

### Kasus 2: Alur Kerja Berurutan Multi-Langkah

Pola ini memperluas urutan dasar dengan menyertakan lebih banyak agen. Pola ini ideal untuk proses yang memerlukan beberapa tahap penyempurnaan atau transformasi.

#### Latar Belakang Skenario

Pengguna meminta penawaran furnitur berdasarkan deskripsi atau gambar ruang keluarga.

1.  **Sales-Agent**: Mengidentifikasi furnitur dan membuat daftar.
2.  **Price-Agent**: Menerima daftar barang dan memberikan rincian harga, termasuk opsi hemat, menengah, dan premium.
3.  **Quote-Agent**: Menerima daftar yang sudah diberi harga dan menyusunnya menjadi dokumen penawaran resmi dalam Markdown.

*Diagram alur kerja Sales -\> Price -\> Quote.*

#### Analisis Implementasi Python

Tiga agen didefinisikan, masing-masing dengan peran khusus. Workflow disusun menggunakan `add_edge` untuk membuat rantai: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Inputnya berupa deskripsi teks ruangan. Setiap agen meneruskan responsnya ke agen berikutnya. Respons agen penawaran menjadi output alur kerja.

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

#### .NET (C\#) Analisis Implementasi

Contoh .NET mencerminkan versi Python. Tiga agen (`salesAgent`, `priceAgent`, `quoteAgent`) dibuat. Komponen `WorkflowBuilder` menghubungkannya secara berurutan.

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

Pesan pengguna disusun dengan data gambar (sebagai byte) dan prompt teks. Metode `InProcessExecution.RunStreamingAsync` memulai alur kerja, dan output akhir diambil dari aliran.

### Kasus 3: Alur Kerja Serentak

Pola ini digunakan ketika tugas dapat dilakukan secara bersamaan untuk menghemat waktu. Pola ini melibatkan "fan-out" ke beberapa agen dan "fan-in" untuk menggabungkan hasilnya.

#### Latar Belakang Skenario

Pengguna meminta rencana perjalanan ke Seattle.

1.  **Dispatcher (Fan-Out)**: Permintaan pengguna dikirim ke dua agen secara bersamaan.
2.  **Researcher-Agent**: Meneliti objek wisata, cuaca, dan hal-hal penting untuk perjalanan ke Seattle pada bulan Desember.
3.  **Plan-Agent**: Secara mandiri membuat rencana perjalanan terperinci dari hari ke hari.
4.  **Aggregator (Fan-In)**: Output dari peneliti dan perencana dikumpulkan dan disajikan bersama sebagai hasil akhir.

*Diagram alur kerja serentak Researcher dan Planner.*

#### Analisis Implementasi Python

Notebook ini menggunakan sebuah `InputDispatcher` executor untuk mengirim permintaan yang sama kepada kedua agen. `WorkflowBuilder` kemudian melakukan fan-out pada pesan tersebut dan menetapkan kedua agen sebagai executor output:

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

Kedua agen menerima permintaan awal secara mandiri. Planner membuat rencana perjalanan berdasarkan permintaan tersebut; planner tidak dapat menggunakan respons Researcher dalam graf ini. Alirkan peristiwa output workflow untuk memberi label pada setiap jawaban berdasarkan `event.executor_id`; urutan penyelesaian dapat berbeda, jadi jangan menentukan makna berdasarkan posisi respons.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Jika Planner harus menggunakan temuan Researcher, gunakan edge berurutan alih-alih fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Graf berurutan meneruskan output Researcher ke Planner sebelum Planner dijalankan. Lihat [contoh workflow berurutan](#case-2-multi-step-sequential-workflow) untuk pola tersebut.

#### .NET (C\#) Analisis Implementasi

Di .NET, pola ini memerlukan definisi yang lebih eksplisit. Executor kustom (`ConcurrentStartExecutor` dan `ConcurrentAggregationExecutor`) dibuat untuk menangani logika fan-out dan fan-in.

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

Komponen `WorkflowBuilder` kemudian menggunakan `AddFanOutEdge` dan `AddFanInBarrierEdge` untuk menyusun graf dengan executor kustom tersebut dan agen.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Kasus 4: Alur Kerja Kondisional

Alur kerja kondisional memperkenalkan logika percabangan, sehingga sistem dapat mengambil jalur yang berbeda berdasarkan hasil antara.

#### Latar Belakang Skenario

Alur kerja ini mengotomatiskan pembuatan dan penerbitan tutorial teknis.

1.  **Evangelist-Agent**: Menulis draf tutorial berdasarkan kerangka dan URL yang diberikan.
2.  **ContentReviewer-Agent**: Meninjau draf. Agen ini memeriksa apakah jumlah katanya lebih dari 200.
3.  **Percabangan Kondisional**:
      * **Jika Disetujui (`Yes`)**: Alur kerja berlanjut ke `Publisher-Agent`.
      * **Jika Ditolak (`No`)**: Alur kerja berhenti dan mengeluarkan alasan penolakan.
4.  **Publisher-Agent**: Jika draf disetujui, agen ini menyimpan konten ke file Markdown.

#### Analisis Implementasi Python

Contoh ini menggunakan fungsi kustom, `select_targets`, untuk menerapkan logika kondisional. Fungsi ini diteruskan ke `add_multi_selection_edge_group` dan mengarahkan alur kerja berdasarkan `review_result` dari output peninjau.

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

Executor kustom seperti `to_reviewer_result` digunakan untuk mengurai output JSON dari agen dan mengubahnya menjadi objek bertipe kuat yang dapat diperiksa oleh fungsi pemilihan.

#### .NET (C\#) Analisis Implementasi

Di .NET, penyusun draf menggunakan koneksi Grounding with Bing Search proyek. Respons terstruktur dari peninjau menjadi sebuah `ReviewResult`; kondisi edge bertipe memilih publisher Code Interpreter atau pemberitahuan revisi.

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

Hanya `Yes` yang mencapai `publishExecutor`; `No` akan mengirim alasan dan draf kembali untuk direvisi. Executor peninjau menolak nilai lainnya.

## Kesimpulan

Microsoft Agent Framework Workflow menyediakan fondasi yang andal dan fleksibel untuk mengorkestrasi sistem multi-agen yang kompleks. Dengan memanfaatkan arsitektur berbasis graf dan komponen intinya, pengembang dapat merancang dan menerapkan alur kerja canggih di Python maupun .NET. Baik aplikasi Anda memerlukan pemrosesan berurutan yang sederhana, eksekusi paralel, maupun logika kondisional dinamis, framework ini menyediakan alat untuk membangun solusi bertenaga AI yang andal, dapat diskalakan, dan aman dari sisi tipe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->