[![Ejen AI yang Boleh Dipercayai](../../../translated_images/ms/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# Membina Ejen AI yang Boleh Dipercayai

## Pengenalan

Pelajaran ini akan membincangkan:

- Cara membina dan menggunakan Ejen AI yang selamat dan berkesan
- Pertimbangan keselamatan penting semasa membangunkan Ejen AI.
- Cara melindungi data dan privasi pengguna semasa membangunkan Ejen AI.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan mengetahui cara untuk:

- Mengenal pasti dan mengurangkan risiko semasa mencipta Ejen AI.
- Melaksanakan langkah keselamatan untuk memastikan data dan akses diurus dengan sewajarnya.
- Mencipta Ejen AI yang melindungi privasi data dan memberikan pengalaman pengguna yang berkualiti.

## Keselamatan

Mari kita lihat dahulu cara membina aplikasi berasaskan ejen yang selamat. Keselamatan bermaksud ejen AI beroperasi seperti yang direka bentuk. Sebagai pembangun aplikasi berasaskan ejen, kita mempunyai kaedah dan alat untuk memaksimumkan keselamatan:

### Membina Rangka Kerja Mesej Sistem

Jika anda pernah membina aplikasi AI menggunakan Model Bahasa Besar (LLM), anda tahu betapa pentingnya mereka bentuk gesaan sistem atau mesej sistem yang mantap. Gesaan ini menetapkan peraturan meta, arahan dan garis panduan tentang cara LLM akan berinteraksi dengan pengguna dan data.

Bagi Ejen AI, gesaan sistem lebih penting lagi kerana Ejen AI memerlukan arahan yang sangat khusus untuk menyelesaikan tugasan yang telah kita reka untuk mereka.

Untuk mencipta gesaan sistem yang boleh diskalakan, kita boleh menggunakan rangka kerja mesej sistem untuk membina satu atau lebih ejen dalam aplikasi kita:

![Membina Rangka Kerja Mesej Sistem](../../../translated_images/ms/system-message-framework.3a97368c92d11d68.webp)

#### Langkah 1: Cipta Mesej Sistem Meta 

Gesaan meta akan digunakan oleh LLM untuk menjana gesaan sistem bagi ejen yang kita cipta. Kita mereka bentuknya sebagai templat supaya kita dapat mencipta berbilang ejen dengan cekap jika perlu.

Berikut ialah contoh mesej sistem meta yang akan kita berikan kepada LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Langkah 2: Cipta gesaan asas

Langkah seterusnya ialah mencipta gesaan asas untuk menerangkan Ejen AI. Anda hendaklah menyertakan peranan ejen, tugasan yang akan dilaksanakan oleh ejen itu, serta tanggungjawab lain yang berkaitan.

Berikut ialah contoh:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Langkah 3: Berikan Mesej Sistem Asas kepada LLM

Kini kita boleh mengoptimumkan mesej sistem ini dengan memberikan mesej sistem meta sebagai mesej sistem, bersama-sama mesej sistem asas kita.

Ini akan menghasilkan mesej sistem yang direka bentuk dengan lebih baik untuk membimbing ejen AI kita:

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

#### Langkah 4: Ulang dan Perbaik

Kelebihan rangka kerja mesej sistem ini ialah ia memudahkan penskalaan penciptaan mesej sistem untuk berbilang ejen, di samping membolehkan anda memperbaik mesej sistem dari semasa ke semasa. Jarang sekali mesej sistem berfungsi dengan sempurna untuk keseluruhan kes penggunaan anda pada percubaan pertama. Keupayaan untuk membuat pelarasan kecil dan penambahbaikan dengan mengubah mesej sistem asas dan menjalankannya melalui sistem membolehkan anda membandingkan dan menilai hasilnya.

## Memahami Ancaman

Untuk membina ejen AI yang boleh dipercayai, penting untuk memahami dan mengurangkan risiko serta ancaman terhadap ejen AI anda. Mari kita lihat beberapa daripada pelbagai ancaman terhadap ejen AI dan cara anda boleh merancang serta membuat persediaan dengan lebih baik untuk menghadapinya.

![Memahami Ancaman](../../../translated_images/ms/understanding-threats.89edeada8a97fc0f.webp)

### Tugasan dan Arahan

**Penerangan:** Penyerang cuba mengubah arahan atau matlamat ejen AI melalui gesaan atau manipulasi input.

**Langkah Pengurangan Risiko**: Laksanakan semakan pengesahan dan penapis input untuk mengesan gesaan yang berpotensi berbahaya sebelum diproses oleh Ejen AI. Memandangkan serangan ini biasanya memerlukan interaksi yang kerap dengan Ejen, mengehadkan bilangan giliran dalam perbualan ialah satu lagi cara untuk mencegah jenis serangan ini.

### Akses kepada Sistem Kritikal

**Penerangan**: Jika ejen AI mempunyai akses kepada sistem dan perkhidmatan yang menyimpan data sensitif, penyerang boleh menjejaskan komunikasi antara ejen dengan perkhidmatan tersebut. Serangan ini boleh dilakukan secara langsung atau melalui cubaan tidak langsung untuk mendapatkan maklumat tentang sistem tersebut melalui ejen.

**Langkah Pengurangan Risiko**: Ejen AI seharusnya hanya diberikan akses kepada sistem apabila diperlukan, bagi mencegah jenis serangan ini. Komunikasi antara ejen dengan sistem juga hendaklah selamat. Melaksanakan pengesahan dan kawalan akses ialah satu lagi cara untuk melindungi maklumat ini.

### Beban Berlebihan pada Sumber dan Perkhidmatan

**Penerangan:** Ejen AI boleh mengakses pelbagai alat dan perkhidmatan untuk menyelesaikan tugasan. Penyerang boleh menyalahgunakan keupayaan ini untuk menyerang perkhidmatan tersebut dengan menghantar permintaan dalam jumlah yang besar melalui Ejen AI, yang mungkin mengakibatkan kegagalan sistem atau kos yang tinggi.

**Langkah Pengurangan Risiko:** Laksanakan dasar untuk mengehadkan bilangan permintaan yang boleh dibuat oleh ejen AI kepada sesuatu perkhidmatan. Mengehadkan bilangan giliran perbualan dan permintaan kepada ejen AI anda ialah satu lagi cara untuk mencegah jenis serangan ini.

### Peracunan Pangkalan Pengetahuan

**Penerangan:** Jenis serangan ini tidak menyasarkan ejen AI secara langsung, sebaliknya menyasarkan pangkalan pengetahuan dan perkhidmatan lain yang akan digunakan oleh ejen AI. Serangan ini boleh melibatkan kerosakan pada data atau maklumat yang akan digunakan oleh ejen AI untuk menyelesaikan tugasan, lalu menyebabkan respons kepada pengguna menjadi berat sebelah atau tidak disengajakan.

**Langkah Pengurangan Risiko:** Lakukan pengesahan berkala terhadap data yang akan digunakan oleh ejen AI dalam aliran kerjanya. Pastikan akses kepada data ini selamat dan data hanya diubah oleh individu yang dipercayai untuk mengelakkan jenis serangan ini.

### Ralat Berantai

**Penerangan:** Ejen AI mengakses pelbagai alat dan perkhidmatan untuk menyelesaikan tugasan. Ralat yang berpunca daripada penyerang boleh menyebabkan kegagalan pada sistem lain yang disambungkan kepada ejen AI, lalu menjadikan serangan itu lebih meluas dan lebih sukar untuk dikenal pasti puncanya.

**Langkah Pengurangan Risiko**: Salah satu cara untuk mengelakkan perkara ini adalah dengan memastikan Ejen AI beroperasi dalam persekitaran yang terhad, seperti melaksanakan tugasan dalam bekas Docker, bagi mencegah serangan sistem secara langsung. Mewujudkan mekanisme sandaran dan logik percubaan semula apabila sistem tertentu memberikan respons ralat ialah satu lagi cara untuk mencegah kegagalan sistem yang lebih besar.

## Manusia dalam Gelung

Satu lagi cara berkesan untuk membina sistem Ejen AI yang boleh dipercayai adalah dengan menggunakan pendekatan manusia dalam gelung. Pendekatan ini mewujudkan aliran yang membolehkan pengguna memberikan maklum balas kepada Ejen semasa proses dijalankan. Pengguna pada asasnya bertindak sebagai ejen dalam sistem berbilang ejen dengan memberikan kelulusan atau menghentikan proses yang sedang berjalan.

![Manusia dalam Gelung](../../../translated_images/ms/human-in-the-loop.5f0068a678f62f4f.webp)

Berikut ialah cebisan kod yang menggunakan Microsoft Agent Framework untuk menunjukkan cara konsep ini dilaksanakan:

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

Membina ejen AI yang boleh dipercayai memerlukan reka bentuk yang teliti, langkah keselamatan yang mantap dan penambahbaikan berterusan. Dengan melaksanakan sistem gesaan meta berstruktur, memahami ancaman yang berpotensi dan menggunakan strategi pengurangan risiko, pembangun boleh mencipta ejen AI yang selamat dan berkesan. Selain itu, pendekatan manusia dalam gelung memastikan ejen AI kekal sejajar dengan keperluan pengguna sambil meminimumkan risiko. Seiring dengan perkembangan AI, sikap proaktif terhadap keselamatan, privasi dan pertimbangan etika akan menjadi kunci untuk memupuk kepercayaan dan kebolehpercayaan dalam sistem berasaskan AI.

## Contoh Kod

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Demonstrasi langkah demi langkah rangka kerja mesej sistem gesaan meta.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Gerbang kelulusan sebelum tindakan, pengelasan tahap risiko dan pengelogan audit untuk ejen yang boleh dipercayai.

### Ada Lagi Soalan tentang Membina Ejen AI yang Boleh Dipercayai?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menyertai sesi waktu konsultasi dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">AI Bertanggungjawab untuk Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Penilaian dan kebolehcerapan dalam Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Mesej sistem keselamatan</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Templat Penilaian Risiko</a>

## Pelajaran Sebelumnya

[RAG Berasaskan Ejen](../05-agentic-rag/README.md)

## Pelajaran Seterusnya

[Corak Reka Bentuk Perancangan](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->