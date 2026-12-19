[![Agen AI Tepercaya](../../../translated_images/id/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Klik gambar di atas untuk melihat video pelajaran ini)_

# Membangun Agen AI Tepercaya

## Pendahuluan

Pelajaran ini akan membahas:

- Cara membangun dan menerapkan Agen AI yang aman dan efektif
- Pertimbangan keamanan penting saat mengembangkan Agen AI.
- Cara menjaga privasi data dan pengguna saat mengembangkan Agen AI.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Mengidentifikasi dan memitigasi risiko saat membuat Agen AI.
- Menerapkan langkah-langkah keamanan untuk memastikan data dan akses dikelola dengan benar.
- Membuat Agen AI yang menjaga privasi data dan memberikan pengalaman pengguna berkualitas.

## Keamanan

Pertama, mari kita lihat cara membangun aplikasi agentik yang aman. Keamanan berarti agen AI bekerja sesuai rancangan. Sebagai pembangun aplikasi agentik, kita memiliki metode dan alat untuk memaksimalkan keamanan:

### Membangun Kerangka Kerja Pesan Sistem

Jika Anda pernah membuat aplikasi AI menggunakan Model Bahasa Besar (LLM), Anda tahu pentingnya merancang prompt sistem atau pesan sistem yang tangguh. Prompt ini menetapkan aturan meta, instruksi, dan panduan tentang cara LLM berinteraksi dengan pengguna dan data.

Untuk Agen AI, prompt sistem bahkan lebih penting karena Agen AI memerlukan instruksi yang sangat spesifik untuk menyelesaikan tugas yang telah kita rancang bagi mereka.

Untuk membuat prompt sistem yang dapat diskalakan, kita dapat menggunakan kerangka kerja pesan sistem untuk membangun satu atau beberapa agen dalam aplikasi kita:

![Membangun Kerangka Kerja Pesan Sistem](../../../translated_images/id/system-message-framework.3a97368c92d11d68.webp)

#### Langkah 1: Buat Pesan Sistem Meta 

Prompt meta akan digunakan oleh LLM untuk menghasilkan prompt sistem bagi agen yang kita buat. Kita merancangnya sebagai templat agar dapat membuat beberapa agen secara efisien jika diperlukan.

Berikut contoh pesan sistem meta yang akan kita berikan kepada LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Langkah 2: Buat prompt dasar

Langkah berikutnya adalah membuat prompt dasar untuk menjelaskan Agen AI. Anda harus menyertakan peran agen, tugas yang akan diselesaikan agen, serta tanggung jawab agen lainnya.

Berikut contohnya:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Langkah 3: Berikan Pesan Sistem Dasar kepada LLM

Sekarang kita dapat mengoptimalkan pesan sistem ini dengan memberikan pesan sistem meta sebagai pesan sistem dan pesan sistem dasar kita.

Cara ini akan menghasilkan pesan sistem yang dirancang lebih baik untuk memandu agen AI kita:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Langkah 4: Ulangi dan Sempurnakan

Manfaat kerangka kerja pesan sistem ini adalah memudahkan penskalaan pembuatan pesan sistem untuk beberapa agen sekaligus memungkinkan Anda menyempurnakan pesan sistem dari waktu ke waktu. Jarang sekali pesan sistem langsung berfungsi untuk seluruh kasus penggunaan Anda pada percobaan pertama. Dengan melakukan perubahan kecil dan penyempurnaan pada pesan sistem dasar, lalu menjalankannya melalui sistem, Anda dapat membandingkan dan mengevaluasi hasilnya.

## Memahami Ancaman

Untuk membangun agen AI tepercaya, penting untuk memahami dan memitigasi risiko serta ancaman terhadap agen AI Anda. Mari kita lihat beberapa ancaman yang dihadapi agen AI dan cara membuat rencana serta persiapan yang lebih baik untuk menghadapinya.

![Memahami Ancaman](../../../translated_images/id/understanding-threats.89edeada8a97fc0f.webp)

### Tugas dan Instruksi

**Deskripsi:** Penyerang mencoba mengubah instruksi atau sasaran agen AI melalui prompt atau manipulasi input.

**Mitigasi**: Jalankan pemeriksaan validasi dan filter input untuk mendeteksi prompt yang berpotensi berbahaya sebelum diproses oleh Agen AI. Karena serangan ini biasanya memerlukan interaksi berulang dengan Agen, membatasi jumlah giliran dalam percakapan juga merupakan cara untuk mencegah jenis serangan ini.

### Akses ke Sistem Kritis

**Deskripsi**: Jika agen AI memiliki akses ke sistem dan layanan yang menyimpan data sensitif, penyerang dapat menyusupi komunikasi antara agen dan layanan tersebut. Serangan ini dapat dilakukan secara langsung atau melalui upaya tidak langsung untuk memperoleh informasi tentang sistem tersebut melalui agen.

**Mitigasi**: Agen AI hanya boleh memiliki akses ke sistem yang benar-benar diperlukan untuk mencegah jenis serangan ini. Komunikasi antara agen dan sistem juga harus aman. Menerapkan autentikasi dan kontrol akses merupakan cara lain untuk melindungi informasi ini.

### Pembebanan Berlebih pada Sumber Daya dan Layanan

**Deskripsi:** Agen AI dapat mengakses berbagai alat dan layanan untuk menyelesaikan tugas. Penyerang dapat memanfaatkan kemampuan ini untuk menyerang layanan tersebut dengan mengirimkan permintaan dalam jumlah besar melalui Agen AI, yang dapat mengakibatkan kegagalan sistem atau biaya yang tinggi.

**Mitigasi:** Terapkan kebijakan untuk membatasi jumlah permintaan yang dapat dikirim agen AI ke suatu layanan. Membatasi jumlah giliran percakapan dan permintaan ke agen AI Anda juga merupakan cara untuk mencegah jenis serangan ini.

### Peracunan Basis Pengetahuan

**Deskripsi:** Jenis serangan ini tidak menargetkan agen AI secara langsung, melainkan basis pengetahuan dan layanan lain yang akan digunakan agen AI. Serangan ini dapat mencakup perusakan data atau informasi yang akan digunakan agen AI untuk menyelesaikan tugas, sehingga menghasilkan respons yang bias atau tidak diinginkan bagi pengguna.

**Mitigasi:** Lakukan verifikasi rutin terhadap data yang akan digunakan agen AI dalam alur kerjanya. Pastikan akses ke data ini aman dan hanya dapat diubah oleh individu tepercaya untuk menghindari jenis serangan ini.

### Kesalahan Berantai

**Deskripsi:** Agen AI mengakses berbagai alat dan layanan untuk menyelesaikan tugas. Kesalahan yang disebabkan oleh penyerang dapat mengakibatkan kegagalan pada sistem lain yang terhubung dengan agen AI, sehingga serangan meluas dan semakin sulit ditelusuri penyebabnya.

**Mitigasi**: Salah satu cara untuk menghindarinya adalah dengan menjalankan Agen AI di lingkungan terbatas, seperti melakukan tugas di dalam kontainer Docker, untuk mencegah serangan sistem secara langsung. Membuat mekanisme cadangan dan logika percobaan ulang ketika sistem tertentu memberikan respons kesalahan juga merupakan cara untuk mencegah kegagalan sistem yang lebih luas.

## Keterlibatan Manusia

Cara efektif lainnya untuk membangun sistem Agen AI tepercaya adalah dengan melibatkan manusia. Hal ini menciptakan alur yang memungkinkan pengguna memberikan umpan balik kepada Agen selama proses berjalan. Pada dasarnya, pengguna berperan sebagai agen dalam sistem multiagen dengan memberikan persetujuan atau menghentikan proses yang sedang berjalan.

![Keterlibatan Manusia](../../../translated_images/id/human-in-the-loop.5f0068a678f62f4f.webp)

Berikut cuplikan kode menggunakan Microsoft Agent Framework yang menunjukkan penerapan konsep ini:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Kesimpulan

Membangun agen AI tepercaya memerlukan rancangan yang cermat, langkah-langkah keamanan yang tangguh, dan penyempurnaan berkelanjutan. Dengan menerapkan sistem prompting meta yang terstruktur, memahami potensi ancaman, serta menggunakan strategi mitigasi, pengembang dapat membuat agen AI yang aman sekaligus efektif. Selain itu, pendekatan yang melibatkan manusia memastikan agen AI tetap selaras dengan kebutuhan pengguna sekaligus meminimalkan risiko. Seiring perkembangan AI, sikap proaktif terhadap keamanan, privasi, dan pertimbangan etis akan menjadi kunci untuk menumbuhkan kepercayaan dan keandalan dalam sistem berbasis AI.

## Contoh Kode

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Demonstrasi langkah demi langkah kerangka kerja pesan sistem prompt meta.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Gerbang persetujuan sebelum tindakan, pengelompokan tingkat risiko, dan pencatatan audit untuk agen tepercaya.

### Punya Pertanyaan Lain tentang Membangun Agen AI Tepercaya?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan peserta lain, mengikuti jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Sumber Daya Tambahan

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI yang Bertanggung Jawab untuk Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluasi dan observabilitas di Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Pesan sistem keamanan</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Templat Penilaian Risiko</a>

## Pelajaran Sebelumnya

[RAG Agentik](../05-agentic-rag/README.md)

## Pelajaran Berikutnya

[Pola Desain Perencanaan](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->