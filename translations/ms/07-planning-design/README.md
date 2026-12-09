[![Corak Reka Bentuk Perancangan](../../../translated_images/ms/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# Reka Bentuk Perancangan

## Pengenalan

Pelajaran ini akan membincangkan

* Menentukan matlamat keseluruhan yang jelas dan memecahkan tugas yang kompleks kepada tugas yang boleh diurus.
* Memanfaatkan output berstruktur untuk respons yang lebih boleh dipercayai dan boleh dibaca mesin.
* Menggunakan pendekatan dipacu peristiwa untuk mengendalikan tugas dinamik dan input yang tidak dijangka.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan memahami:

* Mengenal pasti dan menetapkan matlamat keseluruhan untuk ejen AI, bagi memastikan ejen mengetahui dengan jelas perkara yang perlu dicapai.
* Menguraikan tugas yang kompleks kepada subtugas yang boleh diurus dan menyusunnya mengikut urutan yang logik.
* Melengkapkan ejen dengan alatan yang sesuai (cth., alatan carian atau alatan analitis data), menentukan masa dan cara alatan itu digunakan, serta mengendalikan situasi tidak dijangka yang timbul.
* Menilai hasil subtugas, mengukur prestasi dan mengulangi tindakan untuk menambah baik output akhir.

## Menentukan Matlamat Keseluruhan dan Memecahkan Tugas

![Menentukan Matlamat dan Tugas](../../../translated_images/ms/defining-goals-tasks.d70439e19e37c47a.webp)

Kebanyakan tugas dunia sebenar terlalu kompleks untuk diselesaikan dalam satu langkah. Ejen AI memerlukan objektif yang ringkas untuk memandu perancangan dan tindakannya. Sebagai contoh, pertimbangkan matlamat berikut:

    "Generate a 3-day travel itinerary."

Walaupun mudah dinyatakan, matlamat ini masih perlu diperincikan. Semakin jelas matlamatnya, semakin baik ejen (dan mana-mana kolaborator manusia) dapat menumpukan perhatian untuk mencapai hasil yang tepat, seperti menghasilkan jadual perjalanan yang menyeluruh dengan pilihan penerbangan, cadangan hotel dan saranan aktiviti.

### Penguraian Tugas

Tugas yang besar atau rumit menjadi lebih mudah diurus apabila dipecahkan kepada subtugas yang lebih kecil dan berorientasikan matlamat.
Bagi contoh jadual perjalanan, anda boleh menguraikan matlamat kepada:

* Tempahan Penerbangan
* Tempahan Hotel
* Sewa Kereta
* Pemperibadian

Setiap subtugas kemudiannya boleh dikendalikan oleh ejen atau proses khusus. Satu ejen mungkin pakar dalam mencari tawaran penerbangan terbaik, manakala ejen lain menumpukan perhatian pada tempahan hotel, dan sebagainya. Ejen penyelaras atau “hiliran” kemudiannya boleh menggabungkan hasil ini menjadi satu jadual perjalanan yang padu untuk pengguna akhir.

Pendekatan modular ini juga membolehkan penambahbaikan secara berperingkat. Contohnya, anda boleh menambah ejen khusus untuk Cadangan Makanan atau Saranan Aktiviti Tempatan dan memperhalus jadual perjalanan dari semasa ke semasa.

### Output berstruktur

Model Bahasa Besar (LLM) boleh menjana output berstruktur (cth. JSON) yang lebih mudah dihuraikan dan diproses oleh ejen atau perkhidmatan hiliran. Hal ini amat berguna dalam konteks berbilang ejen, yang membolehkan kita melaksanakan tugas ini selepas menerima output perancangan.

Coretan Python berikut menunjukkan ejen perancangan ringkas yang menguraikan matlamat kepada subtugas dan menjana pelan berstruktur:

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

### Ejen Perancangan dengan Orkestrasi Berbilang Ejen

Dalam contoh ini, Ejen Penghala Semantik menerima permintaan pengguna (cth., "Saya perlukan pelan hotel untuk perjalanan saya.").

Perancang kemudiannya:

* Menerima Pelan Hotel: Perancang mengambil mesej pengguna dan, berdasarkan gesaan sistem (termasuk butiran ejen yang tersedia), menjana pelan perjalanan berstruktur.
* Menyenaraikan Ejen dan Alatannya: Pendaftaran ejen menyimpan senarai ejen (cth., untuk penerbangan, hotel, sewa kereta dan aktiviti) berserta fungsi atau alatan yang ditawarkan.
* Menghalakan Pelan kepada Ejen yang Berkenaan: Bergantung pada bilangan subtugas, perancang sama ada menghantar mesej terus kepada ejen khusus (untuk senario satu tugas) atau menyelaraskan melalui pengurus sembang kumpulan bagi kerjasama berbilang ejen.
* Merumuskan Hasil: Akhir sekali, perancang merumuskan pelan yang dijana agar lebih jelas.
Contoh kod Python berikut menggambarkan langkah-langkah ini:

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

Berikut ialah output daripada kod sebelumnya dan anda boleh menggunakan output berstruktur ini untuk menghalakan kepada `assigned_agent` serta merumuskan pelan perjalanan kepada pengguna akhir.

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

Lengkapkan [persediaan buku nota Foundry](../00-course-setup/README.md#verify-your-setup), kemudian jalankan [buku nota perancangan](./code_samples/07-python-agent-framework.ipynb). Alat tempahannya disimulasikan; kelayakan perkhidmatan perjalanan tidak diperlukan.

### Perancangan Berulang

Sesetengah tugas memerlukan proses berulang-alik atau perancangan semula, apabila hasil satu subtugas mempengaruhi tugas seterusnya. Contohnya, jika ejen menemui format data yang tidak dijangka semasa menempah penerbangan, ejen mungkin perlu menyesuaikan strateginya sebelum meneruskan tempahan hotel.

Selain itu, maklum balas pengguna (cth. seseorang memutuskan bahawa mereka lebih suka penerbangan yang lebih awal) boleh mencetuskan perancangan semula separa. Pendekatan dinamik dan berulang ini memastikan penyelesaian akhir selaras dengan kekangan dunia sebenar dan keutamaan pengguna yang berubah-ubah.

cth. kod contoh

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

Untuk perancangan yang lebih menyeluruh, lihat <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">catatan blog</a> Magnetic One tentang penyelesaian tugas yang kompleks.

## Ringkasan

Dalam artikel ini, kita telah melihat contoh cara mencipta perancang yang boleh memilih ejen yang tersedia dan ditakrifkan secara dinamik. Output Perancang menguraikan tugas dan menetapkan ejen supaya tugas tersebut dapat dilaksanakan. Ejen diandaikan mempunyai akses kepada fungsi/alat yang diperlukan untuk melaksanakan tugas. Selain ejen, anda boleh menyertakan corak lain seperti refleksi, peringkas dan sembang giliran demi giliran untuk penyesuaian lanjut.

## Sumber Tambahan

Magentic One - Sistem berbilang ejen serba guna untuk menyelesaikan tugas kompleks dan telah mencapai hasil yang mengagumkan dalam pelbagai penanda aras agenik yang mencabar. Rujukan: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Dalam pelaksanaan ini, pengorkestra mencipta pelan khusus untuk tugas dan menyerahkan tugas tersebut kepada ejen yang tersedia. Selain perancangan, pengorkestra turut menggunakan mekanisme penjejakan untuk memantau kemajuan tugas dan merancang semula apabila perlu.

### Ada Soalan Lain tentang Corak Reka Bentuk Perancangan?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri sesi waktu pejabat dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Pelajaran Sebelumnya

[Membina Ejen AI yang Boleh Dipercayai](../06-building-trustworthy-agents/README.md)

## Pelajaran Seterusnya

[Corak Reka Bentuk Berbilang Ejen](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->