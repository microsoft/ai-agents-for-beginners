# Meneroka Rangka Kerja Ejen Microsoft

![Agent Framework](../../../translated_images/ms/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Pengenalan

Pelajaran ini akan merangkumi:

- Memahami Rangka Kerja Ejen Microsoft: Ciri Utama dan Nilai  
- Meneroka Konsep Utama Rangka Kerja Ejen Microsoft
- Corak MAF Lanjutan: Aliran Kerja, Perisian Perantara, dan Memori

## Matlamat Pembelajaran

Selepas menamatkan pelajaran ini, anda akan tahu cara untuk:

- Membina Ejen AI Sedia Produksi menggunakan Rangka Kerja Ejen Microsoft
- Menerapkan ciri teras Rangka Kerja Ejen Microsoft kepada Kes Penggunaan Ejen anda
- Menggunakan corak lanjutan termasuk aliran kerja, perisian perantara, dan kebolehamatan

## Contoh Kod 

Contoh kod untuk [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) boleh didapati dalam repositori ini di bawah fail `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Memahami Rangka Kerja Ejen Microsoft

![Framework Intro](../../../translated_images/ms/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ialah rangka kerja satu padu Microsoft untuk membina ejen AI. Ia menawarkan fleksibiliti untuk menangani pelbagai kes penggunaan ejen yang dilihat dalam persekitaran produksi dan penyelidikan termasuk:

- **Penyelarasan Ejen Berturutan** dalam senario di mana aliran kerja langkah demi langkah diperlukan.
- **Penyelarasan Serentak** dalam senario di mana ejen perlu melengkapkan tugasan pada masa yang sama.
- **Penyelarasan Perbualan Kumpulan** dalam senario di mana ejen boleh bekerjasama bersama pada satu tugasan.
- **Penyelarasan Penyerahan** dalam senario di mana ejen menyerahkan tugasan satu sama lain apabila subtugas selesai.
- **Penyelarasan Magnetik** dalam senario di mana ejen pengurus mencipta dan mengubah senarai tugasan serta mengendalikan penyelarasan subagen untuk melengkapkan tugasan.

Untuk menyampaikan Ejen AI dalam Produksi, MAF juga termasuk ciri untuk:

- **Kebolehamatan** melalui penggunaan OpenTelemetry di mana setiap tindakan Ejen AI termasuk pemanggilan alat, langkah penyelarasan, aliran penalaran dan pemantauan prestasi melalui papan pemuka Microsoft Foundry.
- **Keselamatan** dengan mengehos ejen secara asli di Microsoft Foundry yang merangkumi kawalan keselamatan seperti akses berdasarkan peranan, pengendalian data peribadi dan keselamatan kandungan terbina dalam.
- **Ketahanan** kerana benang dan aliran kerja Ejen boleh berhenti, disambung semula dan dipulihkan dari kesilapan yang membolehkan proses berjalan lebih lama.
- **Kawalan** kerana aliran kerja manusia dalam gelung disokong di mana tugasan ditandakan sebagai memerlukan kelulusan manusia.

Rangka Kerja Ejen Microsoft juga memberi tumpuan kepada menjadi interoperable dengan:

- **Bebas Awan** - Ejen boleh dijalankan dalam kontena, di premis dan merentasi beberapa awan berbeza.
- **Bebas Penyedia** - Ejen boleh dibuat melalui SDK pilihan anda termasuk Azure OpenAI dan OpenAI
- **Mengintegrasikan Standard Terbuka** - Ejen boleh menggunakan protokol seperti Agent-to-Agent(A2A) dan Model Context Protocol (MCP) untuk menemui dan menggunakan ejen dan alat lain.
- **Pemalam dan Penyambung** - Sambungan boleh dibuat ke perkhidmatan data dan memori seperti Microsoft Fabric, SharePoint, Pinecone dan Qdrant.

Mari kita lihat bagaimana ciri-ciri ini diterapkan kepada beberapa konsep teras Rangka Kerja Ejen Microsoft.

Jalankan kod Rangka Kerja Ejen Microsoft anda secara tempatan, terbitkan ia ke Microsoft Foundry sebagai ejen yang dihos, atau sambungkan ia ke ejen prompt Foundry. Menggunakan ejen prompt bermaksud Foundry mengendalikan penyelarasan ejen tersebut; penerbitan ejen yang dihos bermaksud kod anda mengawal penyelarasan manakala Foundry menguruskan pengehosan. Semak [jenis ejen Microsoft dalam Sekilas Pandang di Pelajaran 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) untuk memisahkan pilihan rangka kerja anda daripada pilihan masa jalan dan pengehosan anda.

## Konsep Utama Rangka Kerja Ejen Microsoft

### Ejen

![Agent Framework](../../../translated_images/ms/agent-components.410a06daf87b4fef.webp)

**Membina Ejen**

Pembinaan ejen dilakukan dengan menentukan perkhidmatan inferens (Penyedia LLM), satu
set arahan untuk diikuti oleh Ejen AI, dan `name` yang diberikan.
Pasang kebergantungan kursus dan konfigurasi projek Microsoft Foundry anda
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

Untuk titik akhir Azure OpenAI berdiri sendiri, lihat [contoh Pelajaran 2 Azure OpenAI](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Jika anda juga menggunakan OpenAI, tetapkan `OPENAI_API_KEY` dalam persekitaran anda. `OpenAIChatClient`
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

Untuk titik akhir Chat Completions yang serasi dengan OpenAI, nyatakan URL asas dan modelnya.
Contoh [MiniMax](https://platform.minimaxi.com/) ini juga memerlukan `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Untuk ejen jauh menggunakan protokol A2A, lihat [contoh Pelajaran 11 A2A](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Menjalankan Ejen**

Gunakan `agent.run()` untuk respons lengkap. Untuk menerima kemas kini apabila tiba,
ulangi ke atas `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Setiap larian ejen juga boleh mempunyai pilihan untuk menyesuaikan parameter seperti `max_tokens` yang digunakan oleh ejen, `tools` yang ejen tersebut mampu panggil, dan malah `model` itu sendiri yang digunakan oleh ejen.

Ini berguna dalam kes di mana model atau alat tertentu diperlukan untuk melengkapkan tugasan pengguna.

**Alat**

Alat boleh ditakrifkan semasa menentukan ejen:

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

Gunakan `agent.create_session()` dan luluskan sesi yang sama kepada setiap larian untuk mengekalkan
keadaan perbualan merentasi giliran. Larian tanpa sesi tidak berkongsi konteks
dengan larian kemudian.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Anda kemudiannya boleh menserialkan sesi untuk menyimpannya untuk kegunaan kemudian:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Perisian Perantara Ejen**

Ejen berinteraksi dengan alat dan LLM untuk melengkapkan tugasan pengguna. Dalam senario tertentu, kita mahu melaksanakan atau menjejaki di antara interaksi ini. Perisian perantara ejen membolehkan kita melakukan ini melalui:

*Perisian Perantara Fungsi*

Perisian perantara ini membenarkan kita melaksanakan tindakan antara ejen dan fungsi/alat yang akan dipanggilnya. Contohnya apabila anda mungkin mahu melakukan pencatatan pada panggilan fungsi.

Dalam kod di bawah `next` menentukan sama ada perisian perantara seterusnya atau fungsi sebenar harus dipanggil.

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

*Perisian Perantara Sembang*

Perisian perantara ini membenarkan kita melaksanakan atau mencatat tindakan antara ejen dan permintaan antara LLM.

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

Seperti yang dibincangkan dalam pelajaran `Agentic Memory`, memori adalah elemen penting untuk membolehkan ejen beroperasi merentasi konteks berbeza. MAF menawarkan beberapa jenis memori yang berbeza:

*Penyimpanan Dalam Memori*

Ini adalah memori yang disimpan dalam sesi semasa masa jalan aplikasi.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Mesej Kekal*

Memori ini digunakan apabila menyimpan sejarah perbualan merentasi sesi yang berbeza. Ia ditakrifkan menggunakan `chat_message_store_factory` :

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

Memori ini ditambah ke konteks sebelum ejen dijalankan. Memori ini boleh disimpan dalam perkhidmatan luaran seperti mem0:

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

**Kebolehamatan Ejen**

Kebolehamatan penting untuk membina sistem ejen yang boleh dipercayai dan boleh diselenggara. MAF mengintegrasikan dengan OpenTelemetry untuk menyediakan penjejakan dan meter untuk kebolehamatan yang lebih baik.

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

MAF menawarkan aliran kerja yang merupakan langkah pra-tetap untuk melengkapkan tugasan dan termasuk ejen AI sebagai komponen dalam langkah-langkah tersebut.

Aliran kerja terbentuk daripada pelbagai komponen yang membenarkan kawalan aliran yang lebih baik. Aliran kerja juga membolehkan **penyelarasan multi-ejen** dan **penyimpanan titik semak** untuk menyimpan keadaan aliran kerja.

Komponen teras aliran kerja ialah:

**Pelaksana**

Pelaksana menerima mesej input, melaksanakan tugasan yang diberikan, dan kemudian menghasilkan mesej output. Ini menggerakkan aliran kerja ke arah melengkapkan tugasan yang lebih besar. Pelaksana boleh menjadi ejen AI atau logik tersuai.

**Sisi**

Sisi digunakan untuk menentukan aliran mesej dalam aliran kerja. Ini boleh jadi:

*Sisi Terus* - Sambungan satu-ke-satu mudah antara pelaksana:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Sisi Bersyarat* - Diaktifkan selepas syarat tertentu dipenuhi. Sebagai contoh, apabila bilik hotel tidak tersedia, pelaksana boleh mencadangkan pilihan lain.

*Sisi Pilihan* - Menghala mesej kepada pelaksana berbeza berdasarkan syarat yang ditentukan. Sebagai contoh, jika pelanggan perjalanan mempunyai akses keutamaan dan tugasan mereka akan dikendalikan melalui aliran kerja lain.

*Sisi Pelepasan Berkumpulan* - Hantar satu mesej kepada pelbagai sasaran.

*Sisi Pengumpulan Berkumpulan* - Kumpul pelbagai mesej daripada pelaksana berbeza dan hantar kepada satu sasaran.

**Peristiwa**

Untuk menyediakan kebolehamatan yang lebih baik dalam aliran kerja, MAF menawarkan peristiwa terbina dalam untuk pelaksanaan termasuk:

- `WorkflowStartedEvent`  - Pelaksanaan aliran kerja bermula
- `WorkflowOutputEvent` - Aliran kerja menghasilkan output
- `WorkflowErrorEvent` - Aliran kerja menghadapi ralat
- `ExecutorInvokeEvent`  - Pelaksana mula memproses
- `ExecutorCompleteEvent`  -  Pelaksana selesai memproses
- `RequestInfoEvent` - Permintaan dikeluarkan

## Corak MAF Lanjutan

Bahagian di atas merangkumi konsep utama Rangka Kerja Ejen Microsoft. Apabila anda membina ejen yang lebih kompleks, berikut ialah beberapa corak lanjutan yang patut dipertimbangkan:

- **Komposisi Perisian Perantara**: Rantai pengendali perisian perantara berkali-kali (pencatatan, pengesahan, pengehad kadar) menggunakan perisian perantara fungsi dan sembang untuk kawalan halus ke atas tingkah laku ejen.
- **Penyimpanan Titik Semak Aliran Kerja**: Gunakan peristiwa aliran kerja dan penserialan untuk menyimpan dan menyambung semula proses ejen yang berjalan lama.
- **Pemilihan Alat Dinamik**: Gabungkan RAG ke atas penerangan alat dengan pendaftaran alat MAF untuk mempersembahkan hanya alat yang relevan untuk pertanyaan.
- **Penyerahan Multi-Ejen**: Gunakan sisi aliran kerja dan penghalaan bersyarat untuk menyelaraskan penyerahan antara ejen khusus.

## Mengehos Ejen LangChain / LangGraph pada Microsoft Foundry

Rangka Kerja Ejen Microsoft adalah **rangka kerja-interopabiliti** — anda tidak terhad kepada ejen yang ditulis dengan MAF. Jika anda sudah mempunyai ejen yang dibina dengan **LangChain** atau **LangGraph**, anda boleh menjalankannya sebagai **ejen yang dihos Microsoft Foundry** supaya Foundry mengurus masa jalan, sesi, penskalaan, identiti, dan titik akhir protokol untuk anda, sementara logik ejen anda kekal dalam LangGraph.

Ini dilakukan dengan pakej `langchain_azure_ai.agents.hosting`, yang mendedahkan graf LangGraph yang dikompilasi melalui protokol yang sama yang digunakan oleh ejen yang dihos Foundry.

**1. Pasang tambahan pengehosan:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Tambahan `hosting` memasang perpustakaan protokol Foundry: `azure-ai-agentserver-responses` (titik akhir `/responses` yang serasi OpenAI) dan `azure-ai-agentserver-invocations` (titik akhir generik `/invocations`).

**2. Pilih protokol pengehosan:**

| Protokol | Kelas hos | Titik akhir | Gunakan apabila |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Anda mahukan sembang serasi OpenAI, penstriman, sejarah respons, dan penjalinan perbualan — lalai yang disyorkan untuk ejen berkonversasi. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Anda perlukan bentuk JSON tersuai, titik akhir gaya webhook, atau pemprosesan bukan berkonversasi. |

Kerana **Responses API adalah API utama untuk pembangunan gaya ejen dalam Foundry**, mulakan dengan `ResponsesHostServer` untuk kebanyakan ejen.

**3. Konfigurasi pembolehubah persekitaran** (`az login` dahulu supaya `DefaultAzureCredential` boleh mengesahkan):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Apabila ejen nanti berfungsi sebagai ejen yang dihos di Foundry, platform secara automatik menyuntik `FOUNDRY_PROJECT_ENDPOINT`.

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

Jalankan secara tempatan dengan `python main.py`, kemudian hantar permintaan Responses ke `http://localhost:8088/responses`.

**Tingkah laku utama:**

- **Perbualan**: Pelanggan meneruskan perbualan dengan meluluskan `previous_response_id` atau ID `conversation`. Jika graf anda dikompilasi dengan pemeriksa titik semak LangGraph, Foundry mengikat keadaan perbualan ke titik semak (gunakan pemeriksa titik semak tahan lama dalam produksi; `MemorySaver` sesuai untuk ujian tempatan).
- **Manusia-dalam-gelung**: Jika graf anda menggunakan LangGraph `interrupt()`, `ResponsesHostServer` memaparkan gangguan tertunda sebagai item Responses `function_call` / `mcp_approval_request`, dan pelanggan meneruskan dengan padanan `function_call_output` / `mcp_approval_response`.
- **Terbit ke Foundry**: Gunakan Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (tempatan, memerlukan Docker), kemudian `azd provision` dan `azd deploy`. Penerbitan ejen yang dihos memerlukan peranan **Pengurus Projek Foundry**.

Versi boleh jalankan contoh ini terdapat dalam [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Untuk panduan penuh (Protokol Invocations, skema permintaan tersuai, dan penyelesaian masalah), lihat [Hoskan ejen LangGraph sebagai ejen yang dihos Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Contoh Kod 

Contoh kod untuk Microsoft Agent Framework boleh didapati dalam repositori ini di bawah fail `xx-python-agent-framework` dan `xx-dotnet-agent-framework`.

## Ada Lagi Soalan Tentang Microsoft Agent Framework?

Sertai [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk berjumpa dengan pelajar lain, menghadiri waktu pejabat dan dapatkan soalan agen AI anda dijawab.
## Pelajaran Sebelumnya

[Memori untuk Agen AI](../13-agent-memory/README.md)

## Pelajaran Seterusnya

[Membina Agen Pengguna Komputer (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->