[![Cara Merancang Agen AI yang Baik](../../../translated_images/id/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(Klik gambar di atas untuk menonton video pelajaran ini)_

# Pola Desain Penggunaan Alat

Alat menarik karena memungkinkan agen AI memiliki kemampuan yang lebih luas. Alih-alih terbatas pada serangkaian tindakan tertentu, agen dapat melakukan berbagai tindakan dengan tambahan alat. Dalam bab ini, kita akan membahas Pola Desain Penggunaan Alat, yang menjelaskan cara agen AI menggunakan alat tertentu untuk mencapai tujuannya.

## Pendahuluan

Dalam pelajaran ini, kita akan menjawab pertanyaan berikut:

- Apa itu pola desain penggunaan alat?
- Untuk kasus penggunaan apa saja pola ini dapat diterapkan?
- Apa saja elemen/komponen penyusun yang diperlukan untuk menerapkan pola desain ini?
- Apa saja pertimbangan khusus dalam menggunakan Pola Desain Penggunaan Alat untuk membangun agen AI yang tepercaya?

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan dapat:

- Mendefinisikan Pola Desain Penggunaan Alat dan tujuannya.
- Mengidentifikasi kasus penggunaan yang sesuai untuk Pola Desain Penggunaan Alat.
- Memahami elemen utama yang diperlukan untuk menerapkan pola desain ini.
- Mengenali pertimbangan untuk memastikan keandalan agen AI yang menggunakan pola desain ini.

## Apa itu Pola Desain Penggunaan Alat?

Pola **Desain Penggunaan Alat** berfokus pada pemberian kemampuan kepada LLM untuk berinteraksi dengan alat eksternal guna mencapai tujuan tertentu. Alat adalah kode yang dapat dijalankan oleh agen untuk melakukan tindakan. Alat dapat berupa fungsi sederhana seperti kalkulator, atau panggilan API ke layanan pihak ketiga seperti pencarian harga saham atau prakiraan cuaca. Dalam konteks agen AI, alat dirancang untuk dijalankan oleh agen sebagai respons terhadap **panggilan fungsi yang dihasilkan model**.

## Untuk kasus penggunaan apa saja pola ini dapat diterapkan?

Agen AI dapat memanfaatkan alat untuk menyelesaikan tugas kompleks, mengambil informasi, atau membuat keputusan. Pola desain penggunaan alat sering digunakan dalam skenario yang memerlukan interaksi dinamis dengan sistem eksternal, seperti basis data, layanan web, atau interpreter kode. Kemampuan ini berguna untuk berbagai kasus penggunaan, termasuk:

- **Pengambilan Informasi Dinamis:** Agen dapat melakukan kueri ke API eksternal atau basis data untuk mengambil data terkini (misalnya, melakukan kueri ke basis data SQLite untuk analisis data, mengambil harga saham atau informasi cuaca).
- **Eksekusi dan Interpretasi Kode:** Agen dapat menjalankan kode atau skrip untuk menyelesaikan masalah matematika, membuat laporan, atau melakukan simulasi.
- **Otomatisasi Alur Kerja:** Mengotomatiskan alur kerja berulang atau bertahap dengan mengintegrasikan alat seperti penjadwal tugas, layanan email, atau pipeline data.
- **Dukungan Pelanggan:** Agen dapat berinteraksi dengan sistem CRM, platform tiket, atau basis pengetahuan untuk menjawab pertanyaan pengguna.
- **Pembuatan dan Penyuntingan Konten:** Agen dapat memanfaatkan alat seperti pemeriksa tata bahasa, peringkas teks, atau evaluator keamanan konten untuk membantu tugas pembuatan konten.

## Apa saja elemen/komponen penyusun yang diperlukan untuk menerapkan pola desain penggunaan alat?

Komponen-komponen ini memungkinkan agen AI melakukan berbagai tugas. Mari kita lihat elemen utama yang diperlukan untuk menerapkan Pola Desain Penggunaan Alat:

- **Skema Fungsi/Alat**: Definisi terperinci dari alat yang tersedia, termasuk nama fungsi, tujuan, parameter yang diperlukan, dan keluaran yang diharapkan. Skema ini memungkinkan LLM memahami alat yang tersedia dan cara menyusun permintaan yang valid.

- **Logika Eksekusi Fungsi**: Mengatur cara dan waktu pemanggilan alat berdasarkan maksud pengguna dan konteks percakapan. Ini dapat mencakup modul perencana, mekanisme perutean, atau alur bersyarat yang menentukan penggunaan alat secara dinamis.

- **Sistem Penanganan Pesan**: Komponen yang mengelola alur percakapan antara masukan pengguna, respons LLM, panggilan alat, dan keluaran alat.

- **Kerangka Kerja Integrasi Alat**: Infrastruktur yang menghubungkan agen ke berbagai alat, baik fungsi sederhana maupun layanan eksternal yang kompleks.

- **Penanganan Kesalahan dan Validasi**: Mekanisme untuk menangani kegagalan eksekusi alat, memvalidasi parameter, dan mengelola respons yang tidak terduga.

- **Manajemen Status**: Melacak konteks percakapan, interaksi alat sebelumnya, dan data persisten untuk memastikan konsistensi dalam interaksi yang berlangsung beberapa giliran.

Selanjutnya, mari kita bahas Pemanggilan Fungsi/Alat secara lebih terperinci.
 
### Pemanggilan Fungsi/Alat

Pemanggilan fungsi adalah cara utama untuk memungkinkan Large Language Models (LLM) berinteraksi dengan alat. Istilah 'Fungsi' dan 'Alat' sering digunakan secara bergantian karena 'fungsi' (blok kode yang dapat digunakan kembali) adalah 'alat' yang digunakan agen untuk menjalankan tugas. Agar kode suatu fungsi dapat dipanggil, LLM harus membandingkan permintaan pengguna dengan deskripsi fungsi. Untuk itu, skema yang berisi deskripsi semua fungsi yang tersedia dikirimkan ke LLM. LLM kemudian memilih fungsi yang paling sesuai untuk tugas tersebut dan mengembalikan nama serta argumennya. Fungsi yang dipilih dipanggil, dan responsnya dikirim kembali ke LLM, yang menggunakan informasi tersebut untuk menjawab permintaan pengguna.

Untuk menerapkan pemanggilan fungsi bagi agen, pengembang memerlukan:

1. Model LLM yang mendukung pemanggilan fungsi
2. Skema yang berisi deskripsi fungsi
3. Kode untuk setiap fungsi yang dijelaskan

Mari gunakan contoh pengambilan waktu saat ini di sebuah kota sebagai ilustrasi:

1. **Inisialisasi LLM yang mendukung pemanggilan fungsi:**

    Tidak semua model mendukung pemanggilan fungsi, jadi penting untuk memeriksa apakah LLM yang Anda gunakan mendukungnya.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> mendukung pemanggilan fungsi. Kita dapat memulai dengan menginisialisasi klien OpenAI terhadap **Responses API** (endpoint stabil `/openai/v1/` — tidak memerlukan `api_version` lagi). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **Buat Skema Fungsi**:

    Selanjutnya kita akan mendefinisikan skema JSON yang berisi nama fungsi, deskripsi tindakan fungsi, serta nama dan deskripsi parameter fungsi.
    Kemudian kita akan meneruskan skema ini ke klien yang dibuat sebelumnya, bersama dengan permintaan pengguna untuk mengetahui waktu di San Francisco. Hal penting yang perlu diperhatikan adalah bahwa yang dikembalikan adalah **panggilan alat** dan **bukan** jawaban akhir atas pertanyaan tersebut. Seperti disebutkan sebelumnya, LLM mengembalikan nama fungsi yang dipilihnya untuk tugas tersebut dan argumen yang akan diteruskan kepadanya.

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
  
1. **Kode fungsi yang diperlukan untuk menjalankan tugas:**

    Setelah LLM memilih fungsi yang perlu dijalankan, kode yang menjalankan tugas tersebut perlu diimplementasikan dan dieksekusi.
    Kita dapat mengimplementasikan kode untuk mendapatkan waktu saat ini dalam Python. Kita juga perlu menulis kode untuk mengekstrak nama dan argumen dari response_message guna mendapatkan hasil akhir.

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

Pemanggilan Fungsi merupakan inti dari sebagian besar, jika bukan semua, desain penggunaan alat oleh agen. Namun, mengimplementasikannya dari awal terkadang dapat menjadi tantangan.
Seperti yang kita pelajari dalam [Pelajaran 2](../../../02-explore-agentic-frameworks) kerangka kerja agentik menyediakan komponen siap pakai untuk mengimplementasikan penggunaan alat.
 
## Contoh Penggunaan Alat dengan Kerangka Kerja Agentik

Berikut adalah beberapa contoh cara menerapkan Pola Desain Penggunaan Alat menggunakan berbagai kerangka kerja agentik:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> adalah kerangka kerja AI sumber terbuka untuk membangun agen AI. Kerangka kerja ini menyederhanakan proses pemanggilan fungsi dengan memungkinkan Anda mendefinisikan alat sebagai fungsi Python menggunakan dekorator `@tool` . Kerangka kerja ini menangani komunikasi bolak-balik antara model dan kode Anda. Kerangka kerja ini juga menyediakan akses ke alat siap pakai seperti File Search dan Code Interpreter melalui `FoundryChatClient`.

Diagram berikut menggambarkan proses pemanggilan fungsi dengan Microsoft Agent Framework:

![pemanggilan fungsi](../../../translated_images/id/functioncalling-diagram.a84006fc287f6014.webp)

Dalam Microsoft Agent Framework, alat didefinisikan sebagai fungsi yang diberi dekorator. Kita dapat mengubah fungsi `get_current_time` yang kita lihat sebelumnya menjadi alat dengan menggunakan dekorator `@tool` . Kerangka kerja akan secara otomatis melakukan serialisasi fungsi dan parameternya, lalu membuat skema untuk dikirim ke LLM.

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

#### Alat dari server MCP

Alat tidak harus berupa fungsi dalam kode Anda sendiri. Server yang menggunakan Model Context Protocol (MCP, dibahas dalam [Pelajaran 11](../11-agentic-protocols/README.md)) mempublikasikan alatnya bersama skemanya, dan kerangka kerja dapat memuatnya dengan cara yang sama seperti melakukan serialisasi fungsi yang diberi dekorator. `MCPStreamableHTTPTool` terhubung ke server tersebut melalui HTTP, membaca skema alat, dan menawarkannya kepada model bersama alat lokal apa pun.

Contoh di bawah ini menggunakan server pencarian web yang dihosting oleh <a href="https://keenable.ai" target="_blank">Keenable</a>. Server ini gratis digunakan tanpa akun atau kunci API (jumlah permintaan dibatasi per IP), sehingga satu-satunya kredensial yang Anda perlukan adalah kredensial untuk model Anda. Seperti halnya alat jarak jauh lainnya, kueri yang ditulis model dikirimkan ke server tersebut.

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

Server ini mempublikasikan dua alat, `search_web_pages` dan `fetch_page_content`. Ketika sebuah pertanyaan memerlukan informasi terkini, model memanggil `search_web_pages`, menerima judul, URL, dan cuplikan teks, lalu menyusun jawabannya berdasarkan informasi tersebut, dengan siklus yang sama seperti dalam contoh `get_current_time` di atas.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) adalah layanan terkelola, bukan kerangka kerja agen kedua. Lokasi eksekusi alat itu penting: Foundry menjalankan alat yang dihosting seperti Code Interpreter, sedangkan aplikasi Anda harus menjalankan panggilan fungsi kustom dan mengembalikan hasilnya. Percakapan dapat menyimpan riwayat antar giliran; API thread/run klasik tidak diperlukan.

Bayangkan seorang analis penjualan di Contoso. Fungsi lokal dapat mengambil angka penjualan yang diizinkan. Alat yang dihosting kemudian dapat menganalisis angka tersebut tanpa menjalankan kode yang dihasilkan model di komputer kerja analis.

![Layanan Agentik Beraksi](../../../translated_images/id/agent-service-in-action.34fb465c9a84659e.webp)

Contoh berikut memisahkan langkah analisis menggunakan angka sintetis. Contoh ini memanggil Responses API proyek secara langsung, tanpa membuat agen persisten. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) memerlukan model dan wilayah yang didukung serta dapat dikenai biaya kontainer terpisah. Alat ini **tidak** diperlukan untuk notebook pelajaran ini.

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

## Apa saja pertimbangan khusus dalam menggunakan Pola Desain Penggunaan Alat untuk membangun agen AI yang tepercaya?

Kekhawatiran umum terkait SQL yang dihasilkan secara dinamis oleh LLM adalah keamanan, terutama risiko injeksi SQL atau tindakan berbahaya, seperti menghapus atau mengubah basis data. Meskipun kekhawatiran ini valid, risikonya dapat dikurangi secara efektif dengan mengonfigurasi izin akses basis data dengan benar. Untuk sebagian besar basis data, ini berarti mengonfigurasinya sebagai hanya baca. Untuk layanan basis data seperti PostgreSQL atau Azure SQL, aplikasi harus diberi peran hanya baca (SELECT) .

Menjalankan aplikasi dalam lingkungan yang aman semakin meningkatkan perlindungan. Dalam skenario perusahaan, data biasanya diekstraksi dan ditransformasi dari sistem operasional ke dalam basis data atau gudang data hanya baca dengan skema yang mudah digunakan. Pendekatan ini memastikan data aman, dioptimalkan untuk kinerja dan aksesibilitas, serta memastikan aplikasi memiliki akses terbatas yang hanya dapat membaca.

## Contoh Kode

Selesaikan [penyiapan notebook Foundry](../00-course-setup/README.md#verify-your-setup). Notebook Python menggunakan fungsi alat lokal; notebook ini tidak memerlukan server alat jarak jauh atau kunci API model.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## Masih Punya Pertanyaan tentang Pola Desain Penggunaan Alat?

Bergabunglah dengan [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan peserta lain, menghadiri sesi konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Sumber Daya Tambahan

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">Lokakarya Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">Lokakarya Multi-Agen Contoso Creative Writer</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Ikhtisar Microsoft Agent Framework</a>

## Pengujian Awal Agen Ini (Opsional)

Setelah Anda mempelajari cara menerapkan agen dalam [Pelajaran 16](../16-deploying-scalable-agents/README.md), Anda dapat melakukan pengujian awal pada `TravelToolAgent` (apakah agen masih memanggil alatnya dan menjawab?) dari pelajaran ini menggunakan [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk mengetahui cara menjalankannya.

## Pelajaran Sebelumnya

[Memahami Pola Desain Agentik](../03-agentic-design-patterns/README.md)

## Pelajaran Berikutnya

[RAG Agentik](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->