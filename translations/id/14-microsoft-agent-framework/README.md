# Menjelajahi Microsoft Agent Framework

![Agent Framework](../../../translated_images/id/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Pendahuluan

Pelajaran ini akan membahas:

- Memahami Microsoft Agent Framework: Fitur Utama dan Nilai  
- Menjelajahi Konsep Utama Microsoft Agent Framework
- Pola MAF Tingkat Lanjut: Alur kerja, middleware, dan memori

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Membangun agen AI siap produksi menggunakan Microsoft Agent Framework
- Menerapkan fitur inti Microsoft Agent Framework pada kasus penggunaan agentik Anda
- Menggunakan pola tingkat lanjut, termasuk alur kerja, middleware, dan observabilitas

## Contoh Kode 

Contoh kode untuk [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) dapat ditemukan di repositori ini dalam file `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Memahami Microsoft Agent Framework

![Framework Intro](../../../translated_images/id/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) adalah framework terpadu Microsoft untuk membangun agen AI. Framework ini menawarkan fleksibilitas untuk menangani berbagai kasus penggunaan agentik yang ditemukan di lingkungan produksi maupun penelitian, termasuk:

- **Orkestrasi agen berurutan** dalam skenario yang memerlukan alur kerja langkah demi langkah.
- **Orkestrasi serentak** dalam skenario yang mengharuskan agen menyelesaikan tugas pada saat yang sama.
- **Orkestrasi obrolan grup** dalam skenario yang memungkinkan agen berkolaborasi dalam satu tugas.
- **Orkestrasi serah terima** dalam skenario yang mengharuskan agen menyerahkan tugas satu sama lain saat subtugas selesai.
- **Orkestrasi magnetik** dalam skenario ketika agen manajer membuat dan memodifikasi daftar tugas serta menangani koordinasi subagen untuk menyelesaikan tugas.

Untuk menghadirkan Agen AI dalam produksi, MAF juga menyertakan fitur untuk:

- **Observabilitas** melalui penggunaan OpenTelemetry, tempat setiap tindakan Agen AI—termasuk pemanggilan alat, langkah orkestrasi, alur penalaran, dan pemantauan kinerja—dapat dipantau melalui dasbor Microsoft Foundry.
- **Keamanan** dengan menghosting agen secara native di Microsoft Foundry, yang mencakup kontrol keamanan seperti akses berbasis peran, penanganan data privat, dan keamanan konten bawaan.
- **Ketahanan** karena thread dan alur kerja Agen dapat dijeda, dilanjutkan, dan dipulihkan dari kesalahan, sehingga memungkinkan proses berjalan lebih lama.
- **Kontrol** karena alur kerja dengan manusia dalam proses didukung, sehingga tugas dapat ditandai sebagai memerlukan persetujuan manusia.

Microsoft Agent Framework juga berfokus pada interoperabilitas dengan cara:

- **Bersifat agnostik terhadap cloud** - Agen dapat berjalan di dalam kontainer, secara lokal, dan di berbagai cloud.
- **Bersifat agnostik terhadap penyedia** - Agen dapat dibuat melalui SDK pilihan Anda, termasuk Azure OpenAI dan OpenAI
- **Mengintegrasikan standar terbuka** - Agen dapat menggunakan protokol seperti Agent-to-Agent(A2A) dan Model Context Protocol (MCP) untuk menemukan dan menggunakan agen serta alat lain.
- **Plugin dan konektor** - Koneksi dapat dibuat ke layanan data dan memori seperti Microsoft Fabric, SharePoint, Pinecone, dan Qdrant.

Mari kita lihat bagaimana fitur-fitur ini diterapkan pada beberapa konsep inti Microsoft Agent Framework.

Jalankan kode Microsoft Agent Framework Anda secara lokal, terapkan ke Microsoft Foundry sebagai agen yang dihosting, atau hubungkan ke agen prompt Foundry. Menggunakan agen prompt berarti Foundry menjalankan orkestrasi agen tersebut; menerapkan agen yang dihosting berarti kode Anda mengelola orkestrasi, sementara Foundry mengelola hosting. Tinjau [jenis agen Microsoft secara sekilas di Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) untuk membedakan pilihan framework Anda dari pilihan runtime dan hosting.

## Konsep Utama Microsoft Agent Framework

### Agen

![Agent Framework](../../../translated_images/id/agent-components.410a06daf87b4fef.webp)

**Membuat Agen**

Pembuatan agen dilakukan dengan menentukan layanan inferensi (Penyedia LLM),
serangkaian instruksi yang harus diikuti Agen AI, dan `name` yang ditetapkan.
Instal dependensi kursus dan konfigurasikan proyek Microsoft Foundry Anda
menggunakan [panduan penyiapan kursus](../00-course-setup/README.md) sebelum menjalankan
contoh-contoh ini.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

Untuk endpoint Azure OpenAI mandiri, lihat [contoh Azure OpenAI Pelajaran 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Jika Anda juga menggunakan OpenAI, atur `OPENAI_API_KEY` di lingkungan Anda. `OpenAIChatClient`
menggunakan Responses API dan `OpenAIChatCompletionClient` menggunakan Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Untuk endpoint Chat Completions yang kompatibel dengan OpenAI, tentukan URL dasar dan modelnya.
Contoh [MiniMax](https://platform.minimaxi.com/) ini juga memerlukan `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Untuk agen jarak jauh yang menggunakan protokol A2A, lihat [contoh A2A Pelajaran 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Menjalankan Agen**

Gunakan `agent.run()` untuk mendapatkan respons lengkap. Untuk menerima pembaruan saat tersedia,
lakukan iterasi pada `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Setiap proses agen juga dapat memiliki opsi untuk menyesuaikan parameter, seperti `max_tokens` yang digunakan agen, `tools` yang dapat dipanggil agen tersebut, dan bahkan `model` itu sendiri yang digunakan untuk agen.

Ini berguna dalam kasus yang memerlukan model atau alat tertentu untuk menyelesaikan tugas pengguna.

**Alat**

Alat dapat ditentukan saat mendefinisikan agen:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

dan juga saat menjalankan agen:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesi Agen**

Gunakan `agent.create_session()` dan teruskan sesi yang sama ke setiap proses untuk menjaga
status percakapan antar giliran. Proses tanpa sesi tidak berbagi konteks
dengan proses berikutnya.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Anda kemudian dapat membuat serial sesi untuk menyimpannya agar dapat digunakan nanti:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware Agen**

Agen berinteraksi dengan alat dan LLM untuk menyelesaikan tugas pengguna. Dalam skenario tertentu, kita ingin menjalankan atau melacak interaksi yang terjadi di antaranya. Middleware agen memungkinkan kita melakukannya melalui:

*Middleware Fungsi*

Middleware ini memungkinkan kita menjalankan tindakan di antara agen dan fungsi/alat yang akan dipanggilnya. Contoh penggunaannya adalah ketika Anda ingin mencatat pemanggilan fungsi.

Dalam kode di bawah, `next` menentukan apakah middleware berikutnya atau fungsi sebenarnya yang harus dipanggil.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware Chat*

Middleware ini memungkinkan kita menjalankan atau mencatat tindakan di antara agen dan permintaan ke LLM.

Middleware ini berisi informasi penting seperti `messages` yang dikirim ke layanan AI.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**Memori Agen**

Seperti yang dibahas dalam pelajaran `Agentic Memory`, memori merupakan unsur penting yang memungkinkan agen beroperasi dalam konteks yang berbeda. MAF menawarkan beberapa jenis memori:

*Penyimpanan Dalam Memori*

Ini adalah memori yang disimpan dalam sesi selama runtime aplikasi.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Pesan Persisten*

Memori ini digunakan untuk menyimpan riwayat percakapan di berbagai sesi. Memori ini ditentukan menggunakan `chat_message_store_factory`:

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Memori Dinamis*

Memori ini ditambahkan ke konteks sebelum agen dijalankan. Memori ini dapat disimpan di layanan eksternal seperti mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**Observabilitas Agen**

Observabilitas penting untuk membangun sistem agentik yang andal dan mudah dipelihara. MAF terintegrasi dengan OpenTelemetry untuk menyediakan pelacakan dan metrik demi meningkatkan observabilitas.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### Alur Kerja

MAF menawarkan alur kerja yang terdiri dari langkah-langkah yang telah ditentukan untuk menyelesaikan tugas dan menyertakan agen AI sebagai komponen dalam langkah-langkah tersebut.

Alur kerja terdiri dari berbagai komponen yang memungkinkan kontrol alur yang lebih baik. Alur kerja juga mendukung **orkestrasi multi-agen** dan **checkpointing** untuk menyimpan status alur kerja.

Komponen inti alur kerja adalah:

**Eksekutor**

Eksekutor menerima pesan masukan, menjalankan tugas yang ditetapkan, lalu menghasilkan pesan keluaran. Hal ini mendorong alur kerja menuju penyelesaian tugas yang lebih besar. Eksekutor dapat berupa agen AI atau logika kustom.

**Tepi**

Tepi digunakan untuk menentukan alur pesan dalam alur kerja. Tepi dapat berupa:

*Tepi Langsung* - Koneksi sederhana satu-ke-satu di antara eksekutor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Tepi Bersyarat* - Diaktifkan setelah kondisi tertentu terpenuhi. Misalnya, ketika kamar hotel tidak tersedia, eksekutor dapat menyarankan opsi lain.

*Tepi Switch-case* - Merutekan pesan ke eksekutor yang berbeda berdasarkan kondisi yang ditentukan. Misalnya, jika pelanggan perjalanan memiliki akses prioritas, tugas mereka akan ditangani melalui alur kerja lain.

*Tepi Fan-out* - Mengirim satu pesan ke beberapa target.

*Tepi Fan-in* - Mengumpulkan beberapa pesan dari eksekutor yang berbeda dan mengirimkannya ke satu target.

**Peristiwa**

Untuk memberikan observabilitas yang lebih baik pada alur kerja, MAF menawarkan peristiwa bawaan untuk eksekusi, termasuk:

- `WorkflowStartedEvent`  - Eksekusi alur kerja dimulai
- `WorkflowOutputEvent` - Alur kerja menghasilkan keluaran
- `WorkflowErrorEvent` - Alur kerja mengalami kesalahan
- `ExecutorInvokeEvent`  - Eksekutor mulai memproses
- `ExecutorCompleteEvent`  -  Eksekutor selesai memproses
- `RequestInfoEvent` - Permintaan dikeluarkan

## Pola MAF Tingkat Lanjut

Bagian-bagian di atas membahas konsep utama Microsoft Agent Framework. Saat Anda membangun agen yang lebih kompleks, berikut beberapa pola tingkat lanjut yang perlu dipertimbangkan:

- **Komposisi Middleware**: Rangkai beberapa penangan middleware (pencatatan, autentikasi, pembatasan laju) menggunakan middleware fungsi dan chat untuk mengontrol perilaku agen secara terperinci.
- **Checkpointing Alur Kerja**: Gunakan peristiwa alur kerja dan serialisasi untuk menyimpan dan melanjutkan proses agen yang berjalan lama.
- **Pemilihan Alat Dinamis**: Gabungkan RAG pada deskripsi alat dengan pendaftaran alat MAF agar hanya alat yang relevan untuk setiap kueri yang ditampilkan.
- **Serah Terima Multi-Agen**: Gunakan tepi alur kerja dan perutean bersyarat untuk mengorkestrasi serah terima di antara agen khusus.

## Menghosting Agen LangChain / LangGraph di Microsoft Foundry

Microsoft Agent Framework **interoperabel dengan framework lain** — Anda tidak terbatas pada agen yang ditulis dengan MAF. Jika Anda sudah memiliki agen yang dibuat dengan **LangChain** atau **LangGraph**, Anda dapat menjalankannya sebagai **agen yang dihosting Microsoft Foundry** sehingga Foundry mengelola runtime, sesi, penskalaan, identitas, dan endpoint protokol untuk Anda, sementara logika agen Anda tetap berada di LangGraph.

Hal ini dilakukan dengan paket `langchain_azure_ai.agents.hosting`, yang mengekspos graf LangGraph terkompilasi melalui protokol yang sama dengan yang digunakan agen yang dihosting Foundry.

**1. Instal ekstensi hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Ekstensi `hosting` menginstal pustaka protokol Foundry: `azure-ai-agentserver-responses` (endpoint `/responses` yang kompatibel dengan OpenAI) dan `azure-ai-agentserver-invocations` (endpoint `/invocations` generik).

**2. Pilih protokol hosting:**

| Protokol | Kelas host | Endpoint | Gunakan ketika |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Anda menginginkan obrolan yang kompatibel dengan OpenAI, streaming, riwayat respons, dan threading percakapan — pilihan bawaan yang direkomendasikan untuk agen percakapan. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Anda memerlukan struktur JSON kustom, endpoint bergaya webhook, atau pemrosesan nonpercakapan. |

Karena **Responses API adalah API utama untuk pengembangan bergaya agen di Foundry**, mulailah dengan `ResponsesHostServer` untuk sebagian besar agen.

**3. Konfigurasikan variabel lingkungan** (`az login` terlebih dahulu agar `DefaultAzureCredential` dapat melakukan autentikasi):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Saat agen nantinya dijalankan sebagai agen yang dihosting di Foundry, platform akan menyisipkan `FOUNDRY_PROJECT_ENDPOINT` secara otomatis.

**4. Ekspos agen LangGraph melalui protokol Responses:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

Jalankan secara lokal dengan `python main.py`, lalu kirim permintaan Responses ke `http://localhost:8088/responses`.

**Perilaku utama:**

- **Percakapan**: Klien melanjutkan percakapan dengan meneruskan `previous_response_id` atau ID `conversation`. Jika graf Anda dikompilasi dengan checkpointer LangGraph, Foundry mengaitkan status percakapan dengan checkpoint (gunakan checkpointer persisten di produksi; `MemorySaver` cukup untuk pengujian lokal).
- **Manusia dalam proses**: Jika graf Anda menggunakan LangGraph `interrupt()`, `ResponsesHostServer` menampilkan interupsi yang tertunda sebagai item Responses `function_call` / `mcp_approval_request`, dan klien melanjutkan dengan `function_call_output` / `mcp_approval_response` yang cocok.
- **Terapkan ke Foundry**: Contoh `ResponsesHostServer` lokal ini bukanlah templat deployment Foundry. Untuk deployment yang sebenarnya, ikuti [panduan mulai cepat agen yang dihosting](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) terbaru, pilih jalur LangChain/LangGraph, dan gunakan [contoh agen yang dihosting Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) yang terpelihara. Deployment memerlukan peran **Foundry Project Manager** dan prasyarat proyek tambahan; tinjau templat sebelum menyediakan sumber daya.

Versi lokal yang dapat dijalankan dari contoh ini tersedia di [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Untuk panduan lengkap hosting LangGraph, termasuk protokol Invocations, skema permintaan kustom, dan pemecahan masalah, lihat [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Contoh Kode 

Contoh kode untuk Microsoft Agent Framework dapat ditemukan di repositori ini dalam file `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Punya Pertanyaan Lain tentang Microsoft Agent Framework?

Bergabunglah dengan [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan pelajar lain, menghadiri jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang AI Agents.
## Pelajaran Sebelumnya

[Memori untuk AI Agents](../13-agent-memory/README.md)

## Pelajaran Berikutnya

[Membangun Agen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->