[![Reka Bentuk Berbilang Ejen](../../../translated_images/ms/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klik imej di atas untuk menonton video pelajaran ini)_
# Metakognisi dalam Ejen AI

## Pengenalan

[Buku nota Python](./code_samples/09-python-agent-framework.ipynb) dijalankan dalam projek Foundry menggunakan log masuk CLI anda. Ikuti [persediaan kursus](../00-course-setup/README.md#verify-your-setup); kunci API yang ditunjukkan dalam contoh berasingan di bawah tidak diperlukan untuk buku nota ini.

Selamat datang ke pelajaran tentang metakognisi dalam ejen AI! Bab ini direka untuk pemula yang ingin tahu tentang cara ejen AI boleh memikirkan proses pemikiran mereka sendiri. Pada akhir pelajaran ini, anda akan memahami konsep utama dan dilengkapi dengan contoh praktikal untuk menerapkan metakognisi dalam reka bentuk ejen AI.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan dapat:

1. Memahami implikasi gelung penaakulan dalam takrifan ejen.
2. Menggunakan teknik perancangan dan penilaian untuk membantu ejen membetulkan diri.
3. Mencipta ejen anda sendiri yang mampu memanipulasi kod untuk menyelesaikan tugas.

## Pengenalan kepada Metakognisi

Metakognisi merujuk kepada proses kognitif aras tinggi yang melibatkan pemikiran tentang pemikiran seseorang itu sendiri. Bagi ejen AI, ini bermakna mereka mampu menilai dan melaraskan tindakan berdasarkan kesedaran kendiri dan pengalaman lalu. Metakognisi, atau "berfikir tentang pemikiran," ialah konsep penting dalam pembangunan sistem AI beragen. Ia melibatkan sistem AI yang menyedari proses dalamannya sendiri dan mampu memantau, mengawal selia dan menyesuaikan tingkah lakunya sewajarnya. Sama seperti yang kita lakukan apabila kita memahami suasana sekeliling atau melihat sesuatu masalah. Kesedaran kendiri ini boleh membantu sistem AI membuat keputusan yang lebih baik, mengenal pasti kesilapan dan meningkatkan prestasinya dari semasa ke semasa—sekali lagi mengaitkannya dengan ujian Turing dan perdebatan tentang sama ada AI akan mengambil alih.

Dalam konteks sistem AI beragen, metakognisi boleh membantu menangani beberapa cabaran, seperti:
- Ketelusan: Memastikan sistem AI dapat menerangkan penaakulan dan keputusannya.
- Penaakulan: Meningkatkan keupayaan sistem AI untuk mensintesis maklumat dan membuat keputusan yang wajar.
- Penyesuaian: Membolehkan sistem AI menyesuaikan diri dengan persekitaran baharu dan keadaan yang berubah-ubah.
- Persepsi: Meningkatkan ketepatan sistem AI dalam mengenali dan mentafsir data daripada persekitarannya.

### Apakah Metakognisi?

Metakognisi, atau "berfikir tentang pemikiran," ialah proses kognitif aras tinggi yang melibatkan kesedaran kendiri dan kawal selia kendiri proses kognitif seseorang. Dalam bidang AI, metakognisi membolehkan ejen menilai dan menyesuaikan strategi serta tindakan mereka, lalu meningkatkan keupayaan menyelesaikan masalah dan membuat keputusan. Dengan memahami metakognisi, anda boleh mereka bentuk ejen AI yang bukan sahaja lebih pintar, tetapi juga lebih mudah menyesuaikan diri dan cekap. Dalam metakognisi sebenar, anda akan melihat AI membuat penaakulan secara jelas tentang penaakulannya sendiri.

Contoh: “Saya mengutamakan penerbangan yang lebih murah kerana… saya mungkin terlepas penerbangan terus, jadi biar saya semak semula.”.
Menjejaki cara atau sebab ia memilih laluan tertentu.
- Menyedari bahawa ia melakukan kesilapan kerana terlalu bergantung pada pilihan pengguna kali terakhir, lalu ia mengubah strategi membuat keputusannya dan bukan sekadar cadangan akhir.
- Mendiagnosis corak seperti, “Setiap kali saya melihat pengguna menyebut ‘terlalu sesak,’ saya bukan sahaja patut membuang tarikan tertentu, tetapi juga memikirkan bahawa kaedah saya memilih ‘tarikan utama’ itu cacat jika saya sentiasa menyusunnya mengikut populariti.”

### Kepentingan Metakognisi dalam Ejen AI

Metakognisi memainkan peranan penting dalam reka bentuk ejen AI atas beberapa sebab:

![Kepentingan Metakognisi](../../../translated_images/ms/importance-of-metacognition.b381afe9aae352f7.webp)

- Refleksi Kendiri: Ejen boleh menilai prestasi sendiri dan mengenal pasti bidang yang perlu diperbaik.
- Kebolehsuaian: Ejen boleh mengubah suai strategi berdasarkan pengalaman lalu dan persekitaran yang berubah-ubah.
- Pembetulan Ralat: Ejen boleh mengesan dan membetulkan ralat secara autonomi, lalu menghasilkan keputusan yang lebih tepat.
- Pengurusan Sumber: Ejen boleh mengoptimumkan penggunaan sumber seperti masa dan kuasa pengkomputeran dengan merancang dan menilai tindakan mereka.

## Komponen Ejen AI

Sebelum mendalami proses metakognitif, penting untuk memahami komponen asas ejen AI. Ejen AI biasanya terdiri daripada:

- Persona: Personaliti dan ciri-ciri ejen yang menentukan cara ia berinteraksi dengan pengguna.
- Alat: Keupayaan dan fungsi yang boleh dilakukan oleh ejen.
- Kemahiran: Pengetahuan dan kepakaran yang dimiliki oleh ejen.

Komponen ini bekerjasama untuk membentuk "unit kepakaran" yang boleh melaksanakan tugas tertentu.

**Contoh**:
Pertimbangkan ejen pelancongan, perkhidmatan ejen yang bukan sahaja merancang percutian anda tetapi juga melaraskan laluannya berdasarkan data masa nyata dan pengalaman perjalanan pelanggan terdahulu.

### Contoh: Metakognisi dalam Perkhidmatan Ejen Pelancongan

Bayangkan anda sedang mereka bentuk perkhidmatan ejen pelancongan berasaskan AI. Ejen ini, "Travel Agent," membantu pengguna merancang percutian mereka. Untuk menerapkan metakognisi, Travel Agent perlu menilai dan melaraskan tindakannya berdasarkan kesedaran kendiri dan pengalaman lalu. Beginilah metakognisi boleh memainkan peranan:

#### Tugas Semasa

Tugas semasa ialah membantu pengguna merancang perjalanan ke Paris.

#### Langkah untuk Menyelesaikan Tugas

1. **Kumpulkan Pilihan Pengguna**: Tanya pengguna tentang tarikh perjalanan, bajet, minat (cth., muzium, masakan, membeli-belah) dan sebarang keperluan khusus.
2. **Dapatkan Maklumat**: Cari pilihan penerbangan, penginapan, tarikan dan restoran yang sepadan dengan pilihan pengguna.
3. **Jana Cadangan**: Berikan jadual perjalanan yang diperibadikan dengan butiran penerbangan, tempahan hotel dan aktiviti yang dicadangkan.
4. **Laraskan Berdasarkan Maklum Balas**: Minta maklum balas pengguna tentang cadangan itu dan buat pelarasan yang diperlukan.

#### Sumber yang Diperlukan

- Akses kepada pangkalan data tempahan penerbangan dan hotel.
- Maklumat tentang tarikan dan restoran di Paris.
- Data maklum balas pengguna daripada interaksi terdahulu.

#### Pengalaman dan Refleksi Kendiri

Travel Agent menggunakan metakognisi untuk menilai prestasinya dan belajar daripada pengalaman lalu. Contohnya:

1. **Menganalisis Maklum Balas Pengguna**: Travel Agent menyemak maklum balas pengguna untuk menentukan cadangan yang diterima baik dan yang tidak. Ia melaraskan cadangan pada masa hadapan sewajarnya.
2. **Kebolehsuaian**: Jika pengguna pernah menyatakan bahawa mereka tidak menyukai tempat yang sesak, Travel Agent akan mengelakkan daripada mencadangkan tempat pelancongan popular pada waktu puncak pada masa hadapan.
3. **Pembetulan Ralat**: Jika Travel Agent melakukan kesilapan dalam tempahan terdahulu, seperti mencadangkan hotel yang telah penuh ditempah, ia akan belajar untuk menyemak ketersediaan dengan lebih teliti sebelum membuat cadangan.

#### Contoh Praktikal untuk Pembangun

Berikut ialah contoh ringkas rupa kod Travel Agent apabila metakognisi diterapkan:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### Mengapa Metakognisi Penting

- **Refleksi Kendiri**: Ejen boleh menganalisis prestasi mereka dan mengenal pasti bidang yang perlu diperbaik.
- **Kebolehsuaian**: Ejen boleh mengubah suai strategi berdasarkan maklum balas dan keadaan yang berubah-ubah.
- **Pembetulan Ralat**: Ejen boleh mengesan dan membetulkan kesilapan secara autonomi.
- **Pengurusan Sumber**: Ejen boleh mengoptimumkan penggunaan sumber seperti masa dan kuasa pengkomputeran.

Dengan menerapkan metakognisi, Travel Agent boleh memberikan cadangan perjalanan yang lebih diperibadikan dan tepat, sekali gus meningkatkan pengalaman pengguna secara keseluruhan.

---

## 2. Perancangan dalam Ejen

Perancangan ialah komponen penting dalam tingkah laku ejen AI. Ia melibatkan penyusunan langkah-langkah yang diperlukan untuk mencapai matlamat, dengan mengambil kira keadaan semasa, sumber dan halangan yang mungkin timbul.

### Elemen Perancangan

- **Tugas Semasa**: Takrifkan tugas dengan jelas.
- **Langkah untuk Menyelesaikan Tugas**: Pecahkan tugas kepada langkah-langkah yang mudah diurus.
- **Sumber yang Diperlukan**: Kenal pasti sumber yang diperlukan.
- **Pengalaman**: Gunakan pengalaman lalu untuk memaklumkan perancangan.

**Contoh**:
Berikut ialah langkah-langkah yang perlu diambil oleh Travel Agent untuk membantu pengguna merancang perjalanan dengan berkesan:

### Langkah untuk Travel Agent

1. **Kumpulkan Pilihan Pengguna**
   - Tanya pengguna tentang butiran tarikh perjalanan, bajet, minat dan sebarang keperluan khusus.
   - Contoh: "Bilakah anda merancang untuk melancong?" "Berapakah julat bajet anda?" "Apakah aktiviti yang anda gemari semasa bercuti?"

2. **Dapatkan Maklumat**
   - Cari pilihan perjalanan yang berkaitan berdasarkan pilihan pengguna.
   - **Penerbangan**: Cari penerbangan yang tersedia dalam lingkungan bajet pengguna dan pada tarikh perjalanan pilihan mereka.
   - **Penginapan**: Cari hotel atau hartanah sewaan yang sepadan dengan pilihan pengguna dari segi lokasi, harga dan kemudahan.
   - **Tarikan dan Restoran**: Kenal pasti tarikan popular, aktiviti dan pilihan tempat makan yang selaras dengan minat pengguna.

3. **Jana Cadangan**
   - Himpunkan maklumat yang diperoleh menjadi jadual perjalanan yang diperibadikan.
   - Berikan butiran seperti pilihan penerbangan, tempahan hotel dan aktiviti yang dicadangkan, sambil memastikan cadangan disesuaikan dengan pilihan pengguna.

4. **Bentangkan Jadual Perjalanan kepada Pengguna**
   - Kongsikan jadual perjalanan yang dicadangkan dengan pengguna untuk disemak.
   - Contoh: "Berikut ialah jadual perjalanan yang dicadangkan untuk perjalanan anda ke Paris. Jadual ini merangkumi butiran penerbangan, tempahan hotel serta senarai aktiviti dan restoran yang disyorkan. Beritahu saya pendapat anda!"

5. **Kumpulkan Maklum Balas**
   - Minta maklum balas pengguna tentang jadual perjalanan yang dicadangkan.
   - Contoh: "Adakah anda menyukai pilihan penerbangan ini?" "Adakah hotel ini sesuai dengan keperluan anda?" "Adakah terdapat sebarang aktiviti yang ingin anda tambah atau buang?"

6. **Laraskan Berdasarkan Maklum Balas**
   - Ubah suai jadual perjalanan berdasarkan maklum balas pengguna.
   - Buat perubahan yang diperlukan pada cadangan penerbangan, penginapan dan aktiviti agar lebih sepadan dengan pilihan pengguna.

7. **Pengesahan Akhir**
   - Bentangkan jadual perjalanan yang dikemas kini kepada pengguna untuk pengesahan akhir.
   - Contoh: "Saya telah membuat pelarasan berdasarkan maklum balas anda. Berikut ialah jadual perjalanan yang dikemas kini. Adakah semuanya kelihatan baik?"

8. **Tempah dan Sahkan Tempahan**
   - Setelah pengguna meluluskan jadual perjalanan, teruskan dengan menempah penerbangan, penginapan dan sebarang aktiviti yang telah dirancang.
   - Hantar butiran pengesahan kepada pengguna.

9. **Berikan Sokongan Berterusan**
   - Sentiasa bersedia untuk membantu pengguna dengan sebarang perubahan atau permintaan tambahan sebelum dan semasa perjalanan mereka.
   - Contoh: "Jika anda memerlukan bantuan lanjut semasa perjalanan, sila hubungi saya pada bila-bila masa!"

### Contoh Interaksi

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. Sistem RAG Pembetulan

Mula-mula, mari kita fahami perbezaan antara Alat RAG dengan Pemuatan Konteks Awal

![RAG berbanding Pemuatan Konteks](../../../translated_images/ms/rag-vs-context.9eae588520c00921.webp)

### Penjanaan Diperkukuh dengan Pengambilan (RAG)

RAG menggabungkan sistem pengambilan dengan model generatif. Apabila pertanyaan dibuat, sistem pengambilan mengambil dokumen atau data yang berkaitan daripada sumber luaran, dan maklumat yang diperoleh ini digunakan untuk memperkukuh input kepada model generatif. Ini membantu model menjana respons yang lebih tepat dan berkaitan dengan konteks.

Dalam sistem RAG, ejen mendapatkan maklumat berkaitan daripada pangkalan pengetahuan dan menggunakannya untuk menjana respons atau tindakan yang sesuai.

### Pendekatan RAG Pembetulan

Pendekatan RAG Pembetulan menumpukan pada penggunaan teknik RAG untuk membetulkan ralat dan meningkatkan ketepatan ejen AI. Ini melibatkan:

1. **Teknik Pemberian Prompt**: Menggunakan prompt khusus untuk membimbing ejen mendapatkan maklumat yang berkaitan.
2. **Alat**: Melaksanakan algoritma dan mekanisme yang membolehkan ejen menilai perkaitan maklumat yang diperoleh dan menjana respons yang tepat.
3. **Penilaian**: Menilai prestasi ejen secara berterusan dan membuat pelarasan untuk meningkatkan ketepatan serta kecekapannya.

#### Contoh: RAG Pembetulan dalam Ejen Carian

Pertimbangkan ejen carian yang mendapatkan maklumat daripada web untuk menjawab pertanyaan pengguna. Pendekatan RAG Pembetulan mungkin melibatkan:

1. **Teknik Pemberian Prompt**: Merumuskan pertanyaan carian berdasarkan input pengguna.
2. **Alat**: Menggunakan pemprosesan bahasa semula jadi dan algoritma pembelajaran mesin untuk menyusun kedudukan serta menapis hasil carian.
3. **Penilaian**: Menganalisis maklum balas pengguna untuk mengenal pasti dan membetulkan ketidaktepatan dalam maklumat yang diperoleh.

### RAG Pembetulan dalam Travel Agent

RAG Pembetulan (Penjanaan Diperkukuh dengan Pengambilan) meningkatkan keupayaan AI untuk mendapatkan dan menjana maklumat sambil membetulkan sebarang ketidaktepatan. Mari lihat cara Travel Agent boleh menggunakan pendekatan RAG Pembetulan untuk memberikan cadangan perjalanan yang lebih tepat dan berkaitan.

Ini melibatkan:

- **Teknik Pemberian Prompt:** Menggunakan prompt khusus untuk membimbing ejen mendapatkan maklumat yang berkaitan.
- **Alat:** Melaksanakan algoritma dan mekanisme yang membolehkan ejen menilai perkaitan maklumat yang diperoleh dan menjana respons yang tepat.
- **Penilaian:** Menilai prestasi ejen secara berterusan dan membuat pelarasan untuk meningkatkan ketepatan serta kecekapannya.

#### Langkah Melaksanakan RAG Pembetulan dalam Travel Agent

1. **Interaksi Awal dengan Pengguna**
   - Travel Agent mengumpulkan pilihan awal daripada pengguna, seperti destinasi, tarikh perjalanan, bajet dan minat.
   - Contoh:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Pengambilan Maklumat**
   - Travel Agent mendapatkan maklumat tentang penerbangan, penginapan, tarikan dan restoran berdasarkan pilihan pengguna.
   - Contoh:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Menjana Cadangan Awal**
   - Travel Agent menggunakan maklumat yang diperoleh untuk menjana jadual perjalanan yang diperibadikan.
   - Contoh:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Mengumpulkan Maklum Balas Pengguna**
   - Travel Agent meminta maklum balas pengguna tentang cadangan awal.
   - Contoh:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proses RAG Pembetulan**
   - **Teknik Pemberian Prompt**: Travel Agent merumuskan pertanyaan carian baharu berdasarkan maklum balas pengguna.
     - Contoh:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Alat**: Travel Agent menggunakan algoritma untuk menyusun kedudukan dan menapis hasil carian baharu, dengan memberi penekanan pada perkaitan berdasarkan maklum balas pengguna.
     - Contoh:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Penilaian**: Travel Agent menilai perkaitan dan ketepatan cadangannya secara berterusan dengan menganalisis maklum balas pengguna dan membuat pelarasan yang diperlukan.
     - Contoh:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Contoh Praktikal

Berikut ialah contoh kod Python ringkas yang menerapkan pendekatan RAG Pembetulan dalam Travel Agent:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### Pemuatan Konteks Awal

Pemuatan Konteks Awal melibatkan pemuatan konteks atau maklumat latar belakang yang relevan ke dalam model sebelum memproses pertanyaan. Ini bermaksud model mempunyai akses kepada maklumat ini sejak awal, yang dapat membantunya menjana respons yang lebih bermaklumat tanpa perlu mendapatkan data tambahan semasa proses berlangsung.

Berikut ialah contoh ringkas tentang rupa pemuatan konteks awal untuk aplikasi ejen pelancongan dalam Python:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### Penjelasan

1. **Pemulaan (kaedah `__init__`)**: Kelas `TravelAgent` memuatkan terlebih dahulu kamus yang mengandungi maklumat tentang destinasi popular seperti Paris, Tokyo, New York dan Sydney. Kamus ini merangkumi butiran seperti negara, mata wang, bahasa dan tarikan utama bagi setiap destinasi.

2. **Mendapatkan Maklumat (kaedah `get_destination_info`)**: Apabila pengguna bertanya tentang destinasi tertentu, kaedah `get_destination_info` mendapatkan maklumat yang relevan daripada kamus konteks yang telah dimuatkan terlebih dahulu.

Dengan memuatkan konteks terlebih dahulu, aplikasi ejen pelancongan dapat menjawab pertanyaan pengguna dengan pantas tanpa perlu mendapatkan maklumat ini daripada sumber luaran dalam masa nyata. Ini menjadikan aplikasi lebih cekap dan responsif.

### Memulakan Pelan dengan Matlamat Sebelum Melakukan Lelaran

Memulakan pelan dengan matlamat bermaksud bermula dengan objektif atau hasil sasaran yang jelas. Dengan menetapkan matlamat ini lebih awal, model boleh menggunakannya sebagai panduan sepanjang proses berlelaran. Ini membantu memastikan setiap lelaran membawa hasil lebih dekat kepada pencapaian yang diingini, sekali gus menjadikan proses lebih cekap dan tertumpu.

Berikut ialah contoh cara anda boleh memulakan pelan perjalanan dengan matlamat sebelum melakukan lelaran untuk ejen pelancongan dalam Python:

### Senario

Seorang ejen pelancongan ingin merancang percutian yang disesuaikan untuk pelanggan. Matlamatnya adalah untuk mencipta jadual perjalanan yang memaksimumkan kepuasan pelanggan berdasarkan keutamaan dan bajet mereka.

### Langkah-langkah

1. Tentukan keutamaan dan bajet pelanggan.
2. Mulakan pelan awal berdasarkan keutamaan ini.
3. Lakukan lelaran untuk memperhalus pelan, dengan mengoptimumkannya demi kepuasan pelanggan.

#### Kod Python

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### Penjelasan Kod

1. **Pemulaan (kaedah `__init__`)**: Kelas `TravelAgent` dimulakan dengan senarai destinasi yang berpotensi, yang masing-masing mempunyai atribut seperti nama, kos dan jenis aktiviti.

2. **Memulakan Pelan (kaedah `bootstrap_plan`)**: Kaedah ini mencipta pelan perjalanan awal berdasarkan keutamaan dan bajet pelanggan. Kaedah ini mengulangi senarai destinasi dan menambahkannya kepada pelan jika sepadan dengan keutamaan pelanggan dan menepati bajet.

3. **Memadankan Keutamaan (kaedah `match_preferences`)**: Kaedah ini menyemak sama ada sesuatu destinasi sepadan dengan keutamaan pelanggan.

4. **Melakukan Lelaran pada Pelan (kaedah `iterate_plan`)**: Kaedah ini memperhalus pelan awal dengan cuba menggantikan setiap destinasi dalam pelan dengan pilihan yang lebih sesuai, sambil mengambil kira keutamaan dan kekangan bajet pelanggan.

5. **Mengira Kos (kaedah `calculate_cost`)**: Kaedah ini mengira jumlah kos pelan semasa, termasuk destinasi baharu yang berpotensi.

#### Contoh Penggunaan

- **Pelan Awal**: Ejen pelancongan mencipta pelan awal berdasarkan keutamaan pelanggan untuk bersiar-siar dan bajet sebanyak $2000.
- **Pelan yang Diperhalus**: Ejen pelancongan melakukan lelaran pada pelan, mengoptimumkannya mengikut keutamaan dan bajet pelanggan.

Dengan memulakan pelan dengan matlamat yang jelas (cth., memaksimumkan kepuasan pelanggan) dan melakukan lelaran untuk memperhalus pelan, ejen pelancongan boleh mencipta jadual perjalanan yang disesuaikan dan dioptimumkan untuk pelanggan. Pendekatan ini memastikan pelan perjalanan sejajar dengan keutamaan dan bajet pelanggan sejak awal, serta bertambah baik pada setiap lelaran.

### Memanfaatkan LLM untuk Penyusunan Semula Kedudukan dan Pemarkahan

Model Bahasa Besar (LLM) boleh digunakan untuk menyusun semula kedudukan dan memberikan skor dengan menilai kerelevanan dan kualiti dokumen yang diperoleh atau respons yang dijana. Begini cara proses ini berfungsi:

**Pengambilan:** Langkah pengambilan awal mendapatkan sekumpulan dokumen atau respons calon berdasarkan pertanyaan.

**Penyusunan semula kedudukan:** LLM menilai calon ini dan menyusun semula kedudukannya berdasarkan kerelevanan dan kualiti. Langkah ini memastikan maklumat yang paling relevan dan berkualiti tinggi dipaparkan terlebih dahulu.

**Pemarkahan:** LLM memberikan skor kepada setiap calon, yang mencerminkan kerelevanan dan kualitinya. Ini membantu memilih respons atau dokumen terbaik untuk pengguna.

Dengan memanfaatkan LLM untuk penyusunan semula kedudukan dan pemarkahan, sistem boleh memberikan maklumat yang lebih tepat dan relevan dari segi konteks, sekali gus meningkatkan pengalaman pengguna secara keseluruhan.

Berikut ialah contoh cara ejen pelancongan boleh menggunakan Model Bahasa Besar (LLM) untuk menyusun semula kedudukan dan memberikan skor kepada destinasi perjalanan berdasarkan keutamaan pengguna dalam Python:

#### Senario - Perjalanan berdasarkan Keutamaan

Seorang ejen pelancongan ingin mengesyorkan destinasi perjalanan terbaik kepada pelanggan berdasarkan keutamaan mereka. LLM akan membantu menyusun semula kedudukan dan memberikan skor kepada destinasi bagi memastikan pilihan yang paling relevan dipaparkan.

#### Langkah-langkah:

1. Kumpulkan keutamaan pengguna.
2. Dapatkan senarai destinasi perjalanan yang berpotensi.
3. Gunakan LLM untuk menyusun semula kedudukan dan memberikan skor kepada destinasi berdasarkan keutamaan pengguna.

Begini cara anda boleh mengemas kini contoh sebelumnya untuk menggunakan Azure OpenAI Services:

#### Keperluan

1. Anda perlu mempunyai langganan Azure.
2. Cipta sumber Azure OpenAI dan dapatkan kunci API anda.

#### Contoh Kod Python

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### Penjelasan Kod - Preference Booker

1. **Pemulaan**: Kelas `TravelAgent` dimulakan dengan senarai destinasi perjalanan yang berpotensi, yang masing-masing mempunyai atribut seperti nama dan huraian.

2. **Mendapatkan Cadangan (kaedah `get_recommendations`)**: Kaedah ini menjana gesaan untuk perkhidmatan Azure OpenAI berdasarkan keutamaan pengguna dan membuat permintaan HTTP POST kepada API Azure OpenAI untuk mendapatkan destinasi yang telah disusun semula kedudukannya dan diberikan skor.

3. **Menjana Gesaan (kaedah `generate_prompt`)**: Kaedah ini membina gesaan untuk Azure OpenAI, termasuk keutamaan pengguna dan senarai destinasi. Gesaan tersebut membimbing model untuk menyusun semula kedudukan dan memberikan skor kepada destinasi berdasarkan keutamaan yang diberikan.

4. **Panggilan API**: Pustaka `requests` digunakan untuk membuat permintaan HTTP POST kepada titik akhir API Azure OpenAI. Respons tersebut mengandungi destinasi yang telah disusun semula kedudukannya dan diberikan skor.

5. **Contoh Penggunaan**: Ejen pelancongan mengumpulkan keutamaan pengguna (cth., minat terhadap aktiviti bersiar-siar dan budaya yang pelbagai) dan menggunakan perkhidmatan Azure OpenAI untuk mendapatkan cadangan destinasi perjalanan yang telah disusun semula kedudukannya dan diberikan skor.

Pastikan anda menggantikan `your_azure_openai_api_key` dengan kunci API Azure OpenAI sebenar anda dan `https://your-endpoint.com/...` dengan URL titik akhir sebenar bagi penggunaan Azure OpenAI anda.

Dengan memanfaatkan LLM untuk penyusunan semula kedudukan dan pemarkahan, ejen pelancongan boleh memberikan cadangan perjalanan yang lebih diperibadikan dan relevan kepada pelanggan, sekali gus meningkatkan pengalaman mereka secara keseluruhan.

### RAG: Teknik Pemberian Gesaan berbanding Alat

Penjanaan Terimbuh Pengambilan (RAG) boleh menjadi teknik pemberian gesaan dan juga alat dalam pembangunan ejen AI. Memahami perbezaan antara kedua-duanya dapat membantu anda memanfaatkan RAG dengan lebih berkesan dalam projek anda.

#### RAG sebagai Teknik Pemberian Gesaan

**Apakah maksudnya?**

- Sebagai teknik pemberian gesaan, RAG melibatkan pembentukan pertanyaan atau gesaan khusus untuk membimbing pengambilan maklumat relevan daripada korpus atau pangkalan data yang besar. Maklumat ini kemudiannya digunakan untuk menjana respons atau tindakan.

**Cara ia berfungsi:**

1. **Bentuk Gesaan**: Cipta gesaan atau pertanyaan yang tersusun dengan baik berdasarkan tugas yang sedang dilakukan atau input pengguna.
2. **Dapatkan Maklumat**: Gunakan gesaan untuk mencari data yang relevan daripada pangkalan pengetahuan atau set data sedia ada.
3. **Jana Respons**: Gabungkan maklumat yang diperoleh dengan model AI generatif untuk menghasilkan respons yang menyeluruh dan koheren.

**Contoh dalam Ejen Pelancongan**:

- Input Pengguna: "Saya mahu melawat muzium di Paris."
- Gesaan: "Cari muzium terbaik di Paris."
- Maklumat yang Diperoleh: Butiran tentang Muzium Louvre, Musée d'Orsay dan sebagainya.
- Respons yang Dijana: "Berikut ialah beberapa muzium terbaik di Paris: Muzium Louvre, Musée d'Orsay dan Centre Pompidou."

#### RAG sebagai Alat

**Apakah maksudnya?**

- Sebagai alat, RAG ialah sistem bersepadu yang mengautomasikan proses pengambilan dan penjanaan, sekali gus memudahkan pembangun melaksanakan fungsi AI yang kompleks tanpa perlu membina gesaan secara manual untuk setiap pertanyaan.

**Cara ia berfungsi:**

1. **Penyepaduan**: Benamkan RAG dalam seni bina ejen AI, supaya ejen itu dapat mengendalikan tugas pengambilan dan penjanaan secara automatik.
2. **Pengautomatan**: Alat ini mengurus keseluruhan proses, daripada menerima input pengguna hingga menjana respons akhir, tanpa memerlukan gesaan khusus untuk setiap langkah.
3. **Kecekapan**: Meningkatkan prestasi ejen dengan memperkemas proses pengambilan dan penjanaan, sekali gus membolehkan respons yang lebih pantas dan tepat.

**Contoh dalam Ejen Pelancongan**:

- Input Pengguna: "Saya mahu melawat muzium di Paris."
- Alat RAG: Mendapatkan maklumat tentang muzium secara automatik dan menjana respons.
- Respons yang Dijana: "Berikut ialah beberapa muzium terbaik di Paris: Muzium Louvre, Musée d'Orsay dan Centre Pompidou."

### Perbandingan

| Aspek                 | Teknik Pemberian Gesaan                                        | Alat                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manual berbanding Automatik**| Pembentukan gesaan secara manual untuk setiap pertanyaan.               | Proses automatik untuk pengambilan dan penjanaan.       |
| **Kawalan**            | Memberikan lebih banyak kawalan ke atas proses pengambilan.             | Memperkemas dan mengautomasikan pengambilan dan penjanaan.|
| **Fleksibiliti**        | Membolehkan gesaan tersuai berdasarkan keperluan khusus.      | Lebih cekap untuk pelaksanaan berskala besar.       |
| **Kerumitan**         | Memerlukan pembentukan dan pelarasan gesaan.                  | Lebih mudah disepadukan dalam seni bina ejen AI. |

### Contoh Praktikal

**Contoh Teknik Pemberian Gesaan:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Contoh Alat:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### Menilai Kerelevanan

Penilaian kerelevanan ialah aspek penting dalam prestasi ejen AI. Penilaian ini memastikan maklumat yang diperoleh dan dijana oleh ejen sesuai, tepat dan berguna kepada pengguna. Mari kita terokai cara menilai kerelevanan dalam ejen AI, termasuk contoh dan teknik praktikal.

#### Konsep Utama dalam Penilaian Kerelevanan

1. **Kesedaran Konteks**:
   - Ejen mesti memahami konteks pertanyaan pengguna untuk mendapatkan dan menjana maklumat yang relevan.
   - Contoh: Jika pengguna bertanya tentang "restoran terbaik di Paris," ejen perlu mengambil kira keutamaan pengguna, seperti jenis masakan dan bajet.

2. **Ketepatan**:
   - Maklumat yang diberikan oleh ejen hendaklah betul dari segi fakta dan terkini.
   - Contoh: Mengesyorkan restoran yang sedang dibuka dan mempunyai ulasan yang baik, bukannya pilihan yang sudah lapuk atau ditutup.

3. **Niat Pengguna**:
   - Ejen perlu membuat inferens tentang niat pengguna di sebalik pertanyaan untuk memberikan maklumat yang paling relevan.
   - Contoh: Jika pengguna bertanya tentang "hotel mesra bajet," ejen perlu mengutamakan pilihan yang berpatutan.

4. **Gelung Maklum Balas**:
   - Mengumpul dan menganalisis maklum balas pengguna secara berterusan membantu ejen memperhalus proses penilaian kerelevanannya.
   - Contoh: Menggabungkan penilaian dan maklum balas pengguna tentang cadangan terdahulu untuk menambah baik respons pada masa hadapan.

#### Teknik Praktikal untuk Menilai Kerelevanan

1. **Pemarkahan Kerelevanan**:
   - Berikan skor kerelevanan kepada setiap item yang diperoleh berdasarkan sejauh mana item tersebut sepadan dengan pertanyaan dan keutamaan pengguna.
   - Contoh:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **Penapisan dan Penyusunan Kedudukan**:
   - Tapis item yang tidak relevan dan susun kedudukan item yang selebihnya berdasarkan skor kerelevanannya.
   - Contoh:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Pemprosesan Bahasa Semula Jadi (NLP)**:
   - Gunakan teknik NLP untuk memahami pertanyaan pengguna dan mendapatkan maklumat yang relevan.
   - Contoh:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Penyepaduan Maklum Balas Pengguna**:
   - Kumpulkan maklum balas pengguna tentang cadangan yang diberikan dan gunakannya untuk melaraskan penilaian kerelevanan pada masa hadapan.
   - Contoh:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Contoh: Menilai Kerelevanan dalam Ejen Pelancongan

Berikut ialah contoh praktikal tentang cara Ejen Pelancongan boleh menilai kerelevanan cadangan perjalanan:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### Carian berdasarkan Niat

Carian berdasarkan niat melibatkan pemahaman dan pentafsiran tujuan atau matlamat tersirat di sebalik pertanyaan pengguna untuk mendapatkan dan menjana maklumat yang paling relevan dan berguna. Pendekatan ini melangkaui pemadanan kata kunci semata-mata dan tertumpu pada pemahaman keperluan serta konteks sebenar pengguna.

#### Konsep Utama dalam Carian berdasarkan Niat

1. **Memahami Niat Pengguna**:
   - Niat pengguna boleh dikategorikan kepada tiga jenis utama: maklumat, navigasi dan transaksi.
     - **Niat Maklumat**: Pengguna mencari maklumat tentang sesuatu topik (cth., "Apakah muzium terbaik di Paris?").
     - **Niat Navigasi**: Pengguna mahu pergi ke tapak web atau halaman tertentu (cth., "Tapak web rasmi Muzium Louvre").
     - **Niat Transaksi**: Pengguna berhasrat untuk melakukan transaksi, seperti menempah penerbangan atau membuat pembelian (cth., "Tempah penerbangan ke Paris").

2. **Kesedaran Konteks**:
   - Menganalisis konteks pertanyaan pengguna membantu mengenal pasti niat mereka dengan tepat. Ini termasuk mempertimbangkan interaksi terdahulu, keutamaan pengguna dan butiran khusus pertanyaan semasa.

3. **Pemprosesan Bahasa Semula Jadi (NLP)**:
   - Teknik NLP digunakan untuk memahami dan mentafsir pertanyaan dalam bahasa semula jadi yang diberikan oleh pengguna. Ini merangkumi tugas seperti pengecaman entiti, analisis sentimen dan penghuraian pertanyaan.

4. **Pemperibadian**:
   - Memperibadikan hasil carian berdasarkan sejarah, keutamaan dan maklum balas pengguna meningkatkan kerelevanan maklumat yang diperoleh.

#### Contoh Praktikal: Carian berdasarkan Niat dalam Ejen Pelancongan

Mari kita gunakan Ejen Pelancongan sebagai contoh untuk melihat cara carian berdasarkan niat boleh dilaksanakan.

1. **Mengumpulkan Keutamaan Pengguna**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Memahami Niat Pengguna**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Kesedaran Konteks**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Mencari dan Memperibadikan Hasil**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **Contoh Penggunaan**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. Menjana Kod sebagai Alat

Ejen penjana kod menggunakan model AI untuk menulis dan melaksanakan kod, menyelesaikan masalah kompleks dan mengautomatikkan tugas.

### Ejen Penjana Kod

Ejen penjana kod menggunakan model AI generatif untuk menulis dan melaksanakan kod. Ejen ini boleh menyelesaikan masalah kompleks, mengautomatikkan tugas dan memberikan cerapan bernilai dengan menjana serta menjalankan kod dalam pelbagai bahasa pengaturcaraan.

#### Aplikasi Praktikal

1. **Penjanaan Kod Automatik**: Jana cebisan kod untuk tugas tertentu, seperti analisis data, pengikisan web atau pembelajaran mesin.
2. **SQL sebagai RAG**: Gunakan pertanyaan SQL untuk mendapatkan dan memanipulasi data daripada pangkalan data.
3. **Penyelesaian Masalah**: Cipta dan laksanakan kod untuk menyelesaikan masalah tertentu, seperti mengoptimumkan algoritma atau menganalisis data.

#### Contoh: Ejen Penjana Kod untuk Analisis Data

Bayangkan anda sedang mereka bentuk ejen penjana kod. Beginilah cara ia mungkin berfungsi:

1. **Tugas**: Analisis set data untuk mengenal pasti trend dan corak.
2. **Langkah-langkah**:
   - Muatkan set data ke dalam alat analisis data.
   - Jana pertanyaan SQL untuk menapis dan mengagregatkan data.
   - Laksanakan pertanyaan dan dapatkan hasilnya.
   - Gunakan hasilnya untuk menjana visualisasi dan cerapan.
3. **Sumber yang Diperlukan**: Akses kepada set data, alat analisis data dan keupayaan SQL.
4. **Pengalaman**: Gunakan hasil analisis terdahulu untuk meningkatkan ketepatan dan kerelevanan analisis pada masa hadapan.

### Contoh: Ejen Penjana Kod untuk Ejen Pelancongan

Dalam contoh ini, kita akan mereka bentuk ejen penjana kod, Ejen Pelancongan, untuk membantu pengguna merancang perjalanan mereka dengan menjana dan melaksanakan kod. Ejen ini boleh mengendalikan tugas seperti mendapatkan pilihan perjalanan, menapis hasil dan menyusun jadual perjalanan menggunakan AI generatif.

#### Gambaran Keseluruhan Ejen Penjana Kod

1. **Mengumpulkan Keutamaan Pengguna**: Mengumpulkan input pengguna seperti destinasi, tarikh perjalanan, bajet dan minat.
2. **Menjana Kod untuk Mendapatkan Data**: Menjana cebisan kod untuk mendapatkan data tentang penerbangan, hotel dan tarikan.
3. **Melaksanakan Kod yang Dijana**: Menjalankan kod yang dijana untuk mendapatkan maklumat masa nyata.
4. **Menjana Jadual Perjalanan**: Menyusun data yang diperoleh menjadi pelan perjalanan yang diperibadikan.
5. **Melaraskan Berdasarkan Maklum Balas**: Menerima maklum balas pengguna dan menjana semula kod jika perlu untuk memperhalus hasil.

#### Pelaksanaan Langkah demi Langkah

1. **Mengumpulkan Keutamaan Pengguna**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Menjana Kod untuk Mendapatkan Data**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **Melaksanakan Kod yang Dijana**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **Menjana Jadual Perjalanan**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **Melaraskan Berdasarkan Maklum Balas**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### Memanfaatkan kesedaran persekitaran dan penaakulan

Berdasarkan skema jadual, proses penjanaan pertanyaan sememangnya boleh dipertingkatkan dengan memanfaatkan kesedaran persekitaran dan penaakulan.

Berikut ialah contoh cara melakukannya:

1. **Memahami Skema**: Sistem akan memahami skema jadual dan menggunakan maklumat ini untuk mendasari penjanaan pertanyaan.
2. **Melaraskan Berdasarkan Maklum Balas**: Sistem akan melaraskan keutamaan pengguna berdasarkan maklum balas dan membuat penaakulan tentang medan dalam skema yang perlu dikemas kini.
3. **Menjana dan Melaksanakan Pertanyaan**: Sistem akan menjana dan melaksanakan pertanyaan untuk mendapatkan data penerbangan dan hotel yang dikemas kini berdasarkan keutamaan baharu.

Berikut ialah contoh kod Python yang dikemas kini yang menggabungkan konsep ini:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### Penjelasan - Tempahan Berdasarkan Maklum Balas

1. **Kesedaran Skema**: Kamus `schema` mentakrifkan cara keutamaan patut dilaraskan berdasarkan maklum balas. Kamus ini merangkumi medan seperti `favorites` dan `avoid`, berserta pelarasan yang sepadan.
2. **Melaraskan Keutamaan (kaedah `adjust_based_on_feedback`)**: Kaedah ini melaraskan keutamaan berdasarkan maklum balas pengguna dan skema.
3. **Pelarasan Berasaskan Persekitaran (kaedah `adjust_based_on_environment`)**: Kaedah ini menyesuaikan pelarasan berdasarkan skema dan maklum balas.
4. **Menjana dan Melaksanakan Pertanyaan**: Sistem menjana kod untuk mendapatkan data penerbangan dan hotel yang dikemas kini berdasarkan keutamaan yang telah dilaraskan, lalu mensimulasikan pelaksanaan pertanyaan ini.
5. **Menjana Jadual Perjalanan**: Sistem mencipta jadual perjalanan yang dikemas kini berdasarkan data penerbangan, hotel dan tarikan yang baharu.

Dengan menjadikan sistem peka terhadap persekitaran dan membuat penaakulan berdasarkan skema, sistem dapat menjana pertanyaan yang lebih tepat dan relevan, lalu menghasilkan cadangan perjalanan yang lebih baik dan pengalaman pengguna yang lebih diperibadikan.

### Menggunakan SQL sebagai Teknik Penjanaan Dipertingkatkan Pengambilan (RAG)

SQL (Structured Query Language) ialah alat yang berkuasa untuk berinteraksi dengan pangkalan data. Apabila digunakan sebagai sebahagian daripada pendekatan Penjanaan Dipertingkatkan Pengambilan (RAG), SQL boleh mendapatkan data yang relevan daripada pangkalan data untuk memaklumkan dan menjana respons atau tindakan dalam ejen AI. Mari kita terokai cara SQL boleh digunakan sebagai teknik RAG dalam konteks Ejen Pelancongan.

#### Konsep Utama

1. **Interaksi Pangkalan Data**:
   - SQL digunakan untuk membuat pertanyaan kepada pangkalan data, mendapatkan maklumat yang relevan dan memanipulasi data.
   - Contoh: Mendapatkan butiran penerbangan, maklumat hotel dan tarikan daripada pangkalan data perjalanan.

2. **Integrasi dengan RAG**:
   - Pertanyaan SQL dijana berdasarkan input dan keutamaan pengguna.
   - Data yang diperoleh kemudiannya digunakan untuk menjana cadangan atau tindakan yang diperibadikan.

3. **Penjanaan Pertanyaan Dinamik**:
   - Ejen AI menjana pertanyaan SQL dinamik berdasarkan konteks dan keperluan pengguna.
   - Contoh: Menyesuaikan pertanyaan SQL untuk menapis hasil berdasarkan bajet, tarikh dan minat.

#### Aplikasi

- **Penjanaan Kod Automatik**: Jana cebisan kod untuk tugas tertentu.
- **SQL sebagai RAG**: Gunakan pertanyaan SQL untuk memanipulasi data.
- **Penyelesaian Masalah**: Cipta dan laksanakan kod untuk menyelesaikan masalah.

**Contoh**:
Ejen analisis data:

1. **Tugas**: Analisis set data untuk mencari trend.
2. **Langkah-langkah**:
   - Muatkan set data.
   - Jana pertanyaan SQL untuk menapis data.
   - Laksanakan pertanyaan dan dapatkan hasilnya.
   - Jana visualisasi dan cerapan.
3. **Sumber**: Akses set data, keupayaan SQL.
4. **Pengalaman**: Gunakan hasil terdahulu untuk meningkatkan analisis pada masa hadapan.

#### Contoh Praktikal: Menggunakan SQL dalam Ejen Pelancongan

1. **Mengumpulkan Keutamaan Pengguna**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Menjana Pertanyaan SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Melaksanakan Pertanyaan SQL**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **Menjana Cadangan**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### Contoh Pertanyaan SQL

1. **Pertanyaan Penerbangan**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Pertanyaan Hotel**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Pertanyaan Tarikan**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Dengan memanfaatkan SQL sebagai sebahagian daripada teknik Penjanaan Dipertingkatkan Pengambilan (RAG), ejen AI seperti Ejen Pelancongan boleh mendapatkan dan menggunakan data yang relevan secara dinamik untuk memberikan cadangan yang tepat dan diperibadikan.

### Contoh Metakognisi

Jadi, untuk menunjukkan pelaksanaan metakognisi, mari kita cipta ejen ringkas yang *merenungkan proses membuat keputusannya* semasa menyelesaikan masalah. Untuk contoh ini, kita akan membina sistem yang ejen cuba mengoptimumkan pilihan hotel, kemudian menilai penaakulannya sendiri dan melaraskan strateginya apabila melakukan kesilapan atau membuat pilihan yang kurang optimum.

Kita akan mensimulasikan perkara ini menggunakan contoh asas yang memilih hotel berdasarkan gabungan harga dan kualiti, tetapi ejen akan "merenungkan" keputusannya dan membuat pelarasan sewajarnya.

#### Cara ini menggambarkan metakognisi:

1. **Keputusan Awal**: Ejen akan memilih hotel paling murah tanpa memahami kesan terhadap kualiti.
2. **Renungan dan Penilaian**: Selepas pilihan awal, ejen akan menyemak sama ada hotel itu pilihan yang "buruk" dengan menggunakan maklum balas pengguna. Jika ejen mendapati kualiti hotel terlalu rendah, ejen akan merenungkan penaakulannya.
3. **Melaraskan Strategi**: Ejen melaraskan strateginya berdasarkan renungan, beralih daripada "paling murah" kepada "kualiti tertinggi", sekali gus memperbaik proses membuat keputusannya dalam lelaran akan datang.

Berikut ialah contoh:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### Keupayaan Metakognisi Ejen

Perkara utama di sini ialah keupayaan ejen untuk:
- Menilai pilihan dan proses membuat keputusan yang terdahulu.
- Melaraskan strateginya berdasarkan renungan tersebut, iaitu metakognisi dalam tindakan.

Ini ialah bentuk metakognisi yang ringkas, yang membolehkan sistem melaraskan proses penaakulannya berdasarkan maklum balas dalaman.

### Kesimpulan

Metakognisi ialah alat berkuasa yang dapat meningkatkan keupayaan ejen AI dengan ketara. Dengan menerapkan proses metakognitif, anda boleh mereka bentuk ejen yang lebih pintar, mudah menyesuaikan diri dan cekap. Gunakan sumber tambahan untuk meneroka lebih lanjut dunia metakognisi yang menarik dalam ejen AI.

### Ada Soalan Lain tentang Corak Reka Bentuk Metakognisi?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Pelajaran Sebelumnya

[Corak Reka Bentuk Berbilang Ejen](../08-multi-agent/README.md)

## Pelajaran Seterusnya

[Ejen AI dalam Pengeluaran](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->