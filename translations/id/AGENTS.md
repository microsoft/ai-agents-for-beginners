# AGENTS.md

## Ikhtisar Proyek

Repositori ini berisi "AI Agents for Beginners"—kursus edukasi komprehensif yang mengajarkan semua hal yang diperlukan untuk membangun Agen AI. Kursus ini terdiri dari 18 pelajaran (bernomor 00-18) yang mencakup dasar-dasar, pola desain, kerangka kerja, penerapan produksi, agen lokal/di perangkat, dan keamanan agen AI.

**Teknologi Utama:**
- Python 3.12+
- Jupyter Notebooks untuk pembelajaran interaktif
- Kerangka Kerja AI: Microsoft Agent Framework (MAF)
- Platform cloud: Microsoft Foundry dan Microsoft Foundry Agent Service

**Arsitektur:**
- Struktur berbasis pelajaran (direktori 00-18)
- Setiap pelajaran berisi: dokumentasi README, contoh kode (notebook Jupyter), dan gambar
- Dukungan multibahasa melalui sistem terjemahan otomatis
- Notebook Python di seluruh pelajaran, terutama menggunakan Microsoft Agent Framework untuk contoh cloud, dengan pengecualian khusus penyedia dan runtime lokal

## Perintah Penyiapan

### Prasyarat
- Python 3.12 atau lebih tinggi
- Langganan Azure (untuk Microsoft Foundry)
- Azure CLI terpasang dan telah diautentikasi (`az login`)

### Penyiapan Awal

1. **Kloning atau fork repositori:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Buat dan aktifkan lingkungan virtual Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Instal dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Siapkan variabel lingkungan:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Variabel Lingkungan yang Diperlukan

Untuk **Microsoft Foundry** (Diperlukan):
- `AZURE_AI_PROJECT_ENDPOINT` - Endpoint proyek Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nama deployment model (misalnya, gpt-5-mini)

Untuk **integrasi pencarian opsional di Pelajaran 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) endpoint layanan
- `AZURE_SEARCH_API_KEY` - Kunci kueri untuk indeks yang sudah ada. Notebook Python Pelajaran 05 menggunakan data dalam memori.

Autentikasi: Jalankan `az login` sebelum menjalankan notebook (menggunakan `AzureCliCredential`).

## Alur Kerja Pengembangan

### Menjalankan Jupyter Notebooks

Setiap pelajaran berisi beberapa notebook Jupyter untuk kerangka kerja yang berbeda:

1. **Mulai Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Buka direktori pelajaran** (misalnya, `01-intro-to-ai-agents/code_samples/`)

3. **Buka dan jalankan notebook:**
   - `*-python-agent-framework.ipynb` - Menggunakan Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Menggunakan Microsoft Agent Framework (.NET)

### Bekerja dengan Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Memerlukan langganan Azure
- Menggunakan `FoundryChatClient` untuk Responses API proyek; `as_agent()` membuat agen dalam proses, bukan sumber daya portal.
- Siap produksi dengan observabilitas bawaan
- Pola file: `*-python-agent-framework.ipynb`

## Petunjuk Pengujian

Ini adalah repositori edukasi yang berisi kode contoh, bukan kode produksi dengan pengujian otomatis. Untuk memverifikasi penyiapan dan perubahan Anda:

### Pengujian Manual

1. **Uji lingkungan Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Uji eksekusi notebook:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verifikasi variabel lingkungan:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Menjalankan Notebook Secara Terpisah

Buka notebook di Jupyter dan jalankan sel secara berurutan. Setiap notebook mandiri dan mencakup:
- Pernyataan impor
- Pemuatan konfigurasi
- Contoh implementasi agen
- Keluaran yang diharapkan dalam sel Markdown

### Uji Asap Agen yang Di-deploy

Untuk pelajaran yang agennya di-deploy sebagai agen terhosting Microsoft Foundry (01, 04, 05, 16), repositori ini menyediakan katalog uji asap di bawah `tests/` yang dijalankan oleh `.github/workflows/smoke-test.yml` workflow melalui tindakan [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Ini adalah pemeriksaan ringan setelah deployment (apakah agen dapat dijangkau dan mengikuti ekspektasi prompt dasar?), melengkapi pipeline evaluasi di Pelajaran 10 dan 16. Lihat [tests/README.md](./tests/README.md) untuk pemetaan katalog-ke-pelajaran-ke-agen. Pelajaran 17 berjalan secara lokal dengan Foundry Local dan tidak memiliki endpoint terhosting, sehingga validasinya dilakukan dengan menjalankan notebook secara langsung.

## Gaya Kode

### Konvensi Python

- **Versi Python**: 3.12+
- **Gaya Kode**: Ikuti konvensi standar Python PEP 8
- **Notebook**: Gunakan sel Markdown yang jelas untuk menjelaskan konsep
- **Impor**: Kelompokkan impor pustaka standar, pihak ketiga, dan lokal

### Konvensi Jupyter Notebook

- Sertakan sel Markdown deskriptif sebelum sel kode
- Tambahkan contoh keluaran di notebook sebagai referensi
- Gunakan nama variabel yang jelas dan sesuai dengan konsep pelajaran
- Pertahankan urutan eksekusi notebook secara berurutan (sel 1 → 2 → 3...)

### Organisasi File

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Build dan Deployment

### Membangun Dokumentasi

Repositori ini menggunakan Markdown untuk dokumentasi:
- File README.md di setiap folder pelajaran
- README.md utama di akar repositori
- Sistem terjemahan otomatis melalui GitHub Actions

### CI/Pipeline CD

Terletak di `.github/workflows/`:

1. **co-op-translator.yml** - Terjemahan otomatis ke lebih dari 50 bahasa
2. **welcome-issue.yml** - Menyambut pembuat issue baru
3. **welcome-pr.yml** - Menyambut kontributor pull request baru

### Deployment

Ini adalah repositori edukasi—tidak ada proses deployment. Pengguna:
1. Fork atau klon repositori
2. Jalankan notebook secara lokal atau di GitHub Codespaces
3. Belajar dengan memodifikasi dan bereksperimen menggunakan contoh

## Panduan Pull Request

### Sebelum Mengirimkan

1. **Uji perubahan Anda:**
   - Jalankan sepenuhnya notebook yang terdampak
   - Pastikan semua sel dijalankan tanpa kesalahan
   - Periksa apakah keluarannya sesuai

2. **Pembaruan dokumentasi:**
   - Perbarui README.md jika menambahkan konsep baru
   - Tambahkan komentar di notebook untuk kode yang kompleks
   - Pastikan sel Markdown menjelaskan tujuannya

3. **Perubahan file:**
   - Hindari melakukan commit `.env` file (gunakan `.env.example`)
   - Jangan lakukan commit `venv/` atau `__pycache__/` direktori
   - Pertahankan keluaran notebook jika menunjukkan konsep
   - Hapus file sementara dan notebook cadangan (`*-backup.ipynb`)

### Format Judul PR

Gunakan judul yang deskriptif:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Pemeriksaan yang Wajib

- Notebook harus dijalankan tanpa kesalahan
- File README harus jelas dan akurat
- Ikuti pola kode yang sudah ada di repositori
- Jaga konsistensi dengan pelajaran lain

## Catatan Tambahan

### Kendala Umum

1. **Ketidakcocokan versi Python:**
   - Pastikan menggunakan Python 3.12+
   - Beberapa paket mungkin tidak berfungsi dengan versi yang lebih lama
   - Gunakan `python3 -m venv` untuk menentukan versi Python secara eksplisit

2. **Variabel lingkungan:**
   - Selalu buat `.env` dari `.env.example`
   - Jangan lakukan commit `.env` file (file tersebut ada di `.gitignore`)
   - Masuk dengan `az login` untuk autentikasi Entra ID tanpa kunci

3. **Konflik paket:**
   - Gunakan lingkungan virtual baru
   - Instal dari `requirements.txt` alih-alih memasang paket satu per satu
   - Beberapa notebook mungkin memerlukan paket tambahan yang disebutkan di sel Markdown-nya

4. **Layanan Azure:**
   - Layanan Azure AI memerlukan langganan aktif
   - Beberapa fitur hanya tersedia di wilayah tertentu
   - Pastikan deployment model Azure OpenAI Anda mendukung Responses API

### Jalur Pembelajaran

Urutan pelajaran yang disarankan:
1. **00-course-setup** - Mulai di sini untuk penyiapan lingkungan
2. **01-intro-to-ai-agents** - Pahami dasar-dasar agen AI
3. **02-explore-agentic-frameworks** - Pelajari berbagai kerangka kerja
4. **03-agentic-design-patterns** - Pola desain inti
5. Lanjutkan secara berurutan melalui pelajaran bernomor

### Pemilihan Kerangka Kerja

Pilih kerangka kerja dan runtime berdasarkan tujuan Anda:
- **Sebagian besar contoh cloud Python**: Microsoft Agent Framework (MAF) dengan `FoundryChatClient`; `as_agent()` membuat agen dalam proses.
- **Pengecualian**: Beberapa contoh memanggil Azure OpenAI secara langsung, dan Pelajaran 17 menggunakan Foundry Local. Periksa README pelajaran untuk mengetahui prasyaratnya.
- **Agen prompt sisi server** memerlukan pemanggilan pembuatan versi agen secara eksplisit. Hosting kode kerangka kerja merupakan langkah deployment terpisah; lihat Pelajaran 02 dan 16.

### Mendapatkan Bantuan

- Bergabunglah dengan [Discord Komunitas Microsoft Foundry](https://aka.ms/ai-agents/discord)
- Baca file README pelajaran untuk panduan khusus
- Periksa [README.md utama](./README.md) untuk ikhtisar kursus
- Lihat [Penyiapan Kursus](./00-course-setup/README.md) untuk petunjuk penyiapan terperinci

### Berkontribusi

Ini adalah proyek edukasi terbuka. Kontribusi Anda diterima:
- Sempurnakan contoh kode
- Perbaiki salah ketik atau kesalahan
- Tambahkan komentar yang memperjelas
- Usulkan topik pelajaran baru
- Terjemahkan ke bahasa lain

Lihat [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) untuk mengetahui kebutuhan saat ini.

## Konteks Khusus Proyek

### Dukungan Multibahasa

Repositori ini menggunakan sistem terjemahan otomatis:
- Mendukung lebih dari 50 bahasa
- Terjemahan dalam `/translations/<lang-code>/` direktori
- Workflow GitHub Actions menangani pembaruan terjemahan
- File sumber berbahasa Inggris berada di akar repositori

### Struktur Pelajaran

Setiap pelajaran mengikuti pola yang konsisten:
1. Gambar mini video dengan tautan
2. Konten pelajaran tertulis (README.md)
3. Contoh kode dalam beberapa kerangka kerja
4. Tujuan pembelajaran dan prasyarat
5. Tautan ke sumber belajar tambahan

### Penamaan Contoh Kode

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Pelajaran 1, MAF Python
- `14-sequential.ipynb` - Pelajaran 14, pola lanjutan MAF
- `16-python-agent-framework.ipynb` - Pelajaran 16, agen dukungan pelanggan untuk produksi
- `17-local-agent-foundry-local.ipynb` - Pelajaran 17, agen lokal dengan Foundry Local + Qwen

### Direktori Khusus

- `translated_images/` - Gambar terlokalisasi untuk terjemahan
- `images/` - Gambar asli untuk konten berbahasa Inggris
- `.devcontainer/` - Konfigurasi kontainer pengembangan VS Code
- `.github/` - Workflow dan templat GitHub Actions

### Dependensi

Paket utama dari `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework dan integrasi kursus
- `azure-ai-projects` - Proyek Microsoft Foundry dan versi agen
- `azure-identity` - Autentikasi Azure (AzureCliCredential)
- `azure-search-documents` - Integrasi Azure AI Search
- `mcp[cli]` - Dukungan Model Context Protocol

Klien A2A jarak jauh opsional menggunakan `agent-framework-a2a` dan `a2a-sdk`, yang disematkan versinya secara terpisah di `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->