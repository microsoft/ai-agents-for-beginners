# Panduan Integrasi Pelayan MCP

## Prasyarat
- Node.js dipasang (versi 14 atau lebih tinggi)
- Pengurus pakej npm
- Persekitaran Python dengan kebergantungan yang diperlukan

## Langkah Persediaan

1. **Pasang Pakej Pelayan MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Mulakan Pelayan MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Pelayan sepatutnya bermula dan memaparkan URL sambungan.

3. **Sahkan Sambungan**
   - Cari ikon palam (🔌) dalam antara muka Chainlit anda
   - Satu nombor (1) sepatutnya muncul di sebelah ikon palam yang menandakan sambungan berjaya
   - Konsol sepatutnya memaparkan: "GitHub plugin setup completed successfully" (berserta baris status tambahan)

## Penyelesaian Masalah

### Isu Lazim

1. **Konflik Port**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Penyelesaian: Tukar port menggunakan:
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Isu Pengesahan**
   - Pastikan kelayakan GitHub dikonfigurasikan dengan betul
   - Pastikan fail .env mengandungi token yang diperlukan
   - Sahkan akses API GitHub

3. **Sambungan Gagal**
   - Pastikan pelayan berjalan pada port yang dijangkakan
   - Semak tetapan tembok api
   - Pastikan persekitaran Python mempunyai pakej yang diperlukan

## Pengesahan Sambungan

Pelayan MCP anda telah disambungkan dengan betul apabila:
1. Konsol memaparkan "GitHub plugin setup completed successfully"
2. Log sambungan memaparkan "✓ MCP Connection Status: Active"
3. Arahan GitHub berfungsi dalam antara muka sembang

## Pemboleh Ubah Persekitaran

Diperlukan dalam fail .env anda:
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Menguji Sambungan

Hantar mesej ujian ini dalam sembang:
```
Show me the repositories for username: [GitHub Username]
```
Respons yang berjaya akan memaparkan maklumat repositori.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->