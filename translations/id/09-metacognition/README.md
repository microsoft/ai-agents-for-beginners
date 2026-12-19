[![Desain Multi-Agen](../../../translated_images/id/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klik gambar di atas untuk melihat video pelajaran ini)_
# Metakognisi dalam Agen AI

## Pendahuluan

Buku catatan [Python](./code_samples/09-python-agent-framework.ipynb) berjalan di proyek Foundry menggunakan autentikasi CLI Anda. Ikuti [penyiapan kursus](../00-course-setup/README.md#verify-your-setup); kunci API yang ditampilkan dalam contoh terpisah di bawah tidak diperlukan untuk buku catatan ini.

Selamat datang di pelajaran tentang metakognisi dalam agen AI! Bab ini dirancang untuk pemula yang ingin tahu bagaimana agen AI dapat memikirkan proses berpikirnya sendiri. Di akhir pelajaran ini, Anda akan memahami konsep-konsep utama dan dibekali contoh praktis untuk menerapkan metakognisi dalam desain agen AI.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mampu:

1. Memahami implikasi loop penalaran dalam definisi agen.
2. Menggunakan teknik perencanaan dan evaluasi untuk membantu agen mengoreksi dirinya sendiri.
3. Membuat agen Anda sendiri yang mampu memanipulasi kode untuk menyelesaikan tugas.

## Pengantar Metakognisi

Metakognisi merujuk pada proses kognitif tingkat tinggi yang melibatkan pemikiran tentang proses berpikir seseorang. Bagi agen AI, ini berarti mampu mengevaluasi dan menyesuaikan tindakannya berdasarkan kesadaran diri dan pengalaman sebelumnya. Metakognisi, atau "berpikir tentang cara berpikir", merupakan konsep penting dalam pengembangan sistem AI agentik. Metakognisi mencakup kesadaran sistem AI akan proses internalnya sendiri serta kemampuannya memantau, mengatur, dan menyesuaikan perilakunya. Mirip seperti saat kita membaca situasi atau mengamati suatu masalah. Kesadaran diri ini dapat membantu sistem AI mengambil keputusan yang lebih baik, mengidentifikasi kesalahan, dan meningkatkan kinerjanya seiring waktu—sekali lagi mengaitkannya dengan tes Turing dan perdebatan tentang apakah AI akan mengambil alih.

Dalam konteks sistem AI agentik, metakognisi dapat membantu mengatasi beberapa tantangan, seperti:
- Transparansi: Memastikan bahwa sistem AI dapat menjelaskan penalaran dan keputusannya.
- Penalaran: Meningkatkan kemampuan sistem AI untuk menyintesis informasi dan mengambil keputusan yang tepat.
- Adaptasi: Memungkinkan sistem AI menyesuaikan diri dengan lingkungan baru dan kondisi yang berubah.
- Persepsi: Meningkatkan akurasi sistem AI dalam mengenali dan menafsirkan data dari lingkungannya.

### Apa Itu Metakognisi?

Metakognisi, atau "berpikir tentang cara berpikir", adalah proses kognitif tingkat tinggi yang melibatkan kesadaran diri dan pengaturan diri atas proses kognitif seseorang. Dalam ranah AI, metakognisi memberdayakan agen untuk mengevaluasi dan menyesuaikan strategi serta tindakannya, sehingga meningkatkan kemampuan pemecahan masalah dan pengambilan keputusan. Dengan memahami metakognisi, Anda dapat merancang agen AI yang tidak hanya lebih cerdas, tetapi juga lebih adaptif dan efisien. Dalam metakognisi yang sesungguhnya, AI akan secara eksplisit bernalar tentang penalarannya sendiri.

Contoh: “Saya memprioritaskan penerbangan yang lebih murah karena… mungkin saya melewatkan penerbangan langsung, jadi akan saya periksa lagi.”.
Melacak bagaimana atau mengapa agen memilih rute tertentu.
- Mencatat bahwa agen melakukan kesalahan karena terlalu mengandalkan preferensi pengguna sebelumnya, lalu mengubah strategi pengambilan keputusannya, bukan hanya rekomendasi akhirnya.
- Mendiagnosis pola seperti, “Setiap kali pengguna mengatakan ‘terlalu ramai’, saya seharusnya bukan hanya menghapus objek wisata tertentu, tetapi juga menyadari bahwa metode saya dalam memilih ‘objek wisata unggulan’ bermasalah jika saya selalu mengurutkannya berdasarkan popularitas.”

### Pentingnya Metakognisi dalam Agen AI

Metakognisi memainkan peran penting dalam desain agen AI karena beberapa alasan:

![Pentingnya Metakognisi](../../../translated_images/id/importance-of-metacognition.b381afe9aae352f7.webp)

- Refleksi Diri: Agen dapat menilai kinerjanya sendiri dan mengidentifikasi area yang perlu ditingkatkan.
- Adaptabilitas: Agen dapat mengubah strateginya berdasarkan pengalaman sebelumnya dan lingkungan yang berubah.
- Koreksi Kesalahan: Agen dapat mendeteksi dan memperbaiki kesalahan secara mandiri, sehingga menghasilkan keluaran yang lebih akurat.
- Pengelolaan Sumber Daya: Agen dapat mengoptimalkan penggunaan sumber daya, seperti waktu dan daya komputasi, dengan merencanakan dan mengevaluasi tindakannya.

## Komponen Agen AI

Sebelum membahas proses metakognitif, penting untuk memahami komponen dasar agen AI. Agen AI biasanya terdiri atas:

- Persona: Kepribadian dan karakteristik agen, yang menentukan cara agen berinteraksi dengan pengguna.
- Alat: Kemampuan dan fungsi yang dapat dijalankan oleh agen.
- Keterampilan: Pengetahuan dan keahlian yang dimiliki agen.

Komponen-komponen ini bekerja sama untuk membentuk sebuah "unit keahlian" yang dapat menjalankan tugas tertentu.

**Contoh**:
Bayangkan layanan agen perjalanan yang tidak hanya merencanakan liburan Anda, tetapi juga menyesuaikan rutenya berdasarkan data waktu nyata dan pengalaman perjalanan pelanggan sebelumnya.

### Contoh: Metakognisi dalam Layanan Agen Perjalanan

Bayangkan Anda sedang merancang layanan agen perjalanan bertenaga AI. Agen ini, "Travel Agent", membantu pengguna merencanakan liburan mereka. Untuk menerapkan metakognisi, Travel Agent perlu mengevaluasi dan menyesuaikan tindakannya berdasarkan kesadaran diri dan pengalaman sebelumnya. Berikut cara metakognisi dapat berperan:

#### Tugas Saat Ini

Tugas saat ini adalah membantu pengguna merencanakan perjalanan ke Paris.

#### Langkah-Langkah untuk Menyelesaikan Tugas

1. **Mengumpulkan Preferensi Pengguna**: Tanyakan tanggal perjalanan, anggaran, dan minat pengguna (misalnya museum, kuliner, belanja), serta persyaratan khusus apa pun.
2. **Mengambil Informasi**: Cari pilihan penerbangan, akomodasi, objek wisata, dan restoran yang sesuai dengan preferensi pengguna.
3. **Membuat Rekomendasi**: Berikan rencana perjalanan yang dipersonalisasi, lengkap dengan detail penerbangan, reservasi hotel, dan aktivitas yang disarankan.
4. **Menyesuaikan Berdasarkan Masukan**: Minta masukan pengguna tentang rekomendasi tersebut dan lakukan penyesuaian yang diperlukan.

#### Sumber Daya yang Dibutuhkan

- Akses ke basis data pemesanan penerbangan dan hotel.
- Informasi tentang objek wisata dan restoran di Paris.
- Data masukan pengguna dari interaksi sebelumnya.

#### Pengalaman dan Refleksi Diri

Travel Agent menggunakan metakognisi untuk mengevaluasi kinerjanya dan belajar dari pengalaman sebelumnya. Contohnya:

1. **Menganalisis Masukan Pengguna**: Travel Agent meninjau masukan pengguna untuk menentukan rekomendasi mana yang diterima dengan baik dan mana yang tidak. Agen kemudian menyesuaikan saran berikutnya.
2. **Adaptabilitas**: Jika pengguna pernah menyebutkan bahwa mereka tidak menyukai tempat ramai, Travel Agent akan menghindari rekomendasi tempat wisata populer pada jam sibuk di kemudian hari.
3. **Koreksi Kesalahan**: Jika Travel Agent pernah melakukan kesalahan dalam pemesanan, seperti menyarankan hotel yang sudah penuh, agen akan belajar memeriksa ketersediaan dengan lebih teliti sebelum memberikan rekomendasi.

#### Contoh Praktis untuk Pengembang

Berikut contoh sederhana seperti apa kode Travel Agent saat menerapkan metakognisi:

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

#### Alasan Metakognisi Penting

- **Refleksi Diri**: Agen dapat menganalisis kinerjanya dan mengidentifikasi area yang perlu ditingkatkan.
- **Adaptabilitas**: Agen dapat mengubah strategi berdasarkan masukan dan kondisi yang berubah.
- **Koreksi Kesalahan**: Agen dapat mendeteksi dan memperbaiki kesalahan secara mandiri.
- **Pengelolaan Sumber Daya**: Agen dapat mengoptimalkan penggunaan sumber daya, seperti waktu dan daya komputasi.

Dengan menerapkan metakognisi, Travel Agent dapat memberikan rekomendasi perjalanan yang lebih personal dan akurat, sehingga meningkatkan pengalaman pengguna secara keseluruhan.

---

## 2. Perencanaan dalam Agen

Perencanaan merupakan komponen penting dalam perilaku agen AI. Perencanaan mencakup penyusunan langkah-langkah yang diperlukan untuk mencapai tujuan dengan mempertimbangkan keadaan saat ini, sumber daya, dan kemungkinan hambatan.

### Elemen Perencanaan

- **Tugas Saat Ini**: Definisikan tugas dengan jelas.
- **Langkah-Langkah untuk Menyelesaikan Tugas**: Uraikan tugas menjadi langkah-langkah yang mudah dikelola.
- **Sumber Daya yang Dibutuhkan**: Identifikasi sumber daya yang diperlukan.
- **Pengalaman**: Manfaatkan pengalaman sebelumnya sebagai dasar perencanaan.

**Contoh**:
Berikut langkah-langkah yang perlu dilakukan Travel Agent untuk membantu pengguna merencanakan perjalanan secara efektif:

### Langkah-Langkah untuk Travel Agent

1. **Mengumpulkan Preferensi Pengguna**
   - Tanyakan detail kepada pengguna tentang tanggal perjalanan, anggaran, minat, dan persyaratan khusus apa pun.
   - Contoh: "Kapan Anda berencana bepergian?" "Berapa kisaran anggaran Anda?" "Aktivitas apa yang Anda sukai saat berlibur?"

2. **Mengambil Informasi**
   - Cari pilihan perjalanan yang relevan berdasarkan preferensi pengguna.
   - **Penerbangan**: Cari penerbangan yang tersedia sesuai anggaran dan tanggal perjalanan yang diinginkan pengguna.
   - **Akomodasi**: Temukan hotel atau properti sewaan yang sesuai dengan preferensi pengguna terkait lokasi, harga, dan fasilitas.
   - **Objek Wisata dan Restoran**: Identifikasi objek wisata, aktivitas, dan pilihan tempat makan populer yang sesuai dengan minat pengguna.

3. **Membuat Rekomendasi**
   - Susun informasi yang diperoleh menjadi rencana perjalanan yang dipersonalisasi.
   - Berikan detail seperti pilihan penerbangan, reservasi hotel, dan aktivitas yang disarankan, serta sesuaikan rekomendasi dengan preferensi pengguna.

4. **Menyampaikan Rencana Perjalanan kepada Pengguna**
   - Bagikan rencana perjalanan yang diusulkan kepada pengguna untuk ditinjau.
   - Contoh: "Berikut rencana perjalanan yang disarankan untuk perjalanan Anda ke Paris. Rencana ini mencakup detail penerbangan, pemesanan hotel, serta daftar aktivitas dan restoran yang direkomendasikan. Beri tahu saya pendapat Anda!"

5. **Mengumpulkan Masukan**
   - Minta masukan pengguna tentang rencana perjalanan yang diusulkan.
   - Contoh: "Apakah Anda menyukai pilihan penerbangannya?" "Apakah hotelnya sesuai dengan kebutuhan Anda?" "Apakah ada aktivitas yang ingin Anda tambahkan atau hapus?"

6. **Menyesuaikan Berdasarkan Masukan**
   - Ubah rencana perjalanan berdasarkan masukan pengguna.
   - Lakukan perubahan yang diperlukan pada rekomendasi penerbangan, akomodasi, dan aktivitas agar lebih sesuai dengan preferensi pengguna.

7. **Konfirmasi Akhir**
   - Sampaikan rencana perjalanan yang telah diperbarui kepada pengguna untuk konfirmasi akhir.
   - Contoh: "Saya sudah melakukan penyesuaian berdasarkan masukan Anda. Berikut rencana perjalanan yang telah diperbarui. Apakah semuanya sudah sesuai?"

8. **Memesan dan Mengonfirmasi Reservasi**
   - Setelah pengguna menyetujui rencana perjalanan, lanjutkan dengan memesan penerbangan, akomodasi, dan aktivitas apa pun yang telah direncanakan sebelumnya.
   - Kirim detail konfirmasi kepada pengguna.

9. **Memberikan Dukungan Berkelanjutan**
   - Tetap siap membantu pengguna dengan perubahan atau permintaan tambahan sebelum dan selama perjalanan.
   - Contoh: "Jika Anda membutuhkan bantuan lebih lanjut selama perjalanan, silakan hubungi saya kapan saja!"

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

## 3. Sistem RAG Korektif

Pertama, mari kita pahami perbedaan antara RAG Tool dan Pre-emptive Context Load

![RAG vs Pemuatan Konteks](../../../translated_images/id/rag-vs-context.9eae588520c00921.webp)

### Generasi Berbasis Pengambilan (RAG)

RAG menggabungkan sistem pengambilan dengan model generatif. Saat kueri diajukan, sistem pengambilan mengambil dokumen atau data relevan dari sumber eksternal, lalu informasi yang diperoleh ini digunakan untuk memperkaya masukan bagi model generatif. Hal ini membantu model menghasilkan respons yang lebih akurat dan relevan dengan konteks.

Dalam sistem RAG, agen mengambil informasi relevan dari basis pengetahuan dan menggunakannya untuk menghasilkan respons atau tindakan yang sesuai.

### Pendekatan RAG Korektif

Pendekatan RAG Korektif berfokus pada penggunaan teknik RAG untuk memperbaiki kesalahan dan meningkatkan akurasi agen AI. Ini mencakup:

1. **Teknik Prompt**: Menggunakan prompt khusus untuk memandu agen dalam mengambil informasi yang relevan.
2. **Alat**: Menerapkan algoritme dan mekanisme yang memungkinkan agen mengevaluasi relevansi informasi yang diambil dan menghasilkan respons yang akurat.
3. **Evaluasi**: Terus menilai kinerja agen dan melakukan penyesuaian untuk meningkatkan akurasi dan efisiensinya.

#### Contoh: RAG Korektif pada Agen Pencarian

Bayangkan agen pencarian yang mengambil informasi dari web untuk menjawab kueri pengguna. Pendekatan RAG Korektif dapat mencakup:

1. **Teknik Prompt**: Merumuskan kueri pencarian berdasarkan masukan pengguna.
2. **Alat**: Menggunakan pemrosesan bahasa alami dan algoritme pembelajaran mesin untuk mengurutkan dan menyaring hasil pencarian.
3. **Evaluasi**: Menganalisis masukan pengguna untuk mengidentifikasi dan memperbaiki ketidakakuratan dalam informasi yang diambil.

### RAG Korektif pada Travel Agent

RAG Korektif (Generasi Berbasis Pengambilan) meningkatkan kemampuan AI untuk mengambil dan menghasilkan informasi sekaligus memperbaiki ketidakakuratan. Mari kita lihat bagaimana Travel Agent dapat menggunakan pendekatan RAG Korektif untuk memberikan rekomendasi perjalanan yang lebih akurat dan relevan.

Ini mencakup:

- **Teknik Prompt:** Menggunakan prompt khusus untuk memandu agen dalam mengambil informasi yang relevan.
- **Alat:** Menerapkan algoritme dan mekanisme yang memungkinkan agen mengevaluasi relevansi informasi yang diambil dan menghasilkan respons yang akurat.
- **Evaluasi:** Terus menilai kinerja agen dan melakukan penyesuaian untuk meningkatkan akurasi dan efisiensinya.

#### Langkah-Langkah Menerapkan RAG Korektif pada Travel Agent

1. **Interaksi Awal dengan Pengguna**
   - Travel Agent mengumpulkan preferensi awal dari pengguna, seperti tujuan, tanggal perjalanan, anggaran, dan minat.
   - Contoh:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Pengambilan Informasi**
   - Travel Agent mengambil informasi tentang penerbangan, akomodasi, objek wisata, dan restoran berdasarkan preferensi pengguna.
   - Contoh:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Membuat Rekomendasi Awal**
   - Travel Agent menggunakan informasi yang diambil untuk membuat rencana perjalanan yang dipersonalisasi.
   - Contoh:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Mengumpulkan Masukan Pengguna**
   - Travel Agent meminta masukan pengguna tentang rekomendasi awal.
   - Contoh:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Proses RAG Korektif**
   - **Teknik Prompt**: Travel Agent merumuskan kueri pencarian baru berdasarkan masukan pengguna.
     - Contoh:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Alat**: Travel Agent menggunakan algoritme untuk mengurutkan dan menyaring hasil pencarian baru dengan mengutamakan relevansi berdasarkan masukan pengguna.
     - Contoh:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluasi**: Travel Agent terus menilai relevansi dan keakuratan rekomendasinya dengan menganalisis masukan pengguna dan melakukan penyesuaian yang diperlukan.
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

#### Contoh Praktis

Berikut contoh kode Python sederhana yang menerapkan pendekatan RAG Korektif pada Travel Agent:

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

### Pemuatan Konteks Sebelum Pemrosesan

Pemuatan konteks sebelum pemrosesan melibatkan pemuatan konteks yang relevan atau informasi latar belakang ke dalam model sebelum memproses kueri. Artinya, model memiliki akses ke informasi ini sejak awal, sehingga dapat membantu model menghasilkan respons yang lebih informatif tanpa perlu mengambil data tambahan selama proses berlangsung.

Berikut contoh sederhana tentang seperti apa pemuatan konteks sebelum pemrosesan untuk aplikasi agen perjalanan dalam Python:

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

1. **Inisialisasi (`__init__` metode)**: Kelas `TravelAgent` memuat lebih dahulu kamus yang berisi informasi tentang destinasi populer seperti Paris, Tokyo, New York, dan Sydney. Kamus ini mencakup detail seperti negara, mata uang, bahasa, dan objek wisata utama untuk setiap destinasi.

2. **Mengambil Informasi (`get_destination_info` metode)**: Saat pengguna mengajukan pertanyaan tentang destinasi tertentu, `get_destination_info` metode mengambil informasi yang relevan dari kamus konteks yang telah dimuat sebelumnya.

Dengan memuat konteks terlebih dahulu, aplikasi agen perjalanan dapat merespons kueri pengguna dengan cepat tanpa perlu mengambil informasi tersebut dari sumber eksternal secara langsung. Hal ini membuat aplikasi lebih efisien dan responsif.

### Memulai Rencana dengan Sasaran Sebelum Melakukan Iterasi

Memulai rencana dengan sasaran berarti memulai dengan tujuan atau hasil yang jelas. Dengan menetapkan sasaran ini sejak awal, model dapat menggunakannya sebagai panduan selama proses iteratif. Ini membantu memastikan bahwa setiap iterasi semakin mendekati hasil yang diinginkan, sehingga prosesnya lebih efisien dan terarah.

Berikut contoh cara memulai rencana perjalanan dengan sasaran sebelum melakukan iterasi untuk agen perjalanan dalam Python:

### Skenario

Agen perjalanan ingin merencanakan liburan khusus untuk seorang klien. Tujuannya adalah membuat rencana perjalanan yang memaksimalkan kepuasan klien berdasarkan preferensi dan anggarannya.

### Langkah-langkah

1. Tentukan preferensi dan anggaran klien.
2. Mulai rencana awal berdasarkan preferensi tersebut.
3. Lakukan iterasi untuk menyempurnakan rencana dan mengoptimalkan kepuasan klien.

#### Kode Python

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

#### Penjelasan Kode

1. **Inisialisasi (`__init__` metode)**: Kelas `TravelAgent` diinisialisasi dengan daftar destinasi potensial, yang masing-masing memiliki atribut seperti nama, biaya, dan jenis aktivitas.

2. **Memulai Rencana (`bootstrap_plan` metode)**: Metode ini membuat rencana perjalanan awal berdasarkan preferensi dan anggaran klien. Metode ini melakukan iterasi melalui daftar destinasi dan menambahkannya ke dalam rencana jika sesuai dengan preferensi klien dan masih dalam anggaran.

3. **Mencocokkan Preferensi (`match_preferences` metode)**: Metode ini memeriksa apakah suatu destinasi sesuai dengan preferensi klien.

4. **Melakukan Iterasi pada Rencana (`iterate_plan` metode)**: Metode ini menyempurnakan rencana awal dengan mencoba mengganti setiap destinasi dalam rencana dengan pilihan yang lebih sesuai, dengan mempertimbangkan preferensi dan batasan anggaran klien.

5. **Menghitung Biaya (`calculate_cost` metode)**: Metode ini menghitung total biaya rencana saat ini, termasuk destinasi baru yang mungkin ditambahkan.

#### Contoh Penggunaan

- **Rencana Awal**: Agen perjalanan membuat rencana awal berdasarkan preferensi klien untuk wisata keliling dan anggaran sebesar $2000.
- **Rencana yang Disempurnakan**: Agen perjalanan melakukan iterasi pada rencana untuk mengoptimalkannya sesuai preferensi dan anggaran klien.

Dengan memulai rencana dengan sasaran yang jelas (misalnya, memaksimalkan kepuasan klien) dan melakukan iterasi untuk menyempurnakannya, agen perjalanan dapat membuat rencana perjalanan khusus yang optimal bagi klien. Pendekatan ini memastikan bahwa rencana perjalanan sesuai dengan preferensi dan anggaran klien sejak awal, lalu semakin baik pada setiap iterasi.

### Memanfaatkan LLM untuk Pemeringkatan Ulang dan Pemberian Skor

Model Bahasa Besar (LLM) dapat digunakan untuk melakukan pemeringkatan ulang dan pemberian skor dengan mengevaluasi relevansi dan kualitas dokumen yang diambil atau respons yang dihasilkan. Berikut cara kerjanya:

**Pengambilan:** Langkah pengambilan awal mengambil sekumpulan dokumen atau respons kandidat berdasarkan kueri.

**Pemeringkatan Ulang:** LLM mengevaluasi kandidat tersebut dan mengurutkannya kembali berdasarkan relevansi dan kualitas. Langkah ini memastikan bahwa informasi yang paling relevan dan berkualitas tinggi ditampilkan terlebih dahulu.

**Pemberian Skor:** LLM memberikan skor kepada setiap kandidat untuk menunjukkan relevansi dan kualitasnya. Ini membantu memilih respons atau dokumen terbaik bagi pengguna.

Dengan memanfaatkan LLM untuk pemeringkatan ulang dan pemberian skor, sistem dapat memberikan informasi yang lebih akurat dan relevan dengan konteks, sehingga meningkatkan pengalaman pengguna secara keseluruhan.

Berikut contoh cara agen perjalanan menggunakan Model Bahasa Besar (LLM) untuk melakukan pemeringkatan ulang dan pemberian skor pada destinasi wisata berdasarkan preferensi pengguna dalam Python:

#### Skenario - Perjalanan Berdasarkan Preferensi

Agen perjalanan ingin merekomendasikan destinasi wisata terbaik kepada klien berdasarkan preferensi mereka. LLM akan membantu mengurutkan ulang dan memberikan skor pada destinasi tersebut untuk memastikan pilihan yang paling relevan ditampilkan.

#### Langkah-langkah:

1. Kumpulkan preferensi pengguna.
2. Ambil daftar destinasi wisata potensial.
3. Gunakan LLM untuk mengurutkan ulang dan memberikan skor pada destinasi berdasarkan preferensi pengguna.

Berikut cara memperbarui contoh sebelumnya agar menggunakan Azure OpenAI Services:

#### Persyaratan

1. Anda harus memiliki langganan Azure.
2. Buat sumber daya Azure OpenAI dan dapatkan kunci API Anda.

#### Contoh Kode Python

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

#### Penjelasan Kode - Preference Booker

1. **Inisialisasi**: Kelas `TravelAgent` diinisialisasi dengan daftar destinasi wisata potensial, yang masing-masing memiliki atribut seperti nama dan deskripsi.

2. **Mendapatkan Rekomendasi (`get_recommendations` metode)**: Metode ini membuat perintah untuk layanan Azure OpenAI berdasarkan preferensi pengguna dan mengirimkan permintaan HTTP POST ke API Azure OpenAI untuk mendapatkan destinasi yang telah diurutkan ulang dan diberi skor.

3. **Membuat Perintah (`generate_prompt` metode)**: Metode ini menyusun perintah untuk Azure OpenAI, termasuk preferensi pengguna dan daftar destinasi. Perintah tersebut memandu model untuk mengurutkan ulang dan memberikan skor pada destinasi berdasarkan preferensi yang diberikan.

4. **Panggilan API**: Pustaka `requests` digunakan untuk mengirimkan permintaan HTTP POST ke titik akhir API Azure OpenAI. Responsnya berisi destinasi yang telah diurutkan ulang dan diberi skor.

5. **Contoh Penggunaan**: Agen perjalanan mengumpulkan preferensi pengguna (misalnya, minat pada wisata keliling dan budaya yang beragam) dan menggunakan layanan Azure OpenAI untuk mendapatkan rekomendasi destinasi wisata yang telah diurutkan ulang dan diberi skor.

Pastikan untuk mengganti `your_azure_openai_api_key` dengan kunci API Azure OpenAI Anda yang sebenarnya dan `https://your-endpoint.com/...` dengan URL titik akhir aktual dari deployment Azure OpenAI Anda.

Dengan memanfaatkan LLM untuk pemeringkatan ulang dan pemberian skor, agen perjalanan dapat memberikan rekomendasi perjalanan yang lebih personal dan relevan kepada klien, sehingga meningkatkan pengalaman mereka secara keseluruhan.

### RAG: Teknik Perintah vs. Alat

Retrieval-Augmented Generation (RAG) dapat berfungsi sebagai teknik perintah maupun alat dalam pengembangan agen AI. Memahami perbedaan keduanya dapat membantu Anda memanfaatkan RAG dengan lebih efektif dalam proyek Anda.

#### RAG sebagai Teknik Perintah

**Apa itu??**

- Sebagai teknik perintah, RAG melibatkan penyusunan kueri atau perintah khusus untuk memandu pengambilan informasi yang relevan dari korpus atau basis data berukuran besar. Informasi ini kemudian digunakan untuk menghasilkan respons atau tindakan.

**Cara kerjanya:**

1. **Menyusun Perintah**: Buat perintah atau kueri yang terstruktur dengan baik berdasarkan tugas yang sedang dikerjakan atau masukan pengguna.
2. **Mengambil Informasi**: Gunakan perintah untuk mencari data yang relevan dari basis pengetahuan atau kumpulan data yang sudah ada.
3. **Menghasilkan Respons**: Gabungkan informasi yang diambil dengan model AI generatif untuk menghasilkan respons yang menyeluruh dan koheren.

**Contoh pada Agen Perjalanan**:

- Masukan pengguna: "Saya ingin mengunjungi museum di Paris."
- Perintah: "Temukan museum terbaik di Paris."
- Informasi yang diambil: Detail tentang Museum Louvre, Musée d'Orsay, dan sebagainya.
- Respons yang dihasilkan: "Berikut beberapa museum terbaik di Paris: Museum Louvre, Musée d'Orsay, dan Centre Pompidou."

#### RAG sebagai Alat

**Apa itu??**

- Sebagai alat, RAG adalah sistem terintegrasi yang mengotomatiskan proses pengambilan dan pembuatan, sehingga pengembang lebih mudah menerapkan fungsionalitas AI yang kompleks tanpa harus menyusun perintah secara manual untuk setiap kueri.

**Cara kerjanya:**

1. **Integrasi**: Sematkan RAG dalam arsitektur agen AI agar agen dapat menangani tugas pengambilan dan pembuatan secara otomatis.
2. **Otomatisasi**: Alat ini mengelola seluruh proses, mulai dari menerima masukan pengguna hingga menghasilkan respons akhir, tanpa memerlukan perintah eksplisit untuk setiap langkah.
3. **Efisiensi**: Meningkatkan kinerja agen dengan menyederhanakan proses pengambilan dan pembuatan, sehingga respons dapat diberikan lebih cepat dan akurat.

**Contoh pada Agen Perjalanan**:

- Masukan pengguna: "Saya ingin mengunjungi museum di Paris."
- Alat RAG: Secara otomatis mengambil informasi tentang museum dan menghasilkan respons.
- Respons yang dihasilkan: "Berikut beberapa museum terbaik di Paris: Museum Louvre, Musée d'Orsay, dan Centre Pompidou."

### Perbandingan

| Aspek                 | Teknik Perintah                                        | Alat                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manual vs. Otomatis**| Penyusunan perintah secara manual untuk setiap kueri.               | Proses otomatis untuk pengambilan dan pembuatan.       |
| **Kontrol**            | Memberikan lebih banyak kendali atas proses pengambilan.             | Menyederhanakan dan mengotomatiskan pengambilan dan pembuatan.|
| **Fleksibilitas**        | Memungkinkan perintah khusus yang disesuaikan dengan kebutuhan tertentu.      | Lebih efisien untuk penerapan berskala besar.       |
| **Kompleksitas**         | Perlu menyusun dan menyempurnakan perintah.                  | Lebih mudah diintegrasikan ke dalam arsitektur agen AI. |

### Contoh Praktis

**Contoh Teknik Perintah:**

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

### Mengevaluasi Relevansi

Mengevaluasi relevansi merupakan aspek penting dari kinerja agen AI. Evaluasi ini memastikan bahwa informasi yang diambil dan dihasilkan oleh agen sesuai, akurat, dan berguna bagi pengguna. Mari kita bahas cara mengevaluasi relevansi pada agen AI, termasuk contoh dan teknik praktis.

#### Konsep Utama dalam Mengevaluasi Relevansi

1. **Kesadaran Konteks**:
   - Agen harus memahami konteks kueri pengguna agar dapat mengambil dan menghasilkan informasi yang relevan.
   - Contoh: Jika pengguna meminta "restoran terbaik di Paris", agen harus mempertimbangkan preferensi pengguna, seperti jenis masakan dan anggaran.

2. **Akurasi**:
   - Informasi yang diberikan oleh agen harus benar secara faktual dan terkini.
   - Contoh: Merekomendasikan restoran yang saat ini buka dan memiliki ulasan bagus, bukan pilihan yang informasinya sudah usang atau restorannya sudah tutup.

3. **Maksud Pengguna**:
   - Agen harus menyimpulkan maksud pengguna di balik kueri agar dapat memberikan informasi yang paling relevan.
   - Contoh: Jika pengguna meminta "hotel dengan harga terjangkau", agen harus memprioritaskan pilihan yang murah.

4. **Siklus Umpan Balik**:
   - Mengumpulkan dan menganalisis umpan balik pengguna secara berkelanjutan membantu agen menyempurnakan proses evaluasi relevansinya.
   - Contoh: Memasukkan penilaian dan umpan balik pengguna atas rekomendasi sebelumnya untuk meningkatkan respons di masa mendatang.

#### Teknik Praktis untuk Mengevaluasi Relevansi

1. **Pemberian Skor Relevansi**:
   - Berikan skor relevansi kepada setiap item yang diambil berdasarkan seberapa cocok item tersebut dengan kueri dan preferensi pengguna.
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

2. **Penyaringan dan Pemeringkatan**:
   - Singkirkan item yang tidak relevan dan urutkan item yang tersisa berdasarkan skor relevansinya.
   - Contoh:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Pemrosesan Bahasa Alami (NLP)**:
   - Gunakan teknik NLP untuk memahami kueri pengguna dan mengambil informasi yang relevan.
   - Contoh:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Integrasi Umpan Balik Pengguna**:
   - Kumpulkan umpan balik pengguna tentang rekomendasi yang diberikan dan gunakan untuk menyesuaikan evaluasi relevansi berikutnya.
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

#### Contoh: Mengevaluasi Relevansi pada Agen Perjalanan

Berikut contoh praktis tentang cara Travel Agent mengevaluasi relevansi rekomendasi perjalanan:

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

### Pencarian Berdasarkan Maksud

Pencarian berdasarkan maksud melibatkan pemahaman dan penafsiran tujuan atau sasaran yang mendasari kueri pengguna untuk mengambil dan menghasilkan informasi yang paling relevan dan berguna. Pendekatan ini tidak sekadar mencocokkan kata kunci, tetapi berfokus pada pemahaman kebutuhan dan konteks pengguna yang sebenarnya.

#### Konsep Utama dalam Pencarian Berdasarkan Maksud

1. **Memahami Maksud Pengguna**:
   - Maksud pengguna dapat dikelompokkan ke dalam tiga jenis utama: informasional, navigasional, dan transaksional.
     - **Maksud Informasional**: Pengguna mencari informasi tentang suatu topik (misalnya, "Apa museum terbaik di Paris?").
     - **Maksud Navigasional**: Pengguna ingin membuka situs web atau halaman tertentu (misalnya, "situs web resmi Museum Louvre").
     - **Maksud Transaksional**: Pengguna ingin melakukan transaksi, seperti memesan penerbangan atau melakukan pembelian (misalnya, "Pesan penerbangan ke Paris").

2. **Kesadaran Konteks**:
   - Menganalisis konteks kueri pengguna membantu mengidentifikasi maksudnya secara akurat. Hal ini mencakup pertimbangan terhadap interaksi sebelumnya, preferensi pengguna, dan detail spesifik dari kueri saat ini.

3. **Pemrosesan Bahasa Alami (NLP)**:
   - Teknik NLP digunakan untuk memahami dan menafsirkan kueri dalam bahasa alami yang diberikan pengguna. Ini mencakup tugas seperti pengenalan entitas, analisis sentimen, dan penguraian kueri.

4. **Personalisasi**:
   - Personalisasi hasil pencarian berdasarkan riwayat, preferensi, dan umpan balik pengguna meningkatkan relevansi informasi yang diambil.

#### Contoh Praktis: Pencarian Berdasarkan Maksud pada Agen Perjalanan

Mari gunakan Travel Agent sebagai contoh untuk melihat bagaimana pencarian berdasarkan maksud dapat diterapkan.

1. **Mengumpulkan Preferensi Pengguna**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Memahami Maksud Pengguna**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Kesadaran Kontekstual**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Menelusuri dan Mempersonalisasi Hasil**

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

## 4. Membuat Kode sebagai Alat

Agen pembuat kode menggunakan model AI untuk menulis dan menjalankan kode, memecahkan masalah kompleks, dan mengotomatiskan tugas.

### Agen Pembuat Kode

Agen pembuat kode menggunakan model AI generatif untuk menulis dan menjalankan kode. Agen ini dapat memecahkan masalah kompleks, mengotomatiskan tugas, dan memberikan wawasan berharga dengan membuat dan menjalankan kode dalam berbagai bahasa pemrograman.

#### Penerapan Praktis

1. **Pembuatan Kode Otomatis**: Buat cuplikan kode untuk tugas tertentu, seperti analisis data, web scraping, atau pembelajaran mesin.
2. **SQL sebagai RAG**: Gunakan kueri SQL untuk mengambil dan memanipulasi data dari basis data.
3. **Pemecahan Masalah**: Buat dan jalankan kode untuk memecahkan masalah tertentu, seperti mengoptimalkan algoritme atau menganalisis data.

#### Contoh: Agen Pembuat Kode untuk Analisis Data

Bayangkan Anda sedang merancang agen pembuat kode. Berikut cara kerjanya:

1. **Tugas**: Analisis kumpulan data untuk mengidentifikasi tren dan pola.
2. **Langkah-langkah**:
   - Muat kumpulan data ke dalam alat analisis data.
   - Buat kueri SQL untuk memfilter dan mengagregasikan data.
   - Jalankan kueri dan ambil hasilnya.
   - Gunakan hasilnya untuk membuat visualisasi dan memperoleh wawasan.
3. **Sumber Daya yang Diperlukan**: Akses ke kumpulan data, alat analisis data, dan kemampuan SQL.
4. **Pengalaman**: Gunakan hasil analisis sebelumnya untuk meningkatkan keakuratan dan relevansi analisis mendatang.

### Contoh: Agen Pembuat Kode untuk Agen Perjalanan

Dalam contoh ini, kita akan merancang agen pembuat kode, Travel Agent, untuk membantu pengguna merencanakan perjalanan dengan membuat dan menjalankan kode. Agen ini dapat menangani tugas seperti mengambil pilihan perjalanan, memfilter hasil, dan menyusun rencana perjalanan menggunakan AI generatif.

#### Gambaran Umum Agen Pembuat Kode

1. **Mengumpulkan Preferensi Pengguna**: Mengumpulkan masukan pengguna, seperti tujuan, tanggal perjalanan, anggaran, dan minat.
2. **Membuat Kode untuk Mengambil Data**: Membuat cuplikan kode untuk mengambil data tentang penerbangan, hotel, dan tempat wisata.
3. **Menjalankan Kode yang Dibuat**: Menjalankan kode yang dibuat untuk mengambil informasi waktu nyata.
4. **Menyusun Rencana Perjalanan**: Menyusun data yang diambil menjadi rencana perjalanan yang dipersonalisasi.
5. **Menyesuaikan Berdasarkan Masukan**: Menerima masukan pengguna dan membuat ulang kode jika diperlukan untuk menyempurnakan hasil.

#### Penerapan Langkah demi Langkah

1. **Mengumpulkan Preferensi Pengguna**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Membuat Kode untuk Mengambil Data**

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

3. **Menjalankan Kode yang Dibuat**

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

4. **Menyusun Rencana Perjalanan**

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

5. **Menyesuaikan Berdasarkan Masukan**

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

### Memanfaatkan kesadaran lingkungan dan penalaran

Berdasarkan skema tabel, proses pembuatan kueri memang dapat ditingkatkan dengan memanfaatkan kesadaran lingkungan dan penalaran.

Berikut contoh cara melakukannya:

1. **Memahami Skema**: Sistem akan memahami skema tabel dan menggunakan informasi ini sebagai landasan untuk pembuatan kueri.
2. **Menyesuaikan Berdasarkan Masukan**: Sistem akan menyesuaikan preferensi pengguna berdasarkan masukan dan menalar bidang mana dalam skema yang perlu diperbarui.
3. **Membuat dan Menjalankan Kueri**: Sistem akan membuat dan menjalankan kueri untuk mengambil data penerbangan dan hotel terbaru berdasarkan preferensi baru.

Berikut contoh kode Python yang diperbarui dan mencakup konsep-konsep ini:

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

#### Penjelasan - Pemesanan Berdasarkan Masukan

1. **Kesadaran Skema**: Kamus `schema` menentukan cara penyesuaian preferensi berdasarkan masukan. Kamus ini mencakup bidang seperti `favorites` dan `avoid`, beserta penyesuaian yang sesuai.
2. **Menyesuaikan Preferensi (`adjust_based_on_feedback` metode)**: Metode ini menyesuaikan preferensi berdasarkan masukan pengguna dan skema.
3. **Penyesuaian Berbasis Lingkungan (`adjust_based_on_environment` metode)**: Metode ini menyesuaikan penyesuaian berdasarkan skema dan masukan.
4. **Membuat dan Menjalankan Kueri**: Sistem membuat kode untuk mengambil data penerbangan dan hotel terbaru berdasarkan preferensi yang telah disesuaikan, lalu menyimulasikan pelaksanaan kueri tersebut.
5. **Menyusun Rencana Perjalanan**: Sistem membuat rencana perjalanan terbaru berdasarkan data penerbangan, hotel, dan tempat wisata yang baru.

Dengan membuat sistem sadar lingkungan dan bernalar berdasarkan skema, sistem dapat menghasilkan kueri yang lebih akurat dan relevan, sehingga rekomendasi perjalanan menjadi lebih baik dan pengalaman pengguna lebih personal.

### Menggunakan SQL sebagai Teknik Retrieval-Augmented Generation (RAG) Teknik

SQL (Structured Query Language) adalah alat yang ampuh untuk berinteraksi dengan basis data. Jika digunakan sebagai bagian dari pendekatan Retrieval-Augmented Generation (RAG) SQL dapat mengambil data yang relevan dari basis data untuk menjadi dasar pembuatan respons atau tindakan oleh agen AI. Mari kita lihat bagaimana SQL dapat digunakan sebagai teknik RAG dalam konteks Travel Agent.

#### Konsep Utama

1. **Interaksi dengan Basis Data**:
   - SQL digunakan untuk membuat kueri ke basis data, mengambil informasi yang relevan, dan memanipulasi data.
   - Contoh: Mengambil detail penerbangan, informasi hotel, dan tempat wisata dari basis data perjalanan.

2. **Integrasi dengan RAG**:
   - Kueri SQL dibuat berdasarkan masukan dan preferensi pengguna.
   - Data yang diambil kemudian digunakan untuk menghasilkan rekomendasi atau tindakan yang dipersonalisasi.

3. **Pembuatan Kueri Dinamis**:
   - Agen AI membuat kueri SQL dinamis berdasarkan konteks dan kebutuhan pengguna.
   - Contoh: Menyesuaikan kueri SQL untuk memfilter hasil berdasarkan anggaran, tanggal, dan minat.

#### Penerapan

- **Pembuatan Kode Otomatis**: Buat cuplikan kode untuk tugas tertentu.
- **SQL sebagai RAG**: Gunakan kueri SQL untuk memanipulasi data.
- **Pemecahan Masalah**: Buat dan jalankan kode untuk memecahkan masalah.

**Contoh**:
Agen analisis data:

1. **Tugas**: Analisis kumpulan data untuk menemukan tren.
2. **Langkah-langkah**:
   - Muat kumpulan data.
   - Buat kueri SQL untuk memfilter data.
   - Jalankan kueri dan ambil hasilnya.
   - Buat visualisasi dan temukan wawasan.
3. **Sumber Daya**: Akses ke kumpulan data, kemampuan SQL.
4. **Pengalaman**: Gunakan hasil sebelumnya untuk meningkatkan analisis mendatang.

#### Contoh Praktis: Menggunakan SQL di Travel Agent

1. **Mengumpulkan Preferensi Pengguna**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Membuat Kueri SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Menjalankan Kueri SQL**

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

4. **Membuat Rekomendasi**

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

#### Contoh Kueri SQL

1. **Kueri Penerbangan**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Kueri Hotel**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Kueri Tempat Wisata**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

Dengan memanfaatkan SQL sebagai bagian dari teknik Retrieval-Augmented Generation (RAG) agen AI seperti Travel Agent dapat mengambil dan menggunakan data relevan secara dinamis untuk memberikan rekomendasi yang akurat dan dipersonalisasi.

### Contoh Metakognisi

Untuk mendemonstrasikan penerapan metakognisi, mari kita buat agen sederhana yang *merefleksikan proses pengambilan keputusannya* saat memecahkan masalah. Dalam contoh ini, kita akan membangun sistem yang agennya berupaya mengoptimalkan pilihan hotel, lalu mengevaluasi penalarannya sendiri dan menyesuaikan strateginya saat membuat kesalahan atau pilihan yang kurang optimal.

Kita akan menyimulasikannya dengan contoh sederhana, di mana agen memilih hotel berdasarkan kombinasi harga dan kualitas, tetapi kemudian "merefleksikan" keputusannya dan menyesuaikan diri.

#### Cara contoh ini menggambarkan metakognisi:

1. **Keputusan Awal**: Agen akan memilih hotel termurah tanpa memahami dampak kualitasnya.
2. **Refleksi dan Evaluasi**: Setelah pilihan awal dibuat, agen akan memeriksa apakah hotel tersebut merupakan pilihan "buruk" berdasarkan masukan pengguna. Jika kualitas hotel dinilai terlalu rendah, agen akan merefleksikan penalarannya.
3. **Menyesuaikan Strategi**: Agen menyesuaikan strateginya berdasarkan refleksi, beralih dari "termurah" ke "highest_quality", sehingga meningkatkan proses pengambilan keputusannya pada iterasi mendatang.

Berikut contohnya:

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

#### Kemampuan Metakognisi Agen

Hal utama di sini adalah kemampuan agen untuk:
- Mengevaluasi pilihan dan proses pengambilan keputusannya sebelumnya.
- Menyesuaikan strateginya berdasarkan refleksi tersebut, yaitu metakognisi dalam tindakan.

Ini adalah bentuk metakognisi sederhana, ketika sistem mampu menyesuaikan proses penalarannya berdasarkan masukan internal.

### Kesimpulan

Metakognisi adalah alat ampuh yang dapat meningkatkan kemampuan agen AI secara signifikan. Dengan menerapkan proses metakognitif, Anda dapat merancang agen yang lebih cerdas, adaptif, dan efisien. Gunakan sumber daya tambahan untuk menjelajahi lebih jauh dunia metakognisi yang menarik dalam agen AI.

### Punya Pertanyaan Lain tentang Pola Desain Metakognisi?

Bergabunglah dengan [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan pelajar lain, mengikuti sesi konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Pelajaran Sebelumnya

[Pola Desain Multi-Agen](../08-multi-agent/README.md)

## Pelajaran Berikutnya

[Agen AI dalam Produksi](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->