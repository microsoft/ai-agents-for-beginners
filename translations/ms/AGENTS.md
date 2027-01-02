# AGENTS.md

## Gambaran Keseluruhan Projek

Repositori ini mengandungi "AI Agents for Beginners" — kursus pendidikan komprehensif yang mengajar segala-galanya yang diperlukan untuk membina Ejen AI. Kursus ini terdiri daripada 18 pelajaran (bernombor 00-18) yang merangkumi asas, corak reka bentuk, rangka kerja, pelaksanaan dalam pengeluaran, ejen setempat/pada peranti dan keselamatan ejen AI.

**Teknologi Utama:**
- Python 3.12+
- Jupyter Notebook untuk pembelajaran interaktif
- Rangka Kerja AI: Microsoft Agent Framework (MAF)
- Platform awan: Microsoft Foundry dan Microsoft Foundry Agent Service

**Seni Bina:**
- Struktur berasaskan pelajaran (direktori 00-18)
- Setiap pelajaran mengandungi: dokumentasi README, sampel kod (notebook Jupyter), dan imej
- Sokongan berbilang bahasa melalui sistem terjemahan automatik
- Notebook Python merentas pelajaran, terutamanya menggunakan Microsoft Agent Framework untuk contoh awan, dengan pengecualian khusus penyedia dan masa jalan setempat

## Perintah Persediaan

### Prasyarat
- Python 3.12 atau lebih baharu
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
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nama penggunaan model (cth., gpt-5-mini)

Untuk **integrasi carian pilihan dalam Pelajaran 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) titik akhir perkhidmatan
- `AZURE_SEARCH_API_KEY` - Kunci pertanyaan untuk indeks sedia ada. Notebook Python Pelajaran 05 menggunakan data dalam memori.

Pengesahan: Jalankan `az login` sebelum menjalankan notebook (menggunakan `AzureCliCredential`).

## Aliran Kerja Pembangunan

### Menjalankan Notebook Jupyter

Setiap pelajaran mengandungi beberapa notebook Jupyter untuk rangka kerja yang berbeza:

1. **Mulakan Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Pergi ke direktori pelajaran** (cth., `01-intro-to-ai-agents/code_samples/`)

3. **Buka dan jalankan notebook:**
   - `*-python-agent-framework.ipynb` - Menggunakan Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Menggunakan Microsoft Agent Framework (.NET)

### Bekerja dengan Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Memerlukan langganan Azure
- Menggunakan `FoundryChatClient` untuk Responses API projek; `as_agent()` mencipta ejen dalam proses, bukan sumber portal.
- Sedia untuk pengeluaran dengan kebolehcerapan terbina dalam
- Corak fail: `*-python-agent-framework.ipynb`

## Arahan Pengujian

Ini ialah repositori pendidikan dengan kod contoh, bukannya kod pengeluaran yang mempunyai ujian automatik. Untuk mengesahkan persediaan dan perubahan anda:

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

Buka notebook dalam Jupyter dan laksanakan sel mengikut turutan. Setiap notebook kendiri dan merangkumi:
- Pernyataan import
- Pemuatan konfigurasi
- Pelaksanaan ejen contoh
- Output yang dijangka dalam sel Markdown

### Ujian Asap Ejen yang Digunakan

Untuk pelajaran yang menggunakan ejen sebagai ejen hos Microsoft Foundry (01, 04, 05, 16), repositori ini menyediakan katalog ujian asap di bawah `tests/` yang dijalankan oleh `.github/workflows/smoke-test.yml` aliran kerja melalui tindakan [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Ini ialah gerbang pascapelaksanaan yang ringkas (adakah ejen boleh dicapai dan mematuhi jangkaan asas gesaan?), melengkapi saluran penilaian dalam Pelajaran 10 dan 16. Lihat [tests/README.md](./tests/README.md) untuk pemetaan katalog kepada pelajaran dan ejen. Pelajaran 17 berjalan secara setempat dengan Foundry Local dan tiada titik akhir hos, jadi pengesahannya dilakukan dengan menjalankan notebook secara langsung.

## Gaya Kod

### Konvensyen Python

- **Versi Python**: 3.12+
- **Gaya Kod**: Ikuti konvensyen Python PEP 8 yang standard
- **Notebook**: Gunakan sel Markdown yang jelas untuk menerangkan konsep
- **Import**: Kelompokkan import pustaka standard, pihak ketiga dan setempat

### Konvensyen Notebook Jupyter

- Sertakan sel Markdown yang deskriptif sebelum sel kod
- Tambahkan contoh output dalam notebook sebagai rujukan
- Gunakan nama pemboleh ubah yang jelas dan sepadan dengan konsep pelajaran
- Pastikan turutan pelaksanaan notebook linear (sel 1 → 2 → 3...)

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

## Binaan dan Pelaksanaan

### Membina Dokumentasi

Repositori ini menggunakan Markdown untuk dokumentasi:
- Fail README.md dalam setiap folder pelajaran
- README.md utama pada akar repositori
- Sistem terjemahan automatik melalui GitHub Actions

### CI/Saluran CD

Terletak di `.github/workflows/`:

1. **co-op-translator.yml** - Terjemahan automatik ke lebih 50 bahasa
2. **welcome-issue.yml** - Mengalu-alukan pencipta isu baharu
3. **welcome-pr.yml** - Mengalu-alukan penyumbang permintaan tarik baharu

### Pelaksanaan

Ini ialah repositori pendidikan — tiada proses pelaksanaan. Pengguna boleh:
1. Fork atau klon repositori
2. Jalankan notebook secara setempat atau dalam GitHub Codespaces
3. Belajar dengan mengubah suai dan bereksperimen menggunakan contoh

## Garis Panduan Permintaan Tarik

### Sebelum Menghantar

1. **Uji perubahan anda:**
   - Jalankan sepenuhnya notebook yang terjejas
   - Sahkan semua sel dilaksanakan tanpa ralat
   - Pastikan output bersesuaian

2. **Kemas kini dokumentasi:**
   - Kemas kini README.md jika menambahkan konsep baharu
   - Tambahkan ulasan dalam notebook untuk kod yang kompleks
   - Pastikan sel Markdown menerangkan tujuannya

3. **Perubahan fail:**
   - Elakkan daripada melakukan commit terhadap `.env` fail (gunakan `.env.example`)
   - Jangan lakukan commit terhadap `venv/` atau `__pycache__/` direktori
   - Kekalkan output notebook apabila ia menunjukkan konsep
   - Buang fail sementara dan notebook sandaran (`*-backup.ipynb`)

### Format Tajuk PR

Gunakan tajuk yang deskriptif:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Semakan yang Diperlukan

- Notebook sepatutnya dapat dijalankan tanpa ralat
- Fail README sepatutnya jelas dan tepat
- Ikuti corak kod sedia ada dalam repositori
- Kekalkan keseragaman dengan pelajaran lain

## Nota Tambahan

### Perkara Lazim yang Perlu Diberi Perhatian

1. **Ketidakpadanan versi Python:**
   - Pastikan Python 3.12+ digunakan
   - Sesetengah pakej mungkin tidak berfungsi dengan versi yang lebih lama
   - Gunakan `python3 -m venv` untuk menetapkan versi Python secara jelas

2. **Pemboleh ubah persekitaran:**
   - Sentiasa cipta `.env` daripada `.env.example`
   - Jangan lakukan commit terhadap `.env` fail (ia berada dalam `.gitignore`)
   - Log masuk dengan `az login` untuk pengesahan Entra ID tanpa kunci

3. **Konflik pakej:**
   - Gunakan persekitaran maya baharu
   - Pasang daripada `requirements.txt` dan bukannya memasang pakej satu demi satu
   - Sesetengah notebook mungkin memerlukan pakej tambahan yang dinyatakan dalam sel Markdown

4. **Perkhidmatan Azure:**
   - Perkhidmatan Azure AI memerlukan langganan aktif
   - Sesetengah ciri khusus untuk rantau tertentu
   - Pastikan penggunaan model Azure OpenAI anda menyokong Responses API

### Laluan Pembelajaran

Urutan yang disyorkan untuk mengikuti pelajaran:
1. **00-course-setup** - Mulakan di sini untuk persediaan persekitaran
2. **01-intro-to-ai-agents** - Fahami asas ejen AI
3. **02-explore-agentic-frameworks** - Ketahui tentang pelbagai rangka kerja
4. **03-agentic-design-patterns** - Corak reka bentuk teras
5. Teruskan mengikut turutan pelajaran bernombor

### Pemilihan Rangka Kerja

Pilih rangka kerja dan masa jalan berdasarkan matlamat anda:
- **Kebanyakan contoh Python awan**: Microsoft Agent Framework (MAF) dengan `FoundryChatClient`; `as_agent()` mencipta ejen dalam proses.
- **Pengecualian**: Sesetengah sampel memanggil Azure OpenAI secara langsung dan Pelajaran 17 menggunakan Foundry Local. Semak README pelajaran untuk prasyaratnya.
- **Ejen gesaan sisi pelayan** memerlukan panggilan penciptaan versi ejen yang jelas. Mengehos kod rangka kerja ialah langkah pelaksanaan yang berasingan; lihat Pelajaran 02 dan 16.

### Mendapatkan Bantuan

- Sertai [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Semak fail README pelajaran untuk panduan khusus
- Semak [README.md](./README.md) utama untuk gambaran keseluruhan kursus
- Rujuk [Persediaan Kursus](./00-course-setup/README.md) untuk arahan persediaan terperinci

### Menyumbang

Ini ialah projek pendidikan terbuka. Sumbangan amat dialu-alukan:
- Tingkatkan contoh kod
- Betulkan kesilapan taip atau ralat
- Tambahkan ulasan yang menjelaskan
- Cadangkan topik pelajaran baharu
- Terjemahkan ke bahasa tambahan

Lihat [Isu GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) untuk keperluan semasa.

## Konteks Khusus Projek

### Sokongan Berbilang Bahasa

Repositori ini menggunakan sistem terjemahan automatik:
- Lebih 50 bahasa disokong
- Terjemahan dalam direktori `/translations/<lang-code>/` direktori
- Aliran kerja GitHub Actions mengendalikan kemas kini terjemahan
- Fail sumber dalam bahasa Inggeris terletak di akar repositori

### Struktur Pelajaran

Setiap pelajaran mengikut corak yang konsisten:
1. Imej kecil video dengan pautan
2. Kandungan pelajaran bertulis (README.md)
3. Sampel kod dalam berbilang rangka kerja
4. Objektif pembelajaran dan prasyarat
5. Sumber pembelajaran tambahan yang dipautkan

### Penamaan Sampel Kod

Format: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Pelajaran 1, MAF Python
- `14-sequential.ipynb` - Pelajaran 14, corak lanjutan MAF
- `16-python-agent-framework.ipynb` - Pelajaran 16, ejen sokongan pelanggan untuk pengeluaran
- `17-local-agent-foundry-local.ipynb` - Pelajaran 17, ejen setempat dengan Foundry Local + Qwen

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

Klien A2A jauh pilihan menggunakan `agent-framework-a2a` dan `a2a-sdk`, dipinkan secara berasingan dalam `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->