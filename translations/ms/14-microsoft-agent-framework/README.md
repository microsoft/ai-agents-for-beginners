# Meneroka Microsoft Agent Framework

![Agent Framework](../../../translated_images/ms/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Pengenalan

Pelajaran ini akan membincangkan:

- Memahami Microsoft Agent Framework: Ciri Utama dan Nilai  
- Meneroka Konsep Utama Microsoft Agent Framework
- Corak MAF Lanjutan: Aliran Kerja, Middleware dan Memori

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara untuk:

- Membina Ejen AI Sedia Produksi menggunakan Microsoft Agent Framework
- Menggunakan ciri teras Microsoft Agent Framework untuk Kes Penggunaan Agentik anda
- Menggunakan corak lanjutan termasuk aliran kerja, middleware dan kebolehcerapan

## Contoh Kod 

Contoh kod untuk [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) boleh ditemui dalam repositori ini di bawah fail `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Memahami Microsoft Agent Framework

![Framework Intro](../../../translated_images/ms/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ialah rangka kerja bersatu Microsoft untuk membina ejen AI. Rangka kerja ini menawarkan fleksibiliti untuk menangani pelbagai kes penggunaan agentik dalam persekitaran produksi dan penyelidikan, termasuk:

- **Orkestrasi ejen berjujukan** dalam senario yang memerlukan aliran kerja langkah demi langkah.
- **Orkestrasi serentak** dalam senario yang memerlukan ejen menyelesaikan tugas pada masa yang sama.
- **Orkestrasi sembang berkumpulan** dalam senario yang membolehkan ejen bekerjasama dalam satu tugas.
- **Orkestrasi serah tugas** dalam senario yang membolehkan ejen menyerahkan tugas kepada satu sama lain apabila subtugas selesai.
- **Orkestrasi magnetik** dalam senario apabila ejen pengurus mencipta dan mengubah suai senarai tugas serta menyelaras subejen untuk menyelesaikan tugas.

Untuk menyediakan Ejen AI dalam Produksi, MAF turut menyertakan ciri-ciri untuk:

- **Kebolehcerapan** melalui penggunaan OpenTelemetry, yang membolehkan setiap tindakan Ejen AI dijejaki, termasuk pemanggilan alat, langkah orkestrasi, aliran penaakulan dan pemantauan prestasi melalui papan pemuka Microsoft Foundry.
- **Keselamatan** dengan mengehoskan ejen secara natif pada Microsoft Foundry, yang merangkumi kawalan keselamatan seperti akses berasaskan peranan, pengendalian data peribadi dan keselamatan kandungan terbina dalam.
- **Ketahanan** kerana urutan ejen dan aliran kerja boleh dijeda, disambung semula dan dipulihkan daripada ralat, sekali gus membolehkan proses berjalan lebih lama.
- **Kawalan** kerana aliran kerja manusia-dalam-gelung disokong apabila tugas ditandakan sebagai memerlukan kelulusan manusia.

Microsoft Agent Framework juga menumpukan pada kesalingkendalian dengan:

- **Tidak terikat pada awan** - Ejen boleh dijalankan dalam kontena, di premis dan merentasi berbilang awan yang berbeza.
- **Tidak terikat pada penyedia** - Ejen boleh dicipta melalui SDK pilihan anda, termasuk Azure OpenAI dan OpenAI
- **Mengintegrasikan piawaian terbuka** - Ejen boleh menggunakan protokol seperti Agent-to-Agent(A2A) dan Model Context Protocol (MCP) untuk menemui dan menggunakan ejen serta alat lain.
- **Pemalam dan penyambung** - Sambungan boleh dibuat kepada perkhidmatan data dan memori seperti Microsoft Fabric, SharePoint, Pinecone dan Qdrant.

Mari kita lihat bagaimana ciri-ciri ini digunakan pada beberapa konsep teras Microsoft Agent Framework.

Jalankan kod Microsoft Agent Framework anda secara setempat, sebarkannya ke Microsoft Foundry sebagai ejen terhos, atau sambungkannya kepada ejen prompt Foundry. Menggunakan ejen prompt bermakna Foundry menjalankan orkestrasi ejen tersebut; menyebarkan ejen terhos bermakna kod anda mengendalikan orkestrasi sementara Foundry mengurus pengehosan. Semak [Jenis ejen Microsoft secara ringkas dalam Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) untuk membezakan pilihan rangka kerja anda daripada pilihan masa jalan dan pengehosan.

## Konsep Utama Microsoft Agent Framework

### Ejen

![Agent Framework](../../../translated_images/ms/agent-components.410a06daf87b4fef.webp)

**Mencipta Ejen**

Ejen dicipta dengan mentakrifkan perkhidmatan inferens (Penyedia LLM), satu
set arahan untuk diikuti oleh Ejen AI dan `name` yang ditetapkan.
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

Untuk titik akhir Azure OpenAI kendiri, lihat [contoh Azure OpenAI Pelajaran 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework turut menyertakan dua klien OpenAI. Perbezaan antara kedua-duanya ialah API yang
dipanggil:

• **`OpenAIChatClient`**: Menggunakan Responses API, API lebih baharu yang digunakan oleh kursus ini untuk ejen dan alat.

• **`OpenAIChatCompletionClient`**: Menggunakan Chat Completions API, API lebih lama yang berfungsi dengan cara "hantar mesej, terima mesej" dan masih digunakan oleh banyak aplikasi sedia ada.

Dalam kursus ini, kedua-dua klien bersambung kepada penggunaan model dalam Microsoft Foundry. Anda berikan
`azure_endpoint` dan `credential` kepadanya, menggunakan nilai `AZURE_OPENAI_ENDPOINT` dan
`AZURE_OPENAI_DEPLOYMENT` daripada [panduan persediaan kursus](../00-course-setup/README.md):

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
nama penggunaan Foundry anda, jadi nilainya mengikut
[jadual penamatan model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
dan bukannya jadual OpenAI.

Untuk titik akhir Chat Completions yang serasi dengan OpenAI, nyatakan URL asas dan modelnya.
Contoh [MiniMax](https://platform.minimaxi.com/) ini juga memerlukan `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Untuk ejen jauh yang menggunakan protokol A2A, lihat [contoh A2A Pelajaran 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Menjalankan Ejen**

Gunakan `agent.run()` untuk mendapatkan respons lengkap. Untuk menerima kemas kini sebaik sahaja tiba,
ulangi `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Setiap pelaksanaan ejen juga boleh mempunyai pilihan untuk menyesuaikan parameter seperti `max_tokens` yang digunakan oleh ejen, `tools` yang boleh dipanggil oleh ejen itu, malah `model` yang digunakan untuk ejen itu sendiri.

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

Gunakan `agent.create_session()` dan hantarkan sesi yang sama kepada setiap pelaksanaan untuk mengekalkan
keadaan perbualan antara giliran. Pelaksanaan tanpa sesi tidak berkongsi konteks
dengan pelaksanaan kemudian.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Anda kemudian boleh mensiri sesi untuk menyimpannya bagi kegunaan kemudian:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware Ejen**

Ejen berinteraksi dengan alat dan LLM untuk menyelesaikan tugas pengguna. Dalam senario tertentu, kita mahu melaksanakan atau menjejaki interaksi di antaranya. Middleware ejen membolehkan kita melakukan perkara ini melalui:

*Middleware Fungsi*

Middleware ini membolehkan kita melaksanakan tindakan antara ejen dengan fungsi/alat yang akan dipanggilnya. Contohnya, middleware ini boleh digunakan apabila anda ingin merekod panggilan fungsi.

Dalam kod di bawah, `next` menentukan sama ada middleware seterusnya atau fungsi sebenar yang patut dipanggil.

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

*Middleware Sembang*

Middleware ini membolehkan kita melaksanakan atau merekod tindakan antara ejen dengan permintaan kepada LLM.

Middleware ini mengandungi maklumat penting seperti `messages` yang dihantar kepada perkhidmatan AI.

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

**Memori Ejen**

Dalam [pelajaran Memori Ejen](../13-agent-memory/README.md), anda telah melihat sebab memori penting:
memori membolehkan ejen mengingati perkara yang anda beritahu, jadi anda tidak perlu mengulanginya.
Microsoft Agent Framework menyediakan tiga komponen asas untuk memori, dan setiap satunya
dibina berasaskan komponen sebelumnya. Anda tidak perlu menggunakan ketiga-tiganya serentak. Mulakan dengan sesi dan
tambahkan yang lain apabila ejen anda memerlukannya.

*Memori jangka pendek dengan sesi*

**Sesi** menyimpan sejarah satu perbualan. Anggaplah ia sebagai buku nota yang disimpan oleh ejen
semasa anda berbual. Anda telah mempelajari sesi dalam bahagian Sesi Ejen di atas:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Tiada persediaan tambahan diperlukan. Agent Framework menyimpan mesej dalam sesi untuk
anda menggunakan **penyedia sejarah** terbina dalam (komponen yang memuatkan dan menyimpan mesej)
bernama `InMemoryHistoryProvider`. Buku nota ini hanya bertahan selagi program anda berjalan.

*Menyimpan perbualan untuk kemudian*

Untuk meneruskan perbualan selepas aplikasi anda dimulakan semula, simpan sesi dan muatkannya semula.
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

Ejen boleh menjawab "Lisbon" kerana sesi yang dipulihkan masih menyimpan mesej
terdahulu. Aplikasi sebenar biasanya akan menyimpan satu sesi bagi setiap pengguna dalam pangkalan data dan bukannya
dalam fail setempat.

*Memori jangka panjang dengan penyedia konteks*

Kadangkala ejen perlu mengingati fakta merentasi perbualan yang *berbeza*, seperti
tempat duduk kegemaran seseorang pengembara. **Penyedia konteks** mengendalikan perkara ini. Ia ialah kelas kecil dengan
dua cangkuk yang dipanggil oleh Agent Framework pada setiap pelaksanaan:

• **`before_run`**: Berjalan sebelum model dipanggil. Gunakannya untuk menambah perkara yang perlu diingati oleh ejen, seperti "Pengembara ini lebih suka tempat duduk tepi tingkap".

• **`after_run`**: Berjalan selepas model membalas. Gunakannya untuk mengesan fakta baharu yang wajar disimpan.

Berikut ialah penyedia ringkas yang mengingati satu jenis keutamaan:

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

Untuk menggunakannya, hantarkan penyedia kepada `as_agent()` bersama `client` yang anda cipta pada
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

Pelaksanaan kedua memulakan sesi baharu, jadi ia tidak dapat melihat perbualan pertama. Ejen itu
masih mencadangkan tempat duduk tepi tingkap kerana `before_run` menambahkan keutamaan yang disimpan
pada arahannya. Sesi juga terus berfungsi seperti biasa: Agent Framework menambah penyedia sejarah terbina dalamnya secara automatik melainkan anda membekalkan penyedia sendiri.


Contoh ini menyimpan keutamaan dalam memori untuk setiap pengguna, yang sesuai untuk pembelajaran.
Dalam aplikasi sebenar, anda akan menyimpannya bagi setiap pengguna dalam pangkalan data. Perkhidmatan memori sedia guna boleh
disambungkan dengan cara yang sama. Contohnya, pakej pilihan `agent-framework-mem0` (prapelancaran
pada masa penulisan) menyediakan `Mem0ContextProvider`, yang menyimpan memori dalam
[Mem0](../13-agent-memory/README.md#mem0).

**Kebolehcerapan Ejen**

Kebolehcerapan penting untuk membina sistem agentik yang boleh dipercayai dan mudah diselenggara. MAF berintegrasi dengan OpenTelemetry untuk menyediakan penjejakan dan metrik demi kebolehcerapan yang lebih baik.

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

MAF menawarkan aliran kerja yang terdiri daripada langkah-langkah yang telah ditetapkan untuk menyelesaikan tugas serta merangkumi ejen AI sebagai komponen dalam langkah-langkah tersebut.

Aliran kerja terdiri daripada komponen yang berbeza untuk membolehkan kawalan aliran yang lebih baik. Aliran kerja juga membolehkan **orkestrasi berbilang ejen** dan **titik semak** untuk menyimpan keadaan aliran kerja.

Komponen teras aliran kerja ialah:

**Pelaksana**

Pelaksana menerima mesej input, melaksanakan tugas yang diberikan kepadanya, kemudian menghasilkan mesej output. Ini menggerakkan aliran kerja ke hadapan ke arah penyelesaian tugas yang lebih besar. Pelaksana boleh berupa ejen AI atau logik tersuai.

**Tepi**

Tepi digunakan untuk menentukan aliran mesej dalam aliran kerja. Tepi ini boleh berupa:

*Tepi terus* - Sambungan mudah satu dengan satu antara pelaksana:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Tepi bersyarat* - Diaktifkan apabila syarat tertentu dipenuhi. Contohnya, apabila bilik hotel tidak tersedia, pelaksana boleh mencadangkan pilihan lain.

*Tepi switch-case* - Menghalakan mesej kepada pelaksana yang berbeza berdasarkan syarat yang ditetapkan. Contohnya, jika pelanggan perjalanan mempunyai akses keutamaan, tugas mereka akan dikendalikan melalui aliran kerja lain.

*Tepi fan-out* - Menghantar satu mesej kepada berbilang sasaran.

*Tepi fan-in* - Mengumpulkan berbilang mesej daripada pelaksana yang berbeza dan menghantarnya kepada satu sasaran.

**Peristiwa**

Semak `event.type` pada setiap `WorkflowEvent` untuk melihat perkara yang berlaku:

- `started` - Pelaksanaan aliran kerja bermula
- `output` - Aliran kerja menghasilkan output dalam `event.data`
- `failed` - Aliran kerja ditamatkan dengan ralat
- `executor_invoked` - Pelaksana mula memproses
- `executor_completed` - Pelaksana selesai memproses
- `request_info` - Pelaksana meminta input. Gunakan `event.request_id` untuk menghantar jawapan.

## Corak MAF Lanjutan

Bahagian di atas merangkumi konsep utama Microsoft Agent Framework. Semasa anda membina ejen yang lebih kompleks, berikut ialah beberapa corak lanjutan yang boleh dipertimbangkan:

- **Komposisi Middleware**: Rantaikan berbilang pengendali middleware (pengelogan, pengesahan, had kadar) menggunakan middleware fungsi dan sembang untuk mengawal tingkah laku ejen dengan lebih terperinci.
- **Titik Semak Aliran Kerja**: Gunakan peristiwa aliran kerja dan pensirian untuk menyimpan serta menyambung semula proses ejen yang berjalan lama.
- **Pemilihan Alat Dinamik**: Gabungkan RAG pada perihalan alat dengan pendaftaran alat MAF untuk memaparkan hanya alat yang berkaitan bagi setiap pertanyaan.
- **Serah Tugas Berbilang Ejen**: Gunakan tepi aliran kerja dan penghalaan bersyarat untuk mengatur serah tugas antara ejen khusus.

## Mengehoskan Ejen LangChain / LangGraph pada Microsoft Foundry

Microsoft Agent Framework **boleh saling beroperasi dengan rangka kerja lain** — anda tidak terhad kepada ejen yang ditulis dengan MAF. Jika anda sudah mempunyai ejen yang dibina dengan **LangChain** atau **LangGraph**, anda boleh menjalankannya sebagai **ejen dihoskan Microsoft Foundry** supaya Foundry menguruskan masa jalan, sesi, penskalaan, identiti dan titik akhir protokol untuk anda, manakala logik ejen anda kekal dalam LangGraph.

Hal ini dilakukan dengan pakej `langchain_azure_ai.agents.hosting`, yang mendedahkan graf LangGraph yang dikompil melalui protokol yang sama seperti yang digunakan oleh ejen dihoskan Foundry.

**1. Pasang tambahan pengehosan:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tambahan `hosting` memasang pustaka protokol Foundry: `azure-ai-agentserver-responses` (titik akhir `/responses` yang serasi dengan OpenAI) dan `azure-ai-agentserver-invocations` (titik akhir `/invocations` generik).

**2. Pilih protokol pengehosan:**

| Protokol | Kelas hos | Titik akhir | Gunakan apabila |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Anda mahukan sembang serasi OpenAI, penstriman, sejarah respons dan penyusunan perbualan — pilihan lalai yang disyorkan untuk ejen perbualan. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Anda memerlukan bentuk JSON tersuai, titik akhir gaya webhook atau pemprosesan bukan perbualan. |

Oleh sebab **Responses API ialah API utama untuk pembangunan gaya ejen dalam Foundry**, mulakan dengan `ResponsesHostServer` untuk kebanyakan ejen.

**3. Konfigurasikan pemboleh ubah persekitaran** (`az login` dahulu supaya `DefaultAzureCredential` dapat mengesahkan):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Apabila ejen itu kemudian dijalankan sebagai ejen dihoskan dalam Foundry, platform menyuntik `FOUNDRY_PROJECT_ENDPOINT` secara automatik.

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

Jalankannya secara setempat dengan `python main.py`, kemudian hantar permintaan Responses ke `http://localhost:8088/responses`.

**Tingkah laku utama:**

- **Perbualan**: Klien meneruskan perbualan dengan menghantar `previous_response_id` atau ID `conversation`. Jika graf anda dikompil dengan penyemak titik LangGraph, Foundry memautkan keadaan perbualan kepada titik semak (gunakan penyemak titik tahan lama dalam produksi; `MemorySaver` memadai untuk ujian setempat).
- **Penglibatan manusia dalam gelung**: Jika graf anda menggunakan LangGraph `interrupt()`, `ResponsesHostServer` memaparkan gangguan yang belum selesai sebagai item Responses `function_call` / `mcp_approval_request`, dan klien menyambung semula dengan `function_call_output` / `mcp_approval_response` yang sepadan.
- **Gunakan pada Foundry**: Contoh `ResponsesHostServer` setempat ini bukan templat penggunaan Foundry dengan sendirinya. Untuk penggunaan sebenar, ikuti [panduan mula pantas ejen dihoskan](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) semasa, pilih laluan LangChain/LangGraph dan gunakan [sampel ejen dihoskan Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) yang diselenggarakan. Penggunaan memerlukan peranan **Foundry Project Manager** serta prasyarat projek tambahan; semak templat sebelum menyediakan sumber.

Versi setempat contoh ini yang boleh dijalankan terdapat dalam [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Untuk panduan penuh pengehosan LangGraph, termasuk protokol Invocations, skema permintaan tersuai dan penyelesaian masalah, lihat [Hoskan ejen LangGraph sebagai ejen dihoskan Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Sampel Kod 

Sampel kod untuk Microsoft Agent Framework boleh ditemukan dalam repositori ini di bawah fail `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Ada Lagi Soalan Tentang Microsoft Agent Framework?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri waktu pejabat dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.
## Pelajaran Sebelumnya

[Memori untuk Ejen AI](../13-agent-memory/README.md)

## Pelajaran Seterusnya

[Membina Ejen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->