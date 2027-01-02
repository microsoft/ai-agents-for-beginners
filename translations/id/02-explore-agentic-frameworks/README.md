[![Menjelajahi Kerangka Kerja Agen AI](../../../translated_images/id/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(Klik gambar di atas untuk melihat video pelajaran ini)_

# Jelajahi Kerangka Kerja Agen AI

Kerangka kerja agen AI adalah platform perangkat lunak yang dirancang untuk menyederhanakan pembuatan, penerapan, dan pengelolaan agen AI. Kerangka kerja ini menyediakan komponen, abstraksi, dan alat siap pakai bagi pengembang untuk memperlancar pengembangan sistem AI yang kompleks.

Kerangka kerja ini membantu pengembang berfokus pada aspek unik aplikasi mereka dengan menyediakan pendekatan standar untuk mengatasi tantangan umum dalam pengembangan agen AI. Kerangka kerja ini meningkatkan skalabilitas, aksesibilitas, dan efisiensi dalam membangun sistem AI.

## Pendahuluan 

Pelajaran ini akan membahas:

- Apa itu Kerangka Kerja Agen AI dan apa yang dapat dicapai pengembang dengannya?
- Bagaimana tim dapat menggunakannya untuk membuat prototipe, melakukan iterasi, dan meningkatkan kemampuan agen dengan cepat?
- Apa perbedaan antara kerangka kerja dan alat yang dibuat oleh Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> dan <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- Dapatkah saya mengintegrasikan alat ekosistem Azure yang sudah ada secara langsung, atau apakah saya memerlukan solusi mandiri?
- Apa itu Microsoft Foundry Agent Service dan bagaimana layanan ini membantu saya?
- Jenis agen Microsoft mana yang sesuai dengan kebutuhan Anda, dan bagaimana harness Microsoft Copilot (pratinjau) mengubah runtime?

## Tujuan pembelajaran

Tujuan pelajaran ini adalah membantu Anda memahami:

- Peran Kerangka Kerja Agen AI dalam pengembangan AI.
- Cara memanfaatkan Kerangka Kerja Agen AI untuk membangun agen cerdas.
- Kemampuan utama yang dimungkinkan oleh Kerangka Kerja Agen AI.
- Perbedaan antara Microsoft Agent Framework dan Microsoft Foundry Agent Service.
- Cara memilih jenis agen Microsoft berdasarkan pihak yang memiliki orkestrasi dan runtime, serta membedakan jenis agen dari harness Microsoft Copilot (pratinjau).

## Apa itu Kerangka Kerja Agen AI dan apa yang dapat dilakukan pengembang dengannya?

Kerangka Kerja AI tradisional dapat membantu Anda mengintegrasikan AI ke dalam aplikasi dan meningkatkan kualitas aplikasi tersebut dengan cara berikut:

- **Personalisasi**: AI dapat menganalisis perilaku dan preferensi pengguna untuk memberikan rekomendasi, konten, dan pengalaman yang dipersonalisasi.
Contoh: Layanan streaming seperti Netflix menggunakan AI untuk menyarankan film dan acara berdasarkan riwayat tontonan, sehingga meningkatkan keterlibatan dan kepuasan pengguna.
- **Otomatisasi dan Efisiensi**: AI dapat mengotomatiskan tugas berulang, menyederhanakan alur kerja, dan meningkatkan efisiensi operasional.
Contoh: Aplikasi layanan pelanggan menggunakan chatbot berbasis AI untuk menangani pertanyaan umum, mengurangi waktu respons, dan memberikan waktu bagi agen manusia untuk menangani masalah yang lebih kompleks.
- **Pengalaman Pengguna yang Lebih Baik**: AI dapat meningkatkan pengalaman pengguna secara keseluruhan dengan menyediakan fitur cerdas seperti pengenalan suara, pemrosesan bahasa alami, dan teks prediktif.
Contoh: Asisten virtual seperti Siri dan Google Assistant menggunakan AI untuk memahami dan merespons perintah suara, sehingga pengguna dapat berinteraksi dengan perangkat mereka dengan lebih mudah.

### Kedengarannya bagus, bukan? Lalu, mengapa kita memerlukan Kerangka Kerja Agen AI?

Kerangka Kerja Agen AI menawarkan lebih dari sekadar kerangka kerja AI. Kerangka kerja ini dirancang untuk memungkinkan pembuatan agen cerdas yang dapat berinteraksi dengan pengguna, agen lain, dan lingkungan untuk mencapai tujuan tertentu. Agen ini dapat berperilaku secara otonom, mengambil keputusan, dan beradaptasi dengan kondisi yang berubah. Mari kita lihat beberapa kemampuan utama yang dimungkinkan oleh Kerangka Kerja Agen AI:

- **Kolaborasi dan Koordinasi Agen**: Memungkinkan pembuatan beberapa agen AI yang dapat bekerja sama, berkomunikasi, dan berkoordinasi untuk menyelesaikan tugas yang kompleks.
- **Otomatisasi dan Pengelolaan Tugas**: Menyediakan mekanisme untuk mengotomatiskan alur kerja multi-langkah, mendelegasikan tugas, dan mengelola tugas secara dinamis di antara agen.
- **Pemahaman Kontekstual dan Adaptasi**: Membekali agen dengan kemampuan untuk memahami konteks, beradaptasi dengan lingkungan yang berubah, dan mengambil keputusan berdasarkan informasi waktu nyata.

Singkatnya, agen memungkinkan Anda melakukan lebih banyak hal, meningkatkan otomatisasi ke tingkat berikutnya, dan menciptakan sistem yang lebih cerdas yang dapat beradaptasi serta belajar dari lingkungannya.

## Bagaimana cara membuat prototipe, melakukan iterasi, dan meningkatkan kemampuan agen dengan cepat?

Lanskap ini berkembang pesat, tetapi ada beberapa hal yang umum di sebagian besar Kerangka Kerja Agen AI yang dapat membantu Anda membuat prototipe dan melakukan iterasi dengan cepat, yaitu komponen modular, alat kolaboratif, dan pembelajaran waktu nyata. Mari kita bahas:

- **Gunakan Komponen Modular**: SDK AI menawarkan komponen siap pakai seperti konektor AI dan Memori, pemanggilan fungsi menggunakan bahasa alami atau plugin kode, templat prompt, dan lainnya.
- **Manfaatkan Alat Kolaboratif**: Rancang agen dengan peran dan tugas khusus agar mereka dapat menguji dan menyempurnakan alur kerja kolaboratif.
- **Belajar Secara Waktu Nyata**: Terapkan lingkaran umpan balik agar agen belajar dari interaksi dan menyesuaikan perilakunya secara dinamis.

### Gunakan Komponen Modular

SDK seperti Microsoft Agent Framework menawarkan komponen siap pakai seperti konektor AI, definisi alat, dan pengelolaan agen.

**Cara tim dapat menggunakannya**: Tim dapat dengan cepat merangkai komponen ini untuk membuat prototipe yang berfungsi tanpa memulai dari awal, sehingga memungkinkan eksperimen dan iterasi yang cepat.

**Cara kerjanya dalam praktik**: Anda dapat menggunakan parser siap pakai untuk mengekstrak informasi dari masukan pengguna, modul memori untuk menyimpan dan mengambil data, serta pembuat prompt untuk berinteraksi dengan pengguna, tanpa harus membangun komponen tersebut dari awal.

**Contoh kode**. Mari kita lihat contoh penggunaan Microsoft Agent Framework dengan `FoundryChatClient` agar model merespons masukan pengguna dengan pemanggilan alat:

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

Contoh ini menunjukkan cara memanfaatkan parser siap pakai untuk mengekstrak informasi penting dari masukan pengguna, seperti asal, tujuan, dan tanggal permintaan pemesanan penerbangan. Pendekatan modular ini memungkinkan Anda berfokus pada logika tingkat tinggi.

### Manfaatkan Alat Kolaboratif

Kerangka kerja seperti Microsoft Agent Framework memfasilitasi pembuatan beberapa agen yang dapat bekerja sama.

**Cara tim dapat menggunakannya**: Tim dapat merancang agen dengan peran dan tugas khusus agar mereka dapat menguji dan menyempurnakan alur kerja kolaboratif serta meningkatkan efisiensi sistem secara keseluruhan.

**Cara kerjanya dalam praktik**: Anda dapat membuat tim agen yang setiap anggotanya memiliki fungsi khusus, seperti pengambilan data, analisis, atau pengambilan keputusan. Agen-agen ini dapat berkomunikasi dan berbagi informasi untuk mencapai tujuan bersama, seperti menjawab pertanyaan pengguna atau menyelesaikan tugas.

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

Kode sebelumnya menunjukkan cara membuat tugas yang melibatkan beberapa agen yang bekerja sama untuk menganalisis data. Setiap agen menjalankan fungsi tertentu, dan tugas diselesaikan dengan mengoordinasikan para agen untuk mencapai hasil yang diinginkan. Dengan membuat agen khusus yang memiliki peran spesifik, Anda dapat meningkatkan efisiensi dan kinerja tugas.

### Belajar Secara Waktu Nyata

Kerangka kerja canggih menyediakan kemampuan untuk memahami konteks dan beradaptasi secara waktu nyata.

**Cara tim dapat menggunakannya**: Tim dapat menerapkan lingkaran umpan balik agar agen belajar dari interaksi dan menyesuaikan perilakunya secara dinamis, sehingga kemampuan mereka terus meningkat dan berkembang.

**Cara kerjanya dalam praktik**: Agen dapat menganalisis umpan balik pengguna, data lingkungan, dan hasil tugas untuk memperbarui basis pengetahuan, menyesuaikan algoritme pengambilan keputusan, dan meningkatkan kinerja seiring waktu. Proses pembelajaran iteratif ini memungkinkan agen beradaptasi dengan perubahan kondisi dan preferensi pengguna, sehingga meningkatkan efektivitas sistem secara keseluruhan.

## Apa perbedaan antara Microsoft Agent Framework dan Microsoft Foundry Agent Service?

Ada banyak cara untuk membandingkan pendekatan ini, tetapi mari kita lihat beberapa perbedaan utama dalam desain, kemampuan, dan sasaran penggunaannya:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework menyediakan SDK untuk membangun agen dan alur kerja multi-agen. `FoundryChatClient` menghubungkan aplikasi Anda ke deployment model di proyek Foundry; layanan ini tidak membuat atau menerbitkan agen yang dikelola Foundry. Kode dan alat berjalan dalam proses pemanggil, sedangkan identitas Azure menyediakan akses tanpa kunci.

**Kasus Penggunaan**: Membangun agen AI siap produksi dengan penggunaan alat, alur kerja multi-langkah, dan skenario integrasi perusahaan.

Berikut beberapa konsep inti penting dalam Microsoft Agent Framework:

- **Agen**. `FoundryChatClient` adalah klien model. Pemanggilan `provider.as_agent()` membuat agen Agent Framework di aplikasi Anda, yang dikonfigurasi dengan nama, instruksi, dan alat. Agen dapat:
  - **Memproses pesan pengguna** dan menghasilkan respons menggunakan deployment model di proyek Foundry Anda.
  - **Memanggil alat** secara otomatis berdasarkan konteks percakapan.
  - **Melanjutkan percakapan** saat aplikasi Anda menggunakan kembali thread yang sama.

  Berikut cuplikan kode yang menunjukkan cara membuat agen:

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

- **Alat**. Kerangka kerja ini mendukung pendefinisian alat sebagai fungsi Python yang dapat dipanggil agen secara otomatis. Alat didaftarkan saat agen dibuat:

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

- **Koordinasi Multi-Agen**. Anda dapat membuat beberapa agen dengan spesialisasi yang berbeda dan mengoordinasikan pekerjaan mereka:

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

- **Integrasi Identitas Azure**. Kerangka kerja ini menggunakan `AzureCliCredential` (atau `DefaultAzureCredential`) untuk autentikasi yang aman dan tanpa kunci, sehingga tidak perlu mengelola kunci API secara langsung.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (sebelumnya Azure AI Agent Service) adalah platform terkelola untuk membangun, menerapkan, dan menskalakan agen. Layanan ini mendukung agen prompt, agen prompt berbasis suara, dan agen yang di-host, dengan model dan alat yang didukung dari Microsoft Foundry.

Foundry menyediakan identitas, penskalaan, dan observabilitas. Pilihan jenis agen menentukan apakah Foundry mengelola orkestrasi atau menjalankan kode agen Anda sendiri.

Notebook Python utama menjalankan agen di kernel Anda dan mengirim permintaan ke Responses API proyek. Untuk menjalankan agen di Foundry, buat agen prompt terkelola atau deploy kode kerangka kerja Anda sebagai agen yang di-host.

### Buat agen prompt terkelola

Tidak seperti `provider.as_agent()`, `project.agents.create_version()` opsi ini menyimpan definisi berversi di proyek Anda. Contoh ini menggunakan konfigurasi dari [Penyiapan Kursus](../00-course-setup/README.md). Contoh ini mengajukan dua pertanyaan kepada asisten menu dalam percakapan yang sama, lalu menghapus percakapan dan versi yang dibuatnya.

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

### Buat agen prompt dengan harness Microsoft Copilot (pratinjau)

Harness ini adalah runtime opsional untuk **agen prompt baru**, bukan jenis agen lain. Jalankan [contoh pembuatan dan pemanggilan harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) dari direktori root repositori setelah menyelesaikan [Penyiapan Kursus](../00-course-setup/README.md). Contoh ini menggunakan endpoint proyek dan deployment model di `.env`, membuat agen prompt dengan nama unik, memanggilnya melalui klien Responses yang dibatasi pada agen, lalu menghapus percakapan dan agen.

Contoh ini meminta harness membuat dan membaca rencana perjalanan fiktif di ruang kerja terisolasinya. Alat ruang kerja bawaan diaktifkan secara default, tetapi ketersediaan model dan alat bergantung pada wilayah proyek dan kebijakan layanan. Proyek memerlukan **Foundry User**, dan model harus mendukung penalaran serta pemanggilan alat di wilayah yang mendukung harness. Fitur pratinjau dapat berubah, dan Microsoft tidak merekomendasikan pratinjau harness Foundry untuk produksi. Harness memerlukan percakapan eksplisit dan endpoint yang dibatasi pada agen; jangan menggantinya dengan endpoint Responses tingkat proyek atau `previous_response_id`.

### Deploy agen yang di-host

Agen yang di-host menjalankan kode kerangka kerja Anda di Foundry. Tidak seperti contoh agen prompt di atas, jalur ini mengemas dan men-deploy kode aplikasi serta memerlukan peran **Foundry Project Manager** , proyek yang kompatibel/, dan prasyarat agen yang di-host seperti Application Insights. Ikuti [panduan memulai cepat agen yang di-host](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) dan [contoh Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) untuk alur kerja menyeluruh terkini yang mencakup pembuatan, deployment, pemanggilan, dan pembersihan.

Yang sudah ada [host LangGraph Responses Pelajaran 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) menunjukkan cara kode kerangka kerja melayani protokol Responses secara lokal; dengan sendirinya, ini bukan deployment Foundry. Lihat [Pelajaran 16](../16-deploying-scalable-agents/README.md) untuk pola deployment produksi.

### Konsep inti

- **Versi agen**: model, instruksi, dan alat yang disimpan di Foundry. Dengan merujuk agen menggunakan namanya, layanan dapat menggunakan definisi tersebut pada setiap giliran.
- **Percakapan**: riwayat sisi layanan yang digunakan bersama oleh kedua pemanggilan. Menggunakan kembali ID-nya memungkinkan asisten menu memahami apa yang dimaksud dengan “itu”.
- **Respons**: hasil dari satu giliran, yang dapat mencakup teks dan pemanggilan alat. Baca `output_text` untuk mendapatkan jawaban teks.

Lihat [panduan memulai cepat agen prompt Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) untuk siklus hidup layanan dan contoh dalam bahasa lain.

**Kasus Penggunaan**: Microsoft Foundry Agent Service dirancang untuk aplikasi perusahaan yang memerlukan deployment agen AI yang aman, skalabel, dan fleksibel.

## Apa perbedaan antara pendekatan ini?
 
Memang ada beberapa tumpang tindih, tetapi terdapat perbedaan utama dalam desain, kemampuan, dan sasaran penggunaannya:
 
- **Microsoft Agent Framework (MAF)**: Merupakan SDK siap produksi untuk membangun agen AI. SDK ini menyediakan API yang ringkas untuk membuat agen dengan pemanggilan alat, pengelolaan percakapan, dan integrasi identitas Azure.
- **Microsoft Foundry Agent Service**: Merupakan platform dan layanan deployment agen di Microsoft Foundry. Layanan ini menawarkan konektivitas bawaan ke layanan seperti Azure OpenAI, Azure AI Search, Bing Search, dan eksekusi kode.
 
Masih belum yakin mana yang harus dipilih?

### Kasus Penggunaan
 
Mari kita lihat apakah kita dapat membantu dengan membahas beberapa kasus penggunaan umum:
 
> T: Saya sedang membangun aplikasi agen AI produksi dan ingin memulai dengan cepat
>

>J: Microsoft Agent Framework adalah pilihan yang bagus. Framework ini menyediakan API sederhana bergaya Python melalui `FoundryChatClient` yang memungkinkan Anda mendefinisikan agen dengan alat dan instruksi hanya dalam beberapa baris kode.

>T: Saya memerlukan deployment tingkat perusahaan dengan integrasi Azure seperti Search dan eksekusi kode
>
> A: Microsoft Foundry Agent Service adalah pilihan yang paling sesuai. Ini adalah layanan platform yang menyediakan kemampuan bawaan untuk berbagai model, Azure AI Search, Bing Search, dan Azure Functions. Layanan ini memudahkan Anda membangun agen di Foundry Portal dan menerapkannya dalam skala besar.
 
> T: Saya masih bingung, berikan satu pilihan saja
>
> A: Mulailah dengan Microsoft Agent Framework untuk membangun agen, lalu gunakan Microsoft Foundry Agent Service saat Anda perlu menerapkan dan menskalakannya di lingkungan produksi. Pendekatan ini memungkinkan Anda mengiterasi logika agen dengan cepat sekaligus memiliki jalur yang jelas menuju penerapan di perusahaan.
 
Mari rangkum perbedaan utamanya dalam tabel:

| Framework | Fokus | Konsep Inti | Kasus Penggunaan |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK agen yang ringkas dengan pemanggilan alat | Agen, Alat, Azure Identity | Membangun agen AI, penggunaan alat, alur kerja multi-langkah |
| Microsoft Foundry Agent Service | Model yang fleksibel, keamanan perusahaan, pembuatan kode, pemanggilan alat | Modularitas, Kolaborasi, Orkestrasi Proses | Penerapan agen AI yang aman, skalabel, dan fleksibel |

## Sekilas tentang jenis agen Microsoft

Microsoft mengklasifikasikan agen berdasarkan platform, sehingga kata yang sama dapat merujuk pada pilihan yang berbeda. Mulailah dengan satu pertanyaan: **siapa yang mengelola orkestrasi dan runtime — Microsoft atau Anda?** Orkestrasi berarti menentukan tindakan berikutnya: memanggil model, menggunakan alat, atau mendelegasikan pekerjaan. Runtime adalah lingkungan yang menjalankan langkah-langkah tersebut.

Pisahkan pertanyaan itu dari jenis agen berdasarkan perilaku di Pelajaran 01. Asisten perjalanan berbasis tujuan dapat menggunakan beberapa platform Microsoft yang berbeda. Di sini, Anda memilih cara membangun dan menjalankannya, bukan mengubah tujuannya. Pertama, tentukan seberapa besar kendali atas eksekusi agen yang ingin Anda miliki, lalu bandingkan pilihan platformnya.

### Microsoft 365 Copilot

Jika pengguna Anda bekerja di Microsoft 365 Copilot, pilih antara memperluas mesin Copilot sendiri atau menghubungkan agen yang memiliki mesinnya sendiri. Kedua pendekatan dapat menghadirkan agen di tempat orang bekerja; perbedaan pentingnya adalah siapa yang mengendalikan model dan orkestrasi agen.

| Jenis | Definisi | Pihak yang menjalankan | Dibangun dengan |
| --- | --- | --- | --- |
| Agen deklaratif | Menambahkan instruksi, pengetahuan, dan tindakan Anda ke orkestrator dan model Copilot. Mewarisi persyaratan keamanan, kepatuhan, dan Responsible AI Microsoft 365. | Microsoft menjalankan mesinnya di Microsoft 365. Tidak memerlukan hosting agen tambahan. | Agent Builder atau Copilot Studio; Work IQ Dev Tools saat ini direkomendasikan untuk skenario pro-code yang didukung. |
| Agen mesin kustom | Memungkinkan Anda memilih model, orkestrasi, pengetahuan, dan keterampilan untuk skenario yang kompleks, otonom, atau antarg-agen. | Mesin pilihan Anda berjalan di luar orkestrasi bawaan Copilot. Solusi kustom memerlukan hosting di luar Microsoft 365; Copilot Studio menyediakan opsi terkelola. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

Jangan memilih hanya berdasarkan aplikasi tempat agen muncul. Pengalaman di Teams atau Outlook tidak serta-merta berarti agen deklaratif. Jika Anda memerlukan model dan orkestrasi sendiri di balik pengalaman tersebut, pertimbangkan agen mesin kustom. Dengan mesin kustom, Anda juga bertanggung jawab memastikan solusi memenuhi persyaratan keamanan, kepatuhan, dan Responsible AI.

### Microsoft Foundry Agent Service

Di Azure, Foundry Agent Service menawarkan pilihan serupa antara konfigurasi dan kode. Pilih prompt agent jika instruksi, model, dan alat sudah menggambarkan kebutuhan Anda. Pilih hosted agent jika aplikasi Anda perlu menyediakan framework dan orkestrasi.

| Jenis | Definisi | Pihak yang menjalankan | Pilih jika |
| --- | --- | --- | --- |
| Prompt agent | Konfigurasi model, instruksi, dan alat yang diberi versi, dipanggil melalui Responses API. | Foundry menjalankan orkestrasi dan runtime. | Anda menginginkan cara tercepat tanpa menerapkan kode orkestrasi. |
| Prompt agent dengan Microsoft Copilot harness (pratinjau) | Jenis prompt agent yang sama, dengan runtime harness terkelola opsional. | Foundry menjalankan harness dan ruang kerjanya yang terisolasi. | Anda memerlukan pekerjaan multi-langkah yang didukung untuk file, alat, atau keterampilan, dan menerima keterbatasan pratinjau. |
| Prompt agent berbasis suara | Agen suara real-time yang terhubung melalui Voice Live. | Foundry mengelola orkestrasi suara. | Anda memerlukan interaksi lisan tanpa menghosting orkestrasi suara. |
| Hosted agent | Kode dan framework Anda, seperti Microsoft Agent Framework atau LangGraph, yang berjalan dalam kontainer. | Anda memiliki kendali atas logika agen; Foundry menyediakan endpoint, identitas, penskalaan, dan observabilitas. | Anda memerlukan framework, status, middleware, atau orkestrasi multi-agen sendiri. Ini adalah jalur penerapan untuk kode Agent Framework dalam kursus ini. |

Memanggil Foundry tidak mengharuskan Anda memiliki agen tersimpan. Panggil Responses API secara langsung jika aplikasi Anda menyediakan model, instruksi, dan alat pada setiap permintaan. Bedakan opsi ini dari prompt agent tersimpan: definisi agen berada di aplikasi Anda, bukan di sumber daya agen Foundry yang diberi versi.

> [!NOTE]
> Alur kerja deklaratif Foundry (pratinjau) dihentikan pada 1 Desember 2026. Sebagai gantinya, gunakan orkestrasi berbasis kode dengan Microsoft Agent Framework. Penghentian ini tidak memengaruhi orkestrasi berbasis kode di hosted agent. Lihat [panduan migrasi alur kerja](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — runtime, bukan jenis agen baru

Harness adalah mesin di sekitar model yang menjalankan siklus agen. **Microsoft Copilot harness (pratinjau)** menentukan langkah berikutnya saat runtime, memanggil alat, menerapkan keterampilan, bekerja dengan file dalam sandbox, dan mendelegasikan tugas kepada subagen. Microsoft menjalankan siklus dan sandbox tersebut; Anda menyediakan pengetahuan, keterampilan, dan alat.

**Di Foundry (pratinjau publik)**, yang diumumkan pada 28 Oktober 2026, harness merupakan runtime opsional untuk prompt agent. Sumber daya Anda tetap berupa prompt agent, dan Anda tetap memanggilnya melalui Responses API. Memilih runtime ini tidak mengubah agen Anda menjadi hosted agent.

Harness ini menambahkan alat bawaan untuk sistem file, shell, pengambilan web, dan subagen, selain alat MCP yang didukung serta keterampilan yang dapat digunakan ulang dan dikemas sebagai folder dengan `SKILL.md`. Setiap percakapan mendapatkan ruang kerja terpisah yang terisolasi di sandbox. Hubungkan konsep ini dengan [rekayasa konteks di Pelajaran 12](../12-context-engineering/README.md): keterampilan menyediakan prosedur yang dapat digunakan ulang oleh agen beserta konteks pendukung untuk pekerjaannya.

**Di Copilot Studio (pratinjau)**, harness merupakan alternatif dari harness standar. Jelaskan agen dalam bahasa alami alih-alih menulis topik percakapan secara eksplisit. Keterampilan menggantikan alat prompt, hooks menggantikan topik, dan code interpreter sudah tersedia secara bawaan. Memori (pratinjau) menambahkan konteks dari interaksi sebelumnya; tinjau [Pelajaran 13](../13-agent-memory/README.md) untuk memahami konsep dasar memori. Membangun, menguji, mengevaluasi, dan menggunakan agen ini dapat menghabiskan Copilot Credits melalui penagihan berbasis penggunaan.

Periksa batasan pratinjau sebelum memilihnya. Di Foundry, pilih harness hanya saat membuat agen; Anda tidak dapat mengganti harness untuk agen yang sudah ada, dan model bawa sendiri tidak didukung. Di Copilot Studio, Anda juga memilihnya saat pembuatan, tetapi dokumentasi saat ini mendukung pembuatan agen bertenaga harness dari agen dengan harness standar; migrasi kembali tidak didukung. Jangan berasumsi bahwa kedua platform memiliki opsi migrasi yang sama. Microsoft tidak merekomendasikan pratinjau Foundry harness untuk beban kerja produksi.

### Mana yang sebaiknya saya pilih?

> T: Agen saya berada di Teams atau Outlook, dan saya ingin Microsoft menjalankan semuanya.
>
> A: Pilih agen deklaratif yang menggunakan mesin Microsoft 365 Copilot.

> T: Saya menginginkan agen Azure dengan tata kelola yang siap digunakan secepat mungkin.
>
> A: Mulailah dengan prompt agent Foundry.

> T: Prompt agent saya memerlukan pekerjaan multi-langkah dengan file, alat, dan keterampilan, dan pratinjau tidak masalah.
>
> A: Pertimbangkan prompt agent dengan Microsoft Copilot harness (pratinjau).

> T: Saya memerlukan framework, status, middleware, atau orkestrasi multi-agen sendiri.
>
> A: Pilih hosted agent Foundry.

> T: Saya memerlukan model dan orkestrasi sendiri, tetapi pengguna mengakses agen melalui Microsoft 365 Copilot.
>
> A: Pilih agen mesin kustom.

Aturan praktis: **Ingin Microsoft menjalankan otaknya? Pilih agen deklaratif atau prompt agent. Perlu mengendalikan otaknya sendiri? Pilih agen mesin kustom atau hosted agent.** Di sini, "otak" berarti orkestrasi, bukan hanya pemilihan model.

### Uji pemahaman

**1. Apakah Microsoft Copilot harness merupakan jenis agen baru?**

<details>
<summary>Jawaban</summary>

Tidak. Ini adalah pilihan runtime; prompt agent Foundry tetap berupa prompt agent.
</details>

**2. Jenis agen Foundry mana yang menerapkan kode Microsoft Agent Framework?**

<details>
<summary>Jawaban</summary>

Hosted agent.
</details>

**3. Jenis agen Microsoft 365 mana yang menggunakan orkestrator Copilot sendiri?**

<details>
<summary>Jawaban</summary>

Agen deklaratif.
</details>

## Bisakah saya mengintegrasikan alat ekosistem Azure yang sudah ada secara langsung, atau apakah saya memerlukan solusi mandiri?

Jawabannya ya, Anda dapat mengintegrasikan alat ekosistem Azure yang sudah ada secara langsung, terutama dengan Microsoft Foundry Agent Service karena layanan ini dirancang agar dapat bekerja dengan lancar bersama layanan Azure lainnya. Misalnya, Anda dapat mengintegrasikan Bing, Azure AI Search, dan Azure Functions. Layanan ini juga terintegrasi erat dengan Microsoft Foundry.

Microsoft Agent Framework juga terintegrasi dengan layanan Azure melalui `FoundryChatClient` dan Azure identity, sehingga Anda dapat memanggil layanan Azure secara langsung dari alat agen Anda.

## Kode Contoh

Untuk notebook Foundry, selesaikan [penyiapan kursus dan pemeriksaan masuk](../00-course-setup/README.md#verify-your-setup). Notebook Azure OpenAI terpisah memanggil model secara langsung; keberhasilan menjalankannya tidak memeriksa akses ke proyek Foundry Anda.

- Latihan portal: [Buat agen di Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Buat dan panggil prompt agent Foundry dengan Copilot harness (pratinjau)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Terapkan agen Agent Framework yang dihosting](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## Masih Punya Pertanyaan tentang Framework Agen AI?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan pelajar lain, mengikuti sesi konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Referensi

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Gambaran umum Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Membandingkan agen deklaratif dan agen mesin kustom Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Gambaran umum Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Prompt agent di Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Menerapkan hosted agent</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Contoh hosted agent Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Menggunakan Microsoft Copilot harness dengan prompt agent (pratinjau)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Pengumuman Microsoft Copilot harness di Foundry (28 Oktober 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness di Copilot Studio (pratinjau)</a>

## Pelajaran Sebelumnya

[Pengantar Agen AI dan Kasus Penggunaan Agen](../01-intro-to-ai-agents/README.md)

## Pelajaran Berikutnya

[Memahami Pola Desain Agentik](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->