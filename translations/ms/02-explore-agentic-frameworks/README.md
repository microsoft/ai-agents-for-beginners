[![Meneroka Rangka Kerja Ejen AI](../../../translated_images/ms/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# Terokai Rangka Kerja Ejen AI

Rangka kerja ejen AI ialah platform perisian yang direka untuk memudahkan penciptaan, penggunaan dan pengurusan ejen AI. Rangka kerja ini menyediakan komponen, abstraksi dan alat sedia ada yang memudahkan pembangunan sistem AI yang kompleks.

Rangka kerja ini membantu pembangun menumpukan perhatian pada aspek unik aplikasi mereka dengan menyediakan pendekatan piawai untuk menangani cabaran lazim dalam pembangunan ejen AI. Rangka kerja ini meningkatkan kebolehskalaan, kebolehcapaian dan kecekapan dalam membina sistem AI.

## Pengenalan 

Pelajaran ini akan merangkumi:

- Apakah Rangka Kerja Ejen AI dan apakah yang membolehkan pembangun lakukan dengannya?
- Bagaimanakah pasukan boleh menggunakannya untuk membuat prototaip, mengulang dan meningkatkan keupayaan ejen mereka dengan pantas?
- Apakah perbezaan antara rangka kerja dan alat yang dicipta oleh Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> dan <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Bolehkah saya menyepadukan alat ekosistem Azure sedia ada secara langsung, atau adakah saya memerlukan penyelesaian kendiri?
- Apakah Microsoft Foundry Agent Service dan bagaimanakah perkhidmatan ini membantu saya?
- Jenis ejen Microsoft manakah yang sesuai dengan keperluan anda, dan bagaimanakah Microsoft Copilot harness (pratonton) mengubah masa jalan?

## Matlamat pembelajaran

Matlamat pelajaran ini adalah untuk membantu anda memahami:

- Peranan Rangka Kerja Ejen AI dalam pembangunan AI.
- Cara memanfaatkan Rangka Kerja Ejen AI untuk membina ejen pintar.
- Keupayaan utama yang disediakan oleh Rangka Kerja Ejen AI.
- Perbezaan antara Microsoft Agent Framework dengan Microsoft Foundry Agent Service.
- Cara memilih jenis ejen Microsoft berdasarkan pihak yang memiliki orkestrasi dan masa jalan, serta membezakan jenis ejen daripada Microsoft Copilot harness (pratonton).

## Apakah Rangka Kerja Ejen AI dan apakah yang membolehkan pembangun lakukan dengannya?

Rangka Kerja AI tradisional boleh membantu anda menyepadukan AI ke dalam aplikasi dan menambah baik aplikasi tersebut dengan cara berikut:

- **Pemperibadian**: AI boleh menganalisis tingkah laku dan pilihan pengguna untuk memberikan pengesyoran, kandungan dan pengalaman yang diperibadikan.
Contoh: Perkhidmatan penstriman seperti Netflix menggunakan AI untuk mencadangkan filem dan rancangan berdasarkan sejarah tontonan, sekali gus meningkatkan penglibatan dan kepuasan pengguna.
- **Automasi dan Kecekapan**: AI boleh mengautomasikan tugasan berulang, memperkemas aliran kerja dan meningkatkan kecekapan operasi.
Contoh: Aplikasi khidmat pelanggan menggunakan chatbot berkuasa AI untuk mengendalikan pertanyaan lazim, mengurangkan masa respons dan membolehkan ejen manusia menumpukan perhatian pada isu yang lebih kompleks.
- **Pengalaman Pengguna yang Dipertingkat**: AI boleh meningkatkan keseluruhan pengalaman pengguna dengan menyediakan ciri pintar seperti pengecaman suara, pemprosesan bahasa semula jadi dan teks ramalan.
Contoh: Pembantu maya seperti Siri dan Google Assistant menggunakan AI untuk memahami dan memberikan respons kepada arahan suara, sekali gus memudahkan pengguna berinteraksi dengan peranti mereka.

### Semua itu kedengaran hebat, bukan? Jadi, mengapakah kita memerlukan Rangka Kerja Ejen AI?

Rangka Kerja Ejen AI menawarkan lebih daripada sekadar rangka kerja AI. Rangka kerja ini direka untuk membolehkan penciptaan ejen pintar yang boleh berinteraksi dengan pengguna, ejen lain dan persekitaran untuk mencapai matlamat tertentu. Ejen ini boleh bertindak secara autonomi, membuat keputusan dan menyesuaikan diri dengan keadaan yang berubah. Mari kita lihat beberapa keupayaan utama yang disediakan oleh Rangka Kerja Ejen AI:

- **Kerjasama dan Penyelarasan Ejen**: Membolehkan penciptaan berbilang ejen AI yang boleh bekerjasama, berkomunikasi dan menyelaraskan tindakan untuk menyelesaikan tugasan kompleks.
- **Automasi dan Pengurusan Tugasan**: Menyediakan mekanisme untuk mengautomasikan aliran kerja berbilang langkah, menyerahkan tugasan dan mengurus tugasan secara dinamik antara ejen.
- **Pemahaman dan Penyesuaian Kontekstual**: Melengkapkan ejen dengan keupayaan memahami konteks, menyesuaikan diri dengan persekitaran yang berubah dan membuat keputusan berdasarkan maklumat masa nyata.

Ringkasnya, ejen membolehkan anda melakukan lebih banyak perkara, membawa automasi ke tahap seterusnya dan mencipta sistem yang lebih pintar serta boleh menyesuaikan diri dan belajar daripada persekitarannya.

## Bagaimanakah cara membuat prototaip, mengulang dan meningkatkan keupayaan ejen dengan pantas?

Bidang ini berkembang pesat, tetapi terdapat beberapa perkara yang lazim dalam kebanyakan Rangka Kerja Ejen AI yang boleh membantu anda membuat prototaip dan mengulang dengan pantas, iaitu komponen modular, alat kolaboratif dan pembelajaran masa nyata. Mari kita teliti perkara ini:

- **Gunakan Komponen Modular**: SDK AI menawarkan komponen sedia ada seperti penyambung AI dan Memori, panggilan fungsi menggunakan bahasa semula jadi atau pemalam kod, templat gesaan dan banyak lagi.
- **Manfaatkan Alat Kolaboratif**: Reka ejen dengan peranan dan tugasan khusus, sekali gus membolehkan mereka menguji dan memperhalus aliran kerja kolaboratif.
- **Belajar dalam Masa Nyata**: Laksanakan gelung maklum balas supaya ejen belajar daripada interaksi dan melaraskan tingkah laku mereka secara dinamik.

### Gunakan Komponen Modular

SDK seperti Microsoft Agent Framework menawarkan komponen sedia ada seperti penyambung AI, takrifan alat dan pengurusan ejen.

**Cara pasukan boleh menggunakannya**: Pasukan boleh menggabungkan komponen ini dengan pantas untuk mencipta prototaip berfungsi tanpa perlu bermula dari awal, sekali gus membolehkan percubaan dan pengulangan dilakukan dengan pantas.

**Cara ia berfungsi dalam amalan**: Anda boleh menggunakan penghurai sedia ada untuk mengekstrak maklumat daripada input pengguna, modul memori untuk menyimpan dan mendapatkan semula data, serta penjana gesaan untuk berinteraksi dengan pengguna—tanpa perlu membina komponen ini dari awal.

**Kod contoh**. Mari kita lihat contoh cara menggunakan Microsoft Agent Framework dengan `FoundryChatClient` untuk membolehkan model memberikan respons kepada input pengguna dengan panggilan alat:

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

Daripada contoh ini, anda dapat melihat cara memanfaatkan penghurai sedia ada untuk mengekstrak maklumat penting daripada input pengguna, seperti tempat asal, destinasi dan tarikh permintaan tempahan penerbangan. Pendekatan modular ini membolehkan anda menumpukan perhatian pada logik peringkat tinggi.

### Manfaatkan Alat Kolaboratif

Rangka kerja seperti Microsoft Agent Framework memudahkan penciptaan berbilang ejen yang boleh bekerjasama.

**Cara pasukan boleh menggunakannya**: Pasukan boleh mereka ejen dengan peranan dan tugasan khusus, sekali gus membolehkan mereka menguji dan memperhalus aliran kerja kolaboratif serta meningkatkan kecekapan keseluruhan sistem.

**Cara ia berfungsi dalam amalan**: Anda boleh mencipta sekumpulan ejen yang setiap satunya mempunyai fungsi khusus, seperti mendapatkan semula data, menganalisis atau membuat keputusan. Ejen ini boleh berkomunikasi dan berkongsi maklumat untuk mencapai matlamat bersama, seperti menjawab pertanyaan pengguna atau menyelesaikan tugasan.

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

Dalam kod sebelumnya, anda dapat melihat cara mencipta tugasan yang melibatkan berbilang ejen yang bekerjasama untuk menganalisis data. Setiap ejen melaksanakan fungsi tertentu, manakala tugasan diselesaikan dengan menyelaraskan ejen untuk mencapai hasil yang dikehendaki. Dengan mencipta ejen khusus yang mempunyai peranan tertentu, anda boleh meningkatkan kecekapan dan prestasi tugasan.

### Belajar dalam Masa Nyata

Rangka kerja lanjutan menyediakan keupayaan untuk memahami konteks dan menyesuaikan diri dalam masa nyata.

**Cara pasukan boleh menggunakannya**: Pasukan boleh melaksanakan gelung maklum balas supaya ejen belajar daripada interaksi dan melaraskan tingkah laku mereka secara dinamik, sekali gus membolehkan keupayaan terus dipertingkat dan diperhalus.

**Cara ia berfungsi dalam amalan**: Ejen boleh menganalisis maklum balas pengguna, data persekitaran dan hasil tugasan untuk mengemas kini pangkalan pengetahuan, melaraskan algoritma pembuatan keputusan dan meningkatkan prestasi dari semasa ke semasa. Proses pembelajaran berulang ini membolehkan ejen menyesuaikan diri dengan keadaan dan pilihan pengguna yang berubah, sekali gus meningkatkan keberkesanan keseluruhan sistem.

## Apakah perbezaan antara Microsoft Agent Framework dengan Microsoft Foundry Agent Service?

Terdapat banyak cara untuk membandingkan pendekatan ini, tetapi mari kita lihat beberapa perbezaan utama dari segi reka bentuk, keupayaan dan kes penggunaan sasaran:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework menyediakan SDK untuk membina ejen dan aliran kerja berbilang ejen. `FoundryChatClient` menyambungkan aplikasi anda kepada penggunaan model dalam projek Foundry; ia tidak mencipta atau menerbitkan ejen yang diuruskan Foundry. Kod dan alat berjalan dalam proses pemanggil, manakala identiti Azure menyediakan akses tanpa kunci.

**Kes Penggunaan**: Membina ejen AI sedia produksi dengan penggunaan alat, aliran kerja berbilang langkah dan senario penyepaduan perusahaan.

Berikut ialah beberapa konsep teras penting dalam Microsoft Agent Framework:

- **Ejen**. `FoundryChatClient` ialah klien model. Memanggil `provider.as_agent()` akan mencipta ejen Agent Framework dalam aplikasi anda, yang dikonfigurasikan dengan nama, arahan dan alat. Ejen ini boleh:
  - **Memproses mesej pengguna** dan menjana respons menggunakan penggunaan model dalam projek Foundry anda.
  - **Memanggil alat** secara automatik berdasarkan konteks perbualan.
  - **Meneruskan perbualan** apabila aplikasi anda menggunakan semula thread yang sama.

  Berikut ialah cebisan kod yang menunjukkan cara mencipta ejen:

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

- **Penyelarasan Berbilang Ejen**. Anda boleh mencipta berbilang ejen dengan pengkhususan berbeza dan menyelaraskan tugas mereka:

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

Microsoft Foundry Agent Service (dahulunya Azure AI Agent Service) ialah platform terurus untuk membina, menggunakan dan menskalakan ejen. Platform ini menyokong ejen gesaan, ejen gesaan berasaskan suara dan ejen dihoskan, dengan model dan alat yang disokong daripada Microsoft Foundry.

Foundry menyediakan identiti, penskalaan dan kebolehcerapan. Pilihan jenis ejen anda menentukan sama ada Foundry menguruskan orkestrasi atau menjalankan kod ejen anda sendiri.

Notebook Python utama menjalankan ejen dalam kernel anda dan menghantar permintaan kepada Responses API projek. Untuk menjalankan ejen dalam Foundry, cipta ejen gesaan terurus atau gunakan kod rangka kerja anda sebagai ejen dihoskan.

### Cipta ejen gesaan terurus

Tidak seperti `provider.as_agent()`, `project.agents.create_version()` menyimpan takrifan berversi dalam projek anda. Contoh ini menggunakan konfigurasi daripada [Persediaan Kursus](../00-course-setup/README.md). Contoh ini mengajukan dua soalan kepada pembantu menu dalam perbualan yang sama, kemudian memadamkan perbualan dan versi yang diciptanya.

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

### Cipta ejen gesaan dengan Microsoft Copilot harness (pratonton)

Harness ini ialah masa jalan pilihan untuk **ejen gesaan baharu**, dan bukannya jenis ejen yang lain. Jalankan [contoh penciptaan dan penggunaan harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) dari akar repositori selepas melengkapkan [Persediaan Kursus](../00-course-setup/README.md). Contoh ini menggunakan titik akhir projek dan penggunaan model dalam `.env`, mencipta ejen gesaan dengan nama unik, memanggilnya melalui klien Responses khusus ejen, kemudian memadamkan perbualan dan ejen tersebut.

Contoh ini meminta harness mencipta dan membaca jadual perjalanan rekaan dalam ruang kerja terpencilnya. Alat ruang kerja terbina dalam didayakan secara lalai, tetapi ketersediaan model dan alat bergantung pada rantau projek dan dasar perkhidmatan. Projek memerlukan **Pengguna Foundry**, dan model tersebut mesti menyokong penaakulan serta panggilan alat di rantau yang menyokong harness. Ciri pratonton boleh berubah dan Microsoft tidak mengesyorkan pratonton Foundry harness untuk penggunaan produksi. Harness memerlukan perbualan yang dinyatakan secara eksplisit dan titik akhir khusus ejen; jangan gantikannya dengan titik akhir Responses peringkat projek atau `previous_response_id`.

### Gunakan ejen dihoskan

Ejen dihoskan menjalankan kod rangka kerja anda dalam Foundry. Tidak seperti contoh ejen gesaan di atas, laluan ini membungkus dan menggunakan kod aplikasi serta memerlukan peranan **Pengurus Projek Foundry** projek yang serasi/model dan prasyarat ejen dihoskan seperti Application Insights. Ikuti [panduan mula pantas ejen dihoskan](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) dan [contoh Responses Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) untuk aliran kerja hujung ke hujung terkini yang merangkumi penciptaan, penggunaan, pemanggilan dan pembersihan.

Sedia ada [hos Responses LangGraph Pelajaran 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) menunjukkan cara kod rangka kerja boleh menyediakan protokol Responses secara setempat; dengan sendirinya, ia bukan penggunaan Foundry. Lihat [Pelajaran 16](../16-deploying-scalable-agents/README.md) untuk corak penggunaan produksi.

### Konsep teras

- **Versi ejen**: model, arahan dan alat yang disimpan dalam Foundry. Merujuk ejen menggunakan namanya membolehkan perkhidmatan menggunakan takrifan tersebut pada setiap giliran.
- **Perbualan**: sejarah pada pihak perkhidmatan yang dikongsi oleh kedua-dua panggilan. Menggunakan semula ID-nya membolehkan pembantu menu memahami perkara yang dirujuk oleh “ia”.
- **Respons**: hasil bagi satu giliran, yang boleh merangkumi teks dan panggilan alat. Baca `output_text` untuk mendapatkan jawapan teks.

Lihat [panduan mula pantas ejen gesaan Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) untuk kitar hayat perkhidmatan dan contoh dalam bahasa lain.

**Kes Penggunaan**: Microsoft Foundry Agent Service direka untuk aplikasi perusahaan yang memerlukan penggunaan ejen AI yang selamat, boleh diskalakan dan fleksibel.

## Apakah perbezaan antara pendekatan ini?
 
Memang nampaknya terdapat pertindihan, tetapi terdapat beberapa perbezaan utama dari segi reka bentuk, keupayaan dan kes penggunaan sasaran:
 
- **Microsoft Agent Framework (MAF)**: Merupakan SDK sedia produksi untuk membina ejen AI. SDK ini menyediakan API ringkas untuk mencipta ejen dengan panggilan alat, pengurusan perbualan dan penyepaduan identiti Azure.
- **Microsoft Foundry Agent Service**: Merupakan platform dan perkhidmatan penggunaan ejen dalam Microsoft Foundry. Perkhidmatan ini menawarkan sambungan terbina dalam kepada perkhidmatan seperti Azure OpenAI, Azure AI Search, Bing Search dan pelaksanaan kod.
 
Masih tidak pasti yang mana satu hendak dipilih?

### Kes Penggunaan
 
Mari kita lihat sama ada kami boleh membantu dengan meneliti beberapa kes penggunaan lazim:
 
> S: Saya sedang membina aplikasi ejen AI produksi dan mahu bermula dengan pantas
>

>J: Microsoft Agent Framework ialah pilihan yang bagus. Rangka kerja ini menyediakan API Python yang ringkas melalui `FoundryChatClient` yang membolehkan anda mentakrifkan ejen dengan alat dan arahan hanya dalam beberapa baris kod.

>S: Saya memerlukan penggunaan bertaraf perusahaan dengan penyepaduan Azure seperti Search dan pelaksanaan kod
>
> A: Microsoft Foundry Agent Service paling sesuai. Ini ialah perkhidmatan platform yang menyediakan keupayaan terbina dalam untuk berbilang model, Azure AI Search, Bing Search dan Azure Functions. Perkhidmatan ini memudahkan anda membina ejen dalam Foundry Portal dan menggunakannya secara berskala.
 
> S: Saya masih keliru, berikan saya satu pilihan sahaja
>
> J: Mulakan dengan Microsoft Agent Framework untuk membina ejen anda, kemudian gunakan Microsoft Foundry Agent Service apabila anda perlu menggunakan dan menskalakannya dalam persekitaran produksi. Pendekatan ini membolehkan anda mengulang kaji logik ejen dengan pantas sambil mempunyai laluan yang jelas untuk penggunaan di perusahaan.
 
Mari kita ringkaskan perbezaan utama dalam jadual:

| Rangka kerja | Fokus | Konsep Teras | Kes Penggunaan |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK ejen dipermudah dengan panggilan alat | Ejen, Alat, Azure Identity | Membina ejen AI, penggunaan alat, aliran kerja berbilang langkah |
| Microsoft Foundry Agent Service | Model fleksibel, keselamatan perusahaan, penjanaan kod, panggilan alat | Kemodularan, Kerjasama, Orkestrasi Proses | Penggunaan ejen AI yang selamat, boleh diskala dan fleksibel |

## Jenis ejen Microsoft sepintas lalu

Microsoft mengelaskan ejen berdasarkan platform, jadi perkataan yang sama boleh merujuk kepada pilihan yang berbeza. Mulakan dengan satu soalan: **siapa yang mengurus orkestrasi dan masa jalan — Microsoft atau anda?** Orkestrasi bermaksud menentukan perkara seterusnya: memanggil model, menggunakan alat atau menyerahkan tugas. Masa jalan ialah persekitaran yang melaksanakan langkah-langkah tersebut.

Asingkan soalan itu daripada jenis ejen berasaskan tingkah laku dalam Lesson 01. Pembantu perjalanan berasaskan matlamat boleh menggunakan beberapa platform Microsoft yang berbeza. Di sini, anda memilih cara untuk membina dan menjalankannya, bukannya mengubah matlamatnya. Tentukan dahulu sejauh mana pelaksanaan ejen perlu anda urus, kemudian bandingkan pilihan platform.

### Microsoft 365 Copilot

Jika pengguna anda bekerja dalam Microsoft 365 Copilot, pilih sama ada untuk melanjutkan enjin Copilot sendiri atau menyambungkan ejen dengan enjin tersendiri. Kedua-dua pendekatan boleh menempatkan ejen di tempat orang bekerja; perbezaan pentingnya ialah pihak yang mengawal model dan orkestrasi ejen itu.

| Jenis | Maksudnya | Pihak yang menjalankannya | Bina dengan |
| --- | --- | --- | --- |
| Ejen deklaratif | Menambahkan arahan, pengetahuan dan tindakan anda pada orkestrator serta model Copilot. Mematuhi keperluan keselamatan, pematuhan dan AI Bertanggungjawab Microsoft 365. | Microsoft menjalankan enjin dalam Microsoft 365. Tiada pengehosan ejen tambahan. | Agent Builder atau Copilot Studio; Work IQ Dev Tools ialah cadangan semasa untuk senario kod profesional yang disokong. |
| Ejen enjin tersuai | Membolehkan anda memilih model, orkestrasi, pengetahuan dan kemahiran untuk senario yang kompleks, autonomi atau melibatkan interaksi antara ejen. | Enjin pilihan anda berjalan di luar orkestrasi terbina dalam Copilot. Penyelesaian tersuai perlu dihoskan di luar Microsoft 365; Copilot Studio menyediakan pilihan terurus. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Jangan memilih berdasarkan aplikasi tempat ejen dipaparkan sahaja. Pengalaman dalam Teams atau Outlook tidak semestinya bermakna ejen itu ejen deklaratif. Jika anda memerlukan model dan orkestrasi sendiri di sebalik pengalaman tersebut, pertimbangkan ejen enjin tersuai. Dengan enjin tersuai, anda juga bertanggungjawab memastikan penyelesaian anda memenuhi keperluan keselamatan, pematuhan dan AI Bertanggungjawab.

### Microsoft Foundry Agent Service

Dalam Azure, Foundry Agent Service menawarkan pilihan yang serupa antara konfigurasi dengan kod. Pilih ejen prompt apabila arahan, model dan alat menerangkan keperluan anda. Pilih ejen dihoskan apabila aplikasi anda perlu menyediakan rangka kerja dan orkestrasi.

| Jenis | Maksudnya | Pihak yang menjalankannya | Pilih apabila |
| --- | --- | --- | --- |
| Ejen prompt | Konfigurasi model, arahan dan alat yang berversi, digunakan melalui Responses API. | Foundry menjalankan orkestrasi dan masa jalan. | Anda mahukan laluan terpantas tanpa menggunakan kod orkestrasi. |
| Ejen prompt dengan harness Microsoft Copilot (pratonton) | Jenis ejen prompt yang sama, dengan masa jalan harness terurus pilihan. | Foundry menjalankan harness dan ruang kerjanya yang terasing. | Anda memerlukan kerja berbilang langkah yang disokong untuk fail, alat atau kemahiran dan menerima batasan pratonton. |
| Ejen prompt berasaskan suara | Ejen suara masa nyata yang disambungkan melalui Voice Live. | Foundry mengurus orkestrasi suara. | Anda memerlukan interaksi lisan tanpa mengehoskan orkestrasi suara. |
| Ejen dihoskan | Kod dan rangka kerja anda, seperti Microsoft Agent Framework atau LangGraph, yang berjalan dalam bekas. | Anda mengurus logik ejen; Foundry menyediakan titik akhir, identiti, penskalaan dan pemerhatian. | Anda memerlukan rangka kerja, keadaan, perisian tengah atau orkestrasi berbilang ejen sendiri. Ini ialah laluan penggunaan untuk kod Agent Framework dalam kursus ini. |

Memanggil Foundry tidak memerlukan ejen yang disimpan. Panggil Responses API secara terus jika aplikasi anda menyediakan model, arahan dan alat pada setiap permintaan. Bezakan pilihan ini daripada ejen prompt yang disimpan: definisi ejen berada dalam aplikasi anda, bukannya dalam sumber ejen Foundry yang berversi.

> [!NOTE]
> Aliran kerja deklaratif Foundry (pratonton) ditamatkan pada 1 Disember 2026. Sebaliknya, gunakan orkestrasi berasaskan kod dengan Microsoft Agent Framework. Penamatan ini tidak menjejaskan orkestrasi berasaskan kod dalam ejen dihoskan. Lihat [panduan pemindahan aliran kerja](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Harness Microsoft Copilot — masa jalan, bukan jenis ejen baharu

Harness ialah enjin di sekeliling model yang menjalankan gelung ejen. **Harness Microsoft Copilot (pratonton)** menentukan langkah seterusnya semasa masa jalan, memanggil alat, menggunakan kemahiran, bekerja dengan fail dalam kotak pasir dan menyerahkan tugas kepada subejen. Microsoft menjalankan gelung dan kotak pasir itu; anda menyediakan pengetahuan, kemahiran dan alat.

**Dalam Foundry (pratonton awam)**, yang diumumkan pada 28 Oktober 2026, harness ialah masa jalan pilihan untuk ejen prompt. Sumber anda kekal sebagai ejen prompt dan anda masih menggunakannya melalui Responses API. Memilih masa jalan ini tidak menukar ejen anda menjadi ejen dihoskan.

Ia menambahkan alat sistem fail, shell, pengambilan web dan subejen terbina dalam, selain alat MCP yang disokong serta kemahiran boleh guna semula yang dibungkus sebagai folder dengan `SKILL.md`. Setiap perbualan mendapat ruang kerja berasingan dalam kotak pasir. Hubungkan idea ini dengan [kejuruteraan konteks dalam Lesson 12](../12-context-engineering/README.md): kemahiran memberikan ejen prosedur boleh guna semula dan konteks sokongan untuk tugasnya.

**Dalam Copilot Studio (pratonton)**, harness ialah alternatif kepada harness standard. Terangkan ejen dalam bahasa semula jadi dan bukannya mengarang topik perbualan yang jelas. Kemahiran menggantikan alat prompt, cangkuk menggantikan topik dan penterjemah kod tersedia terbina dalam. Memori (pratonton) menambahkan konteks daripada interaksi terdahulu; rujuk [Lesson 13](../13-agent-memory/README.md) untuk memahami konsep memori yang mendasarinya. Membina, menguji, menilai dan menggunakan ejen ini boleh menggunakan Copilot Credits melalui pengebilan berasaskan penggunaan.

Semak batasan pratonton sebelum memilihnya. Dalam Foundry, pilih harness hanya semasa mencipta ejen; anda tidak boleh menukar ejen sedia ada dan penggunaan model anda sendiri tidak disokong. Dalam Copilot Studio, anda juga memilihnya semasa penciptaan, tetapi dokumentasi semasa menyokong penciptaan ejen berkuasa harness daripada ejen harness standard; pemindahan kembali tidak disokong. Jangan anggap kedua-dua platform mempunyai pilihan pemindahan yang sama. Microsoft tidak mengesyorkan pratonton harness Foundry untuk beban kerja produksi.

### Yang manakah patut saya pilih?

> S: Ejen saya berada dalam Teams atau Outlook dan saya mahu Microsoft menguruskan semuanya.
>
> J: Pilih ejen deklaratif yang menggunakan enjin Microsoft 365 Copilot.

> S: Saya mahukan ejen terurus terpantas dalam Azure.
>
> J: Mulakan dengan ejen prompt Foundry.

> S: Ejen prompt saya memerlukan kerja berbilang langkah dengan fail, alat dan kemahiran, dan pratonton boleh diterima.
>
> J: Pertimbangkan ejen prompt dengan harness Microsoft Copilot (pratonton).

> S: Saya memerlukan rangka kerja, keadaan, perisian tengah atau orkestrasi berbilang ejen sendiri.
>
> J: Pilih ejen dihoskan Foundry.

> S: Saya memerlukan model dan orkestrasi sendiri, tetapi pengguna berinteraksi dengan ejen melalui Microsoft 365 Copilot.
>
> J: Pilih ejen enjin tersuai.

Panduan am: **Mahu Microsoft mengurus otaknya? Pilih ejen deklaratif atau prompt. Perlu mengurus otaknya sendiri? Pilih ejen enjin tersuai atau ejen dihoskan.** Di sini, "otak" bermaksud orkestrasi, bukan sekadar pemilihan model.

### Uji pengetahuan

**1. Adakah harness Microsoft Copilot jenis ejen baharu?**

<details>
<summary>Jawapan</summary>

Tidak. Ini pilihan masa jalan; ejen prompt Foundry kekal sebagai ejen prompt.
</details>

**2. Jenis ejen Foundry manakah yang menggunakan kod Microsoft Agent Framework?**

<details>
<summary>Jawapan</summary>

Ejen dihoskan.
</details>

**3. Jenis ejen Microsoft 365 manakah yang menggunakan orkestrator Copilot sendiri?**

<details>
<summary>Jawapan</summary>

Ejen deklaratif.
</details>

## Bolehkah saya mengintegrasikan alat ekosistem Azure sedia ada secara langsung, atau adakah saya memerlukan penyelesaian kendiri?

Jawapannya ya, anda boleh mengintegrasikan alat ekosistem Azure sedia ada secara langsung, terutamanya dengan Microsoft Foundry Agent Service kerana perkhidmatan ini dibina untuk berfungsi dengan lancar bersama perkhidmatan Azure yang lain. Contohnya, anda boleh mengintegrasikan Bing, Azure AI Search dan Azure Functions. Terdapat juga integrasi mendalam dengan Microsoft Foundry.

Microsoft Agent Framework juga berintegrasi dengan perkhidmatan Azure melalui `FoundryChatClient` dan Azure identity, yang membolehkan anda memanggil perkhidmatan Azure secara langsung daripada alat ejen anda.

## Kod Contoh

Untuk buku nota Foundry, lengkapkan [persediaan kursus dan semakan log masuk](../00-course-setup/README.md#verify-your-setup). Buku nota Azure OpenAI yang berasingan memanggil model secara langsung; pelaksanaan yang berjaya di situ tidak menyemak akses kepada projek Foundry anda.

- Latihan portal: [Cipta ejen dalam Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Cipta dan gunakan ejen prompt Foundry dengan harness Copilot (pratonton)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Gunakan ejen Agent Framework yang dihoskan](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Ada Soalan Lain tentang Rangka Kerja Ejen AI?

Sertai [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan bagi soalan anda tentang Ejen AI.

## Rujukan

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Gambaran keseluruhan Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Bandingkan ejen deklaratif dan ejen enjin tersuai Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Gambaran keseluruhan Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Ejen prompt dalam Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Gunakan ejen dihoskan</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Contoh ejen dihoskan Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Gunakan harness Microsoft Copilot dengan ejen prompt (pratonton)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Pengumuman harness Microsoft Copilot dalam Foundry (28 Oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Harness Microsoft Copilot dalam Copilot Studio (pratonton)</a>

## Pelajaran Sebelumnya

[Pengenalan kepada Ejen AI dan Kes Penggunaan Ejen](../01-intro-to-ai-agents/README.md)

## Pelajaran Seterusnya

[Memahami Corak Reka Bentuk Agentik](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->