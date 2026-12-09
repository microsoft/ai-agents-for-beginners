# AGENTS.md

## Gambaran Keseluruhan Projek

Repositori ini mengandungi "AI Agents for Beginners" - kursus pendidikan menyeluruh yang mengajar segala yang diperlukan untuk membina Ejen AI. Kursus ini terdiri daripada 18 pelajaran (bernomor 00-18) yang merangkumi asas, corak reka bentuk, rangka kerja, penggunaan dalam persekitaran produksi, ejen tempatan/pada peranti, dan keselamatan ejen AI.

**Teknologi Utama:**
- Python 3.12+
- Jupyter Notebooks untuk pembelajaran interaktif
- Rangka Kerja AI: Microsoft Agent Framework (MAF)
- Platform awan: Microsoft Foundry dan Microsoft Foundry Agent Service

**Seni Bina:**
- Struktur berasaskan pelajaran (direktori 00-18)
- Setiap pelajaran mengandungi: dokumentasi README, sampel kod (Jupyter notebooks), dan imej
- Sokongan berbilang bahasa melalui sistem terjemahan automatik
- Notebook Python dalam pelbagai pelajaran, terutamanya menggunakan Microsoft Agent Framework untuk contoh awan, dengan pengecualian khusus untuk penyedia dan runtime tempatan

## Arahan Persediaan

### Prasyarat
- Python 3.12 atau lebih tinggi
- Langganan Azure (untuk Microsoft Foundry)
- Azure CLI dipasang dan disahkan (`az login`)

### Persediaan Awal

1. **Klon atau fork repositori:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Cipta dan aktifkan persekitaran maya Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Pasang kebergantungan:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Sediakan pemboleh ubah persekitaran:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Pemboleh Ubah Persekitaran yang Diperlukan

Untuk **Microsoft Foundry** (Diperlukan):
- `AZURE_AI_PROJECT_ENDPOINT` - Titik akhir projek Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nama penggunaan model (contohnya, gpt-5-mini)

Untuk **integrasi carian pilihan dalam Pelajaran 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Titik akhir perkhidmatan Foundry IQ (Azure AI Search) yang digunakan
- `AZURE_SEARCH_API_KEY` - Kunci pertanyaan untuk indeks sedia ada. Notebook Python Pelajaran 05 menggunakan data dalam memori.

Pengesahan: Jalankan `az login` sebelum menjalankan notebook (menggunakan `AzureCliCredential`).

## Aliran Kerja Pembangunan

### Menjalankan Jupyter Notebooks

Setiap pelajaran mengandungi beberapa Jupyter notebooks untuk rangka kerja yang berbeza:

1. **Mulakan Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Navigasi ke direktori pelajaran** (contohnya, `01-intro-to-ai-agents/code_samples/`)

3. **Buka dan jalankan notebook:**
   - `*-python-agent-framework.ipynb` - Menggunakan Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Menggunakan Microsoft Agent Framework (.NET)

### Menggunakan Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Memerlukan langganan Azure
- Menggunakan `FoundryChatClient` untuk Responses API projek; `as_agent()` mencipta ejen dalam proses, bukan sumber portal.
- Sedia untuk produksi dengan kebolehcerapan terbina dalam
- Corak fail: `*-python-agent-framework.ipynb`

## Arahan Pengujian

Ini ialah repositori pendidikan dengan kod contoh, bukannya kod produksi dengan ujian automatik. Untuk mengesahkan persediaan dan perubahan anda:

### Pengujian Manual

1. **Uji persekitaran Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Uji pelaksanaan notebook:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Sahkan pemboleh ubah persekitaran:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Menjalankan Notebook Secara Individu

Buka notebook dalam Jupyter dan jalankan sel secara berurutan. Setiap notebook lengkap dengan sendirinya dan mengandungi:
- Pernyataan import
- Pemuatan konfigurasi
- Contoh pelaksanaan ejen
- Output yang dijangka dalam sel markdown

### Ujian Asap Ejen yang Telah Digunakan

Bagi pelajaran yang menggunakan ejen sebagai ejen yang dihoskan oleh Microsoft Foundry (01, 04, 05, 16), repositori ini menyediakan katalog ujian asap di bawah `tests/` yang dijalankan oleh aliran kerja `.github/workflows/smoke-test.yml` melalui tindakan [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ini. Ujian ini ialah semakan ringkas selepas penggunaan (adakah ejen boleh dihubungi dan memenuhi jangkaan asas prompt?), yang melengkapi saluran penilaian dalam Pelajaran 10 dan 16. Lihat [tests/README.md](./tests/README.md) untuk pemetaan katalog kepada pelajaran dan ejen. Pelajaran 17 berjalan secara tempatan dengan Foundry Local dan tidak mempunyai titik akhir yang dihoskan, jadi ia disahkan dengan menjalankan notebooknya secara terus.

## Gaya Kod

### Konvensyen Python

- **Versi Python**: 3.12+
- **Gaya Kod**: Ikuti konvensyen standard Python PEP 8
- **Notebook**: Gunakan sel markdown yang jelas untuk menerangkan konsep
- **Import**: Kumpulkan mengikut pustaka standard, pihak ketiga dan import tempatan

### Konvensyen Jupyter Notebook

- Sertakan sel markdown deskriptif sebelum sel kod
- Tambahkan contoh output dalam notebook sebagai rujukan
- Gunakan nama pemboleh ubah yang jelas dan sepadan dengan konsep pelajaran
- Pastikan susunan pelaksanaan notebook linear (sel 1 → 2 → 3...)

### Organisasi Fail

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Pembinaan dan Penggunaan

### Membina Dokumentasi

Repositori ini menggunakan Markdown untuk dokumentasi:
- Fail README.md dalam setiap folder pelajaran
- README.md utama pada akar repositori
- Sistem terjemahan automatik melalui GitHub Actions

### CI/Saluran CD

Terletak di `.github/workflows/`:

1. **co-op-translator.yml** - Terjemahan automatik ke lebih 50 bahasa
2. **welcome-issue.yml** - Mengalu-alukan pembuat isu baharu
3. **welcome-pr.yml** - Mengalu-alukan penyumbang pull request baharu

### Penggunaan

Ini ialah repositori pendidikan - tiada proses penggunaan. Pengguna:
1. Fork atau klon repositori
2. Jalankan notebook secara tempatan atau dalam GitHub Codespaces
3. Belajar dengan mengubah suai dan mencuba contoh

## Garis Panduan Pull Request

### Sebelum Menghantar

1. **Uji perubahan anda:**
   - Jalankan notebook yang terjejas sepenuhnya
   - Sahkan semua sel berjalan tanpa ralat
   - Pastikan output adalah sesuai

2. **Kemas kini dokumentasi:**
   - Kemas kini README.md jika menambah konsep baharu
   - Tambahkan komen dalam notebook untuk kod yang kompleks
   - Pastikan sel markdown menerangkan tujuannya

3. **Perubahan fail:**
   - Elakkan membuat commit bagi fail `.env` tersebut (gunakan `.env.example`)
   - Jangan buat commit bagi direktori `venv/` atau `__pycache__/` tersebut
   - Kekalkan output notebook apabila output tersebut menunjukkan konsep
   - Buang fail sementara dan notebook sandaran (`*-backup.ipynb`)

### Format Tajuk PR

Gunakan tajuk yang deskriptif:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Semakan yang Diperlukan

- Notebook hendaklah berjalan tanpa ralat
- Fail README hendaklah jelas dan tepat
- Ikuti corak kod sedia ada dalam repositori
- Kekalkan keseragaman dengan pelajaran lain

## Nota Tambahan

### Masalah Lazim

1. **Versi Python tidak sepadan:**
   - Pastikan Python 3.12+ digunakan
   - Sesetengah pakej mungkin tidak berfungsi dengan versi lama
   - Gunakan `python3 -m venv` untuk menentukan versi Python secara eksplisit

2. **Pemboleh ubah persekitaran:**
   - Sentiasa cipta `.env` daripada `.env.example`
   - Jangan buat commit bagi `.env` fail tersebut (ia berada dalam `.gitignore`)
   - Log masuk dengan `az login` untuk pengesahan Entra ID tanpa kunci

3. **Konflik pakej:**
   - Gunakan persekitaran maya yang baharu
   - Pasang daripada `requirements.txt` dan bukannya pakej individu
   - Sesetengah notebook mungkin memerlukan pakej tambahan yang dinyatakan dalam sel markdownnya

4. **Perkhidmatan Azure:**
   - Perkhidmatan Azure AI memerlukan langganan aktif
   - Sesetengah ciri khusus untuk rantau tertentu
   - Pastikan penggunaan model Azure OpenAI anda menyokong Responses API

### Laluan Pembelajaran

Urutan pelajaran yang disyorkan:
1. **00-course-setup** - Mulakan di sini untuk menyediakan persekitaran
2. **01-intro-to-ai-agents** - Fahami asas ejen AI
3. **02-explore-agentic-frameworks** - Ketahui tentang rangka kerja yang berbeza
4. **03-agentic-design-patterns** - Corak reka bentuk teras
5. Teruskan pelajaran bernombor secara berurutan

### Pemilihan Rangka Kerja

Pilih rangka kerja dan runtime berdasarkan matlamat anda:
- **Kebanyakan contoh Python awan**: Microsoft Agent Framework (MAF) dengan `FoundryChatClient`; `as_agent()` mencipta ejen dalam proses.
- **Pengecualian**: Sesetengah sampel memanggil Azure OpenAI secara terus, dan Pelajaran 17 menggunakan Foundry Local. Semak README pelajaran untuk prasyaratnya.
- **Ejen prompt pada bahagian pelayan** memerlukan panggilan penciptaan versi ejen yang eksplisit. Pengehosan kod rangka kerja ialah langkah penggunaan yang berasingan; lihat Pelajaran 02 dan 16.

### Mendapatkan Bantuan

- Sertai [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Semak fail README pelajaran untuk panduan khusus
- Semak [README.md](./README.md) utama untuk gambaran keseluruhan kursus
- Rujuk [Course Setup](./00-course-setup/README.md) untuk arahan persediaan terperinci

### Menyumbang

Ini ialah projek pendidikan terbuka. Sumbangan dialu-alukan:
- Perbaik contoh kod
- Betulkan kesilapan taip atau ralat
- Tambahkan komen penjelasan
- Cadangkan topik pelajaran baharu
- Terjemahkan ke bahasa tambahan

Lihat [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) untuk keperluan semasa.

## Konteks Khusus Projek

### Sokongan Berbilang Bahasa

Repositori ini menggunakan sistem terjemahan automatik:
- Lebih 50 bahasa disokong
- Terjemahan dalam `/translations/<lang-code>/` direktori
- Aliran kerja GitHub Actions mengendalikan kemas kini terjemahan
- Fail sumber dalam bahasa Inggeris berada pada akar repositori

### Struktur Pelajaran

Setiap pelajaran mengikut corak yang konsisten:
1. Imej kecil video dengan pautan
2. Kandungan pelajaran bertulis (README.md)
3. Sampel kod dalam pelbagai rangka kerja
4. Objektif pembelajaran dan prasyarat
5. Pautan ke sumber pembelajaran tambahan

### Penamaan Sampel Kod

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Pelajaran 1, MAF Python
- `14-sequential.ipynb` - Pelajaran 14, corak lanjutan MAF
- `16-python-agent-framework.ipynb` - Pelajaran 16, ejen sokongan pelanggan untuk produksi
- `17-local-agent-foundry-local.ipynb` - Pelajaran 17, ejen tempatan dengan Foundry Local + Qwen

### Direktori Khas

- `translated_images/` - Imej setempat untuk terjemahan
- `images/` - Imej asal untuk kandungan bahasa Inggeris
- `.devcontainer/` - Konfigurasi bekas pembangunan VS Code
- `.github/` - Aliran kerja dan templat GitHub Actions

### Kebergantungan

Pakej utama daripada `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework dan integrasi kursus
- `azure-ai-projects` - Projek Microsoft Foundry dan versi ejen
- `azure-identity` - Pengesahan Azure (AzureCliCredential)
- `azure-search-documents` - Integrasi Azure AI Search
- `mcp[cli]` - Sokongan Model Context Protocol

Klien A2A jauh pilihan menggunakan `agent-framework-a2a` dan `a2a-sdk`, yang dipinkan secara berasingan dalam `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->