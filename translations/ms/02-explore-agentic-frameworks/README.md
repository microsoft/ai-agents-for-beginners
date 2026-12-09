[![Meneroka Rangka Kerja Ejen AI](../../../translated_images/ms/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# Terokai Rangka Kerja Ejen AI

Rangka kerja ejen AI ialah platform perisian yang direka untuk memudahkan penciptaan, penggunaan dan pengurusan ejen AI. Rangka kerja ini menyediakan komponen, abstraksi dan alat sedia bina kepada pembangun bagi memperkemas pembangunan sistem AI yang kompleks.

Rangka kerja ini membantu pembangun menumpukan perhatian pada aspek unik aplikasi mereka dengan menyediakan pendekatan piawai untuk cabaran lazim dalam pembangunan ejen AI. Rangka kerja ini meningkatkan kebolehskalaan, kebolehcapaian dan kecekapan dalam membina sistem AI.

## Pengenalan 

Pelajaran ini akan membincangkan:

- Apakah Rangka Kerja Ejen AI dan apakah yang membolehkannya dicapai oleh pembangun?
- Bagaimanakah pasukan boleh menggunakannya untuk membuat prototaip dengan pantas, melakukan lelaran dan meningkatkan keupayaan ejen mereka?
- Apakah perbezaan antara rangka kerja dan alat yang dicipta oleh Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> dan <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Bolehkah saya menyepadukan alat ekosistem Azure sedia ada saya secara langsung, atau adakah saya memerlukan penyelesaian kendiri?
- Apakah Microsoft Foundry Agent Service dan bagaimanakah perkhidmatan ini membantu saya?
- Jenis ejen Microsoft yang manakah sesuai dengan keperluan anda, dan bagaimanakah rangka kerja Microsoft Copilot (pratonton) mengubah masa jalan?

## Matlamat pembelajaran

Matlamat pelajaran ini adalah untuk membantu anda memahami:

- Peranan Rangka Kerja Ejen AI dalam pembangunan AI.
- Cara memanfaatkan Rangka Kerja Ejen AI untuk membina ejen pintar.
- Keupayaan utama yang dibolehkan oleh Rangka Kerja Ejen AI.
- Perbezaan antara Microsoft Agent Framework dengan Microsoft Foundry Agent Service.
- Cara memilih jenis ejen Microsoft berdasarkan pihak yang memiliki orkestrasi dan masa jalan, serta membezakan jenis ejen daripada rangka kerja Microsoft Copilot (pratonton).

## Apakah Rangka Kerja Ejen AI dan apakah yang membolehkannya dilakukan oleh pembangun?

Rangka Kerja AI tradisional boleh membantu anda menyepadukan AI ke dalam aplikasi anda dan menjadikan aplikasi ini lebih baik dengan cara berikut:

- **Pemperibadian**: AI boleh menganalisis tingkah laku dan keutamaan pengguna untuk memberikan cadangan, kandungan dan pengalaman yang diperibadikan.
Contoh: Perkhidmatan penstriman seperti Netflix menggunakan AI untuk mencadangkan filem dan rancangan berdasarkan sejarah tontonan, sekali gus meningkatkan penglibatan dan kepuasan pengguna.
- **Automasi dan Kecekapan**: AI boleh mengautomatikkan tugas berulang, memperkemas aliran kerja dan meningkatkan kecekapan operasi.
Contoh: Aplikasi khidmat pelanggan menggunakan chatbot berasaskan AI untuk mengendalikan pertanyaan lazim, mengurangkan masa respons dan membolehkan ejen manusia menumpukan perhatian pada isu yang lebih kompleks.
- **Pengalaman Pengguna yang Dipertingkat**: AI boleh meningkatkan pengalaman pengguna secara keseluruhan dengan menyediakan ciri pintar seperti pengecaman suara, pemprosesan bahasa semula jadi dan teks ramalan.
Contoh: Pembantu maya seperti Siri dan Google Assistant menggunakan AI untuk memahami dan membalas arahan suara, sekali gus memudahkan pengguna berinteraksi dengan peranti mereka.

### Semua itu kedengaran hebat, bukan? Jadi, mengapa kita memerlukan Rangka Kerja Ejen AI?

Rangka kerja Ejen AI menawarkan lebih daripada sekadar rangka kerja AI. Rangka kerja ini direka untuk membolehkan penciptaan ejen pintar yang boleh berinteraksi dengan pengguna, ejen lain dan persekitaran untuk mencapai matlamat tertentu. Ejen ini boleh menunjukkan tingkah laku autonomi, membuat keputusan dan menyesuaikan diri dengan keadaan yang berubah-ubah. Mari kita lihat beberapa keupayaan utama yang dibolehkan oleh Rangka Kerja Ejen AI:

- **Kerjasama dan Penyelarasan Ejen**: Membolehkan penciptaan berbilang ejen AI yang boleh bekerjasama, berkomunikasi dan menyelaras untuk menyelesaikan tugas yang kompleks.
- **Automasi dan Pengurusan Tugas**: Menyediakan mekanisme untuk mengautomatikkan aliran kerja berbilang langkah, pengagihan tugas dan pengurusan tugas dinamik antara ejen.
- **Pemahaman dan Penyesuaian Kontekstual**: Melengkapkan ejen dengan keupayaan untuk memahami konteks, menyesuaikan diri dengan persekitaran yang berubah-ubah dan membuat keputusan berdasarkan maklumat masa nyata.

Ringkasnya, ejen membolehkan anda melakukan lebih banyak perkara, membawa automasi ke tahap seterusnya dan mencipta sistem yang lebih pintar yang boleh menyesuaikan diri serta belajar daripada persekitarannya.

## Bagaimanakah cara membuat prototaip dengan pantas, melakukan lelaran dan meningkatkan keupayaan ejen?

Landskap ini berubah dengan pantas, tetapi terdapat beberapa perkara yang lazim dalam kebanyakan Rangka Kerja Ejen AI yang boleh membantu anda membuat prototaip dan melakukan lelaran dengan pantas, iaitu komponen modular, alat kolaboratif dan pembelajaran masa nyata. Mari kita terokai perkara ini:

- **Gunakan Komponen Modular**: SDK AI menawarkan komponen sedia bina seperti penyambung AI dan Memori, panggilan fungsi menggunakan bahasa semula jadi atau pemalam kod, templat gesaan dan banyak lagi.
- **Manfaatkan Alat Kolaboratif**: Reka bentuk ejen dengan peranan dan tugas tertentu supaya ejen dapat menguji dan memperhalus aliran kerja kolaboratif.
- **Belajar dalam Masa Nyata**: Laksanakan gelung maklum balas yang membolehkan ejen belajar daripada interaksi dan melaraskan tingkah laku mereka secara dinamik.

### Gunakan Komponen Modular

SDK seperti Microsoft Agent Framework menawarkan komponen sedia bina seperti penyambung AI, takrifan alat dan pengurusan ejen.

**Cara pasukan boleh menggunakannya**: Pasukan boleh menggabungkan komponen ini dengan pantas untuk mencipta prototaip berfungsi tanpa perlu bermula dari awal, sekali gus membolehkan percubaan dan lelaran dilakukan dengan pantas.

**Cara ia berfungsi dalam amalan**: Anda boleh menggunakan penghurai sedia bina untuk mengekstrak maklumat daripada input pengguna, modul memori untuk menyimpan dan mendapatkan semula data, serta penjana gesaan untuk berinteraksi dengan pengguna, semuanya tanpa perlu membina komponen ini dari awal.

**Kod contoh**. Mari kita lihat contoh cara menggunakan Microsoft Agent Framework dengan `FoundryChatClient` supaya model membalas input pengguna dengan panggilan alat:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

Contoh ini menunjukkan cara anda boleh memanfaatkan penghurai sedia bina untuk mengekstrak maklumat penting daripada input pengguna, seperti tempat asal, destinasi dan tarikh bagi permintaan tempahan penerbangan. Pendekatan modular ini membolehkan anda menumpukan perhatian pada logik peringkat tinggi.

### Manfaatkan Alat Kolaboratif

Rangka kerja seperti Microsoft Agent Framework memudahkan penciptaan berbilang ejen yang boleh bekerjasama.

**Cara pasukan boleh menggunakannya**: Pasukan boleh mereka bentuk ejen dengan peranan dan tugas tertentu supaya mereka dapat menguji dan memperhalus aliran kerja kolaboratif serta meningkatkan kecekapan sistem secara keseluruhan.

**Cara ia berfungsi dalam amalan**: Anda boleh mencipta sekumpulan ejen yang setiap satunya mempunyai fungsi khusus, seperti mendapatkan data, menganalisis atau membuat keputusan. Ejen ini boleh berkomunikasi dan berkongsi maklumat untuk mencapai matlamat bersama, seperti menjawab pertanyaan pengguna atau menyelesaikan tugas.

**Kod contoh (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

Kod sebelumnya menunjukkan cara anda boleh mencipta tugas yang melibatkan berbilang ejen yang bekerjasama untuk menganalisis data. Setiap ejen melaksanakan fungsi tertentu, dan tugas itu dijalankan dengan menyelaraskan ejen untuk mencapai hasil yang dikehendaki. Dengan mencipta ejen khusus yang mempunyai peranan tertentu, anda boleh meningkatkan kecekapan dan prestasi tugas.

### Belajar dalam Masa Nyata

Rangka kerja lanjutan menyediakan keupayaan untuk memahami dan menyesuaikan konteks dalam masa nyata.

**Cara pasukan boleh menggunakannya**: Pasukan boleh melaksanakan gelung maklum balas yang membolehkan ejen belajar daripada interaksi dan melaraskan tingkah laku mereka secara dinamik, sekali gus membawa kepada penambahbaikan berterusan dan pemurnian keupayaan.

**Cara ia berfungsi dalam amalan**: Ejen boleh menganalisis maklum balas pengguna, data persekitaran dan hasil tugas untuk mengemas kini pangkalan pengetahuan mereka, melaraskan algoritma membuat keputusan dan meningkatkan prestasi dari semasa ke semasa. Proses pembelajaran berlelaran ini membolehkan ejen menyesuaikan diri dengan keadaan dan keutamaan pengguna yang berubah-ubah, sekali gus meningkatkan keberkesanan sistem secara keseluruhan.

## Apakah perbezaan antara Microsoft Agent Framework dengan Microsoft Foundry Agent Service?

Terdapat banyak cara untuk membandingkan pendekatan ini, tetapi mari kita lihat beberapa perbezaan utama dari segi reka bentuk, keupayaan dan kes penggunaan sasarannya:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework menyediakan SDK untuk membina ejen dan aliran kerja berbilang ejen. `FoundryChatClient` menyambungkan aplikasi anda kepada penggunaan model dalam projek Foundry; ia tidak mencipta atau menerbitkan ejen yang diuruskan Foundry. Kod dan alat dijalankan dalam proses yang memanggilnya, manakala identiti Azure menyediakan akses tanpa kunci.

**Kes Penggunaan**: Membina ejen AI yang sedia untuk pengeluaran dengan penggunaan alat, aliran kerja berbilang langkah dan senario penyepaduan perusahaan.

Berikut ialah beberapa konsep teras penting Microsoft Agent Framework:

- **Ejen**. `FoundryChatClient` ialah klien model. Memanggil `provider.as_agent()` mencipta ejen Agent Framework dalam aplikasi anda, yang dikonfigurasikan dengan nama, arahan dan alat. Ejen boleh:
  - **Memproses mesej pengguna** dan menjana respons menggunakan penggunaan model dalam projek Foundry anda.
  - **Memanggil alat** secara automatik berdasarkan konteks perbualan.
  - **Meneruskan perbualan** apabila aplikasi anda menggunakan semula urutan yang sama.

Berikut ialah coretan kod yang menunjukkan cara mencipta ejen:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Alat**. Rangka kerja ini menyokong takrifan alat sebagai fungsi Python yang boleh dipanggil secara automatik oleh ejen. Alat didaftarkan semasa ejen dicipta:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Penyelarasan Berbilang Ejen**. Anda boleh mencipta berbilang ejen dengan pengkhususan yang berbeza dan menyelaraskan kerja mereka:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Penyepaduan Identiti Azure**. Rangka kerja ini menggunakan `AzureCliCredential` (atau `DefaultAzureCredential`) untuk pengesahan yang selamat dan tanpa kunci, sekali gus menghapuskan keperluan mengurus kunci API secara langsung.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (dahulunya Azure AI Agent Service) ialah platform terurus untuk membina, menggunakan dan menskalakan ejen. Perkhidmatan ini menyokong ejen gesaan, ejen gesaan berasaskan suara dan ejen dihoskan, dengan model dan alat yang disokong daripada Microsoft Foundry.

Foundry menyediakan identiti, penskalaan dan kebolehcerapan. Pilihan jenis ejen anda menentukan sama ada Foundry mengurus orkestrasi atau menjalankan kod ejen anda sendiri.

Buku nota Python utama menjalankan ejen dalam kernel anda dan menghantar permintaan kepada Responses API projek. Untuk menjalankan ejen dalam Foundry, cipta ejen gesaan terurus atau gunakan kod rangka kerja anda sebagai ejen dihoskan.

### Cipta ejen gesaan terurus

Tidak seperti `provider.as_agent()`, `project.agents.create_version()` menyimpan takrifan berversi dalam projek anda. Contoh ini menggunakan konfigurasi daripada [Persediaan Kursus](../00-course-setup/README.md). Contoh ini mengajukan dua soalan kepada pembantu menu dalam perbualan yang sama, kemudian mengalih keluar perbualan dan versi yang diciptanya.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Cipta ejen gesaan dengan rangka kerja Microsoft Copilot (pratonton)

Rangka kerja ini ialah masa jalan pilihan untuk **ejen gesaan baharu**, bukannya jenis ejen yang lain. Jalankan [sampel penciptaan dan panggilan rangka kerja](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) dari akar repositori selepas melengkapkan [Persediaan Kursus](../00-course-setup/README.md). Sampel ini menggunakan titik akhir projek dan penggunaan model dalam `.env`, mencipta ejen gesaan dengan nama unik, memanggilnya melalui klien Responses yang khusus kepada ejen, kemudian memadamkan perbualan dan ejen.

Sampel ini meminta rangka kerja mencipta dan membaca jadual perjalanan rekaan dalam ruang kerja terpencilnya. Alat ruang kerja terbina dalam diaktifkan secara lalai, tetapi ketersediaan model dan alat bergantung pada rantau projek dan dasar perkhidmatan. Projek memerlukan peranan **Foundry User**, dan model tersebut mestilah menyokong penaakulan serta panggilan alat di rantau yang menyokong rangka kerja ini. Ciri pratonton boleh berubah, dan Microsoft tidak mengesyorkan pratonton rangka kerja Foundry untuk pengeluaran. Rangka kerja ini memerlukan perbualan yang dinyatakan secara jelas dan titik akhir khusus kepada ejen; jangan gantikannya dengan titik akhir Responses peringkat projek atau `previous_response_id`.

### Gunakan ejen dihoskan

Ejen dihoskan menjalankan kod rangka kerja anda dalam Foundry. Tidak seperti contoh ejen gesaan di atas, laluan ini membungkus dan menggunakan kod aplikasi serta memerlukan peranan **Foundry Project Manager**, projek/model yang serasi dan prasyarat ejen dihoskan seperti Application Insights. Ikuti [panduan mula pantas ejen dihoskan](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) dan [sampel Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) untuk aliran kerja penciptaan, penggunaan, panggilan dan pembersihan hujung ke hujung yang terkini.

[Hos LangGraph Responses Pelajaran 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) yang sedia ada menunjukkan cara kod rangka kerja boleh menyediakan protokol Responses secara setempat; dengan sendirinya, kod ini bukanlah penggunaan Foundry. Lihat [Pelajaran 16](../16-deploying-scalable-agents/README.md) untuk corak penggunaan pengeluaran.

### Konsep teras

- **Versi ejen**: model, arahan dan alat yang disimpan dalam Foundry. Merujuk ejen menggunakan nama membolehkan perkhidmatan menggunakan takrifan tersebut pada setiap giliran.
- **Perbualan**: sejarah di pihak perkhidmatan yang dikongsi oleh kedua-dua panggilan. Menggunakan semula ID-nya membolehkan pembantu menu memahami perkara yang dirujuk oleh “ia”.
- **Respons**: hasil bagi satu giliran, yang boleh merangkumi teks dan panggilan alat. Baca `output_text` untuk mendapatkan jawapan teks.

Lihat [panduan mula pantas ejen gesaan Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) untuk kitar hayat perkhidmatan dan contoh dalam bahasa lain.

**Kes Penggunaan**: Microsoft Foundry Agent Service direka untuk aplikasi perusahaan yang memerlukan penggunaan ejen AI yang selamat, boleh diskala dan fleksibel.

## Apakah perbezaan antara pendekatan ini?
 
Memang kelihatan seperti terdapat pertindihan, tetapi terdapat beberapa perbezaan utama dari segi reka bentuk, keupayaan dan kes penggunaan sasarannya:
 
- **Microsoft Agent Framework (MAF)**: SDK sedia untuk pengeluaran bagi membina ejen AI. SDK ini menyediakan API yang ringkas untuk mencipta ejen dengan panggilan alat, pengurusan perbualan dan penyepaduan identiti Azure.
- **Microsoft Foundry Agent Service**: Platform dan perkhidmatan penggunaan ejen dalam Microsoft Foundry. Perkhidmatan ini menawarkan kesambungan terbina dalam kepada perkhidmatan seperti Azure OpenAI, Azure AI Search, Bing Search dan pelaksanaan kod.
 
Masih tidak pasti yang mana satu hendak dipilih?

### Kes Penggunaan
 
Mari kita lihat sama ada kami boleh membantu anda dengan meneliti beberapa kes penggunaan lazim:
 
> S: Saya sedang membina aplikasi ejen AI untuk pengeluaran dan mahu bermula dengan pantas
>

>J: Microsoft Agent Framework ialah pilihan yang bagus. Rangka kerja ini menyediakan API gaya Python yang ringkas melalui `FoundryChatClient`, yang membolehkan anda mentakrifkan ejen dengan alat dan arahan hanya dengan beberapa baris kod.

>S: Saya memerlukan penggunaan gred perusahaan dengan penyepaduan Azure seperti Search dan pelaksanaan kod
>
> J: Microsoft Foundry Agent Service paling sesuai. Ia ialah perkhidmatan platform yang menyediakan keupayaan terbina dalam untuk berbilang model, Azure AI Search, Bing Search dan Azure Functions. Ia memudahkan anda membina ejen dalam Foundry Portal dan menggunakan ejen tersebut secara berskala.
 
> S: Saya masih keliru, berikan saya satu pilihan sahaja
>
> J: Mulakan dengan Microsoft Agent Framework untuk membina ejen anda, kemudian gunakan Microsoft Foundry Agent Service apabila anda perlu menggunakan dan menskalakannya dalam persekitaran pengeluaran. Pendekatan ini membolehkan anda mengulangi logik ejen anda dengan pantas sambil mempunyai laluan yang jelas untuk penggunaan perusahaan.
 
Mari kita ringkaskan perbezaan utama dalam jadual:

| Rangka kerja | Fokus | Konsep teras | Kes penggunaan |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK ejen yang dipermudah dengan panggilan alat | Ejen, Alat, Azure Identity | Membina ejen AI, penggunaan alat, aliran kerja berbilang langkah |
| Microsoft Foundry Agent Service | Model fleksibel, keselamatan perusahaan, penjanaan kod, panggilan alat | Modulariti, Kerjasama, Pengorkestrasian Proses | Penggunaan ejen AI yang selamat, boleh diskalakan dan fleksibel |

## Jenis ejen Microsoft secara ringkas

Microsoft mengelaskan ejen mengikut platform, jadi perkataan yang sama boleh merujuk kepada pilihan yang berbeza. Mulakan dengan satu soalan: **siapa yang mengurus pengorkestrasian dan masa jalan — Microsoft atau anda?** Pengorkestrasian bermaksud menentukan tindakan seterusnya: memanggil model, menggunakan alat atau mewakilkan kerja. Masa jalan ialah persekitaran yang melaksanakan langkah-langkah tersebut.

Asingkan soalan itu daripada jenis ejen berasaskan tingkah laku dalam Lesson 01. Pembantu perjalanan berasaskan matlamat mungkin menggunakan beberapa platform Microsoft yang berbeza. Di sini, anda memilih cara membina dan menjalankannya, bukannya mengubah matlamatnya. Mula-mula tentukan sejauh mana pelaksanaan ejen perlu anda urus sendiri, kemudian bandingkan pilihan platform.

### Microsoft 365 Copilot

Jika pengguna anda bekerja dalam Microsoft 365 Copilot, pilih sama ada untuk melanjutkan enjin Copilot sendiri atau menyambungkan ejen dengan enjin sendiri. Kedua-dua pendekatan boleh meletakkan ejen di tempat orang bekerja; perbezaan pentingnya ialah siapa yang mengawal model dan pengorkestrasian ejen.

| Jenis | Apakah jenisnya | Siapa yang menjalankannya | Bina dengan |
| --- | --- | --- | --- |
| Ejen deklaratif | Menambahkan arahan, pengetahuan dan tindakan anda pada pengorkestra dan model Copilot. Mewarisi keperluan keselamatan, pematuhan dan Responsible AI Microsoft 365. | Microsoft menjalankan enjin dalam Microsoft 365. Tiada pengehosan ejen tambahan. | Agent Builder atau Copilot Studio; Work IQ Dev Tools ialah cadangan semasa untuk senario pro-kod yang disokong. |
| Ejen enjin tersuai | Membolehkan anda memilih model, pengorkestrasian, pengetahuan dan kemahiran untuk senario yang kompleks, autonomi atau antara ejen. | Enjin pilihan anda berjalan di luar pengorkestrasian terbina dalam Copilot. Penyelesaian tersuai memerlukan pengehosan di luar Microsoft 365; Copilot Studio menyediakan pilihan terurus. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Jangan memilih berdasarkan aplikasi tempat ejen muncul sahaja. Pengalaman Teams atau Outlook tidak semestinya bermaksud ejen deklaratif. Jika anda memerlukan model dan pengorkestrasian sendiri di sebalik pengalaman itu, pertimbangkan ejen enjin tersuai. Dengan enjin tersuai, anda juga bertanggungjawab untuk memastikan penyelesaian anda memenuhi keperluan keselamatan, pematuhan dan Responsible AI.

### Microsoft Foundry Agent Service

Dalam Azure, Foundry Agent Service menawarkan pilihan serupa antara konfigurasi dengan kod. Pilih ejen gesaan apabila arahan, model dan alat memenuhi keperluan anda. Pilih ejen terhos apabila aplikasi anda perlu menyediakan rangka kerja dan pengorkestrasian.

| Jenis | Apakah jenisnya | Siapa yang menjalankannya | Pilih jenis ini apabila |
| --- | --- | --- | --- |
| Ejen gesaan | Konfigurasi model, arahan dan alat yang berversi, digunakan melalui Responses API. | Foundry menjalankan pengorkestrasian dan masa jalan. | Anda mahukan laluan terpantas tanpa menggunakan kod pengorkestrasian. |
| Ejen gesaan dengan Microsoft Copilot harness (pratonton) | Jenis ejen gesaan yang sama, dengan masa jalan harness terurus pilihan. | Foundry menjalankan harness dan ruang kerja terasingnya. | Anda memerlukan kerja berbilang langkah yang disokong dengan fail, alat atau kemahiran dan menerima batasan pratonton. |
| Ejen gesaan berasaskan suara | Ejen suara masa nyata yang disambungkan melalui Voice Live. | Foundry mengurus pengorkestrasian suara. | Anda memerlukan interaksi lisan tanpa mengehoskan pengorkestrasian suara. |
| Ejen terhos | Kod dan rangka kerja anda, seperti Microsoft Agent Framework atau LangGraph, yang dijalankan dalam kontena. | Anda mengurus logik ejen; Foundry menyediakan titik akhir, identiti, penskalaan dan kebolehcerapan. | Anda memerlukan rangka kerja, keadaan, perisian tengah atau pengorkestrasian berbilang ejen sendiri. Ini ialah laluan penggunaan untuk kod Agent Framework dalam kursus ini. |

Memanggil Foundry tidak memerlukan ejen yang disimpan. Panggil Responses API secara langsung jika aplikasi anda menyediakan model, arahan dan alat pada setiap permintaan. Bezakan pilihan ini daripada ejen gesaan yang disimpan: definisi ejen berada dalam aplikasi anda dan bukannya dalam sumber ejen Foundry yang berversi.

> [!NOTE]
> Aliran kerja deklaratif Foundry (pratonton) ditamatkan pada 1 Disember 2026. Sebaliknya, gunakan pengorkestrasian berasaskan kod dengan Microsoft Agent Framework. Penamatan ini tidak menjejaskan pengorkestrasian berasaskan kod dalam ejen terhos. Lihat [panduan migrasi aliran kerja](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — masa jalan, bukan jenis ejen baharu

Harness ialah enjin di sekeliling model yang menjalankan gelung ejen. **Microsoft Copilot harness (pratonton)** menentukan langkah seterusnya semasa masa jalan, memanggil alat, menggunakan kemahiran, bekerja dengan fail dalam kotak pasir dan mewakilkan tugas kepada subejen. Microsoft menjalankan gelung dan kotak pasir itu; anda membekalkan pengetahuan, kemahiran dan alat.

**Dalam Foundry (pratonton awam)**, yang diumumkan pada 28 Oktober 2026, harness ialah masa jalan pilihan untuk ejen gesaan. Sumber anda kekal sebagai ejen gesaan dan anda masih menggunakannya melalui Responses API. Memilih masa jalan ini tidak menukarkan ejen anda menjadi ejen terhos.

Ia menambahkan alat sistem fail, shell, pengambilan web dan subejen terbina dalam, bersama alat MCP yang disokong dan kemahiran boleh guna semula yang dibungkus sebagai folder dengan `SKILL.md`. Setiap perbualan mendapat ruang kerja berkotak pasir yang berasingan. Hubungkan idea ini dengan [kejuruteraan konteks dalam Lesson 12](../12-context-engineering/README.md): kemahiran memberikan ejen prosedur boleh guna semula dan konteks sokongan untuk kerjanya.

**Dalam Copilot Studio (pratonton)**, harness ialah alternatif kepada harness standard. Huraikan ejen dalam bahasa semula jadi dan bukannya mengarang topik perbualan yang jelas. Kemahiran menggantikan alat gesaan, hook menggantikan topik dan penterjemah kod tersedia terbina dalam. Memori (pratonton) menambahkan konteks daripada interaksi terdahulu; semak [Lesson 13](../13-agent-memory/README.md) untuk konsep memori yang mendasarinya. Pembinaan, pengujian, penilaian dan penggunaan ejen ini boleh menggunakan Copilot Credits melalui pengebilan berasaskan penggunaan.

Semak batasan pratonton sebelum memilihnya. Dalam Foundry, pilih harness hanya semasa mencipta ejen; anda tidak boleh menukar ejen sedia ada, dan penggunaan model anda sendiri tidak disokong. Dalam Copilot Studio, anda juga membuat pilihan semasa penciptaan, tetapi dokumentasi semasa menyokong penciptaan ejen berkuasa harness daripada ejen dengan harness standard; pemindahan kembali tidak disokong. Jangan anggap kedua-dua platform mempunyai pilihan migrasi yang serupa. Microsoft tidak mengesyorkan pratonton harness Foundry untuk beban kerja pengeluaran.

### Yang manakah patut saya pilih?

> S: Ejen saya berada dalam Teams atau Outlook, dan saya mahu Microsoft menjalankan semuanya.
>
> J: Pilih ejen deklaratif yang menggunakan enjin Microsoft 365 Copilot.

> S: Saya mahukan ejen terkawal yang paling pantas dalam Azure.
>
> J: Mulakan dengan ejen gesaan Foundry.

> S: Ejen gesaan saya memerlukan kerja berbilang langkah dengan fail, alat dan kemahiran, dan pratonton boleh diterima.
>
> J: Pertimbangkan ejen gesaan dengan Microsoft Copilot harness (pratonton).

> S: Saya memerlukan rangka kerja, keadaan, perisian tengah atau pengorkestrasian berbilang ejen sendiri.
>
> J: Pilih ejen terhos Foundry.

> S: Saya memerlukan model dan pengorkestrasian sendiri, tetapi pengguna berinteraksi dengan ejen dalam Microsoft 365 Copilot.
>
> J: Pilih ejen enjin tersuai.

Petua ringkas: **Mahu Microsoft menjalankan otak ejen? Pilih ejen deklaratif atau ejen gesaan. Perlu mengurus otak ejen sendiri? Pilih ejen enjin tersuai atau ejen terhos.** Di sini, "otak" bermaksud pengorkestrasian, bukan sekadar pemilihan model.

### Ujian pengetahuan

**1. Adakah Microsoft Copilot harness jenis ejen baharu?**

<details>
<summary>Jawapan</summary>

Tidak. Ia ialah pilihan masa jalan; ejen gesaan Foundry kekal sebagai ejen gesaan.
</details>

**2. Jenis ejen Foundry yang manakah menggunakan kod Microsoft Agent Framework?**

<details>
<summary>Jawapan</summary>

Ejen terhos.
</details>

**3. Jenis ejen Microsoft 365 yang manakah menggunakan pengorkestra Copilot sendiri?**

<details>
<summary>Jawapan</summary>

Ejen deklaratif.
</details>

## Bolehkah saya mengintegrasikan alat ekosistem Azure sedia ada secara langsung, atau adakah saya memerlukan penyelesaian kendiri?

Jawapannya ya, anda boleh mengintegrasikan alat ekosistem Azure sedia ada secara langsung terutamanya dengan Microsoft Foundry Agent Service, kerana perkhidmatan ini dibina untuk berfungsi dengan lancar bersama perkhidmatan Azure yang lain. Contohnya, anda boleh mengintegrasikan Bing, Azure AI Search dan Azure Functions. Perkhidmatan ini juga mempunyai integrasi mendalam dengan Microsoft Foundry.

Microsoft Agent Framework juga berintegrasi dengan perkhidmatan Azure melalui `FoundryChatClient` dan identiti Azure, yang membolehkan anda memanggil perkhidmatan Azure secara langsung daripada alat ejen anda.

## Contoh Kod

Untuk buku nota Foundry, lengkapkan [persediaan kursus dan semakan log masuk](../00-course-setup/README.md#verify-your-setup). Buku nota Azure OpenAI yang berasingan memanggil model secara langsung; pelaksanaan yang berjaya di situ tidak menyemak akses kepada projek Foundry anda.

- Latihan portal: [Cipta ejen dalam Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Cipta dan panggil ejen gesaan Foundry dengan Copilot harness (pratonton)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Gunakan ejen Agent Framework terhos](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Ada Lagi Soalan tentang Rangka Kerja Ejen AI?

Sertai [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk berkenalan dengan pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Rujukan

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Gambaran keseluruhan Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Bandingkan ejen deklaratif Microsoft 365 Copilot dengan ejen enjin tersuai</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Gambaran keseluruhan Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Ejen gesaan dalam Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Gunakan ejen terhos</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Contoh ejen terhos Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Gunakan Microsoft Copilot harness dengan ejen gesaan (pratonton)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Pengumuman Microsoft Copilot harness dalam Foundry (28 Oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness dalam Copilot Studio (pratonton)</a>

## Pelajaran Sebelumnya

[Pengenalan kepada Ejen AI dan Kes Penggunaan Ejen](../01-intro-to-ai-agents/README.md)

## Pelajaran Seterusnya

[Memahami Corak Reka Bentuk Agentik](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->