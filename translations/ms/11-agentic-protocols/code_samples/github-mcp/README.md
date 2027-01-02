# Contoh Pelayan MCP Github

## Penerangan

Ini ialah demo yang dibangunkan untuk Hackathon Ejen AI anjuran Microsoft Reactor.

Alat ini digunakan untuk mengesyorkan projek hackathon berdasarkan repositori Github pengguna.
Hal ini dilakukan dengan:

1. **Ejen Github** - Menggunakan Pelayan MCP Github untuk mendapatkan repositori dan maklumat tentang repositori tersebut.
2. **Ejen Hackathon** - Mengambil data daripada Ejen Github dan menghasilkan idea projek hackathon yang kreatif berdasarkan projek, bahasa pengaturcaraan yang digunakan oleh pengguna dan trek projek untuk hackathon Ejen AI.
3. **Ejen Acara** - Berdasarkan cadangan ejen hackathon, ejen acara akan mengesyorkan acara yang berkaitan daripada siri Hackathon Ejen AI.
## Menjalankan kod 

### Pasang kebergantungan

Antara muka Chainlit pilihan ini menggunakan integrasi MCP terbina dalam Chainlit. Chainlit
2.12.0 pada masa ini memerlukan `mcp<2`, manakala sampel MCP kursus yang lain menggunakan
MCP SDK 2.3.0. Jalankan demo ini dalam persekitaran maya yang berasingan:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Pemboleh Ubah Persekitaran

Demo ini menggunakan Microsoft Agent Framework, Azure OpenAI Service, Pelayan MCP Github dan Azure AI Search.

Pastikan pemboleh ubah persekitaran yang betul telah ditetapkan untuk menggunakan alat ini:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Menjalankan Pelayan Chainlit

Untuk menyambung ke pelayan MCP, demo ini menggunakan Chainlit sebagai antara muka sembang. 

Untuk menjalankan pelayan, gunakan arahan berikut dalam terminal anda:

```bash
chainlit run app.py -w
```

Ini sepatutnya memulakan pelayan Chainlit anda pada `localhost:8000` serta mengisi Indeks Azure AI Search anda dengan kandungan `event-descriptions.md` tersebut. 

## Menyambung ke Pelayan MCP

Untuk menyambung ke Pelayan MCP Github, pilih ikon "palam" di bawah kotak sembang "Taip mesej anda di sini..":

![Sambungan MCP](../../../../../translated_images/ms/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Dari situ, anda boleh mengklik "Sambungkan MCP" untuk menambah arahan bagi menyambung ke Pelayan MCP Github:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Gantikan "[YOUR PERSONAL ACCESS TOKEN]" dengan Token Akses Peribadi anda yang sebenar. 

Selepas menyambung, anda sepatutnya melihat (1) di sebelah ikon palam untuk mengesahkan bahawa sambungan telah berjaya. Jika tidak, cuba mulakan semula pelayan chainlit dengan `chainlit run app.py -w`.

## Menggunakan Demo 

Untuk memulakan aliran kerja ejen yang mengesyorkan projek hackathon, anda boleh menaip mesej seperti: 

"Syorkan projek hackathon untuk pengguna Github koreyspace"

Ejen Penghala akan menganalisis permintaan anda dan menentukan gabungan ejen yang (GitHub, Hackathon dan Acara) paling sesuai untuk mengendalikan pertanyaan anda. Ejen-ejen tersebut bekerjasama untuk memberikan cadangan yang menyeluruh berdasarkan analisis repositori GitHub, pencetusan idea projek dan acara teknologi yang berkaitan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->