[![Meneroka Rangka Kerja Ejen AI](../../../translated_images/ms/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# Terokai Rangka Kerja Ejen AI

Rangka kerja ejen AI adalah platform perisian yang direka untuk memudahkan penciptaan, penyebaran, dan pengurusan ejen AI. Rangka kerja ini menyediakan pembangun dengan komponen yang telah dibina, abstraksi, dan alat yang mempermudahkan pembangunan sistem AI yang kompleks.

Rangka kerja ini membantu pembangun menumpukan perhatian pada aspek unik aplikasi mereka dengan menyediakan pendekatan standard untuk cabaran biasa dalam pembangunan ejen AI. Ia meningkatkan keupayaan skalabiliti, aksesibiliti, dan kecekapan dalam membina sistem AI.

## Pengenalan 

Pelajaran ini akan merangkumi:

- Apa itu Rangka Kerja Ejen AI dan apa yang ia membolehkan pembangun capai?
- Bagaimana pasukan boleh menggunakan ini untuk membuat prototaip cepat, ulang kaji, dan meningkatkan keupayaan ejen mereka?
- Apakah perbezaan antara rangka kerja dan alat yang dicipta oleh Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Perkhidmatan Ejen Microsoft Foundry</a> dan <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Rangka Kerja Ejen Microsoft</a>)?
- Bolehkah saya mengintegrasi alat ekosistem Azure yang sedia ada secara langsung, atau adakah saya memerlukan penyelesaian berdiri sendiri?
- Apa itu Perkhidmatan Ejen Microsoft Foundry dan bagaimana ia membantu saya?
- Jenis ejen Microsoft mana yang sesuai dengan keperluan anda, dan bagaimana Microsoft Copilot harness (pratonton) mengubah masa jalan?

## Matlamat pembelajaran

Matlamat pelajaran ini adalah untuk membantu anda memahami:

- Peranan Rangka Kerja Ejen AI dalam pembangunan AI.
- Bagaimana untuk memanfaatkan Rangka Kerja Ejen AI untuk membina ejen yang pintar.
- Keupayaan utama yang dibolehkan oleh Rangka Kerja Ejen AI.
- Perbezaan antara Rangka Kerja Ejen Microsoft dan Perkhidmatan Ejen Microsoft Foundry.
- Cara memilih jenis ejen Microsoft berdasarkan siapa yang mengendalikan orkestrasi dan masa jalan, dan membezakan jenis ejen dari Microsoft Copilot harness (pratonton).

## Apa itu Rangka Kerja Ejen AI dan apa yang ia membolehkan pembangun lakukan?

Rangka kerja AI tradisional boleh membantu anda mengintegrasi AI ke dalam aplikasi anda dan menjadikan aplikasi ini lebih baik dengan cara berikut:

- **Personalisasi**: AI boleh menganalisis tingkah laku dan keutamaan pengguna untuk memberikan cadangan, kandungan, dan pengalaman yang diperibadikan.
Contoh: Perkhidmatan penstriman seperti Netflix menggunakan AI untuk mencadangkan filem dan rancangan berdasarkan sejarah tontonan, meningkatkan penglibatan dan kepuasan pengguna.
- **Automasi dan Kecekapan**: AI boleh mengautomasi tugas berulang, memperkemaskan aliran kerja, dan meningkatkan kecekapan operasi.
Contoh: Aplikasi perkhidmatan pelanggan menggunakan chatbot bertenaga AI untuk menangani pertanyaan umum, mengurangkan masa respons dan membebaskan agen manusia untuk isu yang lebih kompleks.
- **Pengalaman Pengguna Dipertingkatkan**: AI boleh meningkatkan pengalaman pengguna secara menyeluruh dengan menyediakan ciri pintar seperti pengecaman suara, pemprosesan bahasa semula jadi, dan teks ramalan.
Contoh: Pembantu maya seperti Siri dan Google Assistant menggunakan AI untuk memahami dan memberi respons kepada arahan suara, memudahkan pengguna berinteraksi dengan peranti mereka.

### Semua itu kedengaran hebat, jadi mengapa kita memerlukan Rangka Kerja Ejen AI?

Rangka kerja Ejen AI mewakili sesuatu yang lebih daripada sekadar rangka kerja AI. Ia direka untuk membolehkan penciptaan ejen pintar yang boleh berinteraksi dengan pengguna, ejen lain, dan persekitaran untuk mencapai matlamat tertentu. Ejen ini boleh menunjukkan tingkah laku autonomi, membuat keputusan, dan menyesuaikan diri dengan keadaan yang berubah. Mari kita lihat beberapa keupayaan utama yang dibolehkan oleh Rangka Kerja Ejen AI:

- **Kolaborasi dan Penyelerasan Ejen**: Membolehkan penciptaan multiple ejen AI yang boleh bekerjasama, berkomunikasi, dan menyelaras untuk menyelesaikan tugasan kompleks.
- **Automasi dan Pengurusan Tugas**: Menyediakan mekanisme untuk mengautomasi aliran kerja pelbagai langkah, delegasi tugas, dan pengurusan tugas dinamik antara ejen.
- **Pemahaman Kontekstual dan Penyesuaian**: Melengkapi ejen dengan keupayaan untuk memahami konteks, menyesuaikan diri dengan persekitaran yang berubah, dan membuat keputusan berdasarkan maklumat masa nyata.

Jadi kesimpulannya, ejen membolehkan anda melakukan lebih banyak, membawa automasi ke tahap seterusnya, membina sistem yang lebih pintar yang boleh menyesuaikan dan belajar dari persekitaran mereka.

## Bagaimana untuk membuat prototaip cepat, ulang kaji, dan meningkatkan keupayaan ejen?

Ini adalah landskap yang cepat bergerak, tetapi terdapat beberapa perkara yang biasa di kebanyakan Rangka Kerja Ejen AI yang boleh membantu anda membuat prototaip dan ulang kaji dengan cepat iaitu komponen modul, alat kolaboratif, dan pembelajaran masa nyata. Mari kita selami ini:

- **Gunakan Komponen Modular**: SDK AI menawarkan komponen pra-bina seperti sambungan AI dan Memori, panggilan fungsi menggunakan bahasa semula jadi atau pemalam kod, templat prompt, dan banyak lagi.
- **Manfaatkan Alat Kolaboratif**: Reka ejen dengan peranan dan tugasan tertentu, membolehkan mereka menguji dan memperkemas aliran kerja kolaboratif.
- **Belajar Secara Masa Nyata**: Laksanakan gelung maklum balas di mana ejen belajar dari interaksi dan menyesuaikan tingkah laku mereka secara dinamik.

### Gunakan Komponen Modular

SDK seperti Rangka Kerja Ejen Microsoft menawarkan komponen pra-bina seperti penyambung AI, definisi alat, dan pengurusan ejen.

**Bagaimana pasukan boleh menggunakan ini**: Pasukan boleh dengan cepat menggabungkan komponen ini untuk mencipta prototaip berfungsi tanpa bermula dari kosong, membolehkan eksperimen dan ulang kaji dengan pantas.

**Bagaimana ia berfungsi dalam amalan**: Anda boleh menggunakan parser pra-bina untuk mengekstrak maklumat dari input pengguna, modul memori untuk menyimpan dan mengambil data, dan penjana prompt untuk berinteraksi dengan pengguna, semua tanpa perlu membina komponen ini dari awal.

**Contoh kod**. Mari lihat contoh bagaimana anda boleh menggunakan Rangka Kerja Ejen Microsoft dengan `FoundryChatClient` untuk membolehkan model memberi respons kepada input pengguna dengan panggilan alat:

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

Apa yang anda boleh lihat dari contoh ini ialah bagaimana anda boleh memanfaatkan parser pra-bina untuk mengekstrak maklumat utama dari input pengguna, seperti asal, destinasi, dan tarikh permintaan tempahan penerbangan. Pendekatan modular ini membolehkan anda menumpukan pada logik tahap tinggi.

### Manfaatkan Alat Kolaboratif

Rangka kerja seperti Rangka Kerja Ejen Microsoft memudahkan penciptaan pelbagai ejen yang boleh bekerjasama.

**Bagaimana pasukan boleh menggunakan ini**: Pasukan boleh merekabentuk ejen dengan peranan dan tugasan spesifik, membolehkan mereka menguji dan memperkemas aliran kerja kolaboratif dan meningkatkan kecekapan keseluruhan sistem.

**Bagaimana ia berfungsi dalam amalan**: Anda boleh mencipta satu pasukan ejen di mana setiap ejen mempunyai fungsi khusus, seperti pengambilan data, analisis, atau membuat keputusan. Ejen ini boleh berkomunikasi dan berkongsi maklumat untuk mencapai matlamat bersama, seperti menjawab pertanyaan pengguna atau melengkapkan tugasan.

**Contoh kod (Rangka Kerja Ejen Microsoft)**:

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

Apa yang anda lihat dalam kod tadi ialah bagaimana anda boleh mencipta tugasan yang melibatkan beberapa ejen bekerja bersama untuk menganalisis data. Setiap ejen melakukan fungsi tertentu, dan tugasan dilaksanakan dengan menyelaras ejen-ejen untuk mencapai hasil yang diingini. Dengan mencipta ejen berdedikasi dengan peranan khusus, anda boleh meningkatkan kecekapan tugasan dan prestasi.

### Belajar Secara Masa Nyata

Rangka kerja canggih menyediakan keupayaan untuk pemahaman konteks masa nyata dan penyesuaian.

**Bagaimana pasukan boleh menggunakan ini**: Pasukan boleh melaksanakan gelung maklum balas di mana ejen belajar dari interaksi dan menyesuaikan tingkah laku mereka secara dinamik, membawa kepada penambahbaikan berterusan dan penyempurnaan keupayaan.

**Bagaimana ia berfungsi dalam amalan**: Ejen boleh menganalisis maklum balas pengguna, data persekitaran, dan hasil tugasan untuk mengemaskini pangkalan pengetahuan mereka, melaraskan algoritma pembuatan keputusan, dan meningkatkan prestasi dari masa ke masa. Proses pembelajaran berulang ini membolehkan ejen menyesuaikan kepada keadaan yang berubah dan keutamaan pengguna, meningkatkan keberkesanan sistem keseluruhan.

## Apakah perbezaan antara Rangka Kerja Ejen Microsoft dan Perkhidmatan Ejen Microsoft Foundry?

Terdapat banyak cara untuk membandingkan pendekatan ini, tetapi mari kita lihat beberapa perbezaan utama dari segi reka bentuk, keupayaan, dan kes penggunaan sasaran:

## Rangka Kerja Ejen Microsoft (MAF)

Rangka Kerja Ejen Microsoft menyediakan SDK mudah untuk membina ejen AI menggunakan `FoundryChatClient`. Ia membolehkan pembangun mencipta ejen yang memanfaatkan model Azure OpenAI dengan panggilan alat terbina dalam, pengurusan perbualan, dan keselamatan tahap perusahaan melalui identiti Azure.

**Kes Penggunaan**: Membina ejen AI sedia untuk produksi dengan penggunaan alat, alur kerja berbilang langkah, dan senario integrasi perusahaan.

Berikut adalah beberapa konsep teras penting Rangka Kerja Ejen Microsoft:

- **Ejen**. Satu ejen dicipta melalui `FoundryChatClient` dan dikonfigurasi dengan nama, arahan, dan alat. Ejen boleh:
  - **Memproses mesej pengguna** dan menghasilkan respons menggunakan model Azure OpenAI.
  - **Memanggil alat** secara automatik berdasarkan konteks perbualan.
  - **Mengekalkan keadaan perbualan** merentasi interaksi berbilang.

  Berikut adalah petikan kod menunjukkan cara mencipta ejen:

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

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **Alat**. Rangka kerja menyokong definisi alat sebagai fungsi Python yang boleh dipanggil secara automatik oleh ejen. Alat didaftarkan semasa mencipta ejen:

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

- **Penyelerasan Berbilang Ejen**. Anda boleh mencipta berbilang ejen dengan kepakaran berbeza dan menyelaras kerja mereka:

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

- **Integrasi Identiti Azure**. Rangka kerja menggunakan `AzureCliCredential` (atau `DefaultAzureCredential`) untuk pengesahan selamat tanpa kunci, menghapuskan keperluan mengurus kunci API secara langsung.

## Perkhidmatan Ejen Microsoft Foundry

Perkhidmatan Ejen Microsoft Foundry (sebelumnya Perkhidmatan Ejen Azure AI) adalah platform terurus untuk membina, menyebar, dan menskalakan ejen. Ia menyokong ejen prompt, ejen prompt berasaskan suara, dan ejen dihoskan, dengan model dan alat yang disokong dari Microsoft Foundry.

Foundry menyediakan identiti, skala, dan pengamatan. Pilihan jenis ejen anda menentukan sama ada Foundry mengurus orkestrasi atau menjalankan kod ejen anda sendiri.

Kursus ini menggunakan Rangka Kerja Ejen Microsoft dengan Foundry Agent Service V2. Sebarkan kod rangka kerja anda sebagai ejen dihoskan apabila anda mahu hos yang diurus oleh Foundry.

Status pratonton bergantung pada keupayaan. Microsoft Copilot harness (pratonton) adalah masa jalan pilihan, bukan status seluruh perkhidmatan.

Petikan SDK dan konsep benang/larian di bawah menggambarkan API Perkhidmatan Ejen lama, bukan tindanan API Respons V2 kursus ini. Gunakan [dokumentasi prompt-ejen terkini](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) yang dipautkan untuk model itu. Contoh lama ini mencipta ejen dengan alat yang ditakrifkan pengguna:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### Konsep Teras

Perkhidmatan Ejen Microsoft Foundry mempunyai konsep teras berikut:

- **Ejen**. Perkhidmatan Ejen Microsoft Foundry berintegrasi dengan Microsoft Foundry. Dalam Microsoft Foundry, Ejen AI bertindak sebagai mikroservis "pintar" yang boleh digunakan untuk menjawab soalan (RAG), melaksanakan tindakan, atau mengautomasikan alur kerja sepenuhnya. Ia mencapainya dengan menggabungkan kuasa model AI generatif dengan alat yang membolehkan ia mengakses dan berinteraksi dengan sumber data dunia sebenar. Berikut adalah contoh ejen:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Dalam contoh ini, ejen dicipta dengan model `gpt-5-mini`, nama `my-agent`, dan arahan `You are helpful agent`. Ejen dilengkapi dengan alat dan sumber untuk melaksanakan tugasan tafsiran kod.

- **Benang dan mesej**. Benang ialah konsep penting lain. Ia mewakili perbualan atau interaksi antara ejen dan pengguna. Benang boleh digunakan untuk menjejaki kemajuan perbualan, menyimpan maklumat konteks, dan mengurus keadaan interaksi. Berikut adalah contoh benang:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    Dalam kod sebelumnya, satu benang dicipta. Selepas itu, mesej dihantar ke benang tersebut. Dengan memanggil `create_and_process_run`, ejen diminta untuk melaksanakan kerja pada benang itu. Akhirnya, mesej diambil dan direkod untuk melihat respons ejen. Mesej menunjukkan kemajuan perbualan antara pengguna dan ejen. Ia juga penting untuk memahami bahawa mesej boleh menjadi pelbagai jenis seperti teks, imej, atau fail, iaitu kerja ejen telah menghasilkan contohnya imej atau respons teks. Sebagai pembangun, anda boleh menggunakan maklumat ini untuk memproses respons selanjutnya atau membentangkannya kepada pengguna.

- **Bersatu dengan Rangka Kerja Ejen Microsoft**. Perkhidmatan Ejen Microsoft Foundry berfungsi lancar dengan Rangka Kerja Ejen Microsoft, yang bermaksud anda boleh membina ejen menggunakan `FoundryChatClient` dan menyebarkannya melalui Perkhidmatan Ejen untuk senario produksi.

**Kes Penggunaan**: Perkhidmatan Ejen Microsoft Foundry direka untuk aplikasi perusahaan yang memerlukan penyebaran ejen AI yang selamat, boleh diskalakan, dan fleksibel.

## Apa perbezaan antara pendekatan ini?
 
Ia kelihatan seperti ada pertindihan, tetapi terdapat beberapa perbezaan utama dari segi reka bentuk, keupayaan, dan kes penggunaan sasaran:
 
- **Rangka Kerja Ejen Microsoft (MAF)**: Adalah SDK sedia untuk produksi untuk membina ejen AI. Ia menyediakan API ringkas untuk mencipta ejen dengan panggilan alat, pengurusan perbualan, dan integrasi identiti Azure.
- **Perkhidmatan Ejen Microsoft Foundry**: Adalah platform dan perkhidmatan penyebaran dalam Microsoft Foundry untuk ejen. Ia menawarkan sambungan terbina dalam ke perkhidmatan seperti Azure OpenAI, Azure AI Search, Bing Search dan pelaksanaan kod.
 
Masih tidak pasti yang mana satu untuk dipilih?

### Kes Penggunaan
 
Mari kita lihat jika kita boleh membantu anda dengan melalui beberapa kes penggunaan biasa:
 
> S: Saya sedang membina aplikasi ejen AI produksi dan mahu bermula dengan cepat
>

>J: Rangka Kerja Ejen Microsoft adalah pilihan yang baik. Ia menyediakan API Pythonik mudah melalui `FoundryChatClient` yang membolehkan anda mentakrifkan ejen dengan alat dan arahan dalam hanya beberapa baris kod.

>S: Saya memerlukan penyebaran tahap perusahaan dengan integrasi Azure seperti Search dan pelaksanaan kod
>
> J: Perkhidmatan Ejen Microsoft Foundry adalah yang paling sesuai. Ia adalah perkhidmatan platform yang menyediakan keupayaan terbina dalam untuk beberapa model, Azure AI Search, Bing Search dan Azure Functions. Ia memudahkan anda membina ejen di Portal Foundry dan menyebarkannya pada skala.
 
> S: Saya masih keliru, berikan saya satu pilihan sahaja
>
> J: Mulakan dengan Rangka Kerja Ejen Microsoft untuk membina ejen anda, dan kemudian gunakan Perkhidmatan Ejen Microsoft Foundry apabila anda perlu menyebar dan menskalakannya dalam produksi. Pendekatan ini membolehkan anda ulang kaji dengan cepat logik ejen anda sambil mempunyai laluan jelas kepada penyebaran perusahaan.
 
Mari kita ringkaskan perbezaan utama dalam jadual:

| Rangka Kerja | Fokus | Konsep Teras | Kes Penggunaan |
| --- | --- | --- | --- |
| Rangka Kerja Ejen Microsoft | SDK ejen yang diperkemaskan dengan pemanggilan alat | Ejen, Alat, Identiti Azure | Membina ejen AI, penggunaan alat, aliran kerja berbilang langkah |
| Perkhidmatan Ejen Microsoft Foundry | Model fleksibel, keselamatan perusahaan, Penjanaan Kod, Pemanggilan Alat | Modularity, Kerjasama, Orkestrasi Proses | Pelaksanaan ejen AI yang selamat, boleh skala, dan fleksibel |

## Jenis ejen Microsoft secara ringkas

Microsoft mengklasifikasikan ejen mengikut platform, jadi perkataan yang sama boleh menggambarkan pilihan yang berbeza. Mulakan dengan satu soalan: **siapa yang mengawal orkestrasi dan masa jalan — Microsoft atau anda?** Orkestrasi bermaksud memutuskan apa yang berlaku seterusnya: memanggil model, menggunakan alat, atau mendelegasikan kerja. Masa jalan adalah persekitaran yang melaksanakan langkah-langkah tersebut.

Kekalkan soalan itu berasingan daripada jenis ejen berasaskan tingkah laku dalam Pelajaran 01. Pembantu perjalanan berasaskan matlamat mungkin menggunakan beberapa platform Microsoft yang berbeza. Di sini, anda memilih cara untuk membina dan menjalankannya, bukan menukar matlamatnya. Pertama tentukan berapa banyak pelaksanaan ejen yang anda perlu miliki, kemudian bandingkan pilihan platform.

### Microsoft 365 Copilot

Jika pengguna anda bekerja dalam Microsoft 365 Copilot, pilih antara memanjangkan enjin Copilot sendiri dan menyambungkan ejen dengan enjin sendiri. Kedua-dua pendekatan boleh meletakkan ejen di tempat orang bekerja; perbezaan penting adalah siapa yang mengawal model dan orkestrasinya.

| Jenis | Apa itu | Siapa menjalankannya | Bina dengan |
| --- | --- | --- | --- |
| Ejen deklaratif | Menambah arahan, pengetahuan, dan tindakan anda ke pengorkestrasi dan model Copilot. Mewarisi keselamatan Microsoft 365, pematuhan, dan keperluan AI Bertanggungjawab. | Microsoft menjalankan enjin dalam Microsoft 365. Tiada hos tambahan ejen. | Agent Builder atau Copilot Studio; Work IQ Dev Tools adalah cadangan semasa untuk senario pro-kod yang disokong. |
| Ejen enjin tersuai | Membolehkan anda memilih model, orkestrasi, pengetahuan, dan kemahiran untuk senario kompleks, autonomi, atau ejen-ke-ejen. | Enjin pilihan anda berjalan di luar orkestrasi terbina dalam Copilot. Penyelesaian tersuai memerlukan penghosan di luar Microsoft 365; Copilot Studio menyediakan pilihan terurus. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Jangan pilih hanya berdasarkan aplikasi di mana ejen muncul. Pengalaman Teams atau Outlook tidak secara automatik bermakna ejen deklaratif. Jika anda memerlukan model dan orkestrasi sendiri di belakang pengalaman itu, pertimbangkan ejen enjin tersuai sebagai gantinya. Dengan enjin tersuai, anda juga bertanggungjawab memastikan penyelesaian anda memenuhi keperluan keselamatan, pematuhan, dan AI Bertanggungjawab.

### Perkhidmatan Ejen Microsoft Foundry

Dalam Azure, Foundry Agent Service menawarkan pilihan serupa antara konfigurasi dan kod. Pilih ejen prompt apabila arahan, model, dan alat menggambarkan apa yang anda perlukan. Pilih ejen dihos apabila aplikasi anda perlu menyediakan rangka kerja dan orkestrasi.

| Jenis | Apa itu | Siapa menjalankannya | Pilih apabila |
| --- | --- | --- | --- |
| Ejen prompt | Konfigurasi versi model, arahan, dan alat, dipanggil melalui API Respon. | Foundry menjalankan orkestrasi dan masa jalan. | Anda mahu laluan terpantas tanpa melaksanakan kod orkestrasi. |
| Ejen prompt berasaskan suara | Ejen suara masa nyata yang disambungkan melalui Voice Live. | Foundry mengurus orkestrasi suara. | Anda memerlukan interaksi lisan tanpa hos orkestrasi suara. |
| Ejen dihos | Kod dan rangka kerja anda, seperti Microsoft Agent Framework atau LangGraph, berjalan dalam bekas. | Anda memiliki logik ejen; Foundry menyediakan titik akhir, identiti, penskalaan, dan pemerhatian. | Anda memerlukan rangka kerja sendiri, status, middleware, atau orkestrasi berbilang ejen. Ini adalah laluan pelaksanaan untuk kod Rangka Kerja Ejen kursus ini. |

Memanggil Foundry tidak memerlukan ejen yang disimpan. Panggil API Respon secara langsung jika aplikasi anda menyediakan model, arahan, dan alat pada setiap permintaan. Kekalkan pilihan ini berasingan daripada ejen prompt yang disimpan: definisi ejen tinggal dalam aplikasi anda dan bukan dalam sumber ejen Foundry yang berperingkat versi.

> [!NOTE]
> Aliran kerja deklaratif Foundry (pratonton) telah berhenti pada 1 Disember 2026. Gunakan orkestrasi berasaskan kod dengan Microsoft Agent Framework sebagai gantinya. Pemberhentian ini tidak memberi kesan kepada orkestrasi berasaskan kod dalam ejen dihos. Lihat [panduan migrasi aliran kerja](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Harness Microsoft Copilot — masa jalan, bukan jenis ejen baru

Harness adalah enjin di sekitar model yang menjalankan gelung ejen. **Harness Microsoft Copilot (pratonton)** memutuskan langkah seterusnya semasa masa jalan, memanggil alat, menggunakan kemahiran, bekerja dengan fail dalam sandaran, dan mendelegasikan tugasan kepada subejen. Microsoft menjalankan gelung dan sandaran itu; anda menyediakan pengetahuan, kemahiran, dan alat.

**Dalam Foundry (pratonton awam)**, yang diumumkan pada 28 Oktober 2026, harness adalah masa jalan pilihan untuk ejen prompt. Sumber anda kekal sebagai ejen prompt, dan anda masih memanggilnya melalui API Respon. Memilih masa jalan ini tidak mengubah ejen anda menjadi ejen dihos.

Ia menambah alat sistem fail, shell, web-fetch, dan subejen terbina dalam, bersama-sama dengan alat MCP yang disokong dan kemahiran boleh guna semula yang dibungkus sebagai folder dengan `SKILL.md`. Setiap perbualan mendapat ruang kerja sandaran berasingan. Sambungkan idea ini dengan [kejuruteraan konteks dalam Pelajaran 12](../12-context-engineering/README.md): kemahiran memberikan ejen prosedur boleh guna semula dan konteks sokongan untuk kerjanya.

**Dalam Copilot Studio (pratonton)**, harness adalah alternatif kepada harness standard. Huraikan ejen dalam bahasa semula jadi daripada menulis topik perbualan secara eksplisit. Kemahiran menggantikan alat prompt, kaitan menggantikan topik, dan penafsir kod terbina dalam. Memori (pratonton) menambah konteks daripada interaksi sebelumnya; semak [Pelajaran 13](../13-agent-memory/README.md) untuk konsep asas memori. Membina, menguji, menilai, dan menggunakan ejen-ejen ini boleh menggunakan Kredit Copilot melalui pengebilan berdasarkan penggunaan.

Semak batasan pratonton sebelum memilihnya. Dalam Foundry, pilih harness hanya semasa membuat ejen; anda tidak boleh menukar ejen yang sedia ada, dan model bawa-sendiri tidak disokong. Dalam Copilot Studio, anda juga memilih semasa penciptaan, tetapi dokumentasi semasa menyokong membuat ejen yang dikuasakan harness daripada ejen harness standard; pemindahan balik tidak disokong. Jangan anggap kedua-dua platform mempunyai pilihan migrasi yang sama. Microsoft tidak mengesyorkan pratonton harness Foundry untuk beban kerja produksi.

### Mana satu harus saya pilih?

> S: Ejen saya berada dalam Teams atau Outlook, dan saya mahu Microsoft menjalankan semuanya.
>
> J: Pilih ejen deklaratif menggunakan enjin Microsoft 365 Copilot.

> S: Saya mahukan ejen yang diurus terpantas dalam Azure.
>
> J: Mulakan dengan ejen prompt Foundry.

> S: Ejen prompt saya memerlukan kerja fail, alat, dan kemahiran berbilang langkah, dan pratonton adalah OK.
>
> J: Pertimbangkan ejen prompt dengan harness Microsoft Copilot (pratonton).

> S: Saya memerlukan rangka kerja sendiri, status, middleware, atau orkestrasi berbilang ejen.
>
> J: Pilih ejen dihos Foundry.

> S: Saya memerlukan model dan orkestrasi sendiri, tetapi pengguna berjumpa ejen dalam Microsoft 365 Copilot.
>
> J: Pilih ejen enjin tersuai.

Peraturan am: **Mahukan Microsoft menjalankan otak? Ejen deklaratif atau prompt. Perlu memiliki otak? Ejen enjin tersuai atau dihos.** Di sini, "otak" bermaksud orkestrasi, bukan hanya pemilihan model.

### Semakan pengetahuan

**1. Adakah harness Microsoft Copilot jenis ejen baru?**

<details>
<summary>Jawapan</summary>

Tidak. Ia adalah pilihan masa jalan; ejen prompt Foundry kekal sebagai ejen prompt.
</details>

**2. Jenis ejen Foundry manakah yang melaksanakan kod Microsoft Agent Framework?**

<details>
<summary>Jawapan</summary>

Ejen dihos.
</details>

**3. Jenis ejen Microsoft 365 manakah yang menggunakan pengorkestrasi Copilot sendiri?**

<details>
<summary>Jawapan</summary>

Ejen deklaratif.
</details>

## Bolehkah saya mengintegrasikan alat ekosistem Azure sedia ada saya secara langsung, atau adakah saya perlukan penyelesaian berdiri sendiri?

Jawapannya ialah ya, anda boleh mengintegrasikan alat ekosistem Azure sedia ada anda secara langsung dengan Perkhidmatan Ejen Microsoft Foundry terutamanya, kerana ia dibina untuk berfungsi lancar dengan perkhidmatan Azure lain. Anda boleh contohnya mengintegrasikan Bing, Azure AI Search, dan Azure Functions. Terdapat juga integrasi mendalam dengan Microsoft Foundry.

Microsoft Agent Framework juga mengintegrasi dengan perkhidmatan Azure melalui `FoundryChatClient` dan identiti Azure, membolehkan anda memanggil perkhidmatan Azure terus dari alat ejen anda.

## Contoh Kod

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Ada Lagi Soalan tentang Rangka Kerja Ejen AI?

Sertai [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk berjumpa dengan pelajar lain, hadiri waktu pejabat dan dapatkan soalan Ejen AI anda dijawab.

## Rujukan

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Gambaran Keseluruhan Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Bandingkan ejen deklaratif dan ejen enjin tersuai Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Gambaran Keseluruhan Perkhidmatan Ejen Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Ejen prompt dalam Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Gunakan harness Microsoft Copilot dengan ejen prompt (pratonton)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Pengumuman harness Microsoft Copilot di Foundry (28 Oktober 2026)</a>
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