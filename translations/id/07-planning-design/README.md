[![Pola Desain Perencanaan](../../../translated_images/id/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Klik gambar di atas untuk menonton video pelajaran ini)_

# Desain Perencanaan

## Pendahuluan

Pelajaran ini akan membahas

* Menetapkan tujuan keseluruhan yang jelas dan memecah tugas kompleks menjadi tugas-tugas yang dapat dikelola.
* Memanfaatkan keluaran terstruktur untuk menghasilkan respons yang lebih andal dan dapat dibaca mesin.
* Menerapkan pendekatan berbasis peristiwa untuk menangani tugas dinamis dan masukan tak terduga.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan memahami:

* Mengidentifikasi dan menetapkan tujuan keseluruhan bagi agen AI, serta memastikan agen memahami dengan jelas hal yang perlu dicapai.
* Menguraikan tugas kompleks menjadi subtugas yang dapat dikelola dan menyusunnya dalam urutan yang logis.
* Membekali agen dengan alat yang tepat (misalnya, alat pencarian atau analitik data), menentukan kapan dan bagaimana alat tersebut digunakan, serta menangani situasi tak terduga yang muncul.
* Mengevaluasi hasil subtugas, mengukur kinerja, dan mengulangi tindakan untuk meningkatkan keluaran akhir.

## Menetapkan Tujuan Keseluruhan dan Memecah Tugas

![Menetapkan Tujuan dan Tugas](../../../translated_images/id/defining-goals-tasks.d70439e19e37c47a.webp)

Sebagian besar tugas di dunia nyata terlalu rumit untuk diselesaikan dalam satu langkah. Agen AI memerlukan tujuan ringkas untuk memandu perencanaan dan tindakannya. Sebagai contoh, pertimbangkan tujuan berikut:

    "Generate a 3-day travel itinerary."

Meskipun mudah dinyatakan, tujuan tersebut tetap perlu disempurnakan. Semakin jelas tujuannya, semakin baik agen (dan kolaborator manusia mana pun) dapat berfokus untuk mencapai hasil yang tepat, seperti membuat rencana perjalanan komprehensif yang mencakup pilihan penerbangan, rekomendasi hotel, dan saran aktivitas.

### Dekomposisi Tugas

Tugas besar atau rumit menjadi lebih mudah dikelola ketika dipecah menjadi subtugas yang lebih kecil dan berorientasi pada tujuan.
Untuk contoh rencana perjalanan, Anda dapat menguraikan tujuan tersebut menjadi:

* Pemesanan Penerbangan
* Pemesanan Hotel
* Penyewaan Mobil
* Personalisasi

Setiap subtugas kemudian dapat ditangani oleh agen atau proses khusus. Satu agen mungkin berfokus mencari penawaran penerbangan terbaik, agen lain berfokus pada pemesanan hotel, dan seterusnya. Agen koordinator atau “hilir” kemudian dapat menyatukan hasil-hasil ini menjadi satu rencana perjalanan yang koheren untuk pengguna akhir.

Pendekatan modular ini juga memungkinkan peningkatan bertahap. Misalnya, Anda dapat menambahkan agen khusus untuk Rekomendasi Makanan atau Saran Aktivitas Lokal dan menyempurnakan rencana perjalanan dari waktu ke waktu.

### Keluaran terstruktur

Model Bahasa Besar (LLM) dapat menghasilkan keluaran terstruktur (misalnya, JSON) yang lebih mudah diuraikan dan diproses oleh agen atau layanan hilir. Hal ini sangat berguna dalam konteks multi-agen, ketika tugas-tugas ini dapat dijalankan setelah keluaran perencanaan diterima.

Cuplikan Python berikut menunjukkan agen perencanaan sederhana yang menguraikan tujuan menjadi subtugas dan menghasilkan rencana terstruktur:

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### Agen Perencanaan dengan Orkestrasi Multi-Agen

Dalam contoh ini, Agen Semantic Router menerima permintaan pengguna (misalnya, "Saya memerlukan rencana hotel untuk perjalanan saya.").

Selanjutnya, perencana:

* Menerima Rencana Hotel: Perencana menerima pesan pengguna dan, berdasarkan prompt sistem (termasuk detail agen yang tersedia), menghasilkan rencana perjalanan terstruktur.
* Mencantumkan Agen dan Alatnya: Registri agen menyimpan daftar agen (misalnya, untuk penerbangan, hotel, penyewaan mobil, dan aktivitas) beserta fungsi atau alat yang mereka sediakan.
* Meneruskan Rencana ke Agen Terkait: Bergantung pada jumlah subtugas, perencana mengirimkan pesan secara langsung ke agen khusus (untuk skenario dengan satu tugas) atau berkoordinasi melalui manajer obrolan grup untuk kolaborasi multi-agen.
* Merangkum Hasil: Terakhir, perencana merangkum rencana yang dihasilkan agar lebih jelas.
Contoh kode Python berikut menunjukkan langkah-langkah ini:

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

Berikut adalah keluaran dari kode sebelumnya, yang kemudian dapat Anda gunakan untuk meneruskan keluaran terstruktur ini ke `assigned_agent` dan merangkum rencana perjalanan bagi pengguna akhir.

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

Selesaikan [penyiapan notebook Foundry](../00-course-setup/README.md#verify-your-setup), lalu jalankan [notebook perencanaan](./code_samples/07-python-agent-framework.ipynb). Alat pemesanannya disimulasikan; kredensial layanan perjalanan tidak diperlukan.

### Perencanaan Iteratif

Beberapa tugas memerlukan proses bolak-balik atau perencanaan ulang, ketika hasil dari satu subtugas memengaruhi subtugas berikutnya. Misalnya, jika agen menemukan format data yang tidak terduga saat memesan penerbangan, agen mungkin perlu menyesuaikan strateginya sebelum melanjutkan ke pemesanan hotel.

Selain itu, umpan balik pengguna (misalnya, seseorang memutuskan bahwa ia lebih memilih penerbangan yang lebih awal) dapat memicu perencanaan ulang sebagian. Pendekatan dinamis dan iteratif ini memastikan solusi akhir selaras dengan batasan dunia nyata dan preferensi pengguna yang terus berkembang.

misalnya, contoh kode

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

Untuk perencanaan yang lebih menyeluruh, lihat <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Artikel Blog</a> Magnetic One untuk menyelesaikan tugas kompleks.

## Ringkasan

Dalam artikel ini, kita telah melihat contoh cara membuat perencana yang dapat memilih agen yang tersedia dan telah ditentukan secara dinamis. Keluaran perencana menguraikan tugas dan menetapkan agen agar tugas tersebut dapat dijalankan. Agen diasumsikan memiliki akses ke fungsi/alat yang diperlukan untuk menjalankan tugas. Selain agen, Anda dapat menyertakan pola lain seperti refleksi, peringkas, dan obrolan round robin untuk penyesuaian lebih lanjut.

## Sumber Daya Tambahan

Magentic One - Sistem multi-agen serbaguna untuk menyelesaikan tugas kompleks yang telah mencapai hasil mengesankan pada berbagai tolok ukur agen yang menantang. Referensi: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Dalam implementasi ini, orkestrator membuat rencana khusus tugas dan mendelegasikan tugas tersebut kepada agen yang tersedia. Selain perencanaan, orkestrator juga menggunakan mekanisme pelacakan untuk memantau kemajuan tugas dan merencanakan ulang sesuai kebutuhan.

### Masih Punya Pertanyaan tentang Pola Desain Perencanaan?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan pelajar lain, mengikuti sesi konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Pelajaran Sebelumnya

[Membangun Agen AI yang Tepercaya](../06-building-trustworthy-agents/README.md)

## Pelajaran Berikutnya

[Pola Desain Multi-Agen](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->