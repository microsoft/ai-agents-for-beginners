# Panduan Integrasi Server MCP

## Prasyarat
- Node.js terinstal (versi 14 atau lebih baru)
- pengelola paket npm
- lingkungan Python dengan dependensi yang diperlukan

## Langkah-Langkah Penyiapan

1. **Instal Paket Server MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Jalankan Server MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Server seharusnya dimulai dan menampilkan URL koneksi.

3. **Verifikasi Koneksi**
   - Cari ikon colokan (🔌) di antarmuka Chainlit Anda
   - Sebuah angka (1) akan muncul di sebelah ikon colokan untuk menunjukkan bahwa koneksi berhasil
   - Konsol akan menampilkan: "GitHub plugin setup completed successfully" (beserta baris status tambahan)

## Pemecahan Masalah

### Masalah Umum

1. **Konflik Port**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Solusi: Ubah port menggunakan:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Masalah Autentikasi**
   - Pastikan kredensial GitHub telah dikonfigurasi dengan benar
   - Periksa apakah file .env berisi token yang diperlukan
   - Verifikasi akses API GitHub

3. **Koneksi Gagal**
   - Pastikan server berjalan pada port yang diharapkan
   - Periksa pengaturan firewall
   - Pastikan lingkungan Python memiliki paket yang diperlukan

## Verifikasi Koneksi

Server MCP Anda telah terhubung dengan benar jika:
1. Konsol menampilkan "GitHub plugin setup completed successfully"
2. Log koneksi menampilkan "✓ MCP Connection Status: Active"
3. Perintah GitHub berfungsi di antarmuka chat

## Variabel Lingkungan

Diperlukan dalam file .env Anda:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Menguji Koneksi

Kirim pesan uji ini di chat:
```
Show me the repositories for username: [GitHub Username]
```
Respons yang berhasil akan menampilkan informasi repositori.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->