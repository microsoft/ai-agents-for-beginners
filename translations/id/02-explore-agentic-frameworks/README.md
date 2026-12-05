[![Menjelajahi Kerangka Agen AI](../../../translated_images/id/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik gambar di atas untuk menonton video pelajaran ini)_

# Menjelajahi Kerangka Agen AI

Kerangka agen AI adalah platform perangkat lunak yang dirancang untuk menyederhanakan pembuatan, penerapan, dan pengelolaan agen AI. Kerangka ini menyediakan komponen, abstraksi, dan alat yang telah dibangun sebelumnya untuk para pengembang yang mempermudah pengembangan sistem AI yang kompleks.

Kerangka ini membantu pengembang fokus pada aspek unik dari aplikasi mereka dengan menyediakan pendekatan standar untuk tantangan umum dalam pengembangan agen AI. Mereka meningkatkan skalabilitas, aksesibilitas, dan efisiensi dalam membangun sistem AI.

## Pendahuluan 

Pelajaran ini akan membahas:

- Apa itu Kerangka Agen AI dan apa yang dapat dicapai oleh para pengembang?
- Bagaimana tim dapat menggunakan ini untuk membuat prototipe dengan cepat, mengulangi, dan meningkatkan kemampuan agen mereka?
- Apa perbedaan antara kerangka dan alat yang dibuat oleh Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> dan <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Bisakah saya mengintegrasikan alat ekosistem Azure saya yang sudah ada secara langsung, atau apakah saya membutuhkan solusi mandiri?
- Apa itu Microsoft Foundry Agent Service dan bagaimana ini membantu saya?
- Jenis agen Microsoft mana yang sesuai dengan kebutuhan Anda, dan bagaimana perubahan Microsoft Copilot harness (pratinjau) pada runtime?

## Tujuan Pembelajaran

Tujuan dari pelajaran ini adalah membantu Anda memahami:

- Peran Kerangka Agen AI dalam pengembangan AI.
- Cara memanfaatkan Kerangka Agen AI untuk membangun agen cerdas.
- Kemampuan kunci yang dimungkinkan oleh Kerangka Agen AI.
- Perbedaan antara Microsoft Agent Framework dan Microsoft Foundry Agent Service.
- Cara memilih jenis agen Microsoft berdasarkan pihak yang mengelola orkestrasi dan runtime, serta membedakan jenis agen dari Microsoft Copilot harness (pratinjau).

## Apa itu Kerangka Agen AI dan apa yang dapat dilakukan pengembang dengannya?

Kerangka AI tradisional dapat membantu Anda mengintegrasikan AI ke dalam aplikasi Anda dan membuat aplikasi tersebut lebih baik dengan cara berikut:

- **Personalisasi**: AI dapat menganalisis perilaku dan preferensi pengguna untuk memberikan rekomendasi, konten, dan pengalaman yang dipersonalisasi.
Contoh: Layanan streaming seperti Netflix menggunakan AI untuk menyarankan film dan acara berdasarkan riwayat penayangan, meningkatkan keterlibatan dan kepuasan pengguna.
- **Otomatisasi dan Efisiensi**: AI dapat mengotomatiskan tugas berulang, menyederhanakan alur kerja, dan meningkatkan efisiensi operasional.
Contoh: Aplikasi layanan pelanggan menggunakan chatbot bertenaga AI untuk menangani pertanyaan umum, mengurangi waktu respons, dan membebaskan agen manusia untuk masalah yang lebih kompleks.
- **Peningkatan Pengalaman Pengguna**: AI dapat meningkatkan pengalaman pengguna secara keseluruhan dengan menyediakan fitur cerdas seperti pengenalan suara, pemrosesan bahasa alami, dan teks prediktif.
Contoh: Asisten virtual seperti Siri dan Google Assistant menggunakan AI untuk memahami dan merespon perintah suara, memudahkan pengguna berinteraksi dengan perangkat mereka.

### Semua itu terdengar hebat, jadi mengapa kita membutuhkan Kerangka Agen AI?

Kerangka Agen AI mewakili sesuatu yang lebih dari sekadar kerangka AI. Mereka dirancang untuk memungkinkan pembuatan agen cerdas yang dapat berinteraksi dengan pengguna, agen lain, dan lingkungan untuk mencapai tujuan tertentu. Agen ini dapat menunjukkan perilaku otonom, mengambil keputusan, dan beradaptasi dengan kondisi yang berubah. Mari kita lihat beberapa kemampuan utama yang dimungkinkan oleh Kerangka Agen AI:

- **Kolaborasi dan Koordinasi Agen**: Memungkinkan pembuatan beberapa agen AI yang dapat bekerja sama, berkomunikasi, dan berkoordinasi untuk menyelesaikan tugas yang kompleks.
- **Otomatisasi dan Manajemen Tugas**: Menyediakan mekanisme untuk mengotomatiskan alur kerja multi-langkah, delegasi tugas, dan manajemen tugas dinamis antar agen.
- **Pemahaman Kontekstual dan Adaptasi**: Membekali agen dengan kemampuan memahami konteks, beradaptasi dengan lingkungan yang berubah, dan mengambil keputusan berdasarkan informasi waktu nyata.

Jadi secara ringkas, agen memungkinkan Anda melakukan lebih banyak, membawa otomatisasi ke tingkat berikutnya, menciptakan sistem yang lebih cerdas yang dapat beradaptasi dan belajar dari lingkungan mereka.

## Bagaimana cara membuat prototipe dengan cepat, mengulangi, dan meningkatkan kemampuan agen?

Ini adalah lanskap yang bergerak cepat, tetapi ada beberapa hal yang umum di sebagian besar Kerangka Agen AI yang dapat membantu Anda membuat prototipe dengan cepat dan mengulangi, yaitu komponen modular, alat kolaboratif, dan pembelajaran waktu nyata. Mari kita bahas ini:

- **Gunakan Komponen Modular**: SDK AI menawarkan komponen yang telah dibangun sebelumnya seperti konektor AI dan Memori, pemanggilan fungsi menggunakan bahasa alami atau plugin kode, template prompt, dan lainnya.
- **Manfaatkan Alat Kolaboratif**: Rancang agen dengan peran dan tugas tertentu, memungkinkan mereka menguji dan menyempurnakan alur kerja kolaboratif.
- **Belajar secara Waktu Nyata**: Terapkan umpan balik di mana agen belajar dari interaksi dan menyesuaikan perilakunya secara dinamis.

### Gunakan Komponen Modular

SDK seperti Microsoft Agent Framework menawarkan komponen yang sudah dibangun sebelumnya seperti konektor AI, definisi alat, dan manajemen agen.

**Bagaimana tim dapat menggunakan ini**: Tim dapat dengan cepat menggabungkan komponen ini untuk membuat prototipe fungsional tanpa memulai dari nol, memungkinkan eksperimen dan iterasi cepat.

**Cara kerjanya dalam praktik**: Anda dapat menggunakan parser yang sudah dibangun sebelumnya untuk mengekstrak informasi dari input pengguna, modul memori untuk menyimpan dan mengambil data, dan generator prompt untuk berinteraksi dengan pengguna, semua tanpa harus membangun komponen ini dari awal.

**Contoh kode**. Mari kita lihat contoh bagaimana Anda dapat menggunakan Microsoft Agent Framework dengan `FoundryChatClient` agar model dapat merespon input pengguna dengan pemanggilan alat:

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

Apa yang bisa Anda lihat dari contoh ini adalah bagaimana Anda dapat memanfaatkan parser yang sudah dibangun untuk mengekstrak informasi kunci dari input pengguna, seperti asal, tujuan, dan tanggal permintaan pemesanan penerbangan. Pendekatan modular ini memungkinkan Anda fokus pada logika tingkat atas.

### Manfaatkan Alat Kolaboratif

Kerangka seperti Microsoft Agent Framework memfasilitasi pembuatan beberapa agen yang dapat bekerja sama.

**Bagaimana tim dapat menggunakan ini**: Tim dapat merancang agen dengan peran dan tugas khusus, memungkinkan mereka menguji dan menyempurnakan alur kerja kolaboratif serta meningkatkan efisiensi sistem secara keseluruhan.

**Cara kerjanya dalam praktik**: Anda dapat membuat tim agen di mana setiap agen memiliki fungsi khusus, seperti pengambilan data, analisis, atau pengambilan keputusan. Agen-agen ini dapat berkomunikasi dan berbagi informasi untuk mencapai tujuan bersama, seperti menjawab pertanyaan pengguna atau menyelesaikan tugas.

**Contoh kode (Microsoft Agent Framework)**:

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

Apa yang Anda lihat dalam kode sebelumnya adalah bagaimana Anda dapat membuat tugas yang melibatkan beberapa agen yang bekerja bersama untuk menganalisis data. Setiap agen melakukan fungsi tertentu, dan tugas dieksekusi dengan mengoordinasikan agen-agen untuk mencapai hasil yang diinginkan. Dengan membuat agen khusus dengan peran terfokus, Anda dapat meningkatkan efisiensi dan kinerja tugas.

### Belajar secara Waktu Nyata

Kerangka lanjutan menyediakan kemampuan untuk pemahaman konteks dan adaptasi secara waktu nyata.

**Bagaimana tim dapat menggunakan ini**: Tim dapat menerapkan umpan balik di mana agen belajar dari interaksi dan menyesuaikan perilaku mereka secara dinamis, yang mengarah pada peningkatan dan penyempurnaan kemampuan secara terus-menerus.

**Cara kerjanya dalam praktik**: Agen dapat menganalisis umpan balik pengguna, data lingkungan, dan hasil tugas untuk memperbarui basis pengetahuan mereka, menyesuaikan algoritma pengambilan keputusan, dan meningkatkan kinerja seiring waktu. Proses pembelajaran iteratif ini memungkinkan agen beradaptasi dengan kondisi yang berubah dan preferensi pengguna, meningkatkan efektivitas sistem secara keseluruhan.

## Apa perbedaan antara Microsoft Agent Framework dan Microsoft Foundry Agent Service?

Ada banyak cara untuk membandingkan pendekatan ini, tetapi mari kita lihat beberapa perbedaan utama dalam hal desain, kemampuan, dan kasus penggunaan target:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework menyediakan SDK yang disederhanakan untuk membangun agen AI menggunakan `FoundryChatClient`. Ini memungkinkan pengembang membuat agen yang memanfaatkan model Azure OpenAI dengan pemanggilan alat bawaan, manajemen percakapan, dan keamanan tingkat perusahaan melalui identitas Azure.

**Kasus Penggunaan**: Membangun agen AI siap produksi dengan penggunaan alat, alur kerja multi-langkah, dan skenario integrasi perusahaan.

Berikut adalah beberapa konsep inti penting dari Microsoft Agent Framework:

- **Agen**. Agen dibuat melalui `FoundryChatClient` dan dikonfigurasi dengan nama, instruksi, dan alat. Agen dapat:
  - **Memproses pesan pengguna** dan menghasilkan respons menggunakan model Azure OpenAI.
  - **Memanggil alat** secara otomatis berdasarkan konteks percakapan.
  - **Memelihara status percakapan** di beberapa interaksi.

  Berikut adalah cuplikan kode yang menunjukkan cara membuat agen:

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

- **Alat**. Kerangka mendukung definisi alat sebagai fungsi Python yang dapat dipanggil otomatis oleh agen. Alat didaftarkan saat membuat agen:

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

- **Koordinasi Multi-Agen**. Anda dapat membuat beberapa agen dengan spesialisasi berbeda dan mengoordinasikan pekerjaan mereka:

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

- **Integrasi Identitas Azure**. Kerangka menggunakan `AzureCliCredential` (atau `DefaultAzureCredential`) untuk otentikasi aman tanpa kunci, menghilangkan kebutuhan mengelola kunci API secara langsung.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (sebelumnya Azure AI Agent Service) adalah platform terkelola untuk membangun, menerapkan, dan menskalakan agen. Ini mendukung agen prompt, agen prompt berbasis suara, dan agen yang dihosting, dengan model dan alat yang didukung oleh Microsoft Foundry.

Foundry menyediakan identitas, skalabilitas, dan observabilitas. Pilihan jenis agennya menentukan apakah Foundry mengelola orkestrasi atau menjalankan kode agen Anda sendiri.

Kursus ini menggunakan Microsoft Agent Framework dengan Foundry Agent Service V2. Terapkan kode kerangka Anda sebagai agen yang dihosting ketika Anda ingin hosting yang dikelola oleh Foundry.

Status pratinjau bergantung pada kemampuan. Microsoft Copilot harness (pratinjau) adalah runtime opsional, bukan status keseluruhan layanan.

Cuplikan SDK dan konsep thread/run di bawah menggambarkan API Agen Service lama, bukan stack API V2 Responses kursus. Gunakan [dokumentasi agen-prompt saat ini](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) untuk model tersebut. Contoh lama membuat agen dengan alat yang didefinisikan pengguna:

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

### Konsep inti

Microsoft Foundry Agent Service memiliki konsep inti berikut:

- **Agen**. Microsoft Foundry Agent Service terintegrasi dengan Microsoft Foundry. Dalam Microsoft Foundry, Agen AI berperan sebagai layanan mikro “cerdas” yang dapat digunakan untuk menjawab pertanyaan (RAG), melakukan tindakan, atau mengotomatisasi alur kerja sepenuhnya. Ini dicapai dengan menggabungkan kekuatan model AI generatif dengan alat yang memungkinkan akses dan interaksi dengan sumber data dunia nyata. Berikut adalah contoh agen:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    Dalam contoh ini, agen dibuat dengan model `gpt-5-mini`, nama `my-agent`, dan instruksi `You are helpful agent`. Agen dilengkapi dengan alat dan sumber daya untuk melakukan tugas interpretasi kode.

- **Thread dan pesan**. Thread adalah konsep penting lainnya. Ini mewakili percakapan atau interaksi antara agen dan pengguna. Thread dapat digunakan untuk melacak kemajuan percakapan, menyimpan informasi konteks, dan mengelola status interaksi. Berikut adalah contoh thread:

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

    Dalam kode sebelumnya, sebuah thread dibuat. Setelah itu, pesan dikirim ke thread. Dengan memanggil `create_and_process_run`, agen diminta melakukan pekerjaan pada thread. Akhirnya, pesan diambil dan dicatat untuk melihat respons agen. Pesan menunjukkan kemajuan percakapan antara pengguna dan agen. Penting juga dipahami bahwa pesan bisa berupa berbagai jenis seperti teks, gambar, atau file, sebagai hasil kerja agen misalnya berupa gambar atau respons teks. Sebagai pengembang, Anda dapat menggunakan informasi ini untuk memproses respons lebih lanjut atau menyajikannya kepada pengguna.

- **Terintegrasi dengan Microsoft Agent Framework**. Microsoft Foundry Agent Service bekerja mulus dengan Microsoft Agent Framework, yang berarti Anda dapat membangun agen menggunakan `FoundryChatClient` dan menerapkannya melalui Agent Service untuk skenario produksi.

**Kasus Penggunaan**: Microsoft Foundry Agent Service dirancang untuk aplikasi perusahaan yang membutuhkan penerapan agen AI yang aman, dapat diskalakan, dan fleksibel.

## Apa perbedaan antara pendekatan ini?
 
Memang tampak ada tumpang tindih, tetapi ada beberapa perbedaan utama dalam desain, kemampuan, dan kasus penggunaan target:
 
- **Microsoft Agent Framework (MAF)**: SDK siap produksi untuk membangun agen AI. Menyediakan API sederhana untuk membuat agen dengan pemanggilan alat, manajemen percakapan, dan integrasi identitas Azure.
- **Microsoft Foundry Agent Service**: Platform dan layanan penerapan di Microsoft Foundry untuk agen. Menawarkan konektivitas bawaan ke layanan seperti Azure OpenAI, Azure AI Search, Bing Search, dan eksekusi kode.
 
Masih belum yakin memilih yang mana?

### Kasus Penggunaan
 
Mari kita lihat apakah kami bisa membantu dengan menjelajahi beberapa kasus penggunaan umum:
 
> T: Saya membangun aplikasi agen AI produksi dan ingin mulai dengan cepat
>

>J: Microsoft Agent Framework adalah pilihan bagus. Menyediakan API Python yang sederhana melalui `FoundryChatClient` yang memungkinkan Anda mendefinisikan agen dengan alat dan instruksi hanya dalam beberapa baris kode.

>T: Saya membutuhkan penerapan tingkat perusahaan dengan integrasi Azure seperti Search dan eksekusi kode
>
> J: Microsoft Foundry Agent Service adalah pilihan terbaik. Ini adalah layanan platform yang menyediakan kemampuan bawaan untuk berbagai model, Azure AI Search, Bing Search, dan Azure Functions. Memudahkan Anda membangun agen di Portal Foundry dan menerapkannya dalam skala besar.
 
> T: Saya masih bingung, beri saya satu pilihan saja
>
> J: Mulailah dengan Microsoft Agent Framework untuk membangun agen Anda, lalu gunakan Microsoft Foundry Agent Service saat perlu menerapkan dan menskalakan dalam produksi. Pendekatan ini memungkinkan Anda iterasi cepat pada logika agen sambil memiliki jalur jelas menuju penerapan perusahaan.
 
Mari kita ringkas perbedaan utama dalam sebuah tabel:

| Kerangka | Fokus | Konsep Inti | Kasus Penggunaan |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK agen yang disederhanakan dengan pemanggilan alat | Agen, Alat, Identitas Azure | Membangun agen AI, penggunaan alat, alur kerja multi-langkah |
| Microsoft Foundry Agent Service | Model yang fleksibel, keamanan perusahaan, Generasi kode, Pemanggilan alat | Modularitas, Kolaborasi, Orkestrasi Proses | Penyebaran agen AI yang aman, skalabel, dan fleksibel |

## Jenis agen Microsoft sekilas

Microsoft mengklasifikasikan agen berdasarkan platform, jadi kata yang sama dapat menggambarkan pilihan yang berbeda. Mulailah dengan satu pertanyaan: **siapa yang mengendalikan orkestrasi dan runtime — Microsoft atau Anda?** Orkestrasi berarti memutuskan apa yang terjadi selanjutnya: memanggil model, menggunakan alat, atau mendelegasikan pekerjaan. Runtime adalah lingkungan yang menjalankan langkah-langkah tersebut.

Pisahkan pertanyaan itu dari jenis agen berbasis perilaku di Pelajaran 01. Asisten perjalanan berbasis tujuan mungkin menggunakan beberapa platform Microsoft yang berbeda. Di sini, Anda memilih bagaimana membangunnya dan menjalankannya, bukan mengubah tujuannya. Pertama, putuskan seberapa banyak eksekusi agen yang perlu Anda miliki, lalu bandingkan opsi platform.

### Microsoft 365 Copilot

Jika pengguna Anda bekerja di Microsoft 365 Copilot, pilih antara memperluas mesin Copilot sendiri dan menghubungkan agen dengan mesin sendiri. Kedua pendekatan dapat menempatkan agen di tempat orang bekerja; perbedaan pentingnya adalah siapa yang mengendalikan model dan orkestrasinya.

| Jenis | Apa itu | Siapa yang menjalankannya | Bangun dengan |
| --- | --- | --- | --- |
| Agen deklaratif | Menambahkan instruksi, pengetahuan, dan tindakan Anda ke orkestrator dan model Copilot. Mewarisi persyaratan keamanan, kepatuhan, dan Responsible AI Microsoft 365. | Microsoft menjalankan mesin di Microsoft 365. Tidak perlu hosting agen tambahan. | Agent Builder atau Copilot Studio; Work IQ Dev Tools adalah rekomendasi saat ini untuk skenario pro-code yang didukung. |
| Agen mesin kustom | Membiarkan Anda memilih model, orkestrasi, pengetahuan, dan keterampilan untuk skenario kompleks, otonom, atau agen-ke-agen. | Mesin pilihan Anda berjalan di luar orkestrasi bawaan Copilot. Solusi kustom memerlukan hosting di luar Microsoft 365; Copilot Studio menyediakan opsi terkelola. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Jangan memilih hanya berdasarkan aplikasi tempat agen muncul. Pengalaman Teams atau Outlook tidak otomatis berarti agen deklaratif. Jika Anda membutuhkan model dan orkestrasi sendiri di balik pengalaman itu, pertimbangkan agen mesin kustom. Dengan mesin kustom, Anda juga bertanggung jawab memastikan solusi Anda memenuhi persyaratan keamanan, kepatuhan, dan Responsible AI.

### Microsoft Foundry Agent Service

Di Azure, Foundry Agent Service menawarkan pilihan serupa antara konfigurasi dan kode. Pilih agen prompt ketika instruksi, model, dan alat mendeskripsikan apa yang Anda butuhkan. Pilih agen hosted ketika aplikasi Anda perlu menyediakan kerangka kerja dan orkestrasi.

| Jenis | Apa itu | Siapa yang menjalankannya | Pilih ketika |
| --- | --- | --- | --- |
| Agen prompt | Konfigurasi versi model, instruksi, dan alat, dipanggil melalui Responses API. | Foundry menjalankan orkestrasi dan runtime. | Anda ingin jalur tercepat tanpa menyebarkan kode orkestrasi. |
| Agen prompt berbasis suara | Agen suara waktu nyata yang terhubung melalui Voice Live. | Foundry mengelola orkestrasi suara. | Anda memerlukan interaksi suara tanpa hosting orkestrasi suara. |
| Agen hosted | Kode dan kerangka kerja Anda, seperti Microsoft Agent Framework atau LangGraph, berjalan di dalam container. | Anda memiliki logika agen; Foundry menyediakan endpoint, identitas, skala, dan observabilitas. | Anda memerlukan kerangka kerja sendiri, state, middleware, atau orkestrasi multi-agen. Ini adalah jalur penyebaran untuk kode Agent Framework kursus ini. |

Memanggil Foundry tidak memerlukan agen yang disimpan. Panggil Responses API langsung jika aplikasi Anda menyediakan model, instruksi, dan alat pada setiap permintaan. Pisahkan opsi ini dari agen prompt yang disimpan: definisi agen ada di aplikasi Anda, bukan dalam resource agen Foundry versi.

> [!NOTE]
> Alur kerja deklaratif Foundry (pratinjau) dihentikan pada 1 Desember 2026. Gunakan orkestrasi berbasis kode dengan Microsoft Agent Framework sebagai gantinya. Penghentian ini tidak mempengaruhi orkestrasi berbasis kode di agen hosted. Lihat [panduan migrasi alur kerja](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — sebuah runtime, bukan jenis agen baru

Harness adalah mesin di sekitar model yang menjalankan loop agen. **Microsoft Copilot harness (pratinjau)** memutuskan langkah berikutnya saat runtime, memanggil alat, menerapkan keterampilan, bekerja dengan file di sandbox, dan mendelegasikan tugas ke subagen. Microsoft menjalankan loop dan sandbox tersebut; Anda menyediakan pengetahuan, keterampilan, dan alat.

**Di Foundry (pratinjau publik)**, diumumkan pada 28 Oktober 2026, harness adalah runtime opsional untuk agen prompt. Resource Anda tetap agen prompt, dan Anda masih memanggilnya melalui Responses API. Memilih runtime ini tidak mengubah agen Anda menjadi agen hosted.

Ini menambahkan alat file-system bawaan, shell, web-fetch, dan subagen, bersama alat MCP yang didukung dan keterampilan yang dapat digunakan ulang yang dikemas sebagai folder dengan `SKILL.md`. Setiap percakapan mendapatkan workspace sandbox terpisah. Hubungkan ide ini ke [rekayasa konteks di Pelajaran 12](../12-context-engineering/README.md): keterampilan memberi agen prosedur yang dapat digunakan ulang dan konteks pendukung untuk pekerjaannya.

**Di Copilot Studio (pratinjau)**, harness adalah alternatif untuk harness standar. Deskripsikan agen dalam bahasa alami daripada membuat topik percakapan eksplisit. Keterampilan menggantikan alat prompt, hooks menggantikan topik, dan interpreter kode sudah terpasang. Memori (pratinjau) menambahkan konteks dari interaksi sebelumnya; tinjau [Pelajaran 13](../13-agent-memory/README.md) untuk konsep memori yang mendasarinya. Membangun, menguji, mengevaluasi, dan menggunakan agen-agen ini dapat mengonsumsi Kredit Copilot melalui penagihan berbasis penggunaan.

Periksa batas pratinjau sebelum memilihnya. Di Foundry, pilih harness hanya saat membuat agen; Anda tidak bisa mengganti agen yang sudah ada, dan bring-your-own-model tidak didukung. Di Copilot Studio, Anda juga memilih saat pembuatan, tetapi dokumentasi saat ini mendukung membuat agen bertenaga harness dari agen harness standar; transfer kembali tidak didukung. Jangan menganggap kedua platform memiliki opsi migrasi yang identik. Microsoft tidak merekomendasikan pratinjau harness Foundry untuk beban kerja produksi.

### Mana yang harus saya pilih?

> Q: Agen saya berada di Teams atau Outlook, dan saya ingin Microsoft menjalankan semuanya.
>
> A: Pilih agen deklaratif menggunakan mesin Microsoft 365 Copilot.

> Q: Saya ingin agen terkelola tercepat di Azure.
>
> A: Mulai dengan agen prompt Foundry.

> Q: Agen prompt saya membutuhkan pekerjaan multi-langkah file, alat, dan keterampilan, dan pratinjau boleh.
>
> A: Pertimbangkan agen prompt dengan Microsoft Copilot harness (pratinjau).

> Q: Saya perlu kerangka kerja sendiri, state, middleware, atau orkestrasi multi-agen.
>
> A: Pilih agen hosted Foundry.

> Q: Saya membutuhkan model dan orkestrasi sendiri, tetapi pengguna bertemu agen di Microsoft 365 Copilot.
>
> A: Pilih agen mesin kustom.

Aturan praktis: **Ingin Microsoft menjalankan otak? Agen deklaratif atau prompt. Perlu memiliki otak? Agen mesin kustom atau hosted.** Di sini, "otak" berarti orkestrasi, bukan hanya pemilihan model.

### Pemeriksaan pengetahuan

**1. Apakah Microsoft Copilot harness jenis agen baru?**

<details>
<summary>Jawaban</summary>

Tidak. Ini pilihan runtime; agen prompt Foundry tetap agen prompt.
</details>

**2. Jenis agen Foundry mana yang menyebarkan kode Microsoft Agent Framework?**

<details>
<summary>Jawaban</summary>

Agen hosted.
</details>

**3. Jenis agen Microsoft 365 mana yang menggunakan orkestrator Copilot sendiri?**

<details>
<summary>Jawaban</summary>

Agen deklaratif.
</details>

## Bisakah saya mengintegrasikan alat ekosistem Azure saya yang ada secara langsung, atau apakah saya membutuhkan solusi mandiri?

Jawabannya adalah ya, Anda dapat mengintegrasikan alat ekosistem Azure yang sudah ada secara langsung terutama dengan Microsoft Foundry Agent Service, karena telah dibangun untuk bekerja mulus dengan layanan Azure lainnya. Anda bisa misalnya mengintegrasikan Bing, Azure AI Search, dan Azure Functions. Ada juga integrasi mendalam dengan Microsoft Foundry.

Microsoft Agent Framework juga terintegrasi dengan layanan Azure melalui `FoundryChatClient` dan identitas Azure, memungkinkan Anda memanggil layanan Azure langsung dari alat agen Anda.

## Contoh Kode

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Punya Pertanyaan Lebih Lanjut tentang Kerangka Agen AI?

Bergabunglah dengan [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pembelajar lain, menghadiri jam kantor, dan mendapatkan jawaban atas pertanyaan AI Agents Anda.

## Referensi

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Ikhtisar Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Bandingkan agen deklaratif dan mesin kustom Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Ikhtisar Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Agen prompt di Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Gunakan Microsoft Copilot harness dengan agen prompt (pratinjau)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Pengumuman Microsoft Copilot harness di Foundry (28 Oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness di Copilot Studio (pratinjau)</a>

## Pelajaran Sebelumnya

[Pengenalan Agen AI dan Kasus Penggunaan Agen](../01-intro-to-ai-agents/README.md)

## Pelajaran Berikutnya

[Memahami Pola Desain Agentic](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->