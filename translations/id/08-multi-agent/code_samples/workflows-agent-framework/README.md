# Membangun Aplikasi Multi-Agen dengan Workflow Microsoft Agent Framework

Tutorial ini akan memandu Anda memahami dan membangun aplikasi multi-agen menggunakan Microsoft Agent Framework. Kita akan menjelajahi konsep inti sistem multi-agen, mendalami arsitektur komponen Workflow framework, dan membahas contoh praktis dalam Python dan .NET untuk berbagai pola alur kerja.

### Prasyarat Microsoft Foundry untuk alur kerja kondisional

Alur kerja kondisional Pelajaran 8 memerlukan proyek Foundry dengan deployment yang mendukung Responses API, output terstruktur, dan alat bawaan sampel. Alur kerja ini juga memerlukan sumber daya **Grounding with Bing Search** berbayar yang terhubung ke proyek. Identitas yang masuk memerlukan peran **Foundry User** pada proyek dan izin untuk menggunakan koneksi Bing. Mintalah administrator proyek dengan peran **Foundry Project Manager** untuk membuat atau mengubah koneksi. Ikuti [Penyiapan Kursus](../../../00-course-setup/README.md) untuk masuk ke Azure dan menyiapkan koneksi.

## 1\. Memahami Sistem Multi-Agen

Agen AI adalah sistem yang melampaui kemampuan Large Language Model (LLM) standar. Agen dapat memahami lingkungannya, mengambil keputusan, dan melakukan tindakan untuk mencapai tujuan tertentu. Sistem multi-agen melibatkan beberapa agen yang berkolaborasi untuk memecahkan masalah yang sulit atau mustahil ditangani oleh satu agen saja.

### Skenario Aplikasi Umum

  * **Pemecahan Masalah Kompleks**: Memecah tugas besar (misalnya, merencanakan acara seluruh perusahaan) menjadi sub-tugas yang lebih kecil yang ditangani oleh agen khusus (misalnya, agen anggaran, agen logistik, agen pemasaran).
  * **Asisten Virtual**: Agen asisten utama mendelegasikan tugas seperti penjadwalan, riset, dan pemesanan kepada agen khusus lainnya.
  * **Pembuatan Konten Otomatis**: Alur kerja ketika satu agen menyusun draf konten, agen lain meninjau keakuratan dan nadanya, dan agen ketiga menerbitkannya.

### Pola Multi-Agen

Sistem multi-agen dapat diatur dalam beberapa pola yang menentukan cara mereka berinteraksi:

  * **Berurutan**: Agen bekerja dalam urutan yang telah ditentukan, seperti jalur perakitan. Output satu agen menjadi input bagi agen berikutnya.
  * **Serentak**: Agen bekerja secara paralel pada bagian tugas yang berbeda, lalu hasilnya digabungkan pada akhir proses.
  * **Kondisional**: Alur kerja mengikuti jalur yang berbeda berdasarkan output agen, serupa dengan pernyataan if-then-else.

## 2\. Arsitektur Workflow Microsoft Agent Framework

Sistem alur kerja Agent Framework adalah mesin orkestrasi canggih yang dirancang untuk mengelola interaksi kompleks antara beberapa agen. Sistem ini dibangun di atas arsitektur berbasis graf yang menggunakan [model eksekusi bergaya Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), dengan pemrosesan yang berlangsung dalam langkah-langkah tersinkronisasi yang disebut "superstep."

### Komponen Inti

Arsitektur ini terdiri dari tiga bagian utama:

1.  **Executor**: Ini adalah unit pemrosesan dasar. Dalam contoh kita, `Agent` adalah salah satu jenis executor. Setiap executor dapat memiliki beberapa penangan pesan yang otomatis dipanggil berdasarkan jenis pesan yang diterima.
2.  **Edge**: Ini menentukan jalur yang dilalui pesan di antara executor. Edge dapat memiliki kondisi yang memungkinkan perutean informasi secara dinamis melalui graf alur kerja.
3.  **Workflow**: Komponen ini mengorkestrasi seluruh proses dengan mengelola executor, edge, dan keseluruhan alur eksekusi. Komponen ini memastikan bahwa pesan diproses dalam urutan yang benar dan mengalirkan peristiwa untuk observabilitas.

*Diagram yang mengilustrasikan komponen inti sistem alur kerja.*

Struktur ini memungkinkan pembangunan aplikasi yang tangguh dan dapat diskalakan menggunakan pola dasar seperti rangkaian berurutan, fan-out/fan-in untuk pemrosesan paralel, dan logika switch-case untuk alur kondisional.

## 3\. Contoh Praktis dan Analisis Kode

Sekarang, mari kita jelajahi cara menerapkan berbagai pola alur kerja menggunakan framework ini. Kita akan melihat kode Python dan .NET untuk setiap contoh.

### Kasus 1: Alur Kerja Berurutan Dasar

Ini adalah pola paling sederhana, ketika output satu agen langsung diteruskan ke agen lain. Skenario kita melibatkan agen `FrontDesk` hotel yang memberikan rekomendasi perjalanan, yang kemudian ditinjau oleh agen `Concierge`.

*Diagram alur kerja FrontDesk -\> Concierge dasar.*

#### Latar Belakang Skenario

Seorang wisatawan meminta rekomendasi di Paris.

1.  Agen `FrontDesk`, yang dirancang untuk memberikan jawaban singkat, menyarankan untuk mengunjungi Museum Louvre.
2.  Agen `Concierge`, yang mengutamakan pengalaman autentik, menerima saran ini. Agen tersebut meninjau rekomendasi dan memberikan masukan, dengan menyarankan alternatif yang lebih lokal dan tidak terlalu ramai wisatawan.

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

Selanjutnya, `WorkflowBuilder` digunakan untuk membangun graf. `front_desk_agent` ditetapkan sebagai titik awal, lalu sebuah edge dibuat untuk menghubungkan outputnya ke `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Terakhir, alur kerja dijalankan dengan prompt pengguna sebagai input awal.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Analisis Implementasi .NET (C\#)

Implementasi .NET mengikuti logika yang sangat mirip. Pertama, konstanta untuk nama dan instruksi agen didefinisikan.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Agen .NET berbagi klien Responses yang didukung model dari proyek Microsoft Foundry. `WorkflowBuilder` merutekan rekomendasi meja depan ke peninjau.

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

Pola ini memperluas urutan dasar dengan menambahkan lebih banyak agen. Pola ini ideal untuk proses yang memerlukan beberapa tahap penyempurnaan atau transformasi.

#### Latar Belakang Skenario

Seorang pengguna memberikan gambar ruang tamu dan meminta penawaran harga furnitur.

1.  **Agen-Penjualan**: Mengidentifikasi barang-barang furnitur dalam gambar dan membuat daftar.
2.  **Agen-Harga**: Menerima daftar barang dan memberikan perincian harga yang mendetail, termasuk opsi hemat, menengah, dan premium.
3.  **Agen-Penawaran**: Menerima daftar barang yang sudah diberi harga dan memformatnya menjadi dokumen penawaran resmi dalam Markdown.

*Diagram alur kerja Penjualan -\> Harga -\> Penawaran.*

#### Analisis Implementasi Python

Tiga agen didefinisikan, masing-masing dengan peran khusus. Alur kerja dibangun menggunakan `add_edge` untuk membuat rangkaian: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Inputnya adalah `ChatMessage` yang mencakup teks dan URI gambar. Framework menangani penerusan output setiap agen ke agen berikutnya dalam urutan hingga penawaran akhir dibuat.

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

#### Analisis Implementasi .NET (C\#)

Contoh .NET mencerminkan versi Python. Tiga agen (`salesAgent`, `priceAgent`, `quoteAgent`) dibuat. `WorkflowBuilder` menghubungkan mereka secara berurutan.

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

Pesan pengguna dibuat dengan data gambar (sebagai byte) dan prompt teks. Metode `InProcessExecution.RunStreamingAsync` memulai alur kerja, dan output akhir diambil dari aliran.

### Kasus 3: Alur Kerja Serentak

Pola ini digunakan ketika tugas dapat dilakukan secara bersamaan untuk menghemat waktu. Pola ini melibatkan "fan-out" ke beberapa agen dan "fan-in" untuk menggabungkan hasil.

#### Latar Belakang Skenario

Seorang pengguna meminta rencana perjalanan ke Seattle.

1.  **Dispatcher (Fan-Out)**: Permintaan pengguna dikirim ke dua agen sekaligus.
2.  **Agen-Peneliti**: Meneliti objek wisata, cuaca, dan pertimbangan utama untuk perjalanan ke Seattle pada bulan Desember.
3.  **Agen-Perencana**: Secara mandiri membuat rencana perjalanan terperinci untuk setiap hari.
4.  **Aggregator (Fan-In)**: Output dari peneliti dan perencana dikumpulkan dan disajikan bersama sebagai hasil akhir.

*Diagram alur kerja serentak Peneliti dan Perencana.*

#### Analisis Implementasi Python

Notebook menggunakan executor `InputDispatcher` untuk mengirim permintaan yang sama ke kedua agen. `WorkflowBuilder` kemudian melakukan fan-out terhadap pesan tersebut dan menetapkan kedua agen sebagai executor output:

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

Kedua agen menerima permintaan asli secara mandiri. Perencana membuat rencana perjalanan dari permintaan tersebut; dalam graf ini, perencana tidak dapat menggunakan respons peneliti. Alirkan peristiwa output alur kerja untuk memberi label pada setiap jawaban dengan `event.executor_id`; urutan penyelesaian dapat bervariasi, jadi jangan menetapkan makna berdasarkan posisi respons.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Jika perencana harus menggunakan temuan peneliti, gunakan edge berurutan sebagai pengganti fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Graf berurutan meneruskan output peneliti kepada perencana sebelum perencana dijalankan. Lihat [contoh alur kerja berurutan](#case-2-multi-step-sequential-workflow) untuk pola tersebut.

#### Analisis Implementasi .NET (C\#)

Di .NET, pola ini memerlukan definisi yang lebih eksplisit. Executor khusus (`ConcurrentStartExecutor` dan `ConcurrentAggregationExecutor`) dibuat untuk menangani logika fan-out dan fan-in.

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

`WorkflowBuilder` kemudian menggunakan `AddFanOutEdge` dan `AddFanInBarrierEdge` untuk membangun graf dengan executor khusus ini dan para agen.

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

1.  **Agen-Evangelist**: Menulis draf tutorial berdasarkan kerangka dan URL yang diberikan.
2.  **Agen-PeninjauKonten**: Meninjau draf. Agen ini memeriksa apakah jumlah katanya lebih dari 200 kata.
3.  **Cabang Kondisional**:
      * **Jika Disetujui (`Yes`)**: Alur kerja berlanjut ke `Publisher-Agent`.
      * **Jika Ditolak (`No`)**: Alur kerja berhenti dan menghasilkan alasan penolakan.
4.  **Agen-Penerbit**: Jika draf disetujui, agen ini menyimpan konten ke file Markdown.

#### Analisis Implementasi Python

Contoh ini menggunakan fungsi khusus, `select_targets`, untuk menerapkan logika kondisional. Fungsi ini diteruskan ke `add_multi_selection_edge_group` dan mengarahkan alur kerja berdasarkan bidang `review_result` dari output peninjau.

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

Executor khusus seperti `to_reviewer_result` digunakan untuk mengurai output JSON dari agen dan mengonversinya menjadi objek bertipe kuat yang dapat diperiksa oleh fungsi pemilihan.

#### Analisis Implementasi .NET (C\#)

Di .NET, penyusun draf menggunakan koneksi Grounding with Bing Search proyek. Respons terstruktur peninjau menjadi `ReviewResult`; kondisi edge bertipe memilih penerbit Code Interpreter atau pemberitahuan revisi.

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

Hanya `Yes` yang mencapai `publishExecutor`; `No` mengirimkan alasan dan draf kembali untuk direvisi. Executor peninjau menolak nilai lainnya.

## Kesimpulan

Microsoft Agent Framework Workflow menyediakan dasar yang tangguh dan fleksibel untuk mengorkestrasi sistem multi-agen yang kompleks. Dengan memanfaatkan arsitektur berbasis graf dan komponen intinya, pengembang dapat merancang dan menerapkan alur kerja canggih dalam Python maupun .NET. Baik aplikasi Anda memerlukan pemrosesan berurutan sederhana, eksekusi paralel, maupun logika kondisional dinamis, framework ini menawarkan alat untuk membangun solusi bertenaga AI yang andal, dapat diskalakan, dan aman secara tipe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->