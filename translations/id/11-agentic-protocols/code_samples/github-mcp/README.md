# Contoh Server MCP Github

## Deskripsi

Demo ini dibuat untuk AI Agents Hackathon yang diselenggarakan melalui Microsoft Reactor.

Alat ini digunakan untuk merekomendasikan proyek hackathon berdasarkan repositori Github pengguna.
Ini dilakukan dengan:

1. **Agen Github** - Menggunakan Server MCP Github untuk mengambil repositori dan informasi tentang repositori tersebut.
2. **Agen Hackathon** - Mengambil data dari Agen Github dan menghasilkan ide proyek hackathon yang kreatif berdasarkan proyek, bahasa yang digunakan pengguna, serta jalur proyek untuk hackathon AI Agents.
3. **Agen Acara** - Berdasarkan saran dari agen hackathon, agen acara akan merekomendasikan acara yang relevan dari rangkaian AI Agent Hackathon.
## Menjalankan kode 

### Memasang dependensi

UI Chainlit opsional ini menggunakan integrasi MCP bawaan Chainlit. Chainlit
2.12.0 saat ini memerlukan `mcp<2`, sementara sampel MCP lain dalam kursus menggunakan
MCP SDK 2.3.0. Jalankan demo ini di lingkungan virtualnya sendiri:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variabel Lingkungan

Demo ini menggunakan Microsoft Agent Framework, Azure OpenAI Service, Server MCP Github, dan Azure AI Search.

Pastikan Anda telah mengatur variabel lingkungan yang sesuai untuk menggunakan alat-alat ini:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Menjalankan Server Chainlit

Untuk terhubung ke server MCP, demo ini menggunakan Chainlit sebagai antarmuka obrolan. 

Untuk menjalankan server, gunakan perintah berikut di terminal Anda:

```bash
chainlit run app.py -w
```

Ini akan memulai server Chainlit Anda di `localhost:8000` serta mengisi Indeks Azure AI Search Anda dengan konten `event-descriptions.md`. 

## Menghubungkan ke Server MCP

Untuk terhubung ke Server MCP Github, pilih ikon "colokan" di bawah kotak obrolan "Ketik pesan Anda di sini..":

![Koneksi MCP](../../../../../translated_images/id/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Dari sana, Anda dapat mengeklik "Hubungkan MCP" untuk menambahkan perintah yang menghubungkan ke Server MCP Github:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Ganti "[TOKEN AKSES PRIBADI ANDA]" dengan Token Akses Pribadi Anda yang sebenarnya. 

Setelah terhubung, Anda akan melihat angka (1) di sebelah ikon colokan sebagai konfirmasi bahwa koneksi berhasil. Jika tidak, coba mulai ulang server chainlit dengan `chainlit run app.py -w`.

## Menggunakan Demo 

Untuk memulai alur kerja agen yang merekomendasikan proyek hackathon, Anda dapat mengetik pesan seperti: 

"Rekomendasikan proyek hackathon untuk pengguna Github koreyspace"

Agen Router akan menganalisis permintaan Anda dan menentukan kombinasi agen (GitHub, Hackathon, dan Acara) yang paling sesuai untuk menangani pertanyaan Anda. Para agen bekerja sama untuk memberikan rekomendasi komprehensif berdasarkan analisis repositori GitHub, pengembangan ide proyek, dan acara teknologi yang relevan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->