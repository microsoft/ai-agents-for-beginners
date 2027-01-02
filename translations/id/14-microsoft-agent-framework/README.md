# Menjelajahi Microsoft Agent Framework

![Kerangka Kerja Agen](../../../translated_images/id/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Pendahuluan

Pelajaran ini akan membahas:

- Memahami Microsoft Agent Framework: Fitur Utama dan Nilainya  
- Menjelajahi Konsep Utama Microsoft Agent Framework
- Pola MAF Lanjutan: Alur Kerja, Middleware, dan Memori

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Membangun Agen AI Siap Produksi menggunakan Microsoft Agent Framework
- Menerapkan fitur inti Microsoft Agent Framework pada Kasus Penggunaan Agentik Anda
- Menggunakan pola lanjutan termasuk alur kerja, middleware, dan observabilitas

## Contoh Kode 

Contoh kode untuk [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) dapat ditemukan di repositori ini dalam berkas `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Memahami Microsoft Agent Framework

![Pengantar Kerangka Kerja](../../../translated_images/id/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) adalah kerangka kerja terpadu Microsoft untuk membangun agen AI. Kerangka kerja ini menawarkan fleksibilitas untuk menangani beragam kasus penggunaan agentik yang ditemukan di lingkungan produksi maupun penelitian, termasuk:

- **Orkestrasi Agen Berurutan** untuk skenario yang memerlukan alur kerja langkah demi langkah.
- **Orkestrasi Serentak** untuk skenario saat agen perlu menyelesaikan tugas secara bersamaan.
- **Orkestrasi Obrolan Grup** untuk skenario saat agen dapat berkolaborasi dalam satu tugas.
- **Orkestrasi Serah Terima** untuk skenario saat agen menyerahkan tugas satu sama lain setelah subtugas selesai.
- **Orkestrasi Magnetik** untuk skenario saat agen pengelola membuat dan mengubah daftar tugas serta mengoordinasikan agen bawahan untuk menyelesaikan tugas.

Untuk menghadirkan Agen AI dalam Produksi, MAF juga menyertakan fitur untuk:

- **Observabilitas** melalui penggunaan OpenTelemetry, yang memungkinkan setiap tindakan Agen AI—termasuk pemanggilan alat, langkah orkestrasi, alur penalaran, dan pemantauan kinerja—dipantau melalui dasbor Microsoft Foundry.
- **Keamanan** dengan menghosting agen secara native di Microsoft Foundry, yang mencakup kontrol keamanan seperti akses berbasis peran, penanganan data privat, dan keamanan konten bawaan.
- **Ketahanan** karena thread dan alur kerja agen dapat dijeda, dilanjutkan, serta dipulihkan dari kesalahan, sehingga memungkinkan proses berjalan lebih lama.
- **Kontrol** karena alur kerja dengan keterlibatan manusia didukung, dan tugas dapat ditandai sebagai memerlukan persetujuan manusia.

Microsoft Agent Framework juga berfokus pada interoperabilitas dengan cara:

- **Bersifat independen terhadap cloud** - Agen dapat berjalan dalam kontainer, di lingkungan lokal, dan di berbagai cloud.
- **Bersifat independen terhadap penyedia** - Agen dapat dibuat menggunakan SDK pilihan Anda, termasuk Azure OpenAI dan OpenAI
- **Mengintegrasikan Standar Terbuka** - Agen dapat menggunakan protokol seperti Agent-to-Agent(A2A) dan Model Context Protocol (MCP) untuk menemukan dan menggunakan agen serta alat lainnya.
- **Plugin dan Konektor** - Koneksi dapat dibuat ke layanan data dan memori seperti Microsoft Fabric, SharePoint, Pinecone, dan Qdrant.

Mari kita lihat bagaimana fitur-fitur ini diterapkan pada beberapa konsep inti Microsoft Agent Framework.

Jalankan kode Microsoft Agent Framework secara lokal, sebarkan ke Microsoft Foundry sebagai agen yang dihosting, atau sambungkan ke agen prompt Foundry. Menggunakan agen prompt berarti Foundry menjalankan orkestrasi agen tersebut; menyebarkan agen yang dihosting berarti kode Anda mengelola orkestrasi sementara Foundry mengelola hosting. Tinjau [Jenis agen Microsoft sekilas di Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) untuk membedakan pilihan kerangka kerja dari pilihan runtime dan hosting Anda.

## Konsep Utama Microsoft Agent Framework

### Agen

![Kerangka Kerja Agen](../../../translated_images/id/agent-components.410a06daf87b4fef.webp)

**Membuat Agen**

Pembuatan agen dilakukan dengan menentukan layanan inferensi (Penyedia LLM), sekumpulan
instruksi yang harus diikuti Agen AI, dan `name` yang ditetapkan.
Instal dependensi kursus dan konfigurasi proyek Microsoft Foundry Anda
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

Agent Framework juga menyertakan dua klien OpenAI. Perbedaan keduanya adalah API
yang dipanggil:

• **`OpenAIChatClient`**: Menggunakan Responses API, API yang lebih baru dan digunakan kursus ini untuk agen serta alat.

• **`OpenAIChatCompletionClient`**: Menggunakan Chat Completions API, API lama dengan cara kerja "kirim pesan, dapatkan balasan" yang masih digunakan banyak aplikasi yang sudah ada.

Dalam kursus ini, kedua klien terhubung ke deployment model di Microsoft Foundry. Anda meneruskan
`azure_endpoint` dan `credential`, menggunakan nilai `AZURE_OPENAI_ENDPOINT` dan
`AZURE_OPENAI_DEPLOYMENT` dari [panduan penyiapan kursus](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Jika Anda tidak yakin mana yang harus dipilih, pilih `OpenAIChatClient`. Nilai `model` adalah
nama deployment Foundry Anda, sehingga mengikuti
[jadwal penghentian model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
dan bukan jadwal OpenAI.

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

Setiap eksekusi agen juga dapat memiliki opsi untuk menyesuaikan parameter seperti `max_tokens` yang digunakan oleh agen, `tools` yang dapat dipanggil agen, dan bahkan `model` itu sendiri yang digunakan untuk agen.

Ini berguna ketika model atau alat tertentu diperlukan untuk menyelesaikan tugas pengguna.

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

maupun saat menjalankan agen:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesi Agen**

Gunakan `agent.create_session()` dan teruskan sesi yang sama ke setiap eksekusi untuk mempertahankan
status percakapan di antara giliran. Eksekusi tanpa sesi tidak berbagi konteks
dengan eksekusi berikutnya.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Anda kemudian dapat membuat serialisasi sesi untuk menyimpannya agar dapat digunakan nanti:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware Agen**

Agen berinteraksi dengan alat dan LLM untuk menyelesaikan tugas pengguna. Dalam skenario tertentu, kita ingin menjalankan atau melacak tindakan di antara interaksi-interaksi ini. Middleware agen memungkinkan kita melakukannya melalui:

*Middleware Fungsi*

Middleware ini memungkinkan kita menjalankan tindakan di antara agen dan fungsi/alat yang akan dipanggilnya. Contoh penggunaannya adalah ketika Anda ingin mencatat pemanggilan fungsi.

Dalam kode di bawah ini, `next` menentukan apakah middleware berikutnya atau fungsi yang sebenarnya harus dipanggil.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware Obrolan*

Middleware ini memungkinkan kita menjalankan tindakan atau mencatat tindakan di antara agen dan permintaan yang dikirim ke LLM.

Middleware ini berisi informasi penting seperti `messages` yang dikirim ke layanan AI.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Memori Agen**

Dalam [pelajaran Memori Agen](../13-agent-memory/README.md), Anda telah melihat mengapa memori penting:
memori memungkinkan agen mengingat apa yang Anda sampaikan, sehingga Anda tidak perlu mengulanginya.
Microsoft Agent Framework menyediakan tiga blok penyusun untuk memori, dan masing-masing
dibangun berdasarkan yang sebelumnya. Anda tidak perlu menggunakan ketiganya sekaligus. Mulailah dengan sesi dan
tambahkan yang lain saat agen Anda membutuhkannya.

*Memori jangka pendek dengan sesi*

**Sesi** menyimpan riwayat satu percakapan. Anggaplah sesi sebagai buku catatan yang
digunakan agen saat Anda berbicara. Anda telah mengenal sesi di bagian Sesi Agen di atas:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Tidak ada pengaturan tambahan yang perlu dilakukan. Agent Framework menyimpan pesan dalam sesi untuk
Anda, menggunakan **penyedia riwayat** bawaan (komponen yang memuat dan menyimpan pesan)
bernama `InMemoryHistoryProvider`. Buku catatan ini hanya bertahan selama program Anda berjalan.

*Menyimpan percakapan untuk digunakan nanti*

Untuk melanjutkan percakapan setelah aplikasi dimulai ulang, simpan sesi lalu muat kembali.
`to_dict()` mengubah sesi, termasuk riwayatnya, menjadi data biasa yang dapat Anda simpan sebagai JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

Agen dapat menjawab "Lisbon" karena sesi yang dipulihkan masih menyimpan pesan
sebelumnya. Aplikasi nyata biasanya menyimpan satu sesi per pengguna di basis data, bukan
dalam berkas lokal.

*Memori jangka panjang dengan penyedia konteks*

Terkadang agen perlu mengingat fakta di berbagai percakapan yang *berbeda*, seperti
kursi favorit seorang pelancong. **Penyedia konteks** menangani hal ini. Ini adalah kelas kecil dengan
dua hook yang dipanggil Agent Framework pada setiap eksekusi:

• **`before_run`**: Berjalan sebelum model dipanggil. Gunakan untuk menambahkan hal yang perlu diingat agen, seperti "Pelancong ini lebih menyukai kursi dekat jendela".

• **`after_run`**: Berjalan setelah model membalas. Gunakan untuk menemukan fakta baru yang layak disimpan.

Berikut contoh penyedia sederhana yang mengingat satu jenis preferensi:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Untuk menggunakannya, teruskan penyedia ke `as_agent()` dengan `client` yang sama dengan yang Anda buat di
awal pelajaran ini:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

Eksekusi kedua memulai sesi baru, sehingga tidak dapat melihat percakapan pertama. Agen
tetap menyarankan kursi dekat jendela karena `before_run` menambahkan preferensi tersimpan
ke instruksinya. Sesi juga tetap berfungsi seperti sebelumnya: Agent Framework secara otomatis menambahkan penyedia riwayat bawaannya
kecuali jika Anda menyediakan penyedia sendiri.

Contoh ini menyimpan preferensi dalam memori untuk setiap pengguna, yang cukup untuk pembelajaran.
Dalam aplikasi nyata, Anda akan menyimpannya untuk setiap pengguna di basis data. Layanan memori siap pakai dapat
diintegrasikan dengan cara yang sama. Misalnya, paket opsional `agent-framework-mem0` (prarilis
pada saat penulisan) menyediakan `Mem0ContextProvider`, yang menyimpan memori di
[Mem0](../13-agent-memory/README.md#mem0).

**Observabilitas Agen**

Observabilitas penting untuk membangun sistem agentik yang andal dan mudah dipelihara. MAF terintegrasi dengan OpenTelemetry untuk menyediakan pelacakan dan metrik demi observabilitas yang lebih baik.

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

MAF menyediakan alur kerja berupa langkah-langkah yang telah ditentukan sebelumnya untuk menyelesaikan tugas, dengan agen AI sebagai komponen dalam langkah-langkah tersebut.

Alur kerja tersusun dari berbagai komponen yang memungkinkan kontrol alur yang lebih baik. Alur kerja juga memungkinkan **orkestrasi multiagen** dan **checkpointing** untuk menyimpan status alur kerja.

Komponen inti alur kerja adalah:

**Eksekutor**

Eksekutor menerima pesan masukan, menjalankan tugas yang ditetapkan, lalu menghasilkan pesan keluaran. Hal ini memajukan alur kerja menuju penyelesaian tugas yang lebih besar. Eksekutor dapat berupa agen AI atau logika khusus.

**Edge**

Edge digunakan untuk menentukan alur pesan dalam alur kerja. Jenisnya dapat berupa:

*Edge Langsung* - Koneksi sederhana satu-ke-satu antara eksekutor:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Edge Bersyarat* - Diaktifkan setelah kondisi tertentu terpenuhi. Misalnya, saat kamar hotel tidak tersedia, eksekutor dapat menyarankan pilihan lain.

*Edge Switch-case* - Merutekan pesan ke eksekutor yang berbeda berdasarkan kondisi yang ditentukan. Misalnya, jika pelanggan perjalanan memiliki akses prioritas, tugas mereka akan ditangani melalui alur kerja lain.

*Edge Fan-out* - Mengirim satu pesan ke beberapa tujuan.

*Edge Fan-in* - Mengumpulkan beberapa pesan dari eksekutor yang berbeda lalu mengirimkannya ke satu tujuan.

**Peristiwa**

Periksa `event.type` pada setiap `WorkflowEvent` untuk mengetahui apa yang terjadi:

- `started` - Eksekusi alur kerja dimulai
- `output` - Alur kerja menghasilkan keluaran di `event.data`
- `failed` - Alur kerja berakhir dengan kesalahan
- `executor_invoked` - Eksekutor mulai memproses
- `executor_completed` - Eksekutor selesai memproses
- `request_info` - Eksekutor meminta masukan. Gunakan `event.request_id` untuk mengirimkan jawaban.

## Pola MAF Lanjutan

Bagian di atas membahas konsep utama Microsoft Agent Framework. Saat Anda membangun agen yang lebih kompleks, berikut beberapa pola lanjutan yang dapat dipertimbangkan:

- **Komposisi Middleware**: Rangkai beberapa penangan middleware (pencatatan log, autentikasi, pembatasan laju) menggunakan middleware fungsi dan obrolan untuk mengontrol perilaku agen secara terperinci.
- **Checkpointing Alur Kerja**: Gunakan peristiwa alur kerja dan serialisasi untuk menyimpan serta melanjutkan proses agen yang berjalan lama.
- **Pemilihan Alat Dinamis**: Gabungkan RAG pada deskripsi alat dengan registrasi alat MAF untuk menampilkan hanya alat yang relevan bagi setiap kueri.
- **Serah Terima Multiagen**: Gunakan edge alur kerja dan perutean bersyarat untuk mengorkestrasi serah terima antaragen khusus.

## Menghosting Agen LangChain / LangGraph di Microsoft Foundry

Microsoft Agent Framework **dapat beroperasi dengan berbagai framework** — Anda tidak terbatas pada agen yang ditulis dengan MAF. Jika Anda sudah memiliki agen yang dibuat dengan **LangChain** atau **LangGraph**, Anda dapat menjalankannya sebagai **agen yang di-host di Microsoft Foundry** agar Foundry mengelola runtime, sesi, penskalaan, identitas, dan endpoint protokol untuk Anda, sementara logika agen Anda tetap berada di LangGraph.

Ini dilakukan dengan paket `langchain_azure_ai.agents.hosting`, yang mengekspos graf LangGraph yang dikompilasi melalui protokol yang sama dengan yang digunakan agen yang di-host di Foundry.

**1. Instal ekstensi hosting:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Ekstra `hosting` menginstal pustaka protokol Foundry: `azure-ai-agentserver-responses` (endpoint `/responses` yang kompatibel dengan OpenAI) dan `azure-ai-agentserver-invocations` (endpoint `/invocations` generik).

**2. Pilih protokol hosting:**

| Protokol | Kelas host | Endpoint | Gunakan ketika |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Anda menginginkan obrolan yang kompatibel dengan OpenAI, streaming, riwayat respons, dan utas percakapan — pilihan default yang direkomendasikan untuk agen percakapan. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Anda memerlukan bentuk JSON khusus, endpoint bergaya webhook, atau pemrosesan nonpercakapan. |

Karena **Responses API adalah API utama untuk pengembangan bergaya agen di Foundry**, mulailah dengan `ResponsesHostServer` untuk sebagian besar agen.

**3. Konfigurasikan variabel lingkungan** (`az login` terlebih dahulu agar `DefaultAzureCredential` dapat melakukan autentikasi):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Saat agen nantinya berjalan sebagai agen yang di-host di Foundry, platform akan menyisipkan `FOUNDRY_PROJECT_ENDPOINT` secara otomatis.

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

- **Percakapan**: Klien melanjutkan percakapan dengan meneruskan ID `previous_response_id` atau `conversation`. Jika graf Anda dikompilasi dengan checkpointer LangGraph, Foundry mengaitkan status percakapan dengan checkpoint (gunakan checkpointer persisten di lingkungan produksi; `MemorySaver` cocok untuk pengujian lokal).
- **Manusia dalam loop**: Jika graf Anda menggunakan LangGraph `interrupt()`, `ResponsesHostServer` menampilkan interupsi yang tertunda sebagai item Responses `function_call` / `mcp_approval_request`, dan klien melanjutkan dengan `function_call_output` / `mcp_approval_response` yang cocok.
- **Sebarkan ke Foundry**: Contoh `ResponsesHostServer` lokal ini bukan, dengan sendirinya, templat penyebaran Foundry. Untuk penyebaran sungguhan, ikuti [mulai cepat agen yang di-host](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) terbaru, pilih jalur LangChain/LangGraph, dan gunakan [sampel agen yang di-host di Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) yang dikelola. Penyebaran memerlukan peran **Foundry Project Manager** dan prasyarat proyek tambahan; tinjau templat sebelum menyediakan sumber daya.

Versi lokal yang dapat dijalankan dari contoh ini tersedia di [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Untuk panduan lengkap hosting LangGraph, termasuk protokol Invocations, skema permintaan khusus, dan pemecahan masalah, lihat [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Contoh Kode 

Contoh kode untuk Microsoft Agent Framework dapat ditemukan di repositori ini dalam berkas `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Masih Punya Pertanyaan tentang Microsoft Agent Framework?

Bergabunglah dengan [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, mengikuti jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.
## Pelajaran Sebelumnya

[Memori untuk Agen AI](../13-agent-memory/README.md)

## Pelajaran Berikutnya

[Membangun Agen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->