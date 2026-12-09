# Meneroka Microsoft Agent Framework

![Rangka Kerja Ejen](../../../translated_images/ms/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Pengenalan

Pelajaran ini akan merangkumi:

- Memahami Microsoft Agent Framework: Ciri Utama dan Nilai  
- Meneroka Konsep Utama Microsoft Agent Framework
- Corak MAF Lanjutan: Aliran Kerja, Perisian Tengah dan Memori

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan mengetahui cara untuk:

- Membina Ejen AI Sedia untuk Pengeluaran menggunakan Microsoft Agent Framework
- Menggunakan ciri teras Microsoft Agent Framework untuk Kes Penggunaan Agentik anda
- Menggunakan corak lanjutan termasuk aliran kerja, perisian tengah dan kebolehcerapan

## Contoh Kod 

Contoh kod untuk [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) boleh didapati dalam repositori ini di bawah fail `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Memahami Microsoft Agent Framework

![Pengenalan Rangka Kerja](../../../translated_images/ms/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ialah rangka kerja bersatu Microsoft untuk membina ejen AI. Rangka kerja ini menawarkan fleksibiliti untuk menangani pelbagai kes penggunaan agentik yang terdapat dalam persekitaran pengeluaran dan penyelidikan, termasuk:

- **Orkestrasi Ejen berjujukan** dalam senario yang memerlukan aliran kerja langkah demi langkah.
- **Orkestrasi serentak** dalam senario yang memerlukan ejen menyelesaikan tugas pada masa yang sama.
- **Orkestrasi sembang berkumpulan** dalam senario yang membolehkan ejen bekerjasama dalam satu tugas.
- **Orkestrasi serah tugas** dalam senario yang ejen menyerahkan tugas kepada satu sama lain apabila subtugas selesai.
- **Orkestrasi magnetik** dalam senario yang ejen pengurus mencipta dan mengubah suai senarai tugas serta menyelaras ejen bawahan untuk menyelesaikan tugas.

Untuk membekalkan Ejen AI dalam Pengeluaran, MAF turut menyertakan ciri untuk:

- **Kebolehcerapan** melalui penggunaan OpenTelemetry, yang membolehkan setiap tindakan Ejen AI dipantau, termasuk penggunaan alat, langkah orkestrasi, aliran penaakulan dan pemantauan prestasi melalui papan pemuka Microsoft Foundry.
- **Keselamatan** dengan mengehoskan ejen secara natif pada Microsoft Foundry, yang merangkumi kawalan keselamatan seperti akses berasaskan peranan, pengendalian data peribadi dan keselamatan kandungan terbina dalam.
- **Ketahanan** kerana utas dan aliran kerja Ejen boleh dijeda, disambung semula dan dipulihkan daripada ralat, yang membolehkan proses berjalan lebih lama.
- **Kawalan** kerana aliran kerja yang melibatkan manusia dalam gelung disokong, dengan tugas ditandakan sebagai memerlukan kelulusan manusia.

Microsoft Agent Framework juga memfokuskan kepada kesalingoperasian dengan:

- **Bersifat agnostik awan** - Ejen boleh berjalan dalam kontena, di premis dan merentasi pelbagai awan.
- **Bersifat agnostik penyedia** - Ejen boleh dicipta menggunakan SDK pilihan anda, termasuk Azure OpenAI dan OpenAI
- **Mengintegrasikan piawaian terbuka** - Ejen boleh menggunakan protokol seperti Agent-to-Agent(A2A) dan Model Context Protocol (MCP) untuk menemui dan menggunakan ejen serta alat lain.
- **Pemalam dan penyambung** - Sambungan boleh dibuat kepada perkhidmatan data dan memori seperti Microsoft Fabric, SharePoint, Pinecone dan Qdrant.

Mari kita lihat cara ciri-ciri ini digunakan pada beberapa konsep teras Microsoft Agent Framework.

Jalankan kod Microsoft Agent Framework anda secara setempat, gunakan kod itu pada Microsoft Foundry sebagai ejen dihoskan, atau sambungkannya kepada ejen prompt Foundry. Menggunakan ejen prompt bermakna Foundry menjalankan orkestrasi ejen tersebut; menggunakan ejen dihoskan bermakna kod anda mengendalikan orkestrasi manakala Foundry mengurus pengehosan. Semak [jenis ejen Microsoft secara ringkas dalam Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) untuk membezakan pilihan rangka kerja anda daripada pilihan masa jalan dan pengehosan.

## Konsep Utama Microsoft Agent Framework

### Ejen

![Rangka Kerja Ejen](../../../translated_images/ms/agent-components.410a06daf87b4fef.webp)

**Mencipta Ejen**

Penciptaan ejen dilakukan dengan mentakrifkan perkhidmatan inferens (Penyedia LLM), satu
set arahan untuk dipatuhi oleh Ejen AI, dan `name` yang ditetapkan.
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
Jika anda turut menggunakan OpenAI, tetapkan `OPENAI_API_KEY` dalam persekitaran anda. `OpenAIChatClient`
menggunakan API Responses dan `OpenAIChatCompletionClient` menggunakan API Chat Completions.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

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

Gunakan `agent.run()` untuk mendapatkan respons lengkap. Untuk menerima kemas kini semasa ia tiba,
ulangi proses untuk `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Setiap pelaksanaan ejen juga boleh mempunyai pilihan untuk menyesuaikan parameter seperti `max_tokens` yang digunakan oleh ejen, `tools` yang boleh dipanggil oleh ejen itu, malah `model` itu sendiri yang digunakan untuk ejen tersebut.

Ini berguna dalam kes yang memerlukan model atau alat tertentu untuk menyelesaikan tugas pengguna.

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

Gunakan `agent.create_session()` dan hantar sesi yang sama kepada setiap pelaksanaan untuk mengekalkan
keadaan perbualan merentas giliran. Pelaksanaan tanpa sesi tidak berkongsi konteks
dengan pelaksanaan seterusnya.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Anda kemudian boleh mensiri sesi tersebut untuk menyimpannya bagi kegunaan kemudian:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Perisian Tengah Ejen**

Ejen berinteraksi dengan alat dan LLM untuk menyelesaikan tugas pengguna. Dalam sesetengah senario, kita mahu melaksanakan atau menjejak tindakan di antara interaksi ini. Perisian tengah ejen membolehkan kita berbuat demikian melalui:

*Perisian Tengah Fungsi*

Perisian tengah ini membolehkan kita melaksanakan tindakan di antara ejen dengan fungsi/alat yang akan dipanggilnya. Contohnya, ciri ini boleh digunakan apabila anda mahu membuat pengelogan pada panggilan fungsi.

Dalam kod di bawah, `next` menentukan sama ada perisian tengah seterusnya atau fungsi sebenar yang patut dipanggil.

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

Perisian tengah ini membolehkan kita melaksanakan atau mengelog tindakan di antara ejen dengan permintaan kepada LLM.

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

Seperti yang dibincangkan dalam pelajaran `Agentic Memory`, memori ialah unsur penting yang membolehkan ejen beroperasi merentasi konteks yang berbeza. MAF menawarkan beberapa jenis memori yang berbeza:

*Storan Dalam Memori*

Ini ialah memori yang disimpan dalam sesi semasa masa jalan aplikasi.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mesej Berterusan*

Memori ini digunakan untuk menyimpan sejarah perbualan merentasi sesi yang berbeza. Ia ditakrifkan menggunakan `chat_message_store_factory` :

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

*Memori Dinamik*

Memori ini ditambahkan pada konteks sebelum ejen dijalankan. Memori ini boleh disimpan dalam perkhidmatan luaran seperti mem0:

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

**Kebolehcerapan Ejen**

Kebolehcerapan penting untuk membina sistem agentik yang boleh dipercayai dan mudah diselenggarakan. MAF berintegrasi dengan OpenTelemetry untuk menyediakan surihan dan metrik bagi kebolehcerapan yang lebih baik.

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

MAF menawarkan aliran kerja yang terdiri daripada langkah-langkah pratakrif untuk menyelesaikan tugas dan menyertakan ejen AI sebagai komponen dalam langkah-langkah tersebut.

Aliran kerja terdiri daripada pelbagai komponen yang membolehkan kawalan aliran yang lebih baik. Aliran kerja juga membolehkan **orkestrasi berbilang ejen** dan **titik semak** untuk menyimpan keadaan aliran kerja.

Komponen teras aliran kerja ialah:

**Pelaksana**

Pelaksana menerima mesej input, menjalankan tugas yang diberikan, kemudian menghasilkan mesej output. Ini menggerakkan aliran kerja ke hadapan untuk menyelesaikan tugas yang lebih besar. Pelaksana boleh berupa ejen AI atau logik tersuai.

**Sisi**

Sisi digunakan untuk mentakrifkan aliran mesej dalam aliran kerja. Sisi ini boleh berupa:

*Sisi Langsung* - Sambungan ringkas satu dengan satu antara pelaksana:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Sisi Bersyarat* - Diaktifkan selepas syarat tertentu dipenuhi. Contohnya, apabila bilik hotel tidak tersedia, pelaksana boleh mencadangkan pilihan lain.

*Sisi Suis-Kes* - Menghalakan mesej kepada pelaksana yang berbeza berdasarkan syarat yang ditetapkan. Contohnya, jika pelanggan perjalanan mempunyai akses keutamaan, tugas mereka akan dikendalikan melalui aliran kerja lain.

*Sisi Kipas Keluar* - Menghantar satu mesej kepada berbilang sasaran.

*Sisi Kipas Masuk* - Mengumpulkan berbilang mesej daripada pelaksana yang berbeza dan menghantarnya kepada satu sasaran.

**Peristiwa**

Untuk memberikan kebolehcerapan yang lebih baik terhadap aliran kerja, MAF menawarkan peristiwa terbina dalam untuk pelaksanaan, termasuk:

- `WorkflowStartedEvent`  - Pelaksanaan aliran kerja bermula
- `WorkflowOutputEvent` - Aliran kerja menghasilkan output
- `WorkflowErrorEvent` - Aliran kerja mengalami ralat
- `ExecutorInvokeEvent`  - Pelaksana mula memproses
- `ExecutorCompleteEvent`  -  Pelaksana selesai memproses
- `RequestInfoEvent` - Permintaan dikeluarkan

## Corak MAF Lanjutan

Bahagian di atas merangkumi konsep utama Microsoft Agent Framework. Apabila anda membina ejen yang lebih kompleks, berikut ialah beberapa corak lanjutan yang boleh dipertimbangkan:

- **Penggubahan Perisian Tengah**: Rantaikan berbilang pengendali perisian tengah (pengelogan, pengesahan, pengehadan kadar) menggunakan perisian tengah fungsi dan sembang untuk mengawal tingkah laku ejen dengan lebih terperinci.
- **Titik Semak Aliran Kerja**: Gunakan peristiwa aliran kerja dan pensirian untuk menyimpan dan menyambung semula proses ejen yang berjalan lama.
- **Pemilihan Alat Dinamik**: Gabungkan RAG pada perihalan alat dengan pendaftaran alat MAF untuk memaparkan hanya alat yang berkaitan bagi setiap pertanyaan.
- **Serah Tugas Berbilang Ejen**: Gunakan sisi aliran kerja dan penghalaan bersyarat untuk mengatur serah tugas antara ejen khusus.

## Mengehoskan Ejen LangChain / LangGraph pada Microsoft Foundry

Microsoft Agent Framework **saling kendali antara rangka kerja** — anda tidak terhad kepada ejen yang ditulis menggunakan MAF. Jika anda sudah mempunyai ejen yang dibina dengan **LangChain** atau **LangGraph**, anda boleh menjalankannya sebagai **ejen dihoskan Microsoft Foundry** supaya Foundry mengurus masa jalan, sesi, penskalaan, identiti dan titik akhir protokol untuk anda, manakala logik ejen anda kekal dalam LangGraph.

Ini dilakukan menggunakan pakej `langchain_azure_ai.agents.hosting`, yang mendedahkan graf LangGraph yang dikompil melalui protokol yang sama seperti yang digunakan oleh ejen dihoskan Foundry.

**1. Pasang tambahan pengehosan:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tambahan `hosting` memasang pustaka protokol Foundry: `azure-ai-agentserver-responses` (titik akhir `/responses` yang serasi dengan OpenAI) dan `azure-ai-agentserver-invocations` (titik akhir `/invocations` generik).

**2. Pilih protokol pengehosan:**

| Protokol | Kelas hos | Titik akhir | Gunakan apabila |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Anda mahukan sembang yang serasi dengan OpenAI, penstriman, sejarah respons dan utas perbualan — pilihan lalai yang disyorkan untuk ejen perbualan. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Anda memerlukan bentuk JSON tersuai, titik akhir gaya webhook atau pemprosesan bukan perbualan. |

Memandangkan **API Responses ialah API utama untuk pembangunan gaya ejen dalam Foundry**, mulakan dengan `ResponsesHostServer` bagi kebanyakan ejen.

**3. Konfigurasikan pemboleh ubah persekitaran** (`az login` dahulu supaya `DefaultAzureCredential` boleh mengesahkan):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Apabila ejen itu kemudiannya berjalan sebagai ejen dihoskan dalam Foundry, platform akan memasukkan `FOUNDRY_PROJECT_ENDPOINT` secara automatik.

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

- **Perbualan**: Klien meneruskan perbualan dengan menghantar `previous_response_id` atau ID `conversation`. Jika graf anda dikompil dengan penyemak titik LangGraph, Foundry memautkan keadaan perbualan kepada titik semak (gunakan penyemak titik tahan lama dalam pengeluaran; `MemorySaver` memadai untuk ujian setempat).
- **Manusia dalam gelung**: Jika graf anda menggunakan LangGraph `interrupt()`, `ResponsesHostServer` memaparkan gangguan tertangguh sebagai item Responses `function_call` / `mcp_approval_request`, dan klien menyambung semula dengan `function_call_output` / `mcp_approval_response` yang sepadan.
- **Gunakan pada Foundry**: Contoh `ResponsesHostServer` setempat ini bukan templat penggunaan Foundry dengan sendirinya. Untuk penggunaan sebenar, ikuti [panduan mula pantas ejen dihoskan](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) terkini, pilih laluan LangChain/LangGraph dan gunakan [contoh ejen dihoskan Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) yang diselenggarakan. Penggunaan memerlukan peranan **Pengurus Projek Foundry** dan prasyarat projek tambahan; semak templat sebelum memperuntukkan sumber.

Versi contoh ini yang boleh dijalankan secara setempat terdapat dalam [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Untuk panduan lengkap mengehos LangGraph, termasuk protokol Invocations, skema permintaan tersuai dan penyelesaian masalah, lihat [Ejen LangGraph hos sebagai ejen hos Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Sampel Kod 

Sampel kod untuk Microsoft Agent Framework boleh didapati dalam repositori ini di bawah fail `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Ada Lagi Soalan Tentang Microsoft Agent Framework?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk berkenalan dengan pelajar lain, menghadiri sesi waktu pejabat dan mendapatkan jawapan bagi soalan anda tentang Ejen AI.
## Pelajaran Sebelumnya

[Memori untuk Ejen AI](../13-agent-memory/README.md)

## Pelajaran Seterusnya

[Membina Ejen Penggunaan Komputer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->