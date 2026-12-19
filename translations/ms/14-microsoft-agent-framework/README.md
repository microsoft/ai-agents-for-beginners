# Meneroka Microsoft Agent Framework

![Agent Framework](../../../translated_images/ms/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Pengenalan

Pelajaran ini akan merangkumi:

- Memahami Microsoft Agent Framework: Ciri Utama dan Nilai  
- Meneroka Konsep Utama Microsoft Agent Framework
- Corak MAF Lanjutan: Aliran Kerja, Perisian Tengah dan Memori

## Matlamat Pembelajaran

Selepas menamatkan pelajaran ini, anda akan tahu cara untuk:

- Membina Ejen AI Sedia untuk Pengeluaran menggunakan Microsoft Agent Framework
- Menggunakan ciri teras Microsoft Agent Framework untuk Kes Penggunaan Agentik anda
- Menggunakan corak lanjutan termasuk aliran kerja, perisian tengah dan kebolehcerapan

## Sampel Kod 

Sampel kod untuk [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) boleh didapati dalam repositori ini di bawah `xx-python-agent-framework` dan `xx-dotnet-agent-framework` fail.

## Memahami Microsoft Agent Framework

![Pengenalan Framework](../../../translated_images/ms/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ialah framework bersatu Microsoft untuk membina ejen AI. Framework ini menawarkan fleksibiliti untuk menangani pelbagai jenis kes penggunaan agentik dalam persekitaran pengeluaran dan penyelidikan, termasuk:

- **Orkestrasi Ejen Berjujukan** dalam senario yang memerlukan aliran kerja langkah demi langkah.
- **Orkestrasi Serentak** dalam senario yang memerlukan ejen menyelesaikan tugas pada masa yang sama.
- **Orkestrasi Sembang Berkumpulan** dalam senario yang membolehkan ejen bekerjasama dalam satu tugas.
- **Orkestrasi Serah Tugas** dalam senario ejen menyerahkan tugas kepada satu sama lain apabila subtugas selesai.
- **Orkestrasi Magnetik** dalam senario ejen pengurus mencipta dan mengubah suai senarai tugas serta menyelaras subejen untuk menyelesaikan tugas.

Untuk menyediakan Ejen AI dalam Pengeluaran, MAF turut menyertakan ciri untuk:

- **Kebolehcerapan** melalui penggunaan OpenTelemetry, yang membolehkan setiap tindakan Ejen AI dipantau, termasuk penggunaan alat, langkah orkestrasi, aliran penaakulan dan pemantauan prestasi melalui papan pemuka Microsoft Foundry.
- **Keselamatan** dengan mengehoskan ejen secara natif pada Microsoft Foundry, yang merangkumi kawalan keselamatan seperti akses berasaskan peranan, pengendalian data peribadi dan keselamatan kandungan terbina dalam.
- **Ketahanan** kerana thread dan aliran kerja Ejen boleh dihentikan sementara, disambung semula dan dipulihkan daripada ralat, sekali gus membolehkan proses berjalan lebih lama.
- **Kawalan** kerana aliran kerja dengan penglibatan manusia disokong, dengan tugas ditandakan sebagai memerlukan kelulusan manusia.

Microsoft Agent Framework juga menumpukan pada kebolehoperasian dengan:

- **Tidak bergantung pada Awan** - Ejen boleh berjalan dalam bekas, di premis dan merentas berbilang awan yang berbeza.
- **Tidak bergantung pada Pembekal** - Ejen boleh dicipta melalui SDK pilihan anda, termasuk Azure OpenAI dan OpenAI
- **Mengintegrasikan Piawaian Terbuka** - Ejen boleh menggunakan protokol seperti Agent-to-Agent(A2A) dan Model Context Protocol (MCP) untuk menemui dan menggunakan ejen serta alat lain.
- **Pemalam dan Penyambung** - Sambungan boleh dibuat kepada perkhidmatan data dan memori seperti Microsoft Fabric, SharePoint, Pinecone dan Qdrant.

Mari lihat cara ciri-ciri ini digunakan pada beberapa konsep teras Microsoft Agent Framework.

Jalankan kod Microsoft Agent Framework anda secara setempat, gunakan kod itu pada Microsoft Foundry sebagai ejen terhos, atau sambungkannya kepada ejen prompt Foundry. Menggunakan ejen prompt bermakna Foundry menjalankan orkestrasi ejen tersebut; menggunakan ejen terhos bermakna kod anda mengawal orkestrasi sementara Foundry mengurus pengehosan. Rujuk [Jenis ejen Microsoft sepintas lalu dalam Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) untuk membezakan pilihan framework anda daripada pilihan masa jalan dan pengehosan.

## Konsep Utama Microsoft Agent Framework

### Ejen

![Agent Framework](../../../translated_images/ms/agent-components.410a06daf87b4fef.webp)

**Mencipta Ejen**

Penciptaan ejen dilakukan dengan mentakrifkan perkhidmatan inferens (Pembekal LLM), satu
set arahan untuk dipatuhi oleh Ejen AI, dan satu `name`.
Pasang kebergantungan kursus dan konfigurasikan projek Microsoft Foundry anda
menggunakan [panduan persediaan kursus](../00-course-setup/README.md) sebelum menjalankan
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

Untuk titik akhir Azure OpenAI kendiri, lihat [sampel Azure OpenAI Pelajaran 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework turut menyertakan dua klien OpenAI. Perbezaannya ialah API yang
dipanggil:

• **`OpenAIChatClient`**: Menggunakan Responses API, API yang lebih baharu dan digunakan oleh kursus ini untuk ejen serta alat.

• **`OpenAIChatCompletionClient`**: Menggunakan Chat Completions API, API lama yang bermaksud “hantar mesej, terima balasan”, yang masih digunakan oleh banyak aplikasi sedia ada.

Dalam kursus ini, kedua-dua klien bersambung kepada penggunaan model dalam Microsoft Foundry. Anda memberikan
nilai `azure_endpoint` dan `credential`, menggunakan `AZURE_OPENAI_ENDPOINT` serta
`AZURE_OPENAI_DEPLOYMENT` nilai daripada [panduan persediaan kursus](../00-course-setup/README.md):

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

Jika anda tidak pasti yang mana hendak dipilih, pilih `OpenAIChatClient`. Nilai `model` ialah
nama penggunaan Foundry anda, jadi ia mengikut
[jadual persaraan model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
dan bukannya OpenAI.

Untuk titik akhir Chat Completions yang serasi dengan OpenAI, nyatakan URL asas dan modelnya.
Contoh [MiniMax](https://platform.minimaxi.com/) ini juga memerlukan `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Untuk ejen jauh yang menggunakan protokol A2A, lihat [sampel A2A Pelajaran 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Menjalankan Ejen**

Gunakan `agent.run()` untuk mendapatkan respons lengkap. Untuk menerima kemas kini sebaik sahaja tersedia,
lakukan iterasi melalui `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Setiap pelaksanaan ejen juga boleh mempunyai pilihan untuk menyesuaikan parameter seperti `max_tokens` yang digunakan oleh ejen, `tools` yang boleh dipanggil oleh ejen tersebut, malah `model` itu sendiri yang digunakan untuk ejen.

Ini berguna dalam keadaan yang memerlukan model atau alat tertentu untuk menyelesaikan tugas pengguna.

**Alat**

Alat boleh ditakrifkan semasa mentakrifkan ejen:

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

dan juga semasa menjalankan ejen:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sesi Ejen**

Gunakan `agent.create_session()` dan berikan sesi yang sama kepada setiap pelaksanaan untuk mengekalkan
keadaan perbualan merentas giliran. Pelaksanaan tanpa sesi tidak berkongsi konteks
dengan pelaksanaan seterusnya.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Anda kemudiannya boleh mensiri sesi untuk menyimpannya bagi kegunaan kemudian:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Perisian Tengah Ejen**

Ejen berinteraksi dengan alat dan LLM untuk menyelesaikan tugas pengguna. Dalam senario tertentu, kita mahu melaksanakan tindakan atau menjejaki interaksi ini. Perisian tengah ejen membolehkan kita berbuat demikian melalui:

*Perisian Tengah Fungsi*

Perisian tengah ini membolehkan kita melaksanakan tindakan antara ejen dengan alat fungsi/yang akan dipanggilnya. Contohnya, ciri ini boleh digunakan jika anda mahu merekod panggilan fungsi.

Dalam kod di bawah `next` menentukan sama ada perisian tengah seterusnya atau fungsi sebenar yang patut dipanggil.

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

*Perisian Tengah Sembang*

Perisian tengah ini membolehkan kita melaksanakan atau merekod tindakan antara ejen dengan permintaan kepada LLM.

Ini mengandungi maklumat penting seperti `messages` yang dihantar kepada perkhidmatan AI.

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

**Memori Ejen**

Dalam [pelajaran Memori Ejen](../13-agent-memory/README.md), anda telah melihat sebab memori penting:
ia membolehkan ejen mengingati perkara yang anda beritahu, jadi anda tidak perlu mengulanginya.
Microsoft Agent Framework menyediakan tiga blok binaan untuk memori, dan setiap satunya
dibina berasaskan yang sebelumnya. Anda tidak perlu menggunakan ketiga-tiganya serentak. Mulakan dengan sesi dan
tambahkan yang lain apabila ejen anda memerlukannya.

*Memori jangka pendek dengan sesi*

Satu **sesi** menyimpan sejarah satu perbualan. Anggaplah ia sebagai buku nota yang disimpan oleh ejen
semasa anda berbual. Anda telah mengenali sesi dalam bahagian Sesi Ejen di atas:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Tiada apa-apa lagi yang perlu disediakan. Agent Framework menyimpan mesej dalam sesi untuk
anda menggunakan **pembekal sejarah** (iaitu komponen yang memuatkan dan menyimpan mesej)
yang dipanggil `InMemoryHistoryProvider`. Buku nota ini hanya bertahan selagi program anda berjalan.

*Menyimpan perbualan untuk kemudian*

Untuk menyambung perbualan selepas aplikasi anda dimulakan semula, simpan sesi itu dan muatkannya semula.
`to_dict()` menukarkan sesi, termasuk sejarahnya, kepada data biasa yang boleh anda simpan sebagai JSON:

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

Ejen boleh menjawab “Lisbon” kerana sesi yang dipulihkan masih menyimpan mesej
sebelumnya. Aplikasi sebenar biasanya menyimpan satu sesi bagi setiap pengguna dalam pangkalan data dan bukannya
dalam fail setempat.

*Memori jangka panjang dengan pembekal konteks*

Kadangkala ejen patut mengingati sesuatu fakta merentas *perbualan yang* berbeza, seperti
tempat duduk kegemaran pengembara. Satu **pembekal konteks** mengendalikan perkara ini. Ia ialah kelas kecil dengan
dua cangkuk yang dipanggil Agent Framework pada setiap pelaksanaan:

• **`before_run`**: Berjalan sebelum model dipanggil. Gunakannya untuk menambah perkara yang patut diingati oleh ejen, seperti “Pengembara ini lebih suka tempat duduk tepi tingkap”.

• **`after_run`**: Berjalan selepas model membalas. Gunakannya untuk mengenal pasti fakta baharu yang wajar disimpan.

Berikut ialah pembekal ringkas yang mengingati satu jenis pilihan:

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

Untuk menggunakannya, berikan pembekal itu kepada `as_agent()` dengan `client` yang sama yang anda cipta pada
permulaan pelajaran ini:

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

Pelaksanaan kedua bermula dengan sesi baharu, jadi ia tidak dapat melihat perbualan pertama. Namun,
ejen itu masih mencadangkan tempat duduk tepi tingkap kerana `before_run` menambahkan pilihan yang disimpan
pada arahannya. Sesi juga terus berfungsi seperti biasa: Agent Framework menambah pembekal sejarah terbina dalamnya secara automatik melainkan anda memberikan pembekal anda sendiri.
pembekal sejarah terbina dalam secara automatik melainkan anda memberikan pembekal anda sendiri.

Contoh ini menyimpan pilihan dalam memori untuk setiap pengguna, dan ini sesuai untuk pembelajaran.
Dalam aplikasi sebenar, anda akan menyimpannya mengikut pengguna dalam pangkalan data. Perkhidmatan memori sedia guna boleh
disepadukan dengan cara yang sama. Contohnya, pakej pilihan `agent-framework-mem0` pakej (pra-keluaran
ketika penulisan ini dibuat) menyediakan `Mem0ContextProvider`, yang menyimpan memori dalam
[Mem0](../13-agent-memory/README.md#mem0).

**Kebolehcerapan Ejen**

Kebolehcerapan penting untuk membina sistem agentik yang boleh dipercayai dan mudah diselenggara. MAF berintegrasi dengan OpenTelemetry untuk menyediakan penjejakan dan metrik bagi kebolehcerapan yang lebih baik.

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

### Aliran Kerja

MAF menawarkan aliran kerja yang terdiri daripada langkah-langkah yang telah ditetapkan untuk menyelesaikan tugas, serta menyertakan ejen AI sebagai komponen dalam langkah tersebut.

Aliran kerja terdiri daripada pelbagai komponen yang membolehkan kawalan aliran yang lebih baik. Aliran kerja juga membolehkan **orkestrasi berbilang ejen** dan **titik semak** untuk menyimpan keadaan aliran kerja.

Komponen teras aliran kerja ialah:

**Pelaksana**

Pelaksana menerima mesej input, melaksanakan tugas yang diberikan, kemudian menghasilkan mesej output. Ini menggerakkan aliran kerja ke hadapan ke arah penyelesaian tugas yang lebih besar. Pelaksana boleh berupa ejen AI atau logik tersuai.

**Sisi**

Sisi digunakan untuk menentukan aliran mesej dalam aliran kerja. Sisi boleh berupa:

*Sisi Terus* - Sambungan satu dengan satu yang ringkas antara pelaksana:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Sisi Bersyarat* - Diaktifkan selepas syarat tertentu dipenuhi. Contohnya, apabila bilik hotel tidak tersedia, pelaksana boleh mencadangkan pilihan lain.

*Sisi Suis-Kes* - Menghalakan mesej kepada pelaksana yang berbeza berdasarkan syarat yang ditetapkan. Contohnya, jika pelanggan perjalanan mempunyai akses keutamaan, tugas mereka akan dikendalikan melalui aliran kerja lain.

*Sisi Bercabang* - Menghantar satu mesej kepada berbilang sasaran.

*Sisi Bergabung* - Mengumpulkan berbilang mesej daripada pelaksana yang berbeza dan menghantarnya kepada satu sasaran.

**Peristiwa**

Untuk memberikan kebolehcerapan yang lebih baik terhadap aliran kerja, MAF menawarkan peristiwa terbina dalam bagi pelaksanaan, termasuk:

- `WorkflowStartedEvent`  - Pelaksanaan aliran kerja bermula
- `WorkflowOutputEvent` - Aliran kerja menghasilkan output
- `WorkflowErrorEvent` - Aliran kerja mengalami ralat
- `ExecutorInvokeEvent`  - Pelaksana mula memproses
- `ExecutorCompleteEvent`  - Pelaksana selesai memproses
- `RequestInfoEvent` - Permintaan dikeluarkan

## Corak MAF Lanjutan

Bahagian di atas merangkumi konsep utama Microsoft Agent Framework. Semasa anda membina ejen yang lebih kompleks, berikut ialah beberapa corak lanjutan yang boleh dipertimbangkan:

- **Penggabungan Perisian Tengah**: Rantaikan berbilang pengendali perisian tengah (pengelogan, pengesahan, pengehad kadar) menggunakan perisian tengah fungsi dan sembang untuk kawalan terperinci terhadap tingkah laku ejen.
- **Titik Semak Aliran Kerja**: Gunakan peristiwa aliran kerja dan pensirian untuk menyimpan serta menyambung semula proses ejen yang berjalan lama.
- **Pemilihan Alat Dinamik**: Gabungkan RAG pada perihalan alat dengan pendaftaran alat MAF untuk memaparkan hanya alat yang berkaitan bagi setiap pertanyaan.
- **Serahan Berbilang Ejen**: Gunakan sisi aliran kerja dan penghalaan bersyarat untuk mengorkestrakan serahan antara ejen khusus.

## Mengehos Ejen LangChain / LangGraph pada Microsoft Foundry

Microsoft Agent Framework ialah **saling kendali merentas rangka kerja** — anda tidak terhad kepada ejen yang ditulis menggunakan MAF. Jika anda sudah mempunyai ejen yang dibina menggunakan **LangChain** atau **LangGraph**, anda boleh menjalankannya sebagai **ejen yang dihoskan Microsoft Foundry** supaya Foundry mengurus masa jalan, sesi, penskalaan, identiti dan titik akhir protokol untuk anda, sementara logik ejen anda kekal dalam LangGraph.

Tindakan ini dilakukan dengan menggunakan `langchain_azure_ai.agents.hosting` pakej, yang mendedahkan graf LangGraph yang dikompil melalui protokol yang sama seperti yang digunakan oleh ejen yang dihoskan Foundry.

**1. Pasang tambahan pengehosan:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tambahan `hosting` memasang pustaka protokol Foundry: `azure-ai-agentserver-responses` (titik akhir yang serasi dengan OpenAI `/responses` dan) titik akhir `azure-ai-agentserver-invocations` (umum `/invocations` .).

**2. Pilih protokol pengehosan:**

| Protokol | Kelas hos | Titik akhir | Gunakan apabila |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Anda mahukan sembang yang serasi dengan OpenAI, penstriman, sejarah respons dan rangkaian perbualan — pilihan lalai yang disyorkan untuk ejen perbualan. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Anda memerlukan bentuk JSON tersuai, titik akhir ala webhook atau pemprosesan bukan perbualan. |

Memandangkan **API Responses ialah API utama untuk pembangunan berasaskan ejen dalam Foundry**, mulakan dengan `ResponsesHostServer` untuk kebanyakan ejen.

**3. Konfigurasikan pemboleh ubah persekitaran** (`az login` dahulu supaya `DefaultAzureCredential` boleh mengesahkan):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Apabila ejen itu kemudiannya dijalankan sebagai ejen yang dihoskan dalam Foundry, platform akan menyuntik `FOUNDRY_PROJECT_ENDPOINT` secara automatik.

**4. Dedahkan ejen LangGraph melalui protokol Responses:**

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

Jalankannya secara setempat dengan `python main.py`, kemudian hantar permintaan Responses kepada `http://localhost:8088/responses`.

**Tingkah laku utama:**

- **Perbualan**: Klien meneruskan perbualan dengan menghantar `previous_response_id` atau `conversation` ID. Jika graf anda dikompil dengan penyemak titik LangGraph, Foundry memautkan keadaan perbualan kepada titik semak (gunakan penyemak titik tahan lama dalam persekitaran produksi; `MemorySaver` memadai untuk ujian setempat).
- **Campur tangan manusia**: Jika graf anda menggunakan `interrupt()`, `ResponsesHostServer` LangGraph memaparkan gangguan tertangguh sebagai item Responses `function_call` / `mcp_approval_request` , dan klien menyambung semula dengan padanan `function_call_output` / `mcp_approval_response`.
- **Laksanakan pada Foundry**: Contoh setempat ini `ResponsesHostServer` bukan templat pelaksanaan Foundry dengan sendirinya. Untuk pelaksanaan sebenar, ikuti [panduan mula pantas ejen yang dihoskan](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), pilih laluan LangChain/LangGraph, dan gunakan contoh [ejen yang dihoskan Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Pelaksanaan memerlukan peranan **Pengurus Projek Foundry** serta prasyarat projek tambahan; semak templat sebelum menyediakan sumber.

Versi contoh ini yang boleh dijalankan secara setempat terdapat dalam [sampel kod/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Untuk panduan menyeluruh tentang pengehosan LangGraph, termasuk protokol Invocations, skema permintaan tersuai dan penyelesaian masalah, lihat [Hoskan ejen LangGraph sebagai ejen yang dihoskan Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Sampel Kod 

Sampel kod untuk Microsoft Agent Framework boleh ditemukan dalam repositori ini di bawah `xx-python-agent-framework` dan `xx-dotnet-agent-framework` fail.

## Ada Lagi Soalan tentang Microsoft Agent Framework?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan bagi soalan anda tentang Ejen AI.
## Pelajaran Sebelumnya

[Memori untuk Ejen AI](../13-agent-memory/README.md)

## Pelajaran Seterusnya

[Membina Ejen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->