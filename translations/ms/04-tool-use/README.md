[![Cara Mereka Bentuk Ejen AI yang Baik](../../../translated_images/ms/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# Corak Reka Bentuk Penggunaan Alat

Alat menarik kerana membolehkan ejen AI memiliki rangkaian keupayaan yang lebih luas. Daripada ejen yang hanya mempunyai set tindakan terhad, penambahan alat membolehkannya melaksanakan pelbagai tindakan. Dalam bab ini, kita akan melihat Corak Reka Bentuk Penggunaan Alat, yang menerangkan cara ejen AI boleh menggunakan alat tertentu untuk mencapai matlamatnya.

## Pengenalan

Dalam pelajaran ini, kita akan menjawab soalan berikut:

- Apakah corak reka bentuk penggunaan alat?
- Apakah kes penggunaan yang boleh menggunakannya?
- Apakah unsur/blok binaan yang diperlukan untuk melaksanakan corak reka bentuk ini?
- Apakah pertimbangan khas untuk menggunakan Corak Reka Bentuk Penggunaan Alat bagi membina ejen AI yang boleh dipercayai?

## Matlamat Pembelajaran

Selepas menyelesaikan pelajaran ini, anda akan dapat:

- Takrifkan Corak Reka Bentuk Penggunaan Alat dan tujuannya.
- Kenal pasti kes penggunaan yang sesuai untuk Corak Reka Bentuk Penggunaan Alat.
- Fahami unsur utama yang diperlukan untuk melaksanakan corak reka bentuk ini.
- Kenal pasti pertimbangan untuk memastikan kebolehpercayaan ejen AI yang menggunakan corak reka bentuk ini.

## Apakah Corak Reka Bentuk Penggunaan Alat?

Corak **Reka Bentuk Penggunaan Alat** menumpukan pada pemberian keupayaan kepada LLM untuk berinteraksi dengan alat luaran bagi mencapai matlamat tertentu. Alat ialah kod yang boleh dilaksanakan oleh ejen untuk melakukan tindakan. Alat boleh berupa fungsi mudah seperti kalkulator, atau panggilan API kepada perkhidmatan pihak ketiga seperti carian harga saham atau ramalan cuaca. Dalam konteks ejen AI, alat direka untuk dilaksanakan oleh ejen sebagai tindak balas kepada **panggilan fungsi yang dijana oleh model**.

## Apakah kes penggunaan yang boleh menggunakannya?

Ejen AI boleh memanfaatkan alat untuk menyelesaikan tugas yang rumit, mendapatkan maklumat atau membuat keputusan. Corak reka bentuk penggunaan alat sering digunakan dalam senario yang memerlukan interaksi dinamik dengan sistem luaran, seperti pangkalan data, perkhidmatan web atau pentafsir kod. Keupayaan ini berguna untuk pelbagai kes penggunaan, termasuk:

- **Pengambilan Maklumat Dinamik:** Ejen boleh membuat pertanyaan kepada API atau pangkalan data luaran untuk mendapatkan data terkini (contohnya, membuat pertanyaan kepada pangkalan data SQLite untuk analisis data, mendapatkan harga saham atau maklumat cuaca).
- **Pelaksanaan dan Pentafsiran Kod:** Ejen boleh melaksanakan kod atau skrip untuk menyelesaikan masalah matematik, menjana laporan atau menjalankan simulasi.
- **Automasi Aliran Kerja:** Mengautomasikan aliran kerja berulang atau berbilang langkah dengan menyepadukan alat seperti penjadual tugas, perkhidmatan e-mel atau saluran paip data.
- **Sokongan Pelanggan:** Ejen boleh berinteraksi dengan sistem CRM, platform tiket atau pangkalan pengetahuan untuk menyelesaikan pertanyaan pengguna.
- **Penjanaan dan Penyuntingan Kandungan:** Ejen boleh memanfaatkan alat seperti penyemak tatabahasa, peringkas teks atau penilai keselamatan kandungan untuk membantu tugas penciptaan kandungan.

## Apakah unsur/blok binaan yang diperlukan untuk melaksanakan corak reka bentuk penggunaan alat?

Blok binaan ini membolehkan ejen AI melaksanakan pelbagai tugas. Mari kita lihat unsur utama yang diperlukan untuk melaksanakan Corak Reka Bentuk Penggunaan Alat:

- **Skema Fungsi/Alat**: Takrifan terperinci tentang alat yang tersedia, termasuk nama fungsi, tujuan, parameter yang diperlukan dan output yang dijangkakan. Skema ini membolehkan LLM memahami alat yang tersedia dan cara membina permintaan yang sah.

- **Logik Pelaksanaan Fungsi**: Mengawal cara dan masa alat dipanggil berdasarkan niat pengguna dan konteks perbualan. Ini mungkin merangkumi modul perancang, mekanisme penghalaan atau aliran bersyarat yang menentukan penggunaan alat secara dinamik.

- **Sistem Pengendalian Mesej**: Komponen yang mengurus aliran perbualan antara input pengguna, respons LLM, panggilan alat dan output alat.

- **Rangka Kerja Penyepaduan Alat**: Infrastruktur yang menghubungkan ejen kepada pelbagai alat, sama ada fungsi mudah atau perkhidmatan luaran yang kompleks.

- **Pengendalian Ralat dan Pengesahan**: Mekanisme untuk mengendalikan kegagalan dalam pelaksanaan alat, mengesahkan parameter dan mengurus respons yang tidak dijangka.

- **Pengurusan Keadaan**: Menjejaki konteks perbualan, interaksi alat terdahulu dan data berterusan untuk memastikan konsistensi merentas interaksi berbilang giliran.

Seterusnya, mari kita lihat Panggilan/Fungsi dan Alat dengan lebih terperinci.
 
### Panggilan/Fungsi dan Alat

Panggilan fungsi ialah cara utama untuk membolehkan Model Bahasa Besar (LLM) berinteraksi dengan alat. Anda akan sering melihat istilah 'Fungsi' dan 'Alat' digunakan secara bergantian kerana 'fungsi' (blok kod boleh guna semula) ialah 'alat' yang digunakan ejen untuk melaksanakan tugas. Agar kod fungsi dapat dipanggil, LLM mesti membandingkan permintaan pengguna dengan perihalan fungsi. Untuk melakukan ini, skema yang mengandungi perihalan semua fungsi yang tersedia dihantar kepada LLM. LLM kemudian memilih fungsi yang paling sesuai untuk tugas itu lalu mengembalikan nama dan argumennya. Fungsi yang dipilih akan dipanggil, responsnya dihantar kembali kepada LLM, yang menggunakan maklumat tersebut untuk menjawab permintaan pengguna.

Untuk melaksanakan panggilan fungsi bagi ejen, pembangun memerlukan:

1. Model LLM yang menyokong panggilan fungsi
2. Skema yang mengandungi perihalan fungsi
3. Kod bagi setiap fungsi yang dihuraikan

Mari gunakan contoh mendapatkan waktu semasa di sebuah bandar untuk menggambarkannya:

1. **Mulakan LLM yang menyokong panggilan fungsi:**

    Bukan semua model menyokong panggilan fungsi, jadi penting untuk memastikan LLM yang anda gunakan menyokongnya.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> menyokong panggilan fungsi. Kita boleh bermula dengan memulakan klien OpenAI menggunakan Azure OpenAI **API Responses** (yang stabil `/openai/v1/` titik akhir — tidak `api_version` diperlukan). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Cipta Skema Fungsi**:

    Seterusnya, kita akan mentakrifkan skema JSON yang mengandungi nama fungsi, perihalan tentang tugas fungsi itu serta nama dan perihalan parameter fungsi.
    Kemudian, kita akan mengambil skema ini dan menghantarnya kepada klien yang dicipta sebelum ini, bersama-sama permintaan pengguna untuk mendapatkan waktu di San Francisco. Perkara penting yang perlu diketahui ialah **panggilan alat** ialah hasil yang dikembalikan, **bukannya** jawapan akhir kepada soalan tersebut. Seperti yang dinyatakan sebelum ini, LLM mengembalikan nama fungsi yang dipilihnya untuk tugas itu serta argumen yang akan dihantar kepadanya.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **Kod fungsi yang diperlukan untuk melaksanakan tugas:**

    Setelah LLM memilih fungsi yang perlu dijalankan, kod untuk melaksanakan tugas itu perlu ditulis dan dilaksanakan.
    Kita boleh melaksanakan kod dalam Python untuk mendapatkan waktu semasa. Kita juga perlu menulis kod untuk mengekstrak nama dan argumen daripada response_message bagi mendapatkan hasil akhir.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

Panggilan Fungsi menjadi teras kebanyakan, jika bukan semua, reka bentuk penggunaan alat oleh ejen. Namun, melaksanakannya dari awal kadangkala boleh mencabar.
Seperti yang kita pelajari dalam [Pelajaran 2](../../../02-explore-agentic-frameworks) rangka kerja ejen menyediakan blok binaan sedia ada untuk melaksanakan penggunaan alat.
 
## Contoh Penggunaan Alat dengan Rangka Kerja Ejen

Berikut ialah beberapa contoh cara melaksanakan Corak Reka Bentuk Penggunaan Alat menggunakan rangka kerja ejen yang berbeza:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> ialah rangka kerja AI sumber terbuka untuk membina ejen AI. Rangka kerja ini memudahkan proses penggunaan panggilan fungsi dengan membolehkan anda mentakrifkan alat sebagai fungsi Python menggunakan `@tool` penghias. Rangka kerja ini mengendalikan komunikasi berulang-alik antara model dengan kod anda. Rangka kerja ini juga menyediakan akses kepada alat sedia ada seperti File Search dan Code Interpreter melalui `FoundryChatClient`.

Rajah berikut menggambarkan proses panggilan fungsi dengan Microsoft Agent Framework:

![panggilan fungsi](../../../translated_images/ms/functioncalling-diagram.a84006fc287f6014.webp)

Dalam Microsoft Agent Framework, alat ditakrifkan sebagai fungsi berhias. Kita boleh menukar `get_current_time` fungsi yang kita lihat tadi menjadi alat dengan menggunakan `@tool` penghias. Rangka kerja ini akan menyiri fungsi dan parameternya secara automatik, lalu mencipta skema untuk dihantar kepada LLM.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### Alat daripada pelayan MCP

Alat tidak semestinya fungsi dalam kod anda sendiri. Pelayan yang menggunakan Model Context Protocol (MCP, yang dibincangkan dalam [Pelajaran 11](../11-agentic-protocols/README.md)) menerbitkan alatnya bersama skema masing-masing, dan rangka kerja boleh memuatkannya dengan cara yang sama seperti ia menyirikan fungsi berhias. `MCPStreamableHTTPTool` menyambung kepada pelayan sedemikian melalui HTTP, membaca skema alat dan menawarkannya kepada model bersama-sama alat setempat.

Contoh di bawah menggunakan pelayan carian web yang dihoskan oleh <a href="https://keenable.ai" target="_blank">Keenable</a>. Penggunaannya percuma tanpa akaun atau kunci API (permintaan dihadkan kadarnya berdasarkan alamat IP), jadi satu-satunya kelayakan yang anda perlukan ialah kelayakan untuk model anda. Seperti mana-mana alat jauh, pertanyaan yang ditulis oleh model akan dihantar kepada pelayan tersebut.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

Pelayan itu menerbitkan dua alat, `search_web_pages` dan `fetch_page_content`. Apabila soalan memerlukan maklumat terkini, model memanggil `search_web_pages`, menerima tajuk, URL dan petikan teks, lalu menulis jawapannya berdasarkan maklumat tersebut. Prosesnya sama seperti gelung dalam `get_current_time` contoh di atas.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) ialah perkhidmatan terurus, bukannya rangka kerja ejen kedua. Lokasi alat dijalankan penting: Foundry melaksanakan alat yang dihoskan seperti Code Interpreter, manakala aplikasi anda mesti melaksanakan panggilan fungsi tersuai dan mengembalikan hasilnya. Perbualan boleh menyimpan sejarah merentas giliran; API run thread klasik/tidak diperlukan.

Bayangkan seorang penganalisis jualan di Contoso. Fungsi setempat boleh mendapatkan angka jualan yang dibenarkan. Kemudian, alat yang dihoskan boleh menganalisis angka tersebut tanpa menjalankan kod yang dijana oleh model pada stesen kerja penganalisis.

![Agentic Service dalam Tindakan](../../../translated_images/ms/agent-service-in-action.34fb465c9a84659e.webp)

Contoh berikut mengasingkan langkah analisis menggunakan angka sintetik. Contoh ini memanggil API Responses projek secara langsung, tanpa mencipta ejen berterusan. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) memerlukan model dan rantau yang disokong serta mungkin dikenakan caj kontena berasingan. Ia **tidak** diperlukan untuk buku nota pelajaran ini.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## Apakah pertimbangan khas untuk menggunakan Corak Reka Bentuk Penggunaan Alat bagi membina ejen AI yang boleh dipercayai?

Kebimbangan lazim tentang SQL yang dijana secara dinamik oleh LLM ialah keselamatan, khususnya risiko suntikan SQL atau tindakan berniat jahat seperti menggugurkan atau mengusik pangkalan data. Walaupun kebimbangan ini berasas, risiko tersebut boleh dikurangkan dengan berkesan melalui konfigurasi kebenaran akses pangkalan data yang betul. Bagi kebanyakan pangkalan data, ini melibatkan konfigurasi pangkalan data sebagai baca sahaja. Untuk perkhidmatan pangkalan data seperti PostgreSQL atau Azure SQL, aplikasi harus diberikan peranan (SELECT) sahaja.

Menjalankan aplikasi dalam persekitaran yang selamat meningkatkan perlindungan dengan lebih lanjut. Dalam senario perusahaan, data biasanya diekstrak dan diubah daripada sistem operasi ke dalam pangkalan data atau gudang data baca sahaja dengan skema yang mudah digunakan. Pendekatan ini memastikan data selamat, dioptimumkan untuk prestasi dan kebolehcapaian, serta aplikasi mempunyai akses terhad yang baca sahaja.

## Kod Contoh

Lengkapkan [persediaan buku nota Foundry](../00-course-setup/README.md#verify-your-setup). Buku nota Python menggunakan fungsi alat setempat; pelayan alat jauh atau kunci API model tidak diperlukan.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Ada Lagi Soalan tentang Corak Reka Bentuk Penggunaan Alat?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Sumber Tambahan

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Bengkel Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Bengkel Ejen Berbilang Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Gambaran keseluruhan Microsoft Agent Framework</a>

## Ujian Ringkas Ejen Ini (Pilihan)

Selepas anda mempelajari cara menggunakan ejen dalam [Pelajaran 16](../16-deploying-scalable-agents/README.md), anda boleh menguji secara ringkas sama ada ejen dalam pelajaran ini `TravelToolAgent` (masih memanggil alatnya dan menjawab?) menggunakan [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk mengetahui cara menjalankannya.

## Pelajaran Sebelumnya

[Memahami Corak Reka Bentuk Agentik](../03-agentic-design-patterns/README.md)

## Pelajaran Seterusnya

[Agentic RAG](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->